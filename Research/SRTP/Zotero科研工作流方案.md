---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_2494010e647d11f1b8945254007bceed
    ReservedCode1: QfsOOX4/ykXYb8xnwmdY0XoHUyeP4+KWxHj+IL+srNXk21OqFlBohofIqmNPTfo1oBY8c8+LmJ5wmYhMSuNhyNp/iTu05jN5AEPjpjRIsZ+2c02mlbgk2aDZA8c6n19/y1+si4+Rf4j+sRGRQn0QBNXgTwSUNIfXsD5UsZosAh324p7EopQUxa9ivPg=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_2494010e647d11f1b8945254007bceed
    ReservedCode2: QfsOOX4/ykXYb8xnwmdY0XoHUyeP4+KWxHj+IL+srNXk21OqFlBohofIqmNPTfo1oBY8c8+LmJ5wmYhMSuNhyNp/iTu05jN5AEPjpjRIsZ+2c02mlbgk2aDZA8c6n19/y1+si4+Rf4j+sRGRQn0QBNXgTwSUNIfXsD5UsZosAh324p7EopQUxa9ivPg=
---

# Zotero 科研工作流优化方案

> 电动装载机多源能量-热系统协同管理 SRTP | 版本 v1.0 | 2026-06-10

---

## 一、现状诊断

### 1.1 三者实际结构与问题

```
D:\Data\Zotero                        ← 文献入口：Zotero 数据目录
├── zotero.sqlite                     ← 主数据库（3.1 MB）
├── storage/                          ← 22 个哈希目录，含 14 篇 PDF
│   ├── 3ETBR29Y/  → [1 PDF: Yao 2026 热回收]
│   ├── 8GKQ7GTQ/  → [1 PDF: Liu 2024 Dyna DRL]
│   └── ... (共 14 个有 PDF 的目录)
├── better-bibtex/                    ← Better BibTeX 插件（已装但自动导出配置为空）
│   └── read-only.json → []
├── translators/ styles/ locate/      ← Zotero 自带 & 插件资源
└── zotero.sqlite.bak                 ← 备份（每日自动）

D:\Cloud\Research\01-SRTP             ← 原始素材库
├── Literature_Review/
│   ├── Papers/
│   │   ├── English_Papers/           ← 手动存放的英文 PDF
│   │   ├── Chinese_Papers/           ← 手动存放的中文 PDF
│   │   └── 文献整理.xlsx
│   ├── Patent/
│   ├── publication.bib               ← 从 Zotero 导出的 BibTeX（手动？）
│   ├── 文献汇总表.xlsx               ← 8 篇中文论文结构化标注
│   └── 文献汇总表.xlsx.*（多个临时版本）
├── Project_Document/
│   └── 2026年...项目指南.xls
├── Reading_Notes/                    ← 空目录（未使用）
└── Deliverables/                     ← 空目录

D:\Cloud\Vault\Research\SRTP          ← 知识笔记库
├── Papers/
│   └── 文献汇总.md                   ← 33 篇英文 + 4 篇中文 + 13 篇专利的结构化汇总
├── Patent/
│   └── 专利汇总.md                   ← 重点专利深度笔记（3 篇）
├── Papers.md                         ← 空文件（未使用）
├── Patent.md                         ← 专利笔记
├── references.bib                    ← 206 行，~16 条 BibTeX（含重复条目 Guo2024Bilevel×3）
├── 项目总览.md                       ← SRTP 全景规划
└── Zotero科研工作流方案.md            ← 本文件
```

### 1.2 核心问题

| # | 问题 | 影响 |
|---|------|------|
| 1 | **Zotero ↔ Research 未自动同步** | Better BibTeX 自动导出未配置，publication.bib 和 PDF 需手动搬运 |
| 2 | **Research PDF 与 Zotero storage 重复** | 同一篇 PDF 可能在 D:\Data\Zotero\storage 和 D:\Cloud\Research\...\Papers 各存一份 |
| 3 | **Vault 无 Zotero 链接** | 笔记中无法一键跳回 Zotero 条目查看原文/批注 |
| 4 | **Reading_Notes 空置** | 设计存在但从未使用，阅读笔记无固定存放位置 |
| 5 | **references.bib 重复条目** | Guo2024Bilevel 出现 3 次，手工维护已失效 |
| 6 | **文献汇总 Excel 版本混乱** | \*.xlsx / \*.xlsx.bak / \*.xlsx.fixed / \*\_tmp.xlsx 四个版本并存 |
| 7 | **Zotero 数据库无备份策略** | .bak 只有一份滚动覆盖，无历史版本 |

