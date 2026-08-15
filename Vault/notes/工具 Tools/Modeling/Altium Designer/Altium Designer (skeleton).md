---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_dc3e63c1869f11f18766525400f8a581
    ReservedCode1: T6tQuZMnpQCWn+JWjfmFZmqR+ofU8QGZb5+uBuhP4iWRh1HUiAxcmBLQ6INnisKTTtqKKPvR9S6aVLMak/JIJCLErvu6BGYUFs+1PGbZCRviHMHWM3zNVhtM3m/2+f3iOAEcauKg1jdITakwMcvdxQ/dDA7SVC+w/hQor66vN1iRbRZs9QqPu4oJMqk=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_dc3e63c1869f11f18766525400f8a581
    ReservedCode2: T6tQuZMnpQCWn+JWjfmFZmqR+ofU8QGZb5+uBuhP4iWRh1HUiAxcmBLQ6INnisKTTtqKKPvR9S6aVLMak/JIJCLErvu6BGYUFs+1PGbZCRviHMHWM3zNVhtM3m/2+f3iOAEcauKg1jdITakwMcvdxQ/dDA7SVC+w/hQor66vN1iRbRZs9QqPu4oJMqk=
---

# Altium Designer — Skeleton

## ch01 工程管理与环境配置

### 1.1 软件安装与激活

略（版本迭代频繁，以官方文档为准）。

### 1.2 界面总览

- **菜单栏**：File / Edit / View / Project / Place / Design / Tools / Route / Reports / Window / Help
- **工作区面板**：Projects（左侧）、Properties（右侧）、Messages（底部）
- **视图操作**：右键拖拽平移、Ctrl+滚轮缩放、Ctrl+M 测量距离、Shift+S 单层显示

### 1.3 工程文件类型

| 扩展名 | 类型 | 说明 |
|--------|------|------|
| `.PrjPcb` | PCB Project | 工程文件，组织所有设计文档 |
| `.SchDoc` | Schematic | 原理图页面 |
| `.PcbDoc` | PCB | PCB 设计文件 |
| `.SchLib` | Schematic Library | 原理图符号库 |
| `.PcbLib` | PCB Library | PCB 封装库 |
| `.IntLib` | Integrated Library | 集成库（SchLib + PcbLib 编译产物） |
| `.PrjPcbStructure` | Structure | 工程结构快照 |
| `.OutJob` | Output Job | 输出任务配置 |

### 1.4 工程创建标准流程

1. File → New → Project → PCB Project
2. 右键工程 → Add New to Project → Schematic
3. 右键工程 → Add New to Project → PCB
4. 保存工程（建议按版本迭代命名：`ProjectName_v1.0.PrjPcb`）

### 1.5 System Preferences 关键设置

- **System → General → Localization**：Use localized resources（中文界面勾选）
- **Schematic → General → Auto-Junction**：启用自动节点（建议开启）
- **Schematic → Compiler**：设置错误/警告级别（默认即可）
- **PCB Editor → General → Display**：DirectX 渲染（性能良好的机器开启）
- **PCB Editor → Interactive Routing**：设置走线模式、冲突处理策略

### 1.6 快捷键速查

| 快捷键 | 功能 | 环境 |
|--------|------|------|
| G | 切换网格精度 | Schematic / PCB |
| Q | 英制/公制切换 | Schematic / PCB |
| Space | 旋转元件（90°） | Schematic / PCB |
| X | 水平翻转 | Schematic |
| Y | 垂直翻转 | Schematic |
| Ctrl+W | 放置导线 | Schematic |
| P→T | 交互式布线 | PCB |
| T→E | 泪滴处理 | PCB |
| Shift+S | 单层显示 | PCB |
| 3 | 3D 视图 | PCB |
| 2 | 2D 视图 | PCB |

### 1.7 单位与网格

- **英制 (mil)**：传统 PCB 设计标准，1 mil = 0.0254 mm
- **公制 (mm)**：现代设计推荐，按 Q 切换
- **网格设置**：Schematic 常用 100 mil / 50 mil；PCB 布局常用 25 mil / 5 mil
- **电气网格（Snap）**：Schematic 中建议设为 Grid 的 1/2 ~ 1/4

---

## ch02 原理图设计基础

### 2.1 原理图设计流程

```
创建原理图 → 加载库 → 放置元件 → 布局对齐 → 连线 → 标注 → ERC检查 → 网络表导出
```

### 2.2 元件操作

