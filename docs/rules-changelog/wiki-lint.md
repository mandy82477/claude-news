# .claude/skills/wiki-lint/SKILL.md 沿革（教訓存檔）

本檔是 `.claude/skills/wiki-lint/SKILL.md`（含 `wiki-lint-reporters`／`-sweeps`／`-rules-health`／`-reader-acceptance` 四個子 skill）的歷史敘事，不是待執行規則；條文處的「沿革檔 YYYY-MM-DD[ 字母]」皆指本檔對應段。考古鏈：`[加入: 日期]` → 本檔 → `wiki/log.md` 同日 Query 條目。

本檔是**歷史敘事，不是待執行規則**——條文已在上方，執行時不必讀本檔。存放於此的原因：條文本身已能獨立執行，敘事只在有人想問「為什麼有這條」時才需要。考古鏈為 `[加入: 日期]` → 本檔 → `wiki/log.md` 同日 Query 條目。

**2026-12-13**（週更 lint 自己觸發死鏈掃描，不再靠緩衝）：2026-12-11 的 `weekly-linkcheck` 排程班延遲 +17.2 小時，12-12 03:30 UTC 才落地；lint 03:00 開工，讀到 12-04 的報告，事後補標 9 條。緩衝由 7、13 調到 16.7 小時，每次都被下一個延遲紀錄穿透，與每日抓料同一個根因（見 `news-pipeline-steps.md` 2026-12-13）。8 天的新鮮度門檻也攔不住：上週報告剛好 7–8 天。做法：runbook 加「開工」一步跑 `scripts/ensure_linkcheck.py`，觸發與等待的本體由 `ensure_gathered.py` 抽到 `scripts/dispatch_and_wait.py` 共用；workflow 加 gate，本週報告已存在就略過。兩處與每日線不同：（1）全量掃描 10～12 月為 8.7、10.5、13.3 分鐘，超過 Bash 單次 10 分鐘上限，所以等到上限回 exit 2、再執行一次接著等；（2）全量或分層改看該週的週五而不是執行當天，否則週五 7 號、週六 8 號才跑的月份（如 2027-05）整月沒有全量。「緩衝大於實測變異」的測試換成驗觸發、gate 與週界一致。雲端 routine 設定沒有改。

**2026-11-14**（6a 規則矛盾）：`.claude/skills/wiki-lint-sweeps/SKILL.md` 邊界節同時要求「明寫 `run_in_background: false`」與「背景派出就得等完成通知」，而 Agent 工具 2.1.288 起已無該參數、子 agent 一律背景，`guard_roles.py` 實際只擋明寫 `true`；`.claude/skills/wiki-ingest/SKILL.md` 步驟 3 早已是新寫法。改成指向步驟 3 的單一說法，不再在兩處各寫一份。

**2026-10-11**（5c 派工的 web 授權標記）：`guard_roles.py` H7（2026-10-03 落地）無條件擋記者的 WebFetch／WebSearch，而 5c 自 2026-09-20 起是「六記者並行清零、唯一授權記者查外部來源」——兩條規則各自正確、合起來互斥。10-10 雲端 lint 六記者全被擋，58 筆只清 25；10-11 `/weekly` 補跑同樣卡住，逾期從 33 漲到 35。根因在 hook 的判定只看身分、看不到派工目的。修法：派工 prompt 帶一行 `【5c 查證授權】` 才放行，hook 讀的是派工 prompt（子 agent transcript 第一則 user 訊息），記者不能再委派、也寫不進自己的派工 prompt，所以授權只能來自派工者。同步改掉兩處與 09-20 裁示不一致的舊字（sweeps SKILL 表的「主編親查」、shared.md 的「主編層工作」）。

**2026-08-09**（渲染層驗收）：資料層檢查全綠、網站上 18 條 wikilink 死掉，因為壞的是 renderer 不是資料。

**2026-08-20 A**（5c 結案回掃）：`entities/pricing` 於 08-08 拿到 Opus 5 定價的官方逐字確認，但先前一次 lint 曾以 pricing 當時的保守措辭為準，把 `topics/model-comparison` 五處「官方確認」下修為「推算值」。上修時沒回掃，`model-comparison` 與 `overview`（當前局勢表）掛著「非官方逐字確認」12 天，直到使用者為了別的事要求補價格表才被發現——而 overview 那句是**現況型宣稱**，讀者看到的就是錯的。探針欄本來就是為了讓機器找得到這筆懸置而存在，回掃只是把同一組字串再用一次，不需要新機制。

**2026-08-20 B**（死鏈分三桶）：首次全量掃描 795 條，舊分類判出 58 條「死鏈」——實際只有 5 條是真的 404。其餘 15 條 401 全來自 Reuters／Barron's／WSJ（付費牆，內容還在），38 條逾時裡包含 `www.anthropic.com` 自己逾時 3 次。**若照舊規格派工，會把 53 個活著的來源標成失效**——正是雲端 egress 守衛當初要防的頁面污染，只是從另一扇門進來。

