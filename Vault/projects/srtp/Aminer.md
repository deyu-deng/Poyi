第一轮
Now I have all the data needed. Let me compile the comprehensive analysis.

---

# 📋 文献重叠分析报告

## 项目描述逐行拆解

将项目描述拆解为以下 **10个核心技术维度**，用于逐条比对：

| 编号 | 技术维度 | 项目描述原文 |
|------|----------|-------------|
| D1 | 电动装载机平台 | "电动装载机在循环作业中" |
| D2 | 能-热强耦合 | "能量与热管理强耦合、响应滞后" |
| D3 | 并联多源能量架构 | "设计并联多源能量架构" |
| D4 | 双回路热管理系统 | "双回路热管理系统" |
| D5 | 耦合仿真模型 | "建立耦合仿真模型" |
| D6 | RL-MPC协同算法 | "融合强化学习与模型预测控制的智能协同算法" |
| D7 | 工况预测 | "工况预测" |
| D8 | 功率分配 | "功率分配" |
| D9 | 制动能量回收 | "制动能量回收" |
| D10 | 台架测试/实车验证 | "快速原型开发、台架测试与实车改装，完成全链条技术验证" |

---

## 📊 论文重叠分析表

### 论文 1

| 字段 | 内容 |
|------|------|
| **标题** | Extending Battery Lifetime for Electric Wheel Loaders with Electric-Hydraulic Hybrid Powertrain |
| **作者** | Zichang Lin, Feng Wang, Haoxiang Zhang, Bing Xu (浙江大学) |
| **年份** | 2024 |
| **期刊** | Energy |
| **引用数** | 18 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/63056a7090e50fcafdf6a53c) |
| **✅ 重叠部分** | D1 电动装载机平台 ✅; D3 并联多源能量架构（并联电-液混合动力）✅; D5 仿真模型✅; 循环作业工况分析✅; 能量管理策略✅ |
| **❌ 未覆盖部分** | D2 能-热耦合 ❌; D4 双回路热管理 ❌; D6 RL-MPC ❌; D7 工况预测 ❌; D9 制动能量回收（仅涉及制动捕获功率，非专门回收算法）❌; D10 台架/实车验证 ❌ |

### 论文 2

| 字段 | 内容 |
|------|------|
| **标题** | A Real‐time Energy Management Control Strategy of Hybrid Energy System for a Pure Electric Loader |
| **作者** | Yuchuan Ma, Min Ye, Xinxin Xu, Chenguang Wu, Yan Li, Honghai Liu (长安大学) |
| **年份** | 2024 |
| **期刊** | International Journal of Circuit Theory and Applications |
| **引用数** | 2 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/65cf7f0a939a5f4082c6917c) |
| **✅ 重叠部分** | D1 纯电动装载机平台 ✅; D6 MPC能量管理 ✅（部分）; D7 工况预测（LSTM神经网络预测功率）✅; D8 功率分配（混合能源电池/超级电容）✅; D5 仿真验证✅; 循环作业工况分析✅ |
| **❌ 未覆盖部分** | D2 能-热耦合 ❌; D4 双回路热管理 ❌; D6 RL部分 ❌（仅MPC无强化学习）; D9 制动能量回收 ❌; D10 台架/实车验证 ❌ |

### 论文 3

| 字段 | 内容 |
|------|------|
| **标题** | Battery Health Aware Nonlinear Model Predictive Control of a Parallel Electric-Hydraulic Hybrid Wheel Loader |
| **作者** | Meridian Haas, Shima Nazari (UC Davis) |
| **年份** | 2026 |
| **期刊** | Energies |
| **引用数** | 新发表暂无 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/69b434469be8eb7c4beb911d) |
| **✅ 重叠部分** | D1 电动装载机平台 ✅; D3 并联电-液混合架构 ✅; D6 NMPC能量管理 ✅（部分）; D8 功率分配（电/液子系统功率比优化）✅; D10 HiL台架测试 ✅; D5 仿真模型✅ |
| **❌ 未覆盖部分** | D2 能-热耦合 ❌; D4 双回路热管理 ❌; D6 RL部分 ❌; D7 工况预测（使用预览信息但非专门预测算法）⚠️部分; D9 制动能量回收 ❌; 实车验证 ❌ |

### 论文 4

| 字段 | 内容 |
|------|------|
| **标题** | Dyna Algorithm-Based Reinforcement Learning Energy Management for Fuel Cell Hybrid Engineering Vehicles |
| **作者** | Huiying Liu, Yongming Yao, Tianyu Li 等 (吉林大学) |
| **年份** | 2024 |
| **期刊** | Journal of Energy Storage |
| **引用数** | 4 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/666a94fe01d2a3fbfc1c510c) |
| **✅ 重叠部分** | D1 工程车辆/装载机（关键词含Loader）✅; D6 强化学习能量管理 ✅; D7 工况预测（GRU神经网络预测模型）✅; D8 功率分配（燃料电池/电池混合）✅; D10 HiL硬件在环测试 ✅; D5 仿真✅ |
| **❌ 未覆盖部分** | D2 能-热耦合 ❌; D4 双回路热管理 ❌; D6 MPC部分 ❌（纯RL无MPC）; D9 制动能量回收 ❌; 实车验证 ❌ |

### 论文 5

| 字段 | 内容 |
|------|------|
| **标题** | Analysis of Opportunities for Integrated Thermal Management on Battery Powered Mobile Machines |
| **作者** | Fabian Lagerstedt, Samuel Kärnell, Marcus Rösth, Liselott Ericson (Linköping University) |
| **年份** | 2025 |
| **会议** | Advancements in Fluid Power Technology (GFPS) |
| **引用数** | 新发表暂无 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/69d84a5e9be8eb7c4be1669d) |
| **✅ 重叠部分** | D1 电动装载机/挖掘装载机平台 ✅; D2 能-热需求特性分析 ✅; 集成热管理系统分析✅; D5 基于实测数据分析✅ |
| **❌ 未覆盖部分** | D3 并联多源能量架构 ❌; D4 双回路热管理 ❌（集成热管理但非双回路设计）; D6 RL-MPC ❌; D7 工况预测 ❌; D8 功率分配 ❌; D9 制动能量回收 ❌; D10 台架/实车验证 ❌; 无控制算法 ❌ |

### 论文 6

