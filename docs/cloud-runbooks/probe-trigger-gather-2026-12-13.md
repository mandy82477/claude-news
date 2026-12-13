# 探針記錄：雲端 session 能不能觸發 GitHub Actions（2026-12-13）

> 一次性 routine `trig_01F2GJFRUnmLrCQ31T5T2cMS`（手動 run 一次、enabled=false），環境與 daily 相同（同 `environment_id`、`claude-sonnet-5`、工具只給 Bash／Read）。本檔由本機 session 依 run log（session `cse_01XB7TfHPA8g6b3kp9z2neg3`）與 GitHub 端的 run 清單整理，標 `…` 處為省略。

## 為什麼做

每日抓料受 GitHub schedule 延遲影響，想改由雲端班次當場觸發 `daily-gather`。10-18 的探針只證明雲端 `gh api` 讀得到公開 repo，沒測過寫入或觸發。

## 測試 A：`workflow_dispatch`（對象 `daily-watchdog`，對 repo 唯讀）

```
$ gh api -i -X POST repos/mandy82477/claude-news/actions/workflows/daily-watchdog.yml/dispatches -f ref=master
2026-12-13T12:12:39Z
HTTP/1.1 204 No Content
…
X-Accepted-Github-Permissions: actions=write

$ gh api 'repos/mandy82477/claude-news/actions/workflows/daily-watchdog.yml/runs?per_page=3' …
workflow_dispatch  2026-12-13T12:12:40Z  mandy82477  completed
schedule           2026-12-12T15:28:02Z  mandy82477  completed
schedule           2026-12-11T16:12:22Z  mandy82477  completed
```

呼叫後 1 秒建立 run，20 秒後查詢時已跑完。

## 測試 B：push 到 `gather-probe` 分支（該分支上有一支只 echo 的 workflow）

```
$ git push origin HEAD:refs/heads/gather-probe
   4a8d878..ddfcd7f  HEAD -> gather-probe

$ gh api 'repos/mandy82477/claude-news/actions/runs?branch=gather-probe&per_page=5' …
gather-probe  push  ddfcd7f6  2026-12-13T12:13:13Z  mandy82477  completed
gather-probe  push  4a8d8786  2026-12-13T12:12:00Z  mandy82477  completed
```

`4a8d8786` 是本機先推的正向對照，`ddfcd7f6` 是雲端推的。

## 結論

- **A 成功、B 成功**，兩者都沒有被權限、egress 或 Auto Mode 擋下。雲端的 GitHub 身分是使用者本人（actor `mandy82477`），不是 `GITHUB_TOKEN`，所以不受「GITHUB_TOKEN 的 push 不觸發 workflow」限制。
- **採用 A**：`daily-gather` 本來就有 `workflow_dispatch`，不必多一個觸發分支或觸發檔。實作見 `scripts/ensure_gathered.py`。
- 沒測到的：由雲端觸發 `daily-gather` 本身到資料落地的全程（探針只觸發無副作用的 workflow）。
