---
name: weekly-local-catchup
description: /weekly 步驟 0：補跑雲端沒做的 lint 步驟（5b/5c 等）、清掉 lint 遺留事項、跑開放迴路掃描並回報三個數字。
disable-model-invocation: true
---

# 本機專屬步驟補跑（`/weekly` 步驟 0）

由 `.claude/commands/weekly.md` 步驟 0 呼叫，先做，不可略過；產出一律併入該檔步驟 3 的單一 push，不自行 commit。

`/wiki-lint` 的 5b／5c／5e／5m／5n 需要網路，雲端 lint 先探測（`python scripts/cloud_egress_check.py --group <組>`），探測通了就在雲端做完。本步只補跑雲端真的沒做的：先 Grep `wiki/log.md` 最近一次 lint 紀錄，該步寫的是數字就跳過，寫的是「雲端 egress 未開，跳過」或「repo 授權不足，跳過」才補跑。做法一律讀 `.claude/skills/wiki-lint-sweeps/references/sweeps.md` 的對應節。

依序執行：

0. **中途斷掉的雲端 lint**：`wiki/log.md` 最近一筆是 `### YYYY-MM-DD Lint 檢查點 N（進行中）`、其後沒有同日的 `## YYYY-MM-DD Lint` 紀錄，代表雲端那輪斷在檢查點 N 之後。照 `.claude/skills/wiki-lint/SKILL.md` 從該檢查點紀錄的「下一步」接跑到步驟 9（「已完成」列的步驟不重跑），補寫完整的步驟 8 紀錄。完全沒有檢查點紀錄、`src/logs/task_scheduler.log` 卻有當週 `[cloud weekly-wiki-lint-cloud STARTED …]` 無後續，代表斷在檢查點 1 之前，整輪本機重跑。

1. **5b 跨家任務榜單週更**：照 `.claude/skills/wiki-lint-sweeps/references/sweeps.md`「5b. 跨家任務榜單週更」補跑（派 `general-purpose` ＋ `model: "haiku"` 抓榜）。5e、5m、5n 同理；5m／5n 雲端寫「repo 授權不足，跳過」時，本機用 `gh` 照該節補做。

2. **5c 逾期待查證清算（清零制）**：照該檔「5c. 逾期待查證清算」執行，含第 5 步結案回掃；把輸出的「🎯 本輪目標」「📈 趨勢」與末尾「⚠️ 舊語法盲區」抄進回報。

3. **lint 遺留事項清理**：`Grep "本機承接\|需使用者端設定\|待使用者確認\|待裁示" wiki/log.md` 取最近 3 次 lint 紀錄的未決事項（舊紀錄仍用後兩個標題）。「本機承接」與舊格式的待裁示事項由本 session 主編逐項判定、當輪做完，不做的把理由寫進本次 log。只有「需使用者端設定」項（雲端網路、權限、憑證、付費）列進 `/weekly` 的輸出，每項標「⏳ 已擱置 N 週」。

4. **開放迴路掃描**：跑 `python scripts/open_loops.py`，輸出原樣抄進 `/weekly` 的回報。它只報五類開放迴路的數字與最舊年齡，每類仍由各自流程消化：未 commit 的實質改動、逾複查日的 workaround（`docs/workaround-register.md`）、懸置標記逾期＋舊語法盲區（處理端 `/wiki-lint` 5c）、`wiki/reader-notes.md` 的 ⏳（處理端 `/wiki-weekly-review`）、`wiki/feature-radar.md` 的 ⏳（逾期判定端 `/wiki-lint` 5a）。另附一盞「人類質疑時效燈」（見 `.claude/skills/wiki-lint-reader-acceptance/references/inquiry.md`）。

   輸出末尾分成三個數字，不合併：

   | 數字 | 回答什麼 | 組成 |
   |------|---------|------|
   | **需收尾** | 這次該做完的 | 未 commit ＋ 逾期 workaround |
   | **已跳票** | 已逾自身期限的承諾 | 逾期 workaround ＋ 逾期懸置 ＋ reader-notes ⏳ ＋ feature-radar ⏳ 逾 90 天者 |
   | **存量遷移** | 格式債，沒對讀者承諾過什麼 | 舊語法盲區（另計，不入總） |

   掃描失敗時腳本標「數量未知」、總計印下界 `≥`、exit code 非 0；照樣抄進回報，不當成 0。

---

## 邊界

- 由跑 `/weekly` 的本機 session 執行；5b 抓榜派 `general-purpose` ＋ `model: "haiku"`，5c 照該節派記者，其餘自己做。
- 不自行 commit、不 push，各項產出併入 `.claude/commands/weekly.md` 步驟 3 的單一 push。
- 第 3、4 項的輸出要出現在 `/weekly` 的回報裡才算做完；使用者不讀 `wiki/log.md`。
- 哪一週沒跑 `/weekly`，這幾步那週就沒跑，這是已接受的失效模式（沿革檔 `docs/rules-changelog/weekly.md`）。
