---
name: wiki-lint
description: 每週執行 wiki 品質檢查，修正矛盾/孤立/過期頁面，更新 overview。
---

# Wiki Lint — 總指揮

每週執行，檢查 wiki 品質並修正問題。本檔只排順序與收尾，每段的步驟本體住各自的 skill，執行該段之前讀它。

## 五段順序（A→E，依序執行，不並行）

| 段 | skill | 涵蓋步驟 |
|---|---|---|
| A | `.claude/skills/wiki-lint-reporters/SKILL.md` | 1 載入 wiki 全貌、2 六記者派工與收報兩層核對＋月度蒸餾、3 語意分岔候選、4 新實體頁、5 overview |
| B | `.claude/skills/wiki-lint-sweeps/SKILL.md` | 5a–5o 主編親做／親查的十五個掃描 |
| C | `.claude/skills/wiki-lint-rules-health/SKILL.md` | 6a–6l 規則檔健檢＋漏抓帳與規則版本戳 |
| D | `.claude/skills/wiki-lint-reader-acceptance/SKILL.md` | 7 讀者模擬驗收、7b 歷史質疑代打 |
| E | 本檔步驟 8／9／10 | 記錄 lint、更新 index、收尾閉迴路 |

- A 先於 B：B 的 5f 與 5k 要等六記者寫完才不互踩。E 最後：步驟 8 的 log 要收齊 A–D 全部回報行。
- 單段失敗不阻斷其餘段；該段回報行寫明失敗原因；本機當輪重跑，雲端列入步驟 8 的「本機承接」行。
- **兩個檢查點**：B 段的 5c 開工前（檢查點 1，A 段＋5a／5b 已完成）、C 段開工前（檢查點 2，B 段已完成），各執行一次下方「檢查點：已完成段先落地」。

## 檢查點：已完成段先落地

收尾 commit＋push 只在步驟 10，session 中途被終止時前面做完的段會全部消失，所以在最長的 5c 前後各落地一次。

依序執行（`REPO_ROOT`／`PYTHON` 同步驟 10）：

1. 在 `wiki/log.md` 末尾 append 一筆檢查點紀錄，模板住 `.claude/skills/wiki-lint/references/log-format.md`「檢查點紀錄模板」，已完成各步的回報行原樣抄進去，下一個 session 靠它接手。
2. 指名 add：`wiki/`，加上本輪已完成步驟寫過的 data 帳本（`git -C REPO_ROOT status --short data/` 列出，逐一指名，不整個 add `data/`）→ `git -C REPO_ROOT commit -m "wiki: weekly lint checkpoint N YYYY-MM-DD"`。
3. `git -C REPO_ROOT push`，失敗照 `.claude/skills/web-publish/SKILL.md` Step 5 的重試程序。**重試仍失敗不中止 lint**：commit 留著由步驟 10 的單一 push 一起帶上，步驟 10 的心跳紀錄寫明哪個檢查點沒推上去。

檢查點不跑 gate、不 build web，只推 wiki 與帳本；上站只在步驟 10。

**接手判準**：`wiki/log.md` 有當日檢查點紀錄、卻沒有同日的步驟 8 lint 紀錄＝本輪中途斷掉，下一個 session 從檢查點紀錄寫的「下一步」接跑，已列為完成的步驟不重跑（本機由 `.claude/skills/weekly-local-catchup/SKILL.md` 第 0 項承接）。

## 月度判斷法（A 段月度蒸餾、C 段 6g 指標二／6j 共用）

判斷看產出物，不看執行記錄：讀 `wiki/metrics.md`，本月各列的「採用驗證率」欄**尚無數值**（無列，或該欄皆為「非本月首次 lint，跳過」）→ 本輪即本月首次，執行月度項；已有數值 → 輸出「非本月首次 lint，跳過」並跳過。口徑與 `.claude/skills/wiki-weekly-review/SKILL.md`「月度加項」一致。

---

## 8. 記錄本次 lint

把 A–D 各段的回報行原樣填入模板，在 `wiki/log.md` 末尾 append（檢查點紀錄已抄過的回報行照樣全抄，本筆是完整紀錄、不指回檢查點）。模板住 `.claude/skills/wiki-lint/references/log-format.md`，寫之前讀它，欄位順序照模板。

## 9. 更新 wiki/index.md

同步所有因本次 lint 造成的頁面新增、移動、狀態變更。

## 10. 收尾閉迴路：commit wiki + build web + 單一 push

lint 只改 `wiki/*.md`，不經本步就不會上站。

依序執行（`REPO_ROOT` = `git rev-parse --show-toplevel` 所得，`PYTHON` = PATH 上的 `python`（雲端為 `python3`））：

