---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 67e28a0cadea4c0368daeffdef023791_b3cd2e90747411f1897e5254002afed2
    ReservedCode1: xB0GQapEoNZdlovHHJdwsSSwMhZJLcOoDozBDq3jRfC5QrCm/x8SgLjZZiSx/zXHaAHIONrqmpX5KAz6/LaZgulxuf/IS0CrZqMQCuK6lu/OZZlXaneFBNjG6LtPPPM2gZyt8LhdBhlI6GtveAA1fZYNyJfrzj9zdOmWiDIDEChLBVCbTDznc8FJ9dQ=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 67e28a0cadea4c0368daeffdef023791_b3cd2e90747411f1897e5254002afed2
    ReservedCode2: xB0GQapEoNZdlovHHJdwsSSwMhZJLcOoDozBDq3jRfC5QrCm/x8SgLjZZiSx/zXHaAHIONrqmpX5KAz6/LaZgulxuf/IS0CrZqMQCuK6lu/OZZlXaneFBNjG6LtPPPM2gZyt8LhdBhlI6GtveAA1fZYNyJfrzj9zdOmWiDIDEChLBVCbTDznc8FJ9dQ=
---

# Doubao Win Chat Dump

**Source**: Doubao (豆包) desktop app
**Export Method**: CDP (Chrome DevTools Protocol) network capture
**Export Date**: 2026-06-30

## Statistics

| Metric | Value |
|--------|-------|
| Conversations | 20 |
| Total Messages | 158 |
| Time Range | 2026-06-22 21:33:09 ~ 2026-06-30 15:25:44 |
| File | `doubao_chats.json` |

## Structure

Each conversation contains:
- `id`: Doubao conversation ID
- `title`: Conversation title
- `messages`: Array of messages with `role`, `content`, `tts`, `time`, `index`

## Notes

- Messages were captured from Doubao's internal API responses via CDP network interception.
- The `tts` field contains the text-to-speech version of the message, which is often more complete than `content`.
- Timestamps are Unix seconds.
*（内容由AI生成，仅供参考）*