**2026-08-20 C**（死鏈改讀檔）：這步是純 HTTP、不需要 LLM，卻因為雲端 egress 封鎖被標成「只能本機執行」，於是自 2026-07 起一次都沒真正跑過（08-01 留待辦 → 08-08「非本月首次，跳過」→ 08-15 再跳過）。改由 GitHub Actions 執行正是 2026-07-10 分裂架構的原句：不需 LLM 的網路工作歸 Actions。順帶修掉「僅每月第一次 lint 執行」這個觸發器——它會被雲端那次用掉，之後整月都跳過。

**2026-08-28 A**（lint 回報格式缺「轉知處置」欄）：`.claude/reporter-rules/shared.md` 的回報契約要求記者每次都回報轉知處置，而 lint 派工訊息確實會附上轉知待接手清單（見步驟 2）——但 lint 專用回報格式原本沒有這一欄，記者的處置無處可寫、主編也無從核對，帳本結不了案。兩份規則對同一行為給出不同格式，本身就是 6a 該抓的矛盾型態。

**2026-08-28 B**（收報核對加行為層）：形狀檢查幾乎不可能觸發退回——近 6 週 lint 皆 6/6 一次過、月度蒸餾自述「退回 0 次」。**連續滿分與蒸餾無料是同一枚硬幣**：改進迴路的訊號源被自己的檢查強度餓死。歷史上記者品質退化（全覽表漏列、最後新聞更新填錯）全部是使用者事後撞見的，沒有一次是收報核對抓到的。抽 1 項的成本是一次 `git diff`，而它是這個迴路唯一的真實訊號來源。

**2026-08-28 C**（懸置語法 WARN 無人讀）：這些 WARN 專為「條件反轉未清理」而設計（腳本第 8 號檢查），但流程原本沒有任何步驟讀它——訊號產出了、消費端沒寫，偵測器形同虛設。

**2026-08-28 D**（6a／6d 不掃自己）：lint 專用回報格式曾與 `wiki-reporter-shared.md` 的回報契約長期分裂（前者缺「轉知處置」欄），正是 6a 該抓的矛盾型態——但 6a 原本不掃自己，所以抓不到。6d 亦然：`wiki-ingest.md` 沒有後綴，接不到 `wiki-ingest-*.md` 這個 glob；本檔則單純沒被列入，但本檔有 **35 條** `[加入:]` 條款——全庫最多——等於「規則最密集的檔案，它的規則從不被審查是否過期」。**檢查者把自己排除在檢查範圍外，是這類缺陷的共同形狀。**

**2026-08-28 E**（待裁示標擱置週數）：這些事項只寫進 `wiki/log.md`，而**使用者不讀該檔**——出口是 `/weekly` 步驟 0 的呈報。擱置週數是那份呈報的排序依據；沒有它，六週前提過的候選與本週新提的長得一模一樣，於是每週重抄、每週被忽略（實例：某建頁候選連續第 6 週被提出）。

**2026-08-29 A**（5c 佇列分流）：改版前是單一額度 5 筆、排序「訊欄優先」，結果**有訊的筆數佔滿全部額度**——便宜的工作吃光了昂貴查證的配額，真正需要 WebFetch 的那批永遠排不進來（實測：前 5 名全是有訊筆，Lane B 的 43 筆零曝光）。

**2026-08-29 B**（Lane A 第四列）：這一列是分流改版時補的：當時只改了步驟 1 的佇列輸出，步驟 2／3 沒跟上，於是 Lane A 的三個既有出口**一個都合法用不上**——review 走一遍 5c 才發現。教訓與 `REVIEW-PRINCIPLES.md` 第 20 條同型：功能堆完不算完，要以使用者身分把流程走一遍。

**2026-09-02**（發現窗產消對帳）：C 窗上線 5 天悄悄積 154 個未報導候選（archify 43k★ 排第 20、約 10 天才輪到），佇列長度只寫在 logger.info、無消費端——與 pending 佇列 19 天 0→51 同病。

**2026-09-04**（6h 規則密度）：首次量測 30 檔 4,585 行、235 個 `[加入:]` 標記、95 行教訓敘事；`wiki-lint.md` 自己 567 行 50 標記——檢查者最肥，同「檢查者把自己排除在檢查範圍外」形狀。密度沒有消費端，就跟 wiki 蒸餾上線前的 patterns 頁一樣單向增長。同日使用者裁決「全清」，五個候選檔一次減肥（本檔即該次產物）。

## 2026-09-13（command → skill 搬家與去重）

原 `/wiki-lint` 指令檔 738 行、69 個日期標記、registry 24 組、全庫 142 處引用，是 6h 密度量測全庫最肥的一檔——「檢查者最肥」這件事本身已在 2026-09-04 記過一次，但當時只做了段落下沉，沒動結構。本次拆成總指揮＋四個子 skill（A 記者收報／B 主編掃描／C 規則健檢／D 讀者驗收／E 收尾），拆分粒度以「有自己的輸入與完成條件、失敗互不阻斷」為準。

