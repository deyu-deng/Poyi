"""跨进程写锁：无模型串行写入器的第二道保险。

一条记忆库可能同时被两个会话、CLI 补录、宿主 flush 线程摸到。sqlite 本身能挡住
「同一条 SQL 互相咬」，挡不住「两段抽取交错写、半条事件连着另一段的实体」这种
跨进程的错位。所以写入段整段进文件锁：``O_CREAT | O_EXCL`` 原子创建，抢不到就退让，
超时抛 ``WriteLockTimeout``。

锁文件里写进程信息（pid／host／拿锁时间），超过 ``STALE_AFTER_SECONDS`` 视为陈旧锁
（进程被 kill -9 之后的残骸），直接接管。接管前会再核一次 mtime——避免把
一个刚好在续租的活锁当成死锁端掉（TOCTOU）。
"""
from __future__ import annotations

import errno
import json
import os
import socket
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator, Optional, Union

STALE_AFTER_SECONDS = 120.0
POLL_SECONDS = 0.05


class WriteLockTimeout(RuntimeError):
    """等不到写锁。携带持有者信息，便于上层如实说明「谁占着」。"""

    def __init__(self, path: Path, holder: Optional[dict], waited: float) -> None:
        self.path = Path(path)
        self.holder = holder or {}
        self.waited = waited
        who = self.holder.get("pid") or "?"
        super().__init__(f"写锁被占用（path={self.path}, pid={who}, 已等 {waited:.1f}s）")


def _holder_info(path: Path) -> dict:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8") or "{}")
    except (OSError, ValueError):
        return {}


def _try_create(path: Path) -> Optional[int]:
    try:
        fd = os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    except FileExistsError:
        return None
    except OSError as exc:  # pragma: no cover - 权限／只读介质
        raise WriteLockError(f"无法创建锁文件 {path}: {exc}") from exc
    try:
        os.write(fd, json.dumps({
            "pid": os.getpid(),
            "host": socket.gethostname(),
            "acquired_at": time.time(),
        }).encode("utf-8"))
    except OSError:  # pragma: no cover
        pass
    return fd


class WriteLockError(RuntimeError):
    """锁文件系统级失败。和「等超时」分开，别把故障说成拥塞。"""


def _is_stale(path: Path) -> bool:
    try:
        mtime = Path(path).stat().st_mtime
    except OSError:
        return False
    age = time.time() - mtime
    if age < STALE_AFTER_SECONDS:
        return False
    # 再核一次：拿到 mtime 之后文件被动过 ⇒ 有人正活着用，不许端。
    try:
        again = Path(path).stat().st_mtime
    except OSError:
        return False
    return again == mtime and (time.time() - again) >= STALE_AFTER_SECONDS


@contextmanager
def poyi_write_lock(path: Union[str, Path], timeout: float = 30.0) -> Iterator[Path]:
    """持锁执行写段。超时抛 :class:`WriteLockTimeout`，不静默降级成无锁写。"""
    lock_file = Path(path)
    lock_file.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    fd: Optional[int] = None
    while fd is None:
        fd = _try_create(lock_file)
        if fd is not None:
            break
        if _is_stale(lock_file):
            # 陈旧锁：直接摘掉再抢。抢不到就继续排队，不硬顶。
            try:
                lock_file.unlink()
            except OSError as exc:
                if exc.errno != errno.ENOENT:
                    raise WriteLockError(f"清理陈旧锁失败 {lock_file}: {exc}") from exc
            continue
        if time.monotonic() - started >= timeout:
            raise WriteLockTimeout(lock_file, _holder_info(lock_file),
                                   time.monotonic() - started)
        time.sleep(POLL_SECONDS)
    try:
        yield lock_file
    finally:
        try:
            os.close(fd)
        except OSError:  # pragma: no cover
            pass
        try:
            lock_file.unlink()
        except OSError:  # pragma: no cover
            pass


__all__ = [
    "POLL_SECONDS", "STALE_AFTER_SECONDS", "WriteLockError", "WriteLockTimeout",
    "poyi_write_lock",
]
