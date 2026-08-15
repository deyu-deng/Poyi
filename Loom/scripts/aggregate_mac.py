#!/usr/bin/env python3
"""
Mac 版 chat-logs 聚合脚本 —— 统一框架驱动 + 信号分离 + 抽取合流。

设计（与 Windows aggregate_win.py 共享 exporters/ 框架）:
- 数据源：exporters/ 下每个平台一个 .py（BaseExporter 接口），平台差异藏在文件内。
  本地-only 源（marvis / antigravity / cursor / workbuddy）在 Mac 采集；
  Win-only 源（doubao / windsurf / hermes）在 Mac 不可用、自动跳过。
- 编排：load_all_sessions() 遍历导出器 → 去重 → bucket_by_date 分桶 → 指纹幂等。
- 输出：digested/<YYYY-MM-DD>/
    _day_messages.json      （真正的消化原料：当天每条消息 + 富字段透传）
    _pending_digestion.json （AI 语义消化信号，mac→win）
    _data_fingerprint.json  （幂等哈希，防漏消化）
    summary.md             （本地结构概览，可弃副本）

语义消化（decisions/knowledge/preferences.json + 语义摘要）由 AI 完成：
  - Windows 上由 Marvis 定时任务完成;
  - Mac 上由本仓库的 WorkBuddy 自动化 / agent 读取 _pending_digestion.json 后完成。

幂等（漏消化修复）: 已消化日期仅在其『数据指纹』变化时才重聚合
（数据指纹 = 当天各会话的消息数/用户数/首条用户消息的哈希）。
无指纹的旧版已消化日首次运行仅补写指纹、不重消化。

extract_day 逻辑原属 digest_helper.py，已并入本脚本（--day 单日重抽取代旧用法）。

用法:
  python3 aggregate_mac.py            # 用当前数据源聚合（导出器每次都读实时源）
  python3 aggregate_mac.py --refresh  # 同默认（兼容 launchd 调用，导出器本就读实时源）
  python3 aggregate_mac.py --force    # 强制重算全部（清旧产物并重标待消化）
  python3 aggregate_mac.py 2026-07-09          # 单日重抽（取代 digest_helper.py <date>）
  python3 aggregate_mac.py 2026-07-07 2026-07-08
"""

import json
import re
import sys
import hashlib
from datetime import datetime
from pathlib import Path
from collections import defaultdict

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

# ── 路径（脚本相对定位，不写死用户目录）──────────────────
SCRIPT = Path(__file__).resolve()
MIND_ROOT = SCRIPT.parents[2]                 # .../Loom/scripts -> Mind
CHAT = MIND_ROOT / "Loom" / "raw" / "chat-logs"
DIGESTED = CHAT / "digested"

# 确保 scripts 目录在 path 上，便于 import exporters 框架
SCRIPTS_DIR = SCRIPT.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from exporters.base import norm_date, _text    # noqa: E402
from exporters import create_all_exporters     # noqa: E402


# ── 数据源：统一框架 ────────────────────────────────────

def load_all_sessions():
    """遍历 exporters/ 下所有导出器，汇总全量会话（内存，不落中间 JSON）。"""
    exps = create_all_exporters(MIND_ROOT / "Loom")
    sessions = []
    for e in exps:
        if not e.check_available():
            continue
        try:
            sessions.extend(e.extract())
        except Exception as ex:
            print(f"  [{e.name}] extract 失败: {ex}")
    return sessions


def dedup_sessions(sessions):
    """按 (agent, session_id) 保留消息数最多的那份（跨导出重叠）。"""
    best = {}
    for s in sessions:
        k = (s["agent"], s["session_id"])
        if k not in best or len(s["messages"]) > len(best[k]["messages"]):
            best[k] = s
    return list(best.values())


def bucket_by_date(sessions):
    """返回 {date: [per-day-session-record]}。"""
    by_date = defaultdict(list)
    for s in sessions:
        per_day = defaultdict(lambda: {"n": 0, "user": 0, "first_user": None, "samples": []})
        for m in s["messages"]:
            day = norm_date(m.get("time"))
            if not day:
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
                "source": s.get("source"),
                "n_messages": rec["n"],
                "n_user": rec["user"],
                "first_user_msg": rec["first_user"] or "",
                "user_samples": rec["samples"],
            })
    return by_date


def compute_day_fingerprint(records):
    """对单日记录做稳定指纹，用于判断『数据是否变化』（修复漏消化）。"""
    h = hashlib.sha256()
    for r in sorted(records, key=lambda x: (x["agent"], x["session_id"])):
        h.update(
            f"{r['agent']}|{r['session_id']}|{r['n_messages']}|{r['n_user']}|"
            f"{(r.get('first_user_msg') or '')[:200]}".encode("utf-8")
        )
    return h.hexdigest()


def read_fingerprint(day_dir):
    fp = day_dir / "_data_fingerprint.json"
    if fp.exists():
        try:
            return json.loads(fp.read_text(encoding="utf-8")).get("fingerprint")
        except Exception:
            return None
    return None


