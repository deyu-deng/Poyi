# Mind 知识传播矩阵

> 当从某信源学到新信息时 → 必须对表检查/更新所有落点文件。
> 每发现一次"漏改了"，就在表中补一行。此文件是活的。

---

## 信源 → 落点映射

### 1. 编程对话（Antigravity raw）

| 学到什么 | 必须检查/更新的文件 |
|---|---|
| 技术选型决策 | `projects/{project}/plan.md`、`profile SKILL.md`（技术环境） |
| 架构设计 | `projects/{project}/plan.md`、`projects/{project}/progress.md`（架构里程碑） |
| Bug 修复记录 | `projects/{project}/progress.md` |
| 新工具/库引入 | `profile SKILL.md`（技术栈）、`Persona.md`（工具熟练度） |
| 项目重命名/迁移 | `Vault/projects/INDEX.md`、`projects/{old}/progress.md`、`Persona.md`、`profile SKILL.md` |
| 阻塞问题 | `projects/{project}/progress.md` |
| 代码习惯/偏好 | `Persona.md`（技能评分）、`filesystem skill`（如有命名/路径习惯变化） |

### 2. 日常聊天（Marvis / Doubao raw）

| 学到什么 | 必须检查/更新的文件 |
|---|---|
| 项目计划/想法 | `projects/{project}/plan.md`（新增项目或更新规划） |
| 待办事项 | `projects/{project}/progress.md`、`inbox skill` |
| 生活事件/决策 | `Persona.md`（核心价值观、长期愿景） |
| 组织/身份变化 | `profile SKILL.md`（基本信息、组织） |
| 情绪模式 | `Persona.md`（情绪模式） |
| 时间节点（考试/比赛/截止） | `projects/{project}/progress.md`、`inbox skill` |
| 新设备/环境变化 | `profile SKILL.md`（设备、技术环境） |
| 兴趣变化 | `profile SKILL.md`（兴趣） |

### 3. Skill 自身演进

| 变动 | 必须检查/更新的文件 |
|---|---|
| 新增 skill | `Loom/skills/INDEX.md`、`profile SKILL.md`（skill 列表） |
| 删除/弃用 skill | `Loom/skills/INDEX.md`、`profile SKILL.md`、所有引用该 skill 的文件 |
| skill 重命名 | `Loom/skills/INDEX.md`、所有引用旧名的文件 |
| skill 路径变更 | 所有引用旧路径的文件（`profile SKILL.md`、`filesystem skill` 等） |
| 跨 skill 引用更新 | 目标 skill 的 SKILL.md + 源 skill 的引用处 |

### 4. 项目物理变更（D:\Cloud\Projects\）

| 变动 | 必须检查/更新的文件 |
|---|---|
| 新建项目目录 | `Vault/projects/INDEX.md`、新建 `plan.md` + `progress.md` |
| 项目目录重命名 | `Vault/projects/INDEX.md`、`Persona.md`（项目名）、`profile SKILL.md` |
| 项目迁移/归档 | `Vault/projects/INDEX.md`、项目 `progress.md` 标注迁移 |
| 技术栈变化 | `profile SKILL.md`、项目 `plan.md` |

---

## 当前信源清单

| 信源 | 位置 | 状态 | 上次消化 |
|---|---|---|---|
| Antigravity IDE 对话 | `raw/2026-06-30/` (~600 files) | **未消化** | - |
| Marvis 日常聊天 | Loom 内部会话 | 持续消化 | 2026-06-30 |
| Doubao Windows | `raw/doubao-win/` | 已提取，未深度消化 | 2026-06-30 |
| Hermes 历史 | `chat-logs/hermes/` | ✅ 已消化 | 2026-06-30 |
| Doubao Mac | 待提取 | 未开始 | - |

---

## 项目 ↔ 落点速查

| Cloud 项目 | Vault 项目名 | plan.md | progress.md | 关联文件 |
|---|---|---|---|---|
| 01-Prism | prism | ✅ | ✅ | profile（技术栈：Electron/TypeScript） |
| 02-Aura | aura | ✅ | ✅ | profile（鸿蒙）、Persona（Plobi 生态） |
| 03-Electric_Trolley | chassis | ✅ | ✅ | Persona（车队） |
| 04-Vaelis | vaelis | ✅ | ✅ | profile（全栈 Agent）、Persona（Plobi） |
| 05-Plobi_Animation | lab | ✅ | ✅ | profile（实验项目集） |
| 06-Website | website | ✅ | ✅ | profile（PWA 工具站） |
| - | srtp | ✅ | ✅ | Persona（学术） |

> Sandbox 由 filesystem skill §4.4 定义为用户素材池，非项目，不入 Vault。
> 07-prism 为空壳目录，不入 Vault。
