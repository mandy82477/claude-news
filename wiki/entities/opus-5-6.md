---
page: "entities/opus-5-6"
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
inbound_links: 33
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
**最後更新：** 2026-12-23
**最後新聞更新：** 2026-12-22

> **發布首日**（2026-12-22）
> Anthropic 發布 Opus 5.6，牌價 $4/$20 沿用 5.5。零資料保留帳號不符資格會直接回錯誤，升級前先看「你現在拿到的是什麼」。

---

## 現況

新專案要用 Opus 就選 5.6；已上線的流程先跑完回歸再換，因為它有三項會讓現有程式出錯的變更。

| 你會問 | 答案 |
|---|---|
| 該不該用 | 新專案用；既有流程先跑回歸。試用判定：⏳ 剛發布、資料不足（2026-12-22 判定）|
| 給誰用 | 幾小時沒人盯著的複雜工作：稽核大型程式碼庫、追查故障根因。日常規模開發改用 [[entities/sonnet-5-6\|Sonnet 5.6]] |
| 多少錢 | 輸入 $4／輸出 $20（每百萬 token，沿用 5.5）|
| 模型 ID | `claude-opus-5-6` |
| 升上去會壞什麼 | 三項：零資料保留帳號可能直接回錯誤、結構化輸出不保證符合 schema、thinking 摘要不再串流。見 [[#你現在拿到的是什麼]] |
| 會擋你什麼 | 同批收緊安全防護，合法的資安稽核也有被拒的回報。見 [[#會擋你什麼]] |

Anthropic 於 2026-12-21 發布 Opus 5.6 與 [[entities/sonnet-5-6|Sonnet 5.6]]，官方稱為「smarter models for everyday coding and professional work」，改進幅度優於 [[entities/opus-5-5|Opus 5.5]]（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21 18:27 UTC）。牌價同前代由官方說明、Simon Willison 確認（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。

❓ **待查證**（標 2026-12-22｜查 Opus 5.6、claude-opus-5-6、Legacy）｜**是否取代 Opus 5.5 成為方案預設**：官方發布文未載「預設」或「Legacy」字樣（2026-12-22 查證），以官方模型總覽頁為準。

跟其他模型怎麼選見 [[topics/model-comparison]]，方案與乘數見 [[entities/pricing]]。

---

## 你現在拿到的是什麼

> 本表比的是 Opus 這一代（5.5 對 5.6），資料截至 2026-12-22。官方發布公告沒寫到的格子標「官方未載」。

| 這一格 | Opus 5.5（前代） | Opus 5.6（現行） |
|---|---|---|
| 現在誰是預設 | 發布時為預設 Opus | 官方未載（2026-12-22 查證）|
| 牌價（輸入／輸出，每百萬 token）| $4 ／ $20 | $4 ／ $20（沿用前代；官方稱價格與前代相同）|
| 知識截止 | 2026-06 | 官方未載（2026-12-22 查證）|
| 會不會停掉 | 退役不早於 2027-09-22 | 官方未載（2026-12-22 查證；剛發布）|
| 從舊代升上去會壞什麼 | —（基準世代）| **預設要求資料保留**，不符資格的零資料保留帳號回錯誤；結構化輸出不保證符合 schema；thinking 摘要不再串流 |
| 官方推薦拿它做什麼 | 多數工作表現追平 Fable 5.1 | 長時間少監督處理複雜工作：稽核大型程式碼庫、追查故障根因 |
| 我的方案能不能用 | Pro／Max／Team／Enterprise／API 皆為預設 Opus | 官方未載（2026-12-22 查證）|

**出處**：牌價與官方定位出自 [Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)（2026-12-21）；三項破壞性變更各有一則官方公告，連結在下方逐項列出；前代欄的出處見 [[entities/opus-5-5#你現在拿到的是什麼]]。

### 升級前要改的事

- **資料保留成為預設要求**：Opus 5.6 預設要求資料保留（data retention）；零資料保留（ZDR）帳號若不符合資格，API 請求會直接回錯誤，直接呼叫 Anthropic 或透過雲端供應商都一樣。
  - 有 ZDR 合規需求的人，升級前必須先確認資格（[Claude Changelog](https://claude.com/changelog/claude-opus-5-6-data-retention)，2026-12-21）。
- **結構化輸出（Structured Outputs v2）**：API 不再保證回應符合你的 schema，JSON 輸出與嚴格工具呼叫都受影響；配不上時以新的 stop reason `schema_enforcement_failed` 結束。
  - Amazon Bedrock 上暫時改回 400 錯誤；用結構化輸出的應用升級前要補上這個分支處理（[Claude Changelog](https://claude.com/changelog/structured-outputs-v2)，2026-12-21）。
- **thinking 摘要不再串流**：摘要改為整段一次送達，正文仍照常串流；原本靠串流 thinking 顯示進度的應用，可改顯示串流中的 token 計數（beta）。
  - 舊模型不受影響（[Claude Changelog](https://claude.com/changelog/thinking-summaries-no-longer-stream)，2026-12-21）。

### 不會壞、但行為變了

- **時間估算變準**：API 在系統提示加一段關於模型自身寫作速度的註記，讓它估計工作耗時更接近實際；僅 Claude API 與雲端平台生效（[Claude Changelog](https://claude.com/changelog/better-time-estimates)，2026-12-21）。
- **假期用量加倍**：Simon Willison 證實假期期間訂閱戶獲 2 倍用量與一次免費配額重置；是否限 5.6 世代或全陣容共用未見細分（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。

---

## 跟它怎麼說話

❓ **待查證**（標 2026-12-22｜查 Opus 5.6、prompting）｜**官方 prompting 指南**：官方 prompting／migration 指南對本模型的說法官方未載（2026-12-22 查證）；在那之前，前代的寫法見 [[entities/opus-5-5#跟它怎麼說話]]。

---

## 擅長與不擅長

官方沒有給具名基準表（2026-12-22 查證），目前能看的只有一家第三方測試；社群獨立複測還沒出現。

- **官方說它擅長**：長時間少監督處理複雜工作，如稽核大型程式碼庫、追查故障根因（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。
- **第三方測試：綜合指數第一**：Opus 5.6 上線即登上 Artificial Analysis Intelligence Index 第一名（第三方測試、非官方提交）；分數與別家的差距見 [[topics/model-task-leaderboard#綜合指數與頭對頭]]（[Artificial Analysis](https://artificialanalysis.ai/models/claude-opus-5-6)，HN 11 分，2026-12-21）。
- **同一測試量到的代價：輸出 token 多**：每個任務平均輸出量遠高於該站中位數，牌價沒變但帳單可能變，換算見 [[topics/model-comparison#同一份工作，換設定差多少]]。
- **獨立開發者觀察**：Simon Willison 稱價格與前代相同、能力明顯升級，單一觀察、未附量化指標（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。
- **還沒人量過的**：哪類任務做不好，尚無實測回報（2026-12-22 判定）。發布日 Hacker News 討論 1,184 分（2 個來源），是關注度、不是能力數字。

---

## 會擋你什麼

Opus 5.6 同批附新系統卡與更嚴格的安全防護（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。上市首日有使用者回報，未開 Defense Access 前被拒絕稽核自己網站的 XSS（HN 619 分｜使用者回報｜2026-12-22）。

哪些正當工作會被擋、被擋了怎麼辦，全站只寫在 [[topics/claude-research-use-restrictions]]；防護機制本身見 [[topics/ai-agent-safety]]。

---

## 這一族的前幾代

| 世代 | 狀態 | 退役下限 |
|---|---|---|
| [[entities/opus-5-5\|Opus 5.5]] | 前代，仍可呼叫；是否改列 Legacy 官方未載（2026-12-22 查證）| 不早於 2027-09-22 |
| [[entities/opus-5\|Opus 5]] | Legacy | 不早於 2027-07-24 |
| [[entities/opus-4-8\|Opus 4.8]] | Legacy | 不早於 2027-05-28 |
| [[entities/opus-4-7\|Opus 4.7]] | Legacy | 本站未載 |

---

## 相關議題

- [[entities/opus-5-5]] — 前代
- [[entities/sonnet-5-6]] — 同日發布的 Sonnet 新代
- [[entities/fable-5]] — 現行旗艦
- [[topics/model-comparison]] — 這份工作該用哪個模型
- [[topics/model-task-leaderboard]] — 跨家排名與綜合指數
- [[topics/claude-research-use-restrictions]] — 哪些正當工作會被擋、怎麼解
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

- **2026-12-21**：Anthropic 發布 Claude Opus 5.6 與 Sonnet 5.6，稱可長時間少監督處理複雜工作；同日附資料保留預設與三項 API 行為變更，見「你現在拿到的是什麼」（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。
  - Simon Willison 確認價格與前代相同、能力升級，假期訂閱戶獲 2 倍用量與一次免費配額重置（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。
  - Artificial Analysis 稱 Opus 5.6 登上 Intelligence Index 第一名（第三方測試），跨家數字見 [[topics/model-task-leaderboard]]；Reuters 稱同步收緊安全防護，見 [[topics/ai-agent-safety]]。HN 本體討論 1,184 分（[Hacker News](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。
