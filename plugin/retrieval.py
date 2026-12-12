"""检索：三跳，一路收窄到具体事件，最后用 BM25 补漏。

SAG 的「不预建图」就落在这里——图是在查询的时候用 SQL 现算的：

1. **定点（SQL）**：先把问句里的实体名归一，在 ``entity`` 表里落到 id，再沿
   ``event_entity`` 取出挂在它们身上的事件。这一步是精确匹配，不掺相似度。
2. **一跳扩展**：从命中事件的实体出发，把「同一个实体还挂在哪些事件上」捞回来。
   这就是六度分隔里的一度——不做多跳，多跳既慢又容易把边角料当证据。
3. **BM25 兜底**：实体没抽到、名字对不上、或者问句本身没有实体时，用 Okapi BM25
   在正式事件上排一遍，零分直接丢掉（宁可少给，不给噪声）。

状态机贯穿全程：``active`` 是当前状态；``superseded`` / ``deprecated`` / ``contested``
是**历史背景**，默认不返回，``include_background=True`` 时才回来且带标记、压分，
免得把已经被推翻的旧决定当成现在的决定讲出去。``rejected`` 永远不返回。

检索有预算：扫描面按状态 ＋ 时间倒序截断，绝不全表打分。
"""
from __future__ import annotations

import math
import re
import time
from dataclasses import dataclass, field
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

from . import db

#: 各跳的权重。定点权重最高：能精确落到实体的事件，几乎一定比"字面像"的更相关。
W_ENTITY = 3.0
W_LINK = 1.0
W_BM25 = 2.0
#: 背景事件压分：仍然可读，但不许冒充当前状态。
PENALTY_BACKGROUND = 1.0
#: 助手回声压分。回声**不是证据**：它是模型自己刚说过的话，字面上却跟问句极像
#: （甚至把用户问句里的词原样复述），BM25 分天生就高。真实链路里它就是这么以
#: 2.15 压过 1.18 的用户事实的。所以：缺省不召回，显式要回来时也要扣掉一截，
#: 让「用户亲口说的」天然排在前面。
PENALTY_ASSISTANT = 2.5
#: 新鲜度只做微调，不能盖过证据强度。
W_RECENCY = 0.15
RECENCY_HALF_LIFE_DAYS = 90.0

_CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
_LATIN = re.compile(r"[a-zA-Z][a-zA-Z0-9_\-\.]*")


@dataclass
class Hit:
    id: str
    text: str
    kind: str
    source: str
    ts: float
    status: str
    score: float = 0.0
    speaker: str = ""
    is_background: bool = False
    why: List[str] = field(default_factory=list)
    entities: List[str] = field(default_factory=list)

    @property
    def is_echo(self) -> bool:
        """助手回声。压分与标注都看这一条，不各写一份判断。"""
        return self.speaker == db.SPEAKER_ASSISTANT

    def as_dict(self) -> Dict[str, Any]:
        return {"id": self.id, "text": self.text, "kind": self.kind, "source": self.source,
                "ts": self.ts, "status": self.status, "score": round(self.score, 4),
                "speaker": self.speaker, "is_background": self.is_background,
                "why": list(self.why), "entities": list(self.entities)}


# ---------------------------------------------------------------- 分词与 BM25


def tokenize(text: str) -> List[str]:
    """中日韩按字二元切，拉丁按词切。够用且确定，不引第三方分词器。"""
    raw = str(text or "")
    terms: List[str] = [m.group(0).lower() for m in _LATIN.finditer(raw)]
    cjk = "".join(_CJK.findall(raw))
    if len(cjk) == 1:
        terms.append(cjk)
    terms.extend(cjk[i:i + 2] for i in range(len(cjk) - 1))
    return terms


def _term_freqs(text: str) -> Dict[str, int]:
    out: Dict[str, int] = {}
    for t in tokenize(text):
        out[t] = out.get(t, 0) + 1
    return out


def bm25_scores(
    docs: Sequence[Tuple[str, str]], terms: Sequence[str], *, k1: float = 1.2, b: float = 0.75
) -> Dict[str, float]:
    """Okapi BM25。``docs`` 是 (id, text)；返回 id → 分（只含正分）。"""
    query = [t for t in terms if t]
    if not docs or not query:
        return {}
    tfs: Dict[str, Dict[str, int]] = {}
    lengths: Dict[str, int] = {}
    for doc_id, text in docs:
        freq = _term_freqs(text)
        tfs[doc_id] = freq
        lengths[doc_id] = sum(freq.values()) or 1
    n_docs = len(tfs)
    avgdl = sum(lengths.values()) / n_docs
    df: Dict[str, int] = {t: sum(1 for f in tfs.values() if t in f) for t in set(query)}

    scores: Dict[str, float] = {}
    for doc_id, freq in tfs.items():
        total = 0.0
        norm = k1 * (1 - b + b * (lengths[doc_id] / avgdl))
        for term in query:
            tf = freq.get(term, 0)
            if not tf:
                continue
            seen = df.get(term, 0)
            idf = math.log(1 + (n_docs - seen + 0.5) / (seen + 0.5))
            total += idf * (tf * (k1 + 1)) / (tf + norm)
        if total > 0:
            scores[doc_id] = total
    return scores


