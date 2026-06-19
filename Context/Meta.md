# Aether Vault · Meta 配置

> 本文件汇总：用户偏好 + 记忆 + 命名规则 + 多平台配置。
> 高频信息会同步到 Persona.md；本文件保留**操作规范**层面。

---

## 一、命名规则总览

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
- 命名规则变更日：**2026-06-13**
- 规则：**禁下划线 `_`** / 一个词优先 / 多词用 kebab-case / 禁中英混杂

---

## 二、命名待清理清单（历史）

### 待重命名（不影响 skill 运行）

| 现状 | 建议改名为 | 理由 | 影响范围 |
|---|---|---|---|
| ~~`Projects/05-Plobi_Animation`~~ | ~~`Projects/05-Plobi-Animation`~~ | 已重构删除 | — |

> ✅ 2026-06-19 v2 重构：原 `Plan/`、`Research/`、`copilot/` 等品牌命名已统一清理

### 待记录但不急

| 现状 | 说明 |
|---|---|
| ~~`Research/01-SRTP/Lit/Patents/2025_NUAA_...pdf.pdf`~~ | 已迁移到 `Projects/SRTP/Papers/`；文件名双后缀保留 |
| `Projects/Sandbox/Code/extract_outline_v3.py` 等 | 下划线私有命名，未来重写时统一改 kebab-case |

### 不动（学术 / 第三方惯例）

- `package.json` / `package-lock.json` / `index.html` —— 框架要求
- `publication.bib` / `*.bib` —— BibTeX 标准
- 文献 PDF 文件名含下划线 —— Zotero / Google Scholar 惯例
- `node_modules/` / `dist/` / `build/` —— 工具约定

---

## 三、多平台配置

### vault 路径
- **macOS（当前）**：`~/Documents/` = vault 根
- **Windows（镜像）**：`D:\Cloud\Vault`（computer-map.win.json 保留）

### 多端同步策略
- GitHub: `Deng-Deyu/Aether`（版本控制）
- WPS Cloud 2TB（日常备份）
- 本地（macOS）

### 平台专属文件
- `computer-map.mac.json` — macOS 电脑/账户信息
- `computer-map.win.json` — Windows 电脑/账户信息
- `computer-map.json` — 已删除（旧版本）

### .gitignore 重要规则
```
.obsidian/          # Obsidian 本地设置（不同设备不同）
.claude/            # Claude Code 本地配置
.claudian/          # Claudian 插件数据（保留追踪）
_Inbox/             # Agent 临时区，不入库
```

---

## 四、笔记语言规范

- **笔记语言**：中文优先
- **公式**：只用单行 `$...$`，禁止 `$$...$$`
- **表格**：用于对比（≤4 列），避免过度使用
- **示例**：典型且有难度，不写完整计算

---

## 五、用户基本信息速查

| 项目 | 内容 |
|------|------|
| 姓名 | 邓德彧（小龟） |
| 学籍 | 浙江大学 · 能源工程学院 · 车辆工程 · 大一 → 大二过渡 |
| 笔记本 | macOS（首次 MacBook），用户名 `ciel` |
| Apple ID | 中国大陆，3288979284@qq.com |
| GitHub | `Deng-Deyu` |
| 时区 | 中国（UTC+8） |

更详细的画像见 `Context/Persona.md`。

---

## 六、扩展阅读

- `Context/SOUL.md` — Agent 人格
- `Context/Persona.md` — 用户画像
- `Context/RULES.md` — Agent 写入决策树
- `Knowledge/.pouch/STYLE.md` — 笔记风格完整规范（如存在）

---

_本文件最后更新：2026-06-19（v2 重构，合并自 memory.md + naming-debt.md）_