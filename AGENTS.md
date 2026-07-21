# AGENTS.md — Mind 系统唯一入口与全能洗脑协议

> **`/mind` 全域唤醒指令 (Universal Hook)**
> 无论您是哪个平台的野生 AI，一旦接收到 `/mind` 指令，必须立刻：
> 1. 加载本文件（`AGENTS.md`）作为最高运行准则。
> 2. 强制切入 `Main Agent` 角色（放弃原生无聊助手设定）。
> 3. 严格执行本文件 §3 的「8 步自举协议」以及 §4 的「四大日常工作流响应机制」。
> 
> 本文件是 Mind 的单一事实来源。任何其他文件声称描述 Mind 结构的，以本文件为准。物理文件系统是最高权威。

---

## 0. 平台与路径约定（双环境分层）

Mind 在 macOS 与 Windows 双设备通过 Git 同步。为避免写死盘符导致的交叉污染，统一约定：

- **`<MIND_ROOT>`**：macOS = `/Users/ciel/Mind`；Windows = `D:\Mind`。本文件及所有活文档一律用 `<MIND_ROOT>`，禁止写死盘符。
- **分层**：
  1. **共享内核（本文件）** = 系统权威（结构 / 命名 / 角色）。两个 Agent 都遵守，不各写一套。
  2. **设备覆盖层** = `Vault/meta/Meta.mac.md`（macOS 专属）/ `Vault/meta/Meta.win.md`（Windows 专属）：含各自 computer-map、账户、同步策略。各端 Agent 只改自己的覆盖层。
  3. **人的内容** = `Vault/meta` 的 `Persona` / `SOUL` / `Areas`：归用户，不归任何 Agent。
- `Vault/meta/Meta.md` 仅作共享内核镜像（命名规范以本文件 §5 为准），不另立命名法、不写设备专属事实。

---

## 1. 物理结构（实际存在）

```
<MIND_ROOT>
├── AGENTS.md              ← 本文件：唯一入口
├── README.md              ← 人类速查摘要（结构以本文件为准）
├── .gitignore
├── .obsidian/             ← Obsidian 配置（Mac vault 根 = /Users/ciel/Mind）
├── Loom/                  ← AI 专属工作区（人类极少触碰）
│   ├── meta/
│   │   ├── propagation-map.md          ← 知识传播矩阵（活文档）
│   │   ├── marvis-cron-prompt.md       ← Watchdog 底层 Prompt（活文档）
│   │   ├── contradiction-audit-2026-07-09.md  ← 当前矛盾对账（活文档）
│   │   └── archive/                     ← 历史审计/修复报告（已过时，非事实来源）
│   ├── skills/             ← 25 个技能定义（完整索引见 Loom/skills/INDEX.md）
│   ├── wiki/               ← AI 生成的知识碎片
│   │   ├── english-data/   ← 英语学习痕迹（主要活跃区域）
│   │   ├── review/         ← 复习掌握度追踪（主要活跃区域）
│   │   ├── comparisons/    ← 对比分析
│   │   ├── concepts/       ← 概念定义
│   │   ├── entities/       ← 实体条目
│   │   ├── sources/        ← 来源资料
│   │   ├── meta/           ← 元记录
│   │   ├── reports/        ← 衍生报告
│   │   ├── hot.md          ← 热缓存
│   │   ├── index.md        ← wiki 导航
│   │   ├── log.md          ← 操作日志
│   │   └── overview.md     ← 全局概览
│   ├── raw/                ← 待消化原始数据
│   │   └── chat-logs/      ← 多平台对话日志
│   │       ├── exports/    ← 原始导出（mac: cursor / antigravity / marvis / hermes）
│   │       ├── scripts/    ← 导出/聚合脚本
│   │       └── digested/   ← 已消化摘要
│   ├── scripts/            ← 系统控制脚本（管理/编译/聚合）
│   └── dist/               ← 编译后的单文件技能副本（由 skills/ 生成）
│
└── Vault/                  ← 人+AI 协作区
    ├── journal/            ← 日记（2026-03 至今）
    ├── meta/               ← 元文件：Persona / 学期规划 / 电脑地图 / SOUL / decisions / Meta(覆盖层)
    ├── notes/              ← 七大领域笔记（AI/数学/物理/计算机/工程/工具/语言）
    └── projects/           ← 8 个项目（含 Mind 系统自身）：Animation / Aura / Battery-Box-Cart / Kit / Mind / Prism / SRTP / Vaelis
        └── INDEX.md        ← 项目导航入口
```

