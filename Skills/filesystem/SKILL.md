---
name: filesystem
version: 2.3.0
description: "整台电脑（至少 D 盘 + C 盘）的文件系统 skill。Agent 在 D:\\ 或 C:\\ 任何目录执行 mkdir / mv / npm install / 写新文件 / 寻找位置 之前必须加载。解决：乱命名、找不到文件夹、反复装依赖、新旧混杂、空间占用、C 盘 vs D 盘职责混淆、危险操作（杀进程）。"
metadata:
  scope: D:\\ 整盘 + C:\\ 用户目录（不含 Windows/Program Files）
  priority: critical
  depends_on: user-profile（仅项目编号生成时）
  data_file: Vault/Context/computer-map.json
  scripts: [scripts/generate-map.py]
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

- ❌ 我提过的差名字：`cloudfile`、`papers`、`notes`、`exam`、`profile`、`scaffold`、`host`、`sign`
- 用户两次否决：第一次嫌太长（`cloud-file-orchestrator`），第二次嫌"太随意"
- ✅ 用户最终拍板的名字反映**真实用途**：filesystem / newproject / papers / notes / inbox / exam / profile / zju
- **规则**：建/改 skill 名前，**必须问用户**。给候选时至少给 3 个，每个带语义解释，不要直接定
- **2026-06-15 强化**：用户明确"一个词最佳，最多两个词"，**严格 ≤ 2 词**

### 陷阱 0.3：批量字符串替换会在语义位置破坏原文

- 在合并 filesystem 时，我用 `replace_all` 把所有 `cloud-file-orchestrator` 替换成 `filesystem` —— 包括 `supersedes:` 字段、§0 标题、历史段落
- 结果：出现 `supersedes: filesystem + filesystem`、`§0 filesystem + filesystem 合并而来` 这种自指废话
- **规则**：批量改名时**先列受影响行**，确认替换语义安全后**逐个 patch**，不要盲目 replace_all

### 陷阱 0.4：合并前确认职责真正重叠

- 当时提议把 `host-context` 合并进 `cloud-file-orchestrator` 时，我先用了一个错名字 `cloudfiles` —— 用户立刻指出 "这个名字本身就是错的，因为 skill 处理的是整台电脑不是 Cloud/"
- **规则**：合并两个 skill 前，**先写出合并后的统一心智模型**（一句话：这个 skill 帮 Agent 做什么？），名字从心智模型推导，**不要先起名再合并**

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

### 陷阱 0.12：杀进程/重启服务/强制结束任务前必须问（2026-06-15 新增）

**惨痛教训**：用户在使用 Antigravity IDE 编辑文件时，Agent 为删除旧版 `Programs/antigravity/` 目录执行了 `Stop-Process -Force`，**未经确认就杀掉 6 个 Antigravity 进程**，用户 IDE 被强制关闭，可能有未保存工作丢失。

**规则**：

- ❌ **永远不要** `Stop-Process -Force` `taskkill /F` `pkill -9` 等不可逆操作
- ✅ **必须先列出**要杀的进程（PID + 名字 + 路径）
- ✅ **问用户**："X 进程在跑，可以杀吗？"
- ✅ **等用户明确说 "OK"/"杀吧"** 才执行
- 即使你"以为"用户在跑其他软件——**用户可能正在用**

**唯一例外**：用户明确说"重启 X 服务""杀 X 进程"——可以直接做。

**反模式**：

- ❌ "目录被占用，杀掉进程就能删" → 先问
- ❌ "文件被锁了，强杀" → 先问
- ❌ "为了清理必须杀" → 优先用其他方法（重命名/移动/备份后重启）

### 陷阱 0.13：评估一个本地工具"能不能用"——先 ls + cat 主文档/源码（2026-06-19 新增）

**惨痛教训**：用户说"用 X 工具解密微信"——我**只看了 `decrypt.py` 文件大小（7317 bytes）就宣布"钉钉跑不通"**，并写进 daily-info skill 的"已知限制"。**完全错**。

**规则（评估任何"我能不能用 X 工具"问题时，强制 3 步）**：

1. **`ls` 工具根目录**——看里面有什么文件（README / 使用手册 / .py 入口 / .exe / .dll / 配置文件 / data 目录）
   - ❌ 不要凭"工具名字听起来像 XXX"判断
   - ❌ 不要凭"文件大小 7317 bytes 太小了"判断
   - ❌ 不要凭"我只看到入口没看到 README 就宣布跑不通"
2. **`cat` 主文档**（README.md / 使用手册.md / docs/ 下的任何 .md）——通常 1-3 分钟读完
3. **`cat` 关键源码入口**（main.py / decrypt.py / 解密函数 / README 里提到的关键 .py）——**只看签名和注释行就够了**，不要试图完全理解

