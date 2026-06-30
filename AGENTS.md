# AGENTS.md — Mind 系统唯一入口

> 本文件是 Mind 的单一事实来源。任何其他文件声称描述 Mind 结构的，以本文件为准。
> 物理文件系统是最高权威。本文件所有结构描述均基于实际目录扫描生成。

---

## 1. 物理结构（实际存在）

```
D:\Mind\
├── AGENTS.md              ← 本文件：唯一入口
├── README.md              ← 人类速查摘要（结构以本文件为准）
├── .gitignore
├── .claudian
├── .beacon/               ← Beacon 数据库（自动维护）
├── .claude/               ← Claude 配置 + skills 符号链接
├── .obsidian/             ← Obsidian 配置
├── .UTSystemConfig/
│
├── Loom/                  ← AI 专属工作区（人类永不触碰）
│   ├── meta/
│   │   ├── propagation-map.md          ← 知识传播矩阵
│   │   └── decay-audit-2026-06-30.md   ← 最新腐烂度审计报告
│   ├── skills/             ← 23 个技能定义（完整索引见 Loom/skills/INDEX.md）
│   ├── wiki/               ← AI 生成的知识碎片（english-data 为主要内容）
│   │   ├── english-data/   ← 英语学习痕迹
│   │   ├── review/         ← 复习掌握度追踪
│   │   ├── meta/           ← 元记录
│   │   ├── hot.md          ← 热缓存
│   │   ├── index.md        ← wiki 导航
│   │   ├── log.md          ← 操作日志
│   │   └── overview.md     ← 全局概览
│   ├── raw/                ← 待消化原始数据（articles/papers/clips/transcripts 目前均为空）
│   ├── output/             ← 衍生输出（reports/slides 目前均为空）
│   ├── chat-logs/          ← 多平台对话日志
│   │   ├── marvis/         ← Marvis 对话记录
│   │   ├── raw/            ← 待消化原始对话
│   │   ├── digested/       ← 已消化摘要
│   │   ├── chatgpt/
│   │   ├── openai/
│   │   ├── windsurf/
│   │   └── scripts/
│   ├── scripts/
│   ├── dist/
│   ├── .claude/
│   ├── .claudian/
│   ├── .obsidian/
│   └── .vault-meta/
│
└── Vault/                  ← 人+AI 协作区
    ├── inbox/              ← 暂未归类
    ├── journal/            ← 日记（2026-03 至今，17 篇）
    ├── meta/               ← 元文件：Persona / 学期规划 / 电脑地图 / SOUL / RULES / decisions / workflows
    ├── notes/              ← 七大领域笔记（AI/数学/物理/计算机/工程/工具/语言）
    └── projects/           ← 7 个项目：aura / chassis / lab / prism / srtp / vaelis / website
        └── INDEX.md        ← 项目导航入口
```

---

## 2. 技能系统（23 个，完整列表）

### 用户域技能（13）

| # | 技能 | 核心功能 |
|---|---|---|
| 1 | filesystem | 文件组织规范、路径决策、命名规则 |
| 2 | newproject | 项目骨架搭建 |
| 3 | profile | 用户画像数据 |
| 4 | inbox | 信息中枢（digest/radar/scout 三模块） |
| 5 | inbox-file-cleanup | D:\Inbox 文件批量清理归档 |
| 6 | papers | 科研文献管理（SRTP + 毕业论文） |
| 7 | notes | 笔记规范化整理 |
| 8 | NoteCraft | 双轨制笔记工作流（skeleton + tactics） |
| 9 | exam | 试卷收集与 OCR |
| 10 | zju | 浙大自动签到 |
| 11 | english | 英语学习增强（知识锚点类比法） |
| 12 | review | 主动复习系统（间隔重复 + 费曼输出） |
| 13 | animation | 动画资产库（raw-arsenal，来自 vibe-motion，待消化） |

### Wiki 核心技能（10）

