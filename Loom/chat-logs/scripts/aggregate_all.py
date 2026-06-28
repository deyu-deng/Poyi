#!/usr/bin/env python3
"""
日清聚合脚本：每日从 Hermes / Antigravity / Marvis / Cursor 导出对话数据
输出 raw/ + digested/，最后清理 raw/
"""

import re
import sqlite3
import json
import os
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

# ── 路径配置 ──────────────────────────────────────────────
LOOM_ROOT = Path("/Users/ciel/Documents/Loom")
CHAT_LOGS = LOOM_ROOT / "chat-logs"
RAW = CHAT_LOGS / "raw"
DIGESTED = CHAT_LOGS / "digested"

# 数据源路径
HERMES_DB = Path("/Users/ciel/.hermes/state.db")
ANTIGRAVITY_TRANSCRIPT = Path(
    "/Users/ciel/.gemini/antigravity/brain/b749b27b-82b9-4cf3-8d2b-3b8a7aca5813/.system_generated/logs/transcript_full.jsonl"
)
MARVIS_DB = Path(
    "/Users/ciel/Library/Application Support/com.tencent.mac.marvis/MarvisData/User/EFCD4BECB526397CD8BDF71BECA093CE/database/data.db"
)

TODAY = datetime.now().strftime("%Y-%m-%d")
RAW_TODAY = RAW / TODAY
DIGESTED_TODAY = DIGESTED / TODAY


def ensure_dirs():
    RAW_TODAY.mkdir(parents=True, exist_ok=True)
    DIGESTED_TODAY.mkdir(parents=True, exist_ok=True)


# ═══════════════════════════════════════════════════════════
#  Hermes 导出
# ═══════════════════════════════════════════════════════════
def export_hermes():
    """从 state.db 按 session 导出完整对话"""
    if not HERMES_DB.exists():
        print("[Hermes] state.db not found, skipping")
        return []

    conn = sqlite3.connect(str(HERMES_DB))
    conn.row_factory = sqlite3.Row

    sessions = conn.execute("SELECT * FROM sessions ORDER BY started_at").fetchall()
    results = []

    for sess in sessions:
        sess_id = sess["id"]
        msgs = conn.execute(
            "SELECT * FROM messages WHERE session_id=? AND active=1 ORDER BY timestamp",
            (sess_id,),
        ).fetchall()

        output = {
            "agent": "hermes",
            "session_id": sess_id,
            "title": sess["title"] or "",
            "source": sess["source"],
            "model": sess["model"] or "",
            "started": datetime.fromtimestamp(sess["started_at"]).isoformat(),
            "ended": datetime.fromtimestamp(sess["ended_at"]).isoformat() if sess["ended_at"] else None,
            "messages": [],
            "stats": {
                "message_count": sess["message_count"] or 0,
                "tool_call_count": sess["tool_call_count"] or 0,
                "input_tokens": sess["input_tokens"] or 0,
                "output_tokens": sess["output_tokens"] or 0,
            },
        }

        for m in msgs:
            output["messages"].append(
                {
                    "role": m["role"],
                    "content": m["content"],
                    "time": datetime.fromtimestamp(m["timestamp"]).isoformat(),
                    "tool_name": m["tool_name"],
                    "tool_call_id": m["tool_call_id"],
                }
            )

        fname = f"hermes_{sess_id}_{sess['title'] or 'untitled'}.json"
        fname = fname.replace("/", "_").replace(" ", "_")
        filepath = RAW_TODAY / fname
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)

        results.append(output)
        print(f"[Hermes] {sess_id} ({sess['title']}): {len(msgs)} msgs -> {fname}")

    conn.close()
    return results


