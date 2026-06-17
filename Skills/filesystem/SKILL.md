---
name: filesystem
version: 2.1.0
description: "整台电脑（至少 D 盘 + C 盘）的文件系统 skill。Agent 在 D:\\ 或 C:\\ 任何目录执行 mkdir / mv / npm install / 写新文件 / 寻找位置 之前必须加载。解决：乱命名、找不到文件夹、反复装依赖、新旧混杂、空间占用、C 盘 vs D 盘职责混淆。"
metadata:
  scope: D:\\ 整盘 + C:\\ 用户目录（不含 Windows/Program Files）
  priority: critical
  depends_on: user-profile（仅项目编号生成时）
  data_file: Vault/Context/computer-map.json
  scripts: [scripts/generate-map.py]
  references:
    - naming-workflow.md            # skill 命名流程 + 用户否决过的名字库
    - sync-strategy.md              # D:\\Cloud\\ vs ~/.hermes/skills/ 同步
    - workflow.md                  # 5 步工作流 + 清理细节（合并 cleaning-checklist + scan-then-ask-workflow）
    - cleanup-recipes.md            # 14 个可复用 recipe
    - scan-rules.md                 # Python iterdir 缓存 + bash 子 shell 陷阱
    - c-drive-audit.md              # C 盘特化（"假病毒"识别 + Desktop 隐藏空间）
    - misc-conventions.md           # 命名/位置/Sandbox 杂项
  supersedes: cloud-file-orchestrator + host-context
---

# Filesystem — 整台电脑的文件系统 skill

> **本 skill 是 D 盘所有文件操作的入口 + C 盘审计手册。C 盘操作见 §9 + references/c-drive-audit.md。**
> **Agent 加载后必须输出"✓ 已加载 filesystem"并执行 §3 决策树。**
> **本 skill 由 cloud-file-orchestrator + host-context 合并而来（2026-06-13）。**

---

## 0. 关键陷阱 — 不要重蹈本 skill 自身的诞生之错

本 skill 在 2026-06-13 经历了三次自我修正才定型，三次错都是**同一类**——记下来防止下次再犯。

### 陷阱 0.1：扫描全盘前不要假设工作区

