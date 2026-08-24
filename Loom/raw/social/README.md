# social/ — IM 原始数据采集（private，不进 git）

父类目录 `social` 收纳 IM 类源（微信 wechat、钉钉 dingtalk 待接入），按 `data-sources.json` 隐私分级为 private。

- `wechat/exports/<YYYY-MM-DD>/`：`digest_scan.py` 产物（`digest_raw.json` 全量 + `digest_conversations.json` 桥接）。
- `wechat/exports/media/`：chatlog 运行时媒体缓存，**非管线产物，建议不进 git**。
- `wechat/digested/<date>/_insights.json`：`extract_insights --source social` 产出。

**工具来源与本地存档、接入管线、本人角色判定**：见权威文档
`Loom/skills/daily/references/social-wechat-sourcing.md`（进 git，请勿在此重复维护）。
