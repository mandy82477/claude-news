---
page: "entities/opus-5-5"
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
inbound_links: 39
attribution_count: 48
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
# Claude Opus 5.5

**類型：** model
**狀態：** active
**領域：** 🤖 模型
**別名：** claude-opus-5-5
**首次出現：** 2026-09-23（本站收錄；官方發布日 2026-09-22）
**最後更新：** 2026-12-26
**最後新聞更新：** 2026-12-22

> **Opus 5.6 正式發布**（2026-12-22）
> 11-25 傳言成真：Anthropic 12-21 發布 [[entities/opus-5-6|Opus 5.6]]，稱改進優於本頁模型、價格相同；完整內容見該頁。

---

## 現況

Opus 5.5 已被 [[entities/opus-5-6|Opus 5.6]] 取代：新專案選 5.6，價格相同；還沒跑完 5.6 回歸的既有流程可以續用。

| 你會問 | 答案 |
|---|---|
| 還能不能用 | 可以。官方模型頁標為 Legacy，退役不早於 2027-09-22（2026-12-26 查證）；Enterprise 方案的 Claude Code 預設仍是它 |
| 該換到哪 | [[entities/opus-5-6\|Opus 5.6]]（2026-12-21 發布）。達不到 5.6 資料保留要求的組織，官方建議留在 5.5 |
| 換過去額度會怎樣 | 牌價相同，訂閱裡一樣吃共用的週上限；但 5.6 每個任務的輸出 token 較多，用量可能上升，官方沒給數字 |
| 換過去行為會怎樣 | 三項會出錯的變更，另外擋得更多：密碼學與數學研究、LLM 預訓練研究。見 [[entities/opus-5-6#你現在拿到的是什麼]] |
| 沒選它也會遇到它 | 用 Opus 5.6 時，密碼分析與 LLM 研發類請求被標記會改由它作答；開著 fast mode 的新 session 也可能從它開始。見 [[topics/model-comparison#現在到底是哪個模型在跑]] |
| 模型 ID 與牌價 | `claude-opus-5-5`；輸入 $4／輸出 $20（每百萬 token），快取讀取 $0.20 |
| 這頁還值得看什麼 | 官方基準表與「降智觀感」爭議留在本頁；prompt 寫法 5.6 沿用本頁「跟它怎麼說話」，只改官方點名的幾處 |

**2026-12-22 最新**：11-25 的 Opus 5.6 傳言於 12-21 證實——Anthropic 發布 [[entities/opus-5-6|Opus 5.6]]，官方稱改進優於 Opus 5.5、價格相同；完整發布細節見該頁。[官方模型頁](https://platform.claude.com/docs/en/models/opus-5-5/overview)現標為 Legacy，棄用頁狀態欄仍寫 Active（2026-12-26 查證）。

定價與方案內含見 [[entities/pricing]]，這份工作該用哪個模型見 [[topics/model-comparison]]，資安防護機制與安全爭論脈絡見 [[topics/ai-agent-safety]]。

---

## 你現在拿到的是什麼

> 本表比的是 Opus 這一代（5 vs 5.5）；資料截至 2026-09-23（官方 GitHub changelog、官方 models overview（2026-09-23 查證））。一格一個換代時會問的問題，兩欄是兩代的答案。

| 這一格 | Opus 5（Legacy） | Opus 5.5（前代） | 官方出處（查證日） |
|---|---|---|---|
| 現在誰是預設 | 否，Claude Code v2.1.280 起改預設 Opus 5.5 | 只剩 Enterprise 方案的 Claude Code 預設；其他方案與 API 已由 [[entities/opus-5-6\|Opus 5.6]] 接手 | GitHub `v2.1.280` changelog；官方 Claude Code 模型設定文件（2026-12-23 查證）|
| 牌價（輸入／輸出，每百萬 token）| $5 ／ $25 | $4 ／ $20（快取讀取 $0.20，為基礎輸入價 5%）| 官方 GitHub changelog；官方 models overview（2026-09-23 查證）|
| 知識截止 | 2026-05 | 2026-06（官方稱「可靠」知識截止）| 官方 models overview（2026-09-23 查證）|
| 會不會停掉 | 已改列 Legacy，退役**不早於 2027-07-24**（沿用既有查證值） | 退役**不早於 2027-09-22** | 官方 models overview（2026-09-23 查證）|
| 從舊代升上去會壞什麼 | —（基準世代） | **thinking 不可再關閉**（官方：no longer available with thinking switched off）；08-31 後新 API 帳號套 preserved thinking 反蒸餾 | 官方發布文（2026-09-25 查證）|
| 官方推薦拿它做什麼 | 已不再是預設 Opus | 官方稱多數工作表現追平 Fable 5.1；未另列「何時該升 Fable 5.1」的分界 | 官方發布文（2026-09-23 查證）|
| 我的方案能不能用 | 同右，兩代同一套方案規則 | 發布時 Pro／Max／Team／Enterprise／API 皆為預設 Opus；Team standard 依 [[entities/pricing]]「同 Pro」慣例推得，官方未逐一列出 | 官方 models overview（2026-09-23 查證）|

**表下細節**

- **牌價降 20%，官方稱「運算成本降 40%」**：$5→$4、$25→$20 皆為降 20%；官方發布文另稱「costs 40% less to run than Opus 5」，兩個數字口徑不同（前者為牌價降幅，後者疑似另計入速度／效率），本頁不擅自換算，並陳見下方「這些數字是誰量的」。
- **快取讀取費率低於全站慣例值**：$0.20／Mtok＝基礎輸入價的 5%（0.05×），低於一般模型的 0.1× 慣例（近似 Fable 5.1／Mythos 5.1 的 0.025× 低費率處理，但非同一數字），乘數細節見 [[entities/pricing]]。
- **Pro／Max 用量上限同步調高**（Google News／MIXED Reality News，2026-09-23 報導），與預設模型換成 Opus 5.5 同批發生，實際換算後的每次執行成本是否也同步變化，本頁未見官方數字，暫不下結論。

---

## 跟它怎麼說話

官方 prompting 指南：[Prompting Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5)（查證 2026-10-03）。

- **effort 預設 `medium`（Opus 5 是 `high`），且同一級它比 Opus 5 想更多**：官方測試 `medium` 追平或超過 Opus 5 的 `high`，而沿用 Opus 5 的 effort 值換到的是更長的回合與更多 output token；要少想就降級，官方明說降 effort 比用提示叫它少想可靠。
- **要刪系統提示裡「think carefully before answering」這類句子**：模型自己決定想多久，官方在聊天產品實測刪掉該行讓回覆更早開始、品質無明顯下降。
- **原本跑 `thinking: disabled` 的整合要改從 `low` 起量，並刪掉「把推理寫進回覆」當替代品的指令**：那類提示會吃 `reasoning_extraction` 拒答，改設 `display: "summarized"` 從 thinking 區塊讀。
- **非監督 agent 迴圈要把「只有文字、沒有 tool call」的回合當成報告而不是完工**：它會邊做邊回報、而那種回合的 `stop_reason` 是 `end_turn`，把它當結束的 harness 會停在半路；官方建議在系統提示末端點名你不要的那幾種提早收手。
- **使用者貼進來的文字要用帶同一組隨機 id 的 `<pasted_content>` 標記並在系統提示說明**：它對間接注入的抵抗力強過任何前代 Opus，但貼上內容這一塊要靠這個標記才吃得到。

- **別再用「強制呼叫不存在的工具」換結構化輸出**：dev.to 作者回報（2026-11-03，單一來源、0 讚）原本靠逼 Claude 呼叫一個不存在的工具拿結構化輸出，Opus 5.5 不再配合，作者的解法是放棄這招（[dev.to](https://dev.to/phpboyscout/the-model-that-wouldnt-be-forced-16nc)）。要穩定的結構化輸出，改用官方 [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)。

**表下細節**

- 與相鄰世代相反的那一邊：本頁要**刪**「think carefully」，[[entities/fable-5]] 則要**加**「你在自主執行」那段；effort 旋鈕的通用建議見 [[topics/model-comparison]]「Effort dial 細節」。
- 從 Opus 5 升上來的四項破壞性 API 變更不在本節，走官方 [migration guide](https://platform.claude.com/docs/en/models/opus-5-5/migration-guide#migrating-from-claude-opus-5)。

---

## 這些數字是誰量的

> 資料截至 2026-09-25。**更正（2026-09-25，使用者提問查證）**：本節 09-23 版寫「官方未見具名基準與分數」是錯的——官方發布文有整張基準表，同時列 Fable 5.1、Opus 5、GPT-6 Astra、GPT-5.6 Sol 對照；當日僅讀到媒體轉述，未核對官方原文。

| 基準 | Opus 5.5 | Fable 5.1 | Opus 5 |
|---|---|---|---|
| Terminal-Bench 4.0 | 66.4% | 55.8% | 52.3% |
| FrontierCode v1.1（Main） | 54.4% | 50.3% | 48.0% |
| CursorBench 4.0 | 57.8% | 51.8% | 46.6% |
| GDPval-AA v2.1（Elo） | 1846 | 1735 | 1708 |
| AutomationBench | 40.0% | 31.4% | 26.9% |
| Humanity's Last Exam（tools） | 67.7% | 65.6% | 63.6% |
| Terminal-Bench-Science 0.1 | 58.7% | 52.6% | 29.0% |
| OSWorld 2.0（partial） | 81.8% | 80.7% | 74.0% |
| Chartography（tools） | 89.0% | 88.4% | 83.4% |

- **官方自己的但書**：「leads in agentic coding, computer use, and knowledge work」，但明寫實際使用上與 Fable 5.1 的差距比分數看起來小；另稱輸出比 Opus 5 快 30% 以上（[官方發布文](https://www.anthropic.com/claude-opus-5-5)，2026-09-25 查證）。
- **VentureBeat 稱「勝過 Fable 5.1、API 價格便宜 60%」**：「勝過」對得上官方表；「60%」是對 Fable 5.1 牌價（$10/$50）的比較，與官方「典型工作負載比 Opus 5 少花 40%」不是同一對照，並陳不選邊。
- **快取讀取 $0.20 是降 60%**（Opus 5 為 $0.50），與牌價降 20% 分開看。
- **HN 討論**（1,674 分，7 個來源同日交叉報導，2026-09-22）：屬互動量訊號，非能力數字。
- **社群反應正向但屬弱訊號**：[週熱門貼文](https://www.reddit.com/r/ClaudeAI/comments/1wqcara/aight_i_get_it_opus_55_is_actually_peak/)稱程式碼品質與可控性優於前代；另兩則（[複現實測](https://www.reddit.com/r/ClaudeAI/comments/1wovwao/jaw_literally_dropped_i_ran_the_prompt_from_the/)、[原展示貼文](https://www.reddit.com/r/ClaudeAI/comments/1wogab3/made_entirely_with_opus_55_321_of_openrouter_api/)）以約 $3–4 API 花費重現 Opus 5.5 專案。三則皆單則貼文、0 留言、無測試方法或量化指標，不構成獨立複測。
- **與上則相反：「降智」觀感回報，同屬弱訊號**：[週熱門貼文](https://www.reddit.com/r/ClaudeAI/comments/1wuw9bc/opus_55_nerfing_how_to_measure_how_to_spot_how_to/)稱 Opus 5.5 上線前 5–6 天在其複雜工作（自製 C++ 3D 引擎、軟體物理求解器、Blender MCP）表現穩定，近日起在原本能處理的任務上失手；未附測試方法或量化指標、0 留言，屬主觀觀感，不構成已驗證的能力下降；同類主張累計見 [[topics/code-quality-decline]]。
- **livenerf 追蹤第 29 天，仍稱「看不出被降規」**：[Day 29 貼文](https://www.reddit.com/r/ClaudeAI/comments/1xcraz9/did_they_nerf_opus_55_doesnt_look_like_it/)延續 10-03 建立的第 0 天基準線（[dev.to](https://dev.to/axrisi/is-claude-opus-55-nerfed-a-30-day-benchmark-started-the-clock-151d)，2026-09-30）與 10-14 [Day 20 更新](https://www.reddit.com/r/ClaudeAI/comments/1x606aj/are_they_nerfing_opus_55_livenerf_day_20_update/)，三則均未附具體數字或測試方法；30 天結論預計近日（約 10-24）公布，不能拿來支持或反駁上則觀感回報。
- **500 個自製時鐘創意展示**：Hacker News 讀者分享作者連續多個 Claude 對話工作階段，以 Opus 5.5 生成 500 個各具巧思的自製時鐘網頁（單一 6.3 MB HTML 檔案），作者稱為個人版「鵜鶘騎自行車」創意測試基準；屬單一創意展示，非量化基準或複測（[Show HN](https://tkgally.github.io/500-clocks/)，54 分、2 個來源，2026-10-18）。
- **跨版本重複修辭套路回報範圍擴至 Opus 5.5**（GitHub #77136，11-02 查證，累計 140 留言、578 反應）：原涵蓋 4.7、4.8、5.0 與 Fable，今日起 Opus 5.5 亦列入；issue 10-03 關閉、11-02 由發文者重開（11-08 查證），完整數字與沿革見 [[entities/opus-5]]「這些數字是誰量的」。
- **跨家分數不進本頁**：GPT-6 Astra／GPT-5.6 Sol 欄位不抄進來；跨家「誰強」見 [[topics/model-task-leaderboard]] 與 [[topics/competitor-landscape]]。
- **VentureBeat：em-dash 用量降 99%，但仍測得 2,548 處「AI 寫作特徵」**：報導稱 Opus 5.5 回覆中 em-dash（—）出現頻率較前代大幅降低、讀來更像真人，但同一批測試仍抓到 2,548 處其他「AI 寫作痕跡」；原文僅標題可讀，測試方法、樣本數與痕跡定義均未見完整記載，不採信推算（[VentureBeat](https://news.google.com/rss/articles/CBMi0wFBVV95cUxPNGpWZl9FaU93X1NjTFdHWHhmdmZlX3pLd3FDT2NxX0FZY2JKM1NZb1dZSUM5d1NsRUhUSjdOb3BFWGxNZmlBV2VpbTRXOHF3TWVMLWc0WmVxZnVKZkFDdGtzaDdnN0xGeGZGcl9yYTRoLXRtaUhBU1FranZGVUVVVS1jLWVrdVJ6NGhCMy1CRC1ndUlOenFwUFc0QjExdzVTOFBkT1FueFUyNlMwNVhWYTJ5eE51ZE5YNEZyM0JnVERqazNpbTFsMnhwd2VvU2RLV3FV?oc=5)，2026-09-30）

**所以呢**：官方有具名基準表且全項領先前代；要看的是社群獨立複測，目前還沒有。

---

## LiveNerf／降智觀感

社群對「Opus 5.5 是否被悄悄降規」的說法兩邊都有，全是主觀貼文、互動近 0；**到 2026-10-24 為止沒有前後對照數據，30 天期滿也沒有公布結論。**

- **LiveNerf 是什麼**：社群的即時基準測試，目標是追蹤 Opus 5.5 表現是否隨時間變化；dev.to 2026-09-30 貼文稱已建立第 0 天基準線、連測 30 天（[dev.to](https://dev.to/axrisi/is-claude-opus-55-nerfed-a-30-day-benchmark-started-the-clock-151d)，3 讚）。起算日由 10-22 的「第 29 天」反推約為 09-23 至 09-24（推論）。
- **看不出降規**：r/ClaudeAI 週熱門貼文 10-22「第 29 天」更新稱 Doesn't look like it；0 留言，未附數字或題組（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1xcraz9/did_they_nerf_opus_55_doesnt_look_like_it/)）。
- **推理品質驟降**：r/ClaudeCode 10-18 貼文問是否有人遇到 Opus 5.5 推理品質突然下滑，作者自承 LLM 有變異；0 留言，僅見標題與開頭兩句（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1x93vw9/anyone_else_experiencing_a_sudden_drop_in_opus/)）。
- **期滿結論**：原預計 10-24 前後公布；截至 10-24 日報與原料包沒有結論貼文，題組與評分方法也從未公開，兩邊都無法驗證。
- **風格變了，像另一款模型**（11-02）：r/ClaudeCode 單一貼文稱 Opus 5.5 說話像 ChatGPT 4o；0 留言、sort=new 分數不可信，方向與同日 GitHub #77136 跨版本修辭套路回報接近，但各自單一訊號，不構成同一驗證（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1xm7ksq/is_opus_55_suddenly_dumb_again/)）。
- **相反的正向回饋**（10-28）：r/ClaudeCode 週熱門貼文稱 Opus 在兩個複雜專案的設計、規劃、實作到部署都近乎完美；無具體案例或分數（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1xi0b7c/has_anyone_else_noticed_that_opus_has_become/)，週熱門）。
- **尖峰時段降級說**（11-13）：r/ClaudeCode 單一貼文稱寧要不會變的弱模型，也不要尖峰時段被降級的強模型；0 留言，未附量測（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1xve1u7/id_rather_have_a_weaker_model_that_never_changes/)）。同週 Fable 5.2 的同類回報見 [[topics/code-quality-decline#Fable 5.2 額度與 context 體感（2026-11-09 起）]]。

兩則方向相反的貼文不能互相抵銷，也不構成能力變化的證據。同類主張的累計與自行量測方法見 [[topics/code-quality-decline]]。

- **HN 彙整貼文「A flood of reports」**（11-08）：列出四則 Reddit 貼文稱近兩週「降規」回報增多，HN 23 分、2 個來源；彙整者未附測試方法或官方說明，不構成獨立複測，連結見下方「參考來源」（[Hacker News](https://news.ycombinator.com/item?id=50419019)，2026-11-08）。

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥🔥（HN 1,674 分，發布日；2026-12-05 降溫，近 4 週日報零提及）|
| 試用價值 | 已是前代：新專案選 [[entities/opus-5-6\|Opus 5.6]]，還沒跑完 5.6 回歸的既有流程可續用 |
| 最適合 | 官方定位同 Opus 5（數小時無人盯著的編碼任務、跨數十檔 refactor）|
| 不適合 | 見 [[topics/model-comparison#快速選型表]] 下的選型細節 |

> 本表跟著 [[feature-radar]] 全覽表走；最新熱度以 [[feature-radar]] 為準。

---

## 核心功能

- **1M context、128K 最大輸出**（官方 models overview，2026-09-23 查證）
- **SDK 支援**：`anthropic-sdk-python` v1.8.0 新增 `claude-opus-5-5` 支援（2026-09-22 上架）
- **Claude Code 整合**：v2.1.280 新增 Opus 5.5 並設為預設 Opus；同批版本亦為全螢幕模式更多清單加入滑鼠支援（與模型本身無關，見 [[entities/claude-code]]）

---

## 相關議題

- [[entities/opus-5-6]] — 新代，2026-12-21 發布
- [[entities/opus-5]] — 前代次旗艦，官方已改列 Legacy，仍可用
- [[entities/fable-5]] — 現任旗艦；官方稱 Opus 5.5 多數工作表現與其追平
- [[entities/mythos]] — 同權重無護欄版
- [[entities/sonnet-5-6]] — 現行 Sonnet，日常規模開發首選
- [[entities/pricing]] — 牌價 $4／$20、快取讀取費率、Pro／Max 用量上限調高
- [[topics/model-comparison]] — 這份工作該用哪個模型、換一個實付差多少
- [[topics/model-task-leaderboard]] — 跨家排名，現在誰在前面
- [[topics/competitor-landscape]] — 同日 GPT-6 Sol／Luna 發布的價格戰脈絡
- [[topics/ai-agent-safety]] — 資安防護機制強化與安全爭論脈絡
- [[entities/claude-code]] — v2.1.280 完整改動
- [[entities/claude-code-known-issues]] — 遊戲複製限制官方鬆綁進度、已知問題狀態
- [[feature-radar]] — 這禮拜官方動了什麼、熱度現在幾格

## 參考來源

- [Claude Opus 5.5 官方發布文](https://www.anthropic.com/claude-opus-5-5)（2026-09-22）
- [[anthropics/claude-code] v2.1.280](https://github.com/anthropics/claude-code/releases/tag/v2.1.280)（2026-09-22）
- [anthropic-sdk-python v1.8.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.8.0)（2026-09-22）
- [MIXED Reality News：Claude Opus 5.5 undercuts Opus 5 at $4 per million tokens, and Pro and Max limits go up](https://mixed-news.com/en/claude-opus-5-5-price-4-per-million-tokens-usage-limits/)（2026-09-23）
- [VentureBeat：Anthropic releases Claude Opus 5.5, beating Fable 5.1 on key agentic benchmarks at 60% cheaper API price](https://venturebeat.com/technology/anthropic-releases-claude-opus-5-5-beating-fable-5-1-on-key-agentic-benchmarks-at-60-cheaper-api-price)（2026-09-22）
- [Fortune：What AI slowdown? OpenAI, Anthropic release dueling models as price wars heat up](https://fortune.com/2026/09/22/what-ai-slowdown-openai-anthropic-release-dueling-moreaffordable-models-as-ai-price-wars-heat-up/)（2026-09-22）
- [The Verge：Anthropic launches Claude Opus 5.5 with stricter safeguards for cybersecurity](https://www.theverge.com/ai-artificial-intelligence/998868/anthropic-claude-opus-5-5-cybersecurity)（2026-09-22）
- [The New York Times：Anthropic Releases a New A.I. Model, Opus 5.5, Amid Safety Debate](https://www.nytimes.com/2026/09/22/technology/anthropic-ai-model-safety.html)（2026-09-22）
- [Simon Willison：Claude Opus 5.5, GPT-6 Sol, GPT-6 Luna, and a new price war](https://simonwillison.net/2026/Sep/22/opus-and-sol-and-luna/)（2026-09-22）
- [Reddit r/ClaudeAI：Aight I get it, Opus 5.5 is actually peak](https://www.reddit.com/r/ClaudeAI/comments/1wqcara/aight_i_get_it_opus_55_is_actually_peak/)（週熱門，2026-09-26）
- [Reddit r/ClaudeAI：Jaw literally dropped...](https://www.reddit.com/r/ClaudeAI/comments/1wovwao/jaw_literally_dropped_i_ran_the_prompt_from_the/)（週熱門，2026-09-24）
- [Reddit r/ClaudeAI：Made entirely with Opus 5.5 + $3.21 of OpenRouter API usage](https://www.reddit.com/r/ClaudeAI/comments/1wogab3/made_entirely_with_opus_55_321_of_openrouter_api/)（週熱門，2026-09-23）
- [Google News/VentureBeat：Claude Opus 5.5 uses em-dashes 99% less often and sounds more human — but still exhibits 2,548 AI writing tells](https://news.google.com/rss/articles/CBMi0wFBVV95cUxPNGpWZl9FaU93X1NjTFdHWHhmdmZlX3pLd3FDT2NxX0FZY2JKM1NZb1dZSUM5d1NsRUhUSjdOb3BFWGxNZmlBV2VpbTRXOHF3TWVMLWc0WmVxZnVKZkFDdGtzaDdnN0xGeGZGcl9yYTRoLXRtaUhBU1FranZGVUVVVS1jLWVrdVJ6NGhCMy1CRC1ndUlOenFwUFc0QjExdzVTOFBkT1FueFUyNlMwNVhWYTJ5eE51ZE5YNEZyM0JnVERqazNpbTFsMnhwd2VvU2RLV3FV?oc=5)（2026-09-30）
- [Reddit r/ClaudeAI：Opus 5.5 nerfing - how to measure, how to spot, how to sue](https://www.reddit.com/r/ClaudeAI/comments/1wuw9bc/opus_55_nerfing_how_to_measure_how_to_spot_how_to/)（週熱門，2026-10-01）
- [dev.to：Is Claude Opus 5.5 nerfed? A 30-day benchmark started the clock](https://dev.to/axrisi/is-claude-opus-55-nerfed-a-30-day-benchmark-started-the-clock-151d)（2026-09-30）
- [Simon Willison：Scrimshaw Jukebox](https://simonwillison.net/2026/Oct/6/scrimshaw-jukebox/)（2026-10-06）
- [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15)（GitHub Search，550 星，2026-10-09）
- [Reddit r/ClaudeAI：Are They Nerfing Opus 5.5? Livenerf Day 20 update](https://www.reddit.com/r/ClaudeAI/comments/1x606aj/are_they_nerfing_opus_55_livenerf_day_20_update/)（週熱門，2026-10-14）
- [Show HN：500 clocks in one 6.3 MB HTML file by Opus 5.5](https://tkgally.github.io/500-clocks/)（HN 54 分，2026-10-18）
- [Game Developer：Anthropic orders AI tool Claude to stop remaking video games](https://www.gamedeveloper.com/programming/anthropic-appears-to-have-ordered-ai-tool-claude-to-stop-remaking-video-games)（HN 29 分，2026-10-31）
- [Tom's Hardware：Anthropic's Claude AI blocks video game cloning and reverse-engineering](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropics-ai-model-is-now-blocking-attempts-at-video-game-recreation-and-cloning-users-also-claim-non-malicious-generic-reverse-engineering-tasks-are-blocked)（2026-10-31）
- [Wccftech：Claude Code Game Restrictions Target Clones](https://wccftech.com/claude-code-game-restrictions-target-clones-but-developers-say-legitimate-projects-are-being-blocked/)（2026-10-31）
- [Mashable：Anthropic takes steps to block Claude from reverse-engineering video games](https://mashable.com/tech/anthropic-takes-steps-to-block-video-game-cloning-and-reverse-engineering)（2026-10-31）
- [TweakTown：vibe-coded game ports 限制](https://www.tweaktown.com/news/114429/anthropic-is-going-after-the-rise-of-vibe-coded-game-ports-with-new-claude-code-restrictions/index.html)（2026-10-31）
- [IGN：Anthropic Updates Claude Opus in Attempt to Stop Game Clones](https://www.ign.com/articles/anthropic-blocks-ai-game-clones-in-claude-opus-update)（2026-10-31）
- [TechPowerUp：Anthropic Bans AI Game Clones and Reverse Engineering With Claude](https://www.techpowerup.com/354351/anthropic-bans-ai-game-clones-and-reverse-engineering-with-claude)（2026-10-31）
- [joeseesun/opus-video-prompts](https://github.com/joeseesun/opus-video-prompts)（GitHub Search，503 星，2026-10-20）
- [Reddit r/ClaudeAI：Did they nerf Opus 5.5? Doesn't look like it. LiveNerf day 29 update](https://www.reddit.com/r/ClaudeAI/comments/1xcraz9/did_they_nerf_opus_55_doesnt_look_like_it/)（週熱門，2026-10-22）
- [[news/2026-09-23]]
- [[news/2026-09-27]]
- [[news/2026-09-30]]
- [[news/2026-10-01]]
- [[news/2026-10-06]]
- [[news/2026-10-09]]
- [[news/2026-10-16]]
- [[news/2026-10-18]]
- [[news/2026-10-20]]
- [[news/2026-10-31]]
- [GitHub Issue #77136：repetitive rhetorical tics, now spanning Opus 5.5](https://github.com/anthropics/claude-code/issues/77136)（2026-11-02 查證）
- [Reddit r/ClaudeCode：Is Opus 5.5 suddenly dumb again?](https://www.reddit.com/r/ClaudeCode/comments/1xm7ksq/is_opus_55_suddenly_dumb_again/)（2026-11-02，無週熱門標記，score 不可信）
- [Reddit r/ClaudeCode：Has anyone else noticed that Opus has become nearly perfect?](https://www.reddit.com/r/ClaudeCode/comments/1xi0b7c/has_anyone_else_noticed_that_opus_has_become/)（週熱門，2026-10-28）
- [[news/2026-11-02]]
- [Reddit r/ClaudeAI：Opus 5.5 surviving the entire October AI release cycle 😂](https://www.reddit.com/r/ClaudeAI/comments/1xlkghv/opus_55_surviving_the_entire_october_ai_release/)（週熱門，2026-11-02）
- [[news/2026-11-03]]
- [Google News/PCMag UK：Claude Won't Clone Games Anymore. I Spent a Weekend Finding Out What It Will Do](https://news.google.com/rss/articles/CBMirAFBVV95cUxOYjJUSXJXVktURzV3ZUdESE1uQm5ycWRmaGFUS055c1BHX0M1M29LTkZxalJiWURldS1GWWxHdzgzdWRjQ0g4dFlaWjllNy16UFo5Y0pPSHFYdEpmN3RHZHZOaTlGdzVObHhhZzY3YllkU2d0ZjhjWUoyRlRlR3J5bFZVWjNUeHpRM3plR3lBWFVlclFscy1fSENtX3NBbHFZWndMc3gteHlVdW9H?oc=5)（2026-11-07）
- [[news/2026-11-08]]
- [Hacker News：Tell HN: A flood of reports of Opus 5.5 being nerfed](https://news.ycombinator.com/item?id=50419019)（2026-11-08，23 分）
- [Reddit r/ClaudeCode：Opus 5.5 in the past two weeks](https://www.reddit.com/r/ClaudeCode/comments/1xr4urz/opus_55_in_the_past_two_weeks/)（2026-11-08）
- [Reddit r/ClaudeCode：The nerf is real, thank you u/wum1ha1nho](https://www.reddit.com/r/ClaudeCode/comments/1xr9x5y/the_nerf_is_real_thank_you_uwum1ha1nho/)（2026-11-08）
- [Reddit r/ClaudeCode：Anthropic should offer a free reset and restore](https://www.reddit.com/r/ClaudeCode/comments/1xqvqip/anthropic_should_offer_a_free_reset_and_restore/)（2026-11-08）
- [[news/2026-11-09]]
- [Google News/The Decoder：Anthropic says outdated prompting habits are slowing down Claude Opus 5.5](https://news.google.com/rss/articles/CBMinwFBVV95cUxQTFM5cnNsaGNIMzZfVDNWZ19qWUg3c0UtNVZLdUdMbzc4ZS1uTGJ0VnN2dFItbVV5Q0VCMno4RGxNV05nQWd3ZDhlaVFIT3JZS0JMVFpMaUR0VlR5TGFROXpZMGwxUXBYdE9YUmtpZlZ5RVVSX0VYN1EzR2RTWW1UX0FGWHFxZVB0OUNvcEpPdDdvRUJMazNjdVRkM1RIdzA?oc=5)（2026-11-14）
- [[news/2026-11-15]]
- [Google News/Crypto Briefing：Anthropic reportedly testing next Opus model inside Claude Code](https://news.google.com/rss/articles/CBMidEFVX3lxTE1JTUxjMm1uVTZwcGl6VnpKSVF6b3pRb0dGSVBKbnlhODBtTklGbXVkRUdaSnhoWVJNT2ctbHM4ZTBGN0FkUjRGM2x1Qi1HX2J3UmVGdHNtVTFHQm9wMzE3ak00bmxPLWlienlWTWk2bW9HTXJz?oc=5)（2026-11-25）
- [Google News/TestingCatalog AI News：Early outputs: Anthropic is A/B testing Claude Opus 5.6](https://news.google.com/rss/articles/CBMijAFBVV95cUxPUmhSTTlBS1NQRjBhTm9pZ0NndVg0RlFDcjBPU05qN0FieGI5R0hYVUR1VWEwejVnaG8yVEc1LTVsTnctYmZSRWlMWkd1Y2FHNVVXUC1nSnJsUTd6Y1ZrdlBRQy1Fdlk1ZDlUTTRBM2JwdE9HRHhSZjR0VUtnMUtsQWlaNDk3dWNZTnVQTg?oc=5)（2026-11-25）
- [Google News/Pasquale Pillitteri：Claude Opus 5.6 leaks with a 20% price cut, still unconfirmed](https://news.google.com/rss/articles/CBMingFBVV95cUxNN0F0aS1DUUFrVHFpYUR4cEFGTDRBbnhXR2pfNmFMbGN3MHU5S05qUDJ3Q1cwSHNvTm9vS3hkVVQxeEFsTFVybEVja21nVHRySTlkU1lPWDVzbm1JR3pxWlJ0dU5tZVdGTG1BM0JqS3NpYS0xZWhlMG9RMGxWcmJrSVVhOVZmcGd3cjJxSFNtQlhYcmJTaUZZNmY3WVRTUQ?oc=5)（2026-11-25）
- [Google News/X：Claude Opus 5.6 Demos Show Stunning Code-Generated 3D Scenes](https://news.google.com/rss/articles/CBMiV0FVX3lxTE56VEY4dnNmZTc2Z1NUbDVMSXU2dTFUNzFwUDF0Vnp3RUoxb3hQbkNYbHVLSE5zYnpzdVBXYm12aUxVV2tJcmFUX0M2WGs5LXNhaWd6NHp0Yw?oc=5)（2026-11-24）
- [[news/2026-11-25]]

## 歷史記錄

> 表格是索引，每一則的完整說明與來源在下方。🔎 ⟨Q-01⟩ 這類記號代表「已查官方一手來源，確認未載」，完整說明同樣在下方。

**2026-12**

| 日期 | 事件 |
|------|------|
| 2026-12-21 | [[entities/opus-5-6\|Opus 5.6]] 正式發布，官方稱改進優於本頁模型、價格相同（與 11-25 傳言的「降價 20%」不符）|

**2026-11**

| 日期 | 事件 |
|------|------|
| 2026-11-25 | Opus 5.6 傳言齊發 🔎 **查無官方**（標 2026-11-25｜查 Opus 5.6、TestingCatalog｜複 2026-12-26｜訊 2026-11-26、2026-12-22）|
| 2026-11-15 | Anthropic 向媒體表示，不少人仍用舊版提示習慣對話，拖慢 Opus 5.5 本可有的效能；The Decoder 等 2 來源同日報導，僅標題可用 |
| 2026-11-08 | HN《Tell HN: A flood of reports》彙整四則 Reddit 貼文稱近兩週「降規」回報增多（23 分，2 個來源），彙整者未附測試方法或官方說明，弱訊號 |
| 2026-11-07 | PCMag UK 實測一週末記錄 Claude 面對遊戲複刻請求的具體回應，承接 11-05 官方鬆綁一半措施；報導僅標題可用 |
| 2026-11-02 | GitHub #77136 回報範圍擴至 Opus 5.5，累計 140 留言、578 反應；Reddit 兩則觀感相反（「變笨」vs「近乎完美」），皆弱訊號；另一則週熱門貼文調侃 Opus 5.5 撐過十月發布潮（0 留言，弱訊號） |

**2026-10**

| 日期 | 事件 |
|------|------|
| 2026-10-31 | Anthropic 證實 Opus 5.5 更新後引導 Claude Code 不重做特定既有遊戲；使用者回報無害逆向工程也被擋 |
| 2026-10-22 | livenerf 第 29 天更新稱「看不出被降規」，仍未附具體數字（0 留言，弱訊號）|
| 2026-10-20 | GitHub repo `opus-video-prompts` 彙整 54 個 Opus 5.5 程式碼生成影片提示詞案例（503 星，forks／issues 未查證）|
| 2026-10-18 | Hacker News 分享「500 clocks in one 6.3 MB HTML file by Opus 5.5」，作者連續多場對話生成 500 個自製時鐘頁面，創意展示非基準（54 分，2 個來源）|
| 2026-10-14 | livenerf 系列追蹤「Opus 5.5 是否被偷偷降規」進入第 20 天，登 Reddit 週熱門，仍無結論（0 留言，弱訊號）|
| 2026-10-09 | GitHub repo `mg-styles-15` 收錄 15 種動態設計風格，皆由 Opus 5.5 單一提示直接生成程式碼（550 星，forks／issues 未查證）|
| 2026-10-06 | Simon Willison 測試 Opus 5.5 寫文字格式配樂並生成可播放 artifact，風格接近《猴島小英雄》（推論：或為新進能力，未對照舊模型）|
| 2026-10-03 | livenerf 為「降智」說法建立第 0 天基準線，連測 30 天，最早約 10-24 下結論（日報 09-30 貼文）|
| 2026-10-01 | Reddit 週熱門貼文稱上線前 5–6 天表現佳、近日起在複雜任務上失手，無量化指標，弱訊號 |

**2026-09**

| 日期 | 事件 |
|------|------|
| 2026-09-30 | VentureBeat 稱 em-dash 用量降 99%、仍測得 2,548 處 AI 寫作特徵（方法論未載）|
| 2026-09-23 | 正式發布（官方日期 09-22），取代 Opus 5 成為預設 Opus；牌價降 20%、官方稱運算成本降 40%；具名基準表見「這些數字是誰量的」（2026-09-25 查證）|

**歷史記錄細節**

**2026-12**

- **2026-12-21**：Anthropic 正式發布 [[entities/opus-5-6|Opus 5.6]]，確認 11-25 傳言的模型確實存在（[Anthropic Changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)，2026-12-21）。
  - 官方稱價格與前代相同，與該則「降價 20%」傳言不符（Simon Willison 確認）；3D demo 與 A/B 測試範圍未見官方逐項對應，完整內容見 [[entities/opus-5-6]]。

**2026-11**

- **2026-11-25**：四個來源同日傳下一代 Opus（代號 Opus 5.6）在 Claude Code 內 A/B 測試，另傳降價 20%、社群流傳 3D demo；互動量均為 0，是否屬實見下方標記（[[news/2026-11-25]]，連結見下方「參考來源」）。
  - 🔎 **查無官方**（標 2026-11-25｜查 Opus 5.6、TestingCatalog｜複 2026-12-26｜訊 2026-11-26、2026-12-22）｜**下一代 Opus 是否確實存在、測試範圍、降價幅度計算基準與 demo 技術細節**：四則均為未經官方證實的線報，無法複述具體內容；12-21 已證實模型存在但價格傳言不符，見上方 2026-12-21 條目。
  - 12-12 查官方模型總覽與新聞室均未載 Opus 5.6，降價 20% 亦無官方牌價（模型總覽 Opus 5.5 仍 $4／$20 per MTok）。
- **2026-11-15**：Anthropic 表示不少人仍用舊版提示習慣對話，拖慢 Opus 5.5 本可有的效能；The Decoder 同日報導，另一來源跟進。僅標題可用，官方 prompting 要點見「跟它怎麼說話」；與「LiveNerf」既有回報是否相關未明說（[Google News/The Decoder](https://news.google.com/rss/articles/CBMinwFBVV95cUxQTFM5cnNsaGNIMzZfVDNWZ19qWUg3c0UtNVZLdUdMbzc4ZS1uTGJ0VnN2dFItbVV5Q0VCMno4RGxNV05nQWd3ZDhlaVFIT3JZS0JMVFpMaUR0VlR5TGFROXpZMGwxUXBYdE9YUmtpZlZ5RVVSX0VYN1EzR2RTWW1UX0FGWHFxZVB0OUNvcEpPdDdvRUJMazNjdVRkM1RIdzA?oc=5)，2026-11-14）。
- **2026-11-08**：HN《A flood of reports of Opus 5.5 being nerfed》彙整四則 Reddit 貼文稱降規回報增多（23 分，2 個來源）；未附測試方法或官方說明，非獨立複測，完整連結與並陳見「LiveNerf／降智觀感」節（[Hacker News](https://news.ycombinator.com/item?id=50419019)，2026-11-08）。
- **2026-11-07**：PCMag UK 實測一整個週末，記錄 Claude 面對遊戲複刻請求時的具體回應，承接 11-05 官方「鬆綁一半」改主動提議做同類型原創遊戲；報導僅標題可用，無法複述測試細節（[Google News/PCMag UK](https://news.google.com/rss/articles/CBMirAFBVV95cUxOYjJUSXJXVktURzV3ZUdESE1uQm5ycWRmaGFUS055c1BHX0M1M29LTkZxalJiWURldS1GWWxHdzgzdWRjQ0g4dFlaWjllNy16UFo5Y0pPSHFYdEpmN3RHZHZOaTlGdzVObHhhZzY3YllkU2d0ZjhjWUoyRlRlR3J5bFZVWjNUeHpRM3plR3lBWFVlclFscy1fSENtX3NBbHFZWndMc3gteHlVdW9H?oc=5)，2026-11-07）。鬆綁機制狀態見 [[entities/claude-code-known-issues]]。
- **2026-11-02**：GitHub #77136 回報範圍擴增至含 Opus 5.5，留言增至 140 則、反應增至 578 個；完整沿革見 [[entities/opus-5]]；已於 10-03 關閉、留言持續累積，官方無回應（[GitHub Issue #77136](https://github.com/anthropics/claude-code/issues/77136)，2026-11-02 查證）。
  - 同日 r/ClaudeCode 單一貼文稱 Opus 5.5 說話像 ChatGPT 4o；0 留言、sort=new 分數不可信，方向與上述修辭套路回報接近但不構成同一驗證（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1xm7ksq/is_opus_55_suddenly_dumb_again/)，2026-11-02）
  - 另一則週熱門貼文（10-28 發文、11-02 查核收錄）稱 Opus 在兩個複雜專案的設計、規劃、實作到部署都近乎完美，無具體案例或分數，方向相反（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1xi0b7c/has_anyone_else_noticed_that_opus_has_become/)，週熱門，2026-10-28）
  - r/ClaudeAI 另一則週熱門貼文調侃 Opus 5.5 撐過整個十月的密集新模型發布潮仍未被取代；0 留言，無具體數據，屬弱訊號社群觀感（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1xlkghv/opus_55_surviving_the_entire_october_ai_release/)，週熱門，2026-11-02）

**2026-10**

- **2026-10-31**：Anthropic 向 Game Developer 證實已更新 Opus 5.5，「steer」Claude Code 離開「recreating someone else's specific game」；規則約 10-27 以伺服器下發設定 `tengu_heron_brook` 推送（X 用戶 Chasm 發現，單一說法）。
  - HN 相關討論最高 109 分（[Mashable](https://mashable.com/tech/anthropic-takes-steps-to-block-video-game-cloning-and-reverse-engineering)，3 個來源）、67 分（Tom's Hardware）、29 分（Game Developer）。
  - 規則原文由 Wccftech 引出：原創、類型、自有素材可做，特定既有作品不可，改名或自稱原創亦同（[Wccftech](https://wccftech.com/claude-code-game-restrictions-target-clones-but-developers-say-legitimate-projects-are-being-blocked/)）。
  - 誤擋回報：Tom's Hardware 彙整使用者稱無害的通用逆向、系統間移植與疑難排解也被拒；TweakTown 預期此類工作會轉向開源模型。IGN、TechPowerUp 為覆述，無新事實（[Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropics-ai-model-is-now-blocking-attempts-at-video-game-recreation-and-cloning-users-also-claim-non-malicious-generic-reverse-engineering-tasks-are-blocked)，[TweakTown](https://www.tweaktown.com/news/114429/anthropic-is-going-after-the-rise-of-vibe-coded-game-ports-with-new-claude-code-restrictions/index.html)）。
  - 缺口：Anthropic 未公開判定邊界，被擋案例皆為使用者自述，未見可重現的測試。
- **2026-10-22**：Reddit r/ClaudeAI livenerf 系列第 29 天更新稱「看不出被降規」，延續 10-03 第 0 天基準線與 10-14 Day 20 更新；0 留言、未附具體數字或測試方法，30 天結論預計近日（約 10-24）公布（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1xcraz9/did_they_nerf_opus_55_doesnt_look_like_it/)，週熱門，2026-10-22）
- **2026-10-20**：GitHub repo [joeseesun/opus-video-prompts](https://github.com/joeseesun/opus-video-prompts) 彙整 54 個以 Claude Opus 5.5 生成程式碼渲染影片的提示詞案例，含可直接複製的 prompt（503 星；fork／issue／近期 commit 活躍度未查證，依弱訊號處理）（GitHub Search，2026-10-20）
- **2026-10-18**：Hacker News 貼文《500 clocks》，作者以 Opus 5.5 生成 500 個自製時鐘網頁，作為個人版「鵜鶘騎自行車」創意測試；單一創意展示，非量化基準（[Show HN](https://tkgally.github.io/500-clocks/)，54 分、2 個來源）
- **2026-10-14**：Reddit r/ClaudeAI 貼文稱 livenerf 追蹤「Opus 5.5 是否被偷偷降規」系列更新進入第 20 天，登上一週熱門榜；0 留言、未附具體數字或測試方法，結論預計 10-24 前後公布，承接 2026-10-03 第 0 天基準線記錄（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1x606aj/are_they_nerfing_opus_55_livenerf_day_20_update/)，週熱門，2026-10-14）
- **2026-10-09**：GitHub repo [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) 收錄 15 種動態設計風格，皆由 Claude Opus 5.5 讀取單一提示直接生成程式碼完成，附影片與完整原始提示（550 星；fork／issue／近期 commit 活躍度未查證，依弱訊號處理）（GitHub Search，2026-10-09）
- **2026-10-06**：Simon Willison 測試讓 Claude Opus 5.5 設計一套文字格式的遊戲配樂並生成可播放的 artifact，風格接近《猴島小英雄》原聲帶；Willison 認為可能是文字模型新近出現的能力，但未與舊模型對照確認（推論，單一部落格貼文，0 互動）（[Simon Willison](https://simonwillison.net/2026/Oct/6/scrimshaw-jukebox/)，2026-10-06）
- **2026-10-03**：dev.to 貼文（09-30 發）稱 livenerf 針對 Opus 5.5「變笨」傳言建立第 0 天基準線，連續測 30 天，最早約 10-24 可下結論（[dev.to](https://dev.to/axrisi/is-claude-opus-55-nerfed-a-30-day-benchmark-started-the-clock-151d)，2026-09-30；3 讚，題組與評分方法未見載，尚無結果）
- **2026-10-01**：Reddit r/ClaudeAI 週熱門貼文稱 Opus 5.5 上線前 5–6 天在複雜任務（自製 C++ 3D 引擎、軟體物理求解器、Blender MCP）表現穩定，近日起在原本能處理的任務上失手（[Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wuw9bc/opus_55_nerfing_how_to_measure_how_to_spot_how_to/)，2026-10-01；0 留言，無測試方法或量化指標，屬主觀觀感回報，不採信推算是否構成能力下降）

**2026-09**

- **2026-09-30**：VentureBeat 報導稱 Opus 5.5 回覆的 em-dash 用量較前代降 99%、讀起來更像真人，但同一批測試仍測得 2,548 處其他「AI 寫作特徵」（[VentureBeat](https://news.google.com/rss/articles/CBMi0wFBVV95cUxPNGpWZl9FaU93X1NjTFdHWHhmdmZlX3pLd3FDT2NxX0FZY2JKM1NZb1dZSUM5d1NsRUhUSjdOb3BFWGxNZmlBV2VpbTRXOHF3TWVMLWc0WmVxZnVKZkFDdGtzaDdnN0xGeGZGcl9yYTRoLXRtaUhBU1FranZGVUVVVS1jLWVrdVJ6NGhCMy1CRC1ndUlOenFwUFc0QjExdzVTOFBkT1FueFUyNlMwNVhWYTJ5eE51ZE5YNEZyM0JnVERqazNpbTFsMnhwd2VvU2RLV3FV?oc=5)，2026-09-30；原文僅標題可讀，方法論未見完整記載，不採信推算）
- **2026-09-23**：Anthropic 發布 Claude Opus 5.5，Claude Code v2.1.280 設為預設 Opus（[Anthropic](https://www.anthropic.com/claude-opus-5-5)；[GitHub](https://github.com/anthropics/claude-code/releases/tag/v2.1.280)，2026-09-23）
  - 1M context、128K 最大輸出，牌價 $4／$20 每 Mtok、快取讀取 $0.20／Mtok（官方 5%）；Pro／Max 用量上限同步調高（[MIXED Reality News](https://mixed-news.com/en/claude-opus-5-5-price-4-per-million-tokens-usage-limits/)，2026-09-23）
  - 同日 OpenAI 發布 GPT-6 Sol／Luna，Fortune 稱 AI 價格戰再度升溫，跨家比較不進本頁（[Fortune](https://fortune.com/2026/09/22/what-ai-slowdown-openai-anthropic-release-dueling-moreaffordable-models-as-ai-price-wars-heat-up/)，2026-09-22）
  - The Verge 報導隨附資安防護機制強化，NYT 將發布放進近期 AI 安全爭論脈絡報導；機制與爭論細節屬安全政策線，見 [[topics/ai-agent-safety]]（[The Verge](https://www.theverge.com/ai-artificial-intelligence/998868/anthropic-claude-opus-5-5-cybersecurity)；[NYT](https://www.nytimes.com/2026/09/22/technology/anthropic-ai-model-safety.html)，2026-09-22）
  - **具名基準表**：官方發布文附完整基準表（Terminal-Bench 4.0、FrontierCode 等九項，全項領先 Opus 5、Fable 5.1），見本頁「這些數字是誰量的」（[Anthropic](https://www.anthropic.com/claude-opus-5-5)，2026-09-25 查證）