#### 放置元件
- **从库放置**：右侧 Components 面板 → 搜索元件 → 拖放或双击放置
- **Place → Part**（快捷键 P→P）：手动打开库对话框
- **旋转**：Space（90°）、X（水平翻转）、Y（垂直翻转）

#### 属性编辑
- 双击元件 → Properties 面板
- **Designator**：位号（R1, C1, U1...）
- **Comment**：元件值 / 型号（10K, 100nF, STM32F103...）
- **Footprint**：关联 PCB 封装（0805_N, SOT-23, QFP-48...）

#### 批量操作
- Shift+左键多选 → 右键 → Find Similar Objects → 批量修改属性
- 全局编辑：Properties 面板中修改后点击其他区域即生效

### 2.3 导线与网络

#### 四种连接方式

| 方式 | 工具 | 场景 |
|------|------|------|
| 导线 (Wire) | Ctrl+W 或 Place→Wire | 直接电气连接 |
| 网络标号 (Net Label) | P→N | 同一原理图页内同名网络自动连通 |
| 端口 (Port) | P→R | 多页原理图间跨页连接（配合 Sheet Entry） |
| 电源端口 (Power Port) | P→O | VCC / GND / +5V 等全局网络 |

#### 重要规则
- 导线与网络标号必须同名才算连通（不同于某些软件 Wire 即网络）
- 不同页的 Net Label 不连通，必须用 Port
- 所有 GND 网络建议统一使用 Power Port（全局有效）
- 导线交叉自动生成节点（Junction），T 形连接也自动加节点
- 十字交叉无节点表示不连通

### 2.4 总线与总线入口

- **总线 (Bus)**：Place → Bus（P→B），命名格式 `NAME[7..0]`
- **总线入口 (Bus Entry)**：Place → Bus Entry（P→U）
- **网络标号**：`DATA0`, `DATA1`, ... `DATA7` 分别与总线 `DATA[7..0]` 对应
- 总线本身不传递电气连接，仅作视觉分组

### 2.5 常用原理图规范

- 信号流从左到右，电源从上方来
- 原理图尺寸用 A4 / A3 标准图纸
- 元件间距 ≥ 100 mil（2.54 mm）
- 引脚间距 100 mil（标准 DIP 间距）
- 用 Net Label 代替长距离飞线，保持图纸整洁
- 电源去耦电容贴近 IC 放置（原理图层面标注即可）

---

## ch03 原理图进阶

### 3.1 多页原理图设计

#### 层次化 vs 扁平化

| 方式 | 适用场景 | 连接方式 |
|------|----------|----------|
| 扁平式 | 简单项目（≤3 页） | Port 直连 |
| 层次式 (Hierarchical) | 中大型项目 | Sheet Symbol + Sheet Entry |

#### 层次化设计步骤
1. 新建顶层原理图（Top Sheet）
2. Place → Sheet Symbol（P→S），命名（如 `Power_Supply`, `MCU_Core`）
3. 右键 Sheet Symbol → Sheet Symbol Actions → Create Sheet from Sheet Symbol
4. 在子原理图中用 Port（P→R）引出对外接口
5. 在 Sheet Symbol 中 Place → Add Sheet Entry（P→A）连线

### 3.2 标注（Annotation）

#### 手动标注
双击元件修改 Designator（R1, C3 等）

#### 自动标注
Tools → Annotation → Annotate Schematics
- **Order of Processing**：Across then Down / Down then Across
- **Start Index**：通常从 1 开始
- 建议每页独立编号（如 1xx 第 1 页、2xx 第 2 页）

#### 静默标注（Annotate Quietly）
不弹出对话框，直接按默认规则标注

#### 复位标注（Reset Designators）
将所有位号改为 `R?`, `C?` 等，常用于项目收尾阶段重标

### 3.3 ERC（电气规则检查）

Projects 面板右键工程 → Compile PCB Project

#### 常见 ERC 错误

| 错误类型 | 含义 | 处理 |
|----------|------|------|
| Net with no driving source | 输入引脚悬空 | 检查是否遗漏连接 |
| Duplicate Part Designators | 位号重复 | 重新标注 |
| Unconnected Pin | 引脚未连接 | 检查是否故意（加 No ERC 标记） |
| Floating Power Object | 电源符号孤岛 | 正确是全局网络，通常可忽略 |
| Nets with only one pin | 单引脚网络 | 通常是标号错误 |

#### No ERC 标记
Place → Directives → No ERC（P→V→N），用于抑制已确认无害的警告

