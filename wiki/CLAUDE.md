# Wiki 知識庫規則

一般 wiki 查詢時自動載入。**執行 ingest / lint 操作時，必須同時讀取 `.claude/skills/wiki-ingest/references/classification.md`**（分類標準與派工流程）。頁面格式模板見 `.claude/reporter-rules/page-templates.md`。

**直接編輯任何 wiki 頁面前**（不限 ingest／lint，臨時改一頁也算），先讀 `.claude/reporter-rules/daily-contracts.md`（表格儲存格上限、懸置標記語法）與 `.claude/reporter-rules/shared.md`（書寫風格硬上限、讀者語言禁詞）。這兩份不會自動載入，機械閘只在 `run_tests` 時才紅。

---

## 目錄結構

```
wiki/
├── index.md         ← 查詢入口，所有頁面目錄
├── log.md           ← Append-only 時序紀錄
├── overview.md      ← 當前局勢綜覽（每週更新）
├── feature-radar.md ← 官方功能熱度追蹤（每次 ingest 更新）
├── reader-notes.md  ← 使用者「記一下」的待辦收件匣（weekly-review 每週消費）
├── entities/        ← 模型、功能、人物、產品的持久頁面
└── topics/          ← 跨日追蹤的進行中議題
```

---

## 資訊架構哲學：每個事實只有一個家

三層各司其職：

| 層 | 角色 | 時間性 | 內容紀律 |
|---|---|---|---|
| `index.md` | **地圖**——讀一次就知道該去哪頁 | 只有現在，可整個覆寫 | 只放慢變的路由事實（頁面存在、領域、狀態、一句鉤子）；快變事實（日期、熱度、近況）留在頁面標頭，盤點用 Grep。**鉤子不放 `⟨Q-nn⟩` 短標記**（序號只在所屬頁面內有意義），懸置在鉤子裡只寫狀態詞（「待核實」「❓」） |
| `entities/`、`topics/` 頁面 | **被策展的現在**——有敘事、有結論 | 主動清理歷史（callout 覆寫、現況兩段上限、逾期汰除） | 只寫「現在是什麼」；完整歷史不歸它 |
| `log.md` | **不會遺忘的過去**——頁面清掉的判斷軌跡都在這 | append-only，一字不可改 | 收留在別處被明令清除的東西：未收錄決策、品質備註、主編判定理由、本機承接與需使用者端設定事項、Query 條目 |

**判斷式（新增任何欄位、區塊、副本前必問）：** 這個事實的家在哪？已有家 → 指路（wikilink／Grep），不複製。index 堆進會變的事實就會漂移；該記進 log 的沒記，事後就不可考。

**index 拆分門檻：** 維持單一 `index.md`，目錄表超過 **~150 列或 ~20k 字元**時重新評估拆分；屆時**按領域拆、不按資料夾拆**（領域索引對齊記者的認領邊界）。

---

## 🚫 絕對限制

- `news/` 為唯讀原始資料，**不可修改**
- `log.md` **只能 append**，不可修改既有條目
- 繁體中文為主；英文術語保留英文

---

## 搜尋策略（查詢分流）

依問題型態選路徑，不要一律先讀 index：

