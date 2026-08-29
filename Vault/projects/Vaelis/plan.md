---
project: Vaelis
title: Vaelis
type: engineering
group: product
cloud: D:\Cloud\Projects\Vaelis
status: active
created: 2026-06-30
updated: 2026-08-24
tech: [Electron, React, TypeScript, Python, FastAPI, MCP, Hermes Agent]
summary: 个人 AI Agent(Hermes Agent fork,去品牌化 Vaelis)。定位贾维斯式 AI 秘书;核心窄腰+边缘扩展;Mind 为记忆脑;底座确认不迁移;UI 走 Hermes 克制风格 + Marvis 式交互卡片。
---

# Vaelis

个人 AI Agent——从 **Hermes Agent(Nous Research) fork** 而来,已去品牌化为 Vaelis。同一套 agent core 跑在 CLI、消息网关(Telegram / Discord / Slack 等约 20 个平台)、TUI,以及 Electron 桌面端。跨会话记忆(memory + skills)、委托子 Agent、定时任务、驱动真实终端与浏览器。主要通过 **plugins + skills** 扩展,而非膨胀 core。

## Goal

打造个人 AI Agent(Hermes Agent fork,去品牌化 Vaelis),定位**贾维斯式主动型 AI 秘书**:以 Mind(D:\Projects\Poyi)为记忆脑,核心窄腰 + 边缘扩展,全面对接用户生活与项目,主动推进长程任务。

## Roadmap

> Vaelis 当前处于规划落地期;顶层构想、底座决策、记忆脑方案已完成(见 `产品定位` / `MVP` / `Status`)。MVP 五层闭环为:采集层 → 画像层 → 规划层 → 执行层 → 验证层。详细阶段路线随 MVP 推进滚动展开(待补充阶段表)。

## Milestones

- [x] M1：AI Native 生活系统顶层构想定案(12 条需求 + 5 项高级扩展),规格落盘 `output/AI-Native-Life-System-Spec-V1.md`
- [x] M2：底座决策——继续 Hermes Agent 不迁移
- [x] M3：Mind = Vaelis 记忆脑 方案落地(P0 provider / P1 +/mind skill / P2 向量增强)
- [ ] M4：MVP 五层闭环跑通(采集 → 画像 → 规划 → 执行 → 验证)
- [ ] M5：多 Agent GUI 操作冲突方案落地(设备 daemon 串行调度 + 虚拟屏隔离)
- [ ] M6：双平台构建 + 发布

## Status

- 当前阶段:规划落地期。仓库 fresh-root 重写完成(`main` = `5b874fb5c`);aigw 网关端到端验证通过;mac 分支去品牌化收尾
- 进行中:mac 分支持续开发(Mac 侧功能、去品牌化收尾);Windows Agent 独立分支并行开发
- 阻塞 / 待定:`website/` 文档改写(~98 篇 Hermes 特性文档);`prebuild.mjs` 的 skills-index 端点改为 Vaelis 自有端点或移除;`favicon.*` 换成 Vaelis 图标;决定是否删除本地 `backup/`(69M 旧 Plobi 归档);发布前把 `mac` merge 回 `main`,并从 `main` 出双平台构建
- 下一步:推进 MVP 五层闭环;解决待拍板决策(①通知通道 ②chatlog 常驻方式 ③钉钉接入方法 ④增量消息识别规则)

## Decisions

- 修真实 bug 优先;扩展走边缘(平台 / 通道 / provider / 模型 / 桌面特性都欢迎)
- 不接**投机性基础设施**(无真实消费者的 hook / 扩展点)
- 非密钥配置进 `config.yaml`,`.env` 只放密钥(API key / token / 密码)
- 无 opt-in 门控前不做出站遥测 / 归因
- 插件在自己的目录,走 ABC / hooks,不碰 core 文件
- 贡献者署名保留:外部工作用 cherry-pick(rebase-merge),让作者留在 git 历史里

## Risks

- 多 Agent GUI 操作冲突(Pico 2W 单通道):设备 daemon 串行调度 + IddCx 虚拟屏显示隔离 + 窗口级输入/多 RDP 会话输入隔离
- `website/` 文档改写工作量大(~98 篇 Hermes 特性文档)
- 微信 chatlog 未接入定时/多轮调度,消费侧 digest_scan.py 仍依赖失效的 wechat-cli 路径
- 钉钉无开放 API,接入方法待落地(用户已有自研方法,代码未落地)

## References