# ═══════════════════════════════════════════════════════════
#  Antigravity 导出
# ═══════════════════════════════════════════════════════════
def export_antigravity():
    """从 transcript_full.jsonl 按对话轮次导出"""
    if not ANTIGRAVITY_TRANSCRIPT.exists():
        print("[Antigravity] transcript_full.jsonl not found, skipping")
        return []

    with open(ANTIGRAVITY_TRANSCRIPT) as f:
        steps = [json.loads(l) for l in f if l.strip()]

    user_inputs = [s for s in steps if s.get("source") == "USER_EXPLICIT"]
    results = []

    for i, ui in enumerate(user_inputs):
        ui_idx = ui["step_index"]
        # 找到下一个 user input 的 step_index 作为结束
        next_ui_idx = user_inputs[i + 1]["step_index"] if i + 1 < len(user_inputs) else 999

        # 收集这个轮次的步骤
        round_steps = [s for s in steps if ui_idx <= s["step_index"] < next_ui_idx]
        messages = []
        tool_call_count = 0

        for s in round_steps:
            src = s.get("source", "")
            stype = s.get("type", "")
            content = s.get("content", "")
            thinking = s.get("thinking", "")
            tool_calls = s.get("tool_calls", "")

            if src == "USER_EXPLICIT" and stype == "USER_INPUT":
                messages.append({"role": "user", "content": content, "time": s.get("created_at", "")})
            elif src == "MODEL" and stype == "PLANNER_RESPONSE" and content:
                messages.append({"role": "assistant", "content": content, "time": s.get("created_at", "")})
            elif src == "MODEL" and stype == "SEARCH_WEB":
                tool_call_count += 1
                messages.append(
                    {
                        "role": "tool",
                        "tool_name": "search_web",
                        "content": content,
                        "time": s.get("created_at", ""),
                    }
                )
            elif src == "MODEL" and stype == "PLANNER_RESPONSE" and tool_calls:
                tool_call_count += 1
                messages.append(
                    {
                        "role": "assistant",
                        "content": "(planning)",
                        "thinking": thinking[:200] if thinking else "",
                        "tool_calls": tool_calls,
                        "time": s.get("created_at", ""),
                    }
                )

        # 用第一个 user input 的内容前 20 字做标题
        title = ""
        if messages and messages[0]["content"]:
            raw = messages[0]["content"]
            raw = re.sub(r"<[^>]+>", "", raw)  # 去除 XML 标签
            title = raw[:40].replace("\n", " ").strip()

        ts = ui.get("created_at", "").replace(":", "").replace("T", "_").replace("Z", "").replace("-", "")
        output = {
            "agent": "antigravity",
            "session_id": f"antigravity_round_{i}",
            "title": title,
            "model": "Gemini",
            "started": ui.get("created_at", ""),
            "messages": messages,
            "stats": {"message_count": len(messages), "tool_call_count": tool_call_count},
        }

        fname = f"antigravity_{ts}_{title}.json"
        fname = fname.replace("/", "_").replace(" ", "_")[:100]
        filepath = RAW_TODAY / fname
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)

        results.append(output)
        print(f"[Antigravity] round {i}: {len(messages)} msgs -> {fname}")

    return results


# ═══════════════════════════════════════════════════════════
#  Marvis 导出
# ═══════════════════════════════════════════════════════════
def export_marvis():
    """从 data.db 导出当天会话"""
    if not MARVIS_DB.exists():
        print("[Marvis] data.db not found, skipping")
        return []

    conn = sqlite3.connect(str(MARVIS_DB))
    conn.row_factory = sqlite3.Row

    # 导出所有会话（或只导出当天的）
    conversations = conn.execute(
        "SELECT * FROM conversations ORDER BY created_at"
    ).fetchall()

    results = []

    for conv in conversations:
        conv_id = conv["conversation_id"]
        msgs = conn.execute(
            "SELECT * FROM messages WHERE conversation_id=? ORDER BY message_seq",
            (conv_id,),
        ).fetchall()

        output = {
            "agent": "marvis",
            "session_id": conv_id,
            "title": conv["title"] or "",
            "started": conv["created_at"],
            "updated": conv["updated_at"],
            "messages": [],
            "stats": {"message_count": len(msgs)},
        }

        for m in msgs:
            output["messages"].append(
                {
                    "role": m["role"],
                    "content": m["content"],
                    "time": m["created_at"],
                    "tool_name": m["tool_name"],
                    "tool_call_id": m["tool_call_id"],
                }
            )

        fname = f"marvis_{conv_id}_{conv['title'] or 'untitled'}.json"
        fname = fname.replace("/", "_").replace(" ", "_")
        filepath = RAW_TODAY / fname
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)

        results.append(output)
        print(f"[Marvis] {conv_id}: {len(msgs)} msgs -> {fname}")

    conn.close()
    return results


