# Vaelis

以 AI 为核心的本地桌面工作台。通过与协调器 Agent 的自然语言对话，自动生成任务计划并调度多个专业 Agent 并行工作。Agent 以群聊形式呈现，产出在右侧预览区实时渲染。

定位：不是聊天工具，是 AI 驱动的本地工作台。

## 技术架构

| 层 | 技术 |
|---|---|
| 前端 | Tauri 2 (Rust) + React 18 + TypeScript + Vite + Tailwind + Shiki + KaTeX |
| 后端 | FastAPI + LangGraph + LangChain + Python |
| 数据库 | SQLite (aiosqlite) |
| 通信 | SSE 流式 + HTTP |
| LLM | DeepSeek / Claude / OpenAI / Ollama (ModelRouter 多供应商) |
| 扩展 | MCP Protocol + Agent 插件系统 |
| 预览 | AlphaTab (乐谱), Shiki (代码), Canvas Timeline (视频), KaTeX (数学) |

架构模式：双窗口（MainWindow 三段式 + OverlayInput Alt+/ 浮窗），双模式（Normal ↔ Focus）。状态管理用 Zustand（chatStore, agentStore, taskStore, layoutStore）。后端分层：agents、api、mcpclient、memory、multimodal、planner、rag、sandbox。

已交付 23 个 Feature，Phase 1-4 完成。

| Phase | 内容 | 状态 |
|---|---|---|
| Phase 1 | Tauri 骨架 + FastAPI + SSE + 双窗口 + Tailwind | Done |
| Phase 2 | SQLite 持久化 + SSE 消费 + Agent 头像 + Markdown 渲染 | Done |
| Phase 3 | LangGraph 编排 + 协调器 Agent + 研究员 + 出版官 | Done |
| Phase 4 | Agent 配置 + 记忆系统 + 插件管理 + 沙盒 + 音乐家/剪辑师 | Done |
| Phase 5 | PyInstaller 编译 + Tauri build 全平台 + 自动更新 | P0 待启动 |

Phase 5 被熔断器阻塞：验收未通过项需 < 5 才能进入。

## 关键决策

- UI 中完全禁止 Emoji，用 SVG/文字替代
- 所有 Agent 输出写入 workspace/exports/ 文件系统，不 inline 消息
- SSE 是唯一流式通道，禁用 WebSocket
- Sandbox/CLI 默认 require_confirm=True
- 8 个 ADR 已存档

## 品牌设计哲学

源自 Plobi 品牌路线图，Vaelis 是 Plobi 生态的全栈平台。

1. **拒绝黑盒**：AI 生成的所有脚本和文件变动留痕，用户随时中断、修改、接管
2. **极简 Token 消耗**：摒弃多 Agent API 套娃，通过本地 Workspace 下 Markdown 文件异步状态传递
3. **Liquid Glass 视觉**：深色侧边栏、无边框沉浸式，`:root` 变量压缩 UI 适配桌面窗口
4. **Search-to-Chat 主从架构**：主页极简留白，Assistant 为主控，专业 Agent 为底部 Dock 挂件

Agent 角色：Assistant（项目经理/主控）、Geek（自动化专家/执行）、Architect（系统架构师/技术选型）、Publisher（内容与音频官/双核）、Scout（情报侦察兵/外网）