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

## 技术架构

| 层 | 技术 |
|---|---|
| 桌面壳 | Electron |
| 前端 | React + TypeScript + Vite |
| 规则引擎 | Helm 声明式规则文件 |
| 代码库 | D:\Cloud\Projects\Prism（有 Git） |

## 当前阶段

探索期。Helm 核心规则已建立，Prism 桌面应用骨架完成。

## 关键决策

- 规则引擎用 Helm 而非 YAML，追求声明式配置
- 桌面端优先，暂不考虑 Web 部署
- 与 Vaelis 定位不同：Prism 偏 Agent 行为编排，Vaelis 是全栈多 Agent 平台