| 字段 | 内容 |
|------|------|
| **标题** | 一种纯电动装载机换向过程能量回收算法研究与应用 |
| **作者** | 刘丽丽, 陶林裕, 孙金泉, 罗维 (广西柳工机械股份有限公司) |
| **年份** | 2021 |
| **期刊** | 工程机械 |
| **引用数** | 暂无 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/61cacecc5244ab9dcb0f2bcc) |
| **✅ 重叠部分** | D1 纯电动装载机平台 ✅; D9 能量回收（换向过程）✅; D10 实车测试 ✅; D5 仿真模型✅ |
| **❌ 未覆盖部分** | D2 能-热耦合 ❌; D3 并联多源 ❌; D4 双回路热管理 ❌; D6 RL-MPC ❌; D7 工况预测 ❌; D8 功率分配 ❌; 非制动能量回收（换向回收≠制动回收）⚠️ |

### 论文 7

| 字段 | 内容 |
|------|------|
| **标题** | Multi-step Reinforcement Learning for Model-Free Predictive Energy Management of an Electrified Off-Highway Vehicle |
| **作者** | Quan Zhou, Ji Li, Bin Shuai 等 (University of Birmingham) |
| **年份** | 2019 |
| **期刊** | Applied Energy |
| **引用数** | 114 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/5db92a1847c8f7664620068e) |
| **✅ 重叠部分** | D1 非公路电动车辆 ✅（近似）; D6 RL预测能量管理 ✅; D8 功率分配 ✅; D10 HiL硬件在环测试 ✅; D5 仿真✅ |
| **❌ 未覆盖部分** | D2 能-热耦合 ❌; D4 双回路热管理 ❌; D6 MPC部分 ⚠️（"model-free predictive"非传统MPC）; D7 工况预测 ⚠️（多步学习而非专门预测）; D9 制动能量回收 ❌; 非装载机 ❌; 实车验证 ❌ |

### 论文 8

| 字段 | 内容 |
|------|------|
| **标题** | Research on Collaborative Control of Energy Management and Thermal Management for Range-Extended Electric Vehicles Based on LSTM and DDPG |
| **作者** | Bo Zhu, Yi Zhang, Benxue Li 等 (合肥工业大学) |
| **年份** | 2026 |
| **期刊** | Applied Thermal Engineering |
| **引用数** | 新发表暂无 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/69ba80799be8eb7c4b080310) |
| **✅ 重叠部分** | D2 能量与热管理协同控制 ✅; D6 RL(DDPG)+MPC框架 ✅; D7 工况预测（LSTM速度预测器）✅; D8 功率分配 ✅; D5 耦合仿真模型✅; 全局优化✅ |
| **❌ 未覆盖部分** | D1 增程式电动车（非装载机）❌; D3 并联多源能量架构 ❌; D4 双回路热管理 ❌; D9 制动能量回收 ❌; D10 台架/实车验证 ❌（仅仿真）|

### 论文 9

| 字段 | 内容 |
|------|------|
| **标题** | Integrated Thermal-Energy Management for Electric Vehicles in High-Temperature Conditions Using Hierarchical Reinforcement Learning |
| **作者** | Xin Guo, Jiankun Peng, Hongwen He 等 (东南大学) |
| **年份** | 2025 |
| **期刊** | Expert Systems with Applications |
| **引用数** | 2 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/68a5383d163c01c8508d0b41) |
| **✅ 重叠部分** | D2 能量与热管理集成 ✅; D6 分层强化学习 ✅; D8 功率/能量优化 ✅; D5 仿真✅ |
| **❌ 未覆盖部分** | D1 电动汽车（非装载机）❌; D3 并联多源 ❌; D4 双回路热管理 ❌; D6 MPC部分 ❌; D7 工况预测 ❌; D9 制动能量回收 ❌; D10 台架/实车验证 ❌ |

### 论文 10

| 字段 | 内容 |
|------|------|
| **标题** | Reinforcement Learning-Based Real-Time Intelligent Energy Management for Hybrid Electric Vehicles in a Model Predictive Control Framework |
| **作者** | Ningkang Yang, Shumin Ruan, Lijin Han 等 (北京理工大学) |
| **年份** | 2023 |
| **期刊** | Energy |
| **引用数** | 26 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/648d0a9ed68f896efa9ca736) |
| **✅ 重叠部分** | D6 RL-MPC协同框架 ✅; D7 工况预测（LSTM速度预测）✅; D8 功率分配 ✅; D10 HiL测试 ✅; D5 仿真✅ |
| **❌ 未覆盖部分** | D1 混合动力汽车（非装载机）❌; D2 能-热耦合 ❌; D3 并联多源 ❌; D4 双回路热管理 ❌; D9 制动能量回收 ❌; 实车验证 ❌ |

### 论文 11

| 字段 | 内容 |
|------|------|
| **标题** | Joint Propulsion and Cooling Energy Management of Hybrid Electric Vehicles by Optimal Control |
| **作者** | Boli Chen, Xuefang Li, Simos A. Evangelou, Roberto Lot (UCL/Imperial College) |
| **年份** | 2020 |
| **期刊** | IEEE Transactions on Vehicular Technology |
| **引用数** | 14 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/5e7234ff93d709897cfdbd40) |
| **✅ 重叠部分** | D2 能量与热管理联合优化 ✅; D8 功率分配 ✅; D5 控制导向耦合模型 ✅; 仿真✅ |
| **❌ 未覆盖部分** | D1 混合动力汽车（非装载机）❌; D3 并联多源 ❌; D4 双回路热管理 ❌; D6 RL-MPC ❌（最优控制非RL-MPC）; D7 工况预测 ❌; D9 制动能量回收 ❌; D10 台架/实车验证 ❌ |

### 论文 12

| 字段 | 内容 |
|------|------|
| **标题** | On the Integration of Optimal Energy Management and Thermal Management of Hybrid Electric Vehicles |
| **作者** | J. Lescot, A. Sciarretta, Y. Chamaillard, A. Charlet (IFP) |
| **年份** | 2010 |
| **会议** | Vehicle Power and Propulsion Conference (VPPC) |
| **引用数** | 51 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/558bf73384ae6766fdf04797) |
| **✅ 重叠部分** | D2 能量与热管理集成 ✅; D8 功率分配 ✅ |
| **❌ 未覆盖部分** | D1 混合动力汽车（非装载机）❌; D3 并联多源 ❌; D4 双回路热管理 ❌; D5 耦合仿真模型 ❌; D6 RL-MPC ❌; D7 工况预测 ❌; D9 制动能量回收 ❌; D10 台架/实车验证 ❌ |

