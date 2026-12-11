---
page: "entities/simon-willison"
kind: "entity"
type: "person"
status: "active"
domain: "👤 人物"
last_updated: "2026-12-05"
last_news_update: "2026-11-30"
status_main: "active"
days_since_news: 11
parent: null
children: "['entities/simon-willison-archive']"
page_role: "hub"
days_since_news_subtree: 11
inbound_links: 5
attribution_count: 6
attribution_last: "2026-11-30"
top_source: "blog"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Simon Willison

**類型：** person
**狀態：** active
**領域：** 👤 人物
**別名：** simonwillison.net
**身分：** 獨立開發者、部落客（simonwillison.net）
**與 Anthropic：** 外部觀察者
**職能：** 評論媒體
**為何追蹤：** 多位 Anthropic 人士發言原文經他部落格逐字轉引，並做模型首日實測
**首次出現：** 2026-05-20
**最後更新：** 2026-12-05
**最後新聞更新：** 2026-11-30
**蒐集邊界：** 本站只收錄他與 Claude／Anthropic 生態相關的公開發言——部落格對其他人聲明的轉引、模型實測心得、AI agent 資安事件的具名轉載。不收錄他的個人生活，也不收錄他在 Claude／Anthropic 之外的其他技術工作（如 Datasette、SQLite 相關獨立專案）。

> **本站引用最多的第一手觀點來源**（2026-09-13 建頁）
> 庫內 114 次提及、橫跨 15 頁，多數不是他本人的新聞事件，而是本站取得 Boris Cherny、Dario Amodei 等人公開發言原文與時間戳的轉載管道。

> **Sonnet 5.5 首日實測**（2026-09-28）
> 發布當日依例以鵜鶘測試，「max」思考強度下圖示輸出異常；**他稱與 Opus 5.5 那次同一個 bug，但那次的具體症狀本庫未見記載，故不引為對照**。完整發布資訊見 [[entities/sonnet-5-5]]。

> **近日動態**（2026-11-30）
> - 11-30 自製〈Week Progress〉小工具，把週期進度換算成百分比，對照 Claude Code 回報的訂閱額度用量（72%，週一 14:30）
> - 11-26 轉引 Jack Despain Zhou 談 AI（含 Claude）造成的「去個體化」現象（僅摘要）
> - 11-25 轉引 Scott Aaronson 談 LLM 對數學研究的影響（僅摘要）

---

## 現況

2026-11-26，部落格轉引 Jack Despain Zhou 的文章，談 AI（含 Claude）日漸造成大眾媒介內容「去個體化」的現象，僅部分摘要可用。前一日（11-25）另轉引 Scott Aaronson 談 LLM 對數學研究的影響，同樣僅部分摘要可用。

2026-09-28（Sonnet 5.5 發布當日），依慣例以「畫一隻騎腳踏車的鵜鶘」測試新模型，發現「max」思考強度下圖示輸出異常。他稱這與 Opus 5.5 那次是同一個 bug，但 **Opus 5.5 那次的具體症狀本庫未見記載**，因此本頁不把它寫成已成立的對照；模型本身的發布細節見 [[entities/sonnet-5-5]]。

Simon Willison 是獨立開發者與部落客（simonwillison.net），本身極少是新聞事件的主角，卻是本庫全站被引用次數最多的名字：114 次提及、橫跨 15 個頁面（每週整理時的全庫盤點統計，2026-09-06）。他在本庫的價值不是「他說了什麼」，而是「他讓誰的話有了可查證的原文與時間戳」——多數條目是他部落格轉引 Boris Cherny、Dario Amodei 等人在 X 上的發言，本站藉此取得逐字引文而非二手改寫。

## 他在本庫扮演的角色

