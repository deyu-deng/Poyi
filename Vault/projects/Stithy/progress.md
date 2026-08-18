# Stithy — Progress

> 最后更新：2026-08-18

## Status
- 阶段：阶段一（字节码虚拟机）· 准备期
- 进行中：hello world 跑通 + CSAPP 第 1 章（周一遗留，今日补）
- 阻塞：无
- 下一步：CSAPP 第 2 章 + Rust book ch1-2（后续排期待定）

## Sprint

### Week 1（08-17 ~ 08-23）地基启动 + Rust 入门
| 日期 | 任务 | 状态 |
|------|------|------|
| 周一 08-17 | 装 Rust（rustup）+ 环境搭建；CSAPP 第 1 章；hello world | ☐ |
| 周二 08-18 | CSAPP 第 2 章；Rust book ch1-2 | ☐ |
| 周三 08-19 | CSAPP 第 3 章第一部分；Rust book ch3 | ☐ |
| 周四 08-20 | K&R 指针与数组（ch5）；Rust book ch4 所有权（本周重点） | ☐ |
| 周五 08-21 | 小 C 程序 + 手画调用栈帧；Rust book ch5 | ☐ |
| 周六 08-22 | CSAPP 第 3 章栈帧精读；Rust book ch6 enum+match（本周重点） | ☐ |
| 周日 08-23 | 周复盘：画栈帧图 + Rust enum 表达式求值 v0 | ☐ |

后续冲刺（W2-W6：内存模型 / Rust 深化 / CI 预演 / VM 核心 / 斐波那契收尾）滚动展开。

## Log

### 2026-08-18
- 完成：Rust 环境搭建（rustup 安装完成）
- 待办：hello world 未跑通；CSAPP 第 1 章未开始阅读

### 2026-08-17
- 完成：6 周每日行动安排建立；三件套按新模板（英文标题）重构
- 决策：项目文档标准标题统一英文单词（Goal/Roadmap/Status/Sprint/Log/Notes/TODO）

### 2026-08-14
- 决策：实现语言定案 **Rust**（所有权 + 模式匹配适合 AST 与 VM，生态成熟；理由见 research.md）
- 完成：开工规划（补地基 → 语言上手 → CI 预演 → 阶段一开工）

### 2026-08-12
- 决策：语言名与项目名统一为 **Stithy**（/ˈstɪði/，古英语"铁砧/铁匠铺"，与 Forge 同源）
- 完成：全库检索无编程语言占用；宏伟目标定案（性能对标 C/Rust、自举、零依赖）
- 完成：项目立项，六阶段路线图确定（VM → Parser → 类型推断 → 代码生成 → GC → JIT+自举）
*（内容由AI生成，仅供参考）*
