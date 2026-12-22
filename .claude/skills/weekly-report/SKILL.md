---
name: weekly-report
description: 產生本週週報（頭條＋記者專欄＋技術補充＋下週看什麼＋數字），輸出 weekly/YYYY-Wnn.md。週報本體，通常由 /weekly 代為呼叫。
disable-model-invocation: true
---

# Weekly Report — 週報產生

> **這是週報本體，不是每週的入口。** 平常跑 `/weekly`（總指揮，會依序帶起本 skill 與 `.claude/skills/wiki-weekly-review/SKILL.md`）；單獨執行只在補跑或修正單一期週報時使用。
> 單獨執行時，收尾（步驟 6）由本 skill 自己負責；由 `/weekly` 帶起時，**步驟 6 一律跳過**，收尾交給總指揮統一做（單一 push，理由見該檔）。

頭條抓本週重點，專欄抓各專欄本週最熱的討論，再補一些技術面。

**讀者：** 使用者自己＋會分享給別人（冷讀者要能讀懂，基礎概念不可跳過）。
**全文 5 分鐘讀完。**

**使用方式：** `/weekly-report` 產生本週（今日所在 ISO 週）；`/weekly-report 2026-W30` 指定週次（用於補跑或修正），週次即 `$ARGUMENTS`。

五份參考檔，正文不重述——**寫該段之前逐字讀對應那份**：

| 參考檔 | 內容 |
|---|---|
| `.claude/skills/weekly-report/references/contracts.md` | 機械契約字串表（script 會 grep 的字串只住那裡） |
| `.claude/skills/weekly-report/references/headline.md` | 第 (1) 段：頭條怎麼選、標題與正文怎麼寫 |
| `.claude/skills/weekly-report/references/columns.md` | 第 (2) 段：本週版本、討論綜述、記者專欄、本週要動的事；全篇來源與讀者語言 |
| `.claude/skills/weekly-report/references/forecast.md` | 第 (3)(4) 段：兩表格式、回收書寫紀律、帳目生命週期、判準四規格、檔尾數字 |
| `.claude/skills/weekly-report/references/cold-read.md` | 讀者把關：動筆前的頭條盲選、定稿後的出刊前冷讀、紀錄格式 |

---

## 步驟

### 1. 決定週次與輸出路徑

取 ISO 週號（若 `$ARGUMENTS` 指定則用指定值，否則用今日所在週），輸出至 `weekly/YYYY-Wnn.md`（`weekly/` 目錄不存在則建立）。

### 2. 蒐集素材

**先 `git pull --rebase`，再列 `news/`**——日報是雲端班次產的，不 pull 會漏掉最新幾天，定稿後補不回選題。

**選題素材**（決定寫什麼）固定涵蓋窗：**近 7 日** `news/*.md`（唯讀，不可修改）＋ `wiki/log.md` 同期 ingest 紀錄＋ `wiki/feature-radar.md`＋ **`wiki/reader-notes.md` 狀態 ⏳ 的 🔍 興趣主題**。

**社群熱度補掃**（每期必做）：日報的社群來源只有 Hacker News 與 dev.to，看不到其他平台在吵什麼。用 WebSearch（`mode: "extended"`）查三題，各一次：本週 Claude／Claude Code 的社群討論、本週官方新產品的使用者反應、本週別家 coding agent 或模型的大新聞；再用 `https://hn.algolia.com/api/v1/search` 查本週高分串核對。搜到而日報沒有的題，列為選題候選；引用只用打得開的頁面，搜尋摘要本身不是出處。別家的消息只在會改變 Claude 使用者選擇時寫。搜不到就在檔尾註明「社群補掃無新增」。

**內容素材**（決定深度）不受此窗限制——`wiki/` 既有頁面、歷史日報、官方文件、外查的第三方來源都可用，只要連結可點。

### 3. 防重複

掃描近幾期 `weekly/*.md` 的頭條與專欄標題。撞題時要有這週的新東西才再上。

### 4. 撰寫四段式結構

**動筆前先過頭條盲選**：候選並排列完後，照 `.claude/skills/weekly-report/references/cold-read.md` 第一關派讀者選，讀者選的就是頭條。主編不自己定頭條。

| 段 | 規範檔 |
|---|---|
| (1) 頭條（給誰看、怎麼選、字數都住右欄） | `.claude/skills/weekly-report/references/headline.md` |
| (2) 技術討論＋專欄（本週官方出了什麼／討論綜述／記者專欄三取二／本週要動的事） | `.claude/skills/weekly-report/references/columns.md` |
| (3) 下週看什麼（新開表在上、回收表在下） | `.claude/skills/weekly-report/references/forecast.md` |
| (4) 檔尾數字（2–5 個讀者用得上的數字，條列不得寫成表格） | `.claude/skills/weekly-report/references/forecast.md` |

