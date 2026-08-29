---
id: note-20260820-21fa
title: Remotion 无限循环动画模式
type: note
tags:
  - tools
  - design
  - animation
concepts:
  - 无限循环滚动
  - 无缝marquee
  - 进度条映射
  - Remotion
related: []
source: vibe-motion/skills · remotion-3d-ticker / remotion-vinyl-player
created_at: '20260820'
updated_at: '20260820'
confidence: 1.0
summary: ''
---

# Remotion 无限循环动画模式

## 概述

从 vibe-motion/skills 仓库提取的两个 Remotion 组件模式。Remotion 是 React 写视频的框架：**每个帧都是独立可计算的**（`useCurrentFrame()` 取当前帧，`useVideoConfig()` 取 fps），因此无限循环动画的核心是把"循环进度"映射成纯函数——`frame % loopFrames / loopFrames`。

两个模式共通的套路：**复制内容两份 → 让位移在 0% 与 -50% 之间循环 → 进度归零时因两份内容外观一致而无缝衔接**。

## 模式一：无限滚动（VerticalTicker）

**用途**：3D 透视的纵向无限滚动画廊（行情/图片/榜单），方向可上可下。

### 核心代码

```tsx
const TickerColumn: React.FC<TickerColumnData> = ({ items, durationInSeconds, direction }) => {
    const frame = useCurrentFrame();
    const { fps } = useVideoConfig();

    const totalFramesForLoop = durationInSeconds * fps;
    const progress = (frame % totalFramesForLoop) / totalFramesForLoop;
    
    let translateY = 0;
    if (direction === -1) {
        // Scrolls Up: from 0% to -50%
        translateY = progress * -50; 
    } else {
        // Scrolls Down: from -50% to 0%
        translateY = -50 + (progress * 50); 
    }

    return (
        <div style={{ width: 400, height: "100%", display: "flex", flexDirection: "column" }}>
            <div style={{
                display: "flex", flexDirection: "column", gap: 30,
                transform: `translateY(${translateY}%)`,
                willChange: "transform"
            }}>
                {/* 核心：复制数组。前半段完全滚出视口（-50%）时进度归零，
                    因后半段外观相同，衔接对眼睛完全不可见。 */}
                {[...items, ...items].map((src, i) => (
                    <Img key={i} src={src} style={{ width: "100%", height: 500, objectFit: "cover", borderRadius: 20 }} />
                ))}
            </div>
        </div>
    );
};
```

### 模式要点

| 要素 | 实现 |
|---|---|
| 无限循环数学 | `progress = (frame % totalFramesForLoop) / totalFramesForLoop`，`translateY` 在 `0% ↔ -50%` 间线性往返 |
| 无缝原理 | `[...items, ...items]` 复制数组；滚到 -50% 时画面与 0% 完全一致，肉眼不可见重置 |
| 方向控制 | `direction: -1`（向上：`progress * -50`）与 `direction: 1`（向下：`-50 + progress * 50`） |
| 3D 透视 | 外层 `perspective(1000px) rotateX(20deg) scale(1.2)`，制造"立牌滚动"效果 |
| 渐变遮罩 | 上下各 200px 的 `linear-gradient`（背景色 → transparent）渐变层，内容从边缘淡出 |
| 性能提示 | 滚动层 `willChange: "transform"` |

> 注意：竖直滚动时每个 item 固定高度（500px），若内容高度不均需自行调整；gap 30 保证复制份间距一致。

## 模式二：无限旋转 + 无缝 Marquee（VinylPlayer）

**用途**：唱片播放器 UI：黑胶无限旋转 + 歌名无缝滚动 + 播放进度条。

### 核心代码

