"""SAG 数据底座：``event`` / ``entity`` / ``event_entity`` 三表。

SAG（SQL-Retrieval Augmented Generation）的底子是**三张普通表 + 查询时实时算关联**，
不预建图、不落向量：

* ``event`` —— 唯一存储单位。一条记忆就是一个「事项」：谁在什么时候做了什么，
  连同它的类别、来源、生命周期状态。召回拿到的正文永远是这张表里的 ``text``。
* ``entity`` —— 索引层。同一个人／项目／任务／偏好反复出现时靠它被连起来。
  它**不承载正文**，删掉整张表也不会丢一句话。
* ``event_entity`` —— 索引层的边，带 ``role``（subject／object／where／when…），
  就是 SAG 说的「自然语言向量」里那些人类看得懂的维度。查询时按这些维度在 SQL
  里精确命中，再沿边做一跳扩展。

三张表都带 ``ts``（事项时间）、``source``（来源）、``status``（生命周期）。状态列是
**闸门本体**：抽取器再怎么抽，产出都只能落在 ``candidate``；只有过闸才变 ``active``。
状态机的死状态／背景状态只在这里定义一次，检索与闸门都从这里取，不各写一份。
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
import time
import unicodedata
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Dict, Iterable, Iterator, List, Optional, Sequence, Tuple

# ---------------------------------------------------------------- 生命周期状态

#: 候选池（抽取器产出的唯一落点）。
CANDIDATE = "candidate"
#: 正式库（召回默认只认它）。
ACTIVE = "active"
#: 被驳回：不删行（流水要可复算），只是永不召回。
REJECTED = "rejected"
#: 被后来者顶掉（旧状态机里的 ``superseded``）。
SUPERSEDED = "superseded"
#: 主动废弃。
DEPRECATED = "deprecated"
#: 有争议：当背景用，不当当前状态。
CONTESTED = "contested"

EVENT_STATUSES: Tuple[str, ...] = (
    CANDIDATE, ACTIVE, REJECTED, SUPERSEDED, DEPRECATED, CONTESTED,
)
ENTITY_STATUSES: Tuple[str, ...] = (CANDIDATE, ACTIVE, REJECTED, SUPERSEDED)

#: 死状态：默认不进召回（连背景段都不进）。
DEAD_STATUSES = frozenset({REJECTED, SUPERSEDED, DEPRECATED, CONTESTED})
#: 背景状态：可以作为「历史背景」进召回，但绝不能冒充「当前状态」。
BACKGROUND_STATUSES = frozenset({SUPERSEDED, DEPRECATED, CONTESTED})
#: 活状态。**缺失／未知状态一律按 ALIVE 办**——这是旧状态机留下的老规矩：
#: 状态读不出来时宁可按活着处理（宁可多说一句，不许悄悄藏掉一条记忆）。
LIVE_STATUSES = frozenset({ACTIVE, CANDIDATE})

# ---------------------------------------------------------------- 说话人

#: 说话人／来源区分。记忆的价值不在「谁说过这句话」，而在「这是谁的事实」：
#: 用户亲口说出的是事实，助手自己的回声不是。所以这一列**不丢数据**——回声照存
#: （完整性第一），只是缺省不召回，要显式要，且要回来也压分。
SPEAKER_USER = "user"
SPEAKER_ASSISTANT = "assistant"
SPEAKER_SYSTEM = "system"
SPEAKERS: Tuple[str, ...] = (SPEAKER_USER, SPEAKER_ASSISTANT, SPEAKER_SYSTEM)
#: 历史行（本列还不存在时写下的）``speaker`` 为空串：**按用户事实同权**对待，
#: 不许因为一列迁移就把既有记忆悄悄藏掉。
LEGACY_SPEAKER = ""
#: 缺省召回面：用户事实 ＋ 系统事实。``assistant`` 故意不在里面。
DEFAULT_SPEAKERS: Tuple[str, ...] = (SPEAKER_USER, SPEAKER_SYSTEM)


def speaker_filter(include_assistant: bool = False) -> Tuple[str, ...]:
    """检索用的说话人白名单。缺省只放 ``user``（＋历史空值＋``system``）。

    这是「回声不压过用户事实」的唯一开关：要回声必须显式 ``include_assistant=True``，
    并且由检索侧给 ``assistant`` 记一笔降权（见 :data:`plugin.retrieval.PENALTY_ASSISTANT`）。
    """
    out: List[str] = [SPEAKER_USER, LEGACY_SPEAKER, SPEAKER_SYSTEM]
    if include_assistant:
        out.append(SPEAKER_ASSISTANT)
    return tuple(out)

# ---------------------------------------------------------------- schema DDL

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS event (
  id          TEXT PRIMARY KEY,
  ts          REAL NOT NULL,
  created_ts  REAL NOT NULL,
  text        TEXT NOT NULL,
  kind        TEXT NOT NULL DEFAULT 'note',
  source      TEXT NOT NULL DEFAULT '',
  speaker     TEXT NOT NULL DEFAULT '',
  status      TEXT NOT NULL DEFAULT 'candidate',
  session_id  TEXT NOT NULL DEFAULT '',
  content_sha TEXT NOT NULL DEFAULT '',
  meta        TEXT NOT NULL DEFAULT '{}'
);
CREATE INDEX IF NOT EXISTS idx_event_status_ts ON event(status, ts DESC);
CREATE INDEX IF NOT EXISTS idx_event_kind_status ON event(kind, status, ts DESC);
CREATE INDEX IF NOT EXISTS idx_event_source ON event(source, ts DESC);

CREATE TABLE IF NOT EXISTS entity (
  id        TEXT PRIMARY KEY,
  name      TEXT NOT NULL,
  norm      TEXT NOT NULL,
  type      TEXT NOT NULL DEFAULT 'thing',
  status    TEXT NOT NULL DEFAULT 'candidate',
  first_ts  REAL NOT NULL,
  last_ts   REAL NOT NULL,
  source    TEXT NOT NULL DEFAULT '',
  meta      TEXT NOT NULL DEFAULT '{}'
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_entity_norm_type ON entity(norm, type);
CREATE INDEX IF NOT EXISTS idx_entity_status ON entity(status, last_ts DESC);

CREATE TABLE IF NOT EXISTS event_entity (
  event_id  TEXT NOT NULL,
  entity_id TEXT NOT NULL,
  role      TEXT NOT NULL DEFAULT 'about',
  status    TEXT NOT NULL DEFAULT 'candidate',
  weight    REAL NOT NULL DEFAULT 1.0,
  ts        REAL NOT NULL,
  source    TEXT NOT NULL DEFAULT '',
  PRIMARY KEY (event_id, entity_id, role)
);
CREATE INDEX IF NOT EXISTS idx_ee_entity ON event_entity(entity_id, status);
CREATE INDEX IF NOT EXISTS idx_ee_event ON event_entity(event_id);
"""


