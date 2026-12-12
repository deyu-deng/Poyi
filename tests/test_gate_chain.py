"""闸门：候选 → 晋升的全链路。

要守住的语义（旧契约里唯一不能丢的那部分）：

* 慢晋升：连续 5 次一致接纳才够格，且要有静默政策；
* 一次驳回即归零：驳回不看历史功劳；
* 硬下限类别（人格 / 日记）永不自动；
* 熔断：7 天内被驳 3 次就交回人；
* 同意流水追加式，结论随时可复算。
"""
from __future__ import annotations

import pytest
from conftest import db, gate, seed_event

CAT = "decision"


def _pending_id(report) -> str:
    assert report.pending, "本应挂成待批"
    return report.pending[0].pending_id


def _approve_one(store, ledger, *, event_id: str, category: str = CAT, ts: float = 0.0) -> str:
    """造一条候选 → 跑闸门 → 人批。返回批过的 pending_id。"""
    seed_event(store, event_id=event_id, text=f"{category} 内容 {event_id}" * 3, kind=category, ts=ts)
    report = gate.promote(store, ledger)
    pending_id = _pending_id(report)
    gate.approve(store, ledger, pending_id)
    return pending_id


def test_slow_promotion_needs_streak_then_policy(store, ledger):
    for i in range(gate.N_ADOPT):
        _approve_one(store, ledger, event_id=f"evt_s{i}")
    assert ledger.streak(CAT) >= gate.N_ADOPT

    # 有 streak 但没政策：仍然要人批
    seed_event(store, event_id="evt_no_policy", text="决定：把记忆底座换成 SQLite，理由见下。" * 2, kind=CAT)
    report = gate.promote(store, ledger)
    assert not report.promoted
    assert report.blocked[0]["blockers"] == ["no-policy"]

    # 人立规矩之后才允许静默
    ledger.grant_policy(CAT, note="这一档抽得稳，准了")
    report = gate.promote(store, ledger)
    assert report.promoted == ["evt_no_policy"]
    with store.session() as conn:
        assert db.fetch_events(conn, ["evt_no_policy"])[0]["status"] == db.ACTIVE


def test_one_rejection_resets_streak_to_zero(store, ledger):
    for i in range(gate.N_ADOPT):
        _approve_one(store, ledger, event_id=f"evt_ok{i}")
    ledger.grant_policy(CAT)
    assert ledger.streak(CAT) >= gate.N_ADOPT

    # 过闸门的批次里只要有一条告警，就必须人看，不静默
    seed_event(store, event_id="evt_flagged", text="决定：这条抽歪了，实体全没抓到。" * 2,
               kind=CAT, meta={"needs_review": True})
    report = gate.promote(store, ledger)
    assert report.blocked[0]["blockers"] == ["needs-review"]

    gate.reject(store, ledger, _pending_id(report), comment="抽歪了，别进正式库")
    assert ledger.streak(CAT) == 0, "一次驳回必须归零，不看历史功劳"

    # 归零之后，下一条正常候选重回慢晋升队列，不许静默
    seed_event(store, event_id="evt_after_reject", text="决定：重新攒 streak，这条正常。" * 2, kind=CAT)
    report = gate.promote(store, ledger)
    assert not report.promoted
    assert "slow-promotion" in report.blocked[0]["blockers"]


@pytest.mark.parametrize("category", gate.NEVER_AUTO_CATEGORIES)
def test_hard_floor_categories_never_auto(store, ledger, category):
    for i in range(gate.N_ADOPT + 2):
        _approve_one(store, ledger, event_id=f"evt_hf_{category}_{i}", category=category)
    ledger.grant_policy(category)
    seed_event(store, event_id=f"evt_hf_new_{category}", text="人格与日记类的写入必须永远人批。" * 2,
               kind=category)
    report = gate.promote(store, ledger)
    assert not report.promoted
    assert report.blocked[0]["blockers"] == ["hard-floor"]


def test_breaker_after_three_rejections_in_window(store, ledger):
    for i in range(gate.K_REJECT):
        seed_event(store, event_id=f"evt_bad{i}", text=f"抽歪的第 {i} 条，需要人驳回的候选。" * 2,
                   kind=CAT, meta={"needs_review": True})
        report = gate.promote(store, ledger)
        gate.reject(store, ledger, _pending_id(report), comment="驳回")

    seed_event(store, event_id="evt_after_breaker", text="熔断期间这条也不许静默晋级。" * 2, kind=CAT)
    report = gate.promote(store, ledger)
    assert report.blocked[0]["blockers"] == ["breaker"]


def test_rejected_batch_dies_and_never_resurrects(store, ledger):
    seed_event(store, event_id="evt_dead", text="这条会被驳回，之后不该再冒出来。" * 2, kind=CAT)
    report = gate.promote(store, ledger)
    gate.reject(store, ledger, _pending_id(report), comment="不要")

    with store.session() as conn:
        assert db.fetch_events(conn, ["evt_dead"])[0]["status"] in db.DEAD_STATUSES

    # 再跑一遍闸门：死掉的批次不再进候选，也不许因为重复 promote 复活
    again = gate.promote(store, ledger)
    assert "evt_dead" not in again.promoted
    assert all("evt_dead" not in b.event_ids for b in again.pending)


def test_consent_trail_is_append_only_and_recomputable(store, ledger):
    for i in range(gate.N_ADOPT):
        _approve_one(store, ledger, event_id=f"evt_trail{i}")
    ledger.grant_policy(CAT)

    trail = ledger.recent(200, category=CAT)
    assert [row["action"] for row in trail].count("adopted") >= gate.N_ADOPT
    assert trail[0]["action"] == "policy", "流水新条在前，最新一条是人立的规矩"

    # 结论完全由流水重算：只读 evaluate 不该改任何东西
    before = len(ledger.recent(500, category=CAT))
    verdict = gate.evaluate(ledger, CAT)
    assert verdict.silent is True
    assert len(ledger.recent(500, category=CAT)) == before, "预演不许追加流水"
