"""Chat log exporters for aggregation pipeline.

Each exporter is a subclass of BaseExporter implementing:
- check_available() -> bool
- extract() -> List[Dict[str, Any]]

Platform differences are hidden inside each exporter (the Mac/Win path & schema
branches live there). create_all_exporters() instantiates every registered
exporter; on a platform where a source is unavailable its check_available()
returns False and the orchestrator skips it.
"""

from pathlib import Path
from .base import BaseExporter
from .hermes import HermesExporter
from .marvis import MarvisExporter
from .antigravity import AntigravityExporter
from .windsurf import WindsurfExporter
from .doubao import DoubaoExporter
from .cursor import CursorExporter
from .workbuddy import WorkbuddyExporter

__all__ = [
    "BaseExporter",
    "HermesExporter",
    "MarvisExporter",
    "AntigravityExporter",
    "WindsurfExporter",
    "DoubaoExporter",
    "CursorExporter",
    "WorkbuddyExporter",
]

# 注册表：本地-only 的 Mac 源排在前面，Win-only 源靠后（仅影响遍历顺序，不影响结果）
EXPORTER_REGISTRY = [
    MarvisExporter,
    AntigravityExporter,
    CursorExporter,
    WorkbuddyExporter,
    HermesExporter,
    WindsurfExporter,
    DoubaoExporter,
]


def create_all_exporters(looM_root: Path) -> list:
    """按注册顺序创建所有导出器实例。"""
    return [cls(looM_root) for cls in EXPORTER_REGISTRY]