**各步立法起因仍在本檔上方對應段**，以下只記本次搬家造成的口徑變動：

- **5a 零次觸發**：`wiki-ingest-features.md` 的 −1 熱度降溫規則指名「由主編在彙整 feature-radar 的同一段執行」，而 lint 全文零提及，自 2026-08-20 立法起零次觸發——本步是它的執行點。搬家後住 `.claude/skills/wiki-lint-sweeps/references/sweeps.md`。
- **5c 299 筆**：2026-08-08 盤點全庫累積 299 筆待查證，其中 pricing 的旗艦計費分界懸置 20 天而答案自始就在官方說明中心；記者 agent 無 web 工具，本步是唯一的消化端。
- **5g 印給空氣看**：`gen_wiki_frontmatter.py` 每次都印 signal 分布並寫進 frontmatter，但沒有任何 lint 步驟讀它——同 2026-08-28 懸置語法 WARN 無人讀、C 窗佇列只寫在 `logger.info` 的同型死法。
- **6i 連續滿分**：「連續滿分與抓不到問題是同一枚硬幣」原本只是一句話，6i 讓它變成動作（`lint_health.py mutate`／`hits report`）。
- **月度判斷法統一為 metrics.md 口徑 `[改版: 2026-09-13]`**：lint 端原本判「`wiki/log.md` 本月尚無 `Lint` 記錄」（判執行記錄），`/wiki-weekly-review` 判「`wiki/metrics.md` 本月無數值」（判產出物）並明寫前者踩過的坑——同一個月裡兩套口徑可以給出相反答案（lint 跑了但月度項整段跳過時，log 有記錄而 metrics 沒數值）。本次統一為 metrics.md 的「採用驗證率」欄，總指揮開一節「月度判斷法」，A 段月度蒸餾與 C 段 6g 指標二／6j 共用。
- **跨檔重複收斂**：六記者派工表與角色前導的家收斂到 `.claude/skills/wiki-ingest/references/dispatch.md`（lint 端只留 lint 專屬段）；雲端 egress 探測樣板 5b／5c／5m 三抄合一；步驟 10 的 gate 修復迴圈、push 重試改指 `.claude/skills/web-publish/SKILL.md` Step 4／Step 5（commit 路徑與訊息保留在本地）；`news/` 唯讀／`log.md` only append／繁中三條改指 `wiki/CLAUDE.md`「🚫 絕對限制」。
- **機械檢查射程**：`bare_references`／`path_existence`／`coupling_hints` 的掃描 glob 補上 `.claude/skills/**/*.md`——前三批搬出去的 skill 檔原本全在射程外，等於搬一次就少一層看守。

## 2026-10-04（10-03 對抗輪 6j-C 只回報項目全數處置）

- **log-format**：模板缺 5d/5e/5f/5n 四行、5c 停在已廢除的額度制、「成長迴路」錯放 C 段——B 段驗證閘因此每輪宣告做不到的條件。補齊四行、5c 改清零制格式（含 🎯、📈 與舊語法盲區），月度蒸餾移成 A 段獨立一行；sweeps.md 補 5e、5f 回報格式並統一標籤，兩檔逐行對應。
- **6j 口徑**：「逐項修」與「只回報」在四處有三種答案。統一為：wiki 事實缺陷兩種環境都當場修；規則檔缺陷本機經使用者確認後修並複審，雲端只回報、且必須附 reviewer 的修訂文字原文——起因是 10-03 的 8 項 🔴 修訂文字只留摘要，本機承接時得重寫。月度判斷改讀 `wiki/metrics.md` 產出物，不讀 log 執行記錄。
- **C 段自我掃描**：原只含五個 SKILL.md，10-03 的 8 個 🔴 有 3 個住在 references；五個 references 逐一列名納入。
- **egress 探測**：探測表漏 5e，補上；新增「探測通了但 repo 未授權」分支（10-03 雲端 5m／5n 就是 GitHub MCP 只授權本 repo、`gh` token 失效），寫「repo 授權不足，跳過，留待本機 `/weekly`」，不擴權，本機用 `gh` 承接。
- **3g 舊語法回填配額**：舊語法盲區 33→41 筆只增不減（5c 查證散文持續寫出舊字樣）。每輪派工前跑 `--queue` 算配額，至少回填 15 筆、前三頁優先，收報後重跑驗收——取 15 不取 10：上週 5c 就新增約 8 筆，10 筆淨減僅約 2 筆／週。原條文叫 5c 在 3g 派工時指定，但 3g（A 段）排在 5c（B 段）之前，時序做不到，一併改正。
- **7b 題庫下限**：自檢門檻 `<7` 落後實際 8 題，改 8 並加少一題即紅的測試。
- **6k 缺口偵測**：`wiki_graph.py gaps` 把 `page_role: redirect` 轉址殘頁列進候選，每週重現（改前 top50 有 chris-olah × jensen-huang）。gap_pairs 排除轉址頁並補測試，改後 0 對。

