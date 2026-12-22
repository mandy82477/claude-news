# 根目錄 `./CLAUDE.md` 沿革（教訓存檔）

本檔是根目錄 `./CLAUDE.md` 的歷史敘事，不是待執行規則；條文處的「沿革檔 YYYY-MM-DD」皆指本檔對應段。考古鏈：`[加入: 日期]` → 本檔 → `wiki/log.md` 同日 Query 條目。

**2026-09-14**（dev-done 的 hook 兜底補上 `web_reader/assets/`）：`dev-done.md` 的 `paths:` 從 2026-09-13 建檔起就含 `web_reader/assets/**`，正文也寫「第 1、2 條有 hook 兜底」，但 `check_tests_on_stop.py` 的 `WATCH_PREFIXES` 只有 `src/`、`scripts/`、`.claude/hooks/`——規則對自己宣告的一半範圍是失效的，整整一天沒人發現。代價當天就付了：一輪純 `web_reader/` 的排版改版未 commit 也沒測試綠，兩支 hook 都不擋，結果把導覽列改壞（品牌名與六個分頁互相重疊）推上線才被使用者看到。修法是把 `web_reader/assets/` 加進 `WATCH_PREFIXES`，只收手寫的 CSS 與 JS；`data/`、`index.html`、`sw.js` 刻意不收——那些是 `build_web.py` 每次都重寫的產物，收進來會讓每次建置都強迫重跑整套測試，那是別的 session 的收工成本。同日另立 `scripts/check_css_overrides.py`：同一輪裡「同特異度靠源順序決勝的靜默覆寫」命中六次，評審判定靠人更小心已證明無效，故機械化（D4）。反向查詢時發現 `docs/architecture-current.html` 與 `architecture-evolution.html` 兩處的監看範圍敘述已與實際不符，一併同步。

**2026-09-13**（第二輪瘦身：開發紀律出根檔、hook 接手、本站目標進根檔）：使用者裁定「只在開發模式才需要的規則不該對每個請求課稅，必須執行的步驟放 hook」。刪掉五節——「完工定義」「commit 範圍」「Skills」「Wiki 規則入口」「修改 rules 或 commands」。逐節盤點去處：commit 範圍與改規則後跑檢查早已有 `block_git_add_all.py` 與 `check_rules_on_stop.py` 兩支 hook 強制，刪文字零損失；Skills 章節由各 skill 的 description 自動載入取代；Wiki 規則入口由 `wiki/CLAUDE.md` 碰檔即載取代。完工定義三條則搬進新開的 `.claude/rules/dev-done.md`，`paths:` 綁 `src/`、`scripts/`、`.claude/`、`web_reader/assets/`、`.github/workflows/`，只在開發時載入；第 1 條「測試綠」同日機械化為 `check_tests_on_stop.py`（程式檔有未 commit 改動且 `run_tests.py` 未綠就擋收工，全綠記號 `.claude/.last-tests-ok` 讓沒改動時不重跑）。不放進 `claude-md-edit.md` 的理由：那支的 `paths:` 只綁規則檔，改 script 時不會載入，射程對不上。三處指向舊章節的引用（wiki-lint、wiki-query、workaround-register）與兩支 script 的提示訊息改指新家；`check_rules.py` 當時全綠沒抓到，因它只查裸露路徑不查章節存在。同日根檔新增「本站目標」一節：從網站「關於」頁統整讀者、三主軸與時效取捨，`README.md` 改寫為該頁的 Markdown 版，三者同源。附帶修掉 `check_skill_refs.py` 在 cp950 主控台印 `≤` 會炸、讓 `run_tests.py` 在本機整體紅的問題。

**2026-09-12**（記者規則搬家＋根檔瘦身）：`.claude/rules/` 的語意是「主 session 自動載入」，但 19 份規則檔裡有 17 份只被記者 subagent 或 lint 主編**明文 Read**——它們原本無 `paths:`，等於每個 session 無條件載入 244 KB（根檔的 21 倍），而真正需要它們的角色本來就會自己讀。故 17 份移入 `.claude/reporter-rules/`（不帶 `paths:`，那裡沒有自動載入機制），`.claude/rules/` 只留主 session 用得到、由 `paths:` 觸發的三份。

