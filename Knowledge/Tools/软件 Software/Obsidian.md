---
id: note-20260503-mlhd
title: Obsidian
type: note
tags:
  - tools
  - obsidian
  - 笔记
  - 双链笔记
concepts:
  - Obsidian插件
  - Vault
  - 双链笔记
  - Markdown
  - 标签系统
  - 知识管理
related: []
source: user
created_at: '20260503'
updated_at: '20260503'
confidence: 1.0
summary: Obsidian笔记软件使用笔记
---

# Obsidian 完整使用指南

## 一、核心理念

Obsidian 是基于本地 Markdown 文件的双链笔记软件。核心哲学：

- **本地优先**：所有笔记是纯 Markdown 文件，存储在本地，永久可控
- **双向链接**：笔记之间通过 `[[链接]]` 建立关系，形成知识网络
- **图谱视图**：可视化笔记之间的链接关系，发现知识和洞察
- **可扩展性**：丰富的插件生态，按需定制工作流

**Vault（仓库）**：一个文件夹即一个 Obsidian 仓库，包含所有 `.md` 文件和配置。

## 二、Markdown 编辑

### 2.1 基础语法

```markdown
# 一级标题
## 二级标题
### 三级标题

**粗体**
*斜体*
~~删除线~~
==高亮==

- 无序列表
1. 有序列表
- [ ] 待办事项
- [x] 已完成

> 引用块

`行内代码`

​```python
# 代码块
print("hello")
​```
```

### 2.2 Obsidian 特有语法

```markdown
# 内部链接
[[笔记名]]
[[笔记名|显示别名]]
[[笔记名#标题]]
[[笔记名#^段落ID]]

# 嵌入内容
![[笔记名]]         # 嵌入整篇笔记
![[笔记名#标题]]    # 嵌入某标题下内容
![[image.png|300]]  # 嵌入图片并设宽度

# 标签
#标签名
#标签/子标签

# Callout 标注块
> [!note] 标题
> 内容

> [!warning] 注意
> 重要提醒
```

### 2.3 Callout 类型大全

| 类型 | 图标 | 适用场景 |
|:---|:---|:---|
| `note` | 笔 | 一般性说明 |
| `info` | 信息 | 补充信息 |
| `tip` / `hint` | 火焰 | 技巧提示 |
| `success` / `check` | 对勾 | 完成确认 |
| `warning` / `caution` | 警告三角 | 注意事项 |
| `danger` / `error` | 闪电 | 危险警告 |
| `question` / `help` | 问号 | 提出问题 |
| `example` | 列表 | 案例展示 |
| `quote` / `cite` | 引号 | 引用 |
| `abstract` / `summary` | 文档 | 摘要总结 |

自定义标题和折叠：`> [!note]- 折叠块`（初始折叠）

### 2.4 编辑器快捷键

| 快捷键 | 功能 |
|:---|:---|
| `Ctrl+E` | 切换编辑/阅读模式 |
| `Ctrl+N` | 新建笔记 |
| `Ctrl+P` | 命令面板（核心入口） |
| `Ctrl+O` | 快速切换笔记 |
| `Ctrl+Shift+F` | 全局搜索 |
| `Ctrl+,` | 打开设置 |
| `Ctrl+Enter` | 在下方打开待办 |
| `Ctrl+Shift+D` | 当前行下插入模板中的日期 |
| `Ctrl+拖拽` | 分栏显示 |

## 三、双链与知识图谱

### 3.1 建立链接

```markdown
# 方式一：直接输入
[[认知心理学]]

# 方式二：拖拽文件到编辑器

# 方式三：从反向链接面板选择
```

### 3.2 链接最佳实践

| 原则 | 说明 |
|:---|:---|
| **笔记原子化** | 一篇笔记只讲一个概念 |
| **链接即导航** | 善用链接而非文件夹层级组织知识 |
| **MOC (Map of Content)** | 创建索引笔记，链接相关主题的所有笔记 |
| **同义词合并** | 为同一概念的不同名称创建 alias 或重定向 |

### 3.3 MOC 模板示例

```markdown
# 认知科学 MOC

## 核心概念
- [[认知心理学]] — 信息加工视角
- [[认知神经科学]] — 脑机制研究
- [[认知语言学]] — 语言与认知关系

## 重要理论
- [[加工层次理论]]
- [[双重编码理论]]
- [[具身认知]]

## 待探索
- [[意识研究]]
```

