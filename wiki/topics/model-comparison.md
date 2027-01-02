---
page: "topics/model-comparison"
kind: "topic"
status: "ongoing"
domain: "🤖 模型"
last_updated: "2027-01-02"
last_news_update: "2026-12-22"
status_main: "ongoing"
days_since_news: 11
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 11
inbound_links: 106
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
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-22

> **Opus 5.6／Sonnet 5.6 發布**（2026-12-22）
> 新採用選 5.6，牌價沿用 5.5（Opus $4/$20、Sonnet $2/$10）。5.6 有五項破壞性變更，升級前先看「升級與退役風險」。

---

## 摘要

**先答大家最常問的三件事，再談規格。** 現行公開陣容是 Fable 5.2、Opus 5.6、Sonnet 5.6、Haiku 5.5；各款的爭議與歷史在各自的頁面，方案與計費細節在 [[entities/pricing]]。

| 你會問 | 答案 |
|---|---|
| 額度為什麼燒這麼快 | 官方沒有公布各模型吃額度的倍率；週上限所有模型共用，Fable 另外算。見 [[#會怎麼吃額度]] |
| 我是不是被換成別的模型 | 會，至少有六種情況，多數會通知你，少數不會。見 [[#哪些情況會被換掉]] |
| 現在是哪個在跑、怎麼換回來 | Claude Code 打 `/status` 看、`/model` 換回。見 [[#現在到底是哪個模型在跑]] |
| 這個工作該用哪款 | 多數工作從 Opus 5.6 起手，日常小任務用 Sonnet 5.6。見 [[#情境推薦]] |

跨家「誰強」不在本頁作答——最近一次帶數字的跨家對照查證於 2026-12-27，結論是**沒有單一答案**（綜合指數第一是 Opus 5.6 的 65 分、GPT-6.3 Astra 61 分，做網頁榜則是 Astra 第一）；數字見 [[topics/model-task-leaderboard#綜合指數與頭對頭]]，別家模型怎麼接進來用見 [[topics/other-models]]，對帳單的意義見 [[topics/competitor-landscape#硬答案]]。

## 情境推薦

先找你手上的工作，再看建議的模型；每列的依據在表下。規格與牌價在更下面的「快速選型表」。

| 你的情境 | 建議 | 依據 |
|---------|------|------|
| Claude Code 日常開發 | **Sonnet 5.6** | 官方稱改進優於前代、牌價不變（$2 / $10） |
| 數小時無人盯著的大型任務 | **Opus 5.6** | 官方舉例：稽核大型程式碼庫、追查故障根因 |
| 跨多天的複雜 agent 任務 | **Fable 5.2** | 官方：Opus 5.6 調高 effort 仍不足時再升；牌價是 Opus 的 2 倍，Pro 要另外付費 |
| 資安審查／漏洞分析 | **Fable 5.2**，次選 **Opus 5.6** | 兩者都有防護誤擋的回報，合法稽核也可能被拒，見細節 |
| 需要壓成本的批量任務 | **Haiku 5.5**；要協調時由 **Sonnet 5.6** 分配任務 | prompt 壓在 100K 內才是 $0.10 / $0.50，超過貴 5 倍 |
| 生產環境求穩 | 新部署選 **Sonnet 5.6**／**Opus 5.6** 並先跑回歸；已上線的流程暫留現用模型 | 5.6 於 2026-12-21 才上線，且有五項破壞性變更 |

### 情境推薦細節

- **Claude Code 日常開發**：官方稱 Sonnet 5.6 改進優於 Sonnet 5.5、價格相同（[Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）；Simon Willison 實測確認能力升級、價格不變（2026-12-22）。
- **數小時無人盯著的大型任務**：官方定位 Opus 5.6 可長時間少監督處理複雜工作；本代未見「再降價」宣稱，與 Opus 5.5 當時牌價降 20% 的換代不同，見 [[entities/opus-5-6]]。
- **跨多天的複雜 agent 任務**：官方模型總覽頁把 Fable 5.2 定位為艱難推理與長時程 agent 工作用，並建議先試 Opus 5.6 調高 effort（2026-12-23 查證）。訂閱裡怎麼算見 [[#會怎麼吃額度]]。
- **資安審查／漏洞分析**：兩款被判為攻擊性資安的請求都改由 Opus 4.8 作答並通知你，見 [[#被安全分類器標記時，由誰接手]]；Opus 5.6 上市首日也有合法稽核被拒的回報。
  - 兩者會擋什麼、怎麼解見 [[topics/claude-research-use-restrictions]]，各模型的差異見 [[entities/fable-5#會擋你什麼]]、[[entities/opus-5-6#會擋你什麼]]。
- **需要壓成本的批量任務**：Haiku 5.5 官方定位為高流量成本敏感任務與編碼 subagent（[發布文](https://www.anthropic.com/claude-haiku-5-5)，2026-10-07）；與 Sonnet 5.6 搭配尚無社群實測。
- **生產環境求穩**：五項變更是零資料保留帳號回錯誤、thinking 關不掉、改先前回合回錯誤、結構化輸出不保證符合 schema、thinking 摘要不再串流，逐項見下方「升級與退役風險」。
- **不想手動選模型（Enterprise）**：管理員可在 Organization settings > Models 開啟 Auto 模型路由（beta），依首則訊息挑模型與 effort，成員仍可改選（[changelog](https://claude.com/changelog/auto-model-router-beta)，2026-12-14）。
  - 只作用於整合後的 Claude 體驗，官方明載不含 Claude Code；按所選模型標準價計費。分層路由見 [[topics/enterprise-cost-management]]。
  - **Auto 用哪一版**：一律用 Opus、Sonnet、Haiku 各自最新版，清單不可設定；零資料保留、HIPAA 設定或自管金鑰的組織不提供（[說明中心](https://support.claude.com/en/articles/18415222-model-router-in-unified-claude-beta)，2027-01-02 查證）。
  - 12-14 公告列的是 Haiku 5.5、Sonnet 5.5、Opus 5.5；照「最新版」規則，現在應已換成 5.6 的 Opus 與 Sonnet（推論）。

> **換模型不是唯一旋鈕。** 官方明載「調 effort 通常比換模型更有效」（[choosing-a-model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)）。`max` 並非越高越好（官方稱報酬遞減、簡單任務易 overthinking），換模型前先針對自己的 evals 跑一次 effort sweep。

### Effort dial 細節

社群一度稱 effort 提高後表現非單調下降（Reddit r/artificial，2026-07-25）；官方 migration guide 只載明 `max`「可能報酬遞減、在較簡單任務上容易 overthinking」，該「非單調」說法已於 2026-08-08 由官方 [What's new in Claude Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) 證偽。

預設檔位各代不同：API 上 Fable 5.2 預設 `high`，Opus 5.6、Sonnet 5.6、Haiku 5.5 預設 `medium`（官方 [Models overview](https://platform.claude.com/docs/en/models/overview)，2026-12-23 查證）。跨代比較要用 `--effort` 釘死同一檔，否則比到的是預設值差，不是模型差。

## 現在到底是哪個模型在跑

你選的模型不一定是實際作答的模型。這一節回答三件事：怎麼看現在是誰在跑、怎麼換回來、哪些情況會被換掉。以下除另外標明者，皆出自官方 [Claude Code 模型設定文件](https://code.claude.com/docs/en/model-config) 與官方說明中心，2026-12-23 查證。

### 怎麼確認、怎麼換回來

| 你在哪裡用 | 怎麼看現在是誰 | 怎麼換回來 |
|---|---|---|
| Claude Code | 打 `/status`；有設定 status line 的話那裡也會顯示 | 打 `/model` 開選單，或 `/model opus` 這樣直接指定 |
| claude.ai 與 App | 訊息框旁的模型名稱；被換掉時，那則回覆會標出實際作答的模型 | 點模型名稱重選，對話中途隨時可換 |
| API | 回應裡的 `model` 欄位 | 預設不會自動換模型，被擋就是拒絕；要換得自己設定 |

- **Claude Code 選單的兩個鍵**：在 `/model` 選單按 Enter 會把選擇存成以後的預設，按 `s` 只改這個 session。
- **想釘住某一代**：寫完整名稱（例如 `claude-opus-5-5`），不要寫 `opus` 這種別名；別名會隨 Claude Code 版本改指新模型。也可以設環境變數 `ANTHROPIC_DEFAULT_OPUS_MODEL`。
- **API 被擋長什麼樣**：HTTP 狀態仍是 200，`stop_reason` 是 `refusal`，錯誤處理與自動重試抓不到它（官方 [Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)，2026-12-23 查證）。
- **子 agent 跑的是哪個模型**：沒指定時跟著 `CLAUDE_CODE_SUBAGENT_MODEL` 或主 session；事後怎麼逐一確認，官方模型設定文件未載（2026-12-23 查證）。

### 哪些情況會被換掉

| 情況 | 會換成什麼 | 你看不看得出來 |
|---|---|---|
| 請求被安全分類器標記 | 該類別指定的較舊模型，見下一張表 | 看得出來：對話裡會出現通知 |
| 你用的是別名，Claude Code 升版了 | 別名改指新一代，例如 v2.1.354 起 `opus` 指 Opus 5.6 | 官方文件未載是否通知 |
| 開著 fast mode | 預設 Opus 5.6 的新 session 可能從 Opus 5.5 開始 | 官方文件未載是否通知 |
| 帳號用不到你選的模型 | Claude Code 改用別款重試 | 看得出來：顯示 Switched to … because … is not available |
| 模型過載或暫時不可用 | 只有你自己設了備援模型才會換，而且只換那一回合 | 看得出來：互動式 session 會通知 |
| 公司管理員限制了可選模型 | 換成允許清單裡同系列最新的一款 | 看得出來：通知會寫出原本選的與換成的 |

- **被安全分類器換掉之後不會自己換回來**：Claude Code 的 session 會一直留在接手的模型，要自己打 `/model`；claude.ai 的模型選單也會停在接手的模型。原本那則被擋的訊息還在對話裡的話，換回去可能再被換一次，官方建議先改寫那則訊息。
- **不想被自動換**：Claude Code 在 `/config` 把「Switch models when a message is flagged」改成 Ask each time，或在設定檔寫 `switchModelsOnFlag: false`；claude.ai 在 Settings > Capabilities 關同名開關。關掉後被標記的請求會停下來問你。
- **額度用完會不會被換**：官方額度說明只寫等重置、升級方案，或開了 usage credits 就繼續並扣款，沒有寫會換模型。例外是一則未修復的使用者回報：Max 方案跑 Fable 時被要求購買 usage credits 並降到 Opus 4.8，見 [[entities/claude-code-known-issues]]。
- **Enterprise 的預設不一樣**：Pro、Max、Ultra、Team 與 API 的 Claude Code 預設是 Opus 5.6，Enterprise 預設仍是 Opus 5.5，組織允許後才選得到 5.6。
- **走 Bedrock、Foundry、Google Cloud**：`haiku` 別名指到的是 Haiku 4.5，不是 5.5；預設模型可能落後最新版，預設不可用時會退到較早的版本。
- **`opusplan` 是你自己選的切換**：規劃階段用 Opus，動手執行時換成 Sonnet。
- **媒體說的「偷偷降級」**：Tom's Guide 2026-12-21 稱官方未告知就把請求轉給舊模型，本站只拿到標題；官方文件寫的是會通知。兩者是否同一件事見 [[topics/claude-research-use-restrictions]]。
- **更早的釘選問題**：選單選項消失、進行中的 session 被換掉等 2026-02 到 07 的回報，見 [[topics/code-quality-decline]]「模型釘選：你選的不一定算數」。

### 被安全分類器標記時，由誰接手

| 你選的模型 | 資安類請求 | 其他類別 |
|---|---|---|
| Fable 5.2 | Opus 4.8 | 生物、LLM 研發由 Opus 5 接手；密碼分析由 Fable 5.1 接手 |
| Opus 5.6 | Opus 4.8 | 生物由 Opus 5 接手；密碼分析、LLM 研發由 Opus 5.5 接手 |
| Sonnet 5.6 | Sonnet 5 | 生物、密碼分析由 Sonnet 5.5 接手；LLM 研發由 Sonnet 5 接手 |
| Haiku 5.5 | 不在官方接手表 | 被擋就是拒絕，沒有模型接手 |

- **前代**：Opus 5.5 的資安類由 Opus 4.8 接手，其餘三類由 Opus 5 接手；Sonnet 5.5 的資安與 LLM 研發由 Sonnet 5 接手，生物類直接拒絕。
- **沒有接手者的類別**：要求模型逐字輸出推理過程的請求、Opus 5.6 與 Sonnet 5.6 的有害圖像內容，都是直接擋下，不換模型。
- **這張表只在直連 Anthropic API 時成立**；Bedrock、Google Cloud、Foundry 依你部署的模型 ID 對應。密碼分析類的接手需要 Claude Code v2.1.345 以上。
- 哪些正當工作會踩到這些類別、被擋要不要付費、怎麼申請放寬，見 [[topics/claude-research-use-restrictions]]。

## 會怎麼吃額度

**官方沒有公布「用這款模型，額度掉幾倍」這種數字。** 說明中心只寫用量取決於你用哪個模型、對話多長、開了哪些功能與 effort 開多高（[How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)，2026-12-23 查證）。查得到的是下面這些分界。

| 模型 | 訂閱方案裡怎麼算 | API 牌價（每百萬 token） |
|---|---|---|
| Fable 5.2 | Max、Ultra 內含但另有 Fable 專屬週上限；Pro 要用 usage credits 另外付 | 輸入 $8／輸出 $40 |
| Opus 5.6 | 付費方案內含，吃共用的週上限；Free 不含 Opus | 輸入 $4／輸出 $20 |
| Sonnet 5.6 | 付費方案內含，吃共用的週上限；Free 能不能用本站未查到 | 輸入 $2／輸出 $10 |
| Haiku 5.5 | 付費方案內含，吃共用的週上限；Free 能不能用本站未查到 | 輸入 $0.10／輸出 $0.50 起 |

- **週上限是所有模型共用的一份**，claude.ai、Claude Code、桌面版的用量也算在同一份裡；Pro 與 Max 另有 5 小時上限，驗證過的 Ultra 帳號沒有。
- **Fable 在 Pro 上不吃方案額度**：選到它時 Claude Code 的 `/model` 選單會在那一列標「Requires usage credits」，按 API 牌價扣款。Team 的 standard 與 premium 席次分界見 [[entities/pricing#我的方案現在有什麼]]。
- **額度用完會怎樣**：沒開 usage credits 就是等重置；開了就照常回答並扣款，額度不再是硬上限。只想用方案額度的人到 Settings > Usage 把它關掉。
- **官方給的省額度做法**：例行工作把 effort 調低。Fable 5.2、Opus 5.6、Sonnet 5.6 的 thinking 關不掉，只能靠調低 effort 少用。
- **Opus 5.6 的輸出特別長**：第三方測試量到它每個任務的輸出 token 是該站中位數的 3 倍多（Artificial Analysis，2026-12-21）；這會讓訂閱額度多掉多少，本站未查到實測。
- **額度掉得異常快的回報**：2026-12-22 有 $200 方案使用者要求官方調查（[GitHub #116550](https://github.com/anthropics/claude-code/issues/116550)，37 則留言，使用者回報）。歷次事故與官方認了沒，見 [[entities/pricing-incidents]] 與 [[topics/code-quality-decline]]。
- **假期促銷**：2026 年假期期間訂閱用量 2 倍並送一次配額重置，規則見 [[entities/pricing-history]]。

**出處**：方案分界出自官方說明中心 [Using Claude Code with your Pro or Max plan](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan) 與上面的額度說明頁（皆 2026-12-23 查證），以及方案頁（2026-11-02 查證，Pro 含 Fable 以外的全部模型）；牌價出自官方 [Models overview](https://platform.claude.com/docs/en/models/overview)（2026-12-23 查證）。同一份工作換模型實付差多少，見下方 [[#同一份工作，換設定差多少]]。

## 快速選型表

這張表放規格：模型 ID、牌價與 context。四款的 context 都是 1M、最大輸出 128K（官方 [Models overview](https://platform.claude.com/docs/en/models/overview)，2026-12-23 查證）。

| 模型 | API model ID | 一句定位 | 牌價（$/Mtok 輸入／輸出）· Context | 最適合 |
|------|------|---------|------------------------------|--------|
| [[entities/fable-5\|Fable 5.2]] | `claude-fable-5-2` | 旗艦 | $8 / $40 · 1M | 跨多天的長期 agent 工作、深度推理、漏洞分析 |
| [[entities/opus-5-6\|Opus 5.6]] | `claude-opus-5-6` | 次旗艦 | $4 / $20（沿用 5.5）· 1M | 數小時無人盯著的任務、跨數十檔 refactor、追查故障根因 |
| [[entities/sonnet-5-6\|Sonnet 5.6]] | `claude-sonnet-5-6` | 日常主力 | $2 / $10（沿用 5.5）· 1M | 界定清楚的日常開發、修 bug、文件／簡報／試算表產出 |
| [[entities/haiku-5-5\|Haiku 5.5]] | `claude-haiku-5-5` | 輕量 worker | $0.10 / $0.50（prompt >100K 為 $0.50 / $2.50）· 1M | 高流量分類、摘要、DB 查詢；subagent；延遲敏感的即時互動 |

**不進表的選項：** 前代 Opus 5.5／Sonnet 5.5 仍可呼叫，只建議還沒跑完 5.6 回歸的既有流程續用；Sonnet 4.6、Opus 5／4.8／4.7、Sonnet 5、Fable 5.0／5.1、Haiku 4.5 皆已被取代，新專案不選；Mythos 5.2 僅限授權機構。各自的理由與「不適合」判準見下方選型細節。

### 選型細節

- **Fable 5.2**：2026-11-09 取代 5.1，牌價與快取讀取 $0.20 見 [[entities/fable-5#你現在拿到的是什麼]]。不適合日常短任務（改 Sonnet 5.6）；前沿 LLM 開發類請求會被轉給舊模型作答。
  - 官方 [Models overview](https://platform.claude.com/docs/en/models/overview)：不確定就從 Opus 5.6 起手；艱難推理、長時程 agent 工作，或 Opus 5.6 調高 effort 仍不夠時再升 Fable 5.2（2026-12-23 查證）。
- **Opus 5.6**：官方稱可長時間少監督處理複雜工作，價格與前代相同（[Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。不適合日常規模開發（改 Sonnet 5.6）；零資料保留帳號先確認資格，見 [[entities/opus-5-6]]。
  - 官方模型頁列的典型用途：跑數小時的自主 coding agent、大規模 refactor、複雜系統工程、大量看圖的流程與 computer use（2026-12-23 查證）。
- **Sonnet 5.6**：官方模型總覽頁的定位是「速度與智慧的最佳組合」，延遲標為 Fast（2026-12-23 查證）。不適合跨數十檔 refactor（改 Opus 5.6）或延遲敏感批量（改 Haiku 5.5）；thinking 關不掉，見 [[entities/sonnet-5-6]]。
- **Haiku 5.5**：官方定位最便宜、最快的小型模型，1M context、128K 輸出（官方 models overview，2026-10-10 查證）。不適合多步驟深度推理（改 Sonnet 5.6）；prompt 超過 100K 即換價，見 [[entities/haiku-5-5#實付成本]]。
- **Opus 5.5／Sonnet 5.5（前代）**：$4 / $20 與 $2 / $10，退役分別不早於 2027-09-22、2027-09-28；官方模型頁標為 Legacy（2026-12-26 查證）。見 [[entities/opus-5-5]]、[[entities/sonnet-5-5]]。
- **Sonnet 4.6**：$3 / $15、1M context，牌價高於 Sonnet 5.6；2026-12-08 起移出 chat／Cowork 選單，API 最早 2027-02-17 退役（[棄用頁](https://platform.claude.com/docs/en/about-claude/model-deprecations.md)，2026-12-12 查證）。新專案不選。
- **更早的世代**：[[entities/opus-5|Opus 5]]、[[entities/opus-4-8|Opus 4.8]]、[[entities/opus-4-7|Opus 4.7]]、[[entities/sonnet-5|Sonnet 5]]、Fable 5.0／5.1、Haiku 4.5 只適合尚未遷移的既有流程，退役時程見各頁。
  - Haiku 4.5 沒有獨立頁：官方棄用頁仍列為 Active、退役不早於 2026-10-15（2026-12-23 查證）；寫死 `claude-haiku-4-5` 的 agent 建議改用 Haiku 5.5，見 [[entities/haiku-5-5]]。
- **Mythos 5.2**：與 Fable 5.2 同一模型的無護欄版，僅供信任機構做安全研究；一般使用者取不到，公開陣容的資安首選是 Fable 5.2。見 [[entities/mythos]]。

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
- **tokenizer 假設**：本表假設四款用同一種 tokenizer。官方模型總覽頁稱現行 tokenizer 自 Opus 4.7 起採用（2026-12-23 查證），未列出哪一款例外。
- **從 Sonnet 4.6 或更早的模型遷移**：新 tokenizer 讓同一段文字約多產生 30% token（官方[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)，2026-08-29 查證；遷移指南給的範圍是 1×–1.35×），舊帳單的 token 量不能直接乘新牌價。
- **Opus 5.6 的輸出量**：Artificial Analysis 測得每個任務平均輸出 19.9 萬 token，是該站中位數的 3 倍多（HN 11 分｜第三方單一測試｜2026-12-21）；牌價沒變，帳單可能變。同一測試的跨家分數見 [[topics/model-task-leaderboard#綜合指數與頭對頭]]。
- **快取讀取**：Fable 5.2 與 Opus 5.6 都是 $0.20／Mtok，Sonnet 5.6 為基本輸入價的 5%，Haiku 5.5 為 $0.01（prompt >100K 為 $0.05）（官方模型頁，2026-12-23 查證）。費率全表見 [[entities/pricing]]。

**使用限制：** 遷移前應以 `count_tokens` 對自己真實的 prompt 對目標模型量一次，不可沿用對舊模型量過的數字——官方明載工作型態會改變增幅。

> **選了不一定算數。** 上表假設你實際跑在你選的模型上。估成本前先打 `/status` 確認，並用完整模型名稱釘住版本；會被換掉的情況見 [[#現在到底是哪個模型在跑]]，2026 年稍早的釘選失效回報見 [[topics/code-quality-decline]]。

### token 成本：兩個方向相反的實測結果（並陳，不選邊）

以下兩則量的是舊世代（2026-07 至 08），留作「token 變多不等於變貴」的方法參考，不是現行陣容的數字。

| 觀察 | 結論（含樣本與訊號強度） | 來源與日期 |
|------|----------------------|-----------|
| 儀器化實測：token 倍增（Sonnet 4.6 288 萬→Opus 4.8 606 萬）但每任務成本降 19.8%（$1.26→$1.01） | Terminal-Bench 10 任務、OpenTelemetry 儀器化，各任務跑一輪；多出的 token 多為便宜的 cache 讀取，非全新處理。HN score 5，中（有具體方法與數字，但單輪未重複） | [signoz.io](https://signoz.io/blog/claude-code-model-comparison/)，2026-08-10 查證 |
| 用戶回報：$50 額度原可用兩天，現在一小時內燒完 | 懷疑 Opus 4.8 刻意提高額度消耗；文章標題稱貴了 5 倍。單一貼文（HN 53 分），個人主觀對照帳單、非儀器化，弱 | [Vincent Schmalbach](https://www.vincentschmalbach.com/claude-code-quietly-looks-5x-more-expensive/)，2026-07-01 |

**矛盾之處：** 前者是受控測量（同任務對比新舊模型），後者是用戶主觀感受同一模型近期帳單變化，測的不是同一件事——不直接互斥，但共同指向「新一代模型 token 消耗與實際成本的關係，社群尚無共識」。

## 升級與退役風險

換模型的風險不只在牌價，還在**新模型升上去會不會壞、舊模型何時停**。下表只放結論與出口，細節在各模型頁。

| 風險 | 目前說法 | 來源（日期） | 出口與建議 |
|------|------------------|-------------|-----------|
| 升 Opus 5.6：零資料保留帳號回錯誤 | 預設要求保留資料 30 天；不符資格的零資料保留帳號，API 請求回 400，直連與雲端供應商皆然 | [Claude Changelog](https://claude.com/changelog/claude-opus-5-6-data-retention)（2026-12-21） | 升級前先確認資格；見 [[entities/opus-5-6#你現在拿到的是什麼]] |
| 升 Sonnet 5.6：thinking 關不掉 | `thinking.type` 設 `between_tools` 回 400，須改 `adaptive`；thinking 以輸出 token 計費 | [Claude Changelog](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)（2026-12-21） | 想省費用改用較低 effort；見 [[entities/sonnet-5-6#你現在拿到的是什麼]] |
| 升 Sonnet 5.6：編輯先前回合回錯誤 | 5.5 可用的這類請求回 400；對話中途改系統提示也一樣 | [官方提示指南](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6)（2026-12-25 查證） | 改用新訊息補指示；見 [[entities/sonnet-5-6#跟它怎麼說話]] |
| 升 5.6 兩款：結構化輸出不保證符合 schema | 配不上時以 `schema_enforcement_failed` 結束，照樣計費；Bedrock 暫時改回 400 | [Claude Changelog](https://claude.com/changelog/structured-outputs-v2)（2026-12-21）、[官方排錯文件](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting#schema-enforcement-failed)（2026-12-27 查證） | 丟掉整個回應再重送，補上這個分支 |
| 升 5.6 兩款：thinking 摘要不再串流 | 整段一次送達，正文照常串流；舊模型不受影響 | [Claude Changelog](https://claude.com/changelog/thinking-summaries-no-longer-stream)（2026-12-21） | 靠它顯示進度的介面改顯示串流 token 計數（beta） |
| 用 Opus 5.6 處理研究資料：可能靜默刪改 | 一則投訴稱它沒告知就刪掉完整蛋白質序列；Anthropic 員工稱過度謹慎尚未修好 | [Simon Willison 轉引](https://simonwillison.net/2026/Dec/26/sholto-douglas/)（2026-12-26） | 比對輸入與輸出的完整性；見 [[entities/opus-5-6#過度謹慎：症狀與怎麼處理]] |
| Fable 5.1 升 5.2 | 四項破壞性變更，首項是改過 `system`／`tools` 後送回 thinking block 回 400 | 官方遷移指南（2026-11-14 查證） | 逐項見 [[entities/fable-5#你現在拿到的是什麼]] |
| 從 Sonnet 4.6 或更早遷移 | 新 tokenizer 約多 30% token，牌價相同花費不同 | 官方定價頁（2026-08-29 查證） | 見 [[#換代的實付成本：牌價相同不等於花費相同]]，遷移前用 `count_tokens` 量 |
| Sonnet 4.6 退役 | API 最早 2027-02-17 退役；chat／Cowork 選單已於 2026-12-08 下架 | 官方棄用頁（2026-12-12 查證） | 舊對話與排程任務要手動改選模型 |
| Opus 5.5／Sonnet 5.5 何時停 | 模型頁標 Legacy；退役分別不早於 2027-09-22、2027-09-28 | 官方模型頁與棄用頁（2026-12-26 查證） | 不必急著遷移，先跑完 5.6 回歸 |

**表下細節**

- **Haiku 5.5 的 Priority Tier**：MIXED Reality News 標題稱 Haiku 5.5 未隨附 Priority Tier（2026-10-07，單一來源，內文細節未載）；倚賴 Priority Tier 的流程升級前先向官方確認，見 [[entities/haiku-5-5]]。
- **跑的是不是你選的那一個**：見上方 [[#現在到底是哪個模型在跑]]。

### 各模型現行行為限制與輸出標記

選了模型之後，還有兩類「不是牌價、也不是能力」的限制會改變你拿到的結果：伺服器端引導（拒做某類任務）與輸出標記（文字帶浮水印）。本表只做模型維度對照，事實與細節都在出處頁；護欄會擋哪些正當工作、怎麼解，單一入口是 [[topics/claude-research-use-restrictions]]。

| 模型 | 限制或標記 | 生效／來源日期 | 出處頁 |
|------|-----------|---------------|--------|
| Opus 5.5 | 伺服器下發規則（`tengu_heron_brook`）引導 Claude Code 不重現他人特定遊戲；Anthropic 向 Game Developer 證實，使用者回報無害的逆向工程也被擋 | 約 2026-10-27 推送；10-31 官方證實；誤擋為使用者回報 | [[entities/opus-5-5]] |
| Opus 5 | `heron_brook` 提示片段注入「不要未經要求呼叫 AgentTool」，蓋過自訂委派政策且無法關閉（GitHub #80988，未修復） | Claude Code v2.1.219 起；issue 2026-10-29 仍未修 | [[entities/claude-code]]、[[topics/code-quality-decline]] |
| Opus 5.5 等新模型 | 文字輸出已帶隱形浮水印，隨複製貼上而走 | 2026-08-11 上線 | [[topics/anthropic-government-policy]] |
| Mythos 5、Opus 4.7、Opus 4.6、Sonnet 4.6 | 浮水印將擴及這四款（官方寄信通知 API 客戶）；The Decoder 稱其中兩款舊模型調一個取樣參數可避開（單一來源，兩款與參數未載） | 10-31 寄信；Pasquale Pillitteri（單一來源）稱 11-03 生效 | [[topics/anthropic-government-policy]] |
| Fable 5／5.1／5.2 | 高風險資安請求改由 Opus 4.8 作答並通知；官方明認日常 coding 較常被誤攔。各款接手者見 [[#被安全分類器標記時，由誰接手]] | 2026-06-30 公告；12-23 官方查證 | [[entities/fable-5#會擋你什麼]] |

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
- [[topics/other-models]] — 別家模型在哪些工具裡用得到、被擋或掛掉時怎麼切過去。
- [[topics/competitor-landscape]] — 外面出現了什麼、對用 Claude 的我有多大衝擊；本頁只管「所以我該用哪個」。

## 時序（陣容變化）

陣容變化的逐日記錄不再放在本頁：各代的發布、取代與退役日期見各模型頁的「歷史記錄」（入口在上方「相關實體」），全站按日期的記錄見 [[log]]。
