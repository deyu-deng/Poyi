#!/usr/bin/env python3
"""
Win 版日清聚合脚本：每日从 Hermes / Antigravity / Marvis / Cursor 导出对话数据
输出 raw/ + digested/，最后清理 raw/
基于 Mac 版 aggregate_all.py 改写，仅改数据源路径和 Marvis DB 字段适配
"""

import re
import sqlite3
import json
import os
import sys
import glob as glob_mod
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

# ── 路径配置 ──────────────────────────────────────────────
LOOM_ROOT = Path(r"D:\Mind\Loom")
CHAT_LOGS = LOOM_ROOT / "chat-logs"
RAW = CHAT_LOGS / "raw"
DIGESTED = CHAT_LOGS / "digested"
SCRIPTS = CHAT_LOGS / "scripts"

# Win 数据源路径
USERPROFILE = Path(os.environ["USERPROFILE"])
APPDATA = Path(os.environ["APPDATA"])

HERMES_DB = USERPROFILE / ".hermes" / "state.db"
MARVIS_USER_GLOB = str(APPDATA / "Tencent" / "Marvis" / "User" / "*" / "database" / "data.db")

TODAY = datetime.now().strftime("%Y-%m-%d")
RAW_TODAY = RAW / TODAY
DIGESTED_TODAY = DIGESTED / TODAY
LOG_DIR = USERPROFILE / "Logs"
LOCK_FILE = DIGESTED_TODAY / "summary.md"

# Windows 文件名非法字符
_INVALID_FILENAME_CHARS = '<>:"/\\|?*'


def safe_filename(s: str, maxlen: int = 120) -> str:
    """清理字符串使其可用作 Windows 文件名"""
    # 移除控制字符（\r \n \t 等）
    s = ''.join(ch if ord(ch) >= 32 or ch in '\n\r\t' else '_' for ch in s)
    # 移除换行和制表符
    s = s.replace('\r', '').replace('\n', '').replace('\t', ' ')
    for ch in _INVALID_FILENAME_CHARS:
        s = s.replace(ch, '_')
    s = s.replace(' ', '_')
    # 去掉连续下划线
    while '__' in s:
        s = s.replace('__', '_')
    return s[:maxlen]


def ensure_dirs():
    RAW_TODAY.mkdir(parents=True, exist_ok=True)
    DIGESTED_TODAY.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)


# ═══════════════════════════════════════════════════════════
#  Hermes 导出 (Mac only, Win skip)
# ═══════════════════════════════════════════════════════════
def export_hermes():
    if not HERMES_DB.exists():
        print("[Hermes] state.db not found, skipping (Mac-only source)")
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
            output["messages"].append({
                "role": m["role"],
                "content": m["content"],
                "time": datetime.fromtimestamp(m["timestamp"]).isoformat(),
                "tool_name": m["tool_name"],
                "tool_call_id": m["tool_call_id"],
            })

        fname = safe_filename(f"hermes-win_{sess_id}_{sess['title'] or 'untitled'}.json")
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
def _find_antigravity_transcripts():
    """查找所有 transcript.jsonl 文件"""
    pattern = str(USERPROFILE / ".gemini" / "antigravity" / "brain" / "*" / ".system_generated" / "logs" / "transcript.jsonl")
    matches = glob_mod.glob(pattern)
    if not matches:
        # 备选：直接放在 brain 目录下的变体
        alt_pattern = str(USERPROFILE / ".gemini" / "antigravity" / "brain" / "*" / "transcript.jsonl")
        matches = glob_mod.glob(alt_pattern)
    return matches


