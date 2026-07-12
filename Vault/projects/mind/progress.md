# Mind · 进度与待办

> 任务级进度看板。定量健康分见 `Loom/meta/IDEAL.md`；系统规格见 `Loom/meta/AGENTS.md`。
> 更新节奏：每次结构性推进后同步此处。

---

## 已完成 ✅

| 项 | 内容 | 状态 |
|---|---|---|
| P1 wiki 充实 | entities（SRTP / Cursor / Antigravity）+ sources（Aminer）真实页，注册进 INDEX | 已提交 + 已推送 |
| P2 chat-log 管线 | cursor WAL 锁修复；aggregate_mac.py（幂等）/ digest_helper.py；launchd 3:00 机械聚合 + WorkBuddy 4:00 语义消化；21 天全消化 lag=0 | 已提交 + 已推送 |
| 元项目登记 | Mind 作为项目进入 `Vault/projects/`，建立 plan.md + progress.md 看板；AGENTS.md §1 与 projects/INDEX.md 已同步 | 本次进行中 |

## 待办 🔲（按优先级）

### 高优先级 — 基础设施神经系统（补 claude-obsidian 领先的缺口）
- [ ] **transport 抽象层**：替代直接文件 I/O，支撑后续接 App / Web 端
- [ ] **wiki-lock + hooks**：PostToolUse hook 生命周期触发（ingest / save 自动跑）
- [ ] **verifier sub-agent**：pre-commit 审计，防止矛盾 / 幽灵目录回流
- [ ] **hybrid retrieval**：BM25 + contextual prefix + cosine rerank（大规模 Vault 检索精度）

### 中优先级 — 能力补全
- [ ] **Canvas 可视化**：JSON Canvas 1.0（Mind 最大功能盲区）
- [ ] **wiki-mode 四模式**：LYT / PARA / Zettelkasten / Generic 自适应
- [ ] **多模型客户端**：不止 Marvis

### 低优先级 — 卫生
- [ ] 清理 `Vault/projects/claude-obsidian-source/` 空目录（借来的源码从未 vendor，幽灵目录）
- [ ] 统一 Windows 脚本硬编码 `D:/Mind` → `<MIND_ROOT>`（非 mac 关键路径，但破坏平台中立）
- [ ] 补 vendor `claude-obsidian` 源码到 claude-obsidian-source/（若决定保留借鉴溯源）

## 阻塞 / 风险

- 语义消化依赖 WorkBuddy App 在每日 4:00 运行；若当天未开，最迟次日补（滞后 ≤1 天，符合 P2 标准）。
- 无 transport 抽象前，批量并发写 Vault 有数据竞争风险（当前单用户单会话，暂不触发）。
