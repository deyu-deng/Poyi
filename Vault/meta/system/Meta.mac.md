# Mind Vault · Meta（macOS 覆盖层）

> 本文件仅含 **macOS 专属** 事实。由 Mac 端 Agent 维护，Windows 端 Agent 不修改。
> 共享内核见 `system/Meta.md`；Windows 专属见 `system/Meta.win.md`。

## 本机环境
- **设备**：Mac 笔记本（用户 `ciel`），轻量端
- **`<MIND_ROOT>`** = `/Users/ciel/Mind`
- **Obsidian 根**：打开 `/Users/ciel/Mind`（内含 `Vault/` 人协作区与 `Loom/` AI 工作区）
- **机器快照**：`Vault/meta/system/computer-map.mac.json`

## 同步
- GitHub `deyu-deng/Mind` 直连（无需代理）
- 本地为主；WPS Cloud 2TB 为 Windows 端备份

## 注意
- Mac 端**不**应有 `.beacon/`、`.UTSystemConfig/`、顶层 `.claude/` 等 Windows 专属目录；若从 Win 同步带入，属交叉污染，应移回 Win 或忽略。
