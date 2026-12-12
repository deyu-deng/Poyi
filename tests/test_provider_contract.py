"""provider 契约：只读档、工具三件套、写入只进候选池。"""
from __future__ import annotations

import json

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
