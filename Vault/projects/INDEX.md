# Projects · 索引

当前活跃项目目录。每个项目一个二级文件夹，含 plan.md（项目计划）和 progress.md（进度代办）。

> 注：`mind` 为 Mind 系统自身的开发看板（本仓库 `/Users/ciel/Mind` 即 Mind）；其权威规格在 `Loom/meta/AGENTS.md` 与 `Loom/meta/IDEAL.md`，此处仅作进度追踪。

---

## 系统自身

### Mind
**个人知识操作系统（本仓库 `/Users/ciel/Mind` 即 Mind；此处仅作进度看板）**
- 权威规格：[AGENTS.md](../../AGENTS.md)（唯一入口）· [IDEAL.md](../../Loom/meta/IDEAL.md)（完成标准）
- 健康分卡：见 IDEAL.md「当前状态速览」
- 详见：[plan.md](mind/plan.md) · [progress.md](mind/progress.md)

---

## 项目清单

### Prism
**AI Agent 工作流管理系统（Electron 桌面应用 + Helm 规则引擎）**
- Cloud：`D:\Cloud\Projects\01-Prism`（有 Git）
- 技术栈：TypeScript / Electron / Vite / React
- 状态：explore 阶段，Helm 核心规则已建立，桌面 App 骨架完成
- 详见：[plan.md](prism/plan.md) · [progress.md](prism/progress.md)

### Aura 气韵
**HarmonyOS NEXT 情绪追踪应用（Plobi 产品线之一）**
- Cloud：`D:\Cloud\Projects\02-Aura`
- 技术栈：HarmonyOS / ArkTS
- 状态：完成度 95%+，软著材料已归档，待应用市场上架
- 详见：[plan.md](aura/plan.md) · [progress.md](aura/progress.md)

### 底盘车架组
**启真车队（Horizon Fleet）底盘车架组**
- Cloud：`D:\Cloud\Projects\03-Electric_Trolley`（电池箱推车 CAD）
- 技术栈：Creo Parametric
- 状态：推车装配体迭代至第 9 版，其他子系统待展开
- 详见：[plan.md](chassis/plan.md) · [progress.md](chassis/progress.md)

### Vaelis
**Plobi 全栈多智能体总控平台（原名 PlobiOS）**
- Cloud：`D:\Cloud\Projects\04-Vaelis`
- 技术栈：Tauri 2 + React + FastAPI + LangGraph + MCP
- 状态：Phase 1-4 完成（23 Feature），Phase 5 被熔断器阻塞
- 详见：[plan.md](vaelis/plan.md) · [progress.md](vaelis/progress.md)

### 实验项目合集
**Plobi 生态实验/工具合集（多子项目）**
- Cloud：`D:\Cloud\Projects\05-Plobi_Animation`
- 技术栈：Python / Next.js / Flutter / 微信小程序 / 原生 Web
- 状态：多项目共存，含冗余副本，待整理决策
- 详见：[plan.md](lab/plan.md) · [progress.md](lab/progress.md)

### WebTools Hub
**开发者/设计师在线工具箱（plobikit.com）**
- Cloud：`D:\Cloud\Projects\06-Website`
- 技术栈：Vanilla HTML/CSS/JS + Cloudflare Pages
- 状态：17 个工具 + 2 个 Guides 已上线，中英双语 PWA
- 详见：[plan.md](website/plan.md) · [progress.md](website/progress.md)

---

> 注：`D:\Cloud\Projects\07-prism`（空壳）和 `D:\Cloud\Projects\Sandbox`（素材池）不在此登记。

## 独立项目（无 Cloud 目录）

### SRTP
**电动装载机多源能量-热系统协同管理与控制策略研究**
- 导师：刘震涛老师
- 时间：2025.04 - 2026.03（已到期，确认状态中）
- 角色：负责人
- 详见：[plan.md](srtp/plan.md) · [progress.md](srtp/progress.md)

---

## 学期规划

学期规划已移至 [meta/semester-spring-2026.md](../meta/semester-spring-2026.md)。

---

## 生命周期

```
活跃 → 持续更新 plan.md + progress.md
  ↓
暂停 > 1 学期 → 标注状态，保留目录
  ↓
完成 / 废弃 → Archive/<原项目名>/
```