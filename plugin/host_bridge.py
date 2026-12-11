"""宿主能力的唯一入口——插件里的「过渡层」，只此一处知道宿主模块叫什么。

P2 插件化的硬约束是「插件不得反向依赖 Plobi 业务模块」。21 个模块里绝大多数只依赖
标准库与本包内的相对模块；剩下那些**必须问宿主**的（名册、待批记录、笔记契约、
宿主配置与状态库），原本散在十来个文件里各写一行 ``from plobi.x import y``。
现在它们统一改成 ``from .host_bridge import y``，**宿主模块名只出现在这个文件里**：

===========================  =====================================  ==========================
导出的名字                     背后的宿主模块                          为什么要宿主那一份
===========================  =====================================  ==========================
``load_registry``              ``plobi.agents.registry``              名册是宿主的运行时账本
``entry_for_profile``          ``plobi.agents.registry``              同上
``_project_safe_id``           ``plobi.agents.registry``              目录名归一，只许一处
``validate_note``              ``plobi.human.notes_contract``         笔记 frontmatter 契约
``note_manage``（模块）         ``plobi.human.note_manage``            改名／删除要过宿主的实现
``publish_project_daily_summary``  ``plobi.agenda.mind_sync``          写宿主议程，再由宿主流进脑
``LessonLedger``               ``plobi.delegation.lesson_ledger``     经验账本的写入口
``load_config``                ``plobi_cli.config``                   宿主配置树
``get_plobi_home``             ``plobi_constants``                    宿主数据家（探测用，非本插件数据根）
``get_plobi_state_home``       ``plobi_constants``                    宿主状态家
``get_shared_plobi_root``      ``plobi_constants``                    宿主共享根
``SessionDB``                  ``plobi_state``                        宿主会话库
``MemoryStore`` 等             ``tools.memory_tool``                  宿主记忆库读写与状态解析
``write_approval``（模块）       ``tools.write_approval``               待批写入通道
``handle_pending_subcommand``  ``plobi_cli.write_approval_commands``  待批子命令
===========================  =====================================  ==========================

为什么不抄一份进插件：这些要么读宿主的运行时账本、要么改宿主的业务状态，抄进来
就是两个真相。插件**仍然调用宿主的那一份实现**，只是把「import 了谁」收敛到这一处
——宿主以后用插件 SDK 交出对应能力时，改这张表即可，其余 21 个模块一行不用动。

**降级口径**：宿主缺席（插件在别的宿主里跑，或宿主把模块拆了）时，取这些名字抛
:class:`HostDependencyMissing`。调用方本来多包在 ``except Exception`` 里（读不到就
当「认不出」），所以缺席不会炸主流程，但也不会假装成功。

**不属于这里的东西**：抽象基类 ``agent.memory_provider.MemoryProvider`` 是宿主**公开
SDK**，插件直接 ``from agent.memory_provider import MemoryProvider``——那不是业务
依赖，是契约，不进桥接表。
"""

from __future__ import annotations

import importlib
from typing import Any

__all__ = [
    "HostDependencyMissing",
    "LessonLedger",
    "MemoryStore",
    "_project_safe_id",
    "entry_for_profile",
    "get_memory_dir",
    "get_plobi_home",
    "get_plobi_state_home",
    "get_shared_plobi_root",
    "handle_pending_subcommand",
    "load_config",
    "load_on_disk_store",
    "load_registry",
    "memory_limits_from_config",
    "memory_path",
    "note_manage",
    "parse_status_sections",
    "publish_project_daily_summary",
    "resolve_agent_slug",
    "status_path",
    "validate_note",
    "write_approval",
]


class HostDependencyMissing(RuntimeError):
    """宿主没提供这一项能力（插件独立运行，或宿主版本不含该模块）。"""


def _load(dotted: str) -> Any:
    try:
        return importlib.import_module(dotted)
    except Exception as exc:  # noqa: BLE001 - 任何导入失败都按「宿主没这能力」计
        raise HostDependencyMissing(f"{dotted} is not available in this host: {exc}") from exc


#: 名字 → (宿主模块, 该模块里的属性名；``None`` 表示**整个模块**本身)。
_EXPORTS: dict[str, tuple[str, str | None]] = {
    # 业务侧账本与契约
    "load_registry": ("plobi.agents.registry", "load_registry"),
    "entry_for_profile": ("plobi.agents.registry", "entry_for_profile"),
    "_project_safe_id": ("plobi.agents.registry", "_project_safe_id"),
    "validate_note": ("plobi.human.notes_contract", "validate_note"),
    "note_manage": ("plobi.human.note_manage", None),
    "publish_project_daily_summary": ("plobi.agenda.mind_sync", "publish_project_daily_summary"),
    "LessonLedger": ("plobi.delegation.lesson_ledger", "LessonLedger"),
    # 宿主平台侧：配置、状态库、记忆库、待批通道
    "load_config": ("plobi_cli.config", "load_config"),
    "get_plobi_home": ("plobi_constants", "get_plobi_home"),
    "get_plobi_state_home": ("plobi_constants", "get_plobi_state_home"),
    "get_shared_plobi_root": ("plobi_constants", "get_shared_plobi_root"),
    "SessionDB": ("plobi_state", "SessionDB"),
    "MemoryStore": ("tools.memory_tool", "MemoryStore"),
    "memory_limits_from_config": ("tools.memory_tool", "memory_limits_from_config"),
    "memory_path": ("tools.memory_tool", "memory_path"),
    "parse_status_sections": ("tools.memory_tool", "parse_status_sections"),
    "status_path": ("tools.memory_tool", "status_path"),
    "get_memory_dir": ("tools.memory_tool", "get_memory_dir"),
    "_l0_trust_category": ("tools.memory_tool", "_l0_trust_category"),
    "resolve_agent_slug": ("tools.memory_tool", "resolve_agent_slug"),
    "load_on_disk_store": ("tools.memory_tool", "load_on_disk_store"),
    "write_approval": ("tools.write_approval", None),
    "handle_pending_subcommand": ("plobi_cli.write_approval_commands", "handle_pending_subcommand"),
}


def __getattr__(name: str) -> Any:
    """PEP 562：``from .host_bridge import load_config`` 走这里，按需加载、不预载。"""
    target = _EXPORTS.get(name)
    if target is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    dotted, attr = target
    module = _load(dotted)
    return module if attr is None else getattr(module, attr)