同批把根檔從 155 行壓到 64 行：根目錄 `./CLAUDE.md` 的每一行都對**每個**請求課稅，逐行問「刪掉會讓 Claude 犯錯嗎」。蒐集範圍與目標讀者移入 `.claude/rules/collection-scope.md`（`paths:` 綁爬蟲目錄，由 `/wiki-lint`、`/wiki-weekly-review` 與社群 lint 規則明文 Read）；開放迴路掃描移入 `.claude/commands/weekly.md` 步驟 0（它本來就是每週指令的事，registry 的同步配對一併改指該檔）；wiki 連結語法與絕對限制刪除（`wiki/CLAUDE.md` 碰 wiki 檔就載，原文逐字重複）；「commit 範圍」壓成兩行並改由 `.claude/hooks/block_git_add_all.py` 這支 PreToolUse hook 強制——必須每次都發生的規則不該靠 agent 記得（2026-08-29 A 那次違規者不是不知道規則，是沒想到自己正在違反它）。

**2026-08-29 A**（commit 範圍：只 add 指名路徑）：本條原本只寫在 .claude/commands/news-pipeline-steps.md（2026-09-13 已拆成四個 pipeline skill）「絕不要在補跑流程裡用 `git add -A`」，射程只到補跑流程；臨時修復工作不在射程內，於是當天出事：一個訊息為「fix: 目標日期取自耐久的 gathered_archive」的 commit，掃走了同時間另一份工作中的 `wiki/entities/pricing.md`（+43）、`wiki/topics/model-comparison.md`（+30）、`code-quality-decline.md`、`log.md`（+39）。兩層傷害：(a) commit 了半成品——那批 wiki 改動尚未修完錨點、規則也還沒移到 lint 檔；(b) 殺掉可追溯性——本專案的品質系統建立在「為什麼加這條」查得到（`log.md` Query 條目、`[加入: YYYY-MM-DD]` 標記、條文裡的「教訓來自 X 月 Y 日」），而這些考古全靠 `git log` / `git blame`。訊息錯置的 commit 讓那條路斷掉，且事後補不回來。

**2026-08-29 B**（開放迴路掃描為何印三個數字、失敗為何不得當 0）：`scripts/open_loops.py` 初版只印一個總數 229，其中 195 由舊語法盲區＋逾期懸置主導——其餘四類全部歸零，總數也只掉到 34，那不是彙整，是「盲區筆數＋雜訊」。同時 feature-radar 那一類初版用全文 `count("⏳")`，把跨層重複與圖例都算進去，實測 23 對真實 13（高報 77%），且未逾 90 天的觀望根本不算積壓。因此輸出拆成「需收尾／已跳票／存量遷移」三個數字，各答不同問題。另外懸置類掃描壞掉會拋 `PendingScanUnavailable`，此時標題印「數量未知」、總計標下界 `≥`、exit code 非 0——一支專門防低報的腳本，自己靜默回 0 就是得了它要治的病。

已知取捨：帶 `paths:` 的規則在 context compaction 後會消失，要等再次讀到匹配檔案才回來（本庫 `wiki/topics/coding-workflow-guide.md`「東西該放哪一層」表有記）。三份 `.claude/rules/` 規則檔都受影響，實務上再讀一次對應檔即恢復，不是 bug。

## 2026-09-15：collection-scope.md 蒐集範圍加「出貨前訊號」

Claude Code 程式本體裡先出現、未公告的 `CLAUDE_CODE_*` 旗標（每版至多 1 則）。理由與探針數據見 `docs/rules-changelog/wiki-ingest-features.md` 同日條目。判準句不變：只收會幫工程師更了解生態的；旗標名字本身不是承諾，故只進實驗功能頁第一階。

