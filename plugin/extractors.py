"""抽取器：把一段话拆成「事件 ＋ 实体 ＋ 属性维度」。

**抽取器的产出永远只是候选**——它拿不到正式库的写权限，这是设计前提，不是约定。
所以抽取器可以很激进（多抽、错抽），闸门在那儿兜着：一次驳回就归零。

## 模型通道：宿主没给（已核实，不是没找）

动手前核过宿主 ``agent/memory_provider.py`` 的 ``MemoryProvider`` 契约：
``initialize()`` 传进来的是 ``plobi_home`` / ``platform`` / ``agent_context`` /
``agent_identity`` / ``agent_workspace`` / ``parent_session_id`` / ``user_id`` /
``user_id_alt``；``prefetch`` / ``sync_turn`` / ``on_memory_write`` / ``get_tool_schemas``
/ ``handle_tool_call`` 都不带模型客户端，插件侧拿不到 ``llm_client``／``call_model``
之类的通道（``plobi_cli/plugins.py`` 的 ``pre_llm_call`` / ``post_llm_call`` 是**历史
钩子事件**，不是调用能力）。

因此本轮只落**抽象接口 ＋ 规则式缺省实现**，不臆造宿主不存在的接口：

* :class:`Extractor` —— 可插拔协议。将来宿主真开了通道，实现一个 ``ModelExtractor``
  用 :func:`register_extractor` 注册即可，``writer`` / ``gate`` / ``retrieval`` 一行不用改。
* :class:`RuleExtractor` —— 缺省实现，纯规则、无模型、可复现。宁可抽得粗，也不编。
* :class:`ModelExtractor` —— 占位实现，**调用即失败**（fail-closed）。它的存在是为了
  让「模型通道缺席」变成一条可测的事实，而不是一句注释。
"""
from __future__ import annotations

import logging
import re
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Protocol, Tuple, runtime_checkable

logger = logging.getLogger(__name__)

#: 宿主是否向插件暴露模型调用通道。**已核实的结论：没有**。改成 ``True`` 之前请
#: 先拿出宿主侧的实证（哪个方法、什么签名），别照着想象接。
MODEL_CHANNEL_AVAILABLE = False

DEFAULT_EXTRACTOR = "rule"


class ExtractionError(RuntimeError):
    """抽取失败。写入侧据此 fail-closed：这笔什么都不进候选池。"""


@dataclass(frozen=True)
class EntityMention:
    """一条属性：实体名 ＋ 类型 ＋ 维度（role）。"""

    name: str
    type: str = "thing"
    role: str = "about"
    weight: float = 1.0

    def as_dict(self) -> Dict[str, Any]:
        return {"name": self.name, "type": self.type, "role": self.role,
                "weight": float(self.weight)}


@dataclass(frozen=True)
class EventDraft:
    """一条待入池的事件。``entities`` 是它的索引层，没有也能存，但会被打 ``no-entities``。"""

    text: str
    kind: str = "note"
    ts: float = 0.0
    entities: Tuple[EntityMention, ...] = ()
    meta: Dict[str, Any] = field(default_factory=dict)

    def as_dict(self) -> Dict[str, Any]:
        return {
            "text": self.text,
            "kind": self.kind,
            "ts": float(self.ts),
            "entities": [e.as_dict() for e in self.entities],
            "meta": dict(self.meta),
        }


@dataclass(frozen=True)
class Extraction:
    """一次抽取的完整产出。多个事件共享同一批实体是很正常的。"""

    drafts: Tuple[EventDraft, ...] = ()
    notes: Tuple[str, ...] = ()

    def as_dicts(self) -> List[Dict[str, Any]]:
        return [d.as_dict() for d in self.drafts]


@runtime_checkable
class Extractor(Protocol):
    """抽取器协议。实现它就能被 :func:`register_extractor` 收下。"""

    name: str

    def extract(
        self,
        text: str,
        *,
        source: str = "",
        kind: Optional[str] = None,
        ts: float = 0.0,
        session_id: str = "",
    ) -> Extraction:
        ...


# ---------------------------------------------------------------- 规则式实现

