---
id: note-20260820-2492
title: Disney 动画 12 原则（代码驱动）
type: note
tags:
  - tools
  - design
  - animation
concepts:
  - 迪士尼动画12原则
  - 程序化动画
  - 动画工程化
  - 运动曲线
related: []
source: vibe-motion/skills · disney-animation-rule-skill
created_at: '20260820'
updated_at: '20260820'
confidence: 1.0
summary: ''
---

# Disney 动画 12 原则（代码驱动）

## 概述

把迪士尼动画 12 原则转译为**程序化动画（procedural animation）**的工程规则，适用于 Web / SVG / Canvas / React / Remotion / 游戏 / UI / 3D 场景中的代码驱动动画。核心立场：

- **物理模拟和插值只是输入，不是最终动画**——"物理正确"不等于"视觉有说服力"。
- **不要在一场戏里强塞全部 12 原则**，只选能修复当前感知问题的最小集合。
- 动作用一句话说清：主体、意图、力量、目的地、期望感受。

## 工作流（9 步）

1. 改动作前先检查场景、代码、输入、渲染器与项目约束
2. 用一句话陈述动作：主体 / 意图 / 力量 / 目的地 / 期望感受
3. 识别主动作，把所有次动作按重要性排序
4. 在选缓动曲线**之前**先划分语义阶段与事件姿态（phase blocking）
5. 从 12 原则中挑选相关原则
6. 定义**确定性状态求值器**：从帧/时间 + 显式输入计算状态
7. 变形、重叠、强调、特效从主运动或语义事件**派生**，而非独立循环
8. 在代表性帧上调 timing / spacing，再回看完整运动
9. 删除那些掩盖薄弱姿态、模糊时间、破坏接触、毁掉剪影的效果

## Block the Action（先分镜，后调曲线）

事件姿态词汇（按动作类型选用）：

- Rest / setup → Anticipation → Commitment / launch → Passing pose → Apex / hold → Contact / impact → Overshoot → Settle / recovery
- 按钮按压可简化为：rest → press → contact → overshoot → settle
- 镜头运动可简化为：establish → accelerate → reveal → brake → settle

每个阶段必须明确：时长或时长比例、位置与路径、边界速度、缩放/旋转/枢轴、接触约束、剪影/可读性目标、次动作延迟、可选强调（smear、眨眼、粒子、镜头抖动）。

**优先用阶段表或显式常量，而不是一个不透明的缓动表达式。**

## 构建运动层级（顺序）

1. 先保住功能约束：接触、边界、输入行为
2. 用简单形状让主路径与 timing 可读
3. 围绕力与接触事件加入姿态变化与变形
4. 用受控相位偏移加 follow-through 与 overlap
5. 加次动作：**强化**主动作，绝不与之竞争
6. 只在速度/冲击/清晰度需要时加强调效果

主运动必须在不依赖 motion blur、粒子、拖尾、声音的前提下成立。

## 确定性工程化（Deterministic）

- 状态公式：`state = f(frameOrTime, inputs, parameters)`
- 状态求值独立于历史渲染与渲染顺序
- 保留小数帧，插值与导数计算中不取整
- 程序化变化用稳定 ID 播种，**渲染期禁用无种子随机**
- 速度/加速度：解析求导，或对纯状态函数采样
- 交互输入在"承诺事件"（commitment）处快照，后续变更不得破坏已承诺动作
- 接触锚点在 squash/stretch/recoil/settle 期间固定（除非故意滑动）
- 跨阶段保持位置与速度连续（除非故意 hit / cut / snap）
- 阈值与振幅按主体尺寸、行程距离、视口、场景尺度归一化
- 夸张（exaggeration）必须限幅，保护可读性、几何与交互约束

Remotion 尤其要求每帧可独立计算（并行乱序渲染）。浏览器 3D 若项目禁止 Remotion，用 Puppeteer 捕获工作流。

## 按感知调优（Tune by Perception）

判断间距（spacing），而不是只看曲线：

- 样本间距越大 → 速度越快
- 短准备 + 大间距突变 → 力量感
- 顶点/决策点附近样本密集 → 强调
- 快速接触 + 压缩 + 恢复 → 重量感
- 迟滞的末端 → 柔韧与动量
- 干净的剪影比细节先建立清晰度

**刻意使用不对称**：上升与下降等长、每个通道同一缓动、身体各部分同步——都读起来像机械。

## Review Checklist

