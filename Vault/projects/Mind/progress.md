# Mind · 进度

> 最后更新：2026-08-17

## Status

- 当前：双 meta 对齐修复完成（AGENTS 平台中立 + Meta.mac/win 覆盖层）；P1/P2 管线已闭环
- 阻塞：无硬阻塞；语义消化依赖 WorkBuddy 每日 4:00 运行，未开则滞后 ≤1 天
- 下一步：推进 transport 抽象（最高痛）；将 `verifier.py` 接入 git pre-commit 钩子（当前钩子仅做 wiki-lint，规格↔磁盘审计尚未自动守护）

## Sprint

| 日期 | 任务 | 状态 |
|------|------|------|
| — | transport 抽象层（最高痛） | ⬜ |
| — | wiki-lock + PostToolUse hooks（多 writer 锁） | ⬜ |
| — | 多模型客户端（接 Claude / Gemini / Cursor） | ⬜ |
| — | Win 脚本 `D:/Projects/Poyi` → `<MIND_ROOT>` 统一 | ⬜ |
| — | `verifier.py` 接入 git pre-commit 钩子 | ⬜ |

## Log

### 本期完成

- P1：wiki 三目录（entities/sources）填充真实页 SRTP / Cursor / Antigravity / Aminer（已推送）
- P2：mac chat-log 消化管线闭环（已推送）
- 元项目登记 + 统一格式看板建立（待推送）

### 历史日志

- 2026-07-19：技能碎片化教训。Agent 将项目文档格式规范错误地新建为独立 `project-docs` skill，用户指出后纠正为合并进 `newproject` v2.0.0。据此在 AGENTS.md §5 新增"技能修改优先于新建"规则，审计日志永久记录。skill 数量回退至 25（当时值；后续 save 合并后当前 21 个，见 2026-08-17）。
- 2026-08-17：看板过期项修正——路线图/待办中已落地的 `wiki-retrieve`/`canvas`/`wiki-mode` 划为已完成；`verifier` 脚本已实现（未接入 pre-commit 钩子）；删除已消失的 `claude-obsidian-source/` 幽灵目录待办；技能整合后当前 21 个（AGENTS.md 声明）；IDEAL.md 引用路径补 `governance/`。
- 2026-07-12：Mind 登记进 `Vault/projects/`，按统一模板重建看板
- 2026-07-09：双 meta 对齐修复（AGENTS 平台中立 + 设备覆盖层）
