---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_33264caf720e11f1897e5254002afed2
    ReservedCode1: Bms4KyFBSf82Z8E3U0pnKxd3+1UI9jGya1/6HbtnsH1W+/j9yeEEfkFVIVHh8WP13UIcnXoa6nzQWxjy51dEoHnQjqkvniPEHvwrYNzGKq7OmWkf5OnEUjt/hs253PsxHcBughbGonzBNMTRq5uUTGqKFM6zR6Dw1cG5glrDfUejmgDRztN4O0apoxY=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_33264caf720e11f1897e5254002afed2
    ReservedCode2: Bms4KyFBSf82Z8E3U0pnKxd3+1UI9jGya1/6HbtnsH1W+/j9yeEEfkFVIVHh8WP13UIcnXoa6nzQWxjy51dEoHnQjqkvniPEHvwrYNzGKq7OmWkf5OnEUjt/hs253PsxHcBughbGonzBNMTRq5uUTGqKFM6zR6Dw1cG5glrDfUejmgDRztN4O0apoxY=
---

# 自更新机制

> 文件系统是动态的，用户随时可能新增/删除/重命名目录。本机制确保 platforms/ 下的期望结构保持与实际一致。

---

## 触发条件

| # | 触发场景 | 说明 |
|---|---|---|
| 1 | Agent 执行 `ls` 扫描时发现新目录，**连续 ≥2 次**出现 | 避免临时目录（如挂载点、一次性解压）误触发 |
| 2 | 用户说「把这个放到 XX/」而 XX 不在期望结构中 | 用户的实际使用习惯已超出规范 |
| 3 | 用户显式说「目录结构变了」「我改了文件结构」「更新文件结构」 | 用户主动告知变更 |

---

## 执行流程

### 步骤 1：扫描实际文件系统

```
Agent 执行：
1. ls ~/（或平台对应根目录）获取顶层目录列表
2. 对每个自定义根目录（Data/ Development/ Tools/ Projects/ Research/），ls 获取二层结构
3. 记录完整目录树到临时文件
```

### 步骤 2：对比期望结构

```
将扫描结果与 platforms/<当前平台>.md 中的期望结构逐项对比：

扫描结果 ──对比──→ 期望结构
    │
    ├── 新增目录（扫描有，期望无）
    ├── 缺失目录（期望有，扫描无）
    └── 名称变化（两边有但名字不同，可能是重命名）
```

### 步骤 3：生成差异报告

```
## 文件结构差异报告（YYYY-MM-DD）

### 新增（扫描发现但期望结构中没有）
- ~/NewDir/          ← 首次发现于 YYYY-MM-DD，已连续出现 N 次

### 缺失（期望结构中有但扫描不到）
- ~/ExpectedDir/     ← 期望结构标记为存在，实际不存在

### 名称变化（可能被重命名）
- ~/OldName/ → ~/NewName/

### 建议
- 以上差异是否需要更新到文件结构规范？
```

### 步骤 4：询问用户

用 `ask_user` 工具展示差异报告，选项：
- 「是，全部更新」
- 「只更新新增项」
- 「暂不更新」

### 步骤 5：执行更新

用户确认后：
1. 更新 `references/platforms/<当前平台>.md` 对应章节
2. 在文件顶部的 changelog 记录本次变更日期和摘要
3. **绝不修改 SKILL.md 核心陷阱和工作流**——只有 platforms/ 文件需要更新

---

## 更新约束

| 约束 | 说明 |
|---|---|
| **只更新 platforms/** | SKILL.md 核心陷阱（§1）和工作流（§3-§7）不因目录变化而修改 |
| **每次记录 changelog** | 更新 platforms/xxx.md 时在文件顶部记录日期 + 变更摘要 |
| **不自动执行** | 必须用户确认后才写入，不能静默更新 |
| **最小改动** | 只更新变化的部分，不重写整个平台文件 |

---

## 目录分类规则

扫描到新目录时，按以下规则分类：

| 目录特征 | 分类 | 处理 |
|---|---|---|
| 大写开头、含明确软件名 | 自定义根目录候选 | 列入差异报告的新增项 |
| `.` 开头（dotfile 目录） | 系统和工具配置 | **忽略**，不列入差异报告 |
| macOS 系统目录（`Library/` `Applications/` 等） | 系统目录 | **忽略** |
| 已知临时目录（`tmp/` `temp/` 等） | 临时目录 | **忽略** |
| 其他无法判断的 | 待确认 | 列入差异报告，标注「待确认」 |

---

## changelog 格式

每次更新 platforms/xxx.md 时，在文件顶部添加：

```markdown
<!--
changelog:
- 2026-XX-XX: 新增 ~/NewDir/（用户确认），移除 ~/DeletedDir/（已不存在）
- 2026-06-27: 初始版本，基于实际扫描
-->
```

---

*创建于 2026-06-27，随 filesystem v3.0.0 发布*
*（内容由AI生成，仅供参考）*
