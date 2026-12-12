"""写入器：**抽取钩子 ＋ 候选池** 两段，中间没有第三条路。

旧版 writer 是「一次写一段 markdown ＋ 跑 verifier ＋ 提交开关」。SAG 版把落盘单位换成
事件，形状没变，但落点变了：

1. **抽取段**（不碰盘）：调抽取器（对插件而言是可插拔的），把一段话拆成若干
   ``EventDraft``。抽取器抛错 → 这笔整笔失败，**什么都不进库**（fail-closed，
   不写半条、不写占位）。
2. **入池段**（串行 ＋ 跨进程锁）：结构校验过的草稿以 ``status='candidate'`` 落进
   ``event``，实体与边同样 ``candidate``。**这一层没有"直接写正式库"的入口**——
   想晋升只有 :mod:`plugin.gate` 一条路。

串行与锁照旧保留：抽取是纯 CPU，锁只包住写事务那一下，跨进程用
:func:`plugin.lock.poyi_write_lock`。没有模型参与，所以整条路径可复现、可重放
（同来源 ＋ 同正文 ＋ 同时间 ⇒ 同 event id ⇒ 重放不产生重复）。
"""
from __future__ import annotations

import logging
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Union

from . import db, schema
from .extractors import ExtractionError, Extractor, get_extractor
from .lock import poyi_write_lock

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class WriteRequest:
    """一次写入请求。``kind`` 是**用户声明**的类别（可空，空则由抽取器判）。

    ``speaker`` 是**这份文本是谁说的**：``user`` / ``assistant`` / ``system``。
    写入器原样盖章、不做判断——判断谁说的属于调用方（谁握着对话）的事，
    而检索侧靠这一列把助手回声挡在缺省召回面之外。
    """

    text: str
    source: str = "tool"
    kind: Optional[str] = None
    ts: Optional[float] = None
    session_id: str = ""
    speaker: str = db.SPEAKER_USER
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class WriteOutcome:
    """写入结果。分开记「插了」「跳过」「结构不合格」「抽取失败」，便于如实汇报。"""

    ok: bool = True
    extractor: str = ""
    vocab_source: str = ""
    inserted: List[str] = field(default_factory=list)
    entities: List[str] = field(default_factory=list)
    skipped: List[Dict[str, Any]] = field(default_factory=list)
    dropped: List[Dict[str, Any]] = field(default_factory=list)
    failures: List[Dict[str, Any]] = field(default_factory=list)
    flagged: List[Dict[str, Any]] = field(default_factory=list)

    @property
    def candidate_count(self) -> int:
        return len(self.inserted)

    def as_dict(self) -> Dict[str, Any]:
        return {
            "ok": self.ok,
            "extractor": self.extractor,
            "vocab_source": self.vocab_source,
            "candidate_count": self.candidate_count,
            "inserted": list(self.inserted),
            "entities": list(self.entities),
            "skipped": list(self.skipped),
            "dropped": list(self.dropped),
            "failures": list(self.failures),
            "flagged": list(self.flagged),
        }


