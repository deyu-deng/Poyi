# Saturday, June 13, 2026

## Today's Big Things

Today was a long but productive day. I spent most of it cleaning up my D:\ drive and turning a messy pile of "skills" into a clean, focused system.

## What happened

### 1. I let Hermes scan my D:\ drive

I was worried at first — I thought it would only look at `D:\Cloud\` (which is what we've been talking about). But I realized my whole D:\ drive has stuff on it I never told Hermes about: `Data\` (Zotero database, WeChat/Feishu local storage), `Development\` (Ollama, Miniconda, all my SDKs), `Software\` (56 installed programs!), `Tools\` (portable scripts), `Games\`, etc.

Hermes kept guessing what folders meant and getting it wrong. I had to stop it and say: **scan first, ask questions after**.

### 2. We mapped D:\ in two layers

The result is `D:\Cloud\Vault\Context\computer-map.json` — 14 top-level directories + 110 second-level directories, with one-line notes for each. Now when Hermes needs to know "where is ZJU-live-better" or "what does `Data\Cache\` hold", it just reads this JSON instead of guessing.

The script lives at `D:\Cloud\Vault\Skills\filesystem\scripts\generate-map.py` and can be re-run anytime.

### 3. We collapsed my skill system from 13 to 8

Before today, I had 13 skills in `D:\Cloud\Vault\Skills\` — many with duplicated functions and stupidly long names. Now it's 8:

| Skill | What it does |
|---|---|
| **filesystem** | Knows D:\ layout + Cloud/ rules (was 2 separate skills before) |
| **newproject** | Creates project skeleton when I start something new |
| **profile** | My user profile (one source of truth, no more 3 copies) |
| **inbox** | Scans WeChat/DingTalk for tasks + opportunities + news |
| **papers** | Manages SRTP / thesis papers and citations |
| **notes** | Normalizes course notes |
| **exam** | Collects past exam papers from WeChat public accounts |
| **zju** | ZJU campus automation (sign-in, course stuff) |

### 4. Naming rules I now follow

- **One word** for skill names (max two words if absolutely needed)
- **kebab-case** for multi-word (`newproject` is one word actually, but if I need `note-organizer` later that's fine)
- **No underscores** anywhere
- **No Chinese-English mixing**
- One source per concept (no triple copies of my profile)

This rule is now in memory so Hermes won't propose `cloud-file-orchestrator` again.

## What broke

- Hermes first suggested `cloudfiles` as a merged name — I had to correct it. The merged skill isn't about "Cloud only" anymore, it's about the whole filesystem.
- I almost shipped 4 new skills without checking naming. Hermes created names like `cloud-file-orchestrator` (3 words) that violate my own rule. Lesson: **always check naming before merging**.

## What's next

- I should run the cleanup script to fix 11 `.pdf.pdf` files in SRTP folder and 3 `.crdownload` leftovers.
- The 5 empty subdirectories under `Projects/Sandbox/` (Drawing/Illustration/Music/Video) — I should either fill them or admit they were wishful thinking.
- Journal gap is now 48 days. Hopefully I write tomorrow too.

## Mood

Tired but satisfied. My filesystem finally has a single source of truth for structure. Hermes stopped guessing. The 8 skills each have a clear job.

## What I learned

When you work with an AI agent on organizing your life, **don't let it infer your structure from filename patterns**. Make it ask first, scan second, propose third. I lost an hour today because Hermes assumed too much.

*（这篇由 AI 协助生成初稿，用户审核语言风格）*