# ---------------------------------------------------------------- 基础工具


def normalize_name(name: str) -> str:
    """实体名归一化：NFKC ＋ 去首尾空白 ＋ 折成小写。

    只做「同一个人写成大小写不同／全角半角不同」这一层；不做同义词、不做词干化——
    那些要靠抽取器给的 ``type`` 与闸门，不靠这里偷偷合并。
    """
    return unicodedata.normalize("NFKC", str(name or "")).strip().casefold()


def sha_text(text: str) -> str:
    return hashlib.sha256(str(text or "").encode("utf-8")).hexdigest()


def event_id_for(source: str, text: str, ts: float, speaker: str = "") -> str:
    """事件 id 由「来源＋正文＋时间＋说话人」定死 ⇒ 同一次抽取重放不会插出两条。

    ``speaker`` 进 id 种子：同一句「好的」由用户说和由助手说**不是同一条记忆**，
    若无条件同 id，后写的那条会被 ``INSERT OR IGNORE`` 静默吃掉（等于丢数据）。
    """
    seed = "\x00".join([str(source or ""), str(text or ""), f"{float(ts):.3f}", str(speaker or "")])
    return "evt_" + hashlib.sha256(seed.encode("utf-8")).hexdigest()[:16]


def entity_id_for(name: str, type_: str) -> str:
    seed = "\x00".join([normalize_name(name), str(type_ or "thing")])
    return "ent_" + hashlib.sha256(seed.encode("utf-8")).hexdigest()[:16]