---

## 二、优化目标

将三位一体的关系从当前"**松散耦合、手动搬运**"升级为"**自动同步、双向链接、单一数据源**"：

```
┌──────────────┐     自动导出 BibTeX + PDF      ┌──────────────────┐
│   Zotero     │ ──────────────────────────────> │    Research       │
│  文献入口     │ <────────────────────────────── │   原始素材库       │
│              │      双向链接 (zotero://)        │                  │
└──────┬───────┘                                 └────────┬─────────┘
       │                                                  │
       │  Zotero Better Notes                             │  Obsidian 引用
       │  或手动笔记抄录                                   │
       │                                                  │
       v                                                  v
┌──────────────────────────────────────────────────────────────────┐
│                       Vault (Obsidian)                            │
│                       知识笔记库                                   │
│  每篇文献 → 一个 .md 笔记文件（含 zotero:// 回链 + BibTeX key）    │
└──────────────────────────────────────────────────────────────────┘
```

**三个目录的重新定位：**

| 目录 | 角色 | 数据流 |
|------|------|--------|
| **Zotero** (`D:\Data\Zotero`) | 唯一数据源 (Single Source of Truth) | **产出** BibTeX、PDF → Research |
| **Research** (`D:\Cloud\Research`) | 自动同步镜像 + 项目文档存档 | **接收** Zotero 导出；存放 Deliverables、Project_Document |
| **Vault** (`D:\Cloud\Vault\Research`) | 知识加工与输出 | **引用** Research 中的 BibTeX；存放阅读笔记、文献综述 |

---

## 三、目录结构优化方案

### 3.1 Zotero 侧（无需大改）

```
D:\Data\Zotero                          ← 保持 Zotero 默认结构
├── zotero.sqlite
├── storage/                            ← Zotero 管理，不手动操作
└── better-bibtex/                      ← 配置自动导出
```

需要配置的内容见第四节。

### 3.2 Research 侧（精简 + 自动化）

```
D:\Cloud\Research\01-SRTP\
├── Literature_Review/
│   ├── Zotero_Export/                  ← 【新增】Better BibTeX 自动导出目标
│   │   ├── references.bib              ← 自动导出，每次 Zotero 变更时更新
│   │   └── PDFs/                       ← 【新增】ZotFile 自动导出 PDF
│   │       ├── Zhang2022Extending.pdf
│   │       ├── Zhou2026A.pdf
│   │       └── ...
│   ├── 文献汇总表.xlsx                 ← 保留，定期从 Zotero 报告导出更新
│   └── Patent/                         ← 保留
├── Reading_Notes/                      ← 【激活】存放从 Vault 导出的阶段性成果
├── Project_Document/                   ← 不变
└── Deliverables/                       ← 不变
```

**关键变化：**
- 删除 `Papers/English_Papers/` 和 `Papers/Chinese_Papers/`——由 Zotero + ZotFile 自动管理 PDF
- 新增 `Zotero_Export/` 作为 Better BibTeX 自动导出的唯一目标
- 删除 `publication.bib`（迁移到 `Zotero_Export/references.bib`）
- `Reading_Notes/` 用于存放阶段性汇总（如提交给导师的阅读报告）

### 3.3 Vault 侧（结构化笔记）

```
D:\Cloud\Vault\Research\SRTP\
├── 项目总览.md                         ← 不变
├── Papers/                             ← 【重构】每篇文献一个 .md
│   ├── _index.md                       ← 【新增】文献索引（替代原 文献汇总.md 的汇总功能）
│   ├── Zhou2026A.md                    ← 单篇深度笔记
│   ├── Li2025Integrated.md
│   ├── Sundar2026An.md
│   └── ...
├── Patent/                             ← 【重构】每篇专利一个 .md
│   ├── _index.md
│   └── ...（按 Citekey 命名）
├── Notes/                              ← 【新增】主题笔记（跨文献综合）
│   ├── 能量管理策略综述.md
│   ├── 热管理方案对比.md
│   └── RL-MPC协同框架笔记.md
├── references.bib                      ← 保留（从 Research/Zotero_Export/ 同步）
└── Zotero科研工作流方案.md              ← 本文件
```

