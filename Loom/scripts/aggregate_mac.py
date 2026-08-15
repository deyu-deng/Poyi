#!/usr/bin/env python3
"""
Mac 版 chat-logs 聚合脚本 —— 导出聚合 + 信号分离。

设计（与 Windows aggregate_win.py 对齐，但使用 mac 目录布局）:
- 输入: Loom/raw/chat-logs/exports/{antigravity,marvis,cursor}-mac/*.json
- 输出: Loom/raw/chat-logs/digested/<YYYY-MM-DD>/summary.md
                            digested/<YYYY-MM-DD>/_pending_digestion.json   (AI 语义消化信号)
                            digested/<YYYY-MM-DD>/_sessions_extract.json   (供语义消化读取的精简抽取)

每个导出格式解析为规范会话:
  {agent, session_id, title, model, source, messages:[{role, content, time}], stats}
消息按 time 分桶到日期。一个跨天会话会拆到多个日期。

语义消化（decisions/knowledge/preferences.json + 语义摘要）由 AI 完成:
  - Windows 上由 Marvis 定时任务完成;
  - Mac 上由本仓库的 WorkBuddy 自动化 / agent 读取 _pending_digestion.json 后完成。

幂等: 若某日期已存在 decisions.json（已完成语义消化），跳过该日期。
用法:
  python3 aggregate_mac.py            # 用现有 exports 聚合
  python3 aggregate_mac.py --refresh  # 先运行三个导出脚本再聚合
  python3 aggregate_mac.py --force    # 强制重算（仍保留已存在的 decisions.json 日期）
"""

import json
import os
import sys
import subprocess
import shutil
from datetime import datetime
from pathlib import Path
from collections import defaultdict

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

# ── 路径（脚本相对定位，不写死用户目录）──────────────────
SCRIPT = Path(__file__).resolve()
MIND_ROOT = SCRIPT.parents[2]            # .../Loom/scripts -> Mind
CHAT = MIND_ROOT / "Loom" / "raw" / "chat-logs"
EXPORTS = CHAT / "exports"
DIGESTED = CHAT / "digested"
EXPORT_SCRIPTS = CHAT / "scripts"

TOOLS = ["antigravity", "marvis", "cursor"]


def norm_date(ts):
    """把各种时间戳规整为 YYYY-MM-DD，失败返回 None。"""
    if not ts:
        return None
    s = str(ts).replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(s).strftime("%Y-%m-%d")
    except Exception:
        pass
    try:
        return datetime.strptime(s[:10], "%Y-%m-%d").strftime("%Y-%m-%d")
    except Exception:
        return None


def _text(content, limit=None):
    """把可能是 list/dict 的 content 转成纯文本字符串。"""
    if isinstance(content, str):
        t = content
    elif isinstance(content, list):
        parts = []
        for c in content:
            if isinstance(c, dict):
                parts.append(c.get("text") or c.get("content") or "")
            else:
                parts.append(str(c))
        t = "\n".join(p for p in parts if p)
    elif isinstance(content, dict):
        t = content.get("text") or content.get("content") or json.dumps(content, ensure_ascii=False)
    else:
        t = str(content)
    if limit:
        t = t[:limit]
    return t


# ── 各格式解析 → 规范会话 ────────────────────────────────

def parse_antigravity(path: Path):
    d = json.loads(path.read_text(encoding="utf-8"))
    out = []
    for i, conv in enumerate(d.get("conversations", [])):
        msgs = []
        for t in conv.get("turns", []):
            e = t.get("entry", {})
            ts = e.get("created_at")
            role = t.get("role", "system")
            content = _text(e.get("content", ""))
            msgs.append({"role": role, "content": content, "time": ts})
        if not msgs:
            continue
        user_msgs = [m for m in msgs if m["role"] == "user"]
        title = (user_msgs[0]["content"][:60] if user_msgs else msgs[0]["content"][:60]).replace("\n", " ").strip() or "antigravity-session"
        sid = (conv.get("metadata") or {}).get("conversation_id") or f"antigravity-{i}-{norm_date(msgs[0]['time'])}"
        out.append({
            "agent": "antigravity", "session_id": sid, "title": title,
            "model": "", "source": str(path), "messages": msgs,
            "stats": {"message_count": len(msgs), "tool_call_count": 0},
        })
    return out