# ---------------------------------------------------------------- 状态与加权


def _statuses(include_background: bool, include_candidates: bool) -> Tuple[str, ...]:
    kinds: List[str] = [db.ACTIVE]
    if include_candidates:
        kinds.append(db.CANDIDATE)
    if include_background:
        kinds.extend(s for s in db.BACKGROUND_STATUSES if s not in kinds)
    return tuple(kinds)


def _recency(ts: float, now: float) -> float:
    age_days = max(0.0, (now - float(ts or now)) / 86400.0)
    return W_RECENCY * math.exp(-age_days / RECENCY_HALF_LIFE_DAYS)


def _apply(hits: Dict[str, Hit], row: Dict[str, Any], *, now: float,
           background: bool, why: str, add: float) -> None:
    event_id = str(row["id"])
    hit = hits.get(event_id)
    if hit is None:
        hit = Hit(id=event_id, text=str(row.get("text") or ""), kind=str(row.get("kind") or ""),
                  source=str(row.get("source") or ""), ts=float(row.get("ts") or 0.0),
                  status=str(row.get("status") or ""),
                  speaker=str(row.get("speaker") or ""),
                  is_background=background or str(row.get("status")) in db.BACKGROUND_STATUSES)
        hits[event_id] = hit
    elif background or str(row.get("status")) in db.BACKGROUND_STATUSES:
        hit.is_background = True
    hit.score += add + _recency(hit.ts, now)
    if why not in hit.why:
        hit.why.append(why)


def _penalty(hit: Hit) -> float:
    """要被扣掉的总分：背景 ＋ 回声。背景与回声可以叠扣——一句话既过时又是我自己说的，
    那就更不该当证据。"""
    total = PENALTY_BACKGROUND if hit.is_background else 0.0
    if hit.is_echo:
        total += PENALTY_ASSISTANT
    return total


def _entity_names(conn: Any, event_ids: Sequence[str]) -> Dict[str, List[str]]:
    out: Dict[str, List[str]] = {}
    for event_id in event_ids:
        out[event_id] = [str(e.get("name") or "") for e in db.entities_of_event(conn, event_id)]
    return out


# ---------------------------------------------------------------- 主入口


def search(
    store: db.Store,
    query: str = "",
    *,
    entities: Iterable[str] = (),
    kinds: Optional[Sequence[str]] = None,
    limit: int = 8,
    include_background: bool = False,
    include_candidates: bool = False,
    include_assistant: bool = False,
    scan_limit: int = 2000,
    now: Optional[float] = None,
) -> List[Dict[str, Any]]:
    """检索入口。返回按分降序的命中，字段见 :class:`Hit`。

    ``include_assistant=False``（缺省）时**助手回声根本不进候选**：它不参与打分，
    也不占 ``limit`` 名额。要回声必须显式打开，且打开后仍要按
    :data:`PENALTY_ASSISTANT` 压分——可见，但压不过用户事实。
    """
    current = float(now if now is not None else time.time())
    statuses = _statuses(include_background, include_candidates)
    speakers = db.speaker_filter(include_assistant)
    names = [str(n) for n in entities if str(n or "").strip()]
    names.extend(_guess_entity_names(query))
    wants = max(1, int(limit))

    hits: Dict[str, Hit] = {}
    with store.session() as conn:
        # 1) 定点：实体 → 事件
        matched_entities: List[Dict[str, Any]] = []
        if names:
            # 实体只是索引，候选实体也照样能定位事件；能否被返回由事件状态决定
            matched_entities = db.find_entities(conn, names, statuses=(db.ACTIVE, db.CANDIDATE))
            ids = [str(e["id"]) for e in matched_entities]
            for row in db.events_for_entities(conn, ids, statuses=statuses, limit=scan_limit,
                                              speakers=speakers):
                weight = float(row.get("link_weight") or 1.0)
                _apply(hits, row, now=current, background=False,
                       why=f"实体命中×{weight:g}", add=W_ENTITY * weight)

        # 2) 一跳扩展：同实体挂着的其他事件
        if matched_entities:
            seen_events = list(hits.keys())
            seeds: List[str] = []
            for event_id in seen_events:
                for ent in db.entities_of_event(conn, event_id):
                    eid = str(ent.get("id") or "")
                    if eid and eid not in seeds:
                        seeds.append(eid)
            if seeds:
                for row in db.events_for_entities(
                    conn, seeds, statuses=statuses, limit=scan_limit, exclude=seen_events,
                    speakers=speakers,
                ):
                    _apply(hits, row, now=current, background=False,
                           why="一跳关联", add=W_LINK)

        # 3) 兜底：BM25
        terms = tokenize(query)
        if terms:
            pool = db.scan_events(conn, statuses=statuses, limit=scan_limit, kinds=kinds,
                                  speakers=speakers)
            pool = [r for r in pool if not kinds or str(r.get("kind")) in kinds]
            scores = bm25_scores([(str(r["id"]), str(r.get("text") or "")) for r in pool], terms)
            if scores:
                top = max(scores.values()) or 1.0
                for row in pool:
                    score = scores.get(str(row["id"]))
                    if not score:
                        continue
                    _apply(hits, row, now=current, background=False, why="BM25 兜底",
                           add=W_BM25 * (score / top))

        if kinds:
            filtered = {k: h for k, h in hits.items() if h.kind in set(kinds)}
            hits = filtered or hits

        ent_names = _entity_names(conn, list(hits.keys())[: wants * 4])

    ranked = sorted(hits.values(), key=lambda h: (-(h.score - _penalty(h)), -h.ts))
    out: List[Dict[str, Any]] = []
    for hit in ranked[:wants]:
        # 扣分落在返回分数上：调用方看到的 score 就是排序用的那个分，不留两套算法。
        # 下限归零：降权表达的是"这条证据不硬"，不是"这条证据是负数"，负分在
        # 上游展示（``poyi_recall`` 的 JSON、render_block）里只会变成噪声。
        hit.score = max(0.0, hit.score - _penalty(hit))
        hit.entities = ent_names.get(hit.id, [])
        out.append(hit.as_dict())
    return out