- `research.md`(底座对比、Marvis 行为学习、决策理由)
- `output/AI-Native-Life-System-Spec-V1.md`(AI Native 生活系统顶层构想规格)

## 产品定位（2026-08-24 更新）

- **贾维斯式 AI 秘书（本轮新增）**:Vaelis 核心定位从"AI Agent"升级为**主动型 AI 秘书**——对标钢铁侠 Jarvis,注重 AI 秘书性质与主动性质,全面了解用户(而非仅项目),主动推进长程任务。
- **AI Native 生活系统**:人类只负责审核和提出新想法;12 条需求 + 5 项高级扩展(深夜自治/被动学习/信息猎犬/自我诊断升级/隐形管家),规格见 `output/AI-Native-Life-System-Spec-V1.md`。
- **Mind(D:\Projects\Poyi) = 记忆脑**:运行中学习到的技能/经验/偏好写入 Vault/Loom,任务前检索复用;对接 `plugins/memory/mind/` MemoryProvider(P0 provider / P1 +/mind skill / P2 向量增强)。**MVP 画像层直接原生适配 Mind**,不另起炉灶。
- **底座不迁移**:继续 Hermes Agent(独立分支 + cherry-pick 上游修复),vs OpenClaw/IronClaw/AutoGPT/CrewAI/LangGraph 对比结论见 research.md。
- **交互目标**:底层 Hermes 克制 UI + 上层 Marvis 式结果卡片(卡片化结果/安全确认 UX/领域路由无感化)。

## MVP:AI 秘书系统（2026-08-24 规划）

**目标**:每天基于时间安排,实时读取微信/钉钉/AI 聊天/课表信息,安排好第二天事务;第二天自主推进项目并验证,更新所有文档。

**分层架构(贾维斯式)**:
- 主秘书 Vaelis:强模型 + 长上下文 + 长期记忆(Mind),负责意图路由与长程任务。
- 多个有记忆的 Marvis:各负责领域任务闭环;Agent 为**共享资源池**(标配 5 能力:File/Computer/App/Browser/Search),Marvis 按需调度,不各自私有,避免实例爆炸。

**MVP 五层闭环**:采集层(chatlog/钉钉/AI 会话) → 画像层(Mind 统一画像) → 规划层(每晚生成明日计划) → 执行层(派 Marvis 推进项目) → 验证层(检查产物 → 更新 plan/progress 文档)。

**信息源现状(已核实)**:
- 微信:已落地 chatlog 工具链(`D:\Tools\wechat\chatlog`,数据库直读解密 + HTTP 127.0.0.1:5030),但**未接入定时/多轮调度**,消费侧 digest_scan.py 仍依赖失效的 wechat-cli 路径。
- 钉钉:学校无开放 API,用户已有自研方法,代码未落地。
- 课表:未开学,待后续接入。
- 多 Agent GUI 操作冲突:Pico 2W 单通道,方案 = 设备 daemon 串行调度 + IddCx 虚拟屏做显示隔离 + 窗口级输入/多 RDP 会话做输入隔离。

**待拍板决策**:①通知通道(桌面/IM bot/其他)②chatlog 常驻方式 ③钉钉接入方法细节 ④增量消息识别规则(规则过滤 + 模型确认混合)。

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

## 当前状态（详尽）

- 仓库:`github.com/deyu-deng/Vaelis`(公开);历史已重写为 fresh-root 单条提交,`main` = `5b874fb5c`。
- 分支:`main`(集成)/ `mac`(Mac 侧常驻工作分支,HEAD `e289b4daf` 已完成 `website/` Docusaurus 文档站 rebrand)/ Windows Agent 独立分支,做完再 merge 回 `main`。
- 去品牌化:README、LICENSE(保留 MIT 派生声明)、`website/` 已 rebrand;`NOTICE` 保留(法律要求)。**故意保留**的功能标识符(改了会崩构建):`hermes` 命令名、`~/.hermes` 路径、`hermes_cli` 模块、`hermes-agent` 包名。`backup/`(旧 Plobi 归档)仅本地、未进 git。
- aigw 网关已真·端到端验证消费真实额度(Antigravity 适配器按已验证协议重写,26 项构造测试 + REST 实测全绿);Cursor / Workbuddy 仍开箱未验证可用。
- 跨平台构建分叉点:构建期按平台分的是 **node-pty 原生二进制(per target arch)**、**签名与公证**(Mac Apple notarization / Win Authenticode)、**安装包格式**;源码一份;Python 后端运行时 bootstrap,不算构建产物。
