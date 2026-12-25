---
page: "entities/opus-5-archive"
kind: "entity"
type: "model"
status: "resolved（封存頁）"
domain: "🤖 模型"
last_updated: "2026-12-25"
last_news_update: "2026-08-20"
status_main: "resolved"
days_since_news: 127
parent: "entities/opus-5"
children: "[]"
page_role: "archive"
days_since_news_subtree: 127
inbound_links: 1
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
# Claude Opus 5 — 原始條目封存

**類型：** model
**狀態：** resolved（封存頁）
**領域：** 🤖 模型
**上層：** [[entities/opus-5]]
**首次出現：** 2026-07-25
**最後更新：** 2026-12-25
**最後新聞更新：** 2026-08-20

> 本頁是 [[entities/opus-5]] 的原始條目封存，現在還成立的答案（哪一代、價格、官方怎麼說）都在主頁；2026-08-26 以後的條目仍留在主頁。

## 2026-09

> 以下移自 [[entities/opus-5]]「歷史記錄（表列）」（原文照搬）。

| 日期 | 事件 |
|------|------|
| 2026-09-21 | 傳聞：Opus 5.5 週二發布、降價 20%——09-22 官方發布證實 |
| 2026-09-23 | **Opus 5.5 正式發布**，取代 Opus 5 成為預設 Opus，Opus 5 改列 Legacy；完整記錄見 [[entities/opus-5-5]] |
| 2026-09-24 | Reddit 單一貼文稱 Opus 5 的預設 effort 在未更新 CLI 下被調高，跑基準應 pin `--effort`（單一來源、無官方佐證，[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1wp462o/claude_codes_default_effort_for_opus_5_went_up/)） |
| 2026-09-18 | 資安新創 Hacktron AI 揭露：Opus 5 上線首日即做出前代做不到的 ARM64 exploit，同手法後續用於存取 OpenAI 內部系統 |
| 2026-09-16 | Reddit 週熱門稱 Opus 4.6 為「使用兩年來的巔峰」、其後代際下滑，單一使用者觀感 |
| 2026-09-03 | Anthropic 狀態頁：多款模型錯誤率升高，同日 16:16 UTC 已解決（2026-09-07 查證）|

> 以下移自 [[entities/opus-5]]「歷史記錄（細節）」（原文照搬）。

