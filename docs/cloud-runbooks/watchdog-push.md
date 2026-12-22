# 雲端 routine：每日產出看門狗推播

執行前先讀 `docs/cloud-runbooks/_shared.md`（環境覆寫、無人值守原則）。

---

## 這個 routine 在補什麼洞

`.github/workflows/daily-watchdog.yml`（01:00 UTC）負責偵測，但告警只走 GitHub 的 workflow 失敗信，使用者常到隔天才發現。本 routine 只做一件事：在台北時間早上把「昨晚那輪到底成不成」推到手機上，而且**只在壞掉時推**。

> 判斷標準：這則通知會不會讓使用者在早上少開一次 Obsidian 才發現問題？若不會（例如一切正常），就不該推。

---

## 排程

`30 1 * * *`（01:30 UTC = 09:30 台北）。日更 pipeline 最後一班 22:00 UTC 開跑、約 30–60 分鐘完成，GH watchdog 01:00 UTC 覆核，01:30 UTC 時前一日產出已定案。**不要往前挪**，那會落在 pipeline 還沒跑完的時候，天天誤報。

檢查對象是**前一個 UTC 日**（剛跑完的那一輪），不是執行當下的 UTC 日期，也不是台北日期。

---

## 步驟

1. 確認工作目錄為 repo 根（專案根即 repo 根）。
2. 執行健康檢查（判準的唯一來源，與 GH watchdog 共用同一支腳本）：

   ```
   python3 scripts/daily_health_check.py --format push --date "$(date -u -d yesterday +%F)"
   ```

3. **exit code 0（產出齊全）** → **不做任何事**，不推播、不 commit、不寫 log。直接結束並回報「今日產出齊全，未推播」。安靜是這個 routine 的正常狀態，每天報平安會讓人學會忽略它。

4. **exit code 非 0（有缺件）** → 呼叫 `PushNotification` 工具，`message` 直接用腳本輸出的那一行（**不要改寫、不要加前綴**，它已控制在 200 字元內且開頭就是壞掉的段落），`status` 填 `proactive`。

5. 推播後 append 一行到 `src/logs/task_scheduler.log`：

   ```
   [<星期> YYYY/MM/DD hh:mm:ss.00] Watchdog push SENT - <推播訊息原文>
   ```

   然後 `git add src/logs/task_scheduler.log` → commit → push。**只有推播時才寫 log**（步驟 3 的安靜路徑不寫）。

6. 回報格式（給使用者看的最終訊息）：一行結論 + 檢查到的缺件項目。

---

## 中途斷掉的班次

`daily_health_check.py` 的第 ⑥ 項讀 `src/logs/task_scheduler.log`：當日某個雲端班次寫了 `[cloud <routine> STARTED …]`，之後沒有任何結果行，且開跑已超過 4 小時 → 判為中途斷掉，exit code 非 0、推播。日報齊全時也會推：這種死法代表用量上限或環境出了狀況。

收到這種推播時：用 `RemoteTrigger` 的 `list_runs`／`get_run_log` 查那一班的 session，看死因（用量上限、session 被終止、環境錯誤）。日報若已由後面的班次補上，不需要重跑。

週更 lint 會在段落邊界寫 `[cloud weekly-wiki-lint-cloud CHECKPOINT …] N …`（`docs/cloud-runbooks/_shared.md`「CHECKPOINT 進度標記」）。腳本把它當進度、不當結果，斷掉時推播會點名斷掉的 routine 並說「停在檢查點 N 之後」。檢查點之前的段已進 repo，由本機 `/weekly` 步驟 0 從該檢查點接跑，不是整輪重跑；日報缺件的救法（`/news-pipeline`）不適用於 lint。

`watchdog-push` 自己不在檢查範圍內：本 runbook 規定產出齊全時不寫 log，它留下的 STARTED 無後續是正常的靜默路徑。

---

## 未併成果分支

`daily_health_check.py` 也查遠端有無 `cloud-daily-YYYY-MM-DD-unmerged` 分支：雲端 routine push 撞衝突時，會把已做完的成果停在這種分支而非併回 master。偵測到時 exit code 非 0（即使當天檔案齊全），推播訊息優先改口「成果停在分支 X、用 git 救回勿重跑」。

**收到這種推播時，處理方式是查該分支、把可用成果 cherry-pick 或以現行狀態重做對應 ingest，不是跑 `/news-pipeline`**（那會重抓重生，浪費已完成的成果）。

---

## 失效保護

- `scripts/daily_health_check.py` 不存在或執行失敗（不是 exit 1，而是崩潰／找不到檔案）→ **推播一則說明看門狗本身壞了**（例如 `每日新聞看門狗異常：daily_health_check.py 無法執行`），並照步驟 5 寫 log。
- 不要自行判斷「這個缺件應該不重要」而略過推播。判準在腳本裡，routine 不做二次裁量。
- 不要因為近 7 天有舊缺口就推播：腳本已把舊缺口排除在 exit code 之外，只在訊息末尾附帶提及。