## 2026-09-17：查詢第 2 路的同義詞表改為查詢改寫

動到根目錄 `./CLAUDE.md` Query 條、`wiki/CLAUDE.md`「搜尋策略」第 2 路、`.claude/skills/wiki-query/`。2026-09-14 上線的同義詞表（data 目錄下的 search_aliases.json，8 組 70 詞，人工登記）三天後由使用者裁定拿掉：「我不想多維護 table」。判斷依據是全庫只有 `scripts/wiki_search.py` 讀它，而跑這支腳本的永遠是 Claude session——語意它本來就懂，靜態詞表只是多一份沒人看守、會靜默過期的資料。改法：session 先把問句改寫成二到四種說法，連同原句當參數傳入；腳本每種說法各跑一次 BM25，分數除以該說法最高分後跨說法加總。

改前改後拿真實 wiki 對照三題（多 agent 視覺化、省 token 費用、長跑 agent 忘事）。第一版融合取「各說法最好的那一次」，結果 `topics/community-pattern-trends` 與 `topics/enterprise-cost-management` 兩個正解掉出前八——只在一種說法裡第一名的頁把名額佔滿；改成加總後回來。同一輪對照還抓到一個被詞表掩蓋的舊問題：虛字表含「用」，查詢端剔除任何含虛字的 bigram，於是「費用」「用量」整個消失，「怎麼省 token 費用」只剩 `token` 一個詞；舊版靠詞表對原句做子字串比對繞過了這件事。修法是「用」只在落單時當虛字。設計取捨與剩餘缺口見 `docs/wiki-ingest-query-design.md` 第 5 節。

## 2026-10-04：dev-done「第 1、2 條有 hook 兜底」照實改寫

查 `.claude/hooks/` 與 settings：第 1 條有 Stop hook 擋收工；第 2 條只有管 commit 形狀的 hook（`block_git_add_all`、`block_foreign_stage`）加 SessionStart 提醒，沒有任何 hook 擋「沒 commit 就收工」。措辭照實寫，並要求收工前自己 `git status`。

## 2026-10-04：news-console mod 的工作樹記帳改一檔一把 key

/weekly 收尾時 commit 守門連續誤擋本 session 自己的檔。查 `$.store` 實證兩個根因：(1) 記帳是整份 `touched:<sid>` 陣列 get→add→set，五位記者並行 Edit（共用同一個 sessionId）互相覆蓋，本 session 改過的檔從帳上消失；(2) 另一個 session 的 Bash 前後髒檔比對，會把那段時間裡別人改髒的檔記成自己的（人物頁 session 的帳上記了約 100 個本 session 的檔）。(1) 才是誤擋的觸發條件——只要真正的作者也有記錄，`foreignHits` 就會略過。修法：一檔一把 `p:<sid>:<path>`、只 set 不讀，舊陣列照讀，死 session 的 key 開場清掉；回歸測試在舊程式碼上 3 紅、新程式碼全綠。(2) 是 Bash 推斷歸屬的本質限制，留著：它只會多記、不會讓真作者漏記。

## 2026-10-11：規則檔 paths 排除記者讀的檔

量測記者子代理的 context：讀 `.claude/` 下任何 `.md`（角色檔、`.claude/reporter-rules/`）都會被路徑規則自動塞進 `claude-md-edit.md`（6.7 KB）與 `dev-done.md`（2.3 KB），每次派工約 5 千 token，而記者永遠不改規則也不開發。改法：`claude-md-edit.md` 的 `.claude/**/*.md` 改列舉 `rules/`、`skills/`、`commands/`；`dev-done.md` 的 `.claude/**` 改列舉 `rules/`、`skills/`、`commands/`、`hooks/`、`mods/` 與 `settings.json`、`review-registry.json`。兩者都刻意不含 `agents/`、`reporter-rules/`，改那兩處的人照 `claude-md-edit.md` 正文明文 Read。`.claude/hooks/` 沒有 `.md`，列進 `claude-md-edit.md` 會讓 `test_rules_frontmatter` 的零匹配檢查紅，故不列。

