#!/usr/bin/env python3
"""generate-map.py — filesystem mapper for Agent startup context.

Generates ~/Documents/Context/computer-map.json describing the top 2 levels
of the user's home directory. Used as Agent startup context (loaded on each session).

CRITICAL: Output path is ~/Documents/Context/computer-map.json (NOT ~/Vault/...).
The Vault was consolidated into ~/Documents/ in 2026-06-16. Do NOT regress to
the old ~/Vault/ path — it no longer exists.

Usage:
    python3 generate-map.py                          # default: ~/ with depth 2
    python3 generate-map.py --base /Users/ciel       # custom root
    python3 generate-map.py --depth 3                # deeper scan
    python3 generate-map.py --output /path/to.json  # custom output
"""

import json
import os
import sys
from pathlib import Path
from datetime import datetime
from argparse import ArgumentParser


# Per-directory notes. Add new entries as the user's filesystem grows.
# Keys are top-level folder names OR "TopLevel/SubName" for subdirs.
DIRECTORY_NOTES = {
    # macOS defaults (USE them — don't try to "clean up" or move these)
    "Desktop": "macOS 系统默认桌面（临时工作区，≤1 周内清理）",
    "Documents": "⭐ macOS 系统默认 + Obsidian Document/Vault。Skills + Context + Plan + Knowledge + Journal + Research + 一般文档归档。",
    "Downloads": "macOS 系统默认下载（替代老的 ~/Inbox/，定期清理）",
    "Movies": "macOS 系统默认视频（最终成片素材）",
    "Music": "macOS 系统默认音乐（音频资产）",
    "Pictures": "macOS 系统默认图片（照片库）",
    "Public": "macOS 系统默认共享（极少用）",
    "Library": "⚠️ 系统隐藏目录（app 配置 + 缓存 + 钥匙串，不要手动改）",

    # ===== User's deliberate top-level dirs =====
    "Data": "⭐ 软件运行时数据（PascalCase 大写 D）。对应 Windows D:\\Data\\。⚠️ 不应污染核心工作区。一个软件一个文件夹，按子类型细分。",
    "Development": "⭐ 底层算力发动机舱。Runtime + SDK + AI 引擎（Ollama/Cargo/Node/Rustup/AndroidSDK/Flutter）。",
    "Tools": "⭐ 便携软件与脚本集合（无注册表依赖）。Dev/Media/Network/Scripts/System。",

    # ===== ~/Data/ subtree =====
    "Data/AppConfig": "软件配置数据（Obsidian/VSCode/x-cmd/MuseScore 等）",
    "Data/Cache": "缓存黑洞（可定期清理）。Adobe/CloudMusic/DingTalk/Office/VSCode/WPS 等。",
    "Data/Collaboration": "协作软件本地数据。微信/钉钉/飞书/QQ/腾讯会议 的聊天数据库主体。",
    "Data/DaVinciResolve": "⭐ DaVinci Resolve 21 数据。Cache/Projects/Stills 三分类。",
    "Data/Engineering": "工程类数据（电气/数据/下载/固件，按需建子目录）",
    "Data/Utilities": "工具类数据",
    "Data/Virtualization": "虚拟机数据（macOS 用 Parallels/UTM 替代 VMware）",
    "Data/Zotero": "Zotero 文献管理。含 sqlite + storage（PDF 附件）+ locate。papers 引用此处。",

    # ===== ~/Development/ subtree =====
    "Development/AI_Engines": "AI 模型引擎。Ollama 本地大模型（llama/embedding 等）。",
    "Development/Runtimes": "编程语言运行时。Cargo/Miniconda/Node.js/pnpm/pnpm-store/Rustup。",
    "Development/SDKs": "软件开发工具包。AndroidSDK/Flutter。",

    # ===== ~/Tools/ subtree =====
    "Tools/Dev": "开发便携工具（CC-switch 等）",
    "Tools/Media": "媒体处理便携工具（ffmpeg 等）",
    "Tools/Network": "网络工具（Clash/Motrix/v2rayN 等）",
    "Tools/Scripts": "用户脚本集合（ZJU-live-better/zju-learning-assistant 等）",
    "Tools/System": "系统工具（Geek/WizTree 等）",

    # ===== ~/Projects/ subtree =====
    "Projects/Sandbox": "实验场/Plobi 素材池。空目录多（Drawing/Illustration/Music/Video）。",
}

