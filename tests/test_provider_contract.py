"""provider 契约：只读档、工具三件套、写入只进候选池。"""
from __future__ import annotations

import json
import logging

from conftest import db, seed_event

from plugin.provider import PoyiMemoryProvider

CAT = "decision"


def _provider(data_root):
    provider = PoyiMemoryProvider()
    provider.initialize("s-1", poyi_data_root=str(data_root))
    return provider


def test_declares_read_tier_only(data_root):
    provider = _provider(data_root)
    assert provider.basic_memory_access == "read", "Poyi 只声明只读，不抢宿主的写档"
    assert provider.name
    assert provider.is_available() is True


def test_unavailable_when_data_root_unusable(monkeypatch):
    """数据根解析不出来时要安静降级，不许把宿主启动带崩。"""

    def boom(*_a, **_kw):
        raise RuntimeError("数据根被删了")

    monkeypatch.setattr("plugin.provider.paths.resolve_data_root", boom)
    monkeypatch.setattr("plugin.provider.paths.candidate_data_root", lambda explicit=None: None)
    provider = PoyiMemoryProvider()
    provider.initialize("s-1")
    assert provider.is_available() is False
    assert provider.prefetch("任何问题") == ""
    payload = json.loads(provider.handle_tool_call("poyi_recall", {"query": "x"}))
    assert "error" in payload, "不可用时要报错，不许假装有记忆"


def test_tool_schemas_are_the_three_tools(data_root):
    provider = _provider(data_root)
    names = {s["name"] for s in provider.get_tool_schemas()}
    assert names == {"poyi_recall", "poyi_entity", "poyi_pending"}


def test_sync_turn_lands_in_candidate_pool_only(data_root):
    provider = _provider(data_root)
    provider.sync_turn(
        "我们决定把 Plobi 的记忆底座换成 SQLite。",
        "好的，那按 event / entity / event_entity 三表来设计。",
        session_id="s-1",
    )
    store = provider._store
    with store.session() as conn:
        rows = db.list_candidates(conn, limit=50)
        live = db.scan_events(conn, statuses=(db.ACTIVE,))
    assert rows, "一轮对话必须抽出候选"
    assert live == [], "没经过闸门的东西一条都不许进正式库"
    assert {r["source"] for r in rows} == {"turn"}


def test_on_memory_write_is_ignored_not_mirrored(data_root):
    provider = _provider(data_root)
    with provider._store.session() as conn:
        before = db.list_candidates(conn, limit=100)
    provider.on_memory_write("add", "profile", "宿主自己的记忆内容")
    with provider._store.session() as conn:
        after = db.list_candidates(conn, limit=100)
    assert len(after) == len(before), "只读档不许跟着宿主回写"


def test_recall_tool_returns_renderable_evidence(data_root):
    provider = _provider(data_root)
    seed_event(provider._store, event_id="e1", text="决定：记忆底座改用 SQLite。",
               kind=CAT, ts=1_700_000_000.0, status=db.ACTIVE, entities=["SQLite"])
    payload = json.loads(provider.handle_tool_call("poyi_recall", {"query": "SQLite"}))
    assert payload["count"] >= 1, "实体/词面命中要给结果"
    assert payload["hits"][0]["text"]

    unknown = json.loads(provider.handle_tool_call("nope", {}))
    assert "error" in unknown


def test_backup_paths_cover_both_dbs(data_root):
    provider = _provider(data_root)
    paths = provider.backup_paths()
    assert len(paths) == 2 and all(p.endswith(".db") for p in paths)


def test_available_before_initialize_when_data_root_resolves(data_root, monkeypatch):
    """宿主在 initialize 之前就用 is_available() 决定收不收本插件。

    那一步必须能过，否则插件被静默跳过、三个工具一个都挂不上；
    但此时库还没连，读路径仍要如实报「不可用」而不是空手返回。
    """
    monkeypatch.setattr(
        "plugin.provider.paths.resolve_data_root", lambda explicit=None: data_root
    )
    provider = PoyiMemoryProvider()
    assert provider.is_available() is True, "装配期必须可接纳，否则宿主直接跳过"
    payload = json.loads(provider.handle_tool_call("poyi_recall", {"query": "x"}))
    assert "error" in payload, "没 initialize 时不许读库，要如实报未就绪"
    assert provider.prefetch("任何问题") == ""

    provider.initialize("s-1", poyi_data_root=str(data_root))
    assert provider.is_available() is True
    assert json.loads(provider.handle_tool_call("poyi_pending", {}))["count"] >= 0


