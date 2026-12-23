# .claude/rules/claude-md-edit.md 沿革（教訓存檔）

本檔是 `.claude/rules/claude-md-edit.md` 的歷史敘事，不是待執行規則；條文處的「沿革檔 YYYY-MM-DD」皆指本檔對應段。考古鏈：`[加入: 日期]` → 本檔 → `wiki/log.md` 同日 Query 條目。

**2026-09-04**（機械契約字串住固定區，立法依據）：該日 prompt review 六個 🔴 有五個是「規格改了、機器沒跟」——契約字串散在散文裡，改文案順手就改斷（聚焦連結格式、`素材涵蓋窗`、判準凍結比對各中一次）。字串住固定表＋registry 雙看守後，這類失效在 commit 前就會紅。初版配對過度假設 `scan_open_forecasts` 吃小標，實查只吃表頭，已修正——契約登記本身也要對照實況，不能照規格想像。

**2026-09-12**（rules 檔必須有 `paths:`）：實測無 `paths:` 的規則檔會在每個 session 無條件載入——當時 `.claude/rules/` 有 19 檔合計 244 KB，為根目錄主設定檔的 21 倍，且全部無範圍。處置：記者規則搬至 `.claude/reporter-rules/`（明文 Read、不需 `paths:`），留在 `.claude/rules/` 的三檔各加 `paths:`，`src/tests/test_rules_frontmatter.py` 看守。同日本檔自身也依「教訓敘事進沿革檔」條文把兩段敘事移到這裡，並補上條文標記約定與 Stop hook 說明。

## 2026-10-04（專案根改相對 repo 根）

六處規則檔（含 claude-md-edit 的 glob 說明、ingest checklist 強制核對項）仍以 09-12 分割前的 `CLAUDE_NEWS/` 為專案根，照字面找會落空。改為相對 repo 根（`git rev-parse --show-toplevel`）。

## 2026-10-08：check_rules 檢查 7（規則檔指到的腳本符號）

weekly-report 契約表的右欄指著 `check_weekly_ledger.py` 已改名的 `HEADLINE_SECTION_RE`，`sync_pairs` 沒人登記這一組，靠派 reviewer 人工對照才抓到。這類漂移有固定形狀：規則檔同一行同時寫腳本檔名與 `UPPER_SNAKE`／`name()`。`check_rules.py` 新增 `script_symbols`：掃 `.claude/**/*.md` 與雲端 runbook，命中就查符號存不存在（先查該行點名的腳本，再查全庫腳本——契約表常一列寫腳本名、後幾列只寫符號），全庫都沒有才 FAIL。registry `script_symbols.ignore_symbols` 放 runbook 佔位符（`TARGET_DATE`、`REPO_ROOT`）。初次全庫掃描 0 命中（修完契約表後）。

沒有機械化的三件事，仍靠派 reviewer：同一事實兩個家其中一個過時、「見 X.md」指到已刪的句子、刪 reference 檔後其內容有沒有新家。刪 reference 檔或搬動整節時，派 reviewer 拿舊檔逐段問「有沒有新家」。


## 2026-12-12：搬節時的第二個 grep 改為強制

12-05 lint 6j 發現懸置標記語法搬到 `daily-contracts.md` 後，五支程式端字串（含檢查失敗時印給記者看的訊息）與 `wiki/_views/pending.md` 仍指舊檔 `page-templates.md`：影響範圍的反向查詢只掃 `.claude/` 與 `docs/rules-changelog/`，`check_rules.py` 的掃描範圍也不含 `scripts/`、`src/`、`wiki/`，每次搬節都會留下這類殘骸（callout 那組 2026-11 補過一次、懸置這組又漏）。處置：條文加第二個 grep 為強制；懸置語法規格端與消費端各登記一組 `sync_pairs`，讓下次搬節時程式端字串由 `check_rules.py` 看守。

## 2026-12-22（加「動手前：先問要不要加條文」與規則檔字數預算）

使用者問週報「是否有沒必要的規則，不然我怎麼都需要一直提醒」。查 `docs/rules-changelog/weekly-report.md`：三個月內九次被提醒，九次都是加條文，週報規則長到 3.8 萬字，12-16 才加的頭條選法五天後就被繞過。根因不在哪一條寫得不夠細，在於「被提醒時該做什麼」沒有規定，預設動作就是加字。本檔加一節排出順序（程式擋 → 別人驗 → 刪併 → 最後才加），並新增 `scripts/check_rule_budget.py` 與 `docs/rule-budget.json`，先登記週報七個檔；日報與 wiki 的規則群尚未重構，未登記。

