# 雲端排程 trigger 定義（source of truth）

`[建立: 2026-07-25]`

雲端 routine 的定義只存在 claude.ai 的 trigger API，**repo 內沒有備份就等於沒有 source of truth**——2026-07-12 曾發生「文件記載的 trigger ID 根本不存在，routine 連續兩天沒跑而無人察覺」。本目錄 `docs/cloud-runbooks/triggers/` 下的 JSON 是各 trigger 的鏡像備份，用於比對與還原。

## 現行 trigger

| 名稱 | ID | 定義檔（含 cron） | runbook |
|------|----|--------|---------|
| `daily-news-pipeline-cloud` | `trig_0127Fa2g2gXnbYqteoHGAbBC` | `docs/cloud-runbooks/triggers/daily-news-pipeline-cloud.json` | `docs/cloud-runbooks/daily.md` |
| `weekly-wiki-lint-cloud` | `trig_01RphSQ52ZSpWgNsqDHNGmFr` | `docs/cloud-runbooks/triggers/weekly-wiki-lint-cloud.json` | `docs/cloud-runbooks/weekly-lint.md` |
| `daily-watchdog-push` | `trig_0165p9RZ55p2SdSAcFSV5gDN` | `docs/cloud-runbooks/triggers/daily-watchdog-push.json` | `docs/cloud-runbooks/watchdog-push.md` |

**已停用的一次性探針（保留供 `RemoteTrigger list` 對帳，API 無 delete）：** `probe-trigger-gather-2026-12-13`（`trig_01F2GJFRUnmLrCQ31T5T2cMS`，記錄 `probe-trigger-gather-2026-12-13.md`：雲端 session 可用 `gh api` 發 `workflow_dispatch`，也可用 push 觸發 workflow）； `probe-github-repo-access-2026-10-18`（`trig_011rqvLQTmfBT1i74vTgGkKj`，記錄 `probe-github-access-2026-10-18.md`：routine `sources` 加第二個 repo 後 GitHub MCP 與 `gh api` 可讀 `anthropics/claude-code`，`gh issue view` 走 GraphQL 在雲端一律 403）； `daily-page-audit-cloud`（`trig_01W2aCMBHBhcajivNmvY4Zhf`，2026-09-22 建立當天即停用——使用者裁決頁面健檢不上雲端，改本機排程）； `probe-custom-subagent-2026-09-12`（`trig_01RS1bLgV3MX9Ta6x7SceXrt`，enabled=false）；`probe-workflow-tool-2026-09-13`（`trig_01MgebvPQjQ8A4C5cBzgv391`，enabled=false）——結果見 `docs/cloud-runbooks/probe-custom-subagent-2026-09-12.md`：雲端從 repo 根啟動，子目錄 `CLAUDE_NEWS/.claude/agents/` 的自訂 subagent 不可用（Read 過角色檔後仍不出現），skills 與子目錄 CLAUDE.md 則按需載入。**這正是 2026-09-12 把專案分割為獨立 repo `claude-news` 的理由**——分割後 `.claude/` 就在 repo 根，待下一次雲端班次驗證自訂 subagent 是否可用。**2026-11-01 已實證可用**（互動雲端 session，第 21 波頁面健檢開工探針）：`Agent(subagent_type="wiki-reporter-features", model="sonnet", run_in_background=false)` 派得出，記者自述看得到角色定義並能 Read wiki；agent 清單同時列出全部 `wiki-reporter-*`。雲端派記者不必再走「general-purpose＋先 Read 角色檔」的替代路。

**排程時間只寫在定義檔的 `cron_expression`，本檔不抄**——2026-08-29 改點時本檔抄的五個cron 全部沒跟上，副本刪掉比為它加護欄好。

另有 `cloud-writeback-probe`（`trig_01KYk75uTSqLsXcmTNaawmLL`）為 2026-07-10 的寫回測試殘留，已 disabled，未納入備份。

上游第一段 GitHub Actions `daily-gather`（`.github/workflows/daily-gather.yml`）與告警層 `daily-watchdog`（`.github/workflows/daily-watchdog.yml`）都在 repo 內，不需鏡像——**排程時間以那兩個 workflow 檔為準，本檔不再抄一份**（上表為雲端 trigger 專用，由測試驗逐字一致；散文裡的副本沒人驗，2026-08-29 就是這兩個值飄成舊配置）。

`daily-watchdog`（寄信）與 `daily-watchdog-push`（推手機）是**同一套判準的兩個送達管道**，共用 `scripts/daily_health_check.py`；判準不可分別改寫在 workflow 或 runbook 裡（理由見 `docs/cloud-runbooks/watchdog-push.md`）。

## 維護規約

1. **改 trigger 前先改 runbook**——trigger prompt 是薄殼，只指向 runbook，不含任何步驟細節（理由見 `docs/cloud-runbooks/_shared.md`）
2. **改完 trigger 後同步更新對應的鏡像 JSON**，讓鏡像與雲端一致
3. **定期核對**：`RemoteTrigger list` 的結果要與本目錄一致；文件寫了 trigger ID 不代表它真的存在
4. runbook 引用的步驟標題受 `scripts/check_rules.py` 保護（登記在 `.claude/review-registry.json`），改 command 檔的步驟標題會讓測試套件變紅

## 還原方式

trigger 遺失時，用對應 JSON 的 `job_config` / `cron_expression` / `name` 重新 `RemoteTrigger create`，新的 ID 要回填本檔表格。