### 3.4 编译与导航

- **Navigate** 面板：显示工程编译后的元件/网络/总线的层次结构
- 点击网络名可高亮所有该网络的引脚
- Ctrl+点击 Port / Sheet Entry 可跳转到对应页面

### 3.5 模板与图纸

- Design → Document Options → Template：选择或自定义图纸模板
- 右键 Sheet → Find Similar Objects：批量修改多页图纸属性
- 建议使用公司标准模板（含标题栏、版本号、日期、作者）

---

## ch04 PCB 设计基础

### 4.1 原理图到 PCB 的同步

#### 正向同步（Schematic → PCB）
Design → Update PCB Document（D→U），弹出 ECO 对话框：
- **Add Components**：新元件及其封装
- **Add Nets**：网络连接
- **Add Rooms**：按原理图页分组区域

执行后元件散落在 PCB 板框外，下一步进入布局。

#### 反向同步（PCB → Schematic）
Design → Update Schematics：PCB 改名/重标号后同步回原理图。

### 4.2 板框与层叠

#### 板框定义
- **Keep-Out Layer**（传统方式，AD17 前）：画闭合路径作为禁止布线区
- **Board Shape**（AD17+）：Design → Board Shape → Define from selected objects
- 选中所画闭合路径 → Design → Board Shape → Define from selected objects
- **视图**：View → Board Planning Mode（1 键）切换板框编辑模式

#### 层叠设置（Layer Stack Manager）
Design → Layer Stack Manager（D→K）
- **顶层 / 底层**（Top / Bottom Layer）：信号层
- **中间层**（Mid-Layer 1~N）：多层板内层
- **内电层**（Plane）：GND / Power 专用负片层
- **丝印层**（Top / Bottom Overlay）：元件标注
- **阻焊层**（Top / Bottom Solder Mask）：开窗用于焊接
- **锡膏层**（Top / Bottom Paste Mask）：钢网开孔

### 4.3 元件布局

#### 布局原则
1. **功能分区**：数字 / 模拟 / 电源 / 射频分区，不交叉
2. **信号流向**：从左到右（输入→处理→输出）
3. **去耦电容**：紧贴 IC 电源引脚，越近越好（< 5 mm）
4. **晶振**：紧贴 MCU 时钟引脚，走线等长且包地
5. **接插件**：放板边，考虑安装方向

#### 布局工具
- **对齐**：A→L（左对齐）、A→R（右对齐）、A→T（顶对齐）
- **等距分布**：A→D（水平等距）、A→S（垂直等距）
- **ROOM**：同步时生成的区域框，可整体移动
- **Component Placement**：Tools → Component Placement → Arrange within Room

### 4.4 基础布线

#### 交互式布线 (Interactive Routing)
- 入口：Route → Interactive Routing（P→T）或 Ctrl+W
- **走线模式**：Shift+R 切换（忽略障碍 / 推挤 / 环绕 / 停止）
- **拐角模式**：Shift+Space 切换（45° / 90° / 任意角度 / 圆弧）
- **线宽**：Tab 键调出属性面板，切换信号后自动匹配对应规则

#### 过孔 (Via)
- 布线时按 `*`（数字键盘）或 P→V 放置
- 按 L 切换起止层（单层切换）
- **层对**：`*` 默认在 Top 和 Bottom 之间切换，多层板需设置 Drill Pairs
- 按 2 / 3 切换 2D / 3D 视图

#### 覆铜 (Polygon Pour)
- Place → Polygon Pour（P→G）
- 接地覆铜连接至 GND 网络
- 覆铜属性：Pour Over All Same Net Objects / Don't Pour Over Same Net
- 右键覆铜 → Polygon Actions → Repour All 重铺所有覆铜

### 4.5 测量与统计
- Reports → Measure Distance（Ctrl+M）：测量距离
- Reports → Board Information：板级信息统计（焊盘数、过孔数、DRC 状态等）

---

## ch05 库与元件管理

### 5.1 库类型对比

| 库类型 | 扩展名 | 内容 | 特点 |
|--------|--------|------|------|
| 原理图库 | `.SchLib` | 符号 (Symbol) | 独立维护，配合 PcbLib 使用 |
| PCB 封装库 | `.PcbLib` | 封装 (Footprint) | 独立维护，配合 SchLib 使用 |
| 集成库 | `.IntLib` | SchLib + PcbLib 编译产物 | 只读，便于分发，不可编辑 |
| 数据库库 (DbLib) | `.DbLib` | 数据库链接 | 企业级元件管理 |

