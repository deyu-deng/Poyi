# Mind Vault · Meta 配置

命名规则 + .gitignore + 多平台配置（平台中立内核）。用户画像见 `Vault/meta/profile/profile.md`；系统命名规范以 `AGENTS.md` §5 为唯一权威（本文件仅作镜像，不另立命名法）。原 `RULES.md` 已归档至 `Loom/meta/archive/RULES.md`。

---

## 一、命名规则（镜像 AGENTS.md §5）

> 权威来源 = `AGENTS.md` §5（kebab-case、禁 PascalCase、禁中英混杂、项目 ≤1 词、文件用英文）。本段仅镜像，修改命名规则只改 AGENTS。

### 二级目录（kebab-case，与 AGENTS.md §5 一致）

| 类型 | 规则 | 示例 |
|------|------|------|
| 单字 | 直接用英文单词 | `math` `ai` `physics` |
| 多字 | kebab-case 拼接 | `vehicle-engineering` `formula-student-chassis` `ai-conversations` |
| 学科 | 英文单词 | `math` `physics` `ai` `engineer` `computer` `language` `tools` |
| 项目 | 项目代号 | `srtp` `plobios` `college-2026-spring` |
| 领域 | 长期责任名 | `vehicle-engineering` `formula-student-chassis` `personal-growth` |
| 资源 | 资源类型 | `ai-conversations` `reading-notes` `clippings` |

> 注：`Vault/notes/` 下既有「人工智能 AI」「数学 Math」等空格 + 中英混杂目录为历史遗留，暂不强制重命名以免破坏 Obsidian 链接；新增目录请统一 kebab-case。

### 文件

- 中文文件名允许（如 `线性代数学习笔记.md`），但**优先 kebab-case 英文**（与 AGENTS.md §5 一致）
- **禁下划线 `_`** / 一个词优先 / 多词用 kebab-case / 禁中英混杂

### 不动的例外（学术 / 第三方惯例）

- `package.json` / `package-lock.json` / `index.html` —— 框架要求
- `publication.bib` / `*.bib` —— BibTeX 标准
- 文献 PDF 文件名含下划线 —— Zotero / Google Scholar 惯例
- `node_modules/` / `dist/` / `build/` —— 工具约定

---

## 二、.gitignore 重要规则

```
.obsidian/          # Obsidian 本地设置（不同设备不同）
.claude/            # Claude Code 本地配置
.claudian/          # Claudian 插件数据（保留追踪）
.claudian/sessions/ # Claudian 会话 JSON（每次对话生成，会堆积）
_Inbox/             # Agent 临时区，不入库
```

---

## 三、多平台配置（`<MIND_ROOT>` 约定）

### vault 路径

- **macOS（当前设备）**：`/Users/ciel/Mind` = `<MIND_ROOT>`
- **Windows（镜像）**：`D:\Projects\Poyi` = `<MIND_ROOT>`（注：`D:\Cloud\Vault` 为 2026-06-25 拆分前旧路径，已作废）

### 同步策略（三路）

- GitHub: `deyu-deng/Mind`（版本控制）—— push 需 `HTTPS_PROXY=http://127.0.0.1:1087`
- WPS Cloud 2TB（日常备份，Windows 端为主）
- 本地（macOS）

### 平台专属文件

- `Vault/meta/computer-map.mac.json` — macOS 电脑/账户信息（见覆盖层 `Meta.mac.md`）
- `Vault/meta/computer-map.win.json` — Windows 电脑/账户信息（见覆盖层 `Meta.win.md`）

> **设备覆盖层**：macOS 专属事实放 `Vault/meta/system/Meta.mac.md`，Windows 专属事实放 `Vault/meta/system/Meta.win.md`。各端 Agent 只改自己的覆盖层，不在本共享文件写对方设备信息，避免双设备同步冲突。
