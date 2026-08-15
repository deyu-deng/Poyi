# Vaelis · 调研与灵感

（按日期倒序。AI 调研标注 `[AI调研]`,个人灵感标注 `[灵感]`）

## 2026-07-19

### [AI调研] aigw 适配器现状与缺口
- 来源:本地验证 + `aigw/ANTIGRAVITY_VERIFIED.md`
- 要点:Antigravity 适配器已真·端到端跑通并验证消费真实额度(26 项构造测试 + 网关 REST 实测全绿);Cursor / Workbuddy 适配器仍开箱未验证(Cursor 社区成熟路线是浏览器 Cookie 转发 + 多账号轮询,Workbuddy host 未知)。属厂商 ToS 灰区,建议做账号隔离 + 限速。

### [AI调研] 跨平台构建的真实分叉点
- 来源:`apps/desktop` 构建脚本(stage-native-deps / before-pack / run-electron-builder / notarize)
- 要点:构建期按平台分的是 node-pty 原生二进制、签名公证、安装包格式;Python 后端运行时 bootstrap 进 `HERMES_HOME` venv,不在构建产物内;node-pty 无 universal 预编译,mac universal 包需手动 lipo 合并。

### [灵感] Mind 原生适配
- 要点:`plugins/memory/mind/` MemoryProvider 插件已搭框架(零核心改动),等待评审后实现真实同步逻辑(P0 provider / P1 +/mind skill / P2 向量增强)。方案见 `docs/MIND_ADAPTER_PLAN.md`。