## 2026-10-18（10-17 雲端 lint 6f 三處條文與實況不同步）

- **`.claude/skills/wiki-lint-sweeps/SKILL.md` 邊界「派工一律 foreground」**：10-17 雲端 5c／5f／5k 六次派工皆為背景，條文卻說一律前景。查 `guard_roles.py`：只擋記者派工**明寫** `run_in_background: true`，欄位省略時 Agent 工具預設背景、hook 放行（2026-10-03 fail-open 決定）。條文改寫成與 hook 一致的動作句：明寫 `false`，省略即背景且要等完成通知收齊。
- **`.claude/skills/wiki-lint-sweeps/references/sweeps.md` 檔頭「5a–5n」**：09-19 加 5o 時漏改，改「5a–5o」。
- **`docs/cloud-runbooks/weekly-lint.md` 步驟表 5o 列在 5n 前**：與 SKILL.md 十五步表順序相反，兩列對調。

## 2026-10-18（lint 待裁示區瘦身：規則有預設值的事不再問使用者）

使用者問「以後 lint 可以自己修嗎，為什麼需要我決定」。回看 10-17 的 14 條待裁示，只有雲端 repo 授權是真的要人決定；其餘是條文寫「只回報／向使用者確認」留下的早期保險。現有閘、測試、append-only log 已足以回溯，保險的成本（每週一張沒人讀的清單）高於它防的風險。改法：

- **6d 規則年齡**：逾閾值的節當場修訂或刪，節數只進 log。
- **6f 跨檔語意矛盾**：看機械證據（hook、腳本、實跑）定哪側對，直接改另一側；無機械證據才問。邊界清單的「向使用者確認」拿掉 6d、6f。
- **5k 滿載讓位、5o 厚頁拆頁**：照讓位序與 verify 流程直接做；拆頁一輪至多 2 頁、拆錯一週內併回。`page-lifecycle.md` 的蒸餾「經使用者確認才執行」、併回「需使用者裁決」、verify 階段 1「使用者裁決」三處同步改為當輪執行。
- **5d**：連續 3 週 B=0 自動降頻、B>0 自動恢復。
- **3h 蒸餾**：記者提案、主編核例外後當輪派回執行；log 行改記「已執行／例外擋下」。
- **入口層月份分組**：先 grep 日期錨點入邊，有就同批改連結，不以「可能破壞錨點」擱置。
- **log 待裁示區**只收權限／環境設定與無預設值的純取捨。
- 社群線（主線 tag 分母、趨勢 >12 節點）與投資線（例題前提被推翻）各補一句預設值，見 `docs/rules-changelog/reporter-community.md`、`docs/rules-changelog/reporter-market.md` 同日段。

## 2026-10-18（雲端 5m／5n 的 repo 讀取權限：加 source、指令改 REST）

10-03、10-17 兩輪雲端 lint 的 5m／5n 都寫「repo 授權不足，跳過」。探針（`docs/cloud-runbooks/probe-github-access-2026-10-18.md`）證實：雲端 session 讀得到哪些 repo 由 routine 的 `sources` 決定，加 `anthropics/claude-code`（sparse checkout CHANGELOG.md）後 GitHub MCP 與 `gh api` 皆可讀；真正擋的是 `gh issue view` 走 GraphQL，雲端環境一律 403，與授權無關；`gh auth status` 報 GH_TOKEN 失效是誤報。處置：`weekly-wiki-lint-cloud` 加第二個 source（鏡像 JSON 同步）；`.claude/skills/wiki-lint-sweeps/references/sweeps.md` 5m／5n 與 `.claude/reporter-rules/features/pages.md` 的指令全改 REST（`gh api repos/.../issues/<n>`、`/comments --paginate`），CHANGELOG 雲端直接讀 sparse clone；egress 節的「repo 授權不足」改為「sources 被改掉」的診斷分支，措辭保留給 registry 配對。另一教訓：`RemoteTrigger update` 的 `job_config.ccr` 是整塊覆寫，漏帶 `events` 會把 prompt 洗空，當場從鏡像 JSON 補回。

## 2026-10-20（讀者模擬題型隨目標讀者改寫）

`.claude/skills/wiki-lint-reader-acceptance/SKILL.md` 讀者模擬表：重度使用者題型由「該不該升版／壞了嗎」改「有什麼新功能／值不值得現在用」，系統開發者加「最近社群在討論什麼」。對應 `.claude/rules/collection-scope.md` 2026-10-20 的讀者定義改寫。

## 2026-11-08（中途檢查點：已完成段先落地）

