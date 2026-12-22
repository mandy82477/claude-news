---
page: "entities/sonnet-5-6"
kind: "entity"
type: "model"
status: "active（與 [[entities/opus-5-6|Opus 5.6]] 同日發布；是否取代 [[entities/sonnet-5-5|Sonnet 5.5]] 成為 API 預設，官方發布文本站摘要未附，見下方現況段落的查證標記）"
domain: "🤖 模型"
last_updated: "2026-12-22"
last_news_update: "2026-12-22"
status_main: "active"
days_since_news: 0
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 0
inbound_links: 16
attribution_count: 5
attribution_last: "2026-12-22"
top_source: "google-news"
pending_count: 2
pending_overdue: 0
pending_next_review: "2027-01-05"
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Sonnet 5.6

Anthropic 主力模型最新世代，2026-12-21 發布，改進幅度優於 Sonnet 5.5。

**類型：** model
**狀態：** active（與 [[entities/opus-5-6|Opus 5.6]] 同日發布；是否取代 [[entities/sonnet-5-5|Sonnet 5.5]] 成為 API 預設，官方發布文本站摘要未附，見下方現況段落的查證標記）
**領域：** 🤖 模型
**別名：** claude-sonnet-5-6
**首次出現：** 2026-12-22（本站收錄；官方發布日 2026-12-21）
**最後更新：** 2026-12-22
**最後新聞更新：** 2026-12-22

> **發布首日**（2026-12-22）
> Anthropic 發布 Sonnet 5.6，與 Opus 5.6 同日上線、價格與前代相同；能力升級由 Simon Willison 確認。

---

## 現況

Anthropic 於 2026-12-21 發布 Claude Sonnet 5.6，與 [[entities/opus-5-6|Opus 5.6]] 同批上線，官方稱兩者「smarter models for everyday coding and professional work」，改進幅度優於 [[entities/sonnet-5-5|Sonnet 5.5]]（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21 18:27 UTC；本站可讀摘要以 Opus 5.6 為主角，Sonnet 5.6 專屬定位敘述未見完整）。

API 價格與前代相同（Simon Willison 確認，[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）；精確牌價官方模型總覽頁未附，詳見下方查證標記。同批三項 API 行為變更（Structured Outputs v2、thinking 不再串流、時間估算變準）與 Opus 5.6 共用，細節見 [[entities/opus-5-6#你現在拿到的是什麼]]，本頁不重複。

❓ **待查證**（標 2026-12-22｜查 Sonnet 5.6、claude-sonnet-5-6、Legacy）｜**是否取代 Sonnet 5.5 成為 API 預設**：本站取得的官方發布文摘要以 Opus 5.6 為主角，Sonnet 5.6 的預設／Legacy 狀態未見明文，需查官方模型總覽頁確認。

這份工作該用哪個模型見 [[topics/model-comparison]]，定價見 [[entities/pricing]]。

---

## 這些數字是誰量的

> 資料截至 2026-12-22：官方發布文本站摘要以 Opus 5.6 為主角，**未見 Sonnet 5.6 專屬具名基準表**，官方發布文全文待補。

**表下細節**

- **弱訊號、僅標題可用**：OrcaRouter 連續多篇標題稱 Sonnet 5.6 於跨家 Artificial Analysis Intelligence Index 分數較前代提升；原文不可讀、單一來源、0 互動，分數屬跨家數字不進本頁，完整見 [[topics/model-task-leaderboard]]（Google News/OrcaRouter，2026-12-21）。
- **跨家排名不進本頁**：本頁僅收官方自陳基準，官方基準表待補。

**所以呢**：官方發布文本站摘要未含 Sonnet 5.6 專屬基準表，僅標題可讀的第三方數字不採信為定論，待補齊。

---

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | ⏳ 資料不足（日報未見獨立 Sonnet 5.6 互動量，皆附隨 Opus 5.6 報導，2026-12-22 判定）|
| 試用價值 | ⏳ 剛發布、資料不足（2026-12-22 判定）|
| 最適合 | 沿用前代定位：日常規模開發、修 bug、文件／簡報／試算表產出；官方本次專屬敘述未見完整，待補 |
| 不適合 | 待補 |

> 本表跟著 [[feature-radar]] 全覽表走；最新熱度以 [[feature-radar]] 為準。

---

## 跟它怎麼說話

❓ **待查證**（標 2026-12-22｜查 Sonnet 5.6、prompting）｜**官方 prompting 指南**：日報條目未帶官方 prompting／migration 內容，本節待查證官方文件。

## 核心功能

- 與 [[entities/opus-5-6|Opus 5.6]] 同批發布，共用 Structured Outputs v2、thinking 不再串流、時間估算變準三項 API 變更

---

## 相關議題

- [[entities/sonnet-5-5]] — 前代，狀態變更待補
- [[entities/opus-5-6]] — 同日發布的 Opus 新代
- [[entities/fable-5]] — 現行旗艦
- [[topics/model-comparison]] — 這份工作該用哪個模型
- [[topics/model-task-leaderboard]] — 跨家排名
- [[entities/pricing]] — 精確牌價待補
- [[feature-radar]] — 這禮拜官方動了什麼

## 參考來源

- [Claude Changelog：Claude Opus 5.6 and Claude Sonnet 5.6](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)（2026-12-21 18:27 UTC）
- [Simon Willison：Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6/)（2026-12-22 00:09 UTC）
- [Google News/OrcaRouter：Claude Sonnet 5.6 vs 5.5: 7 Points at Max, 21 at Medium](https://news.google.com/rss/articles/CBMieEFVX3lxTE5kczl0QkxZcjFabFlkRkhYVUFSM0NmVV9PZjUxckJsQzRycWV4OFYwMENQRzVqR05UVkJMVE92cU9ldnVzQlV6MnBkVzY2RGQ5X09IcjBjZGJuYV8yYU5rMERzMjhmSk5FSGV0azVfZENPc1F3R3A2LQ?oc=5)（2026-12-21 21:04 UTC）
- [Google News/OrcaRouter：Claude Sonnet 5.6: 59 on AA at Max, 49 at Medium Effort](https://news.google.com/rss/articles/CBMiZ0FVX3lxTE1Ic3kzaUhwYWYtbjNHdEpuVFVhQnpxZEtzN3AybGZ2MjFOdk1jd2RoZnpqVFZ2UlVxeExPWDZHN3ZnLW1Dc0VFVi0xTDlqeVhDM2QyMmR3VmVnZmdjSzVRSU85M0xfYVU?oc=5)（2026-12-21 20:37 UTC）
- [[news/2026-12-22]]

## 歷史記錄

| 日期 | 事件 |
|------|------|
| 2026-12-21 | 正式發布，與 Opus 5.6 同日上線；價格與前代相同（Simon Willison 確認）；OrcaRouter 弱訊號稱 AA 分數較前代提升（僅標題）|

**歷史記錄細節**

- **2026-12-21**：Anthropic 發布 Claude Sonnet 5.6，與 [[entities/opus-5-6|Opus 5.6]] 同批上線；官方發布文摘要以 Opus 5.6 為主角，Sonnet 5.6 專屬定位與基準表未見完整（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。
  - Simon Willison 確認價格與前代相同、能力升級（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。
  - OrcaRouter 連續多篇標題稱 AA Intelligence Index 分數較 Sonnet 5.5 提升，單一來源、0 互動、僅標題可讀，不採信為定論（Google News/OrcaRouter，2026-12-21）。
