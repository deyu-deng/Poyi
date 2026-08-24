---
project: Resonote
title: Resonote
type: engineering
group: product
cloud: D:\Cloud\Projects\Resonote
status: active
created: 2026-08-18
updated: 2026-08-18
tech: [Python, MIDI, GuitarPro, MusicXML]
summary: 音乐编曲 / 记谱辅助工具，提供 MIDI 导出、Guitar Pro(.gp) 导出与编曲流水线。
---

# Resonote

音乐编曲与记谱辅助工具。输入为 MIDI / 工程素材，输出 Guitar Pro、MusicXML、MIDI 与试听音频。

## Goal

构建音乐编曲与记谱辅助工具——输入 MIDI / 工程素材，输出 Guitar Pro、MusicXML、MIDI 与试听音频，串联编曲流水线。

## Roadmap

| # | 阶段 | 交付标准 |
|---|------|----------|
| 1 | Mac → Windows 迁移 | 代码迁至 D:\Cloud\Projects\Resonote，Mac 不保留本地副本 |
| 2 | 导出流水线验证 | Windows 端可运行 pipeline / 各导出 |

## Milestones

- [x] M1：登记为 Mind 正式项目（看板 + INDEX 刷新）
- [ ] M2：完成 Mac → Windows 代码迁移
- [ ] M3：确认 Windows 端可运行（pipeline / 各导出）
- [ ] M4：Mac 端本地副本清理

## Status

- 当前阶段：迁移中（Mac → Windows）
- 进行中：代码迁移至 D:\Cloud\Projects\Resonote
- 阻塞：无
- 下一步：确认 Windows 端运行；Mac 本地副本清理

## Decisions

- 2026-08-18：确认为 Mind 正式项目（看板登记）。真代码迁 Win、Mac 不保留本地副本——Mac 仅持看板（规划层），与全局"看板全平台统一、代码按需克隆"模型一致。

## Risks

- 迁移后 Windows 端流水线可用性待验证。

## References

- （待补充）

## 技术架构

- 语言：Python（`pipeline.py` 编排；`analysis.py` / `arrange.py` / `quantize.py` / `separate.py` / `gp_export.py` 各司其职）
- 输出产物：`out.gp5` / `out.mid` / `out.wav` / `out.html`（预览）
- 依赖：`requirements.txt`
