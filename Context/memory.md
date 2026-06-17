# 小龟的偏好与记忆

> 本文件为邓德彧（小龟）与 Claude 助手的共享记忆库。每次对话开始时，Claude 应优先读取此文件获取上下文。
>
> 本笔记内容应随着对话积累不断更新。

---

## 用户基本信息

| 项目 | 内容 |
|------|------|
| **姓名** | 邓德彧（小龟） |
| **vault 路径** | D:\Cloud\Vault |
| **笔记语言** | 中文优先 |
| **时区** | 中国（UTC+8） |

---

## Knowledge 分类规范

### 顶层文件夹（7个）
| 文件夹             | 内容         |
| --------------- | ---------- |
| `数学 Math/`      | 数学相关笔记     |
| `物理 Physics/`   | 物理相关笔记     |
| `工程 Engineer/`  | 工程相关笔记     |
| `计算机 Computer/` | 计算机/编程相关笔记 |
| `语言 Language/`  | 语言学习笔记     |
| `工具 Tools/`     | 工具软件使用笔记   |
| `AI/`           | 人工智能相关笔记   |

### 命名规则
- **文件夹**：中文名优先，英文括注在后，如 `计算机 Computer`
- **文件**：中文优先，用空格分隔，不用下划线/短横线
- **章节编号**：教材式编号 `ch01`、`1.1`

### frontmatter 规范
每个笔记必须包含以下字段：
```yaml
---
id: note-YYYYMMDD-xxxx
title: 笔记标题
type: note
tags:
  - 标签1
  - 标签2
concepts:
  - 概念1
  - 概念2
related: []
source: user
created_at: 'YYYYMMDD'
updated_at: 'YYYYMMDD'
confidence: 1.0
summary: ''
---
```

### 内容风格
- **核心原则**：`简洁直接，信息密度高`，不拖泥带水
- **公式**：只用单行 `$...$`，禁止 `$$...$$`
- **表格**：用于对比（≤4列），避免过度使用
- **示例**：典型且有难度，不写完整计算，末尾标 `> 完整计算见教材`

---

## Vault 结构

| 目录 | 内容 |
|------|------|
| `Journal/` | 日记（按日期命名） |
| `Knowledge/` | 核心知识库，按学科分类 |
| `Research/` | 项目研究资料（如 SRTP 文献、实验数据等） |
| `Context/` | 配置和记忆文件 |
| `Plan/` | 规划文件 |
| `Media/` | 附件媒体库，按类型二级分类（如 `图片 Images/`） |

---

## 已建立的知识关联

| 相关笔记 | 内容 |
|----------|------|
| `Knowledge/工程 Engineer/工程图学.md` | 工程图学学习笔记 |
| `Knowledge/计算机 Computer/操作系统 Operating System/HarmonyOS.md` | 鸿蒙系统学习笔记 |
| `Knowledge/数学 Math/微积分/` | 微积分双轨笔记（skeleton + tactics） |
| `Knowledge/物理 Physics/大学物理/` | 大学物理笔记 |
| `Knowledge/AI/prompt.md` | Prompt 模板笔记 |
| `Knowledge/语言 Language/programming language/ArkTS学习笔记.md` | ArkTS 学习笔记（空文件，待填充） |

---

## 已知偏好

- [x] 最外层文件夹用英文命名（偏好：简洁英文，不用下划线/中英混合）
- [ ] 重要笔记加目录 + 跳转锚点 `<a id="ch1"></a>`
- [ ] 使用 Obsidian 的 Claudian 插件与 AI 对话
- [ ] 对"记忆系统"功能有需求（希望 AI 越用越了解用户）

---

## 扩展阅读

如需了解用户偏好细节，可进一步阅读：
- `Plan/文件结构守则.md` — 用户的文件管理哲学
- `Knowledge/.pouch/STYLE.md` — 笔记风格完整规范