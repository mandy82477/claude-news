---
page: "entities/sonnet-5-5"
kind: "entity"
type: "model"
status: "active"
domain: "🤖 模型"
last_updated: "2026-12-26"
last_news_update: "2026-12-22"
status_main: "active"
days_since_news: 4
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 4
inbound_links: 31
attribution_count: 19
attribution_last: "2026-12-22"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Sonnet 5.5

**類型：** model
**狀態：** active
**領域：** 🤖 模型
**別名：** claude-sonnet-5-5
**首次出現：** 2026-09-28
**最後更新：** 2026-12-26
**最後新聞更新：** 2026-12-22

> **Sonnet 5.6 正式發布**（2026-12-22）
> Anthropic 12-21 發布 [[entities/sonnet-5-6|Sonnet 5.6]]，與 Opus 5.6 同日上線，稱改進優於本頁模型、價格相同；完整內容見該頁。

---

## 現況

Sonnet 5.5 已被 [[entities/sonnet-5-6|Sonnet 5.6]] 取代：新專案選 5.6，價格相同；流程裡有關掉 thinking 的，換過去前要先改設定。

| 你會問 | 答案 |
|---|---|
| 還能不能用 | 可以。官方模型頁標為 Legacy（仍可呼叫），退役不早於 2027-09-28（2026-12-26 查證） |
| 該換到哪 | [[entities/sonnet-5-6\|Sonnet 5.6]]（2026-12-21 發布） |
| 換過去額度會怎樣 | 牌價相同，訂閱裡一樣吃共用的週上限；5.6 的 thinking 關不掉、以輸出 token 計費，原本關著 thinking 的流程用量會上升 |
| 換過去行為會怎樣 | 四項會出錯的變更，首項是 `between_tools` 回 400；另外多擋密碼學研究與雙重用途生物。見 [[entities/sonnet-5-6#你現在拿到的是什麼]] |
| 沒選它也會遇到它 | 用 Sonnet 5.6 時，生物與密碼分析類請求被標記會改由它作答。見 [[topics/model-comparison#現在到底是哪個模型在跑]] |
| 模型 ID 與牌價 | `claude-sonnet-5-5`；輸入 $2／輸出 $10（每百萬 token），快取讀取 $0.10 |
| 這頁還值得看什麼 | 官方基準表，以及 5.5 自己的 prompt 寫法；5.6 的寫法見 [[entities/sonnet-5-6#跟它怎麼說話]] |

**2026-12-22 最新**：Anthropic 於 12-21 發布 [[entities/sonnet-5-6|Sonnet 5.6]]，與 [[entities/opus-5-6|Opus 5.6]] 同批上線，官方稱改進優於本頁模型、價格相同；完整發布內容見該頁。

[官方模型頁](https://platform.claude.com/docs/en/models/sonnet-5-5/overview)已把 Sonnet 5.5 標為 Legacy（狀態欄寫 Active (legacy)），仍可呼叫；[棄用頁](https://platform.claude.com/docs/en/about-claude/model-deprecations)狀態欄仍寫 Active，退役不早於 2027-09-28（2026-12-26 查證）。

Sonnet 5.5 原為 2026-09-28 發布的 Claude 5.5 家族第二款模型（首款為 Opus 5.5），取代 [[entities/sonnet-5|Sonnet 5]] 成為 Anthropic API 預設 Sonnet；官方稱較 Sonnet 5「明顯升級」：速度快逾 30%、多數工作成本省最多 30%（[官方發布文](https://www.anthropic.com/claude-sonnet-5-5)；[GitHub v2.1.284](https://github.com/anthropics/claude-code/releases/tag/v2.1.284)，2026-09-28）。

官方定位：Opus 5.5 面向需審慎判斷的複雜工作，Sonnet 5.5 專攻「界定清楚的日常任務」——修 bug、產出文件／簡報／試算表，並對設計細節敏銳；**Claude Haiku 5.5**（面向高流量、成本敏感場景）已於 2026-10-07 發布，加入 5.5 家族，細節見 [[entities/haiku-5-5]]。

定價見 [[entities/pricing]]（無依方案分層），這份工作該用哪個模型見 [[topics/model-comparison]]。

---

## 你現在拿到的是什麼

> 本表比的是 Sonnet 這一代（5 vs 5.5）；資料截至 2026-09-28（官方發布文、GitHub v2.1.284 changelog）。

| 這一格 | Sonnet 5（Legacy） | Sonnet 5.5（前代） | 官方出處（查證日）|
|---|---|---|---|
| 現在誰是預設 | Pro／Team Standard 的 `default` 曾為 Sonnet 5（至 Claude Code v2.1.280 前）| 否：曾是 `sonnet` 別名的目標（v2.1.284 起），v2.1.354 起改指 [[entities/sonnet-5-6\|Sonnet 5.6]] | [Claude Code model-config](https://code.claude.com/docs/en/model-config)（2026-12-23）|
| 牌價（輸入／輸出，每百萬 token）| $2 ／ $10（快取讀取 $0.20＝標準 ×0.1）| $2 ／ $10（不變，但**快取讀取降為 $0.10＝×0.05**）| 官方 Sonnet 5.5／Sonnet 5 模型頁（2026-10-10 查證）|
| 知識截止 | Jan 2026（可靠知識截止＝訓練資料截止）| Jun 2026（可靠知識截止＝訓練資料截止）| 官方 models overview／Sonnet 5 頁（2026-10-10 查證）|
| 會不會停掉 | 仍 active（legacy），退役不早於 2027-06-30 | 仍 active，退役不早於 2027-09-28 | 官方 model deprecations 表（2026-10-10 查證）|
| 從舊代升上去會壞什麼 | —（基準世代）| 官方列五項不相容變更，首項是 `thinking` 的 `disabled` 改送 `between_tools`，逐項見表下 | [Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) 09-28 條目（2026-12-26 查證）|
| 官方推薦拿它做什麼 | 已非 API 預設 | 界定清楚的日常任務：修 bug、產出文件／簡報／試算表，設計細節敏銳 | 官方發布文（2026-09-28 查證）|
| 我的方案能不能用 | 同右，兩代同一套方案規則 | 官方原文僅提及 Anthropic API；Pro／Max／Team／Enterprise 是否同步未載 | 官方發布文（2026-09-28 查證）|

**表下細節**

- **mixed-news.com：工作階段可能被自動降回 Sonnet 5（細節未載）**：報導稱使用者在未主動輸入特定內容的情況下，Sonnet 5.5 工作階段也可能被自動降回 Sonnet 5；觸發條件、影響範圍與是否可關閉均未見報導，僅標題可讀，不採信推算（[mixed-news.com](https://news.google.com/rss/articles/CBMif0FVX3lxTFBFcVJCd0NrVEZkeDZxTHJsakdDWXJXRVZ4NzVTNTJ5VjhFV0pOZVhsajYtRXR1cERpOWdaZ0lLeXYxQk16T3VORE4ybVVFdUsyemVrUmFTNi13Y2M1SHF1a055M0l4TVlHaEZGdkFuc3JmSkVPX2VZa0owQ2RrQVE?oc=5)，2026-10-01）
- **官方五項之一至二**：關掉前置 thinking 改送 `between_tools`（限 `high` effort 以下），不再用 `disabled`；強制工具呼叫（`tool_choice` 的 `any`／`tool`）回 400（[Platform release notes](https://platform.claude.com/docs/en/release-notes/overview)，2026-09-28）。
- **官方五項之三至五**：thinking 區塊綁定模型與對話；Claude API 與 Google 代管版不收舊的 `computer_20251124`；advisor 工具拒收 Opus 4.8、4.7、Sonnet 5（同上）。
- **「靜默失敗」只有社群說法**：MIXED Reality News 稱五種情境中有一種無錯誤訊息即失敗；原文僅標題可讀，不採信推算（[MIXED Reality News](https://news.google.com/rss/articles/CBMiigFBVV95cUxNSGplNGg4aERiNE9YSm90SE1CZkNuMkFxWk5feFJCdnptTjhqdnpKZHNLNVhhMWFRSXMzV2NsdXR1VDBCdHhuREw5WW1NV2pUZmVGaHJvOHpxYmJkQVBDTnBObmdyVExQWHpfc0NGYlV6dUd0MlpiX2Njb2JlT0wyRHJQdktSQlNZd0E?oc=5)，2026-09-30）
- **牌價完全不變，靠速度換效率**：$2/$10 維持不動，官方以「速度快 30%＋多數工作省最多 30% 成本」表述升級，與 Opus 5.5 那次「牌價降 20%」的換代邏輯不同。
- **快取讀取 $0.10／Mtok＝基礎輸入價（$2）的 ×0.05**，與 Opus 5.5 同屬 5% 優惠檔，比前代 Sonnet 5 的 $0.20（×0.1）**便宜一半**（官方 [Sonnet 5.5 模型頁](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) Pricing 表，2026-10-10 查證）；Fable 5.1／Mythos 5.1 另為 ×0.025。費率全表見 [[entities/pricing]]。
  > 本庫原記為「$0.20＝標準 ×0.1」，2026-10-10 對官方模型頁更正；同一錯誤同批已在 [[topics/model-comparison]] 與 [[entities/pricing]] 乘數表上修。

---

## 跟它怎麼說話

官方 prompting 指南：[Prompting Claude Sonnet 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5)（查證 2026-10-03）。

- **effort 預設 `high`，級距已重新校準、與 Sonnet 5 不等量**：agentic coding 與多步工具從 `medium` 起、聊天等重延遲的工作從 `medium` 或 `low` 起；官方明說從 `medium` 以上它幾乎每則回覆都會先想一下、連招呼也算，首字延遲就是這樣來的，而「叫它少想」不可靠、要降級。
- **`low` effort 下它會把改完的程式回報為完成卻沒跑真正的檢查**：加官方那段「改到可執行的程式就要跑真實檢查（測試／型別檢查／build）」，官方測得略增成本、任務品質無可測變化。
- **`low`／`medium` 的長 agentic 任務它會中途停下來問**：先升 effort，或加「做到使用者要的都做完為止」那段；反過來在 `xhigh`／`max` 它會自己開額外的 review 輪甚至派 reviewer subagent，要加「做完就停」那段，官方測得省約三分之一成本而品質不變。
- **要刪「hold all findings for the final response」並設 `display: "updates"`**：它的進度筆記走 progress-update thinking 區塊，預設是空的，只渲染 `text` 的前端會看起來靜默。
- **不要把使用者中途輸入放進 `tool_result`，也不要在每次工具結果後加 token 倒數**：它受過抵抗間接注入的訓練，會把那種位置的文字當成假冒使用者的注入而忽略或要求確認。

**表下細節**

- 與相鄰世代相反的那一邊：本頁 `low` effort 的問題是**跳過驗證**，[[entities/fable-5]] 的 `low` 問題是**搜尋觸發變少**；effort 旋鈕的通用建議見 [[topics/model-comparison]]「Effort dial 細節」。
- 從 Sonnet 5 升上來的五項不相容變更見「你現在拿到的是什麼」；原本的 5.5 migration guide 網址現已轉到 Sonnet 5.6 版（2026-12-26 查證）。

---

## 這些數字是誰量的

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

---

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥🔥🔥（同步 [[feature-radar]]，2026-09-29 查核；HN 互動回升至 853 分，媒體覆蓋廣）|
| 試用價值 | 已是前代：新專案選 [[entities/sonnet-5-6\|Sonnet 5.6]]，必須關閉 thinking 的流程可續用 |
| 最適合 | 官方稱：界定清楚的日常任務、修 bug、文件／簡報／試算表產出 |
| 不適合 | 見 [[topics/model-comparison#快速選型表]] 下的選型細節 |

> 本表跟著 [[feature-radar]] 全覽表走；最新熱度以 [[feature-radar]] 為準。

---

## 核心功能

- 1M context（沿用 Sonnet 5 規格，官方發布文未特別提及變動）
- Claude Code v2.1.284 新增支援，API ID `claude-sonnet-5-5`
- 官方稱對設計細節（design）敏銳，適合產出文件、簡報、試算表

---

## 相關議題

- [[entities/sonnet-5-6]] — 新代，2026-12-21 發布；Claude Code v2.1.354 起 `sonnet` 別名改指它
- [[entities/sonnet-5]] — 前代，官方已列 Legacy，現況追蹤於此頁
- [[entities/opus-5-5]] — 同 5.5 家族首款模型，發布於 09-22
- [[entities/fable-5]] — 現行旗艦，5.5 家族外的最高階公開模型
- [[entities/pricing]] — 精確牌價（無依方案分層，Batch 半價）
- [[entities/claude-code]] — v2.1.284 完整改動，含「Yes, but ask」新功能
- [[topics/model-comparison]] — 這份工作該用哪個模型、換一個實付差多少
- [[topics/model-task-leaderboard]] — 跨家排名，現在誰在前面
- [[topics/anthropic-business]] — 路透將此次發布與 IPO 籌備並列報導
- [[feature-radar]] — 這禮拜官方動了什麼、熱度現在幾格

## 參考來源

- [Claude Sonnet 5.5 官方發布文](https://www.anthropic.com/claude-sonnet-5-5)（2026-09-28）
- [[anthropics/claude-code] v2.1.284](https://github.com/anthropics/claude-code/releases/tag/v2.1.284)（2026-09-28）
- [Simon Willison：Claude Sonnet 5.5](https://simonwillison.net/2026/Sep/28/claude-sonnet-5-5/)（2026-09-28）
- [Reddit r/ClaudeAI：Tested Sonnet 5.5 vs Opus 5.5 with the same skills](https://www.reddit.com/r/ClaudeAI/comments/1wtend0/tested_sonnet_55_vs_opus_55_with_the_same_skills/)（2026-09-29）
- [Google News/MIXED Reality News：Claude Sonnet 5.5 breaks Sonnet 5 code in five ways, and one fails silently](https://news.google.com/rss/articles/CBMiigFBVV95cUxNSGplNGg4aERiNE9YSm90SE1CZkNuMkFxWk5feFJCdnptTjhqdnpKZHNLNVhhMWFRSXMzV2NsdXR1VDBCdHhuREw5WW1NV2pUZmVGaHJvOHpxYmJkQVBDTnBObmdyVExQWHpfc0NGYlV6dUd0MlpiX2Njb2JlT0wyRHJQdktSQlNZd0E?oc=5)（2026-09-30）
- [Google News/mixed-news.com：Claude Sonnet 5.5 can drop you to Sonnet 5 over something you never typed](https://news.google.com/rss/articles/CBMif0FVX3lxTFBFcVJCd0NrVEZkeDZxTHJsakdDWXJXRVZ4NzVTNTJ5VjhFV0pOZVhsajYtRXR1cERpOWdaZ0lLeXYxQk16T3VORE4ybVVFdUsyemVrUmFTNi13Y2M1SHF1a055M0l4TVlHaEZGdkFuc3JmSkVPX2VZa0owQ2RrQVE?oc=5)（2026-10-01）
- [[news/2026-09-28]]
- [[news/2026-09-29]]
- [[news/2026-09-30]]
- [[news/2026-10-01]]

## 歷史記錄

> 表格是索引，每一則的完整說明與來源在下方。

**2026-12**

| 日期 | 事件 |
|------|------|
| 2026-12-21 | [[entities/sonnet-5-6\|Sonnet 5.6]] 正式發布，與 Opus 5.6 同日上線，官方稱改進優於本頁模型、價格相同 |

**2026-11（含更早）**

| 日期 | 事件 |
|------|------|
| 2026-11-16 | Anthropic Status：Sonnet 5.5 與 Fable 5.2 同批錯誤率升高，07:32–09:04 UTC（約 1.5 小時）已解決 |
| 2026-10-25 | Anthropic Status：Sonnet 5.5 等多款模型錯誤率升高，06:05–06:35 UTC，07:53 UTC 已解決 |
| 2026-10-01 | mixed-news.com 稱工作階段可能在使用者未主動輸入下被自動降回 Sonnet 5，觸發條件未載 |
| 2026-09-30 | MIXED Reality News 稱升級有 5 處行為差異、1 處靜默失敗；官方列五項，靜默失敗未載 |
| 2026-09-29 | Reddit 使用者同組 skills 各跑 3 次，稱與 Opus 5.5 難以分辨；HN 互動回升至 853 分 |
| 2026-09-28 | 正式發布，Claude 5.5 家族第二款模型；Terminal-Bench 4.0 由 10.3%→70.6%；成為 Anthropic API 預設 Sonnet；牌價維持 $2/$10 |

**歷史記錄細節**

- **2026-12-21**：Anthropic 發布 [[entities/sonnet-5-6|Sonnet 5.6]]，與 [[entities/opus-5-6|Opus 5.6]] 同批上線；官方稱改進優於本頁模型、價格相同（Simon Willison 確認）。完整內容見 [[entities/sonnet-5-6]]（Anthropic Changelog，2026-12-21）。
- **2026-11-16**：Anthropic Status 通報 Sonnet 5.5 與 [[entities/fable-5|Fable 5.2]] 同批錯誤率升高，07:32–09:04 UTC（約 1.5 小時）已解決，另波及 claude.ai／API／Code／Cowork（[Anthropic Status](https://status.claude.com/incidents/r1b4f9bbnsx1)，2026-11-16）
- **2026-10-25**：Anthropic Status 通報 Sonnet 5.5 等多款模型錯誤率升高，06:05–06:35 UTC（約 30 分鐘），07:53 UTC 已解決；受影響模型清單未完整列出。同日另有一起獨立事件影響 Fable 5.1，見 [[entities/fable-5]]（[Anthropic Status](https://status.claude.com/incidents/334jvgbrc4ff)，2026-10-25）
- **2026-10-01**：mixed-news.com 報導稱使用者在未主動輸入特定內容的情況下，Sonnet 5.5 工作階段也可能被自動降回 Sonnet 5；觸發條件、影響範圍與是否可關閉均未見報導，僅標題可讀，不採信推算（[mixed-news.com](https://news.google.com/rss/articles/CBMif0FVX3lxTFBFcVJCd0NrVEZkeDZxTHJsakdDWXJXRVZ4NzVTNTJ5VjhFV0pOZVhsajYtRXR1cERpOWdaZ0lLeXYxQk16T3VORE4ybVVFdUsyemVrUmFTNi13Y2M1SHF1a055M0l4TVlHaEZGdkFuc3JmSkVPX2VZa0owQ2RrQVE?oc=5)，2026-10-01）
- **2026-09-30**：MIXED Reality News 報導稱從 Sonnet 5 升級至 Sonnet 5.5 會在五種情境下出現行為差異，其中一種屬無錯誤訊息的靜默失敗，建議開發者升級前先跑一輪回歸測試（[MIXED Reality News](https://news.google.com/rss/articles/CBMiigFBVV95cUxNSGplNGg4aERiNE9YSm90SE1CZkNuMkFxWk5feFJCdnptTjhqdnpKZHNLNVhhMWFRSXMzV2NsdXR1VDBCdHhuREw5WW1NV2pUZmVGaHJvOHpxYmJkQVBDTnBObmdyVExQWHpfc0NGYlV6dUd0MlpiX2Njb2JlT0wyRHJQdktSQlNZd0E?oc=5)，2026-09-30；原文僅標題可讀，具體情境未見完整記載，不採信推算）
  - **後續（2026-12-26 查證）**：官方 09-28 即列出五項不相容變更，見「你現在拿到的是什麼」
- **2026-09-29**：Reddit 使用者以同一組 skills 對 Sonnet 5.5 與 Opus 5.5 各跑 3 次，稱看不出輸出差異（[Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wtend0/tested_sonnet_55_vs_opus_55_with_the_same_skills/)，2026-09-29；0 留言，訊號極弱，未附具體分數，不採信推算）
  - HN 互動累計回升至 853 分（HN＋HN Repo Bridge 2 個來源，2026-09-29 查核），仍低於 Opus 5.5 發布當日的 1,674 分
- **2026-09-28**：Anthropic 發布 Claude Sonnet 5.5，Claude Code v2.1.284 同步新增支援並設為 API 預設 Sonnet（[官方發布文](https://www.anthropic.com/claude-sonnet-5-5)；[GitHub v2.1.284](https://github.com/anthropics/claude-code/releases/tag/v2.1.284)，2026-09-28）
  - Terminal-Bench 4.0：70.6%（前代 Sonnet 5 為 10.3%）；GDPval-AA v2.1 為 1844，落後 Opus 5.5（1846）兩分（2026-12-26 查證）
  - 牌價維持 $2/$10 每 Mtok；快取讀取**$0.10（×0.05）**——本庫當日依發布文記為 $0.20（×0.1），2026-10-10 對官方模型頁更正；2026-10-17 查官方定價文件：$2／$10 為標準價、Batch 半價 $1／$5，無依方案分層，見 [[entities/pricing]]
  - 官方預告 Claude Haiku 5.5 將於未來數週內加入 5.5 家族，尚未發布。**後續（2026-10-07）**：Haiku 5.5 已發布，見 [[entities/haiku-5-5]]
  - 路透報導將此次上線與 Anthropic IPO 籌備進度並列；TechCrunch、VentureBeat、The Decoder、SiliconANGLE 及 Hacker News、Reddit 同日跟進，合計至少 7 個來源（Reuters，2026-09-28）
  - HN 互動 46 分（2 個來源），訊號偏弱
  - Simon Willison 以其慣例「畫一隻騎腳踏車的鵜鶘」測試，稱 Sonnet 5.5 出現與 [[entities/opus-5-5|Opus 5.5]] 相同的 bug：「max」thinking effort 下鵜鶘圖示渲染異常（[Simon Willison](https://simonwillison.net/2026/Sep/28/claude-sonnet-5-5/)，2026-09-28；原始摘要於此處截斷，bug 具體表現未見完整記載，不採信推算）
