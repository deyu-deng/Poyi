# Forge · 进度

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

### 📋 待办
- [ ] 确定实现语言（Rust vs Zig 二选一）
- [ ] 阶段一：设计指令集草案（指令数量、load/store 是否带类型）
- [ ] 阶段一：值表示方案（tagged union vs NaN-boxing）
- [ ] 阶段一：手写字节码跑通斐波那契递归
