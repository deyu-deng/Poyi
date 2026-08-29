# Vaelis · 进度

> 最后更新：2026-08-24

## Status

- 阶段：规划落地期。仓库 fresh-root 重写完成（`main` = `5b874fb5c`）；aigw 网关端到端验证通过；mac 分支去品牌化收尾
- 进行中：mac 分支持续开发（Mac 侧功能、去品牌化收尾）；Windows Agent 独立分支并行开发
- 阻塞 / 待定：`website/` 文档改写（~98 篇 Hermes 特性文档）；`prebuild.mjs` 的 skills-index 端点改为 Vaelis 自有端点或移除；`favicon.*` 换成 Vaelis 图标；决定是否删除本地 `backup/`（69M 旧 Plobi 归档）；发布前把 `mac` merge 回 `main`，并从 `main` 出双平台构建
- 下一步：推进 MVP 五层闭环（采集→画像→规划→执行→验证）；解决待拍板决策（①通知通道 ②chatlog 常驻 ③钉钉接入 ④增量消息识别规则）

## Sprint

| 日期 | 任务 | 状态 |
|------|------|------|
| 2026-08-21 | brainstorming 定方向（AI Native 生活系统 + Mind=记忆脑） | ✅ |
| 2026-08-22 | 底座决策 + 行为学习（继续 Hermes / Marvis 路线） | ✅ |
| 2026-07-19 | 文档对齐现状（plan/progress/research 校正为 Hermes fork 架构） | ✅ |
| — | mac 分支持续开发 | 🔄 |
| — | Windows Agent 独立分支并行开发 | 🔄 |
| — | `website/` 文档改写（~98 篇 Hermes 特性文档） | ⬜ |
| — | `mac` merge 回 `main` + 双平台构建 | ⬜ |

## Log

### 2026-08-21 — brainstorming 定方向

- 完成：与 Marvis 首轮 brainstorming，确定「AI Native 生活系统」顶层构想（人类只负责审核和提出新想法；12 条需求 + 5 项高级扩展），规格落盘 `output/AI-Native-Life-System-Spec-V1.md`
- 完成：确定 **Mind(D:\Projects\Poyi) = Vaelis 记忆脑**：运行中学习到的技能/经验/偏好写入 Vault/Loom，任务前检索复用；与 `plugins/memory/mind/` MemoryProvider 适配衔接（P0 provider / P1 +/mind skill / P2 向量增强）

### 2026-08-22 — 底座决策 + 行为学习

- 完成：开源底座对比收口：**继续用 Hermes Agent 不迁移**（vs OpenClaw/IronClaw/AutoGPT/CrewAI/LangGraph；Hermes 学习闭环+分层记忆+20+ 平台+MCP 对齐需求；fork 投入为真实资产；独立分支 + cherry-pick 上游修复）
- 完成：**Marvis 行为学习路线确认**（不代码逆向）：高频使用记录交互范式 → 提炼体验范式 → 翻译为 Hermes 能力 → 合规记入文档。拆解要点（卡片化结果/确认节奏/意图路由/记忆复利/定时任务/人设定制/MCP 扩展）已入 research.md
- 完成：Vaelis 差异化结论：底层 Hermes 克制 UI + 上层 Marvis 式结果卡片；优先落地①卡片化结果 ②安全确认 UX ③领域路由无感化

### 2026-07-19 — 文档对齐现状

- 完成：重写 `Vault/projects/Vaelis` 下 plan / progress / research，从过时的「Tauri 2 + LangGraph 工作台(Plobi)」描述校正为当前真实架构（Hermes Agent fork：Electron 40 + React 19 + aigw 网关 + electron-builder）

### 近期已完成（复核）

- 2026-07-13：aigw Antigravity 适配器端到端验证通过，真实消费额度（26 项构造测试 + 网关 REST 实测全绿）
- 2026-07-14：全量历史重写为 fresh-root 单提交 `5b874fb5c`；删 `vaelis-dev` 重建 `deyu-deng/Vaelis`；建 `mac` 分支；`website/` rebrand 推 `mac`（`e289b4daf`）
- 2026-07-16：梳理构建 / 跨平台差异（node-pty 原生、electron-builder 签名、Python 运行时 bootstrap）
