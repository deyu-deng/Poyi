#!/usr/bin/env bash
# collect_mac.sh — Mac 端 chat-logs 采集 + 解析全链路
# 触发：登录时（launchd RunAtLoad）+ 每 2 小时（StartInterval）
# 职责边界：只采集 + 解析中间态，不跑 LLM 语义消化（那是 win 端的事）。
# 统一框架后整条链路由 aggregate_mac.py 一口气完成（导出器每次读实时源）。
set -euo pipefail

PY=/Users/ciel/.workbuddy/binaries/python/versions/3.13.12/bin/python3
ROOT=/Users/ciel/Mind
AGG="$ROOT/Loom/scripts/aggregate_mac.py"
LOGDIR="$ROOT/Loom/scripts/logs"
mkdir -p "$LOGDIR"

echo "[collect_mac] $(date -u +%FT%TZ) 开始：聚合 + 抽取当日消息"
"$PY" "$AGG" --refresh
echo "[collect_mac] $(date -u +%FT%TZ) 完成"
