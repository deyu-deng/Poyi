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


def check_skill_count_vs_index() -> None:
    """Loom/skills/ 实际目录数 ↔ Loom/skills/INDEX.md 声明的 total_skills

    同时检查 INDEX.md 的 YAML 区是否注册了所有实际存在的 skill。
    任一不一致均为 BLOCKER，防止 Agent 绕过注册流程偷偷新建 skill 目录。
    """
    skills_dir = REPO / "Loom" / "skills"
    index_path = skills_dir / "INDEX.md"
    index_text = read_text(index_path)
    if not index_text:
        err("Loom/skills/INDEX.md 缺失，无法校验技能注册")
        return

    # 实际存在的 skill 目录（含 SKILL.md）
    actual = sorted([
        d.name for d in skills_dir.iterdir()
        if d.is_dir() and (d / "SKILL.md").exists()
    ])

    # INDEX.md 声明的总数
    total_m = re.search(r"total_skills:\s*(\d+)", index_text)
    declared_total = int(total_m.group(1)) if total_m else None

    if declared_total is not None and declared_total != len(actual):
        err(
            f"Loom/skills/INDEX.md 声明 total_skills={declared_total}，"
            f"但磁盘实际有 {len(actual)} 个 skill 目录：{actual}"
        )

    # INDEX.md YAML 区注册的 skill name 列表
    registered = set()
    for m in re.finditer(r"-\s+name:\s+(\S+)", index_text):
        registered.add(m.group(1))

    unregistered = set(actual) - registered
    if unregistered:
        err(
            f"以下 skill 目录在磁盘存在但未在 INDEX.md YAML 区注册：{sorted(unregistered)}。"
            f"请在 INDEX.md 补充 YAML 条目，或确认是否应合并到已有 skill（AGENTS.md §5 修改优先于新建）。"
        )

    # 如果 skill 总数增加了，额外提醒"修改优先于新建"规则
    if declared_total is not None and len(actual) > declared_total:
        warn(
            f"skill 总数增加：{declared_total} → {len(actual)}。"
            f"请确认这些新 skill 无法合并到已有 skill 中（参见 AGENTS.md §5 修改优先于新建、审计日志 2026-07-19）。"
        )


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


def check_srtp_literature_index() -> None:
    """srtp 项目：Patent/ 或 Papers/ 新增文件时，Literature-Index.md 是否同步更新。

    限定路径范围 Vault/projects/srtp/ 下。
    通过 git diff --cached --name-status 检查 staged changes：
      - 若 Patent/ 或 Papers/ 下有新增（A 状态）的 .md 文件
      - 但 Docs/Literature-Index.md 不在 staged changes 中
      → BLOCKER：新增文献但未更新 Literature-Index.md。
    """
    srtp_root = REPO / "Vault" / "projects" / "srtp"
    if not srtp_root.is_dir():
        return  # srtp 项目不存在，跳过

    try:
        output = subprocess.check_output(
            ["git", "diff", "--cached", "--name-status", "--", "Vault/projects/srtp/"],
            stderr=subprocess.DEVNULL,
            cwd=str(REPO),
        ).decode().strip()
    except subprocess.CalledProcessError:
        # git diff 失败（例如不在 git 仓库中），静默跳过
        return

    if not output:
        return  # srtp 目录下无任何 staged 变更

    new_patent_or_paper = False
    literature_index_staged = False

    for line in output.splitlines():
        line = line.strip()
        if not line:
            continue
        # 格式：<status>\t<path>
        # 合并 / 复制等操作可能产生多字符状态（如 "MM"），取首字符判断
        status, _, path = line.partition("\t")
        status = status[0] if status else ""

        if path.startswith("Vault/projects/srtp/Docs/Literature-Index.md"):
            literature_index_staged = True

        if status == "A" and (
            path.startswith("Vault/projects/srtp/Patent/") or
            path.startswith("Vault/projects/srtp/Papers/")
        ):
            new_patent_or_paper = True

    if new_patent_or_paper and not literature_index_staged:
        err(
            "srtp 项目：Patent/ 或 Papers/ 目录下有新增文献，"
            "但 Docs/Literature-Index.md 未同步更新。"
            "请在 Literature-Index.md 中添加新条目后重新 git add。"
        )