def export_antigravity():
    transcripts = _find_antigravity_transcripts()
    if not transcripts:
        print("[Antigravity] transcript.jsonl not found, skipping")
        return []

    all_results = []
    for transcript_path in transcripts:
        # 从路径提取 brain id: brain/{id}/.system_generated/logs/transcript.jsonl
        p = Path(transcript_path)
        if p.parent.name == "logs" and p.parent.parent.name == ".system_generated":
            brain_id = p.parent.parent.parent.name
        else:
            brain_id = p.parent.name

        with open(transcript_path, encoding="utf-8") as f:
            steps = [json.loads(l) for l in f if l.strip()]

        user_inputs = [s for s in steps if s.get("source") == "USER_EXPLICIT"]

        for i, ui in enumerate(user_inputs):
            ui_idx = ui["step_index"]
            next_ui_idx = user_inputs[i + 1]["step_index"] if i + 1 < len(user_inputs) else 999999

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
                    messages.append({"role": "tool", "tool_name": "search_web", "content": content, "time": s.get("created_at", "")})
                elif src == "MODEL" and stype == "PLANNER_RESPONSE" and tool_calls:
                    tool_call_count += 1
                    messages.append({
                        "role": "assistant",
                        "content": "(planning)",
                        "thinking": thinking[:200] if thinking else "",
                        "tool_calls": tool_calls,
                        "time": s.get("created_at", ""),
                    })

            title = ""
            if messages and messages[0]["content"]:
                raw = messages[0]["content"]
                raw = re.sub(r"<[^>]+>", "", raw)
                title = raw[:40].replace("\n", " ").strip()

            ts = ui.get("created_at", "").replace(":", "").replace("T", "_").replace("Z", "").replace("-", "")
            output = {
                "agent": "antigravity",
                "session_id": f"antigravity_{brain_id}_round_{i}",
                "title": title,
                "model": "Gemini",
                "started": ui.get("created_at", ""),
                "messages": messages,
                "stats": {"message_count": len(messages), "tool_call_count": tool_call_count},
            }

            fname = safe_filename(f"antigravity-win_{brain_id}_{ts}_{title}.json", maxlen=150)
            filepath = RAW_TODAY / fname
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(output, f, ensure_ascii=False, indent=2)

            all_results.append(output)
            print(f"[Antigravity] {brain_id} round {i}: {len(messages)} msgs -> {fname}")

    return all_results


# ═══════════════════════════════════════════════════════════
#  Marvis 导出 (Win 适配)
# ═══════════════════════════════════════════════════════════
def export_marvis():
    """从 Win Marvis data.db 导出会话。Win 版字段名与 Mac 版有差异。"""
    db_paths = glob_mod.glob(MARVIS_USER_GLOB)
    if not db_paths:
        print("[Marvis] No data.db found, skipping")
        return []

    # 过滤：只取有实际数据的用户 DB（跳过 default_user 等空 DB）
    valid_dbs = []
    for p in db_paths:
        try:
            size = os.path.getsize(p)
            if size > 100 * 1024:  # > 100KB 才算有数据
                valid_dbs.append(p)
        except:
            pass

    if not valid_dbs:
        print("[Marvis] No valid data.db (>100KB) found, skipping")
        return []

    all_results = []

    for db_path in valid_dbs:
        # 提取 user_id
        user_id = Path(db_path).parent.parent.name

        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row

        conversations = conn.execute(
            "SELECT * FROM conversations ORDER BY created_at"
        ).fetchall()

        for conv in conversations:
            conv_id = conv["conversation_id"]
            msgs = conn.execute(
                "SELECT * FROM messages WHERE conversation_id=? ORDER BY message_seq",
                (conv_id,),
            ).fetchall()

            if not msgs:
                continue

            # 统计
            tool_count = sum(1 for m in msgs if m["tool_name"])

            output = {
                "agent": "marvis",
                "session_id": conv_id,
                "user_id": user_id,
                "title": conv["title"] or "",
                "started": conv["created_at"],
                "updated": conv["updated_at"],
                "messages": [],
                "stats": {
                    "message_count": len(msgs),
                    "tool_call_count": tool_count,
                },
            }

            for m in msgs:
                output["messages"].append({
                    "role": m["role"],
                    "content": m["content"],
                    "time": m["created_at"],
                    "tool_name": m["tool_name"],
                    "tool_call_id": m["tool_call_id"],
                })

            fname = safe_filename(f"marvis-win_{user_id}_{conv_id}_{conv['title'] or 'untitled'}.json", maxlen=150)
            filepath = RAW_TODAY / fname
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(output, f, ensure_ascii=False, indent=2)

            all_results.append(output)
            print(f"[Marvis] {user_id}/{conv_id}: {len(msgs)} msgs -> {fname}")

        conn.close()

    return all_results


