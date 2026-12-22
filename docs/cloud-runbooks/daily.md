# 雲端 routine：每日新聞 pipeline（daily-news-pipeline-cloud）

**先讀 `docs/cloud-runbooks/_shared.md`**（環境覆寫、收尾閉迴路、無人值守原則），再照本檔執行。

**本 routine 一天排三班（12/17/22 UTC），你是其中一班，三班的行為完全相同。** 常態日第一班就把日報做完，另外兩班撞 `Step 0b：冪等閘` 直接結束，照常寫心跳（`docs/cloud-runbooks/_shared.md`「無人值守原則」，多班次沒有例外）。當日抓料還沒到時，由你這一班當場觸發並等它落地（見下表 `Step 1a`，約 3 分鐘），不等 GitHub 的排程；觸發失敗才留給下一班。

你執行的是「GitHub Actions 抓料 + 雲端 routine 做 LLM」分裂架構的第二段（全貌見 `docs/daily-automation.md`）。第一段（抓新聞）在 GitHub Actions 跑並把資料 commit 進 repo，**你只負責觸發，不自己抓**。

TARGET_DATE = `date -u +%F`，**開工時求值一次後固定，全程不得重算**。最後一班 22:00 UTC 開跑、需 30–60 分鐘，重算落在午夜後會拿到 D+1，commit 訊息與檔名對不上。

目標日期取自時鐘，不掃 archive 補缺日：漏掉那天的內容會由 `main.py` 的 `check_gap_lookback()` 併進隔日日報，不需要補跑（裁決經過見 `docs/rules-changelog/news-pipeline-steps.md`）。

---

## 前置閘與失敗處理：不在本檔

`Step 0b：冪等閘`（日報已存在則中止）、`Step 1b` 開頭的新鮮度防線（資料非目標日期則中止）、以及 `Step 5` 的 push 失敗重試，全部定義在 `.claude/skills/news-gather/SKILL.md`、`.claude/skills/news-digest/SKILL.md` 與 `.claude/skills/web-publish/SKILL.md`，本機與雲端行為相同，照該檔執行。

**雲端專屬的只有中止時的落地方式：** 中止時把該步驟要求的訊息 append 到 `src/logs/task_scheduler.log`，並 commit + push 出去：

```
# 本次若已執行過 Step 1a 的 cp，先照 Step 5「replay 路徑收尾」還原單槽檔。
# 工作樹髒的話，下面這個 push 一旦被拒，Step 5 的重試程序會被 git 前置檢查擋下，
# abort log 推不上去，一次正確的閘門攔截就會看起來像中途死亡。
git add src/logs/task_scheduler.log
git commit -m "chore: cloud routine abort log TARGET_DATE"
git push        # 失敗時照 Step 5 的 push 重試程序處理
```

沒有互動使用者，不推出去的話中止理由會跟著容器消失。中止不是錯誤，是設計上的正確行為；摘要照常輸出，並寫清楚是哪一道閘擋下的。

---

## 第二步：執行 pipeline 步驟

規範來源是四個 pipeline skill（`.claude/skills/news-gather/SKILL.md`、`.claude/skills/news-digest/SKILL.md`＋同目錄 `format.md`／`selection.md`、`.claude/skills/reader-digest/SKILL.md`＋`format.md`、`.claude/skills/web-publish/SKILL.md`；順序與派工見 `.claude/skills/news-pipeline/SKILL.md`），步驟細節不在本檔重複。依下表對照執行，**用標題找步驟，不要用編號推測範圍**：