**推荐工作流**：SchLib + PcbLib 独立维护，编译为 IntLib 供项目使用。

### 5.2 原理图符号创建

#### 创建流程
1. File → New → Library → Schematic Library
2. 绘制元件体（Place → Rectangle / Line / Arc）
3. 放置引脚（Place → Pin，P→P）
4. 设置属性：Designator、Display Name、Electrical Type、Pin Length
5. 添加元件属性（双击空白处 → Parameters）：Value、Footprint、Datasheet URL

#### 引脚电气类型

| 类型 | 含义 | 典型用法 |
|------|------|----------|
| Input | 输入 | 时钟、使能引脚 |
| Output | 输出 | 数据输出 |
| I/O (Bidirectional) | 双向 | 数据总线引脚 |
| Passive | 无源 | 电阻、电容等无源元件引脚 |
| Power | 电源 | VCC、GND |

**注意**：Power 类型引脚在原理图中是全局隐藏网络（VCC / GND），无 Power 属性的引脚即使标为 VCC 也不会自动连通。

### 5.3 PCB 封装创建

#### 创建流程
1. File → New → Library → PCB Library
2. PCB Library 面板 → 右键 → Component Wizard（封装向导）
3. 选择封装类型（DIP / SOP / QFP / BGA 等）
4. 输入尺寸参数（焊盘尺寸、间距、本体轮廓）
5. 放置 1 号引脚指示标记

#### 手工创建（精度控制）
1. 先画丝印轮廓（Top Overlay 层，P→L）
2. 放置焊盘（P→P），设置尺寸和钻孔
3. 放置 3D 体（可选）：Place → 3D Body（P→B）

#### 关键规则
- **1 号引脚标记**：丝印小圆点或方形焊盘
- **参考点 (Reference Point)**：Edit → Set Reference → Pin 1（以 1 脚为原点）
- **焊盘编号必须与符号引脚编号一致**

### 5.4 查找与加载库

- **Components 面板**：右侧面板搜索元件，支持通配符 `*`
- **Manufacturer Part Search**：搜索厂商元件（需登录 AD 账号）
- **安装库**：Components 面板 → 右上角齿轮 → File-based Libraries Preferences → Install

### 5.5 常用标准封装速查

| 封装名 | 类型 | 典型间距 |
|--------|------|----------|
| 0805 | SMD 贴片 | 1.27 mm |
| 0603 | SMD 贴片 | 0.80 mm |
| SOT-23 | SMD 三极管/MOSFET | 1.90 mm |
| SOP-8 | SMD 宽体 IC | 1.27 mm |
| QFP-48 | SMD 四边引脚 | 0.50 mm |
| DIP-8 | 通孔 | 2.54 mm |
| TO-220 | 通孔功率管 | 2.54 mm |
| SMA / SMB / SMC | SMD 二极管 | 逐渐增大 |

---

## ch06 设计规则与 DRC

### 6.1 规则体系概览

Design → Rules（D→R）打开规则编辑器。规则由 **条件（Where）** 和 **约束（Constraint）** 组成。

#### 10 大类规则

| 类别 | 核心规则 | 用途 |
|------|----------|------|
| Electrical | Clearance, Short-Circuit, Un-Routed Net | 电气约束 |
| Routing | Width, Routing Topology, Routing Layers | 布线约束 |
| SMT | SMD To Corner, SMD To Plane, SMD Neck-Down | SMD 工艺约束 |
| Mask | Solder Mask Expansion, Paste Mask Expansion | 阻焊钢网约束 |
| Plane | Power Plane Connect Style, Thermal Relief | 内电层约束 |
| Testpoint | Testpoint Style, Testpoint Usage | 测试点约束 |
| Manufacturing | Hole Size, Minimum Annular Ring, Silk To Solder Mask | 制造可行性 |
| High Speed | Length, Matched Lengths, Stub Length | 高速信号 |
| Placement | Component Clearance, Height, Room Definition | 布局约束 |
| Signal Integrity | Overshoot / Undershoot, Impedance | 信号完整性 |

### 6.2 基础规则配置

#### Clearance（间距）
- **默认值**：0.254 mm（10 mil），普通 2 层板足够
- **高密度板**：0.15 mm（6 mil），取决于工厂能力
- **高压电路**：≥ 1 mm，按 IPC-2221 查表