def _guess_entity_names(query: str) -> List[str]:
    """从问句里捞可能当实体用的词：@提及、引号内、以及连续拉丁词。中文实体交给 BM25。"""
    raw = str(query or "")
    picks: List[str] = []
    picks.extend(re.findall(r"[@＠]([^\s，。；、:：]{1,24})", raw))
    picks.extend(re.findall(r"[「『\"'“”]([^」』\"'“”]{1,32})[」』\"'“”]", raw))
    picks.extend(m.group(0) for m in _LATIN.finditer(raw) if len(m.group(0)) >= 2)
    seen: Dict[str, None] = {}
    for item in picks:
        key = db.normalize_name(item)
        if key and key not in seen:
            seen[key] = None
    return list(seen)


def about_entity(
    store: db.Store,
    name: str,
    *,
    type_: Optional[str] = None,
    limit: int = 10,
    include_background: bool = True,
) -> Dict[str, Any]:
    """某个实体的来龙去脉：当前状态在前，历史背景在后。"""
    statuses = _statuses(include_background, False)
    with store.session() as conn:
        found = db.find_entities(conn, [name], types=[type_] if type_ else None,
                                 statuses=(db.ACTIVE, db.CANDIDATE, db.REJECTED))
        if not found:
            return {"entity": None, "events": [], "query": str(name)}
        entity = found[0]
        rows = db.events_for_entities(conn, [str(entity["id"])], statuses=statuses, limit=limit)
        events = []
        for row in rows:
            events.append({
                "id": row["id"], "text": row["text"], "kind": row["kind"],
                "source": row["source"], "ts": row["ts"], "status": row["status"],
                "speaker": str(row.get("speaker") or ""),
                "is_background": str(row["status"]) in db.BACKGROUND_STATUSES,
            })
        return {
            "entity": {k: entity.get(k) for k in ("id", "name", "type", "status", "first_ts", "last_ts")},
            "events": events,
            "query": str(name),
        }


def render_block(hits: Sequence[Dict[str, Any]], *, max_chars: int = 1200) -> str:
    """把命中渲染成给模型看的一段纯文本（``prefetch`` 用）。预算硬截断。"""
    if not hits:
        return ""
    lines: List[str] = []
    used = 0
    for idx, hit in enumerate(hits, 1):
        tags = ""
        if hit.get("is_background"):
            tags += "[背景]"
        if str(hit.get("speaker") or "") == db.SPEAKER_ASSISTANT:
            tags += "[回声]"
        tag = tags or "[当前]"
        ent = "、".join(hit.get("entities") or []) or "-"
        line = f"{idx}. {tag}{hit.get('text','')}（实体：{ent}；来源：{hit.get('source') or '-'}）"
        if used + len(line) > max_chars:
            break
        lines.append(line)
        used += len(line)
    if not lines:
        return ""
    return ("Poyi 记忆（按证据强度排序，[背景] 为已被取代的历史状态、[回声] 为助手自己"
            "说过的话，均不可当作现状）：\n" + "\n".join(lines))


__all__ = ["Hit", "PENALTY_ASSISTANT", "RECENCY_HALF_LIFE_DAYS", "W_BM25", "W_ENTITY", "W_LINK",
           "about_entity", "bm25_scores", "render_block", "search", "tokenize"]
