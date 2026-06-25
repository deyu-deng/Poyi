# 👑 Plobi 全栈架构与最终落地白皮书 (V6.01 完整版)

## 一、 项目定位与核心愿景

**项目名称**：Plobi

**项目定位**：一个高度自定义、纯本地环境执行、拥有现代化 "Liquid Glass" 审美的前沿个人多智能体自动化总控平台。

**核心设计哲学**：

1. **拒绝黑盒**：所有 AI 生成的脚本、文件变动必须留痕，用户可随时中断、修改、接管。
    
2. **极简 Token 消耗**：坚决摒弃多 Agent API 套娃对话，通过本地 `/Workspace` 目录下的 Markdown 文件进行异步状态传递。
    
3. **顶配视觉与桌面拟合 (Liquid Glass & Desktop Scaling)**：采用深色侧边栏、无边框沉浸式设计，通过 `:root` 全局变量压缩 UI 比例，完美适配 1000x700 桌面端窗口，消灭冗余滚动条。
    
4. **主从交互架构 (Search-to-Chat)**：主页极致留白，对标 Google Gemini。助理（Assistant）作为全局“大脑（Host）”坐镇中央，极客、出版官等专员化身为即插即用的“底层挂件（Dock）”。
    

---

## 二、 全栈技术拓扑 (Tech Stack)

### 1. 交互与视觉层 (Gemini-Style UI)

- **Web 内核**：`Gradio 6.0` (兼容最新特性，支持 SPA 无刷新路由切换)。
    
- **视觉渲染**：深度注入自定义 CSS 与原生 HTML，实现顶部紧凑型 Navbar (不换行)、动态模糊光晕底图、以及无边框悬浮胶囊输入框。
    
- **桌面端宿主**：`PyQt6` (提供 `FramelessWindowHint` 无边框拖拽、系统托盘与 `Alt+/` 全局唤醒)。
    
- **多模态输入**：原生支持 `gr.MultimodalTextbox`，允许直接向系统拖拽文件和图文混排输入。
    

### 2. 逻辑与中枢层 (Brain & Router)

- **大模型基座**：支持动态切换的 API 中枢（默认驱动：DeepSeek API），以及支持离线断网运行的 Local Ollama。
    
- **智能自动路由**：主页输入后瞬间触发隐藏与跳转（Auto-Routing），无缝切入助理工作区并生成流式回复。
    
- **记忆持久化引擎**：基于本地 JSON 文件的 Session Manager，实现对话历史的自动存盘与无缝读取。
    

### 3. 执行与物理层 (Execution & Sandbox)

- **底层驱动引擎**：`Open Interpreter` (允许极客 Agent 直接在本地运行 Python/Shell，修改文件系统)。
    
- **标准化数据接口**：`MCP (Model Context Protocol)`。
    

---

## 三、 主从智能体职能与权限矩阵 (Master-Sub Architecture)

系统采用 **Master-Sub (主从架构)**，助理作为 Master 统领全局对话，Sub-Agents 作为专家提供卡片式底层入口。