def load_meta(raw: Any) -> Dict[str, Any]:
    if isinstance(raw, dict):
        return dict(raw)
    try:
        data = json.loads(raw or "{}")
    except (TypeError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def dump_meta(meta: Any) -> str:
    try:
        return json.dumps(meta or {}, ensure_ascii=False, sort_keys=True)
    except (TypeError, ValueError):
        return "{}"


def _configure(conn: sqlite3.Connection) -> sqlite3.Connection:
    conn.row_factory = sqlite3.Row
    # WAL：读不挡写；跨进程串行由 lock.py 的文件锁负责，这里只管不互相咬。
    for pragma in ("PRAGMA journal_mode=WAL", "PRAGMA synchronous=NORMAL",
                   "PRAGMA foreign_keys=ON", "PRAGMA busy_timeout=5000"):
        try:
            conn.execute(pragma)
        except sqlite3.Error:  # pragma: no cover - 只读介质等极端情形
            pass
    return conn


def connect(path: Path) -> sqlite3.Connection:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return _configure(sqlite3.connect(str(path), timeout=5.0))


def ensure_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA_SQL)
    _migrate_event_speaker(conn)


def _migrate_event_speaker(conn: sqlite3.Connection) -> None:
    """老库补 ``event.speaker`` 列。

    **只加列、不回填**：老行的 ``speaker`` 留空，检索侧按「来源不明＝与用户事实同权」
    处理（见 :func:`speaker_filter`），所以既有记忆一条都不会因为这次改结构而被藏掉。
    回填等于凭空判断历史文本是谁说的，那才是真丢信息。

    索引也在这里建、**不在** ``SCHEMA_SQL`` 里建：老库上 ``CREATE TABLE IF NOT EXISTS``
    不会加列，``SCHEMA_SQL`` 里那条 ``idx_event_speaker`` 会先于补列执行而整段报
    ``no such column: speaker``，把老库直接打死。补列在先，索引在后，新库老库都过。
    """
    columns = set()
    for row in conn.execute("PRAGMA table_info(event)").fetchall():
        columns.add(str(row["name"] if isinstance(row, sqlite3.Row) else row[1]))
    if "speaker" not in columns:
        conn.execute("ALTER TABLE event ADD COLUMN speaker TEXT NOT NULL DEFAULT ''")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_event_speaker ON event(speaker, ts DESC)")


class Store:
    """三表的读写入口。每次操作开一条连接（sqlite 便宜），写走 ``BEGIN IMMEDIATE``。"""

    def __init__(self, path: Path) -> None:
        self.path = Path(path)

    def initialize(self) -> "Store":
        conn = connect(self.path)
        try:
            ensure_schema(conn)
            conn.commit()
        finally:
            conn.close()
        return self

    @contextmanager
    def session(self) -> Iterator[sqlite3.Connection]:
        """只读会话。"""
        conn = connect(self.path)
        try:
            ensure_schema(conn)
            yield conn
        finally:
            conn.close()

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        """写事务：``BEGIN IMMEDIATE`` 先拿写锁，出异常整笔回滚。"""
        conn = connect(self.path)
        try:
            ensure_schema(conn)
            conn.execute("BEGIN IMMEDIATE")
            yield conn
            conn.commit()
        except BaseException:
            try:
                conn.rollback()
            except sqlite3.Error:
                pass
            raise
        finally:
            conn.close()


# ---------------------------------------------------------------- 写：候选池


def upsert_entity(
    conn: sqlite3.Connection,
    *,
    name: str,
    type_: str,
    source: str,
    ts: float,
    status: str = CANDIDATE,
    meta: Optional[Dict[str, Any]] = None,
) -> Tuple[str, bool]:
    """实体按 ``(norm, type)`` 去重；返回 ``(entity_id, 是否新建)``。

    已存在的实体**不覆盖**状态与来源：状态由闸门推着走，抽取器没有资格改它
    （否则抽歪一次就能把正式实体打回候选，或者反过来把候选洗成正式）。
    """
    entity_id = entity_id_for(name, type_)
    row = conn.execute("SELECT id, status, first_ts, last_ts FROM entity WHERE id = ?",
                       (entity_id,)).fetchone()
    if row is not None:
        conn.execute(
            "UPDATE entity SET last_ts = ?, name = ? WHERE id = ?",
            (max(float(row["last_ts"]), float(ts)), str(name).strip(), entity_id),
        )
        return entity_id, False
    conn.execute(
        "INSERT INTO entity (id, name, norm, type, status, first_ts, last_ts, source, meta)"
        " VALUES (?,?,?,?,?,?,?,?,?)",
        (entity_id, str(name).strip(), normalize_name(name), str(type_ or "thing"),
         status, float(ts), float(ts), str(source or ""), dump_meta(meta)),
    )
    return entity_id, True


