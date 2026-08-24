---
project: Aura
title: Aura
type: engineering
group: product
cloud: D:\Cloud\Projects\Aura
status: active
created: 2026-06-15
updated: 2026-08-17
tech: [HarmonyOS, ArkTS]
summary: HarmonyOS NEXT 情绪追踪应用（Plobi 产品线），软著已归档，待应用市场上架。
---

# Aura 气韵

HarmonyOS NEXT 情绪追踪应用。通过 Russell 罗素环形情绪模型量化日常情绪，水母 IP 形象驱动的流体交互体验。

## Goal

构建并上架一款基于罗素环形情绪模型（效价 × 唤醒度）的 HarmonyOS NEXT 情绪追踪应用——以流体水母 IP 与双滑块无感量化，提供体感级情绪协同调节；软著已归档，待应用市场上架。

## Roadmap

| # | 阶段 | 交付标准 |
|---|------|----------|
| 1 | 核心情绪记录 + 罗素模型落地 | 双滑块量化 + 二维散点情绪分布图（已完成） |
| 2 | 流体水母交互 + 触觉反馈 | 贝塞尔流体曲线驱动 + 鸿蒙线性马达生物反馈（已完成） |
| 3 | UX 打磨 + 自动化测试 | WidgetViewModel 抽象、矢量图标、真实单元测试 |
| 4 | 鸿蒙应用市场上架 | 软著提交流程推进 + 上架准备 |

## Milestones

- [x] M1：罗素环形情绪模型调研与差异化定位
- [x] M2：软著文档生成 + Code-backup 归档
- [ ] M3：UX 打磨（WidgetViewModel 抽象 / 矢量图标 / 自动化测试）
- [ ] M4：鸿蒙应用市场上架

## Status

- 当前阶段：完成度 95%+，处于 UX 打磨与上架准备阶段
- 下一步：WidgetViewModel.ets 抽象、UI 元素矢量化、自动化测试补充、上架准备

## Decisions

- IP 形象从流体乌龟变更为流体水母（用户认定水母效果远优）。
- 双滑块替换传统情绪卡片，降低认知负荷。
- 利用鸿蒙线性马达实现触觉反馈疗愈。
- 所有编译提交前必须通过 `hvigor assembleApp` 零警告验证。

## Risks

- 上架审核不确定性（软著提交流程待推进）。
- 维护/优化阶段，需持续补充自动化测试以保障质量。

## References

- 竞品调研：Daylio、Reflectly、How We Feel、Mooda、心心猫、情绪面包、潮汐（详见 progress.md「竞品分析与差异化」）。

## 技术架构

- 平台：HarmonyOS NEXT
- 语言：ArkTS
- 代码库：D:\Cloud\Projects\Aura
- 情绪模型：Russell Circumplex Model of Affect（效价 × 唤醒度）
