---
page: "entities/sonnet-5-6"
kind: "entity"
type: "model"
status: "active"
domain: "🤖 模型"
last_updated: "2026-12-31"
last_news_update: "2026-12-31"
status_main: "active"
days_since_news: 0
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 0
inbound_links: 26
attribution_count: 6
attribution_last: "2026-12-31"
top_source: "hacker-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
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
**最後更新：** 2026-12-31
**最後新聞更新：** 2026-12-31

> **The Verge：護欄也讓 Sonnet 5.6 的數學研究沒用**（2026-12-31）
> 數學家稱密碼學、數論護欄已讓部分研究無法用，Sonnet 5.6 與 Opus 5.6 同受影響，見 [[entities/sonnet-5-6#會擋你什麼]]。

---

## 現況

日常開發的新專案選 Sonnet 5.6，付費方案裡不用加價；流程裡有關掉 thinking 的，先改完設定再換，否則請求會回 400。

| 你會問 | 答案 |
|---|---|
| 會怎麼吃額度 | 付費方案內含，吃所有模型共用的週上限；官方沒公布倍率。API 輸入 $2／輸出 $10。見 [[#會怎麼吃額度]] |
| 拿到的是不是它 | 不一定：請求被安全分類器標記會換到 Sonnet 5 或 Sonnet 5.5，會通知你。見 [[#什麼時候作答的不是它]] |
| 怎麼確認與換回來 | Claude Code 打 `/status` 看、`/model` 換回；各款做法相同，見 [[topics/model-comparison#現在到底是哪個模型在跑]] |
| 會擋什麼正當工作 | 比 5.5 多擋密碼學與數學研究、雙重用途生物研究。見 [[#會擋你什麼]] |
| 有沒有變笨的回報 | 沒有：發布至今本站沒收到品質下降的回報（2026-12-23 查核）。見 [[#擅長與不擅長]] |
| 該不該用、給誰用 | 新專案用；給界定清楚的日常工作，如修 bug、資料分析。試用判定：⏳ 剛發布、資料不足（2026-12-22 判定）|
| 模型 ID 與升級會壞什麼 | `claude-sonnet-5-6`。四項：thinking 關不掉、改先前回合回 400、結構化輸出不保證符合 schema、thinking 摘要不再串流 |

Anthropic 於 2026-12-21 發布 Sonnet 5.6，與 [[entities/opus-5-6|Opus 5.6]] 同批上線，官方稱兩者改進幅度優於前代（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21 18:27 UTC）。官方模型頁的定位是「速度與智慧的最佳組合」，用於界定清楚的 coding、agent 與企業工作（2026-12-23 查證）。跨數十檔的 refactor 改用 [[entities/opus-5-6|Opus 5.6]]，延遲敏感的批量工作改用 [[entities/haiku-5-5|Haiku 5.5]]。

跟其他模型怎麼選見 [[topics/model-comparison]]，方案與乘數見 [[entities/pricing]]。

---

## 會怎麼吃額度

- **訂閱方案**：Pro 起的付費方案內含（方案頁寫 Pro 含旗艦 Fable 以外的全部模型，2026-11-02 查證）；Free 方案能不能用，本站未查到。
- **吃哪一份額度**：所有模型共用的 5 小時上限與週上限。官方沒有公布 Sonnet 相對 Opus 省幾倍，只寫用量取決於模型、對話長度與 effort（官方額度說明頁，2026-12-23 查證）。
- **API 牌價**：輸入 $2／輸出 $10（每百萬 token，沿用 5.5），快取讀取 $0.10，Batch 五折（官方 [Sonnet 5.6 模型頁](https://platform.claude.com/docs/en/models/sonnet-5-6/overview)，2026-12-23 查證）。
- **thinking 關不掉**：思考以輸出 token 計費，也算進訂閱用量。想少用只能把 effort 調低，API 預設是 `medium`。

各方案的上限怎麼算、額度用完會怎樣，見 [[topics/model-comparison#會怎麼吃額度]]；同一份工作換模型實付差多少，見 [[topics/model-comparison#同一份工作，換設定差多少]]。

---

## 你現在拿到的是什麼

### 什麼時候作答的不是它

你選了 Sonnet 5.6，下面幾種情況實際作答的會是別的模型（官方 [Claude Code 模型設定文件](https://code.claude.com/docs/en/model-config) 與說明中心〈[Why Claude switched models in your conversation with Sonnet models](https://support.claude.com/en/articles/17161993-why-claude-switched-models-in-your-conversation-with-sonnet-models)〉，2026-12-23 查證）。

| 情況 | 換成誰 | 看不看得出來 |
|---|---|---|
| 請求被判為攻擊性資安或 LLM 研發 | Sonnet 5 | 會通知，回覆標出作答的模型 |
| 請求被判為雙重用途生物或密碼分析 | Sonnet 5.5 | 同上 |
| 舊版 Claude Code 或雲端通路用 `sonnet` 別名 | 別名可能還指著較舊的 Sonnet | 打 `/status` 看得到 |

- **被換掉之後不會自己換回來**：Claude Code 的 session 與 claude.ai 的模型選單都會停在接手的模型，要自己選回 Sonnet 5.6。
- **`sonnet` 別名從哪一版起指 5.6**：Claude Code v2.1.354；更早的版本在 Bedrock、Claude Platform on AWS 等通路各指不同的舊版。
- **API 預設不會換**：被擋時回 HTTP 200、`stop_reason` 為 `refusal`，要不要改送別的模型由你的程式決定。

怎麼確認、怎麼關掉自動切換，全站只寫在 [[topics/model-comparison#現在到底是哪個模型在跑]]。

### 跟前一代差在哪

> 本表比的是 Sonnet 這一代（5.5 對 5.6），資料截至 2026-12-23。

| 這一格 | Sonnet 5.5（前代） | Sonnet 5.6（現行） |
|---|---|---|
| 現在誰是預設 | `sonnet` 別名的前一個目標（Claude Code v2.1.284 起）| `sonnet` 別名的目標（v2.1.354 起）；Foundry 與 CI 用 setup token 時的預設模型 |
| 牌價（輸入／輸出，每百萬 token）| $2 ／ $10 | $2 ／ $10（沿用前代）|
| 知識截止 | Jun 2026 | Oct 2026 |
| 會不會停掉 | 退役不早於 2027-09-28 | 退役不早於 2027-12-21 |
| 從舊代升上去會壞什麼 | —（基準世代）| **thinking 關不掉**，`between_tools` 回 400；編輯先前回合回 400；結構化輸出不保證符合 schema；thinking 摘要不再串流 |
| 官方推薦拿它做什麼 | 界定清楚的日常任務：修 bug、產出文件／簡報／試算表 | 修 bug、針對性的程式碼產生、資料分析、內容產出、看圖、agent 用工具 |
| 我的方案能不能用 | 官方原文僅提及 Anthropic API | 付費方案內含；Free 本站未查到 |

**出處**：現行欄的預設出自官方 [Claude Code 模型設定文件](https://code.claude.com/docs/en/model-config)，牌價、知識截止、退役日與推薦用途出自官方 [Sonnet 5.6 模型頁](https://platform.claude.com/docs/en/models/sonnet-5-6/overview)（皆 2026-12-23 查證）；破壞性變更的官方公告連結在下方逐項列出；前代欄的出處與查證日見 [[entities/sonnet-5-5#你現在拿到的是什麼]]。

### 升級前要改的事

- **thinking 無法關閉**（Sonnet 5.6 專屬）：把 `thinking.type` 設為 `between_tools` 的請求在 5.6 上會收到 400 錯誤，須改設為 `adaptive`，由 Claude 自行決定推理量。
  - thinking 以輸出 token 計費，想省費用可改用較低 effort 等級（[Claude Changelog](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)，2026-12-21）。
- **編輯先前的對話回合**：5.5 可用的這類請求，5.6 會回 400；對話中途改系統提示也一樣，要改用新訊息補指示（[官方提示指南](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6)，2026-12-25 查證）。
- **結構化輸出不保證符合 schema**（與 Opus 5.6 共用）：配不上時以 `schema_enforcement_failed` 結束，要補上這個分支處理（[Claude Changelog](https://claude.com/changelog/structured-outputs-v2)，2026-12-21）。
  - 失敗的回應照樣計費；丟掉整個回應再重送（[官方排錯文件](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting#schema-enforcement-failed)，2026-12-27 查證）。
- **thinking 摘要不再串流**（與 Opus 5.6 共用）：摘要改為整段一次送達（[Claude Changelog](https://claude.com/changelog/thinking-summaries-no-longer-stream)，2026-12-21）。後兩項的完整說明見 [[entities/opus-5-6#你現在拿到的是什麼]]。

### 不會壞、但行為變了

- **預設 effort 由 `high` 降為 `medium`**：沒寫 effort 的請求換過來會跟著降，見 [[#跟它怎麼說話]]。
- **時間估算變準**：與 Opus 5.6 共用，細節見 [[entities/opus-5-6#你現在拿到的是什麼]]。
- **規格**：context 1M、最大輸出 128K、延遲標為 Fast（官方模型頁，2026-12-23 查證）。

---

## 會擋你什麼

Sonnet 5.6 比 5.5 多了三道防護（官方說明中心 Sonnet 模型切換說明，2026-12-23 查證）：

- **密碼學與數學研究**：破解常用密碼的研究，以及不少密碼學與數論研究會被標記，改由 Sonnet 5.5 作答。
- **雙重用途生物研究**：病毒學、毒理學、分子設計這類請求改由 Sonnet 5.5 作答；5.5 遇到同類請求是直接拒絕。
- **有害圖像內容**：直接停止回覆，不換模型，改寫訊息後可重試。

發布當天日報收到的兩則誤擋回報都點名 Opus 5.6（[[news/2026-12-22]]），案例見 [[entities/opus-5-6#會擋你什麼]]。The Verge（2026-12-30）稱 Sonnet 5.6 與 Opus 5.6 同受密碼學與數論護欄影響，數學家稱部分研究已無法用；案例見 [[entities/opus-5-6#會擋你什麼]]。

哪些正當工作會被擋、被擋了怎麼辦，全站只寫在 [[topics/claude-research-use-restrictions]]。

---

## 擅長與不擅長

官方沒有給 Sonnet 5.6 專屬的基準表（2026-12-22 查證），目前沒有可據以判斷的量測。

- **官方說它擅長**：界定清楚的 coding、agent 與企業工作，典型用途是修 bug、針對性的程式碼產生、資料分析與內容產出（官方模型頁，2026-12-23 查證）。
- **不適合**：必須關閉 thinking 的流程（5.6 關不掉）；其餘尚無實測回報（2026-12-22 判定）。
- **第三方數字只有弱訊號**：單一來源的標題稱 Sonnet 5.6 在 Artificial Analysis Intelligence Index 的分數較前代提升，內文細節未載、0 互動，不當定論（Google News/OrcaRouter，2026-12-21）。
- **品質下降的回報**：沒有。發布兩天內本站日報沒有收到點名 Sonnet 5.6 變笨的回報（2026-12-23 查核）；前幾代的同類爭議見 [[topics/code-quality-decline]]。
- **關注度**：日報未見獨立的 Sonnet 5.6 互動量，報導都附隨 Opus 5.6（2026-12-22 判定）。

---

## 跟它怎麼說話

官方建議先原樣跑 Sonnet 5.5 的 prompt，只在看到下列行為時才加對應的提示；提示原文在官方頁（[Prompting Claude Sonnet 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6)，2026-12-25 查證，本節皆出自此頁）。

- **effort 預設降了一檔**：5.6 預設 `medium`，5.5 是 `high`，沒寫 effort 的請求換過來會跟著降。在意成本試 `low`，官方稱它通常仍優於 5.5；`max` 留到最後才試。
- **同一件事可能花更多 token**：它做得更徹底，官方在 Claude Code 預設檔位測得約貴 10%。
- **`max_tokens` 要留給 thinking**：`max` 可能把額度想完而回空答案，長程式任務在 `high`／`xhigh` 偶爾也會。
- **要它少想**：用 `low` 加官方的「最少思考」提示，官方測得 thinking token 減半以上；長邏輯題與嚴格格式的準確度可能下降。
  - 即使這樣，仍可能比關掉 thinking 的 5.5 慢；即時客服若嫌慢，官方說 5.5 或 Haiku 5.5 可能更合適。
- **改系統提示只在新對話改**：對話中途改會回 400，要補指示就用新訊息。

**看到這些行為，官方頁各有一段可加的提示**

- **問太多，或做了沒人要的改動**：兩種情形各有對應提示。
- **網路研究搜太久或太早停**：`max` 可能搜到 context 溢位，官方提示可減三成以上的呼叫。
- **做了一長串工具呼叫才開口**：要求它回報進度，輸出 token 約多 8%。
- **最終報告漏細節**：加提示後報告長 20–25%。
- **網頁編輯驗太久**：改成先發布再短檢查，等待時間中位數減約 40–50%，約一成要再發布一次；不適用試算表與合約。
- **computer use 在動作之間停頓**：官方有對應提示。
- **被打斷後重複做過的事**：要求它每次變更後先寫進記憶。
- **長任務壓縮後忘記檔案路徑**：用 compaction（beta）時，要求摘要逐字保留路徑；預設約記得八成，加了之後幾乎全記得。

官方頁另有對策的還有：呼叫已移除的工具、應使用者要求丟掉格式或人設規則、引用遺失、格式比預期少、`stop_reason: "refusal"` 的處理。前代的寫法見 [[entities/sonnet-5-5#跟它怎麼說話]]。

---

## 這一族的前幾代

| 世代 | 狀態 | 退役下限 |
|---|---|---|
| [[entities/sonnet-5-5\|Sonnet 5.5]] | 前代，仍可呼叫；官方模型頁標為 Legacy（2026-12-26 查證）| 不早於 2027-09-28 |
| [[entities/sonnet-5\|Sonnet 5]] | Legacy | 不早於 2027-06-30 |

Sonnet 4.6 沒有獨立頁，退役時程見 [[topics/model-comparison#升級與退役風險]]。

---

## 相關議題

- [[entities/sonnet-5-5]] — 前代
- [[entities/opus-5-6]] — 同日發布的 Opus 新代
- [[entities/fable-5]] — 現行旗艦
- [[topics/model-comparison]] — 這份工作該用哪個模型、現在是哪個模型在跑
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
- [官方文件：Claude Sonnet 5.6 模型頁](https://platform.claude.com/docs/en/models/sonnet-5-6/overview)、[Claude Code 模型設定](https://code.claude.com/docs/en/model-config)（2026-12-23 查證）
- [官方文件：Prompting Claude Sonnet 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6)（2026-12-25 查證）
- [[news/2026-12-22]]

## 歷史記錄

| 日期 | 事件 |
|------|------|
| 2026-12-21 | 正式發布，與 Opus 5.6 同日上線；價格與前代相同（Simon Willison 確認）；thinking 改為永遠開啟 |

**歷史記錄細節**

- **2026-12-21**：Anthropic 發布 Claude Sonnet 5.6，與 [[entities/opus-5-6|Opus 5.6]] 同批上線；官方發布文以 Opus 5.6 為主，Sonnet 5.6 專屬定位與基準表未載（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。
  - Simon Willison 確認價格與前代相同、能力升級（[simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/)，2026-12-22）。
  - 同日官方公告 thinking 在 Sonnet 5.6 無法關閉，細節見「你現在拿到的是什麼」（[Claude Changelog](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)，2026-12-21）。
