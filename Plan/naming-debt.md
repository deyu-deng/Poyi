# 历史命名待清理清单

> 命名规则变更日：2026-06-13
> 规则：禁下划线 _ / 一个词优先 / 多词用 kebab-case / 禁中英混杂

## 待重命名（不影响 skill 运行）

| 现状 | 建议改名为 | 理由 | 影响范围 |
|---|---|---|---|
| `Projects/05-Plobi_Animation` | `Projects/05-Plobi-Animation` | 下划线改连字符 | 内部引用、git history |

## 待记录但不急

| 现状 | 说明 |
|---|---|
| `Research/01-SRTP/Lit/Patents/2025_NUAA_CN121341270A_Multi_Mode_Steering_Cooperative_Control.pdf.pdf` | 双后缀 + 下划线，下划线保留（学术文献命名惯例），先修双后缀 |
| `Research/01-SRTP/Lit/Patents/2024_Breton_Tech_CN119489657A_...` | 同上，下划线保留 |
| `Projects/Sandbox/Code/extract_outline_v3.py` 等 | 下划线私有命名，未来重写时统一改 kebab-case |
| `Projects/Sandbox/Code/Openresource/Claude code` | 含空格，未来改 `claude-code` |
| `Projects/Sandbox/Code/Miniprogram/代码` | 中文路径名，可改 `wechat-mini` |
| `Projects/Sandbox/Code/Personal_Website` | 下划线，改 `personal-site` |

## 不动（学术 / 第三方惯例）

- `package.json` / `package-lock.json` / `index.html` —— 框架要求
- `publication.bib` / `*.bib` —— BibTeX 标准
- 文献 PDF 文件名含下划线 —— Zotero / Google Scholar 惯例（关键词分隔）
- `node_modules/` / `dist/` / `build/` —— 工具约定