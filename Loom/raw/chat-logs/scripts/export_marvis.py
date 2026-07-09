#!/usr/bin/env python3
"""
Marvis 对话数据导出脚本
从 Marvis SQLite 数据库导出所有对话为 JSON 文件。
纯 Python 标准库，无第三方依赖。
用法: python3 export_marvis.py
"""

import sqlite3
import json
import os
import sys
import re
import time
import traceback
from collections import defaultdict

# ============ 配置 ============
DB_PATH = os.path.expanduser(
    "/Users/ciel/Library/Application Support/com.tencent.mac.marvis/MarvisData/User/EFCD4BECB526397CD8BDF71BECA093CE/database/data.db"
)
OUTPUT_DIR = os.path.expanduser("/Users/ciel/Mind/Loom/raw/chat-logs/exports/marvis-mac")


def sanitize_filename(title):
    """从对话标题生成安全的文件名片段"""
    if not title:
        return "Untitled"
    name = title.strip()
    name = re.sub(r'[\\/:*?"<>|]', '-', name)
    name = re.sub(r'\s+', '-', name)
    if len(name) > 40:
        name = name[:40]
    return name


def build_filename(conversation_id, title):
    """构建与已有导出一致的文件名: conv_前段_后段前3字符-Title.json"""
    # conversation_id 格式如: conv_19eddad1348_7973aebd2509
    # 文件名格式: conv_19eddad1348_797-Mac.json
    # 逻辑: 以最后一个_为界，前缀取全部，后缀取前3字符
    last_underscore = conversation_id.rfind("_")
    if last_underscore > 0:
        prefix = conversation_id[:last_underscore]
        suffix = conversation_id[last_underscore + 1:last_underscore + 4]  # 取后段前3字符
        conv_code = f"{prefix}_{suffix}"
    else:
        conv_code = conversation_id[:20]
    name_part = sanitize_filename(title)
    return f"{conv_code}-{name_part}.json"


