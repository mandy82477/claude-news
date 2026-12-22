---
name: wiki-ingest
description: 讀取今日日報並更新 wiki 知識庫。每天聚合器執行後使用。
---

# Wiki Ingest

讀取今日日報，以多記者架構更新 wiki 知識庫。**TARGET_DATE** = 呼叫時傳入的日期（`$ARGUMENTS`，或 pipeline 傳入的 TARGET_DATE）；未提供則用今天的日期。

`.claude/skills/news-pipeline/SKILL.md` 的 Phase B 直接讀本 skill 執行，不另維護副本。

三份參考檔，正文不重述：

| 檔 | 內容 | 什麼時候讀 |
|---|---|---|
| `.claude/skills/wiki-ingest/references/classification.md` | 分類表、分流鐵則、routing 表 schema、派工正典 | 步驟 2 之前 |
| `.claude/skills/wiki-ingest/references/dispatch.md` | 類別↔角色檔對照表、各種派工的 prompt 模板 | 派工前逐字讀 |
| `.claude/skills/wiki-ingest/references/checklist.md` | 共用檔案逐檔寫入規則、完成前核對清單、完成摘要表 | 步驟 4、5 |

---

## 步驟

### 1. 確認今日日報與 wiki 現況

讀取 `news/TARGET_DATE.md`。若檔案不存在，停止並告知使用者。接著取三份派工要用的清單：

| 取什麼 | 指令 | 用在哪 |
|---|---|---|
| 當日未進日報的條目 | `python scripts/list_digest_omissions.py --date TARGET_DATE` | 與日報條目一起進步驟 2 分類 |
| 懸置標記命中 | `python scripts/scan_pending_verifications.py TARGET_DATE`（當日 `/news-pipeline` 已跑過 Step 3f 就直接取用它的輸出） | 依記者類別分組，原樣附在對應記者的派工訊息；該類別無命中寫「無」 |
| 轉知待接手 | `python scripts/pending_handoffs.py list` | 依目標記者分組，附在對應記者訊息的「轉知待接手」區塊；無則寫「無」 |

- 日報只留讀者要讀的重點，wiki 是沉澱層，要考慮全部原料。收不收由各類別記者依自己的門檻判斷：**不收可以，沒看過不行**。
- 懸置命中的「開發實務」組隨 4b 附給開發實務記者，「投資分析」組隨 4c 附給投資分析記者；輸出沒有這一組就寫「無」（「無命中記者」一行不列投資分析，不能拿它判斷）。語法規格見 `.claude/reporter-rules/daily-contracts.md`「懸置標記語法」節。
- 轉知帳本是 `data/pending-handoffs.jsonl`，主編端的登帳與結案見 `.claude/skills/wiki-ingest/references/checklist.md`。

同時讀取：
- `wiki/CLAUDE.md` — wiki 目錄結構與基本限制
- `.claude/skills/wiki-ingest/references/classification.md` — 分類表、分流鐵則與派工正典
- `wiki/index.md` — 取得所有現有頁面清單
- `wiki/log.md` — 確認最近是否已處理過同一份日報（避免重複 ingest）

### 2. 分類（主編）

主編要寫的只有一張 routing 表（url → 類別或排除理由，schema 與分類判準見 `.claude/skills/wiki-ingest/references/classification.md`）。先產骨架（每則原料一筆）：

```
python scripts/build_ingest_packets.py --date TARGET_DATE --init --routing data/ingest-packets/TARGET_DATE/routing.json
```

逐則填 `categories`（跨類別可填多個）；排除者填 `reason`；只針對該則的事實性提示寫 `note`；排除條目的摘要是殼層時補 `summary_override`。

**專頁定向抓取的條目（`topic` 欄非空）**：來源標籤 `Topic Watch / <slug>`，是為某個 wiki 專頁定向抓來的，直接路由給該 slug 所屬領域的記者，不走類別判斷。包裡會自動標 `專頁定向`。這批標題天生不含 Claude/Anthropic，記者不得因為「跟 Claude 沒關係」而略過，但仍依該專頁自己的觸發條件判斷收不收。

**寫帳、對帳與產包（派工前必跑）：**

```
python scripts/build_ingest_packets.py --date TARGET_DATE --routing data/ingest-packets/TARGET_DATE/routing.json --out data/ingest-packets/TARGET_DATE/
```

它依 routing 把每則原料 append 進 `data/classification-log.jsonl`、內呼 `python scripts/check_classification_log.py --date TARGET_DATE` 對帳，綠了才產包：每類一份 `<類別>.md`（太大會切成 `<類別>-k.md`）與給複核記者的 `排除.md`，並印出各包路徑與大小。無條目的類別不產包、不派工。