def test_declared_data_root_is_created_on_initialize(tmp_path, monkeypatch):
    """声明了数据根但目录还不存在时，initialize 要把它建出来。

    首次装插件时数据根目录一定不存在；若坚持「目录已存在才算可用」，插件永远接不上。
    声明即意图，建目录是 initialize 的活。
    """
    target = tmp_path / "poyi-data"
    monkeypatch.setattr(
        "plugin.provider.paths.candidate_data_root", lambda explicit=None: str(target)
    )
    monkeypatch.setattr(
        "plugin.provider.paths.resolve_data_root", lambda explicit=None: target if target.exists() else None
    )
    provider = PoyiMemoryProvider()
    assert provider.is_available() is True, "装配期按声明判定，不要求目录已存在"
    provider.initialize("s-1", poyi_data_root=str(target))
    assert target.is_dir(), "initialize 必须把声明的数据根建出来"
    assert (target / "poyi.db").exists()
    assert provider.is_available() is True


# ---------------------------------------------------------------- 读档消费
#
# 声明 `basic_memory_access = "read"` 却一次都没调 `read_basic_memory_snapshot`，
# 等于占了宿主的档位白拿权限。这里钉死：快照非空就必须真的进上下文，
# 快照取不到／为空／读崩时安静降级成空串，不报错不阻塞。
class _FakeSnapshot:
    def __init__(self, scopes):
        self._scopes = scopes

    def by_scope(self):
        return self._scopes


class _FakeContext:
    def __init__(self, snapshot=None, *, boom=False):
        self.snapshot = snapshot
        self.boom = boom
        self.calls = 0

    def read_basic_memory_snapshot(self):
        self.calls += 1
        if self.boom:
            raise RuntimeError("宿主快照读不出来")
        return self.snapshot


def test_basic_memory_snapshot_reaches_prefetch(data_root):
    provider = _provider(data_root)
    ctx = _FakeContext(_FakeSnapshot({"global": ["全局规矩：先给结论"], "user": ["偏好：用中文"]}))
    provider.basic_memory_context = ctx

    block = provider.prefetch("")

    assert ctx.calls == 1, "声明了 read 档就必须真读一次"
    assert "Poyi 基础记忆" in block
    assert "[global] 全局规矩：先给结论" in block
    assert "[user] 偏好：用中文" in block


def test_basic_memory_degrades_quietly(data_root, caplog):
    provider = _provider(data_root)

    # ① 宿主没挂上下文（档位不足 read）：不报错，只是没有这段。
    assert provider.basic_memory_context is None
    assert provider.prefetch("") == ""

    # ② 快照为空：空串，并且日志里留下痕迹。
    with caplog.at_level(logging.DEBUG):
        provider.basic_memory_context = _FakeContext(_FakeSnapshot({}))
        assert provider.prefetch("") == ""
    assert any("基础记忆" in rec.getMessage() for rec in caplog.records), "安静降级也要留痕"

    # ③ 读的时候抛错：吞掉、返回空串，不许把本轮对话带崩。
    caplog.clear()
    with caplog.at_level(logging.DEBUG):
        provider.basic_memory_context = _FakeContext(boom=True)
        assert provider.prefetch("任何问题") == ""
    assert any("基础记忆" in rec.getMessage() for rec in caplog.records)


def test_speaker_column_migrates_old_database_without_losing_rows(tmp_path):
    """老库（没有 speaker 列）打开后补列，既有记忆按「来源不明」照常可读。"""
    import sqlite3

    path = tmp_path / "old" / "poyi.db"
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.executescript(
        """
        CREATE TABLE event (
          id TEXT PRIMARY KEY, ts REAL NOT NULL, created_ts REAL NOT NULL,
          text TEXT NOT NULL, kind TEXT NOT NULL DEFAULT 'note',
          source TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'candidate',
          session_id TEXT NOT NULL DEFAULT '', content_sha TEXT NOT NULL DEFAULT '',
          meta TEXT NOT NULL DEFAULT '{}'
        );
        """
    )
    conn.execute(
        "INSERT INTO event (id, ts, created_ts, text, kind, source, status, content_sha)"
        " VALUES ('e_old', 1700000000.0, 1700000000.0, '老库里的一条记忆', 'note',"
        " 'turn', 'active', 'x')"
    )
    conn.commit()
    conn.close()

    provider = PoyiMemoryProvider()
    provider.initialize("s-1", poyi_data_root=str(path.parent))

    with db.Store(path).session() as session_conn:
        rows = db.scan_events(session_conn, statuses=[db.ACTIVE])
    assert [r["id"] for r in rows] == ["e_old"], "补列不许把老行弄丢"
    assert rows[0]["speaker"] == db.LEGACY_SPEAKER
