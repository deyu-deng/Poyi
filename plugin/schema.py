"""写入前校验：抽取器吐出来的东西先在门口过一遍。

保留旧契约里唯一真正有价值的那条：**词表读不到就用 FALLBACK，绝不放行无人把关的写入**。
区别是词表的形状换了——旧版读 ``Mind/wiki/meta/schema.json``（人读面的分区／页型／
状态词表），这里读数据根下的 ``poyi.schema.json``，管的是 SAG 三表用得上的那几个维度：
事件类别、实体类型、属性维度（role）、长度区间。

三条判定：

* ``violations()`` —— 值不在词表里／缺必填键／超长：**结构不合格**。这类产出直接丢，
  不写进候选池（写进去只会污染候选池，还得靠人去清）。
* ``quality_flags()`` —— 结构合格但有毛病（抽不出实体、短得像噪声、类目是兜底的
  ``note``）：**不丢**，打上 ``needs_review`` 进候选池，闸门永远不许它自动晋升。
* 读不到词表 ⇒ FALLBACK ＋ ``vocab_source="fallback"``，让上层能如实说明。

校验只认词表，不猜语义：它不管这句话「有没有意义」，那是闸门和人的事。
"""
from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

logger = logging.getLogger(__name__)

VOCAB_FILENAME = "poyi.schema.json"

#: 读不到 ``poyi.schema.json`` 时的兜底词表。**故意保守**：宁可多记 ``note``／
#: ``about``，也不许因为词表缺席就把写入拒光（旧契约的老规矩：读不到就 FALLBACK）。
FALLBACK: Dict[str, Any] = {
    "version": 1,
    "event_kinds": [
        "note", "fact", "event", "task", "decision", "preference",
        "plan", "observation", "removal", "other",
    ],
    "entity_types": [
        "person", "project", "task", "preference", "place", "tool", "topic", "date",
        "thing",
    ],
    "roles": ["subject", "object", "about", "where", "when", "with"],
    "min_text_chars": 4,
    "max_text_chars": 4000,
    "max_entities_per_event": 32,
    "max_entity_name_chars": 64,
    "required_event_keys": ["text", "kind", "source", "ts"],
    "required_entity_keys": ["name", "type"],
}

_LIST_KEYS = ("event_kinds", "entity_types", "roles", "required_event_keys",
              "required_entity_keys")
_INT_KEYS = ("min_text_chars", "max_text_chars", "max_entities_per_event",
             "max_entity_name_chars")


class Vocabulary:
    """词表快照。``source`` 记它从哪来（``file`` / ``fallback``），好如实交代。"""

    def __init__(self, data: Optional[Dict[str, Any]] = None, *, source: str = "fallback") -> None:
        merged = dict(FALLBACK)
        for key, value in (data or {}).items():
            if key in _LIST_KEYS and isinstance(value, (list, tuple)) and value:
                merged[key] = [str(v) for v in value]
            elif key in _INT_KEYS and isinstance(value, int) and value > 0:
                merged[key] = int(value)
            elif key == "version":
                merged[key] = value
        self._data = merged
        self.source = source

    # -- 取值 -------------------------------------------------------------

    @property
    def event_kinds(self) -> Tuple[str, ...]:
        return tuple(self._data["event_kinds"])

    @property
    def entity_types(self) -> Tuple[str, ...]:
        return tuple(self._data["entity_types"])

    @property
    def roles(self) -> Tuple[str, ...]:
        return tuple(self._data["roles"])

    @property
    def min_text_chars(self) -> int:
        return int(self._data["min_text_chars"])

    @property
    def max_text_chars(self) -> int:
        return int(self._data["max_text_chars"])

    @property
    def max_entities_per_event(self) -> int:
        return int(self._data["max_entities_per_event"])

    @property
    def max_entity_name_chars(self) -> int:
        return int(self._data["max_entity_name_chars"])

    @property
    def required_event_keys(self) -> Tuple[str, ...]:
        return tuple(self._data["required_event_keys"])

    @property
    def required_entity_keys(self) -> Tuple[str, ...]:
        return tuple(self._data["required_entity_keys"])

    def as_dict(self) -> Dict[str, Any]:
        out = dict(self._data)
        out["source"] = self.source
        return out


def load_vocabulary(root: Optional[Path] = None) -> Vocabulary:
    """读数据根下的 ``poyi.schema.json``；读不到／解析失败一律 FALLBACK。"""
    if root is None:
        return Vocabulary()
    path = Path(root) / VOCAB_FILENAME
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError:
        return Vocabulary()
    try:
        data = json.loads(raw)
    except ValueError as exc:
        logger.warning("[poyi] %s 不是合法 JSON（%s），改用 FALLBACK 词表", path, exc)
        return Vocabulary()
    if not isinstance(data, dict):
        return Vocabulary()
    return Vocabulary(data, source="file")


