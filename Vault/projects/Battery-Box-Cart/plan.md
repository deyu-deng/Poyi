---
project: Battery-Box-Cart
title: Battery-Box-Cart
type: engineering
group: product
cloud: D:\Cloud\Projects\Battery-Box-Cart
status: active
created: 2026-06-30
updated: 2026-08-17
tech: [Creo Parametric]
summary: 启真车队（Horizon Fleet）电池箱推车 CAD，装配体迭代至第 9 版。
---

# 底盘车架组

启真车队（Horizon Fleet）底盘车架组项目。Cloud 目录 `Battery-Box-Cart`，当前存放电池箱推车的 Creo CAD 模型。

## Goal

为启真车队（Horizon Fleet）底盘车架组设计、迭代并交付电池箱推车的 CAD 装配体（Creo Parametric），作为车队实物交付的一部分。

## Roadmap

| # | 阶段 | 交付标准 |
|---|------|----------|
| 1 | 电池箱推车装配体迭代 | 装配体迭代至稳定版本（当前 .asm.9） |
| 2 | 铝型材零件建模 | 40×40 型材 + 底板/扶手/螺钉/角件/防火墙 |
| 3 | 子系统展开 | Frame / Suspension / Steering / Manufacturing 独立文件 |

## Milestones

- [x] M1：电池箱推车装配体迭代至第 9 版（.asm.9）
- [ ] M2：铝型材零件多版本建模完成
- [ ] M3：各子系统建立独立目录结构

## Status

- 当前阶段：电池箱推车装配体迭代至第 9 版；铝型材零件建模中；子系统 Frame/Suspension/Steering/Manufacturing 待展开
- 下一步：确认车队当前实际进度；为各子系统建立独立目录结构；整理 CAD 版本，清理过时 .prt.N 文件

## Decisions

- Cloud 目录存放电池箱推车 CAD，属于车队实物交付。
- Cloud 侧为电车推车，Vault 侧为底盘组登记项。

## Risks

- 团队协作状态未知：不确定是否仅推车子系统还是已扩展到底盘。

## References

- （待补充）

## 技术架构

| 方向 | 技术 |
|---|---|
| CAD | Creo Parametric（.prt 零件, .asm 装配体） |
| 版本管理 | 无 Git，靠 .prt.N / .asm.N 文件后缀版本号 |
| 设计图 | JPG / PNG 尺寸标注图 |