## 2026-10-20（目標讀者兩句改寫）

使用者改寫 `.claude/rules/collection-scope.md` 檔首兩類讀者：Claude Code 重度使用者由「有什麼壞了、值不值得升版」改為「有什麼新功能、值不值得用」（收錄重心從故障追蹤移向功能評估）；AI 系統開發者加「最近在討論什麼」（社群討論本身也是收錄理由）。根目錄 `./CLAUDE.md`、`README.md`、`web_reader/index.html` 關於頁同句同步。

## 2026-10-20（蒐集範圍「社群實測」列順序）

`.claude/rules/collection-scope.md` 社群實測列由「Bug 回報與替代方案」領頭改為「正在討論的新功能與替代方案」在前、Bug 回報在後，與同日讀者定義改寫一致。網站同步：關於頁、雷達卡片描述、今日聚焦導流鈕改問「有什麼新功能值得用」。

## 2026-10-23（目標讀者改寫的語意層清查）

10-20 兩輪只對齊關鍵字（升版／壞了）。本日派一個 Sonnet Explore agent 讀 `.claude/` 規則、skill、agent、網站文案共 90 檔，找不含關鍵字但仍把讀者框成「踩雷與升版」的句子，得 10 處，使用者裁決全改：devpractice 收錄判準、news-digest 所以呢三問、週報頭條／討論綜述／專文標籤／下週看什麼、features ⭐ 排序與階梯表讀者身分，以及設計套件 `claude-news-llm-wiki-design/ui_kits/web_reader/about.html` 的受眾文案（與正式站關於頁同步）。各處細節見對應沿革檔同日段。`docs/page-audits/` 與 `docs/local/` 的「該不該升版」是當時波次名稱，保留。

## 2026-10-25（lint 待裁示改主編自決：6e 佇列、5o 厚頁；派工路徑並存說明）

使用者第四次指出待裁示清單裡多數不需要她（「為什麼需要我決定你不能自己決定嗎」）。根因是條文本身把決定權寫給使用者：`wiki-lint-rules-health` 6e 發現窗積壓「回報使用者擇一」、`docs/cloud-runbooks/weekly-lint.md` 5o「待拆頁只進待使用者確認區」，雲端 lint 照條文堆進待裁示。改為主編判定附理由（6e 三擇一含「不動」）、記者本輪交代切法（5o 判拆者進頁面健檢總帳）。另 `.claude/skills/wiki-ingest/references/classification.md` 補一句：已註冊記者型別留給本機一次性手動派工，與 2026-08-15 general-purpose 唯一正典並存，6f 不再列待裁示。

## 2026-10-25（規則檔不再把決定丟給使用者）

使用者第五次指出待裁示多半不需要她，並要求「把這個要問使用者的規則刪掉」。`.claude/`、`docs/cloud-runbooks/`、`wiki/CLAUDE.md` 裡「回報使用者／經使用者確認／列待裁示／停下來問」的條文全數改為主編判定並執行、理由寫進 `wiki/log.md`（頁面健檢寫 `docs/page-audits/ledger.md`），回報只寫做了什麼：涵蓋 page-audit-review 裁決節奏、`/wiki-weekly-review` 步驟 3 可選項閘、月度蒸餾、規則矛盾與遵守率、密度蒸餾、來源觀察名單、題庫增刪、選材指引修正、語意分岔／死案、拆頁切法。完成摘要與 lint 紀錄的「待使用者裁示」改為「主編判定／本機承接／需使用者端設定」三行，registry 兩組 sync_pair 同步換字串。保留兩類例外：只有使用者能做的設定（雲端網路白名單、GitHub／帳號權限、憑證、付費）列「需使用者端設定」；雲端無人值守的既有安全邊界（6a／6c／6h／6j 不改規則檔、不動頁面結構、不改腳本與測試、lint 不改管線程式）原樣保留，只把後半「回報使用者」改成記「本機承接」或 `docs/workaround-register.md`，由下次本機 session 的主編照判定執行。

