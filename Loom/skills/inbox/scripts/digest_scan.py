"""Cron-mode digest scan: pull P0/P1 wechat groups + 公众号 near 7 days, save to JSON.

Usage (cron mode, no execute_code allowed):
    PYBIN="/d/Software/Marvis/MarvisAgent/<version>/runtime/python311/python.exe"
    "$PYBIN" "$TEMP/digest_scan.py"

Output: $TEMP/digest_raw.json  (also printed summary to stdout)

Handles the wechat_cli history quirks documented in:
  - references/wechat-cli-pitfalls.md §11  (messages: list[str] not list[dict])
  - references/wechat-cli-pitfalls.md §2   (multi-shard / --limit 200 / cross-check)
  - references/wechat-cli-pitfalls.md §9.5 (公众号 username 速查)
"""
import subprocess
import json
import os
import re
from datetime import datetime, timedelta

# TODO: macOS 适配 — PYBIN 自动检测
# 当前脚本为 Windows 设计。macOS 上无 wechat-cli / MarvisAgent 等价物，
# 以下逻辑优先从 MARVIS_PYBIN 环境变量读取，未设置时 fallback 到硬编码版本号。
# 更换 MarvisAgent 版本时需更新 fallback 中的版本号，或设置环境变量。

def _detect_pybin():
    env_pybin = os.environ.get("MARVIS_PYBIN")
    if env_pybin:
        return env_pybin, os.path.join(os.path.dirname(os.path.dirname(env_pybin)), "Lib", "site-packages")
    # fallback — Windows only
    fallback_base = r"D:\Software\Marvis\MarvisAgent\1.0.1100.219\runtime\python311"
    return os.path.join(fallback_base, "python.exe"), os.path.join(fallback_base, "Lib", "site-packages")

PYBIN, SITE = _detect_pybin()

# --- P0/P1 微信群 (username, display_name) from profile
WECHAT_GROUPS = {
    "44496844428@chatroom": "工试2527入党积极分子",
    "46083424418@chatroom": "26春【晨兴启明】志愿者",
    "56085102642@chatroom": "1️⃣🟦2025🟦蓝田四舍👑",
    "47534916721@chatroom": "2201班级群",
    "45821528209@chatroom": "工试2527",
    "45332157679@chatroom": "车辆2502班委群",
    "50264584189@chatroom": "启真车队 2026赛季大群",
    "47458616368@chatroom": "底盘车架",
    "47465025551@chatroom": "2026启真车队暑期社会实践",
    "50533694385@chatroom": "2026启真车队学生交流群",
    "54710509882@chatroom": "史纲第二小组",
    "51650535975@chatroom": "烽火四连",
    "58633801579@chatroom": "🌠2025级能源本科生",
}

# --- 公众号 (username, display_name) — see pitfalls §9.5
OFFICIAL_ACCOUNTS = {
    "gh_caca884246ed": "ZJU能小源",
    "gh_f16d677bb8c1": "浙大青志",
    "gh_4db1f4ea5cce": "蓝田青年",
    "gh_85d5c0bd629e": "蓝田学园",
    "gh_98baa1984e29": "浙江大学求是学院",
    "gh_2dd7552ab054": "浙大竺院人",
    "gh_8099d495def9": "浙大体育与艺术",
    "gh_8073fd30429d": "浙大资助",
    "gh_968dd39a4e75": "智慧树共享课",
    "gh_35bec0400e19": "E志者EVA",
    "gh_5f7fc241ccc6": "求是情报站",
    "gh_d7b2a01d31bb": "浙大微学工",
    "gh_1d4245f2e96c": "浙江大学图书馆",
    "gh_1e35a12f9fbf": "浙江大学医院",
    "gh_ace8b2467173": "浙江大学学生会",
    "gh_e9d23a6bfef2": "浙江大学CC98论坛",
    "gh_87de9dd48ebe": "我就要在浙里要饭",
}

GROUPS = {**WECHAT_GROUPS, **OFFICIAL_ACCOUNTS}

# --- Parse "messages" which is list[str] not list[dict]  (pitfalls §11)
LINE_RE = re.compile(r"^\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}(?::\d{2})?)\] (.*?): (.*)$", re.S)


def parse_messages(messages_raw):
    out = []
    for line in messages_raw:
        if not isinstance(line, str):
            line = str(line)
        m = LINE_RE.match(line)
        if m:
            ts, sender, content = m.group(1), m.group(2), m.group(3)
            out.append({"time": ts, "sender": sender, "content": content})
        else:
            out.append({"time": "", "sender": "", "content": line})
    return out


def extract_first_json_object(text):
    """Find first balanced {...} block. Avoids 'Extra data' from multi-block stdout (pitfalls §11)."""
    idx = text.find("{")
    if idx < 0:
        return None
    depth = 0
    end = -1
    for i, c in enumerate(text[idx:], start=idx):
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    if end < 0:
        return None
    return text[idx:end]


def fetch_history(name, start):
    cmd = [PYBIN, "-m", "wechat_cli", "history", name, "--start-time", start, "--limit", "200"]
    env = os.environ.copy()
    env["PYTHONPATH"] = SITE
    try:
        proc = subprocess.run(cmd, env=env, capture_output=True, text=True,
                              timeout=60, encoding="utf-8", errors="ignore")
    except subprocess.TimeoutExpired:
        return {"name": name, "error": "timeout"}
    out = proc.stdout
    js = extract_first_json_object(out)
    if not js:
        return {"name": name, "error": "no_json_object", "raw_head": out[:200]}
    try:
        data = json.loads(js)
    except json.JSONDecodeError as e:
        return {"name": name, "error": f"parse: {e}", "raw_head": js[:300]}
    msgs_raw = data.get("messages", [])
    msgs = parse_messages(msgs_raw)
    return {"name": name, "count": len(msgs), "messages": msgs}


def main():
    start = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    out_path = os.path.join(os.environ.get("TEMP", r"C:\tmp"), "digest_raw.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    results = {}
    for username, name in GROUPS.items():
        r = fetch_history(name, start)
        r["username"] = username
        results[username] = r
        if "error" in r:
            print(f"[ERR] {name}: {r['error']}", flush=True)
        else:
            last = r["messages"][-1] if r["messages"] else {}
            print(f"[OK]  {name}: count={r['count']} last={last.get('time','')}", flush=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"\nSaved to {out_path}", flush=True)


if __name__ == "__main__":
    main()