- 仅凭少数静止帧能读对动作
- 预备动作指向即将发生动作的方向
- 路径、朝向、变形与速度/力一致
- 冲击强度响应来速度/力
- 次动作晚于主动作开始、晚于主动作结束
- 停顿是有意的，不是冻结所有通道
- 响应式布局在不同尺度/端点保持同一动作逻辑
- 没有任何特效在弥补薄弱姿态或断裂转场
- 相同输入下每帧渲染是确定性的

## 避免的默认做法

- 不要对每个属性用一个线性进度值
- 不要以为对称抛物线自动构成可信跳跃
- 不要没识别力与枢轴就乱加 bounce / elastic
- 不要把 squash & stretch 持续叠加，只集中在加速与接触附近
- 不要让次动作领跑主动作
- 不要为保物理真实而牺牲可读性
- 不要同时夸张每个通道
- 不要在有状态的帧间模拟进入乱序渲染器

## 12 原则的程序化规则（速查）

| 原则 | 程序化规则 |
|---|---|
| 1. Squash & Stretch | 变形是力/速度/柔软度/冲击的证据；保持表观体积；变形绕接触锚点；强度由速度/加速度/冲击驱动而非恒定循环 |
| 2. Anticipation | 预备动作与主动作相反或正交；揭示意图、方向、力；越大的动作需要越清晰的准备；不加无信息量的延迟 |
| 3. Staging | 通过剪影、对比、取景、timing 让主思想可读；同一时刻只允许一个主导动作；关键姿态时减少背景/镜头/次运动 |
| 4. Straight Ahead / Pose to Pose | 先定义事件姿态与约束（接触/目标/叙事节拍），再在上面加确定性程序化变化；straight-ahead 出流体细节，pose-to-pose 管结构 |
| 5. Follow Through & Overlap | 松软/拖尾部分在主质量变向后继续运动；按层级与材质错开相位/振幅/settle 时间；延迟采样或解析响应派生 lag |
| 6. Slow In & Slow Out | 用 spacing 控制加减速；冲击/卡顿/剪切/机械感才用突变间距；期望连续时匹配阶段边界速度；不要每个通道同一缓动预设 |
| 7. Arcs | 有机主体与旋转关节沿弧线运动（除非直线是有意的）；沿路径切线定向；速度连续性用 spline / Hermite / 弧长重映射 |
| 8. Secondary Action | 加一个强化主动作意义/个性的小动作；由相位/事件/运动信号触发而非无关循环；接近主动作关键姿态时减小振幅 |
| 9. Timing | 时间分配服从质量/力/思考/材质/情绪；用相位比例而非只看总时长；快慢对比制造节奏；先用代表性帧距调 timing 再抛光曲线 |
| 10. Exaggeration | 放大最能传达思想的变量（姿态/间距/变形/停顿/弧线/对比）；选择性地夸张并保留功能约束；一个强陈述优于多个中等效果 |
| 11. Solid Drawing | 保持可信的体积/平衡/透视/枢轴/重量分布；变形时维持构造一致性；2D 骨架显式定义局部枢轴与父子变换；3D 验证质心/支撑/透视/剪影 |
| 12. Appeal | 给运动明确的态度/节奏/形状语言/视觉层级；跨姿态与尺度保持可识别个性；清晰+角色 > 装饰 |

## 实现模式（implementation-patterns 提炼）

### 纯状态求值（Pure State Evaluation）

唯一真相源，渲染只是状态的投影：

```js
function getStateAtTime({ time, inputs, params }) {
  const phase = getPhase(time, params.timeline);
  const primary = getPrimaryMotion({ time, phase, inputs, params });
  const velocity = sampleVelocity(getPrimaryMotion, time, inputs, params);
  const pose = getPose({ time, phase, primary, velocity, params });
  const secondary = getSecondaryMotion({ time, phase, primary, velocity, params });
  return { primary, pose, secondary };
}
```

DOM / React / Canvas / SVG / 3D 渲染一律作为该状态的投影。

### 语义时间线（Semantic Timeline）

```js
const timeline = [
  { name: "anticipation", duration: 0.16 },
  { name: "commit", duration: 0.07 },
  { name: "travel", duration: 0.42 },
  { name: "impact", duration: 0.08 },
  { name: "settle", duration: 0.18 },
];
```

返回局部相位进度 / 全局进度 / 开始时间 / 结束时间；launch、contact 等事件可按名寻址。

### 边界连续性（Boundary Continuity）

