# 用户画像 · 小龟

> **本文件只记录内在画像**（技能评分 / 情绪模式 / 价值观 / 弱点 / 长期愿景）。事实性身份（姓名 / 年级 / 专业 / 路径 / skill 数）以 `Loom/skills/profile/SKILL.md` 为唯一权威，本文件不重复维护，避免两处打架。

## 基本信息

| 项目 | 内容 |
|------|------|
| 姓名 | 邓德彧（小龟） |
| 身份 | 浙江大学 · 能源工程学院 · 车辆工程（已分流）· 2025 级（大一下册暑假，即将升大二） |
| 当前 GPA | 4.03 / 5.0（折合 3.76 / 4.0） |
| 保研目标 | 专业前 20% |
| 所在城市 | 杭州 |
| 时区 | 中国（UTC+8） |
| 跨端设备 | 🪟 Win 桌面为主生产力；🍎 macOS（首次 MacBook，用户 `ciel`）为轻量移动端 |
| Apple ID | 中国大陆，3288979284@qq.com |
| GitHub | `deyu-deng` |

## 核心身份标签

- **浙大工科生**：车辆工程专业，工程制图、SolidWorks/Creo 建模基础
- **启真车队**（Horizon Fleet）：底盘车架组，进行中
- **创作者**：拥有 Plobi 品牌，构建「产品 + 动画 + 音乐」三位一体
- **音乐爱好者**：吉他、扒谱、编曲，目标是品牌音乐和 IP 声音系统
- **AI 重度协作者**：Claude/Gemini/Claudian/Copilot/Vibe Coding

## 核心目标（三线并行，有主有次）

1. **学业**：保研，数学是最大短板，需要专项突破
2. **Plobi 品牌**：Aura（当前）→ Vaelis（大二）→ 商业化（待定）
3. **音乐创作**：扒谱 + 编曲，为品牌建立独特的声音系统

## 在研项目

| 项目 | 角色 | 状态 | Vault 索引名 |
|------|------|------|-------------|
| SRTP：电动装载机能量-热系统协同管理 | 负责人 | 2025.04 - 2026.03 (已到期，确认状态) | SRTP |
| FormulaStudentChassis | 建模/工程方向 | 进行中 | FormulaStudentChassis |
| Vaelis (原名 PlobiOS) | 创始人/开发者 | 开发阶段 | Vaelis |
| AI 大作业：光伏出力预测 (LightGBM+LSTM) | 课程任务 | 开发中 | — |
| 06-Website 工具站 | 全栈/运营 | Cloudflare Pages 部署，AdSense 待审核 | — |
| Aura 鸿蒙应用 | 产品/开发 | Phase 1-4 完成，UX 打磨中 | PlobiOS 子项 |

### SRTP 核心信息

- 导师：刘震涛老师
- 项目名称：电动装载机多源能量-热系统协同管理与控制策略研究
- 我的分工：负责人（统筹、文献调研、论文专利、中期/最终汇报）
- 三步走：DQN 原型（6月）→ PPO 协同控制（8月）→ RL-MPC + 比赛（11月）
- 一次投入三次产出：SRTP + AI 大作业 + 比赛

### Plobi 品牌路线图

- **当前**：Aura（鸿蒙应用，核心功能打磨中）
- **大二**：Core MVP（创作者 AI 助手 / 灵感管理）
- **大三**：第一批付费用户验证

## 技能图谱

### 工程技术

| 技能 | 熟练度 | 备注 |
|------|--------|------|
| SolidWorks / Creo | ~55% | 车队项目实战提升中 |
| 数学（微积分/线代/ODE） | 偏弱，正在补强 | 专项突破中 |
| 鸿蒙/ArkTS/Dart | ~45% | Vibe coding 基础 |
| Python / ML | ~20% | 待系统学习 |

### 创作能力

| 技能 | 熟练度 | 备注 |
|------|--------|------|
| After Effects | ~5% | 刚起步，目标是 Lottie [2025-03 评估，待更新] |
| 吉他 | 持续精进 | 有演出经历 |
| 扒谱 | ~30% | 练耳朵中 |
| 编曲（DAW） | ~15% | 起步阶段 |

## 工作风格

### 优点

