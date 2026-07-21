# Vaelis · 进度

## [2026-07-19] — 文档对齐现状
### ✅ 完成
- [x] 重写 `Vault/projects/Vaelis` 下 plan / progress / research,从过时的「Tauri 2 + LangGraph 工作台(Plobi)」描述校正为当前真实架构(Hermes Agent fork:Electron 40 + React 19 + aigw 网关 + electron-builder)

### 🔄 进行中
- [ ] `mac` 分支持续开发(Mac 侧功能、去品牌化收尾)
- [ ] Windows Agent 在独立分支并行开发

### 🚧 阻塞 / 待定
- [ ] `website/` 文档内容从 Hermes 改写为 Vaelis(约 98 篇 Hermes 特性文档,大块任务)
- [ ] `prebuild.mjs` 的 skills-index 端点改为 Vaelis 自有端点或移除
- [ ] `favicon.*` 换成 Vaelis 图标
- [ ] 决定是否删除本地 `backup/`(69M 旧 Plobi 归档)
- [ ] 发布前把 `mac` merge 回 `main`,并从 `main` 出双平台构建

### 📋 近期已完成(复核)
- [x] 2026-07-13 aigw Antigravity 适配器端到端验证通过,真实消费额度(26 项构造测试 + 网关 REST 实测全绿)
- [x] 2026-07-14 全量历史重写为 fresh-root 单提交 `5b874fb5c`;删 `vaelis-dev` 重建 `deyu-deng/Vaelis`;建 `mac` 分支;`website/` rebrand 推 `mac`(`e289b4daf`)
- [x] 2026-07-16 梳理构建 / 跨平台差异(node-pty 原生、electron-builder 签名、Python 运行时 bootstrap)