| 結果 | 意思 | 處置 |
|---|---|---|
| exit 1 | routing 有問題（訊息會指名），未寫帳、未產包 | 修 routing 重跑。重跑冪等；改判就改 routing 重跑，腳本 append 更正行（同 URL 最後一行為準） |
| exit 3 | 原料或日報缺檔 | 跑 `python scripts/check_classification_log.py --date TARGET_DATE` 分辨，見下兩列 |
| 對帳腳本 exit 2 | 原料已逾 14 天保留窗（逾期 backfill） | 改從 `news/TARGET_DATE.md` 手工整理各類節錄（每則標來源 slug），帳本每行 `reason` 註明「原料已逾保留窗，未對帳」，照常進步驟 3 |
| 對帳腳本 exit 3 | 原料在窗內卻缺檔或損毀 | 不得跳過，先修抓料（`docs/daily-automation.md`）再回來 |

### 3. 派工（Agent tool）

- **派給誰**：六類中每個有條目的類別各一位記者（`開發實務.md` 不在這一步派，見 4b），同批加派分類複核記者覆核 `排除.md`（當日排除 0 則則不派，完成摘要記「排除 0 則，未派複核」）。多個呼叫在同一訊息中同時發出。
- **怎麼派**：每個呼叫一律 `subagent_type: "general-purpose"` + 明寫 `model`（未指定會繼承主 session 模型，`.claude/hooks/guard_roles.py` 會擋）。
- **誰來派**：派工者必須是最上層 session（本機主 session 或雲端頂層），不由背景 agent 代派，否則收不到完成通知。Agent 工具有 `run_in_background` 參數時明寫 `false`；沒有這個參數時等完成通知即可。
- **prompt**：條目節錄＝貼入 `data/ingest-packets/TARGET_DATE/<類別>.md` 全文（切份者依序貼齊，每份末行 `END` 都要在）。模板與複核記者的 prompt（「3b」）照 `.claude/skills/wiki-ingest/references/dispatch.md` 逐字派。

### 3b. 處理分類回退（主編，同輪內處理，不等下一輪）

收齊回報後，彙整所有「分類回退」項目（六記者回報欄＋分類複核記者的「誤排除」判定），逐項核對；沒有就略過本步驟。

1. **目標類別原輪是否已收到這則？** 查 `data/classification-log.jsonl` 該則的 `categories`。已含目標類別就不追加派工（重派可能重複寫入），完成摘要記「已由原輪 [類別] 記者處理」。
2. **理由是否成立？** 比對 `.claude/skills/wiki-ingest/references/classification.md`「分類表」與「分流鐵則」。主編只擋明顯錯誤；不成立則不派，完成摘要註明理由。
3. **按類別合併追加派工。** 成立的項目依目標類別分組，一類一次呼叫，模板見 `.claude/skills/wiki-ingest/references/dispatch.md`「3c」。同輪內完成，不登轉知帳本。
4. **一則最多一跳。** 追加派工的記者若再回退，不再派；主編判定最終歸屬（哪一類收、或不收），理由寫進 `wiki/log.md` 本次 ingest 紀錄，下次 ingest 照判定派。
5. **補帳。** 在 routing 把該則 `categories` 補上目標類別、`reason` 附一句「分類回退自 [原類別]」後重跑步驟 2 的產包指令；3c 的條目區塊從重產的目標類別包裡取。追加派工的回報併入步驟 4 彙整。

### 4. 彙整共用檔案（主編）

收到所有記者回報後，把六記者（與 4c 投資分析記者）每份回報的最終訊息原文存成 `data/ingest-packets/TARGET_DATE/reports/<類別>.md`，跑收報腳本：

```
python scripts/collect_reporter_reports.py --date TARGET_DATE data/ingest-packets/TARGET_DATE/reports/
```

預設只印不寫：待 append 的歸因行、轉知 close 指令、open 指令草稿、未回應清單（包裡有、回報沒提到的 URL）與 log 條目骨架。看過警示與未回應清單、該追問的追問完，加 `--apply` 重跑才 append `data/source_attribution.jsonl` 並執行 close。分類複核記者的判定走步驟 3b，不放進此夾。

接著統一更新共用檔案：`wiki/feature-radar.md`、`wiki/index.md`、`wiki/log.md`、`data/source_attribution.jsonl`、`data/pending-handoffs.jsonl`，以及視情況更新 `wiki/overview.md`。逐檔寫入規則見 `.claude/skills/wiki-ingest/references/checklist.md`。