_SENTENCE_SPLIT = re.compile(r"(?<=[。！？；!?;\n])")
_AT_MENTION = re.compile(r"[@#]([A-Za-z0-9\u4e00-\u9fff_.\-]{1,32})")
_QUOTED = re.compile(r"[「『《\"']([^」』》\"']{1,32})[」』》\"']")
_PROJECT = re.compile(
    r"(?:项目|仓库|repo(?:sitory)?|工程)\s*[:：]?\s*([A-Za-z0-9\u4e00-\u9fff_.\-]{2,32})",
    re.IGNORECASE,
)
_PREFERENCE = re.compile(
    r"(?:喜欢|偏好|习惯|更愿意|prefer[s]?)\s*(?:用|看|吃|喝|读)?\s*([^，。；、\s]{2,24})",
    re.IGNORECASE,
)
_PERSON = re.compile(r"([\u4e00-\u9fff]{2,3})(?:说|认为|负责|决定|同意|要求|喜欢)")
_PATH = re.compile(r"([A-Za-z0-9_./\-]+\.(?:py|md|json|ya?ml|toml|ts|tsx|js|txt|csv))")
_DATE = re.compile(r"(\d{4}-\d{1,2}-\d{1,2}|\d{1,2}月\d{1,2}日)")
# 拉丁专名：Plobi / SQLite / Postgres 这类词在中文句子里没有语法标记，只能靠
# 大小写和长度认。这只是"可能是个东西"，闸门才是最终裁判，所以认宽一点没关系。
_LATIN = re.compile(r"(?<![A-Za-z0-9_])([A-Z][A-Za-z0-9]{2,31})(?![A-Za-z0-9_])")
_LATIN_STOPWORDS = frozenset({
    "the", "this", "that", "and", "but", "for", "with", "from", "you", "your",
    "ok", "todo", "fixme", "readme", "http", "https", "www",
})

_KIND_RULES: Tuple[Tuple[str, Tuple[str, ...]], ...] = (
    ("removal", ("删除", "删掉", "撤销", "不要了", "忘记", "forget", "delete")),
    ("preference", ("喜欢", "偏好", "习惯", "更愿意", "prefer")),
    ("decision", ("决定", "定了", "拍板", "改成", "decided", "决定用")),
    ("task", ("待办", "TODO", "todo", "要做", "记得", "需要", "还没做")),
    ("plan", ("计划", "打算", "准备", "下周", "明天")),
    ("fact", ("是", "等于", "位于", "成立于")),
)


def _split_sentences(text: str) -> List[str]:
    parts = [p.strip() for p in _SENTENCE_SPLIT.split(str(text or "")) if p and p.strip()]
    if not parts:
        return []
    merged: List[str] = []
    for part in parts:
        if merged and len(part) <= 3:
            merged[-1] = merged[-1] + part
        else:
            merged.append(part)
    return merged


def _guess_kind(sentence: str, fallback: str) -> str:
    lowered = sentence.casefold()
    for kind, needles in _KIND_RULES:
        for needle in needles:
            if needle.casefold() in lowered:
                return kind
    return fallback


def _mentions(sentence: str) -> List[EntityMention]:
    found: List[EntityMention] = []
    seen: set = set()

    def add(name: str, type_: str, role: str, weight: float = 1.0) -> None:
        clean = name.strip().strip("的")
        if not clean or len(clean) < 2:
            return
        key = (clean.casefold(), type_, role)
        if key in seen:
            return
        seen.add(key)
        found.append(EntityMention(name=clean, type=type_, role=role, weight=weight))

    for match in _AT_MENTION.finditer(sentence):
        add(match.group(1), "topic", "about", 1.2)
    for match in _QUOTED.finditer(sentence):
        add(match.group(1), "topic", "about", 1.2)
    for match in _PROJECT.finditer(sentence):
        add(match.group(1), "project", "subject", 1.4)
    for match in _PREFERENCE.finditer(sentence):
        add(match.group(1), "preference", "object", 1.3)
    for match in _PERSON.finditer(sentence):
        add(match.group(1), "person", "subject", 1.4)
    for match in _PATH.finditer(sentence):
        add(match.group(1), "tool", "object", 1.1)
    for match in _DATE.finditer(sentence):
        add(match.group(1), "date", "when", 1.2)
    for match in _LATIN.finditer(sentence):
        if match.group(1).casefold() not in _LATIN_STOPWORDS:
            add(match.group(1), "thing", "object", 0.9)
    return found


