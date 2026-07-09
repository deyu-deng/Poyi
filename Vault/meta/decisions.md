---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_9459e08670ab11f1897e5254002afed2
    ReservedCode1: 0bexrf6WeYyV2BzEFbzspp7iwvSohtYw37h1SCHKVxF+lcm7eM6qYvTq3spEhjLb9soTEsUnCHo4S/7wLW03gNI3q2q4CybrYtmu/AVsfrAxvn5WIx/p3uyOYaJC+iEnn58hS4Vpx+Fejz+LOYOv/ErhvZqnsUk8VQCBnVxE7h8lZZmrru/guSw7cyc=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_9459e08670ab11f1897e5254002afed2
    ReservedCode2: 0bexrf6WeYyV2BzEFbzspp7iwvSohtYw37h1SCHKVxF+lcm7eM6qYvTq3spEhjLb9soTEsUnCHo4S/7wLW03gNI3q2q4CybrYtmu/AVsfrAxvn5WIx/p3uyOYaJC+iEnn58hS4Vpx+Fejz+LOYOv/ErhvZqnsUk8VQCBnVxE7h8lZZmrru/guSw7cyc=
---

# Decisions — 架构决策记录

> 记录 Mind 结构的关键决策，按时间倒序排列。

---

## 2026-06-25: Mind 拆分（Loom + Vault）

**背景**：原 `D:\Cloud\Vault`（拆分后 Windows 根改为 `D:\Mind`）混合了 AI 工作区和用户笔记，使用混乱。

**决策**：拆分为两个独立目录：
- **Loom**（织机）：AI 工作区，遵循 Karpathy LLM Wiki 三层架构
- **Vault**（金库）：用户笔记工作区，人工维护

**依据**：分离 AI 自动编译区与人工笔记区，避免 AI 修改污染用户笔记。

**影响**：
- Git 根从 Vault 提升到 Mind
- .gitignore 覆盖两个子目录
- Skills 归 Loom，笔记归 Vault

---

## 2026-06-25: 四顶层目录精简方案

**背景**：最初 9 顶层目录方案视觉负担重。

**决策**：精简为 Loom 3 + Vault 多学科，共 4 个可见顶层（raw/wiki/output + 学科目录）

> 注：此 2026-06-25 预拆分结构已过时，当前实际结构以 `AGENTS.md` §1 为准。

**依据**：用户反馈"视觉负担"

---
*（内容由AI生成，仅供参考）*
