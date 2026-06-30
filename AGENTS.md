# AGENTS.md — Mind 系统启动入口

> 这是你与 Aether 知识库交互的唯一入口文件。读完本文件后，你会知道一切。

---

## 1. 架构：双区隔离

Aether 位于 `~/Documents`，分为两个并行目录：

| 区 | 目录 | 角色 | 规则 |
|---|---|---|---|
| **Vault** | `Vault/` | 人类视觉界面 | 极简，只放人需要看的笔记。禁止元标签、AIGC 声明、冗余目录 |
| **Loom** | `Loom/` | AI 读写区 | 所有数据碎片、累积记录、配置、技能归入此处。人永远不会打开 |

**铁律**：Vault 里不能出现指向 Loom 的链接或依赖 Loom 才能理解的内容。

---

## 2. Vault 结构

```
Vault/
├── journal/          # 日记
├── notes/            # 七大领域笔记
│   ├── 人工智能 AI/
│   ├── 数学 Math/
│   ├── 物理 Physics/
│   ├── 计算机 Computer/
│   ├── 工程 Engineer/
│   ├── 工具 Tools/
│   └── 语言 Language/
│       └── natural language/
│           ├── Words.md      # 英语词汇与搭配
│           └── Patterns.md   # 英语句式模板
├── projects/         # 项目笔记
└── meta/             # 元信息
```

---

## 3. Loom 结构

```
Loom/
├── wiki/             # AI 知识碎片与累积数据
│   └── english-data/ # 英语学习原始记录
├── skills/           # 技能定义（详见下方）
└── AGENTS.md         # 本文件的副本（如有）
```

---

## 4. 技能系统

Loom/skills/ 下的技能由平台自行发现。当前已定义的技能（22 个）：

### 核心 Wiki 引擎（7）

| 技能 | 文件 | 用途 |
|---|---|---|
| mind | `Loom/skills/mind/SKILL.md` | Wiki 总编排器：路由 ingest/query/lint/save/research/think，SCAFFOLD 脚手架，hot cache 协议，6 种 wiki 模式 |
| ingest | `Loom/skills/ingest/SKILL.md` | 资料吞入编译：11 步流程（读源 → 提取实体/概念 → 建页面 → 交叉引用 → 矛盾检测），支持 URL/图片吞入 |
| query | `Loom/skills/query/SKILL.md` | 知识查询：三层检索（Quick hot+index → Standard hot+index+pages → Deep 全 wiki），主动归档协议 |
| lint | `Loom/skills/lint/SKILL.md` | Wiki 健康检查：10 项检查（孤儿页/死链/陈旧主张/缺失页面/交叉引用缺口/frontmatter/空白节/过期索引/命名规范/写作风格） |
| save | `Loom/skills/save/SKILL.md` | 对话归档：5 种笔记类型（synthesis/concept/source/decision/session），三层目标根目录决策 |
| research | `Loom/skills/research/SKILL.md` | 自主研究循环：8 步循环（搜索→评估→抓取→提取→交叉引用→写入→综合→归档），3 轮默认深度 |
| think | `Loom/skills/think/SKILL.md` | 10 原则深度思考框架：OBSERVE→LISTEN→THINK→CONNECT→FEEL→ACCEPT→CREATE→GROW |

### 领域技能（13）

