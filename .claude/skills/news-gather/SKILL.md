---
name: news-gather
description: 每日 pipeline 抓料段：缺跑檢查、冪等閘、Python 抓取歸檔、emitted-cache 確認；由 /news-pipeline Phase A agent 執行。
disable-model-invocation: true
---

# 抓料與閘門（Step 0 / 0b / 1a / 1c）

由 `.claude/skills/news-pipeline/SKILL.md` 的 Phase A 背景 agent 讀取執行。REPO_ROOT／PYTHON／TARGET_DATE 由派工 prompt 傳入（值見 `.claude/skills/news-pipeline/references/dispatch.md`）。**本 skill 不 spawn 子 agent。**

同屬 Phase A 的 `Step 1b：生成日報` 在 `.claude/skills/news-digest/SKILL.md`，接在 Step 1a 之後、Step 1c 之前執行。

## 本機與雲端的行為必須一致

四個 pipeline skill（news-gather／news-digest／reader-digest／web-publish）是步驟語意的唯一來源。本機 `/news-pipeline` 與雲端 routine 的閘門、失敗處理、重試與產物必須相同。

雲端 runbook（`docs/cloud-runbooks/daily.md`）只承載環境差異，共三類：

| 允許出現在 runbook 的 | 不允許（必須寫在 skill 檔） |
|------|------|
| 環境值（路徑、`python3` vs `python.exe`、日期取得方式） | 任何閘門、檢查、重試、失敗處理邏輯 |
| 哪些步驟不適用該環境（雲端跳過 Step 1a，因抓料由 GitHub Actions 完成） | 步驟本身的做法與判準 |
| 無人值守政策（雲端不准做的動作改記「本機承接」，留給下次本機 session） | 哪些動作屬於安全邊界 |

判斷標準：這條規則換到另一個環境還成立嗎？成立就寫在 skill 檔，只在特定環境成立才進 runbook。

---

## Step 0：昨日缺跑檢查

只在 TARGET_DATE 為今日時執行；backfill 模式（TARGET_DATE 非今日）跳過。

檢查 TARGET_DATE 前一天 YESTERDAY 的 `news/YESTERDAY.md`：

- 存在 → 一行帶過，繼續 Step 1a。
- 不存在 → 完成摘要表加一列「⚠️ 昨日（YESTERDAY）日報缺失」，`wiki/log.md` 本次紀錄的「本機承接」記一行「補跑 YESTERDAY」（下次本機 session 由主編以 `/news-pipeline YESTERDAY` 補跑），Step 6 log 寫 `WARN: yesterday digest missing (YESTERDAY)`。不自動補跑，排程下連跑兩天時間不可控。

---

## Step 0b：冪等閘

檢查 `news/TARGET_DATE.md` 是否已存在：

- 不存在 → 繼續。
- 已存在，TARGET_DATE 是今日（排程／無參數模式）→ **中止**，理由 `digest already exists`，寫入 Step 6 log 後結束。重跑會讓 wiki 記者對同一批新聞重複 prepend，重複條目要人工逐頁挑。
- 已存在，TARGET_DATE 由參數明確指定（backfill 模式）→ 不中止，完成摘要標一行 `⚠️ 覆寫既有日報 TARGET_DATE`，本輪 wiki ingest 後由主編逐頁核對重複條目、當輪清掉。

---

## Step 1a：新聞抓取（Python，不呼叫 LLM）

```
cd REPO_ROOT\src
PYTHON -m news_aggregator.main --gather-only [--date TARGET_DATE]
```

- TARGET_DATE 非今日時加 `--date TARGET_DATE`。
- 成功後寫出 `src/gathered_items.json`（含 items、date、source_status）。
- exit code 非 0 → 停止並回報錯誤，不繼續後續步驟。

抓完立刻歸檔：

```
PYTHON REPO_ROOT\scripts\archive_gathered.py
```

它把原料存到 `src/gathered_archive/<date>.json`（保留 14 天）。`src/gathered_items.json` 不按日分檔、每次抓料覆寫，沒有這份副本，日報沒產出那天的原料隔天就被蓋掉。GitHub Actions 的 `daily-gather` 呼叫同一支腳本。