### 3.4 图谱视图

| 功能 | 操作 |
|:---|:---|
| 打开图谱 | 左侧栏 → 图谱视图 或 `Ctrl+G` |
| 局部图谱 | 笔记中点击"更多选项" → 打开局部图谱 |
| 筛选 | 按标签/路径/文件名过滤节点 |
| 分组 | 按文件夹/标签等给节点着色分组 |

**图谱实用技巧**：定期查看局部图谱，发现与自己当前主题相关的"孤立笔记"。

## 四、标签系统与元数据

### 4.1 标签策略

```markdown
# 扁平标签
#todo #in-progress #done

# 层级标签（推荐）
#status/todo
#status/in-progress
#status/done

# 类型标签
#type/note         # 原子笔记
#type/moc           # 内容地图
#type/literature    # 文献笔记
#type/daily         # 日记

# 领域标签
#domain/psychology
#domain/programming
#domain/design
```

### 4.2 YAML Frontmatter

```yaml
---
title: 笔记标题
date: 2025-06-19
tags:
  - status/in-progress
  - domain/ai
aliases:
  - 别名1
  - 别名2
cssclass: custom-style
---
```

Frontmatter 可与 Dataview 插件配合实现数据库式查询。

## 五、核心插件生态

### 5.1 官方核心插件（推荐开启）

| 插件 | 功能 |
|:---|:---|
| **标签面板** | 按标签浏览笔记 |
| **大纲** | 显示当前笔记的标题大纲 |
| **反向链接** | 显示引用当前笔记的所有笔记 |
| **出链** | 显示当前笔记链接到的其他笔记 |
| **星标** | 收藏重要笔记 |
| **日记** | 每日笔记（Daily Notes），可设模板 |
| **模板** | 插入预设模板内容 |
| **命令面板** | `Ctrl+P` 统一入口 |
| **文件恢复** | 快照历史，防止误删 |
| **工作区** | 保存和加载面板布局 |
| **幻灯片** | 笔记直接演示 |

### 5.2 必装社区插件

| 插件 | 功能 | 推荐理由 |
|:---|:---|:---|
| **Dataview** | 用查询语言索引和展示笔记数据 | 将 Obsidian 变为个人数据库 |
| **Calendar** | 可视化日历，点击日期打开日记 | 日记管理的视觉入口 |
| **Excalidraw** | 手绘风格的白板绘图 | 思维导图、流程图的完美方案 |
| **Kanban** | 看板视图管理任务 | 项目管理利器 |
| **Templater** | 高级模板引擎，支持 JS 脚本 | 比内置模板强大得多 |
| **Quick Add** | 快速捕获想法到指定笔记 | 移动端尤其好用 |
| **Style Settings** | 主题样式精细化调整 | 配合主题使用 |
| **Commander** | 自定义按钮和宏命令 | 效率狂魔必备 |
| **Advanced Tables** | 表格编辑增强（Tab/Enter 自动对齐） | 提升表格编辑效率 |
| **Obsidian Git** | 自动 Git 备份 | 版本控制+安全备份 |
| **Pandoc Plugin** | 导出为 docx/pdf/LaTeX 等格式 | 学术写作必备 |
| **Emoji Toolbar** | Emoji 快速选择插入 | 装饰和分类标记 |

### 5.3 Dataview 快速入门

```
​```dataview
TABLE file.ctime as "创建时间", file.mtime as "修改时间"
FROM #status/in-progress
SORT file.mtime DESC
LIMIT 10
​```

​```dataview
LIST
FROM "Notes"
WHERE contains(tags, "todo")
​```

​```dataview
TASK
FROM #project
WHERE !completed
GROUP BY file.link
​```
```

**Dataview 常用元数据字段**：

| 字段 | 含义 |
|:---|:---|
| `file.name` | 文件名 |
| `file.link` | Markdown 链接 |
| `file.path` | 完整路径 |
| `file.ctime` | 创建时间 |
| `file.mtime` | 最后修改时间 |
| `file.tags` | 所有标签 |
| `file.tasks` | 所有任务 |
| `file.size` | 文件大小 |

## 六、工作流配置

### 6.1 PARA 方法（推荐）

