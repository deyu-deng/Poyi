# Naming decision history for ~/Data/ convention

This file records the rejected-and-accepted names from the original conversation that established the `~/Data/` convention. Use it to short-circuit future naming discussions — these options were already weighed and the reasoning is captured.

## Accepted (use by default)

- **`~/Data/`** (capital D, PascalCase) — the chosen root for category 3 (cache, runtime state, periodically cleanable software output). User's own definition: "有用的，软件写了特定目录读取的，但是又可以定期删除的".

## Rejected (do NOT re-propose as root names)

| Name | Why rejected |
|---|---|
| `~/Apps/` | "太宽泛笼统" — too broad, doesn't match what actually lives there (not the apps themselves, but their output) |
| `~/Data/` first impression | Initially felt "太窄" — turned out to be a misread; user clarified definition and accepted it |
| `~/Scratch/` | "太精确" — only covers cache; doesn't extend to "all software-managed stateful data" |
| `~/Runtime/` | Too technical |
| `~/Workspace/` / `~/Workspaces/` | Overlap with "project" semantics; not just runtime data |
| `~/State/` | Too abstract |
| `~/Studio/` | Too "creation-tool" flavored; user wanted general |
| `~/Bin/`, `~/Home/`, `~/Local/` | Collide with Unix/Mac system paths |
| `~/Vault/`, `~/Atelier/`, `~/Collections/` | Considered and dismissed — no strong reason, just not "it" |
| `~/Stuff/`, `~/Userspace/` | Same — considered and dismissed |

## Rejected as USER ACCOUNT names

| Name | Why rejected |
|---|---|
| `home` | Sounds nice but collides with Unix `/home/` convention; bad for documentation/debugging |

## Subfolder naming convention (under ~/Data/)

Use **PascalCase, official app name**, with brand-name-with-spaces collapsed. Examples that came up:
- `~/Data/DaVinciResolve/` (from "DaVinci Resolve Media" — collapse spaces, drop "Media" suffix)
- `~/Data/Photoshop/` (not "Adobe Photoshop")
- `~/Data/VSCode/` (not "Visual Studio Code")

When the brand name has a short obvious form, use it. When in doubt, ask the user before abbreviating.

## Root-level folder rules (recap — these are HARD)

From the conversation, in order of priority:
1. No brand names at root.
2. No functional duplicates of system folders (`Movies/`, `Music/`, `Pictures/`, `Documents/`, `Desktop/`, `Downloads/`, `Public/`).
3. No names with implied containment that overlap (`Media/` vs `Movies/`).
4. Names should be abstract/general so they survive future software additions — UNLESS the folder IS the asset itself (Projects/Research/Document are not abstract: they're direct lifts of Windows D:\Cloud subdirs the user explicitly wanted preserved).

## THE CRITICAL LESSON: Never create `~/Document/` when `~/Documents/` exists

This was a real failure mode in the session. The user's system has `~/Documents/` (macOS default, plural). During setup I created a separate `~/Document/` (singular) at root because the user said "用 Git 同步 Vault" and I interpreted "Document" as a fresh name. The user immediately corrected: "你看，现在有两个 Document, 我的意思是你直接把系统的 Documents 当成 Vault".

**Rule**: When the user names something that sounds like an existing system folder, ALWAYS ask: are you renaming the system folder, or do you want me to repurpose it? Default to repurposing system folders — that's why they exist.

The two-folder state (`~/Document/` + `~/Documents/`) caused real confusion during the session and required cleanup. Never let this happen again.

## Folder-placement decision tree (when user asks "where should X go")

```
Is X a system folder name on macOS?
├── YES (Documents/Downloads/Movies/Music/Pictures/Desktop/Public)
│   └── Use the system folder directly. Do NOT create a parallel root-level folder.
└── NO
    ├── Is X a software's cache/runtime output (Category 3)?
    │   └── ~/Data/<AppName>/
    ├── Is X a portable tool/script/binary?
    │   └── ~/Tools/<Category>/
    ├── Is X a project the user is actively working on?
    │   └── ~/Projects/NNN-Name/
    ├── Is X a research artifact?
    │   └── ~/Research/
    ├── Is X a final user artifact (video/music/photo)?
    │   └── ~/Movies/ ~/Music/ ~/Pictures/ (system folders)
    └── Default
        └── Ask the user. Don't guess.
```
