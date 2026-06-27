# Aether

> 基于 Obsidian + Claude 的个人知识引擎

## 双区隔离架构

| 区域 | 目录 | 职责 |
|------|------|------|
| **Vault** | `Vault/` | 知识库 — 笔记、日记、项目文档、元数据 |
| **Loom** | `Loom/` | 技能引擎 — Claude Code 技能、Claudian 配置、Wiki |

## 快速导航

- [Vault 知识库](Vault/)
- [Loom Wiki](Loom/wiki/index.md)
- [Loom 技能清单](Loom/skills/INDEX.md)
- [Loom 总控 (AGENTS.md)](Loom/AGENTS.md)

## 核心技能速查

| 命令/触发词 | 技能 | 说明 |
|-------------|------|------|
| 放哪里 / 命名 / 目录结构 | `filesystem` | 文件组织规范与上下文感知 |
| 建项目 / 新建 / 开始做 XX | `newproject` | 项目骨架搭建 |
| 修改用户信息 / 加群 | `profile` | 用户档案管理 |
| 待办 / 热点 / 机会 | `inbox` | 信息中枢（digest / radar / scout） |
| 文献 / 论文 / SRTP / 科研 | `papers` | 科研文献管理规范 |
| 整理笔记 / 统一风格 | `notes` | 笔记规范化执行 |
| 收集试卷 / 历年卷 | `exam` | 试卷收集与 OCR |
| 启动签到 / 自动签到 | `zju` | 自动签到工具 |

## 启动方式

在 Claude Code 中打开此目录：

```bash
cd /Users/ciel/Documents && claude
```

Claude Code 将自动识别 `.claude/skills/` 下的技能，Claudian 读取 `.claudian/` 配置。
