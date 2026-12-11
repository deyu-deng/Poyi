"""档案本体（``dossier.json``）读侧契约——插件内的最小实现。

迁移自 ``plobi/human/dossier_profile.py``（P2 插件化），**只搬读侧那一半**：
插件只需要「把一份 ``dossier.json`` 读成 Stage／DossierProfile」这三件事
（:func:`read_profile`／:class:`Stage`／:class:`DossierProfile`／:data:`PROFILE_FILENAME`），
不需要宿主那边的写回、名册解析、md 迁移。写侧仍在宿主，谁写谁负责。

形状口径与宿主逐字一致：``stages`` 里缺 ``title`` 的跳那一条（不炸整份）、
``due``／``kind`` 空着不出现、``kind`` 只认 :data:`STAGE_KINDS` 那个闭集。
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

#: 档案本体那一份文件名（与宿主的 ``tasks.json`` 同目录）。
PROFILE_FILENAME = "dossier.json"
#: 记录形状的版本号；加字段时在这里加一档，旧记录照旧读。
PROFILE_VERSION = 1

#: 节点性质闭集（里程碑／阶段／硬截止／重复）。
STAGE_KINDS: tuple[str, ...] = ("milestone", "stage", "deadline", "recurring")


class ProfileError(RuntimeError):
    """档案本体这一层的失败。"""


@dataclass
class Stage:
    """一个阶段（进度条上的一个节点）。"""

    id: str
    title: str
    detail: str = ""
    done: bool = False
    due: str = ""
    kind: str = ""

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "id": self.id,
            "title": self.title,
            "detail": self.detail,
            "done": self.done,
        }
        if self.due:
            data["due"] = self.due
        if self.kind:
            data["kind"] = self.kind
        return data


@dataclass
class DossierProfile:
    """一档档案。"""

    agent: str
    title: str = ""
    category: str = "projects"
    goal: str = ""
    status: str = ""
    stages: list[Stage] = field(default_factory=list)
    registry: dict[str, Any] = field(default_factory=dict)
    updated: str = ""
    log: str = ""
    cadence: str = ""

    @property
    def milestones_done(self) -> int:
        return sum(1 for stage in self.stages if stage.done)

    @property
    def milestones_total(self) -> int:
        return len(self.stages)

    def to_dict(self) -> dict[str, Any]:
        return {
            "version": PROFILE_VERSION,
            "agent": self.agent,
            "title": self.title or self.agent,
            "category": self.category,
            "goal": self.goal,
            "status": self.status,
            "stages": [stage.to_dict() for stage in self.stages],
            "registry": dict(self.registry),
            "updated": self.updated,
            "log": self.log,
            "cadence": self.cadence,
        }


@dataclass
class ProfileFile:
    """读回来的整份档案。``error`` 有值 = 读不到（不是「什么都没有」）。"""

    exists: bool
    error: str | None
    profile: DossierProfile | None

    def to_dict(self) -> dict[str, Any]:
        return {
            "exists": self.exists,
            "error": self.error,
            "profile": self.profile.to_dict() if self.profile else None,
        }


def _parse_stages(raw: Any) -> list[Stage]:
    """阶段列表：缺 ``title`` 的**跳过那一条**，不炸整份；老档案照旧读。"""
    if not isinstance(raw, list):
        return []
    stages: list[Stage] = []
    for index, entry in enumerate(raw, start=1):
        if not isinstance(entry, dict):
            continue
        title = str(entry.get("title") or "").strip()
        if not title:
            continue
        kind = str(entry.get("kind") or "").strip()
        stages.append(
            Stage(
                id=str(entry.get("id") or f"s{index}").strip(),
                title=title,
                detail=str(entry.get("detail") or "").strip(),
                done=bool(entry.get("done")),
                due=str(entry.get("due") or "").strip(),
                kind=kind if kind in STAGE_KINDS else "",
            )
        )
    return stages


def _parse_profile(raw: dict[str, Any]) -> DossierProfile:
    """把文件里的东西收成一份档案。缺字段补默认，坏的跳过。"""
    registry = raw.get("registry")
    profile = DossierProfile(
        agent=str(raw.get("agent") or "").strip(),
        title=str(raw.get("title") or "").strip(),
        category=str(raw.get("category") or "projects").strip() or "projects",
        goal=str(raw.get("goal") or "").strip(),
        status=str(raw.get("status") or "").strip(),
        stages=_parse_stages(raw.get("stages")),
        registry=dict(registry) if isinstance(registry, dict) else {},
        updated=str(raw.get("updated") or "").strip(),
        log=str(raw.get("log") or "").strip(),
        cadence=str(raw.get("cadence") or "").strip(),
    )
    if not profile.agent:
        profile.agent = profile.title
    return profile


def read_profile(path: Path) -> ProfileFile:
    """读一份档案本体。坏了不抛异常糊住读手——返回「读不到」这一格。"""
    if not path.is_file():
        return ProfileFile(exists=False, error=None, profile=None)
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        logger.warning("dossier profile: %s is unreadable: %s", path, exc)
        return ProfileFile(
            exists=True, error=f"{path.name} is not valid JSON: {exc}", profile=None
        )
    if not isinstance(raw, dict):
        return ProfileFile(
            exists=True, error=f"{path.name} must be a JSON object", profile=None
        )
    return ProfileFile(exists=True, error=None, profile=_parse_profile(raw))
