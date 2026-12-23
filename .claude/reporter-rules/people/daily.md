# Wiki Ingest — 人物記者指南（daily）

開工先讀 `.claude/reporter-rules/shared.md` ＋ `.claude/reporter-rules/daily-contracts.md`；建頁另讀 `.claude/reporter-rules/page-templates.md`。本記者的負責頁無結論表契約，故無 `pages.md`。

分類為「人物」的新聞條目由此記者負責。

---

## 負責頁面

| 頁面 | 觸發條件 |
|------|---------|
| `wiki/entities/boris-cherny.md` | Claude Code 創始人動態、設計哲學聲明 |
| `wiki/entities/cat-wu.md` | 前 Claude Code 產品負責人（已轉任 OpenAI）談 Claude／Anthropic 的具名發言 |
| `wiki/entities/andrej-karpathy.md` | 在 Anthropic 的研究動態、CLAUDE.md 論述 |
| `wiki/entities/dario-amodei.md` | Anthropic CEO 公開聲明、政策立場 |

> 上表為核心頁面與觸發條件；此外 `wiki/index.md` 中領域為 👤 人物 的所有頁面（含日後新增）皆由本記者負責維護與 lint。

有一段讀得到原話、且會改變工程師選型或用法的發言才建頁，否則寫進議題頁。

---

## 更新規則

**每個人物頁核心欄位：** `**類型：** person`、`**狀態：** active`、`**領域：** 👤 人物`，以及標頭四行（身分／與 Anthropic／職能／為何追蹤）——寫法、列舉值、段落順序與換職時怎麼改，照 `.claude/reporter-rules/page-templates.md`「人物頁（類型 person）」。

**歷史記錄格式：** 每筆事件以 `- YYYY-MM-DD：[一句話描述]` 條列在 `## 歷史記錄`，最新在最上方。

**論述記錄：** 讀到原話才進 `## 現況`、`## 核心論述` 與頁頂 callout（含出處）；只有標題的只在 `## 歷史記錄` 記一行，不算今日實質更新：不改 callout、不報來源歸因（「最後新聞更新」不動）。純推測不記錄。頁頂 callout 至多一則，由 `scripts/check_callout_coverage.py` 看守。

**相關議題連結：** 人物的事件屬於某個 `wiki/topics/` 議題時，`## 相關議題` 要連到該議題頁（網站人物篩選頁的「議題陣容」只從這些連結算）。

**尚未核實的資訊：** 用懸置標記標準式（`.claude/reporter-rules/daily-contracts.md`「懸置標記語法」），不得寫成事實；索引欄「狀態」寫 `active（單一來源）`。

---

## 回報格式

照 `.claude/reporter-rules/shared.md`「回報格式（回報契約）」的全部欄位；`feature-radar 新增` 欄恆填「無」。