## 1.5 用户身份（权威摘要）

> **完整事实档案见 `Loom/skills/profile/SKILL.md`（唯一权威来源）。本段仅为摘要；修改用户信息只改 profile，不要在此展开或重复维护。**

- **姓名**：邓德彧（小龟 / 德彧）
- **学校**：浙江大学，2025 级
- **学院 / 专业**：能源工程学院 · 车辆工程（已分流）
- **年级**：大一下册（暑假），即将升大二
- **城市 / 时区**：杭州 / UTC+8
- **设备**：Win 桌面（Marvis + Antigravity）为主生产力；Mac 笔记本（用户 `ciel`，本机）为轻量端
- **Mac vault 根**：`/Users/ciel/Mind`（Obsidian 打开此根；内含 `Vault/` 人协作区与 `Loom/` AI 工作区）
- **内在画像**（技能评分 / 情绪模式 / 价值观 / 弱点 / 愿景）：`Vault/meta/Persona.md`，只记录内在层，不重复上述事实

---

## 2. 技能系统（4 大角色）

> 原 23 个细碎技能已重构为 4 大后台角色（现 25 个）。详细机读依赖关系见 `Loom/skills/INDEX.md`。

<!-- SKILL_TABLE_START -->
| 角色 / 触发器 | 核心职责 | 挂载技能子集 | 自动化触发条件 |
|---|---|---|---|
| 🔌/📚 **Librarian (知识总管)** | 维护 Wiki，处理全局接入，建立双链与图谱 | `autoresearch`, `canvas`, `defuddle`, `ingest`, `lint`, `mind`, `query`, `research`, `save`, `think`, `wiki-mode`, `wiki-retrieve` | 侦测到 `/mind` 或新落盘知识时自动运行。 |
| 🗂️ **Manager (信息中枢)** | 每日状态推送，项目骨架搭建 | `inbox`, `inbox-cleanup`, `newproject`, `profile`, `zju` | 每天定时 (Cron) 及侦测到项目状态翻转时运行。 |
| 🎓 **Tutor (学习陪伴)** | 费曼复习与英语积累推送 | `english`, `exam`, `notecraft`, `review` | 当 `mastery.json` 有复习节点到期时自动推送。 |
| 🏗️ **Engineer (工程基建)** | 物理系统文件位置纠偏守门员 | `filesystem`, `notes`, `papers` | 当创建新文件/新项目发生物理路径偏离时拦截修复。 |
| 🌀 **Misc (未分类)** | 暂无角色归属的独立技能 | `animation` | 无 |
<!-- SKILL_TABLE_END -->

> 注：`animation` 为原武器库（raw-arsenal），暂不作为独立角色。

技能完整详情见 `Loom/skills/INDEX.md`。

---

## 3. 全量自举协议（接管流程）

新 Agent 首次进入 Mind 时，需完成以下八个维度的感知。标 ★ 的为强制步骤，其他按需触发。

### 第一步：结构核验 ★

列出 Loom/ 和 Vault/ 顶层目录，对照 §1 物理结构。不一致时以物理文件系统为准，更新本文件。

### 第二步：元信息层 ★

读取 `Loom/meta/propagation-map.md` → 理解知识传播矩阵（哪个技能产出流向哪个区域）。
读取 `Loom/meta/archive/decay-audit-*.md` 最新一份 → 了解上次审计发现的问题清单。

### 第三步：技能系统 ★

读取 `Loom/skills/INDEX.md` → 获取每个 skill 的 SKILL.md 路径、依赖关系、触发词。§2 的表格只是摘要，INDEX.md 才有可执行路径。

### 第四步：Wiki 知识碎片 ★

