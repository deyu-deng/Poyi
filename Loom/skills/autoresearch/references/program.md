---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_b73879cc78e011f1a7da5254006c9bbf
    ReservedCode1: R+jhiolWHkAwOWEr02LPan2ORLCfJXMMU/PCUJxuuJI3SorZrQNu+ORCwdNdRaXkeV0CBlNAreIFQT9GpY9NgOpaxLX9tDzgjpNDsKRFgx9e65UZOXpoPouIlXJFli1moxi6eFuqBs3Td4CWXsFBcjVnT7KOVpKg3PYPp7qcgB5zqnU5XglekgReoeQ=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_b73879cc78e011f1a7da5254006c9bbf
    ReservedCode2: R+jhiolWHkAwOWEr02LPan2ORLCfJXMMU/PCUJxuuJI3SorZrQNu+ORCwdNdRaXkeV0CBlNAreIFQT9GpY9NgOpaxLX9tDzgjpNDsKRFgx9e65UZOXpoPouIlXJFli1moxi6eFuqBs3Td4CWXsFBcjVnT7KOVpKg3PYPp7qcgB5zqnU5XglekgReoeQ=
---

# Research Program

本文件配置 autoresearch 循环。每次运行前读取。可编辑以匹配你的领域和研究风格。

---

## 搜索目标

每次研究会话的默认目标：

- 找到权威来源（优先：.edu、同行评审论文、官方文档、一手资料、知名出版物）
- 提取关键实体（人物、组织、产品、工具）
- 提取关键概念和框架
- 记录来源间的矛盾
- 识别开放问题和研究缺口
- 优先最近 2 年的来源，基础性主题除外

---

## 置信度评分

归档时为每个断言标注置信度：

- **high**：多个独立权威来源一致确认
- **medium**：单一优质来源，或来源部分一致
- **low**：推测、观点文章、单一非正式来源，或断言未经验证

事实类断言始终标注来源日期。标记 3 年以上的来源为可能过时。

---

## 循环约束

- 每话题最大搜索轮数：**3**
- 每会话最大 wiki 页面数：**15**
- 每轮最大抓取源数：**5**
- 若达到最大页面数时循环未完成：归档已有内容，在 Open Questions 中标注跳过内容

---

## 输出风格

- 陈述式，现在时
- 每项非自明断言标注引用：`(Source: [[Page]])`
- 短页面：200 行以内。超出则拆分
- 禁止模糊语言（"似乎"、"可能"、"也许"）
- 不确定时明确标注：`> [!gap] This claim needs verification.`

---

## 领域备注

[在此添加领域专用指令。示例：]

AI/技术研究：
- 优先：arXiv、官方 GitHub 仓库、官方产品文档、高 karma 的 Hacker News 讨论
- 注意：LLM 基准测试常被刷分：排行榜声明视为 low confidence，除非独立验证

商业/市场研究：
- 优先：公司财报、Crunchbase、Bloomberg、经验证的行业报告
- 标注：新闻稿无独立验证时视为 low confidence

学术/健康研究：
- 优先：PubMed、Cochrane 综述、同行评审临床试验
- 始终标注：样本量、研究类型（RCT vs 观察性）、时效性

---

## 排除项

以下不作为高置信度来源引用：
- Reddit 帖子或论坛（仅用作指向一手源的指针）
- 社交媒体帖子
- 无日期的网页
- 自身不引用断言的来源
*（内容由AI生成，仅供参考）*