**判断"能不能用"的输出**：
- ✅ "工具在 X 路径，主要入口是 decrypt.py，208 行实现 AES-ECB + PBKDF2-SHA1，跑得通，1 秒解密 9MB"
- ❌ "X 工具应该跑不通（未验证）"——**空口断言 = 写错就永久错**

**写进 skill/skill 备注的"已知限制"必须带**：
- 验证日期（"2026-06-19 验证"）
- 验证动作（"试了哪条命令、什么输出"）
- 失败原因（"因为 Y，不是猜测"）

**反模式**：
- ❌ "文件小所以不可信" → 文件大小 ≠ 实现完整度
- ❌ "我只看到 X 文件没看到 Y，所以 Y 不存在" → 用 `ls -la` 看 hidden / 用 `find` 找
- ❌ "老板方案说的路径我找不到，就当不存在" → 用户提示里出现的工具名优先级最高，先去那个路径确认

**本次还验证到的细节**：
- 用户说"以后只有你能引用这两个工具"——意思是"你别去兼容旧路径，工具在 `D:\Software\WxKey\` 和 `D:\Software\DingtalkExporter\`"——**保持"已装软件 → `D:\Software\<PascalCase>\`"硬规则**（不是 `D:\Tools\`、不是 `D:\Cloud\`）

---

### 陷阱 0.14：用户说"我们的 skill 库 / 工具库"时不要跨系统模式匹配（2026-06-19 新增）

**惨痛教训**：用户说"把 vibe-motion/skills 仓库的源码**拉到我们的 skill 库**里"——我**自动映射到 `C:\Users\xgbc\AppData\Local\hermes\skills\`**（Hermes 运行时库，70+ skill），并且数了它的数量，提议往里塞 12 个外部仓库。**完全错**。用户的"我们的 skill 库"指 `D:\Cloud\Vault\Skills\`（私人策划的 8-skill 库，硬约束 ≤ 1 词、kebab-case、有 `INDEX.md` 和依赖图）。两个系统的目标、规模、规范完全不同。

**同时犯的同类错**（同一根因：模式匹配到"听上去像 X 的概念"，不验证环境）：

1. **路径猜错**：把 bash 的 `/tmp/vibe-motion-skills` 误读为 Windows 的 `C:\tmp\` —— MSYS 虚拟路径不存在于 Windows 原生路径表
2. **库识别错**：听到"skill 库" → 跳到 Hermes 运行时库 70+，忽略 Vault 私有库 8 个、命名规范独立、维护规则独立
3. **放置位置错**：提议建 `D:\Software\vibe-motion-arsenal\` —— 把"代码学习资产"错配到"已装软件本地"目录

**规则（听到任何"我们的 X 库 / 我们的 Y 目录"类用户表述时，强制 4 步）**：

1. **`ls` 顶层根目录**，不要凭关键词推断——先看实际存在哪些目录
2. **读用户既定的索引/规范文件**（如果存在）——`D:\Cloud\Vault\Skills\INDEX.md` 就是规则手册，比任何心智模型权威
3. **看实际条目数量和格式** ——8 个 vs 70+ 是两个完全不同的系统
4. **拿不准就问** ——4 字选项 "A 还是 B" 比 30 分钟错路便宜

**具体到本机**（写进 memory 同步给下次会话）：

| 用户口语化表述 | 真实指向 | 证据 |
|---|---|---|
| "我们的 skill 库" / "skill 库" | `D:\Cloud\Vault\Skills\`（私人策划 8 skill，有 `INDEX.md`、强约束 ≤ 1 词） | `INDEX.md` 第 1 行 + 维护规则 |
| "Hermes skill" / "agent skill" | `C:\Users\xgbc\AppData\Local\hermes\skills\`（运行时库 70+，由 `external_dirs` 自动从 Vault 同步） | `~/.hermes/config.yaml` 的 `external_dirs` |
| "软件本地" / "已装软件" | `D:\Software\<PascalCase>\`（注册表依赖，不能动） | filesystem §2.2 + 陷阱 0.6 |
| "破解版安装包" / "Library" | `D:\Cloud\Library\`（按 CAD/Media/Game/Dev 分组，可自由移动） | filesystem 陷阱 0.6 |
| "Inbox" / "临时中转" | `D:\Inbox\` 根（已扁平化） | filesystem §2.1 |

**反模式**：

- ❌ 听到"skill 库"→ 默认 Hermes（70+）→ 忽略 Vault（8 个）→ 提议违反 Vault 命名规范的方案
- ❌ 听到"代码放 software"→ 默认 `D:\Software\`（已装软件本地）→ 实际该放 `D:\Cloud\Vault\Skills\`（学习资产）
- ❌ 听到"工具在 X 路径"→ 直接信，直接写代码（陷阱 0.13 已覆盖）

**写进本 skill 备注的"已知放置规则"必须带**：
- 验证日期（"2026-06-19 验证"）
- 验证动作（"实际 ls 了什么、读了什么文件"）
- 区分依据（"数量/规范/规模/owner 哪一项不同"）

**和陷阱 0.13 的区别**：

- 0.13：**单工具**的可用性判断（"X 工具能不能跑"）
- 0.14：**跨系统**的概念消歧（"X 库/Y 库/Z 路径分别指什么"）——粒度更粗，错一次影响更大

---

---

## 1. 命名规则（强制 — 2026-06-13 生效，2026-06-15 强化）

**用户偏好（强）**：**一个词最佳**。必须多词时用 kebab-case，**严格 ≤ 2 词**。

| 规则 | 说明 | 反例 |
|---|---|---|
| **禁下划线 `_`** | 命名中绝不出现下划线作为分隔符 | `my_file`, `extract_outline.py` ❌ |
| **一个词优先（强偏好）** | 单个英文单词能表达就用单词 | `homework`, `notes`, `slides` ✅ |
| **多词用 kebab-case** | 必须多词时用连字符 `-` 连接 | `course-work`, `prism-bridge` ✅ |
| **严格 ≤ 2 词** | 超过 2 词视为违规 | `cloud-file-orchestrator` ❌（3 词）|
| **禁中英混杂** | 一个名字要么全英文要么全中文 | `my-笔记`, `笔记-file` ❌ |
| **能用英文就用英文** | 默认英文命名（便于命令行） | `homework` 优于 `作业` |
| **必须中文时用中文** | 课程专有名词、人名除外 | `习概`, `马原资料` ✅ |
| **项目编号** | `Projects/{NN-Name}/` 两位数 + 连字符 | `01-Prism`, `06-Website` ✅ |
| **课程命名** | `Courses/{YYYY学期-课程名}/` | `2025秋冬-线性代数` ✅ |
| **事件命名** | `Events/{YYYYMMDD-事件名}/` | `20260510-浙大AI全栈极速黑客松` ✅ |
| **文件命名** | 单个英文描述性单词 或 kebab-case | `proposal.md`, `index.html` ✅ |
| **日期前缀** | 需要时间标识时 `YYYY-MM-DD_` | `2026-06-10-期中笔记.md` ✅ |
| **第三方不动** | npm / 框架 / 学术惯例文件名不强制 | `package.json`, `index.html` 不动 |
| **不管理用户主动维护目录** | `D:\Cloud\Projects\Sandbox\*` `D:\Cloud\Archive\Password\*` 等是用户自己管的，**Agent 不主动清理** | "你不要管了" → 立即停止追问 |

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

**重要**：`Projects/Sandbox/` 是用户主动维护的素材池（2026-06-15 用户明确："你不要管了。我就是喜欢这样，以后我的不同类型但又不属于某个特定的项目的东西我会往里面放"），**Agent 不主动清理空目录**。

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
- ❌ **杀进程（陷阱 0.12）**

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

### 2026-06-19 v2.3.0

- **新增陷阱 0.14：跨系统概念消歧**（惨痛教训：把 Vault/Skills 当成 Hermes 运行时库；提议把学习资产放到 `D:\Software\`）
  - 配 5 行速查表（用户口语化表述 → 真实指向 → 证据）
  - 明确与 0.13 的分工：0.13 单工具判断，0.14 跨系统消歧
  - 编号顺序：0.13 → 0.14（保持数字顺序）
- **同步 references/sync-strategy.md**：新增"Agent 不要把两个库当成同一个东西"章节
  - 列了用户口语化表述到真实指向的映射表
  - 明确外部 skill 仓库入库时的分流规则（Vault 工具型 / Vault 学习型 / Hermes 临时）
- 同步策略：未来在用户说"我们的 X 库"前先 ls + 读 INDEX，不再默认模式匹配
- 同步更新 memory：固化本机"skill 库双系统消歧"规则

### 2026-06-15 v2.2.0

- **新增陷阱 0.12：杀进程前必须问**（惨痛教训：强杀 Antigravity IDE 进程）
- **强化 §1 命名规则**：明确"一个词最佳"是用户强偏好，严格 ≤ 2 词
- **新增 §4.4 Sandbox 不主动清理**：用户明确说"你不要管了"
- **更新 §9 危险操作红线**：补"杀进程"
- 重新编号 0.14 → 0.13（之前 0.13"工作理念"已删除——不应放在文件系统 skill，应在 memory）

**设计原则**：filesystem skill 只管"文件系统操作"——杀进程、C 盘审计、命名规则、目录结构。**不包含** Agent 协作哲学、用户工作理念——那些在 memory（每次新对话自动注入 Agent 上下文）。

**避免超级 skill**：新陷阱/规则加进来之前先问——这个主题归 filesystem 吗？如果涉及 Agent 协作哲学、用户偏好、跨 skill 通用模式，应该放 memory 或单独 skill，**不要塞 filesystem**。已犯一次错（2026-06-15 临时加 0.13 工作理念后立即删除）。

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