1. **專有名詞／issue 編號／錯誤碼**（如 `ECONNRESET`、`#826`、版本號）→ 直接 Grep `wiki/`（必要時擴及 `news/`）。目錄摘要不含這類字串。
2. **概念／選型／主題**（「哪頁在講 X」）→ 先把問句改寫成二到四種說法（中英對譯、庫內可能的用詞、上下位概念），跑 `python scripts/wiki_search.py "<問題原句>" "<改寫 1>" "<改寫 2>" …`（全文 BM25，回傳頁＋最佳段＋行號；只比字面，用詞落差靠改寫橋接），再讀 `wiki/index.md` 目錄表挑頁補候選。**列出的候選頁全部開**（頁面頂部 callout 即最新動態），不憑 index 摘要或關鍵字字面再篩一次。候選少於 3 頁、有低覆蓋或零命中 → 加 `--expand`（沿 wikilink 圖擴散一跳）；仍零命中而你認為該有 → 讀 `wiki/index.md` 學庫內用詞，換一批改寫再查。子故事頁不另列，在母頁列摘要格的 `↳ 子故事：` 投影裡，挑根頁或投影中的子頁都可以。
3. **結構性盤點**（哪些頁某狀態／某領域／多久沒更新）→ Grep 頁面標頭欄位（如 `最後新聞更新`、`狀態`），不需逐頁閱讀。
4. **「最近發生什麼」**→ `wiki/log.md`（先 Grep 日期定位再讀該段，不可整讀）或 `news/` 日報。
5. **「誰負責某頁／某頁何時更新」**→ 讀維護註冊表：各記者資料夾 `.claude/reporter-rules/<類別>/daily.md` 的「負責頁面」表（表格契約在同資料夾 `pages.md`、週更在 `weekly.md`）＋ `.claude/skills/wiki-ingest/references/checklist.md` 的主編彙整清單（feature-radar／index／log／overview／anthropic-commitments／source_attribution）。
   - **讀表時確認處理條件**：頁面以明確列＋觸發條件出現才算「會被更新」；只被「領域＝X 的所有頁面歸本記者」概括條款覆蓋的，那只是所有權，沒有執行機制。
   - **子故事頁的處理條件**＝母頁對應規則檔的路由表；母頁結論層為週更（觸發邊登記在該類 `weekly.md`）。階層紀律見 `.claude/reporter-rules/page-lifecycle.md`「頁面拆分原則」。
   - 全庫 grep 只用在兩種情況：否定證明（「X 有沒有被收錄過」須全掃零命中）與診斷註冊表本身失效（頁面該更新而沒更新）。
6. **引用關係／頁間路徑／議題散佈**（「誰引用 X」「A 到 B 怎麼連」「X 議題散在哪幾節」「分群 vs 領域健檢」）→ `python scripts/wiki_graph.py explain <頁slug>`／`path <頁A> <頁B>`／`sections <關鍵詞>`／`cluster`／`sources <頁slug>`（列出該頁歸因帳本的條目標題＋原始 URL；帳本 07-11 起收，更早走日報）。輸出含行號，可直接 Read offset 跳讀。單跳找字串仍用 Grep（第 1 路）。

---

## 連結慣例

wiki 正文的連結寫法以 web reader 解析器（`web_reader/assets/app.js` 的 `parseWikilink()`）吃得下的為準。下表以外的 Obsidian 語法在網站上會壞掉，不寫入 `wiki/`：

| 語法 | 用途 | 判斷 |
|------|------|------|
| `[[entities/x]]`、`[[topics/x]]` | 內部連結（含目錄前綴）| ✅ 預設寫法；網站自動顯示中文頁名，不必為了好看手寫別名 |
| `[[feature-radar]]`、`[[news/YYYY-MM-DD]]` | 根頁面、日報連結 | ✅ |
| `[[頁面\|別名]]` | 別名顯示 | ✅ 只在句子需要特定措辭時用（如「取代 [[entities/opus-4-8\|Opus 4.8]] 成為次旗艦」）|
| `[[頁面#標題]]`、`[[#本頁標題]]` | 跳到該頁某段 | ✅ 錨點須為目標頁的 **h2–h4 標題原文**；建置的 `check_wikilink_anchors()` 會驗，打錯或標題改名會 WARN |
| `%% 維運備忘 %%` | 註解（單行或跨行）| ✅ `scripts/build_web.py` 建置時剝除。「刪不掉但讀者不該看到」的話寫這裡，見 `.claude/reporter-rules/shared.md`「維運備忘的家」 |
| `![[頁面]]`、`![[圖片.png\|300]]` | 嵌入 / 轉引 | ❌ 網站無嵌入渲染，原樣輸出 `![[...]]` |
| `[[頁面#^區塊id]]`、段落尾 `^區塊id` | 區塊引用 | ❌ 解析器不支援 |

- 指向長頁面的特定段落時優先用錨點（`詳見 [[topics/model-comparison#快速選型表]]`），不只寫頁名。
- 要改用嵌入或區塊 id，先擴充 `parseWikilink()` / `wikilinkButtonHtml()` 與 `scripts/build_web.py` 的 `check_wikilinks()`，不可只改 wiki 內文。
- 引用日報：`[[news/2026-04-25]]`；外部：`[標題](url)`。
- 來源歸因不寫入 wiki 正文：記者在回報訊息的「來源歸因」欄回報，由主編 append 至 `data/source_attribution.jsonl`，規則見 `.claude/reporter-rules/shared.md`。
