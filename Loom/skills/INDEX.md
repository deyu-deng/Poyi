---
INDEX_version: 3.6.0
last_updated: 2026-08-12
owner: deyu-deng
total_skills: 25
---

# Loom/skills/ 总索引

> **25 个 skill（含 1 个 raw-arsenal），命名简洁（≤1 词），全部走 kebab-case。**

---

## 代理角色视图 (Agent Roles View)

> **重构说明**：为了实现高自动化并降低认知负荷，原散落的 23 个 Skill 已收拢封装至 4 大后台自主 Sub-Agent。用户无需手动触发细分 Skill，只需与主 Agent 意图交互。

<!-- SKILL_TABLE_START -->
| 角色 / 触发器 | 核心职责 | 挂载技能子集 | 自动化触发条件 |
|---|---|---|---|
| 🔌/📚 **Librarian (知识总管)** | 维护 Wiki，处理全局接入，建立双链与图谱 | `autoresearch`, `canvas`, `defuddle`, `ingest`, `lint`, `mind`, `query`, `research`, `save`, `think`, `wiki-mode`, `wiki-retrieve` | 侦测到 `/mind` 或新落盘知识时自动运行。 |
| 🗂️ **Manager (信息中枢)** | 每日状态推送，项目骨架搭建，文档规范执行 | `inbox`, `inbox-cleanup`, `newproject`, `profile`, `zju` | 每天定时 (Cron) 及侦测到项目状态翻转时运行。 |
| 🎓 **Tutor (学习陪伴)** | 费曼复习与英语积累推送 | `english`, `exam`, `NoteCraft`, `review` | 当 `mastery.json` 有复习节点到期时自动推送。 |
| 🏗️ **Engineer (工程基建)** | 物理系统文件位置纠偏守门员 | `filesystem`, `notes`, `papers` | 当创建新文件/新项目发生物理路径偏离时拦截修复。 |
| 🌀 **Misc (未分类)** | 暂无角色归属的独立技能 | `animation` | 无 |
<!-- SKILL_TABLE_END -->

> 注：`animation` 为原武器库（raw-arsenal），暂不作为独立角色。

---

## YAML 视图（机读）

