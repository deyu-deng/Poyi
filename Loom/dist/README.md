# dist/ — Loom Skill 编译产物目录

## 用途

`dist/` 存放 **编译后的单文件 skill**，供外部系统消费，主要用途：

1. **Marvis workspace 注入** — `workspace.json` 将 `dist/*.md` 注册为上下文文件，使 skill 内容可被 AI 助手完整检索
2. **跨平台分发** — 将 `skills/<name>/` 下分散的多文件结构（SKILL.md + references/ + modules/ + ...）合并为单文件，便于拷贝到其他环境
3. **Claude Code / 其他 LLM 工具注入** — 单文件格式更适合直接粘贴或作为 system prompt 附件

## 与 `skills/` 的关系

| 维度 | `skills/<name>/SKILL.md` | `dist/<name>.md` |
|---|---|---|
| 格式 | 多文件（主文件 + references/ 等子文件） | 单文件（主文件 + 内联附录） |
| 引用方式 | `` `references/foo.md` ``（分散） | `` `references/foo.md (见附录 references/foo.md)` `` + 附录全文 |
| 可编辑性 | ✅ 直接编辑 | ❌ 不可直接编辑（重新编译会覆盖） |
| 平台标注 | 子文件中含 `<!-- platform: xxx -->` | 编译后保留在附录中 |

**`dist/` 是编译产物，不是源文件。** 任何修改必须先在 `skills/` 中修改，再重新编译。

## 生成方式

运行编译脚本：

```bash
cd /Users/ciel/Mind/Loom
python scripts/compile.py
```

脚本逻辑（`scripts/compile.py`）：
1. 遍历 `skills/` 下所有含 `SKILL.md` 的目录（跳过 `animation` 和 `NoteCraft`）
2. 解析 `SKILL.md` 中对 `references/`、`modules/`、`schemas/`、`projects/`、`platforms/` 的子文件引用
3. 在正文中为这些引用添加 `(见附录 <path>)` 标注
4. 将所有引用子文件内容内联追加为「附录」章节
5. 在文件头部插入 `<!-- source: <skill_name> -->` 注释
6. 输出到 `dist/<skill_name>.md`

## 当前文件清单

| 文件 | 大小 | 来源 skill | 附录数 |
|---|---|---|---|
| `filesystem.md` | 54.5 KB | `skills/filesystem/` | 多（platforms + modules） |
| `inbox.md` | 59.4 KB | `skills/inbox/` | 多 |
| `papers.md` | 16.3 KB | `skills/papers/` | 若干 |
| `newproject.md` | 10.8 KB | `skills/newproject/` | 若干 |
| `english.md` | 7.2 KB | `skills/english/` | 少量 |
| `inbox-file-cleanup.md` | 5.0 KB | `skills/inbox-file-cleanup/` | 少量 |
| `notes.md` | 4.8 KB | `skills/notes/` | 少量 |
| `exam.md` | 4.7 KB | `skills/exam/` | 少量 |
| `profile.md` | 4.2 KB | `skills/profile/` | 少量 |
| `zju.md` | 3.7 KB | `skills/zju/` | 少量 |

## 维护规则

- **`skills/<name>/SKILL.md` 或引用子文件被修改后，必须重新运行 `python scripts/compile.py`**
- 不要手动编辑 `dist/*.md` — 下次编译会覆盖你的改动
- 如果新增了 `skills/<new_skill>/SKILL.md`，编译脚本会自动发现并生成对应的 `dist/<new_skill>.md`
- 如果某个 skill 不再需要编译（如 `animation`、`NoteCraft`），在 `scripts/compile.py` 的 `SKIP_SKILLS` 中添加

## 被引用情况

- `workspace.json` 将全部 10 个 `dist/*.md` 注册为 Marvis 上下文文件
- `Mind.md` 直接引用了 `dist/papers.md`（路径引用）
- `scripts/compile.py` 定义 `DIST_DIR` 并负责生成
- 历史对话日志（`.json` 审计记录）中包含对 `dist/` 文件的引用（审计产物，非主动引用）

## 候选假设（未完全确认）

- **是否用于 Claude Code 的 skill 注入？** — 文件名和单文件格式与此用途高度吻合，但目前未发现 `settings.json` 或 `.claude/` 中的直接证据，标记为「候选假设」
- **是否用于其他 LLM 工具的上下文注入？** — 同理，格式合适但缺乏直接证据
