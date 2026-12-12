"""宿主契约实现：Poyi 作为 MemoryProvider 挂进 Plobi。

这个插件只声明 ``basic_memory_access = "read"``——所以：

* 对宿主记忆**只读**，不通过 ``on_memory_write`` 往宿主的记忆面写任何东西；
* 声明了的读能力**真的用**：宿主装配时把 ``BasicMemoryContext`` 挂到
  ``provider.basic_memory_context``，:meth:`PoyiMemoryProvider.prefetch` 每轮调
  ``read_basic_memory_snapshot()``，把 GLOBAL / USER / MEMORY 三面快照并进上下文。
  取不到、为空、或读的时候抛错，一律安静降级成空串并留日志——基础记忆是附加信息，
  缺了顶多少点背景，不许让对话失败；
* 宿主没有向我们暴露模型调用通道（``MemoryProvider`` 的 ``initialize(**kwargs)``
  里没有 llm/client 之类的键，插件钩子 ``pre_llm_call`` 也不给模型对象），所以
  抽取器走 :mod:`poyi.extractors` 的抽象接口，缺省实现是**规则式**的
  :class:`~poyi.extractors.RuleExtractor`。真接模型时只要实现同一个协议、用
  ``register_extractor`` 换上即可，本文件一行都不用改。

写路径全部落在我们自己的候选池：``sync_turn`` / 工具调用 → ``PoyiWriter`` →
``candidate`` → 人在闸门上批了才动 ``active``。所以抽取抽歪了，最坏结果是候选池
里多几条待批噪音，不会污染正式记忆。

写入时**如实标说话人**：用户说的记 ``user``，我们自己说的记 ``assistant``。
助手回声在字面上最像问句（它常把用户的话原样复述回来），不标出来的话 BM25 会让
它压过用户事实——真实链路里就是 2.15 压 1.18。所以检索缺省只认 ``user`` /
``system``，回声要显式开口子才回来，且回来也挨压分。
"""
from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional

from . import db, extractors, paths, retrieval
from .consent import ConsentLedger
from .writer import PoyiWriter, WriteRequest

logger = logging.getLogger(__name__)

PLUGIN_NAME = "poyi"

TOOL_SCHEMAS: List[Dict[str, Any]] = [
    {
        "name": "poyi_recall",
        "description": (
            "检索 Poyi 长期记忆。按实体精确定位 + 一跳关联 + BM25 兜底，返回按证据强度排序的"
            "事项。标 [背景] 的是已被取代的历史状态，不可当作现状。"
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "想问的事，自然语言即可"},
                "entities": {
                    "type": "array", "items": {"type": "string"},
                    "description": "已知的实体名（人/项目/工具等），有就填，命中更准",
                },
                "limit": {"type": "integer", "description": "返回条数，默认 6"},
                "include_background": {
                    "type": "boolean", "description": "是否把历史背景一起取回，默认否",
                },
                "include_assistant": {
                    "type": "boolean",
                    "description": "是否把助手自己说过的话（回声）一起取回，默认否；开了也会降权",
                },
            },
            "required": ["query"],
        },
    },
    {
        "name": "poyi_entity",
        "description": "看某个实体（人/项目/工具/偏好）身上挂了哪些事项：当前状态在前，历史背景在后。",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "实体名"},
                "type": {"type": "string", "description": "实体类型，可选"},
                "limit": {"type": "integer", "description": "返回条数，默认 8"},
            },
            "required": ["name"],
        },
    },
    {
        "name": "poyi_pending",
        "description": "看待批的候选记忆（已抽取但尚未经人批准，不在正式检索里）。",
        "parameters": {
            "type": "object",
            "properties": {"limit": {"type": "integer", "description": "批次上限，默认 20"}},
        },
    },
]


