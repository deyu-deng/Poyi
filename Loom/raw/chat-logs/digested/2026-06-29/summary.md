# 对话摘要 2026-06-29

## 概览
- 总会话数: 2
- 总消息数: 140
- 来源代理: marvis

## 各代理会话数
- **marvis**: 2 会话, 140 消息

## 会话明细
- [marvis] Mind (70 msgs, 用户 9) — `conv_19eddddb9c4_34319520d16d`
  - 线索: 为什么有的文件夹就有图标
- [marvis] Mind (70 msgs, 用户 9) — `conv_19eddddb9c4_34319520d16d`
  - 线索: 为什么有的文件夹就有图标

## AI 语义摘要

### 今日对话主题概括

今日 9 项关键决策，主线：LLM Wiki 知识库改造；Research 文献整理；Research 与 Vault 定位划分；Agent 数字分身方案；Workflow 工作流文档；Course 课程资料整理规范 等。

### 关键决策

| # | 决策 | 影响范围 |
|---|------|---------|
| 1 | LLM Wiki 知识库改造 | 选定 D:\Mind 作为新知识库根目录，拆分为 Loom（AI管理区）和 Vault（用户笔记区），从 Cloud 中 |
| 2 | Research 文献整理 | 文献表格采用交叉拆分：中文论文、英文论文、中文专利各一张表，共 3 张放入一个文档；选择方案 C 深度扩充字段（DOI/ |
| 3 | Research 与 Vault 定位划分 | 确认 Research（Cloud\Research）存放文档和表格等原始资料，Vault 存放 Obsidian 笔记 |
| 4 | Agent 数字分身方案 | 暑假前搭建路线一方案：硬件模拟（Raspberry Pi Pico 2 + ClawTouch MCP）做 HID 层键 |
| 5 | Workflow 工作流文档 | 在 D:\Cloud\Vault 下创建 Workflow 文件夹，用于维护不同场景的工作流文档。 |
| 6 | Course 课程资料整理规范 | 课件按章节序号+内容描述命名；考试资料归档为一份 PDF（原题+答案解析），小测也算考试，归档后删除原始附件和 Exer |
| 7 | Course 文件夹命名规则 | 文件夹命名偏好英文，仅 Events 和 Courses 根目录下具体项目/课程名用中文。 |
| 8 | Aura 软著申请 | 删除源码注释以降低 AI 生成痕迹，同时使用 humanizer skill 做代码风格自然化处理。 |
| 9 | E-commerce 软件安装位置 | 应用宝等软件安装到 D:\Software 下的专门文件夹，不装 C 盘。 |

### 重要知识点

- **LLM Wiki 知识库架构**（path）：D:\Mind 知识库结构：Loom（AI管理区：raw/wiki/output/skills/AGENTS.md）+ Vault（用户笔记区：decisions/workflows）。AGENTS.md 是新 Agent 入职手册，Loom 工作流为 raw（拖入框）→ AI 按 AGENTS.md 协议编译到 wiki/。
- **LLM Wiki 参考项目**（tech）：Karpathy LLM Wiki gist（2026年4月，4400+ stars）和 claude-obsidian 项目（GitHub: AgriciDaniel/claude-obsidian，7200+ stars，MIT协议，v1.9.2）是知识库改造的核心参考。
- **Research 文献管理**（path）：文献汇总表路径：D:\Cloud\Research\01-SRTP\Literature_Review\文献汇总表.xlsx，按中文论文/英文论文/中文专利三个 sheet 交叉拆分。Zotero 存储路径：C:\Users\xgbc\Zotero\storage。
- **Agent HID 模拟技术栈**（tech）：数字分身 HID 模拟方案：Raspberry Pi Pico 2 + ClawTouch MCP 开源固件（2026年6月发布，MIT协议），操作系统识别为真键盘真鼠标。三层架构：知识层（本地RAG+行为习惯库）→ 调度层（Agent编排器）→ 执行层（Pico HID）。
- **Computer D 盘目录结构**（path）：D:\Cloud 顶层：Archive/Courses/Events/Media/Projects/Research/Software/Vault。D:\Development 顶层：AI_Engines/Home/Runtimes/SDKs/Virtualization。D 盘根目录还有 Data/Games/Inbox/Tools。
- **Course 课程目录模式**（path）：课程目录标准结构：{课程名}/Homework/Exam/Notes/Slides/。课件命名规范：章节序号 + 内容描述。考试归档：每场考试一份 PDF（原题+答案解析），按序号排列。
- **Network VPN 分流配置**（config）：Clash Verge TUN 模式下需要直连的应用：微信、钉钉、浙大相关网站。使用 Process Name 匹配方式添加 bypass 规则（如 WeChat.exe、DingTalk.exe）。
- **Agent npm 全局包管理**（config）：npm 全局安装路径设置为 D:\Software\npm-global\ 或 D:\Development\Runtimes\npm-global。OpenClaw 等开发工具归入 Development\Tools，不要放 Software。传统安装程序（.exe/.msi）放 Software，npm/pip 包管理器安装的放 Development。
- **Software 软著申请知识**（domain_knowledge）：软著申请提交源码后第一版发布前仍可修改代码，审核主要查形式要件（代码完整性、说明书一致性），不审查代码功能。AI 生成代码可以申请软著，关键在于代码中有人的创造性贡献。降低 AI 率方法：删除注释、使用 humanizer skill 做风格自然化。
- **Research Zotero 科研工作流**（project）：Zotero 与 Research 文件夹联动的科研工作流方案已讨论：Zotero 管理文献元数据和 PDF 存储，Research 文件夹存放汇总表格和分析产出。计划用 Better BibTeX 插件导出 .bib 到 Literature_Review 目录，保持两端同步。

### 用户偏好

- Computer 软件安装偏好：所有软件安装到 D:\Software 下专门文件夹，开发环境和运行时放 D:\Development。严禁装 C 盘。
- LLM Wiki 目录美学：文件目录偏好英文命名，仅具体项目/课程名用中文。顶层目录不超过 4-5 个，避免视觉臃肿。
- Course Agent 工作习惯：Agent 必须阅读 PDF 文件内容而非跳过；教材和参考资料从 Course 目录对应课程目录里找，不要全局搜索。
- Note 资料查找路径：提醒 Agent：教材和其他参考资料去 Course 目录里的对应课程目录里面找就行了，不要漫无目的地搜索。
- Dissection 文件位置偏好：不喜欢 Agent 产出文件存在 C 盘，所有产出应放在合理的工作目录下。
- LLM Wiki 理想工作流：理想状态：把各种形式的信息拖入一个框（raw/），AI 自动整理分类到对应位置。无摩擦的信息摄入体验。
- Agent 通讯偏好：喜欢数字分身打电话通知的设定。虽承认发消息效率更高，但觉得打电话「很好玩」。
- Computer 开发环境管理：开发环境统一放在 Development 文件夹，不要到处安装依赖。Agent 应遵守此规则而非随手 pip install。
- Online Teaching 称呼偏好：AI 称用户为「德彧」。

---
*由 Marvis 定时任务于 2026-06-29 自动生成（summary 于 mac 端由 aggregate_mac 重建，语义数据来自同目录 decisions/knowledge/preferences.json）*