**关键变化：**
- **一文献一笔记**：每篇 Zotero 条目对应一个 `{Citekey}.md`，用 BibTeX Citekey 作为文件名
- `_index.md` 替代 `文献汇总.md`，用 Dataview 插件自动生成文献表格
- 新增 `Notes/` 用于跨文献的综合主题笔记

---

## 四、Zotero 配置：自动化导出

### 4.1 Better BibTeX 自动导出

在 Zotero → 编辑 → 设置 → Better BibTeX → Automatic Export 中添加：

| 参数 | 值 |
|------|-----|
| **导出格式** | Better BibTeX |
| **目标路径** | `D:\Cloud\Research\01-SRTP\Literature_Review\Zotero_Export\references.bib` |
| **自动导出触发** | On Change（每次修改条目时自动更新） |
| **Citekey 格式** | `[auth:lower][year][title:fold:select=1,1:skipwords=10:lower]` |

**推荐 Citekey 格式说明：**
- `auth:lower` → 第一作者姓氏小写
- `year` → 四位年份
- `title:fold:select=1,1` → 标题首词（大写转小写）

示例产出：`zhou2026a`、`li2025integrated`、`sundar2026an`

### 4.2 ZotFile 自动导出 PDF（可选但推荐）

安装 ZotFile 插件后配置：

| 参数 | 值 |
|------|-----|
| **Source Folder** | `D:\Data\Zotero\storage` |
| **Location of Files** | `D:\Cloud\Research\01-SRTP\Literature_Review\Zotero_Export\PDFs` |
| **命名格式** | `{%a_}{%y_}{%t}` |
| **子文件夹** | `/{%c}` （按 Collection 分文件夹） |

这样每次将 PDF 拖入 Zotero 时，ZotFile 会自动重命名并复制到 Research 目录。

### 4.3 Zotero 备份配置

在 Zotero → 编辑 → 设置 → 高级 → 文件和文件夹中：

| 参数 | 值 |
|------|-----|
| **数据目录** | `D:\Data\Zotero`（当前不变） |
| **备份策略** | 通过 Windows 任务计划，每日将 `zotero.sqlite` 复制到 `D:\Cloud\Research\01-SRTP\Backups\Zotero\`，文件名带日期 `zotero_YYYYMMDD.sqlite` |

PowerShell 备份脚本（存为 `backup_zotero.ps1`，用任务计划每日执行）：
```powershell
$src = "D:\Data\Zotero\zotero.sqlite"
$dstDir = "D:\Cloud\Research\01-SRTP\Backups\Zotero"
$date = Get-Date -Format "yyyyMMdd"
if (!(Test-Path $dstDir)) { New-Item -Path $dstDir -ItemType Directory -Force }
Copy-Item $src "$dstDir\zotero_$date.sqlite"
# 保留最近 30 天
Get-ChildItem $dstDir -Filter "zotero_*.sqlite" | 
    Sort-Object LastWriteTime -Descending | 
    Select-Object -Skip 30 | 
    Remove-Item
```

---

## 五、操作流程

### 5.1 文献入库流程（日常高频操作）

```
发现论文 → Zotero Connector 一键抓取 → Zotero 自动：
  ├─ 下载 PDF → storage/{hash}/ 
  ├─ 提取元数据（标题/作者/DOI/摘要）
  └─ Better BibTeX 自动更新 references.bib → D:\Cloud\Research\...\Zotero_Export\
                                    ↓
                        Vault 侧 Obsidian 检测到 bib 变化
                                    ↓
                        手动创建 {Citekey}.md 笔记（或批量生成）
```

**步骤分解：**

1. **浏览器中**：遇到目标论文 → 点击 Zotero Connector 图标
2. **Zotero 自动完成**：
   - PDF 下载到 `storage/`
   - 元数据从 DOI/Google Scholar 自动补全
   - Better BibTeX 自动更新 `D:\Cloud\Research\...\Zotero_Export\references.bib`
3. **论文归入 Zotero 分类**：
   - 拖入对应的 Collection（如 `SRTP/能量管理`、`SRTP/热管理`、`SRTP/工况识别`）
   - 添加标签（Tag）：`#RL-MPC`、`#装载机`、`#电池老化` 等

### 5.2 文献阅读与笔记流程（核心价值环节）

```
Zotero 中打开 PDF → 阅读 + 高亮批注
                         ↓
            Zotero 内置阅读器或外部 PDF 阅读器
                         ↓
        提取关键信息 → 写入 Vault 笔记
```

