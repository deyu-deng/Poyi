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

Loom/skills/ 下的技能由平台自行发现。当前已定义的技能：

| 技能 | 文件 | 用途 |
|---|---|---|
| english | `Loom/skills/english/SKILL.md` | 英语学习：四阶段工作流 + 语料本同步 + 自动清理 |
| profile | `Loom/skills/profile/SKILL.md` | 统一用户画像：身份/组织/辅导员/群聊速查。被 inbox 三模块及本入口文件引用 |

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
