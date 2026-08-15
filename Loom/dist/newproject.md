<!-- source: newproject -->
---
name: newproject
role: Manager
description: "为新建项目自动生成标准目录结构。根据项目类型（engineering/research/coursework/content/experimental/document）选择对应模板，强制执行 filesystem §4 的标准子目录布局。触发词：'建项目'、'新建'、'开始做XX'。Sandbox/ 下的目录是用户主动维护的素材池，不主动清理。"
version: 1.2.0
metadata: 
scope: <MIND_ROOT>/Vault/projects/ ; Windows-only: D:\Cloud\Projects\, D:\Cloud\Research\, D:\Cloud\Courses\, D:\Cloud\Media\
depends_on: filesystem
---

# Newproject — 6 种项目脚手架模板

> **加载本 skill 后，必须先与 filesystem §5.2 决策树确认项目类型，再执行对应模板。**
> **重要**：Sandbox/ 下的目录是用户主动维护的素材池（filesystem §0 陷阱 0.8）。即使实验项目 30 天无活动，Agent 也**不要主动建议**归档或删除 —— 只在用户明确要求时执行。

---

## 命名规则（以 filesystem §2 为准，此处仅摘要点）

- **少单词优先**，多词用 `-` 连接；项目名可自然大写（如 `Battery-Box-Cart`）
- **kebab-case 仅限 skill 目录**，项目/文件不强制
- 项目根：`Projects/{编号-名称}/`、`Research/{编号-主题}/` 等
- 包名：npm 工程根用 kebab-case 小写（如 `prism-bridge`）
- 子目录：英文小写单词（`code`、`design`、`docs`、`homework`、`notes` 等）

---

## 执行流程

### Step 1: 决策项目类型

加载 filesystem 后，按 §5.2 决策树确认类型：

| 类型代码 | 含义 | 目标根目录 |
|---|---|---|
| `engineering` | 长期工程（有完整 PRD） | `Projects/{编号-名称}/` |
| `research` | 学术研究课题 | `Research/{编号-主题}/` |
| `coursework` | 课程大作业 | `Courses/{学期-课名}/Homework/{编号-作业名}/` |
| `content` | 内容创作（视频/动画/设计） | `Media/{分类}/{名称}/` |
| `experimental` | 一次性实验 / 可能废弃 | `Projects/Sandbox/{类型}/{名称}/` |
| `document` | 文档 / 知识库章节 | `Vault/{学科}/...` |

### Step 2: 取编号 / 命名确认

- `engineering` / `research`：扫描 `Projects/` 或 `Research/`，取下一个未用两位数（01, 02, ...）
- `coursework`：扫描 `Courses/{学期-课名}/Homework/`，取下一个未用编号
- 其他：用户给名（kebab-case 单个英文词）

### Step 3: 重复检查

```bash
# 检查同名项目是否已存在
search_files(pattern="{名称}", target=files, path=D:/Cloud)

# 检查同编号是否被占用
ls D:/Cloud/Projects/ | grep "^{编号}-"
```

如有冲突 → 提示用户改编号或确认覆盖。

### Step 4: 执行模板

按 §A-§F 模板 mkdir + 初始化文件。

### Step 5: 初始化元数据

每个新建项目根写一份 `README.md`（最小骨架），含：
- 项目名
- 创建日期
- 类型
- 一句话目标

---

## 模板 A：engineering

**触发条件**：用户说「做一个工程 / App / 工具 / 网站」等长期项目。

**目标路径**：`Projects/{编号-名称}/`

**目录结构**：

```bash
mkdir -p Projects/{编号-名称}/{Code,Design,Docs,Photos,Data}
mkdir -p Projects/{编号-名称}/Code/{包名}
```

**初始化文件**：

```bash
# Projects/{编号-名称}/README.md
cat > Projects/{编号-名称}/README.md << 'EOF'
# {项目名称}

> 创建于 {YYYY-MM-DD} | 类型：engineering | 编号：{编号}

## 一句话目标
{用户输入的目标}

## 子目录
- `Code/` — 源代码（npm 工程根：{包名}）
- `Design/` — 设计稿（Figma / Sketch / AI）
- `Docs/` — 项目文档（PRD / 会议纪要 / 决策记录）
- `Photos/` — 项目相关照片
- `Data/` — 实验数据、原始素材

## 启动方式
```bash
cd Code/{包名}
npm install
npm run dev
```
EOF

# Projects/{编号-名称}/.gitignore
cat > Projects/{编号-名称}/.gitignore << 'EOF'
node_modules/
dist/
build/
.env
.env.local
*.log
.DS_Store
.idea/
.vscode/
EOF

# Projects/{编号-名称}/Docs/CHANGELOG.md（自动初始化为空）
cat > Projects/{编号-名称}/Docs/CHANGELOG.md << 'EOF'
# Changelog

> 所有重要变更记录在此。

EOF
```

