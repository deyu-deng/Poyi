# Verified final ~/ filesystem layout for this user (2026-06-16)

This is the **actual** state of `/Users/ciel/` after the renaming + reorganization session. Use this as the reference target when the user asks "where should X go" — don't redesign from scratch.

## Top-level (FINAL)

```
/Users/ciel/
├── Desktop/           # macOS default (USE — unlike Windows, this isn't on a system drive)
├── Documents/         # ⭐ macOS default + Obsidian Vault/Document (repurposed, not paralleled by ~/Document/)
├── Downloads/         # macOS default + Inbox replacement (USE for downloads/transient files)
├── Movies/            # macOS default (final video assets)
├── Music/             # macOS default (final audio assets)
├── Pictures/          # macOS default (photo library)
├── Public/            # macOS default
├── Library/           # macOS hidden, system-managed (NEVER touch manually)
│
├── Data/              # ⭐ Category 3 — software runtime data (capital D, PascalCase)
├── Development/       # Runtimes + SDKs + AI engines
├── Tools/             # Portable tools + scripts
│
├── Projects/          # ⭐ Core engineering (lifted from Windows D:\Cloud\Projects\)
├── Research/          # ⭐ Second classroom (lifted from Windows D:\Cloud\Research\)
└── (No root-level ~/Document/ — Documents/ IS the Document/Vault)
```

## ~/Data/ subtree

```
~/Data/
├── AppConfig/             # App configuration (Obsidian, VSCode, etc.)
├── Cache/                 # Cache black hole (Adobe, CloudMusic, Office, etc.)
├── Collaboration/         # Chat app local DBs
│   ├── DingTalk/
│   ├── Feishu/
│   ├── QQ/
│   ├── TencentMeeting/
│   └── WeChat/
├── DaVinciResolve/        # ← DaVinci Resolve 21
│   ├── Cache/             # Cache + Optimized Media
│   ├── Projects/
│   └── Stills/            # Gallery stills
├── Engineering/           # Engineering data (electrical, data, downloads, firmware)
├── Utilities/
├── Virtualization/        # Parallels/UTM VMs (was VMware on Windows)
└── Zotero/
    ├── locate/
    └── storage/
```

## ~/Documents/ subtree (Document/Vault — Obsidian lives here)

```
~/Documents/
├── .git/                  # Git repo (version control + Windows sync via Git remote)
├── .gitignore
├── Skills/                # Personal skill library
├── Context/
│   ├── computer-map.json  # ⭐ Agent startup context (port of Windows generate-map.py)
│   ├── memory/
│   ├── persona/
│   └── rules/
├── Journal/               # Diary
├── Knowledge/             # Subject notes
│   ├── AI/
│   ├── 工具/
│   ├── 工程/
│   ├── 数学/
│   ├── 物理/
│   ├── 计算机/
│   └── 语言/
├── Plan/                  # Long-term planning docs
├── Research/              # ⚠️ Obsidian research NOTES — distinct from ~/Research/ which holds research FILES
└── (general PDFs, contracts, etc. — Documents/ doubles as general doc archive)
```

## ~/Development/, ~/Tools/, ~/Projects/

```
~/Development/
├── AI_Engines/OllamaModels/  # blobs/cache/manifests/models
├── Runtimes/                 # Cargo, Miniconda/envs, Node.js/npm-global, pnpm, pnpm-store, Rustup/toolchains
└── SDKs/                     # AndroidSDK, Flutter

~/Tools/
├── Dev/       # CC-switch etc.
├── Media/     # ffmpeg
├── Network/   # Clash, Motrix, Putty, v2rayN
├── Scripts/   # ZJU-live-better, zju-learning-assistant, NapCat_Shell
└── System/    # Geek, WizTree

~/Projects/
└── Sandbox/      # Plobi materials pool (Drawing/Illustration/Music/Video)
```

## What was rejected (don't re-propose)

- `~/Cloud/` — dropped entirely; children (Projects/Research/Vault) lifted to root, with Vault consolidated INTO ~/Documents/
- `~/Games/` — user declined (macOS game ecosystem irrelevant)
- `~/Inbox/` — replaced by system `~/Downloads/`
- `~/tmp/` — use system `/tmp/`
- `~/Software/` — use `/Applications/` (system convention)
- `~/Document/` (root-level) — DO NOT create; ~/Documents/ IS the Document/Vault
- Any Windows-only subdirs: PCL Minecraft, WeGame, Epic, iTunes, SolidWorks, CAD2026, VMware, Dev-Cpp, i4Tools9

## Cross-platform sync strategy (WPS Cloud 2TB + Git)

User has 2 TB WPS Cloud space (金山办公). Sync these:
- `~/Documents/` (Vault + general docs) — yes, via WPS + Git remote
- `~/Projects/` — yes
- `~/Research/` — yes

Do NOT sync:
- `~/Data/` — runtime data churns
- `~/Development/` — local only
- `~/Tools/` — local only

**Three-way sync architecture**:
- **WPS Cloud Drive (2TB)**: daily sync, fast, real-time. Main carrier.
- **Git remote (GitHub/Gitee)**: version control + backup. Use Obsidian Git plugin.
- **Local files**: working copy. Always edited via Obsidian on one end at a time.

**Critical**: Use ONE primary sync channel to avoid conflicts. WPS is fast for daily; Git is safe for history. Don't write through both simultaneously.

**WPS Cloud gotcha**: WPS Cloud sync + Obsidian editing can conflict. Best practice is single-end editing (macOS Obsidian edits, Windows read-only or vice versa).

**Git storage limits for the Document Vault** (pure Markdown):
- GitHub free: <1GB recommended, <100MB per file. Document/Vault typical size <100MB — way under limit.
- Gitee: <5GB recommended, similar per-file limit.
- Bitbucket: 1GB total.

## Vault/Document Git setup (one-time)

```bash
cd ~/Documents
git init
git branch -m main
cat > .gitignore << 'EOF'
.obsidian/workspace.json
.obsidian/cache/
.DS_Store
*.swp
*~
*.tmp
*.bak
.Trash/
EOF
git add .
git commit -m "Initial Document setup"
# Then: create private repo on GitHub/Gitee, git remote add origin, git push -u origin main
```

## Pitfall: app default paths reappear after rename or move

DaVinci Resolve, Adobe apps, and many others will **recreate their default paths** (e.g. `~/DaVinci Resolve Media/`) every launch if Working Folders / Preferences are not updated. After moving the folder, ALWAYS go into the app's Preferences and point all cache/data paths to the new location. Otherwise the old brand-named folder will reappear at root next time you launch.
