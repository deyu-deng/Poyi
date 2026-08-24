---
project: Animation
title: Animation
type: content
group: product
cloud: D:\Cloud\Projects\Animation
status: active
created: 2026-07-21
updated: 2026-08-17
summary: B站代码驱动 2D/3D 高质量短片，固定 IP，目标迪士尼级质量（技术栈待调研）。
---

# Animation

> B 站动画账号。固定 IP 人物，纯代码驱动的高质量 2D/3D 短片。目标是用代码做出接近迪士尼画面水准的动画。

## Goal

- **北极星**：用代码做出让人看不出是代码做的动画，建立有辨识度的原创 IP
- **当前阶段**：技术调研——搞清楚代码驱动动画的可行路线和工具链
- **下个阶段**：选定引擎，做出第一个角色模型和一段 5 秒循环动画

## Roadmap

- 不走传统动画软件（AE/Blender 手动 K 帧），全流程代码化
- 探索代码驱动管线：程序化绑定 → 物理模拟 → 风格化渲染 → 自动生成
- 2D/3D 互转是核心技术壁垒，需同时调研两种管线的桥接方案
- 参考方向：Pixar USD 管道、Disney 动画十二原则的程序化表达、Three.js / Rive / Lottie / Manim 等工具

## Milestones

| # | 要交付什么 | 预计 | 状态 |
|---|-----------|------|------|
| 1 | 技术调研完成，选定引擎和管线方案 | — | ✅ Remotion + AI 辅助代码生成 |
| 2 | Mira 在 Remotion 中实现静态渲染 + 基本动作 | — | ⬜ |
| 3 | Mira 配音模型训练 + 第一句台词同步 | — | ⬜ |
| 4 | 首支短片（≤30 秒）上线 B 站 | — | ⬜ |

## Status

- 当前阶段：技术调研完成（已选定 Remotion + AI 辅助代码生成）；进入角色实现期
- 下一步：Mira 静态渲染 + 基本动作；配音模型调研（GPT-SoVITS vs Bark vs ElevenLabs）；创作第一个 30 秒剧本（Mira 独白短片）

## Decisions

- 选定引擎：Remotion（React + SVG/Canvas）确定性渲染 + AI 辅助代码生成
- 不走传统动画软件手动 K 帧，全流程代码化
- 已接受**风格化几何路线**，不追求写实渲染

## Risks

- 代码动画的质量天花板未知
- Remotion 逐帧渲染时间随复杂度指数增长；长片可能需要分幕渲染+拼接
- 单人开发、纯代码（没有美术团队）、短视频时长限制质量上限

## References

- 角色设计：`characters/mira.md`（Mira 机械猫头鹰，已设计）
- Vibe Motion 生态调研：Higgsfield / Remotion / HyperFrames / Neon Vibe Motion

## 引擎与管线

| 层 | 工具 | 角色 |
|----|------|------|
| 动画渲染 | Remotion (React + SVG/Canvas) | 每帧用代码描述，确定性渲染 |
| AI 辅助 | Claude Code / Cursor | 对话生成 Remotion 组件代码 |
| 配音 | GPT-SoVITS / Bark | 训练 Mira 专属声音模型 |
| 配乐 | MusicGen / Stable Audio Open | 程序化配乐生成 |
| 剪辑 | 不需要（Remotion 直接输出完整视频） | — |

## 角色

| 角色 | 文件 | 状态 |
|------|------|------|
| Mira（机械猫头鹰） | [characters/mira.md](characters/mira.md) | ✅ 已设计 |