## 2026-11-14（check_rules 檢查 6：信箱只比對使用者本人）

`.claude/review-registry.json` 的 `personal_paths` 原用 `[A-Za-z0-9._-]+@gmail\.com` 擋信箱，11-09 抓料夾帶一則 HN 募資帖裡第三方的 gmail，`src/gathered_archive/`、ingest 包與分類帳本全被判外洩；雲端主編在 `wiki/log.md` 引述了這個信箱，log 是 append-only，於是此後每輪都紅，11-09 起雲端 web build 連續被擋（網站停更）。雲端曾想把抓料檔加進 `exclude_globs`，被安全分類器判為削弱防護而拒絕，改留待使用者裁示。根因是規則比對「任何 gmail」而非「使用者自己的帳號」：改為 registry 存使用者信箱的 sha256（`own_email_sha256`，不放明文），檔內任一信箱雜湊相符才算外洩——第三方信箱放行，使用者信箱換成任何網域也抓得到；路徑類 pattern 不動、`exclude_globs` 不加。回歸測試 `src/tests/test_check_rules_personal_paths.py::TestOwnEmailOnly`。

## 2026-11-18（check_rules 檢查 6：`/home/` pattern 排除純數字 URL 路徑段）

11-18 抓料裡一則 Business Wire 新聞連結（`.../news/home/20261118974464/en/...`）的網址路徑慣例剛好撞上 `/home/[A-Za-z0-9_-]+/` pattern，`src/gathered_items.json` 與 `src/gathered_archive/` 當日歸檔（2026-11-18.json，已依 14 天保留輪替移除）被判外洩，與 11-09 的 gmail 事故同一類根因：規則比對「任何看起來像 `/home/X/` 的字串」而非「真的是本機使用者家目錄」。此次**不**重蹈「把抓料檔整份加進 `exclude_globs`」——那條路已在 11-09 被判定削弱防護而駁回，對路徑類 pattern 同樣適用：抓料檔之後仍可能夾帶真實洩漏，整份排除等於拔掉這道閘。改為收斂 pattern 本身：真實 Unix 使用者名稱幾乎不會是純數字，而這類新聞連結的路徑 ID 幾乎都是純數字，於是把 `/home/[A-Za-z0-9_-]+/` 改成 `/home/(?=[A-Za-z0-9_-]*[A-Za-z])[A-Za-z0-9_-]+/`——要求片段至少含一個字母才算命中，真實洩漏（`/home/someone/`、`/home/ubuntu/`）照樣抓得到，純數字的 URL 路徑段不再誤判。`exclude_globs` 不加。回歸測試 `src/tests/test_check_rules_personal_paths.py::TestHomePatternExcludesNumericUrlIds`。

## 2026-12-16（official_docs_watch：發行紀錄條目標題不受 5 條名額限制）

使用者問「buddy 不是又回來了，為什麼沒收到更新」。Help Center release notes 12-15 的「/buddy is back」抓料有偵測到，但摘要只列字母序前 5 段，全是分類標籤，條目標題落在「另有 23 段未列」；日報同日還報請願「官方尚未回應」。`_diff_summary` 改為以日期開頭的段落排最前、新增方向另給 20 條名額。同頁同日被截掉的另外四條一併補登 `wiki/feature-radar.md`。詳見 `wiki/log.md` 同日 Query 條目。

## 2026-12-17（全規則冗餘審查後，先修互相矛盾與斷鏈）

使用者要求整體審查規則有無冗餘；六位審查員平行讀完全部規則，回報 70 處冗餘、27 處互相矛盾、11 處斷鏈。使用者裁定先修矛盾與過期的設計說明，冗餘之後再說。逐條對原文後改了 30 多處，重點：