**后续动作**：
- 询问用户是否初始化 git
- 询问是否要 PROPOSAL.md / TASK.md 模板

---

## 模板 B：research

**触发条件**：用户说「做研究 / SRTP / 课题 / 文献综述」等学术项目。

**目标路径**：`Research/{编号-主题}/`

**目录结构**：

```bash
mkdir -p Research/{编号-主题}/{Lit/Papers/English,Lit/Papers/Chinese,Lit/Patents,Notes,Code,Data,Docs,Drafts}
```

**初始化文件**：

```bash
# Research/{编号-主题}/README.md
cat > Research/{编号-主题}/README.md << 'EOF'
# {课题名}

> 创建于 {YYYY-MM-DD} | 类型：research | 编号：{编号}

## 课题方向
{用户输入}

## 子目录
- `Lit/Papers/English/` — 英文学术论文 PDF
- `Lit/Papers/Chinese/` — 中文学术论文 PDF
- `Lit/Patents/` — 专利 PDF
- `Lit/文献汇总表.xlsx` — 主文献数据库（唯一权威表）
- `Lit/publication.bib` — BibTeX 库
- `Notes/` — 阅读笔记、组会纪要、导师沟通
- `Code/` — 仿真代码
- `Data/` — 实验数据
- `Docs/` — 申报书、指南
- `Drafts/` — 论文草稿

## 引用规范
GB/T 7714（详见 srtp-research-rules）
EOF
```

**强约束**：
- ❌ 不允许 Office 文档进入 `Lit/Papers/` 或 `Lit/Patents/`
- ❌ 不允许在 `Lit/` 下放散落的论文 PDF

---

## 模板 C：coursework

**触发条件**：用户说「做 XX 作业」且作业是独立的、值得专门建子目录的（如期末大作业）。

**目标路径**：`Courses/{学期-课名}/Homework/{编号-作业名}/`

**目录结构**：

```bash
mkdir -p Courses/{学期-课名}/Homework/{编号-作业名}/{Datasets,References,Drafts,Final}
```

**注意**：作业目录是 `Homework/` 的**子目录**，**不要直接放在课程根目录**。

**初始化文件**：

```bash
# Courses/{学期-课名}/Homework/{编号-作业名}/README.md
cat > Courses/{学期-课名}/Homework/{编号-作业名}/README.md << 'EOF'
# {作业名}

> 课程：{学期-课名} | 作业编号：{编号} | 开始日期：{YYYY-MM-DD}

## 作业要求
{用户输入或留空待填}

## 提交物
- 草稿：`Drafts/`
- 终稿：`Final/`
- 数据集：`Datasets/`（如有）
- 参考资料：`References/`
EOF
```

---

## 模板 D：content

**触发条件**：用户说「做视频 / 动画 / 设计 / 写文章」等创意项目。

**目标路径**：
- 视频/动画：`Media/Videos/Projects/{名称}/`
- 设计：`Media/Pictures/Designs/{名称}/`
- 音乐：`Media/Music/Song/{名称}/`

**目录结构（以视频为例）**：

```bash
mkdir -p Media/Videos/Projects/{名称}/{Assets,Audio,Footage,Drafts,Final}
```

**初始化文件**：

```bash
# Media/Videos/Projects/{名称}/README.md
cat > Media/Videos/Projects/{名称}/README.md << 'EOF'
# {作品名}

> 类型：content | 创建：{YYYY-MM-DD}

## 一句话简介
{用户输入}

## 制作清单
- `Assets/` — 素材（图片、字体、图标）
- `Audio/` — 音频（BGM、音效、配音）
- `Footage/` — 原始录制
- `Drafts/` — 剪辑草稿
- `Final/` — 成品导出
EOF
```

---

## 模板 E：experimental

**触发条件**：用户说「试试看 / 实验 / sandbox / 不知道能不能成」。

**目标路径**：`Projects/Sandbox/{类型}/{名称}/`

**`{类型}` 分类**：
- `Code` — 代码实验
- `Design` — 设计实验
- `AI` — AI 模型实验
- `Music` — 音乐实验
- `Hardware` — 硬件实验