```yaml
skills:
  - name: filesystem
      old_names: [cloud-file-orchestrator, host-context]
      type: spec
      triggers: [放哪里, 命名, 目录结构, 找位置, 在哪, C盘, 清理]
      depends_on: []
      location: Loom/skills/filesystem/SKILL.md
      data_file: Vault/meta/computer-map.win.json
      scripts: [Loom/skills/filesystem/scripts/generate-map.py]
      references:
        - workflow.md                # 5 步工作流（合并 cleaning-checklist + scan-then-ask）
        - naming-workflow.md         # skill 命名流程
        - cleanup-recipes.md         # 14 个清理 recipe
        - scan-rules.md              # Python iterdir + bash 子 shell 陷阱
        - c-drive-audit.md           # C 盘特化（假病毒识别 + Desktop 隐藏空间）
        - misc-conventions.md        # 命名/位置/Sandbox 杂项
        - cross-references.md        # skill 间引用图
      created: 2026-06-13
      status: active

  - name: newproject
    old_names: [newproject]
    type: executor
    triggers: [建项目, 新建, 开始做XX]
    depends_on: [filesystem]
    location: Loom/skills/newproject/SKILL.md
    created: 2026-06-13
    status: active

  - name: profile
    old_names: [profile]
    type: data
    triggers: [修改用户信息, 加群, 改组织]
    depends_on: []
    location: Loom/skills/profile/SKILL.md
    created: 2026-06-13
    status: active

  - name: inbox
    old_names: [inbox]
    type: hub
    triggers: [待办, 热点, 机会, 今天要做什么]
    depends_on: [profile]
    location: Loom/skills/inbox/SKILL.md
    modules:
      - digest: Loom/skills/inbox/modules/digest.md
      - radar: Loom/skills/inbox/modules/radar.md
      - scout: Loom/skills/inbox/modules/scout.md
    created: 2026-06-13
    status: active

  - name: papers
    old_names: [papers]
    type: spec
    triggers: [文献, 论文, SRTP, 科研, 写论文]
    depends_on: [filesystem]
    location: Loom/skills/papers/SKILL.md
    schemas:
      - folder-structure: Loom/skills/papers/schemas/folder-structure.md
      - citation-format: Loom/skills/papers/schemas/citation-format.md
      - naming: Loom/skills/papers/schemas/naming.md
    projects:
      - srtp: Loom/skills/papers/projects/srtp.md
      - thesis: Loom/skills/papers/projects/thesis.md
    created: 2026-06-13
    status: active

  - name: project-docs
    old_names: []
    type: spec
    triggers: [项目文档, plan, progress, 写进度, 更新进度, 项目格式]
    depends_on: [newproject]
    location: Loom/skills/project-docs/SKILL.md
    description: "项目文档三件套格式规范：plan.md（六区块）/ progress.md（Obsidian复选框+changelog标题）/ research.md（日期倒序+来源标注）。任何项目文档的创建和更新必须遵守本规范。"
    created: 2026-07-19
    status: deprecated
    migrated_to: newproject §7-§8
    deprecation_note: 2026-07-19 合并进 newproject v2.0.0，功能由 newproject §7（三件套格式）和 §8（handoff 模板）承接

  - name: notes
    old_names: [notes]
    type: executor
    triggers: [整理笔记, 统一笔记风格, 规范化笔记]
    depends_on: [filesystem]
    location: Loom/skills/notes/SKILL.md
    created: 2026-06-13
    status: active

  - name: exam
    old_names: [exam]
    type: executor
    triggers: [收集试卷, 历年卷, OCR 试卷]
    depends_on: [filesystem]
    location: Loom/skills/exam/SKILL.md
    created: 2026-06-13
    status: active

  - name: zju
    old_names: [zju]
    type: tool
    triggers: [启动签到, 自动签到]
    depends_on: []
    location: Loom/skills/zju/SKILL.md
    created: 2026-06-13
    status: active

  - name: english
    old_names: []
    type: executor
    triggers: [英语表达, 翻译, 英语学习, 这个用英语怎么说, 英文怎么说]
    depends_on: [filesystem]
    location: Loom/skills/english/SKILL.md
    knowledge_domains:
      - <MIND_ROOT>/Vault/notes/人工智能 AI
      - <MIND_ROOT>/Vault/notes/数学 Math
      - <MIND_ROOT>/Vault/notes/物理 Physics
      - <MIND_ROOT>/Vault/notes/计算机 Computer
      - <MIND_ROOT>/Vault/notes/工程 Engineer
      - <MIND_ROOT>/Vault/notes/语言 Language
    trace_dir: Loom/wiki/english-data/
    created: 2026-06-26
    status: active

  - name: review
    old_names: []
    type: executor
    triggers: [复习, 自测, 刷题, 掌握度, 费曼, 抽题]
    depends_on: [mind]
    location: Loom/skills/review/SKILL.md
    data_files:
      - Loom/wiki/review/<subject>/mastery.json
      - Loom/wiki/review/<subject>/session-log.md
    created: 2026-06-27
    status: active

  - name: inbox-cleanup
    old_names: [inbox-file-cleanup]
    type: executor
    triggers: [整理 Inbox, 清理 Inbox, 清空 Inbox, Inbox 清理]
    depends_on: [filesystem]
    location: Loom/skills/inbox-cleanup/SKILL.md
    created: 2026-06-28
    status: active

  - name: NoteCraft
    old_names: [notecraft]
    type: spec
    triggers: [双轨笔记, /note-merge, 笔记工作流, 知识骨架, 解题技巧]
    depends_on: [filesystem]
    location: Loom/skills/NoteCraft/README.md
    sub_skill: Loom/skills/NoteCraft/skills/note-merge/SKILL.md
    created: 2026-06-28
    status: active

  - name: animation
    old_names: []
    type: raw-arsenal
    triggers: [动画, Remotion, Three.js, 代码驱动动画]
    depends_on: []
    location: Loom/skills/animation/INDEX.md
    note: 12 个 vibe-motion 模块（30MB），待消化后转化，不作为可用 skill
    created: 2026-06-19
    status: raw-arsenal

  - name: autoresearch
    type: trigger
    triggers: [auto, 自动研究]
    depends_on: [mind, ingest]
    location: Loom/skills/autoresearch/SKILL.md
    created: 2026-06-27
    status: active

  - name: canvas
    type: executor
    triggers: [canvas, 画布]
    depends_on: [mind]
    location: Loom/skills/canvas/SKILL.md
    created: 2026-06-27
    status: active

  - name: defuddle
    type: utility
    triggers: [defuddle, 清洗, 链接清洗]
    depends_on: []
    location: Loom/skills/defuddle/SKILL.md
    created: 2026-06-27
    status: active

  - name: wiki-mode
    type: mode
    triggers: [wiki mode, wiki 模式]
    depends_on: [mind]
    location: Loom/skills/wiki-mode/SKILL.md
    created: 2026-06-27
    status: active

  - name: wiki-retrieve
    type: query
    triggers: [wiki 检索, 知识检索]
    depends_on: [mind]
    location: Loom/skills/wiki-retrieve/SKILL.md
    created: 2026-06-27
    status: active

  - name: mind
    old_names: []
    type: orchestrator
    triggers: [/mind, Mind系统, 知识库, wiki, scaffold, 搭 wiki, 初始化 wiki, 梳理知识脉络]
    depends_on: []
    location: Loom/skills/mind/SKILL.md
    routes_to: [ingest, query, lint, save, research, think, newproject, inbox, inbox-cleanup, profile, zju, english, review, exam, NoteCraft, filesystem, notes, papers]
    created: 2026-06-27
    status: active

  - name: ingest
    old_names: []
    type: executor
    triggers: [ingest, 吞入, 处理这篇, 吞这个]
    depends_on: [mind]
    location: Loom/skills/ingest/SKILL.md
    created: 2026-06-27
    status: active

  - name: query
    old_names: []
    type: query
    triggers: [wiki 查询, 搜索知识库, wiki 里有没有]
    depends_on: [mind]
    location: Loom/skills/query/SKILL.md
    created: 2026-06-27
    status: active

  - name: lint
    old_names: []
    type: maintenance
    triggers: [lint, 健康检查, 清理 wiki, wiki 质量]
    depends_on: [mind]
    location: Loom/skills/lint/SKILL.md
    created: 2026-06-27
    status: active

  - name: save
    old_names: []
    type: archiver
    triggers: [保存, 归档, /save, 存档]
    depends_on: [mind]
    location: Loom/skills/save/SKILL.md
    created: 2026-06-27
    status: active

  - name: research
    old_names: []
    type: executor
    triggers: [研究, auto research, 调研, 帮我研究]
    depends_on: [mind, ingest]
    location: Loom/skills/research/SKILL.md
    created: 2026-06-27
    status: active

  - name: think
    old_names: []
    type: meta
    triggers: [/think, 深度思考, 帮我分析, 权衡]
    depends_on: []
    location: Loom/skills/think/SKILL.md
    created: 2026-06-27
    status: active
```

