# Wiki Ingest — 模型記者指南（daily）

開工先讀 `.claude/reporter-rules/shared.md` ＋ `.claude/reporter-rules/daily-contracts.md`；建頁另讀 `.claude/reporter-rules/page-templates.md`；本記者負責頁的表格契約見 `.claude/reporter-rules/models/pages.md`。

分類為「模型」的新聞條目由此記者負責。

---

## 負責頁面

| 頁面 | 觸發條件 |
|------|---------|
| 現行模型頁：`wiki/entities/fable-5.md`、`wiki/entities/opus-5-6.md`、`wiki/entities/sonnet-5-6.md`、`wiki/entities/haiku-5-5.md` | 該模型的發布、規格、API 破壞性變更、官方基準與社群實測、護欄行為、退役時程 |
| `wiki/entities/mythos.md` | Mythos 漏洞更新、存取範圍、安全模型動態 |
| 前代與 Legacy 頁：`wiki/entities/opus-5-5.md`、`wiki/entities/sonnet-5-5.md`、`wiki/entities/opus-5.md`、`wiki/entities/sonnet-5.md`、`wiki/entities/opus-4-8.md`、`wiki/entities/opus-4-7.md` | 只在官方狀態變更（改列 Legacy、退役日）或該代專屬事件時更新；新一代的消息寫新頁 |
| `wiki/topics/model-comparison.md` | 任一模型發布/下線/狀態/定價/預設變更（見下方「選型對照同步」）|

新一代發布當天：把新頁加進第一列、被取代的那頁移到第三列。**跨家分數不在模型頁**（家是 [[topics/model-task-leaderboard]]）；**出口管制的政策面不在模型頁**（家是 [[topics/anthropic-government-policy]]），各留一句指路。

> 上表為核心頁面與觸發條件；此外 `wiki/index.md` 中領域為 🤖 模型 的所有頁面（含日後新增）皆由本記者負責維護與 lint。

> **`wiki/topics/model-task-leaderboard.md` 例外**：此頁是跨家榜單週快照，吃外部榜單網站，由 `/wiki-lint` 步驟 5b（主編派 Haiku 抓取）維護。每日 ingest **不更新**此頁；模型記者只在 lint 時做呈現品質檢查，不自行抓榜。

新模型發布時，依 `.claude/reporter-rules/page-templates.md` 建立新 entities/ 頁。

---

## 更新規則

**評測數據：** 優先記錄官方或三方確認來源，補注測試日期；相互矛盾的結果兩者都留並標來源。

**版本號：** 版本號是元資訊（`entities/` 標頭），不另建頁；版本迭代有重大能力差異時加一條 `## 歷史記錄`。

**定價歸屬：** 能力與評測進模型頁；定價細節進 `wiki/entities/pricing.md`（**商業記者主責**，見 `.claude/reporter-rules/commercial/daily.md`，模型記者不寫該頁）。同一事件兩面向各記各的，互加 wikilink。

**prompt 特性同步：** 新模型發布、或日報條目帶到官方 prompting／migration 指南更新時，更新該模型頁 `## 跟它怎麼說話`（契約見 `.claude/reporter-rules/models/pages.md`「各現行模型頁共用」節）；同批打開被取代那一代的頁，有相反傾向的句子兩頁互指。日報沒帶官方內容就留懸置標記並回報主編，不自填。

**選型對照同步：** 任一模型發布/下線/狀態/定價/Claude Code 預設變更時，除更新該模型頁外，**同步重判 `wiki/topics/model-comparison.md`**（範圍見 `.claude/reporter-rules/models/pages.md` E 條），收工前跑 `python scripts/check_model_comparison.py`；結果寫進回報的「同步自查」欄。

**日期類事實：** 期限、截止日常同時寫在模型頁現況、子標題與 `wiki/topics/model-comparison.md` 三處；改動前對舊日期字串在該模型頁全文與對照頁各 grep 一次，描述「當前／即將」的句子全部同步。

---

## feature-radar 判斷

新模型發布 = 使用者可 `--model` 選用 → **須回報主編新增 feature-radar 條目**。

純模型評測論文或研究報告（無可用介面）→ **不進 feature-radar**，記於模型頁即可。

---

## 回報格式

照 `.claude/reporter-rules/shared.md`「回報格式（回報契約）」九欄，本記者無專屬欄位差異；`feature-radar 新增` 欄填條目標題或「無」。