def write_day(day, records, fingerprint=None):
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

    # 数据指纹（用于漏消化修复：数据未变才跳过）
    if fingerprint is not None:
        (day_dir / "_data_fingerprint.json").write_text(
            json.dumps(
                {"fingerprint": fingerprint, "updated_at": datetime.now().isoformat()},
                ensure_ascii=False, indent=2,
            ),
            encoding="utf-8",
        )

    print(f"[聚合] {day}: {total_sessions} 会话, {total_msgs} 消息, agents={agents}")


def extract_day(day, sessions):
    """抽取某天『当天真实消息』，供 AI 语义消化。

    与原 digest_helper.extract_day 一致：透传 role/content/time 及
    message_seq / event_seq_anchor / tool_call_id / response_id / tool_name /
    reasoning_content（Hermes 退役后仅 WorkBuddy 提供 reasoning_content）。
    """
    out = []
    for s in sessions:
        msgs_on_day = [m for m in s["messages"] if norm_date(m.get("time")) == day]
        if msgs_on_day:
            enriched = []
            for m in msgs_on_day:
                enriched.append({
                    "role": m.get("role"),
                    "content": m.get("content"),
                    "time": m.get("time"),
                    "message_seq": m.get("message_seq"),
                    "event_seq_anchor": m.get("event_seq_anchor"),
                    "tool_call_id": m.get("tool_call_id"),
                    "response_id": m.get("response_id"),
                    "tool_name": m.get("tool_name"),
                    "reasoning_content": m.get("reasoning_content"),
                })
            out.append({
                "agent": s["agent"],
                "session_id": s["session_id"],
                "title": s["title"],
                "model": s.get("model", []),
                "messages": enriched,
            })
    return out


def write_day_messages(day, sessions):
    out = extract_day(day, sessions)
    total = sum(len(x["messages"]) for x in out)
    day_dir = DIGESTED / day
    day_dir.mkdir(parents=True, exist_ok=True)
    (day_dir / "_day_messages.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[抽取] {day}: {len(out)} 会话, {total} 条消息")


def main():
    args = sys.argv[1:]
    refresh = "--refresh" in args
    force = "--force" in args
    day_args = [a for a in args if re.fullmatch(r"\d{4}-\d{2}-\d{2}", a)]

    # refresh 仅作兼容：exporters 每次都读实时源，无需显式刷新
    _ = refresh

    sessions = load_all_sessions()
    sessions = dedup_sessions(sessions)
    if not sessions:
        print("未加载到任何会话数据。")
        return

    by_date = bucket_by_date(sessions)
    if not by_date:
        print("没有任何带时间戳的会话，无法分桶。")
        return

    # 单日模式（取代 digest_helper.py <date> ...）
    if day_args:
        for day in day_args:
            recs = by_date.get(day, [])
            fp = compute_day_fingerprint(recs) if recs else None
            write_day(day, recs, fingerprint=fp)
            if recs:
                write_day_messages(day, sessions)
            else:
                print(f"[跳过] {day}: 无该天数据")
        print("完成（单日模式）。")
        return

    print(f"\n=== 聚合 {len(by_date)} 个日期 ===")
    done = 0
    skipped = 0
    reaggregated = 0
    cleanup = ("decisions.json", "knowledge.json", "preferences.json",
               "_day_messages.json", "summary.md", "_pending_digestion.json")
    for day in sorted(by_date.keys()):
        day_dir = DIGESTED / day
        fp = compute_day_fingerprint(by_date[day])
        stored_fp = read_fingerprint(day_dir)

        if force:
            for old in cleanup:
                day_dir.joinpath(old).unlink(missing_ok=True)
            write_day(day, by_date[day], fingerprint=fp)
            write_day_messages(day, sessions)
            done += 1
            continue

        if stored_fp is None:
            write_day(day, by_date[day], fingerprint=fp)
            write_day_messages(day, sessions)
            done += 1
            print(f"[聚合] {day}: 新日期，已标记待消化")
            continue

        if stored_fp == fp:
            # 数据指纹未变 → 跳过，并清除残留待消化标记，避免对未变天重抽
            jp = day_dir / "_pending_digestion.json"
            if jp.exists():
                jp.unlink()
            skipped += 1
            print(f"[跳过] {day}: 数据未变")
            continue

        # 指纹变化 → 数据已变更 → 重聚合
        reaggregated += 1
        for old in cleanup:
            day_dir.joinpath(old).unlink(missing_ok=True)
        write_day(day, by_date[day], fingerprint=fp)
        write_day_messages(day, sessions)
        done += 1
        print(f"[重聚合] {day}: 数据已变更，重新标记待消化")

    print(f"\n完成: 新建/更新 {done} 天, 跳过 {skipped} 天（已消化）, 重聚合 {reaggregated} 天（数据变更）。")
    print(f"Digested -> {DIGESTED}")


if __name__ == "__main__":
    main()