- ❌ 早期版本叫 `cloud-file-orchestrator`，把 `D:\Cloud\` 当成"用户电脑"
- 真相：`D:\Cloud\` 只是 D 盘 14 个顶层目录中的 1 个。还有 `Data/` `Development/` `Software/` `Tools/` `Games/` `Inbox/` `Users/` `tmp/` 等用户实际主战场
- **规则**：处理任何"电脑文件结构"类任务，**第一步必须 `ls D:\` 看清全局**，不要从用户提到的某个目录名推断出整个心智模型

### 陷阱 0.2：命名不要凭程序员审美

- ❌ 我提过的差名字：`cloudfile`、`papers`、`notes`、`exam`、`profile`、`scaffold`、`scaffold`、`host`、`sign`
- 用户两次否决：第一次嫌太长（`cloud-file-orchestrator`），第二次嫌"太随意"
- ✅ 用户最终拍板的名字反映**真实用途**：filesystem / newproject / papers / notes / inbox / exam / profile / zju
- **规则**：建/改 skill 名前，**必须问用户**。给候选时至少给 3 个，每个带语义解释，不要直接定

### 陷阱 0.3：批量字符串替换会在语义位置破坏原文

- 在合并 filesystem 时，我用 `replace_all` 把所有 `cloud-file-orchestrator` 替换成 `filesystem` —— 包括 `supersedes:` 字段、§0 标题、历史段落
- 结果：出现 `supersedes: filesystem + filesystem`、`§0 filesystem + filesystem 合并而来` 这种自指废话
- **规则**：批量改名时**先列受影响行**，确认替换语义安全后**逐个 patch**，不要盲目 replace_all

### 陷阱 0.4：合并前确认职责真正重叠

- 当时提议把 `host-context` 合并进 `cloud-file-orchestrator` 时，我先用了一个错名字 `cloudfiles` —— 用户立刻指出 "这个名字本身就是错的，因为 skill 处理的是整台电脑不是 Cloud/"
- **规则**：合并两个 skill 前，**先写出合并后的统一心智模型**（一句话：\"这个 skill 帮 Agent 做什么？\"），名字从心智模型推导，**不要先起名再合并**

### 陷阱 0.5：C 盘 vs D 盘职责不要混淆（2026-06-15 新增）

- 用户多次纠正："这个 skill 处理整台电脑，不是 Cloud/"
- **D 盘**：用户主动管理的资产（Cloud/Library 破解版收藏、Projects/Sandbox 实验、Cloud/Vault 笔记）
- **C 盘**：被动产生的数据（软件缓存、聊天数据库、OneDrive 临时、卸载备份残留）+ 必须保留的系统区
- **规则**：听到用户说"X 在哪"，**先判断在哪个盘**，不要默认 Cloud/

### 陷阱 0.6：D:/Software/ vs D:/Cloud/Library/ 不要混淆（2026-06-15 新增）

| 路径 | 角色 |
|---|---|
| `D:\Software\` | **已装软件本地**（注册表依赖，不能动） |
| `D:\Cloud\Library\` | **破解版安装包收藏**（按 CAD/Media/Game/Dev 分组，可自由移动） |
| `D:\Inbox\` 根 | **临时安装包**（装完即删） |

- 我曾把 `D:\Cloud\Library/` 当作"软件本地"——**完全错**
- **规则**：看到 `software` 字样，**先确认是已装软件还是安装包收藏**

### 陷阱 0.7：scan → ask → propose → preview → wait 五步不可压缩（2026-06-15 强化）

用户 2026-06-13 反复强调过，2026-06-15 我又犯：
- C 盘扫描时用户问"yyb 是什么"，我直接判定"可能是病毒"——**用户差点恐慌去杀 360 全盘扫描**
- 真实情况：`yyb/` 是百度网盘 P2P 加速组件，**不是病毒**
- **教训**：**任何文件审计任务必须先 SCAN → 报告 → 等指令**，**不要用"病毒"等强情绪词吓用户**

详细工作流见 `references/workflow.md`。

### 陷阱 0.8：Desktop 隐藏空间挖掘（2026-06-15 新增）

- 用户说"C 盘满了"，第一反应应该是扫 `Desktop/` —— 经常有 30+ GB 的"卸载备份"残留
- 实测：`SW_Cleanup_Backup2_20260614_191605/` 占 34.14 GB，但用户以为"早就删了"
- **规则**：C 盘满了，先 `du -sh /c/Users/xgbc/Desktop/` —— 80% 概率找到大头

### 陷阱 0.9：Cloud 子目录不能和 D 盘根同名（2026-06-15 强化）

- ❌ Cloud 下子目录 `Software/` `Tools/` `Inbox/` 都会和 D 盘根同名 → 概念混淆
- ✅ 改名后：Cloud/Library/（破解版收藏，区别于 D/Software/ 已装软件）

### 陷阱 0.10：用户说"以后我自己处理"立即停止（2026-06-13）

- 用户多次说"我自己来" → Agent 必须立即停止追问
- 写入 memory 和本 skill，下次遇到同类话题不要主动提

### 陷阱 0.11：用户说"yyb 卸了 QQ"不要立刻判定中毒（2026-06-15 新增）

- 用户报"某个目录的 uninstall 卸了 QQ"，可能是：
  - 🟢 PUA bug（百度网盘加速组件的常见行为，70%）
  - 🟡 真正的灰软件捆绑（20%）
  - 🔴 木马（10%）
- **规则**：看到 "beacon_report.log" 等字眼**不要恐慌**——0 字节文件不是证据，先 ls 看内容
- 详见 `references/c-drive-audit.md`

---

## 1. 命名规则（强制 — 2026-06-13 生效）

| 规则 | 说明 | 反例 |
|---|---|---|
| **禁下划线 `_`** | 命名中绝不出现下划线作为分隔符 | `my_file`, `extract_outline.py` ❌ |
| **一个词优先** | 单个英文单词能表达就用单词 | `homework`, `notes`, `slides` ✅ |
| **多词用 kebab-case** | 必须多词时用连字符 `-` 连接 | `course-work`, `prism-bridge` ✅ |
| **禁中英混杂** | 一个名字要么全英文要么全中文 | `my-笔记`, `笔记-file` ❌ |
| **能用英文就用英文** | 默认英文命名（便于命令行） | `homework` 优于 `作业` |
| **必须中文时用中文** | 课程专有名词、人名除外 | `习概`, `马原资料` ✅ |
| **项目编号** | `Projects/{NN-Name}/` 两位数 + 连字符 | `01-Prism`, `06-Website` ✅ |
| **课程命名** | `Courses/{YYYY学期-课程名}/` | `2025秋冬-线性代数` ✅ |
| **事件命名** | `Events/{YYYYMMDD-事件名}/` | `20260510-浙大AI全栈极速黑客松` ✅ |
| **文件命名** | 单个英文描述性单词 或 kebab-case | `proposal.md`, `index.html` ✅ |
| **日期前缀** | 需要时间标识时 `YYYY-MM-DD_` | `2026-06-10-期中笔记.md` ✅ |
| **第三方不动** | npm / 框架 / 学术惯例文件名不强制 | `package.json`, `index.html` 不动 |

---

## 2. computer-map.json（D 盘结构地图）

`D:\Cloud\Vault\Context\computer-map.json`（39.6 KB，14 顶层 + 110 二层）

### 2.1 D 盘顶层速览

| 顶层 | 角色 | 进入 | 禁止 |
|---|---|---|---|
| `Cloud/` | 核心资产（云同步） | 学习/开发/设计心血 | 软件缓存 |
| `Data/` | 软件运行时数据 | 软件配置/缓存/数据库 | 项目文件 |
| `Development/` | 开发环境 | Runtime/SDK/AI 引擎 | 项目代码 |
| `Games/` | 游戏客户端 | 游戏安装 | — |
| `Inbox/` | **临时中转站**（已扁平化）| 下载/接收/网盘临时。**所有文件直接散落在根，0 子目录**（2026-06-15） | 长期保留 |
| `Software/` | **已装软件（注册表依赖）** | 重型安装版软件 | — |
| `Tools/` | 便携工具 + 脚本 | 无注册表依赖的便携软件 | — |
| `Users/` | D 盘用户目录副本 | 用途待澄清 | — |
| `tmp/` | 临时文件 | preview 等 | 长期保留 |

### 2.2 重要路径速查

| 用途 | 路径 |
|---|---|
| 你的项目代码 | `D:\Cloud\Projects\01-Prism\` 等 |
| SRTP 文献 | `D:\Cloud\Research\01-SRTP\Lit\` |
| 你的笔记 | `D:\Cloud\Vault\Knowledge\` |
| 你的日记 | `D:\Cloud\Vault\Journal\` |
| 个人 skill | `D:\Cloud\Vault\Skills\` |
| **破解版安装包收藏** | `D:\Cloud\Library\`（CAD/Media/Game/Dev 分组） |
| **已装软件本地** | `D:\Software\` |
| 临时安装包 | `D:\Inbox\` 根（扁平化） |
| Zotero 文献库 | `D:\Data\Literature\storage\` |
| 微信本地数据库 | `D:\Data\Collaboration\WeChat\` |
| 钉钉本地数据库（V3 加密） | `D:\Data\Collaboration\DingTalk\` |
| ZJU 自动签到脚本 | `D:\Tools\Scripts\ZJU-live-better\` |
| 钉钉解密工具 | `D:\Tools\dingtalk-exporter\` |
| Ollama 模型 | `D:\Development\AI\OllamaModels\` |
| Python 环境 | `D:\Development\Runtimes\Miniconda\` |
| 你的 dotfiles 副本 | `D:\Development\Home\`（2026-06-15 待测试是否在用） |
| WSL Ubuntu 虚拟磁盘 | `D:\Development\Virtualization\WSL\Ubuntu\ext4.vhdx` |

### 2.3 如何使用 computer-map.json

Agent 加载本 skill 后，应通过 search_files 或 read_file 读取 `D:\Cloud\Vault\Context\computer-map.json`，获取完整目录树和注释。

如果用户问"XX 在哪"，先查这个 JSON，再决定。

如果 JSON 不够深（只覆盖 2 层），用 `terminal` 实时 `ls` 查询深层。

---

## 3. 决策树（Agent 加载后必须执行）

### 3.1 "我要新建/保存 X 到哪里？"

```
X 是什么类型？
├── Office 文档 (.docx/.pptx/.xlsx)
│   ├── 课程相关？→ Cloud/Courses/{学期-课名}/Homework 或 Notes
│   ├── 项目相关？→ Cloud/Projects/{项目}/Docs/
│   ├── 科研相关？→ Cloud/Research/{课题}/Docs/
│   ├── 媒体相关？→ Cloud/Media/{分类}/...
│   └── 其他？→ ❓ 问用户
├── 学术文献 PDF
│   ├── 英文学术论文 → Cloud/Research/{课题}/Lit/Papers/English/
│   ├── 中文学术论文 → Cloud/Research/{课题}/Lit/Papers/Chinese/
│   └── 专利         → Cloud/Research/{课题}/Lit/Patents/
├── 代码文件 (.ts/.py/.js/.tsx)
│   ├── 属于哪个项目？→ Cloud/Projects/{项目}/Code/{包名}/
│   ├── Sandbox 实验？→ Cloud/Projects/Sandbox/{类型}/{实验名}/Code/
│   └── 新建项目？→ §3.2（调用 newproject skill）
├── 媒体文件 (.mp4/.mp3/.jpg/.png)
│   ├── 创作内容？→ Cloud/Media/{Music|Pictures|Videos}/...
│   ├── 课程录像？→ Cloud/Courses/{学期-课名}/Slides/
│   └── 项目截图？→ Cloud/Projects/{项目}/Photos/
├── Markdown 笔记 (.md)
│   ├── 课程笔记？→ Cloud/Vault/Knowledge/{学科}/...
│   ├── 通用知识？→ Cloud/Vault/Knowledge/...
│   ├── 项目进展？→ Cloud/Projects/{项目}/Docs/CHANGELOG.md
│   └── 日记？      → Cloud/Vault/Journal/{星期, 月 日, 年}.md
├── 安装包 (.exe/.msi)
│   ├── 临时？→ Inbox/ 根（已扁平化，装完后清空）
│   └── 长期收藏？→ Cloud/Library/（按 CAD/Media/Game/Dev 分组）
├── 凭证 (身份证/合同)
│   └── Cloud/Archive/Credentials/{ID|Party}/...
├── 配置/缓存（软件运行时）
│   └── Data/{Config|Cache|Collaboration}/...
├── 工具脚本
│   └── Tools/Scripts/{你的脚本}/
├── 其他 / 不确定
│   └── ❓ 问用户
```

### 3.2 "我要新建一个项目？"

**调用 `newproject` skill**。

### 3.3 "我要 npm install 吗？"

```
当前任务在哪个目录？
├── Cloud/Projects/{项目}/Code/{包名}/     → ✅ 可以装，先 ls ../ 看是否有现成工程可复用
├── Cloud/Projects/Sandbox/{实验}/Code/    → ✅ 可以装，提示"实验性，30 天后将清理"
├── 其他位置                                → ❌ 禁止：先创建正确目录
└── 检测到上层已存在 package.json？
    ├── 同名工程 → 复用，禁止新建
    ├── 不同名工程但有 pnpm-workspace.yaml → 允许（monorepo）
    └── 不同名工程无 monorepo 配置 → 禁止嵌套
