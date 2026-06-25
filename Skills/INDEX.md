---
INDEX_version: 2.1.0
last_updated: 2026-06-13
owner: Deng-Deyu
total_skills: 8
---

# Vault/Skills/ 总索引

> **8 个 skill，命名简洁（≤1 词），全部走 kebab-case。**
> **最后更新：2026-06-13（v2.0.0 大重构）。**

---

## 表格视图（人读）

| # | Skill | 旧名 | 类型 | 触发关键词 | 依赖 |
|---|---|---|---|---|---|
| 1 | **filesystem** | filesystem + filesystem | 规范 + 上下文 | 放哪里、命名、目录结构、找位置 | — |
| 2 | **newproject** | newproject | 执行 | 建项目、新建、开始做 XX | filesystem |
| 3 | **profile** | profile | 数据 | 修改用户信息、加群 | — |
| 4 | **inbox** | inbox | 信息中枢 | 待办、热点、机会 | profile |
| 5 | **papers** | papers | 规范 | 文献、论文、SRTP、科研 | filesystem |
| 6 | **notes** | notes | 执行 | 整理笔记、统一风格 | filesystem |
| 7 | **exam** | exam | 执行 | 收集试卷、历年卷 | filesystem |
| 8 | **zju** | zju | 工具 | 启动签到、自动签到 | — |

---

## YAML 视图（机读）

```yaml
skills:
  - name: filesystem
      old_names: [cloud-file-orchestrator, host-context]
      type: spec
      triggers: [放哪里, 命名, 目录结构, 找位置, 在哪, C盘, 清理]
      depends_on: []
      location: Vault/Skills/filesystem/SKILL.md
      data_file: Vault/Context/computer-map.json
      scripts: [Vault/Skills/filesystem/scripts/generate-map.py]
      references:
        - workflow.md                # 5 步工作流（合并 cleaning-checklist + scan-then-ask）
        - naming-workflow.md         # skill 命名流程
        - sync-strategy.md           # D:/Cloud vs ~/.hermes 同步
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
    location: Vault/Skills/newproject/SKILL.md
    created: 2026-06-13
    status: active

  - name: profile
    old_names: [profile]
    type: data
    triggers: [修改用户信息, 加群, 改组织]
    depends_on: []
    location: Vault/Skills/profile/SKILL.md
    created: 2026-06-13
    status: active

  - name: inbox
    old_names: [inbox]
    type: hub
    triggers: [待办, 热点, 机会, 今天要做什么]
    depends_on: [profile]
    location: Vault/Skills/inbox/SKILL.md
    modules:
      - digest: Vault/Skills/inbox/modules/digest.md
      - radar: Vault/Skills/inbox/modules/radar.md
      - scout: Vault/Skills/inbox/modules/scout.md
    created: 2026-06-13
    status: active

  - name: papers
    old_names: [papers]
    type: spec
    triggers: [文献, 论文, SRTP, 科研, 写论文]
    depends_on: [filesystem]
    location: Vault/Skills/papers/SKILL.md
    schemas:
      - folder-structure: Vault/Skills/papers/schemas/folder-structure.md
      - citation-format: Vault/Skills/papers/schemas/citation-format.md
      - naming: Vault/Skills/papers/schemas/naming.md
    projects:
      - srtp: Vault/Skills/papers/projects/srtp.md
      - thesis: Vault/Skills/papers/projects/thesis.md
    created: 2026-06-13
    status: active

  - name: notes
    old_names: [notes]
    type: executor
    triggers: [整理笔记, 统一笔记风格, 规范化笔记]
    depends_on: [filesystem]
    location: Vault/Skills/notes/SKILL.md
    created: 2026-06-13
    status: active

  - name: exam
    old_names: [exam]
    type: executor
    triggers: [收集试卷, 历年卷, OCR 试卷]
    depends_on: [filesystem]
    location: Vault/Skills/exam/SKILL.md
    created: 2026-06-13
    status: active

  - name: zju
    old_names: [zju]
    type: tool
    triggers: [启动签到, 自动签到]
    depends_on: []
    location: Vault/Skills/zju/SKILL.md
    created: 2026-06-13
    status: active
```

---

## Skill 依赖关系图

```
filesystem（规范 + 上下文）
    ↓
    ├── newproject（执行：建项目骨架）
    ├── papers（规范：科研文献）
    ├── notes（执行：笔记整理）
    └── exam（执行：试卷收集）

profile（共享数据）
    ↓
    inbox（信息中枢：3 模块路由）
        ├─ digest（待办）
        ├─ radar（热点）
        └─ scout（机会）

zju（独立工具）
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