```
Vault/
├── 0-Inbox/          # 收件箱：快速捕获，待整理
├── 1-Projects/       # 项目：有明确截止日期的任务组
├── 2-Areas/          # 领域：持续关注的责任范围
├── 3-Resources/      # 资源：感兴趣的主题和参考资料
├── 4-Archives/       # 归档：已完成或不再活跃
└── Templates/        # 模板文件夹
```

### 6.2 Zettelkasten（卡片盒笔记法）

```
核心原则：
1. 原子化：一篇笔记 = 一个想法
2. 链接：每篇笔记至少链接到另一篇
3. 用自己的话写：理解后再写，非复制粘贴
4. 建立连接：笔记的价值在于与其他笔记的关系

三种笔记类型：
- 闪念笔记（Fleeting）：脑中闪现的想法 → 尽快转为永久笔记
- 文献笔记（Literature）：阅读时记录，用自己的话总结
- 永久笔记（Permanent）：经过思考的独立想法单元
```

### 6.3 日记模板

```markdown
---
tags: [daily]
---

# {{date}}

## 今日目标
- [ ] 目标1
- [ ] 目标2

## 记录
-

## 反思
-

## 收集
-
```

配合 Templater 插件：`<% tp.date.now("YYYY-MM-DD") %>` 插入动态日期。

### 6.4 定期回顾

```
每周回顾模板：
- 本周完成的任务
- 积累的待处理闪念笔记
- 需要关联的孤立笔记
- 下周重点目标
```

## 七、同步方案

| 方案 | 优点 | 缺点 | 推荐场景 |
|:---|:---|:---|:---|
| **Obsidian Sync** | 官方支持，端到端加密，版本历史 | 付费 $5/月 | 追求省心的付费用户 |
| **iCloud** | macOS/iOS 免费内置 | 非 Apple 设备不可用；偶有冲突 | Apple 生态用户 |
| **Git** | 免费，完整版本控制 | 移动端不便；有冲突解决成本 | 技术用户、团队协作 |
| **Syncthing** | 免费开源，P2P 同步 | 初始配置略复杂 | 隐私敏感用户 |
| **OneDrive/Google Drive** | 免费，跨平台 | 可能有同步延迟和冲突 | 轻度用户 |
| **Remotely Save** | 社区插件，支持多种云存储 | 依赖第三方服务 | 需要灵活选择云服务的用户 |

### Git 同步设置建议

```bash
# .gitignore
.obsidian/workspace.json
.obsidian/workspace-mobile.json
.obsidian/plugins/obsidian-git/data.json
.trash/

# 提交脚本（配合 Obsidian Git 插件自动化）
git add . && git commit -m "auto: $(date)" && git push
```

## 八、外观定制与主题

### 8.1 推荐主题

| 主题 | 风格 |
|:---|:---|
| **Minimal** | 极简主义，高度可定制 |
| **Blue Topaz** | 中文友好，功能丰富 |
| **AnuPpuccin** | 柔和配色，多风格变体 |
| **Prism** | 高对比度，适合长时间阅读 |
| **Things** | macOS Things 风格，清爽 |
| **Catppuccin** | 低对比度柔和配色 |

### 8.2 自定义 CSS Snippets

`.obsidian/snippets/` 目录下放置 `.css` 文件，在设置 → 外观中启用。

```css
/* 示例：调整正文行高 */
.markdown-preview-view p {
  line-height: 1.8;
}

/* 示例：隐藏特定文件夹的笔记计数 */
.nav-folder[data-path="Templates"] .nav-file-title-content {
  /* ... */
}
```

## 九、性能优化

| 方案 | 适用情况 |
|:---|:---|
| 关闭未使用的社区插件 | 启动速度慢 |
| 限制 Dataview 查询数量 | 含大量 Dataview 的笔记加载卡顿 |
| 减少大尺寸图片 | 预览模式渲染慢 |
| 拆分超大 Vault | 笔记数 > 10000 |
| 禁用硬件加速 | 界面渲染异常（设置 → 外观） |
| 定期清理 `.trash` | 磁盘占用过大 |

---

> 参考：Obsidian 官方帮助文档, How to Take Smart Notes (Sönke Ahrens), Building a Second Brain (Tiago Forte), Obsidian Community Forum
