"""闸门：候选池 → 正式库的唯一一条路。

抽取器可以乱抽，因为它的产出根本进不了正式库——``writer`` 只会写 ``candidate``。
把候选变成 ``active`` 的只有这个模块。判定顺序是**定死**的，顺序一变安全语义就变：

1. **硬下限类别**（``persona`` / ``diary``：关于「我这个人」和日记）——永不自动。
2. **熔断**——窗口期内该类被驳回／改写累计 ≥ ``K_REJECT``，整档交回人。
   人在反复纠同一类东西，说明抽取器此刻在该类上不可信，这时静默晋级等于放大错误。
3. **抽取质量告警**（``needs_review``：没抽到实体、类别掉进兜底、正文缺失或超长）——
   必须人看；这一档**不计入也不打断**慢晋升（不采纳、不否决，人说了才算）。
4. **慢晋升**——同类连续 ``N_ADOPT`` 次一致接纳才够资格。一次 ``rejected``/``edited``
   即断（归零由追加式流水本身保证，不靠任何可变计数器）。
5. **静默政策**——人对该类明确说过「以后这类可以不问我」。没有这条，前面全绿也不许静默。
6. 五条全过才静默晋级，并在 ``silence_traces`` 留一条「为什么敢不问」。

一次驳回即归零：驳回是**整批**死（不做部分采纳），流水追加 ``rejected``，``streak`` 当场断。
被驳回的事件不删行、只标 ``rejected``：同一内容重放会撞唯一键，不会「驳回→又冒出来→又驳回」。
"""
from __future__ import annotations

import hashlib
import logging
import sqlite3
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

from . import db
from .consent import ConsentLedger, sha_content

logger = logging.getLogger(__name__)

N_ADOPT = 5
K_REJECT = 3
WINDOW_DAYS = 7
#: 关于「我这个人」与日记：抽得再准也不许自己升，必须人看过。
NEVER_AUTO_CATEGORIES: Tuple[str, ...] = ("persona", "diary")


@dataclass(frozen=True)
class Verdict:
    silent: bool
    reason: str
    category: str
    streak: int = 0
    rejections: int = 0
    policy: bool = False
    blockers: Tuple[str, ...] = ()

    def as_dict(self) -> Dict[str, Any]:
        return {"silent": self.silent, "reason": self.reason, "category": self.category,
                "streak": self.streak, "rejections": self.rejections,
                "policy": self.policy, "blockers": list(self.blockers)}


@dataclass
class PendingBatch:
    """一批等人决定的候选。``pending_id`` 由内容算出，不落状态列也能对上。"""

    pending_id: str
    category: str
    event_ids: List[str]
    verdict: Verdict

    def as_dict(self) -> Dict[str, Any]:
        return {"pending_id": self.pending_id, "category": self.category,
                "event_count": len(self.event_ids), "event_ids": list(self.event_ids),
                "reason": self.verdict.reason, "streak": self.verdict.streak,
                "rejections": self.verdict.rejections,
                "blockers": list(self.verdict.blockers)}


@dataclass
class PromotionReport:
    evaluated: int = 0
    promoted: List[str] = field(default_factory=list)
    pending: List[PendingBatch] = field(default_factory=list)
    blocked: List[Dict[str, Any]] = field(default_factory=list)
    traces: List[Dict[str, Any]] = field(default_factory=list)

    def as_dict(self) -> Dict[str, Any]:
        return {"evaluated": self.evaluated, "promoted": list(self.promoted),
                "pending": [b.as_dict() for b in self.pending],
                "blocked": list(self.blocked), "traces": list(self.traces)}


def pending_id_for(category: str, event_ids: Sequence[str]) -> str:
    """批次指纹：同类 ＋ 同一组事件 ⇒ 同 id。可复算，故重算即可校验，不需要状态列。"""
    joined = ",".join(sorted(str(e) for e in event_ids))
    return "pnd_" + hashlib.sha256(f"{category}\x00{joined}".encode("utf-8")).hexdigest()[:12]


# ---------------------------------------------------------------- 判定