def insert_event(
    conn: sqlite3.Connection,
    *,
    event_id: str,
    text: str,
    kind: str,
    source: str,
    status: str = CANDIDATE,
    ts: float,
    created_ts: Optional[float] = None,
    session_id: str = "",
    speaker: str = SPEAKER_USER,
    meta: Optional[Dict[str, Any]] = None,
) -> bool:
    """插一条事件；同 id 已存在则跳过（返回 ``False``）。

    ``speaker`` 由写入方**如实标注**（用户 / 助手 / 系统）；缺省按用户事实记，
    这样所有老调用点都不必改，也不会把来路不明的东西冒充成助手回声。
    """
    cur = conn.execute(
        "INSERT OR IGNORE INTO event"
        " (id, ts, created_ts, text, kind, source, speaker, status, session_id, content_sha, meta)"
        " VALUES (?,?,?,?,?,?,?,?,?,?,?)",
        (event_id, float(ts), float(created_ts if created_ts is not None else time.time()),
         str(text), str(kind or "note"), str(source or ""), str(speaker or ""), str(status),
         str(session_id or ""), sha_text(text), dump_meta(meta)),
    )
    return cur.rowcount > 0


def link_event_entity(
    conn: sqlite3.Connection,
    *,
    event_id: str,
    entity_id: str,
    role: str,
    status: str = CANDIDATE,
    weight: float = 1.0,
    ts: float,
    source: str = "",
) -> bool:
    """连一条边；``(event_id, entity_id, role)`` 主键去重。"""
    cur = conn.execute(
        "INSERT OR IGNORE INTO event_entity"
        " (event_id, entity_id, role, status, weight, ts, source) VALUES (?,?,?,?,?,?,?)",
        (event_id, entity_id, str(role or "about"), str(status),
         float(weight), float(ts), str(source or "")),
    )
    return cur.rowcount > 0


# ---------------------------------------------------------------- 读


def _row_speaker(row: sqlite3.Row) -> str:
    """取说话人；老库补列后老行为空串，按「来源不明」交给检索侧与 user 同权。

    ``sqlite3.Row`` 的 ``in`` 判的是**值**不是列名，所以这里只能过 ``keys()``，
    写成 ``name in dict.keys()`` 会被 SIM118 拦下——用 ``set(keys())`` 表达同一件事。
    """
    try:
        keys = set(row.keys())
    except AttributeError:  # 某些包装行没有 keys()
        return ""
    if "speaker" not in keys:
        return ""
    return str(row["speaker"] or "")


def _row_to_event(row: sqlite3.Row) -> Dict[str, Any]:
    return {
        "id": row["id"],
        "ts": float(row["ts"]),
        "created_ts": float(row["created_ts"]),
        "text": row["text"],
        "kind": row["kind"],
        "source": row["source"],
        # 老库补列后老行为空串；按「来源不明」交给检索侧与 user 同权。
        "speaker": _row_speaker(row),
        "status": row["status"],
        "session_id": row["session_id"],
        "content_sha": row["content_sha"],
        "meta": load_meta(row["meta"]),
    }


def _row_to_entity(row: sqlite3.Row) -> Dict[str, Any]:
    return {
        "id": row["id"],
        "name": row["name"],
        "norm": row["norm"],
        "type": row["type"],
        "status": row["status"],
        "first_ts": float(row["first_ts"]),
        "last_ts": float(row["last_ts"]),
        "source": row["source"],
        "meta": load_meta(row["meta"]),
    }


def fetch_events(conn: sqlite3.Connection, event_ids: Sequence[str]) -> List[Dict[str, Any]]:
    ids = [str(i) for i in event_ids if i]
    if not ids:
        return []
    marks = ",".join("?" for _ in ids)
    rows = conn.execute(f"SELECT * FROM event WHERE id IN ({marks})", ids).fetchall()
    order = {eid: n for n, eid in enumerate(ids)}
    return sorted((_row_to_event(r) for r in rows), key=lambda e: order.get(e["id"], 0))


