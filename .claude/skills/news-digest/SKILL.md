---
name: news-digest
description: 每日 pipeline Step 1b：讀 gathered_items.json 寫 news/ 日報並自檢、commit；骨架見 format.md，判準見 selection.md。
disable-model-invocation: true
---

# Step 1b：生成日報

由 `.claude/skills/news-pipeline/SKILL.md` 的 Phase A 背景 agent 讀取執行，接在 `.claude/skills/news-gather/SKILL.md` 的 Step 1a 之後、Step 1c 之前。REPO_ROOT／PYTHON／TARGET_DATE 由派工 prompt 傳入。**本 skill 不 spawn 子 agent。**

兩份參考檔，正文不重述：

- **格式** → `.claude/skills/news-digest/references/format.md`（機械契約字串表、骨架、每條排版格式、檔尾規則）
- **選材** → `.claude/skills/news-digest/references/selection.md`（聚焦門檻、各區塊收錄條件、防重複、禁詞清單）

各步照順序做。標「閘」的步驟 exit 0 才往下；腳本的錯誤訊息會說怎麼改，照改後重跑。

---

## 0-1. 新鮮度防線（強制，生成前先做）

讀 `src/gathered_items.json`，確認 `date` 等於 TARGET_DATE 且 `items` 非空。

- 兩者皆滿足 → 繼續。
- 任一不滿足 → **中止，不生成假日報**。Step 6 log 寫 `ABORTED: gathered_items.json date=<實際值> items=<數量>，非目標日期的新鮮資料`，結束。

本機與雲端都執行。replay 路徑（`cp` 原料副本）檔名差一個字就會 replay 錯一天，只有這一步擋得住。

## 0-2. 原料健康檢查（強制）

```
PYTHON REPO_ROOT\scripts\check_gather_health.py
```

- exit 0 且輸出無 ⚠️ → 正常生成。
- exit 0 但輸出有 ⚠️ → 照常生成，在日報 `📡 來源狀態` 區塊上方加一行 `> ⚠️ 本日 N 個來源抓取失敗，涵蓋面較平日窄`，Step 6 log 一併記錄。
- exit 2 或 3 → **中止，不生成日報**。Step 6 log 寫 `ABORTED: gather health check failed` 加腳本輸出，結束。

門檻住腳本常數，要調改腳本。

## 0-3. Pipeline 互斥鎖（強制，動筆前）

本機與雲端共用一把遠端鎖，同一時間只有一個執行者產日報與 wiki：

```
PYTHON REPO_ROOT\scripts\pipeline_lock.py acquire --date TARGET_DATE --require-absent news/TARGET_DATE.md
```

backfill 模式（明確覆寫既有日報）不帶 `--require-absent`。

- exit 0 → 繼續。輸出 ⚠️「無法驗證、放行」時照常進行，Step 6 log 抄那一行。
- exit 1 → 別的執行者持有中：**中止**，Step 6 log 抄腳本輸出的 `ABORTED: pipeline lock held by …`，結束。
- exit 4 → 日報已在 origin（腳本已放鎖）：**中止**，Step 6 log 寫 `ABORTED: digest already exists (after lock)`，結束。

取得鎖之後，完成、中止、失敗任何一種結束，都要在 `.claude/skills/web-publish/SKILL.md` Step 6 寫完 log 後放鎖；漏放會讓下一個執行者卡到逾時（3 小時）。

## 1. 讀料

讀取 `src/gathered_items.json`。

## 1a. 前幾天的聚焦（強制，生成前先做）

```
PYTHON REPO_ROOT\scripts\check_focus.py TARGET_DATE --list
```

印出前 5 份日報的聚焦。挑今天聚焦時逐條對照：同一件事（即使換了媒體、換了說法）照 `.claude/skills/news-digest/references/selection.md`「📌 今日聚焦」的跨日規則處理。

## 2. 生成

直接用繁體中文生成日報 Markdown，不呼叫任何外部 API。骨架與語氣分寸照 `.claude/skills/news-digest/references/format.md`，各區塊收什麼照 `.claude/skills/news-digest/references/selection.md`。

## 3. 寫入

寫入 `news/TARGET_DATE.md`。📡 來源狀態表不手寫，正文寫完後由腳本產生並就地寫入：

```
PYTHON REPO_ROOT\scripts\digest_source_table.py TARGET_DATE --write
```

exit 2 是找不到當日 gathered 資料或日報檔，回 0-1；exit 1 是 `src/gathered_items.json` 自身的候選數與 `article_count` 不符，照寫入，Step 6 log 記一行交人查抓料端。

## 3a. 格式自檢（強制）

```
grep -cE '^\*\*\[.+\]\(https?://' news/TARGET_DATE.md
```

今日聚焦以外的每個條目貢獻一個匹配，正常日報 ≥ 5。輸出 0 表示條目格式錯誤，依 `.claude/skills/news-digest/references/format.md`「每條排版格式」重寫再檢。

## 3a-2. 內規外洩自檢（強制）

對 `news/TARGET_DATE.md` 跑 `.claude/skills/news-digest/references/selection.md`「禁詞清單」節的 grep，應為零命中；有命中就刪除該段再檢。