def evaluate(
    ledger: ConsentLedger,
    category: str,
    *,
    needs_review: bool = False,
    now: Optional[float] = None,
) -> Verdict:
    """给一批同类候选出结论。纯读流水，不改任何东西（可安全用于预演）。"""
    current = float(now if now is not None else time.time())
    cat = str(category or "note")

    if cat in NEVER_AUTO_CATEGORIES:
        return Verdict(False, f"硬下限类别 {cat!r} 永不自动", cat, blockers=("hard-floor",))

    counts = ledger.judgement_counts_since(current - WINDOW_DAYS * 86400, category=cat)
    rejections = int(counts.get("rejected", 0)) + int(counts.get("edited", 0))
    if rejections >= K_REJECT:
        return Verdict(
            False,
            f"熔断：{WINDOW_DAYS} 天内 {cat!r} 被驳回/改写 {rejections} 次（≥{K_REJECT}），交回人",
            cat, rejections=rejections, blockers=("breaker",))

    streak = ledger.streak(cat)

    if needs_review:
        return Verdict(
            False,
            f"抽取质量告警，必须人看（{cat!r} 当前 streak={streak}，本次不计入）",
            cat, streak=streak, rejections=rejections, blockers=("needs-review",))

    if streak < N_ADOPT:
        return Verdict(False, f"慢晋升未满：{cat!r} 连续一致接纳 {streak}/{N_ADOPT}",
                       cat, streak=streak, rejections=rejections, blockers=("slow-promotion",))

    if not ledger.policy_state(cat).get("active"):
        return Verdict(
            False, f"慢晋升已满（{streak}），但 {cat!r} 未获静默政策授权，仍需人批",
            cat, streak=streak, rejections=rejections, blockers=("no-policy",))

    return Verdict(True, f"慢晋升已满（{streak}≥{N_ADOPT}）且持有静默政策，静默晋级",
                   cat, streak=streak, rejections=rejections, policy=True)


# ---------------------------------------------------------------- 批次


def _meta(row: Dict[str, Any]) -> Dict[str, Any]:
    return db.load_meta(row.get("meta"))


def _needs_review(rows: Sequence[Dict[str, Any]]) -> bool:
    return any(bool(_meta(r).get("needs_review")) for r in rows)


def _entity_ids(conn: sqlite3.Connection, event_ids: Sequence[str]) -> List[str]:
    ids = [str(e) for e in event_ids]
    if not ids:
        return []
    marks = ",".join("?" for _ in ids)
    rows = conn.execute(
        f"SELECT DISTINCT entity_id FROM event_entity WHERE event_id IN ({marks})", ids
    ).fetchall()
    return [str(r[0]) for r in rows]


def _load_candidates(store: db.Store, limit: int) -> List[Dict[str, Any]]:
    with store.session() as conn:
        return db.list_candidates(conn, limit=limit)