def main():
    print("=== Marvis 对话数据导出 ===")
    print(f"数据库: {DB_PATH}")
    print(f"输出目录: {OUTPUT_DIR}")

    # 确保输出目录存在
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 检查数据库是否存在
    if not os.path.exists(DB_PATH):
        print(f"错误: 数据库文件不存在: {DB_PATH}")
        sys.exit(1)

    try:
        conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    except sqlite3.OperationalError as e:
        print(f"错误: 无法连接数据库 ({e})")
        print("尝试普通连接模式...")
        try:
            conn = sqlite3.connect(DB_PATH)
        except sqlite3.OperationalError as e2:
            print(f"错误: {e2}")
            sys.exit(1)

    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # ---- 读取所有会话 ----
    try:
        cursor.execute("""
            SELECT conversation_id, user_id, title, status, metadata,
                   created_at, updated_at
            FROM conversations
            ORDER BY created_at
        """)
        conversations = cursor.fetchall()
    except sqlite3.OperationalError as e:
        print(f"错误: 读取 conversations 失败 ({e})")
        conn.close()
        sys.exit(1)

    if not conversations:
        print("没有找到任何对话数据。")
        conn.close()
        return

    print(f"共 {len(conversations)} 个会话")

    # ---- 全局 token 汇总 ----
    global_token_by_model = defaultdict(lambda: {
        "input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0,
        "cached_tokens": 0, "total_tokens": 0, "calls": 0
    })
    grand_total_tokens = 0

    summary_list = []

    for conv_row in conversations:
        conv_id = conv_row["conversation_id"]
        title = conv_row["title"] or "Untitled"

        # 读取该会话的所有消息
        try:
            cursor.execute("""
                SELECT message_id, conversation_id, response_id, role, content,
                       tool_calls, tool_call_id, tool_name, message_seq,
                       event_seq_anchor, metadata, created_at
                FROM messages
                WHERE conversation_id = ?
                ORDER BY message_seq
            """, (conv_id,))
            messages = cursor.fetchall()
        except sqlite3.OperationalError as e:
            print(f"  警告: 读取对话 {title} 的消息失败 ({e})，跳过")
            continue

        # 读取该会话的 token 使用统计（按模型汇总）
        token_by_model = defaultdict(lambda: {
            "input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0,
            "cached_tokens": 0, "total_tokens": 0, "calls": 0
        })
        conv_total_tokens = 0

        try:
            cursor.execute("""
                SELECT model_id, input_tokens, output_tokens, thinking_tokens,
                       cached_tokens, total_tokens
                FROM llm_token_usage
                WHERE conversation_id = ?
            """, (conv_id,))
            token_rows = cursor.fetchall()
        except sqlite3.OperationalError:
            token_rows = []

        for tr in token_rows:
            model = tr["model_id"] or "unknown"
            entry = token_by_model[model]
            entry["input_tokens"] += tr["input_tokens"] or 0
            entry["output_tokens"] += tr["output_tokens"] or 0
            entry["thinking_tokens"] += tr["thinking_tokens"] or 0
            entry["cached_tokens"] += tr["cached_tokens"] or 0
            entry["total_tokens"] += tr["total_tokens"] or 0
            entry["calls"] += 1

        for model, entry in token_by_model.items():
            conv_total_tokens += entry["total_tokens"]

        # 构建消息数组
        messages_json = []
        for msg in messages:
            msg_dict = {
                "message_id": msg["message_id"],
                "conversation_id": msg["conversation_id"],
                "response_id": msg["response_id"],
                "role": msg["role"],
                "content": msg["content"],
                "tool_calls": msg["tool_calls"],
                "tool_call_id": msg["tool_call_id"],
                "tool_name": msg["tool_name"],
                "message_seq": msg["message_seq"],
                "event_seq_anchor": msg["event_seq_anchor"],
                "metadata": msg["metadata"],
                "created_at": msg["created_at"],
            }
            messages_json.append(msg_dict)

        # 构建会话 JSON
        conv_json = {
            "conversation_id": conv_id,
            "user_id": conv_row["user_id"] or "",
            "title": title,
            "status": conv_row["status"],
            "metadata": conv_row["metadata"],
            "created_at": conv_row["created_at"],
            "updated_at": conv_row["updated_at"],
            "message_count": len(messages),
            "token_usage": {
                "by_model": dict(token_by_model),
                "total_tokens": conv_total_tokens,
            },
            "messages": messages_json,
        }

        # 写入文件
        filename = build_filename(conv_id, title)
        filepath = os.path.join(OUTPUT_DIR, filename)
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(conv_json, f, ensure_ascii=False, indent=2)
        except IOError as e:
            print(f"  错误: 写入 {filename} 失败 ({e})")
            continue

        print(f"  {filename}: {len(messages)} 条消息, {conv_total_tokens:,} tokens")

        # 更新全局统计
        for model, entry in token_by_model.items():
            ge = global_token_by_model[model]
            ge["input_tokens"] += entry["input_tokens"]
            ge["output_tokens"] += entry["output_tokens"]
            ge["thinking_tokens"] += entry["thinking_tokens"]
            ge["cached_tokens"] += entry["cached_tokens"]
            ge["total_tokens"] += entry["total_tokens"]
            ge["calls"] += entry["calls"]
        grand_total_tokens += conv_total_tokens

        # 汇总条目
        summary_list.append({
            "conversation_id": conv_id,
            "title": title,
            "status": conv_row["status"],
            "message_count": len(messages),
            "total_tokens": conv_total_tokens,
            "created_at": conv_row["created_at"],
            "updated_at": conv_row["updated_at"],
            "file": filename,
        })

    conn.close()

    # ---- 写入汇总文件 ----
    summary = {
        "total_conversations": len(summary_list),
        "conversations": summary_list,
        "global_token_summary": dict(global_token_by_model),
        "grand_total_tokens": grand_total_tokens,
    }

    summary_path = os.path.join(OUTPUT_DIR, "marvis_summary.json")
    try:
        with open(summary_path, "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"错误: 写入 marvis_summary.json 失败 ({e})")
        sys.exit(1)

    print(f"\n汇总:")
    print(f"  会话数: {len(summary_list)}")
    print(f"  全局 token 总量: {grand_total_tokens:,}")
    print(f"  汇总文件: {summary_path}")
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
