---
page: "topics/model-comparison"
kind: "topic"
status: "ongoing"
domain: "🤖 模型"
last_updated: "2026-12-23"
last_news_update: "2026-12-22"
status_main: "ongoing"
days_since_news: 1
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 1
inbound_links: 68
attribution_count: 33
attribution_last: "2026-12-22"
top_source: "reddit"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude 模型選型對照

**狀態：** ongoing
**領域：** 🤖 模型
**開始日期：** 2026-07-02
**最後更新：** 2026-12-23
**最後新聞更新：** 2026-12-22

> **Opus 5.6／Sonnet 5.6 發布**（2026-12-22）
> 新採用選 5.6，牌價沿用 5.5（Opus $4/$20、Sonnet $2/$10）。5.6 有四項破壞性變更，升級前先看「升級與退役風險」。

---

## 摘要

**現行公開陣容：Fable 5.2 > Opus 5.6 > Sonnet 5.6 > Haiku 5.5。** Opus 5.6／Sonnet 5.6 於 2026-12-21 發布，官方稱改進優於前代、API 價格相同；前代 [[entities/opus-5-5|Opus 5.5]]／[[entities/sonnet-5-5|Sonnet 5.5]] 仍可呼叫，是否改列 Legacy 官方未載（2026-12-22 查證）。本頁只回答「**我這份工作該用哪個 Claude 模型、換一個實付差多少**」；各模型的爭議、歷史與已知問題在各自的頁面，定價細節在 [[entities/pricing]]。