四段的節標題、表頭、判準尾巴等字串一律照 `.claude/skills/weekly-report/references/contracts.md`，不憑記憶寫。

### 4b. 出刊前冷讀（不可略過）

`python scripts/check_weekly_ledger.py` 綠了之後，照 `.claude/skills/weekly-report/references/cold-read.md` 第二關派讀者讀定稿，沒過就改、最多兩輪，結果寫進 `weekly/cold-read.jsonl`。這一期沒有紀錄，`scripts/check_weekly_ledger.py` 會擋下 build。

### 5. 凍結存檔

寫入 `weekly/YYYY-Wnn.md` 後視為當週凍結版本，不因後續 ingest 回頭修改（下週報若要回收上週對錯，於新一期第 (3) 段處理，不修舊檔）。例外有三個：(1) 同日發現、同日改的可讀性缺陷——凍結擋的是「因後續 ingest 回頭改事實」，不是「讀者說看不懂而改寫法」；事實一個字都沒動時，當天可以改寫。(2) `/weekly` 步驟 3.0 的涵蓋窗補掃是第二個例外，只改會誤導讀者的事實判定。(3) 使用者指出頭條選題不當並要求重選時，可以換頭條：新頭條只用原涵蓋窗內的素材，原頭條的事實降到「本週官方出了什麼」或「討論綜述」、事實與來源連結都留著，預告與回收兩張表不動，`wiki/log.md` 記一筆換了什麼與為什麼。

### 6. 收尾閉迴路

> **由 `/weekly` 帶起時跳過本步驟**（`.claude/commands/weekly.md` 會在三段都跑完後統一收尾）。只有單獨執行 `/weekly-report` 補跑時才執行以下內容。

**沒有這一步，週報只會躺在工作目錄裡**：未 commit、未 build（web reader 的「週報」分頁仍顯示「尚無週報」）、未 push（線上看不到）。

- commit 範圍與訊息：`git -C REPO_ROOT add weekly/`（含 `weekly/cold-read.jsonl`） → `commit -m "weekly: YYYY-Wnn 週報"`；web commit 訊息用 `"web: rebuild YYYY-Wnn 週報上站"`
- **其餘照 `.claude/skills/web-publish/SKILL.md` 的 `Step 4`／`Step 5` 做，本檔不另寫一套**：build 前的閘 `scripts/gate_web_build.py`、擋下時的修復迴圈、build 與 web commit、單一 push、push 失敗重試、回報的 gate 欄寫法，全部以該檔為準
- **與排程的關係**：`/weekly` 沒有雲端排程，不會與 `daily-news-pipeline-cloud`（每日 12/17/22 UTC 三班）或 `weekly-wiki-lint-cloud`（每週六 03:00 UTC）衝突；產出檔在 `weekly/`，與那兩者會動的 `news/`、`wiki/` 不重疊

---

## 編輯守則

- **淡週寧短勿編**：本週材料單薄時，各段落寧可寫短，不可為了填滿篇幅硬湊。
- **查無不補位**：任一段落找不到夠格的題目時，直接省略該段並註明「本週略過」，不可用不夠格的材料硬填。
- **引用具名出處**：所有事實性陳述附具名來源（媒體名、issue 編號、討論串連結等），不可空泛歸因「社群」「有人」。
- 互動數（讚數、留言數等）一律標「（MM-DD 快照）」，避免讀者誤判為即時數字。
- 與 `.claude/skills/wiki-weekly-review/SKILL.md` 分工寫死：對內策展與對外交付**由 `/weekly` 依序帶起，但不可合併成同一段工作**，順序固定為週報先、策展後（三個理由見 `.claude/commands/weekly.md`）。

---

## 邊界

- 由本機 session 執行（`/weekly` 帶起或單獨補跑）；外查要網路，無網路環境產出時改寫素材自足的題，並在檔尾註明。
- 繁體中文為主；`news/` 唯讀，不可修改日報內容；不自行改 `wiki/reader-notes.md` 的狀態。
- 契約字串一律以 `.claude/skills/weekly-report/references/contracts.md` 為準，改任何一格必須同步該表右欄消費端。
- 驗證閘：`scripts/check_weekly_ledger.py`（掛在 `scripts/run_tests.py` 內）綠了才算完；單獨執行時的 build 閘與擋下後的處置見步驟 6。

> **沿革檔：** `docs/rules-changelog/weekly-report.md`——條文中「沿革檔 YYYY-MM-DD」皆指該檔對應段（歷史敘事不進 agent 讀取範圍）
