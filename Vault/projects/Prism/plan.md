---
project: Prism
title: Prism
type: engineering
group: product
cloud: D:\Cloud\Projects\Prism
status: active
created: 2026-06-30
updated: 2026-08-17
tech: [Electron, React, TypeScript, Vite, Helm]
summary: AI Agent 工作流管理系统（Electron 桌面应用 + Helm 规则引擎）。
---

# Prism

AI Agent 工作流管理系统。通过 Helm 规则引擎编排 Agent 行为，Electron 桌面应用提供交互界面。

## Goal

构建 AI Agent 工作流管理系统——通过 Helm 声明式规则引擎编排 Agent 行为，Electron 桌面应用提供交互界面，与 Vaelis 形成差异化（Prism 偏 Agent 行为编排）。

## Roadmap

| # | 阶段 | 交付标准 |
|---|------|----------|
| 1 | Helm 核心规则 + 桌面骨架 | 规则引擎建立 + Electron 骨架完成（explore 阶段） |
| 2 | 明确与 Vaelis 分工边界 | 定位清晰化 |
| 3 | UI 交互原型 | 交互设计落地 |

## Milestones

- [x] M1：Helm 核心规则已建立
- [x] M2：Prism 桌面 App 骨架完成
- [ ] M3：明确与 Vaelis 的分工边界
- [ ] M4：UI 交互原型设计

## Status

- 当前阶段：探索期。Helm 核心规则已建立，Prism 桌面应用骨架完成
- 下一步：明确与 Vaelis 的分工边界；完善 Helm 规则覆盖范围；UI 交互原型设计

## Decisions

- 规则引擎用 Helm 而非 YAML，追求声明式配置
- 桌面端优先，暂不考虑 Web 部署
- 与 Vaelis 定位不同：Prism 偏 Agent 行为编排，Vaelis 是全栈多 Agent 平台

## Risks

- 方向待清晰化（explore 阶段）。

## References

- （待补充）

## 技术架构

| 层 | 技术 |
|---|---|
| 桌面壳 | Electron |
| 前端 | React + TypeScript + Vite |
| 规则引擎 | Helm 声明式规则文件 |
| 代码库 | D:\Cloud\Projects\Prism（有 Git） |