def staged_changes() -> list[tuple[str, str]]:
    """返回 staged 变更列表 [(status, path), ...]，status 为首字符归一。"""
    try:
        output = subprocess.check_output(
            ["git", "diff", "--cached", "--name-status"],
            stderr=subprocess.DEVNULL,
            cwd=str(REPO),
        ).decode("utf-8", errors="replace").strip()
    except subprocess.CalledProcessError:
        return []
    if not output:
        return []
    result = []
    for line in output.splitlines():
        line = line.strip()
        if not line:
            continue
        status, _, path = line.partition("\t")
        result.append((status[0] if status else "", path))
    return result


def staged_added_paths() -> list[str]:
    """仅返回 staged 中新增（A 状态）的路径。"""
    return [p for s, p in staged_changes() if s == "A"]


def check_hook_installed() -> None:
    """core.hooksPath 是否配置且指向 .githooks（双机激活保障）。

    .git/config 不随仓库走，Win 端 clone 后若未执行
    `git config core.hooksPath .githooks`，pre-commit 会静默失效。
    本检查把未配置升级为 BLOCKER，确保手动跑 verifier 或 CI 时能发现。
    """
    try:
        out = subprocess.check_output(
            ["git", "config", "--get", "core.hooksPath"],
            stderr=subprocess.DEVNULL,
            cwd=str(REPO),
        ).decode().strip()
    except subprocess.CalledProcessError:
        out = ""
    if out != ".githooks":
        err(
            "core.hooksPath 未配置为 .githooks（当前: %r）。"
            "请在新设备 clone 后执行: git config core.hooksPath .githooks"
            % (out or "<未设置>")
        )


FIXED_FILENAMES = {"AGENTS", "README", "INDEX", "SKILL", "LICENSE",
                   "CHANGELOG", "TODO", "META"}


def is_kebab_case(stem: str) -> bool:
    """kebab-case 判定：小写字母/数字/连字符，无大写、无下划线、无空格、无中文。"""
    if not stem or stem in FIXED_FILENAMES:
        return True
    return bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", stem))


def check_kebab_case() -> None:
    """staged 新增 .md 文件命名检查：kebab-case 仅约束 Loom/skills/ 下的 skill 文件。

    kebab-case 是用户对 skill 命名的专属要求（AGENTS.md §5 + filesystem §2）；
    其他位置的 .md 允许自然英文大写/空格/中文，不做 kebab 强制。
    只检查新增文件，不动历史遗留；固定基础设施文件名（AGENTS/README/INDEX/SKILL 等）豁免。
    """
    SKILLS_PREFIX = "Loom/skills/"
    for path in staged_added_paths():
        if not path.endswith(".md"):
            continue
        if not path.startswith(SKILLS_PREFIX):
            continue
        name = Path(path).name
        stem = name[:-3]
        if is_kebab_case(stem):
            continue
        err(
            f"新增 skill 文件命名违反 kebab-case（AGENTS.md §5，kebab 仅限 skills/）：{path}。"
            f"禁止大写/下划线/空格/中文，应如 {stem.lower().replace('_', '-').replace(' ', '-')}.md"
        )


def check_ai_watermark() -> None:
    """staged 新增/修改的 .md 文件禁止携带 AIGC 水印元数据与 AI 生成声明。

    覆盖两类污染：
      - frontmatter 中的 AIGC: 块（Label/ContentProducer/ProduceID/ReservedCode* 等）
      - 正文中的"内容由AI生成"等显式声明（Vault 禁 AI 元注释）
    """
    for _, path in staged_changes():
        if not path.endswith(".md"):
            continue
        p = REPO / path
        if not p.is_file():
            continue
        text = read_text(p)
        if not text:
            continue
        if re.search(r"^AIGC", text, flags=re.MULTILINE):
            err(f"{path} frontmatter 含 AIGC 水印元数据，请清除后提交。")
        if re.search(r"内容由AI生成|由AI生成，仅供参考", text):
            err(f"{path} 正文含 AI 生成声明（Vault 禁 AI 元注释），请删除后提交。")


