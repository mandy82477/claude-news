---
page: "entities/sonnet-5-6"
kind: "entity"
type: "model"
status: "active"
domain: "🤖 模型"
last_updated: "2026-12-23"
last_news_update: "2026-12-22"
status_main: "active"
days_since_news: 1
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 1
inbound_links: 18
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
**最後更新：** 2026-12-23
**最後新聞更新：** 2026-12-22

> **發布首日**（2026-12-22）
> Anthropic 發布 Sonnet 5.6，牌價 $2/$10 沿用 5.5。thinking 關不掉，`between_tools` 會回 400，升級前先看「你現在拿到的是什麼」。

---

## 現況

日常開發的新專案選 Sonnet 5.6；流程裡有關掉 thinking 的，先改完設定再換，否則請求會回 400。

| 你會問 | 答案 |
|---|---|
| 該不該用 | 新專案用；既有流程先跑回歸。試用判定：⏳ 剛發布、資料不足（2026-12-22 判定）|
| 給誰用 | 界定清楚的日常工作：修 bug、產出文件／簡報／試算表（沿用前代定位，官方未載 5.6 專屬定位）。跨數十檔的 refactor 改用 [[entities/opus-5-6\|Opus 5.6]]，延遲敏感的批量工作改用 [[entities/haiku-5-5\|Haiku 5.5]] |
| 多少錢 | 輸入 $2／輸出 $10（每百萬 token，沿用 5.5）；thinking 關不掉，且以輸出 token 計費 |
| 模型 ID | `claude-sonnet-5-6` |
| 升上去會壞什麼 | 三項：thinking 關不掉（`between_tools` 回 400）、結構化輸出不保證符合 schema、thinking 摘要不再串流。見 [[#你現在拿到的是什麼]] |
| 會擋你什麼 | 與 Opus 5.6 同批收緊安全防護；日報收到的誤擋回報都點名 Opus 5.6。見 [[#會擋你什麼]] |

Anthropic 於 2026-12-21 發布 Sonnet 5.6，與 [[entities/opus-5-6|Opus 5.6]] 同批上線，官方稱兩者改進幅度優於前代（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21 18:27 UTC）。官方發布文以 Opus 5.6 為主，Sonnet 5.6 的專屬定位未載。牌價同前代由官方說明、Simon Willison 確認（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。

❓ **待查證**（標 2026-12-22｜查 Sonnet 5.6、claude-sonnet-5-6、Legacy）｜**是否取代 Sonnet 5.5 成為 API 預設**：官方發布文未載 Sonnet 5.6 的預設／Legacy 狀態（2026-12-22 查證），以官方模型總覽頁為準。

跟其他模型怎麼選見 [[topics/model-comparison]]，方案與乘數見 [[entities/pricing]]。

---

## 你現在拿到的是什麼

> 本表比的是 Sonnet 這一代（5.5 對 5.6），資料截至 2026-12-22。官方發布公告沒寫到的格子標「官方未載」。

| 這一格 | Sonnet 5.5（前代） | Sonnet 5.6（現行） |
|---|---|---|
| 現在誰是預設 | `sonnet` 別名的目標（Claude Code v2.1.284 起）| 官方未載（2026-12-22 查證）|
| 牌價（輸入／輸出，每百萬 token）| $2 ／ $10 | $2 ／ $10（沿用前代；官方稱價格與前代相同）|
| 知識截止 | Jun 2026 | 官方未載（2026-12-22 查證）|
| 會不會停掉 | 退役不早於 2027-09-28 | 官方未載（2026-12-22 查證；剛發布）|
| 從舊代升上去會壞什麼 | —（基準世代）| **thinking 關不掉**，`between_tools` 回 400；結構化輸出不保證符合 schema；thinking 摘要不再串流 |
| 官方推薦拿它做什麼 | 界定清楚的日常任務：修 bug、產出文件／簡報／試算表 | 官方未載 Sonnet 5.6 專屬定位（2026-12-22 查證）|
| 我的方案能不能用 | 官方原文僅提及 Anthropic API | 官方未載（2026-12-22 查證）|

**出處**：牌價出自 [Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)（2026-12-21）；破壞性變更的官方公告連結在下方逐項列出；前代欄的出處與查證日見 [[entities/sonnet-5-5#你現在拿到的是什麼]]。

### 升級前要改的事

- **thinking 無法關閉**（Sonnet 5.6 專屬）：把 `thinking.type` 設為 `between_tools` 的請求在 5.6 上會收到 400 錯誤，須改設為 `adaptive`，由 Claude 自行決定推理量。
  - thinking 以輸出 token 計費，想省費用可改用較低 effort 等級（[Claude Changelog](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)，2026-12-21）。
- **結構化輸出不保證符合 schema**（與 Opus 5.6 共用）：配不上時以 `schema_enforcement_failed` 結束，要補上這個分支處理（[Claude Changelog](https://claude.com/changelog/structured-outputs-v2)，2026-12-21）。
- **thinking 摘要不再串流**（與 Opus 5.6 共用）：摘要改為整段一次送達（[Claude Changelog](https://claude.com/changelog/thinking-summaries-no-longer-stream)，2026-12-21）。後兩項的完整說明見 [[entities/opus-5-6#你現在拿到的是什麼]]。

### 不會壞、但行為變了

- **時間估算變準**：與 Opus 5.6 共用，細節見 [[entities/opus-5-6#你現在拿到的是什麼]]。

---

## 跟它怎麼說話

❓ **待查證**（標 2026-12-22｜查 Sonnet 5.6、prompting）｜**官方 prompting 指南**：官方 prompting／migration 指南對本模型的說法官方未載（2026-12-22 查證）；在那之前，前代的寫法見 [[entities/sonnet-5-5#跟它怎麼說話]]。

---

## 擅長與不擅長

官方沒有給 Sonnet 5.6 專屬的基準表（2026-12-22 查證），目前沒有可據以判斷的量測。

- **官方說它擅長**：官方未載 5.6 專屬定位；前代的定位是界定清楚的日常任務（修 bug、文件／簡報／試算表產出）。
- **不適合**：必須關閉 thinking 的流程（5.6 關不掉）；其餘尚無實測回報（2026-12-22 判定）。
- **第三方數字只有弱訊號**：單一來源的標題稱 Sonnet 5.6 在 Artificial Analysis Intelligence Index 的分數較前代提升，內文細節未載、0 互動，不當定論（Google News/OrcaRouter，2026-12-21）。
- **關注度**：日報未見獨立的 Sonnet 5.6 互動量，報導都附隨 Opus 5.6（2026-12-22 判定）。

---

## 會擋你什麼

Sonnet 5.6 與 Opus 5.6 同批附新系統卡與更嚴格的安全防護（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）；發布當天日報收到的兩則誤擋回報都點名 Opus 5.6（[[news/2026-12-22]]），案例見 [[entities/opus-5-6#會擋你什麼]]。

哪些正當工作會被擋、被擋了怎麼辦，全站只寫在 [[topics/claude-research-use-restrictions]]。

---

## 這一族的前幾代

| 世代 | 狀態 | 退役下限 |
|---|---|---|
| [[entities/sonnet-5-5\|Sonnet 5.5]] | 前代，仍可呼叫；是否改列 Legacy 官方未載（2026-12-22 查證）| 不早於 2027-09-28 |
| [[entities/sonnet-5\|Sonnet 5]] | Legacy | 不早於 2027-06-30 |

Sonnet 4.6 沒有獨立頁，退役時程見 [[topics/model-comparison#升級與退役風險]]。

---

## 相關議題

- [[entities/sonnet-5-5]] — 前代
- [[entities/opus-5-6]] — 同日發布的 Opus 新代
- [[entities/fable-5]] — 現行旗艦
- [[topics/model-comparison]] — 這份工作該用哪個模型
- [[topics/model-task-leaderboard]] — 跨家排名與綜合指數
- [[topics/claude-research-use-restrictions]] — 哪些正當工作會被擋、怎麼解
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
| 2026-12-21 | 正式發布，與 Opus 5.6 同日上線；價格與前代相同（Simon Willison 確認）；thinking 改為永遠開啟 |

**歷史記錄細節**

- **2026-12-21**：Anthropic 發布 Claude Sonnet 5.6，與 [[entities/opus-5-6|Opus 5.6]] 同批上線；官方發布文以 Opus 5.6 為主，Sonnet 5.6 專屬定位與基準表未載（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。
  - Simon Willison 確認價格與前代相同、能力升級（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。
  - 同日官方公告 thinking 在 Sonnet 5.6 無法關閉，細節見「你現在拿到的是什麼」（[Claude Changelog](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)，2026-12-21）。
