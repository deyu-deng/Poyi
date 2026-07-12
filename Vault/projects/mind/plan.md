# Mind · 项目计划

> 本文件夹是 **Mind 系统自身开发的进度看板**。
> 权威规格不在这里：`Loom/meta/AGENTS.md`（唯一入口）与 `Loom/meta/IDEAL.md`（完成标准）才是事实源。
> 这里只放人类视角能快速扫读的 plan / progress，方便在 `Vault/projects/` 一处看全所有推进中的项目。

---

## 这是什么

Mind 是一个**能自我维持的个人知识操作系统**（personal knowledge OS），不是文件仓库。
价值链路：无摩擦捕获（对话 / 想法 / 学习）→ 可链接可复利的知识 → 主动辅助学习与项目管理。

- 仓库根 `/Users/ciel/Mind` 即 Mind 本身。
- 双轨架构：**Loom**（AI 管理：技能 / 产物 / 日志 / 脚本）+ **Vault**（人+AI 协作：Obsidian 笔记 / 项目 / 日记），零污染分离。

## 目标（对标）

基于 `Loom/wiki/reports/claude-obsidian-vs-mind-2026-06-30.md` 的第一性原理审计：
成为 **claude-obsidian 的全面超集 + 教育/生产力增强**——

- 继承其核心 Wiki 能力（ingest / query / lint / save / autoresearch）
- 补齐其领先的底层基础设施（transport 抽象、多 writer 安全、hybrid retrieval、hooks、sub-agent verifier、Canvas、wiki-mode 四模式）
- 保留 Mind 独有基因（english / review / exam 学习增强；Loom+Vault 双轨）

## 当前健康分（详见 IDEAL.md，2026-07-10 速览）

| 维度 | 现状 / 10 |
|---|---|
| 结构自洽 | ~7 |
| 内容密度 | ~7 |
| 管线运转 | ~8 |
| 新鲜度 | ~5 |
| 可信度 | ~7 |

## 路线图（按优先级，取自审计报告「高优先级补全」）

1. **基础设施神经系统**（最痛、成本可控）
   - transport 抽象层（替代直接文件 I/O）
   - wiki-lock + PostToolUse hook 生命周期
   - verifier sub-agent（pre-commit 审计）
2. **Hybrid Retrieval**：BM25 + contextual prefix + cosine rerank 三层管线
3. **Canvas 可视化**：JSON Canvas 1.0 规范
4. **wiki-mode 四模式**：LYT / PARA / Zettelkasten / Generic 自适应路由
5. **多模型客户端**：不止 Marvis，接 Claude / Gemini / Cursor 等

## 已完成里程碑

- **P1**：wiki 三目录（comparisons / entities / sources）充实真实实体/来源页（SRTP / Cursor / Antigravity / Aminer），已提交推送。
- **P2**：mac chat-log 消化管线闭环（修 cursor WAL 锁、建 aggregate_mac.py / digest_helper.py、launchd 每日 3:00 机械聚合、WorkBuddy 每日 4:00 语义消化；21 天全消化 lag=0），已提交推送。
- **元项目登记**：Mind 作为项目进入 `Vault/projects/`，本看板建立（本次）。