# ═══════════════════════════════════════════════════════════
#  Cursor 导出 (占位)
# ═══════════════════════════════════════════════════════════
def export_cursor():
    """
    Cursor 当前版本已将对话数据迁移出 cursorDiskKV，
    新位置尚未定位。数据存在于本地（composerHeaders 有 8 个会话），
    但不对标准 SQLite/JSON 接口暴露。
    TODO: 需要逆向 Cursor 内部存储格式或使用官方 API。
    """
    print("[Cursor] Data migrated, not accessible via standard SQLite/JSON. Skipping.")
    return []


# ═══════════════════════════════════════════════════════════
#  消化：从 raw 提取决策/偏好/知识
# ═══════════════════════════════════════════════════════════
def digest(all_results):
    """从原始导出中提取摘要，产出 decisions.md + preferences.json"""
    total_msgs = sum(len(r["messages"]) for r in all_results)
    total_sessions = len(all_results)
    agents_used = set(r["agent"] for r in all_results)

    # 摘要
    summary_lines = [
        f"# 对话摘要 {TODAY}",
        "",
        f"- 代理: {', '.join(sorted(agents_used))}",
        f"- 会话数: {total_sessions}",
        f"- 消息总数: {total_msgs}",
        "",
        "## 各代理会话",
    ]

    for r in all_results:
        summary_lines.append(
            f"- [{r['agent']}] {r['title'][:60]} ({r['stats']['message_count']} msgs)"
        )

    with open(DIGESTED_TODAY / "summary.md", "w", encoding="utf-8") as f:
        f.write("\n".join(summary_lines))

    # 偏好/决策 (空骨架，后续由 AI 消化填充)
    decisions = {"date": TODAY, "decisions": [], "preferences": [], "knowledge": []}
    with open(DIGESTED_TODAY / "decisions.json", "w", encoding="utf-8") as f:
        json.dump(decisions, f, ensure_ascii=False, indent=2)

    print(f"\n[Digest] summary.md + decisions.json -> {DIGESTED_TODAY}")


# ═══════════════════════════════════════════════════════════
#  清理 raw (当日即焚)
# ═══════════════════════════════════════════════════════════
def cleanup_raw():
    import shutil

    if RAW_TODAY.exists():
        shutil.rmtree(RAW_TODAY)
        print(f"[Cleanup] Removed {RAW_TODAY}")


# ═══════════════════════════════════════════════════════════
#  Main
# ═══════════════════════════════════════════════════════════
if __name__ == "__main__":
    # 日锁：今天已经跑过就跳过（配合 launchd 30分钟轮询）
    lock_file = DIGESTED_TODAY / "summary.md"
    if lock_file.exists():
        print(f"[Skip] Already aggregated today ({TODAY})")
        sys.exit(0)

    print(f"=== Chat Logs Aggregation {TODAY} ===\n")
    ensure_dirs()

    all_results = []
    all_results.extend(export_hermes())
    all_results.extend(export_antigravity())
    all_results.extend(export_marvis())
    all_results.extend(export_cursor())

    print(f"\n--- Total: {len(all_results)} sessions from {len(set(r['agent'] for r in all_results))} agents ---\n")

    digest(all_results)
    cleanup_raw()

    print("\nDone.")
