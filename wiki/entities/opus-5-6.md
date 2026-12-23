---
page: "entities/opus-5-6"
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
inbound_links: 20
attribution_count: 10
attribution_last: "2026-12-22"
top_source: "claude-changelog"
pending_count: 2
pending_overdue: 0
pending_next_review: "2027-01-05"
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Opus 5.6

Anthropic 次旗艦模型最新世代，2026-12-21 發布，改進幅度優於 Opus 5.5。

**類型：** model
**狀態：** active
**領域：** 🤖 模型
**別名：** claude-opus-5-6
**首次出現：** 2026-12-22（本站收錄；官方發布日 2026-12-21）
**最後更新：** 2026-12-22
**最後新聞更新：** 2026-12-22

> **發布首日**（2026-12-22）
> Anthropic 發布 Opus 5.6，牌價 $4/$20 沿用 5.5。零資料保留帳號不符資格會直接回錯誤，升級前先看「你現在拿到的是什麼」。

---

## 現況

Anthropic 於 2026-12-21 發布 Claude Opus 5.6 與 [[entities/sonnet-5-6|Sonnet 5.6]]，官方稱為「smarter models for everyday coding and professional work」，改進幅度優於 [[entities/opus-5-5|Opus 5.5]]／[[entities/sonnet-5-5|Sonnet 5.5]]（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21 18:27 UTC）。官方定位：Opus 5.6 可長時間少監督處理複雜工作，如稽核大型程式碼庫或追查故障根因。

