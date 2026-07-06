import os
import re
import sys
import argparse
import shutil
from pathlib import Path

# Force stdout/stderr to use UTF-8 to prevent GBK encoding errors on Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

SKILLS_DIR = Path(r"D:\Mind\Loom\skills")
AGENTS_MD = Path(r"D:\Mind\AGENTS.md")
INDEX_MD = SKILLS_DIR / "INDEX.md"

# 默认遗留映射 (用于补全)
LEGACY_ROLE_MAP = {
    "Librarian": ["mind", "ingest", "query", "lint", "save", "research", "wiki-retrieve", "canvas", "wiki-mode", "think"],
    "Manager": ["inbox", "inbox-cleanup", "newproject", "profile", "zju"],
    "Tutor": ["review", "english", "exam", "notecraft"],
    "Engineer": ["filesystem", "papers", "notes"]
}

ROLE_META = {
    "Librarian": ("🔌/📚 **Librarian (知识总管)**", "维护 Wiki，处理全局接入，建立双链与图谱", "侦测到 `/mind` 或新落盘知识时自动运行。"),
    "Manager": ("🗂️ **Manager (信息中枢)**", "每日状态推送，项目骨架搭建", "每天定时 (Cron) 及侦测到项目状态翻转时运行。"),
    "Tutor": ("🎓 **Tutor (学习陪伴)**", "费曼复习与英语积累推送", "当 `mastery.json` 有复习节点到期时自动推送。"),
    "Engineer": ("🏗️ **Engineer (工程基建)**", "物理系统文件位置纠偏守门员", "当创建新文件/新项目发生物理路径偏离时拦截修复。"),
    "None": ("🌀 **Misc (未分类)**", "暂无角色归属的独立技能", "无")
}

def parse_frontmatter(content):
    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match: return {}, content
    yaml_text = match.group(1)
    body = content[match.end():]
    data = {}
    for line in yaml_text.split("\n"):
        line = line.strip()
        if not line or line.startswith("#"): continue
        if ":" in line:
            parts = line.split(":", 1)
            key = parts[0].strip()
            val = parts[1].strip().strip('"').strip("'")
            data[key] = val
    return data, body

def build_frontmatter(data):
    lines = ["---"]
    # 保证固定顺序
    for key in ["name", "role", "description"]:
        if key in data:
            if key == "description":
                lines.append(f'{key}: "{data[key]}"')
            else:
                lines.append(f"{key}: {data[key]}")
    for k, v in data.items():
        if k not in ["name", "role", "description"]:
            lines.append(f"{k}: {v}")
    lines.append("---")
    return "\n".join(lines)

def update_skill_metadata():
    print("[*] 正在扫描所有 Skill 并补全 YAML 元数据...")
    for item in SKILLS_DIR.iterdir():
        if item.is_dir() and (item / "SKILL.md").exists():
            skill_name = item.name
            skill_file = item / "SKILL.md"
            with open(skill_file, "r", encoding="utf-8") as f:
                content = f.read()
            
            data, body = parse_frontmatter(content)
            changed = False
            
            if "name" not in data or data["name"] != skill_name:
                data["name"] = skill_name
                changed = True
            
            if "role" not in data:
                # 尝试从映射推断
                inferred_role = "None"
                for role, skills in LEGACY_ROLE_MAP.items():
                    if skill_name in skills:
                        inferred_role = role
                        break
                data["role"] = inferred_role
                changed = True
            
            if "description" not in data:
                data["description"] = "No description provided."
                changed = True
                
            if changed:
                new_fm = build_frontmatter(data)
                with open(skill_file, "w", encoding="utf-8") as f:
                    f.write(new_fm + body)
                print(f"  + 更新了 {skill_name}/SKILL.md 的元数据")

def gather_skills():
    skills_by_role = {role: [] for role in ROLE_META.keys()}
    for item in sorted(SKILLS_DIR.iterdir()):
        if item.is_dir() and (item / "SKILL.md").exists():
            with open(item / "SKILL.md", "r", encoding="utf-8") as f:
                data, _ = parse_frontmatter(f.read())
                role = data.get("role", "None")
                if role not in skills_by_role:
                    role = "None"
                skills_by_role[role].append(data.get("name", item.name))
    return skills_by_role

def render_table(skills_by_role):
    lines = [
        "| 角色 / 触发器 | 核心职责 | 挂载技能子集 | 自动化触发条件 |",
        "|---|---|---|---|"
    ]
    for role, meta in ROLE_META.items():
        skills = skills_by_role.get(role, [])
        if not skills and role == "None": continue
        skill_str = ", ".join([f"`{s}`" for s in skills]) if skills else "无"
        lines.append(f"| {meta[0]} | {meta[1]} | {skill_str} | {meta[2]} |")
    return "\n".join(lines)

def inject_markdown(filepath, new_table):
    if not filepath.exists(): return
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    
    # 用正查找替换 <!-- SKILL_TABLE_START --> 和 <!-- SKILL_TABLE_END --> 之间的内容
    pattern = r"(<!-- SKILL_TABLE_START -->).*?(<!-- SKILL_TABLE_END -->)"
    if re.search(pattern, content, re.DOTALL):
        new_content = re.sub(pattern, f"\\1\n{new_table}\n\\2", content, flags=re.DOTALL)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"[*] 已成功更新 {filepath.name} 中的技能表格")
    else:
        print(f"[!] {filepath.name} 中未找到 <!-- SKILL_TABLE_START --> 锚点，跳过更新。")

def sync_docs():
    print("=== 开始同步文档 ===")
    update_skill_metadata()
    skills_by_role = gather_skills()
    table = render_table(skills_by_role)
    inject_markdown(AGENTS_MD, table)
    inject_markdown(INDEX_MD, table)
    print("=== 同步完成 ===")

def create_skill(name, role, desc):
    skill_dir = SKILLS_DIR / name
    if skill_dir.exists():
        print(f"错误: 技能 {name} 已存在")
        return
    
    skill_dir.mkdir(parents=True)
    skill_file = skill_dir / "SKILL.md"
    
    data = {
        "name": name,
        "role": role,
        "description": desc
    }
    
    with open(skill_file, "w", encoding="utf-8") as f:
        f.write(build_frontmatter(data) + f"\n\n# {name}\n\n此处编写该技能的具体逻辑...\n")
        
    print(f"[*] 成功创建技能 {name}")
    sync_docs()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Mind Skills Manager")
    subparsers = parser.add_subparsers(dest="command")
    
    sync_parser = subparsers.add_parser("sync", help="Synchronize metadata to markdown docs")
    
    create_parser = subparsers.add_parser("create", help="Create a new skill")
    create_parser.add_argument("name", help="Name of the skill")
    create_parser.add_argument("--role", default="None", help="Role (Librarian, Manager, Tutor, Engineer)")
    create_parser.add_argument("--desc", default="Auto-generated skill", help="Description")
    
    args = parser.parse_args()
    if args.command == "sync":
        sync_docs()
    elif args.command == "create":
        create_skill(args.name, args.role, args.desc)
    else:
        parser.print_help()
