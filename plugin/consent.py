"""同意流水：只追加、可复算的账本。

闸门的「慢晋升」不是凭感觉，它靠这本账：

* 每次**人**（或人的政策授权）对写入表过态，就追加一条 ``adopted`` / ``rejected`` /
  ``edited``。
* ``streak()`` 从账尾往前数连续 ``adopted`` —— 这就是「连续 N 次一致接纳」的全部依据。
  一次 ``rejected`` 或 ``edited`` 进来，数到它就断，**归零不需要改任何计数变量**。
* 账本可以随时从头重算出同一个结论（追加式的好处）：不存在「计数器漂了」这种死账。
* 政策授权（``policy`` / ``policy_revoked``）也走同一本账，但**不参与 streak**——
  它是人对自己立过的规矩，不是一次表态。

库与记忆库分开（``consent.db``）：记忆库可以被别的东西重写、被 VACUUM 重排，
流水不行。旧契约里这条边界是对的，原样保留。
"""
from __future__ import annotations

import hashlib
import os
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Union

ACTIONS = ("adopted", "rejected", "edited", "policy", "policy_revoked")
#: 参与 streak／熔断统计的动作（政策不参与）。
JUDGEMENT_ACTIONS = ("adopted", "rejected", "edited")

DB_ENV = "PLOBI_CONSENT_DB"
DB_FILENAME = "consent.db"

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS consent_events (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  ts          REAL NOT NULL,
  target      TEXT NOT NULL DEFAULT '',
  category    TEXT NOT NULL DEFAULT '',
  content_sha TEXT NOT NULL DEFAULT '',
  action      TEXT NOT NULL,
  comment     TEXT NOT NULL DEFAULT '',
  context_ref TEXT NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_consent_category_ts ON consent_events(category, id DESC);
CREATE INDEX IF NOT EXISTS idx_consent_target ON consent_events(target, id DESC);

CREATE TABLE IF NOT EXISTS silence_traces (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  ts          REAL NOT NULL,
  category    TEXT NOT NULL DEFAULT '',
  target      TEXT NOT NULL DEFAULT '',
  reason      TEXT NOT NULL DEFAULT '',
  action      TEXT NOT NULL DEFAULT 'adopted',
  context_ref TEXT NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_trace_category ON silence_traces(category, id DESC);
"""


def default_path(store_path: Union[str, Path, None]) -> Path:
    """流水库默认落在记忆库旁边；``PLOBI_CONSENT_DB`` 可覆盖（宿主对账用同一变量）。"""
    override = os.environ.get(DB_ENV, "").strip()
    if override:
        return Path(os.path.expanduser(override))
    if store_path is None:
        raise ValueError("必须给出 store_path 或设置 PLOBI_CONSENT_DB")
    return Path(store_path).parent / DB_FILENAME


def sha_content(text: str) -> str:
    return hashlib.sha256(str(text or "").encode("utf-8")).hexdigest()


class ConsentLedger:
    """追加式账本。**没有 update、没有 delete**——写错了就再追加一条。"""

    def __init__(self, path: Union[str, Path]) -> None:
        self.path = Path(path)

    # -- 基础 -------------------------------------------------------------

    def _connect(self) -> sqlite3.Connection:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(self.path), timeout=5.0)
        conn.row_factory = sqlite3.Row
        conn.executescript(SCHEMA_SQL)
        conn.commit()
        return conn

    def initialize(self) -> "ConsentLedger":
        self._connect().close()
        return self

    # -- 写 ---------------------------------------------------------------

    def record(
        self,
        target: str,
        category: str,
        action: str,
        *,
        content_sha: str = "",
        comment: str = "",
        context_ref: str = "",
        ts: Optional[float] = None,
    ) -> Dict[str, Any]:
        """追加一条表态。``action`` 只认 :data:`ACTIONS` 里的词。"""
        if action not in ACTIONS:
            raise ValueError(f"未知动作 {action!r}（可用：{ACTIONS}）")
        when = float(ts if ts is not None else time.time())
        conn = self._connect()
        try:
            cur = conn.execute(
                "INSERT INTO consent_events (ts, target, category, content_sha, action,"
                " comment, context_ref) VALUES (?,?,?,?,?,?,?)",
                (when, str(target or ""), str(category or ""), str(content_sha or ""),
                 action, str(comment or ""), str(context_ref or "")),
            )
            conn.commit()
            return {"id": int(cur.lastrowid), "ts": when, "target": str(target or ""),
                    "category": str(category or ""), "action": action,
                    "comment": str(comment or ""), "context_ref": str(context_ref or "")}
        finally:
            conn.close()

    def record_batch(
        self,
        targets: Sequence[Dict[str, Any]],
        action: str,
        *,
        pending_id: str = "",
        comment: str = "",
        ts: Optional[float] = None,
    ) -> List[Dict[str, Any]]:
        """一批一起表态。``targets`` 是 ``[{"target":..., "category":..., "content_sha":...}]``。

        逐条追加（不是一条汇总）：重算时「这一档被表过几次态」才不会丢。
        """
        out = []
        for item in targets:
            out.append(self.record(
                str(item.get("target") or ""),
                str(item.get("category") or ""),
                action,
                content_sha=str(item.get("content_sha") or ""),
                comment=comment,
                context_ref=str(pending_id or ""),
                ts=ts,
            ))
        return out

    def record_silence(
        self,
        category: str,
        target: str,
        reason: str,
        *,
        action: str = "adopted",
        context_ref: str = "",
        ts: Optional[float] = None,
    ) -> Dict[str, Any]:
        """记一条「这次没问人，为什么敢不问」。闸门静默晋级时必须留痕。"""
        when = float(ts if ts is not None else time.time())
        conn = self._connect()
        try:
            cur = conn.execute(
                "INSERT INTO silence_traces (ts, category, target, reason, action, context_ref)"
                " VALUES (?,?,?,?,?,?)",
                (when, str(category or ""), str(target or ""), str(reason or ""),
                 str(action or "adopted"), str(context_ref or "")),
            )
            conn.commit()
            return {"id": int(cur.lastrowid), "ts": when, "category": category,
                    "target": target, "reason": reason, "action": action,
                    "context_ref": str(context_ref or "")}
        finally:
            conn.close()

    def grant_policy(self, category: str, note: str = "", *, ts: Optional[float] = None) -> Dict[str, Any]:
        """人对某一档立规矩：允许在满足慢晋升条件时静默。**只能由人调用。**"""
        return self.record(f"policy:{category}", category, "policy", comment=note, ts=ts)

    def revoke_policy(self, category: str, note: str = "", *, ts: Optional[float] = None) -> Dict[str, Any]:
        return self.record(f"policy:{category}", category, "policy_revoked", comment=note, ts=ts)

    # -- 读 ---------------------------------------------------------------

    def recent(
        self,
        limit: int = 50,
        *,
        category: Optional[str] = None,
        action: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        sql = "SELECT * FROM consent_events WHERE 1=1"
        args: List[Any] = []
        if category:
            sql += " AND category = ?"
            args.append(str(category))
        if action:
            sql += " AND action = ?"
            args.append(str(action))
        sql += " ORDER BY id DESC LIMIT ?"
        args.append(max(1, int(limit)))
        conn = self._connect()
        try:
            return [dict(r) for r in conn.execute(sql, args).fetchall()]
        finally:
            conn.close()

    def trail(self, pending_id: str) -> List[Dict[str, Any]]:
        """某个待批批次被处理过的痕迹（追加序）。"""
        conn = self._connect()
        try:
            rows = conn.execute(
                "SELECT * FROM consent_events WHERE context_ref = ? ORDER BY id ASC",
                (str(pending_id),),
            ).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def summary(self) -> Dict[str, Dict[str, int]]:
        conn = self._connect()
        try:
            rows = conn.execute(
                "SELECT category, action, COUNT(*) AS n FROM consent_events"
                " GROUP BY category, action ORDER BY category"
            ).fetchall()
        finally:
            conn.close()
        out: Dict[str, Dict[str, int]] = {}
        for row in rows:
            out.setdefault(str(row["category"]), {})[str(row["action"])] = int(row["n"])
        return out

    def streak(self, category: str, *, lookback: int = 500) -> int:
        """账尾往前数连续 ``adopted``。遇到 ``rejected``／``edited`` 立即停（归零）。"""
        conn = self._connect()
        try:
            rows = conn.execute(
                "SELECT action FROM consent_events WHERE category = ?"
                " AND action IN ('adopted','rejected','edited') ORDER BY id DESC LIMIT ?",
                (str(category or ""), max(1, int(lookback))),
            ).fetchall()
        finally:
            conn.close()
        count = 0
        for row in rows:
            if str(row["action"]) != "adopted":
                break
            count += 1
        return count

    def judgement_counts_since(self, since_ts: float, *, category: Optional[str] = None) -> Dict[str, int]:
        """某时间点之后各类表态的条数（熔断用）。"""
        sql = ("SELECT action, COUNT(*) AS n FROM consent_events WHERE ts >= ?"
               " AND action IN ('adopted','rejected','edited')")
        args: List[Any] = [float(since_ts)]
        if category:
            sql += " AND category = ?"
            args.append(str(category))
        sql += " GROUP BY action"
        conn = self._connect()
        try:
            rows = conn.execute(sql, args).fetchall()
        finally:
            conn.close()
        return {str(r["action"]): int(r["n"]) for r in rows}

    def policy_state(self, category: str) -> Dict[str, Any]:
        """某一档当前有没有有效政策：最后一次 ``policy`` 与 ``policy_revoked`` 谁更靠后。"""
        conn = self._connect()
        try:
            rows = conn.execute(
                "SELECT id, action, comment, ts FROM consent_events"
                " WHERE category = ? AND action IN ('policy','policy_revoked') ORDER BY id DESC LIMIT 1",
                (str(category or ""),),
            ).fetchall()
        finally:
            conn.close()
        if not rows:
            return {"active": False, "since": None, "note": ""}
        row = rows[0]
        return {
            "active": str(row["action"]) == "policy",
            "since": float(row["ts"]),
            "note": str(row["comment"] or ""),
        }

    def traces(self, limit: int = 50) -> List[Dict[str, Any]]:
        conn = self._connect()
        try:
            rows = conn.execute(
                "SELECT * FROM silence_traces ORDER BY id DESC LIMIT ?", (max(1, int(limit)),)
            ).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()


__all__ = [
    "ACTIONS", "ConsentLedger", "DB_ENV", "DB_FILENAME", "JUDGEMENT_ACTIONS", "SCHEMA_SQL",
    "default_path", "sha_content",
]
