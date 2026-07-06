<!-- source: review -->
---
name: review
role: Tutor
description: "No description provided."
AIGC: 
Label: 1
ContentProducer: 001191440300708461136T1XGW3
ProduceID: 67e28a0cadea4c0368daeffdef023791_5dfc1146723211f1986d525400d9a7a1
ReservedCode1: nKVz2hgq9E2RMcXSog9X+m1CZi1MFaSPcDsqFs8Seimc1cPWj3NHyX0ca9e36mO7Hc5yiJBloEIzrXvaq8FhEraEigYV9Wve3VwyAG/yqhNupAlyma2oqCWiDUTfmto+YmmabrK59TmhYMHWHWRnnVgDolYMEXIhGHTzytyITHHMX0m/etZTq7COCrg=
ContentPropagator: 001191440300708461136T1XGW3
PropagateID: 67e28a0cadea4c0368daeffdef023791_5dfc1146723211f1986d525400d9a7a1
ReservedCode2: nKVz2hgq9E2RMcXSog9X+m1CZi1MFaSPcDsqFs8Seimc1cPWj3NHyX0ca9e36mO7Hc5yiJBloEIzrXvaq8FhEraEigYV9Wve3VwyAG/yqhNupAlyma2oqCWiDUTfmto+YmmabrK59TmhYMHWHWRnnVgDolYMEXIhGHTzytyITHHMX0m/etZTq7COCrg=
---



# review: 学科主动复习

> 基于知识骨架的自测驱动复习系统。所有产物写入 Loom 侧，不污染 Vault。

## 触发词

复习、自测、抽题、掌握度、学科复习、刷题模式、费曼输出

## 核心理念

被动重读笔记 = 虚假安全感。主动回忆 + 间隔重复才是真复习。本 skill 从骨架笔记中抽取关键概念生成自测题，记录每次掌握度，用加权随机决定下次复习优先级。

---

## 数据文件（全部在 Loom 侧）

| 文件 | 用途 |
|------|------|
| `Loom/wiki/review/<学科>/mastery.json` | 每章的掌握度记录 |
| `Loom/wiki/review/<学科>/questions/<日期>.json` | 本次生成的题目缓存 |
| `Loom/wiki/review/<学科>/session-log.md` | 复习会话流水 |

---

## 工作流

### Step 0: 确定学科

若用户未指定学科，扫描 `Loom/wiki/review/` 下已有学科目录列出选项。若为首次使用，要求用户指定学科名称和笔记路径。

### Step 1: 扫描骨架

读取指定学科的 skeleton 目录（如 `大学物理/skeleton/`），列出所有章节。若该学科骨平凡保存在 Vault 侧，需先确认 Vault 路径。

### Step 2: 加权选题

读取 `mastery.json`，按加权随机抽取 1 章：
- 权重：不会(5) > 模糊(3) > 熟(1) > 未测(2)
- 该章最近一次复习距今超过 3 天则权重 ×2（遗忘加速）

### Step 3: 生成自测题

读取被选中章节的完整内容，提取核心概念和公式，生成 3-5 道自测题。题型混合：

| 题型 | 占比 | 示例 |
|------|------|------|
| 概念复述 | 40% | 「简述位置矢量和位移矢量的区别」 |
| 公式推导 | 30% | 「从速度定义推导匀变速直线运动位移公式」 |
| 边界条件 | 20% | 「什么情况下位移大小等于路程？」 |
| 易混淆辨析 | 10% | 「|Δr⃗|、Δr、Δs 三者什么关系？」 |

每道题附 3 个等级的标准答案提示（用于用户对照自评，不是直接给答案）：
- **熟**：用户完整答出后的对照标准
- **模糊**：用户答出主要框架但缺细节时的补充
- **不会**：完整解析

### Step 4: 收集反馈

逐题问用户：「这个知识点你掌握得怎么样？」选项：熟 / 模糊 / 不会

### Step 5: 更新 mastery.json

```json
{
  "学科": "大学物理",
  "chapters": {
    "ch01 质点运动学": {
      "mastery": "熟",
      "weak_points": [],
      "last_review": "2026-06-27",
      "review_count": 3
    },
    "ch02 质点动力学": {
      "mastery": "模糊",
      "weak_points": ["动量定理边界条件", "变质量系统"],
      "last_review": "2026-06-25",
      "review_count": 1
    }
  },
  "last_session": "2026-06-27"
}
```

若用户标记"不会"的具体知识点，追加到 `weak_points`。

### Step 6: 写 session log

追加到 `session-log.md`：

```markdown
## 2026-06-27

- 章节：ch01 质点运动学
- 题目数：4
- 结果：熟(2) 模糊(1) 不会(1)
- 薄弱点：法向加速度公式的几何推导
```

---

## 附加模式

### 刷题模式

用户说「刷题」时，跳过加权选题，直接连续抽 5 章各出 3 题，快速扫描全局掌握度。

### 费曼输出模式

用户说「费曼」时，不生成选择题，而是指定一个概念让用户用费曼技巧口头复述，然后对照标准答案自评。

### 概念图模式

用户说「概念图」时，从一章骨架的「逻辑链条总览」提取依赖关系，生成 Mermaid 图让用户补充缺失的连接。

---

## 使用说明

1. 用户说「复习物理」→ 自动走 Step 0-6
2. 用户说「刷题物理」→ 走刷题模式
3. 用户说「费曼 角动量」→ 走费曼输出模式
4. 每次复习结束后提示下一次复习建议时间（基于遗忘曲线：模糊章 2 天后，不会章 1 天后，熟章 7 天后）
*（内容由AI生成，仅供参考）*
