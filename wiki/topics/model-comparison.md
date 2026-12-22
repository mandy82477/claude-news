---
page: "topics/model-comparison"
kind: "topic"
status: "ongoing"
domain: "🤖 模型"
last_updated: "2026-12-20"
last_news_update: "2026-12-20"
status_main: "ongoing"
days_since_news: 0
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 0
inbound_links: 55
attribution_count: 30
attribution_last: "2026-12-20"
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
**最後更新：** 2026-12-22
**最後新聞更新：** 2026-12-22

> **Opus 5.6／Sonnet 5.6 發布**（2026-12-22）
> Anthropic 12-21 發布新一代 Opus／Sonnet，價格與前代相同；是否接手預設地位待查證，快速選型表已先列入兩者。

---

## 摘要

**現行公開陣容：Fable 5.2 > Opus 5.6 > Sonnet 5.6 > Sonnet 4.6（聊天選單已下架，API 仍可用）> Haiku 5.5**（Opus 5.6／Sonnet 5.6 於 2026-12-21 發布，是否正式接手 [[entities/opus-5-5|Opus 5.5]]／[[entities/sonnet-5-5|Sonnet 5.5]] 的預設地位待查證；Sonnet 5 已被 5.5 取代；Opus 5 / 4.8 / 4.7 已被取代；Haiku 4.5 於 2026-10-07 由 5.5 取代；Fable 5.0 於 2026-09-01 由 5.1 取代、5.1 於 2026-11-09 由 5.2 取代；Mythos 5.2 僅限授權機構）。本頁只回答「**我這份工作該用哪個 Claude 模型、換一個實付差多少**」——橫向對照、情境推薦與可驗證的選型分界；各模型的爭議、時序、已知問題在各自的 entities 頁，定價細節在 [[entities/pricing]]。