def parse_marvis(path: Path):
    d = json.loads(path.read_text(encoding="utf-8"))
    msgs = []
    for m in d.get("messages", []):
        role = m.get("role", "system")
        content = _text(m.get("content", ""))
        msgs.append({
            "role": role, "content": content, "time": m.get("created_at"),
            "_tool_name": m.get("tool_name"),
        })
    if not msgs:
        return []
    title = str(d.get("title") or (msgs[0]["content"][:60] if msgs else "untitled")).replace("\n", " ").strip() or "marvis-session"
    sid = d.get("conversation_id") or path.stem
    tc = sum(1 for m in msgs if m.get("_tool_name"))
    return [{
        "agent": "marvis", "session_id": sid, "title": title,
        "model": "", "source": str(path), "messages": msgs,
        "stats": {"message_count": len(msgs), "tool_call_count": tc},
    }]


def parse_cursor(path: Path):
    d = json.loads(path.read_text(encoding="utf-8"))
    out = []
    for c in d.get("composers", []):
        cid = c.get("composer_id", "unknown")
        cd = c.get("composer_data", {}) or {}
        title = cd.get("name") or cd.get("title") or "cursor-session"
        if isinstance(title, dict):
            title = title.get("text", "cursor-session")
        comp_ts = (c.get("time_info") or {}).get("composer_created_at_iso")
        msgs = []
        for b in c.get("bubbles", []):
            bd = b.get("data", {})
            if not isinstance(bd, dict):
                continue
            ttype = str(bd.get("type") or bd.get("bubbleType") or "")
            role = "assistant"
            if "user" in ttype.lower():
                role = "user"
            content = _text(bd.get("text") or bd.get("richText") or bd.get("content") or "")
            ts = bd.get("createdAt") or bd.get("timestamp") or bd.get("time") or comp_ts
            if ts and isinstance(ts, (int, float)):
                ts = datetime.fromtimestamp(ts / 1000.0, tz=__import__("datetime").timezone.utc).isoformat()
            msgs.append({"role": role, "content": content, "time": ts})
        if not msgs:
            continue
        out.append({
            "agent": "cursor", "session_id": cid,
            "title": str(title).replace("\n", " ").strip() or "cursor-session",
            "model": "", "source": str(path), "messages": msgs,
            "stats": {"message_count": len(msgs), "tool_call_count": 0},
        })
    return out


PARSERS = {
    "antigravity": parse_antigravity,
    "marvis": parse_marvis,
    "cursor": parse_cursor,
}


def load_all_sessions():
    sessions = []
    for tool in TOOLS:
        d = EXPORTS / f"{tool}-mac"
        if not d.is_dir():
            print(f"[{tool}] 导出目录缺失，跳过")
            continue
        for fp in sorted(d.glob("*.json")):
            if fp.name in ("marvis_summary.json", "hermes_summary.json"):
                continue
            try:
                sessions.extend(PARSERS[tool](fp))
            except Exception as e:
                print(f"[{tool}] 解析 {fp.name} 失败: {e}")
    return sessions


def bucket_by_date(sessions):
    """返回 {date: [per-day-session-record]}。"""
    by_date = defaultdict(list)
    for s in sessions:
        per_day = defaultdict(lambda: {"n": 0, "user": 0, "first_user": None, "samples": []})
        for m in s["messages"]:
            day = norm_date(m.get("time"))
            if not day:
                # 没有时间戳的消息归入会话最早可用日期（或跳过）
                continue
            rec = per_day[day]
            rec["n"] += 1
            if m["role"] == "user":
                rec["user"] += 1
                if rec["first_user"] is None:
                    rec["first_user"] = _text(m["content"], 300)
                if len(rec["samples"]) < 3:
                    rec["samples"].append(_text(m["content"], 300))
        for day, rec in per_day.items():
            by_date[day].append({
                "agent": s["agent"],
                "session_id": s["session_id"],
                "title": s["title"],
                "model": s["model"],
                "source": s["source"],
                "n_messages": rec["n"],
                "n_user": rec["user"],
                "first_user_msg": rec["first_user"] or "",
                "user_samples": rec["samples"],
            })
    return by_date