- 端点位置与速度都重要时用 Hermite 插值
- 曲线路径需要控速时用弧长重映射
- 连接相位匹配边界速度
- 仅在刻意的 hit / snap / cut / teleport / 碰撞响应时引入不连续

### 运动派生信号（Motion-Derived Signals）

```js
const before = getPrimaryAt(time - dt);
const after = getPrimaryAt(time + dt);
const vx = (after.x - before.x) / (2 * dt);
const vy = (after.y - before.y) / (2 * dt);
const speed = Math.hypot(vx, vy);
const direction = Math.atan2(vy, vx);
```

可驱动：沿运动方向拉伸、横向 squash、smear 可见度与长度、布料/头发/耳朵/尾巴/天线延迟、冲击压缩、粒子量、镜头抖动。映射前按主体尺寸或场景尺度归一化 speed / force。

### 无状态模拟的 Follow-Through

- 简单 lag：采样 `time - delay` 处的主状态
- 层级不同 delay / 振幅
- 回弹/settle 用闭式阻尼振荡器
- 噪声用稳定 ID 播种并直接按时间求值
- **不要**从上一渲染帧累积速度或位置

### 接触感知变形（Contact-Aware Deformation）

变形必须绕有意义枢轴：地面接触→底部/脚支撑点；按钮按压→受压面；悬挂物→挂点；摆臂→肩/关节；镜头后坐→光学/rig 枢轴。缩放后重算视觉位置，防止接触锚点漂移。

### 响应式动作（Responsive Actions）

距离与阈值相对视口/主体尺寸/行程表达；动作仍在准备期就重算有效路径；承诺事件处快照 source/target；已承诺轨迹在 travel/contact 期间保持稳定；弧高、净空、夸张量自适应可用空间。

### 渲染策略（Rendering Strategy）

保留小数帧；Remotion 每帧独立可算；子帧状态留在 motion blur 采样子树内；浏览器 3D 用 Puppeteer 捕获；动画状态与渲染器副作用分离。

### 调优顺序（Tuning Order）

1. 验证接触与边界 → 2. 关键姿态与剪影 → 3. 相位时长与 spacing → 4. 路径与朝向 → 5. squash/stretch/overshoot/settle → 6. overlap 与次动作 → 7. 最后才加 smear/blur/粒子/镜头强调。

## 案例：Clawd 跳跃（stiff vs improved）

作为诊断示例而非固定配方：

**弱版本（机械感）**：4 帧 intro hold + 24 帧直线 travel + 线性水平插值 + 线性垂直插值 + 对称抛物线 + 4 帧 outro hold；无预备、无姿态变化、无 overlap、无冲击响应、无恢复。轨迹到达了平台，但每个可见属性共用一个进度值——表达的是"位移"而非"意图/努力/质量/冲击"。

**强版本（阶段表）**：

| 阶段 | 基准帧数 | 目的 |
|---:|---:|---|
| Intro hold | 4 | 建立起始姿态 |
| Anticipation | 6 | 压缩并揭示意图 |
| Anticipation hold | 2 | 让预备姿态可读 |
| Ascent | 10 | 快速承诺起跳 |
| Hangtime | 20 | 强调顶点与目的地 |
| Descent | 7 | 加速接触 |
| Landing squash | 3 | 显示冲击与重量 |
| Recovery | 5 | 恢复形状并 settle |

额外手段：2 帧蹲起 + ascent 内 4 帧 smear；Quintic Hermite 控制端点速度；弧长重映射保证连续出口速度；顶点微抬 + 刻意 hangtime；速度对齐拉伸；按速度门控的起跳 smear；手臂运动由跳跃相位/位置派生；下降期手臂延迟反转；落地 squash 由来速驱动；自适应净空；承诺前更新输入、承诺后锁定轨迹。

**六条通用教训**：①用语义阶段替换单条进度曲线；②先让 spacing 与姿态承载动作，再加特效；③视觉响应从运动信号与事件派生；④用不对称传达力/重力/思考/材质；⑤选显式承诺点保住交互规则；⑥阈值与振幅按场景缩放，不要硬编码像素。

## 关联

- [[Remotion 无限循环动画模式]]（本原则的代码实例）
- [[聚光灯扫字渲染器 Light Spotlight Render]]
- 来源：vibe-motion/skills 仓库 `disney-animation-rule-skill`（SKILL.md + references/twelve-principles.md + implementation-patterns.md + clawd-jump-case-study.md）
*（内容由AI生成，仅供参考）*
