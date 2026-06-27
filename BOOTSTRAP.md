# Mind Bootstrap — 通用触发片段

> 将此内容注册为你所用平台的 Skill / Rule / Custom Instruction。
> 注册后，Agent 首次对话即自动完成 Mind 系统自举。

---

## 触发指令

```
启动 Mind 系统：
1. 读取 ~/Documents/AGENTS.md 全文
2. 按其中第 7 节「接手流程」执行自举
3. 自举完成后回复「Mind 已就绪」
```

---

## 各平台注册方式

| 平台 | 位置 |
|---|---|
| Marvis | 自定义 Skill |
| Claude Code | 根目录 `.claudian` 或 CLAUDE.md |
| Cursor | `.cursorrules` |
| GitHub Copilot | `.github/copilot-instructions.md` |
| 通用 | 系统级 Custom Instruction / Rule |

---

## 使用方式

1. 在新 Agent 中注册上述触发指令
2. 首次对话说「启动 Mind」
3. Agent 会自动读取 AGENTS.md，按接手流程完成自举
4. 此后所有知识库交互由 AGENTS.md 定义的规范驱动