def write_day(day, records):
    day_dir = DIGESTED / day
    day_dir.mkdir(parents=True, exist_ok=True)

    total_msgs = sum(r["n_messages"] for r in records)
    total_sessions = len(records)
    agents = sorted(set(r["agent"] for r in records))
    agent_counts = defaultdict(int)
    for r in records:
        agent_counts[r["agent"]] += 1

    # summary.md
    lines = [
        f"# 对话摘要 {day}",
        "",
        "## 概览",
        f"- 总会话数: {total_sessions}",
        f"- 总消息数: {total_msgs}",
        f"- 来源代理: {', '.join(agents)}",
        "",
        "## 各代理会话数",
    ]
    for agent in agents:
        a_recs = [r for r in records if r["agent"] == agent]
        a_msgs = sum(r["n_messages"] for r in a_recs)
        lines.append(f"- **{agent}**: {len(a_recs)} 会话, {a_msgs} 消息")

    lines.append("")
    lines.append("## 会话明细")
    for r in sorted(records, key=lambda x: (x["agent"], x["title"])):
        clue = (r["first_user_msg"] or "")[:120].replace("\n", " ")
        lines.append(f"- [{r['agent']}] {r['title']} ({r['n_messages']} msgs, 用户 {r['n_user']}) — `{r['session_id'][:40]}`")
        if clue:
            lines.append(f"  - 线索: {clue}")

    lines.append("")
    lines.append("---")
    lines.append("_AI 语义摘要待生成（读取 _pending_digestion.json 后由 AI 补全 decisions/knowledge/preferences.json）_")
    (day_dir / "summary.md").write_text("\n".join(lines), encoding="utf-8")

    # _pending_digestion.json (信号)
    signal = {
        "date": day,
        "session_count": total_sessions,
        "message_count": total_msgs,
        "agents": agents,
    }
    (day_dir / "_pending_digestion.json").write_text(
        json.dumps(signal, ensure_ascii=False, indent=2), encoding="utf-8")

    # _sessions_extract.json (供语义消化读取)
    (day_dir / "_sessions_extract.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"[聚合] {day}: {total_sessions} 会话, {total_msgs} 消息, agents={agents}")


def run_exports():
    print("=== 运行导出脚本 ===")
    for name in ("export_antigravity.py", "export_marvis.py", "export_cursor.py"):
        sp = EXPORT_SCRIPTS / name
        if not sp.exists():
            print(f"  {name} 不存在，跳过")
            continue
        try:
            subprocess.run([sys.executable, str(sp)], cwd=str(sp.parent),
                           capture_output=True, text=True, timeout=300, encoding="utf-8", errors="ignore")
            print(f"  [OK] {name}")
        except subprocess.TimeoutExpired:
            print(f"  [超时] {name}")
        except Exception as e:
            print(f"  [错误] {name}: {e}")


def main():
    refresh = "--refresh" in sys.argv
    force = "--force" in sys.argv

    if refresh:
        run_exports()

    sessions = load_all_sessions()
    # 去重：marvis 可能有多份导出文件共享同一 conversation_id，按 (agent, session_id) 保留消息多的
    best = {}
    for s in sessions:
        k = (s["agent"], s["session_id"])
        if k not in best or len(s["messages"]) > len(best[k]["messages"]):
            best[k] = s
    sessions = list(best.values())
    if not sessions:
        print("未加载到任何会话数据。")
        return

    by_date = bucket_by_date(sessions)
    if not by_date:
        print("没有任何带时间戳的会话，无法分桶。")
        return

    print(f"\n=== 聚合 {len(by_date)} 个日期 ===")
    done = 0
    skipped = 0
    for day in sorted(by_date.keys()):
        day_dir = DIGESTED / day
        if day_dir.joinpath("decisions.json").exists():
            # 已完成语义消化 → 跳过（保留现有 summary.md 不覆盖）
            skipped += 1
            # 顺手清理遗留的 pending 信号与 extract（已消化日期不需要）
            for junk in ("_pending_digestion.json", "_sessions_extract.json"):
                jp = day_dir / junk
                if jp.exists():
                    jp.unlink()
            print(f"[跳过] {day}: 已语义消化")
            continue
        if force and day_dir.joinpath("summary.md").exists():
            # --force 重算：先清掉旧的自动产物，再重写
            for junk in ("summary.md", "_pending_digestion.json", "_sessions_extract.json"):
                day_dir.joinpath(junk).unlink(missing_ok=True)
        write_day(day, by_date[day])
        done += 1

    print(f"\n完成: 新建/更新 {done} 天, 跳过 {skipped} 天（已消化）。")
    print(f"Digested -> {DIGESTED}")


if __name__ == "__main__":
    main()
