# 雲端排程 trigger 定義（source of truth）

雲端 routine 的定義只存在 claude.ai 的 trigger API，repo 內沒有備份就等於沒有 source of truth。本目錄 `docs/cloud-runbooks/triggers/` 下的 JSON 是各 trigger 的鏡像備份，用於比對與還原。

## 現行 trigger

| 名稱 | ID | 定義檔（含 cron） | runbook |
|------|----|--------|---------|
| `daily-news-pipeline-cloud` | `trig_0127Fa2g2gXnbYqteoHGAbBC` | `docs/cloud-runbooks/triggers/daily-news-pipeline-cloud.json` | `docs/cloud-runbooks/daily.md` |
| `weekly-wiki-lint-cloud` | `trig_01RphSQ52ZSpWgNsqDHNGmFr` | `docs/cloud-runbooks/triggers/weekly-wiki-lint-cloud.json` | `docs/cloud-runbooks/weekly-lint.md` |
| `daily-watchdog-push` | `trig_0165p9RZ55p2SdSAcFSV5gDN` | `docs/cloud-runbooks/triggers/daily-watchdog-push.json` | `docs/cloud-runbooks/watchdog-push.md` |

**排程時間只寫在定義檔的 `cron_expression`，本檔不抄。** 上游第一段 GitHub Actions `daily-gather`（`.github/workflows/daily-gather.yml`）與告警層 `daily-watchdog`（`.github/workflows/daily-watchdog.yml`）都在 repo 內，不需鏡像，排程時間以那兩個 workflow 檔為準。

`daily-watchdog`（寄信）與 `daily-watchdog-push`（推手機）是同一套判準的兩個送達管道，共用 `scripts/daily_health_check.py`；判準不可分別改寫在 workflow 或 runbook 裡。

## 已停用的 trigger

API 沒有 delete，以下都已 disabled，保留供 `RemoteTrigger list` 對帳，未納入鏡像備份。

| 名稱 | ID | 結論或記錄 |
|------|----|-----------|
| `probe-trigger-gather-2026-12-13` | `trig_01F2GJFRUnmLrCQ31T5T2cMS` | `docs/cloud-runbooks/probe-trigger-gather-2026-12-13.md`：雲端 session 可用 `gh api` 發 `workflow_dispatch`，也可用 push 觸發 workflow |
| `probe-github-repo-access-2026-10-18` | `trig_011rqvLQTmfBT1i74vTgGkKj` | `docs/cloud-runbooks/probe-github-access-2026-10-18.md`：routine `sources` 加第二個 repo 後可讀 `anthropics/claude-code`；`gh issue view` 走 GraphQL 在雲端一律 403 |
| `daily-page-audit-cloud` | `trig_01W2aCMBHBhcajivNmvY4Zhf` | 使用者裁決頁面健檢不上雲端，改本機排程 |
| `probe-custom-subagent-2026-09-12` | `trig_01RS1bLgV3MX9Ta6x7SceXrt` | `docs/cloud-runbooks/probe-custom-subagent-2026-09-12.md`；現況：`.claude/` 在 repo 根，雲端可直接派 `wiki-reporter-*` 自訂 subagent |
| `probe-workflow-tool-2026-09-13` | `trig_01MgebvPQjQ8A4C5cBzgv391` | `docs/cloud-runbooks/probe-workflow-tool-2026-09-13.md` |
| `cloud-writeback-probe` | `trig_01KYk75uTSqLsXcmTNaawmLL` | 寫回測試殘留 |

## 維護規約

1. **改 trigger 前先改 runbook**。trigger prompt 是薄殼，只指向 runbook，不含任何步驟細節（理由見 `docs/cloud-runbooks/_shared.md`）。
2. **改完 trigger 後同步更新對應的鏡像 JSON**，讓鏡像與雲端一致。
3. **定期核對**：`RemoteTrigger list` 的結果要與本目錄一致；文件寫了 trigger ID 不代表它真的存在。
4. runbook 引用的步驟標題受 `scripts/check_rules.py` 保護（登記在 `.claude/review-registry.json`），改 skill 檔的步驟標題會讓測試套件變紅。

## 還原方式

trigger 遺失時，用對應 JSON 的 `job_config` / `cron_expression` / `name` 重新 `RemoteTrigger create`，新的 ID 要回填本檔表格。