```

### 3.4 "我要找一个东西在哪？"

```
1. 先查 computer-map.json
2. 找不到 → 用 terminal ls 实时查
3. 仍找不到 → ❓ 问用户
```

---

## 4. 项目根目录结构（按项目类型）

### 4.1 工程项目（Projects/{NN-Name}/）

```
Projects/{NN-Name}/
├── Code/                    ← 强制：所有源代码
│   └── {包名}/              ← 唯一 npm 工程根（kebab-case）
├── Design/                  ← 强制：所有设计稿
├── Docs/                    ← 强制：README.md, PROPOSAL.md 等
├── Photos/                  ← 可选：项目相关照片
├── Data/                    ← 可选：实验数据、原始素材
└── Drafts/                  ← 可选：中间产物
```

### 4.2 科研课题（Research/{NN-主题}/）

```
Research/{NN-主题}/
├── Lit/
│   ├── Papers/{English,Chinese}/
│   ├── Patents/
│   ├── 文献汇总表.xlsx
│   └── publication.bib
├── Notes/
├── Code/
├── Data/
├── Docs/
└── Drafts/
```

详细见 `papers` skill。

### 4.3 课程作业（Courses/{学期-课程名}/）

```
Courses/{学期-课程名}/
├── Syllabus/                ← 教学大纲
├── Slides/                  ← 课件
├── Textbook/                ← 教材
├── Homework/{编号-作业名}/  ← 每份大作业独立子目录
├── References/              ← 拓展资料
├── Notes/                   ← 个人笔记
└── Exams/                   ← 历年卷（可选）
```

### 4.4 实验项目（Projects/Sandbox/{类型}/{名称}/）

```
Projects/Sandbox/{类型}/{名称}/
├── Code/
├── Data/
├── Notes.md
└── README.md
```

**Sandbox 类型**：Code / Design / AI / Music / Hardware

### 4.5 Cloud/Archive/Organizations/ — 组织文档（2026-06-15 新增）

```
Cloud/Archive/Organizations/
├── Horizon-Racing-Team/        ← 启真车队归档
│   └── 2026 赛事规则.pdf
└── Zhejiang-University/         ← 浙江大学相关（占位）
    └── 车辆工程培养方案.pdf
