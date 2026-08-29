---
id: note-20260820-5d01
title: 聚光灯扫字渲染器 Light Spotlight Render
type: note
tags:
  - tools
  - design
  - animation
concepts:
  - 聚光灯扫字
  - HTML动画
  - Python渲染
  - 模板引擎
related: []
source: vibe-motion/skills · light-spotlight-render
created_at: '20260820'
updated_at: '20260820'
confidence: 1.0
summary: ''
---

# 聚光灯扫字渲染器 Light Spotlight Render

## 概述

一个**已验证可跑**的 Python 模板替换工具：读入 HTML 模板，把占位符替换为参数值，输出单文件"聚光灯扫字"动画（一个吊灯从左上摆到右下，灯光扫过之处文字点亮发光）。

- **实测记录**：2026-06-19 跑通，生成 3.4KB 单文件 HTML，浏览器打开可见聚光灯扫字效果
- **价值评估**：✅ **值得随笔记保留**——纯 Python 标准库（无第三方依赖）、无硬编码 macOS 路径（脚本用 `__file__` 定位模板）、输入输出完全参数化、输出自包含单文件。与同一批 8 个硬编码 macOS 路径的 Remotion 渲染器形成鲜明对比
- **运行前提**：浏览器端需联网加载 GSAP CDN（`cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js`）

## 运行方式（Windows 适配）

```powershell
python "D:\Projects\Poyi\Loom\skills\_archive\animation\vibe-motion-arsenal\light-spotlight-render\scripts\render_light_spotlight.py" `
  --label-text "hello" `
  --output "D:\out\hello-spotlight.html"
```

常用参数（均有默认值，仅 `--label-text` 必传，默认输出 `<label>-spotlight.html` 到当前目录）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `--label-text` | vibe-motion | 扫字内容（自动 HTML 转义） |
| `--swing-angle-degrees` | 26 | 吊灯摆动角度 0-90° |
| `--swing-cycle-seconds` | 2.0 | 一个来回周期（秒），实际半周期摆动时长 |
| `--lamp-scale` | 1.0 | 吊灯缩放（0.05-6，绕灯尖缩放） |
| `--glow-opacity` | 0.5 | 光晕不透明度 0-1 |
| `--mask-color` | #F5F5F5 | 灯光/遮罩颜色 |
| `--text-color` | #454545 | 基底文字颜色 |
| `--background-color` | transparent | 页面背景（支持 transparent） |
| `--video-width/--video-height` | 1080/1080 | 预览尺寸上限（≥256） |

## 工作原理

1. **模板替换**：`render_light_spotlight.py` 读取 `assets/light_spotlight_template.html`，用 `str.replace` 替换 `__LABEL_TEXT__`、`__SWING_ANGLE_DEGREES__` 等占位符
2. **SVG Mask 遮罩**：模板中 `lampGroup`（一个吊灯 path）作为 `<mask>`；文字画两份——基底文字（暗色）与蒙版内文字（亮色+glow 滤镜），只有灯光扫过处显示亮色文字
3. **GSAP 摆动**：`gsap.fromTo("#lampGroup", {rotation: -angle}, {rotation: angle, repeat: -1, yoyo: true, ease: "power1.inOut"})`，以 `svgOrigin: "400 130"`（灯杆顶端）为枢轴来回摆动
4. **灯尖缩放**：`transform="translate(400 267) scale(__LAMP_SCALE__) translate(-400 -267)"` 保证吊灯从灯尖生长而非绕摆动轴

## 脚本全文（随笔记保留）

