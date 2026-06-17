---
name: inbox
version: 1.4.0
description: "消息中枢：聚合消息扫描、热点雷达、机会挖掘三个子模块。加载本 skill 后，Agent 按用户意图路由到对应子模块。触发词：'待办'、'热点'、'机会'、'今日要做'、'今天有什么活动'。"
metadata:
  scope: D:\\Cloud\\Vault\\Skills\\inbox\\
  depends_on: profile
  supersedes: message-digest + info-radar + opportunity-scout
---

# Daily Info — 每日信息中枢

> **三模块统一入口。原 message-digest / info-radar / opportunity-scout 已整合。**
> **加载本 skill 后，按用户意图选择对应子模块执行。**

---

## 子模块路由

| 用户意图 | 加载子模块 | 文件 |
|---|---|---|
| "今天要做什么"、"待办"、"DDL"、"提醒我" | digest | `modules/digest.md` |
| "有什么热点"、"AI 新工具"、"赛车新闻" | radar | `modules/radar.md` |
| "有什么比赛"、"讲座"、"招募"、"机会" | scout | `modules/scout.md` |
| 模糊（"今天怎么样"） | 三模块都跑 | 各自独立执行 |

---

## 三模块边界（严防重复）

| 内容类型 | digest（待办） | radar（热点） | scout（机会） |
|---|---|---|---|
| 考试时间 / 作业 DDL | ✅ | ❌ | ❌ |
| 填表 / 交材料 / 谈话 DDL | ✅ | ❌ | ❌ |
| 缴费 / 退款 DDL | ✅ | ❌ | ❌ |
| 课程 / 结课安排 | ✅ | ❌ | ❌ |
| 入党 / 党务内部通知 | ✅ | ❌ | ❌ |
| 支教 / 志愿活动安排 | ✅ | ❌ | ❌ |
| FSAE / 赛车报道 | ❌ | ✅ | ❌ |
| 固态电池 / 储能技术 | ❌ | ✅ | ❌ |
| AI / 新工具发布 | ❌ | ✅ | ❌ |
| 效率工具 / 学习方法 | ❌ | ✅ | ❌ |
| 设计 / 创意资源 | ❌ | ✅ | ❌ |
| 比赛报名通知 | ❌ | ❌ | ✅ |
| 科研 / SRTP 招募 | ❌ | ❌ | ✅ |
| 奖学金 / 评优申报 | ❌ | ❌ | ✅ |
| 讲座 / 论坛 / 科技节 | ❌ | ❌ | ✅ |
| 实践项目招募 | ❌ | ❌ | ✅ |
| 暑研 / 实习招募 | ❌ | ❌ | ✅ |

**黄金法则**：
- 有 DDL / 时间锚点 / 必须行动 → digest
- 纯新闻 / 知识 / 启发 → radar
- 可报名 / 可加入 / 需主动申请 → scout

---

## 推送节奏

| 模块 | 时间 | 频率 | cron job name | 脚本 |
|---|---|---|---|---|
| digest | 20:00 | 每天 1 次（提前一晚知悉第二天任务） | `daily-digest` | `scripts/digest_scan.py` |
| radar | 07:30 | 每天 1 次（早晨充电） | `daily-radar` | — |
| scout | 12:00 | 每天 1 次（午间空档） | `daily-scout` | `scripts/scout_scan.py` |

> cron 调用脚本的固定姿势见 `references/cron-delivery-pitfalls.md §C`（PYBIN 形式 + 调用模板 + 两条易错点）。

## 加载用户已报名活动

加载 `profile` skill 后，从「已报名活动」表读取，**排除这些群内的例行通知**（避免与 digest 重复）。重点关注**新出现的、未报名的**机会。

---

## 子模块文件清单

```
inbox/
├── SKILL.md           ← 本文件（入口 + 路由）
├── modules/
│   ├── digest.md      ← 原 message-digest 完整内容（带公众号扫描）
│   ├── radar.md       ← 原 info-radar 完整内容
│   └── scout.md       ← 原 opportunity-scout 完整内容
├── references/
│   └── wechat-cli-pitfalls.md  ← wechat-cli 实战踩坑（多 DB 分片、emoji 转义、启动方式、JSON 容错、`[链接/文件]` 占位符、cron 限制、公众号 username 速查、`history` 返回 `list[str]` 而非 `list[dict]` 等 11 节）
│   └── scout-pitfalls.md  ← scout 子模块专属踩坑：用户学年适配过滤、空结果简报纪律、公众号占位符简报模板、社团群转发去重、SRTP 节奏、scout_scan.py 脚本使用、2026-06-16 实战新增坑位
│   └── cron-delivery-pitfalls.md  ← cron 模式专属推送坑（飞书自动投递跳过、execute_code BLOCKED、subprocess.run `cmd[0]` 路径规范、digest cron 标准流程、scout cron 标准流程 §D2，2026-06-15 沉淀 / 2026-06-16 扩展）
├── scripts/
│   ├── digest_scan.py ← cron 模式拉 P0/P1 群 + 公众号近 7 天消息到 JSON
│   └── scout_scan.py  ← cron 模式拉 30 通道 + 6 类机会关键词过滤 + 已报名活动排除（2026-06-16 新增）
└── shared/
    └── README.md      ← 子模块间共享配置（已迁移到 profile）
```

---

## 与其他 Skill 的关系