**标准笔记模板**（每个 `{Citekey}.md`）：

```markdown
---
citekey: zhou2026a
title: "A Coordinated Optimization Framework for Energy and Thermal Management..."
authors: "Zhou G, Wen B, Gao R"
year: 2026
journal: "Applied Thermal Engineering"
tags: [RL-MPC, energy-thermal-coupling, HEV]
zotero: "zotero://select/items/@{ZoteroItemKey}"
bibtex: "[[references.bib#^zhou2026a]]"
---

# {Citekey}

## 一句话总结
> 用 NMPC 多目标协同优化框架，同时优化油耗、SOC 和电池老化，实现能量与热管理协同。

## 核心问题
- 传统方案将能量管理与热管理分离，忽略两者耦合关系
- 独立优化无法达到全局最优，牺牲经济性和电池寿命

## 核心方法
- **框架**：NMPC 多目标协同优化
- **优化目标**：油耗 + SOC 维持 + 电池老化
- **约束**：座舱温度舒适性、动力需求、热安全边界
- **求解方式**：非线性规划在线滚动优化

## 关键结果
- 油耗降低 X%，电池退化减缓 Y%
- 座舱温度偏差控制在 ±Z°C 内

## 与我课题的关系
- 【高/中/低】相关
- 可借鉴 NMPC 协同框架，替换为装载机工况
- 需要适配的点：装载机循环工况特性不同，约束条件需调整

## 待深入问题
- [ ] NMPC 在装载机的计算实时性是否满足？
- [ ] 电池老化模型的参数如何获取？

## 关键图表
- Fig.3: 系统架构图 → 复现时可参考
- Fig.7: 对比实验 → 作为 baseline 对比对象

## 阅读日期
2026-06-10
```

### 5.3 跨文献综合笔记流程（阶段产出）

当完成一批文献阅读后，在 `Notes/` 下创建主题笔记：

```markdown
# 能量管理策略综述

## 方法分类
| 方法 | 代表论文 | 优点 | 缺点 | 装载机可行性 |
|------|---------|------|------|-------------|
| 规则型 | ... | 实时性好 | 无法最优 | 低 |
| ECMS | Zhang2021... | 理论最优 | 工况敏感 | 中 |
| MPC | Zhou2026A, Li2025 | 多目标 | 计算量大 | 高 |
| DRL | Liu2024, Zhang2026 | 自适应强 | 训练成本 | 高 |
| RL-MPC混合 | 多篇 | 兼顾两者 | 复杂度高 | ★首选 |

## 我们的选型理由
...
```

### 5.4 导出与交付流程（阶段性产出）

```
Vault 笔记（Markdown） 
    → Pandoc 导出为 Word/PDF → Research/Deliverables/
    
Vault references.bib + 文献综述
    → 直接引用 → 论文/中期报告
```

---

## 六、同步与联动策略

### 6.1 数据流全景

```
┌─────────────────────────────────────────────────────────────────────┐
│                         单向自动流                                    │
│                                                                     │
│  Zotero ──Better BibTeX──> Research/Zotero_Export/references.bib    │
│  Zotero ──ZotFile───────> Research/Zotero_Export/PDFs/*.pdf         │
│                                                                     │
├─────────────────────────────────────────────────────────────────────┤
│                         手动联动                                     │
│                                                                     │
│  Research/references.bib  ←─复制──>  Vault/references.bib           │
│  Zotero Item Key          ←─嵌入──>  Vault/{Citekey}.md (zotero://) │
│                                                                     │
├─────────────────────────────────────────────────────────────────────┤
│                         定期同步                                     │
│                                                                     │
│  Zotero 数据库            ──每日备份──>  Research/Backups/Zotero/    │
│  Vault 笔记               ──Git 提交──>  远程仓库 (如有)             │
└─────────────────────────────────────────────────────────────────────┘
```

### 6.2 双向链接实现

**从 Vault 笔记跳回 Zotero：**

在笔记 YAML frontmatter 中记录 `zotero: zotero://select/items/@{ZoteroItemKey}`。
获取 Zotero Item Key 的方法：
- Zotero 中选中条目 → 右键 → "Show Item Key"
- 或通过 Better BibTeX citekey 反查

**从 Zotero 跳转到 Vault 笔记（Obsidian）：**

使用 Zotero 的 "Note" 字段或 "Extra" 字段，填入：
```
obsidian://open?vault=Research&file=SRTP/Papers/zhou2026a.md
```