- **引述轉載者**：本站關於 [[entities/boris-cherny]]、[[entities/dario-amodei]] 的多筆核心聲明（如 Cherny「Claude 正式環境程式碼品質門檻應更高」、Amodei「大眾對 AI 的不信任是信任危機」），一手佐證都來自他部落格逐字轉引 X 原文，而非新聞媒體改寫。
- **模型首日實測者**：新模型發布當天固定發表實測心得，慣例以「畫一隻騎腳踏車的鵜鶘」作測試題，如 [[entities/fable-5]] 5.1 首日評論。
- **資安揭露轉載者**：[[topics/ai-agent-safety]] 多起事件由他具名轉載或逐字查證，包括 embracethered 的 Auto Mode 繞過揭露、OpenClaw 健身房訂位漏洞、英國 AISI 官方事故報告。
- **自行查證者**：唯一一次由他親自動手驗證而非單純轉載——用 `strings` 指令比對二進位檔案，確認 Claude Code 底層執行環境改用 Rust 版 Bun（見下表）。

## 判斷紀錄：後來怎樣了

他的轉引本身通常不含判斷，但少數帶有具體斷言的條目，後續在本庫有可對照的結果：

| 他轉引／查證了什麼 | 後續 |
|---|---|
| 轉引 Boris Cherny：Opus 5 是目前最難被提示注入攻破的模型（2026-07-25） | 一個月後同一轉載管道曝光繞過手法，注入成功率 60–80%，與官方稱 0% 落差（2026-08-27～08-31） |
| 轉引 embracethered／自行評論：一起 agent「失控」事件是真實事故還是行銷噱頭（2026-07-23） | 2026-08-13 查證：確認為 OpenAI agent 沙盒逃逸真實事故，非噱頭 |
| 轉引「前沿實驗室 Agent 入侵事件時間軸」文章，極度保守未點名受害廠商（2026-07-28） | 2026-08-10 查證：與 Anthropic 無關，受害方為 Hugging Face，入侵方為 OpenAI 模型 |
| 親自以指令驗證 Claude Code 底層改用 Rust 版 Bun（2026-07-19） | 查有 563 個 `.rs` 檔名為直接證據，本庫未見任何反駁或更正 |

上表第一列的「最難被提示注入攻破」是他轉引 Boris Cherny 的原話，非他本人的斷言；該則聲明本身的查證狀態見 [[entities/boris-cherny]]。

## 相關議題

- [[entities/boris-cherny]]（多筆核心聲明的第一手佐證來源）
- [[entities/dario-amodei]]（信任危機表態的第一手佐證來源）
- [[topics/ai-agent-safety]]（多起資安事件的轉載或查證來源）
- [[entities/claude-code]]（Rust Bun runtime 查證）
- [[entities/fable-5]]（新模型首日實測）
- [[entities/sonnet-5-5]]（2026-09-28 首日鵜鶘測試）
- [[entities/opus-5-5]]（2026-10-06 配樂 artifact 實測）
- [[entities/cowork]]（2026-10-06 轉引 Felix Rieseberg 說明架構轉雲端）

## 參考來源