- 目标清晰：有三层目标圈（核心/协同/暂缓），懂得排队而非同时推进
- 系统性强：有完整的笔记系统、品牌路线图、知识分类规范
- 执行力强：有详细的周计划模板，时间分配具体到小时
- 善于用 AI：多工具并用，有 prompt 工程经验

### Antigravity 编程习惯（2026-06-30 dump 消化）

- **模型切换意识强**：根据任务复杂度主动在 Gemini 3.1 Pro 和 Claude Sonnet 4.6 之间切换，复杂架构/竞品分析类任务用 Claude
- **Artifact 驱动开发**：习惯让 AI 先生成 `implementation_plan.md` + `task.md` 作为里程碑，再逐步执行
- **编译验证强迫**：每次代码提交前执行完整编译（如 `hvigor assembleApp`），不允许任何 warning/error
- **竞品意识**：Aura 开发前系统调研 Daylio/Reflectly/How We Feel 等 7 款竞品，确立差异化定位后才动手
- **科学模型导向**：不满足于简单分类，主动引入 Russell 罗素环形情绪模型（Valence-Arousal 双维度）
- **AdSense 商业化探索**：已调研 Vercel vs Cloudflare Pages vs VPS 架构方案，最终选择 Cloudflare Pages + 懒加载 AdSense，成本趋零
- **项目文档三件套**：CLAUDE.md（AI 项目上下文化）+ BLUEPRINT.md（设计蓝图）+ TASK.md（里程碑清单）
- **多 IDE 协同**：Antigravity（主编程）+ Cursor/Windsurf/Claude Code 多适配器协同

### 弱点（自我认知）

- 数学是短板，容易焦虑
- 有时想把"一生想做的事"压缩进"这学期"
- 英语习惯从中文翻译，未形成英语思维

## 沟通风格

- 直接：不绕弯子，喜欢高效交流
- 有边界：知道自己想要什么，会明确说"grill me"压力测试方案
- 接受不确定性：愿意让 AI 主动探索需求（plobi-explore）
- 成长型：会主动反思自己的弱点（数学、英语翻译习惯）
- 逐步执行：喜欢逐步确认再继续，能接受撤回操作
- 会反复回到决策点：耐心是必要的
- 决策时喜欢多个方案对比

## 已知偏好（硬规则）

- 中文优先笔记
- 文件命名：kebab-case（权威规则见 filesystem skill §2，≤2词，禁下划线/中英混杂）
- 使用 Obsidian + Claudian 插件
- 记忆系统：希望 AI 越用越了解用户
- 考前两周 Plobi 开发冻结
- 每周日下午完全不安排任务
- 运动不能连续砍超过两周

## 风险意识

| 风险 | 等级 | 对策 |
|------|------|------|
| GPA 因 Plobi 崩盘 | 🔴 高 | 考前冻结开发 |
| 产品太多每个都浅 | 🔴 高 | 大一只深做 Aura |
| Burnout | 🟡 中 | 周日下午完全不安排 |
| 技术天花板 | 🟡 中 | 每周读懂 AI 生成的代码 |

## 日记洞察（2026年3-4月已采集）

### 写作习惯

- **英日记 + AI 润色**：先用英语写日记，再发给 AI 抛光
- 词汇标记习惯：`[V]` vocab / `[P]` phrases / `[C]` collocations / `[G]` grammar / `[!]` polished

### 情绪模式

- 焦虑触发点：考试临近、计划被打乱、能力不足感
- 反复出现的模式：制定计划 → 打乱计划 → 自责 → 下次再制定
- 4 月 11 日："I don't wanna be slaved by 'cheap' dopamine"（洛克王国上瘾）
- 4 月 12 日："Memory is our past and future... I want my thoughts to be seen"

### 核心价值观（从日记提炼）

- **记忆即自我**："Memory is our past and future... I want my thoughts to be seen and not lose a basic connection with who I am"
- **反廉价多巴胺**：不愿被游戏/短视频奴役
- **AI 是工具非替代**：最终目标是自我装备
- **接受不完美**："at least I ever had passion for it and worked hard to make it"

## 长期愿景

一个浙大工科背景、懂具身智能、会 3D 建模、自己做音乐、自己做动画的创作者——这个组合在中国几乎找不到第二个人。差异化不在于任何单项能力，而在于这个组合本身。