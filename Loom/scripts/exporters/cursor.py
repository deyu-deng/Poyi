"""Cursor 导出器。

平台差异藏在文件内：
- Mac：`~/Library/Application Support/Cursor/User/globalStorage/state.vscdb`（本地有数据）
- Win：已迁移云端（hasMigratedComposerData=True），本地无数据 → check_available 返回 False

Mac 端从 state.vscdb 的 cursorDiskKV 表解析 composerData:/bubbleId: 键，
还原 composer → bubbles 对话。
"""

import sqlite3
import json
import os
import base64
import shutil
import tempfile
from pathlib import Path
from datetime import datetime, timezone
from typing import List, Dict, Any

from .base import BaseExporter, _text


def _safe_value(v):
    """将 sqlite 返回值转为 JSON 安全类型。"""
    if v is None:
        return None
    if isinstance(v, bytes):
        try:
            return v.decode("utf-8")
        except UnicodeDecodeError:
            return base64.b64encode(v).decode("ascii")
    if isinstance(v, (int, float, str, bool, list, dict)):
        return v
    return str(v)


def _ms_to_iso(ts_ms):
    if ts_ms is None:
        return None
    try:
        dt = datetime.fromtimestamp(ts_ms / 1000.0, tz=timezone.utc)
        return dt.isoformat()
    except (ValueError, OSError, TypeError):
        return str(ts_ms)


class CursorExporter(BaseExporter):
    name = "cursor"
    display_name = "Cursor (代码 AI)"

    def __init__(self, looM_root: Path):
        super().__init__(looM_root)
        if self.is_mac:
            self.db_path = Path.home() / "Library" / "Application Support" \
                / "Cursor" / "User" / "globalStorage" / "state.vscdb"
        else:
            self.db_path = None

    def check_available(self) -> bool:
        if self.is_mac:
            return bool(self.db_path) and self.db_path.exists()
        return False

    def extract(self) -> List[Dict[str, Any]]:
        if not self.check_available():
            return []

        # Cursor 运行时以 WAL 模式持有数据库，直接只读打开会因 -wal/-shm 不可访问而报错。
        # 解决：先把主库及 sidecar 复制到临时文件再打开副本。
        tmp_dir = tempfile.mkdtemp(prefix="cursor_export_")
        tmp_db = os.path.join(tmp_dir, "state.vscdb")
        copied = False
        try:
            for suffix in ("", "-wal", "-shm"):
                src = str(self.db_path) + suffix
                if os.path.exists(src):
                    shutil.copyfile(src, tmp_db + suffix)
            copied = True
        except OSError:
            pass

        try:
            conn = sqlite3.connect(tmp_db if copied else f"file:{self.db_path}?mode=ro", uri=not copied)
        except sqlite3.OperationalError as e:
            shutil.rmtree(tmp_dir, ignore_errors=True)
            print(f"  [Cursor] 无法连接数据库: {e}")
            return []
        conn.row_factory = sqlite3.Row

        try:
            rows = conn.execute("SELECT key, value FROM cursorDiskKV").fetchall()
        except sqlite3.OperationalError as e:
            conn.close()
            shutil.rmtree(tmp_dir, ignore_errors=True)
            print(f"  [Cursor] 读取 cursorDiskKV 失败: {e}")
            return []

        composer_data: Dict[str, Any] = {}
        bubble_data: Dict[str, Dict[str, Any]] = {}
        for key, value in rows:
            if key is None:
                continue
            if key.startswith("composerData:"):
                cid = key[len("composerData:"):]
                val = _safe_value(value)
                if isinstance(val, str):
                    try:
                        composer_data[cid] = json.loads(val)
                    except json.JSONDecodeError:
                        composer_data[cid] = {"_raw": val}
                elif isinstance(val, dict):
                    composer_data[cid] = val
                else:
                    composer_data[cid] = {"_raw": str(val)}
            elif key.startswith("bubbleId:"):
                rest = key[len("bubbleId:"):]
                parts = rest.split(":", 1)
                if len(parts) == 2:
                    cid, bid = parts
                else:
                    cid, bid = rest, rest
                bubble_data.setdefault(cid, {})
                val = _safe_value(value)
                if isinstance(val, str):
                    try:
                        bubble_data[cid][bid] = json.loads(val)
                    except json.JSONDecodeError:
                        bubble_data[cid][bid] = {"_raw": val}
                elif isinstance(val, dict):
                    bubble_data[cid][bid] = val
                else:
                    bubble_data[cid][bid] = {"_raw": str(val)}

        conn.close()
        shutil.rmtree(tmp_dir, ignore_errors=True)

        results = []
        for cid in sorted(composer_data.keys()):
            cdata = composer_data[cid]
            if not isinstance(cdata, dict):
                continue
            msgs = []
            for bid, bdata in sorted(bubble_data.get(cid, {}).items()):
                bd = bdata if isinstance(bdata, dict) else {}
                ttype = str(bd.get("type") or bd.get("bubbleType") or "")
                role = "user" if "user" in ttype.lower() else "assistant"
                content = _text(bd.get("text") or bd.get("richText") or bd.get("content") or "")
                ts = bd.get("createdAt") or bd.get("timestamp") or bd.get("time")
                if ts and isinstance(ts, (int, float)):
                    ts = _ms_to_iso(ts)
                msgs.append({"role": role, "content": content, "time": ts})

            if not msgs:
                continue
            title = cdata.get("name") or cdata.get("title") or "cursor-session"
            if isinstance(title, dict):
                title = title.get("text", "cursor-session")
            results.append({
                "agent": "cursor",
                "session_id": cid,
                "title": str(title).replace("\n", " ").strip() or "cursor-session",
                "model": [],
                "source": str(self.db_path),
                "messages": msgs,
                "stats": {"message_count": len(msgs), "tool_call_count": 0},
            })

        print(f"  [Cursor] {len(results)} 个 composer")
        return results