- 設計 skill 的 README 還在描述已退役的深色／紫色系統（漸層、8–12px 圓角、陰影），與 `.claude/rules/web-reader-design.md` 相反，且指向不存在的 `fonts/`、`assets/`、`source/`。整份改寫成指路，13.8KB 縮到約 3KB。
- 日報 🔧 區塊沒內容時，`selection.md` 說省略、`format.md` 與 `check_digest_layout.py` 要求照寫；改成照寫 `> 本日無官方發布。`
- 社群線月度蒸餾 `.claude/reporter-rules/community/weekly.md` 寫「轉呈使用者確認後才執行」，通用契約是主編核過直接執行；改成後者。
- 數字與名稱跟不上現況：patterns 七個子頁→八個、八個積木→九個、週報凍結例外兩個→三個、lint 四段→五段、`/review-commands` 寫死 6 項檢查（實際 7 項，改為以腳本輸出為準）、模型頁「現行世代」寫死 Fable 5.1 與 Opus 5。
- 指到搬走的節：`check_cell_limits.py`、`inquiry_bank.py`、`check_feature_radar.py` 的提示文字；`build_web.py` 行號；已不存在的 React 備份檔；已廢除的 `[加入:]` 版本戳。
- `claude-md-edit.md` 自己對「沿革指路句」前後矛盾，統一成「至多留一句『沿革檔 日期』指路」。
- 完成摘要的區塊名：`reader-digest` 還寫「📋 待使用者裁示」，現行只有「📋 需使用者端設定」；WARN 改交主編當輪處理。

審查員回報但查證後沒改的：`.claude/reporter-rules/safety-policy/daily.md` 的「三樣」與 pages.md 的「五樣」不矛盾（五樣＝callout＋未歸類＋其餘三樣）；社群滿載讓位、功能熱度降溫由誰做兩條屬措辭差異；頁面長度 200／500／600 行三個門檻對應三個不同動作，留待使用者裁定要不要併。

## 2026-12-17（冗餘精簡：70 處審查發現的後續）

同日矛盾修完後，使用者裁定冗餘也一併處理。分六區逐條對原文後精簡，45 個檔、淨刪約 9,000 字；做法是上層留完整版、下層改一句指路，被腳本、測試或 `.claude/review-registry.json` 依賴的字句不動。70 處中實作約 52 處。

沒做的與原因：
- 被 registry 同步配對看守的三處（`log-format.md` 與 `sweeps.md` 的回報行、`classification.md` 與 `dispatch.md` 的派工方式、`classification.md` 的回報九欄）：要先放寬配對才能刪，留待另案。
- 改成指路後反而變長、或兩邊其實各有對方沒有的內容：四個 wiki skill 的「邊界」節、安全政策兩張現況表的共通條款、四線 daily 的「領域欄歸屬」句、週報編輯守則、`.claude/reporter-rules/market/daily.md` 回報骨架。
- `collection-scope.md` 被判重述根規則，查證後它才是被指路的本家，不動。
- 週報統計腳本（weekly_stats，從未建置）「後續規劃」是未做的計畫，不是過期規則，留給使用者決定。