| # | 技能 | 核心功能 |
|---|---|---|
| 14 | mind | Wiki 总编排器（scaffold / 路由 / hot cache） |
| 15 | ingest | 资料吞入编译 → wiki |
| 16 | query | 三层检索（hot → index → pages） |
| 17 | lint | Wiki 健康检查（10 类） |
| 18 | save | 对话归档 → wiki |
| 19 | research | 自主研究循环 |
| 20 | think | 10 原则深度思考框架 |
| 21 | canvas | Canvas 可视化图谱 |
| 22 | wiki-mode | 方法论模式切换 |
| 23 | wiki-retrieve | 混合语义检索（BM25） |

技能完整详情见 `Loom/skills/INDEX.md`。

---

## 3. 全量自举协议（接管流程）

新 Agent 首次进入 Mind 时，需完成以下八个维度的感知。标 ★ 的为强制步骤，其他按需触发。

### 第一步：结构核验 ★

列出 Loom/ 和 Vault/ 顶层目录，对照 §1 物理结构。不一致时以物理文件系统为准，更新本文件。

### 第二步：元信息层 ★

读取 `Loom/meta/propagation-map.md` → 理解知识传播矩阵（哪个技能产出流向哪个区域）。
读取 `Loom/meta/decay-audit-*.md` 最新一份 → 了解上次审计发现的问题清单。

### 第三步：技能系统 ★

读取 `Loom/skills/INDEX.md` → 获取每个 skill 的 SKILL.md 路径、依赖关系、触发词。§2 的表格只是摘要，INDEX.md 才有可执行路径。

### 第四步：Wiki 知识碎片 ★

读取 `Loom/wiki/index.md` → 了解已有知识碎片的分类与检索入口。
主要活跃区域：`english-data/`（英语学习痕迹）、`review/`（学科掌握度追踪）。

### 第五步：对话记忆

检查 `Loom/chat-logs/marvis/` 目录 → 按日期找到最近对话。
检查 `Loom/chat-logs/digested/` → 已有消化摘要，可直接吸收而不必重读原始对话。
其他平台对话（chatgpt/openai/windsurf）作为补充参考。

### 第六步：Vault 项目区

读取 `Vault/projects/INDEX.md` → 了解 7 个项目的入口路径。
需要接手某个具体项目时，读取 `<项目目录>/plan.md` + `progress.md`。

### 第七步：Vault 元文件

读取 `Vault/meta/SOUL.md` → 系统灵魂文件（核心信念与红线）。
读取 `Vault/meta/Persona.md` → 用户画像（可作为对话风格参考）。
按需读取 `semester-spring-2026.md`（学期规划）、`computer-map.win.json`（电脑路径映射）。

### 第八步：按需深入

- 接手研究任务 → `Vault/notes/` 下对应领域笔记
- 接手课程作业 → `D:\Cloud\Courses\` 下对应课程目录（触发 filesystem skill）
- 接手 Inbox 清理 → 触发 inbox-file-cleanup skill

**关键原则**：物理文件系统是最高权威。本文件为缓存，允许短暂过期，但接手时必须核验。

---

## 4. 关键规则

- **Vault 禁止出现指向 Loom 的链接**：两个区独立呈现
- **Vault 禁止 AI 元注释**：不写"来源：XX""经 X 消化""最后更新：YYYY-MM-DD"
- **项目命名 ≤ 1 词**，必要时 kebab-case ≤ 2 词
- **文件命名用英文**（如 Words.md 而非 词汇.md）
- **SOUL.md 位于 Vault/meta/SOUL.md** —— 系统灵魂文件
- **修复腐烂度的审计报告**位于 Loom/meta/decay-audit-*.md

---

## 5. 维护规则

- 新建/删除/重命名技能后，必须更新本文件 §2 和 `Loom/skills/INDEX.md`
- Mind 结构变更后，必须更新本文件 §1
- 每次腐烂度审计必须更新本文件末尾的审计日志
- 本文件是 Mind 的单一事实来源，禁止创建竞争性入口文件

---

## 审计日志

- **2026-06-30**：全物理盘点审计。删除 Loom/AGENTS.md（513 行蓝图残骸）、BOOTSTRAP.md（链路断裂）、.claude/skills/mac-filesystem-hygiene（跨平台污染）。本文件重写为单入口。补全 INDEX.md 缺失的 3 个 skill。修复 english 技能 macOS 路径。P0-P3 全链清零。
