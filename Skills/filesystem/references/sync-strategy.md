# Sync 策略：D:\\Cloud\\ vs ~/.hermes/skills/

> 本文是 filesystem §0 陷阱 0.6 的详细说明。

## 核心原则

**`D:\Cloud\Vault\Skills\` 是唯一权威源**。`~/.hermes/skills/` 是 Hermes 自动加载的副本，**只读**。

## 为什么会混淆

Hermes 配置（`~/.hermes/config.yaml`）里：

```yaml
external_dirs:
  - D:/Cloud/Vault/Skills
```

这告诉 Hermes："除了默认 `~/.hermes/skills/`，也从 `D:/Cloud/Vault/Skills/` 加载 skill"。

**问题**：Agent 用 `skill_manage(create)` 创建 skill 时，**默认写到 `~/.hermes/skills/`**（因为这是 skill 系统的"主目录"）。如果用户期望 skill 在 `D:\Cloud\Vault\Skills\`（因为那是用户的私有库），就会产生**两个版本**：

- `~/.hermes/skills/cloud-file-orchestrator/SKILL.md` （旧版本，2026-06-13 上午写的）
- `D:\Cloud\Vault\Skills\cloud-file-orchestrator/SKILL.md` （新版本，用户后来用 write_file 写的）

**两者内容不一致**，Hermes 加载时会报"Ambiguous skill name"。

## 正确做法

### 永远不要直接编辑 `~/.hermes/skills/`

```
❌ 在 ~/.hermes/skills/ 里修改 SKILL.md
   → 用户的 D:\Cloud\Vault\Skills\ 副本会过期
   → 下次跑 generate-map.py 不会同步

✅ 在 D:\Cloud\Vault\Skills\ 里修改
   → ~/.hermes/skills/ 自动被 external_dirs 加载
   → 用户的工作流和版本控制都生效
```

### 永远不要用 `skill_manage(create)` 创建新 skill（如果你期望在 D:\Cloud\）

```
❌ skill_manage(action='create', name='xxx', content='...')
   → 默认写到 ~/.hermes/skills/xxx/
   → 不在用户的私有库

✅ 用 write_file 直接写到 D:\Cloud\Vault\Skills\xxx\SKILL.md
   → 在用户的私有库
   → ~/.hermes/skills/ 通过 external_dirs 自动加载
```

**例外**：临时调试、test skill 可以用 `skill_manage(create)`，但**完成后必须迁移到 D:\Cloud\Vault\Skills\**。

### 发现 `~/.hermes/skills/` 有同名 skill 且内容不一致 → 删掉副本

```bash
# 检查 ~/.hermes/skills/ 有什么
ls ~/.hermes/skills/

# 如果有 cloud-file-orchestrator/ 但 D:\Cloud\Vault\Skills\ 也叫 filesystem/
# 删掉 ~/.hermes/skills/cloud-file-orchestrator/ （旧版本）
rm -rf ~/.hermes/skills/cloud-file-orchestrator/

# D:\Cloud\Vault\Skills\filesystem/ 是唯一权威
```

### 验证：skill_view 能加载到唯一版本

```bash
# 通过 skill_view 确认
skill_view(name='filesystem')

# 应该返回 D:\Cloud\Vault\Skills\filesystem\SKILL.md
# 不应该报 "Ambiguous skill name"
```

## 同步检查清单（每次创建/重命名 skill 后跑一次）

```bash
# 1. 检查 ~/.hermes/skills/ 是否有同名
echo "===== ~/.hermes/skills/ ====="
ls ~/.hermes/skills/ | grep -E "filesystem|newproject|profile|inbox|papers|notes|exam|zju"

# 2. 检查 D:\Cloud\Vault\Skills/ 是否有
echo "===== D:\Cloud\Vault\Skills\ ====="
ls "D:/Cloud/Vault/Skills/"

# 3. 任何 ~/.hermes/skills/ 里的同名目录都应该和 D:\Cloud\Vault\Skills\ 一致
#    如果不一致 → 删 ~/.hermes/skills/ 的版本（让它从 external_dirs 重新加载）
```

## 历史教训

| 日期 | 错误 | 教训 |
|---|---|---|
| 2026-06-13 上午 | 用 `skill_manage(create)` 创建 cloud-file-orchestrator，写到 `~/.hermes/skills/` | 之后用 write_file 在 `D:\Cloud\Vault\Skills\` 又写了一份 |
| 2026-06-13 下午 | skill_view 报 "Ambiguous skill name" | 删除 `~/.hermes/skills/cloud-file-orchestrator/` |
| 2026-06-13 晚上 | 又用 `skill_manage` 写了 project-scaffolder，同样问题 | 同样删除 |

**结论**：`skill_manage(action='create')` 对**这个用户**是反模式——用户的 skill 库在 `D:\Cloud\Vault\Skills\`，永远用 `write_file` 直接写。