從規則正文移除、在此留底的沿革：
- `shared-when.md` 大型頁面讀取策略：2026-10 拆頁前 `claude-code.md` 實測 86K token（「已知問題」節 41K）、2026-11 `claude-code-known-issues.md` 138K，以及寫死的大頁清單（改為現場用 `ls -S` 查）。
- `daily-contracts.md`「表格放結論」：2026-08-27 可讀性掃描發現政策／商業／功能頁多表同病，自模型線 G/H 條提升為全站通用。
- `web-reader-design.md`：`.search-modal` 陰影 2026-05-15 寫入、2026-09-20 移除；entity 清單 2026-07-04 改表格列；週報判準移除時刪掉的三個 CSS class 與 `weeklyCriterionText()`。
- `news-pipeline` Phase C：2026-09-24 起改由本 session 執行，原因是派 agent 讀測試輸出實測 162k token，安靜模式後本 session 約 10k。
- `selection.md` 選材門檻：檔尾附錄經冷讀者實測「存活率 0/9」後廢除。
- `sweeps.md` 5c 清零制：2026-09-20 使用者裁示取消配額（原 Lane A 10／B 8，清完要 92 天、超過 30 天複查窗）；當日六記者一輪清掉 109 筆。
- `.claude/reporter-rules/community/weekly.md` tools 策展：2026-09-02 兩層併為單一決策表；2026-09-22 實測 6 處違規、第 15 波一次清掉 43 列（152→113）、Harness 與 Omar 由 ✅ 降 ⚡；2026-09-23 使用者裁決榜不再抄決策表；⚡ 過去無移出條件，80 列裡 74 列停在 2026-04／05。
- `.claude/reporter-rules/community/pages.md`、`.claude/reporter-rules/models/pages.md`、`.claude/reporter-rules/commercial/pages.md`、`.claude/reporter-rules/market/weekly.md`：已執行完的封存與重判進度（2026-05～07 各月封存、opus-5 archive 建頁、公開版 S-1 於 2026-10-26 觸發並於 2026-11-02 重判 IPO 五格、計費切割風波 2026-11-02 死案歸檔、2026-09-12 回顧表改版的舊列處理）。
- `wiki-reporter-features.md`：「近期單輪平均 14 次 Edit」。

## 2026-12-18（審查剩餘事項定案）

使用者授權主編自行決定剩下的三項，決定如下：

- **三處有同步配對看守的重複，保留不刪。** 派工方式與回報九欄同時寫在 `classification.md` 與 `dispatch.md`，是因為兩份都會被直接抄進派工 prompt，配對的用途就是防其中一份漂移；刪掉一份等於拆掉 2026-08-15 那次事故後加的防線。`log-format.md` 與 `sweeps.md` 的回報行也保留，但配對原本只比對標籤，12-17 才發現 5i、5l 兩行內容已漂移，所以把這兩行的特徵字串加進配對。
- **週報統計腳本（weekly_stats，從未建置） 的第二期計畫取消。** 它要自動算的是「管線型數字」（收錄則數、來源數），而現行規則已明文不收本刊的產製指標，計畫的對象不存在了。SKILL.md「後續」節、`forecast.md` 的指路與 registry 的白名單一併移除。
- **頁面長度門檻由三個併成兩個。** 3f 入口層健檢的 500 行改成 600 行，與 `page-lifecycle.md`「頁面過長」和 `check_page_thickness.py` 同一口徑（兩者做的第一步本來就都是檢查入口層）；3e 的 200 行是不需動作的警示，維持不變。

## 2026-12-22（規則瘦身）

根目錄規則檔 `./CLAUDE.md` 未動（四千字、無重複）。其餘小幅精簡，行為規定未刪：

- `.claude/rules/collection-scope.md`：存量盤點每日上限 2026-09-25 由 2 調為 3、同日加 `skills in:name` scope；「同一事件的媒體覆述」的起因是 2026-09-11 媒體區 8 條裡 7 條是同一份威脅情報報告的覆述。「目標讀者」三句原樣保留。
- `.claude/rules/dev-done.md`：tree-claims 的起因是 2026-09-13 有 session 指名 `wiki/` 掃走另一個 session 的半成品。
- `.claude/rules/web-reader-design.md`：陰影放寬提案（2026-07-26 美感 review，三處抬升容器）使用者裁決維持禁用，條文改指 `scripts/check_css_overrides.py`；`.tab-row`／`.entity-card` 是舊範例殘留的不存在類名；週報判準欄的查證探針格式（W41 起 `<!-- 查證：… -->`，舊期 `｜查證：…`）與使用者原話「那感覺不是給人看的」。
- `.claude/commands/pipeline-change-check.md`、`.claude/commands/review-commands.md`、`.claude/commands/wiki-backfill.md`：合併重複說明。
- `.claude/skills/claude-news-llm-wiki-design/SKILL.md`：2026-07-26 更正 quick-ref（舊版描述改版前的深色紫色系統）的註記移出。
