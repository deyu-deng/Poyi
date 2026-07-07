---
type: meta
title: "Operation Log"
updated: 2026-06-27
---

### 2026-06-27
- INDEX v3.2：新增 review 技能（自测驱动 + 间隔重复复习），english skill Vault 路径修正
- hot.md 同步刷新
- **大搬家**：Vault 和 Loom 从 `/Users/ciel/Documents/` 迁至 `/Users/ciel/Mind/`，3 个文件路径引用已更新

# Operation Log — 操作日志

按时间倒序记录所有 wiki 操作。新条目在顶部。

---

## 2026-06-25 scaffold | Mind 系统初始化 + claude-obsidian 内核整合

- 完全重写 AGENTS.md：整合了 claude-obsidian 的全部核心机制
  - 角色定位与三层架构
  - 六种 Wiki 模式（D+E 混合模式）
  - 10 原则思考框架（/think skill）
  - 热缓存协议（hot.md 格式与更新规则）
  - 前置元数据模式（五种页面类型的 frontmatter schema）
  - 六个核心操作（Scaffold / Ingest / Batch Ingest / Query / Lint / Save）
  - 矛盾检测协议（[!contradiction] callout）
  - 命令表、交叉项目引用、视觉定制、行为准则
- 创建 wiki/hot.md：初始热缓存，包含当前上下文
- 创建 wiki/index.md：全局主目录，按域/实体/概念/源/问题分类，初始为空
- 创建 wiki/log.md：本文件，操作日志
- 创建 wiki/overview.md：知识图谱概览
- 创建 wiki/meta/ 目录
- 系统状态：架构完整，待第一批 ingest

## 2026-06-27 scaffold | Wiki 核心技能迁移

- 从 claude-obsidian 源码迁移 7 个核心技能到 Loom/skills/：
  - **mind**: 知识引擎编排器（路由 + scaffold + hot cache 管理）
  - **ingest**: 源文件吞入（10 步流程 + delta 追踪 + 矛盾检测）
  - **query**: 三层知识查询（Quick/Standard/Deep）
  - **lint**: Wiki 健康检查（8 类检查 + 严重性分级 + 自动修复）
  - **save**: 对话归档（5 种笔记类型决策）
  - **research**: 自主研究循环（3 轮迭代 → 归档）
  - **think**: 10 原则思考框架（元技能，可被所有其他技能引用）
- 适配要点：
  - 剥离 Claude Code 专用层（transport、hooks、concurrency locks、mode awareness、Obsidian CSS、community footer）
  - 保留全部核心逻辑（delta tracking、contradiction detection、8-class lint、3-tier query、5-note-type save、3-round research loop）
  - 路径适配为 Loom/ 体系（wiki/ → Loom/wiki/，skills/ → Loom/skills/）
  - 每个技能附加「How to think」10 原则映射表
- 更新 Loom/skills/INDEX.md 至 v3.0（+7 技能，总计 16）
- 更新 wiki/hot.md 和本日志
- System status: Wiki 核心体系就绪，待第一批 ingest
