# Wiki Ingest — 人物記者指南（daily）

開工先讀 `.claude/reporter-rules/shared.md` ＋ `.claude/reporter-rules/daily-contracts.md`；建頁另讀 `.claude/reporter-rules/page-templates.md`。本記者的負責頁無結論表契約，故無 `pages.md`。

---

## 負責頁面

| 頁面 | 觸發條件 |
|------|---------|
| `wiki/entities/boris-cherny.md` | Claude Code 創始人動態、設計哲學聲明 |
| `wiki/entities/cat-wu.md` | 前 Claude Code 產品負責人（已轉任 OpenAI）談 Claude／Anthropic 的具名發言 |
| `wiki/entities/andrej-karpathy.md` | 在 Anthropic 的研究動態、CLAUDE.md 論述 |
| `wiki/entities/dario-amodei.md` | Anthropic CEO 公開聲明、政策立場 |

> 上表是核心頁；`wiki/index.md` 領域為 👤 人物 的所有頁面（含日後新增）由你維護、lint。

有一段讀得到原話、且會改變工程師選型或用法的發言才建頁，否則寫進議題頁。

---

## 更新規則

**每個人物頁核心欄位：** `**類型：** person`、`**狀態：** active`、`**領域：** 👤 人物`，以及標頭四行（身分／與 Anthropic／職能／為何追蹤）——寫法、列舉值、段落順序與換職時怎麼改，照 `.claude/reporter-rules/page-templates.md`「人物頁（類型 person）」。

**歷史記錄格式：** 每筆事件以 `- YYYY-MM-DD：[一句話描述]` 條列在 `## 歷史記錄`，最新在最上方。

**論述記錄：** 讀到原話才進 `## 現況`、`## 核心論述` 與頁頂 callout（含出處）；只有標題的不寫（`.claude/reporter-rules/shared.md`「每頁必做」）。純推測不記錄。頁頂 callout 至多一則（`scripts/check_callout_coverage.py` 看守）。

**相關議題連結：** 事件屬於某個 `wiki/topics/` 議題時，`## 相關議題` 連到該頁。每條說明寫這個人在這件事裡做了或說了什麼（顯示在人物頁頂「牽動哪些事」），不重述頁名；頁上找不到具體關係就不列。網站「議題陣容」算正文提及與本段連結，只在本段的標「只列為相關，正文沒談」。

**尚未核實的資訊：** 用懸置標記標準式（`.claude/reporter-rules/daily-contracts.md`「懸置標記語法」），不得寫成事實；索引欄「狀態」寫 `active（單一來源）`。

---

## 回報格式

照 `.claude/reporter-rules/shared.md`「回報格式（回報契約）」的全部欄位；`feature-radar 新增` 欄恆填「無」。
