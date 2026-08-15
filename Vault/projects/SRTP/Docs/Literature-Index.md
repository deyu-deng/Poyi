# Literature Index — 论文与专利统一索引

> 更新时间：2026-07-19

---

## 英语论文 (30篇)

| 序号 | 标题 | 作者 | 年份 | 机构 | 核心痛点 | 核心技术方案 |
|:---:|:---|:---|:---:|:---|:---|:---|
| 1 | A Coordinated Optimization Framework for Energy and Thermal Management in Autonomous Hybrid Electric Vehicles | Zhou G; Wen B; Gao R | 2026 | 大连理工 | 能量与热管理分离忽略耦合经济性受限 | NMPC多目标协同优化框架同时优化油耗SOC电池老化 |
| 2 | Integrated Power and Thermal Management for Enhancing Energy Efficiency and Battery Life in Connected and Automated Electric Vehicles | Li D; Hu Q; Dong H; Song Z | 2025 | 新加坡国立 | 多时间尺度动力-热耦合电池退化严重 | 多时域MPC集成功率与热管理电池降温14%退化降22% |
| 3 | An Integrated Power Energy and Thermal Management Strategy Using Cascaded Control for Off-Road Autonomous Hybrid Vehicles | Sundar A; Ghate A; Zhu Q | 2026 | Clemson | 越野车功率需求瞬态+热环境恶劣单层MPC不够 | 级联控制长时域优化+快速补偿HIL验证电池退化降70% |
| 4 | Battery Health Aware Nonlinear Model Predictive Control of a Parallel Electric-Hydraulic Hybrid Wheel Loader | Haas M; Nazari S | 2026 | UC Davis | 电池老化与能量管理未协同寿命短 | NMPC联合优化能耗+电池退化HIL验证电池退化降31.7% |
| 5 | Dyna Algorithm-Based Reinforcement Learning Energy Management for Fuel Cell Hybrid Engineering Vehicles | Liu H; Yao Y; Li T | 2024 | 吉林大学 | 工况多变下RL收敛慢样本效率低 | Dyna+DQN+GRU工况预测虚拟环境模型燃料经济性95% |
| 6 | Bilevel Predictive Control for HEVs Integrating Energy and Cabin Thermal Comfort | Guo L; Ma B; Gong X | 2024 | 吉林大学/同济 | 能量管理与座舱热需求未协调空调能耗高 | 双层MPC长短时域+PMP优化+热负荷规划油耗降22% |
| 7 | Heat Recovery Characteristics of Three-Heat Source Heat Pump for Electric Construction Machinery | Yao Z; Wang Q; Lin T; Chen Q | 2026 | 华侨大学 | 电动工程机械低温制热不足+余热浪费 | 三热源热泵空气电驱液压余热回收COP提升161% |
| 8 | Mechanistic Insights into Fuzzy-Coordinated Dual-Loop Refrigerant Cooling for EV Thermal Management | Liu Z; Yin L | 2026 | 同济大学 | 双回路热管理中电池与座舱冷量分配不协调 | 模糊协调+LSTM流量分配预测+电阻感知目标自适应电池温降60% |
| 9 | Regenerative Braking-Based Hierarchical MPC Cabin Thermal Management for Battery Life Extension | Zhang Y; Tong L | 2022 | 重庆大学 | 制动回收能量与热管理未耦合电池老化快 | 分层MPC上层速度规划+下层回收能量驱动空调老化降29% |
| 10 | Reinforcement Learning-Based Intelligent Energy Management Architecture for Hybrid Construction Machinery | Zhang W; Wang J; Ma H | 2020 | 吉林大学 | 规则型策略无法适应复杂工况节能潜力受限 | DYNA-Q+虚拟世界模型+马尔可夫链功率转移概率优于规则QL |
| 11 | An Energy-efficient Coordinated Thermal Management for EVs Via Multi-Stage Suction Pressure Feedforward | Pang Y; Liu J; Li K | 2025 | 重庆交大 | 全局优化计算量大实时性差 | 多级吸气压前馈+模糊PI压缩机能耗降25.87% |
| 12 | A MPC-Based Robust HDP Online Energy Management Strategy for Series Hybrid Loaders | IEEE Access | 2024 | IEEE | 串联混动装载机输入扰动下MPC鲁棒性差 | 鲁棒HDP+MPC框架抗扰实时能量管理 |
| 13 | Extending Battery Lifetime for Electric Wheel Loaders with Electric-Hydraulic Hybrid Powertrain | Lin Z; Wang F; Xu B | 2024 | 浙江大学 | 纯电动装载机电池退化快维护成本高 | 电-液混合动力+规则型EMS电池寿命提升15.64% |
| 14 | Collaborative Control of Energy Management and Thermal Management for REEVs Based on LSTM and DDPG | Zhu B; Zhang Y等 | 2026 | 合肥工大 | 低温下动力与热强耦合常规策略难全局优化 | LSTM速度预测+DDPG滚动MPC协同控制成本降13.3%PTC降62.5% |
| 15 | Entropy-augmented DRL with Adaptive Exploration for Integrated Energy and Motor Thermal Management in HEVs | Zhang H; Lan C等 | 2026 | 中北大学/东南大学 | 能量热耦合被忽略稀疏奖励导致过热过放 | 自适应熵正则化SAC深度RL联合优化功率分配+热管理 |
| 16 | Evolutionary Integrated Thermal and Energy Management Strategy Based on RL for 4WD-EVs | Wu C; Peng J | 2025 | 东南大学 | 多电机高频协调下能量热独立优化忽略耦合 | 改进SAC+进化策略联合学习能耗降5.52%热管理降15.94% |
| 17 | Privacy-preserving Integrated Thermal and Energy Management of Multi C-HEVs with Federated RL | Khalatbarisoltani A; Hu XS | 2025 | 重庆大学 | 单车ITEM难泛化到多工况网联隐私问题 | 联邦RL多车协同学习EMS+座舱热管理HIL验证 |
| 18 | Health-Consciousness ITEM of Connected HEVs Using Cooperative Multi-Agent DRL | Khalatbarisoltani A; Han J; Hu XS | 2024 | 重庆大学 | 单智能体无法处理能量热电池健康多目标 | 多智能体DRL+LSTM电池退化降48%座舱恒温 |
| 19 | Exergy-informed Collaborative Control of Refrigerant-Based ITMS for EVs | Gao X; Gao Q | 2026 | 吉林大学 | 直冷系统冷量分配不均+座舱电池热耦合严重 | 双蒸发器+变开度阀+㶲分析协同控制COP提升44.83% |
| 20 | RL-Based Real-Time Intelligent EMS for HEVs in MPC Framework | Yang N; Ruan S等 | 2023 | 北京理工 | RL训练过长+MPC实时性差各自有短板 | LSTM预测+基于模型的RL嵌入MPC滚动优化HIL验证 |
| 21 | Energy Management and Performance Improvement for FCHEV with RL-Based Dual MPC | Yuan S; Hua Q; Sun L | 2025 | -- | 固定权重MPC无法多目标动态平衡 | Q-Learning自适应调双MPC权重氢经济性提升17.8% |
| 22 | Customized EMS for FCEV Based on DRL-MPC Self-Regulation Framework | IEEE TII | 2024 | IEEE | 单一MPC参数无法适应多变工况 | DRL在线自调节MPC超参数实时适应不同驾驶模式 |
| 23 | DRL-Based Health-Conscious EMS for FCHEV in MPC Framework | Energy | 2024 | Energy | MPC权重固定+电池燃料电池健康未考虑 | DRL学习健康意识策略嵌入MPC预测时域 |
| 24 | RL-MPC Framework for Data-driven EMS in Mild HEVs | IFAC | 2025 | IFAC | 传统MPC依赖精确模型鲁棒性差 | 数据驱动RL-MPC框架无需精确物理模型 |
| 25 | A Hybrid Control Strategy Combining RL and MPC-LSTM for Building Energy Management | Energies | 2025 | Energies | RL与MPC各自优缺点未有效融合 | RL提供全局策略+MPC-LSTM局部精细化调节 |
| 26 | Control-Oriented Model for Thermal Energy Management of BEVs | Lokur P; Murgovski N | 2025 | Chalmers/Zeekr | 热管理精确模型计算慢不适合在线控制 | 面向控制的热管理简化模型GT-SUITE验证精度1.54% |
| 27 | Integrated Thermal Management Strategy Using High-Value PER DRL for BEVs | Jia Y等 | 2025 | 吉利/东南大学 | 低温环境电池加热与座舱保温能耗高 | 改进SAC+高价值优先经验回放低温能耗降4-6% |
| 28 | Real-Time Implementable Integrated Energy and Cabin Temperature Management for Battery Life Extension | Energies | 2024 | Energies | 能量座舱温度电池寿命三目标在线协调难 | 实时可执行的多目标协同管理电池寿命显著延长 |
| 29 | AI-driven Low-GWP Thermal Management Strategies: EV and Data Center Convergence | Abbas Z; Xiong S | 2026 | 浙江大学 | 传统热管理缺乏AI自适应低GWP工质应用不足 | AI+数字孪生+多物理场仿真的自适应热优化综述 |
| 30 | Multi-mode Evaluation of a CO₂ Ejector-Based ITMS for EVs | Qin X; Liu H等 | 2026 | 郑州大学 | 传统热泵低温COP低PTC辅助能耗高 | 超临界CO2引射器热泵ITMS -20度COP达2.25 |

