# `.claude/commands/weekly.md` 沿革（教訓存檔）

本檔是每週總指揮與其步驟 0（`.claude/skills/weekly-local-catchup/SKILL.md`）的歷史敘事，不是待執行規則；條文已在那兩份檔案裡，跑 `/weekly` 時不必讀本檔。

## 2026-09-13（總指揮減重）

`/weekly` 只留順序表、三段呼叫與統一收尾：步驟 0 的四項補跑抽成 `.claude/skills/weekly-local-catchup/SKILL.md`；步驟 3 不再自抄一份 commit／測試閘／build／push／重試流程，改指 `.claude/skills/web-publish/SKILL.md` 的 Step 4／Step 5 形狀；下列三段敘事移入本檔。`.claude/review-registry.json` 三組 sync_pair（Lane A/B 額度、產消對帳、開放迴路五類）的 `files` 隨 pattern 改指新 skill。

## 2026-08-20（步驟 0 為何掛在 `/weekly`）

那幾個「需要網路＋LLM」的 lint 步驟原本寫「留待本機執行」，但沒有任何機制保證本機真的會跑，結果是系統性餓死：

| 佐證（`wiki/log.md`） | 現象 |
|---|---|
| 08-01 留待辦 → 08-08「非本月首次，跳過」→ 08-15 再跳過 | 死鏈檢查自 2026-07 起一次都沒真正跑過（已於 2026-08-20 移交 GitHub Actions，不再需要本步） |
| `topics/model-task-leaderboard` 最後更新 = 建頁當天 | 號稱「週快照」的頁停更 15 天 |
| 5c 上次執行是使用者親自要求 | 待查證存量的唯一消化端，實際消化速率趨近於零 |

`/weekly` 是本機每週固定會下的指令，因此把這些步驟掛在那裡。誠實揭露其失效模式：**你哪週沒跑 `/weekly`，這幾步那週就沒跑**——但這遠優於現況（每週都跑不到）。lint 待裁示呈報那一項的實例：某建頁候選連續第 6 週被提出而未被看見。

## 2026-08-22（收尾第 0 步：重掃涵蓋窗）

涵蓋窗是在**開工當下**盤點的，而 `daily-news-pipeline-cloud`（每日 12/17/22 UTC 三班，涵蓋台北 20:00 至隔日 06:00）會在 `/weekly` 執行期間繼續產出日報。2026-W34 踩過：週報依開工時可見的 3 份日報寫成，檔尾寫「08-20 之後尚未產出」，並據此對 4 條預告判「本週零命中」；收尾 rebase 帶進 08-20／08-21 後補掃，命中 WIRED〈工程師已找到繞過隱形浮水印的方法〉，直接推翻該期「無人復現」的結案結論。**成本是一次 grep，擋掉的是拿「我沒看到」當「沒發生」寫給讀者。**

## 2026-08-09（週報先、策展後，三個理由的完整論證）

| 理由 | 說明 |
|---|---|
| **確認閘相反** | 策展明訂未經使用者確認不得修改任何頁面（延伸判斷屬主觀取捨）；週報是自主產出。合併後只會二選一：週報被卡在確認閘後面，或策展變成自動執行——後者等於廢掉那條規則 |
| **凍結語義衝突** | 週報寫入後即凍結、不因後續 ingest 回頭修改；策展則主動改 wiki。若策展先跑，週報會引用到同一次執行中剛被改出來的頁面狀態 |
| **帳本獨立性** | 週報「下週看什麼」的帳本有機械檢查（`scripts/check_weekly_ledger.py`）與反確認偏誤護欄。策展若先知道本週開了哪些預告，會傾向加碼「能讓預告成真」的主題——與 `.claude/skills/news-digest/SKILL.md` Step 3e 對選材的警告同源 |

> 判斷式：**這一步會不會讓後面那步「已經知道答案」？** 會 → 順序錯了。

## 2026-10-04（收尾改走 web build gate；子 skill 寫明用 Read）

10-03 對抗輪指出 weekly.md 步驟 3 自己跑 `run_tests.py`，措辭「Tests FAILED - build skipped」又剛好躲過 registry 看守 pattern（看守的是多一個 `web` 字的版本），且 weekly.md 不在 gate 那組看守清單內。改成走 `gate_web_build.py`，修復迴圈、build、push 重試全部指回 web-publish Step 4／5，回報抄 gate 最後一行；registry 同步把 weekly.md 納入兩組 gate 看守。另外兩個子 skill 皆 `disable-model-invocation`，條文原寫「下子指令」不成立，改為 Read 其 SKILL.md 照步驟做。補掃的查證關鍵字同步支援週報新形 `<!-- 查證：… -->`。

## 2026-12-22（規則瘦身）

`.claude/skills/weekly-local-catchup/SKILL.md` 5.8 千字 → 4.2 千字，五項（0–4）編號不變。搬出條文的背景：
- 這幾步需要「網路＋LLM 同時具備」：GitHub Actions 沒有 LLM，雲端環境預設白名單 Trusted（約 70 個網域）不含本專案要的官方文件站與榜單站，所以雲端改為探測式、探測未開才落到本機。
- 遺留事項與開放迴路的輸出要抄進 `/weekly` 回報，是因為使用者不讀 `wiki/log.md`，只寫在那裡等於沒提過。日常另有 SessionStart hook 提醒未 commit 的實質改動。
- 三個數字不合併、掃描失敗不得當 0 的理由見 `docs/rules-changelog/CLAUDE.md` 2026-08-29。
