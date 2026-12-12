"""Poyi 插件入口：往宿主注册一个纯记忆 provider。

宿主只认一个东西——``register(ctx)`` 里交出去的那个 ``MemoryProvider``。这里不做
任何别的装配：没有人读面要挂，没有 UI 要注册，没有钩子要装。数据根、库、锁、
抽取器全部在 provider 自己的 ``initialize`` 里按需建。
"""
from __future__ import annotations

from typing import Any

from .provider import PoyiMemoryProvider

PLUGIN_NAME = "poyi"
__version__ = "0.3.0"


def register(ctx: Any) -> None:
    """宿主加载插件时调用。"""
    ctx.register_memory_provider(PoyiMemoryProvider())


def create_provider() -> PoyiMemoryProvider:
    """测试与非插件场景的显式构造入口。"""
    return PoyiMemoryProvider()


__all__ = ["PLUGIN_NAME", "PoyiMemoryProvider", "__version__", "create_provider", "register"]
