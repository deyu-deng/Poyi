---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_52778832788e11f1b3d35254007bceed
    ReservedCode1: Mj0HDq5WfV1a4ufV0lV41USacWpd2FYorAe9nBn2aCUW2kzLB0vhsK2Cmhw/1AnHuZ+6JZoaGqNmDZ6C1d0TcDEI68FbUHJ1ecL3emGSkOtOyRiT8WRLNbZEddqPcloHIz4y69+AmEAHBK07zRllh6emO10rUsauKedsTH3F5MIIRNEQV0HOCKmisfo=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_52778832788e11f1b3d35254007bceed
    ReservedCode2: Mj0HDq5WfV1a4ufV0lV41USacWpd2FYorAe9nBn2aCUW2kzLB0vhsK2Cmhw/1AnHuZ+6JZoaGqNmDZ6C1d0TcDEI68FbUHJ1ecL3emGSkOtOyRiT8WRLNbZEddqPcloHIz4y69+AmEAHBK07zRllh6emO10rUsauKedsTH3F5MIIRNEQV0HOCKmisfo=
---

---
title: log
created: 2026-07-06 00:25:55
---

# Wiki 变更日志

## 2026-07-06 00:25:55 — AI Ingest 首次运行

- 原料：`2026-07-05/knowledge.json`（aggregate_win.py v4.0 产出，7域54会话21130条消息）
- 类型：全量首次填充
- 创建页面：Agent-数字分身.md, 私域内容运营.md, Mind-系统审计.md, Courses-模块化管理.md, Loom-消化管线.md, 定时任务生态.md, HarmonyOS-开发.md
- 清理：删除 Phase 1 中 v5 正则脚本遗留的 261 个低质量 .md 文件
- 规范：claude-obsidian Karpathy LLM Wiki 架构
*（内容由AI生成，仅供参考）*

## 2026-08-16 — Mind 每日消化（Mac+Win 合并）首次运行
- 原料：digested/2026-08-16/_sessions_extract.json（20 会话，Mac+Win 合并）
- 提炼：decisions 7 / preferences 3 / knowledge 8
- 写回：decisions.json / preferences.json / knowledge.json
- 说明：统一聚合脚本 aggregate_unified.py 取代双机互相覆盖的旧架构；此前回流自 2026-07-06 停滞，今日恢复。