---

## Agent 编排依赖关系图

```text
Main Agent (意图识别与分发)
  ├── 📚 Librarian (异步构建知识网络)
  │     ├─ 核心逻辑: mind 路由
  │     └─ 挂载: ingest, query, lint, save, research, wiki-retrieve 等
  │
  ├── 🗂️ Manager (定时与事件驱动推送)
  │     ├─ 核心逻辑: inbox 三模块 (digest/radar/scout)
  │     └─ 挂载: profile, newproject, inbox-cleanup, zju
  │
  ├── 🎓 Tutor (个性化间隔重复与吸收)
  │     ├─ 核心逻辑: review, english
  │     └─ 挂载: NoteCraft, exam
  │
  └── 🏗️ Engineer (物理系统守门员)
        ├─ 核心逻辑: filesystem 强校验
        └─ 挂载: papers, notes
```

---

## 命名规则（2026-06-13 生效）

- ✅ 一个词最佳（如 `profile` `exam` `notes` `zju`）
- ✅ 必须多词时用 kebab-case（如 `newproject` 实际是 1 词）
- ❌ 禁下划线 `_`
- ❌ 禁中英混杂
- ❌ 禁超过两个词

如未来出现"笔记"领域第二个 skill，按 `note-organizer` 风格命名（参考用户 2026-06-13 反馈）。

---

## 已废弃的 Skill（保留追溯）

| 原名 | 迁移到 | 状态 |
|---|---|---|
| message-digest | inbox/modules/digest.md | 合并 |
| info-radar | inbox/modules/radar.md | 合并 |
| opportunity-scout | inbox/modules/scout.md | 合并 |
| research-workflow | papers/SKILL.md | 合并 |
| srtp-research-rules | papers/projects/srtp.md | 合并 |
| filesystem | filesystem/SKILL.md | 合并 |
| filesystem | filesystem/SKILL.md | 合并 |
| newproject | newproject/SKILL.md | 改名 |
| profile | profile/SKILL.md | 改名 |
| inbox | inbox/SKILL.md | 改名 |
| papers | papers/SKILL.md | 改名 |
| notes | notes/SKILL.md | 改名 |
| exam | exam/SKILL.md | 改名 |
| zju | zju/SKILL.md | 改名 |

---

## 更新日志

### 2026-07-19 (v3.5.0) — newproject v2.0.0 文档三件套

- **newproject** 从 v1.2.0 升级到 v2.0.0，内置项目文档三件套格式规范（§7）
- 新增 plan.md（六区块：目标/路线/里程碑/约束与风险）
- 新增 progress.md（Obsidian 复选框 + changelog 标题风格，四状态分类）
- 新增 research.md（日期倒序 + [AI调研]/[灵感] 来源标注）
- 新增项目类型差异化规则（科研/工程/产品/创作/系统/实验）
- 新增 §8 handoff 模板，用于文档填充任务转交
- 格式源于 2026-07-19 会话中用户与 Agent 的共同设计