```tsx
const frame = useCurrentFrame();
const { fps } = useVideoConfig();

// 1. 播放进度：0..1 钳制
const totalFrames = durationInSeconds * fps;
const progress = Math.min(1, frame / totalFrames);

// 2. 黑胶无限旋转：每 2 秒转一圈（360°）
const rotateAngle = (frame / (fps * 2)) * 360;

// 3. 无缝 marquee：6 秒循环，-50% 平移
const marqueeLoopFrames = fps * 6;
const marqueeProgress = (frame % marqueeLoopFrames) / marqueeLoopFrames;
const marqueeX = marqueeProgress * -50;

// 4. 进度条宽度随播放进度映射
const trackWidth = progress * 100;
```

### 渲染结构

```tsx
<div style={vinylDiscContainer}>
    {/* 旋转层：rotate(angle) */}
    <div style={{ ...vinylDisc, transform: `rotate(${rotateAngle}deg)` }}>
        <div style={vinylLabel}>
            <Img src={coverUrl} style={vinylImage} />
            <div style={vinylCenterHole} />
        </div>
    </div>
</div>

<div style={vinylInfoContainer}>
    {/* marquee：overflow hidden + 轨道平移 -50% */}
    <div style={vinylMarqueeWrapper}>
        <div style={{ ...vinylMarqueeTrack, transform: `translateX(${marqueeX}%)` }}>
            <h2 style={vinylSongTitle}>{songTitle} &nbsp;&nbsp;&nbsp;&nbsp;</h2>
            <h2 style={vinylSongTitle}>{songTitle} &nbsp;&nbsp;&nbsp;&nbsp;</h2>
        </div>
    </div>
    <p style={vinylArtistName}>{artistName}</p>
</div>

<div style={vinylProgressBarContainer}>
    <div style={vinylProgressTrack}>
        {/* 进度条：width 按 progress 增长 + 圆形 knob */}
        <div style={{ ...vinylProgressFill, width: `${trackWidth}%` }}>
            <div style={vinylProgressKnob} />
        </div>
    </div>
</div>
```

### 模式要点

| 要素 | 实现 |
|---|---|
| 黑胶纹理 | `repeating-radial-gradient(#111, #111 2px, #1a1a1a 3px, #1a1a1a 4px)` 一圈圈唱片纹路 |
| 无限旋转 | 不需要 mod：`rotateAngle = frame / (fps * 2) * 360`，帧数越大角度越大，永远旋转 |
| 无缝 marquee | 标题复制两份 + `translateX(0% → -50%)` 循环；容器 `overflow: hidden` + `WebkitMaskImage` 渐变遮罩（左右淡出） |
| 进度条映射 | `width = progress * 100%`，progress 由播放总时长钳制在 0..1；knob 绝对定位于 fill 右端 |
| 层叠深度 | 黑胶（旋转）→ 信息（marquee）→ 进度条 → 控制按钮，均为独立 flex 层 |
| 样式细节 | 播放键 64px 圆形白色高亮；图标为内联 SVG（shuffle/prev/play/next/repeat） |

## 两模式对比小结

| 维度 | VerticalTicker | VinylPlayer |
|---|---|---|
| 循环主体 | 纵向数组位移 | 角度旋转 + 横向位移 |
| 循环数学 | `(frame % loop) / loop` 必须取模 | 旋转取绝对值（`frame * k`）；marquee 取模 |
| 位移范围 | `0% → -50%` | marquee 同 `0% → -50%` |
| 无缝关键 | 复制数组两份 | 复制标题两份 |
| 附加能力 | 3D 透视、渐变遮罩、双向滚动 | 进度条映射、播放控制、黑胶纹理 |

**通用公式**：凡"无限循环位移"都可用 `[item, item] + translate(0% → -50%) + 取模进度`；凡"无限旋转"都可用 `frame * const` 直接映射角度。

## 关联

- [[Disney 动画 12 原则（代码驱动）]]（模式背后的设计思想）
- 来源：vibe-motion/skills 仓库 `remotion-3d-ticker/assets/VerticalTicker.tsx`（92 行）、`remotion-vinyl-player/assets/VinylPlayer.tsx`（115 行）
*（内容由AI生成，仅供参考）*
