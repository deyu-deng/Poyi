"""
统一 Exporter 接口 —— 每个平台导出器必须实现的基类。

约定：
- 每个 exporter 一个 .py 文件，放在 exporters/ 目录下
- 类名 = {Name}Exporter，继承 BaseExporter
- 实现 extract() → List[SessionDict]
- 新增平台 = 新增一个文件，aggregate_mac.py / aggregate_win.py 会自动发现

跨平台：BaseExporter 在 __init__ 里记录 self.is_mac，平台差异藏在各自 exporter 内部。
无法在当前平台运行的源（如 Win 专属的 Doubao）check_available() 返回 False。
"""

import sys
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from pathlib import Path
from datetime import datetime


class SessionDict:
    """单次会话的标准结构（规范 schema）。

    字段均为可选；不同源的丰富度不同，但统一字段含义：
    - agent:       平台名（marvis/antigravity/cursor/workbuddy/...）
    - session_id:  唯一会话 ID
    - title:       会话标题
    - model:       str 或 List[str]（Marvis/WorkBuddy 为模型列表）
    - source:      数据来源描述
    - messages:    [{role, content, time, ...}]，time 为 ISO8601 字符串
    - stats:       {message_count, tool_call_count, [models, total_tokens]}

    message 级可选透传字段（Mac 本地源更全）：
    - message_seq / event_seq_anchor / tool_call_id / response_id / tool_name
    - reasoning_content（AI 思考过程，仅 WorkBuddy 提供）
    """
    agent: str
    session_id: str
    title: str
    model: Any
    source: str
    messages: List[Dict]
    stats: Dict


def norm_date(ts) -> Optional[str]:
    """把各种时间戳规整为 YYYY-MM-DD，失败返回 None。"""
    if not ts:
        return None
    s = str(ts).replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(s).strftime("%Y-%m-%d")
    except Exception:
        pass
    try:
        return datetime.strptime(s[:10], "%Y-%m-%d").strftime("%Y-%m-%d")
    except Exception:
        return None


def _text(content, limit: Optional[int] = None) -> str:
    """把可能是 list/dict 的 content 转成纯文本字符串。"""
    if isinstance(content, str):
        t = content
    elif isinstance(content, list):
        parts = []
        for c in content:
            if isinstance(c, dict):
                parts.append(c.get("text") or c.get("content") or "")
            else:
                parts.append(str(c))
        t = "\n".join(p for p in parts if p)
    elif isinstance(content, dict):
        t = content.get("text") or content.get("content") or json_dumps_safe(content)
    else:
        t = str(content)
    if limit:
        t = t[:limit]
    return t


def json_dumps_safe(content) -> str:
    import json
    return json.dumps(content, ensure_ascii=False)


class BaseExporter(ABC):
    """所有平台导出器的基类"""

    # 子类必须覆盖
    name: str = "unknown"        # 平台标识（用于日志和数据标记）
    display_name: str = "Unknown"  # 显示名称

    def __init__(self, looM_root: Path):
        self.looM_root = looM_root
        self.is_mac = sys.platform == "darwin"
        self.raw_dir = looM_root / "raw" / "chat-logs" / "exports"

    @abstractmethod
    def check_available(self) -> bool:
        """检查数据源是否可用。返回 True 表示可以尝试提取。"""
        ...

    @abstractmethod
    def extract(self) -> List[Dict[str, Any]]:
        """
        提取对话数据。
        返回 session dict 列表，每个 session 包含 agent/session_id/title/model/source/messages/stats。
        如果不可用，返回空列表。
        """
        ...

    def get_source_description(self) -> str:
        """返回数据源的简短描述（用于日志）"""
        return f"{self.name} ({self.display_name})"