|**Agent 角色**|**层级与 UI 呈现**|**核心职能与交互流转**|**权限与工具栈**|
|---|---|---|---|
|Assistant<br><br>  <br><br>(项目经理)|**Master (主控)**<br><br>  <br><br>拥有专属全局聊天面板与右侧“历史会话”导航栏。|**唯一入口点**。分析多模态需求，拆解步骤，自动生成标准 PRD 写入 `task.md`。|读写 `/Workspace`。|
|Geek<br><br>  <br><br>(自动化专家)|**Sub (专家)**<br><br>  <br><br>底部紧凑型卡片 Dock 入口。|**核心执行者**。读取 `task.md`，编写代码排障、执行系统级自动化任务。|独占 **Open Interpreter** 最高权限。|
|Architect<br><br>  <br><br>(系统架构师)|**Sub (专家)**<br><br>  <br><br>底部紧凑型卡片 Dock 入口。|**技术选型**。负责复杂软件工程的骨架设计、系统交互界面规划。|读写本地代码树，输出脚手架。|
|Publisher<br><br>  <br><br>(内容与音频官)|**Sub (专家)**<br><br>  <br><br>底部紧凑型卡片 Dock 入口。|**双核驱动 (文理双修)**：<br><br>  <br><br>1. **学术输出**：接管排版与演示。将 Markdown 草稿转化为标准课程论文 (Word/PDF) 及高颜值汇报 PPT。<br><br>  <br><br>2. **媒体处理**：核心吉他指弹音频流处理与乐理分析。|Pandoc, Marp, FFmpeg, Librosa。|
|Scout<br><br>  <br><br>(情报侦察兵)|**Sub (专家)**<br><br>  <br><br>底部紧凑型卡片 Dock 入口。|**外网抓取**。进行最新工程技术栈、API 接口文档的爬取与归纳。|MCP Browser API, DuckDuckGo CLI。|

---

## 四、 核心工作流：Search-to-Chat 极速接力

1. **悬浮唤醒**：用户通过 `Alt+/` 呼出 Plobi 桌面端，面对极简的“药丸型”输入框 (Where should we start?)。
    
2. **自动路由 (Auto-Route)**：输入需求（如“帮我写个脚本整理桌面”）按回车，主页瞬间隐藏，直接坠入 Assistant 专属工作区，同步触发 LLM 流式解答。
    
3. **持久化记忆**：Assistant 分析完毕，自动在隐藏的 `/Workspace` 生成 `task.md`，同时 Session Manager 自动将本次对话保存至本地 JSON，右侧侧边栏实时更新。
    
4. **底层接管**：用户点击底部的 **Geek** 卡片，瞬间切换至专家面板，Geek 直接读取 `task.md` 开始 Terminal 级别的硬核执行。
    

---

## 五、 实施蓝图与冲锋路线 (Roadmap Check-in)

### ✅ Phase 1: 物理大门与视觉基建 (已完成)

- 打通 `open-interpreter` 本地执行与 `desktop_os.py` 桌面端悬浮防卡死。
    
- 落地 "Liquid Glass" 视觉系统，彻底消灭 Gradio 灰色边框与丑陋图标。
    

### ✅ Phase 2: “大脑与手脚”的协作闭环与桌面级优化 (当前阶段，攻坚中)

- `openai` SDK 兼容接入 DeepSeek，跑通 "Assistant -> `task.md` -> Geek" 解耦工作流。
    
- 落地 Gemini 级主从架构，完成全局比例压缩、主页药丸搜索框与 Auto-Routing 路由跳转。
    
- **[突破]** 完成 Session Manager 记忆引擎，打通侧边栏历史会话的存储与读取机制。
    

### 🏁 Phase 3: 专业能力扩充 - 学术与音频双轨并行 (Next Step)

- **轨道一：学术输出流水线 (Academic Workflow)**
    
    - 集成 `Marp` 引擎，实现大纲文本到高颜值 PPT 的“一键渲染”。
        
    - 集成 `Pandoc` 引擎，实现自动化论文排版与跨格式导出。
        
- **轨道二：指弹编配工作流 (Audio Workflow)**
    
    - 激活 Publisher 的音频与乐理分析引擎。
        
    - 构建自动化分析脚本 (Librosa/FFmpeg)，实现音频 BPM 自动侦测与基础调性 (Key) 提取，辅助 Guitar Pro 8 扒谱。
        

### 🏁 Phase 4: 学术数据与全域接管 (规划中)

- 引入 Zotero 与学术文献库（CNKI, Elsevier, Web of Science）的自动化交互链路，实现论文检索、关键数据提取到 Excel 表格的闭环处理。
    
- 提供系统级 GUI 日志可视化，支持底层代码崩溃时的“一键接管与修改”。
    