跨家「誰強」不在本頁作答——最近一次頭對頭查證是 2026-08-13，結論是**沒有單一答案**（不同基準測不同能力面向，選型看任務類型不看單一分數）；當時的數字見 [[topics/competitor-landscape#硬答案]]，各榜最新排名見 [[topics/model-task-leaderboard#本週快照]]。

## 快速選型表

| 模型 | 一句定位 | 定價（$/Mtok in/out）· Context | 最適合 |
|------|---------|------------------------------|--------|
| [[entities/fable-5\|Fable 5.2]] | 旗艦（Mythos 級公開版，2026-11-09 取代 5.1） | $8 / $40 · 1M（快取讀取 $0.20，降 20%；GitHub `v2.1.321` changelog，2026-11-09）| 跨多天的長期 agentic 工作流、deep reasoning、安全漏洞分析 |
| [[entities/opus-5-6\|Opus 5.6]] | 次旗艦新代（2026-12-21 發布，是否接手預設地位待查證） | 與前代相同（精確牌價待補）· Context 待補 | 數小時無人盯著的編碼任務、跨數十檔 refactor；官方新例：稽核大型程式碼庫、追查故障根因 |
| [[entities/sonnet-5-6\|Sonnet 5.6]] | 主力新代（同日發布，是否接手預設地位待查證） | 與前代相同（精確牌價待補）· Context 待補 | 日常規模開發、修 bug、文件/簡報/試算表產出（沿用前代定位，官方本次敘述未見完整）|
| Sonnet 4.6 | 前代主力（12-08 起聊天／Cowork 選單已下架，API／Claude Code 仍可選） | $3 / $15（官方確認）· 1M | 已驗證穩定、尚未遷移的既有工作流 |
| [[entities/haiku-5-5\|Haiku 5.5]] | 輕量 worker（現行 Haiku，2026-10-07 取代 Haiku 4.5） | $0.10 / $0.50（prompt ≤100K；>100K 為 $0.50 / $2.50）· 1M（官方定價頁，官方頁 2026-10-11 查證；見 [[entities/haiku-5-5#實付成本]]）| 高流量成本敏感任務（摘要、分類、DB 查詢）；Opus 5.5／Sonnet 5.5 的 subagent；即時客服／瀏覽器操作 |

**不進表的選項：** [[entities/opus-5|Opus 5]]、[[entities/opus-4-8|Opus 4.8]]、[[entities/opus-4-7|Opus 4.7]] 皆已被取代，新採用一律改用 Opus 5.6（Fast Mode 已非 4.8 獨佔優勢）；[[entities/fable-5|Fable 5.0／5.1]] 已被 5.2 取代，新採用一律改用 5.2；[[entities/sonnet-5|Sonnet 5]] 已被 5.5 取代（Legacy 與否見 [[entities/sonnet-5]]）；Haiku 4.5 於 2026-10-07 由 5.5 取代（退役下限 2026-10-15 不變），新採用一律改用 Haiku 5.5；[[entities/mythos|Mythos 5.2]] 為非公開陣容（僅限信任機構的無護欄安全研究），一般開發用途改選 Fable 5.2；[[entities/opus-5-5|Opus 5.5]]／[[entities/sonnet-5-5|Sonnet 5.5]] 於 2026-12-21 起有新代 5.6 可用，官方稱改進優於兩者、價格相同，惟是否已改列 Legacy 未見明文，新採用建議先選 5.6。九者的細節見下方「選型細節」。「不適合」的判準亦全數列於選型細節，每個模型一條。

### 選型細節

- **Fable 5.2**（2026-11-09 取代 5.1）：定位沿用前代 long-running agents／deep reasoning／安全漏洞分析；不適合日常短任務（改 Sonnet 5.5）或前沿 LLM 開發。存取與定價見 [[entities/fable-5]]、[[entities/pricing]]。
  - 官方 [Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) 已納入 Fable 5.2：多數工作從 Opus 5.5 起手，Opus 5.5 在 `xhigh`／`max` effort 的評測仍不足、屬艱難推理或長時程 agent 工作時再升 Fable 5.2；選型表列 Fable 5.2「最高可用能力」（2026-11-14 查證）。
- **Opus 5.6**（2026-12-21 發布）：官方稱改進優於 Opus 5.5、價格相同（非再降價）；是否正式接手「預設 Opus」待查證。定位延續：長時間少監督複雜工作，見 [[entities/opus-5-6]]。
- **Opus 5.5**：比日常大一級、不到跨多天；不適合日常規模開發（改 Sonnet 5.6）或跨多天極長任務（改 Fable 5.2）。12-21 起有新代 Opus 5.6 可用，官方 Legacy 轉換未見明文，見 [[entities/opus-5-5#這些數字是誰量的]]。
- **Opus 5（已被取代）**：僅適合尚未遷移者的既有工作流延續，官方改列 Legacy，新採用一律改用 Opus 5.6。見 [[entities/opus-5]]。
- **Sonnet 5.6**（2026-12-21 發布，與 Opus 5.6 同日）：官方發布文以 Opus 5.6 為主角，Sonnet 5.6 專屬定位未見完整；暫沿用「界定清楚的日常任務」定位，見 [[entities/sonnet-5-6]]。
- **Sonnet 5.5**：官方稱「界定清楚的日常任務」首選；TB 4.0 由 10.3%→70.6%（官方，2026-09-28）。12-21 起有新代 Sonnet 5.6 可用，官方 Legacy 轉換未見明文，見 [[entities/sonnet-5-5]]。不適合跨數十檔 refactor（改 Opus 5.6）或延遲敏感批量（改 Haiku 5.5）。
- **Sonnet 5（已被取代）**：僅適合尚未遷移者的既有工作流延續，新採用一律改用 Sonnet 5.6。見 [[entities/sonnet-5]]。
- **Sonnet 4.6**：**$3 / $15 per Mtok、1M context、128k 輸出**（官方模型總覽頁，2026-08-20 查證；legacy 仍可用）。適合既有穩定工作流；不適合新專案——Sonnet 5.5 更便宜且效能更高，新專案一律選 Sonnet 5.5。見 [[entities/pricing]]。
  - **選單下架（官方，2026-12-12 查證）**：2026-12-08 起 Free／Pro／Max／Ultra 的 chat／Cowork 選單不再列；Claude Code、Team／Enterprise、API 不受影響，API 仍 Active，最早 2027-02-17 才退役（[changelog](https://claude.com/changelog/claude-sonnet-4-6-leaves-the-model-selector)、[棄用頁](https://platform.claude.com/docs/en/about-claude/model-deprecations.md)）；舊對話、排程任務需手動改選 Sonnet 5.5。
- **Haiku 5.5**（2026-10-07 取代 Haiku 4.5）：官方定位最便宜、最快的小型模型，面向高流量成本敏感任務；與 Opus／Sonnet 搭配作編碼 subagent，平均成本比 Haiku 4.5 降約 75%（平均值，>100K 分段價見 [[entities/haiku-5-5#實付成本]]）；不適合多步驟深度推理（改 Sonnet 5.6）。
- **Haiku 4.5（已被取代）**：官方載明退役不早於 2026-10-15，是下限而非確定停用日（[官方模型總覽](https://platform.claude.com/docs/en/about-claude/models/overview)，2026-10-03 查證）；僅適合尚未遷移者的既有工作流延續，新採用一律改用 Haiku 5.5。
- **Opus 4.8 / Opus 4.7（已被取代）**：僅適合尚未遷移者的既有工作流延續，不建議新採用——次旗艦地位已由 Opus 5 接手，Fast Mode 亦非 4.8 獨佔優勢（官方文件確認 Opus 5 與 4.8 皆支援 fast mode）。Opus 4.7 另有 200K context 上限與思考深度議題，見 [[entities/opus-4-7]]。
- **Mythos 5.2（非公開陣容，2026-11-09 取代 5.1）**：無護欄完整版，僅供信任機構的安全研究、滲透測試；一般使用者取不到，不可作為公開陣容模型的淘汰基準——公開陣容資安首選為 Fable 5.2。與 Fable 5.2 為同一模型的不同防護層級，存取模式（信任機構限定）自 5.0 起未變，詳見 [[entities/mythos]]。
- **Fable 5.2 降價後的跨家價格面**：Fable 5.2 降至 $8 / $40（2026-11-09）；Gemini 4 Carbon 11-10 對開發者開放，VentureBeat 標題稱 API 牌價低於 Fable 5.2 與 Opus 5.5，數字未載，比價見 [[topics/competitor-landscape]]。
- **定價備注**：Opus 5.5 為 **$4 / $20 per Mtok**（官方 models overview（2026-09-23 查證）），較 Opus 5 的 $5 / $25 降 20%。Opus 5 已改列 Legacy，沿用原定價未變。沿革見 [[entities/pricing#模型 API 定價現況]]。

## 情境推薦

| 你的情境 | 建議 | 依據 |
|---------|------|------|
| Claude Code 日常開發 | **Sonnet 5.6**（新代，12-21 發布）| 官方稱改進優於 Sonnet 5.5、價格相同；是否接手 API 預設待查證，見 [[entities/sonnet-5-6]] |
| 想接近旗艦效能、同代價升級 | **Opus 5.6**（新代，12-21 發布）| 官方稱改進優於 Opus 5.5、價格相同（非再降價）；是否接手預設待查證，見 [[entities/opus-5-6]] |
| 跨多天的複雜 agentic 任務 | **Fable 5.2** | 917 場景以 0.9 分險勝 Opus 4.8（5.0 世代數據，5.1／5.2 均尚無同口徑對照），但 token 約 2 倍 |
| 資安審查 / 漏洞分析 | **Fable 5.2**（首選）→ 次選 **Opus 5.6** | Fable 能力最強惟有分類器誤判（5.2 是否延續未經查證）；Mythos 5.2 非公開選項 |
| 需要壓成本的批量任務 | **Haiku 5.5 + Sonnet 5.6 協調**，或 **Fable 5 調度 + 便宜模型執行** | 社群轉載（Reddit，2026-07-08）：Fable 5 調度 46% 成本達 96% 效能；Haiku 5.5 為 2026-10-07 新發布，與 Sonnet 協調尚無同類實測 |
| 生產環境求穩 | **Sonnet 4.6** | Opus 5 上線首兩週有多起錯誤率事件與分歧評價；Opus 5.6／Sonnet 5.6（2026-12-21 發布）尚無同類驗證期資料 |

### 情境推薦細節

- **Claude Code 日常開發**：官方定位為 coding／agents 主力（[choosing-a-model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)）；[[entities/sonnet-5-6|Sonnet 5.6]] 於 12-21 發布，官方稱改進優於 Sonnet 5.5，是否接手 API 預設見 [[entities/sonnet-5-6]]；1M context（沿用前代，官方未特別提及變動）。
- **想接近旗艦效能、同代價升級**：官方稱 Opus 5.6 改進優於 Opus 5.5、價格相同（Simon Willison 確認，2026-12-22）；本代未見「再降價」宣稱，與 Opus 5.5 當年「運算成本降 40%」的換代邏輯不同，見 [[entities/opus-5-6]]。
- **跨多天的複雜 agentic 任務**：官方定位 long-running agents；917 場景以 0.9 分之差略勝 Opus 4.8（Reddit，2026-06-12，5.0 世代數據），但 token 約 2 倍，需連成本一起讀。
- **資安審查 / 漏洞分析**：Fable 能力最強，但 5.0 世代 07-02 起有 Defense in Depth 分類器誤判實測（5.1／5.2 是否延續未經查證）；Opus 5.6 同批附新系統卡與更嚴格安全防護（Reuters，2026-12-21），惟 Mythos 5.2 非公開選項，不構成 Fable 5.2 首選的淘汰理由。
- **需要壓成本的批量任務**：Haiku 5.5（取代 Haiku 4.5）官方定位同為 cost-sensitive／sub-agent tasks，搭配 Sonnet 協調尚無新代組合的社群實測。Fable 5 調度 46% 成本達 96% 效能為社群整理轉載（Reddit，週熱門，2026-07-08），未見官方連結。
- **生產環境求穩**：Opus 5 上線首週有 5 起模型錯誤率事件（Anthropic Status，07-26／07-28），皆數十分鐘至 1 小時內排除；社群自 07-29 起累積「過度自信」「不如跑分預期」「令人挫折」等分歧回饋，皆無量化數字，弱訊號。Sonnet 4.6 已累積較長驗證週期；Opus 5.6、Sonnet 5.6（皆 2026-12-21 發布）尚無同類驗證期資料。
- **不想手動選模型（Enterprise）**：符合資格的 Enterprise 管理員可在 Organization settings > Models 開啟 Auto 模型路由（beta），依首則訊息在 Haiku／Sonnet／Opus 5.5 間挑模型與 effort，成員仍可改選（[changelog](https://claude.com/changelog/auto-model-router-beta)，2026-12-14；是否納入 5.6 待查證）。
- **Auto 路由的適用範圍**：只作用於整合後的 Claude 體驗（unified Claude experience），原文未提 Claude Code；可設為全組織或指定自訂角色的預設，按所選模型的標準價計費，並非所有組織都符合資格。分層路由見 [[topics/enterprise-cost-management]]，Cowork 端見 [[entities/cowork]]。

> **換模型不是唯一旋鈕。** 官方明載「調 effort 通常比換模型更有效」（[choosing-a-model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)）：Opus 5 起手用預設 `effort: high`，只有最吃重的編碼／agentic 任務才上探 `xhigh`。`max` 並非越高越好（官方稱報酬遞減、簡單任務易 overthinking），換模型前先針對自己的 evals 跑一次 effort sweep——官方原文與社群措辭的落差見下方「Effort dial 細節」。

### Effort dial 細節

社群一度稱 effort 提高後表現非單調下降（Reddit r/artificial，2026-07-25）；官方 migration guide（2026-07-29 查核）僅載明 `max` 「可能報酬遞減、在較簡單任務上容易 overthinking」，屬定性描述，未見具體分數或「高於 high 即下降」的文字。該「非單調」說法已於 2026-08-08 由官方 [What's new in Claude Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) 證偽，不存在可查證的下降幅度。

預設檔位各代不同：Haiku 5.5 預設 `medium`（[發布文](https://www.anthropic.com/claude-haiku-5-5)，官方頁 2026-10-11 查證），Opus 5 預設 `high`（見上方 callout）。跨代比較要用 `--effort` 釘死同一檔，否則比到的是預設值差，不是模型差。

## 同一份工作，換設定差多少

上方對照的是**能力**，本節對照的是**代價**——「換個模型／換個世代，同一份工作實付差多少」。牌價（快速選型表的 $/Mtok）不等於實付：**tokenizer 會換代**。乘數（快取、Batch、資料落地、地區端點）與通路差異不在本頁，見 [[entities/pricing]] 的「通路與乘數」。

### token 成本：兩個方向相反的實測結果（並陳，不選邊）

| 觀察 | 結論（含樣本與訊號強度） | 來源與日期 |
|------|----------------------|-----------|
| 儀器化實測：token 倍增（Sonnet 4.6 288 萬→Opus 4.8 606 萬）但每任務成本降 19.8%（$1.26→$1.01） | Terminal-Bench 10 任務、OpenTelemetry 儀器化，各任務跑一輪；多出的 token 多為便宜的 cache 讀取，非全新處理。HN score 5，中（有具體方法與數字，但單輪未重複） | [signoz.io](https://signoz.io/blog/claude-code-model-comparison/)，2026-08-10 查證 |
| 用戶回報：$50 額度原可用兩天，現在一小時內燒完 | 懷疑新模型刻意提高 quota 消耗；另有 5x 費用暴增回報。個人主觀對照帳單、非儀器化，弱 | [Vincent Schmalbach](https://www.vincentschmalbach.com/claude-code-quietly-looks-5x-more-expensive/)，2026-07-01；[GitHub Issue #62476](https://github.com/anthropics/claude-code/issues/62476) |

**矛盾之處：** 前者是受控測量（同任務對比新舊模型），後者是用戶主觀感受同一模型近期帳單變化，測的不是同一件事——不直接互斥，但共同指向「新一代模型 token 消耗與實際成本的關係，社群尚無共識」。相關省額度策略見 [[entities/fable-5]]。

### 換代的實付成本：牌價相同不等於花費相同

**Claude 4.7 起換用新 tokenizer，同一段文字約多產生 30% token**（官方[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)註記，2026-08-29 查證；原文為「約 30%，確切增幅視內容與工作型態而定」，[遷移指南](https://platform.claude.com/docs/en/about-claude/models/migration-guide)給的範圍是 1×–1.35×）。Sonnet 4.6 及更早的模型仍用舊 tokenizer。

**後果：快速選型表的每 Mtok 牌價無法直接橫向比較。** 以一份在舊 tokenizer 下為 10 萬 token 的文件、輸出 5 千 token 估算：

| 模型 | tokenizer | 換算後 token | 實付 | 相對 Haiku |
|------|-----------|------------|------|-----------|
| Haiku 4.5 | 舊 | 100K + 5K | $0.13 | 1× |
| Sonnet 5 | 新 +30% | 130K + 6.5K | $0.33 | 2.6× |
| Sonnet 4.6 | 舊 | 100K + 5K | $0.38 | 3× |
| Opus 4.6（非可選項，換代前基準線） | 舊 | 100K + 5K | $0.63 | 5× |
| Opus 5.5 | 新（沿用 4.7 起的 tokenizer；本表取 +30%）| 130K + 6.5K | $0.65 | 5× |
| Fable 5 | 新 +30% | 130K + 6.5K | $1.63 | 13× |

**Opus 5.5 的 tokenizer**：官方 [Opus 5.5 遷移指南](https://platform.claude.com/docs/en/models/opus-5-5/migration-guide)寫明 Opus 4.7 起換用新 tokenizer、之後的 Opus（含 5.5）沿用，處理文字約為舊 tokenizer 的 1x 至 1.35x token（最多約多 35%，視內容而定）；上表 +30% 是取其中間值的換算假設（2026-11-14 查證）。

**兩個只有換算後才看得出來的結論：**

- **Sonnet 5 比 Sonnet 4.6 便宜，即使 token 變多**——牌價降 33%、token 增 30%，淨結果仍是省（$0.33 vs $0.38）。新專案選 Sonnet 5 的理由不只是牌價。
- **Opus 5.5 牌價降 20%（$5→$4、$25→$20），換算後仍略貴於 Opus 4.6**——新 tokenizer 讓同一份文字多算 30% token，牌價降幅抵銷了大半但沒有完全抵銷（$0.65 vs $0.63）。Opus 5 本身（$5/$25）已改列 Legacy、退出本表；Opus 4.6 不在現行陣容，本列是**換代前的基準線**，用來標出漲幅發生在哪一步。

### Fable 5.1／Mythos 5.1：快取讀取費率大降（官方定值，非換算）

與上表「+30% 概值換算」不同，這是**官方定價頁直接載明的費率變動**，不需自行估算：Fable 5.1／Mythos 5.1 的快取讀取（cache hit）與 refresh 費率由基礎輸入價的 **0.1 倍降至 0.025 倍**（官方原文：「Cache hits and refreshes on Claude Fable 5.1 and Claude Mythos 5.1 are priced at 0.025x the base input price」，[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)，2026-09-02 查證）。以 Fable 5.1 基礎輸入價 $10/Mtok 計，快取讀取單價約 **$0.25/Mtok**（原約 $1/Mtok）——**對長對話／重複大量 context 的 session 影響最大**，一次性短任務受益有限。此變動**只適用於 Fable 5.1／Mythos 5.1**，其他模型沿用 ×0.1，見下方「使用限制」與 [[entities/pricing]]。

**媒體對「整體降幅」說法不一致，本頁不選邊**：the-decoder.com 稱最多降 45%、Pasquale Pillitteri 稱 25% 更便宜，兩者與「快取讀取降 75%」（0.1→0.025）非同一計算基準，可能分別指整體平均成本與快取讀取單項；換算細節見 [[entities/fable-5]] 2026-09-02 歷史記錄。

**這解釋了庫內一個早有記錄卻未說明機制的事件：** [[topics/official-community-gap]] 的「成本感知模型路由」列寫著該需求「2026-06-27，**Opus 4.7 tokenizer 改版成本大漲後爆發**」——上表就是那次大漲的量級。社群當時的反應是做路由器（Workweave Router 等）自動降階，而非等官方調價。

**使用限制：** 上表為 +30% 概值下的換算，非實測。**遷移前應以 `count_tokens` 對自己真實的 prompt 對目標模型量一次**，不可沿用對舊模型量過的數字——官方明載工作型態會改變增幅。乘數（快取命中 ×0.1，**Fable 5.1／Mythos 5.1 為 ×0.025**，2026-09-02 官方定價頁查證、Batch ×0.5、`inference_geo:"us"` ×1.1、地區端點 ×1.1）與通路差異見 [[entities/pricing]]。

> **選了不一定算數。** 上表假設你實際跑在你選的模型上，但這件事本身有已佐證的缺口：`--model` 不接受版本 pin（[GitHub #27892](https://github.com/anthropics/claude-code/issues/27892)，官方 not planned 關閉）、1M context 變體會從 model picker 消失且選定狀態無法保持（#46221）。成本估算前先確認釘選是否成立，見 [[topics/code-quality-decline]] 的「模型釘選／靜默降級 訊號群」。

## 升級與退役風險

換模型的風險不只在牌價，還在**舊模型何時停、新模型升上去會不會壞、跑的是不是你選的那一個**。下表把散在各頁的三類風險收成一張對照，只放結論與出口；下列皆為單一來源報導，官方沒有出面確認，不當事實用（Sonnet 4.5 退役日已於 2026-10-05 經官方查證，見下方時序，不再列入本表）。末列 Haiku 4.5 的退役下限則是官方載明。

| 風險 | 目前說法與證據強度 | 來源（日期） | 出口與建議 |
|------|------------------|-------------|-----------|
| Sonnet 5→5.5 升級行為差異 | 稱五種情境有差異、一種無錯誤訊息靜默失敗；原文僅標題可讀 | MIXED Reality News（2026-09-30） | 情境未載，升級前跑自己的回歸；見 [[entities/sonnet-5-5#你現在拿到的是什麼]] |
| Sonnet 5.5 工作階段被降回 Sonnet 5 | 稱未主動輸入也可能被降回；觸發條件、範圍、可否關閉皆未載 | mixed-news.com（2026-10-01） | 核對實際跑的模型；釘選不一定成立，見 [[topics/code-quality-decline]] |
| Haiku 5.5 的 Priority Tier 可用性 | 標題稱取代 Haiku 4.5 但 Priority Tier 未隨附；原文僅標題可讀 | MIXED Reality News（2026-10-07） | 細節未載，倚賴 Priority Tier 的流程升級前先向官方確認；見 [[entities/haiku-5-5]] |
| 換代的實付成本 | Claude 4.7 起新 tokenizer 約多 30% token，牌價相同花費不同 | 官方定價頁（2026-08-29 查證） | 成本表在 [[#換代的實付成本：牌價相同不等於花費相同]]，遷移前用 `count_tokens` 量 |
| Haiku 4.5 退役倒數 | 退役下限 2026-10-15（距 2026-10-11 剩 4 天），是下限非確定停用日；寫死 `claude-haiku-4-5` 的 agent 要改 | 官方 models overview（2026-10-03 查證） | 改用 Haiku 5.5，成本換算見 [[entities/haiku-5-5#實付成本]] |
| Opus 5.5／Sonnet 5.5 是否轉 Legacy | 12-21 新代 5.6 發布，官方發布文本站摘要未見「預設」或「Legacy」字樣 | 本站查證（2026-12-22） | 待查證官方模型總覽頁；見 [[entities/opus-5-6]]、[[entities/sonnet-5-6]] |

**表下細節**

- **Sonnet 4.5 退役**：2026-11-30 退役已官方確認（見上方 callout 與下方時序），仍用 4.5 者應儘速遷移。Foundry 的 `default` 仍指 Sonnet 4.5（2026-09-23 查證，見 [[entities/claude-code]]），受影響者先確認通道。
- **Fable 5.1 升 5.2 的遷移項**：dev.to 作者讀官方遷移指南列出 4 項破壞性變更，首項為 thinking block 前綴檢查改為全帳號適用；官方原文未直接查證，細節見 [[entities/fable-5]]（[dev.to](https://dev.to/aheadkit/claude-fable-52-has-4-breaking-changes-i-read-the-migration-guide-and-grepped-my-own-code-5hi1)，2026-11-10，2 讚）。
- **Help Center 11-10 新增三段**：Preserved thinking（Messages API 處理 thinking blocks 以防蒸餾）、AI 生成內容標記、訓練資料更新程度，皆僅標題；浮水印已在上表，另兩段內容未載，不入表，見 [[entities/claude-code-features]]。
- **升級行為差異與降回**：兩則皆只有標題可讀，Sonnet 5.5 頁各存一筆原文連結與日期；官方 migration guide 對 5→5.5 的記載尚不完整，本頁不推算具體情境。

### 各模型現行行為限制與輸出標記

選了模型之後，還有兩類「不是牌價、也不是能力」的限制會改變你拿到的結果：伺服器端引導（拒做某類任務）與輸出標記（文字帶浮水印）。本表只做模型維度對照，事實與細節都在出處頁。

| 模型 | 限制或標記 | 生效／來源日期 | 出處頁 |
|------|-----------|---------------|--------|
| Opus 5.5 | 伺服器下發規則（`tengu_heron_brook`）引導 Claude Code 不重現他人特定遊戲；Anthropic 向 Game Developer 證實，使用者回報無害的逆向工程也被擋 | 約 2026-10-27 推送；10-31 官方證實；誤擋為使用者回報 | [[entities/opus-5-5]] |
| Opus 5 | `heron_brook` 提示片段注入「不要未經要求呼叫 AgentTool」，蓋過自訂委派政策且無法關閉（GitHub #80988，未修復） | Claude Code v2.1.219 起；issue 2026-10-29 仍未修 | [[entities/claude-code]]、[[topics/code-quality-decline]] |
| Opus 5.5 等新模型 | 文字輸出已帶隱形浮水印，隨複製貼上而走 | 2026-08-11 上線 | [[topics/anthropic-government-policy]] |
| Mythos 5、Opus 4.7、Opus 4.6、Sonnet 4.6 | 浮水印將擴及這四款（官方寄信通知 API 客戶）；The Decoder 稱其中兩款舊模型調一個取樣參數可避開（單一來源，兩款與參數未載） | 10-31 寄信；Pasquale Pillitteri（單一來源）稱 11-03 生效 | [[topics/anthropic-government-policy]] |
| Fable 5／5.1 | 高風險 cybersecurity 請求改由 Opus 4.8 執行，被擋會收到通知；官方明認日常 coding 較常被誤攔 | 2026-06-30 公告；09-26 官方查證 | [[topics/anthropic-government-policy]] |

**表格細節：**

- **選型含意**：兩條 `heron_brook` 是不同模型上的不同規則，同代號不代表同一件事；做遊戲相關逆向或大量委派子 agent 的流程，先確認所選模型有沒有對應限制。
- **浮水印的模型維度**：已帶與將加的名單，只有「將加」那一列有官方寄信；未列入的模型（如 Sonnet 5.5、Haiku 5.5、Fable 5.1）本頁不推斷是否帶標記，以政策頁為準。

## 外部評測榜單

Claude 家內選型看上方情境推薦；跨家比較（GLM、Qwen、Kimi 等開源模型與 GPT-5.6 等非 Anthropic 閉源模型，含畫圖／影片等非文字模型）本頁不記快照分數（會過期誤導），改按任務類型給「該看哪個活榜單」的對照；**各榜每週抓取的領先者快照（含更多任務類型）見 [[topics/model-task-leaderboard]]**：

| 你想做的任務 | 該看的榜 | 訊號類型 |
|---|---|---|
| 寫 code、改專案（coding agent） | [SWE-bench 官方榜](https://www.swebench.com/)、[Aider Polyglot](https://aider.chat/docs/leaderboards/) | 官方 benchmark／coding 實戰 |
| 寫文案、聊天、翻譯等文字工作 | [LMArena](https://lmarena.ai/) | 人類盲測 Elo |
| 畫圖（文生圖） | [Artificial Analysis 圖像榜](https://artificialanalysis.ai/image/leaderboard/text-to-image)（LMArena 亦有圖像 Arena） | 人類盲測 Elo |
| 生成影片／語音 | [Artificial Analysis 影片榜](https://artificialanalysis.ai/video/leaderboard/text-to-video)、同站 Speech Arena | 人類盲測 Elo |
| 選 API：能力×價格×速度權衡 | [Artificial Analysis](https://artificialanalysis.ai/) | 綜合指數 |
| 大家實際在用什麼 | [OpenRouter Rankings](https://openrouter.ai/rankings) | 真實 API 用量（用錢投票） |

> 外部連結僅供參考，非本 wiki 收錄事實；數字會隨時間變動，wiki 不記錄快照分數以免過期誤導。本 wiki 聚焦 Claude/Anthropic 生態系內的評測與定位分析。

## 2026-07 世代對照（2026-07-09 一次性查證）

%% 維運備忘：本節只減不增、不再新增資料。到期日 2027-03-04（建立日 +180 天），屆時整節移除；到期複查落在 `.claude/rules/wiki-ingest-models.md` E 條，於每週整理時執行 %%
> 本節是 2026-07-09 那一天查到的同口徑數字，對照的是**已被取代的 Fable 5.0／Opus 4.8 世代**，之後沒有再更新；現行陣容怎麼選見上方快速選型表，各榜最新排名見 [[topics/model-task-leaderboard#本週快照]]。

| 指標 | Fable 5.0 | Opus 4.8 | Sonnet 5 |
|------|---------|----------|----------|
| SWE-bench Pro | SOTA（官方） | 69.2% | 接近 Opus 4.8（社群評測） |
| 綜合定位 | 幾乎所有 benchmark SOTA | 第三方評測曾小輸 Gemini 3.5 Flash（35.4 vs 34.8） | agentic / tool use 接近次旗艦 |
| token 消耗／每任務成本 | 917 場景以 0.9 分略勝 4.8，token 約 2 倍 | 基準對照組 | — |
| 多模型協作（orchestrator） | 調度 + 便宜模型執行：46% 成本達 96% 效能（社群轉載，2026-07-08） | — | — |

**表格細節：**

- **SWE-bench Pro**：Sonnet 5 官方對比圖表有修改爭議（2026-07-02，見 [[entities/sonnet-5]]）；Opus 5 尚無 SWE-bench Pro 數字可對照。
- **綜合定位**：Opus 4.8 第三方小輸 Gemini 3.5 Flash 主因為指令遵循；各數據測試日期與條件見各模型 entities 頁。
- **token 消耗**：「小勝」需連成本一起讀——分差 0.9、token 代價約 2 倍（Reddit r/ClaudeAI，2026-06-12，社群整理）。
- **多模型協作**：社群整理轉載，經 Reddit r/ClaudeAI 整理（週熱門標記，來源貼文 2026-07-08），原始官方連結未附，非官方基準。與上一列形成對照：協作模式可望大幅壓低整體成本。
- **延伸閱讀**：MarkTechPost（2026-07-13）Sonnet 5／Sonnet 4.6／Opus 4.8 三模型對照，Sonnet 5 全指標超越 Sonnet 4.6、拉近與 Opus 4.8 差距（[原文](https://www.marktechpost.com/2026/07/13/anthropic-claude-sonnet-5-vs-sonnet-4-6-vs-opus-4-8-agentic-coding-benchmarks-api-pricing-and-cost-performance-tradeoffs-compared/)）。逐項分數與成本取捨見 [[entities/sonnet-5]]。

### 非 Claude 的同任務對照

跨家事實的家在 [[topics/competitor-landscape]]，本頁只留「選型時有沒有可對照的方法」，不複製數字。

- **Kodus Code Review Bench（有方法可查）**：Kodus 維護的開源程式碼審查基準，把 Amazon 開放權重模型 Ergo 1.0 與 Opus 5.5、Sonnet 跑同一套審查任務（HN 32 分｜第三方基準｜2026-12-07；[原文](https://kodus.io/en/amazon-ergo-vs-claude/)）。分數與樣本條件見 [[topics/competitor-landscape]]。
- **Qwen4 會計任務（僅標題）**：TIKR 稱成本為 Sonnet 5.5 的 1/167、表現打平，測試方法與樣本未附，不作選型依據（2026-12-07，見 [[topics/competitor-landscape]]）。
- **arcay.ai 36 款遊戲榜（非正式）**：各模型獨立做遊戲、以遊玩時數排名，Fable 5.2 第 1、Opus 5.5 第 3（HN 3 分｜單人站點｜2026-12-08）；不是能力基準。

## 相關實體

- [[entities/fable-5]] · [[entities/opus-5-6]] · [[entities/opus-5-5]] · [[entities/opus-5]] · [[entities/opus-4-8]] · [[entities/opus-4-7]]
- [[entities/sonnet-5-6]] · [[entities/sonnet-5-5]] · [[entities/sonnet-5]] · [[entities/haiku-5-5]] · [[entities/mythos]]
- 功能熱度與升版建議：[[feature-radar]]
- 定價細節：[[entities/pricing]]
- [[topics/model-task-leaderboard]] — 各活榜單的原始排名與算分方式；本頁只把它換算成「你該用哪個」。
- [[topics/competitor-landscape]] — 外面出現了什麼、對用 Claude 的我有多大衝擊；本頁只管「所以我該用哪個」。

## 時序（陣容變化）

**2026-12**

- 2026-12-21：**Opus 5.6／Sonnet 5.6 發布**，官方稱改進優於 Opus 5.5／Sonnet 5.5、價格相同；是否正式接手預設地位待查證
- 2026-12-08：**Sonnet 4.6 移出 chat／Cowork 模型選單**（Free／Pro／Max／Ultra；官方 11-24 預告）；API 仍 Active、最早 2027-02-17 退役，Claude Code、Team／Enterprise 不受影響

**2026-11**

- 2026-11-30：**下一個模型的預訓練宣布至少延後六週**（官方〈We Must Pace the Frontier, Part 2〉，CNN 等同日報導；背景見 [[topics/rsi-company-disclosures]]）；現行陣容未變
- 2026-11-30：**Opus 4.8 fast mode 移除**：GitHub Copilot 全體驗下架（[GitHub Changelog](https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026)），官方 API 同日移除；見 [[entities/opus-4-8]]
- 2026-11-09：**Fable 5.2 發布**，取代 Fable 5.1 成為公開陣容旗艦；Claude Code v2.1.321 起為預設 Fable；牌價 $8/$40（降 20%），快取讀取 $0.20／Mtok；Mythos 5.2 同步發布，維持信任機構限定存取

**2026-10**

- 2026-10-07：**Haiku 5.5 發布**，取代 Haiku 4.5；官方稱最便宜、最快、最具能力的小型模型，成本降約 75%；精確牌價另見 [[entities/haiku-5-5]]

**2026-09**

- 2026-09-30：**Sonnet 4.5 公告棄用，2026-11-30 退役**（官方[模型棄用頁](https://platform.claude.com/docs/en/about-claude/model-deprecations)查證，與 mixed-news.com、dev.to 先行報導一致）：建議遷移至 `claude-sonnet-5-5`；Bedrock、GCP 另訂時程
- 2026-09-28：**Sonnet 5.5 發布**，取代 Sonnet 5 成為 Anthropic API 預設 Sonnet；牌價維持 $2/$10，Terminal-Bench 4.0 由 10.3% 升至 70.6%
- 2026-09-23：**Opus 5.5 發布**，取代 Opus 5 成為 Pro／Max／Team／Enterprise／API 的預設 Opus；Opus 5 改列 Legacy，仍可用。牌價 $4/$20（降 20%），官方稱運算成本降 40%
- 2026-09-01：**Fable 5.1 發布**，取代 Fable 5.0 成為公開陣容旗艦；Mythos 5.1 同步發布，維持信任機構限定存取

**2026-08**

- 2026-08-24：**36氪稱 Anthropic 就 Claude 推理能力「秘密降低」發布道歉聲明**：查證後確認非新事件，是 2026-06-11 官方已道歉的 Fable 5 護欄爭議之後續轉述；完整事件見 [[entities/fable-5#2026-06（發布與出口管制期）]]（查證 2026-09-20）

**2026-07**

- 2026-07-25：**Opus 5 發布**，取代 Opus 4.8 成為次旗艦、Claude Max 新預設模型、Claude Pro 最強模型
- 2026-07-01：Sonnet 5 發布（Claude Code 預設）；Fable 5 / Mythos 5 解禁

**2026-06**

- 2026-06-13：Fable 5 / Mythos 5 出口管制停用（至 06-30）
- 2026-06-09：Fable 5 發布，Opus 4.8 退居次旗艦

**2026-05**

- 2026-05-28：Opus 4.8 發布

**2026-04**

- 2026-04-24：Opus 4.7 發布
