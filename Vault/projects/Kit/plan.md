---
project: Kit
title: Kit
type: engineering
group: product
cloud: D:\Cloud\Projects\Kit
status: active
created: 2026-06-30
updated: 2026-08-17
tech: [HTML, CSS, JavaScript, Cloudflare Pages]
summary: 开发者/设计师在线工具箱 plobikit.com，17 个工具 + 2 Guides 已上线，中英双语 PWA。
---

# WebTools Hub

开发者与设计师在线工具箱，域名 plobikit.com。核心卖点：Privacy-First & Local-Only——所有工具在浏览器端本地运行，不上传用户数据。

## Goal

打造一款 Privacy-First & Local-Only 的开发者/设计师在线工具箱（plobikit.com）——所有工具在浏览器端本地运行，不上传用户数据，覆盖海外 Tier 1 市场。

## Roadmap

| # | 阶段 | 交付标准 |
|---|------|----------|
| 1 | Phase 1 核心工具上线 | 17 工具 + 2 Guides + 合规页 + 中英双语（Done，已扩展至 17 工具） |
| 2 | Phase 2 交互工具 | Git/Cron/图片压缩等交互工具 + AI 工作流指南 |
| 3 | Phase 3 内容矩阵 | SVG 图标库 + Tailwind 组件库 + 高 CPC 内容引流 |

## Milestones

- [x] M1：Phase 1 上线（17 工具 + 2 Guides + 完整合规页 + 中英双语）
- [ ] M2：Phase 2 交互工具启动
- [ ] M3：Phase 3 内容矩阵规划

## Status

- 当前阶段：Phase 1 已上线 17 个工具 + 2 个 Guides + 完整合规页 + 中英双语
- 下一步：AdSense 审核通过后变现调优；Phase 2 工具（Git 命令生成器、Cron 表达式、图片压缩）；扩展 Guides；SEO 长尾流量监控

## Decisions

- 拒绝框架/打包，追求首屏极速加载 + 极限 SEO
- 不封锁 AdBlock，用友好提示代替广告位
- 多维内容矩阵：技术/设计/隐私/效率/AI 五大 guide 板块
- 目标市场：海外 Tier 1 AdSense + 联盟分销

## Risks

- AdSense 审核不确定性。

## References

- （待补充）

## 技术架构

| 层 | 技术 |
|---|---|
| 前端 | Vanilla HTML/CSS/JS（无框架，无编译） |
| 托管 | Cloudflare Pages（零托管费 + 全球 CDN） |
| PWA | manifest.json + sw.js |
| 多语言 | 中英双语，默认英文 |
| AdSense | 发布商 ID pub-5108296372072915 |
