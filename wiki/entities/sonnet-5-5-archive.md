---
page: "entities/sonnet-5-5-archive"
kind: "entity"
type: "model"
status: "resolved（封存頁）"
domain: "🤖 模型"
last_updated: "2026-12-27"
last_news_update: "2026-09-29"
status_main: "resolved"
days_since_news: 93
parent: "entities/sonnet-5-5"
children: "[]"
page_role: "archive"
days_since_news_subtree: 93
inbound_links: 0
attribution_count: 0
attribution_last: null
top_source: null
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "休眠"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Sonnet 5.5 — 改列 Legacy 前內容封存

**類型：** model
**狀態：** resolved（封存頁）
**領域：** 🤖 模型
**上層：** [[entities/sonnet-5-5]]
**首次出現：** 2026-09-28
**最後更新：** 2026-12-27
**最後新聞更新：** 2026-09-29

> 本頁是 [[entities/sonnet-5-5]] 的封存；還能不能用、該換到哪、價格與停用日看主頁。

---

## 改列 Legacy 前的頁面內容

> 下面是 [[entities/sonnet-5-5]] 縮成短頁（2026-12-27）前的原文；裡面的「現行」「目前」指的是當時。

### 這些數字是誰量的

> 分數為 2026-09-28 官方發布文公布值（2026-12-26 查證）。

| 官方拿來說的基準 | Sonnet 5.5 | Sonnet 5 |
|---|---|---|
| Terminal-Bench 4.0（agentic coding）| 70.6% | 10.3% |
| CursorBench 4.0（agentic coding）| 55.5% | 34.1% |
| GDPval-AA v2.1（知識工作）| 1844 | 1449 |

**表下細節**

- **「落後 Opus 5.5 兩分」指 GDPval-AA v2.1**：Sonnet 5.5 為 1844、Opus 5.5 為 1846（[官方發布文](https://www.anthropic.com/claude-sonnet-5-5)，2026-12-26 查證）。
- **GDPval-AA 的量測瑕疵**：Artificial Analysis 跑的是發布前部署，結構化輸出有 bug；Anthropic 預期影響小、且只會低估分數（同上，註 3）。
- **互動量已回升**：Hacker News 累計 853 分（HN＋HN Repo Bridge 2 個來源，2026-09-29 查核），較發布當日 46 分明顯回升，惟仍低於 Opus 5.5 發布當日的 1,674 分；同日另有路透、TechCrunch、VentureBeat、The Decoder、SiliconANGLE 等至少 7 個來源報導，媒體覆蓋廣。
- 路透報導將此次上線與 Anthropic 上市（IPO）籌備進度並列，屬商業脈絡，見 [[topics/anthropic-business]]。
- **社群實測稱與 Opus 5.5 難以分辨**：同一組 skills 各跑 3 次，發文者稱看不出差異（[Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wtend0/tested_sonnet_55_vs_opus_55_with_the_same_skills/)，2026-09-29；0 留言，訊號極弱，未附具體分數）。
- **跨家分數不進本頁**：見 [[topics/model-task-leaderboard]]。

**所以呢**：對前代三項都明顯進步，對 Opus 5.5 在 GDPval-AA 幾乎打平；以上是官方發布文的數字，社群獨立複測尚未出現。


### 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥🔥🔥（同步 [[feature-radar]]，2026-09-29 查核；HN 互動回升至 853 分，媒體覆蓋廣）|
| 試用價值 | 已是前代：新專案選 [[entities/sonnet-5-6\|Sonnet 5.6]]，必須關閉 thinking 的流程可續用 |
| 最適合 | 官方稱：界定清楚的日常任務、修 bug、文件／簡報／試算表產出 |
| 不適合 | 見 [[topics/model-comparison#快速選型表]] 下的選型細節 |

> 本表跟著 [[feature-radar]] 全覽表走；最新熱度以 [[feature-radar]] 為準。


### 核心功能

- 1M context（沿用 Sonnet 5 規格，官方發布文未特別提及變動）
- Claude Code v2.1.284 新增支援，API ID `claude-sonnet-5-5`
- 官方稱對設計細節（design）敏銳，適合產出文件、簡報、試算表