def _group(rows: Sequence[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    out: Dict[str, List[Dict[str, Any]]] = {}
    for row in rows:
        out.setdefault(str(row.get("kind") or "note"), []).append(row)
    return out


def pending_batches(
    store: db.Store,
    ledger: ConsentLedger,
    *,
    limit: int = 200,
    now: Optional[float] = None,
) -> List[PendingBatch]:
    """当前所有「等人批」的批次。与 :func:`promote` 同一套判定，不会出现两种说法。"""
    out: List[PendingBatch] = []
    for category, rows in _group(_load_candidates(store, limit)).items():
        ids = [str(r["id"]) for r in rows]
        verdict = evaluate(ledger, category, needs_review=_needs_review(rows), now=now)
        if verdict.silent:
            continue
        out.append(PendingBatch(pending_id_for(category, ids), category, ids, verdict))
    return out


def _activate(store: db.Store, event_ids: Sequence[str]) -> int:
    """先记实体、再翻状态：``set_event_status`` 会把边一起翻，顺序反了就找不回候选实体。"""
    with store.transaction() as conn:
        ents = _entity_ids(conn, event_ids)
        moved = db.set_event_status(conn, event_ids, db.ACTIVE)
        db.activate_entities(conn, ents)
    return int(moved)


def _reject(store: db.Store, event_ids: Sequence[str]) -> int:
    with store.transaction() as conn:
        ents = _entity_ids(conn, event_ids)
        killed = db.set_event_status(conn, event_ids, db.REJECTED)
        # 只把「没有正式事件支撑」的候选实体标死，正式实体不受牵连
        if ents:
            marks = ",".join("?" for _ in ents)
            rows = conn.execute(
                "SELECT DISTINCT entity_id FROM event_entity"
                f" WHERE entity_id IN ({marks}) AND status = ?", [*ents, db.ACTIVE]
            ).fetchall()
            keep = {str(r[0]) for r in rows}
            dead = [e for e in ents if e not in keep]
            if dead:
                marks = ",".join("?" for _ in dead)
                conn.execute(
                    f"UPDATE entity SET status = ? WHERE id IN ({marks}) AND status = ?",
                    [db.REJECTED, *dead, db.CANDIDATE])
    return int(killed)


# ---------------------------------------------------------------- 晋升


def promote(
    store: db.Store,
    ledger: ConsentLedger,
    *,
    limit: int = 200,
    now: Optional[float] = None,
    reviewer: str = "slow-promotion",
) -> PromotionReport:
    """跑一遍闸门：够格的静默晋级，不够的挂成待批。"""
    current = float(now if now is not None else time.time())
    rows = _load_candidates(store, limit)
    report = PromotionReport(evaluated=len(rows))
    if not rows:
        return report

    for category, items in _group(rows).items():
        ids = [str(r["id"]) for r in items]
        pending_id = pending_id_for(category, ids)
        verdict = evaluate(ledger, category, needs_review=_needs_review(items), now=current)
        if not verdict.silent:
            report.pending.append(PendingBatch(pending_id, category, ids, verdict))
            report.blocked.append({
                "category": category, "event_ids": ids, "pending_id": pending_id,
                "reason": verdict.reason, "blockers": list(verdict.blockers),
                "quality_flags": sorted({f for r in items for f in (_meta(r).get("flags") or [])}),
            })
            continue
        moved = _activate(store, ids)
        report.promoted.extend(ids)
        ledger.record_batch(
            [{"target": str(r["id"]), "category": category,
              "content_sha": sha_content(str(r.get("text") or "")),
              "comment": ""} for r in items],
            "adopted", pending_id=pending_id, comment=f"静默晋级（{reviewer}）", ts=current)
        report.traces.append(ledger.record_silence(
            category, pending_id, verdict.reason, action="adopted",
            context_ref=f"promote:{reviewer}", ts=current))
        logger.info("静默晋级 %s 条（%s，moved=%s）", len(ids), category, moved)
    return report


def _resolve_pending(
    store: db.Store, pending_id: str, limit: int = 500
) -> Tuple[str, List[Dict[str, Any]]]:
    for category, rows in _group(_load_candidates(store, limit)).items():
        if pending_id_for(category, [str(r["id"]) for r in rows]) == pending_id:
            return category, rows
    return "", []


def approve(
    store: db.Store,
    ledger: ConsentLedger,
    pending_id: str,
    *,
    comment: str = "",
    reviewer: str = "human",
    now: Optional[float] = None,
) -> PromotionReport:
    """人批了整批：全晋级，流水追加 ``adopted``（整批不动就不批，避免半批入账）。"""
    current = float(now if now is not None else time.time())
    category, rows = _resolve_pending(store, pending_id)
    if not rows:
        raise LookupError(f"待批批次不存在或已被处理：{pending_id}")
    ids = [str(r["id"]) for r in rows]
    _activate(store, ids)
    ledger.record_batch(
        [{"target": str(r["id"]), "category": category,
          "content_sha": sha_content(str(r.get("text") or "")), "comment": ""} for r in rows],
        "adopted", pending_id=pending_id, comment=comment or f"人工批准（{reviewer}）", ts=current)
    return PromotionReport(evaluated=len(ids), promoted=ids)


def reject(
    store: db.Store,
    ledger: ConsentLedger,
    pending_id: str,
    *,
    comment: str = "",
    reviewer: str = "human",
    now: Optional[float] = None,
) -> PromotionReport:
    """人驳了整批：整批死，``streak`` 归零（追加一条 ``rejected`` 即可，无需改计数器）。"""
    current = float(now if now is not None else time.time())
    category, rows = _resolve_pending(store, pending_id)
    if not rows:
        raise LookupError(f"待批批次不存在或已被处理：{pending_id}")
    ids = [str(r["id"]) for r in rows]
    _reject(store, ids)
    ledger.record_batch(
        [{"target": str(r["id"]), "category": category,
          "content_sha": sha_content(str(r.get("text") or "")), "comment": ""} for r in rows],
        "rejected", pending_id=pending_id, comment=comment or f"人工驳回（{reviewer}）", ts=current)
    return PromotionReport(evaluated=len(ids), blocked=[{
        "category": category, "pending_id": pending_id, "rejected": ids,
        "streak_after": ledger.streak(category)}])


def edit(
    store: db.Store,
    ledger: ConsentLedger,
    event_id: str,
    *,
    text: str,
    comment: str = "",
    reviewer: str = "human",
    now: Optional[float] = None,
) -> Dict[str, Any]:
    """人改写一条候选：记 ``edited``（同样断 streak），改完再走一遍正常晋升。"""
    current = float(now if now is not None else time.time())
    with store.transaction() as conn:
        row = conn.execute("SELECT * FROM event WHERE id = ?", (str(event_id),)).fetchone()
        if row is None:
            raise LookupError(f"事件不存在：{event_id}")
        event = dict(row)
        meta = db.load_meta(event.get("meta"))
        meta["edited_by"] = str(reviewer)
        meta["edited_ts"] = current
        conn.execute("UPDATE event SET text = ?, meta = ? WHERE id = ?",
                     (str(text), db.dump_meta(meta), str(event_id)))
    category = str(event.get("kind") or "note")
    ledger.record(str(event_id), category, "edited",
                  content_sha=sha_content(str(event.get("text") or "")),
                  comment=comment or f"人工改写（{reviewer}）", context_ref=f"edit:{reviewer}",
                  ts=current)
    return {"event_id": str(event_id), "streak_after": ledger.streak(category)}


__all__ = [
    "K_REJECT", "N_ADOPT", "NEVER_AUTO_CATEGORIES", "PendingBatch", "PromotionReport",
    "Verdict", "WINDOW_DAYS", "approve", "edit", "evaluate", "pending_batches",
    "pending_id_for", "promote", "reject",
]