```

**规则**：按"组织名"建子目录，归档**该组织相关的所有重要文档**（PDF、协议、活动资料等）。

---

## 5. 自动化检查

### 5.1 项目脚手架检查

Agent 收到"创建项目 X"指令时，**必须调用 `newproject` skill**（不要在本 skill 内 mkdir）。

### 5.2 命名合规检查

Agent 写新文件前必须检查文件名是否违反 §1。违反时**禁止写入**，要求用户重命名或自动 rename。

**自动 rename 规则**：
- 下划线 → 连字符：`my_file.md` → `my-file.md`
- 含空格 → 连字符：`my file.md` → `my-file.md`
- 中英混杂 → 询问用户

### 5.3 已知问题修复命令（半自动，需用户确认后执行）

```bash
# 修复 .pdf.pdf 双后缀
cd D:/Cloud && find . -name "*.pdf.pdf" -exec bash -c '
  f="$1"
  new="${f%.pdf}"
  if [ ! -f "$new" ]; then mv "$f" "$new"; else rm "$f"; fi
' _ {} \;

# 清理 Office 临时文件
cd D:/Cloud && find . -name "~*.tmp" -delete
cd D:/Cloud && find . -name "*.crdownload" -delete

# 清理空目录（保留 7 天内创建或修改的）
cd D:/Cloud && find . -type d -empty -mtime +7 -exec rmdir {} \;
```

### 5.4 反复装依赖检测

每次 `npm install` 前：

```bash
# 检查上级目录是否已有同名 package.json
target_dir=$1
parent_dir=$(dirname "$target_dir")
if [ -f "$parent_dir/package.json" ]; then
  echo "⚠️  父目录已有 package.json，确认是否需要新建工程？"
