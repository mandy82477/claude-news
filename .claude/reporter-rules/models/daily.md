# Wiki Ingest — 模型記者指南（daily）

開工先讀 `.claude/reporter-rules/shared.md` ＋ `.claude/reporter-rules/daily-contracts.md`；建頁另讀 `.claude/reporter-rules/page-templates.md`；本記者負責頁的版型與表格契約見 `.claude/reporter-rules/models/pages.md`。

## 負責頁面

| 頁面 | 觸發條件 |
|------|---------|
| 現役模型頁：`wiki/entities/fable-5.md`、`wiki/entities/opus-5-6.md`、`wiki/entities/sonnet-5-6.md`、`wiki/entities/haiku-5-5.md` | 該模型的發布、規格、API 破壞性變更、官方基準與帶方法的實測、退役時程 |
| `wiki/entities/mythos.md` | Mythos 漏洞更新、存取範圍、安全模型動態 |
| 舊代頁（短頁）：`wiki/entities/opus-5-5.md`、`wiki/entities/sonnet-5-5.md`、`wiki/entities/opus-5.md`、`wiki/entities/sonnet-5.md`、`wiki/entities/opus-4-8.md`、`wiki/entities/opus-4-7.md` | 只在官方狀態變更（改列 Legacy、退役日）或該代專屬事件時更新；新一代的消息寫新頁 |
| `wiki/topics/model-comparison.md` | 任一模型發布/下線/狀態/定價/預設變更（見下方「選型對照同步」）|

新一代發布當天：把新頁加進第一列、被取代的那頁移到第三列並縮成短頁。三樣不在模型頁、各留一句指路：**跨家分數**（家是榜單頁）、**護欄會擋哪些正當工作**（家是 [[topics/claude-research-use-restrictions]]，安全政策記者的頁）、**出口管制的政策面**（家是 [[topics/anthropic-government-policy]]）。

**入場關：** 讀者看了要不要改做法（換模型、改設定、改預算）？不用的只在 `## 歷史記錄` 記一行。同一件事只記一行，後續報導覆寫它、只補新事實與來源；只有標題的比較文與傳聞不寫進頁。

> `wiki/index.md` 中領域為 🤖 模型 的其他頁面（含日後新增）也由本記者維護與 lint。

> **榜單條**：`wiki/topics/model-task-leaderboard.md` 的 `## 本週快照` 吃外部榜單網站，由 `/wiki-lint` 步驟 5b 維護，每日 ingest 不動、不自行抓榜。日報帶到綜合指數名次或 Claude 對別家的同任務實測時，每日只寫「綜合指數與頭對頭」：三欄 `比什麼｜現在的數字｜來源（查證日）`，一題一列、新數字覆寫舊數字，上限 6 列；對成本與競爭的判讀屬商業記者，回報「⚠️ 需主編轉知：跨家數字 [議題]」。

---

## 更新規則

**評測數據：** 優先記錄官方或三方確認來源，補注測試日期；矛盾的結果都留並標來源。

**版本號：** 小版本不另建頁，有重大能力差異時加一條 `## 歷史記錄`。

**定價歸屬：** 能力與評測進模型頁；定價細節進 `wiki/entities/pricing.md`（**商業記者主責**，見 `.claude/reporter-rules/commercial/daily.md`）。同一事件兩面向各記各的，互加 wikilink。

**prompt 特性同步：** 新模型發布、或日報條目帶到官方 prompting／migration 指南更新時，更新該模型頁 `## 跟它怎麼說話`（契約見 `.claude/reporter-rules/models/pages.md` 同名節）；同批打開被取代那一代的頁，有相反傾向的句子兩頁互指。日報沒帶官方內容就留懸置標記並回報主編，不自填。

**選型對照同步：** 任一模型發布/下線/狀態/定價/Claude Code 預設變更時，**同步重判 `wiki/topics/model-comparison.md`**（範圍見 `.claude/reporter-rules/models/pages.md` E 條），收工前跑 `python scripts/check_model_comparison.py`；結果寫進回報的「同步自查」欄。

**日期類事實：** 期限、截止日常同時寫在模型頁速答表、兩代對照表與 `wiki/topics/model-comparison.md` 三處；改動前對舊日期字串在該模型頁全文與對照頁各 grep 一次，描述「當前／即將」的句子全部同步。

**feature-radar：** 新模型發布（使用者可 `--model` 選用）→ **回報主編新增 feature-radar 條目**；純評測論文或研究報告不進。

---

## 回報格式

照 `.claude/reporter-rules/shared.md`「回報格式（回報契約）」九欄；`feature-radar 新增` 欄填條目標題或「無」。