- **2026-09-21**：單一部落格（Pasquale Pillitteri）稱 Opus 5.5 將於週二發布、降價 20%（[Google News/Pasquale Pillitteri](https://news.google.com/rss/articles/CBMijwFBVV95cUxOQ0QzUlJkSGEzTk9BVzN4dUdvZXhlRGJHNzVOaUMyTUZSR3NSUzkyaENib2NKNHYzS3BNTHdya1VQLVhWcmlrTk5HVzlIT3dOdHppdmc3UDdJVlRfeUV2blMtM2EyeElZYUtrUHBkWDdzLXR0TEpaVG5OcGh6QmNDSjN3TnFDVGEzbWtDcV9oNA?oc=5)，2026-09-21）
  - **已證實（官方發布文、官方 GitHub changelog，編輯查證 2026-09-23／09-25；**
    - **2026-10-10 結案）**：Anthropic 於 2026-09-22（週二）發布 [Opus 5.5](https://www.anthropic.com/claude-opus-5-5)，牌價 $5／$25 降為 $4／$20 每百萬 token（降 20%，[Claude Code v2.1.280 changelog](https://github.com/anthropics/claude-code/releases/tag/v2.1.280)），傳聞的「週二」「降 20%」皆與官方一致；
    - 完整記錄見 [[entities/opus-5-5]]
- **2026-09-23**：Anthropic 發布 [[entities/opus-5-5|Claude Opus 5.5]]，取代 Opus 5 成為預設 Opus；Opus 5 改列 Legacy，仍可用（官方 models overview（2026-09-23 查證），2026-09-23）
  - 牌價、基準與定位完整記錄見 [[entities/opus-5-5]]，本頁不重複（[Anthropic](https://www.anthropic.com/claude-opus-5-5)；[GitHub](https://github.com/anthropics/claude-code/releases/tag/v2.1.280)，2026-09-23）
- **2026-09-18**：資安新創 Hacktron AI 揭露，同一記憶體毀損漏洞 Opus 4.8 須先關閉系統 ASLR 才利用成功，換 Opus 5 後約 3 小時做出標準環境下可用的 ARM64 exploit（[The New Stack](https://thenewstack.io/claude-exploits-openai-forum/)，2026-09-19）
  - 研究團隊隨後以同一手法，經 OpenAI 內部員工論壇帳號與一個 GitHub pull request 摸清可存取 OpenAI 軟體庫的路徑，已依規範通報；屬單一資安新創的示範性測試、非官方基準複測，該新創有展示能力的商業誘因（[The Guardian](https://www.theguardian.com/technology/2026/sep/18/openai-hacked-anthropic-claude-chatbot)，2026-09-18）

- **2026-09-16**：Reddit 週熱門稱使用兩年餘的使用者認為 Opus 4.6 是巔峰、此後（含 Opus 5）回應更難理解、更不照指示；單一觀感無數字佐證，另見 [[topics/code-quality-decline]]（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1whzlzz/claude_46_was_peak_and_its_downhill_since_then/)，週熱門，2026-09-16）

- **2026-09-03**：Opus 5／4.8／4.6 與 Fable、Mythos 全系列同時錯誤率升高。官方 13:41 UTC 鎖定原因，**同日 16:16 UTC 標記已解決**（2026-09-07 查證）。屬穩定性事件，非能力或定價變化；跨模型完整記錄見 [[entities/fable-5]]（[Anthropic Status](https://status.claude.com/incidents/461yvfrzpwtt)；[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1w69016/claude_code_server_down_for_a_long_time_now_will/)，2026-09-03）

## 2026-08

| 日期 | 事件 |
|------|------|
| 2026-08-14 | Anthropic 八月風險報告揭露未發布「Model 2」，官方稱無釋出計畫（見 [[topics/ai-agent-safety]]） |
| 2026-08-11 | SitePoint 開發者效能評測——**2026-09-07 查證：內文的 context、牌價、發布年皆與官方不符，不採信** |
| 2026-08-08 | Reddit「PSA」提醒 WebFetch 研究可能捏造統計數字與引述，單一使用者回報 |

- **2026-08-20**：Reddit r/ClaudeCode 週熱門標題稱「終於出現讓 Opus 不再是工作流『必要依賴』的證據」；原文只有圖片預覽卡片，2026-08-23 與 2026-09-07 兩次都取不到正文，本站放棄追查（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1vt6gf8/finally_could_this_be_the_smoking_gun_that_makes/)，週熱門，2026-08-20）
  - 同日社群另有一則熱議是 Claude Code 的 effort 數值顯示方式測試，官方澄清為服務端設定改變了數值顯示、非調低使用者選的 effort 等級——兩件事不同，不應混為一談。
- **2026-08-14**：Anthropic 發布八月風險報告（部分遮蔽 PDF），首度揭露尚未發布的「Model 2」，Axios 報導官方稱目前無釋出更強模型的計畫；報告自陳內部 AI R&D 速度尚未達到「無 AI 協助情況下的兩倍」（自陳量測困難）。對齊疑慮面完整脈絡見 [[topics/ai-agent-safety]]，本頁僅記模型陣容面（[Hacker News](https://www-cdn.anthropic.com/f61d49fa5596956a5dec75fea0e973bf6a6a8378/Redacted%20Risk%20Report%20August%202026%20.pdf)，55 分；[SiliconANGLE](https://siliconangle.com/2026/08/14/anthropic-details-unreleased-model-2-new-alignment-concerns-latest-ai-risk-report/)；[Axios](https://www.axios.com/2026/08/14/anthropic-model-2-ai-risk)，2026-08-14）
- **2026-08-13**：Reddit r/ClaudeAI 週熱門貼文「Opus 5 is actually almost rage-inducing to use」：作者稱已依官方建議調整並試過各種全域 CLAUDE.md 設定，仍無法讓 Opus 5 的行為符合期待；單一使用者回報，無具體案例或量化數字佐證，延續 08-07～08-08 已記錄的社群觀感分歧（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1vn8ml6/opus_5_is_actually_almost_rageinducing_to_use/)，週熱門，2026-08-13）
- **2026-08-11**：SitePoint 刊出針對開發者的 Claude Opus 5 效能評測整理。**2026-09-07 查證：該文寫的 context 上限、每百萬 token 牌價與發布年份三項皆與官方不符，本站不採信其數據**（Google News／SitePoint，2026-08-11）
- **2026-08-08**：Reddit r/ClaudeAI 週熱門貼文「PSA: Be careful letting Claude use WebFetch for research」：作者請 Opus 5 研究 AI agent 記憶架構時，發現其以 WebFetch 生成看似真實、實則捏造的具體統計數字、百分比與引述，提醒他人使用 WebFetch 做研究時需小心查核；單一使用者回報、無具體案例引文或跨來源佐證，列為待社群驗證的可靠性觀察，非量化評測結論（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1vim8b7/psa_be_careful_letting_claude_use_webfetch_for/)，週熱門，2026-08-08）
- **2026-08-07**：Reddit r/ClaudeAI 週熱門貼文「I defended Opus 5 - and then I realised otherwise」稱作者原本認為 Opus 5 是目前最「奇特獨特」的模型、稱讚其思考過程（reasoning trace）而非單純能力，深入分析其思考過程後改變了看法；原文於「actually reading through and analysing it's thought process I find fascinati...」處截斷，具體轉折方向（趨向更正面或更負面）不可考。與 07-29～08-04 已記錄的「過度自信」「不如跑分預期」「令人挫折」負向回饋屬同一波「上線兩週後社群重新評估」現象，惟本則聚焦 reasoning trace 角度且結論方向不明，暫列觀察、不代入評測結論（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1vibkny/i_defended_opus_5_and_then_i_realised_otherwise/)，週熱門，2026-08-07）

## 2026-07

| 日期 | 事件 |
|------|------|
| 2026-07-30・08-07・08-13・08-20 | 社群觀感分歧四則：皆單一貼文、無量化；08-20 與 07-30 原文已不可取得，2026-09-07 放棄追查 |
| 2026-07-29 | Reddit 稱 effort 旋鈕「非單調」——**2026-08-08 官方文件證偽**，說法不成立 |
| 2026-07-26 | MLQ.ai／PCMag「tops」標題——**2026-08-10 第三方基準查證屬實**；定價「同價」與「減半」兩說法經查證皆成立 |
| 2026-07-25 | 正式發布（官方日期 07-24），取代 Opus 4.8；HN 1587 分 |
| 2026-07-24 | Reddit 週熱門稱長時間任務表現最佳、low effort 成本效益高，無量化數字佐證 |

- **2026-07-30**：Reddit r/ClaudeCode 貼文稱作者原先看跑分認為 Opus 5 優於 Fable 5，實際使用後覺得仍有落差，並提到遇上「minor」問題；該貼文無週熱門標記、分數不可信（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1var15k/opus_5_is_not_as_good_as_i_thought/)，2026-07-30）
  - 原文在「minor」處截斷，2026-08-10 與 2026-09-07 兩次都取不到後續內容，具體所指與落差幅度本站放棄追查；本則不代入任何評測結論。
- **2026-07-29**：Reddit r/artificial 週熱門貼文稱 Opus 5 的 effort 旋鈕「非單調」——超過 `high` 後（`xhigh`／`max`）程式碼任務分數反而下降，並稱官方 migration guide 本身即有此說明；**2026-08-08 查證官方文件後判定此說法不成立**——[What's new in Claude Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) 明載「Claude Opus 5 converts additional effort into better results more reliably than any earlier Opus model」，並將 test-time compute scaling（效果隨 effort 提升直到 `max`）列為主要能力改進；官方對 `xhigh`／`max` 的唯一告誡是「須設較大 `max_tokens`」，以及 `thinking: disabled` 在 `xhigh`／`max` 會回 400。未見任何「高於 high 即單調下降」文字，社群措辭比官方原文更強烈——核心說法已證偽，無下降幅度可言，完整比對見 [[topics/model-comparison]]
- **2026-07-26**：MLQ.ai／PCMag 媒體標題分別稱 Opus 5「Tops AI Benchmark Index」「Tops Fable 5 on Agentic Search」——**2026-08-10 第三方基準查證屬實**：Artificial Analysis Intelligence Index Opus 5 60.7% vs Fable 5 59.9%，GDPval-AA v2／AA-Briefcase 亦領先；EdTech Innovation Hub 報導稱 Opus 5 與 Opus 4.8 同價發布，與 MarkTechPost「維持原定價」方向一致——**2026-08-08 官方查證確認兩說皆成立**：$5/$25 per Mtok，官方逐字載明「unchanged from Claude Opus 4.8」，同時也確為 Fable 5（$10/$50）的一半，兩種描述指的是同一組數字的不同對照對象（見 [[entities/pricing]]）；Reddit r/ClaudeAI 週熱門貼文提及第三方 benchmark 平台 MineBench.ai 有 Fable 5 vs Opus 5 差異討論——**2026-08-08 查證後不可採信**：MineBench 測的是 3D voxel 空間推理（與編碼／agentic 能力無關），榜上查無 Fable 5 或 Opus 5 條目
- **2026-07-25**：正式發布，取代 Opus 4.8 成為 Claude Max 新預設模型、Claude Pro 最強模型；HN score 1587；SDK（Python/TypeScript）同步加入模型支援；Boris Cherny 稱其為最難被提示注入攻破的模型
- **2026-07-24**：Reddit r/ClaudeAI 週熱門貼文稱 Opus 5 於長時間任務（long-horizon task）表現最佳、Low effort 設定下成本效益極高，屬單一社群主觀評價，無量化數字佐證

---

## 改列 Legacy 前的頁面內容

> 下面是 [[entities/opus-5]] 縮成短頁（2026-12-23）前的原文，原樣搬來、未改寫；裡面的「現行」「目前」指的是當時。

### 現況（改版前原文）

**2026-11-24 最新**：GitHub Issue #68780（標記 URGENT）回報 Opus 4.8、5.0 推理能力明顯退化，即使開到 Max effort 仍嚴重下滑，回報者稱正彙整相關證據；累積 43 則留言、35 個 👍，官方尚無回應。與 #77136（跨世代修辭套路）為不同議題，聚焦推理品質本身。細節見「歷史記錄細節」2026-11-24 條。

**2026-09-23**：Anthropic 發布 [[entities/opus-5-5|Claude Opus 5.5]]，Claude Code v2.1.280 起設為預設 Opus，Pro／Max／Team／Enterprise／API 的預設 Opus 同步改為 Opus 5.5；Opus 5 官方改列 Legacy，仍可用（官方 models overview（2026-09-23 查證））。完整規格與定價對照見 [[entities/opus-5-5]]。本代自身已無新動態（2026-10-31 核），以下為跨版本共通議題（上方 #77136）的後續追蹤。

Opus 5 官方 2026-07-24 發布（本站 07-25 收錄，兩個日期都會看到），取代 [[entities/opus-4-8|Opus 4.8]]，與 4.8 兩代同價、知識截止晚四個月，曾是 Max、Team premium、Enterprise 隨用隨付與 API 上預設的 Opus，Claude Code 的整體預設則一路是 Sonnet。

自 2026-07-24 上線以來，社群累積的絕大多數是單一使用者觀感、沒有一則附測試方法或數字——例外見下方「這些數字之外」的 GitHub #77136（143 則留言、586 個反應，12-12 查證）與 [[topics/code-quality-decline]] 已查證屬實的 GitHub #80988；官方那側公布了四個基準數字。兩邊各是什麼證據見下方「這些數字是誰量的」。牌價與方案內含見 [[entities/pricing]]，這份工作該用哪個模型見 [[topics/model-comparison]]。

### 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥🔥🔥 |
| 試用價值 | ⚡ 有條件推薦（2026-09-07 判定）|
| 最適合 | 數小時、沒人盯著也要跑完的編碼任務；跨數十檔 refactor；複雜系統工程 |
| 不適合 | 日常規模開發（改 Sonnet 5）；跨多天的極長任務（改 Fable 5.2）；資安滲透測試（仍落後 Mythos 5）|

> 本表跟著 [[feature-radar]] 全覽表 Opus 5 那一列走；最新熱度以 [[feature-radar]] 為準。

### 這些數字是誰量的

> 資料截至 2026-09-07。上表是官方在發布公告與模型頁上自己挑出來公布的成績——CursorBench 3.2、ARC-AGI 3、OSWorld 2.0 是公開基準，但分數由 Anthropic 自行提交、未見第三方複跑；自 2026-07-24 上線以來，社群沒有交出任何一則帶測試方法或數字的獨立複測。

| 官方拿來說的基準 | 官方宣稱的結果 |
|---|---|
| Frontier-Bench v0.1 | 超越所有受測對手 |
| CursorBench 3.2 | 與 Fable 5 最佳成績差距在 0.5% 以內，每項任務成本一半 |
| ARC-AGI 3 | 為次佳者的三倍 |
| OSWorld 2.0 | 超越 Fable 5，成本為三分之一 |

**這幾個數字之外**

- **官方自陳的邊界**：資安任務上 Opus 5 仍落後 [[entities/mythos|Mythos 5]]，這一句同樣出自官方發布公告。
- **五則「變差了」型貼文**（07-30、08-07、08-13、08-20、08-28）：全是單一使用者觀感，無案例、無數字、無測試方法；其中兩則原文已不可取得。07-30、08-07、08-13、08-20 四則見 [[entities/opus-5-archive]]，08-28 見下方「歷史記錄」。
- **一則反向回饋**（08-27）：稱 Opus 5 被要求改寫時的解釋比 4.8 清楚。同樣是單一貼文。
- **一則「effort 超過 high 反而變差」**（07-29）：**已由官方文件推翻**，官方寫 Opus 5 把額外 effort 轉成更好結果的可靠度高於歷代 Opus。
- **一則跨模型的重複修辭套路**（GitHub #77136，143 則留言、586 個反應，12-12 查證｜11-02 為 140／578）：10-03 由發文者關閉、11-02 重開（11-08 查證）；範圍含 4.7–5.5 與 Fable，非 Opus 5 獨有；追蹤見 [[entities/claude-code]]。
- **一則第三方跨家指數**（Artificial Analysis，2026-08-10 一次性查證）：當時 Opus 5 在綜合指數微幅領先 Fable 5，數字與當時的比較見下方「歷史記錄」2026-07 總結；**現在的跨家排名以 [[topics/model-task-leaderboard]] 為準**，本頁不留跨家分數。

**所以呢**：官方那四個數字全部由 Anthropic 自己提交、沒有人複跑過；社群到今天也沒有一則量化實測能印證或推翻它。要別人量過的跨家排名去 [[topics/model-task-leaderboard]]；要決定這份工作用哪個模型去 [[topics/model-comparison]]；「有沒有系統性退步」這條線的狀態去 [[topics/code-quality-decline]]。

### 使用者觀感彙整／已驗證問題

> 資料截至 2026-09-17。本節收攏本週分散五個日期的獨立訊號，判斷它們是不是同一條線，不是逐則重述——原文與查證細節在下方「歷史記錄」對應日期。

本週五則訊號指向同一個主題——**社群對 Opus 5「判斷可不可信」的疑慮**，但彼此證據強度不同，不可合併成一個結論：

- **話多缺根據**（09-12）：單一使用者觀感，稱 Opus 5 比舊版本更容易離題下結論，無案例佐證。
- **護欄誤傷已過官方審核者**（09-15）：一名資安研究者稱已通過 Anthropic 的 Cyber Verification Program（CVP），Opus 5 仍持續標記其研究相關訊息；起初為單一貼文；09-22 GitHub Issue #84352 等同類回報顯示非單一個案，官方說明見 [[topics/ai-agent-safety]]（2026-10-03 查證）。
- **用量縮減幅度爭議**（09-15）：Max 5x 用戶質疑實際縮減幅度超過官方所稱 25%；單一使用者觀感，無自己的用量數字佐證，計費面完整脈絡見 [[entities/pricing]]。
- **社群自提「決策交給 Sonnet」架構**（09-15）：GitHub Issue #56913 提案把 Claude Code 改為 Opus 統籌決策、Sonnet 執行的分層架構，累積 49 則留言、尚無官方回應；這是對現行「Opus 判斷、自己執行」模式的一種不信任投票，但屬功能請求非能力評測。
- **能力落差不均勻（「參差」）**（09-17）：r/artificial 週熱門討論串，使用者以 Opus 5 與 4.8 為例，觀察不同任務間能力落差很不均勻；惟未附具體案例或分數。

**所以呢**：五則全是社群觀感或功能請求，**沒有一則附測試方法或量化數字**，不構成「Opus 5 判斷力下降」的證據，也不能排除；能不能信任 Opus 5 的判斷仍是懸而未決的問題，下一輪若出現帶數字的複測，優先併入這裡。系統性退步的既有查證狀態見 [[topics/code-quality-decline]]。

### 核心功能

- **兩個 breaking change（從 Opus 4.8 升上來）**：thinking 預設開啟；thinking 只有在 effort `high` 以下才關得掉
- **effort 比前幾代更關鍵**：預設 `high`，官方稱它把額外 effort 轉成更好結果的可靠度高於歷代 Opus
- **提示注入抵抗力**：Claude Code 創辦人 Boris Cherny 稱其為當時最難被攻破的模型（單一具名表態、無第三方複測，2026-07-25），見 [[entities/boris-cherny]]
- **SDK 支援**：`anthropic-sdk-python` v0.120.0、`anthropic-sdk-typescript` sdk-v0.115.0（2026-07-24 上架，早於官方公告數小時）
