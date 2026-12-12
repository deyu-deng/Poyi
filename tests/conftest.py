"""Poyi 测试脚手架：把仓库根挂进 sys.path，并提供一份临时数据根。

每个用例一套独立的 `poyi.db` / `consent.db` / `lock`，互不干扰；跑完即丢，
不碰 `/Users/ciel/Projects/Poyi` 里的真实数据根。
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from plugin import consent, db, extractors, gate, retrieval  # noqa: E402
from plugin.writer import PoyiWriter  # noqa: E402


@pytest.fixture()
def data_root(tmp_path: Path) -> Path:
    root = tmp_path / "poyi-root"
    root.mkdir()
    return root


@pytest.fixture()
def store(data_root: Path) -> db.Store:
    return db.Store(data_root / "poyi.db").initialize()


@pytest.fixture()
def ledger(data_root: Path) -> consent.ConsentLedger:
    return consent.ConsentLedger(data_root / "consent.db").initialize()


@pytest.fixture()
def writer(store: db.Store) -> PoyiWriter:
    return PoyiWriter(store, lock_timeout=5.0)


def seed_event(store: db.Store, *, event_id: str, text: str, kind: str = "note",
               ts: float = 1_700_000_000.0, status: str = db.CANDIDATE,
               entities: Any = (), meta: Dict[str, Any] | None = None,
               speaker: str = db.SPEAKER_USER) -> str:
    """直接往库里塞一条事件（可带实体），绕过抽取器，供检索/闸门用例造数据。"""
    with store.transaction() as conn:
        db.insert_event(conn, event_id=event_id, text=text, kind=kind, source="test",
                        ts=ts, meta=meta or {}, speaker=speaker)
        for name in entities:
            entity_id, _ = db.upsert_entity(conn, name=name, type_="thing", source="test", ts=ts)
            db.link_event_entity(conn, event_id=event_id, entity_id=entity_id,
                                 role="about", ts=ts)
        # 状态最后翻：边跟着事件走，实体行另翻一次——和闸门 promote 的顺序保持一致。
        db.set_event_status(conn, [event_id], status)
        if status == db.ACTIVE and entities:
            ids = [str(e["id"]) for e in db.entities_of_event(conn, event_id)]
            db.activate_entities(conn, ids)
    return event_id


__all__ = ["REPO_ROOT", "consent", "db", "extractors", "gate", "retrieval", "seed_event"]
