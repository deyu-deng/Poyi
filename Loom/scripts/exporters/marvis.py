"""Marvis 导出器 —— 从 data.db SQLite 读取。

平台差异藏在文件内：
- Win：`%APPDATA%/Tencent/Marvis/User/*/database/data.db`
- Mac：`~/Library/Application Support/com.tencent.mac.marvis/MarvisData/User/*/database/data.db`

Mac 端走富字段分支（message_seq/event_seq_anchor/tool_call_id/response_id/tool_name 透传，
token_usage.by_model 挂到会话级 model 列表），与上一版 Mac 管线字段对齐。
"""

import sqlite3
import glob
import os
from pathlib import Path
from collections import defaultdict
from typing import List, Dict, Any

from .base import BaseExporter, _text


class MarvisExporter(BaseExporter):
    name = "marvis"
    display_name = "Marvis (桌面 AI 助手)"

    def __init__(self, looM_root: Path):
        super().__init__(looM_root)
        if self.is_mac:
            self.db_glob = str(
                Path.home() / "Library" / "Application Support"
                / "com.tencent.mac.marvis" / "MarvisData" / "User"
                / "*" / "database" / "data.db"
            )
        else:
            appdata = os.environ.get("APPDATA")
            if appdata:
                self.appdata = Path(appdata)
                self.db_glob = str(
                    self.appdata / "Tencent" / "Marvis" / "User" / "*" / "database" / "data.db"
                )
            else:
                self.db_glob = ""

    def check_available(self) -> bool:
        if not self.db_glob:
            return False
        dbs = glob.glob(self.db_glob)
        return any(os.path.getsize(p) > 100 * 1024 for p in dbs)

    def extract(self) -> List[Dict[str, Any]]:
        db_paths = glob.glob(self.db_glob)
        valid_dbs = [p for p in db_paths if os.path.getsize(p) > 100 * 1024]
        if not valid_dbs:
            return []
        all_results = []
        for db_path in valid_dbs:
            user_id = Path(db_path).parent.parent.name
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            try:
                convs = [dict(r) for r in conn.execute(
                    "SELECT * FROM conversations ORDER BY created_at"
                ).fetchall()]
            except sqlite3.OperationalError:
                conn.close()
                continue
            for conv in convs:
                conv_id = conv["conversation_id"]
                msgs = [dict(r) for r in conn.execute(
                    "SELECT * FROM messages WHERE conversation_id=? ORDER BY message_seq",
                    (conv_id,),
                ).fetchall()]
                if not msgs:
                    continue
                if self.is_mac:
                    session = self._extract_mac(conn, conv, conv_id, msgs, db_path)
                else:
                    session = self._extract_win(conv, conv_id, msgs)
                if session:
                    all_results.append(session)
                    print(f"  [Marvis] {session['title'][:40]}: {len(msgs)} msgs")
            conn.close()
        return all_results

    # ── Win 分支（保持原样，仅基础字段）─────────────────────
    def _extract_win(self, conv, conv_id, msgs) -> Dict[str, Any]:
        tool_count = sum(1 for m in msgs if m["tool_name"])
        return {
            "agent": "marvis",
            "session_id": conv_id,
            "user_id": conv.get("user_id", ""),
            "title": (conv.get("title") or ""),
            "started": conv.get("created_at"),
            "updated": conv.get("updated_at"),
            "messages": [
                {
                    "role": m["role"],
                    "content": m["content"] or "",
                    "time": m["created_at"],
                    "tool_name": m["tool_name"],
                    "tool_call_id": m["tool_call_id"],
                }
                for m in msgs
            ],
            "stats": {
                "message_count": len(msgs),
                "tool_call_count": tool_count,
            },
        }

    # ── Mac 分支（富字段，与旧版 Mac 管线对齐）─────────────
    def _extract_mac(self, conn, conv, conv_id, msgs, db_path) -> Dict[str, Any]:
        tool_count = sum(1 for m in msgs if m["tool_name"])
        by_model = defaultdict(lambda: {
            "input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0,
            "cached_tokens": 0, "total_tokens": 0, "calls": 0,
        })
        conv_total_tokens = 0
        try:
            token_rows = conn.execute(
                "SELECT model_id, input_tokens, output_tokens, thinking_tokens, "
                "cached_tokens, total_tokens FROM llm_token_usage WHERE conversation_id=?",
                (conv_id,),
            ).fetchall()
        except sqlite3.OperationalError:
            token_rows = []
        for tr in token_rows:
            model = tr["model_id"] or "unknown"
            e = by_model[model]
            e["input_tokens"] += tr["input_tokens"] or 0
            e["output_tokens"] += tr["output_tokens"] or 0
            e["thinking_tokens"] += tr["thinking_tokens"] or 0
            e["cached_tokens"] += tr["cached_tokens"] or 0
            e["total_tokens"] += tr["total_tokens"] or 0
            e["calls"] += 1
        for model, e in by_model.items():
            conv_total_tokens += e["total_tokens"]
        models_stats = {m: dict(e) for m, e in by_model.items()}
        model_list = list(by_model.keys())

        title = (conv.get("title") or "").replace("\n", " ").strip() or "marvis-session"

        return {
            "agent": "marvis",
            "session_id": conv_id,
            "user_id": conv.get("user_id", ""),
            "title": title,
            "model": model_list,
            "source": str(db_path),
            "messages": [
                {
                    "role": m["role"],
                    "content": _text(m["content"]),
                    "time": m["created_at"],
                    "message_seq": m["message_seq"],
                    "event_seq_anchor": m["event_seq_anchor"],
                    "tool_call_id": m["tool_call_id"],
                    "response_id": m["response_id"],
                    "tool_name": m["tool_name"],
                }
                for m in msgs
            ],
            "stats": {
                "message_count": len(msgs),
                "tool_call_count": tool_count,
                "models": models_stats,
                "total_tokens": conv_total_tokens,
            },
        }