fi
```

---

## 6. 与其他 Skill 的协同

| 场景 | 调用 |
|---|---|
| 新建项目脚手架 | `newproject` skill |
| 科研文件操作 | `papers` skill |
| 笔记整理 | `notes` skill |
| 消息扫描 | `inbox` skill |
| 试卷收集 | `exam` skill |
| 修改用户信息 | `profile` skill |
| ZJU 校园自动化 | `zju` skill |
| **C 盘审计 / 清理** | **加载 `references/c-drive-audit.md`** |

---

## 7. 加载与触发

**触发关键词**：
- 「放哪里」、「命名」、「建项目」、「装依赖」
- 「找位置」、「在哪」、「D盘结构」
- 「目录结构」、「文件路径」
- 用户提到具体路径 `D:\...` 或 `C:\...`
- **「C 盘满了」/「C 盘告急」/「扫一下 C 盘」** → 加载本文 §9 + references/c-drive-audit.md

**加载行为**：
1. 输出「✓ 已加载 filesystem」
2. 读取 `D:\Cloud\Vault\Context\computer-map.json`
3. 列出本次任务相关的 §3 决策树分支
4. 等用户给出文件/项目信息
5. 按决策树执行，**不允许跳过**

---

## 8. computer-map.json 更新策略

### 自动更新（推荐：每天 1 次）

- 频率：cron 每日 23:00
- 命令：`python D:\Cloud\Vault\Skills\filesystem\scripts\generate-map.py`

### 手动更新

```bash
python D:\Cloud\Vault\Skills\filesystem\scripts\generate-map.py
```

### 何时手动更新

- 安装/卸载大量软件后
- 创建/删除大型目录后
- 修改了关键目录的用途

### C 盘不会自动扫描

`generate-map.py` 只扫 D 盘。C 盘需手动审计（见 §9）。

---

## 9. C 盘审计（2026-06-15 新增）

**加载 references/c-drive-audit.md 获取完整手册**。以下是触发条件：

### 触发关键词
- 「C 盘满了 / 告急」
- 「扫一下 C 盘」
- 「yyb 是什么」「uninstall 卸了 QQ」「怀疑中毒」
- 「Desktop 太大」「Documents 太大」

### 强制工作流

```
1. SCAN（只读，不删）
   - ls -la C:/                   ← 顶层（排除 Windows/Program Files）
   - ls -la /c/Users/xgbc/        ← 用户主目录
   - ls -la /c/Users/xgbc/Desktop/ /c/Users/xgbc/Documents/ /c/Users/xgbc/Downloads/
   - du -sh /c/Users/xgbc/Desktop/  ← 第一嫌疑区