class PoyiWriter:
    """候选池的写入口。**故意不提供 `activate()`／`promote()`**——晋升归闸门。"""

    def __init__(
        self,
        store: db.Store,
        *,
        extractor: Union[str, Extractor, None] = None,
        lock_timeout: float = 30.0,
        vocab: Optional[schema.Vocabulary] = None,
    ) -> None:
        self.store = store
        self.extractor: Extractor = (
            get_extractor(extractor) if isinstance(extractor, (str, type(None))) else extractor
        )
        self.lock_timeout = float(lock_timeout)
        self._vocab = vocab
        self.lock_path = Path(store.path).parent / "poyi.write.lock"

    # -- 词表 -------------------------------------------------------------

    def vocabulary(self) -> schema.Vocabulary:
        if self._vocab is None:
            self._vocab = schema.load_vocabulary(Path(self.store.path).parent)
        return self._vocab

    # -- 抽取段 -----------------------------------------------------------

    def _extract(self, request: WriteRequest, now: float) -> List[Dict[str, Any]]:
        ts = float(request.ts if request.ts is not None else now)
        text = str(request.text or "")
        if not text.strip():
            raise ExtractionError("空文本")
        extraction = self.extractor.extract(
            text,
            source=request.source,
            kind=request.kind,
            ts=ts,
            session_id=request.session_id,
        )
        drafts = []
        for draft in extraction.drafts:
            item = draft.as_dict()
            # 抽取器不给自己定时间也照记：时间列缺失，状态机就没法比新旧。
            if not item.get("ts"):
                item["ts"] = ts
            item["meta"] = dict(item.get("meta") or {})
            item["meta"].setdefault("extractor", getattr(self.extractor, "name", "?"))
            item["meta"].setdefault("request", dict(request.metadata or {}))
            drafts.append(item)
        if not drafts:
            raise ExtractionError("抽取器没有产出任何事件")
        return drafts

    # -- 入池段 -----------------------------------------------------------

    def write(
        self,
        requests: Union[WriteRequest, Iterable[WriteRequest]],
        *,
        now: Optional[float] = None,
    ) -> WriteOutcome:
        """把一批请求抽成事件、落进候选池。返回结果里每个失败都有理由。"""
        batch: List[WriteRequest] = (
            [requests] if isinstance(requests, WriteRequest) else list(requests)
        )
        current = float(now if now is not None else time.time())
        vocab = self.vocabulary()
        outcome = WriteOutcome(
            extractor=str(getattr(self.extractor, "name", "?")),
            vocab_source=vocab.source,
        )

        # 1) 抽取 ＋ 结构校验：全程不碰盘，抽歪的主体在这里就被挡掉。
        prepared: List[Dict[str, Any]] = []
        for request in batch:
            try:
                drafts = self._extract(request, current)
            except ExtractionError as exc:
                outcome.failures.append({"source": request.source, "reason": str(exc),
                                         "text": str(request.text or "")[:120]})
                continue
            except Exception as exc:  # noqa: BLE001 - 自定义抽取器可能抛任何东西
                logger.warning("[poyi] 抽取器 %s 抛错：%s", outcome.extractor, exc)
                outcome.failures.append({"source": request.source,
                                         "reason": f"抽取器异常：{exc}",
                                         "text": str(request.text or "")[:120]})
                continue
            # 抽取器只管"抽到什么"，来源/时间/会话这些请求级事实由写入器盖章，
            # 免得每个可插拔抽取器都要重复实现一遍。
            drafted: List[Dict[str, Any]] = []
            for draft in drafts:
                item = dict(draft)
                if not item.get("source"):
                    item["source"] = request.source
                if not item.get("ts"):
                    item["ts"] = request.ts or current
                if not item.get("kind"):
                    item["kind"] = request.kind or "note"
                # 说话人一律由请求盖章：抽取器只看得见文本，没资格猜是谁说的。
                item["speaker"] = str(request.speaker or db.SPEAKER_USER)
                meta = dict(item.get("meta") or {})
                if request.session_id and "session_id" not in meta:
                    meta["session_id"] = request.session_id
                for key, value in (request.metadata or {}).items():
                    meta.setdefault(key, value)
                meta["request"] = {"source": request.source, "session_id": request.session_id,
                                   "speaker": item["speaker"]}
                item["meta"] = meta
                drafted.append(item)
            accepted, rejected = schema.validate(drafted, vocab)
            for bad in rejected:
                outcome.dropped.append({
                    "source": request.source,
                    "reasons": bad["reasons"],
                    "text": str(bad["draft"].get("text") or "")[:120],
                })
            prepared.extend(accepted)

        outcome.ok = not outcome.failures or bool(prepared)

        if not prepared:
            return outcome

        # 2) 串行进池：跨进程锁 ＋ 单笔事务。状态一律 candidate。
        with poyi_write_lock(self.lock_path, timeout=self.lock_timeout):
            with self.store.transaction() as conn:
                for item in prepared:
                    self._insert_candidate(conn, item, request_source=item.get("source") or "",
                                           now=current, outcome=outcome)
        return outcome

    def write_one(self, text: str, **kwargs: Any) -> WriteOutcome:
        """单条便利入口：``kwargs`` 直接喂 :class:`WriteRequest`。"""
        return self.write(WriteRequest(text=text, **kwargs))

    def _insert_candidate(
        self,
        conn,
        item: Dict[str, Any],
        *,
        request_source: str,
        now: float,
        outcome: WriteOutcome,
    ) -> None:
        text = str(item.get("text") or "").strip()
        ts = float(item.get("ts") or now)
        source = str(item.get("meta", {}).get("request", {}).get("source") or request_source or "")
        speaker = str(item.get("speaker") or db.SPEAKER_USER)
        flags = list(item.get("flags") or [])
        event_id = db.event_id_for(source, text, ts, speaker)
        meta = dict(item.get("meta") or {})
        meta["flags"] = flags
        # 抽歪的痕迹留在候选行上：闸门读到它就不许静默晋级。
        if flags:
            meta["needs_review"] = True
        inserted = db.insert_event(
            conn,
            event_id=event_id,
            text=text,
            kind=str(item.get("kind") or "note"),
            source=source,
            speaker=speaker,
            status=db.CANDIDATE,
            ts=ts,
            created_ts=now,
            session_id=str(item.get("meta", {}).get("request", {}).get("session_id") or ""),
            meta=meta,
        )
        if not inserted:
            outcome.skipped.append({"event_id": event_id, "reason": "重复（同来源同正文同时间同说话人）"})
            return
        outcome.inserted.append(event_id)
        if flags:
            outcome.flagged.append({"event_id": event_id, "flags": flags})

        for mention in item.get("entities") or []:
            entity_id, _created = db.upsert_entity(
                conn,
                name=str(mention.get("name") or ""),
                type_=str(mention.get("type") or "thing"),
                source=source,
                ts=ts,
                status=db.CANDIDATE,
            )
            if entity_id not in outcome.entities:
                outcome.entities.append(entity_id)
            db.link_event_entity(
                conn,
                event_id=event_id,
                entity_id=entity_id,
                role=str(mention.get("role") or "about"),
                status=db.CANDIDATE,
                weight=float(mention.get("weight") or 1.0),
                ts=ts,
                source=source,
            )


__all__ = ["PoyiWriter", "WriteOutcome", "WriteRequest"]