2026-11-07 雲端 weekly lint（session cse_01XB7TfK4JNY94Mcy6BB1vSU）03:05 UTC 開跑，03:20 UTC 在 5c 派工中途撞帳號 5 小時用量上限（run log `rate_limit: rejected (five_hour)`）。收尾 commit＋push 只在步驟 10，前 15 分鐘做完的 A 段（含 3g 回填）與 5a 處置全部隨容器消失，repo 只剩 STARTED 一行。看門狗其實有抓到（⑥ 中途斷掉），但當天日報也缺件，推播把它縮成「另有 1 班開跑後無結果紀錄」接在「跑 /news-pipeline 補」後面，lint 斷掉被日報的救法蓋掉。

- `.claude/skills/wiki-lint/SKILL.md` 加「檢查點：已完成段先落地」：5c 開工前、C 段開工前各 commit＋push 一次 wiki 與已寫帳本，`wiki/log.md` append `### … Lint 檢查點 N（進行中）`（模板住 `.claude/skills/wiki-lint/references/log-format.md`）。只推 wiki 不 build web——Pages 部署內容與線上相同，與步驟 10 相隔一整段，不違反單一 push 防的部署搶佔。
- 雲端另寫 `[cloud weekly-wiki-lint-cloud CHECKPOINT …]` 到 `task_scheduler.log`；`scripts/daily_health_check.py` 把它當進度（不當結果），斷掉時推播說「停在檢查點 N 之後」，並點名斷掉的 routine 而非只給班數。
- `.claude/skills/weekly-local-catchup/SKILL.md` 加第 0 項：有檢查點紀錄、無同日步驟 8 紀錄＝從檢查點的「下一步」接跑。
- trigger 本體是薄殼，不需改。

**2026-11-22**（3d／3f 降為月度）：11-21 lint 的 6i `hits report` 標出 3d（已解決議題收尾）與 3f（超長頁入口層健檢）連續 10 輪零命中，主編機械複核確認世界確實乾淨（非封存 resolved topics 僅 1 頁且齊備；> 500 行頁全有頂部 callout）。依 `wiki-lint-rules-health` 6i 條文「會紅但世界乾淨 → 排入 6h 評估降頻或合併」，本機 `/weekly` 判定降頻：`.claude/skills/wiki-lint-reporters/references/dispatch.md` 兩步加註「月度：只在本月首次 lint 做」。不合併進他步，因為兩者檢查對象不同（狀態欄 vs 頁面結構），合併會讓回報欄語意變糊。

**2026-11-22**（6e 未註冊 slug 修在 registry）：11-21 lint 6e 報 `sec-edgar`／`anthropic-official` 未註冊。根因不在記者——是主編 11-15 週度回顧親手 append 歸因時臨時造的 slug。`data/source_registry.json` 新增 `editor-verification`（主編查證通道，`pipeline: false`），舊兩名列入新欄位 `slug_aliases`；`scripts/source_scorecard.py` 依此欄把舊行歸到正名（歸因帳 append-only，不改寫舊行），並補回歸測試 `test_slug_aliases_count_under_canonical_slug`。

**2026-11-22**（5g 宣告句改為「有就更新、沒有才寫」）：11-14 lint 記「10-24／10-31 回報稱已宣告，本輪 grep 不到」，疑被後續 ingest 覆寫。本機以 `git log -S "無新動態"` 追兩頁歷史：從未被移除——10-24／10-31 把宣告寫在「最新」段句尾，11-14 用別的字串搜不到、另寫一句，11-21 又寫第三句，`sonnet-5`、`haiku-5-5` 各累積成兩到三份。刪去 11-14 那份、留 11-21 版；sweeps.md 5g 加「寫前先 grep 該頁的『無新動態』，已有就只更新查核日」。

**2026-11-22**（雲端白名單裁定不改，egress 擋下的步驟固定本機做）：使用者裁定維持雲端環境預設網路白名單。`.claude/skills/wiki-lint-sweeps/references/sweeps.md` egress 探測節末句改為「只記本機承接、不記需使用者端設定」；`.claude/skills/wiki-lint/references/log-format.md`「需使用者端設定」欄移除雲端網路設定一類；`docs/workaround-register.md` 對應列移入已收斂。此前自 2026-09-19 起每週 lint 都把它列為需使用者端設定（累計 9 週），使用者 11-22 問清楚後裁定改本機。