# ═══════════════════════════════════════════════════════════
#  Cursor 导出 (占位)
# ═══════════════════════════════════════════════════════════
def export_cursor():
    print("[Cursor] hasMigratedComposerData=True, skipping")
    return []


# ═══════════════════════════════════════════════════════════
#  消化：从 raw 提取决策/偏好/知识
# ═══════════════════════════════════════════════════════════
def digest(all_results):
    """Phase 1 摘要: summary.md + Phase 2 初始化 decisions.json"""
    total_msgs = sum(len(r["messages"]) for r in all_results)
    total_sessions = len(all_results)
    agents_used = set(r["agent"] for r in all_results)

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

    # Phase 2 消化 (从 raw 提取结构化信息)
    _phase2_digest(all_results)

    print(f"[Digest] summary.md + decisions.json + preferences.json + knowledge.json -> {DIGESTED_TODAY}")


def _phase2_digest(all_results):
    """Phase 2: 从对话中提取决策/偏好/知识"""
    decisions = []
    preferences = []
    knowledge = []

    # 决策关键词
    decision_patterns = [
        r"(?:决定|确定|选定|选择|采用|最终方案)[：:]\s*(.+)",
        r"(?:方案|做法|策略)[就这]?[是确]定[为了]?\s*(.+)",
        r"就按(?:这个|这样|以下)\s*(.+)",
        r"(?:OK|好的|可以|行)[，,]?\s*(?:那[就么]?\s*)?按(?:照|这个)\s*(.+)",
    ]

    # 偏好关键词
    preference_patterns = [
        r"(?:以后|从今往后|从现在开始)[都也]?[要不]\s*(.+)",
        r"(?:我|[比较]更)?喜欢\s*(.+)",
        r"(?:不要|别|禁止|严禁|别再)\s*(.+)",
        r"(?:偏好|风格|习惯)[：:]\s*(.+)",
        r"(?:默认|默认值|缺省)[：:]\s*(.+)",
    ]

    # 知识关键词
    knowledge_patterns = [
        r"([A-Za-z]:\\[^\s,，]+)",  # Windows 路径
        r"(\b[A-Za-z0-9_]+\.(?:py|js|ts|json|yaml|yml|toml|cfg|ini|conf)\b)",  # 配置文件
        r"(?:配置|设置|参数)[：:]\s*(.+)",
    ]

    for session in all_results:
        agent = session["agent"]
        sid = session["session_id"]
        title = session.get("title", "")

        for msg in session.get("messages", []):
            content = msg.get("content", "") or ""
            if not content:
                continue

            role = msg.get("role", "")

            # 提取决策 (只看 user 消息)
            if role == "user":
                for pat in decision_patterns:
                    m = re.search(pat, content, re.IGNORECASE)
                    if m:
                        decisions.append({
                            "session": sid,
                            "agent": agent,
                            "title": title,
                            "content": m.group(1).strip()[:200],
                            "source_msg": content[:300],
                            "time": msg.get("time", ""),
                        })
                        break

            # 提取偏好 (user + assistant)
            for pat in preference_patterns:
                m = re.search(pat, content, re.IGNORECASE)
                if m:
                    text = m.group(1).strip()[:200]
                    # 去重
                    if not any(p["content"] == text for p in preferences):
                        preferences.append({
                            "session": sid,
                            "agent": agent,
                            "title": title,
                            "content": text,
                            "role": role,
                            "source_msg": content[:300],
                            "time": msg.get("time", ""),
                        })
                    break

            # 提取知识
            for pat in knowledge_patterns:
                matches = re.findall(pat, content)
                for match in matches:
                    text = match.strip()[:300]
                    if len(text) > 5 and not any(k["content"] == text for k in knowledge):
                        knowledge.append({
                            "session": sid,
                            "agent": agent,
                            "title": title,
                            "content": text,
                            "role": role,
                            "time": msg.get("time", ""),
                        })

    # 写入
    with open(DIGESTED_TODAY / "decisions.json", "w", encoding="utf-8") as f:
        json.dump({"date": TODAY, "decisions": decisions}, f, ensure_ascii=False, indent=2)

    with open(DIGESTED_TODAY / "preferences.json", "w", encoding="utf-8") as f:
        json.dump({"date": TODAY, "preferences": preferences}, f, ensure_ascii=False, indent=2)

    with open(DIGESTED_TODAY / "knowledge.json", "w", encoding="utf-8") as f:
        json.dump({"date": TODAY, "knowledge": knowledge}, f, ensure_ascii=False, indent=2)

    print(f"[Phase2] decisions: {len(decisions)}, preferences: {len(preferences)}, knowledge: {len(knowledge)}")