---

## 中文论文 (4篇)

| 序号 | 标题 | 作者 | 年份 | 机构 | 核心痛点 | 核心技术方案 |
|:---:|:---|:---|:---:|:---|:---|:---|
| 31 | Consider Battery Electric-Thermal-Depth of Discharge for Parallel PHEV Energy Management | 张康康; 罗慧冉; 解少博等 | 2021 | 长安大学 | 电池老化模型未考虑电-热-放电深度三重耦合 | 电-热-放电深度三重耦合建模+2D-MPC挡位转矩协同优化 |
| 32 | A Real‐time Energy Management Control Strategy of Hybrid Energy System for a Pure Electric Loader | Ma Y; Ye M; Xu X等 | 2024 | 长安大学 | 纯电动装载机电池寿命短功率波动大 | LSTM功率预测+MPC滚动优化+DP求解超级电容削峰 |
| 33 | 基于BP神经网络的复合储能式装载机工况识别及控制器匹配 | 李钊; 林慕义等 | 2020 | 北京信息科技大学 | 装载机工况复杂单一控制器无法全局最优 | BP神经网络工况识别+控制器匹配dSPACE硬在环验证 |
| 34 | Improving Energy Efficiency and Traction Stability in Distributed Electric Wheel Loaders | Energies | 2025 | Energies | 分布式电驱装载机功率分配不当稳定性差 | 优选电机+负载比率策略提升效率与牵引稳定性 |

