---
name: web-publish
description: 每日 pipeline 收尾段：commit wiki、web build gate、單一 push、寫 log；由 /news-pipeline Phase C（本 session）執行。
disable-model-invocation: true
---

# 收尾與發布（Step 3 / 4 / 5 / 6）

由 `.claude/skills/news-pipeline/SKILL.md` 的 Phase C 執行者讀取執行（預設本 session，備用才派 agent，見該檔 Phase C）。REPO_ROOT／PYTHON／TARGET_DATE 見 `.claude/skills/news-pipeline/references/dispatch.md`「設定」節。**本 skill 不 spawn 子 agent。** 跑 `run_tests.py` 與 `build_web.py` 時把輸出導進檔案，只讀 exit code 與最後一行，紅了才 grep 那個檔。

---

## Step 3：Commit Wiki 變更（不 push）

**Step 3 commit 前先做兩件事。**

1. **截止日複查。** 重跑 `PYTHON REPO_ROOT\scripts\scan_expiring_deadlines.py`（唯讀、exit 恆 0；Phase A 的回報不帶它的輸出）。有命中就逐個 WebFetch 官方原文，照 `.claude/skills/news-digest/SKILL.md` 3g 三選一處置，改到的頁隨下方 commit 進。WebFetch 不可用（雲端 egress 封鎖）時，寫進 `wiki/log.md` 本次 ingest 紀錄的「本機承接」行。印「無需複查的截止日」時略過。
2. **內容閘。** 閘紅時 `.claude/hooks/gate_wiki_commit.py` 會擋下 master 上任何含 `wiki/` 的 commit。

   ```
   PYTHON REPO_ROOT\scripts\ingest_gate.py --date TARGET_DATE
   ```

   - exit 0 → 照下方 commit。
   - exit 非 0 → 依 Step 4「gate 擋下時的修復迴圈」的允許清單與硬性禁止修內容，至多 2 輪，每輪重跑本閘；轉綠後照下方 commit。
   - 2 輪後仍紅 → 停泊：`git -C REPO_ROOT switch -c cloud-daily-TARGET_DATE-unmerged`，照下方 add／commit，再 `git -C REPO_ROOT switch master`。master 只帶 news 進 Step 4／5；Step 5 推完 master 後另推 `git -C REPO_ROOT push origin cloud-daily-TARGET_DATE-unmerged`，Step 6 log 記 `Wiki PARKED - content gate red` 並抄閘的最後一行。

Commit（不 push，Step 5 統一推送）：

```
git -C REPO_ROOT add wiki/ daily/TARGET_DATE.md data/source_attribution.jsonl data/pending-handoffs.jsonl data/corrections.jsonl data/classification-log.jsonl data/ingest-metrics.jsonl data/devpractice-candidates.jsonl data/devpractice_state.json data/ingest-packets/
git -C REPO_ROOT commit -m "wiki: auto-ingest TARGET_DATE"
```

- `daily/TARGET_DATE.md` 是 Step 2b 的讀者版日報；該步失敗時此檔不存在，`git add` 會報錯，把它從清單拿掉再 add。
- `data/` 各檔是 Step 2 的產出，無變更時 `git add` 為 no-op。
- wiki 無任何變更 → 跳過 commit，繼續 Step 4。

---

## Step 4：建置 Web Reader

建置前先跑 web build gate：

```
PYTHON REPO_ROOT\scripts\gate_web_build.py
```

腳本代跑 `scripts/run_tests.py`，再依 `docs/known-test-gaps.json` 判定該不該擋。不要自己另跑 `run_tests.py` 再判斷，判準只住腳本。

- exit 0 → 放行，執行 build（「全綠」或「失敗但全屬已登記缺口」，後者腳本會印放行理由）。
- exit 非 0 → 先走下方修復迴圈；迴圈仍失敗才算 Step 4 失敗：跳過 web build 與 web commit，仍繼續 Step 5（推送已完成的 news／wiki commit）與 Step 6。

Step 6 的 log 抄腳本輸出的**最後一行摘要**（例如 `測試失敗 3 案，全屬已登記缺口（feedparser-sgmllib）- web build 放行`），不改寫措辭；log 是日後判斷「哪天為什麼沒上站」的唯一證據。

### gate 擋下時的修復迴圈

gate 擋下不直接放棄 build。至多修 2 輪，每輪：讀失敗 → 修 → 重跑 gate。

1. 讀 gate 輸出，定位失敗的檢查與檔案行號。
2. 只修允許清單內的：

| 失敗類型 | 可否自行修復 | 修法 |
|---|---|---|
| wiki 內容格式（懸置標記語法、探針不合格、欄位缺漏、日期格式、表格對帳差一列） | ✅ | 依對應規則檔修 `wiki/` 內容本身，修完併入本次 wiki commit（`git commit --amend` 或補一個 `wiki: fix gate failure` commit） |
| 規則檔同步配對／錨點（`check_rules.py`），且是**本次 pipeline 改動造成** | ✅ | 修回一致 |
| 單元測試失敗、腳本層 bug、環境依賴缺失 | ❌ | 不修，腳本改動需要人工 review；照舊擋下並回報 |

