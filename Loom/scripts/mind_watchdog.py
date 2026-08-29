"""
Mind Watchdog (自动化守护进程)
- 监听 Loom 和 Vault 的关键文件变更 (依据 propagation-map.md §13)
- 触发对应的后续行动 (如触发 Agent 运行, 或做轻量级自动化同步)
"""

import time
import os
import sys
import re
from datetime import datetime
from pathlib import Path
try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
except ImportError:
    print("Error: The 'watchdog' package is required. Please run 'pip install watchdog'.")
    sys.exit(1)

MIND_ROOT = Path("d:/Projects/Poyi").resolve()

class MindEventHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory:
            return
            
        path = Path(event.src_path)
        
        # 1. 监听对话归档
        if "chatlog" in path.as_posix() and "digested" in path.as_posix() and path.name == "knowledge.json":
            print(f"[Watchdog] 侦测到对话归档更新: {path}")
            self.trigger_librarian_ingest(path)
            
        # 2. 监听项目状态翻转
        elif "Vault" in path.as_posix() and "projects" in path.as_posix() and path.name == "progress.md":
            print(f"[Watchdog] 侦测到项目状态变更: {path}")
            self.trigger_manager_sync(path)
            
        # 3. 监听复习薄弱点
        elif "Loom" in path.as_posix() and "wiki" in path.as_posix() and "review" in path.as_posix() and path.name == "mastery.json":
            print(f"[Watchdog] 侦测到掌握度变更: {path}")
            self.trigger_tutor_update(path)

    def trigger_librarian_ingest(self, file_path: Path):
        # 自动化动作: 自动比对 JSON 内容与 plan.md
        # 落地 Agent: Librarian Sub-Agent
        print("  -> [Action] 派发 Librarian Ingest 任务 (RAG & 双链更新)...")

    def trigger_manager_sync(self, file_path: Path):
        # 自动化动作: 同步 inbox 的待办与项目进度 (纯 Python 零成本实装)
        print(f"  -> [Action] 开始解析 {file_path.parent.name}/progress.md 并同步至 activity_state.md...")
        try:
            # 1. 读取 progress.md
            with open(file_path, "r", encoding="utf-8") as f:
                progress_content = f.read()

            # 2. 解析当前状态和阻塞
            def extract_section(text, header_name):
                lines = text.split("\n")
                in_sec = False
                sec_items = []
                for line in lines:
                    line_strip = line.strip()
                    if line_strip.startswith("##") or line_strip.startswith("#"):
                        if in_sec:
                            break
                        if header_name in line_strip:
                            in_sec = True
                            continue
                    if in_sec:
                        if line_strip.startswith("-") or line_strip.startswith("*") or (line_strip and line_strip[0].isdigit() and line_strip[1:].startswith(".")):
                            item = re.sub(r'^[-*]\s*|\d+\.\s*', '', line_strip).strip()
                            if item:
                                sec_items.append(item)
                return "; ".join(sec_items) if sec_items else "无"

            status = extract_section(progress_content, "当前状态")
            blocker = extract_section(progress_content, "阻塞")

            # 3. 映射项目ID到表格名称
            project_id = file_path.parent.name
            project_mapping = {
                "aura": "Aura 气韵",
                "chassis": "启真车队（底盘车架组）",
                "srtp": "SRTP",
                "prism": "Prism",
                "lab": "实验项目合集",
                "website": "WebTools Hub",
                "vaelis": "Vaelis"
            }
            activity_name = project_mapping.get(project_id, project_id.capitalize())

            # 4. 读取与更新 activity_state.md
            state_file = MIND_ROOT / "Loom" / "skills" / "inbox" / "data" / "activity_state.md"
            if not state_file.exists():
                print(f"  [Error] 找不到目标文件: {state_file}")
                return

            with open(state_file, "r", encoding="utf-8") as f:
                state_content = f.read()

            lines = state_content.split("\n")
            new_lines = []
            
            # 定位表格，进行就地更新
            updated_row = False
            for line in lines:
                if line.startswith(f"| {activity_name} |"):
                    parts = [p.strip() for p in line.split("|")]
                    if len(parts) >= 4:
                        new_status = f"当前：{status}"
                        if blocker != "无":
                            new_status += f" (阻塞：{blocker})"
                        parts[3] = new_status
                        line = " | ".join(parts).strip()
                        updated_row = True
                new_lines.append(line)

            # 如果没找到这一行，我们在表格末尾插入
            if not updated_row:
                inserted = False
                for idx in range(len(new_lines) - 1, -1, -1):
                    if new_lines[idx].strip().startswith("|") and not new_lines[idx].strip().startswith("|---"):
                        new_status = f"当前：{status}"
                        if blocker != "无":
                            new_status += f" (阻塞：{blocker})"
                        new_row = f"| {activity_name} | `项目同步` | {new_status} |"
                        new_lines.insert(idx + 1, new_row)
                        inserted = True
                        break
                if not inserted:
                    # 如果根本没有表格，追加一个新表格
                    new_lines.append("\n## 项目状态")
                    new_lines.append("| 项目 | 来源 | 状态 |")
                    new_lines.append("|---|---|---|")
                    new_status = f"当前：{status}"
                    if blocker != "无":
                        new_status += f" (阻塞：{blocker})"
                    new_lines.append(f"| {activity_name} | `项目同步` | {new_status} |")

            # 更新顶部的 updated: yyyy-mm-dd 时间戳
            today_str = datetime.now().strftime("%Y-%m-%d")
            updated_state_content = "\n".join(new_lines)
            updated_state_content = re.sub(
                r'updated:\s*\d{4}-\d{2}-\d{2}',
                f'updated: {today_str}',
                updated_state_content
            )

            # 写回文件
            with open(state_file, "w", encoding="utf-8") as f:
                f.write(updated_state_content)

            print(f"  [OK] 成功同步 {activity_name} 状态至 activity_state.md")

        except Exception as e:
            print(f"  [Error] 同步失败: {e}")

    def trigger_tutor_update(self, file_path: Path):
        # 自动化动作: 在对应笔记中注入 [!] 待补强
        # 落地 Agent: Tutor Sub-Agent
        print("  -> [Action] 派发 Tutor 笔记补强标记任务...")

def start_watchdog():
    observer = Observer()
    handler = MindEventHandler()
    
    loom_dir = MIND_ROOT / "Loom"
    vault_dir = MIND_ROOT / "Vault"
    
    if loom_dir.exists():
        observer.schedule(handler, str(loom_dir), recursive=True)
    if vault_dir.exists():
        observer.schedule(handler, str(vault_dir), recursive=True)
        
    observer.start()
    print(f"Mind Watchdog 启动成功。开始执行基于事件驱动的高自动化拦截...")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\nMind Watchdog 已安全停止。")
    observer.join()

if __name__ == "__main__":
    start_watchdog()