def fetch_entity(conn: sqlite3.Connection, entity_id: str) -> Optional[Dict[str, Any]]:
    row = conn.execute("SELECT * FROM entity WHERE id = ?", (str(entity_id),)).fetchone()
    return _row_to_entity(row) if row is not None else None


def list_candidates(conn: sqlite3.Connection, limit: int = 200) -> List[Dict[str, Any]]:
    """候选池里的事件，按时间正序（攒 streak 要从前往后算）。"""
    rows = conn.execute(
        "SELECT * FROM event WHERE status = ? ORDER BY ts ASC, id ASC LIMIT ?",
        (CANDIDATE, max(1, int(limit))),
    ).fetchall()
    return [_row_to_event(r) for r in rows]


def set_event_status(conn: sqlite3.Connection, event_ids: Iterable[str], status: str) -> int:
    """批量改事件状态；边跟着走（``event_entity.status`` 与事件同命）。"""
    if status not in EVENT_STATUSES:
        raise ValueError(f"unknown event status: {status!r}")
    ids = [str(i) for i in event_ids if i]
    if not ids:
        return 0
    marks = ",".join("?" for _ in ids)
    cur = conn.execute(f"UPDATE event SET status = ? WHERE id IN ({marks})", [status] + ids)
    conn.execute(f"UPDATE event_entity SET status = ? WHERE event_id IN ({marks})",
                 [status] + ids)
    return cur.rowcount


def activate_entities(conn: sqlite3.Connection, entity_ids: Iterable[str]) -> int:
    """把候选实体提升为正式；已有正式实体不受影响。"""
    ids = [str(i) for i in entity_ids if i]
    if not ids:
        return 0
    marks = ",".join("?" for _ in ids)
    cur = conn.execute(
        f"UPDATE entity SET status = ? WHERE id IN ({marks}) AND status = ?",
        [ACTIVE] + ids + [CANDIDATE],
    )
    return cur.rowcount


def entities_of_event(conn: sqlite3.Connection, event_id: str,
                      *, statuses: Optional[Sequence[str]] = None) -> List[Dict[str, Any]]:
    sql = ("SELECT e.*, ee.role AS link_role, ee.weight AS link_weight"
           " FROM event_entity ee JOIN entity e ON e.id = ee.entity_id"
           " WHERE ee.event_id = ?")
    args: List[Any] = [str(event_id)]
    if statuses:
        marks = ",".join("?" for _ in statuses)
        sql += f" AND ee.status IN ({marks})"
        args.extend(list(statuses))
    return [dict(r) for r in conn.execute(sql, args).fetchall()]


def stats(conn: sqlite3.Connection) -> Dict[str, Any]:
    """一眼看清库里的账：各类状态多少条、实体多少、边多少。"""
    out: Dict[str, Any] = {"events": {}, "entities": {}, "links": 0}
    for row in conn.execute("SELECT status, COUNT(*) AS n FROM event GROUP BY status"):
        out["events"][row["status"]] = int(row["n"])
    for row in conn.execute("SELECT status, COUNT(*) AS n FROM entity GROUP BY status"):
        out["entities"][row["status"]] = int(row["n"])
    row = conn.execute("SELECT COUNT(*) AS n FROM event_entity").fetchone()
    out["links"] = int(row["n"] if row is not None else 0)
    return out


__all__ = [
    "ACTIVE", "BACKGROUND_STATUSES", "CANDIDATE", "CONTESTED", "DEAD_STATUSES",
    "DEFAULT_SPEAKERS", "DEPRECATED", "ENTITY_STATUSES", "EVENT_STATUSES", "LEGACY_SPEAKER",
    "LIVE_STATUSES", "REJECTED", "SCHEMA_SQL", "SPEAKERS", "SPEAKER_ASSISTANT",
    "SPEAKER_SYSTEM", "SPEAKER_USER", "SUPERSEDED", "Store", "activate_entities", "connect",
    "dump_meta", "ensure_schema", "entities_of_event", "entity_id_for", "event_id_for",
    "fetch_entity", "fetch_events", "insert_event", "link_event_entity", "list_candidates",
    "load_meta", "normalize_name", "set_event_status", "sha_text", "speaker_filter", "stats",
    "upsert_entity",
]


