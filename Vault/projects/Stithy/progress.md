---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_c0f0ac27964911f1ac84525400f8a581
    ReservedCode1: FaeaazDUm8av5RI9co4Sy8KCy975sas/F4YcdNZ6aRzn9GGzUC6JOmWL2NBVDDf2+hsYMiJFvLRL/UX/4X+B2MwI1RbQ7XRhw+SHlIJNqs0U21e3vYAN/0xtBgDmV2MJ0ZsSOcpQFqs4zALIIOyKagEua1CPWUptgqeedD/Esfc6zORl47nYrbRObi0=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_c0f0ac27964911f1ac84525400f8a581
    ReservedCode2: FaeaazDUm8av5RI9co4Sy8KCy975sas/F4YcdNZ6aRzn9GGzUC6JOmWL2NBVDDf2+hsYMiJFvLRL/UX/4X+B2MwI1RbQ7XRhw+SHlIJNqs0U21e3vYAN/0xtBgDmV2MJ0ZsSOcpQFqs4zALIIOyKagEua1CPWUptgqeedD/Esfc6zORl47nYrbRObi0=
---

# Stithy · 进度

## [2026-08-12] — 项目立项
### ✅ 完成
- [x] 项目在 Mind 系统中建档（plan.md / progress.md）
- [x] 明确项目形态：从零手写编译器 + VM + GC，AI 仅顾问，完全手写
- [x] 六阶段路线图确定（VM → Parser → 类型推断 → 代码生成 → GC → JIT+自举）
- [x] 技术选型倾向：Rust 或 Zig；先字节码后 JIT；HM 类型推断起步

### 🔄 进行中
- [ ] 无

### 🚧 阻塞
- [ ] 无

## [2026-08-12] — 命名定案
### ✅ 完成
- [x] 语言名与项目名统一为 **Stithy**（/ˈstɪði/，古英语"铁砧/铁匠铺"，与 Forge 同源）
- [x] 全库检索验证无编程语言占用，备选 Whetstone / Tuyere 弃用
- [x] 宏伟目标定案：性能对标 C/Rust、自举、零依赖手写（不用 LLVM 后端）
- [x] 项目目录 Forge → Stithy，文档同步更新

### 📋 待办
- [ ] 确定实现语言（Rust vs Zig 二选一）
- [ ] 阶段一：设计指令集草案（指令数量、load/store 是否带类型）
- [ ] 阶段一：值表示方案（tagged union vs NaN-boxing）
- [ ] 阶段一：手写字节码跑通斐波那契递归
*（内容由AI生成，仅供参考）*
