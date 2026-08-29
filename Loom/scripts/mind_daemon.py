import os
import re
import sys
import uvicorn
from datetime import datetime
from pathlib import Path
from pydantic import BaseModel
from fastapi import FastAPI, Request

# Initialize FastAPI app
app = FastAPI(title="Mind Daemon (Nerve Center)")

# Base paths
MIND_ROOT = Path("D:/Projects/Poyi").resolve()
INBOX_DIR = MIND_ROOT / "Vault" / "inbox"

# Ensure inbox exists
os.makedirs(INBOX_DIR, exist_ok=True)

class WebhookPayload(BaseModel):
    content: str
    source: str = "mobile"
    type: str = "note"

def generate_kebab_case_filename(content: str) -> str:
    """Generate a safe kebab-case filename from content preview."""
    # Take first 15 chars, remove special characters, replace spaces with hyphens
    preview = content[:20].strip()
    # Keep only alphanumeric and spaces/hyphens for Chinese/English mixed safety
    # Actually, for Chinese, we might just want to use a timestamp if it's too complex.
    # Let's clean it up roughly.
    clean = re.sub(r'[^\w\s-]', '', preview)
    # Replace whitespace with hyphen
    kebab = re.sub(r'[\s]+', '-', clean).lower()
    
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    if kebab:
        return f"{timestamp}-{kebab}.md"
    return f"{timestamp}-incoming-note.md"

@app.post("/api/webhook/inbox")
async def receive_inbox_item(payload: WebhookPayload):
    """
    Receives text/ideas from mobile (e.g. via n8n or Shortcuts) 
    and saves them as Markdown files in Vault/inbox.
    """
    if not payload.content.strip():
        return {"status": "error", "message": "Content cannot be empty"}

    filename = generate_kebab_case_filename(payload.content)
    filepath = INBOX_DIR / filename

    # Prepare markdown content
    timestamp_full = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    md_content = f"""---
source: {payload.source}
type: {payload.type}
created: {timestamp_full}
processed: false
---

# 捕获灵感: {timestamp_full}

{payload.content}
"""

    # Write to file
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(md_content)
        
    print(f"\n[Mind Daemon] [OK] 接收到新灵感，已落盘 -> Vault/inbox/{filename}")
    
    # In the future, this is where we would trigger the watchdog logic to notify Marvis
    
    return {"status": "success", "file": filename, "path": str(filepath)}

@app.get("/ping")
def ping():
    return {"status": "alive", "time": datetime.now().isoformat()}

if __name__ == "__main__":
    print("""
=================================================
[Mind Daemon] (Nerve Center) is starting...
=================================================
Listening on http://0.0.0.0:8080
Waiting for mobile signals...
    """)
    uvicorn.run(app, host="0.0.0.0", port=8080, log_level="warning")
