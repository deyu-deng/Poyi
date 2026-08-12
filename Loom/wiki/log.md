---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_52778832788e11f1b3d35254007bceed
    ReservedCode1: Mj0HDq5WfV1a4ufV0lV41USacWpd2FYorAe9nBn2aCUW2kzLB0vhsK2Cmhw/1AnHuZ+6JZoaGqNmDZ6C1d0TcDEI68FbUHJ1ecL3emGSkOtOyRiT8WRLNbZEddqPcloHIz4y69+AmEAHBK07zRllh6emO10rUsauKedsTH3F5MIIRNEQV0HOCKmisfo=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_52778832788e11f1b3d35254007bceed
    ReservedCode2: Mj0HDq5WfV1a4ufV0lV41USacWpd2FYorAe9nBn2aCUW2kzLB0vhsK2Cmhw/1AnHuZ+6JZoaGqNmDZ6C1d0TcDEI68FbUHJ1ecL3emGSkOtOyRiT8WRLNbZEddqPcloHIz4y69+AmEAHBK07zRllh6emO10rUsauKedsTH3F5MIIRNEQV0HOCKmisfo=
---

---
title: log
created: 2026-07-06 00:25:55
---

# Wiki 变更日志

# Wiki 变更日志

## 2026-08-12 — 算法知识入库：哈希表键值对 + 滑动窗口

- 创建 Loom/wiki/concepts/Hash-Table-Key-Value.md：键值对核心概念（键=问题、值=答案，键唯一、值可变），Python dict 与 C++ unordered_map 语法对照表
- 创建 Loom/wiki/concepts/Sliding-Window.md：双指针滑动窗口模板（O(n) 时间/O(窗口) 空间），含 LeetCode 2958 解法与 C++ 语法细节
- 两篇互挂双链，并关联 [[Quantitative-Trading]] / [[Loom-消化管线]]
- 更新 wiki/index.md（Concepts 区新增 2 条）与 wiki/hot.md（最近动态）
- 背景：德彧刷 LeetCode 2958 时反馈看不懂语法，本次对话系统补讲了键值对与字典访问规则

## 2026-08-12 — 新项目立项：Wealth-Lab（个人财商实验室）

- 创建 Vault/projects/Wealth-Lab/：plan.md（五大模块 + 两年里程碑 + 回测引擎五阶段路线）+ progress.md + research.md（数据源/定投平台调研）
- 更新 Vault/projects/INDEX.md：登记 Wealth-Lab 条目
- 定位：两年期个人项目，不是"炒股项目"，而是把自己培养成懂钱的人——财务底盘/储蓄复利/投资实验舱/量化回测引擎/商业思维迁移
- 核心约束：AI 仅顾问，策略逻辑与财务决策必须自己理解；回测引擎手写（AkShare 数据源）
- 触发背景：德彧确认"开始动工"，从量化入门探讨升级为完整财商项目

## 2026-08-12 — 新项目立项：Tomo（桌面级陪伴机器人）

- 创建 Vault/projects/Tomo/：plan.md（四年版本路线 v1能动→v2能对话→v3有表情→v4有性格）+ progress.md
- 更新 Vault/projects/INDEX.md：登记 Tomo 条目
- 触发背景：德彧对标首形科技（AheadForm）Origin 系列，选定桌面级陪伴机器人为四年全栈能力培养项目，兼品牌构建目标
- 技术栈：SolidWorks/3D打印 · STM32/Arduino · Linux/C++/ROS2 · Python/PyTorch · Blender/Zbrush

## 2026-08-12 — 量化交易知识域开坑

- 创建 [[Quantitative-Trading]]（concepts/）：量化原理、策略骨架、回测指标、模拟平台、学习路径
- 创建 [[宁德时代全面分析-20260720]]（reports/）：宁德时代全面投研分析 + 新能源四龙头对比 + 相关性矩阵 + 涨停竞价筛选
- 双链：Quantitative-Trading ↔ 宁德时代全面分析-20260720
- 触发背景：德彧（学生，几千元资金）计划学习炒股与量化，AI 时代策略代码可由 AI 生成，核心在于策略设计与风险控制

## 2026-08-12 — 新项目立项：Stithy（编程语言系统）

- 创建 Vault/projects/Stithy/：plan.md（六阶段路线图）+ progress.md + research.md
- 定位：从零完全手写编译器 + VM + GC，AI 仅顾问不代写，长期项目
- 技术方向：先字节码后 JIT；HM 类型推断起步；目标自举

## 2026-08-12 — 命名定案：Forge → Stithy

- 语言名与项目名统一为 Stithy（古英语"铁砧/铁匠铺"，/ˈstɪði/，与 Forge 同源）
- 全库检索验证无编程语言占用；弃用 Whetstone / Tuyere
- 项目目录 Forge → Stithy，plan.md / progress.md / research.md / INDEX.md / AGENTS.md 同步更新
- 宏伟目标定案：性能对标 C/Rust、自举、零依赖手写（不用 LLVM 后端）

## 2026-07-06 00:25:55 — AI Ingest 首次运行

- 原料：`2026-07-05/knowledge.json`（aggregate_win.py v4.0 产出，7域54会话21130条消息）
- 类型：全量首次填充
- 创建页面：Agent-数字分身.md, 私域内容运营.md, Mind-系统审计.md, Courses-模块化管理.md, Loom-消化管线.md, 定时任务生态.md, HarmonyOS-开发.md
- 清理：删除 Phase 1 中 v5 正则脚本遗留的 261 个低质量 .md 文件
- 规范：claude-obsidian Karpathy LLM Wiki 架构
*（内容由AI生成，仅供参考）*