# ---------------------------------------------------------------- 读：检索面


def find_entities(
    conn: sqlite3.Connection,
    names: Iterable[str],
    *,
    types: Optional[Sequence[str]] = None,
    statuses: Optional[Sequence[str]] = None,
) -> List[Dict[str, Any]]:
    """按归一名字找实体。检索的第一跳：先把「说的这个人／项目」在 SQL 里落到 id。

    名字走 ``normalize_name``（大小写、全角半角先摊平），不做模糊匹配——模糊匹配
    交给 BM25 兜底，这里只负责准。
    """
    keys = [normalize_name(n) for n in names if str(n or "").strip()]
    if not keys:
        return []
    marks = ",".join("?" for _ in keys)
    sql = f"SELECT * FROM entity WHERE norm IN ({marks})"
    args: List[Any] = list(keys)
    if types:
        sql += f" AND type IN ({','.join('?' for _ in types)})"
        args.extend([str(t) for t in types])
    if statuses:
        sql += f" AND status IN ({','.join('?' for _ in statuses)})"
        args.extend([str(s) for s in statuses])
    sql += " ORDER BY status = ? DESC, last_ts DESC"
    args.append(ACTIVE)
    return [dict(r) for r in conn.execute(sql, args).fetchall()]


def events_for_entities(
    conn: sqlite3.Connection,
    entity_ids: Iterable[str],
    *,
    statuses: Sequence[str],
    limit: int = 50,
    exclude: Sequence[str] = (),
    speakers: Optional[Sequence[str]] = None,
) -> List[Dict[str, Any]]:
    """沿实体取事件：``statuses`` 由调用方给，好让同一条查询分别取「当前」和「背景」。

    ``speakers`` 是说话人白名单（见 :func:`speaker_filter`）。不传就不过滤——那是
    「我要全部证据」的语义，检索路径永远显式传，免得助手回声从实体边溜回召回面。
    """
    ids = [str(i) for i in entity_ids if i]
    if not ids or not statuses:
        return []
    emarks = ",".join("?" for _ in ids)
    smarks = ",".join("?" for _ in statuses)
    sql = (
        "SELECT ev.*, MAX(ee.weight) AS link_weight FROM event_entity ee"
        " JOIN event ev ON ev.id = ee.event_id"
        f" WHERE ee.entity_id IN ({emarks}) AND ee.status IN ({smarks})"
        f" AND ev.status IN ({smarks})"
    )
    args: List[Any] = [*ids, *statuses, *statuses]
    if speakers:
        sql += f" AND ev.speaker IN ({','.join('?' for _ in speakers)})"
        args.extend([str(s) for s in speakers])
    if exclude:
        sql += f" AND ev.id NOT IN ({','.join('?' for _ in exclude)})"
        args.extend([str(x) for x in exclude])
    sql += " GROUP BY ev.id ORDER BY ev.ts DESC LIMIT ?"
    args.append(max(1, int(limit)))
    return [dict(r) for r in conn.execute(sql, args).fetchall()]


def scan_events(
    conn: sqlite3.Connection,
    *,
    statuses: Sequence[str],
    limit: int = 2000,
    kinds: Optional[Sequence[str]] = None,
    speakers: Optional[Sequence[str]] = None,
) -> List[Dict[str, Any]]:
    """BM25 兜底用的扫描面。只取允许的状态，按时间倒序截断（检索有预算）。"""
    if not statuses:
        return []
    smarks = ",".join("?" for _ in statuses)
    sql = f"SELECT * FROM event WHERE status IN ({smarks})"
    args: List[Any] = [str(s) for s in statuses]
    if kinds:
        sql += f" AND kind IN ({','.join('?' for _ in kinds)})"
        args.extend([str(k) for k in kinds])
    if speakers:
        sql += f" AND speaker IN ({','.join('?' for _ in speakers)})"
        args.extend([str(s) for s in speakers])
    sql += " ORDER BY ts DESC LIMIT ?"
    args.append(max(1, int(limit)))
    return [dict(r) for r in conn.execute(sql, args).fetchall()]
