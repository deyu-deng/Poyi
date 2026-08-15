#!/usr/bin/env python3
"""Loom Skills Compiler — 将多文件 skill 结构编译为单文件 dist。

使用方式: python3 compile.py
输出目录: ../../dist/
"""

import os
import re
import sys
from pathlib import Path

# Force stdout/stderr to use UTF-8 to prevent GBK encoding errors on Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

LOOM_DIR = Path(__file__).resolve().parent.parent  # /Users/ciel/Documents/Loom/
SKILLS_DIR = LOOM_DIR / "skills"                     # /Users/ciel/Documents/Loom/skills/
DIST_DIR = LOOM_DIR / "dist"                         # /Users/ciel/Documents/Loom/dist/

# 不需要编译的 skill（animation 子系统独立、notecraft 独立）
SKIP_SKILLS = {"animation", "notecraft", "NoteCraft"}

# 需要内联的子文件类型
REF_PATTERNS = [
    ("references/", "references/"),
    ("modules/", "modules/"),
    ("schemas/", "schemas/"),
    ("projects/", "projects/"),
    ("platforms/", "references/platforms/"),  # 在 filesystem 下
]

def find_referenced_files(skill_dir: Path, content: str) -> list[tuple[str, Path]]:
    """从 SKILL.md 内容中提取所有引用的子文件路径。"""
    refs = []
    seen = set()

    # 通用正则：匹配 references/xxx.md, modules/xxx.md, schemas/xxx.md, projects/xxx.md, platforms/xxx.md
    pattern = r'(?:references/(?:platforms/)?|modules/|schemas/|projects/)[\w/-]+\.(?:md|py)'
    matches = re.findall(pattern, content)

    for m in matches:
        if m in seen:
            continue
        seen.add(m)

        # 尝试多种路径组合
        candidates = [
            skill_dir / m,                                    # 直接拼接
            skill_dir / "references" / m.replace("references/", "", 1),  # 去掉重复前缀
        ]
        found = False
        for file_path in candidates:
            if file_path.exists():
                refs.append((m, file_path))
                found = True
                break

    return refs


def annotate_inline_refs(content: str, refs: list[tuple[str, Path]]) -> str:
    """在正文中的子文件引用处添加 (见附录 xxx) 标注。"""
    for ref_name, _ in refs:
        # 转义 ref_name 用于正则
        escaped = re.escape(ref_name)
        # 替换形如 `references/xxx.md` 的文字引用，添加附录标注
        # 但如果已经有 (见附录 标注，则跳过
        content = re.sub(
            rf'({escaped})(?!\s*\(见附录)',
            rf'\1 (见附录 \1)',
            content
        )
    return content


def compile_skill(skill_name: str) -> tuple[int, int, list[str]]:
    """编译单个 skill，返回 (源行数, 编译后行数, 附录文件列表)。"""
    skill_dir = SKILLS_DIR / skill_name
    skill_md = skill_dir / "SKILL.md"

    if not skill_md.exists():
        print(f"  ⚠️  跳过 {skill_name}: SKILL.md 不存在")
        return 0, 0, []

    content = skill_md.read_text(encoding="utf-8")
    src_lines = content.count("\n") + 1

    # 找到引用文件
    refs = find_referenced_files(skill_dir, content)

    # 标注内联引用
    compiled = annotate_inline_refs(content, refs)

    # 追加附录
    appendix_files = []
    if refs:
        compiled += "\n"
        for ref_name, ref_path in refs:
            try:
                ref_content = ref_path.read_text(encoding="utf-8")
            except Exception as e:
                ref_content = f"> ⚠️ 无法读取: {e}\n"
                print(f"    ⚠️  无法读取附录: {ref_path}")

            compiled += f"\n---\n## 附录: {ref_name}\n\n{ref_content}\n"
            appendix_files.append(ref_name)

    # 添加 source 标注
    compiled = f"<!-- source: {skill_name} -->\n{compiled}"

    dist_lines = compiled.count("\n") + 1

    # 写入 dist
    out_path = DIST_DIR / f"{skill_name}.md"
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out_path.write_text(compiled, encoding="utf-8")

    return src_lines, dist_lines, appendix_files


def main():
    print("=" * 60)
    print("Loom Skills Compiler")
    print(f"源目录: {SKILLS_DIR}")
    print(f"输出目录: {DIST_DIR}")
    print("=" * 60)

    # 找到所有 skill
    skills = []
    for d in sorted(SKILLS_DIR.iterdir()):
        if d.is_dir() and d.name not in SKIP_SKILLS:
            if (d / "SKILL.md").exists():
                skills.append(d.name)

    print(f"\n发现 {len(skills)} 个 skill 需要编译:")
    for s in skills:
        print(f"  - {s}")

    total_src = 0
    total_dist = 0
    results = []

    for skill_name in skills:
        print(f"\n📦 编译 {skill_name}...")
        src_lines, dist_lines, appendices = compile_skill(skill_name)
        if dist_lines > 0:
            print(f"   {src_lines} 行 → {dist_lines} 行")
            if appendices:
                print(f"   附录: {', '.join(appendices)}")
            total_src += src_lines
            total_dist += dist_lines
            results.append((skill_name, src_lines, dist_lines, appendices))

    # 汇总
    print("\n" + "=" * 60)
    print("编译完成")
    print("=" * 60)
    print(f"\n| Skill | 源行数 | 编译后行数 | 附录数 |")
    print(f"|---|---|---|---|")
    for name, src, dist, apps in results:
        print(f"| {name} | {src} | {dist} | {len(apps)} |")
    print(f"\n总计: {total_src} 行 → {total_dist} 行 ({len(results)} 个 skill)")

    # 报告
    total_files = len(list(DIST_DIR.glob("*.md")))
    total_lines = sum(len(f.read_text(encoding="utf-8").splitlines()) for f in DIST_DIR.glob("*.md"))
    print(f"\nDist 目录: {total_files} 个 .md 文件, 总计 {total_lines} 行")


if __name__ == "__main__":
    main()
