# MIGRATION.md — Mac 端迁移指南

> 当 Mac 端 agent 拉取本文后，请按以下步骤将 `~/Documents/` 迁移至 `~/Mind/`。

## 前提

- Git remote: `https://github.com/Deng-Deyu/Aether.git`
- 目标目录: `~/Mind/`

## 迁移步骤

### 第一步：克隆 Mind 仓库

```bash
cd ~
git clone https://github.com/Deng-Deyu/Aether.git Mind
```

如果 `~/Mind/` 已存在且是旧仓库：
```bash
cd ~/Mind && git pull origin main
```

### 第二步：备份旧 Documents

```bash
mv ~/Documents ~/Documents-backup-$(date +%Y%m%d)
```

### 第三步：将旧内容合并进 Mind/Vault

```bash
# 学科笔记
cp -r ~/Documents-backup-*/Knowledge/* ~/Mind/Vault/

# 日记
cp -r ~/Documents-backup-*/Journal/* ~/Mind/Vault/journal/

# Context → meta
cp -r ~/Documents-backup-*/Context/* ~/Mind/Vault/meta/

# Skills（如果 Mac 有独立 skill 变更，合并到 Loom/skills）
# 注意：Skills 已归 Loom，不要覆盖

# 其他
cp -r ~/Documents-backup-*/Plan ~/Mind/Vault/meta/plan 2>/dev/null
cp -r ~/Documents-backup-*/Research ~/Mind/Vault/Research 2>/dev/null
```

### 第四步：设置 Obsidian

打开两个 vault：
- `~/Mind/Loom` — AI 工作区（只读查看）
- `~/Mind/Vault` — 日常笔记主 vault

### 第五步：清理

确认一切正常后：
```bash
rm -rf ~/Documents-backup-*
```

## 目录对照

| 旧位置 (~/Documents/) | 新位置 (~/Mind/Vault/) |
|---|---|
| Knowledge/AI/ | 人工智能 AI/ |
| Knowledge/Computer/ | 计算机 Computer/ |
| Knowledge/数学/ | 数学 Math/ |
| Knowledge/物理/ | 物理 Physics/ |
| Knowledge/语言/ | 语言 Language/ |
| Knowledge/工程/ | 工程 Engineer/ |
| Knowledge/工具/ | 工具 Tools/ |
| Journal/ | journal/ |
| Context/ | meta/ |
| Plan/ | meta/plan/ |
