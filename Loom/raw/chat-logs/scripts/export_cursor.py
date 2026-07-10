#!/usr/bin/env python3
"""
Cursor 对话数据导出脚本
从 Cursor 的 state.vscdb 中提取 composer 对话数据、bubbles 和 agent 配置。
纯 Python 标准库，无第三方依赖。
用法: python3 export_cursor.py
"""

import sqlite3
import json
import os
import sys
import base64
import time
import traceback
import shutil
import tempfile
from datetime import datetime, timezone

# ============ 配置 ============
DB_PATH = os.path.expanduser(
    "/Users/ciel/Library/Application Support/Cursor/User/globalStorage/state.vscdb"
)
OUTPUT_DIR = os.path.expanduser("/Users/ciel/Mind/Loom/raw/chat-logs/exports/cursor-mac")


def safe_value(v):
    """将 sqlite 返回值转为 JSON 安全类型"""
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


def ms_to_iso(ts_ms):
    """将毫秒时间戳转换为 ISO 8601 字符串"""
    if ts_ms is None:
        return None
    try:
        dt = datetime.fromtimestamp(ts_ms / 1000.0, tz=timezone.utc)
        return dt.isoformat()
    except (ValueError, OSError):
        return str(ts_ms)


def main():
    print("=== Cursor 对话数据导出 ===")
    print(f"数据库: {DB_PATH}")
    print(f"输出目录: {OUTPUT_DIR}")

    if not os.path.exists(DB_PATH):
        print(f"错误: 数据库文件不存在: {DB_PATH}")
        sys.exit(1)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Cursor 运行时以 WAL 模式持有数据库，直接只读打开会因 -wal/-shm 不可访问而报
    # "unable to open database file"。解决：先把主库及 sidecar 复制到临时文件再打开副本。
    tmp_dir = tempfile.mkdtemp(prefix="cursor_export_")
    tmp_db = os.path.join(tmp_dir, "state.vscdb")
    copied = False
    try:
        for suffix in ("", "-wal", "-shm"):
            src = DB_PATH + suffix
            if os.path.exists(src):
                shutil.copyfile(src, tmp_db + suffix)
        copied = True
    except OSError as e:
        print(f"警告: 复制数据库失败 ({e})，回退直接打开")

    try:
        if copied:
            conn = sqlite3.connect(tmp_db)
        else:
            conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    except sqlite3.OperationalError as e:
        print(f"错误: 无法连接数据库 ({e})")
        shutil.rmtree(tmp_dir, ignore_errors=True)
        sys.exit(1)

    cursor = conn.cursor()

    # ---- 读取 cursorDiskKV 表 ----
    try:
        cursor.execute("SELECT key, value FROM cursorDiskKV")
        rows = cursor.fetchall()
    except sqlite3.OperationalError as e:
        print(f"错误: 读取 cursorDiskKV 失败 ({e})")
        conn.close()
        sys.exit(1)

    print(f"读取到 {len(rows)} 条记录")

    composer_data = {}     # composer_id -> parsed JSON
    bubble_data = {}       # composer_id -> {bubble_uuid: parsed JSON}
    agent_kv = {}          # full key -> value (safe)

    for key, value in rows:
        if key is None:
            continue
        if key.startswith("composerData:"):
            composer_id = key[len("composerData:"):]
            val = safe_value(value)
            if isinstance(val, str):
                try:
                    composer_data[composer_id] = json.loads(val)
                except json.JSONDecodeError:
                    composer_data[composer_id] = {"_raw": val}
            elif isinstance(val, dict):
                composer_data[composer_id] = val
            else:
                composer_data[composer_id] = {"_raw": str(val)}
        elif key.startswith("bubbleId:"):
            # key format: bubbleId:{composer_id}:{bubble_uuid}
            rest = key[len("bubbleId:"):]
            parts = rest.split(":", 1)
            if len(parts) == 2:
                cid, bid = parts[0], parts[1]
            else:
                cid, bid = rest, rest
            if cid not in bubble_data:
                bubble_data[cid] = {}
            val = safe_value(value)
            if isinstance(val, str):
                try:
                    bubble_data[cid][bid] = json.loads(val)
                except json.JSONDecodeError:
                    bubble_data[cid][bid] = {"_raw": val}
            elif isinstance(val, dict):
                bubble_data[cid][bid] = val
            else:
                bubble_data[cid][bid] = {"_raw": str(val)}
        elif key.startswith("agentKv:"):
            agent_kv[key] = safe_value(value)
        # 忽略其他 key（checkpointId, composerVirtualRowHeights 等）

    conn.close()
    shutil.rmtree(tmp_dir, ignore_errors=True)

    print(f"  Composer 数据: {len(composer_data)} 个")
    total_b = sum(len(b) for b in bubble_data.values())
    print(f"  Bubble 数据: {total_b} 个 (分布在 {len(bubble_data)} 个 composer 中)")
    print(f"  Agent KV: {len(agent_kv)} 个")

    # ---- 构建 composer 列表 ----
    composers = []
    for cid in sorted(composer_data.keys()):
        cdata = composer_data[cid]
        if not isinstance(cdata, dict):
            continue

        # 关联 bubbles
        associated_bubbles = []
        cid_bubbles = bubble_data.get(cid, {})
        for bid, bdata in sorted(cid_bubbles.items()):
            associated_bubbles.append({
                "bubble_id": bid,
                "data": bdata if isinstance(bdata, dict) else {},
            })

        # 补充时间信息
        time_info = {}
        raw_created = cdata.get("createdAt")
        if raw_created is not None:
            time_info["composer_created_at"] = raw_created
            if isinstance(raw_created, (int, float)):
                time_info["composer_created_at_iso"] = ms_to_iso(raw_created)
            else:
                time_info["composer_created_at_iso"] = str(raw_created)

        composers.append({
            "composer_id": cid,
            "composer_data": cdata,
            "bubbles": associated_bubbles,
            "time_info": time_info,
        })

    total_bubbles = sum(len(c["bubbles"]) for c in composers)

    # ---- 构建输出 ----
    output = {
        "total_composers": len(composers),
        "total_bubbles": total_bubbles,
        "composers": composers,
        "composer_headers": [],
        "agent_kv": agent_kv,
        "time_source": {
            "composers": "composer_data.createdAt (ms timestamp converted to ISO 8601)",
            "bubbles": "extracted from bubbleId:* keys in cursorDiskKV",
            "agent_kv": "key-value pairs from cursorDiskKV agentKv:* entries",
        },
    }

    # 写入文件
    output_path = os.path.join(OUTPUT_DIR, "cursor_export.json")
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"错误: 写入 {output_path} 失败 ({e})")
        sys.exit(1)

    # 打印统计
    print(f"\n导出统计:")
    print(f"  Composers: {len(composers)}")
    print(f"  Bubbles 总量: {total_bubbles}")
    for i, c in enumerate(composers):
        n_bubbles = len(c["bubbles"])
        created_iso = c.get("time_info", {}).get("composer_created_at_iso", "N/A")
        print(f"  Composer #{i+1}: {n_bubbles} bubbles, 创建于 {created_iso}")

    print(f"  Agent KV 条目: {len(agent_kv)}")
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
