# Poyi（珀忆）插件包

这是珀忆作为 **Plobi 普通记忆插件**的那一份实现。插件化前它住在宿主内核里
（`plobi/mind`，21 个模块、6623 行，官方一等公民）；现在它和 `plugins/memory/`
下那八家第三方 provider 走同一个契约，没有任何特权。

## 目录

```
plugin/
├── plugin.yaml        清单：id、显示名、两条 slot、toolsets、data_root 声明
├── __init__.py        包入口：register(ctx) → ctx.register_memory_provider()
├── provider.py        PoyiMemoryProvider（MemoryProvider 的实现，名字就是 "poyi"）
├── paths.py           数据根与安全前缀的唯一真相
├── host_bridge.py     宿主能力的唯一入口（全包只有这里知道宿主模块叫什么）
├── dossier_profile.py 档案（dossier.json）契约的本包副本
└── …其余 18 个模块     读、写、待批、检索、边界，分工照旧
```

## 数据根

数据根由本包**自己声明**，写在 `plugin.yaml` 的 `data_root`：

```yaml
data_root: /Users/ciel/Projects/Poyi
```

根下两半固定：

- `Vault/` —— 人读面：`notes/`、`diary/`、`dossiers/`、`meta/`、`inbox/`
- `Loom/`  —— 脑：`wiki/`、`raw/`、`skills/`、`meta/` …

宿主不再替插件猜家、也不再替插件建目录：首次 `initialize()` 时由
`paths.ensure_data_root()` 把缺的结构补出来（幂等，已存在的目录一个字节都不动）。

进程里可以用 `POYI_DATA_ROOT` 临时盖掉声明值，开发态指一份沙箱数据即可。

## 装进插件管理器

两仓并排放在同一台机器上时，直接按本地路径装：

```bash
plobi plugins install /Users/ciel/Projects/Poyi
```

宿主会把仓库里那一个插件包（`plugin/`）装到 `$PLOBI_HOME/plugins/poyi`，
而**数据根留在原仓**——代码被托管，数据不被搬走。

## 与宿主的分工

| 依赖 | 走哪条路 |
| --- | --- |
| `MemoryProvider` 抽象基类、插件上下文 | 宿主**公开 SDK**，直接 import |
| 名册、笔记契约、待批通道、宿主配置与状态库 | `host_bridge.py` 惰性转发宿主实现 |

**不反向依赖宿主业务模块**：全包只有 `host_bridge.py` 一处出现宿主模块名，
宿主以后把这些能力收进插件 SDK 时，改那一张表即可。
