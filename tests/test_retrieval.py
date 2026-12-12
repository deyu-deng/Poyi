"""检索：SQL 精确定位 ＋ 一跳关联 ＋ BM25 兜底。

检索是 SAG 的正面战场，要保证：

* 实体命中优先，一跳关联能把共享实体的事件捞回来（权重更低，标注清楚）；
* 实体没命中时 BM25 兜底，不许静默返回空；
* 候选默认不出现（没晋升的东西不能当记忆用）；
* 被取代的历史状态默认隐藏，显式要求时才带「背景」标记返回；
* 结论可读：render_block 要标出背景与依据。
"""
from __future__ import annotations

from conftest import db, retrieval, seed_event

NOW = 1_700_000_000.0


def _seed(store):
    seed_event(store, event_id="e_plobi", text="Plobi 的记忆底座换成 SQLite，走 SAG 检索。",
               kind="decision", ts=NOW - 100, status=db.ACTIVE, entities=["Plobi", "SQLite"])
    seed_event(store, event_id="e_sqlite", text="SQLite 的三表结构定稿：event / entity / event_entity。",
               kind="decision", ts=NOW - 200, status=db.ACTIVE, entities=["SQLite"])
    seed_event(store, event_id="e_old", text="旧方案：记忆底座用 Vault 双根目录。",
               kind="decision", ts=NOW - 9000, status=db.SUPERSEDED, entities=["Plobi", "Vault"])
    seed_event(store, event_id="e_pending", text="Plobi 打算加个 Loom 检索面。",
               kind="plan", ts=NOW - 50, status=db.CANDIDATE, entities=["Plobi", "Loom"])
    seed_event(store, event_id="e_bm25", text="偏好：回答里先给结论，再给依据。",
               kind="preference", ts=NOW - 30, status=db.ACTIVE, entities=[])


def test_entity_hit_and_one_hop_expansion(store):
    _seed(store)
    hits = retrieval.search(store, entities=["Plobi"], now=NOW)

    ids = [h["id"] for h in hits]
    assert "e_plobi" in ids, "实体直击必须命中"
    assert "e_sqlite" in ids, "共享实体 SQLite 的一跳关联必须捞回来"
    by_id = {h["id"]: h for h in hits}
    assert by_id["e_plobi"]["score"] > by_id["e_sqlite"]["score"], "直击权重高于一跳"
    assert any("一跳" in w for w in by_id["e_sqlite"]["why"])


def test_candidates_are_not_memory_until_promoted(store):
    _seed(store)
    hits = retrieval.search(store, entities=["Plobi"], now=NOW)
    assert "e_pending" not in [h["id"] for h in hits]

    loose = retrieval.search(store, query="Loom", now=NOW)
    assert "e_pending" not in [h["id"] for h in loose]


def test_background_hidden_by_default(store):
    _seed(store)
    default_hits = retrieval.search(store, entities=["Plobi"], now=NOW)
    assert "e_old" not in [h["id"] for h in default_hits], "被取代的历史状态默认不出现"

    with_bg = retrieval.search(store, entities=["Plobi"], include_background=True, now=NOW)
    old = next(h for h in with_bg if h["id"] == "e_old")
    assert old["is_background"] is True, "显式要历史时必须标注它是背景"


def test_bm25_fallback_when_no_entity_matches(store):
    _seed(store)
    hits = retrieval.search(store, query="结论 依据", now=NOW)
    assert hits, "实体没命中时 BM25 必须兜底"
    assert hits[0]["id"] == "e_bm25"
    assert any("BM25" in w or "词面" in w for w in hits[0]["why"])


def test_about_entity_reports_status_and_events(store):
    _seed(store)
    payload = retrieval.about_entity(store, "plobi")

    assert payload["entity"]["name"].casefold() == "plobi"
    assert payload["entity"]["status"] == db.ACTIVE
    assert len(payload["events"]) >= 1


def test_render_block_marks_background_and_stays_short(store):
    _seed(store)
    hits = retrieval.search(store, entities=["Plobi"], include_background=True, now=NOW)
    block = retrieval.render_block(hits, max_chars=400)

    assert "[背景]" in block
    assert len(block) <= 420
    assert "Plobi" in block