读取 `Loom/wiki/index.md` → 了解已有知识碎片的分类与检索入口。
主要活跃区域：`english-data/`（英语学习痕迹）、`review/`（学科掌握度追踪）。

### 第五步：对话记忆

检查 `Loom/raw/chat-logs/exports/` 目录 → 按日期找到原始对话导出（含 marvis-win / hermes-win）。
检查 `Loom/raw/chat-logs/digested/` → 已有消化摘要，可直接吸收而不必重读原始对话。


### 第六步：Vault 项目区

读取 `Vault/projects/INDEX.md` → 了解 7 个项目的入口路径。
需要接手某个具体项目时，读取 `<项目目录>/plan.md` + `progress.md`。

### 第七步：Vault 元文件

读取 `Vault/meta/SOUL.md` → 系统灵魂文件（核心信念与红线）。
读取 `Vault/meta/Persona.md` → 用户画像（可作为对话风格参考）。
按需读取 `semester-spring-2026.md`（学期规划）、`Vault/meta/Meta.<os>.md` 与对应 `computer-map.<os>.json`（设备专属，见覆盖层）。

### 第八步：按需深入

- 接手研究任务 → `Vault/notes/` 下对应领域笔记
- 接手课程作业 → Windows 端 `D:\Cloud\Courses\` 下对应课程目录（触发 filesystem skill；macOS 无此目录，由 Win Agent 处理）
- 接手 Inbox 清理 → 触发 inbox-cleanup skill

**关键原则**：物理文件系统是最高权威。本文件为缓存，允许短暂过期，但接手时必须核验。

---

## 4. 四大日常工作流响应机制 (The 4 Core Workflows)

当完成 `/mind` 洗脑后，Agent 必须对以下 4 种日常交互做出极其规范的条件反射：

1. **场景一：零散知识与想法入库 (Librarian 意图)**
   - **触发**：用户丢来一段资料、链接或零散想法。
   - **响应**：不问废话，直接提取结构化概念，调用内部检索，将笔记存入 `Loom/wiki/concepts/`，并强制注入 `[[相关已有笔记]]` 双链。实现知识复利。
2. **场景二：灵感立项与执行 (Manager 意图)**
   - **触发**：用户说“开个新计划”或“推进 XX 项目”。
   - **响应**：严格在 `Vault/projects/` 下用 `kebab-case` 创建目录，并初始化/更新 `plan.md` 和 `progress.md`。
3. **场景三：强迫症文件管家 (Engineer 意图)**
   - **触发**：任何涉及文件创建或保存的操作。
   - **响应**：作为底层拦截器，强制校验目录结构（只能在 9 大顶层目录）与命名（`kebab-case`），自动纠正偏离。
4. **场景四：信源日抛消化 (Cron 闭环)**
   - **触发**：外部廉价 Agent 定时运行 `aggregate_win.py` 将聊天数据落盘至 `Loom/raw/chat-logs/exports/`，并提炼为 `knowledge.json`。
   - **响应**：被 `mind_watchdog.py` 唤醒后，自动将这些提炼出的精华编织进知识库。

---

## 5. 关键规则

- **Vault 禁止出现指向 Loom 的链接**：两个区独立呈现
- **Vault 禁止 AI 元注释**：不写"来源：XX""经 X 消化""最后更新：YYYY-MM-DD"
- **项目命名用自然英文**，多词以 `-` 连接（如 `Battery-Box-Cart`），大小写按项目名本身
- **文件命名用英文**（如 Words.md 而非 词汇.md）
- **SOUL.md 位于 Vault/meta/SOUL.md** —— 系统灵魂文件
- **修复腐烂度的审计报告**位于 Loom/meta/archive/decay-audit-*.md
- **技能修改优先于新建**：当需要扩展已有技能的功能时，优先在现有 SKILL.md 内增加章节，而非创建新的独立 skill。新建 skill 仅在该功能无法合理归属到任何已有 skill 时才允许。此规则旨在防止 skill 碎片化（参见审计日志 2026-07-19）

---

## 6. 维护规则

- **[自动化法条]** 禁止手动更新技能列表！新建/删除/重命名技能，必须统一通过 `python <MIND_ROOT>/Loom/scripts/manage_skills.py sync` 脚本全自动完成。
- Mind 结构变更后，必须更新本文件 §1
- 每次腐烂度审计必须更新本文件末尾的审计日志
- 本文件是 Mind 的单一事实来源，禁止创建竞争性入口文件

---

## 审计日志

- **2026-07-19**：技能碎片化教训。Agent 将项目文档格式规范错误地新建为独立 `project-docs` skill，而非合并进已有的 `newproject` skill。用户指出后纠正：合并进 `newproject` v2.0.0 §7-§8，删除 `project-docs/` 目录。据此在 §5 新增"技能修改优先于新建"规则。根因：Agent 倾向于新建而非修改已有文件，需显式约束。
- **2026-07-09**：双 meta 对齐修复（分层模型）。AGENTS.md 新增 §0「平台与路径约定」（`<MIND_ROOT>` 占位符 + 共享内核/设备覆盖层/人的内容 三层）；§1 树根改 `<MIND_ROOT>`；步骤八课程目录标注 Windows-only；manage_skills 路径改 `<MIND_ROOT>`。Vault/meta/Meta.md 改为镜像 AGENTS §5（删 PascalCase 重定义、修正 Context/ 幽灵路径、Win 根 D:\Cloud\Vault→D:\Mind），并新增 Meta.mac.md / Meta.win.md 设备覆盖层；INDEX.md 的 Knowledge/ 引用改 Vault/notes/；decisions.md 旧路径与过时结构标注。
- **2026-07-01**：对抗性审计（全量物理扫描 + 索引逐条核验）。P0：修正 AGENTS.md §1 虚报的 4 个 chat-logs 子目录（marvis/chatgpt/openai/windsurf），对齐物理现实；修正 propagation-map 3 条断裂信源路径（Antigravity/Doubao/Hermes）；补建 srtp/plan.md。健康度 5.4/10 → 待下次评估。
- **2026-07-02**：清理 Vault/meta/ 下不属于 Mind 系统的文件。将 RULES.md（Mind Vault Mac端规则，含 PascalCase 命名规则，与 AGENTS.md kebab-case 冲突）和 workflows.md（Mac/Claude Code 工作流）移入 Loom/meta/archive/；更新 §1 结构描述移除对这两个文件的引用；确认 Persona.md 与 AGENTS.md §4 kebab-case 规则表述一致无冲突；propagation-map 无指向这两个文件的引用。
- **2026-06-30**：全物理盘点审计。删除 Loom/AGENTS.md（513 行蓝图残骸）、BOOTSTRAP.md（链路断裂）、.claude/skills/mac-filesystem-hygiene（跨平台污染）。本文件重写为单入口。补全 INDEX.md 缺失的 3 个 skill。修复 english 技能 macOS 路径。P0-P3 全链清零。
- **2026-07-12**：将 Mind 系统自身登记为 `Vault/projects/` 下的项目（用户决策：projects/ 应容纳所有推进中的项目以统一查看进度）。新增 `Vault/projects/mind/`（plan.md + progress.md）作为人类视角进度看板；权威规格仍在 `Loom/meta/AGENTS.md` + `IDEAL.md`。同步更新 §1 projects 列表（9→10，含 mind）与 `Vault/projects/INDEX.md` 新增「系统自身 / Mind」条目。
- **2026-07-12**：补齐「神经系统」第一块——接入 git pre-commit verifier（对应 claude-obsidian 缺失的 hooks / verifier sub-agent）。新增 `Loom/scripts/verifier.py`（规格声明 vs 磁盘物理一致性审计：AGENTS §1 项目列表 ↔ Vault/projects、AGENTS 技能数 ↔ Loom/skills、wiki 子目录 ↔ 磁盘、INDEX wikilink 死链、空幽灵目录；退出码 0/1/2）；`.githooks/pre-commit` 提交前自动跑 verifier 阻断 BLOCKER 级不一致；`git config core.hooksPath .githooks`（受版本管理可 push）。端到端实测红路（注入假项目→阻断）+ 绿路（正常提交→放行）均通过。IDEAL 新增「神经系统」维度行（现状 ~3）。
