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


# ---------------------------------------------------------------- 助手回声
#
# 真实链路里的翻车现场：问「候选池怎么升到正式库」，助手自己回的
# 「候选池 → 慢晋升闸门 → 正式库」拿 2.15 分排第一，用户亲口说的那条只有 1.18。
# 回声不是记忆——它是模型上一轮的话，跟用户的原话比，证据强度天然低一档。
ECHO_QUERY = "候选池怎么升到正式库"


def _seed_echo_pair(store):
    seed_event(store, event_id="e_user_fact",
               text="候选池要升到正式库，得先过慢晋升闸门再过同意闸门，这是我的决定。",
               kind="decision", ts=NOW - 100, status=db.ACTIVE, speaker=db.SPEAKER_USER)
    seed_event(store, event_id="e_echo",
               text="候选池怎么升到正式库：候选池 → 慢晋升闸门 → 正式库。",
               kind="note", ts=NOW - 50, status=db.ACTIVE, speaker=db.SPEAKER_ASSISTANT)


def test_assistant_echo_hidden_from_recall_by_default(store):
    _seed_echo_pair(store)
    hits = retrieval.search(store, ECHO_QUERY, now=NOW)

    ids = [h["id"] for h in hits]
    assert "e_user_fact" in ids, "用户事实必须召回"
    assert "e_echo" not in ids, "助手回声默认不许进召回"


def test_assistant_echo_kept_in_store_not_dropped(store):
    _seed_echo_pair(store)
    with store.session() as conn:
        speakers = {row["speaker"] for row in db.scan_events(conn, statuses=[db.ACTIVE])}

    assert db.SPEAKER_ASSISTANT in speakers, "回声要如实留在库里，只是默认不召回"


def test_assistant_echo_recalled_on_request_but_downweighted(store):
    _seed_echo_pair(store)
    hits = retrieval.search(store, ECHO_QUERY, include_assistant=True, now=NOW)

    ids = [h["id"] for h in hits]
    assert set(ids) >= {"e_user_fact", "e_echo"}, "显式要求时要能取回回声"
    by_id = {h["id"]: h for h in hits}
    assert by_id["e_echo"]["speaker"] == db.SPEAKER_ASSISTANT
    assert ids.index("e_user_fact") < ids.index("e_echo"), "回声不许压过用户事实"
    assert by_id["e_user_fact"]["score"] > by_id["e_echo"]["score"]
    assert by_id["e_echo"]["score"] >= 0, "降权只到 0，不出负分"


def test_render_block_marks_echo(store):
    _seed_echo_pair(store)
    hits = retrieval.search(store, ECHO_QUERY, include_assistant=True, now=NOW)

    assert "[回声]" in retrieval.render_block(hits)