| 技能 | 文件 | 用途 |
|---|---|---|
| filesystem | `Loom/skills/filesystem/SKILL.md` | 文件组织规范：命名/目录结构/平台适配，含 computer-map 和 14 个清理 recipe |
| newproject | `Loom/skills/newproject/SKILL.md` | 项目骨架搭建：基于 filesystem 规范一键生成项目目录和初始文件 |
| profile | `Loom/skills/profile/SKILL.md` | 用户画像：身份/组织/辅导员/群聊速查，被 inbox 三模块引用 |
| inbox | `Loom/skills/inbox/SKILL.md` | 信息中枢：digest（待办）/ radar（热点）/ scout（机会）三模块路由 |
| inbox-file-cleanup | `Loom/skills/inbox-file-cleanup/SKILL.md` | 收件箱清理：按规则批量整理暂存文件 |
| papers | `Loom/skills/papers/SKILL.md` | 科研文献管理：SRTP 项目 + 毕业论文，含文件夹结构/引用格式/命名规范 |
| notes | `Loom/skills/notes/SKILL.md` | 笔记规范化：统一笔记风格，skeleton+tactics 双轨组织 |
| NoteCraft | `Loom/skills/NoteCraft/SKILL.md` | 笔记精炼：skeleton/tactics 双轨制，笔记深度加工 |
| exam | `Loom/skills/exam/SKILL.md` | 试卷收集：OCR 试卷、历年卷整理 |
| review | `Loom/skills/review/SKILL.md` | 主动复习系统：自测驱动 + 间隔重复 + 加权选题（不会 5× > 模糊 3× > 熟 1×），费曼输出 |
| english | `Loom/skills/english/SKILL.md` | 英语学习：知识锚点类比法，四阶段工作流（理解→检索锚点→生成关联→记录痕迹），语料本自动清理 |
| animation | `Loom/skills/animation/SKILL.md` | 动画技能：vibe-motion-arsenal 子技能库 |
| zju | `Loom/skills/zju/SKILL.md` | 浙大自动签到：定时启动签到流程 |

### 新增技能（2）

| 技能 | 文件 | 用途 |
|---|---|---|
| canvas | `Loom/skills/canvas/SKILL.md` | Canvas 画布引擎：将 wiki 知识图谱可视化为 Obsidian Canvas，按类型颜色分组 + 自动布局 + wikilinks 连线 |
| wiki-mode | `Loom/skills/wiki-mode/SKILL.md` | 方法论模式切换：支持 generic / lyt / para / zettelkasten 四种组织哲学，切换不影响已有文件 |

加载方式取决于平台。若平台不支持自动发现，显式加载 `Loom/skills/<name>/SKILL.md` 即可。

---

## 5. 语料本（英语积累）

位于 `Vault/notes/语言 Language/natural language/`，两个文件：

- **Words.md** — 词汇、固定搭配、短语
- **Patterns.md** — 句式模板，语法要点内嵌

**条目格式**：

```
## <英文词>

(<词性>) <中文释义>。

<英文详细释义>。

- <例句>（<翻译>）

参见 [[...]]（有自然关联时添加）

<日期>
```

**自动清理**：扫描 `Vault/journal/` 最近 14 天日记，某条目被用户自然使用 ≥3 次后，从语料本移除。安静消失，不通知。

---

## 6. 用户偏好

### 6.1 用户身份

完整画像见 `Loom/skills/profile/SKILL.md`。核心摘要：
- 称呼「德彧」（邓德彧），浙江大学 2025 级能源工程学院本科生

### 6.2 操作偏好

- 文件命名用英文（如 `Words.md`，非 `词汇.md`）
- 笔记极简：不写元标签、不写 AIGC 声明、不写维护说明
- 禁止「**释义**」「**例句**」「#tag」等标注
- 先搭骨架再充实，对低风险改动直接执行，不逐项确认
- 回复用中文，语气直接不啰嗦

---

## 7. 接手流程

首次进入本仓库时，按以下顺序自举：

1. 阅读本文件（已完成）
2. 扫描 `Vault/notes/` 了解知识域分布
3. 扫描 `Vault/journal/` 了解近期动态
4. 平台支持技能加载 → 加载 `Loom/skills/` 下所有 SKILL.md
5. 开始工作

---

## 8. 扩展

需要新增技能时：
1. 在 `Loom/skills/<skill-name>/SKILL.md` 书写技能定义
2. 在本文件第 4 节登记
3. 技能格式参考 `Loom/skills/english/SKILL.md`