#### Width（线宽）
- 默认信号线：0.254 mm（10 mil）
- 电源线（大电流）：1 mm 起，按 1 oz 铜厚 1 mm ≈ 2 A 估算
- 差分对 / 阻抗控制线：按阻抗计算器确定
- **设置不同网络的线宽**：展开 Routing → Width → 右键 New Rule → 指定 Net（如 VCC_5V）

#### Routing Layers
- 2 层板：Top（Horizontal 倾向）、Bottom（Vertical 倾向，不做强制）
- 4 层板：Top/Bottom 信号 + Inner 1 GND + Inner 2 Power

### 6.3 网络类（Net Class）

Design → Classes → Net Classes
- **用途**：将同类型网络归为一类，统一应用规则
- 例：`Power_Nets`（VCC_5V, VCC_3V3, VCC_1V8）
- 创建后，在 Width 规则中设置 `InNetClass('Power_Nets')` 即可批量约束

### 6.4 Room 规则

- 同步原理图时自动生成 Room（按 Schematic Sheet 分区）
- Room 内可设置局部规则（如某区域线宽更细、间距更小）
- 常用于 BGA / 高密度区域局部放宽

### 6.5 DRC 运行与审查

Tools → Design Rule Check（T→D）
- **Run Design Rule Check**：执行全板检查
- **DRC 报告**：列出所有违规项（Rule / Violation / Location）
- 双击违规项跳转到 PCB 对应位置
- 绿色 = 正常，白色 / 高亮 = 违规

#### DRC 通过标准
- 0 error、0 warning（至少 0 error，warning 视情况评估）
- Un-Routed Net 必须为 0
- Clearance / Width / Hole Size 必须为 0

---

## ch07 高级布局与布线

### 7.1 差分对

#### 差分信号原理
一对信号线，幅度相等、相位相反。抗共模干扰，用于 USB、HDMI、LVDS、以太网。

#### AD 差分对设置
1. Place → Differential Pair（P→I）在原理图中标记 `_P` 和 `_N` 后缀
2. PCB 面板 → Differential Pairs Editor → 确认差分对
3. 路由时 P→T，AD 自动将两条线一起走（保持等距、同层切换）
4. 规则约束：设置 Differential Pairs Routing 规则（线宽、间距、最大/最小长度差）

#### 关键参数
- **差分阻抗**：USB 2.0 90 Ω，USB 3.0 90 Ω，HDMI 100 Ω，LVDS 100 Ω
- **长度匹配**：对内两线长度差 < 5 mil（高速串行）
- **间距保持**：全程等距，换层时过孔对称放置

### 7.2 等长绕线（Length Tuning）

#### 适用场景
- DDR 数据总线（同组等长）
- 并行总线（地址线 / 数据线等长）
- 差分对两组间等长（如 HDMI Clock 和 Data 通道）

#### 操作步骤
1. Route → Interactive Length Tuning（P→R）或 Shift+A
2. 选择目标网络，Tab 设置绕线形状（蛇形 / 之字形 / 梯形）
3. 绕线时实时显示当前长度 / 目标长度
4. 目标长度通过 Length 规则或 Matched Lengths 规则自动读取

#### 绕线设置

| 参数 | 建议值 | 说明 |
|------|--------|------|
| Gap | 3× 线宽 | 蛇形线间距 |
| Amplitude | 3~5× 线宽 | 振幅 |
| Miter | 45° / Arc | 拐角风格 |

### 7.3 阻抗控制

#### 常见阻抗值

| 接口 | 单端阻抗 | 差分阻抗 |
|------|----------|----------|
| USB 2.0 | — | 90 Ω |
| HDMI | — | 100 Ω |
| DDR3 | 50 Ω | 100 Ω |
| 50 Ω 射频 | 50 Ω | — |

#### 阻抗影响因素
微带线：线宽 W、介质厚度 H、铜厚 T、介电常数 εr

阻抗计算使用层叠计算器（Si9000 / AD 自带 Layer Stack 中 Impedance 标签页），确定线宽后写入 Width 规则。

### 7.4 电源与地设计

#### 电源层分割
- 多层板：独立 Power Plane（内电层），通过抗电桥连接不同电压域
- 2 层板：用宽覆铜代替平面（VCC 和 GND 各占一层大面积覆铜）

#### 去耦电容布置
- 每个 IC 电源引脚 1 个 100 nF 陶瓷电容
- 每块 PCB 至少 1 个 10 μF 钽电容 / 电解电容（大容量低频滤波）
- 电容到引脚距离 < 5 mm，走线先过电容再到引脚

