---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_32b90165720e11f1897e5254002afed2
    ReservedCode1: VLA2uAfz9o8gO2cOKfw0ao07X5WnAwfnMxeuB9sjyO7jpahSt0E9EFRlG6Xi3uRNJz/2ICTfUmIbJd/wv3BgIs6S9ycOtI1wYZnZb1OxAo5K61tswtYRmLP0xOwpg0Oey638Ocig6dO33cEjcChSozMP3wmR1AD/fEUV4++6luq2lvQbWWwonhY/QS4=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_32b90165720e11f1897e5254002afed2
    ReservedCode2: VLA2uAfz9o8gO2cOKfw0ao07X5WnAwfnMxeuB9sjyO7jpahSt0E9EFRlG6Xi3uRNJz/2ICTfUmIbJd/wv3BgIs6S9ycOtI1wYZnZb1OxAo5K61tswtYRmLP0xOwpg0Oey638Ocig6dO33cEjcChSozMP3wmR1AD/fEUV4++6luq2lvQbWWwonhY/QS4=
---

# Windows 平台文件结构

> 从原 filesystem SKILL.md v2.3.0 提取的 Windows 特定内容。

---

## 盘符概念

Windows 使用盘符（C: / D: / ...）区分物理/逻辑分区：

| 盘符 | 角色 | Agent 策略 |
|---|---|---|
| **C:** | 系统盘（Windows + Program Files + 用户目录） | 只读为主，清理需审计（见 `references/c-drive-audit.md`） |
| **D:** | 数据盘（用户主动管理的资产） | 读写，主要工作区 |

---

## D 盘顶层结构（期望）

| 顶层 | 角色 | 进入 | 禁止 |
|---|---|---|---|
| `Cloud/` | 核心资产（云同步） | 学习/开发/设计心血 | 软件缓存 |
| `Data/` | 软件运行时数据 | 软件配置/缓存/数据库 | 项目文件 |
| `Development/` | 开发环境（详见下方子目录分类） | Runtime/SDK/AI 引擎/库 | 项目代码 |
| `Games/` | 游戏客户端 | 游戏安装 | — |
| `Inbox/` | **临时中转站**（已扁平化） | 下载/接收/网盘临时。所有文件散落根，0 子目录 | 长期保留 |
| `Software/` | **已装软件（注册表依赖）** | 重型安装版软件 | — |
| `Tools/` | 便携工具 + 脚本 | 无注册表依赖的便携软件 | — |
| `Users/` | D 盘用户目录副本 | 用途待澄清 | — |
| `tmp/` | 临时文件 | preview 等 | 长期保留 |

---

## Development 子目录分类

**判断标准**：跨项目共享、不绑定单一仓库 → Development；绑定某个具体项目 → 跟项目走。

| 子目录 | 内容 | 示例 | 禁止 |
|---|---|---|---|
| `Runtimes/` | 系统级运行时环境 | Miniconda、Node.js、JDK、.NET SDK、Go、npm 全局包 | 项目 venv/poetry 环境 |
| `SDKs/` | 独立工具型 SDK | Android SDK、CUDA Toolkit、Unreal Engine、Windows SDK | 项目级 SDK 配置 |
| `AI/` | AI 模型和推理引擎 | Ollama 模型、Whisper 模型、Stable Diffusion 权重 | 项目内的模型缓存 |
| `Libraries/` | 跨项目共享的库源码 | 下载研究的框架源码、通用工具库 | 项目 `node_modules/`、`site-packages/` |
| `Tools/` | 开发辅助工具（便携版） | 数据库 GUI 客户端、API 测试工具 | 注册表依赖的软件（→ `D:\Software\`） |

---

## 重要路径速查

| 用途 | 路径 |
|---|---|
| 项目代码 | `D:\Cloud\Projects\01-Prism\` 等 |
| SRTP 文献 | `D:\Cloud\Research\01-SRTP\Lit\` |
| 笔记 | `D:\Mind\Vault\notes\` |
| 日记 | `D:\Mind\Vault\journal\` |
| 知识库决策/工作流 | `D:\Mind\Vault\meta\` |
| 破解版安装包收藏 | `D:\Cloud\Library\`（CAD/Media/Game/Dev 分组） |
| 已装软件本地 | `D:\Software\` |
| 临时安装包 | `D:\Inbox\` 根（扁平化） |
| Zotero 文献库 | `D:\Data\Literature\storage\` |
| 微信本地数据库 | `D:\Data\Collaboration\WeChat\` |
| 钉钉本地数据库 | `D:\Data\Collaboration\DingTalk\` |
| Ollama 模型 | `D:\Development\AI\OllamaModels\` |
| Python 环境 | `D:\Development\Runtimes\Miniconda\` |
| npm 全局路径 | `D:\Development\Runtimes\npm-global\` |

---

## Agent 产出文件禁令

**Agent 生成的任何文件（文档、代码、截图、日志、导出 JSON 等）严禁写入 C 盘任意位置。** 所有产出强制走 Marvis 工作目录（`workspace\conv_*\output\`）或用户显式指定的 D 盘路径。

---

## C 盘 vs D 盘职责

- **D 盘**：用户主动管理的资产（Cloud/Library、Projects/Sandbox、Cloud/Vault）
- **C 盘**：被动产生的数据（软件缓存、聊天数据库、OneDrive 临时、卸载备份残留）+ 必须保留的系统区

详见 `references/c-drive-audit.md`。

---

## 假病毒识别（C 盘特化）

| 现象 | 真实可能 | 不要立刻判为 |
|---|---|---|
| 目录名 2-4 个随机字母（yyb 等） | 内部组件代号 / 灰软 | 病毒 |
| 有 uninstall.exe | 合法软件 | 木马 |
| `beacon_report.log` 之类 | 内部日志 | C2 通信 |
| 0 字节日志 | 卸载残留 | 通信证据 |
| uninstall 顺手把其他软件卸了 | PUA bug | 恶意软件 |

---

## 系统保护路径禁区（C 盘）

以下目录**绝不执行**删除/修改：

- `C:\Windows\`
- `C:\Program Files\`
- `C:\Program Files (x86)\`
- `C:\ProgramData\`
- `C:\Users\<user>\AppData\`（全部）
- `C:\Users\<user>\Public\`
- `C:\Users\<user>\` 内的 dotfiles（`.ssh/` `.gitconfig` 等）

---

## Desktop 隐藏空间

C 盘满时**第一嫌疑区**：`C:\Users\<user>\Desktop\` 常有卸载备份残留（`SW_Cleanup_*` 等），单目录可达 30+ GB。

---

## computer-map.json

Windows 下 `computer-map.json` 位置：`D:\Cloud\Vault\Context\computer-map.json`。由 `generate-map.py` 生成，只扫 D 盘。

---

## 与 macOS 的关键差异

| Windows | macOS |
|---|---|
| 独立盘符 C:/D: | 单根文件系统 |
| 避免使用系统文件夹（在 C 盘） | 系统文件夹是一等公民 |
| `D:\Cloud\` 为核心资产根 | 无 Cloud/，Projects/Research/ 提升到 ~/ 根 |
| `D:\Software\` 已装软件 | `/Applications/` + `~/Data/<App>/` |
| `D:\Inbox\` 临时中转 | `~/Downloads/` 替代 |
| Vault 在 `D:\Mind\Vault\` | Vault 在 `/Users/ciel/Mind` 内 |
*（内容由AI生成，仅供参考）*
