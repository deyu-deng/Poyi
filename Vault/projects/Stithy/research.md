---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_c218399c964911f1ac84525400f8a581
    ReservedCode1: P4arzE/JtqgYJN7rVldqgNPNzF9KRJPoOkrMZOmDEdm7lO+Qm0D4DJ234xPbwPuyPTZIkl0duWhMpBy+R4LvAx5KDlFUM2/N0SMk+yngQzLN/OG0I2GzG/ArNFpHNP72JU1ZzdTdaHtNpk39nOILDLy+Heylmv7cd5CUT7ItzGyBXCRYaBwDm1q3ddw=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_c218399c964911f1ac84525400f8a581
    ReservedCode2: P4arzE/JtqgYJN7rVldqgNPNzF9KRJPoOkrMZOmDEdm7lO+Qm0D4DJ234xPbwPuyPTZIkl0duWhMpBy+R4LvAx5KDlFUM2/N0SMk+yngQzLN/OG0I2GzG/ArNFpHNP72JU1ZzdTdaHtNpk39nOILDLy+Heylmv7cd5CUT7ItzGyBXCRYaBwDm1q3ddw=
---

# Stithy · 调研

> 技术调研与设计权衡记录，随项目推进更新。

## 立项背景（2026-08-12）
选择编程语言系统而非其他底层方向的原因：
- 存储引擎 / TCP 栈覆盖 CS 知识面更窄，语言系统覆盖编译原理 + 体系结构 + PLT 三大核心
- 每个阶段都逼迫做设计决策（指令集 / 类型规则 / GC 策略），这些是 AI 时代最保值的技能
- 求职价值集中于编译器 / 数据库内核 / 基础架构方向

## AI 时代的保值度分析
- **不过时**：系统设计权衡、调试根因、性能优化、并发选型、安全建模、协议设计
- **易过时**：从规格到代码的翻译环节（AI 最擅长）
- **结论**：项目重心放在"做决策、查根因、理解物理世界"，而非"写代码"

## 命名调研（2026-08-12）
目标：不重名 + 与 Forge 锻造主题同脉 + 配得上"性能不低于 C"的野心。
- 已占用候选：Bloom / Ferrum / Sinter / Quench / Anvil / Temper / Wrought / Ingot / Etch / Vulcan / Hearth（均有语言或项目占用）
- **选定：Stithy**（古英语"铁砧/铁匠铺"，/ˈstɪði/）—— 无任何编程语言占用，与 Forge 形成"场所 vs 动作"呼应
- 弃用：Whetstone（有著名基准测试占用）、Tuyere（发音拗口）
- 配套宏伟目标：性能对标 C/Rust、自举、零依赖手写（不用 LLVM）

## 待调研问题
- [ ] Rust vs Zig 对编译器项目的适用性对比
- [ ] NaN-boxing vs tagged union 在现代 CPU 上的性能差异
- [ ] flat closure vs linked closure vs display closure 选型
- [ ] Copying GC 的 Cheney 算法在现代硬件上的表现
- [ ] Go 1.5 自举过程中的关键决策复盘
*（内容由AI生成，仅供参考）*
