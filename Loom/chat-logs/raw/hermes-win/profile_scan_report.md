---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_509f247c747611f1b2f55254006c9bbf
    ReservedCode1: jroC6WCsdP7dUK05CuGD5WAD/qrooWdWXnuvNaskGNAYQvCLOXivdBGXgxMF4CZYVZ1TvAJWkJ6kMBbiQmlNE+bo6+Aglt8R+3ADo2HDQJLH8nYu0IZ2G+Z8CIn2LE0/e5M1/IQWxMJBaQFYdyifrmroTIpMZdWW3c/1RON6cmwCX5/9hFXw1/nQdm8=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_509f247c747611f1b2f55254006c9bbf
    ReservedCode2: jroC6WCsdP7dUK05CuGD5WAD/qrooWdWXnuvNaskGNAYQvCLOXivdBGXgxMF4CZYVZ1TvAJWkJ6kMBbiQmlNE+bo6+Aglt8R+3ADo2HDQJLH8nYu0IZ2G+Z8CIn2LE0/e5M1/IQWxMJBaQFYdyifrmroTIpMZdWW3c/1RON6cmwCX5/9hFXw1/nQdm8=
---

# Hermes Win 端用户画像扫描报告

> 数据源：`D:\Mind\Loom\chat-logs\raw\hermes-win\sessions\` 下 4 个主 session（共约 31,000 条消息）
> 扫描时间：2026-06-30
> 置信度标注：**明确表达** = 用户直接说出的偏好/信息；**从对话推断** = 基于多次行为模式推断

---

## 1. 用户偏好与习惯

### 1.1 工具分工理念
- **明确定义三工具分工**：Marvis（办公主力）+ Antigravity（编程主力）+ Hermes（调研/编排/记忆/创意/定时/跨域胶水层）。（来源：session_1，**明确表达**）
- 只用过 Hermes 客户端（GUI），不熟悉 CLI，对命令行操作有距离感。（来源：session_1，**明确表达**）

### 1.2 文件操作偏好
- **拒绝符号链接方案**："视觉负担太重"，坚持真实迁移到 D 盘而非 link。（来源：session_1，**明确表达**）
- **"preview-before-commit"原则**：任何文件操作必须先列清单、用户点头才执行。（来源：session_2，**明确表达**）
- 文件组织极端结构化：D 盘顶层仅 9 个目录，自写「文件结构守则.md」。（来源：session_2，**明确表达**）

### 1.3 AI 行为要求
- 要求 AI 必须诚实判断可实现性，不能给虚假承诺。（来源：session_2，**从对话推断**）
- 偏好"最小可行版本"先行、用实际数据跑一次看效果，再迭代修改。（来源：session_3，**从对话推断**）
- 当 AI 一次问太多问题时，用户会跳过——偏好逐步引导、小步确认。（来源：session_3，**从对话推断**）

### 1.4 工作风格
- **直接行动型**：选择清理方案时几乎总是选"A"（最保守/安全方案），对数据安全极度敏感。（来源：session_2 清理流程，**从对话推断**）
- **完美主义倾向**：多次被 AI 指出"战线过长 + 完美主义"，Sandbox 7 个子目录 5 个为空，Journal 停更 48 天。（来源：session_2，**从对话推断 / AI 诊断**）
- 将自己视为"按产品迭代方式运营人生"的创业项目。（来源：session_2，**明确表达**）
- 命名极端规范主义：强制 kebab-case、禁下划线、禁中英混杂。（来源：session_2，**明确表达**）

### 1.5 软件安装偏好
- 软件拒绝放在 C 盘。"Hermes 放到 C 盘我都不想用它了"——因 Hermes 不能自定义安装路径而极度不满。（来源：session_1，**明确表达**）
- 即便如此，Hermes 实际安装在 `C:\Users\xgbc\AppData\Local\hermes`——违反自身规则但未解决。（来源：session_3，**明确表达**）
- 用户引用自己的 `/filesystem skill` 要求遵守已装软件 → D:\Software\ 的硬规则。（来源：session_1 / session_2，**明确表达**）

---

## 2. 项目与知识领域

### 2.1 产品/创业
- 自创品牌 **Plobi**（Plobi + Lab），五条产品线：
  - **Aura**：鸿蒙应用
  - **Core**：核心组件
  - **OS**：操作系统层
  - **Animation**：3D 动效
  - **kit**：工具包
- 官网 `plobikit.com` 已上线，挂载 Google AdSense。（来源：session_2，**明确表达**）

### 2.2 项目体系（D:\Cloud\Projects\）
| 编号 | 项目名 | 用途 | 状态 |
|------|--------|------|------|
| 01 | Prism | AI 协作工作流规范 | active |
| 02 | Aura | 鸿蒙应用 | stale-9d |
| 03 | Electric_Trolley | 启真车队车架设计 | active |
| 04 | Vaelis | （已搁置） | stale-24d |
| 05 | Plobi_Animation | 3D 动效 | active |
| 06 | Website | plobikit.com | active |

（来源：session_2，**明确表达**）

### 2.3 自维护 Skills 体系
用户维护约 8 个自写 skill，位于 `D:\Cloud\Vault\Skills\`，通过 Hermes `external_dirs` 加载：

| Skill | 用途 |
|-------|------|
| filesystem | 文件结构规范 + 可执行工作流（含 scripts/generate-map.py） |
| newproject | 新项目脚手架 |
| profile / user-profile | 统一用户画像 |
| inbox (daily-info) | 微信/钉钉/RSS 每日信息中枢（radar/scout/digest 三模块） |
| papers | 论文管理 |
| notes | 笔记整理 |
| exam | 试卷收集 + OCR + PDF |
| zju | 浙大校园自动化 |

Skills 经历多次重构：13→9→8，最终建 INDEX.md 总索引。（来源：session_2，**明确表达**）

### 2.4 技术栈与工具链
- **桌面 AI 三件套**：Marvis + Antigravity + Hermes（来源：session_1，**明确表达**）
- **编程工具**：Antigravity IDE（当前在用）+ 旧版 antigravity（已删）。（来源：session_2，**明确表达**）
- **飞书**：已配置 bot + gateway + WebSocket，实际收到过推送。（来源：session_1，**明确表达**）
- **WSL Ubuntu**：位于 `D:\Development\Virtualization\`，dotfiles 真源在 D 盘。（来源：session_2，**明确表达**）
- **Obsidian**：知识管理核心（Vault）。（来源：session_2，**从对话推断**）
- **微信 PC**：4.1.10.53，数据目录在 `D:\Data\Collaboration\WeChat\xwechat_files\`。（来源：session_3/4，**明确表达**）
- **钉钉**：V3 数据，UID 5786844176，解密工具在 `D:\Software\DingtalkExporter\`。（来源：session_4，**明确表达**）
- **Zotero**：文献管理。（来源：session_2，**明确表达**）
- **CAD 工具**：SolidWorks（曾在桌面存 34GB 安装包）、CAD 安装向导（已被识别为可疑）。（来源：session_2，**明确表达**）
- **Adobe**：Premiere/AE 等，已清理 Roaming 缓存 353 MB。（来源：session_2，**明确表达**）

### 2.5 教育与科研
- **浙江大学**：能源工程学院，2025 级本科生，工试 2527。（来源：session_2，**明确表达**）
- GPA：4.03/5.0。（来源：session_2，**明确表达**）
- **SRTP**：电动装载机方向，项目路径 `Research/01-SRTP`。（来源：session_2，**明确表达**）
- **启真车队**：底盘车架组成员，6 个车队相关群。（来源：session_2 / existing profile，**明确表达**）

---

## 3. 定时任务与自动化

### 3.1 现有定时任务
| 任务名 | 时间 | 内容 | 状态 |
|--------|------|------|------|
| daily-radar | 07:30 | AI/赛车/电池/效率 等热点，≤5→10 条 | enabled |
| daily-scout | 12:00 | 比赛报名/讲座/SRTP/实习/奖学金 | enabled |
| daily-digest | 20:00 | 明天 DDL/课程/党务/志愿/缴费 | enabled |

三个任务均通过 `cron/jobs.json` 配置，推送到飞书 home channel。调度器时断时续，存在漏跑（6/16→6/17 间隔 32h）。（来源：session_3/4，**明确表达**）

### 3.2 自动化演进路径
- daily-info skill 曾丢失（磁盘不存在），三个 cron 长期靠 LLM 即兴输出而非真实信源。（来源：session_3，**明确表达**）
- 用户要求"渠道不够多 + 不稳定"问题被解决：从零重建 daily-info skill，明确信源（浙大 RSS + B站 + HN + 中文科技 RSS）。（来源：session_3，**明确表达**）
- 尝试通过 WeChat-Hook（`version.dll` 注入）读取微信群消息 → 4.1.10.53 不兼容。（来源：session_3，**明确表达**）
- 尝试通过 `r266-tech/wechat-cli` 解密微信消息 → 密钥提取失败。用户表示愿意等 4.1.10.53 兼容 release。（来源：session_3，**明确表达**）
- **钉钉解密已跑通**：V3 数据 → AES-ECB 解密 → 明文 SQLite，DingtalkExporter 完整可用。（来源：session_4，**明确表达**）
- 用户正推动 cron 从 LLM 驱动转向 `no_agent: true` + 直接脚本执行，以提升可靠性。已写出 `radar_pull.py` 脚本实现 RSS 拉取 + 分类。（来源：session_4，**明确表达**）
- 网络限制：`*.zju.edu.cn` 需校内 VPN，cron 环境下浙大信源不可达。（来源：session_3，**明确表达**）

### 3.3 调度偏好
- LLM API rate limit（minimax-cn / MiniMax-M3，TPM 1039 限制）导致 cron 与 GUI 对话争 token。（来源：session_4，**明确表达**）
- 用户倾向"直接脚本 → 飞书推送"而非 LLM 中间层，提升可靠性。（来源：session_4，**明确表达**）

---

## 4. 文件系统习惯

### 4.1 D 盘顶层结构
```
D:\
├── Archive/       # 历史大档案
├── Cloud/         # 知识/项目/媒体/课程主仓库
├── Data/          # 可清理缓存 + 应用数据
├── Development/   # 开发环境（WSL/Home/dotfiles）
├── Games/         # 游戏
├── Inbox/         # 待处理输入
├── Media/         # 音乐/图片/视频/输出
├── Projects/      # 核心项目
├── Software/      # 已装软件
```

用户坚持 D 盘不超过 9 个顶层目录，5/20-5/29 做过大规模重构。（来源：session_2，**明确表达**）

### 4.2 命名习惯
- **kebab-case**：skill 名、文件名用连字符（如 `cloud-file-orchestrator`）。（来源：session_2，**明确表达**）
- **禁下划线**：虽有历史遗留（`05-Plobi_Animation`），已列入 naming-debt.md 待处理。（来源：session_2，**明确表达**）
- **禁中英混杂**：目录名纯英文或纯中文，不混合。（来源：session_2，**明确表达**）
- `Cloud/Software/` 重命名为 `Cloud/Library/`（用户选了 Library 而非 Vault）。（来源：session_2，**明确表达**）

### 4.3 目录用途自定义规则
用户对目录有严格分类：
- `D:\Cloud\` = 主仓库（知识/项目/媒体）
- `D:\Data\` = 可清理缓存 + 应用数据（微信/钉钉数据在此）
- `D:\Software\` = 已装软件
- `D:\Development\` = 开发环境 + dotfiles
- `D:\Inbox\` = 待处理（含 Netdisks/baidu/ 42 GB 百度网盘下载未归档）

数据清理中用户明确说 `D:\Data` 就是"可清理缓存"目录。（来源：session_2，**明确表达**）

### 4.4 备份习惯
- 备份完成到 `D:\Software\Hermes\backup\`（31 MB）。（来源：session_1，**明确表达**）
- 微信 Hook 操作前要求先备份到 `D:\Data\Backup\`。（来源：session_3，**从对话推断**）
- 有 SSH 私钥（`.ssh/id_ed25519`）在 `D:\Development\Home\`，安全风险已被 AI 提醒。（来源：session_2，**明确表达**）

---

## 5. 关键决策与观点

### 5.1 架构决策
- **文件系统 3 层架构**：用户提出"每个文件夹一个 skill"→ AI 反对 → 协商达成 3 层方案（规范层 skill + 索引层 JSON + 实时查询层）。（来源：session_2，**明确表达**）
- **"导航图不是地图"**：理解 skill 是静态知识注入而非实时扫描工具。（来源：session_2，**明确表达**）
- **拒绝 WeChat Hook 继续折腾**：hook 加载成功但跟 4.1.10.53 不兼容，选择等 release 而非降级微信。（来源：session_3，**明确表达**）

### 5.2 技术选型
- 用 `r266-tech/wechat-cli` 替代 `aixed/WeChat-Hook` 作为微信解密方案。（来源：session_3，**明确表达**）
- 选择 `DingtalkExporter`（已有完整源码）作为钉钉解密方案。（来源：session_4，**明确表达**）
- C 盘清理：清掉 45+ GB（含桌面 34GB SolidWorks 安装包、Temp/NVIDIA/Chrome 5.7GB 等）。（来源：session_2，**明确表达**）

### 5.3 对工具的评价
- **对 Hermes**："放到 C 盘我都不想用它了"——严重不满安装路径限制。（来源：session_1，**明确表达**）
- **对 AI 能力边界**：能接受"真的没有 4.1.10.53 解密工具"的现实，愿意等待而非强求。（来源：session_3，**明确表达**）
- **对 cron 可靠性**：发现 daily-info skill 丢失后 cron 全靠 LLM 即兴输出——用户视其为需要修复的系统性 bug 而非临时问题。（来源：session_3，**从对话推断**）

### 5.4 安全态度
- 每次文件操作前要求 preview 清单——即使 AI 已给详细方案。（来源：session_2，**从对话推断**）
- 对可疑文件（buyer/CAD安装向导）要求深入调查而非直接删除。（来源：session_2，**明确表达**）
- 磁盘清理时多次选"A"（最保守方案），宁可少清不愿冒数据风险。（来源：session_2，**从对话推断**）

---

## 6. 其他有价值信息

### 6.1 对话模式
- 用户常跳过 AI 的多问题询问，偏好 AI 先动手做"最小可行版本"再反馈。（来源：session_3，**从对话推断**）
- 与 AI 互动高度协作：用户提方向性想法，AI 写方案，用户逐条拍板。（来源：session_2/3/4，**从对话推断**）

### 6.2 身份与背景
- 湖南郴州宜章人。（来源：session_2，**明确表达**）
- 微信 wxid：`wxid_bipxx6h3hlvp22`（来源：session_3，**明确表达**）
- 钉钉 UID：`5786844176`（来源：session_4，**明确表达**）

### 6.3 网络与基础设施
- 机器不在浙大校园网内，`*.zju.edu.cn` 需要 VPN 才能访问。（来源：session_3，**明确表达**）
- 飞书 gateway 已配置并可接收消息推送。（来源：session_1，**明确表达**）
- Cloudflare WARP 在启动项中（VPN 方案）。（来源：session_2，**明确表达**）

### 6.4 精神特质
- **"产品思维运营人生"**：将自身视为创业项目，有核心圈/协同圈/暂缓圈三层优先级。（来源：session_2，**明确表达**）
- **系统强迫症**：对命名、目录结构、文件组织有极强的秩序要求，会因下划线文件名而专门建 naming-debt.md 追踪。（来源：session_2，**明确表达**）
- **务实折中**：虽然追求完美，但能在"真的做不到"时接受现实（微信解密、VPN 限制等）并寻找替代方案。（来源：session_3/4，**从对话推断**）
*（内容由AI生成，仅供参考）*
