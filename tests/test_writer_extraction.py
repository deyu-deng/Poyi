"""抽取器 ＋ 写入器：抽取失败 / 抽歪时闸门的行为。

三条边界：

* 抽取器抛错 ⇒ 该条不落库、理由进 failures，其余条照常入池（一条烂不掉整批）；
* 抽歪（结构不合格）⇒ 整条丢掉，不能污染候选池；
* 抽歪但结构合格（没实体 / 类目是兜底 note）⇒ 打 needs_review 进候选池，闸门永不放它静默。
"""
from __future__ import annotations

import pytest
from conftest import db, extractors, gate, seed_event

from plugin.writer import PoyiWriter, WriteRequest

CAT = "decision"


class BoomExtractor:
    name = "boom"
    version = 1

    def extract(self, text, *, source, kind, ts, session_id=""):
        raise RuntimeError("模型挂了")


class EmptyExtractor:
    """结构合格但抽歪：只吐一句没有实体、类目兜底的话。"""

    name = "empty"
    version = 1

    def extract(self, text, *, source, kind, ts, session_id=""):
        return extractors.Extraction(
            drafts=[extractors.EventDraft(text="这句抽取结果没有实体，但结构是合格的。", kind="note")],
            notes="抽不出东西",
        )


def test_extractor_failure_writes_nothing_but_keeps_batch(store):
    writer = PoyiWriter(store, extractor=BoomExtractor(), lock_timeout=5.0)
    outcome = writer.write([
        WriteRequest(text="决定：这条会抽失败。", source="tool", kind=CAT),
        WriteRequest(text="决定：这条也得崩。", source="tool", kind=CAT),
    ])

    assert outcome.inserted == [] and outcome.candidate_count == 0
    assert len(outcome.failures) == 2
    assert "模型挂了" in outcome.failures[0]["reason"]
    assert outcome.ok is False
    with store.session() as conn:
        assert db.list_candidates(conn) == [], "抽取失败的条目一条都不能进候选池"


def test_default_rule_extractor_is_model_free_and_lands_candidates(store):
    writer = PoyiWriter(store, lock_timeout=5.0)
    outcome = writer.write_one(
        "决定：把 Plobi 的记忆底座换成 SQLite，理由是检索要能走 SQL。"
        "计划：下周补 event/entity 三表的迁移脚本。",
        source="session", kind=CAT, session_id="s-1",
    )

    assert outcome.extractor == "rule", "缺省必须是无模型的规则抽取器"
    assert outcome.inserted and outcome.candidate_count == len(outcome.inserted)
    with store.session() as conn:
        rows = db.list_candidates(conn, limit=50)
    assert rows, "抽取产出必须落在候选池"
    assert {r["status"] for r in rows} == {db.CANDIDATE}, "抽取产出不许直接进正式库"
    assert all(r["source"] == "session" for r in rows), "来源由写入器盖章"
    names = set()
    for r in rows:
        with store.session() as conn:
            names |= {e["name"].casefold() for e in db.entities_of_event(conn, r["id"])}
    assert "plobi" in names or "sqlite" in names, "规则抽取器至少要认出拉丁专名"


def test_schema_violation_is_dropped_not_pooled(store):
    writer = PoyiWriter(store, lock_timeout=5.0)
    outcome = writer.write_one("好", source="tool", kind="这不是一个合法类目")

    assert outcome.inserted == []
    assert outcome.dropped, "结构不合格必须丢在门口"
    with store.session() as conn:
        assert db.list_candidates(conn) == []


def test_flagged_extraction_pools_but_gate_refuses_silent(store, ledger):
    writer = PoyiWriter(store, extractor=EmptyExtractor(), lock_timeout=5.0)
    outcome = writer.write([WriteRequest(text="这句抽取结果没有实体，但结构是合格的。" + str(i), source="tool", kind="note") for i in range(2)])

    assert outcome.inserted, "结构合格就该进候选池"
    assert outcome.flagged, "抽歪必须留痕"

    # 攒满慢晋升 + 立好政策，抽歪的批次照样过不去
    for i in range(gate.N_ADOPT):
        seed_event(store, event_id=f"evt_good{i}", text=f"决定：正常条目 {i}，实体齐全。" * 2, kind=CAT)
        report = gate.promote(store, ledger)
        gate.approve(store, ledger, report.pending[0].pending_id)
    ledger.grant_policy("note")

    report = gate.promote(store, ledger)
    note_block = [b for b in report.blocked if b["category"] == "note"]
    assert note_block, "抽歪批次不许静默晋级"
    assert "needs-review" in note_block[0]["blockers"]
    assert "no-entities" in note_block[0]["quality_flags"]


def test_writer_refuses_second_process_while_lock_held(store):
    from plugin.lock import poyi_write_lock

    writer = PoyiWriter(store, lock_timeout=0.2)
    with poyi_write_lock(writer.lock_path, timeout=2.0):
        with pytest.raises(Exception):
            writer.write_one("决定：锁被别的进程占着，这条写不进去。" * 2, source="tool", kind=CAT)
    with store.session() as conn:
        assert db.list_candidates(conn) == []


# ---------------------------------------------------------------- 实体错抽
#
# 真实链路里 `还要过同意闸门` 被抽成 person `还要过`：旧判据「谓语前面 2-3 个汉字
# 就是人名」把动宾短语的主语位当成万能槽。新判据要求名字先「像名字」。
def test_object_verb_phrase_never_becomes_person():
    extraction = extractors.RuleExtractor().extract("还要过同意闸门才能升正式库。", kind=CAT)

    persons = [m.name for d in extraction.drafts for m in d.entities if m.type == "person"]
    assert persons == [], f"动宾短语不许进 person：{persons}"
    assert extractors.person_name("还要过") is None


def test_person_needs_name_shape_and_speech_context():
    extraction = extractors.RuleExtractor().extract(
        "张伟说候选池要走慢晋升闸门，李老师认为先跑测试。", kind=CAT)

    persons = {m.name for d in extraction.drafts for m in d.entities if m.type == "person"}
    assert {"张伟", "李老师"} <= persons, f"像人名的要认出来：{persons}"
    for bad in ("还要过", "同意闸门", "候选池", "负责", "同意", "决定", "认为"):
        assert extractors.person_name(bad) is None, f"{bad} 不具人名形态"
