---
project: Vaelis
title: Vaelis
type: engineering
group: product
cloud: D:\Cloud\Projects\Vaelis
status: blocked
created: 2026-06-30
updated: 2026-08-17
tech: [Tauri, React, FastAPI, LangGraph, MCP]
summary: Plobi 全栈多智能体总控平台（原 PlobiOS），Phase1-4 完成(23 Feature)，P5 被熔断器阻塞。
---

# Vaelis

个人 AI Agent——从 **Hermes Agent(Nous Research) fork** 而来,已去品牌化为 Vaelis。同一套 agent core 跑在 CLI、消息网关(Telegram / Discord / Slack 等约 20 个平台)、TUI,以及 Electron 桌面端。跨会话记忆(memory + skills)、委托子 Agent、定时任务、驱动真实终端与浏览器。主要通过 **plugins + skills** 扩展,而非膨胀 core。

## 技术架构

| 层 | 技术 |
|---|---|
| 桌面端 | Electron 40 + React 19 + TypeScript + Vite + Tailwind 4 + Shiki + KaTeX |
| Agent core | Python(`run_agent.py` / `hermes serve`),provider / model 抽象 |
| 本地网关 aigw | 本地 OpenAI 兼容 FastAPI 网关,聚合桌面端额度(Antigravity / Cursor / Workbuddy) |
| 通信 | SSE 流式;网关探针用 WebSocket |
| 扩展 | Plugins + Skills(核心窄腰,能力在边缘) |
| 构建 | electron-builder(mac dmg/zip、win nsis/msi、linux AppImage/deb/rpm) |

## 架构模式

- **Per-conversation prompt caching 是 sacred**:长对话复用缓存前缀;任何中途改 system prompt / 换 toolset / 重建上下文都会使缓存失效、放大成本。
- **Core 是窄腰,能力在边缘**:每个 model tool 每次 API 调用都带上,所以新核心 tool 门槛极高;新能力优先走 CLI 命令 + skill、service-gated tool、plugin、MCP server。
- **Python 后端不在构建期打进安装包**:运行时由 bootstrap 装进用户目录的 venv(`HERMES_HOME/hermes-agent/venv`),跨平台由各自安装器(`install.ps1` 等)处理。

## 关键决策

- 修真实 bug 优先;扩展走边缘(平台 / 通道 / provider / 模型 / 桌面特性都欢迎)。
- 不接**投机性基础设施**(无真实消费者的 hook / 扩展点)。
- 非密钥配置进 `config.yaml`,`.env` 只放密钥(API key / token / 密码)。
- 无 opt-in 门控前不做出站遥测 / 归因。
- 插件在自己的目录,走 ABC / hooks,不碰 core 文件。
- 贡献者署名保留:外部工作用 cherry-pick(rebase-merge),让作者留在 git 历史里。

## 当前状态

- 仓库:`github.com/deyu-deng/Vaelis`(公开);历史已重写为 fresh-root 单条提交,`main` = `5b874fb5c`。
- 分支:`main`(集成)/ `mac`(Mac 侧常驻工作分支,HEAD `e289b4daf` 已完成 `website/` Docusaurus 文档站 rebrand)/ Windows Agent 独立分支,做完再 merge 回 `main`。
- 去品牌化:README、LICENSE(保留 MIT 派生声明)、`website/` 已 rebrand;`NOTICE` 保留(法律要求)。**故意保留**的功能标识符(改了会崩构建):`hermes` 命令名、`~/.hermes` 路径、`hermes_cli` 模块、`hermes-agent` 包名。`backup/`(旧 Plobi 归档)仅本地、未进 git。
- aigw 网关已真·端到端验证消费真实额度(Antigravity 适配器按已验证协议重写,26 项构造测试 + REST 实测全绿);Cursor / Workbuddy 仍开箱未验证可用。
- 跨平台构建分叉点:构建期按平台分的是 **node-pty 原生二进制(per target arch)**、**签名与公证**(Mac Apple notarization / Win Authenticode)、**安装包格式**;源码一份;Python 后端运行时 bootstrap,不算构建产物。