跨家「誰強」不在本頁作答——最近一次帶數字的跨家對照查證於 2026-12-20，結論是**沒有單一答案**（GPT-6.3 Astra 的綜合指數比 Fable 5.2 低 1 分，每任務花費約四分之一）；數字見 [[topics/model-task-leaderboard#綜合指數與頭對頭]]，各榜每週排名見 [[topics/model-task-leaderboard#本週快照]]，對帳單的意義見 [[topics/competitor-landscape#硬答案]]。

## 快速選型表

| 模型 | API model ID | 一句定位 | 牌價（$/Mtok 輸入／輸出）· Context | 最適合 |
|------|------|---------|------------------------------|--------|
| [[entities/fable-5\|Fable 5.2]] | `claude-fable-5-2` | 旗艦 | $8 / $40 · 1M | 跨多天的長期 agent 工作、深度推理、漏洞分析 |
| [[entities/opus-5-6\|Opus 5.6]] | `claude-opus-5-6` | 次旗艦 | $4 / $20（沿用 5.5）· Context 發布公告未載 | 數小時無人盯著的任務、跨數十檔 refactor、追查故障根因 |
| [[entities/sonnet-5-6\|Sonnet 5.6]] | `claude-sonnet-5-6` | 日常主力 | $2 / $10（沿用 5.5）· Context 發布公告未載 | 界定清楚的日常開發、修 bug、文件／簡報／試算表產出 |
| [[entities/haiku-5-5\|Haiku 5.5]] | `claude-haiku-5-5` | 輕量 worker | $0.10 / $0.50（prompt >100K 為 $0.50 / $2.50）· 1M | 高流量分類、摘要、DB 查詢；subagent；延遲敏感的即時互動 |

**不進表的選項：** 前代 Opus 5.5／Sonnet 5.5 仍可呼叫，只建議還沒跑完 5.6 回歸的既有流程續用；Sonnet 4.6、Opus 5／4.8／4.7、Sonnet 5、Fable 5.0／5.1、Haiku 4.5 皆已被取代，新專案不選；Mythos 5.2 僅限授權機構。各自的理由與「不適合」判準見下方選型細節。

### 選型細節

- **Fable 5.2**：2026-11-09 取代 5.1，牌價與快取讀取 $0.20 見 [[entities/fable-5#你現在拿到的是什麼]]。不適合日常短任務（改 Sonnet 5.6）；前沿 LLM 開發類請求會被轉給舊模型作答。
  - 官方 [Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)：多數工作從 Opus 起手，`xhigh`／`max` effort 仍不足的艱難推理或長時程 agent 工作再升 Fable 5.2（2026-11-14 查證，5.6 發布前的版本）。
- **Opus 5.6**：官方稱可長時間少監督處理複雜工作，價格與前代相同（[Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。不適合日常規模開發（改 Sonnet 5.6）；零資料保留帳號先確認資格，見 [[entities/opus-5-6]]。
- **Sonnet 5.6**：官方發布文以 Opus 5.6 為主，Sonnet 5.6 的專屬定位未載，沿用前代「界定清楚的日常任務」。不適合跨數十檔 refactor（改 Opus 5.6）或延遲敏感批量（改 Haiku 5.5）；thinking 關不掉，見 [[entities/sonnet-5-6]]。
- **Haiku 5.5**：官方定位最便宜、最快的小型模型，1M context、128K 輸出（官方 models overview，2026-10-10 查證）。不適合多步驟深度推理（改 Sonnet 5.6）；prompt 超過 100K 即換價，見 [[entities/haiku-5-5#實付成本]]。
- **Opus 5.5／Sonnet 5.5（前代）**：$4 / $20 與 $2 / $10，退役分別不早於 2027-09-22、2027-09-28；Legacy 與否官方未載（2026-12-22 查證）。見 [[entities/opus-5-5]]、[[entities/sonnet-5-5]]。
- **Sonnet 4.6**：$3 / $15、1M context，牌價高於 Sonnet 5.6；2026-12-08 起移出 chat／Cowork 選單，API 最早 2027-02-17 退役（[棄用頁](https://platform.claude.com/docs/en/about-claude/model-deprecations.md)，2026-12-12 查證）。新專案不選。
- **更早的世代**：[[entities/opus-5|Opus 5]]、[[entities/opus-4-8|Opus 4.8]]、[[entities/opus-4-7|Opus 4.7]]、[[entities/sonnet-5|Sonnet 5]]、Fable 5.0／5.1、Haiku 4.5 只適合尚未遷移的既有流程，退役時程見各頁。
  - Haiku 4.5 沒有獨立頁：官方載明退役不早於 2026-10-15（2026-10-03 查證），寫死 `claude-haiku-4-5` 的 agent 要改用 Haiku 5.5，見 [[entities/haiku-5-5]]。
- **Mythos 5.2**：與 Fable 5.2 同一模型的無護欄版，僅供信任機構做安全研究；一般使用者取不到，公開陣容的資安首選是 Fable 5.2。見 [[entities/mythos]]。

## 情境推薦

| 你的情境 | 建議 | 依據 |
|---------|------|------|
| Claude Code 日常開發 | **Sonnet 5.6** | 官方稱改進優於前代、牌價不變（$2 / $10） |
| 數小時無人盯著的大型任務 | **Opus 5.6** | 官方舉例：稽核大型程式碼庫、追查故障根因 |
| 跨多天的複雜 agent 任務 | **Fable 5.2** | 官方選型指引：Opus 開到最高 effort 仍不足時再升；牌價是 Opus 的 2 倍 |
| 資安審查／漏洞分析 | **Fable 5.2**，次選 **Opus 5.6** | 兩者都有防護誤擋的回報，合法稽核也可能被拒，見細節 |
| 需要壓成本的批量任務 | **Haiku 5.5**；要協調時由 **Sonnet 5.6** 分配任務 | prompt 壓在 100K 內才是 $0.10 / $0.50，超過貴 5 倍 |
| 生產環境求穩 | 新部署選 **Sonnet 5.6**／**Opus 5.6** 並先跑回歸；已上線的流程暫留現用模型 | 5.6 上線才一天，且有四項破壞性變更 |

### 情境推薦細節

- **Claude Code 日常開發**：官方稱 Sonnet 5.6 改進優於 Sonnet 5.5、價格相同（[Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）；Simon Willison 實測確認能力升級、價格不變（2026-12-22）。
- **數小時無人盯著的大型任務**：官方定位 Opus 5.6 可長時間少監督處理複雜工作；本代未見「再降價」宣稱，與 Opus 5.5 當時牌價降 20% 的換代不同，見 [[entities/opus-5-6]]。
- **跨多天的複雜 agent 任務**：官方選型指引把 Fable 5.2 列為「最高可用能力」（2026-11-14 查證）；5.6 發布後該指引是否改寫，發布公告未載。
- **資安審查／漏洞分析**：Fable 會把攻擊性資安請求轉給舊模型作答並通知你；Opus 5.6 上市首日也有合法稽核被拒的回報。兩者會擋什麼、怎麼解見 [[topics/claude-research-use-restrictions]]，各模型的差異見 [[entities/fable-5#會擋你什麼]]、[[entities/opus-5-6#會擋你什麼]]。
- **需要壓成本的批量任務**：Haiku 5.5 官方定位為高流量成本敏感任務與編碼 subagent（[發布文](https://www.anthropic.com/claude-haiku-5-5)，2026-10-07）；與 Sonnet 5.6 搭配尚無社群實測。
- **生產環境求穩**：四項變更是零資料保留帳號回錯誤、thinking 關不掉、結構化輸出不保證符合 schema、thinking 摘要不再串流，逐項見下方「升級與退役風險」。
- **不想手動選模型（Enterprise）**：管理員可在 Organization settings > Models 開啟 Auto 模型路由（beta），依首則訊息挑模型與 effort，成員仍可改選（[changelog](https://claude.com/changelog/auto-model-router-beta)，2026-12-14）。
  - 只作用於整合後的 Claude 體驗，原文未提 Claude Code；按所選模型標準價計費，是否納入 5.6 官方未載。分層路由見 [[topics/enterprise-cost-management]]。

> **換模型不是唯一旋鈕。** 官方明載「調 effort 通常比換模型更有效」（[choosing-a-model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)）。`max` 並非越高越好（官方稱報酬遞減、簡單任務易 overthinking），換模型前先針對自己的 evals 跑一次 effort sweep。

### Effort dial 細節

社群一度稱 effort 提高後表現非單調下降（Reddit r/artificial，2026-07-25）；官方 migration guide 只載明 `max`「可能報酬遞減、在較簡單任務上容易 overthinking」，該「非單調」說法已於 2026-08-08 由官方 [What's new in Claude Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) 證偽。

預設檔位各代不同：Haiku 5.5 預設 `medium`（[發布文](https://www.anthropic.com/claude-haiku-5-5)，官方頁 2026-10-11 查證）；Opus 5.6／Sonnet 5.6 的預設檔位發布公告未載。跨代比較要用 `--effort` 釘死同一檔，否則比到的是預設值差，不是模型差。

## 同一份工作，換設定差多少

上方對照的是**能力**，本節對照的是**代價**——「換個模型，同一份工作實付差多少」。乘數（快取、Batch、資料落地、地區端點）與通路差異不在本頁，見 [[entities/pricing]] 的「通路與乘數」。

### 換代的實付成本：牌價相同不等於花費相同

以同一份工作估算：輸入 130K token、輸出 6.5K token，照各模型牌價換算（**這是換算，不是實測**）。

| 模型 | 牌價（輸入／輸出） | 這份工作實付 | 相對 Haiku 5.5 |
|------|------|------|------|
| Haiku 5.5 | $0.50 / $2.50（prompt >100K 的分段價） | $0.08 | 1× |
| Sonnet 5.6 | $2 / $10 | $0.33 | 4× |
| Opus 5.6 | $4 / $20 | $0.65 | 8× |
| Fable 5.2 | $8 / $40 | $1.30 | 16× |

**表下細節**

- **Haiku 5.5 的 100K 分段**：這份工作的 prompt 超過 100K，Haiku 用的是 5 倍的分段價；prompt 壓在 100K 以內時輸入／輸出為 $0.10 / $0.50，與其他三款的差距再拉大 5 倍。
- **tokenizer 假設**：本表假設四款用同一種 tokenizer。Claude 4.7 起換用新 tokenizer，之後的 Opus 沿用（官方 Opus 5.5 遷移指南，2026-11-14 查證）；5.6 兩款、Fable 5.2 與 Haiku 5.5 是否再換，發布公告未載。
- **從 Sonnet 4.6 或更早的模型遷移**：新 tokenizer 讓同一段文字約多產生 30% token（官方[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)，2026-08-29 查證；遷移指南給的範圍是 1×–1.35×），舊帳單的 token 量不能直接乘新牌價。
- **Opus 5.6 的輸出量**：Artificial Analysis 測得每個任務平均輸出 19.9 萬 token，是該站中位數的 3 倍多（HN 11 分｜第三方單一測試｜2026-12-21）；牌價沒變，帳單可能變。同一測試的跨家分數見 [[topics/model-task-leaderboard#綜合指數與頭對頭]]。
- **快取讀取**：Fable 5.2 為 $0.20／Mtok，Haiku 5.5 為 $0.01（prompt >100K 為 $0.05）；Opus 5.6／Sonnet 5.6 的快取讀取價發布公告未載。費率全表見 [[entities/pricing]]。

**使用限制：** 遷移前應以 `count_tokens` 對自己真實的 prompt 對目標模型量一次，不可沿用對舊模型量過的數字——官方明載工作型態會改變增幅。

> **選了不一定算數。** 上表假設你實際跑在你選的模型上，但這件事本身有已佐證的缺口：`--model` 不接受版本 pin（[GitHub #27892](https://github.com/anthropics/claude-code/issues/27892)，官方 not planned 關閉）、1M context 變體會從 model picker 消失且選定狀態無法保持（#46221）。成本估算前先確認釘選是否成立，見 [[topics/code-quality-decline]] 的「模型釘選／靜默降級 訊號群」。

### token 成本：兩個方向相反的實測結果（並陳，不選邊）

以下兩則量的是舊世代（2026-07 至 08），留作「token 變多不等於變貴」的方法參考，不是現行陣容的數字。

| 觀察 | 結論（含樣本與訊號強度） | 來源與日期 |
|------|----------------------|-----------|
| 儀器化實測：token 倍增（Sonnet 4.6 288 萬→Opus 4.8 606 萬）但每任務成本降 19.8%（$1.26→$1.01） | Terminal-Bench 10 任務、OpenTelemetry 儀器化，各任務跑一輪；多出的 token 多為便宜的 cache 讀取，非全新處理。HN score 5，中（有具體方法與數字，但單輪未重複） | [signoz.io](https://signoz.io/blog/claude-code-model-comparison/)，2026-08-10 查證 |
| 用戶回報：$50 額度原可用兩天，現在一小時內燒完 | 懷疑新模型刻意提高 quota 消耗；另有 5x 費用暴增回報。個人主觀對照帳單、非儀器化，弱 | [Vincent Schmalbach](https://www.vincentschmalbach.com/claude-code-quietly-looks-5x-more-expensive/)，2026-07-01；[GitHub Issue #62476](https://github.com/anthropics/claude-code/issues/62476) |

**矛盾之處：** 前者是受控測量（同任務對比新舊模型），後者是用戶主觀感受同一模型近期帳單變化，測的不是同一件事——不直接互斥，但共同指向「新一代模型 token 消耗與實際成本的關係，社群尚無共識」。

## 升級與退役風險

換模型的風險不只在牌價，還在**新模型升上去會不會壞、舊模型何時停**。下表只放結論與出口，細節在各模型頁。

| 風險 | 目前說法 | 來源（日期） | 出口與建議 |
|------|------------------|-------------|-----------|
| 升 Opus 5.6：零資料保留帳號回錯誤 | 預設要求資料保留；不符資格的 ZDR 帳號 API 請求直接回錯誤，直連與雲端供應商皆然 | [Claude Changelog](https://claude.com/changelog/claude-opus-5-6-data-retention)（2026-12-21） | 升級前先確認資格；見 [[entities/opus-5-6#你現在拿到的是什麼]] |
| 升 Sonnet 5.6：thinking 關不掉 | `thinking.type` 設 `between_tools` 回 400，須改 `adaptive`；thinking 以輸出 token 計費 | [Claude Changelog](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)（2026-12-21） | 想省費用改用較低 effort；見 [[entities/sonnet-5-6#你現在拿到的是什麼]] |
| 升 5.6 兩款：結構化輸出不保證符合 schema | 配不上時以 `schema_enforcement_failed` 結束；Bedrock 暫時改回 400 | [Claude Changelog](https://claude.com/changelog/structured-outputs-v2)（2026-12-21） | 補上這個分支處理 |
| 升 5.6 兩款：thinking 摘要不再串流 | 整段一次送達，正文照常串流；舊模型不受影響 | [Claude Changelog](https://claude.com/changelog/thinking-summaries-no-longer-stream)（2026-12-21） | 靠它顯示進度的介面改顯示串流 token 計數（beta） |
| Fable 5.1 升 5.2 | 四項破壞性變更，首項是改過 `system`／`tools` 後送回 thinking block 回 400 | 官方遷移指南（2026-11-14 查證） | 逐項見 [[entities/fable-5#你現在拿到的是什麼]] |
| 從 Sonnet 4.6 或更早遷移 | 新 tokenizer 約多 30% token，牌價相同花費不同 | 官方定價頁（2026-08-29 查證） | 見 [[#換代的實付成本：牌價相同不等於花費相同]]，遷移前用 `count_tokens` 量 |
| Sonnet 4.6 退役 | API 最早 2027-02-17 退役；chat／Cowork 選單已於 2026-12-08 下架 | 官方棄用頁（2026-12-12 查證） | 舊對話與排程任務要手動改選模型 |
| Opus 5.5／Sonnet 5.5 何時轉 Legacy | 官方未載（2026-12-22 查證）；退役分別不早於 2027-09-22、2027-09-28 | 官方模型頁（2026-09-23、2026-10-10 查證） | 不必急著遷移，先跑完 5.6 回歸 |

**表下細節**

- **Haiku 5.5 的 Priority Tier**：MIXED Reality News 標題稱 Haiku 5.5 未隨附 Priority Tier（2026-10-07，單一來源，內文細節未載）；倚賴 Priority Tier 的流程升級前先向官方確認，見 [[entities/haiku-5-5]]。
- **跑的是不是你選的那一個**：釘選不一定成立，見上方「選了不一定算數」與 [[topics/code-quality-decline]]。

### 各模型現行行為限制與輸出標記

選了模型之後，還有兩類「不是牌價、也不是能力」的限制會改變你拿到的結果：伺服器端引導（拒做某類任務）與輸出標記（文字帶浮水印）。本表只做模型維度對照，事實與細節都在出處頁；護欄會擋哪些正當工作、怎麼解，單一入口是 [[topics/claude-research-use-restrictions]]。

| 模型 | 限制或標記 | 生效／來源日期 | 出處頁 |
|------|-----------|---------------|--------|
| Opus 5.5 | 伺服器下發規則（`tengu_heron_brook`）引導 Claude Code 不重現他人特定遊戲；Anthropic 向 Game Developer 證實，使用者回報無害的逆向工程也被擋 | 約 2026-10-27 推送；10-31 官方證實；誤擋為使用者回報 | [[entities/opus-5-5]] |
| Opus 5 | `heron_brook` 提示片段注入「不要未經要求呼叫 AgentTool」，蓋過自訂委派政策且無法關閉（GitHub #80988，未修復） | Claude Code v2.1.219 起；issue 2026-10-29 仍未修 | [[entities/claude-code]]、[[topics/code-quality-decline]] |
| Opus 5.5 等新模型 | 文字輸出已帶隱形浮水印，隨複製貼上而走 | 2026-08-11 上線 | [[topics/anthropic-government-policy]] |
| Mythos 5、Opus 4.7、Opus 4.6、Sonnet 4.6 | 浮水印將擴及這四款（官方寄信通知 API 客戶）；The Decoder 稱其中兩款舊模型調一個取樣參數可避開（單一來源，兩款與參數未載） | 10-31 寄信；Pasquale Pillitteri（單一來源）稱 11-03 生效 | [[topics/anthropic-government-policy]] |
| Fable 5／5.1／5.2 | 高風險 cybersecurity 請求改由 Opus 4.8 執行，被擋會收到通知；官方明認日常 coding 較常被誤攔 | 2026-06-30 公告；09-26 官方查證 | [[entities/fable-5#會擋你什麼]] |

**表格細節：**

- **選型含意**：兩條 `heron_brook` 是不同模型上的不同規則，同代號不代表同一件事；做遊戲相關逆向或大量委派子 agent 的流程，先確認所選模型有沒有對應限制。
- **浮水印的模型維度**：已帶與將加的名單，只有「將加」那一列有官方寄信；未列入的模型（如 Sonnet 5.5、Haiku 5.5、Fable 5.1）本頁不推斷是否帶標記，以政策頁為準。

## 外部評測榜單

跨家比較（開源模型、非 Anthropic 閉源模型，含畫圖、影片等非文字模型）本頁不記分數；綜合指數與頭對頭數字見 [[topics/model-task-leaderboard#綜合指數與頭對頭]]，各榜每週的前三名與算分方式見 [[topics/model-task-leaderboard]]。

## 相關實體

- [[entities/fable-5]] · [[entities/opus-5-6]] · [[entities/opus-5-5]] · [[entities/opus-5]] · [[entities/opus-4-8]] · [[entities/opus-4-7]]
- [[entities/sonnet-5-6]] · [[entities/sonnet-5-5]] · [[entities/sonnet-5]] · [[entities/haiku-5-5]] · [[entities/mythos]]
- 功能熱度與升版建議：[[feature-radar]]
- 定價細節：[[entities/pricing]]
- [[topics/model-task-leaderboard]] — 各活榜單的原始排名與算分方式；本頁只把它換算成「你該用哪個」。
- [[topics/competitor-landscape]] — 外面出現了什麼、對用 Claude 的我有多大衝擊；本頁只管「所以我該用哪個」。

## 時序（陣容變化）

陣容變化的逐日記錄不再放在本頁：各代的發布、取代與退役日期見各模型頁的「歷史記錄」（入口在上方「相關實體」），全站按日期的記錄見 [[log]]。
