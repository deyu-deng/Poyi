"""数据根解析 —— SAG 版只保留 ``data_root``。

旧版这里同时解析 ``Vault``／``Loom`` 两个物理根，并维护 ``SAFE_PREFIXES``（21 项）、
``MEMORY_ZONES``、``HUMAN_KINDS`` 一整套「人读面拓扑」。纯记忆插件不承认人读面，
所以整层拓扑连同双根一起删掉：本模块只回答一个问题——**数据根在哪**，以及
「某个相对路径是不是还在根里」（路径安全仍然要留，它是写盘的唯一防线）。

解析优先级（从高到低）：

1. 调用方显式传入 ``explicit``；
2. 环境变量 ``POYI_DATA_ROOT``（临时覆盖，测试与多实例用）；
3. 本包 ``plugin.yaml`` 的 ``data_root``（宿主读的也是这一份，不另造第二真相）；
4. 仓库根（``plugin/`` 的上一级），便于本地直接跑。

解析失败一律返回 ``None``，由调用方决定报错还是降级——本模块不猜目录、不建目录。
"""
from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Optional, Union

DATA_ROOT_ENV = "POYI_DATA_ROOT"

MANIFEST_FILENAME = "plugin.yaml"
#: 记忆库（event／entity／event_entity 三表都在这里）。
DB_FILENAME = "poyi.db"
#: 同意流水（追加式，独立于记忆库：记忆库可以被别的东西重写，流水不许）。
CONSENT_DB_FILENAME = "consent.db"
#: 写锁文件（跨进程串行写）。
LOCK_FILENAME = "poyi.write.lock"

_DATA_ROOT_RE = re.compile(r"^data_root\s*:\s*(.+?)\s*$", re.MULTILINE)


class PoyiUnavailable(RuntimeError):
    """数据根不可用（未声明、被删、不可写）。读侧据此报「未配置」，不静默。"""


class UnsafePath(ValueError):
    """相对路径逃出数据根（``..``／绝对路径／符号链接外逃）。"""


def manifest_path() -> Path:
    """本包的 ``plugin.yaml`` 绝对路径。"""
    return Path(__file__).resolve().parent / MANIFEST_FILENAME


def _declared_data_root() -> Optional[str]:
    """从 ``plugin.yaml`` 里抠 ``data_root``。

    故意不上 PyYAML：宿主装插件时也不要求插件自带依赖，这里只认一行 ``key: value``。
    抠不到就返回 ``None``——猜一个默认路径比报「未配置」危险得多。
    """
    try:
        text = manifest_path().read_text(encoding="utf-8")
    except OSError:
        return None
    match = _DATA_ROOT_RE.search(text)
    if not match:
        return None
    raw = match.group(1).strip().strip('"').strip("'")
    if not raw or raw.startswith("#"):
        return None
    return os.path.expanduser(raw)


def candidate_data_root(explicit: Union[str, Path, None] = None) -> Optional[str]:
    """只回答「有没有人声明过数据根」，不管目录在不在。

    宿主要在 ``initialize`` 之前判定接不接这家 provider，那一步若要求目录已存在，
    首次安装就永远接不上——目录本来要等 ``initialize`` 才建。所以这里只做声明检查，
    建目录与连库交给 :func:`ensure_data_root`。仍然不猜：没声明就是 ``None``。
    """
    for cand in (explicit, os.environ.get(DATA_ROOT_ENV, "").strip(), _declared_data_root()):
        if cand:
            return os.path.expanduser(str(cand))
    return None


def resolve_data_root(explicit: Union[str, Path, None] = None) -> Optional[Path]:
    """按优先级解析数据根；解析不到返回 ``None``（不猜）。"""
    candidates: list = [explicit]
    env = os.environ.get(DATA_ROOT_ENV, "").strip()
    if env:
        candidates.append(os.path.expanduser(env))
    declared = _declared_data_root()
    if declared:
        candidates.append(declared)
    # 本地跑（仓库里 ``plugin/`` 的上一级）——只在前面都没答案时才用。
    candidates.append(Path(__file__).resolve().parent.parent)

    for candidate in candidates:
        if not candidate:
            continue
        try:
            path = Path(candidate).expanduser().resolve()
        except (OSError, RuntimeError):
            continue
        if path.exists():
            return path
    return None