### 论文 13

| 字段 | 内容 |
|------|------|
| **标题** | Deep Reinforcement Learning-Based Health-Conscious Energy Management for Fuel Cell Hybrid Electric Vehicles in Model Predictive Control Framework |
| **作者** | Xuejin Huang, Jingyi Zhang, Kai Ou 等 (温州大学/福州大学) |
| **年份** | 2024 |
| **期刊** | Energy |
| **引用数** | 7 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/6658425601d2a3fbfcc1a02d) |
| **✅ 重叠部分** | D6 DRL-MPC协同框架 ✅; D7 工况预测（Bi-LSTM速度预测器）✅; D8 功率分配 ✅; D5 仿真✅ |
| **❌ 未覆盖部分** | D1 燃料电池汽车（非装载机）❌; D2 能-热耦合 ❌; D3 并联多源 ❌; D4 双回路热管理 ❌; D9 制动能量回收 ❌; D10 台架/实车验证 ❌ |

### 论文 14

| 字段 | 内容 |
|------|------|
| **标题** | Economical Thermal Energy Management for Hybrid Electric Vehicles Based on Multiple Agents Deep Reinforcement Learning |
| **作者** | Xiaolin Tang, Yikang Hou, Yechen Qin (重庆大学/北京理工大学) |
| **年份** | 2026 |
| **期刊** | IEEE Transactions on Transportation Electrification |
| **引用数** | 新发表暂无 |
| **AMiner链接** | [查看论文](https://www.aminer.cn/pub/694f1a7e94d1bc07b40126cd) |
| **✅ 重叠部分** | D2 热管理+能量管理 ✅; D6 多智能体深度强化学习 ✅; D8 功率分配 ✅; D10 HIL硬件在环测试 ✅; D5 耦合模型✅ |
| **❌ 未覆盖部分** | D1 混合动力汽车（非装载机）❌; D3 并联多源 ❌; D4 双回路热管理 ❌; D6 MPC部分 ❌; D7 工况预测 ❌; D9 制动能量回收 ❌; 实车验证 ❌ |

---

## 📊 专利重叠分析表

### 专利 1

| 字段 | 内容 |
|------|------|
| **标题** | 电动装载机热管理系统及其方法 |
| **发明人** | 薛伟, 刘端旭, 卢绪兵 |
| **申请号** | 121822234 |
| **AMiner链接** | [查看专利](https://www.aminer.cn/patent/6a074698a25785c5a57ece27) |
| **✅ 重叠部分** | D1 电动装载机平台 ✅; D4 热管理系统 ✅（PCM储热模块多回路）; 余热回收✅; D5 系统模型✅ |
| **❌ 未覆盖部分** | D2 能-热协同控制 ❌; D3 并联多源能量架构 ❌; D6 RL-MPC ❌; D7 工况预测 ❌; D8 功率分配 ❌; D9 制动能量回收 ❌; D10 台架/实车验证 ❌; 非双回路设计 ❌ |

### 专利 2

| 字段 | 内容 |
|------|------|
| **标题** | 工程机械用集成耦合采暖系统及电动装载机 |
| **发明人** | 付江华, 黄彬, 杨阳, 孟士伟, 徐鹏 |
| **申请人** | 中联重科土方机械有限公司 |
| **申请号** | 223116156 |
| **AMiner链接** | [查看专利](https://www.aminer.cn/patent/6a074daaaa87747ad07f4403) |
| **✅ 重叠部分** | D1 电动装载机平台 ✅; D4 多回路热管理 ✅（电池热管理回路+驾驶室暖风回路+电驱散热回路）; 集成耦合设计✅; 余热利用✅ |
| **❌ 未覆盖部分** | D2 能-热协同控制算法 ❌; D3 并联多源能量架构 ❌; D6 RL-MPC ❌; D7 工况预测 ❌; D8 功率分配 ❌; D9 制动能量回收 ❌; D10 台架/实车验证 ❌; 非严格"双回路"（三回路采暖系统）⚠️ |

### 专利 3

| 字段 | 内容 |
|------|------|
| **标题** | 一种电动装载机热管理系统及余热回收控制方法 |
| **发明人** | 金广林, 黄腾君, 陈方明, 李哲, 冯波 |
| **申请号** | 120588720 |
| **AMiner链接** | [查看专利](https://www.aminer.cn/patent/6a074e096d453de3a17f4add) |
| **✅ 重叠部分** | D1 电动装载机平台 ✅; D4 多回路热管理 ✅（电机水回路+液压油回路+电池水回路+水冷回路+驾驶室制冷回路）; 多回路耦合设计✅; 余热回收控制方法✅; 温度传感器实时控制✅ |
| **❌ 未覆盖部分** | D2 能-热协同控制（仅有热管理控制，无能量管理协同）❌; D3 并联多源能量架构 ❌; D6 RL-MPC ❌; D7 工况预测 ❌; D8 功率分配 ❌; D9 制动能量回收 ❌; D10 台架/实车验证 ❌ |

---

## 📊 重叠维度汇总矩阵

| # | 论文/专利 | D1装载机 | D2能-热耦合 | D3并联多源 | D4双回路热管理 | D5耦合仿真 | D6 RL-MPC | D7工况预测 | D8功率分配 | D9制动回收 | D10台架/实车 | **命中数** |
|---|-----------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| P1 | Extending Battery Lifetime... | ✅ | ❌ | ✅ | ❌ | ✅ | ❌ | ❌ | ⚠️ | ❌ | ❌ | **3.5** |
| P2 | Real-time EMS for Pure Electric Loader | ✅ | ❌ | ❌ | ❌ | ✅ | ⚠️ | ✅ | ✅ | ❌ | ❌ | **4.5** |
| P3 | Battery Health Aware NMPC Wheel Loader | ✅ | ❌ | ✅ | ❌ | ✅ | ⚠️ | ⚠️ | ✅ | ❌ | ✅ | **4.5** |
| P4 | Dyna RL EMS for Engineering Vehicles | ⚠️ | ❌ | ❌ | ❌ | ✅ | ⚠️ | ✅ | ✅ | ❌ | ✅ | **4.5** |
| P5 | Integrated Thermal Mgmt Mobile Machines | ✅ | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | **3** |
| P6 | 纯电动装载机换向能量回收 | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ | ⚠️ | ✅ | **3.5** |
| P7 | Multi-step RL for Off-Highway Vehicle | ⚠️ | ❌ | ❌ | ❌ | ✅ | ⚠️ | ⚠️ | ✅ | ❌ | ✅ | **4** |
| **P8** | **Collaborative Control EM+TM (LSTM+DDPG)** | ❌ | **✅** | ❌ | ❌ | **✅** | **✅** | **✅** | **✅** | ❌ | ❌ | **5** |
| P9 | Integrated Thermal-Energy Mgmt (RL) | ❌ | ✅ | ❌ | ❌ | ✅ | ⚠️ | ❌ | ✅ | ❌ | ❌ | **3.5** |
| P10 | RL-MPC EMS for HEV | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | **4** |
| P11 | Joint Propulsion & Cooling EM | ❌ | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ | **3** |
| P12 | Integration of EM & TM for HEV | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | **2** |
| P13 | DRL-MPC for FCEV | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | **4** |
| P14 | Economical Thermal EM (Multi-Agent DRL) | ❌ | ✅ | ❌ | ❌ | ✅ | ⚠️ | ❌ | ✅ | ❌ | ✅ | **4.5** |
| PT1 | 电动装载机热管理系统及其方法 | ✅ | ❌ | ❌ | ⚠️ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | **2.5** |
| PT2 | 集成耦合采暖系统及电动装载机 | ✅ | ❌ | ❌ | ⚠️ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | **1.5** |
| PT3 | 电动装载机热管理系统及余热回收 | ✅ | ❌ | ❌ | ⚠️ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | **1.5** |

> ⚠️ = 部分覆盖/近似覆盖

---

## 🏆 重叠度排名 Top 3

### 🥇 第1名（重叠度最高）

**论文 P8: Research on Collaborative Control of Energy Management and Thermal Management for Range-Extended Electric Vehicles Based on LSTM and DDPG**

🔗 [查看论文](https://www.aminer.cn/pub/69ba80799be8eb7c4b080310)

| 项目维度 | 覆盖情况 | 说明 |
|----------|:---:|------|
| D2 能-热强耦合 | ✅ | 核心贡献——能量管理与热管理协同控制，针对低温环境能-热强耦合问题 |
| D5 耦合仿真模型 | ✅ | 建立高保真热-电耦合车辆模型 |
| D6 RL-MPC协同算法 | ✅ | LSTM-DDPG嵌入MPC滚动优化框架，与项目"融合RL与MPC"高度一致 |
| D7 工况预测 | ✅ | LSTM速度预测器嵌入MPC实现预览优化 |
| D8 功率分配 | ✅ | 多变量联合优化包含功率分配 |
| D1 电动装载机 | ❌ | **应用于增程式电动车，非装载机** |
| D3 并联多源 | ❌ | 非并联多源能量架构 |
| D4 双回路热管理 | ❌ | 非双回路热管理系统设计 |
| D9 制动能量回收 | ❌ | 未涉及 |
| D10 台架/实车 | ❌ | 仅仿真验证 |

**重叠严重度：★★★★★（5/10维度命中，且命中维度为核心方法论维度）**

> **关键评语**：该论文在方法论层面（能-热协同控制 + RL-MPC融合 + 工况预测 + 全局优化）与本项目的核心创新点几乎完全吻合，是文献调研中**方法论重叠最严重**的论文。唯一关键差异在于应用平台不同（增程式电动车 vs 电动装载机），以及缺少双回路热管理和实车验证。

---

### 🥈 第2名

**论文 P2: A Real‐time Energy Management Control Strategy of Hybrid Energy System for a Pure Electric Loader**

🔗 [查看论文](https://www.aminer.cn/pub/65cf7f0a939a5f4082c6917c)

| 项目维度 | 覆盖情况 | 说明 |
|----------|:---:|------|
| D1 电动装载机 | ✅ | 纯电动装载机，与项目目标平台完全一致 |
| D5 耦合仿真模型 | ✅ | MATLAB/Simulink仿真验证 |
| D6 MPC | ⚠️ | 基于MPC的能量管理策略，但未融合RL |
| D7 工况预测 | ✅ | LSTM神经网络预测功率需求 |
| D8 功率分配 | ✅ | 电池+超级电容混合能源功率分配 |
| D2 能-热耦合 | ❌ | 未涉及热管理 |
| D3 并联多源 | ❌ | 混合储能系统（电池+超级电容），非并联多源能量架构 |
| D4 双回路热管理 | ❌ | 未涉及 |
| D9 制动能量回收 | ❌ | 未涉及 |
| D10 台架/实车 | ❌ | 仅仿真 |

**重叠严重度：★★★★☆（4.5/10维度命中，且命中维度含目标平台+工况预测+MPC）**

> **关键评语**：该论文在**目标平台（纯电动装载机）**上与本项目完全一致，且使用了MPC+LSTM工况预测，与本项目的"工况预测+功率分配"高度重叠。关键差异在于缺少热管理（无能-热耦合）、缺少RL（仅MPC）、缺少实车验证。

---

### 🥉 第3名

**论文 P4: Dyna Algorithm-Based Reinforcement Learning Energy Management for Fuel Cell Hybrid Engineering Vehicles**

🔗 [查看论文](https://www.aminer.cn/pub/666a94fe01d2a3fbfc1c510c)

| 项目维度 | 覆盖情况 | 说明 |
|----------|:---:|------|
| D1 工程车辆/装载机 | ⚠️ | 关键词含"Loader"，面向燃料电池混合工程车辆 |
| D5 仿真模型 | ✅ | 仿真+HiL验证 |
| D6 强化学习 | ⚠️ | Dyna+DQN强化学习能量管理，但无MPC融合 |
| D7 工况预测 | ✅ | GRU神经网络工况预测模型 |
| D8 功率分配 | ✅ | 燃料电池/电池混合功率分配 |
| D10 台架测试 | ✅ | 硬件在环(HiL)测试验证 |
| D2 能-热耦合 | ❌ | 未涉及热管理 |
| D3 并联多源 | ❌ | 燃料电池+电池，非并联多源 |
| D4 双回路热管理 | ❌ | 未涉及 |
| D9 制动能量回收 | ❌ | 未涉及 |

**重叠严重度：★★★★☆（4.5/10维度命中，含RL+工况预测+HiL+工程车辆平台）**

> **关键评语**：该论文在**强化学习能量管理 + 工况预测 + 硬件在环验证**三个维度上与本项目高度重叠，且面向工程车辆（关键词含Loader）。关键差异在于缺少MPC融合（纯RL）、缺少热管理、缺少实车验证。

---

## 📝 总结

| 排名 | 论文 | 最核心重叠点 | 最核心差异点 | 命中维度数 |
|:---:|------|-------------|-------------|:---:|
| 🥇 | P8: Collaborative Control EM+TM (LSTM+DDPG) | 能-热协同 + RL-MPC + 工况预测 + 全局优化 | 非装载机平台、无双回路热管理、无实车验证 | **5/10** |
| 🥈 | P2: Real-time EMS for Pure Electric Loader | 电动装载机 + MPC + LSTM工况预测 + 功率分配 | 无热管理、无RL、无实车验证 | **4.5/10** |
| 🥉 | P4: Dyna RL EMS for Engineering Vehicles | RL + GRU工况预测 + HiL + 工程车辆 | 无MPC、无热管理、无实车验证 | **4.5/10** |

**核心发现**：目前**没有任何单一论文或专利**能够完整覆盖本项目的全部技术范围。本项目的独特性在于将"电动装载机平台 + 并联多源能量架构 + 双回路热管理 + RL-MPC协同算法 + 工况预测/功率分配/制动回收全局优化 + 全链条实验验证"作为一个完整系统进行集成研究。现有文献分别在"能-热协同控制方法论"(P8)、"电动装载机能量管理"(P2)、"工程车辆RL控制"(P4)等局部维度存在重叠，但均未实现本项目的全链条集成。

第二轮：
Now I have all the material needed. Let me synthesize the three-task deep analysis.

---

# 深度分析报告：面向电动装载机多源能量-热系统协同控制的全链条落地

---

## 任务一：核心文献控制架构与机理深挖

### 1.1 P8论文（LSTM-DDPG+MPC能-热协同控制）架构拆解

**论文**: [Research on Collaborative Control of Energy Management and Thermal Management for Range-Extended Electric Vehicles Based on LSTM and DDPG](https://www.aminer.cn/pub/69ba80799be8eb7c4b080310) (Applied Thermal Engineering, 2026)

#### 1.1.1 LSTM速度预测器与DDPG嵌入MPC滚动优化的机理

P8的核心创新在于构建了一个**分层式"预测-决策-执行"闭环架构**，其嵌入逻辑如下：

**第一层 — LSTM速度预测器（前馈预览层）**

- 输入：历史速度序列 $v_{t-N_p:t}$（过去 $N_p$ 步车速）
- 输出：未来预测时域 $N_p$ 步的速度序列 $\hat{v}_{t+1:t+N_p}$
- 作用：为MPC滚动优化提供未来工况的"预览信息"（preview），将预测速度转化为未来功率需求 $P_{demand}(t+k|t)$
- 关键设计：LSTM的隐藏状态在MPC的每个控制周期滚动更新，避免每步从头推理

**第二层 — MPC滚动优化框架（决策层）**

MPC在此处不是传统基于数学规划的求解器，而是被重新定义为**马尔可夫决策过程（MDP）**：

- **预测模型**：由"车辆热-电耦合动力学模型 + LSTM预测的未来扰动"共同构成
- **滚动时域**：在每个控制时刻 $t$，基于当前状态 $s_t$ 和LSTM预测的未来速度，DDPG智能体在预测时域内学习最优控制序列 $\{u_t, u_{t+1}, ..., u_{t+N_p-1}\}$
- **执行策略**：仅执行序列首元素 $u_t$，然后在 $t+1$ 时刻重新观测状态并滚动优化（与经典MPC receding horizon一致）

**第三层 — DDPG算法（策略学习引擎）**

DDPG作为MPC框架内的"求解器替代"：
- Actor网络输出连续控制动作 $a_t = \mu(s_t | \theta^\mu)$
- Critic网络评估动作价值 $Q(s_t, a_t | \theta^Q)$
- 训练时DDPG与预测模型交互（model-based RL），而非与真实环境交互，加速训练收敛

**整体数据流**：
```
历史车速 → LSTM预测未来速度 → 转化为未来功率/热扰动 → 
DDPG在MPC框架内基于耦合模型学习最优控制序列 → 执行首元素 → 滚动
```

#### 1.1.2 状态变量、控制变量与奖励函数定义

根据论文摘要及其MDP建模方式，P8的典型定义如下：

| 类别 | 具体变量 | 物理含义 |
|------|---------|---------|
| **状态变量 $s_t$** | SOC, $T_{batt}$, $T_{cabin}$, $v_t$, 历史速度窗口 | 电池荷电状态、电池温度、座舱温度、当前车速 |
| **控制变量 $a_t$** | 发动机/增程器功率 $P_{eng}$, PTC加热器功率 $P_{PTC}$, 电池功率 $P_{batt}$ | 功率分配指令 + 热管理执行器指令 |
| **奖励函数 $r_t$** | $-\alpha \cdot C_{fuel} - \beta \cdot C_{PTC} - \gamma \cdot \Delta T_{deviation} - \eta \cdot SOC_{penalty}$ | 运行成本（油耗+PTC能耗）+ 温度偏差惩罚 + SOC维持惩罚 |

仿真结果（WLTC -10°C冷启动工况）：
- 运行成本降低13.3%
- PTC能耗降低62.5%
- 达到离线DP最优性的91.8%
- 计算时间仅0.36h（vs DP需要更长）

#### 1.1.3 P8忽略的重型工程机械特有物理约束

P8面向增程式乘用电动车，在迁移到电动装载机时，以下物理约束被完全忽略：

| 被忽略的约束 | 重型工程机械的实际情况 | 对控制的影响 |
|-------------|----------------------|-------------|
| **液压系统瞬态大功率冲击** | 装载机铲装段液压泵功率可达整车功率的60-70%，且呈脉冲式突变 | 功率分配策略必须在毫秒级应对液压冲击，P8的DDPG输出频率（秒级）远不够 |
| **液压油热源耦合** | 液压系统发热量巨大（占整车热源的71-75%，见[P5](https://www.aminer.cn/pub/69d84a5e9be8eb7c4be1669d)），且液压油温直接影响容积效率 | P8仅建模电池+座舱温度，完全未考虑液压油温作为状态变量 |
| **工况强非平稳性** | 装载机V形循环包含铲装→运输→卸料→返回4个差异巨大的功率段，每段持续时间20-60s | LSTM基于道路车速序列预测，无法捕捉"铲斗插入物料"这类离散事件驱动的功率突变 |
| **多执行器热网交叉干扰** | 电机、电控、液压油、电池同时作为热源/热汇，通过共享冷却回路耦合 | P8仅考虑PTC主动加热，未建模多热源交叉传热 |
| **散热器非线性换热特性** | 工程机械散热器常工作在恶劣环境（高粉尘、高环境温度），换热系数变化剧烈 | P8假设的热交换模型过于理想化 |

---

### 1.2 P2与P4的循环作业工况建模方法对比

#### P2: [Real-time EMS for Pure Electric Loader](https://www.aminer.cn/pub/65cf7f0a939a5f4082c6917c) (长安大学, 2024)

**建模方法**：**基于实测数据的LSTM时序预测**

- **数据来源**：基于装载机循环作业的实测功率数据
- **工况建模逻辑**：
  1. 首先分析装载机的"重复性作业模式"（repetitive operation model）——这是P2建模的核心前提
  2. 将历史功率序列作为LSTM输入，预测未来 $N_p$ 步的功率需求
  3. LSTM预测结果直接喂入MPC的滚动优化模块，由动态规划（DP）求解器进行局部优化
- **特点**：不需要显式建立"铲装-运输-卸料-返回"的物理分段模型，而是让LSTM隐式学习循环规律
- **局限**：LSTM只能预测"周期性重复"的功率模式，对物料密度变化、操作手差异等非平稳扰动缺乏鲁棒性

#### P4: [Dyna RL EMS for Engineering Vehicles](https://www.aminer.cn/pub/666a94fe01d2a3fbfc1c510c) (吉林大学, 2024)

**建模方法**：**GRU神经网络 + Dyna算法虚拟环境模型**

- **工况建模逻辑**：
  1. 使用**GRU（门控循环单元）神经网络**构建工况预测模型，作为Dyna算法中的"世界模型"（world model）
  2. Dyna框架 = 真实环境交互 + 虚拟环境模拟，GRU预测模型用于生成虚拟经验加速RL训练
  3. 燃料电池/电池混合工程车辆的功率需求基于典型作业循环构建
- **特点**：GRU比LSTM参数更少、训练更快，适合工程车辆有限数据的场景；Dyna架构的虚拟经验生成机制使得在有限样本下也能建立准确的环境模型

#### 辅助文献支撑：装载机循环工况的标准建模方法

从搜索到的[面向作业终端动力需求的装载机循环工况的创建](https://www.aminer.cn/pub/600d1eeeb42d2a8a0a834d50)（农业工程学报, 2015）和[Working Cycle Condition Construction for Electric Wheel Loader](https://www.aminer.cn/pub/65f518e513fb2c6cf68f3ab7)（Proc. IMechE Part D, 2024）可知，装载机循环工况的**主流物理建模方法**为：

1. **V形循环5阶段分段法**：Run-to-pile（驶向料堆）→ Input pile（插入料堆）→ Loading backward（装载后退）→ Run-to-truck（驶向卸料车）→ Unload return（卸料返回）
2. **四维特征提取**：车速序列 + 行驶阻力序列 + 整机质量序列 + 液压阻力矩序列
3. **PCA+K-means聚类**：采集实际驾驶数据→运动学片段分割→主成分分析降维→K-means聚类提取代表性片段→组合生成标准循环工况
4. **AMESim机-电-液一体化仿真**：建立包含发动机/电机、液力变矩器、变速箱、液压泵的整车模型，用C语言开发V形循环作业控制模块

**P2和P4的共同局限**：两者都采用了**数据驱动的时序预测**方法来建模工况，但都没有显式建模液压系统的功率需求分段特性。对于电动装载机而言，液压泵在铲装段的瞬态功率（可达额定功率的2-3倍）是能量管理的核心挑战，纯时序预测难以精确捕捉。

#### P4的HiL硬件在环测试策略

P4论文中提到的HiL测试关键策略：

1. **硬件实时性优化**：
   - 使用Dyna算法的虚拟环境模型（GRU预测模型）减少与真实环境交互的次数——大部分训练在虚拟环境中完成，仅周期性用真实数据校准
   - DQN的Q-table更新采用异步方式，不阻塞控制周期
   - 提出"faster convergence rate"——通过Dyna的world model加速收敛，使得在线学习时间大幅缩短

2. **模型降阶策略**：
   - GRU预测模型本身即为降阶模型——用低维神经网络替代高保真物理模型进行实时预测
   - 燃料电池+电池混合系统的功率分配模型被简化为离散动作空间的Q-learning问题，降低了在线求解维度
   - 硬件在环测试验证了"即使有限样本数据也能建立准确环境模型"的能力

3. **验证结果**：燃料经济性达到DP方法的95%，且训练效率显著优于标准DQN和Q-Learning

---

## 任务二：面向工程落地的两大核心技术瓶颈剖析

### 瓶颈一：双回路热网动态解耦痛点

#### 1.1 物理层面的热交互延迟与交叉干扰为何难以精确解耦

**问题本质**：装载机的双回路热管理系统（高散热回路：电机/电控/液压油散热；低温回路：电池热管理）在物理上通过**板式换热器、三通阀、共享膨胀箱**等部件存在热耦合。当装载机进入"突加瞬态重载"工况（如铲斗插入密实物料），以下物理现象同时发生：

| 物理现象 | 高散热回路 | 低温回路（电池） | 耦合干扰机制 |
|---------|-----------|----------------|-------------|
| 液压泵瞬态大功率 | 液压油温在2-5秒内升高10-20°C | — | 高温液压油通过板式换热器向低温回路传热，导致电池冷却液入口温度骤升 |
| 驱动电机峰值电流 | 电机绕组温升 + 冷却液温度骤升 | — | 电机冷却回路与电池回路若共享散热器，散热器出口热风使电池散热效率下降 |
| 环境温度叠加效应 | 散热器进口空气温度升高 | 电池包内部温度梯度加大 | 双回路共享散热器芯体时，高温回路的散热效率衰减直接拖累低温回路 |

**难以精确解耦的三个根本原因**：

1. **热惯性时间常数差异巨大**：
   - 电机绕组热时间常数：~10s
   - 液压油热时间常数：~60-120s
   - 电池单体热时间常数：~300-600s
   - 三者的热响应速度差异近2个数量级，统一的控制周期无法同时满足所有回路的动态需求

2. **热网拓扑的非线性时变特性**：
   - 三通阀的开度变化改变了冷却液的流阻网络，导致各支路流量分配呈非线性变化
   - 水泵转速变化时，由于管路中气液两相流的存在，换热系数并非线性映射
   - 这种时变拓扑使得传统的线性化解耦控制（如PID解耦器）在极端工况下失效

3. **交叉干扰的传播延迟不可消除**：
   - 高温回路的热量通过板式换热器传递到低温回路，存在5-15秒的物理传输延迟
   - 这个延迟与电池热管理回路的时间常数处于同一量级，导致基于反馈的温度控制无法及时抑制交叉干扰

#### 1.2 现有专利中基于温度阈值的规则控制局限性

分析三项专利的控制策略：

| 专利 | 控制策略 | 局限性 |
|------|---------|--------|
| [PT1: 电动装载机热管理系统及其方法](https://www.aminer.cn/patent/6a074698a25785c5a57ece27) | PCM储热模块回收余热，在电池低温时释放 | PCM相变过程不可控——储热/放热速率完全由温差驱动，无法主动调节；一旦PCM饱和，系统失去热缓冲能力 |
| [PT2: 集成耦合采暖系统](https://www.aminer.cn/patent/6a074daaaa87747ad07f4403) | 通过截止阀开闭切换不同回路（电池/驾驶室/电驱） | 离散的阀门开闭控制——只能在有限的几个回路组合间硬切换，无法实现连续平滑的功率分配；切换瞬间产生的热冲击可能损伤电池 |
| [PT3: 热管理系统及余热回收控制方法](https://www.aminer.cn/patent/6a074e096d453de3a17f4add) | 温度传感器实时监测 + 三通阀开度/水泵转速/风机风速精准控制 | "精准控制"的描述实际上仍依赖温度阈值逻辑——即"当T_batt > T_threshold时增大冷却功率"。这种**反应式控制**存在两个致命问题：(1) 温度已经超标才动作，无法提前预判；(2) 无法区分"温度升高是由于本回路热源增加还是交叉干扰导致"，因此可能错误地加大本回路水泵功率，反而加剧交叉干扰 |

**核心局限总结**：规则控制本质上是**被动响应式**的——它只回答"温度超标了怎么办"，而不回答"下一个工况段的功率需求是什么、应该提前怎样调度热网"。这与本项目要求的"工况预测+热管理全局优化"形成根本矛盾。

---

### 瓶颈二：高维RL-MPC硬件下发实时性壁垒

#### 2.1 在线求解算力瓶颈定位

将包含**工况预测 + 功率分配 + 热管理 + 制动回收**的四合一RL-MPC算法下发到车载控制器（如dSPACE MicroAutoBox III或Speedgoat），算力瓶颈分布在以下环节：

| 瓶颈环节 | 计算量来源 | 典型耗时 | 车载控制器约束 |
|---------|-----------|---------|--------------|
| **LSTM/GRU工况预测前向推理** | 多层RNN的序列展开计算，预测步长$N_p$=30-60步 | ~5-20ms（单步推理） | dSPACE的ARM/FPGA架构对RNN序列展开无硬件加速 |
| **DDPG Actor网络前向推理** | 3-4层全连接网络，输入维度=状态维度（8-15维） | ~1-3ms | 可接受 |
| **MPC滚动优化求解** | 若保留传统MPC求解器（如QP/SQP），每步需迭代求解约束优化问题 | ~10-50ms（取决于问题维度和约束数量） | **这是最大瓶颈**——当状态维度>10且预测时域>20步时，SQP求解可能超过50ms |
| **耦合模型前向仿真** | 在MPC预测时域内对热-电耦合模型进行多步前向积分 | ~10-30ms | 热模型偏微分方程的数值积分计算密集 |
| **RL在线学习/微调** | DDPG的经验回放采样+梯度下降更新 | ~50-100ms（一个batch） | 必须异步执行，不能阻塞控制周期 |

**总耗时估算**：若所有计算串行执行，单控制周期总耗时约**76-203ms**，远超车载控制器典型的**10-50ms控制周期**要求。

#### 2.2 降阶与解耦处理策略

基于上述文献的经验和工程实践，需要在以下层面进行降阶处理：

**策略1：时间尺度分离（多速率架构）**

| 控制层 | 更新周期 | 负责内容 | 算法 |
|--------|---------|---------|------|
| 功率分配层 | 10ms | 电池/超级电容/液压功率实时分配 | 简化MPC或规则+前馈 |
| 热管理层 | 100ms | 水泵转速/三通阀开度/风扇功率 | RL策略查表（离线训练+在线微调） |
| 工况预测层 | 500ms-1s | LSTM/GRU工况预测 | 神经网络前向推理 |
| 全局优化层 | 5-10s | RL-MPC联合优化（长期经济性） | DDPG + MPC滚动优化 |

**策略2：RL策略离线训练 + 在线查表/微调**
- 离线在高保真仿真环境中训练DDPG策略至收敛
- 在线阶段Actor网络仅做前向推理（~1-3ms），不进行梯度更新
- 在线微调采用低频异步更新（每5-10s更新一次），不阻塞实时控制周期

**策略3：热模型降阶**
- 将分布参数热模型（PDE）降阶为集中参数模型（ODE，即lumped thermal mass model）
- 使用本征正交分解（POD）或矩匹配法进一步降阶
- 目标：将热模型前向积分从~30ms降至~5ms

**策略4：MPC求解器定制化**
- 将非线性MPC线性化为线性MPC + 前馈补偿，使用QP求解器（计算时间~1-5ms）
- 或完全用RL策略替代MPC求解器（即P8的思路），将MPC退化为"RL策略执行+模型预测校验"

**核心矛盾**：降阶越多，模型保真度越低，RL策略在仿真中训练的策略在实车上可能失效（sim-to-real gap）。这正是本项目"快速原型开发→台架测试→实车改装"全链条验证的必要性所在。

---

## 任务三：精制定向导师请教问题

以下两个问题基于上述分析定制，直击"从算法仿真到实车改装"的跨越痛点：

---

### 问题一（双回路热网解耦 × 工况预测前馈）

> **刘老师，我在调研中发现，目前能-热协同控制的前沿工作（如合肥工业大学发表在 Applied Thermal Engineering 上的 LSTM-DDPG+MPC 框架）主要面向乘用电动车，其热网拓扑相对简单。对于电动装载机，液压系统在铲装段的瞬态功率可达整车功率的60%以上，且液压油温变化的时间常数（约60-120s）与电池热时间常数（约300-600s）相差近一个数量级，导致双回路热网在高散热回路（电机/液压油）和低温回路（电池）之间存在5-15s的物理传输延迟和严重的交叉干扰。
>
> 我的困惑是：在这种多时间尺度耦合的条件下，如果直接将LSTM工况预测的前馈信号引入热网控制，预测误差在5-15s延迟窗口内会被热惯性放大还是衰减？换句话说，工况预测的前馈增益应该怎样设计才能在"提前预热/预冷"和"预测误差导致的过调"之间取得平衡？您在混合动力装置热网智能管控方面有丰富的工程经验，是否建议在双回路之间引入解耦补偿器（如前馈-反馈解耦），还是更倾向于通过物理拓扑重构（如增加独立三通阀隔离回路）来降低控制层面的解耦难度？**

**设计意图**：此问题体现了以下理解深度：
1. 深入理解了P8框架的LSTM前馈机制
2. 识别了P8忽略的重型工程机械液压热源特性
3. 提出了多时间尺度耦合下的前馈增益设计问题——这是控制理论中的经典难题
4. 主动向导师请教"软解耦（控制补偿）vs 硬解耦（拓扑重构）"的工程取舍——这正是导师在产学研方面的核心专长

---

### 问题二（RL-MPC实时性 × 实车下发）

> **刘老师，我注意到目前RL-MPC协同控制的研究（包括北京理工大学的RL-in-MPC框架和吉林大学的Dyna-DQN工程车辆能量管理）在硬件在环验证阶段，普遍采用了"RL离线训练 + 在线前向推理"的架构来保证实时性。但如果我要在实车上同时实现工况预测、功率分配、热管理和制动能量回收四项功能的全局优化，状态维度将超过12维，控制变量超过6维，即使采用多速率架构（功率层10ms / 热管理层100ms / 全局优化层5-10s），DDPG Actor网络的前向推理和MPC滚动优化的联合计算仍可能在全局优化层超出车载快速原型设备（如dSPACE）的算力上限。
>
> 我想请教的是：在您的工程经验中，对于这种高维耦合系统，是否更推荐将RL策略作为MPC的"参数整定器"（即RL在线调整MPC的权重矩阵和预测时域，而非直接替代MPC求解器），从而将在线计算量压缩到MPC的QP求解级别？还是说在台架测试阶段就应该考虑将热管理策略完全固化查表、仅保留功率分配的RL-MPC在线优化？这两种路径在实车改装中的工程复杂度和性能损失分别如何？**

**设计意图**：此问题体现了以下理解深度：
1. 精确定位了算力瓶颈在"全局优化层的联合计算"
2. 提出了两种具体的降阶路径并请导师评判——RL作为MPC参数整定器（vs RL直接替代MPC求解器）
3. 将问题锚定在"台架测试阶段就应该做的决策"上，体现对全链条验证流程的理解
4. 直接询问"工程复杂度 vs 性能损失"的权衡——这是产学研项目最核心的决策维度

---

## 附录：核心引用文献速览

| 编号  | 文献                                                                                                          | 链接                                                          |
| --- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| P8  | Research on Collaborative Control of EM and TM for REEVs Based on LSTM and DDPG (ATE, 2026)                 | [查看](https://www.aminer.cn/pub/69ba80799be8eb7c4b080310)    |
| P2  | A Real-time EMS of Hybrid Energy System for a Pure Electric Loader (IJCTA, 2024)                            | [查看](https://www.aminer.cn/pub/65cf7f0a939a5f4082c6917c)    |
| P4  | Dyna Algorithm-Based RL EMS for Fuel Cell Hybrid Engineering Vehicles (JES, 2024)                           | [查看](https://www.aminer.cn/pub/666a94fe01d2a3fbfc1c510c)    |
| P10 | RL-Based Real-Time Intelligent EMS for HEVs in MPC Framework (Energy, 2023)                                 | [查看](https://www.aminer.cn/pub/648d0a9ed68f896efa9ca736)    |
| P5  | Analysis of Opportunities for Integrated Thermal Management on Battery Powered Mobile Machines (GFPS, 2025) | [查看](https://www.aminer.cn/pub/69d84a5e9be8eb7c4be1669d)    |
| P3  | Battery Health Aware NMPC of a Parallel Electric-Hydraulic Hybrid Wheel Loader (Energies, 2026)             | [查看](https://www.aminer.cn/pub/69b434469be8eb7c4beb911d)    |
| P11 | Joint Propulsion and Cooling EM of HEVs by Optimal Control (IEEE TVT, 2020)                                 | [查看](https://www.aminer.cn/pub/5e7234ff93d709897cfdbd40)    |
| 辅助  | 面向作业终端动力需求的装载机循环工况的创建 (农业工程学报, 2015)                                                                        | [查看](https://www.aminer.cn/pub/600d1eeeb42d2a8a0a834d50)    |
| 辅助  | Working Cycle Condition Construction for Electric Wheel Loader (Proc. IMechE Part D, 2024)                  | [查看](https://www.aminer.cn/pub/65f518e513fb2c6cf68f3ab7)    |
| 辅助  | Site Operation Strategy for Wheel Loader/Truck Loading Cycle (IEEE TVT, 2021)                               | [查看](https://www.aminer.cn/pub/609a74c2e4510cd7c89c3b0b)    |
| PT1 | 电动装载机热管理系统及其方法                                                                                              | [查看](https://www.aminer.cn/patent/6a074698a25785c5a57ece27) |
| PT2 | 工程机械用集成耦合采暖系统及电动装载机                                                                                         | [查看](https://www.aminer.cn/patent/6a074daaaa87747ad07f4403) |
| PT3 | 一种电动装载机热管理系统及余热回收控制方法                                                                                       | [查看](https://www.aminer.cn/patent/6a074e096d453de3a17f4add) |

