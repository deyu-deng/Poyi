"""Poyi（珀忆）——一个普通记忆插件：本地数据根 ＋ 待批写入。

插件化前它叫「官方脑」（``plobi/mind``，宿主内核一等公民）；P2 之后它和
``plugins/memory/`` 下那八家第三方 provider 用同一个契约，没有特权：

* **怎么被认出来**：本包自带 ``plugin.yaml``（``provides_memory_provider: true``、
  ``data_root: …``）与下面这个 ``register(ctx)``；宿主扫到目录时据此认出「这是一家
  记忆 provider」。
* **怎么交出去**：``register(ctx)`` 里调 ``ctx.register_memory_provider()``，宿主拿到的
  就是 :class:`provider.PoyiMemoryProvider`。加载器两套口径都认（先试 ``register()``，
  再回落到「找 MemoryProvider 子类」）——这里显式走前者，意图写在纸上。
* **数据根归谁**：归本包自己。``plugin.yaml`` 声明 ``data_root``，``paths`` 读它、
  缺结构自己建（``ensure_data_root``）；宿主不再替插件猜家、不再替插件建目录。
* **依赖谁**：只依赖宿主**公开 SDK**（``agent.memory_provider.MemoryProvider``）与
  标准库；需要宿主运行时账本的那几处全部走 ``host_bridge``，本包不反向依赖宿主业务模块。

包里那 21 个模块的分工没变（读直连、写排队、路径唯一真相），变的只是「住在哪、谁声明」：

- 读：:mod:`.reader`（直连，不排队）
- 写：:mod:`.writer`（一次一条，模型不在路径里）
- 路：:mod:`.paths`（数据根与安全前缀的唯一真相）
"""

from __future__ import annotations

from .paths import (
    AI_WRITE_ROOT,
    MEMORY_ZONES,
    SAFE_PREFIXES,
    MindUnavailable,
    Roots,
    UnsafeMindPath,
    ensure_data_root,
    is_memory_zone,
    is_safe_relative,
    logical_target,
    real_target,
    resolve_root,
    resolve_roots,
)
from .provider import PoyiMemoryProvider
from .reader import MindContext, MindReader, ProjectBrief, get_reader, set_reader
from .writer import MindWriter, WriteRequest, WriteResult, get_writer, set_writer

#: 插件 id。宿主 ``memory.provider`` 认的就是这个名字。
PLUGIN_NAME = "poyi"

__all__ = [
    "AI_WRITE_ROOT",
    "MEMORY_ZONES",
    "MindContext",
    "MindReader",
    "MindUnavailable",
    "MindWriter",
    "PLUGIN_NAME",
    "PoyiMemoryProvider",
    "ProjectBrief",
    "Roots",
    "SAFE_PREFIXES",
    "UnsafeMindPath",
    "WriteRequest",
    "WriteResult",
    "ensure_data_root",
    "get_reader",
    "get_writer",
    "is_memory_zone",
    "is_safe_relative",
    "logical_target",
    "real_target",
    "register",
    "resolve_root",
    "resolve_roots",
    "set_reader",
    "set_writer",
]


def register(ctx) -> None:
    """插件入口：把珀忆交给宿主。

    ``ctx`` 是宿主的插件上下文（内存 provider 那条路上是一个只认
    ``register_memory_provider()`` 的收集器）。**必须留着这个函数**：宿主把「没有
    ``register()``」当加载失败，而只有 enabled 的插件才往外供 slot——少了它，
    开关明明开着，角标与设置段却一格都不出现。
    """
    ctx.register_memory_provider(PoyiMemoryProvider())