# ---------------------------------------------------------------- 判定


def violations_event(draft: Dict[str, Any], vocab: Vocabulary) -> List[str]:
    """事件草稿的结构性不合格项（非空 ⇒ 不许进候选池）。"""
    out: List[str] = []
    for key in vocab.required_event_keys:
        if key not in draft or draft.get(key) in (None, ""):
            out.append(f"缺必填键 {key}")
    text = str(draft.get("text") or "")
    stripped = text.strip()
    if not stripped:
        out.append("正文为空")
    elif len(stripped) < vocab.min_text_chars:
        out.append(f"正文太短（{len(stripped)} < {vocab.min_text_chars}）")
    elif len(stripped) > vocab.max_text_chars:
        out.append(f"正文太长（{len(stripped)} > {vocab.max_text_chars}）")
    kind = str(draft.get("kind") or "")
    if kind and kind not in vocab.event_kinds:
        out.append(f"未知事件类别 {kind!r}")
    try:
        float(draft.get("ts"))
    except (TypeError, ValueError):
        out.append("ts 不是数值")
    entities = draft.get("entities") or []
    if len(entities) > vocab.max_entities_per_event:
        out.append(f"实体过多（{len(entities)} > {vocab.max_entities_per_event}）")
    return out


def violations_entity(mention: Dict[str, Any], vocab: Vocabulary) -> List[str]:
    out: List[str] = []
    for key in vocab.required_entity_keys:
        if not str(mention.get(key) or "").strip():
            out.append(f"实体缺必填键 {key}")
    name = str(mention.get("name") or "").strip()
    if name and len(name) > vocab.max_entity_name_chars:
        out.append(f"实体名太长（{len(name)} > {vocab.max_entity_name_chars}）")
    type_ = str(mention.get("type") or "").strip()
    if type_ and type_ not in vocab.entity_types:
        out.append(f"未知实体类型 {type_!r}")
    role = str(mention.get("role") or "").strip()
    if role and role not in vocab.roles:
        out.append(f"未知属性维度 {role!r}")
    return out


def quality_flags_event(draft: Dict[str, Any], vocab: Vocabulary) -> List[str]:
    """结构过得了、但**不该被静默接纳**的毛病。命中即打 ``needs_review``。"""
    flags: List[str] = []
    entities = draft.get("entities") or []
    if not entities:
        # 抽不出实体 = 这条记忆进了库也连不起来（SAG 的索引层是空的）。
        flags.append("no-entities")
    kind = str(draft.get("kind") or "")
    if kind in ("other", "note") and not entities:
        flags.append("kind-fallback")
    if "\ufffd" in str(draft.get("text") or ""):
        flags.append("mojibake")
    if len(str(draft.get("text") or "").strip()) >= vocab.max_text_chars // 2:
        flags.append("too-long")
    for mention in entities:
        if str(mention.get("type") or "") == "thing":
            # 「thing」是抽取器的兜底类型：不是错，但等于没分类。
            flags.append("entity-type-fallback")
            break
    return flags


def validate(drafts: Iterable[Dict[str, Any]], vocab: Vocabulary) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """把草稿分成 ``(可入池, 被拒)`` 两堆；被拒的带理由，好如实汇报。"""
    accepted: List[Dict[str, Any]] = []
    rejected: List[Dict[str, Any]] = []
    for draft in drafts:
        reasons = violations_event(draft, vocab)
        clean_entities: List[Dict[str, Any]] = []
        for mention in draft.get("entities") or []:
            bad = violations_entity(mention, vocab)
            if bad:
                # 单个实体不合格只丢这个实体，不连坐整条事件（正文才是记忆本身）。
                reasons_entity = bad
                logger.debug("[poyi] 丢弃实体 %r：%s", mention.get("name"), reasons_entity)
                continue
            clean_entities.append(dict(mention))
        if reasons:
            rejected.append({"draft": dict(draft), "reasons": reasons})
            continue
        item = dict(draft)
        item["entities"] = clean_entities
        item["flags"] = quality_flags_event(item, vocab)
        accepted.append(item)
    return accepted, rejected


__all__ = [
    "FALLBACK", "VOCAB_FILENAME", "Vocabulary", "load_vocabulary",
    "quality_flags_event", "validate", "violations_entity", "violations_event",
]
