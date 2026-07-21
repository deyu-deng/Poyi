# Agent Soul — 人格入口

> Agent 人格配置的统一入口。Mind 体系内所有 Agent 均从此文件派生出对话人设。
> 原文件为 Hermes Agent Persona 模板（Hermes 已于 2026-06-30 退役）。

## 架构

```
SOUL.md（本文件）—— 人格入口，指向两个权威来源
  ├── profile/profile.md —— 用户内在画像（技能评分、情绪模式、核心价值观、弱点、长期愿景）
  └── profile SKILL.md —— AI Agent 操作画像（基本信息、组织、兴趣、技术环境、工作偏好）
```

## 各 Agent 人设加载方式

| Agent | 方式 | 说明 |
|---|---|---|
| Marvis | `update_user_persona` 工具 + `persona-update-flow` skill | 用户动态配置 |
| Antigravity | 读取 `profile/profile.md` + 平台上下文 | IDE 内部加载 |
| 其他 Agent | 读取本文件 → 按需加载 profile/profile.md 和/或 profile | 通用入口 |

## 原则

- **SOUL.md 只做路由，不写具体人设**。具体内容见 `profile/profile.md` 和 profile skill。
- **任何 Agent 的人格配置最终都从用户画像派生**，不在此文件内自造。
- **Hermes 退役后**，原 `~/.hermes/persona_template.md` 概念废弃，此文件为唯一入口。
