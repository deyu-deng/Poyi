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

## 技术架构

- 语言：Python（`pipeline.py` 编排；`analysis.py` / `arrange.py` / `quantize.py` / `separate.py` / `gp_export.py` 各司其职）
- 输出产物：`out.gp5` / `out.mid` / `out.wav` / `out.html`（预览）
- 依赖：`requirements.txt`

## 状态

- 当前：Mac 端代码将迁移至 Windows（`D:\Cloud\Projects\Resonote`），Mac 不再保留本地副本。
- 下一步：完成迁移，确认 Windows 端可运行整套导出流水线。

## 关键决策

- 2026-08-18：确认为 Mind 正式项目（看板登记）。真代码迁 Win、Mac 不保留本地副本——Mac 仅持看板（规划层），与全局"看板全平台统一、代码按需克隆"模型一致。
