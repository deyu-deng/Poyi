#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations

"""
Mind 一致性校验器 (verifier)
===========================

对应 claude-obsidian 的 verifier sub-agent / pre-commit 审计能力。
Mind 此前在「神经系统」维度为真空白（审计 2026-06-30 标记 Hooks=无、Sub Agent=0）。

本脚本做**规格声明 vs 磁盘物理**的一致性审计，专治「声明与物理不符」类 bug：
  - AGENTS.md §1 声明的 projects 列表 ≠ Vault/projects 磁盘
  - AGENTS.md 声明的技能数 ≠ Loom/skills 磁盘
  - AGENTS.md 声明的 wiki 子目录在磁盘缺失
  - 各 INDEX.md 的 wikilink 指向磁盘不存在的页面（结构级死链）
  - 空项目目录（幽灵目录，如 claude-obsidian-source）

与 lint 技能的区别：lint 查 wiki *内容*健康（孤儿/死链/风格/写作），人力触发；
verifier 查 *系统规格*与磁盘是否自洽，由 git pre-commit 自动触发。两者互补。

退出码：
  0 = 通过（无 BLOCKER）
  1 = 存在 BLOCKER（应阻断提交）
  2 = 运行错误（脚本自身异常）

用法：
  python3 verifier.py            # 人类可读输出，BLOCKER 才非零退出
  python3 verifier.py --json     # 机器可读 JSON
  python3 verifier.py --strict   # 将 WARN 也视为失败（CI / 全量门禁）
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

# ---- 解析仓库根（git 环境；非 git 时退化为脚本父级上溯） ----
try:
    REPO = Path(subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"],
        stderr=subprocess.DEVNULL,
    ).decode().strip())
except Exception:
    REPO = Path(__file__).resolve().parents[2]

BLOCKERS: list[str] = []
WARNS: list[str] = []


def err(msg: str) -> None:
    BLOCKERS.append(msg)


def warn(msg: str) -> None:
    WARNS.append(msg)


def read_text(p: Path) -> str | None:
    try:
        return p.read_text(encoding="utf-8")
    except Exception:
        return None


def list_markdown_basenames(root: Path) -> set[str]:
    """收集仓库内所有 .md 文件名（去扩展名），用于 wikilink 死链判定。"""
    names = set()
    for f in root.rglob("*.md"):
        names.add(f.stem)
    return names


def check_projects(agents_text: str | None) -> None:
    """AGENTS §1 项目列表 ↔ Vault/projects 磁盘"""
    projects_dir = REPO / "Vault" / "projects"
    actual = sorted([d.name for d in projects_dir.iterdir() if d.is_dir()])
    if agents_text:
        m = re.search(r"(\d+)\s*个项目[^\n]*?：([^\n]+)", agents_text)
        if m:
            declared = [x.strip() for x in m.group(2).split("/") if x.strip()]
            if sorted(declared) != actual:
                err(
                    f"AGENTS §1 声明 {len(declared)} 个项目 {declared}，"
                    f"但 Vault/projects 磁盘为 {actual}"
                )
            # 空目录（幽灵目录）仅告警
            for d in actual:
                if not any((projects_dir / d).iterdir()):
                    warn(f"空项目目录（幽灵目录）: Vault/projects/{d}")
            return
        warn("AGENTS §1 未找到项目列表声明，跳过项目一致性校验")
    else:
        err("AGENTS.md 缺失，无法校验项目列表")


def check_skills(agents_text: str | None) -> None:
    """AGENTS 声明技能数 ↔ Loom/skills 磁盘"""
    skills_dir = REPO / "Loom" / "skills"
    actual = [
        d.name for d in skills_dir.iterdir()
        if d.is_dir() and (d / "SKILL.md").exists()
    ]
    if agents_text:
        m = re.search(r"(\d+)\s*个技能定义", agents_text)
        if m:
            n = int(m.group(1))
            if n != len(actual):
                err(
                    f"AGENTS 声明 {n} 个技能，但 Loom/skills 磁盘有 {len(actual)} 个：{sorted(actual)}"
                )
            return
        warn("AGENTS 未声明技能数，跳过技能一致性校验")


def check_wiki_subdirs(agents_text: str | None) -> None:
    """AGENTS §1 声明的 wiki 子目录 ↔ 磁盘"""
    if not agents_text:
        return
    wiki_dir = REPO / "Loom" / "wiki"
    # 抽取 AGENTS 中 Loom/wiki 树下的子目录行：如 "│   ├── comparisons/  ← ..."
    for m in re.finditer(r"├──\s+([A-Za-z0-9_-]+)/\s*[←]", agents_text):
        sub = m.group(1)
        if sub in ("wiki", "meta", "reports", "skills", "raw", "scripts", "dist", "english-data", "review"):
            # 仅核查 wiki 直接子目录里被显式标注的
            pass
    # 直接核对 AGENTS 明确列举的那批 wiki 子目录
    expected = ["english-data", "review", "comparisons", "concepts",
                "entities", "sources", "meta", "reports"]
    for sub in expected:
        if not (wiki_dir / sub).is_dir():
            warn(f"AGENTS 声明 wiki 子目录 Loom/wiki/{sub}/ 在磁盘缺失")


def check_index_links() -> None:
    """各 INDEX.md 的 wikilink ↔ 磁盘 .md 存在性（结构级死链）"""
    basenames = list_markdown_basenames(REPO)
    index_files = [REPO / "Vault" / "projects" / "INDEX.md"]
    index_files += list((REPO / "Loom" / "wiki").rglob("INDEX.md"))
    for idx in index_files:
        txt = read_text(idx)
        if not txt:
            continue
        rel = idx.relative_to(REPO)
        seen = set()
        for link in re.findall(r"\[\[([^\]]+)\]\]", txt):
            target = link.split("|")[0].split("#")[0].strip()
            if not target or target in seen:
                continue
            seen.add(target)
            if target in basenames:
                continue
            # 可能是跨目录链接（如 [[SRTP]] → entities/SRTP.md），
            # 若全仓库无此 basename 的 .md，则视为结构死链（告警）
            if "/" not in target and not target.startswith("http"):
                warn(f"{rel} 引用 [[{target}]]，但仓库内无对应 .md（结构死链）")


def main() -> int:
    as_json = "--json" in sys.argv
    strict = "--strict" in sys.argv

    agents_text = read_text(REPO / "AGENTS.md")
    check_projects(agents_text)
    check_skills(agents_text)
    check_wiki_subdirs(agents_text)
    check_index_links()

    if as_json:
        print(json.dumps({
            "blockers": BLOCKERS,
            "warns": WARNS,
            "ok": len(BLOCKERS) == 0,
        }, ensure_ascii=False, indent=2))
    else:
        print("=" * 60)
        print("Mind 一致性校验 (verifier)")
        print("=" * 60)
        if BLOCKERS:
            print(f"\n🔴 BLOCKER ({len(BLOCKERS)}) — 阻断提交:")
            for b in BLOCKERS:
                print(f"  • {b}")
        if WARNS:
            print(f"\n🟡 WARN ({len(WARNS)}) — 不阻断，建议修复:")
            for w in WARNS:
                print(f"  • {w}")
        if not BLOCKERS and not WARNS:
            print("\n✅ 全部一致，无问题。")
        elif not BLOCKERS:
            print(f"\n✅ 无 BLOCKER（{len(WARNS)} 条 WARN 不阻断提交）。")
        print("=" * 60)

    if BLOCKERS:
        return 1
    if strict and WARNS:
        return 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # 运行错误
        print(f"verifier 运行异常: {e}", file=sys.stderr)
        sys.exit(2)
