# Meta 索引

> Vault/meta/ 目录索引。按子目录分组，每个文件标注职责和读者。

---

## system/ — 系统配置组

系统级配置、多平台路径约定、设备快照。由各端 Agent 按需读取。

| 文件 | 职责 | 维护者 |
|------|------|--------|
| `Meta.md` | 命名规则镜像、.gitignore、多平台路径约定 | 双端共享 |
| `Meta.mac.md` | macOS 专属覆盖（本机环境、同步策略） | Mac Agent |
| `Meta.win.md` | Windows 专属覆盖（本机环境、同步策略） | Win Agent |
| `computer-map.mac.json` | macOS 机器快照（硬件/账户/目录映射） | Mac Agent |
| `computer-map.win.json` | Windows 机器快照（硬件/账户/目录映射） | Win Agent |

---

## profile/ — 用户画像组

用户身份、技能、规划、偏好。用户信息唯一事实来源。

| 文件 | 职责 | 读者 |
|------|------|------|
| `profile.md` | 合并画像（基本信息/目标/项目/技能/风险/情绪/愿景/计划） | 所有 Agent |

---

## governance/ — 系统治理组

Mind 体系的元治理：人格路由入口、架构决策记录。

| 文件 | 职责 | 读者 |
|------|------|------|
| `SOUL.md` | Agent 人格路由入口，指向 profile/ 和 profile skill | 所有 Agent |
| `decisions.md` | Mind 架构决策记录（ADR），按时间倒序 | 开发者 / Agent |

---

## attachments/

附件归档目录。2026-04-03 截图一张，保留以备引用。
