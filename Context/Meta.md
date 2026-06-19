# Aether Vault · Meta 配置

命名规则 + .gitignore + 多平台配置。笔记语言规范见 `Context/RULES.md`，用户画像见 `Context/Persona.md`。

---

## 一、命名规则

### 二级目录（PascalCase）

| 类型 | 规则 | 示例 |
|------|------|------|
| 单字 | 直接用英文单词 | `Math` `AI` `Physics` |
| 多字 | PascalCase 拼接 | `VehicleEngineering` `FormulaStudentChassis` `AIConversations` |
| 学科 | 英文单词 | `Math` `Physics` `AI` `Engineer` `Computer` `Language` `Tools` |
| 项目 | 项目代号 | `SRTP` `PlobiOS` `College2026Spring` |
| 领域 | 长期责任名 | `VehicleEngineering` `FormulaStudentChassis` `PersonalGrowth` |
| 资源 | 资源类型 | `AIConversations` `ReadingNotes` `Clippings` |

### 文件

- 中文文件名允许（如 `线性代数学习笔记.md`），但**优先 PascalCase 英文**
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

## 三、多平台配置

### vault 路径

- **macOS（当前）**：`~/Documents/` = vault 根
- **Windows（镜像）**：`D:\Cloud\Vault`

### 同步策略（三路）

- GitHub: `Deng-Deyu/Aether`（版本控制）—— push 需 `HTTPS_PROXY=http://127.0.0.1:1087`
- WPS Cloud 2TB（日常备份）
- 本地（macOS）

### 平台专属文件

- `Context/computer-map.mac.json` — macOS 电脑/账户信息
- `Context/computer-map.win.json` — Windows 电脑/账户信息