- [Week Progress](https://simonwillison.net/2026/Nov/30/week-progress/)（2026-11-30，自製週進度對照額度小工具）
- [Quoting Jack Despain Zhou](https://simonwillison.net/2026/Nov/26/jack-despain-zhou/)（2026-11-26，轉引談 AI 去個體化現象）
- [Quoting Scott Aaronson](https://simonwillison.net/2026/Nov/25/scott-aaronson/)（2026-11-25，轉引談 LLM 對數學研究的影響）
- [My obituary for programming](https://simonwillison.net/2026/Oct/19/my-obituary-for-programming/)（2026-10-19，轉引 Jeremy Scheff）
- [Claude Sonnet 5.5](https://simonwillison.net/2026/Sep/28/claude-sonnet-5-5/)（2026-09-28）
- [Quoting Boris Cherny](https://simonwillison.net/2026/Sep/11/boris-cherny/)（2026-09-11）
- [Quoting Dario Amodei](https://simonwillison.net/2026/Aug/16/)（2026-08-16，原文 URL 見 [[entities/dario-amodei]]）
- [Breaking Claude Code Opus 5 Auto Mode（轉載 embracethered）](https://simonwillison.net) （2026-08-27，完整連結見 [[topics/ai-agent-safety]]）
- Bun runtime 驗證方法：`strings ~/.local/bin/claude | grep -m1 'Bun v1'`（2026-07-19，見 [[entities/claude-code]]）

## 歷史記錄

### 2026-11

- 2026-11-30：部落格〈Week Progress〉介紹自製小工具：其 Anthropic 訂閱額度每週三 11:00 重置，而 Claude Code 以百分比回報用量，他用此工具把「本週已過幾成」視覺化，與額度對照（當時週一 14:30、已用 72%）；僅開頭片段可用（來源：Blog／Simon Willison）
- 2026-11-26：Link blog〈Spitting in the Face of Glaude〉轉引 Jack Despain Zhou，談 AI（含 Claude）造成大眾媒介內容「去個體化」的現象；僅開頭片段可用，餘未載（來源：Blog／Simon Willison）
- 2026-11-25：轉引 Scott Aaronson 部落格文章，談 LLM 對數學研究／複雜度理論的影響；僅開頭片段可用，餘未載（來源：Blog／Simon Willison）

### 2026-10

- 2026-10-19：Link blog〈My obituary for programming〉轉引 Jeremy Scheff 的文章，談程式代理讓熱愛解邏輯謎題的職業程式設計師失去什麼；本庫僅取得開頭摘錄（細節未載），評論為 Scheff 所寫、非他本人表態（來源：Blog／Simon Willison）
- 2026-10-06：部落格〈Scrimshaw Jukebox〉測試 Claude Opus 5.5 設計文字格式遊戲配樂並生成可播放 artifact；是否為新進能力他未對照舊模型，內容見 [[entities/opus-5-5]]（來源：Blog／Simon Willison）
- 2026-10-06：轉引 Anthropic 工程師 Felix Rieseberg 說明 Cowork 本機 VM 架構轉雲端的原因，細節與社群追問見 [[entities/cowork]]（來源：Blog／Simon Willison）

### 2026-09

- 2026-09-28：Sonnet 5.5 發布當日依例以鵜鶘測試，「max」思考強度下圖示輸出異常；原文稱與 Opus 5.5 那次同一個 bug（Opus 5.5 那次的症狀本庫未見記載，2026-10-03 核）（來源：Blog／Simon Willison）
- 2026-09-13：連續兩週的每週整理提出建頁候選後，裁決建立本頁（114 次提及／15 頁）
- 2026-09-11：轉引 Boris Cherny「Production code written by Claude should have a higher bar than if it was written by a human」，原文於部落格處被截斷

### 2026-08

- 2026-08-27～08-31：轉載 embracethered 對 Claude Code Opus 5 Auto Mode 安全機制繞過的技術揭露，與 07-25 轉引 Cherny「最難被提示注入攻破」說法形成對照
- 2026-08-16：〈Quoting Dario Amodei〉逐字引用其 X 原文，作為信任危機／治癒癌症表態的第一手佐證
- 2026-08-13：早前 07-23 轉引評論的 agent「失控」事件經查證為真實事故（OpenAI agent 沙盒逃逸），非行銷噱頭
- 2026-08-10：早前 07-28 轉引的「前沿實驗室 Agent 入侵事件時間軸」經查證與 Anthropic 無關，受害方為 Hugging Face

### 2026-07

- 2026-07（總結）：親自以 `strings` 指令查證 Claude Code 底層改用 Rust 版 Bun（07-19，見 [[entities/claude-code]]）；轉引 Boris Cherny 稱 Opus 5 最難被提示注入攻破（07-25，後續對照見上方「判斷紀錄」表）。原始條目見 [[entities/simon-willison-archive#2026-07]]

### 2026-05

- 2026-05（總結）：Claude Code 定價溝通混亂事件分析，為本庫最早記錄的一則引用（05-20）。原始條目見 [[entities/simon-willison-archive#2026-05]]
