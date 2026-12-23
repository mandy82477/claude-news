---
page: "entities/sonnet-5-6"
kind: "entity"
type: "model"
status: "active"
domain: "🤖 模型"
last_updated: "2026-12-22"
last_news_update: "2026-12-22"
status_main: "active"
days_since_news: 1
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 1
inbound_links: 11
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
**狀態：** active
**領域：** 🤖 模型
**別名：** claude-sonnet-5-6
**首次出現：** 2026-12-22（本站收錄；官方發布日 2026-12-21）
**最後更新：** 2026-12-22
**最後新聞更新：** 2026-12-22

> **發布首日**（2026-12-22）
> Anthropic 發布 Sonnet 5.6，牌價 $2/$10 沿用 5.5。thinking 關不掉，`between_tools` 會回 400，升級前先看「你現在拿到的是什麼」。

---

## 現況

Anthropic 於 2026-12-21 發布 Claude Sonnet 5.6，與 [[entities/opus-5-6|Opus 5.6]] 同批上線，官方稱兩者「smarter models for everyday coding and professional work」，改進幅度優於 [[entities/sonnet-5-5|Sonnet 5.5]]（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21 18:27 UTC）。官方發布文以 Opus 5.6 為主，Sonnet 5.6 的專屬定位未載。

API 價格與前代相同，即 $2／$10 每百萬 token（官方稱同價，Simon Willison 確認，[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。Sonnet 5.6 專屬的破壞性變更是 thinking 關不掉；與 Opus 5.6 共用的三項（結構化輸出、thinking 摘要不再串流、時間估算變準）細節見 [[entities/opus-5-6#你現在拿到的是什麼]]。

❓ **待查證**（標 2026-12-22｜查 Sonnet 5.6、claude-sonnet-5-6、Legacy）｜**是否取代 Sonnet 5.5 成為 API 預設**：官方發布文未載 Sonnet 5.6 的預設／Legacy 狀態（2026-12-22 查證），以官方模型總覽頁為準。

這份工作該用哪個模型見 [[topics/model-comparison]]，定價見 [[entities/pricing]]。

---

## 你現在拿到的是什麼

> 本表比的是 Sonnet 這一代（5.5 vs 5.6）；資料截至 2026-12-22。官方發布公告沒寫到的格子標「官方未載」。

| 這一格 | Sonnet 5.5（前代） | Sonnet 5.6（現行） | 官方出處（查證日）|
|---|---|---|---|
| 現在誰是預設 | `sonnet` 別名的目標（Claude Code v2.1.284 起）| 官方未載（2026-12-22 查證）| — |
| 牌價（輸入／輸出，每百萬 token）| $2 ／ $10 | $2 ／ $10（沿用前代；官方稱價格與前代相同）| [Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)（2026-12-21）|
| 知識截止 | Jun 2026 | 官方未載（2026-12-22 查證）| — |
| 會不會停掉 | 退役不早於 2027-09-28 | 官方未載（2026-12-22 查證；剛發布）| — |
| 從舊代升上去會壞什麼 | —（基準世代）| **thinking 關不掉**，`between_tools` 回 400；結構化輸出不保證符合 schema；thinking 摘要不再串流 | [thinking](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)、[結構化輸出](https://claude.com/changelog/structured-outputs-v2)、[摘要](https://claude.com/changelog/thinking-summaries-no-longer-stream)（2026-12-21）|
| 官方推薦拿它做什麼 | 界定清楚的日常任務：修 bug、產出文件／簡報／試算表 | 官方未載 Sonnet 5.6 專屬定位（2026-12-22 查證）| — |
| 我的方案能不能用 | 官方原文僅提及 Anthropic API | 官方未載（2026-12-22 查證）| — |

**表下細節**

- **thinking 無法關閉**：這是相對 Sonnet 5.5 的重大變更；把 `thinking.type` 設為 `between_tools` 的請求在 5.6 上會收到 400 錯誤，須改設為 `adaptive`，由 Claude 自行決定推理量。
  - thinking 以輸出 token 計費，想省費用可改用較低 effort 等級（[Claude Changelog](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)，2026-12-21）。
- **結構化輸出與 thinking 摘要**：兩項與 Opus 5.6 共用，配不上 schema 時以 `schema_enforcement_failed` 結束、摘要改為整段一次送達，細節見 [[entities/opus-5-6#你現在拿到的是什麼]]。
- **前代欄的出處**：Sonnet 5.5 各格的官方出處與查證日見 [[entities/sonnet-5-5#你現在拿到的是什麼]]。

---

## 跟它怎麼說話

❓ **待查證**（標 2026-12-22｜查 Sonnet 5.6、prompting）｜**官方 prompting 指南**：官方 prompting／migration 指南對本模型的說法官方未載（2026-12-22 查證）；在那之前，前代的寫法見 [[entities/sonnet-5-5#跟它怎麼說話]]。

---

## 這些數字是誰量的

> 資料截至 2026-12-22：Sonnet 5.6 專屬的官方具名基準表未載（2026-12-22 查證）。

**表下細節**

- **弱訊號**：OrcaRouter 連續多篇標題稱 Sonnet 5.6 在 Artificial Analysis Intelligence Index 的分數較前代提升；單一來源、0 互動、內文細節未載，不當定論（Google News/OrcaRouter，2026-12-21）。

**所以呢**：官方沒有給 Sonnet 5.6 專屬的基準表，第三方數字只有單一來源的標題，目前沒有可據以判斷的量測。

---

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | ⏳ 資料不足（日報未見獨立 Sonnet 5.6 互動量，皆附隨 Opus 5.6 報導，2026-12-22 判定）|
| 試用價值 | ⏳ 剛發布、資料不足（2026-12-22 判定）|
| 最適合 | 沿用前代定位：日常規模開發、修 bug、文件／簡報／試算表產出；官方未載 5.6 專屬定位 |
| 不適合 | 必須關閉 thinking 的流程（5.6 關不掉）；其餘尚無實測回報（2026-12-22 判定）|

> 本表跟著 [[feature-radar]] 全覽表走；最新熱度以 [[feature-radar]] 為準。

---

## 核心功能

- thinking 永遠開啟，推理量由 `adaptive` 決定（[Claude Changelog](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)，2026-12-21）
- 與 [[entities/opus-5-6|Opus 5.6]] 同批發布，共用 Structured Outputs v2、thinking 摘要不再串流、時間估算變準三項 API 變更

---

## 相關議題

- [[entities/sonnet-5-5]] — 前代
- [[entities/opus-5-6]] — 同日發布的 Opus 新代
- [[entities/fable-5]] — 現行旗艦
- [[topics/model-comparison]] — 這份工作該用哪個模型
- [[topics/model-task-leaderboard]] — 跨家排名
- [[entities/pricing]] — 定價與乘數
- [[feature-radar]] — 這禮拜官方動了什麼

## 參考來源

- [Claude Changelog：Claude Opus 5.6 and Claude Sonnet 5.6](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)（2026-12-21 18:27 UTC）
- [Claude Changelog：Thinking is always on in Claude Sonnet 5.6](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)（2026-12-21 20:20 UTC）
- [Simon Willison：Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6/)（2026-12-22 00:09 UTC）
- [Google News/OrcaRouter：Claude Sonnet 5.6 vs 5.5: 7 Points at Max, 21 at Medium](https://news.google.com/rss/articles/CBMieEFVX3lxTE5kczl0QkxZcjFabFlkRkhYVUFSM0NmVV9PZjUxckJsQzRycWV4OFYwMENQRzVqR05UVkJMVE92cU9ldnVzQlV6MnBkVzY2RGQ5X09IcjBjZGJuYV8yYU5rMERzMjhmSk5FSGV0azVfZENPc1F3R3A2LQ?oc=5)（2026-12-21 21:04 UTC）
- [Google News/OrcaRouter：Claude Sonnet 5.6: 59 on AA at Max, 49 at Medium Effort](https://news.google.com/rss/articles/CBMiZ0FVX3lxTE1Ic3kzaUhwYWYtbjNHdEpuVFVhQnpxZEtzN3AybGZ2MjFOdk1jd2RoZnpqVFZ2UlVxeExPWDZHN3ZnLW1Dc0VFVi0xTDlqeVhDM2QyMmR3VmVnZmdjSzVRSU85M0xfYVU?oc=5)（2026-12-21 20:37 UTC）
- [[news/2026-12-22]]

## 歷史記錄

| 日期 | 事件 |
|------|------|
| 2026-12-21 | 正式發布，與 Opus 5.6 同日上線；價格與前代相同（Simon Willison 確認）；thinking 改為永遠開啟；OrcaRouter 弱訊號稱 AA 分數較前代提升 |

**歷史記錄細節**

- **2026-12-21**：Anthropic 發布 Claude Sonnet 5.6，與 [[entities/opus-5-6|Opus 5.6]] 同批上線；官方發布文以 Opus 5.6 為主，Sonnet 5.6 專屬定位與基準表未載（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。
  - Simon Willison 確認價格與前代相同、能力升級（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。
  - 同日官方公告 thinking 在 Sonnet 5.6 無法關閉，細節見「你現在拿到的是什麼」（[Claude Changelog](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)，2026-12-21）。
  - OrcaRouter 連續多篇標題稱 AA Intelligence Index 分數較 Sonnet 5.5 提升，單一來源、0 互動、內文細節未載，不當定論（Google News/OrcaRouter，2026-12-21）。
