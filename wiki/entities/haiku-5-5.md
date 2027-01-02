---
page: "entities/haiku-5-5"
kind: "entity"
type: "model"
status: "active"
domain: "🤖 模型"
last_updated: "2026-12-26"
last_news_update: "2026-12-16"
status_main: "active"
days_since_news: 15
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 15
inbound_links: 16
attribution_count: 14
attribution_last: "2026-10-09"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Haiku 5.5

**類型：** model
**狀態：** active
**領域：** 🤖 模型
**別名：** claude-haiku-5-5
**首次出現：** 2026-10-08（本站收錄；官方發布日 2026-10-07）
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-16

> **牌價與 100K 分段已查實**（官方頁 2026-10-11 查證）
> prompt ≤100K 為 $0.10／$0.50，**>100K 為 $0.50／$2.50** 每 Mtok（[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)）；「降 75%」是平均值。

---

## 現況

高流量、要壓成本的工作選它，但 prompt 要壓在 10 萬 token 以內：超過就換成 5 倍的價格。

| 你會問 | 答案 |
|---|---|
| 會怎麼吃額度 | 付費方案內含，吃共用的週上限；官方沒公布倍率。API 輸入 $0.10／輸出 $0.50，prompt 過 100K 貴 5 倍。見 [[#會怎麼吃額度]] |
| 拿到的是不是它 | 直連 Anthropic 是；走 Bedrock、Foundry、Google Cloud 時 `haiku` 別名指的是 Haiku 4.5。見 [[#什麼時候作答的不是它]] |
| 怎麼確認與換回來 | Claude Code 打 `/status` 看、`/model` 換回；各款做法相同，見 [[topics/model-comparison#現在到底是哪個模型在跑]] |
| 會擋什麼正當工作 | 被安全分類器擋下就是拒絕，沒有別的模型接手，要自己在程式裡處理。見 [[#會擋你什麼]] |
| 有沒有變笨的回報 | 沒有：本站沒有收到點名 Haiku 5.5 品質下降的回報（2026-12-23 查核）|
| 該不該用、給誰用 | ⚡ 有條件推薦：給高流量、要壓成本的工作與編碼 subagent；prompt 在 100K 以內才是最低價 |
| 模型 ID 與升級會壞什麼 | `claude-haiku-5-5`。`budget_tokens` 由 effort 取代；thinking 預設開著並算進 `max_tokens`，舊設定會被截斷 |

多步驟深度推理改用 [[entities/sonnet-5-6|Sonnet 5.6]]。

2026-12-14 起，Claude Enterprise 的 Auto（beta）會依新對話第一則訊息在 Haiku、Sonnet、Opus 間自動選型，一律用各自最新版（[說明中心](https://support.claude.com/en/articles/18415222-model-router-in-unified-claude-beta)，2027-01-02 查證），見 [[entities/claude-code]]。12-07 的 Claude Code v2.1.339 起，Bedrock、Vertex、Foundry 的 `/model` 選單也列出 Haiku 5.5。

官方定價頁的選型建議是多數工作先用 Opus 5.6，再試較低 effort 或較便宜的 Sonnet 5.6、Haiku 5.5，並比較每件完成任務的成本（[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)，2026-12-26 查證）。

Anthropic 於 2026-10-07 發布 Haiku 5.5，是 Claude 5.5 家族第三款模型，取代 Haiku 4.5；官方定位為「目前最便宜、最快、最具能力的小型模型」（[官方發布文](https://www.anthropic.com/claude-haiku-5-5)，2026-10-07）。AWS、GitHub Copilot 同日上架（Reuters／VentureBeat，2026-10-07）。它仍是現行 Haiku（2026-12-26 查核）。

規格：1M context、128K 最大輸出、預設 effort `medium`、可靠知識截止 Jun 2026、退役不早於 2027-10-07（官方 [models overview](https://platform.claude.com/docs/en/about-claude/models/overview)，2026-12-23 複查）。

跟其他模型怎麼選見 [[topics/model-comparison]]，方案與乘數見 [[entities/pricing]]。

---

## 會怎麼吃額度

- **訂閱方案**：Pro 起的付費方案內含（方案頁寫 Pro 含旗艦 Fable 以外的全部模型，2026-11-02 查證）；Free 方案能不能用，本站未查到。
- **吃哪一份額度**：所有模型共用的 5 小時上限與週上限。官方沒有公布 Haiku 相對其他款省幾倍，額度說明頁也沒有提到 Haiku（2026-12-23 查證）。
- **在 Claude Code 裡**：直連 Anthropic 時每個方案都給 1M context；prompt 過 100K 每 token 就變貴（官方 [Claude Code 模型設定文件](https://code.claude.com/docs/en/model-config)，2026-12-23 查證）。

各方案的上限怎麼算、額度用完會怎樣，見 [[topics/model-comparison#會怎麼吃額度]]。

### 實付成本

- **牌價與分段**：≤100K 為 $0.10／$0.50，>100K 為 $0.50／$2.50（輸入、輸出皆 5 倍）；快取讀取 $0.01（≤100K）／$0.05（>100K）（[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)，官方頁 2026-10-11 查證）。費率細節的家是 [[entities/pricing]]。
- **對 Haiku 4.5 的差距**：Haiku 4.5 為 $1／$5；短 prompt 輸入降 90%，>100K 仍約減半（換算）。1M context 可用，但過 100K 就換價。
- **「75%」是平均，不是長 context**：官方稱「平均成本比 Haiku 4.5 低約 75%」（[發布文](https://www.anthropic.com/claude-haiku-5-5)，官方頁 2026-10-11 查證）；以長 prompt 為主的工作量，別套這個數字。官方 75% 與媒體 90% 的分母不同，怎麼拆見 [[topics/market-lessons#一課一課學]] 的「官方百分比和媒體百分比的分母可能不同」。
- **在 Claude Code 裡換不會自動發生**：內建 Explore 繼承主對話模型；要讓它用 Haiku，得在 `.claude/agents/` 自訂名為 `Explore`、`model: haiku` 的 agent 蓋掉；只設 `CLAUDE_CODE_SUBAGENT_MODEL` 不改 Explore（[subagent 文件](https://code.claude.com/docs/en/sub-agents)，官方頁 2026-10-11 查證）。

---

## 你現在拿到的是什麼

### 什麼時候作答的不是它

- **走雲端通路時 `haiku` 不是 5.5**：在 Bedrock、Foundry、Google Cloud 等通路，Claude Code 的 `haiku` 別名指到 Haiku 4.5；要用 5.5 得寫完整名稱 `claude-haiku-5-5` 或設 `ANTHROPIC_DEFAULT_HAIKU_MODEL`；v2.1.339 起也能在 `/model` 選單直接選。
- **直連 Anthropic**：`haiku` 自 Claude Code v2.1.293 起指 Haiku 5.5。
- **不會被安全分類器換成別款**：官方的接手模型表沒有 Haiku 5.5，被擋就是拒絕。

以上出自官方 [Claude Code 模型設定文件](https://code.claude.com/docs/en/model-config)（2026-12-23 查證）。怎麼確認現在是哪個模型在跑，全站只寫在 [[topics/model-comparison#現在到底是哪個模型在跑]]。

### 跟前一代差在哪

> 本表比的是 Haiku 這一代（4.5 對 5.5）。Haiku 4.5 沒有獨立頁，前代的數字就記在本表。資料截至 **2026-12-26**（官方 [Haiku 5.5 模型頁](https://platform.claude.com/docs/en/models/haiku-5-5/overview)與定價頁逐列重查：狀態 `Active (latest)`、牌價、知識截止 Jun 2026、退役不早於 2027-10-07、預設 effort `medium`、1M／128K 皆與本表一致）。

| 這一格 | Haiku 4.5（前代） | Haiku 5.5（現行） |
|---|---|---|
| 現在誰是預設 | 輕量 worker，退役下限 2026-10-15 | 現行 Haiku，官方狀態 `Active (latest)`；`haiku` 別名自 v2.1.293 起指向它，是否為各方案預設 worker 官方沒有公布 |
| 牌價（輸入／輸出，每百萬 token）| $1 ／ $5（官方確認，2026-08-20 查證） | **$0.10 ／ $0.50**（prompt ≤100K）；>100K 為 $0.50 ／ $2.50 |
| 知識截止 | 原文未提及 | Jun 2026（官方 models overview，2026-10-10 查證）|
| 會不會停掉 | 退役下限 2026-10-15（非確定停用日） | 退役不早於 2027-10-07（官方 models overview，2026-10-10 查證）|
| 從舊代升上去會壞什麼 | —（基準世代）| 官方發布文未載破壞性變更（2026-10-07 查證）；設定面的差異見「跟它怎麼說話」|
| 官方推薦拿它做什麼 | real-time applications／sub-agent tasks | 高流量、延遲敏感的分類、路由、抽取與 subagent 工作（官方模型頁原文，2026-12-26 查證）；成本敏感的摘要、壓縮、DB 查詢 |
| 我的方案能不能用 | 全方案可用 | 官方原文僅提及 Anthropic 一般發布；Pro／Max／Team／Enterprise 是否同步未載 |

**出處**：牌價出自官方[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)（2026-10-11 查證）；定位與方案出自[官方發布文](https://www.anthropic.com/claude-haiku-5-5)（2026-10-07 查證）；Haiku 4.5 的退役下限出自官方 models overview（2026-10-03 查證）。

- **Context 上限 1M**：與 Haiku 4.5 的 200K 不同（官方 [models overview](https://platform.claude.com/docs/en/about-claude/models/overview)，2026-10-10 查證）。
- **寫死 `claude-haiku-4-5` 的 agent 要改**：Haiku 4.5 的退役下限已過，改用本模型。
- **Priority Tier**：MIXED Reality News 標題稱 Haiku 5.5 未隨附 Priority Tier（2026-10-07，單一來源，內文細節未載）；倚賴 Priority Tier 的流程升級前先向官方確認。

---

## 會擋你什麼

Haiku 5.5 被安全分類器擋下時會回 `stop_reason: "refusal"`，而且沒有伺服器端改派到其他模型這一層，要自己在 client 端處理（官方 [Prompting Claude Haiku 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5)，2026-10-17 查證）。

哪些正當工作會被擋、被擋了怎麼辦，全站只寫在 [[topics/claude-research-use-restrictions]]。

---

## 擅長與不擅長

- **官方說它擅長**：高流量、成本敏感的工作（摘要、壓縮、資料庫查詢、分類），以及當 Opus／Sonnet 編碼任務的 subagent；官方也稱它是迄今最快的模型，適合即時客服、瀏覽器操作等延遲敏感場景（[官方發布文](https://www.anthropic.com/claude-haiku-5-5)，2026-10-07）。
- **抵抗隱藏指令注入比前代強很多**：官方 Transparency Hub 載 15 次內攻擊得手率由 Haiku 4.5 的 83.2% 降至 7.1%，GUI 電腦操作仍最弱（24.4%）（2026-10-24 查證）；安全框架見 [[topics/ai-agent-safety]]。
- **不適合**：多步驟深度推理（改 Sonnet 5.6）；以長 prompt 為主的工作（過 100K 就換價）。判準見 [[topics/model-comparison#快速選型表]] 下的選型細節。
- **成本讀數可能失真（弱訊號）**：一名使用者稱 Claude Code 2.1.289 以 Opus 費率計算 Haiku 5.5，讀數高達實際 17 倍；僅此一則使用者回報，官方沒有說明，也沒有後續報導（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1x3amrp/psa_claude_code_21289s_cost_readout_prices_haiku/)，2026-10-11）。
- **品質下降的回報**：沒有。本站日報沒有收到點名 Haiku 5.5 變笨的回報（2026-12-26 查核）；前幾代 Opus 的同類爭議見 [[topics/code-quality-decline]]。
- **關注度**：發布時 Hacker News 等 3 個來源合計 1,005 分（2026-10-08 查核）；之後沒有帶測試方法的社群實測。

---

## 跟它怎麼說話

官方 prompting 指南：[Prompting Claude Haiku 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5)（查證 2026-10-17）。

- **effort 預設 `medium`，取代 Haiku 4.5 的 `budget_tokens`，thinking 預設開著並算進 `max_tokens`**：沿用 4.5 那套、沒留 thinking 空間的 `max_tokens` 會把回覆截斷。
  - 要少想就降 effort，官方明說在提示裡叫它「直接回答」擋不住；`thinking: {"type": "disabled"}` 只有 `low`／`medium`／`high` 吃，`xhigh`／`max` 送出會回 400。
- **給它搜尋工具就要一起給今天的日期**：系統提示或工具描述寫入 `The current date is {{current_date}}.`。
  - `low` effort 或長系統提示下它仍會漏搜，官方補丁是在日期後接一段「你的訓練資料截止在今天之前……先搜再答」，對本來不需搜尋的題目只多搜 0–3%。
  - 反過來，「不管多有把握都要搜」這種全域指令官方實測會讓一半不需搜尋的題目也去搜、答對率沒變，要刪。
- **thinking 關掉又要 structured outputs 的 JSON 時，它會跳過該呼叫的工具**：改用 adaptive thinking（省略 `thinking` 欄）最省事；非關不可就加一句「JSON 格式只適用最終答案，需要工具先呼叫、呼叫前不要寫字」。
- **長 coding agent 系統提示在 `low` effort 會提早收手把任務丟回來**：加官方那段「做完使用者要的才停、不自行加功能」可壓下來；只把 effort 從 `low` 升到 `medium` 也能減半，代價是每次嘗試的 output token 翻倍。
- **`low`／`medium` effort 下它會把改完的程式回報成完工卻沒跑檢查**：補一段「可執行／可建置／可型別檢查的改動，回報前要跑一次真的會動到該改動的檢查」，官方測試加了之後查核率與表現都上升、token 變多。

**表下細節**

- 與相鄰世代相反的那一邊：[[entities/opus-5-5]] 要**刪**系統提示裡的「think carefully」，本頁反而要**加**催搜與驗證那兩段——同一句話在兩代是相反的藥。effort 旋鈕的通用建議見 [[topics/model-comparison]]「Effort dial 細節」。
- 本節只寫措辭面；從 Haiku 4.5 升上來的 API 破壞性變更走官方 [migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)。
- 三項部署面注意事項不佔正文句：使用者中途插話不可塞進 `tool_result`（會被當成注入而忽略）；chatbot 要加「使用者爭辯或反覆要求時仍守系統提示」那段；安全分類器會回 `stop_reason: "refusal"`，本模型無 server-side fallback，要自己在 client 處理。

---

## 相關議題

- [[topics/model-comparison]] — 這份工作該用哪個模型、選型細節
- [[topics/model-task-leaderboard]] — 同一類任務跨家目前誰領先（Claude 家內選型看上一列，跨家看這頁）
- [[entities/sonnet-5-6]]、[[entities/opus-5-6]] — 現行的上兩階；它當 subagent 時的主模型
- [[entities/sonnet-5-5]] — 同批官方砍半快取讀取價的模型
- [[topics/claude-research-use-restrictions]] — 哪些正當工作會被擋、怎麼解
- [[entities/pricing]] — 精確牌價與分層費率
- [[topics/ai-agent-safety]] — Help Net Security 等 3 家媒體稱其抵抗隱藏指令注入能力比前代提升，安全框架細節見該頁
- [[topics/anthropic-business]] — Reuters 將此次發布放進「IPO 前擴充產品線」敘事
- [[feature-radar]] — 這禮拜官方動了什麼、熱度現在幾格

## 參考來源

- [Claude Haiku 5.5 官方發布文](https://www.anthropic.com/claude-haiku-5-5)（2026-10-07）
- [Claude Help Center Release Notes](https://support.claude.com/en/articles/12138966-release-notes)（內容變動偵測，含「Claude Haiku 5.5 launch」段，2026-10-08 查核）
- [Google News/VentureBeat：Anthropic launches Claude Haiku 5.5 with 90% API price reduction, matching GPT-6 Luna](https://news.google.com/rss/articles/CBMiugFBVV95cUxNOTFMTVFQOTJ2SmdCSGdjR2Z4Q2ZYMF9ncldZM3NUNTlEWUVOUERVUVVpdHdfQno4c3F3aWJ1WnIybnpYNGxnMmk5d3FCaUlkdkhCeHpPMENmRG81MEpBcGx5Y1kxY25GY3oxb3gzNGk1bDdOS0JwMkxFZ1hkUFI2M21GMWowTzc4VVJaLUNaajc5MGJrMTdtcXNJem93Q2lpSGFvYXJCbEFwN2hMTnY4bzcxdEswa29DWFE?oc=5)（2026-10-07）
- [Google News/Reuters：Anthropic launches third Claude 5.5 model, expanding AI lineup before planned IPO](https://news.google.com/rss/articles/CBMiwgFBVV95cUxPbENadk1Lcm1iLUZOd0hYSmRZLWJHLTd0YjAwTExuMVozWW9McllnVWJuTHdPY3ZfRWJwVGdzMmpVaHhvODVVMkFMd0U0ejdyRjQxcEJMVzRqcTJqbWVaLXI5QnM1ckRSYmZVYjlBR2NqRTZaaW42QjFZMC00ZmxKOF9Fal9EODV2dEZnb1BPUDBlSFJrRDVtWkNLTWhacE04b3dyemlvckZTR3JmR0xONmxGb19hNU1tWFJMcVlJajNYUQ?oc=5)（2026-10-07）
- [Google News/Help Net Security：Anthropic's new budget model gets much better at ignoring hidden commands](https://news.google.com/rss/articles/CBMiekFVX3lxTE5aQlFGYTQwWEp6TkhTZnc2Q2hEQ2MyZGV6RkJNTWNwenVqYUxROVhtTjU5LXpxRXplYnlkZEFfbzllQldCQnZOWUJjS1ZEWDZSRTQyQzh3Q3F6VWw5MGY1anpCQWcxVm44QS1JUEVqYkdmdWZpeF8zREJB?oc=5)（2026-10-08）
- [Google News/MarkTechPost：Anthropic Releases Claude Haiku 5.5: A Small Model With 1M Context Priced at $0.10 per Million Input Tokens](https://news.google.com/rss/articles/CBMi3wFBVV95cUxNQ004TDgwUFlDTU9VcE12Rl9IZDRVR0VNREdxdWQ0dTNnRlpQbmNVa25uZGhDN2FNTklfVENRZFN6cmpFWU1jdEwtV2VMcDV2Y2lCMDFLbXQwSThrRHRQaTdjZDEzQm03Rnhhc1BybEt2VEVUT0t2UUZmZ1MyMEVEX09ZV01UMXhxNFVldnBacWlGd3ZwUXlRaklsb0ttNlFnRm9zbExWM0Z5Qld4TnV2OHduaDZ4NWVsR3VONDZ0eDhXT25MejRuQk1oTF84RVItT0JvOTlHazhBdFlUeGRz)（2026-10-07）
- [Google News/MIXED Reality News：Claude Haiku 5.5 replaces Haiku 4.5, but Priority Tier does not come with it](https://news.google.com/rss/articles/CBMihwFBVV95cUxOZ005N19yTVQzUzA1dVlocUJVaEczR0Vwb05tMlZHNVRKakVQN0lBVGplZG5od1gtU014dmVuWG4tMjFHeUZYYlQ2bDg5QWJfSUdEdURsV1pPR2RlTUFWemVicnlldzhUbkxuazhPa3FnMkJnNzYxUXhUSnUzS3JMVFFEYWU1QXM?oc=5)（2026-10-08）
- [Google News/shattered.io：Claude Haiku 5.5: Anthropic Cuts API Costs 75%](https://news.google.com/rss/articles/CBMid0FVX3lxTE9Xdk8tc0NrZDY2LWdtbVhkZEg4SEJBYk9NZEozSFZsV3RJZXBBZjRzRnVlVlVVR2VWRDNMa3lxRUhEZGVJOGg0c3ZKMWZ6cXNSUlJhVi1GV1lVa3ZmcjVZbUhic0g4ZkFnUWNYMzlnMERzeEpPUm84?oc=5)（2026-10-07）
- [Google News/tech-insider.org：Claude Haiku 5.5 Slashes Price 75% to $0.10/M](https://news.google.com/rss/articles/CBMidkFVX3lxTE9SZEdHdzY1TDBveFYtWmI1WFA5MEZLaWtONVNIV0txTE1xOEwzZUF2T013WG1hc0ctSjRjM3ZoeV9zZDdKVXNTejdPeDVTLV84VHliVmM0VDFHMGR1ZkhKeUtPUWppTGtrZm9rRmpBdFBpdkVYLWc?oc=5)（2026-10-07）
- [dev.to／bobbyhalljr：Claude Haiku 5.5 Is Cheap Until 100k Tokens](https://dev.to/bobbyhalljr/claude-haiku-55-is-cheap-until-100k-tokens-build-a-tiny-price-gate-in-typescript-3k4)（2026-10-08）
- [[news/2026-10-08]]
- [[news/2026-10-09]]
- [[news/2026-10-11]]
- [[news/2026-12-08]]
- [[news/2026-12-11]]
- [[news/2026-12-16]]

## 歷史記錄

> 表格是索引，每一則的完整說明與來源在下方。

| 日期 | 事件 |
|------|------|
| 2026-12-16 | dev.to 拆解 Auto 路由器的成本算法；Auto 於 12-14 上線（Enterprise beta），候選含本模型 |
| 2026-12-11 | 官方定價文件改寫選型建議，改為多數工作先用 Opus，再試較低 effort 或較便宜的模型 |
| 2026-12-07 | Claude Code v2.1.339 把 Haiku 5.5 加進 Bedrock、Vertex、Foundry 的 `/model` 選單 |
| 2026-11-25 | 多款模型錯誤率升高，含本模型，05:32 UTC 解決 |
| 2026-11-24 | 本模型錯誤率升高 18 分鐘後修復 |
| 2026-10-24 | 本模型等錯誤率短暫升高，00:11 UTC 前解決 |
| 2026-10-15 | 官方選舉防護報告：Opus／Sonnet／Haiku 5.5 政治中立性評測得分 99% |
| 2026-10-11 | 單一使用者稱 Claude Code 2.1.289 成本讀數以 Opus 費率計算本模型（弱訊號） |
| 2026-10-09 | dev.to 稱逾 10 萬 token 轉為較高定價；2026-10-11 經官方定價頁證實（>100K 為 $0.50／$2.50） |
| 2026-10-08 | Help Net Security 等 3 家媒體稱抵抗隱藏指令注入能力比前代提升（僅標題可讀）；精確牌價與 1M context 聲稱口徑不一，已於 2026-10-11 查實 |
| 2026-10-07 | 正式發布，Claude 5.5 家族第三款模型；官方稱成本比 Haiku 4.5 降約 75%；AWS、GitHub Copilot 同日上架；Reuters 將發布放進 IPO 前產品線擴張敘事 |

**歷史記錄細節**

- **2026-12-16**：[dev.to 文](https://dev.to/paullovelace/claude-auto-picks-haiku-sonnet-or-opus-for-you-the-cost-math-and-the-limits-it-overrides-ef6)稱 Auto 只讀第一則訊息前 2,000 字元選型；是否省錢見 [[entities/pricing]]。
- **2026-12-11**：定價文件的選型建議改為先用 Opus（當日版本寫 Opus 5.5）。現行版寫 Opus 5.6，並點名 Haiku 5.5 為較低成本選項（[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)，2026-12-26 查證）。
- **2026-12-07**：[v2.1.339](https://github.com/anthropics/claude-code/releases/tag/v2.1.339) 把 Haiku 5.5 加入三個雲端通路的 `/model` 選單。
- **2026-11-25**：Fable 5.2、Opus 5.5、Sonnet 5.5、Haiku 5.5 等錯誤率升高，05:32 UTC 標記解決（Anthropic Status）。
- **2026-11-24**：17:09–17:27 UTC 錯誤率升高，已修復（[Anthropic Status](https://status.claude.com/incidents/fbvlx4wx4zx5)）。
- **2026-10-24**：Fable 5.1／Sonnet 5.5／Haiku 5.5 錯誤率升高，00:11 UTC 前解決（[Anthropic Status](https://status.claude.com/incidents/h101vcmhnfky)）。
- **2026-10-15**：政治中立性評測的完整背景見官方[期中選舉防護報告](https://www.anthropic.com/news/2026-us-midterms)。
- **2026-10-11**：成本讀數回報的內容見〈擅長與不擅長〉。
- **2026-10-09**：[dev.to 社群文](https://dev.to/bobbyhalljr/claude-haiku-55-is-cheap-until-100k-tokens-build-a-tiny-price-gate-in-typescript-3k4)（10/08 21:40 UTC）稱 Haiku 5.5 逾 10 萬 token 的 prompt 轉為較高定價，2026-10-11 查官方定價頁證實（見〈實付成本〉）。
- **2026-10-08**：Help Net Security 等報導 Haiku 5.5 抵抗隱藏指令注入的防禦力比前代顯著提升；官方 Transparency Hub（10-24 查證）：15 次內攻擊得手率由 Haiku 4.5 的 83.2% 降至 7.1%，GUI 電腦操作仍最弱（24.4%）。完整安全框架分析見 [[topics/ai-agent-safety]]。
  - 牌價與分段已查實（官方頁 2026-10-11，[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)）：≤100K 為 $0.10／$0.50，>100K 為 $0.50／$2.50；1M context 屬 [models overview](https://platform.claude.com/docs/en/about-claude/models/overview)。
    - 先前口徑不一的原因：官方「降 75%」是平均成本；3 家標題的 $0.10 是 ≤100K 輸入價；VentureBeat 的「90%」與輸入價相對 Haiku 4.5 的降幅相符（推論）。
  - VentureBeat 稱定價已與 GPT-6 Luna 看齊，屬跨家比較，本頁不展開，相關快照見 [[topics/competitor-landscape]]；精確牌價更新見 [[entities/pricing]]。
- **2026-10-07**：Anthropic 發布 Claude Haiku 5.5（[官方發布文](https://www.anthropic.com/claude-haiku-5-5)，2026-10-07）。
  - 官方定位：最便宜、最快、最具能力的小型模型，面向高流量成本敏感任務（摘要、壓縮、DB 查詢、分類），與 Opus 5.5／Sonnet 5.5 搭配作編碼 subagent；平均執行成本比 Haiku 4.5 降約 75%
  - 同批官方將 Sonnet 5.5 快取讀取價砍半，屬 Sonnet 定價事件，細節見 [[entities/sonnet-5-5]]、[[entities/pricing]]
  - AWS、GitHub Copilot 同日同步上架（[AWS 官方文章](https://news.google.com/rss/articles/CBMiigFBVV95cUxOQkU2SklzNGNKdXpOWUpkMFJhVEZvbGpLWlpUeDIzakxtcE1HbVRFeGp5N3FDNXlRd21BWWwzd19Na3RadEpaVk9wY3luT3lBc2tQdk9EcVkwNEZ1RTZJeUlpaDlVaG42MWx6U2h2RERsWXA0RTk3eXlTUC1EVzNFQ25EVjBLQUlrYVE?oc=5)，2026-10-07）
  - Reuters 將此次發布放進「Anthropic 第三款 5.5 系列模型、IPO 前擴充產品線」敘事，屬商業脈絡，見 [[topics/anthropic-business]]（[Google News/Reuters](https://news.google.com/rss/articles/CBMiwgFBVV95cUxPbENadk1Lcm1iLUZOd0hYSmRZLWJHLTd0YjAwTExuMVozWW9McllnVWJuTHdPY3ZfRWJwVGdzMmpVaHhvODVVMkFMd0U0ejdyRjQxcEJMVzRqcTJqbWVaLXI5QnM1ckRSYmZVYjlBR2NqRTZaaW42QjFZMC00ZmxKOF9Fal9EODV2dEZnb1BPUDBlSFJrRDVtWkNLTWhacE04b3dyemlvckZTR3JmR0xONmxGb19hNU1tWFJMcVlJajNYUQ?oc=5)，2026-10-07）
  - HN 互動合計 1,005 分（Hacker News＋Blog／Simon Willison＋HN Repo Bridge 3 個來源，2026-10-07），互動量高
  - Mezha 標題稱其效能超越 GPT-6 Luna（僅標題可讀，跨家比較不採信推算）