---

## 中文专利 (13篇)

| 序号 | 标题 | 申请人 | 年份 | 核心痛点 | 核心技术方案 |
|:---:|:---|:---|:---:|:---|:---|
| 35 | 一种电动装载机热管理系统及余热回收控制方法 | 金广林; 黄腾君; 陈方明等 | 2025 | 电动装载机余热浪费+冬季电池加热能耗高 | 多回路耦合设计+三通阀切换余热回收+精准温控 |
| 36 | 电动装载机热管理系统及其方法 | 薛伟; 刘端旭; 卢绪兵 | 2026 | 余热浪费+电池加热能耗高+PTC依赖 | PCM储热模块回收电机电控液压低温余热替代PTC |
| 37 | 一种新型电动轮式装载机的能量回收与管理系统 | 罗少煊; 丁腾晖; 孙乃涛等 | 2026 | 制动动能+液压势能分别浪费 | 多源能量回收+能量品质分级回收+复合电源智能分配 |
| 38 | 工程机械用集成耦合采暖系统及电动装载机 | 付江华; 黄彬等 | 2025 | 中联重科 | 电池加热驾驶室采暖能耗高回路独立浪费 | 电池-暖风-电驱三回路集成耦合+截止阀切换共享热源 |
| 39 | 一种纯电工程机械热管理系统 | 李宏涛; 周道武等 | 2023 | 博雷顿科技 | 纯电工程机械散热回路独立效率低 | 双水循环+液压油循环回路集成PTC加热与余热利用 |
| 40 | 基于四元换热器的余热利用管理系统及管理方法 | 张锐; 黄文雪等 | 2024 | 徐工工程机械研究院 | 液压电驱余热未利用座舱采暖能耗高 | 四元换热器回收液压+电驱余热供座舱采暖节能 |
| 41 | 作业机械热管理系统及其控制方法作业机械 | 张进; 谢文尚等 | 2024 | 三一汽车起重机械 | 电池液压座舱热管理独立能耗高 | 热泵空调+电池+液压四换热腔集成余热互用 |
| 42 | 一种纯电驱动挖掘机及其整车热管理系统 | 王湧; 付胜杰等 | 2023 | 华侨大学 | 电驱液压油电池独立散热热耦合未利用 | 电驱+液压油+电池热管理集成温感反馈协同控制 |
| 43 | 车辆的热管理系统和挖掘机 | 张世友; 袁野等 | 2022 | 中联重科土方机械 | 电池低温加热耗能大液压油余热浪费 | 电池换热回路+液压油散热回路+供热换热器余热利用 |
| 44 | 一种混合动力工程机械的集成式热管理系统及车辆 | 朱金灿; 王亚楠等 | 2025 | 山东大学 | 增程器电池传动空调四系统热管理独立 | 四子系统耦合+余热互转移延长持续工作时间 |
| 45 | 一种纯电动冷藏车多元集成热管理系统及调控方法 | 梁坤峰; 李硕鹏等 | 2025 | -- | 乘员舱电池冷藏箱三回路独立能耗高 | 三合一液冷+动态优先级+余热回收+电磁阀回路切换 |
| 46 | 一种电驱动系统驱动方法及电动装载机 | 王艺 | 2025 | -- | 传统集中驱动效率低散热难 | 电驱动系统集成化设计适配电动装载机 |
| 47 | 一种应用电液复合缸的电动装载机分布式液压系统 | 吴狄坚 | 2025 | -- | 集中液压系统能耗高热量大 | 电液复合缸分布式液压减少液压回路发热量 |

---

## 统计总结

| 类型 | 数量 | 序号范围 |
|:---|:---:|:---|
| 英语论文 | 30 | 1-30 |
| 中文论文 | 4 | 31-34 |
| 中文专利 | 13 | 35-47 |
| **总计** | **47** | -- |

---

## 专利核心机构统计

| 机构类型               | 专利数量 |
| ------------------ | ---- |
| 企业（博雷顿、徐工、三一、中联重科） | 7    |
| 高校（华侨大学、山东大学）      | 3    |
| 其他                 | 3    |

---

_更新时间：2026-07-19_