3. 重跑 `gate_web_build.py`：exit 0 → 繼續 build，Step 6 log 在摘要行後多記一行 `REPAIRED: <一句話：修了什麼>`。2 輪後仍失敗 → 跳過 build，log 記 `repair attempted, still blocked`。

**硬性禁止**（違反任一條等於把 gate 拆掉）：

- 不改任何 `scripts/check_*.py`、`run_tests.py`、`gate_web_build.py`。
- 不為了放行而新增 `docs/known-test-gaps.json` 條目（該檔只在人工登記 workaround 時動）。
- 不改存量基線與白名單：`data/*baseline*.json`、`data/*-allow.json`、`data/baseline-changes.jsonl`；不跑任何 `--rebuild`／`--allow-grow`／`--write-baseline`。
- 不用「刪掉觸發失敗的內容」了事。探針寫錯要改對，不是刪掉整條懸置標記。
- 只動失敗訊息指名的位置，不順手擴大改動範圍。

### 放行後依序執行

```
PYTHON REPO_ROOT\scripts\enrich_attribution_publisher.py
PYTHON REPO_ROOT\scripts\gen_wiki_frontmatter.py
PYTHON REPO_ROOT\scripts\build_web.py
```

- 前兩支是冪等的衍生資料重算（補當日歸因的 `publisher` 欄、重算頁面 frontmatter 供 `wiki/_views/wiki-health.base` 查詢），失敗不擋 build。frontmatter 要先於 `build_web.py`。
- `build_web.py` 失敗 → 跳過 web commit，仍執行 Step 5 推送已完成的 news／wiki commit。

---

## Step 5：Commit Web 並統一推送（單一 push）

先 commit web 變更，再用**單一 git push** 推送本次所有 commit（news + wiki + web）。每次 push 觸發一個 GitHub Pages 部署，分多次推會互相搶佔，線上可能停在舊版。

```
git -C REPO_ROOT add web_reader/
git -C REPO_ROOT commit -m "web: rebuild TARGET_DATE"
git -C REPO_ROOT push
```

web build 無變更時，仍要 `git -C REPO_ROOT push` 推送先前的 news／wiki commit。

**replay 路徑收尾（強制）**：本次若曾 `cp src/gathered_archive/<date>.json src/gathered_items.json`（backfill 模式與雲端每日班都走這條路徑），在 **Step 1c 之後、任何 push 之前**執行 `git -C REPO_ROOT checkout -- src/gathered_items.json` 還原成 repo 版本。

- 不可晚於 push：工作樹髒的話，下方 push 重試的 `git pull --rebase` 會被 git 前置檢查拒絕，雲端未推送的 commit 隨容器銷毀。
- 不可早於 Step 1c：`--confirm-digest` 讀這個檔，Step 2 的專頁定向路由也吃它的 `topic` 欄。
- 中止路徑也算：cp 之後才觸發的中止（新鮮度防線、原料健康檢查 exit 2/3），先還原再 commit abort log。

### push 失敗重試（強制）

push 被拒多半是 non-fast-forward：GitHub Actions 的 `daily-gather` 或另一個環境在你執行期間也 push 了。本機與雲端走同一套程序。

```
git -C REPO_ROOT rev-parse --abbrev-ref HEAD   # 應為 master
git -C REPO_ROOT push || {
  git -C REPO_ROOT pull --rebase origin master && git -C REPO_ROOT push
}
```

- **最多重試 2 次**，每次先 `pull --rebase` 再 push。兩次都失敗 → Step 6 log 記 `Push FAILED`，完成摘要標明本次產出全部未上站，不寫成完成。
- **不在 master 上**：歸位只在開跑時由 `scripts/cloud_bootstrap.py` 做。到這一步才發現不在 master，改推 `cloud-daily-TARGET_DATE-unmerged` 分支保住 commit，Step 6 log 記 `Push PARKED - not on master`。
- **工作樹不乾淨時改走 merge**（`pull --rebase` 會在前置檢查就拒絕，stash 由 hook 擋下；雲端是 fresh clone，沒有這條路徑）：

  ```
  git -C REPO_ROOT fetch origin
  git -C REPO_ROOT diff --name-only HEAD...origin/master     # 只有遠端多出來的檔
  # 與 git status 的髒檔清單比對：無交集 → 可安全 merge
  git -C REPO_ROOT merge --no-edit origin/master && git -C REPO_ROOT push
  ```

  有交集就停手：不 merge、不 stash、不 checkout，Step 6 log 記 `Push DEFERRED - dirty overlap` 並列出重疊檔名，下次本機 session 由主編在獨立 worktree 合併後補推。

**rebase 衝突只有兩類可以自動解：**

1. `src/news_aggregator/emitted_items.json`：放棄我方的 confirm commit、保留遠端版本（未確認的條目只會被重新提供一次）。處理後標「emitted-cache 確認本次放棄，項目將於次日重新提供」。
2. append-only 檔（`wiki/log.md`、`data/source_attribution.jsonl` 等，白名單住 `scripts/resolve_append_only.py` 的 `APPEND_ONLY`）：跑 `python scripts/resolve_append_only.py`。exit 0（只有白名單內衝突，已解並 staged）→ `git -c core.editor=true rebase --continue` 再 push；exit 1（有白名單外衝突）→ 走下一條。