SENSITIVE_PATTERNS = [
    r"(^|/)\.[^/]*(env|ssh|aws|kube|pypirc|npmrc)",
    r"(^|/)id_rsa([^/]*)?$",
    r"(^|/)(\.env[^/]*|.*\.pem|.*\.p12|.*\.key|.*\.keystore)$",
    r"(^|/)(.*token.*|.*secret.*|.*password.*|.*credential.*|.*apikey.*|.*api_key.*)$",
]


def check_sensitive_files() -> None:
    """staged 新增文件禁止命中敏感模式（密钥/凭据/配置文件）。"""
    for path in staged_added_paths():
        low = path.lower()
        if any(re.search(pat, low) for pat in SENSITIVE_PATTERNS):
            err(f"staged 新增文件疑似敏感凭据，已阻断：{path}。"
                f"确认需提交请改名或移入 .gitignore。")


def check_large_files() -> None:
    """staged 新增文件超过 10MB 给出 WARN（防历史污染）。"""
    for path in staged_added_paths():
        p = REPO / path
        if not p.is_file():
            continue
        try:
            size = p.stat().st_size
        except OSError:
            continue
        if size > 10 * 1024 * 1024:
            warn(f"新增文件过大（{size / 1024 / 1024:.1f}MB）：{path}。"
                 f"确认需要请使用 Git LFS 或调整 .gitignore。")


def _is_referenced(rel_path: str, base: str) -> bool:
    """仓库工作树中是否有其他文件引用了 rel_path 或 base 名。

    返回 True 表示被引用（非孤儿）。查不到（git 异常/无匹配）一律放行，避免误拦。
    注意：git grep 默认不搜未跟踪文件——若「引用方」也是同次提交新增的未跟踪文件，
    可能漏检；常见情形（引用方是已跟踪且被修改的 SKILL.md/AGENTS.md/shell）不受影响。
    """
    for needle in (base, rel_path):
        try:
            out = subprocess.run(
                ["git", "grep", "-F", "-l", "--", needle],
                cwd=str(REPO), capture_output=True, text=True,
            ).stdout
        except Exception:
            return True
        hits = [ln.strip() for ln in out.splitlines()
                if ln.strip() and ln.strip() != rel_path]
        if hits:
            return True
    return False


def check_orphan_files() -> None:
    """staged 新增的脚本文件（*.py/*.sh，排除 dist/）必须被仓库其他文件引用，
    否则疑似孤儿 → WARN。

    门卫原则：只拦不修。碎片化防线——新脚本必须要么被 import / shell 调用 /
    SKILL.md / AGENTS.md 引用，要么在提交信息中说明它是手动入口脚本。

    为何 WARN 而非 BLOCKER：collect_mac.sh、manage_skills.py、setup_retrieve.py
    等入口脚本本就是人工/launchd 调用，仓库内无引用属正常，阻断会误伤。
    """
    candidates = []
    for path in staged_added_paths():
        if path.startswith("dist/") or "/dist/" in path:
            continue
        low = path.lower()
        if not (low.endswith(".py") or low.endswith(".sh")):
            continue
        candidates.append(path)
    if not candidates:
        return
    for path in candidates:
        base = Path(path).name
        if not _is_referenced(path, base):
            warn(
                f"新增脚本疑似孤儿（未被任何文件引用）：{path}。"
                f"请确认其调用方（shell 调用 / import / SKILL.md / AGENTS.md），"
                f"或在提交信息中说明它是手动入口脚本。"
            )


def main() -> int:
    as_json = "--json" in sys.argv
    strict = "--strict" in sys.argv

    agents_text = read_text(REPO / "AGENTS.md")
    check_projects(agents_text)
    check_skills(agents_text)
    check_skill_count_vs_index()
    check_wiki_subdirs(agents_text)
    check_index_links()
    check_srtp_literature_index()
    check_hook_installed()
    check_kebab_case()
    check_ai_watermark()
    check_sensitive_files()
    check_large_files()
    check_orphan_files()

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