**2026-11-29**（11-28 lint 本機承接五項）：
- `scripts/check_log_handoffs.py` 把 `### YYYY-MM-DD Lint 檢查點` 當區段邊界——之前檢查點的行被歸進前一天的 `## Ingest`，誤報「該日轉知沒帶單號」，逼得雲端主編回頭補已 commit 的檢查點行（踩到 log append-only 邊界）。補回歸測試；`.claude/skills/wiki-lint/references/log-format.md` 檢查點模板旁註明
- `scripts/lint_health.py` `hits`：月度步驟（3d、3f）只計每月首輪，非月度輪的「本週跳過」不再累進連續零命中（11 輪 → 3 輪）；6i 的命中數是「找到幾個假看守」，零＝健康，列入 `ZERO_IS_HEALTHY` 不再警示——判定不降頻（mutate 成本秒級，自身有效性由月度人工突變驗證）。補兩條回歸測試
- `.claude/skills/wiki-lint-sweeps/references/sweeps.md` 5i 補 cyber 網攻表「上限 25 列、滿載時最舊者移出」（與 `.claude/reporter-rules/safety-policy/pages.md` 第 3 條對齊）；5g 回報格式與 log-format 同批加「宣告新鮮度豁免 d」
- `.claude/review-registry.json` 5c 配對的 name 改為「兩側都必須是探測式、不得寫死雲端跳過」
- 不做：`.claude/reporter-rules/features/pages.md` 6h 規則蒸餾——該檔在另一個 session 的宣告範圍內（網站連結改版），避免撞檔，留下輪；636 組 coupling hint 維持 warn-only，不建骨架配對（逐組登記成本遠高於它防的漂移，check_rules 檢查 4 已守住已登記的 141 組）；6d 逾 60 天 192 節的刪節評估改為每輪只對最舊的 10 節問（`.claude/skills/wiki-lint-rules-health/SKILL.md` 6d 節同步改），不一次做完

## 2026-12-12：六項規則落地（雲端 lint 判定、本機改條文）

- **5i 改名**「安全政策兩頁結論表退場複查」→「安全與政策四表結論退場複查」：步驟實際管四張表，舊名只剩兩頁；registry 錨點與雲端 runbook 同批改。
- **5d 降頻節奏**：原條文「隔週抽」沒定義起算輪是抽或跳，11-28 宣告降頻後 12-05 與 12-12 兩輪都照抽、沒有任何檢查抓到。改為綁 ISO 週奇偶（奇數週抽、偶數週跳），不再靠記憶推算輪到誰。
- **5g 增設「已核免處置」出口**：處置 (a)「確實沒新聞可寫」不會讓 signal 消失，12-12 七頁全判 (a)、下輪必然再入列，條文對「反覆 a」無出口。清單由 `scripts/gen_wiki_frontmatter.py --list-signal` 產出（只改條文、未動腳本，因為門檻的家在腳本）；現況段已明寫無新動態且查核日距今 ≤ 14 天者不列入待處置，只計 e。
- **5l 護欄由四類改三類**：依官方 2026-11-21 文件（資安／雙重用途生物／窄範圍前沿 LLM 開發）。
- **併回偵測端**：`.claude/reporter-rules/page-lifecycle.md` 的併回判準原寫「腳本沒有 `--thin` 之前不生效」，整節自我停用；改為手算指令即日生效（腳本尚無 thin 模式，加上後換成旗標並登記 sync_pairs）。

**2026-12-13**（`weekly-linkcheck.yml` 掃描崩潰時改為紅燈）：「Verify report was produced」原本只驗檔案存在，而 repo 裡一直有上週那份；前一步又用 `|| true` 吞掉 exit code（有死鏈也是 exit 1，不能當失敗），所以腳本崩潰時 job 仍是綠燈、不寄信。改為比對報告是否比開掃時戳新。不比 `checked_at`：它只到日期，同一天重掃失敗分不出來。`test_a_crashed_scan_turns_the_job_red` 直接跑 workflow 兩步的 shell 看守。

## 2026-12-22（規則瘦身）

使用者：「是否有沒必要的規則，不然我怎麼都需要一直提醒」。`/wiki-lint` 五個 skill 與五份 references 照週報那一組的原則精簡：條文只留做什麼，下列內容搬到這裡。步驟代號、節標題、回報格式、指令與 registry 看守字串都沒動。

**`.claude/skills/wiki-lint-sweeps/references/sweeps.md`（3.5 萬字 → 2.7 萬字）**
- egress 探測：白名單可由使用者改（Trusted → Custom，見 `docs/cloud-runbooks/_shared.md`），寫死跳過的條文在環境改好後不會自己好起來，所以一律先探測。`weekly-wiki-lint-cloud` 自 2026-10-18 起把 `anthropics/claude-code`（sparse checkout `CHANGELOG.md`）列為第二個 source；`gh issue view` 走 GraphQL 在雲端回 403 的探針紀錄在 `docs/cloud-runbooks/probe-github-access-2026-10-18.md`。
- 5a：`scripts/news_mentions.py` 強制 ≥2 別名、拒絕過寬詞、印命中原文行，理由在腳本檔頭，條文不再重述。Claude Code 通道現值寫在這一步，是因為功能類沒有 `weekly.md`，母頁結論層沒有別的週更觸發邊。
- 5c：分 Lane 是因為兩條的成本結構不同；只看總逾期數看不出流量，所以要抄本輪目標與趨勢兩行；清零制的瓶頸是只有一個人做，不是總量（2026-09-20）；正常週進料約 20–35 筆，超過 60 筆要回頭看標記門檻；`data/pending_queue_history.csv` 不 push 序列會在雲端與本機之間斷掉。`🔎` 不可用在 Lane A：它的定義是已查官方一手確認未載（2026-08-29 B）。結案回掃：同步是雙向的，機制原本只有單向（2026-08-20 A）。
- 5d：歸因日期對得上、日報卻查無的情形於 2026-09-12 在 07-26 issue #48407 踩到，原因是記者派工含未刊出的抓取條目。
- 5g：高引用停滯是靜默失效，3c 只看 topics 的 `ongoing` 與 14 天、不看入鏈，5a 只管 radar 熱度，兩者都抓不到。門檻（入鏈 ≥ 15 且超過 21 天無新聞）住腳本，不另寫列表腳本以免有第二份門檻。調全域門檻會連真停滯一起放過，所以改單頁豁免；豁免在分布行仍看得到，理由寫進 `staleness_exempt` 欄。
- 5i／5j／5k：各表的列數上限、退場天數原本在這裡又抄一次，改為只指向 `.claude/reporter-rules/safety-policy/pages.md`、`.claude/reporter-rules/commercial/pages.md`、`.claude/reporter-rules/community/pages.md` 與 `.claude/reporter-rules/community/weekly.md`；本檔改用表格列出每張表本步要看什麼。
- 5n：只取官方回覆是因為 #6235 有 405 則留言。