```python
#!/usr/bin/env python3
"""Generate a configurable spotlight text reveal HTML animation."""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path


DEFAULT_LABEL = "vibe-motion"
DEFAULT_SWING_ANGLE_DEGREES = 26.0
DEFAULT_SWING_CYCLE_SECONDS = 2.0
DEFAULT_LAMP_SCALE = 1.0
DEFAULT_GLOW_OPACITY = 0.5
DEFAULT_MASK_COLOR = "#F5F5F5"
DEFAULT_TEXT_COLOR = "#454545"
DEFAULT_BACKGROUND_COLOR = "transparent"
DEFAULT_VIDEO_WIDTH = 1080
DEFAULT_VIDEO_HEIGHT = 1080


def clamp(value: float, min_value: float, max_value: float) -> float:
    return max(min_value, min(max_value, value))


def slugify(value: str) -> str:
    text = value.strip().lower()
    text = re.sub(r"[\\/:*?\"<>|]+", "", text)
    text = re.sub(r"\s+", "-", text)
    text = re.sub(r"[^a-z0-9\u4e00-\u9fff-]+", "", text)
    text = re.sub(r"-{2,}", "-", text).strip("-")
    return text or "light-spotlight"


def format_number(value: float) -> str:
    if float(value).is_integer():
        return str(int(value))
    return f"{value:.4f}".rstrip("0").rstrip(".")


def build_output_path(label_text: str, explicit_output: str | None) -> Path:
    if explicit_output:
        return Path(explicit_output).expanduser().resolve()
    return (Path.cwd() / f"{slugify(label_text)}-spotlight.html").resolve()


def load_template() -> str:
    skill_dir = Path(__file__).resolve().parent.parent
    template_path = skill_dir / "assets" / "light_spotlight_template.html"
    return template_path.read_text(encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a standalone HTML spotlight text reveal animation."
    )
    parser.add_argument("--label-text", default=DEFAULT_LABEL, help="Text shown in the spotlight animation.")
    parser.add_argument("--output", help="Output HTML path. Defaults to <label>-spotlight.html in cwd.")
    parser.add_argument("--swing-angle-degrees", type=float, default=DEFAULT_SWING_ANGLE_DEGREES,
                        help=f"Lamp swing angle in degrees (default: {DEFAULT_SWING_ANGLE_DEGREES}).")
    parser.add_argument("--swing-cycle-seconds", type=float, default=DEFAULT_SWING_CYCLE_SECONDS,
                        help=f"Full back-and-forth cycle duration in seconds (default: {DEFAULT_SWING_CYCLE_SECONDS}).")
    parser.add_argument("--lamp-scale", type=float, default=DEFAULT_LAMP_SCALE,
                        help=f"Scale factor applied from the lamp tip (default: {DEFAULT_LAMP_SCALE}).")
    parser.add_argument("--glow-opacity", type=float, default=DEFAULT_GLOW_OPACITY,
                        help=f"Glow opacity from 0 to 1 (default: {DEFAULT_GLOW_OPACITY}).")
    parser.add_argument("--mask-color", default=DEFAULT_MASK_COLOR, help=f"Mask/light color (default: {DEFAULT_MASK_COLOR}).")
    parser.add_argument("--text-color", default=DEFAULT_TEXT_COLOR, help=f"Base text color (default: {DEFAULT_TEXT_COLOR}).")
    parser.add_argument("--background-color", default=DEFAULT_BACKGROUND_COLOR,
                        help=f"Page background color (default: {DEFAULT_BACKGROUND_COLOR}).")
    parser.add_argument("--video-width", type=int, default=DEFAULT_VIDEO_WIDTH,
                        help=f"Preview width cap in pixels (default: {DEFAULT_VIDEO_WIDTH}).")
    parser.add_argument("--video-height", type=int, default=DEFAULT_VIDEO_HEIGHT,
                        help=f"Preview height cap in pixels (default: {DEFAULT_VIDEO_HEIGHT}).")
    args = parser.parse_args()

    label_text = (args.label_text or "").strip() or DEFAULT_LABEL
    swing_angle_degrees = clamp(args.swing_angle_degrees, 0, 90)
    swing_cycle_seconds = clamp(args.swing_cycle_seconds, 0.2, 60)
    lamp_scale = clamp(args.lamp_scale, 0.05, 6)
    glow_opacity = clamp(args.glow_opacity, 0, 1)
    video_width = max(256, int(args.video_width))
    video_height = max(256, int(args.video_height))
    output_path = build_output_path(label_text, args.output)

    template = load_template()
    rendered = (
        template.replace("__LABEL_TEXT__", html.escape(label_text))
        .replace("__VIDEO_WIDTH__", str(video_width))
        .replace("__VIDEO_HEIGHT__", str(video_height))
        .replace("__SWING_ANGLE_DEGREES__", format_number(swing_angle_degrees))
        .replace("__HALF_SWING_DURATION_SECONDS__", format_number(swing_cycle_seconds / 2))
        .replace("__LAMP_SCALE__", format_number(lamp_scale))
        .replace("__GLOW_OPACITY__", format_number(glow_opacity))
        .replace("__MASK_COLOR__", args.mask_color.strip() or DEFAULT_MASK_COLOR)
        .replace("__TEXT_COLOR__", args.text_color.strip() or DEFAULT_TEXT_COLOR)
        .replace("__BACKGROUND_COLOR__", args.background_color.strip() or DEFAULT_BACKGROUND_COLOR)
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")
    print(f"Output: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

## 模板结构（恢复时按此重建 `assets/light_spotlight_template.html`）

模板为单文件 HTML：`<head>` 内 CSS 设置全屏居中 + GSAP CDN；`<body>` 内一个 `viewBox="0 0 800 600"` 的 SVG，包含：

- `<defs>` 中 glow 滤镜（`feGaussianBlur stdDeviation="0 19"` + `feFlood` 染色 + `feComposite in`）与 `lightMask` 遮罩（内含 `#lamp` 吊灯 path，绕灯尖缩放）
- 基底文字组（`fill=__TEXT_COLOR__`）与蒙版内文字组（亮色 + glow，`mask="url(#lightMask)"`）
- `<script>` 中 GSAP 从 `-angle` 到 `+angle` 往复摆动 `#lampGroup`，`svgOrigin: "400 130"`

占位符清单：`__LABEL_TEXT__`、`__VIDEO_WIDTH__`、`__VIDEO_HEIGHT__`、`__SWING_ANGLE_DEGREES__`、`__HALF_SWING_DURATION_SECONDS__`、`__LAMP_SCALE__`、`__GLOW_OPACITY__`、`__MASK_COLOR__`、`__TEXT_COLOR__`、`__BACKGROUND_COLOR__`。

> 若原始快照已删除而需要恢复运行：将上述脚本存为 `render_light_spotlight.py`，模板按"工作原理 + 占位符清单"重建为同目录 `../assets/light_spotlight_template.html` 即可（脚本通过 `Path(__file__).parent.parent/assets/light_spotlight_template.html` 定位模板）。

## 关联

- [[Disney 动画 12 原则（代码驱动）]]（扫字动画的设计思想背景）
- 来源：vibe-motion/skills 仓库 `light-spotlight-render/`（SKILL.md + scripts/render_light_spotlight.py + assets/light_spotlight_template.html）
*（内容由AI生成，仅供参考）*