## 2026-12-22（字數預算擴及全部規則檔）

日報、wiki ingest、記者、lint、雲端手冊六組規則同日瘦身（各組沿革檔有「規則瘦身」段），92 個規則檔合計 37.3 萬字 → 32.8 萬字。`docs/rule-budget.json` 改為登記全部 92 檔，上限取瘦身後字數加一成；`scripts/check_rule_budget.py` 另擋「範圍內的規則檔沒登記」。先前週報沿革裡寫的字數是 `wc -m` 在這台機器上回的位元組數，實際字元數約為其四到五成；本表一律用 Python 字元數。

## 2026-12-23（部門檢討後的整合）

九個部門各派兩位記者（讀者代言人、守門人）檢討版面與內容，主編逐項裁決後分十一組實作。共同病因與週報那次相同：規則只規定東西怎麼進來，退場與核對靠人記得做。這次的做法是把退場與上限交給程式——新增八支檢查並掛進 `scripts/run_tests.py`：`scripts/check_safety_pages.py`、`scripts/check_known_issues_stale.py`、`scripts/check_distill_backlog.py`、`scripts/check_devpractice_guide.py`、`scripts/check_competitor_page.py`、`scripts/check_market_pages.py`、`scripts/market_archive.py`、`scripts/check_model_comparison.py`。各部門的條文變動寫在各自的沿革檔。

規則總字數 328,170 → 322,280。變短的五個檔（`.claude/reporter-rules/commercial/pages.md`、`.claude/reporter-rules/models/pages.md` 等）在 `docs/rule-budget.json` 的上限同步調低；功能、人物、投資三組的規則因為要寫新檢查的用法而淨增，仍在上限內。

整合時由主編處理的跨組事項：人物規則「只有標題不算實質更新」與 `scripts/build_reader_digest.py` 的當日 callout 涵蓋檢查會相撞，改成只有標題的條目不報來源歸因、不動「最後新聞更新」；`.claude/skills/wiki-lint-sweeps/references/sweeps.md` 與 `.claude/agents/wiki-reporter-safety-policy.md` 仍寫著已刪除的滿載、補位與攻防紀錄，已對齊。

## 2026-12-24（選材與分頁會議的落實）

九位記者檢討選材與分頁後，使用者同意落實共識，分六組實作。裁決：有期限或會壞程式的變更全站只有 `wiki/feature-radar.md`「⏰ 倒數中」一張表；「護欄會擋哪些正當工作」由 `wiki/topics/claude-research-use-restrictions.md` 擴成單一頁，安全政策部門維護；上市已發生的事實只寫 `wiki/topics/anthropic-ipo.md`，行事曆只寫投資母頁；同一件事只記一行、只有標題的不寫進 wiki；社群做法子頁的新節點要有數字、使用回饋或機制三者之一；開發實務改每週整併，不每日派工；模型頁改用同一版型（`## 現況` 速答表六列）。

使用者裁決保留：人物頁全部保留、`wiki/topics/ai-talent-flow.md` 範圍不收窄、股價素材不在上游排除（投資區是為了買賣股票）。

「只有標題不寫」先前沒被執行的原因：派工包把這類條目寫成「以標題判讀」、`.claude/reporter-rules/shared.md` 給了「（僅標題）」的合法寫法、沒有檢查。改成派工包標「可讀內文：無」，`scripts/check_title_only_writes.py` 在收報時擋（2026-12-24 起；專頁定向條目與投資分析記者不擋）。同一句條文只留在 `.claude/reporter-rules/shared.md`，安全政策與社群規則裡的重複句刪除。

新增或加強的檢查：`scripts/check_title_only_writes.py`、`scripts/check_model_comparison.py`（各模型頁速答表齊全且模型 ID 一致）、`scripts/check_market_pages.py`（母頁與教材頁不寫收盤價）、`scripts/check_distill_backlog.py`（GitHub Search 來源的節點須標依據）、`scripts/check_devpractice_guide.py`（tools 頁症狀句逐字對手冊主表）、`scripts/check_feature_radar.py`（倒數表日期加粗，到期掃描才看得到）。

未清的尾巴：開發實務候選帳本與 `.claude/reporter-rules/devpractice/daily.md` 仍留檔（`scripts/check_devpractice_state.py`、`scripts/devpractice_diff.py`、`.claude/skills/web-publish/SKILL.md` 的 git add 清單還依賴它）。