| skill 檔中的步驟標題 | 雲端如何處理 |
|------|------|
| `Step 0：昨日缺跑檢查` | TARGET_DATE 為今日時照做；補上前一天的日報時 TARGET_DATE 非今日，該步驟本就跳過 |
| `Step 0b：冪等閘` | 照做。非 backfill 模式，「日報已存在」一律中止 |
| `Step 1a：新聞抓取` | **不在雲端抓**，改跑兩步。① `python3 scripts/ensure_gathered.py --date TARGET_DATE`（Bash 呼叫的 `timeout` 設 `600000`；資料沒到就觸發 `daily-gather` 並等它落地，已到齊或已有一班在跑就不重複觸發。exit 1 也照做下一步，它的最後一行抄進 Step 6 log）。② `cp src/gathered_archive/TARGET_DATE.json src/gathered_items.json`（`TARGET_DATE` 是佔位符，代入實際日期；本 repo 的 runbook 一律不用 `$` shell 變數，Bash 工具每次呼叫是獨立 shell、變數不跨呼叫存活）。**不可直接吃現成的 `gathered_items.json`**：它是單槽的，會被下一班抓料、本機補跑或亂序落地的延遲 run 覆寫。cp 失敗（檔案不存在）代表當日確實沒抓到料，交給 Step 1b 開頭的新鮮度防線擋下。**push 前必須把單槽檔還原**，見 `.claude/skills/web-publish/SKILL.md` Step 5 的「replay 路徑收尾」 |
| `Step 1b：生成日報` | 照做，完成後 commit（**不 push**） |
| `Step 1c：確認 emitted-cache` | **照做，不可跳過，且必須 commit `src/news_aggregator/emitted_items.json`**（該 Step 已明文要求）。你是全新 checkout、結束後容器銷毀，不 commit 等於沒改過。失敗只記警告，繼續後續步驟 |
| `Step 2：Wiki Ingest` | 照做，但規範在別的檔案，見下方「Wiki Ingest」段落 |
| `Step 2b：讀者版日報` | 照做。你是頂層 session，ingest 一做完就接著跑 `scripts/build_reader_digest.py`；它讀記者剛覆寫的頁頂 callout（括號日期＝TARGET_DATE），跟 wiki 同一筆 commit 進 git |
| `Step 3：Commit Wiki 變更` | 照做（不 push） |
| `Step 4：建置 Web Reader` | 照做（先跑測試套件，失敗則跳過 build 仍繼續） |
| `Step 5：Commit Web 並統一推送` | 照做，**單一 push** |
| `Step 6：寫入 task_scheduler.log` | 照做，無論前面成敗都必須寫 |

> 上表若與四個 pipeline skill 的實際步驟標題對不上（有標題被改名、或出現表中沒有的新步驟），**不要自行猜測略過**：照 skill 檔實際內容執行，並在最終摘要標一行 `⚠️ runbook 步驟表與 pipeline skill 不同步`，記進 log 的「本機承接」，下次本機 session 由主編修 runbook。

**Phase 劃分不適用於雲端：** `.claude/skills/news-pipeline/SKILL.md` 的 Phase A / B / C 是本機 session 為省 context 拆的背景 agent 邊界。你是雲端頂層 session，全部步驟自己一條龍做完，不 spawn 背景 agent 執行 pipeline 步驟（記者派工除外，見下）。

---

## Wiki Ingest（上表的 Step 2）

完整步驟見 `.claude/skills/wiki-ingest/SKILL.md`，照該檔執行：分類今日日報條目 → 平行派工六類記者 → 彙整 `wiki/feature-radar.md` / `wiki/index.md` / `wiki/log.md` / `data/source_attribution.jsonl`。

**派工注意：**
- 你是頂層 session，用 Task tool 派工會同步等待完成，可放心派。
- 派工一律 `subagent_type: "general-purpose"` + 明寫 `model`，prompt 首段為角色前導（導向 `.claude/agents/wiki-reporter-[category].md`），格式照 `.claude/skills/wiki-ingest/references/dispatch.md`。這是本機與雲端共用的正典路徑，不需要在 log 標注「降級執行」（見 `.claude/skills/wiki-ingest/references/classification.md`「派工方式」）。

**失敗處理：** Step 2 整體失敗或部分記者失敗時，記錄錯誤但仍繼續後續步驟（web build 不依賴 wiki 完整性）。

---

## 完成後輸出摘要

- 新鮮度檢查結果（fresh / aborted，aborted 時附實際 date 與 items 數）
- 上表各步驟結果（OK / FAILED / SKIPPED）
- TARGET_DATE
- wiki ingest 記者回報中的異常
- 若 runbook 步驟表與來源檔不同步，附上 `⚠️` 那一行