## 3a-3. 聚焦跨日重複閘（強制）

```
PYTHON REPO_ROOT\scripts\check_focus.py TARGET_DATE
```

閘。列出的每一項：沒有新進展的移出聚焦；有新進展的改 `[持續追蹤]（續 MM-DD）` 並寫出新在哪，連結標籤改成真正的出處。字面比對抓不到換說法的重登，那部分靠 1a。

## 3a-4. 跨區塊重述與版式閘（強制）

```
PYTHON REPO_ROOT\scripts\check_digest_layout.py TARGET_DATE
```

閘。三類違規的改法：

- 跨區塊重述 → 後出現的那句改成只講增量，寫不出增量就整則移除。
- 常設區塊缺席或超過上限 → 補 `> 本日無……` 行，或依今日訊號砍到上限。
- 標頭文章數與來源表「進候選」合計不符 → 標頭照抄 `article_count`。

刪改條目或改標頭後重跑 `digest_source_table.py --write`（「刊出」欄會變）。

## 3b. 來源狀態表存在性檢查（強制）

```
grep -c "^| .* | [✅❌] | [0-9]" news/TARGET_DATE.md
```

應 ≥ 8；不足就重跑第 3 步的腳本再檢。

## 3d. 摘要忠實度自檢（強制）

記者讀你寫的摘要來沉澱 wiki，摘要失真會變成長期污染。

- 抽樣：今日聚焦全抽，其餘區塊各抽 1 條（合計約 8–10 條）。
- 逐條對照 `src/gathered_items.json` 同 URL 條目的 `title`／`summary`：說明句的事實成分（數字、版本號、主詞、因果、結論）要能從原文支撐，原文沒有的具體數字或結論不可出現。只查事實有無依據，不管語氣、取捨、詳略。
- 不符 → 以原文為準改寫，改完重檢。
- 回報寫「忠實度自檢：抽 N 條，改寫 M 條」；M ≥ 3 在回報標 ⚠️，由主編判定是否深查並當輪處理。

## 3e. 週報未結案預告偵測（機械，非 LLM）

```
PYTHON REPO_ROOT\scripts\scan_open_forecasts.py TARGET_DATE
```

拿 `weekly/` 最新一期未結案預告的查證關鍵字比對今日日報，命中 append 到 `weekly/open-signals.jsonl`，供下期週報回收。純字串比對，不改日報；失敗只記錄，不阻斷 pipeline。

**這一步必須留在選材與寫入之後。** 選材階段若知道週報在賭什麼，會傾向撿能證實預告的條目（確認偏誤），命中率虛高，也破壞每月聚焦校準的獨立性。規格見 `.claude/skills/weekly-report/references/forecast.md`。

## 3f. 懸置標記命中偵測（機械，非 LLM）

```
PYTHON REPO_ROOT\scripts\scan_pending_verifications.py TARGET_DATE
```

拿 wiki 全庫「懸置標記」（`.claude/reporter-rules/daily-contracts.md`「懸置標記語法」節）的探針比對今日日報，命中 append 到 `data/pending-signals.jsonl`，並在 stdout 印出依記者分組的派工附件。

- 執行 Step 2 的主 session 把各記者類別的附件段落原樣附進該記者的派工訊息。
- B 級（僅單一弱探針命中且僅在內文）只記入 jsonl，不轉貼給記者。
- 純字串比對，不改 wiki；失敗只記錄，不阻斷 pipeline。

## 3g. 截止日到期前強制官方複查（機械，非 LLM）

```
PYTHON REPO_ROOT\scripts\scan_expiring_deadlines.py
```

掃全 wiki 的「⏰ 倒數中」表列與散文 `⏰ YYYY-MM-DD` 標記，列出已過期與 7 天內到期者；無命中印「無需複查的截止日」。失敗只記錄，不阻斷 pipeline。

記者不處理這批（沒有 web 工具，不可自行推斷）。主編層在 `.claude/skills/web-publish/SKILL.md` Step 3 commit 前重跑本腳本，WebFetch 查官方原文後三選一並直接執行，處置結果進完成摘要「📋 需使用者端設定」區的 ⏰ 行：

- 日期仍有效 → 不動。
- 已延長 → 更新截止日並記事件。
- 已作廢 → 移除倒數，並回掃全庫引用方（同一截止日常散在 3 處以上）。

## 4. Commit（先不 push）

```
git -C REPO_ROOT add news/TARGET_DATE.md
git -C REPO_ROOT add data/pending-signals.jsonl
git -C REPO_ROOT commit -m "news: daily digest TARGET_DATE"
```

- 不 push，所有變更在 Step 5 統一推送。
- `data/pending-signals.jsonl` 是 3f 的產出，無變更時 `git add` 為 no-op。
- commit 失敗 → 停止並回報錯誤，不繼續後續步驟。

commit 成功後回到 `.claude/skills/news-gather/SKILL.md` 的 `Step 1c：確認 emitted-cache`。

---

> **沿革檔：** `docs/rules-changelog/news-pipeline-steps.md`——條文中「沿革檔 YYYY-MM-DD」皆指該檔對應段（歷史敘事不進 agent 讀取範圍）