---

### 補跑（backfill）注意事項

雲端漏跑後在本機用 `/news-pipeline <date>` 補，注意四件事：

1. **不要 commit `src/gathered_items.json`。** 補跑會把它覆寫成補跑那天的資料，而它是雲端 routine 的輸入，推上去會讓當天雲端班次被新鮮度防線中止。只有 GitHub Actions 的 `daily-gather` 該 commit 這個檔。還原動作與時機只寫在 `.claude/skills/web-publish/SKILL.md` `Step 5` 的「replay 路徑收尾」，照那裡做。
2. **先找當日原料副本，找不到才重抓。** `src/gathered_archive/<date>.json` 存在 → 跳過 Step 1a，`cp src/gathered_archive/<date>.json src/gathered_items.json`，從 Step 1b 開始。不存在（超過 14 天，或當天抓料失敗）→ 走 Step 1a 重抓；來源多是近期視窗，回看最多約 50 小時，離現在越遠補出來越空。接受較稀疏的日報，不為填滿而放寬收錄門檻。
3. **補跑不套用跨日去重快取。** 補出來的日報可能與前後日有重複條目，屬預期行為，由 `.claude/skills/wiki-ingest/SKILL.md` 的「確認最近是否已處理過同一份日報」把關。
4. **補跑日報已存在時**，照 `Step 0b：冪等閘` 的 backfill 分支放行覆寫並清 wiki 重複條目。

---

## Step 1b：生成日報（不在本檔案）

規格見 `.claude/skills/news-digest/SKILL.md`（步驟）、`.claude/skills/news-digest/references/format.md`（骨架與機械契約字串）、`.claude/skills/news-digest/references/selection.md`（選材判準）。Phase A agent 在 Step 1a 之後接著執行該 skill，成功 commit 後才回到本檔的 Step 1c。

---

## Step 1c：確認 emitted-cache（強制，commit 成功後才執行）

```
cd REPO_ROOT\src
PYTHON -m news_aggregator.main --confirm-digest --date TARGET_DATE
```

它把 Step 1a 篩出的項目標記 `digest_confirmed: true`；未確認的項目下次會重新提供，不會被永久丟棄。失敗只記警告，繼續後續步驟。

確認結果要進 git：改到的 `src/news_aggregator/emitted_items.json` 不 commit 等於沒改，GitHub Actions 與雲端都是全新 checkout。

```
git -C REPO_ROOT add src/news_aggregator/emitted_items.json
git -C REPO_ROOT commit -m "data: confirm emitted-cache TARGET_DATE"
```

- 無變更則跳過。
- 本次 Step 1a 在本機跑過抓料時（雲端跳過 1a，不適用），把 `.github/workflows/daily-gather.yml` 的 `GATHER_PATHS` 逐筆 `git add`（不存在的略過）進同一個 commit。當日原料副本不進 repo，之後的 Actions 抓料會用另一批條目覆寫同名副本，分類帳本對不上；其餘狀態檔留在工作樹會擋住下一次拉取。
- 不單獨 push，留給 Step 5，讓日報上站與快取確認同批成敗。

---

## Step 2：Wiki Ingest（不在本檔案）

Step 2 由呼叫 `/news-pipeline` 的 session 親自執行，不可包進任何背景 agent。步驟見 `.claude/skills/wiki-ingest/SKILL.md`，執行方式與失敗處理見 `.claude/skills/news-pipeline/SKILL.md` Phase B。

---

## 本 skill 的邊界

- 所有 Bash 指令使用絕對路徑，不依賴 PATH 環境變數。
- Step 1a 失敗後的收尾（不進 Phase B／C、誰寫 log）見 `.claude/skills/news-pipeline/SKILL.md` Phase A。
- 中途步驟只 commit 不 push，所有 git push 集中在 `.claude/skills/web-publish/SKILL.md` 的 Step 5。
- 繁體中文輸出。

---

> **沿革檔：** `docs/rules-changelog/news-pipeline-steps.md`——條文中「沿革檔 YYYY-MM-DD」皆指該檔對應段（歷史敘事不進 agent 讀取範圍）
