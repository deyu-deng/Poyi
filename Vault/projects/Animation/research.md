# Animation · 调研与灵感

（按日期倒序。AI 调研标注 `[AI调研]`，个人灵感标注 `[灵感]`）

## 2026-07-19

### [AI调研] Vibe Motion 生态技术图谱
- **核心概念**：代码驱动动画 = Remotion（React 逐帧渲染）或 HyperFrames（HTML+GSAP 逐帧截图），产物是确定性代码而非像素
- **Higgsfield Vibe Motion**：Claude + Remotion 的商业化封装，聊天生成动效，$9/月。适合快速原型但不适合深度定制
- **Remotion**：开源 React 视频框架，2021 年上线。成熟度高，社区有 AI 集成方案（Claude Code skill）。选型结论：直接裸用 Remotion，不依赖 Higgsfield 商业层
- **HyperFrames**：HeyGen 开源，HTML+CSS+GSAP → 无头浏览器 → MP4。对 AI Agent 友好但体验不稳定
- **Neon Vibe Motion**：B站团队开源，LLM→Canvas 渲染代码+可调参数。架构优雅但社区较小
- **PremiereCopilot Vibe Motion**：Adobe Premiere 插件，prompt 生成动效叠到时间线。天花板受限于 AE 生态
- **关键认知**：视觉天花板是 Remotion 的 2D Web 渲染能力（SVG/Canvas/WebGL），并非 AI 视频生成的写实画面。适合几何风、信息图、排版动画；不适合照片级角色/场景
- **配音对比**：GPT-SoVITS（开源/中文强）、Bark（多语言/非人声支持好）、ElevenLabs（商业/质量最高但贵）

### [灵感] 莫比乌斯变换做场景转场
- 状态：待验证
- 2D 莫比乌斯带投影到 3D 再降维回 2D，可以做无限循环转场