2. ASK（不要凭感觉）
   - "yyb 是什么" → 列文件再判断，**不要立刻说"病毒"**
   - "Desktop 太大" → 找 `SW_Cleanup*` `Uninstall*` `Backup*` 等卸载残留

3. PROPOSE（给 3 个候选）
   - 不要直接动，先列方案让用户选

4. PREVIEW（dry-run）
   - 任何 rm/mv/rmdir 之前必 dry-run

5. WAIT（用户说 OK 才动）
```

### 高频陷阱（详见 references/c-drive-audit.md）

| 现象 | 真实可能 | 不要立刻判为 |
|---|---|---|
| 目录名 2-4 个随机字母（yyb 等）| 内部组件 / 灰软 | 病毒 |
| 有 uninstall.exe | 合法软件 | 木马 |
| `beacon_report.log` 之类 | 内部日志 | C2 通信 |
| 0 字节日志 | 卸载残留 | 证据 |
| Desktop 隐藏的 `SW_Cleanup*` 目录 | 软件卸载备份 | 不存在 |

### 危险操作红线（绝不执行）

- ❌ 删除 `C:\Windows\` `C:\Program Files\` `C:\ProgramData\`
- ❌ 删除 `C:\Users\xgbc\AppData\` 全部
- ❌ 删除 `C:\Users\xgbc\Public\`
- ❌ 在用户主目录 `rm -rf .*`（会删 .ssh/）

---

## 10. 文件清单

```
filesystem/
├── SKILL.md                            ← 本文件
├── scripts/
│   └── generate-map.py                 ← 重新生成 computer-map.json
└── references/
    ├── naming-workflow.md              ← skill 命名流程 + 用户否决过的名字库
    ├── sync-strategy.md                ← D:\Cloud\ vs ~/.hermes/skills/ 同步
    ├── workflow.md                       ← 5 步工作流（合并 cleaning-checklist + scan-then-ask-workflow）
    ├── cleanup-recipes.md              ← 14 个可复用 recipe
    ├── scan-rules.md                   ← Python iterdir 缓存 + bash 子 shell 陷阱
    ├── c-drive-audit.md                ← C 盘特化（"假病毒"识别 + Desktop 隐藏空间）
    └── misc-conventions.md             ← 命名/位置/Sandbox 杂项
```

---

## 11. changelog

### 2026-06-15 v2.1.0

- **新增 §9 C 盘审计章节** + references/c-drive-audit.md
- 强化陷阱 0.5（C 盘 vs D 盘职责）、0.6（D:/Software/ vs Cloud/Library/）、0.7（scan→ask→preview→wait）、0.8（Desktop 隐藏空间）、0.11（"假病毒"冷静分析）
- 更新 §2.2 重要路径速查（补 Cloud/Library/、Inbox/、WSL）
- 更新 §6 与其他 skill 协同（新增 C 盘审计指向）
- 更新 §7 触发关键词（补 C 盘相关）
- 新增 §4.5 Cloud/Archive/Organizations/ 嵌套模板

### 2026-06-15 v2.0.0（之前）

- 由 cloud-file-orchestrator + host-context 合并而来
- 覆盖 D 盘全树
- 同日新增 §0 关键陷阱和 references/naming-workflow.md

*（本 skill 由 AI 基于合并需求 + 用户命名偏好 + 多次自我修正生成）*