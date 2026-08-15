# Mind — 双平台同步的第二大脑

> 结构以 `AGENTS.md` 为准。本文件为人类速查摘要。

---

## Vault（人类前台）

手动维护：项目文档、学期规划、人格画像、日记。

- `Vault/projects/INDEX.md` — 9 个项目入口
- `Vault/meta/Persona.md` — 用户画像
- `Vault/meta/semester-spring-2026.md` — 学期规划

## Loom（AI 后台）

Agent 自动产出：25 个技能、消化后的对话、元信息。

- `Loom/skills/INDEX.md` — 技能全文索引
- `Loom/meta/propagation-map.md` — 知识传播矩阵
- `Loom/raw/chat-logs/digested/` — 已消化对话摘要

## Agent 入口

见 `AGENTS.md`。本文件不为 AI 提供结构描述。

## 跨平台

- Mac 端定时从本地源（Marvis/Antigravity/Cursor/WorkBuddy DB）抽取到 `Loom/raw/chat-logs/digested/`
- Win 端定期消化 digested/ 并更新 propagation-map
- Git 做版本历史，云盘做同步