同批附新系統卡與更嚴格安全防護，護欄機制細節屬安全政策線，見 [[topics/ai-agent-safety]]；API 價格與前代相同，即 $4／$20 每百萬 token（官方稱同價，Simon Willison 確認，[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。

❓ **待查證**（標 2026-12-22｜查 Opus 5.6、claude-opus-5-6、Legacy）｜**是否取代 Opus 5.5 成為方案預設**：官方發布文未載「預設」或「Legacy」字樣（2026-12-22 查證），以官方模型總覽頁為準。

這份工作該用哪個模型見 [[topics/model-comparison]]，定價見 [[entities/pricing]]。

---

## 你現在拿到的是什麼

> 本表比的是 Opus 這一代（5.5 vs 5.6）；資料截至 2026-12-22。官方發布公告沒寫到的格子標「官方未載」。

| 這一格 | Opus 5.5（前代） | Opus 5.6（現行） | 官方出處（查證日）|
|---|---|---|---|
| 現在誰是預設 | 發布時為預設 Opus | 官方未載（2026-12-22 查證）| — |
| 牌價（輸入／輸出，每百萬 token）| $4 ／ $20 | $4 ／ $20（沿用前代；官方稱價格與前代相同）| [Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)（2026-12-21）|
| 知識截止 | 2026-06 | 官方未載（2026-12-22 查證）| — |
| 會不會停掉 | 退役不早於 2027-09-22 | 官方未載（2026-12-22 查證；剛發布）| — |
| 從舊代升上去會壞什麼 | —（基準世代）| **預設要求資料保留**，不符資格的零資料保留帳號回錯誤；結構化輸出不保證符合 schema；thinking 摘要不再串流 | [資料保留](https://claude.com/changelog/claude-opus-5-6-data-retention)、[結構化輸出](https://claude.com/changelog/structured-outputs-v2)、[thinking](https://claude.com/changelog/thinking-summaries-no-longer-stream)（2026-12-21）|
| 官方推薦拿它做什麼 | 多數工作表現追平 Fable 5.1 | 長時間少監督處理複雜工作：稽核大型程式碼庫、追查故障根因 | [Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)（2026-12-21）|
| 我的方案能不能用 | Pro／Max／Team／Enterprise／API 皆為預設 Opus | 官方未載（2026-12-22 查證）| — |

**表下細節**

- **資料保留成為預設要求**：Opus 5.6 預設要求資料保留（data retention）；零資料保留（ZDR）帳號若不符合資格，API 請求會直接回錯誤，直接呼叫 Anthropic 或透過雲端供應商都一樣。
  - 有 ZDR 合規需求的人，升級前必須先確認資格（[Claude Changelog](https://claude.com/changelog/claude-opus-5-6-data-retention)，2026-12-21）。
- **結構化輸出（Structured Outputs v2）**：API 不再保證回應符合你的 schema，JSON 輸出與嚴格工具呼叫都受影響；配不上時以新的 stop reason `schema_enforcement_failed` 結束。
  - Amazon Bedrock 上暫時改回 400 錯誤；用結構化輸出的應用升級前要補上這個分支處理（[Claude Changelog](https://claude.com/changelog/structured-outputs-v2)，2026-12-21）。
- **thinking 摘要不再串流**：摘要改為整段一次送達，正文仍照常串流；原本靠串流 thinking 顯示進度的應用，可改顯示串流中的 token 計數（beta）。
  - 舊模型不受影響（[Claude Changelog](https://claude.com/changelog/thinking-summaries-no-longer-stream)，2026-12-21）。
- **時間估算變準**：API 在系統提示加一段關於模型自身寫作速度的註記，讓它估計工作耗時更接近實際；僅 Claude API 與雲端平台生效（[Claude Changelog](https://claude.com/changelog/better-time-estimates)，2026-12-21）。
- **假期用量加倍**：Simon Willison 證實假期期間訂閱戶獲 2 倍用量與一次免費配額重置；是否限 5.6 世代或全陣容共用未見細分（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。
- **跨家排名不進本頁**：Opus 5.6 上線即登上 Artificial Analysis Intelligence Index 第一名（第三方測試、非官方提交），完整數字見 [[topics/model-task-leaderboard]]；本頁僅收官方自陳基準。

---

## 跟它怎麼說話

❓ **待查證**（標 2026-12-22｜查 Opus 5.6、prompting）｜**官方 prompting 指南**：官方 prompting／migration 指南對本模型的說法官方未載（2026-12-22 查證）；在那之前，前代的寫法見 [[entities/opus-5-5#跟它怎麼說話]]。

---

## 這些數字是誰量的

> 資料截至 2026-12-22：官方具名基準表未載（2026-12-22 查證）；下列為第三方與社群訊號。

**表下細節**

- **第三方獨立測試：Artificial Analysis Intelligence Index 登頂**：Opus 5.6 上線登上該榜第一名（第三方測試、非官方提交），分數與差距屬跨家數字，完整見 [[topics/model-task-leaderboard]]（[Artificial Analysis](https://artificialanalysis.ai/models/claude-opus-5-6)，HN 11 分，2026-12-21）。
- **同一測試另稱單任務平均輸出 token 遠高於全站中位數**：訊號強度與樣本條件同上，耗 token 特徵屬成本面，是否落點 model-comparison 或 competitor-landscape 待判定，不在本頁展開。
- **Simon Willison 第三方確認升級**：價格與前代相同、能力明顯升級，單一獨立開發者觀察，未附量化指標（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。
- **HN 本體討論 1,184 分（2 個來源）**：互動量訊號，非能力數字（Hacker News，2026-12-21）。

**所以呢**：官方基準表未載，目前只有 Artificial Analysis 一家第三方測試；社群獨立複測尚未出現。

---

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥🔥🔥（HN 1,184 分，發布日，2026-12-21）|
| 試用價值 | ⏳ 剛發布、資料不足（2026-12-22 判定）|
| 最適合 | 官方稱：長時間少監督複雜工作，如稽核大型程式碼庫、追查故障根因 |
| 不適合 | 不符資格的零資料保留帳號（API 直接回錯誤）；其餘尚無實測回報（2026-12-22 判定）|

> 本表跟著 [[feature-radar]] 全覽表走；最新熱度以 [[feature-radar]] 為準。

---

## 核心功能

- 官方稱可長時間少監督處理複雜工作（稽核大型程式碼庫、追查故障根因）（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）
- 資料保留預設、Structured Outputs v2、thinking 摘要不再串流、更準確的時間估算，四項同批變更見「你現在拿到的是什麼」表下細節

---

## 相關議題

- [[entities/opus-5-5]] — 前代
- [[entities/sonnet-5-6]] — 同日發布的 Sonnet 新代
- [[entities/fable-5]] — 現行旗艦
- [[topics/model-comparison]] — 這份工作該用哪個模型
- [[topics/model-task-leaderboard]] — 跨家排名，AA Index 登頂細節
- [[topics/ai-agent-safety]] — 新系統卡與更嚴格安全防護機制
- [[entities/pricing]] — 定價與乘數
- [[feature-radar]] — 這禮拜官方動了什麼

## 參考來源

- [Claude Changelog：Claude Opus 5.6 and Claude Sonnet 5.6](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)（2026-12-21 18:27 UTC）
- [Claude Changelog：Claude Opus 5.6 requires data retention by default](https://claude.com/changelog/claude-opus-5-6-data-retention)（2026-12-21 20:20 UTC）
- [Claude Changelog：Structured outputs change on Claude Opus 5.6 and Claude Sonnet 5.6](https://claude.com/changelog/structured-outputs-v2)（2026-12-21 20:25 UTC）
- [Claude Changelog：Thinking summaries no longer stream on Claude Opus 5.6 and Claude Sonnet 5.6](https://claude.com/changelog/thinking-summaries-no-longer-stream)（2026-12-21 20:20 UTC）
- [Claude Changelog：Better time estimates in Claude Opus 5.6 and Claude Sonnet 5.6](https://claude.com/changelog/better-time-estimates)（2026-12-21 20:54 UTC）
- [Hacker News：Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)（1,184 分，2026-12-21 19:36 UTC）
- [Simon Willison：Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6/)（2026-12-22 00:09 UTC）
- [Artificial Analysis：Claude Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6)（HN 11 分，2026-12-21 19:59 UTC）
- [Google News/Reuters：Anthropic launches Claude 5.6 models with tighter safeguards](https://news.google.com/rss/articles/CBMiqgFBVV95cUxNa1JwZjcybVR4enMxUXpNS0xrbExRbTdkUmpfOUotVWc2aXVFUFQ1U1RYUTMyREVBOTZORTFZSUZjbFRxOEVaYjM5aEwyZTF1NENQdHZ6MEo5LVhfYWw4TERId2dZc2JFM1VobGVHc0R3SVRpY05UdEhMeWRWYm5XYmF4ZDFyR3NoMzhfR3J5RUsyRS16QnBoOUF0bF9RTEFkd29LUWhYZmhWZw?oc=5)（2026-12-21 19:39 UTC）
- [[news/2026-12-22]]

## 歷史記錄

> 表格是索引，每一則的完整說明與來源在下方。

| 日期 | 事件 |
|------|------|
| 2026-12-21 | 正式發布，Opus 5.6／Sonnet 5.6 同日上線；資料保留預設等四項變更、價格與前代相同、新系統卡與更嚴格安全防護 |

**歷史記錄細節**

- **2026-12-21**：Anthropic 發布 Claude Opus 5.6 與 Sonnet 5.6，稱可長時間少監督處理複雜工作；同日附資料保留預設與三項 API 行為變更，見「你現在拿到的是什麼」表下細節（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。
  - Simon Willison 確認價格與前代相同、能力升級，假期訂閱戶獲 2 倍用量與一次免費配額重置（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。
  - Artificial Analysis 稱 Opus 5.6 登上 Intelligence Index 第一名（第三方測試），跨家數字見 [[topics/model-task-leaderboard]]；Reuters 稱同步收緊安全防護，見 [[topics/ai-agent-safety]]。HN 本體討論 1,184 分（[Hacker News](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。
