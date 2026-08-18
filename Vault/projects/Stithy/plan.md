---
project: Stithy
title: Stithy
type: engineering
group: product
cloud: D:\Cloud\Projects\Stithy
status: active
created: 2026-08-12
updated: 2026-08-17
tech: [Rust, Zig]
summary: 从零手写编程语言系统（编译器+虚拟机+垃圾回收器），以自举为终极目标。
---

# Stithy — Plan

> 创建于 2026-08-12 | 类型：engineering | 长期项目
> 真实工作目录：本地 `/Users/ciel/Mind/Vault/projects/Stithy/`

## Goal
从零完全手写一门编程语言系统：编译器 + 虚拟机 + 垃圾回收器。不设期限，以学透计算机科学核心为目标。

## Roadmap

| # | 阶段 | 交付标准 |
|---|------|----------|
| 1 | 字节码虚拟机 | 手写字节码（斐波那契递归）正确执行 |
| 2 | 词法分析 + 递归下降解析器 | 几百行程序正确解析，报错定位到行列 |
| 3 | 类型检查 + 类型推断（HM） | 能推断 lambda 类型；类型错误清晰提示 |
| 4 | 代码生成（AST → 字节码） | 语言程序跑在自家 VM 上，结果正确 |
| 5 | 垃圾回收器 | 百万对象正确回收，无泄漏无悬垂 |
| 6 | JIT 编译 + 自举 | 编译器编译自己，输出一致 |

## Milestones
- [ ] M1：字节码 VM 跑通斐波那契递归
- [ ] M2：解析器 + AST，报错定位行列
- [ ] M3：HM 类型推断可用
- [ ] M4：语言程序跑在自家 VM
- [ ] M5：GC 正确回收百万对象
- [ ] M6：自举完成

## Status
- 当前阶段：阶段一 —— 字节码虚拟机设计（W1 补地基 + Rust 入门）
- 下一步：装 Rust（rustup）+ CSAPP 第 1 章 + hello world
- 冲刺计划：见 progress.md `Sprint`

## Decisions
- **完全手写**：AI 仅顾问，禁止代码生成工具直接写码
- **实现语言：Rust**（2026-08-14；理由见 research.md）
- **编译策略**：先字节码 + VM，后期加 JIT
- **类型系统**：先 HM 类型推断，后续可演进
- **语法**：C 系，不标新立异

## Risks
- **AI 边界**：只答疑、只讲权衡、只解释论文；不代写代码、不生成文件
- **周期极长**：学真东西型项目，不追求速成
- **求职价值**：集中编译器 / 数据库内核 / 基础架构；对 AI / 前端方向价值低
- **覆盖范围**：约 CS 核心 60-70%；网络 / 数据库 / OS 需另行补课

## References
- AGENTS.md §4（项目治理）
- research.md（调研、学习路线、决策理由）
