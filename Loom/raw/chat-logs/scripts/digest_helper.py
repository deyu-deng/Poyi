#!/usr/bin/env python3
"""
digest_helper.py —— 语义消化辅助工具。

为某个日期抽取「当天真实消息」（而非 300 字样本），写入:
  digested/<YYYY-MM-DD>/_day_messages.json

结构:
  [ {agent, session_id, title, model, messages:[{role, content, time,
     message_seq, event_seq_anchor, tool_call_id, response_id, tool_name}]}, ... ]

供 AI 读取后产出 decisions/knowledge/preferences.json + 语义 summary。
复用 aggregate_mac 的解析与去重逻辑，保证与聚合口径一致。
透传 Phase A 恢复的字段（seq/anchor/工具链/模型），让消化层可用。

用法:
  python3 digest_helper.py 2026-07-09
  python3 digest_helper.py 2026-07-07 2026-07-08 2026-07-09
  python3 digest_helper.py --all        # 处理所有带 _pending_digestion.json 的日期
"""

import sys
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
# aggregate_mac.py 位于 Loom/scripts/，与本脚本（Loom/raw/chat-logs/scripts/）不同目录
MIND_ROOT = HERE.parents[3]                 # .../Loom/raw/chat-logs/scripts -> Mind
AGG_SCRIPTS = MIND_ROOT / "Loom" / "scripts"
sys.path.insert(0, str(AGG_SCRIPTS))
import aggregate_mac as am  # noqa: E402


def extract_day(day):
    sessions = am.load_all_sessions()
    # 与 aggregate_mac 一致去重
    best = {}
    for s in sessions:
        k = (s["agent"], s["session_id"])
        if k not in best or len(s["messages"]) > len(best[k]["messages"]):
            best[k] = s
    sessions = list(best.values())

    out = []
    for s in sessions:
        msgs_on_day = [m for m in s["messages"] if am.norm_date(m.get("time")) == day]
        if msgs_on_day:
            # 透传消息层字段：role/content/time 之外，保留 seq/anchor/工具链（Phase A 字段恢复）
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
                    # Hermes 独有：消息级思考过程（Marvis 缺失，Phase B 关键增量）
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


def main():
    args = sys.argv[1:]
    if not args:
        print("用法: digest_helper.py <date> [<date> ...] | --all")
        sys.exit(1)

    if args == ["--all"]:
        days = sorted(
            p.parent.name
            for p in (am.DIGESTED).rglob("_pending_digestion.json")
        )
    else:
        days = args

    if not days:
        print("没有需要抽取的待消化日期。")
        return

    for day in days:
        msgs = extract_day(day)
        total = sum(len(x["messages"]) for x in msgs)
        day_dir = am.DIGESTED / day
        day_dir.mkdir(parents=True, exist_ok=True)
        out_path = day_dir / "_day_messages.json"
        out_path.write_text(json.dumps(msgs, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[抽取] {day}: {len(msgs)} 会话, {total} 条消息 -> {out_path.name}")


if __name__ == "__main__":
    main()
