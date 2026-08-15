# dist/ — Loom Skill 编译产物目录

> 本文件由 `scripts/compile.py` 生成，2026-08-14 重建。单一事实源 = `skills/`，请勿手改。

## 用途

`dist/` 存放 **编译后的单文件 skill**，供外部系统消费：

1. **Marvis workspace 注入** — `workspace.json` 将 `dist/*.md` 注册为上下文文件。
2. **跨平台分发** — 单文件格式便于拷贝到其他环境 / Claude Code / 其它 LLM 工具。
3. **平台标注保留** — 子文件里的 `<!-- platform: xxx -->` 编译后保留在附录中。

## 与 `skills/` 的关系

| 维度 | `skills/<name>/SKILL.md` | `dist/<name>.md` |
| ---- | --- | --- |
| 格式 | 多文件（主文件 + references/ 等子文件） | 单文件（主文件 + 内联附录） |
| 引用方式 | `references/foo.md`（分散） | 正文加 `(见附录 ...)` 标注 + 附录全文 |
| 可编辑性 | 直接编辑 | 不可直接编辑（重新编译会覆盖） |

**`dist/` 是编译产物，不是源文件。** 任何修改必须先在 `skills/` 中修改，再重跑 `python scripts/compile.py`。

## 当前文件清单（22 个）

| 文件 | 大小 | 来源 skill | 附录数 |
| ---- | --- | --- | --- |
| | `autoresearch.md` | 7.9 KB | `skills/autoresearch/` | 1 个 |
| `canvas.md` | 7.6 KB | `skills/canvas/` | 无 |
| `daily.md` | 59.0 KB | `skills/daily/` | 5 个 |
| `defuddle.md` | 1.8 KB | `skills/defuddle/` | 无 |
| `english.md` | 7.0 KB | `skills/english/` | 无 |
| `exam.md` | 4.9 KB | `skills/exam/` | 无 |
| `filesystem.md` | 55.6 KB | `skills/filesystem/` | 5 个 |
| `ingest.md` | 7.9 KB | `skills/ingest/` | 无 |
| `lint.md` | 6.2 KB | `skills/lint/` | 无 |
| `mind.md` | 10.5 KB | `skills/mind/` | 无 |
| `newproject.md` | 11.1 KB | `skills/newproject/` | 无 |
| `notes.md` | 5.2 KB | `skills/notes/` | 无 |
| `papers.md` | 17.3 KB | `skills/papers/` | 5 个 |
| `profile.md` | 8.3 KB | `skills/profile/` | 无 |
| `query.md` | 5.6 KB | `skills/query/` | 无 |
| `review.md` | 4.2 KB | `skills/review/` | 无 |
| `save.md` | 5.0 KB | `skills/save/` | 无 |
| `think.md` | 10.4 KB | `skills/think/` | 无 |
| `triage.md` | 12.7 KB | `skills/triage/` | 2 个 |
| `wiki-mode.md` | 8.3 KB | `skills/wiki-mode/` | 无 |
| `wiki-retrieve.md` | 8.2 KB | `skills/wiki-retrieve/` | 无 |
| `zju.md` | 3.1 KB | `skills/zju/` | 无 | |

## 维护规则

- `skills/<name>/SKILL.md` 或引用子文件被修改后，必须重跑 `python scripts/compile.py`。
- 不要手动编辑 `dist/*.md` — 下次编译会覆盖。
- 已跳过编译：`animation`（已移至 `skills/_archive/`，不再计入活跃 skill）、`notecraft`（2026-08-14 并入 `notes`）。

## 被引用情况

- `workspace.json` 将全部 22 个 `dist/*.md` 注册为 Marvis 上下文文件。