1. **Commit wiki 變更**（先不 push）：`git -C REPO_ROOT add wiki/`，加上本輪步驟寫過的 data 帳本（同檢查點：`git -C REPO_ROOT status --short data/` 逐一指名）→ `git -C REPO_ROOT commit -m "wiki: weekly lint YYYY-MM-DD"`（wiki 無變更則跳過 commit，續下一步）
2. **強制 web build gate**：`PYTHON REPO_ROOT\scripts\gate_web_build.py`。擋下時的修復迴圈、放行判準與放寬邊界照 `.claude/skills/web-publish/SKILL.md` Step 4「gate 擋下時的修復迴圈」。至多 2 輪仍擋下才跳過 build 與 web commit，仍執行步驟 4、5 推送已完成的 wiki commit。兩種結果都在步驟 4 的心跳紀錄原樣抄上腳本輸出的最後一行摘要
3. **建置 web 並 commit**：`PYTHON REPO_ROOT\scripts\build_web.py` → `git -C REPO_ROOT add web_reader/` → `git -C REPO_ROOT commit -m "web: rebuild YYYY-MM-DD（週更 lint 上站）"`
3b. **渲染層驗收（build 成功時必做）**：對本輪改動最多的 2 頁看渲染後的結果（build 綠只證明資料層對）：

   - **本機**：瀏覽器實開該頁（web reader 本機路徑見 `.claude/rules/web-reader-design.md`），看表格有沒有爆版、懸置標記 `⟨Q-nn⟩` 有沒有正常顯示、wikilink 有沒有變成裸字串
   - **雲端**（無瀏覽器）：`Read` 該頁的 build 產物（`web_reader/data/wiki/<slug>.json`），確認本輪改動的段落確實出現在產物中、且沒有被解析器吞掉
   - 發現渲染層問題 → 修 `web_reader/` 或改 wiki 寫法後重跑 build；修不掉則登 `docs/workaround-register.md`（owner 主編、複查日）並寫進步驟 8 的「本機承接」行

4. **心跳紀錄（無論成功／no-op／中止都必須寫）**：append 一行結果到 `src/logs/task_scheduler.log`（格式沿用該檔既有慣例，如 `[週六 YYYY/MM/DD hh:mm:ss.00] Weekly lint OK - 修 N 頁，M 項本機承接，測試/build/push 結果`；no-op 寫 `Weekly lint OK (no-op) - 無頁面需修正`；中途失敗寫 `Weekly lint FAILED - <卡在哪一步>`）→ `git -C REPO_ROOT add src/logs/task_scheduler.log` → `git -C REPO_ROOT commit -m "chore: weekly lint heartbeat YYYY-MM-DD"`。這一步保證每輪至少有一個 commit，「跑了但無事可改」與「靜默死亡」才分得開。
4b. **命中帳（每輪必記）**：`python scripts/lint_health.py hits record --date YYYY-MM-DD --rules-rev <規則版本> --step 3a=N --step 3b=N … --step 7b=N`——每個執行過的步驟各一筆命中數（0 也要記），`data/lint_step_hits.jsonl` 併入本步 push

5. **單一 push**：`git -C REPO_ROOT push`（本次所有 commit 一次推送）。push 失敗的重試程序照 `.claude/skills/web-publish/SKILL.md` Step 5

lint 中途放棄時，先寫 FAILED 心跳並 commit push 再結束。

---

## 邊界

- 由主編（本機主 session 或雲端頂層 session）執行；雲端的環境差異與本機承接寫法見 `docs/cloud-runbooks/weekly-lint.md`，行為本體一律以四個子 skill 為準。
- 四段的取捨項目一律由主編判定並執行，判定與理由寫進步驟 8 的「主編判定」行，回報只寫做了什麼；雲端不動手的項目（見 `docs/cloud-runbooks/weekly-lint.md`）記「本機承接」，下次本機 session 由主編照判定執行（6j 的分流見 `.claude/skills/wiki-lint-rules-health/references/adversarial.md`「收報後」）。
- `news/` 唯讀、`log.md` 只能 append、繁體中文為主：見 `wiki/CLAUDE.md`「🚫 絕對限制」；wiki 檔案只能建立或修改在 `wiki/`（repo 根下）路徑內。
- 驗證閘：步驟 8 的 log 每一欄都有值、`gate_web_build.py` 綠（或已走完至多 2 輪修復迴圈並在心跳寫明）、單一 push 成功，才算完。

> **沿革檔：** `docs/rules-changelog/wiki-lint.md`——條文中「沿革檔 YYYY-MM-DD」皆指該檔對應段（歷史敘事不進 agent 讀取範圍）