或更简单：在 Zotero 条目的 "Extra" 字段中填 `vault: SRTP/Papers/zhou2026a`，便于搜索。

### 6.3 BibTeX 唯一性保证

Better BibTeX 自动导出是**单一数据源**。Vault 侧的 `references.bib` 应该是 Research 侧的副本：

```powershell
# 同步脚本 sync_bib.ps1
Copy-Item "D:\Cloud\Research\01-SRTP\Literature_Review\Zotero_Export\references.bib" `
          "D:\Cloud\Vault\Research\SRTP\references.bib" -Force
```

每次 Zotero 更新后手动执行一次，或在 Obsidian 中通过 Shell Commands 插件绑定快捷键。

**当前问题修复**：Vault `references.bib` 中 Guo2024Bilevel 出现 3 次（完全重复的条目），应改为从自动导出版本覆盖，彻底消除手工维护。

---

## 七、文件命名规范

### 7.1 BibTeX Citekey（Zotero 自动生成）

```
格式：auth:lower + year + title首词（小写）
示例：zhou2026a, li2025integrated, sundar2026an
```

### 7.2 PDF 文件（ZotFile 自动重命名）

```
格式：{第一作者}_{年份}_{标题简写}.pdf
示例：Zhou_2026_Coordinated_Optimization_Framework.pdf
```

### 7.3 Vault 笔记文件

```
格式：{Citekey}.md
示例：zhou2026a.md, li2025integrated.md
```

**索引文件**：`_index.md`（下划线前缀确保排在文件列表顶部）

### 7.4 主题笔记

```
格式：{主题}_{类型}.md
示例：能量管理策略综述.md, RL-MPC协同框架笔记.md, 热管理方案对比.md
```

---

## 八、工具链清单

| 工具 | 用途 | 安装状态 |
|------|------|----------|
| **Zotero** | 文献管理核心 | ✅ 已安装 (D:\Data\Zotero) |
| **Better BibTeX** | 自动导出 BibTeX，生成 Citekey | ✅ 已安装，待配置自动导出 |
| **ZotFile** | 自动重命名并导出 PDF | ⬜ 推荐安装 |
| **Zotero Connector** | 浏览器一键抓取文献 | ⬜ 确认安装 |
| **Obsidian** | Markdown 笔记管理（Vault） | ✅ 已使用 (D:\Cloud\Vault) |
| **Dataview 插件** | Obsidian 中自动生成文献索引表 | ⬜ 推荐安装 |
| **Pandoc** | Markdown 导出为 Word/PDF | ⬜ 按需安装 |
| **Git** | Vault 笔记版本控制 | ⬜ 强烈推荐 |

### Obsidian Dataview 示例

在 `Papers/_index.md` 中：

```markdown
# 文献索引

```dataview
TABLE 
  title as "标题", 
  authors as "作者", 
  year as "年份",
  journal as "期刊",
  tags as "标签"
FROM "SRTP/Papers"
WHERE citekey != null
SORT year DESC
```
```

---

## 九、迁移路径（当前 → 目标）

### 第一阶段：配置自动化（本周）

- [ ] 1. 配置 Better BibTeX 自动导出到 `Research/Zotero_Export/references.bib`
- [ ] 2. 安装 ZotFile 并配置 PDF 自动导出
- [ ] 3. 创建 `Research/Backups/Zotero/` 目录，设置每日备份任务

### 第二阶段：清理与迁移（本周 ~ 下周）

- [ ] 4. 删除 `Research/Literature_Review/Papers/English_Papers/` 和 `Chinese_Papers/`（PDF 迁移由 ZotFile 自动处理）
- [ ] 5. 清理 `Literature_Review/` 下的 Excel 临时文件（保留一个最终版）
- [ ] 6. 将 `publication.bib` 内容合并到 Zotero，确认所有条目都在 Zotero 中
- [ ] 7. 用 Better BibTeX 重新导出，覆盖 `Research/Zotero_Export/references.bib`
- [ ] 8. 同步到 Vault：`references.bib`

### 第三阶段：笔记重构（下周 ~ 一个月）

- [ ] 9. 为 33 篇核心英文论文创建 `{Citekey}.md` 笔记（可用脚本批量生成模板）
- [ ] 10. 在 `Papers/_index.md` 中配置 Dataview 查询
- [ ] 11. 将原 `Papers/文献汇总.md` 的表格拆分为独立笔记
- [ ] 12. 创建 `Notes/` 下的主题综合笔记

### 第四阶段：持续优化

- [ ] 13. `Vault/` 目录纳入 Git 版本控制
- [ ] 14. 定期检查 Better BibTeX 导出是否正常
- [ ] 15. 每读完一篇文献，立即写笔记（不积压）

---

## 十、常见问题与应对

| 问题 | 应对 |
|------|------|
| **Zotero 和 Obsidian 同时打开 PDF 冲突？** | ZotFile 复制模式（不改动 storage 原文件），两处 PDF 独立 |
| **Better BibTeX 导出的 bib 有乱码？** | 检查 Zotero 条目的语言设置，确保标题/作者为英文 |
| **笔记太多找不到？** | 依赖 Obsidian 全局搜索 + Dataview 索引 + `_index.md` |
| **换了电脑怎么办？** | Zotero 数据目录 + Research + Vault 都在 `D:\Cloud\` 下，同步 Cloud 文件夹即可 |

---

## 附录 A：批量生成笔记模板脚本

```python
# generate_notes.py — 从 references.bib 批量生成 {citekey}.md 模板
# 放在 D:\Cloud\Vault\Research\SRTP\ 下运行