# Skip these at the top level (system internals, not interesting for Agent context)
SKIP_TOP = {"Library", ".Trash", "Public"}

# Skip these at depth (too noisy to scan)
SKIP_DEEP = {"node_modules", ".git", "__pycache__", ".cache", "venv", ".venv"}

# Files worth flagging when present (gives Agent a sense of what each dir is for)
KEY_FILES = {
    "package.json", "pyproject.toml", "cargo.toml", "go.mod",
    "readme.md", "license", "config.yaml", "config.json",
    ".gitignore", "task.md", "handoff.md", "proposal.md",
    "claude.md", "agents.md", "package-lock.json",
}


def get_info(path: Path) -> dict:
    """Get summary info for a directory."""
    try:
        items = list(path.iterdir())
    except (PermissionError, FileNotFoundError, OSError):
        return {"exists": False}

    dirs = [i for i in items if i.is_dir()]
    files = [i for i in items if i.is_file()]

    info = {
        "exists": True,
        "dirs_count": len(dirs),
        "files_count": len(files),
    }

    key_files = [f.name for f in files if f.name.lower() in KEY_FILES]
    if key_files:
        info["key_files"] = key_files

    return info


def build_tree(base_path: Path, max_depth: int = 2) -> dict:
    """Build a tree of top N levels under base_path."""
    tree = {"_meta": f"{base_path} 用户根目录", "children": {}}

    try:
        top_items = sorted(base_path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
    except (PermissionError, FileNotFoundError, OSError):
        return tree

    for top_item in top_items:
        if not top_item.is_dir():
            continue
        if top_item.name in SKIP_TOP or top_item.name.startswith("."):
            continue

        top_name = top_item.name
        note = DIRECTORY_NOTES.get(top_name, "")

        node = {
            "path": top_name,
            "depth": 0,
            "note": note,
            "info": get_info(top_item),
            "children": {},
        }

        if max_depth >= 1:
            try:
                sub_items = sorted(top_item.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
            except (PermissionError, FileNotFoundError, OSError):
                sub_items = []

            for sub_item in sub_items:
                if not sub_item.is_dir():
                    continue
                if sub_item.name in SKIP_DEEP or sub_item.name.startswith("."):
                    continue

                sub_key = f"{top_name}/{sub_item.name}"
                node["children"][sub_item.name] = {
                    "path": sub_key,
                    "depth": 1,
                    "note": DIRECTORY_NOTES.get(sub_key, ""),
                    "info": get_info(sub_item),
                    "children": {},  # depth 3+ not expanded to avoid JSON bloat
                }

        tree["children"][top_name] = node

    return tree


def main():
    parser = ArgumentParser(description="Generate computer-map.json for Agent startup context")
    parser.add_argument("--base", default=str(Path.home()), help="Scan root (default: $HOME)")
    parser.add_argument("--depth", type=int, default=2, help="Scan depth (default 2)")
    parser.add_argument("--output",
                        default=str(Path.home() / "Documents" / "Context" / "computer-map.json"),
                        help="Output JSON path (default: ~/Documents/Context/computer-map.json)")
    args = parser.parse_args()

    base = Path(args.base).expanduser()
    if not base.exists():
        print(f"❌ 根目录不存在：{base}")
        sys.exit(1)

    print(f"🔍 扫描 {base}，深度 {args.depth} 层...")
    tree = build_tree(base, max_depth=args.depth - 1)

    output = {
        "version": "1.1.0",
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "scope": str(base),
        "total_top_level": len(tree["children"]),
        "depth_covered": args.depth,
        "note": "depth=0 顶层 + depth=1 二层。深层目录未展开，避免 JSON 爆炸。Agent 需要深层信息时用 terminal 或 search_files 实时查询。~/Documents/ IS the Obsidian Vault/Document — do not create a parallel ~/Document/.",
        "tree": tree,
    }

    out = Path(args.output).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    size = out.stat().st_size
    total_second = sum(len(t["children"]) for t in tree["children"].values())
    print(f"✅ 生成完成：{out}")
    print(f"   大小：{size/1024:.1f} KB")
    print(f"   顶层：{len(tree['children'])} 个")
    print(f"   二层：{total_second} 个")


if __name__ == "__main__":
    main()