**目录结构**：

```bash
mkdir -p Projects/Sandbox/{类型}/{名称}/{Code,Data,Notes}
```

**初始化文件**：

```bash
# Projects/Sandbox/{类型}/{名称}/README.md
cat > Projects/Sandbox/{类型}/{名称}/README.md << 'EOF'
# {实验名}

> 类型：experimental | Sandbox/{类型} | 创建：{YYYY-MM-DD}
> 注：本项目为实验性。Agent 不主动监控活动状况，不主动提示归档。
>      维护决定权完全在用户。详见 filesystem skill §0 陷阱 0.8。

## 实验目标
{一句话}

## 状态
- [ ] 进行中
- [ ] 已完成（移至 Projects/）
- [ ] 已废弃
EOF

# Projects/Sandbox/{类型}/{名称}/Notes.md（单文件记录）
cat > Projects/Sandbox/{类型}/{名称}/Notes.md << 'EOF'
# 实验笔记

> 一切实验过程、踩坑、结论记录在此。

EOF
```

---

## 模板 F：document

**触发条件**：用户说「写一份文档 / 整理 XX 知识 / 做知识库章节」。

**目标路径**：`Vault/{学科}/...`

**目录结构**：

```bash
# 学科下新建章节
mkdir -p Vault/{学科}/{主题}/{assets}
```

**初始化文件**：

```bash
# Vault/{学科}/{主题}/README.md
cat > Vault/{学科}/{主题}/README.md << 'EOF'
# {主题}

> 学科：{学科} | 创建：{YYYY-MM-DD}

## 章节
- 章节列表（自动生成）

## 引用
（双链自动）
EOF
```

---

## 通用规则

1. **永远不裸建目录**：所有 mkdir 必须配套至少一个 README.md
2. **永远先检查冲突**：见 Step 3
3. **永远问用户**：当类型模糊时，列出 6 种让用户选
4. **永远记录动作**：mkdir 后在 Obsidian Daily Note 写一行
5. **永远不嵌套项目**：Projects/Sandbox/A/B/C 这种结构禁止
6. **永远按 filesystem §2 命名**：违反命名规则时拒绝执行（kebab 仅限 skill，项目可自然大写）

---

## 反例（禁止出现的结构）

❌ `Projects/MyProject/` — 没编号
❌ `Projects/01-Test/code/index.js` — 工程没有 Code 子目录包裹
❌ `Research/MyResearch/papers/paper1.pdf` — 没用 Papers/English/ 路径
❌ `Sandbox/Hackathon/health-agent/` — Sandbox 下应先有类型子目录
❌ `Courses/2025秋冬-线性代数/homework1.py` — 作业应在 Homework 子目录下
❌ `Projects/05-Plobi_Animation` — 下划线命名（参见 naming-debt.md）

---

## Sandbox/ 的特殊规则（重要）

`D:\Cloud\Projects\Sandbox\` 是用户的**主动维护素材池**，不是普通实验项目区。

**用户原话**（2026-06-13）：
> "我就是喜欢这样，以后我的不同类型但又不属于某个特定的项目的东西我会往里面放。"

**规则**：

1. **不要建议清理 Sandbox/ 下的空目录** — 它们是用户刻意保留的占位
2. **不要建议清理 Sandbox/Code/Hackathon/ 等下的 v1/v2/v3/final 多版本** — 那是用户的工作方式
3. **不要主动重命名 Sandbox/ 下的任何内容** — 即便文件名违反 kebab-case 规则
4. **不要主动监控 Sandbox/ 下项目的活动状况** — "30 天无活动" 之类的话术**禁止**

**何时 Agent 可以动 Sandbox/**：

- 用户**明确说**"帮我整理 Sandbox/ 下的 XX"
- 用户**明确问**"Sandbox/Code/Hackathon/ 还能用吗？" — 这种情况给现状报告
- 其他情况 — **只问不动**

详见 `filesystem` skill §0 陷阱 0.8 和 `references/workflow.md`。

---

## 与 filesystem 的衔接

本 skill 是 filesystem §5.2 决策树的**执行层**：

```
filesystem §5.2（决策）
        ↓ 选择类型
newproject（本文件）（执行）
        ↓ mkdir + README.md
project-docs（填充文档）
        ↓ plan.md + progress.md + research.md
```

加载顺序：filesystem **必须先加载**，newproject 才能用。
目录创建后，必须调用 `project-docs` skill 填充三件套文档初稿。