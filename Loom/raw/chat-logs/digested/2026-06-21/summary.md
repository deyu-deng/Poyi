# 对话摘要 2026-06-21

## 概览
- 总会话数: 2
- 总消息数: 104
- 来源代理: marvis

## 各代理会话数
- **marvis**: 2 会话, 104 消息

## 会话明细
- [marvis] Research (3 msgs, 用户 2) — `conv_19edde268d0_e7f214afdf4b`
  - 线索: AIzne
- [marvis] Robot (101 msgs, 用户 40) — `conv_19ee95f9f65_5be3ce401c3f`
  - 线索: Robot

## AI 语义摘要

### 今日对话主题概括

DeskBot 桌面 AI 机器人设计立项 + 首形科技(Origin F1)调研与职业路线规划 + SRTP 启动三步法

### 关键决策

| # | 决策 | 影响范围 |
|---|------|---------|
| 1 | DeskBot 桌面 AI 机器人立项 | DeskBot 定位：一拳大小(~18cm)、方正派几何体+3.5寸屏幕脸(矢量动态表情)、5 舵机单臂+平行夹爪(实用型~200g)。大脑先跑 Mac（后续换 |
| 2 | 首形科技职业目标与四年路线 | 以首形科技(AheadForm,杭州)为职业目标：机械工程师岗(本科+SolidWorks+3D打印)最现实；用户大一车辆工程已会 SolidWorks。规划大 |
| 3 | SRTP 启动三步法 | SRTP 启动：① 本周必做（回复师姐确认实干模式、问清平台/数据/台架、约导师）；② 与 AI 并行（文献调研、吃透物理模型、搭仿真骨架）；③ 全速（RL-M |

### 重要知识点

- **首形科技 Origin F1**（首形科技 Origin F1）：Origin F1：2026.6 预售、9 月首批交付，网传 30-60 万；200+ 微表情控制节点、预判式共情(提前840ms)、自监督照镜子学习；创始人胡宇航(哥大博士,U航)；蚂蚁/小米投资。算法岗硕士起、机械岗本科。
- **DeskBot 开源复用清单**（DeskBot 开源复用清单）：机械臂 MEArm(3D打印¥50)/uArm-Swift(5轴)；表情 RobotFace(Pygame状态机)；唤醒 Porcupine；识别 Vosk(离线中文)；视觉 YOLOv5-N+grasp_detection；手眼标定 OpenCV 官方脚本。
- **DeskBot 软件架构**（DeskBot 软件架构）：模块独立+编排器统一调度：语音(唤醒+VAD) / 视觉(YOLO+Depth) / 表情(矢量动画) / 任务编排器 / 舵机控制(PCA9685) / 手眼标定(OpenCV)。屏幕感知走 Mac 截屏 Agent；插嘴用规则+语义混合门控。

### 用户偏好

- 机器人温度感取向：理想是拟人化(C)但务实先选极简几何(B)；要求有温度、实用优先、可语音操控、能看屏幕并适时插嘴。
- 称呼：AI 称用户为「德彧」。

---
*本日摘要由 mac 端 aggregate_mac 流水线语义消化生成（decisions/knowledge/preferences.json 同源）*