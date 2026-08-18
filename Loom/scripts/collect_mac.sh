#!/usr/bin/env bash
# collect_mac.sh — Mac 端 chat-logs 采集 + 解析 + 推送全链路
# 触发：登录时（launchd RunAtLoad）+ 每 2 小时（StartInterval）+ 唤醒时（sleepwatcher 调 ~/.wakeup_collect）
# 职责边界：只采集 + 解析中间态，不跑 LLM 语义消化（那是 win 端的事）。
#
# 本文件被 tests/test_net_probe.sh `source` 时只暴露下方函数、不执行主流程
# （靠文件末尾的 `BASH_SOURCE[0] == $0` 守卫判断直接执行 vs 被 source）。

# ─────────────────────────────────────────────────────────────
# 网络就绪探测 + 带重试推送
# 默认用 `git ls-remote --heads origin` 探真实远端（与 push 同端点/鉴权）。
# 用 perl 的 alarm 实现可移植超时（macOS 无 GNU timeout）。
# 所有行为可由环境变量覆盖，便于对抗性测试：
#   GIT_NET_PROBE / GIT_NET_TIMEOUT / GIT_NET_MAX_TRIES / GIT_NET_BASE_WAIT / GIT_BIN
# ─────────────────────────────────────────────────────────────
git_net_probe() {
  local probe="${GIT_NET_PROBE:-git ls-remote --heads origin >/dev/null 2>&1}"
  local secs="${GIT_NET_TIMEOUT:-8}"
  # perl alarm 超时：perl 进程 exec 成 `bash -c "$probe"`，超时则 SIGALRM 杀掉该进程。
  perl -e 'alarm(shift); exec("bash","-c",shift)' "$secs" "$probe"
}

# 带重试的网络等待：返回 0 = 就绪，1 = 放弃（仍不可用）
wait_for_network() {
  local max="${GIT_NET_MAX_TRIES:-6}"
  local wait="${GIT_NET_BASE_WAIT:-3}"
  local i=0
  while (( i < max )); do
    if git_net_probe; then
      if (( i == 0 )); then
        echo "[net] $(date -u +%FT%TZ) 网络就绪（首次探测即通过）"
      else
        echo "[net] $(date -u +%FT%TZ) 网络就绪（第 $((i+1)) 次重试成功）"
      fi
      return 0
    fi
    i=$((i+1))
    if (( i < max )); then
      echo "[net] $(date -u +%FT%TZ) 网络未就绪（第 $i 次），${wait}s 后重试"
      sleep "$wait"
    fi
  done
  echo "[net] $(date -u +%FT%TZ) 网络探测 ${max} 次均失败，推迟推送"
  return 1
}

# 尝试推送：先等网络，再整合远端（多机仓库：win 可能已推过），最后 push。
# 入参：$1 = 仓库根目录（默认 $ROOT）
# 返回：0 = 推送成功；1 = 网络不可用/未推；2 = 远端拒绝或变基冲突
try_push() {
  local root="${1:-$ROOT}"
  local gitbin="${GIT_BIN:-/usr/bin/git}"
  if ! wait_for_network; then
    echo "[collect_mac] $(date -u +%FT%TZ) 网络不可用，跳过推送，下次触发重试"
    return 1
  fi
  # 多机仓库：远端可能已有 win 端推的提交。先 fetch，若本地落后则变基到
  # origin/main，否则非快进推送会被拒（这正是此前 2 个自动提交卡在本地、
  # 未上远端的根因：远端多了 win 的 skills 重构 merge）。
  set +e
  "$gitbin" -C "$root" fetch origin main >/dev/null 2>&1
  local frc=$?
  set -e
  if [ "$frc" -ne 0 ]; then
    echo "[collect_mac] $(date -u +%FT%TZ) fetch 失败，下次重试"
    return 1
  fi
  if ! "$gitbin" -C "$root" merge-base --is-ancestor "origin/main" HEAD; then
    echo "[collect_mac] $(date -u +%FT%TZ) 本地落后远端，变基到 origin/main"
    set +e
    "$gitbin" -C "$root" rebase "origin/main"
    local rrc=$?
    set -e
    if [ "$rrc" -ne 0 ]; then
      "$gitbin" -C "$root" rebase --abort >/dev/null 2>&1
      echo "[collect_mac] $(date -u +%FT%TZ) 变基冲突，已中止；请手动处理，下次重试"
      return 2
    fi
  fi
  # 注意：collect_mac.sh 主流程以 `set -e` 运行，本函数也被其 source 后调用；
  # 此处用 `set +e` 包裹，确保 push 非零退出能落入失败分支而非直接终止脚本。
  set +e
  "$gitbin" -C "$root" push
  local rc=$?
  set -e
  if [ "$rc" -eq 0 ]; then
    echo "[collect_mac] $(date -u +%FT%TZ) 已提交并推送"
    return 0
  else
    echo "[collect_mac] $(date -u +%FT%TZ) 推送失败（远端拒绝/认证等），下次重试"
    return 2
  fi
}

# ─────────────────────────────────────────────────────────────
# 主流程：仅「直接执行」时运行；被 source（测试）时不跑。
# ─────────────────────────────────────────────────────────────
if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
  set -euo pipefail

  PY=/Users/ciel/.workbuddy/binaries/python/versions/3.13.12/bin/python3
  ROOT=/Users/ciel/Mind
  AGG="$ROOT/Loom/scripts/aggregate_mac.py"
  LOGDIR="$ROOT/Loom/scripts/logs"
  mkdir -p "$LOGDIR"

  # 自包含落盘日志（无论被 launchd 还是 wakeup 调用都有记录）
  exec >> "$LOGDIR/collect-$(date -u +%Y%m%d).log" 2>&1

  echo "[collect_mac] $(date -u +%FT%TZ) 开始：聚合 + 抽取当日消息"
  "$PY" "$AGG" --refresh
  echo "[collect_mac] $(date -u +%FT%TZ) 聚合完成"

  # 仅当有实际变化时才提交 + 推送，避免空 commit 刷远端。
  # 只同步采集产物（digested/ 中间态），代码改动由手动 commit 处理。
  GIT=/usr/bin/git
  GIT_BIN="${GIT_BIN:-$GIT}"
  # 先 stage（含未跟踪的新日期目录），再比对暂存区，才能捕获「新增日期」这类纯新增。
  # 仅用 `git diff` 会漏掉未跟踪文件，导致新会话日永不提交。
  "$GIT" -C "$ROOT" add "$ROOT/Loom/raw/chat-logs/"
  if ! "$GIT" -C "$ROOT" diff --cached --quiet -- "$ROOT/Loom/raw/chat-logs/"; then
    TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
    "$GIT" -C "$ROOT" commit -m "chore(chat-logs): 自动采集同步 $TS"
    # 推送前先等网络就绪（开盖瞬间 WiFi 常未连上），就绪后再 push；
    # 仍失败（离线/远端拒绝）不阻断采集，下次触发重试。
    try_push "$ROOT"
  else
    echo "[collect_mac] $(date -u +%FT%TZ) 无变化，跳过提交"
  fi
fi