import re
import os

bib_path = "references.bib"
output_dir = "Papers"

os.makedirs(output_dir, exist_ok=True)

with open(bib_path, "r", encoding="utf-8") as f:
    content = f.read()

# 按 @ 分割条目
entries = re.split(r'\n(?=@)', content)

for entry in entries:
    if not entry.strip():
        continue
        
    # 提取 citekey
    citekey_match = re.search(r'@\w+\{(\w+)', entry)
    if not citekey_match:
        continue
    citekey = citekey_match.group(1)
    
    # 提取 title
    title_match = re.search(r'title\s*=\s*\{(.+?)\}', entry)
    title = title_match.group(1) if title_match else "Untitled"
    
    # 提取 author
    author_match = re.search(r'author\s*=\s*\{(.+?)\}', entry)
    author = author_match.group(1) if author_match else "Unknown"
    
    # 提取 year
    year_match = re.search(r'year\s*=\s*\{(\d{4})', entry)
    year = year_match.group(1) if year_match else "????"
    
    note_path = os.path.join(output_dir, f"{citekey}.md")
    if os.path.exists(note_path):
        continue  # 跳过已存在的
    
    template = f"""---
citekey: {citekey}
title: "{title}"
authors: "{author}"
year: {year}
journal: ""
tags: []
zotero: ""
---

# {citekey}

## 一句话总结
> 

## 核心问题
- 

## 核心方法
- **框架**：
- **优化目标**：
- **求解方式**：

## 关键结果
- 

## 与我课题的关系
- 【高/中/低】
- 

## 待深入问题
- [ ] 

## 阅读日期
"""
    with open(note_path, "w", encoding="utf-8") as f:
        f.write(template)
    print(f"Created: {citekey}.md")

print("Done.")
```

## 附录 B：Directory Tree（目标态）

```
D:\Data\Zotero\                          # Zotero 数据（不变）
D:\Cloud\Research\01-SRTP\
├── Literature_Review\
│   ├── Zotero_Export\                   # Better BibTeX 自动导出
│   │   ├── references.bib
│   │   └── PDFs\                        # ZotFile 自动导出
│   ├── 文献汇总表.xlsx                   # 最终干净版
│   └── Patent\
├── Notes\                               # 阅读笔记的阶段性导出
├── Project_Document\
├── Deliverables\
└── Backups\Zotero\                      # 每日数据库备份

D:\Cloud\Vault\Research\SRTP\
├── 项目总览.md
├── Papers\
│   ├── _index.md                        # Dataview 文献索引
│   ├── zhou2026a.md
│   ├── li2025integrated.md
│   └── ...（33+ 篇笔记）
├── Patent\
│   ├── _index.md
│   └── ...（13 篇专利）
├── Notes\
│   ├── 能量管理策略综述.md
│   └── 热管理方案对比.md
├── references.bib                       # 从 Research 同步
└── Zotero科研工作流方案.md               # 本文件
```

---

> **本方案核心原则**：Zotero 是唯一数据源 → Research 是自动同步镜像 → Vault 是知识加工厂。不手动搬运 PDF，不手动维护 BibTeX，所有笔记可回溯原文。
*（内容由AI生成，仅供参考）*
