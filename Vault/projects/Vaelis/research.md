# Vaelis · 调研与灵感

（按日期倒序。AI 调研标注 `[AI调研]`,个人灵感标注 `[灵感]`）

## 2026-08-22

### [灵感] 底座决策确认 + Marvis 行为学习（不逆向）
- 来源:与 Marvis 讨论（2026-08-22）
- 要点:
  - **底座确认继续用 Hermes Agent，不迁移**。对比过 OpenClaw（生态大但静态 skill、无学习闭环、供应链漏洞 CVE-2026-25253）、IronClaw（零信任但无学习、生态小）、AutoGPT/CrewAI/LangGraph（框架级非个人助手）。Hermes 的自改进学习闭环 + 分层记忆可插拔 + 20+ 平台 + MCP Server 模式对齐 13 条需求；已 fork 投入（去品牌化/aigw/GUI 路线/Mind provider）是真实资产。维护策略：独立分支 + cherry-pick 上游修复。
  - **对 Marvis 采用"行为学习"而非代码逆向**：腾讯闭源 ToS 禁止逆向，且逆向只能拿到"现状"拿不到"设计理念"。改为高频使用记录交互范式（卡片化结果、确认节奏、意图路由、记忆复利），翻译成 Hermes 生态能力。
  - **Marvis 交互模式拆解**（产品化包装参考）：意图按领域路由到专属子 Agent（文件/系统/App/浏览器/搜索）→ 技能按需加载（行业流程）→ 工具分层（专用>子Agent>技能>通用兜底）→ 卡片化结果（可点击可下载）→ 安全确认节奏（低风险秒办、高风险卡片确认、删除勾选卡不二次打扰）→ 记忆复利（摘要注入+历史回溯+长期偏好）→ 定时任务（自然语言建循环）→ 人设可定制 → MCP 即插即用。
  - **Vaelis 差异化结论**：底层 Hermes 克制 UI + 上层 Marvis 式结果卡片。优先落地：① 卡片化结果呈现（Hermes 现为纯文本/终端风）；② 安全确认 UX；③ 领域路由的用户无感化。

## 2026-08-21

### [灵感] Mind 记忆脑 + AI Native 生活系统
- 来源:与 Marvis brainstorming 初轮(2026-08-21)
- 要点:
  - **Mind(D:\Projects\Poyi)正式定位为 Vaelis 的记忆脑**:运行中学习到的技能、项目经验、踩坑记录、用户偏好写入 Vault/Loom;任务开始前检索历史经验,实现「越用越懂用户」。与 2026-07-19 的 Mind 原生适配(plugins/memory/mind/)衔接,P0 provider / P1 +/mind skill / P2 向量增强。
  - **AI Native 生活系统顶层构想**:核心原则「人类只负责审核和提出新想法」;12 条需求 + 5 项高级功能扩展(深夜自治 / 被动学习 / 信息猎犬 / 自我诊断升级 / 隐形管家),规格见 output/AI-Native-Life-System-Spec-V1.md。

## 2026-07-19

### [AI调研] aigw 适配器现状与缺口
- 来源:本地验证 + `aigw/ANTIGRAVITY_VERIFIED.md`
- 要点:Antigravity 适配器已真·端到端跑通并验证消费真实额度(26 项构造测试 + 网关 REST 实测全绿);Cursor / Workbuddy 适配器仍开箱未验证(Cursor 社区成熟路线是浏览器 Cookie 转发 + 多账号轮询,Workbuddy host 未知)。属厂商 ToS 灰区,建议做账号隔离 + 限速。

### [AI调研] 跨平台构建的真实分叉点
- 来源:`apps/desktop` 构建脚本(stage-native-deps / before-pack / run-electron-builder / notarize)
- 要点:构建期按平台分的是 node-pty 原生二进制、签名公证、安装包格式;Python 后端运行时 bootstrap 进 `HERMES_HOME` venv,不在构建产物内;node-pty 无 universal 预编译,mac universal 包需手动 lipo 合并。

### [灵感] Mind 原生适配
- 要点:`plugins/memory/mind/` MemoryProvider 插件已搭框架(零核心改动),等待评审后实现真实同步逻辑(P0 provider / P1 +/mind skill / P2 向量增强)。方案见 `docs/MIND_ADAPTER_PLAN.md`。
