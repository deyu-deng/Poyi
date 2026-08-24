---
project: Mind
title: Mind
type: engineering
group: system
status: active
created: 2026-03-01
updated: 2026-08-17
tech: [Obsidian, Git]
summary: 个人知识操作系统（Mind 仓库自身），权威入口 AGENTS.md；愿景与评分见 Loom/meta/governance/IDEAL.md。
---

# Mind

> 本仓库即 Mind 系统本身。这里是它的开发进度页；系统结构与规则以 `AGENTS.md` 为准。

## Goal

无摩擦捕获 → 可链接可复利的知识 → 主动辅助学习与项目管理。对标 claude-obsidian：继承其 Wiki 能力，补齐底层基础设施（transport / hooks / verifier / hybrid retrieval / Canvas / wiki-mode）。

## Roadmap

- [x] hybrid retrieval（BM25 + contextual prefix + cosine rerank）→ `wiki-retrieve` skill 已落地
- [x] Canvas 可视化（JSON Canvas 1.0）→ `canvas` skill 已落地
- [x] wiki-mode 四模式（LYT / PARA / Zettelkasten / Generic）→ `wiki-mode` skill 已落地
- [x] verifier 审计脚本（已实现，尚未接入 git pre-commit 钩子）
- [ ] 基础设施神经系统：transport 抽象 / wiki-lock + hooks（多 writer 锁）
- [ ] 多模型客户端（接 Claude / Gemini / Cursor）

## Milestones

- [x] M1：wiki 三目录（entities/sources）填充真实页 SRTP / Cursor / Antigravity / Aminer
- [x] M2：mac chat-log 消化管线闭环
- [ ] M3：verifier 接入 git pre-commit 钩子
- [ ] M4：transport 抽象层落地

## Status

- 当前阶段：活跃。双 meta 对齐修复完成（AGENTS 平台中立 + Meta.mac/win 覆盖层）；P1/P2 管线已闭环
- 下一步：transport 抽象层（最高痛）；wiki-lock + PostToolUse hooks；多模型客户端；将 `verifier.py` 接入 git pre-commit 钩子

## Decisions

- Vault 与 Loom 双轨分离，Vault 不写 AI 元注释
- 平台中立：活文档一律 `<MIND_ROOT>`，设备事实进 `Meta.<os>.md`
- 单一事实源：身份在 profile，路径在 `AGENTS §0`，内在在 Persona

## Risks

- 语义消化依赖 WorkBuddy 每日 4:00 运行，未开则滞后 ≤1 天
- `verifier.py` 尚未接入 pre-commit 钩子，规格↔磁盘审计未自动守护

## References

- `AGENTS.md` §0 / §4（路径与项目治理）
- `Loom/meta/governance/IDEAL.md`（愿景与评分口径）

## 概览

| 项 | 值 |
|---|---|
| 状态 | 活跃 |
| 类型 | 系统 / 基础设施 |
| 架构 | 双轨：Loom（AI 工作区）+ Vault（人协作区），零污染分离 |
| 健康分 | 结构~8 / 内容~7 / 管线~8 / 新鲜~5 / 可信~8 / 神经系统~3（详见 `Loom/meta/governance/IDEAL.md`，均为估算，2026-07-12 口径）|

## 已完成

- P1：wiki 三目录（entities/sources）填充真实页 SRTP / Cursor / Antigravity / Aminer，已提交 + 推送
- P2：mac chat-log 消化管线闭环（aggregate_mac.py + launchd 3:00 + WorkBuddy 4:00，21 天 lag=0），已提交 + 推送
- 元项目登记：Mind 进入 `Vault/projects/`，建立本看板（本机，待推送）
