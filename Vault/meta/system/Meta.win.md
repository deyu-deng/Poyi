# Mind Vault · Meta（Windows 覆盖层）

> 本文件仅含 **Windows 专属** 事实。由 Win 端 Agent 维护，Mac 端 Agent 不修改。
> 共享内核见 `system/Meta.md`；macOS 专属见 `system/Meta.mac.md`。

## 本机环境
- **设备**：Win 桌面（Marvis + Antigravity），主生产力
- **`<MIND_ROOT>`** = `D:\Projects\Poyi`
- **机器快照**：`Vault/meta/computer-map.win.json`
- **课程目录（Windows-only）**：`D:\Cloud\Courses\`（Mac 端无对应，触发 filesystem skill 时由 Win Agent 处理）

## 同步
- GitHub `deyu-deng/Mind`：push 需 `HTTPS_PROXY=http://127.0.0.1:1087`
- WPS Cloud 2TB（日常备份）
- 本地（Windows）

## 注意
- Windows 根已为 `D:\Projects\Poyi`（2026-06-25 拆分前旧路径 `D:\Cloud\Vault` 已作废）。
- Windows 专属目录（`.beacon/`、`.UTSystemConfig/`、顶层 `.claude/`）仅存在于本机，不期望出现在 Mac 端。
