#!/usr/bin/env python3
"""
WorkBuddy 对话导出脚本
扫描 ~/.workbuddy/projects/<project>/*.jsonl（每个文件即一个会话），
重建成规范会话 JSON，输出到 Loom/raw/chat-logs/exports/workbuddy-mac/。

相比 Marvis / Cursor，WorkBuddy 的 transcript 额外包含：
  - reasoning 事件（AI 思考过程，等价于 Hermes 的 reasoning_content）
  - function_call / function_call_result（工具调用链路）
因此这是 Phase B 中价值最高的本地-only 源（替代已退役的 Hermes）。
纯标准库实现。
用法: python3 export_workbuddy.py
"""
import json
import os
import re
import glob
import sys
from datetime import datetime, timezone

PROJECTS_DIR = os.path.expanduser("~/.workbuddy/projects")
OUTPUT_DIR = os.path.expanduser("/Users/ciel/Mind/Loom/raw/chat-logs/exports/workbuddy-mac")


def sanitize(title, maxlen=40):
    if not title:
        return "Untitled"
    name = title.strip().replace("\n", " ")
    name = re.sub(r'[\\/:*?"<>|]', '-', name)
    name = re.sub(r'\s+', '-', name)
    if len(name) > maxlen:
        name = name[:maxlen]
    return name


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except Exception:
                continue


def extract_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for p in content:
            if isinstance(p, dict):
                t = p.get("text") or p.get("input") or ""
                if t:
                    parts.append(t)
        return "\n".join(parts)
    return ""


def export_file(conv_id, path):
    events = list(read_jsonl(path))
    if not events:
        return None

    # reasoning 按 messageId 配对到后续 assistant 消息
    reasoning_by_msg = {}
    title = None
    models = set()
    for ev in events:
        t = ev.get("type")
        pd = ev.get("providerData") or {}
        if t == "reasoning":
            mid = pd.get("messageId")
            chunks = []
            for p in ev.get("rawContent") or []:
                if isinstance(p, dict) and p.get("type") == "reasoning_text":
                    chunks.append(p.get("text", ""))
            if mid:
                reasoning_by_msg[mid] = reasoning_by_msg.get(mid, "") + "\n".join(chunks)
            if pd.get("model"):
                models.add(pd["model"])
        elif t == "message":
            if pd.get("model"):
                models.add(pd["model"])
        elif t == "ai-title":
            title = ev.get("title") or ev.get("data") or title

    messages = []
    for ev in events:
        if ev.get("type") != "message":
            continue
        role = ev.get("role")
        if role not in ("user", "assistant"):
            continue
        pd = ev.get("providerData") or {}
        mid = pd.get("messageId")
        ts = ev.get("timestamp")
        time = None
        if ts:
            try:
                time = datetime.fromtimestamp(ts / 1000, tz=timezone.utc).isoformat()
            except Exception:
                time = None
        messages.append({
            "role": role,
            "content": extract_text(ev.get("content")),
            "time": time,
            "message_seq": ev.get("id"),
            "event_seq_anchor": None,
            "tool_call_id": None,
            "response_id": mid,
            "tool_name": None,
            # WorkBuddy 独有：消息级思考过程（Hermes 退役后唯一带 reasoning 的源）
            "reasoning_content": (reasoning_by_msg.get(mid) or None),
        })

    if not messages:
        return None

    head = messages[0]["content"][:60].replace("\n", " ").strip() or "workbuddy-session"
    return {
        "agent": "workbuddy",
        "session_id": conv_id,
        "title": title or head,
        "model": sorted(models) or ["unknown"],
        "source": path,
        "messages": messages,
        "stats": {
            "message_count": len(messages),
            "tool_call_count": sum(1 for e in events if e.get("type") == "function_call"),
            "models": {m: {"calls": 0, "thinking_tokens": 0, "total_tokens": 0} for m in sorted(models)},
            "total_tokens": 0,
        },
    }


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # 同 conv 可能在多个 project 目录出现，保留消息数最多的那份
    convs = {}
    for jf in glob.glob(os.path.join(PROJECTS_DIR, "*", "*.jsonl")):
        conv_id = os.path.splitext(os.path.basename(jf))[0]
        try:
            n = sum(1 for _ in read_jsonl(jf))
        except Exception:
            n = 0
        if conv_id not in convs or n > convs[conv_id][1]:
            convs[conv_id] = (jf, n)

    total_sessions = 0
    total_msgs = 0
    written = []
    for conv_id, (path, _) in convs.items():
        s = export_file(conv_id, path)
        if not s:
            continue
        fn = f"{conv_id}-{sanitize(s['title'])}.json"
        with open(os.path.join(OUTPUT_DIR, fn), "w", encoding="utf-8") as f:
            json.dump(s, f, ensure_ascii=False, indent=2)
        written.append(fn)
        total_sessions += 1
        total_msgs += s["stats"]["message_count"]

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": "workbuddy",
        "session_count": total_sessions,
        "message_count": total_msgs,
        "sessions": [],
    }
    for fn in written:
        try:
            d = json.load(open(os.path.join(OUTPUT_DIR, fn), encoding="utf-8"))
            summary["sessions"].append({"file": fn, "title": d.get("title"),
                                        "messages": d["stats"]["message_count"]})
        except Exception:
            pass

    with open(os.path.join(OUTPUT_DIR, "workbuddy_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"导出完成：{total_sessions} 个会话，{total_msgs} 条消息")
    print(f"输出目录：{OUTPUT_DIR}")


if __name__ == "__main__":
    main()