**`.claude/skills/wiki-lint-rules-health/SKILL.md`（2.2 萬字 → 1.6 萬字）**
- 「雲端不改規則檔、記本機承接」原本在 6a、6c、6h、6j 與邊界各寫一次，合併成檔首「處置通則」一段。
- 檔首：檢查者把自己排除在檢查範圍外是這類缺陷的共同形狀（2026-08-28 D）。
- 6a：3a 判矛盾時「以較嚴謹者為準」會把結論下修，事後查實上修時被下修過的引用方不會自己回來，所以修完要回掃。
- 6e：`ok` 旗標是「查過確認沒有」與「沒查」的分界；2026-09-12 lint 曾把 `interest:source-resilience`（已刻意撤下）誤看成窗死了 7 天；E 窗壞掉時會永遠冷啟動且吐 0、看起來像正常，星史檔行數檢查是它唯一的看守（2026-09-02）。window 現值 `rising`／`crossing`／`inventory`／`hn_bridge`，note 值域 `ok|cold_start|disabled|retired|rejected|error`。
- 6g：三種歸因格式的日期分界（`（ref: url）` 至 2026-07-24、`[N]` 註腳 2026-07-25～09-03、行內連結 2026-09-04 起）；只計其中一兩種曾把新格式的日子讀成 0。09-03 以前的檔尾「選材門檻」附錄用同形狀條列。死鏈報告門檻取 8 天而非 10 天：報告週更，門檻要小於漏跑一次的間隔。linkcheck 每月第一週跑全量、其餘分層；分類器 `dead` 只認 404/410，401/403/429 歸 `anti_bot`，逾時與 5xx 重試後歸 `unverified`（2026-08-20 B／C）。
- 6h：6d 只問規則還吻不吻合，不問還需不需要存在，所以另設密度審查。
- 6i：「連續滿分與抓不到問題是同一枚硬幣」（2026-09-04）。
- 6k：第一張表用加權 Jaccard（鄰居權重 1/度數；共享鄰居 ≥ 2、各自度數 ≥ 3、封存頁不列、只看正文引用邊），第二張表門檻 ≥1 則（`CO_LANDED_MIN_DEFAULT`），已相連的判定含任何 zone。同一支計算也餵詳頁「你可能也想看」（`alsoSee`）。

**其餘**
- `.claude/skills/wiki-lint/SKILL.md`：檢查點不搶部署的說明（檢查點只推 wiki 與帳本，Pages 部署內容與線上相同，與步驟 10 相隔數十分鐘）；渲染層驗收的依據是全域 `REVIEW-PRINCIPLES.md` 第 9 條（2026-08-09）；心跳對應每日 pipeline 的 `.claude/skills/web-publish/SKILL.md`「Step 6」。
- `.claude/skills/wiki-lint-reporters/SKILL.md`：3g 配額取近一週新增量的約兩倍，因為 5c 的查證散文會持續寫出舊字樣而 `--queue` 撈不到；行為層抽驗依全域 `REVIEW-PRINCIPLES.md` 第 1 條（2026-08-28 B）。
- `.claude/skills/wiki-lint-reporters/references/dispatch.md`：頁面範圍改動態認領後新增頁面不必回頭改派工表；3c 回升邊是因為下修有人管、回升沒人管頁面會單向沉底；「至今無後續」讀起來像已確認過（2026-08-08）。
- `.claude/skills/wiki-lint-rules-health/references/adversarial.md`：2026-09-04 實測，冷讀者抓到內部語言外洩、無行動句、證據點不開；prompt reviewer 抓到規格改了機器沒跟（六個阻擋級中五個）與一個 U+0001 注入 bug。冷讀者用 sonnet 會明顯失去挑剔度。
- `.claude/skills/wiki-lint-reader-acceptance/references/inquiry.md`：`wiki/log.md` Query 條目（35 筆起）的回顧結論是重大品質問題全部來自使用者不定期質疑，沒有一次是排程檢查抓到；質疑歸納為八種模式（溯源、缺席偵測、沉默質疑、讀者查找、可讀性、結構健檢、宣稱對帳、資產重用審計）。seed 綁 ISO 週是防重擲換題。抽題指令兩處一致由 registry 的 `equal_values` 配對看守，條文不再提。
- `.claude/skills/page-audit-review/SKILL.md`：17 波寫了約 110 項回訪清單、沒有一項被逐項回訪過；15 波的跳數預測沒有一波準過。這份其餘內容已是每條一兩句的原則與角色表，沒有再砍。
- `.claude/skills/wiki-lint/references/log-format.md`、`.claude/skills/wiki-query/`、`.claude/skills/wiki-readability/` 未動：前者是回報模板，後兩者本來就短，沒有事故敘述。