#### 回流路径
- 高速信号下方必须有完整地平面（信号回流最短路径原则）
- 地平面被开槽/过孔群打断时需用 Stitching Via 桥接

### 7.5 泪滴与禁布线

- **泪滴 (Teardrops)**：Tools → Teardrops（T→E），增强焊盘到走线的机械强度和电气可靠性
- **禁布线 (Keepout)**：Place → Keepout → Track/Region，避免特定区域走线/覆铜
- **Cutout**：在 Polygon Pour 中挖空区域（比如天线下方）

---

## ch08 输出文件与生产

### 8.1 输出文件类型总览

| 文件类型 | 用途 | 格式 |
|----------|------|------|
| Gerber | PCB 制造 | RS-274X（每层 1 文件） |
| NC Drill | 钻孔数据 | Excellon 格式 |
| BOM | 物料清单 | Excel / CSV / PDF |
| Pick and Place | 贴片机坐标 | CSV / TXT |
| Assembly Drawing | 装配图 | PDF |
| Schematic PDF | 原理图归档 | PDF |
| 3D STEP | 结构验证 | STEP |
| ODB++ | 制造数据包（可选） | 专用格式 |

### 8.2 Output Job 文件

File → New → Output Job File（.OutJob）
- **优势**：一键输出所有制造文件，可复用配置
- **结构**：左侧按输出类型分组、右侧配置输出参数

#### 典型 OutJob 配置

```
[Documentation Outputs]
  - Schematic Prints → PDF
  - PCB Prints → Assembly Drawing PDF

[Fabrication Outputs]
  - Gerber Files → RS-274X, inches, 2:4
  - NC Drill Files → Excellon, inches, 2:4

[Assembly Outputs]
  - Pick and Place → CSV
  - BOM → ActiveBOM → Excel

[Export Outputs]
  - STEP 3D → Board only
```

### 8.3 Gerber 文件生成

#### 配置要点
1. File → Fabrication Outputs → Gerber Files
2. **General 标签**：Units = Inches，Format = 2:4（0.0001" 精度）
3. **Layers 标签**：勾选所有使用的层 → Plot Layers（Used On）
4. **镜像层**：全部不勾选（除非特定工艺要求）
5. **Include unconnected mid-layer pads**：不勾选
6. **Apertures**：Embedded apertures (RS-274X)

#### 标准 Gerber 层对应

| Gerber 文件后缀 | 层 |
|----------------|-----|
| `.GTL` | Top Layer |
| `.GBL` | Bottom Layer |
| `.GTO` | Top Overlay (Silkscreen) |
| `.GBO` | Bottom Overlay |
| `.GTS` | Top Solder Mask |
| `.GBS` | Bottom Solder Mask |
| `.GTP` | Top Paste Mask |
| `.GBP` | Bottom Paste Mask |
| `.G1` ~ `.Gxx` | Mid Layers / Planes |
| `.GKO` | Keep-Out Layer |
| `.GM1` ~ `.GMx` | Mechanical Layers |

### 8.4 NC Drill 钻孔文件

File → Fabrication Outputs → NC Drill Files
- 格式：Excellon
- 单位与精度同 Gerber（Inches, 2:4）
- **Suppress leading zeros**（前导零抑制）
- **Coordinate Positions**：Absolute origin

#### 生成后检查
- 用 Gerber Viewer（ViewMate / Gerbv）打开所有层叠加检查
- 确认钻孔与焊盘中心对齐
- 确认无缺失层文件

### 8.5 BOM 输出

Reports → Bill of Materials
- 模板：选择 BOM 模板（按公司标准）
- 按 Comment / Footprint 分组
- 导出为 Excel（推荐）或 CSV

#### BOM 应包含
Designator, Comment, Footprint, Quantity, Manufacturer, MPN (Manufacturer Part Number), Supplier, Supplier PN

### 8.6 发板前 Checklist

- □ DRC 0 error
- □ 所有网络的连接完整（Un-Routed Net = 0）
- □ 丝印不重叠、不盖焊盘（Silk to Solder Mask ≥ 0.1 mm）
- □ 板框在 Keep-Out 层 / Mechanical 1 层，闭合
- □ Mark 点放置（贴片必备）
- □ Gerber 用 Gerber Viewer 逐层检查
- □ NC Drill 与 Gerber 叠加对齐
- □ 工艺要求注明（板厚、铜厚、阻焊颜色、丝印颜色、表面处理）
*（内容由AI生成，仅供参考）*