class PoyiMemoryProvider:
    """纯记忆 provider。只读宿主的记忆档位，只写自己的候选池。"""

    basic_memory_access = "read"

    #: 宿主在装配期按档位构造 ``BasicMemoryContext`` 后挂到这里（read 档才有
    #: ``read_basic_memory_snapshot``）。没有就是"没挂上"，不是错误。
    basic_memory_context: Any = None

    def __init__(self) -> None:
        self._session_id = ""
        self._root: Optional[Path] = None
        self._store: Optional[db.Store] = None
        self._ledger: Optional[ConsentLedger] = None
        self._writer: Optional[PoyiWriter] = None
        self._capture = True
        self._extractor_name = extractors.DEFAULT_EXTRACTOR

    # ------------------------------------------------------------ 契约

    @property
    def name(self) -> str:
        return PLUGIN_NAME

    def initialize(self, session_id: str, **kwargs: Any) -> None:
        self._session_id = str(session_id or "")
        explicit = kwargs.get("poyi_data_root") or kwargs.get("data_root")
        self._capture = bool(kwargs.get("poyi_capture", True))
        self._extractor_name = str(kwargs.get("poyi_extractor") or extractors.DEFAULT_EXTRACTOR)
        try:
            root = paths.ensure_data_root(explicit)
            if root is None:
                raise paths.PoyiUnavailable("Poyi 数据根未配置")
            self._root = root
            self._store = db.Store(paths.db_path(self._root)).initialize()
            self._ledger = ConsentLedger(paths.consent_db_path(self._root))
            self._writer = PoyiWriter(self._store, extractor=extractors.get_extractor(self._extractor_name))
        except Exception as exc:  # 数据根没配好就退化成"不可用"，不影响宿主启动
            logger.warning("Poyi 初始化失败，暂不可用：%s", exc)
            self._root = self._store = self._ledger = self._writer = None

    def is_available(self) -> bool:
        """宿主在 ``initialize`` **之前**就靠这个判定要不要接纳本 provider。

        所以这里不能只看「store 建好没有」——那样在宿主装配阶段永远是 False，
        插件会被静默跳过、三个工具一个都挂不上。判定改为「数据根解析得到」：
        能解析出数据根就说明可承载记忆，真正的库连接交给随后的 ``initialize``。
        读路径就绪与否由 :meth:`_ready` 单独判定，两者不混。
        """
        if self._ready():
            return True
        try:
            return paths.candidate_data_root(None) is not None
        except Exception:  # 拿不到声明＝没有可用数据根
            return False

    def _ready(self) -> bool:
        """库与同意流水都已建好，读路径才允许动库。"""
        return self._store is not None and self._ledger is not None

    def get_tool_schemas(self) -> List[Dict[str, Any]]:
        return [dict(s) for s in TOOL_SCHEMAS]

    def handle_tool_call(self, tool_name: str, args: Dict[str, Any], **kwargs: Any) -> str:
        args = dict(args or {})
        try:
            if tool_name == "poyi_recall":
                return json.dumps(self._recall(args), ensure_ascii=False)
            if tool_name == "poyi_entity":
                return json.dumps(self._entity(args), ensure_ascii=False)
            if tool_name == "poyi_pending":
                return json.dumps(self._pending(args), ensure_ascii=False)
        except Exception as exc:  # 工具调用不许把宿主带崩
            logger.warning("Poyi 工具 %s 失败：%s", tool_name, exc)
            return json.dumps({"error": f"{type(exc).__name__}: {exc}"}, ensure_ascii=False)
        return json.dumps({"error": f"unknown tool: {tool_name}"}, ensure_ascii=False)

    # ------------------------------------------------------------ 读

    def prefetch(self, query: str, *, session_id: str = "") -> str:
        """每轮上下文注入点：基础记忆快照 ＋ 本轮召回，两段拼起来给模型。"""
        if not self._ready():
            return ""
        parts: List[str] = []
        base = self._basic_memory_block()
        if base:
            parts.append(base)
        if str(query or "").strip():
            try:
                hits = retrieval.search(self._store, query, limit=6)
                block = retrieval.render_block(hits)
            except Exception as exc:
                logger.debug("Poyi prefetch 失败（本轮只丢召回，不影响对话）：%s", exc)
                block = ""
            if block:
                parts.append(block)
        return "\n\n".join(parts)

    # ------------------------------------------------------------ 基础记忆（read 档）

    def _basic_memory_block(self) -> str:
        """把宿主的基础记忆快照并进上下文——``basic_memory_access = "read"`` 的消费点。

        三种"读不到"都走安静降级：宿主没注入上下文（档位不是 read）、上下文不接受
        ``read_basic_memory_snapshot``、快照为空。再加上读的时候抛错被吞掉。
        全部只留一条日志、返回空串：基础记忆是**附加**信息，缺了少点背景而已，
        绝不能因为它让本轮对话失败或阻塞。
        """
        ctx = getattr(self, "basic_memory_context", None)
        if ctx is None:
            logger.debug("Poyi 未拿到宿主基础记忆上下文（档位可能不足 read），本轮跳过")
            return ""
        reader = getattr(ctx, "read_basic_memory_snapshot", None)
        if not callable(reader):
            logger.debug("Poyi 的基础记忆上下文不支持 read_basic_memory_snapshot，本轮跳过")
            return ""
        try:
            snapshot = reader()
        except Exception as exc:  # 读失败不阻塞
            logger.warning("Poyi 读基础记忆快照失败，本轮跳过（不影响对话）：%s", exc)
            return ""
        if snapshot is None:
            logger.debug("Poyi 基础记忆快照为空，本轮跳过")
            return ""
        try:
            by_scope = dict(snapshot.by_scope() or {})
        except Exception as exc:  # 宿主快照形状变了也照样降级
            logger.warning("Poyi 解析基础记忆快照失败，本轮跳过（不影响对话）：%s", exc)
            return ""

        # 已知 scope 按固定顺序排（global → user → memory），其余按名排在后面：
        # 顺序稳定，模型每轮看到的骨架是同一套。
        order = [s for s in ("global", "user", "memory") if s in by_scope]
        order.extend(sorted(s for s in by_scope if s not in order))
        lines: List[str] = []
        for scope in order:
            for text in by_scope.get(scope) or ():
                piece = str(text or "").strip()
                if piece:
                    lines.append(f"[{scope}] {piece}")
        if not lines:
            logger.debug("Poyi 基础记忆快照无有效条目，本轮跳过")
            return ""
        logger.debug("Poyi 并入基础记忆快照：%d 条", len(lines))
        return ("Poyi 基础记忆（宿主记忆面的只读快照，不是本轮检索结果）：\n"
                + "\n".join(lines))

    def system_prompt_block(self) -> str:
        if not self._ready():
            return ""
        return (
            "你有 Poyi 长期记忆可查（工具 poyi_recall / poyi_entity / poyi_pending）。"
            "记忆按「事项」存，每条带状态：[当前] 是可用的现状，[背景] 是已被取代的历史，不得当现状用；"
            "[回声] 是你自己过去说过的话，默认不返回，需要时用 include_assistant 显式取回，且不要当作用户事实。"
            "只读：你无法写入或删除长期记忆。"
        )

    def backup_paths(self) -> List[str]:
        if self._root is None:
            return []
        return [str(paths.db_path(self._root)), str(paths.consent_db_path(self._root))]

    # ------------------------------------------------------------ 写（只进候选池）

    def sync_turn(
        self,
        user_content: str,
        assistant_content: str,
        *,
        session_id: str = "",
        messages: Optional[List[Dict[str, Any]]] = None,
        **kwargs: Any,
    ) -> None:
        """一轮对话结束后抽取。产出只进候选池，等闸门。

        用户和助手**分开写**，各自盖章说话人。合成一条的话，回声和用户事实就成了
        同源同权重的两条记录，检索时只能靠字面分高下——正是缺陷一的成因。
        先写用户再写助手，顺序只影响时间戳，不影响判定。
        """
        if not self._capture or self._writer is None:
            return
        requests: List[WriteRequest] = []
        for content, speaker, label in (
            (user_content, db.SPEAKER_USER, "用户"),
            (assistant_content, db.SPEAKER_ASSISTANT, "助手"),
        ):
            body = str(content or "").strip()
            if not body:
                continue
            text = f"{label}：{body}"
            if len(text) < 8:
                continue
            requests.append(WriteRequest(text=text, source="turn", speaker=speaker,
                                         session_id=session_id or self._session_id))
        if not requests:
            return
        try:
            self._writer.write(requests)
        except Exception as exc:  # 抽取失败不能影响对话
            logger.warning("Poyi 抽取写入失败（本轮丢弃，不影响对话）：%s", exc)

    def on_memory_write(self, action: str, target: str, content: str,
                        metadata: Optional[Dict[str, Any]] = None) -> None:
        """宿主写到它自己的记忆面时通知我们一声——我们只读，故只记日志，不回写。"""
        logger.debug("Poyi 收到宿主写入通知（只读档，忽略）：%s %s", action, target)

    def shutdown(self) -> None:
        return None

    # ------------------------------------------------------------ 工具实现

    def _recall(self, args: Dict[str, Any]) -> Dict[str, Any]:
        if not self._ready():
            return {"error": "Poyi 不可用：数据根未就绪"}
        hits = retrieval.search(
            self._store,
            str(args.get("query") or ""),
            entities=args.get("entities") or (),
            limit=int(args.get("limit") or 6),
            include_background=bool(args.get("include_background")),
            include_assistant=bool(args.get("include_assistant")),
        )
        return {"count": len(hits), "hits": hits}

    def _entity(self, args: Dict[str, Any]) -> Dict[str, Any]:
        if not self._ready():
            return {"error": "Poyi 不可用：数据根未就绪"}
        return retrieval.about_entity(
            self._store, str(args.get("name") or ""),
            type_=args.get("type") or None, limit=int(args.get("limit") or 8))

    def _pending(self, args: Dict[str, Any]) -> Dict[str, Any]:
        if not self._ready():
            return {"error": "Poyi 不可用：数据根未就绪"}
        from . import gate

        batches = gate.pending_batches(self._store, self._ledger, limit=int(args.get("limit") or 200))
        return {"count": len(batches), "batches": [b.as_dict() for b in batches[:int(args.get("limit") or 20)]]}


__all__ = ["PLUGIN_NAME", "PoyiMemoryProvider", "TOOL_SCHEMAS"]