# ═══════════════════════════════════════════════════════════
#  清理 raw (当日即焚)
# ═══════════════════════════════════════════════════════════
def cleanup_raw():
    if RAW_TODAY.exists():
        shutil.rmtree(RAW_TODAY)
        print(f"[Cleanup] Removed {RAW_TODAY}")


# ═══════════════════════════════════════════════════════════
#  Git 自动提交
# ═══════════════════════════════════════════════════════════
def git_commit():
    """自动提交 digested/ 变更并 push"""
    try:
        result = subprocess.run(
            ["git", "-C", str(LOOM_ROOT), "add", "chat-logs/digested/"],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode != 0:
            print(f"[Git] add failed: {result.stderr}")
            return

        # 检查是否有变更
        result = subprocess.run(
            ["git", "-C", str(LOOM_ROOT), "diff", "--cached", "--quiet"],
            capture_output=True, timeout=30
        )
        if result.returncode == 0:
            print("[Git] No changes to commit")
            return

        commit_msg = f"chat-logs: aggregate {TODAY} [Win]"
        result = subprocess.run(
            ["git", "-C", str(LOOM_ROOT), "commit", "-m", commit_msg],
            capture_output=True, text=True, timeout=30
        )
        print(f"[Git] commit: {result.stdout.strip()}")

        result = subprocess.run(
            ["git", "-C", str(LOOM_ROOT), "push"],
            capture_output=True, text=True, timeout=60
        )
        print(f"[Git] push: {result.stdout.strip() or result.stderr.strip()}")

    except Exception as e:
        print(f"[Git] Error: {e}")


# ═══════════════════════════════════════════════════════════
#  Main
# ═══════════════════════════════════════════════════════════
if __name__ == "__main__":
    # 日锁
    if LOCK_FILE.exists():
        print(f"[Skip] Already aggregated today ({TODAY})")
        sys.exit(0)

    print(f"=== Chat Logs Aggregation {TODAY} (Win) ===\n")
    ensure_dirs()

    all_results = []
    all_results.extend(export_hermes())
    all_results.extend(export_antigravity())
    all_results.extend(export_marvis())
    all_results.extend(export_cursor())

    agents_found = set(r["agent"] for r in all_results)
    print(f"\n--- Total: {len(all_results)} sessions from {len(agents_found)} agents: {agents_found} ---\n")

    if all_results:
        # Phase 1 摘要（轻量，仍然在此完成）
        digest(all_results)
    else:
        print("[Digest] No sessions to digest")
        ensure_dirs()

    # 日锁：写入 summary.md 防止重复运行
    if not LOCK_FILE.exists():
        with open(LOCK_FILE, "w", encoding="utf-8") as f:
            f.write(f"# 对话摘要 {TODAY}\n\n- 聚合完成，等待 Phase 2 消化\n")

    # NOTE: cleanup_raw() 和 git_commit() 移交给 Phase 2 消化任务负责
    # raw 目录保留供 LLM 消化任务读取

    print(f"\nAggregation done. Raw files in {RAW_TODAY}")
    print("Phase 2 digestion will be handled by Marvis scheduled task.")