| 场景 | 调用链 |
|---|---|
| 早晨综合推送（待办+热点+机会） | `inbox` → 三模块并行 |
| 单模块推送 | `inbox` → 对应子模块 |
| 修改用户信息 | `profile`（唯一来源） |
| 写入文件路径决策 | `filesystem` |
| scout cron 跑扫描 | `scripts/scout_scan.py`（详见 `references/cron-delivery-pitfalls.md §D2` + `references/scout-pitfalls.md §7`） |
| digest cron 跑扫描 | `scripts/digest_scan.py`（详见 `references/cron-delivery-pitfalls.md §D`） |

---

## changelog

> **2026-06-16 scout 脚本与文档扩展（v1.4.0）**：
> - 新增 `scripts/scout_scan.py`——30 通道扫描 + 6 类机会关键词过滤 + 已报名活动排除。**与 `digest_scan.py` 共享相同的群/公众号 username 清单**，并通过 `SCOUT_KEYWORDS` + `ALREADY_REGISTERED_KEYWORDS` 两套词表做机会语义过滤。
> - `references/cron-delivery-pitfalls.md` 新增 §D2「scout cron 推送流程」—— 把 2026-06-16 scout cron 实测沉淀为可复用 5 步流程 + 与 digest 的差异表。
> - `references/cron-delivery-pitfalls.md §C` 修正：PYBIN 示例从 `r"D:\"` 改为 `D:/` 前斜杠盘符 + 加「为什么/什么时候」对比表 + 加「调用方式模板」+ 加 `$TEMP` 在 MSYS 解析为 `/tmp` 的两条易错点。
> - `references/scout-pitfalls.md` 新增 §7「scout_scan.py 脚本使用」+ §8「2026-06-16 实战新增坑位」（PYBIN 形式、$TEMP 跨平台、报错排查三步走）。
> - 推送节奏表新增「cron job name」与「脚本」两列——便于 `hermes cron list` 对照。

> **2026-06-15 cron 路径 bug 修复**：当 cron 在 `D:\` 工作目录触发 `digest_scan.py` 时，原来的 `/c/tmp/digest_scan.py`（MSYS 路径）会被错误解析为 `D:\c\tmp\digest_scan.py`，自动在 D 盘根创建 `c/tmp/` 污染目录。**统一改为 `$TEMP/digest_scan.py`**（Windows 环境变量，解析为 `C:\Users\xgbc\AppData\Local\Temp\`，与当前盘无关）。所有 4 处引用（scripts/digest_scan.py docstring + cron-delivery-pitfalls.md ×2 + wechat-cli-pitfalls.md §10.1）已更新。**规则**：cron/定时任务里**绝对路径优先用 `$TEMP` `%TEMP%` `os.environ['TEMP']`**，不要用 MSYS 路径（`/c/tmp` `/d/tmp`）——它们会被 MSYS bash 解析为"当前盘 + 路径"。

> **2026-06-15 cron 实战要点**：scout 第一过滤项是「用户学年」（profile「学校/班级」字段），大一/大二要排除夏令营/推免/公毅计划，简报末尾单列「显式排除」节；空结果时绝不静默给空报告；`subprocess.run` 调 wechat-cli 时 `cmd[0]` 必须用 `D:/...` 形式（`/d/...` 在 Python 列表里不会被 MSYS 翻译）。详见 `references/scout-pitfalls.md` + `references/wechat-cli-pitfalls.md` §10.4。

- **1.3.0** 增加 scout 模块；整合 scout 子模块踩坑到 `references/scout-pitfalls.md`。
- **1.3.2** 2026-06-15 digest 实测沉淀：`references/cron-delivery-pitfalls.md` 新增（飞书 cron 自动投递跳过机制 / `hermes send -t <delivery target>` 会被识别为重复并 skip / execute_code 在 cron 模式下被 BLOCKED / subprocess.run `cmd[0]` 路径统一规范 / digest cron 标准流程 5 步）。简报模板同步：footer 显式列出截断判断、复检时间、不可用通道（如钉钉 V3）；「今天 24:00 截止」类紧急 DDL 必须在简报顶部用「紧急 · 今天最后一天」单独成块，避免与「明天」类混排。
- **1.3.1** 2026-06-15 scout 翻车新增三条沉淀：(1) 用户学年适配过滤——scout 简报里必须按 profile「学校/班级」字段先排除 N/A 项（夏令营/推免/公毅计划对大一/大二不适用），简报末尾单列「显式排除」节而不是静默丢弃；(2) 空结果简报纪律——命中极少时开头点明原因 + 保留排除节 + 末尾放扫描元数据，绝不静默给空报告；(3) cron 模式下 `subprocess.run` `cmd[0]` 必须用 `D:/Software/...` 形式（Windows 前斜杠盘符），MSYS 的 `/d/Software/...` 会触发 `[WinError 2] 系统找不到指定的文件`——见 `references/wechat-cli-pitfalls.md` §10.4。新增 `references/scout-pitfalls.md` 沉淀子模块专属经验。
- **1.2.0** ⚠️ **关键坑更新**：wechat-cli `history` 单次调用只看一个 message_*.db 分片，`--limit 60` 在活跃群会截断丢失近期通知（2026-06-13 20:00 cron 翻车现场：漏掉「未来学习中心人脸门禁 24:00 截止」4 小时前才反查发现）。新增规则：`--limit 200` 是默认起点；每次拉完必须对照 sessions 列表的 `last_message.time` 校验是否被截断；`search` 命令不可靠（落旧分片），改用 history + Python 关键词过滤。详见 `references/wechat-cli-pitfalls.md` §2 / §3 / §8。
- **1.1.0** 公众号从"排除"改为"必扫"（实战发现浙大微学工等带直接行动项）；紧急判定扩展为"今天 ≤ 24h 倒计时也算紧急"；新增 references/wechat-cli-pitfalls.md 沉淀 6 条踩坑。