class RuleExtractor:
    """纯规则抽取器：切句 → 判类 → 抓实体。确定性、可复现、无外部依赖。"""

    name = "rule"
    version = 1

    def __init__(self, *, max_events: int = 8, max_sentences: int = 8) -> None:
        self.max_events = max_events
        self.max_sentences = max_sentences

    def extract(
        self,
        text: str,
        *,
        source: str = "",
        kind: Optional[str] = None,
        ts: float = 0.0,
        session_id: str = "",
    ) -> Extraction:
        raw = str(text or "")
        if not raw.strip():
            raise ExtractionError("空文本，没有可抽取的内容")
        sentences = _split_sentences(raw)[: self.max_sentences]
        if not sentences:
            raise ExtractionError("切不出任何句子")
        fallback_kind = str(kind or "note")
        drafts: List[EventDraft] = []
        for sentence in sentences:
            drafts.append(EventDraft(
                text=sentence,
                kind=_guess_kind(sentence, fallback_kind),
                ts=float(ts or 0.0),
                entities=tuple(_mentions(sentence)),
                meta={"extractor": self.name, "extractor_version": self.version,
                      "sentence_index": len(drafts)},
            ))
        drafts = drafts[: self.max_events]
        return Extraction(drafts=tuple(drafts),
                          notes=(f"rule 抽取：{len(sentences)} 句 → {len(drafts)} 事件",))


class ModelExtractor:
    """占位：宿主没有模型通道，所以它**只会失败**。

    留着它的意义是把缺口做成可执行的断言——谁想「顺手调个模型」，会立刻撞上
    :class:`ExtractionError`，而不是悄悄降级成别的东西。
    """

    name = "model"
    version = 0

    def extract(self, text: str, *, source: str = "", kind: Optional[str] = None,
                ts: float = 0.0, session_id: str = "") -> Extraction:
        raise ExtractionError(
            "宿主 MemoryProvider 未向插件暴露模型调用通道（已核实），"
            "model 抽取器不可用；请改用 rule 或注册自定义抽取器"
        )


# ---------------------------------------------------------------- 注册表

_REGISTRY: Dict[str, Extractor] = {}


def register_extractor(extractor: Extractor, *, overwrite: bool = True) -> str:
    """注册／替换一个抽取器。返回它的名字。"""
    name = str(getattr(extractor, "name", "") or "").strip()
    if not name:
        raise ValueError("抽取器必须有 name")
    if not hasattr(extractor, "extract"):
        raise TypeError(f"抽取器 {name!r} 缺 extract()")
    if name in _REGISTRY and not overwrite:
        raise ValueError(f"抽取器 {name!r} 已注册")
    _REGISTRY[name] = extractor
    return name


def available_extractors() -> List[str]:
    return sorted(_REGISTRY)


def get_extractor(name: Optional[str] = None) -> Extractor:
    """按名字取；``None`` 取缺省规则抽取器。名字不认识就报错，不静默换人。"""
    key = str(name or DEFAULT_EXTRACTOR).strip() or DEFAULT_EXTRACTOR
    if key not in _REGISTRY:
        if key == DEFAULT_EXTRACTOR:
            _REGISTRY[DEFAULT_EXTRACTOR] = RuleExtractor()
        else:
            raise KeyError(f"未注册的抽取器 {key!r}（可用：{available_extractors()}）")
    return _REGISTRY[key]


register_extractor(RuleExtractor())
register_extractor(ModelExtractor())


__all__ = [
    "DEFAULT_EXTRACTOR", "EntityMention", "EventDraft", "Extraction", "ExtractionError",
    "Extractor", "MODEL_CHANNEL_AVAILABLE", "ModelExtractor", "RuleExtractor",
    "available_extractors", "get_extractor", "register_extractor",
]