## 2026-12-25（5i 節名同步：「五類各自走到哪」）

起因：八位記者 GUI 提案後的內容修正，使用者指示「自己決定改到大家都覺得無法再改善」。`.claude/skills/wiki-lint-sweeps/references/sweeps.md` 5i 表的母頁節名由「三類」改「五類」，做法不變；詳見 `docs/rules-changelog/reporter-safety-policy.md` 同日段。

## 2026-12-27（5d 改為優先抽多頁來源、並對原文）

起因：5d 每輪從近 60 天隨機抽 5 筆對日報，連續多週零修正。`data/lint_misses.jsonl` 2026-10-17 那筆記著「營收近半來自 Amazon／Google」的錯誤口徑在五處流通約 17 天，5d 沒抓到。

討論結論（兩位討論者查證後，使用者拍板）：
- 原提案「≥3 頁必抽」抓不到該案：那則來源在歸因帳只落 2 頁；近 60 天 ≥3 頁的網址多是 release notes、定價頁這類常設網址。
- 比對對象才是根本：錯誤就在日報裡（`news/2026-09-30.md`），對日報抽中也會判相符，要對原始來源。

設計：總數仍 5 筆，節奏仍隔週。多頁組至多 3 筆（近 14 天落 ≥2 頁、排除常設網址，排序見下）對原文；其餘由隨機組補滿，照舊對日報。取樣由 `scripts/attribution_sample.py` 做，取代條文內嵌的 python。
- 14 天窗兩端都含，隔 14 天跑一次時，上輪當天稍晚寫入的歸因不會漏。
- 常設網址兩條判定：URL 形狀，或帳內出現 ≥5 個不同日期。真資料裡落 ≥2 頁的非 issue 網址，≥5 個日期的 10 個全是官方文件、定價與說明中心頁，4 個日期的 0 個，≤3 個日期的幾乎都是單篇文章。
- 「標題含數量」先剝掉版本號、模型代號、issue 號與年份，否則「Opus 5.6」會讓多數標題都算有數字；另認 half、billion、近半、七成這類數量詞。
- 排序：非一手來源先 → 標題含數量者先 → 落頁數 → 日期。初版以落頁數為先，試跑前幾名被官方公告與名人評論佔滿；這組要抓的是「轉述走樣又擴散」，官方頁自己就是原文，驗收時改排到後面（不排除，不足 3 筆時仍補上）。
- 恢復每週的條件只看隨機組：多頁組找到錯不改節奏。每週抽時多頁組窗縮成 7 天，免得重抽上週同一批。

真資料試跑：
- 2026-12-27：合格 50 則，取到股價單日漲 10%、股價兩日跌 11%、Grok 與 Claude 每百萬 token 價格比較（各 2 頁）。
- 2026-10-17（動機案例登記當天）：合格 59 則，取到 SpaceX 每月 12.5 億美元算力案（3 頁）、Code Review 附 5 萬美元額度、Livenerf 第 20 天（各 2 頁）。動機案例沒入選：歸因日 09-30 距當天 17 天，在 14 天窗外。
- 2026-10-10（ISO 奇數週，窗含 09-30）：合格 83 則，動機案例由初版排序的第 63 名升到第 16 名，仍沒進前三，**單次抽查抽不中它**。排序沒有再為它調整。

拆除線：多頁組連續 8 次修正數為 0 → 拆掉該組、`scripts/attribution_sample.py` 與其測試，條文還原。次數記在命中帳 `5d-multi`，由 `lint_health.py hits report` 數（預設門檻正好 8 輪）；沒讀到任何原文的輪次與跳過週不記，因為那個 0 不是證據。還原時取本段落地 commit 的前一版 `sweeps.md` 5d 節，保留綁 ISO 週的隔週規則；同步還原 `.claude/skills/wiki-lint-sweeps/SKILL.md` 表列、`.claude/skills/wiki-lint/references/log-format.md` 回報行與 `docs/cloud-runbooks/weekly-lint.md` 5d 列。