### 2026-06-30 (v3.4.0) — 全物理盘点补全

- 补全 3 个缺失 skill 到索引：**inbox-cleanup** / **notecraft** / **animation**
- 表格视图：用户技能 12 → 13（animation 标为 raw-arsenal 不计数）
- YAML 视图：新增 inbox-cleanup / notecraft / animation 三个条目
- 修正：english YAML `knowledge_domains` 路径改为平台中立（`<MIND_ROOT>/Vault/notes/`）
- 修正：filesystem YAML 移除已删除的 `sync-strategy.md` 引用
- 修正：正文 "16 个 skill" → "23 个 skill（含 1 个 raw-arsenal）"
- Wiki 核心技能编号更新 11-20 → 14-23
- 依赖关系图补充 3 个新技能

### 2026-06-27 (v3.2.0) — 新增 review 技能

- 新增 **review** 技能：学科主动复习系统
- 自测驱动 + 间隔重复 + 加权选题（不会 5× > 模糊 3× > 熟 1×）
- 三种模式：标准复习 / 刷题模式 / 费曼输出 / 概念图
- 所有产物落盘 Loom/wiki/review/，不污染 Vault
- 大学物理 mastery.json 已初始化（8 章，全部未测）

### 2026-06-27 (v3.1.0) — Obsidian 特性补全

- 7 个 wiki 核心技能逐行对比 claude-obsidian 源码后补全 Obsidian 相关特性：
  - **mind**: +Obsidian 语法标准、`.raw/` 隐藏机制、modes 决策表、`_templates/` 生成、`.obsidian/snippets/vault-colors.css`、vault CLAUDE.md 模板、git 初始化
  - **ingest**: +Obsidian 语法标准、`defuddle` URL 清洗、图片附件路径修正（`_attachments/images/`）、manifest 路径修正（`.raw/`）、contradiction callout 依赖说明、source frontmatter schema
  - **lint**: +过期 index 条目检查（第 8 项）、命名规范检查（第 9 项）、写作风格检查（第 10 项）、Dataview 仪表盘、Canvas 地图、自动修复前置确认
  - **save**: +目标根目录决策（Step 0）
  - **query**: 格式完善
  - **research**: 结构完善
  - **think**: 已完整
- 故意跳过：DragonScale（opt-in/bash 依赖）、Transport（Claude Code 层）、Mode awareness（固定 D+E）、Community footer（商业推广）

### 2026-06-26 (v2.2.0) — 新增 english 技能

- 新增 **english** 技能：英语学习增强体系
- 核心机制：知识锚点类比法 —— 用 Vault 中已有学科笔记（AI/数学/物理/计算机/工程）类比解释新英语表达
- 四阶段工作流：理解问题 → 检索知识库锚点 → 生成关联解释 → 记录学习痕迹
- 学习痕迹写入 Vault/notes/语言 Language/natural language/English/（expressions/ tech-english/ grammar/ daily-notes/）
- 触发词：英语表达、翻译、英语学习、这个用英语怎么说
- 依赖 filesystem + Vault 6 个知识域

### 2026-06-13 (v2.1.0) — filesystem references 完善

- filesystem YAML 条目新增 `references:` 字段，列出全部 8 个 references
- 修正 `old_names:` 从占位符 → `[cloud-file-orchestrator, host-context]` 真实历史
- 触发关键词扩充：补 C盘/清理
- INDEX_version: 2.0.0 → 2.1.0

### 2026-06-13 (v2.0.0) — 大重构

- 合并 filesystem + filesystem → **filesystem**
- 改名 6 个 skill 到单词名：profile / inbox / papers / notes / exam / zju
- newproject 保持单次但改名（去 -scaffolder 后缀）
- skill 总数：13 → **8**（净减 38%）
- 所有 skill 全部 ≤ 10 字符

### 2026-06-13 (v1.0.0) — 初版

- 创建本 INDEX.md
- 合并 message-digest + info-radar + opportunity-scout → inbox + profile
- 合并 research-workflow + srtp-research-rules → papers
- 新建 filesystem + newproject
- 统一所有 skill 为目录形态
- 重命名 exam（中文文件名 → 英文目录）

---

## 维护规则

- 修改任何 skill 后，**必须更新本 INDEX**（last_updated + YAML）
- 新建 skill：先在本文件加 YAML 块，再创建 skill 目录
- 删除 skill：把 YAML 块移到「已废弃」表
- 重命名 skill：同步修改本文件 + 所有引用该 skill 的地方
- 命名必须 ≤ 1 词，必要时 ≤ 2 词（参考用户 2026-06-13 反馈）