### 4b. devpractice 沉澱派工（主編）

彙整完成後才派，因為開發實務記者吃的是其他記者寫進 wiki 的新增行。派法同步驟 3，prompt 首段見 `.claude/skills/wiki-ingest/references/dispatch.md`；當日派工包目錄 `data/ingest-packets/TARGET_DATE/` 裡有 `開發實務.md`（官方使用指南條目）時，首段之後貼入該包全文。

收報後：回報存進步驟 4 的 `reports/` 夾並重跑收報腳本落帳；把「候選 N 筆／本日無候選；手冊寫入 M 則」記入 log.md 本次 ingest 紀錄一行 `devpractice 沉澱：…`；`data/devpractice-candidates.jsonl` 與 `data/devpractice_state.json` 併入收尾 commit（不 commit 會讓下一輪的 diff 基準線斷掉）。

### 4c. market 判讀派工（主編）

與 4b 同批派出，可並行。投資分析記者不吃分類路由，吃當日日報本身，但判讀要 wikilink 指向已定稿的事實頁，所以也排在彙整之後。派法同步驟 3，prompt 首段見 `.claude/skills/wiki-ingest/references/dispatch.md`，其後依序貼入 `data/ingest-packets/TARGET_DATE/` 六類包檔全文（不另篩），最後附「待查證命中」（步驟 1 scan 輸出的 `[投資分析]` 組）與「轉知待接手」（`pending_handoffs.py list` 的「→ 投資分析 記者」組）兩區塊，無則各寫「無」。

收報後：把「判讀 N 則／本日無訊號」記入 log.md 本次 ingest 紀錄一行 `market 判讀：…`；回報存進 `reports/` 夾後照步驟 4 跑收報腳本落帳（slug 用該則日報條目的來源，不是 `user-query`）。

### 4½. 內容閘（主編）

4、4b、4c 全部寫完後、步驟 5 之前跑：

```
python scripts/ingest_gate.py --date TARGET_DATE
```

它從 `scripts/run_tests.py` 挑內容類閘來跑，綠只印末行、紅印全文。**exit 非 0 由主編同輪修到綠才可進步驟 5**。

- 修失敗訊息指名的位置、改內容本身；不動 `scripts/check_*.py`。
- 輸出末段會列出基線／白名單檔（`data/*baseline*.json`、`data/*-allow.json`）相對 HEAD 的變動。把命中收進基線或白名單只在確屬誤判時才做，理由寫進 commit 訊息。
- log 轉知對帳紅＝該行沒對上帳本：先照步驟 4 `open` 登帳，把單號補進本輪該行；確實不需登帳的寫「不登帳：<理由>」。

### 5. 完成前強制核對與摘要

宣告完成之前，逐項確認 `.claude/skills/wiki-ingest/references/checklist.md` 的核對清單，再依該檔的摘要表格式輸出完成摘要。

**量測帳本（只量不評，不擋 commit）：** log 寫完後跑

```
python scripts/ingest_metrics.py --date TARGET_DATE
```

它為每位記者 append 一行到 `data/ingest-metrics.jsonl`（併入收尾 commit）並印摘要表。看三件事：同角色與前幾天比 turns、cache_read 有沒有明顯跳動；`wiki_full_reads` 有沒有整讀大頁；狀態欄「⚠️ 不完整」的行數字只是下限，不拿來比。腳本印「無 transcript」時 log 帶一句「本輪無量測」，不手補零值行。

---

## 邊界

- 由主 session（本機）或頂層 session（雲端）執行。
- 所有 wiki 檔案只能建立或修改在 `wiki/`（repo 根下）路徑內；`news/` 目錄唯讀。其餘基本限制見 `wiki/CLAUDE.md`。
- `wiki/log.md`、`data/source_attribution.jsonl`、`data/pending-handoffs.jsonl` 皆為 append only，不可修改既有條目。
- 若日報今日無新內容（來源全部失敗），在 log.md 記錄一筆「無新內容」即可。
- **收件匣提醒**：ingest 完成後檢查 `wiki/reader-notes.md`，若有狀態 ⏳ 且距今 > 14 天的項目，在完成摘要末尾列出提醒；無則不提。
- 驗證閘：步驟 4½ `ingest_gate.py` 綠、核對清單逐項有值、完成摘要已輸出，才算完成。

> **沿革檔：** `docs/rules-changelog/wiki-ingest.md`——條文中的教訓敘事住該檔，執行時不必讀。