def require_data_root(explicit: Union[str, Path, None] = None) -> Path:
    """解析数据根，失败抛 :class:`PoyiUnavailable`。写侧必须走这个。"""
    root = resolve_data_root(explicit)
    if root is None:
        raise PoyiUnavailable(
            "Poyi 数据根未配置：请在 plugin.yaml 里声明 data_root，"
            f"或设置环境变量 {DATA_ROOT_ENV}"
        )
    return root


def ensure_data_root(explicit: Union[str, Path, None] = None) -> Optional[Path]:
    """确保数据根存在（只补目录本身，不补任何子结构）。建不出来返回 ``None``。

    与 :func:`resolve_data_root` 的分工：那边要求目录已存在（读侧不许凭空指向一个
    不存在的根），这边**按声明建**——插件首次安装时数据根目录本来就不存在，要求它
    先存在等于永远装不上。先按声明建，建不出来再退回「找已存在的可用目录」。
    """
    declared = candidate_data_root(explicit)
    if declared:
        try:
            path = Path(declared).expanduser().resolve()
        except (OSError, RuntimeError):
            path = None
        if path is not None:
            try:
                path.mkdir(parents=True, exist_ok=True)
                return path
            except OSError:
                pass
    return resolve_data_root(explicit)


def db_path(root: Union[str, Path, None] = None) -> Path:
    """记忆库路径。``root`` 为空时按 :func:`resolve_data_root` 解析。"""
    base = Path(root).expanduser() if root else require_data_root()
    return Path(base) / DB_FILENAME


def consent_db_path(root: Union[str, Path, None] = None) -> Path:
    """同意流水库路径。环境变量 ``PLOBI_CONSENT_DB`` 优先（宿主对账工单用同一变量）。"""
    override = os.environ.get("PLOBI_CONSENT_DB", "").strip()
    if override:
        return Path(os.path.expanduser(override))
    base = Path(root).expanduser() if root else require_data_root()
    return Path(base) / CONSENT_DB_FILENAME


def lock_path(root: Union[str, Path, None] = None) -> Path:
    """跨进程写锁文件路径。"""
    base = Path(root).expanduser() if root else require_data_root()
    return Path(base) / LOCK_FILENAME


def is_inside(root: Union[str, Path], target: Union[str, Path]) -> bool:
    """``target``（已解决符号链接）是否仍在 ``root`` 里。"""
    try:
        base = Path(root).expanduser().resolve()
        probe = Path(target).expanduser().resolve()
    except (OSError, RuntimeError):
        return False
    if base == probe:
        return True
    return base in probe.parents


def safe_target(root: Union[str, Path], relative: str) -> Path:
    """把 ``relative`` 归一化到数据根内；越界抛 :class:`UnsafePath`。

    这是旧 ``safe_target`` 的唯一剩余职责（白名单那套随人读面一起删了）：
    绝对路径／``..`` 外逃／解析后跑到根外面，三种都拒。
    """
    raw = str(relative or "").strip()
    if not raw:
        raise UnsafePath("空路径")
    if os.path.isabs(raw) or raw.startswith("~"):
        raise UnsafePath(f"拒绝绝对路径：{raw!r}")
    base = Path(root).expanduser().resolve()
    candidate = (base / raw)
    # 先做纯文本归一化再碰磁盘，避免 ``a/../../x`` 这种解析前就出手。
    normalized = os.path.normpath(str(candidate))
    if normalized != str(base) and not normalized.startswith(str(base) + os.sep):
        raise UnsafePath(f"路径逃出数据根：{raw!r}")
    probe = Path(normalized)
    # 已存在的部分再看一次符号链接：盘上的软链可能把写到的地方换掉。
    if probe.exists() and not is_inside(base, probe):
        raise UnsafePath(f"路径经符号链接逃出数据根：{raw!r}")
    return probe


__all__ = [
    "CONSENT_DB_FILENAME",
    "DATA_ROOT_ENV",
    "DB_FILENAME",
    "LOCK_FILENAME",
    "MANIFEST_FILENAME",
    "PoyiUnavailable",
    "UnsafePath",
    "candidate_data_root",
    "consent_db_path",
    "db_path",
    "ensure_data_root",
    "is_inside",
    "lock_path",
    "manifest_path",
    "require_data_root",
    "resolve_data_root",
    "safe_target",
]
