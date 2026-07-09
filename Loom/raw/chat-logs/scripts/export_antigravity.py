#!/usr/bin/env python3
"""
Antigravity 对话数据导出脚本
扫描 brain 目录下的 transcript_full.jsonl 文件，解析并导出为 JSON。
纯 Python 标准库，无第三方依赖。
用法: python3 export_antigravity.py
"""

import json
import os
import sys
import glob
import time
import traceback

# ============ 配置 ============
BRAIN_DIR = os.path.expanduser("/Users/ciel/.gemini/antigravity/brain")
OUTPUT_DIR = os.path.expanduser("/Users/ciel/Mind/Loom/raw/chat-logs/exports/antigravity-mac")


def parse_jsonl(filepath):
    """解析 jsonl 文件，返回事件列表"""
    entries = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
                entries.append(entry)
            except json.JSONDecodeError as e:
                print(f"  警告: {filepath} 第 {line_num} 行解析失败 ({e})")
    return entries


def group_into_conversations(entries):
    """
    将事件列表按用户输入边界分组为对话片段。
    每次 USER_INPUT 开始一个新的对话轮次。
    """
    conversations = []
    current_turns = []
    current_metadata = {}

    for entry in entries:
        entry_type = entry.get("type", "")
        if entry_type == "USER_INPUT":
            # 开始新的对话轮次
            if current_turns:
                # 计算当前对话的时间范围
                timestamps = [
                    t["entry"].get("created_at")
                    for t in current_turns
                    if t["entry"].get("created_at")
                ]
                conv_obj = {
                    "turns": current_turns,
                    "metadata": current_metadata,
                    "created_at": timestamps[0] if timestamps else None,
                    "updated_at": timestamps[-1] if timestamps else None,
                }
                conversations.append(conv_obj)
            current_turns = []
            current_metadata = {}

        # 确定 role
        source = entry.get("source", "")
        if source == "USER_EXPLICIT":
            role = "user"
        elif source == "MODEL":
            role = "assistant"
        else:
            role = "system"

        turn = {"role": role, "entry": entry}
        current_turns.append(turn)

    # 处理最后一组
    if current_turns:
        timestamps = [
            t["entry"].get("created_at")
            for t in current_turns
            if t["entry"].get("created_at")
        ]
        conv_obj = {
            "turns": current_turns,
            "metadata": current_metadata,
            "created_at": timestamps[0] if timestamps else None,
            "updated_at": timestamps[-1] if timestamps else None,
        }
        conversations.append(conv_obj)

    return conversations


def main():
    print("=== Antigravity 对话数据导出 ===")
    print(f"Brain 目录: {BRAIN_DIR}")
    print(f"输出目录: {OUTPUT_DIR}")

    if not os.path.isdir(BRAIN_DIR):
        print(f"错误: Brain 目录不存在: {BRAIN_DIR}")
        sys.exit(1)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 扫描所有 transcript_full.jsonl 文件
    all_entries = []
    jsonl_pattern = os.path.join(BRAIN_DIR, "*", ".system_generated", "logs", "transcript_full.jsonl")
    jsonl_files = sorted(glob.glob(jsonl_pattern))

    if not jsonl_files:
        print("未找到 transcript_full.jsonl 文件。")
        # 尝试备用路径
        alt_pattern = os.path.join(BRAIN_DIR, "*", ".system_generated", "logs", "transcript.jsonl")
        alt_files = sorted(glob.glob(alt_pattern))
        if alt_files:
            print(f"找到 transcript.jsonl 文件 ({len(alt_files)} 个)，将使用此文件。")
            jsonl_files = alt_files
        else:
            print("错误: 未找到任何日志文件。")
            sys.exit(1)

    print(f"找到 {len(jsonl_files)} 个日志文件")

    for filepath in jsonl_files:
        brain_id = filepath.split("/brain/")[1].split("/")[0] if "/brain/" in filepath else "unknown"
        print(f"  解析: .../brain/{brain_id}/.../transcript_full.jsonl")
        entries = parse_jsonl(filepath)
        all_entries.extend(entries)
        print(f"    读取 {len(entries)} 条事件")

    if not all_entries:
        print("没有解析到任何事件数据。")
        sys.exit(1)

    print(f"总计 {len(all_entries)} 条事件")

    # 按 conversation_id 分组（transcript_full.jsonl 中可能没有显式 conversation_id，
    # 我们用 brain 目录的 id 作为 conversation_id，或者按 step_index 全局排序后
    # 按 USER_INPUT 分割）
    conversations = group_into_conversations(all_entries)

    # 构建汇总信息
    entry_types = {}
    sources = {}
    for e in all_entries:
        etype = e.get("type", "unknown")
        entry_types[etype] = entry_types.get(etype, 0) + 1
        src = e.get("source", "unknown")
        sources[src] = sources.get(src, 0) + 1

    summary = {
        "total_events": len(all_entries),
        "total_conversations": len(conversations),
        "entry_types": entry_types,
        "sources": sources,
    }

    # 计算全局时间范围
    all_timestamps = []
    for e in all_entries:
        created = e.get("created_at")
        if created:
            all_timestamps.append(created)
    time_range = {
        "earliest": all_timestamps[0] if all_timestamps else None,
        "latest": all_timestamps[-1] if all_timestamps else None,
    }

    # 构建输出
    output = {
        "total_entries": len(all_entries),
        "total_conversations": len(conversations),
        "conversations": conversations,
        "raw_entries": all_entries,
        "summary": summary,
        "time_range": time_range,
        "time_source": {
            "conversations": "inferred from raw_entries",
            "raw_entries": "each entry has created_at (ISO 8601 from transcript_full.jsonl)",
        },
    }

    # 写入文件
    output_path = os.path.join(OUTPUT_DIR, "antigravity_export.json")
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"错误: 写入 {output_path} 失败 ({e})")
        sys.exit(1)

    # 打印统计
    print(f"\n导出统计:")
    print(f"  总事件数: {len(all_entries)}")
    print(f"  对话数: {len(conversations)}")
    for conv_idx, conv in enumerate(conversations):
        turn_count = len(conv["turns"])
        user_turns = sum(1 for t in conv["turns"] if t["role"] == "user")
        assistant_turns = sum(1 for t in conv["turns"] if t["role"] == "assistant")
        created = conv.get("created_at", "N/A")
        print(f"  对话 #{conv_idx+1}: {turn_count} 轮次 (用户: {user_turns}, 助手: {assistant_turns}), 开始于 {created}")

    print(f"  事件类型分布: {entry_types}")
    print(f"  时间范围: {time_range['earliest']} ~ {time_range['latest']}")
    print(f"  输出文件: {output_path}")
    print("=== 导出完成 ===")


def run_with_retry(func, max_retries=2, delay_seconds=120):
    """带重试的执行包装器"""
    for attempt in range(max_retries + 1):
        try:
            func()
            return
        except Exception as e:
            if attempt < max_retries:
                print(f"[重试] 第 {attempt+1} 次执行失败: {e}")
                traceback.print_exc()
                print(f"[重试] {delay_seconds}s 后进行第 {attempt+2} 次尝试...")
                time.sleep(delay_seconds)
            else:
                print(f"[失败] 已重试 {max_retries} 次，仍然失败。最终错误: {e}")
                traceback.print_exc()
                sys.exit(2)
    sys.exit(1)

if __name__ == "__main__":
    run_with_retry(main)