其他任何檔案的衝突不自行解：`git rebase --abort`，Step 6 log 記 `Push FAILED - rebase conflict` 並列出衝突檔案清單。

---

## Step 6：寫入 task_scheduler.log

pipeline 結束後，無論成功或失敗，都要 append 執行記錄到 `REPO_ROOT\src\logs\task_scheduler.log`，寫完後放 pipeline 鎖：

```
PYTHON REPO_ROOT\scripts\pipeline_lock.py release
```

鎖是 `.claude/skills/news-digest/SKILL.md` 0-3 取得的；本輪沒取得時腳本自動略過。放鎖推的是 `pipeline-lock` 分支，不算違反單一 push；放鎖失敗只印警告，不阻斷。

本步由 Phase C 執行者執行。備用 agent 執行時，Step 0/1a/1b 與 Step 2 的結果由 spawn prompt 的「已知結果」欄位傳入（`.claude/skills/news-pipeline/references/dispatch.md` Phase C），直接引用，不重新查證。

格式（依各步驟結果填入 OK / FAILED / SKIPPED）：

```
[DATE TIME] === Agent pipeline start (TARGET_DATE) ===
[DATE TIME] Aggregator OK
[DATE TIME] Wiki ingest OK
[DATE TIME] Building web reader...
[DATE TIME] Single push done (news + wiki + web)
[DATE TIME] === Pipeline complete (agent) ===
```

時間戳用系統當前時間（`Get-Date` 或 `date`），格式 `[週X YYYY/MM/DD HH:MM:SS.SS]`。各種情況另寫的行：

| 情況 | log 行 |
|---|---|
| Step 0 昨日缺跑 | `WARN: yesterday digest missing (YESTERDAY)` |
| Step 1 失敗 | `Aggregator FAILED - stopping`，之後不繼續（不進 Phase C，由呼叫 session 寫，見 `.claude/skills/news-pipeline/SKILL.md` Phase A） |
| Step 2 失敗 | `Wiki ingest FAILED` |
| Step 2b 失敗 | `Reader digest FAILED - falling back to news/` |
| Step 3 內容閘修不好而停泊 | `Wiki PARKED - content gate red` 加閘的最後一行 |
| Step 4 gate 判定（放行與擋下都寫） | 抄 `scripts/gate_web_build.py` 輸出的最後一行，例如 `測試全綠 - web build 放行`／`測試失敗含未登記案例（...）- web build 擋下` |
| Step 4 build_web 失敗 | `build_web FAILED - pushing news/wiki only` |
| Step 5 push 失敗 | `Push FAILED`（其餘變體見 Step 5） |

---

## 完成摘要

完成後輸出：

| 步驟 | 結果 |
|------|------|
| Step 0 昨日缺跑檢查 | ✅ 無缺失 / ⚠️ 昨日（YESTERDAY）日報缺失 / ⏭️ backfill 模式跳過 |
| Step 1 新聞聚合 | ✅ / ❌ |
| Step 2 Wiki Ingest | ✅ / ❌ |
| Step 2b 讀者版日報 | ✅ / ⚠️ 今日無新知（照寫空日檔）/ ❌ 退回 news/ |
| Step 3 Wiki Commit | ✅ / ⏭️ 無變更 / ❌ |
| Step 4 Web 建置 | ✅ / ❌ |
| Step 5 統一推送（news+wiki+web） | ✅ / ❌ |
| Step 6 Log 寫入 | ✅ / ❌ |
| 目標日期 | TARGET_DATE |

### 📋 需使用者端設定

摘要表之後必接此區塊，無任何項目時寫 `- 無`。只放使用者才能做的動作：GitHub／帳號權限、憑證、付費設定（雲端網路白名單使用者已裁定不改，不列）。其餘事項主編當輪判定並處理完、理由寫進 `wiki/log.md`，不放這裡。

- 作法：Grep `wiki/log.md` 中 TARGET_DATE 該次 ingest 紀錄的「📋 需使用者端設定」段落，逐條轉成一行（`- [要設什麼]：在哪設、設了之後解開什麼`）。同時 Grep 前 14 天的 ingest 紀錄，同一項重複出現者標「⏳ 已擱置 N 天」置頂。
- Step 3 commit 前的截止日複查有命中時，逐個截止日另接一行 `- ⏰ [YYYY-MM-DD]：[事件]——仍有效／已延長至…／已作廢（回掃 N 處）／留待本機（WebFetch 不可用）`。這幾行是處置紀錄，不是待辦；無命中時不寫。

---

## 本 skill 的邊界

- 所有 Bash 指令使用絕對路徑，不依賴 PATH 環境變數。
- 各步失敗時的退路以上方各 Step 條文為準。
- 繁體中文輸出。

---

> **沿革檔：** `docs/rules-changelog/news-pipeline-steps.md`——條文中「沿革檔 YYYY-MM-DD」皆指該檔對應段（歷史敘事不進 agent 讀取範圍）
