# .claude/commands/news-pipeline-steps.md 沿革（教訓存檔）

本檔是 .claude/commands/news-pipeline-steps.md（2026-09-13 起為 .claude/skills/ 下四個 pipeline skill）的歷史敘事，不是待執行規則；條文處的「沿革檔 YYYY-MM-DD[ 字母]」皆指本檔對應段。考古鏈：`[加入: 日期]` → 本檔 → `wiki/log.md` 同日 Query 條目。

本檔是**歷史敘事，不是待執行步驟**——步驟已在上方，執行 pipeline 時不必讀本檔。存放於此的原因：步驟本身已能獨立執行，敘事只在有人想問「為什麼有這條」時才需要。考古鏈為 `[加入: 日期]` → 本檔 → `wiki/log.md` 同日 Query 條目。

## 2026-12-20

**Hacker News 補查單獨的 claude，分數門檻改由 API 篩（`src/news_aggregator/sources/hackernews.py`）。**

起因：W51 週報做社群補掃，發現 1,905 分的「I don't want your Claude output」完全沒進日報。兩個根因：（1）故事類查詢只有「Claude Code」與「Anthropic」，標題單獨寫 Claude 的從沒查過；高分補撈又假設「標題含 claude 的關鍵字那邊會抓到」而跳過，兩道互相推，`MIT + NO CLAUDE License`（2,019 分、GitHub 連結）因此兩邊都漏。（2）每個查詢先取前 20 則、回來才用分數篩，名額被低分文占掉，「Does Task Framing Change How Claude Code Works?」（999 分）標題明明有 Claude Code 也漏。

做法：加一個只比對標題的 claude 查詢；`points>=門檻` 放進查詢條件；補撈只在標題含關鍵字時跳過；超過上限時先捨低分。以 11-30～12-20 逐日重算，合格則數 112 → 156，原本抓得到的一則沒少；改前 21 天漏了 22 則 50 分以上、標題含 Claude 的討論。

## 2026-12-14

**抓料回看時窗改依「距上次抓料多久」決定，不再寫死 26 小時（`main.py` `gather_lookback`）。**

根因：固定時窗假設每天同一時刻抓料，但觸發時刻不固定。`data/source_funnel.jsonl` 的 153 次抓料裡有 21 次間隔大於時窗，中間那段沒抓到，多數是 1～3 小時，間隔最長的幾次是漏日。既有的失敗補撈只看「昨日日報在不在」，不看間隔。改成雲端班次觸發後更容易發生：12:08 抓完，隔天 12 點班被用量上限擋掉、由 22 點班觸發，間隔就是 34 小時。

做法：讀上一筆 `mode=gather` 的 `run_ts`，時窗至少蓋到那一刻再加 2 小時重疊（重複的由 emitted-cache 擋）。`hn_repo_bridge.py` 原本自帶一份 26 小時常數，改讀同一個設定；每頁上限 50 → 200，因為 50 小時母體實測 57 則。以歷史紀錄重算，漏抓次數 21 → 0。

## 2026-12-13

**雲端班次自己觸發抓料，不再等 GitHub 排程（`docs/cloud-runbooks/daily.md` Step 1a、`daily-gather.yml`）。**

根因：抓料時刻由 GitHub 的 schedule 佇列決定，而它的延遲沒有上限可用。2026-10-05～12-04 為 +2.3～+13.1 小時；12-05 依這組數字把 cron 由 10:23 提早到 03:23 UTC，隨後七天實測 +8.8、+10.4、+11.2、+13.6、+15.1、+16.4、+15.1。緩衝、提早、加班次都是在猜這個數字，所以每次都只撐到下一個紀錄。

探針（`docs/cloud-runbooks/probe-trigger-gather-2026-12-13.md`）：雲端 session 用 `gh api` 發 `workflow_dispatch`，1 秒後 run 建立；push 到側分支也能觸發。選 dispatch，因為 workflow 本來就支援，不必多養一個觸發分支。

做法：`scripts/ensure_gathered.py` 在班次開工時看 origin/master 有沒有當日 archive，沒有就觸發並等落地；workflow 第一步用同一個判準，已有資料就略過後面全部步驟，遲到的排程班因此不會覆寫單槽檔與去重快取。排程保留為備援：雲端整天沒開工時原料仍會歸檔。雲端 routine 的設定沒有改。

測試跟著換依據：「第一班不早於中位延遲」「最後一班蓋得過最大延遲」兩類斷言移除，改驗「runbook 先觸發再 cp」「gate 之後每一步都有條件」「排隊的 run 看得到前一班的 push」。

**12-05 為什麼沒有日報：** 改 cron 的 push 於 06:23:37 UTC 落地。新時刻 03:23 當天已過，舊時刻 10:23 同時被移除，GitHub 不補派，所以當天 `daily-gather` 一次都沒跑（Actions 當日 run 清單只有 Pages 與 watchdog），三班雲端都正確中止。是改排程本身造成的缺口，不是延遲。改 cron 當天要手動觸發一次，這句已寫在 workflow 的 cron 註解裡。

## 2026-10-04

**本機跑過 Step 1a 時，抓料產出跟著 Step 1c 一起 commit（news-gather Step 1c）**。10-03 GitHub Actions 抓料延遲到 14:48 UTC，12Z 雲端班等料中止，使用者改在本機 13:50 UTC 跑完整條 pipeline：本機抓 52 則、ingest、推上 wiki，但抓料產出沒 commit（Step 1c 只 add `emitted_items.json`）。14:48 UTC GitHub Actions 再抓一次，拿到另外 27 則；`scripts/archive_gathered.py` 本有「當日日報已產出且副本存在就不覆寫」的防護，可是全新 checkout 裡看不到本機那份沒進 repo 的副本，防護失效，同名 `2026-10-03.json` 被 27 則版本寫進 repo，分類帳本對帳紅。本機遺留的 10 個抓料檔又和 GitHub Actions 的 commit 撞同一批檔，本機 `git pull --ff-only` 失敗。10-04 手動合併：原料副本還原成實際 ingest 的版本、三份歷史檔補回本機獨有列。

## 2026-10-03

**內容閘紅就不准 wiki 進 master（web-publish Step 3、news-pipeline「閘與退路」）**。使用者裁決：閘紅時擋 wiki commit，取代原本「閘紅照樣 commit wiki、只跳過 web build」。

改版前三處條文互相矛盾：news-pipeline「閘與退路」寫 web build gate「不過就不 build、不 push」；web-publish 邊界節寫擋下時「仍須執行 Step 5 的統一 push」；web-publish Step 4 末行寫 build 失敗「跳過推送」，同檔 Step 6 與邊界節卻寫「pushing news/wiki only」。統一成：內容閘（`scripts/ingest_gate.py`）守 wiki 進 master，由 `.claude/hooks/gate_wiki_commit.py` 在 PreToolUse 強制；web build gate 只守 build，已 commit 的 news／wiki 照推。

停泊分支是刻意留的出口：只擋 commit 不給出口的話，雲端修不好的那天 wiki 成果隨容器消失（下一班因日報已存在而冪等中止，不會重做）。`cloud-daily-<日期>-*` 分支本來就由 `scripts/daily_health_check.py` 認得並提醒救回；Pages 是 legacy build、只從 master 部署，推停泊分支不觸發部署，不違反單一 push 的理由。

## 2026-09-12

**日報改版「乙」：讀者版從「今天發生什麼」改成「今天 wiki 學到什麼」**（`Step 2b：讀者版日報` 的立法依據）。

使用者裁決原文：

> 為什麼改：使用者讀日報的感受是「商業太多」。實測 09-02～09-11 十天：📰 媒體報導日均 6.7 條，🔧 官方技術更新日均 2.0 條，前者是後者 3.3 倍。但病因不是跑題，是同一事件被重複計算：09-11 媒體區 8 條裡 7 條是同一份威脅情報報告的不同媒體覆述，而今日聚焦第一條已經講完了。爬蟲 dedup 只合併「同一則」，合併不了「同一事件不同角度」。根本原因：現在的日報回答的是新聞聚合器的問題（今天發生了什麼），但這個專案已經是 LLM wiki，讀者版該回答「知識庫今天學到什麼、改變了什麼判斷」。媒體覆述之所以不進 wiki，正因為沒有新資訊——沉澱過濾和商業過濾在這裡是同一件事。日報的「原料」職能其實早已被 gathered_items.json 接走（記者規則「不收可以，沒看過不行」，派工數常多於日報條數），所以改讀者版不會反轉資料流。collection-scope.md 的第三類讀者「Anthropic 生態追蹤者：關注政策、融資、合作動態」是媒體區膨脹的合法依據，只要它還在，任何選材規則都擋不住「對生態追蹤者有價值」的辯護。
>
> 決策：產出時機從 Step 1b（ingest 前）搬到 ingest 後、build_web 前；來源是 wiki 的 git diff，不靠歸因記錄。每條格式：一句新事實 → [[頁名]] → 改變了什麼判斷；分區改按 wiki 六領域（功能／模型／商業／安全政策／社群／人物），不再按來源分區。原本 news/YYYY-MM-DD.md 照產照存，供原料與 lint 溯源（5d、7b），但不再上站；web_reader 日報改讀新讀者版。collection-scope.md「生態追蹤者」降級為條件收錄：政策／融資／合作只在會改變工程師決策時收（定價、可用性、法規強制、供應商鎖定）。已知取捨：記者當天漏收的東西讀者版看不到，靠每週 lint 補抓。這是刻意放棄「先攤出來給人看」那層保險，因為那層正是噪音來源。

**已知取捨（使用者明示接受）：** 記者當天漏收的東西，讀者版看不到——舊版「先把抓到的攤出來給人看」那層保險刻意放棄，因為那層正是噪音來源。補救靠每週 lint 補抓，而非把噪音留在讀者面前。

**為什麼 Step 1b 一字不動：** 爆炸半徑刻意壓到最小。Step 1b 的機械契約字串表、📌📡 區塊 emoji 看守、`.claude/review-registry.json` 既有 sync_pair、`test_digest_contract.py`／`test_focus_inline_links.py` 全數保留並繼續有效——`news/*.md` 仍是原料層，它壞掉會讓 lint 5d／7b 溯源與各記者沉澱一起斷。讀者版是**新加一層**，不是改寫舊層。

**為什麼 digest JSON 仍保留新聞欄位：** `web_reader/data/digest/*.json` 有三個內部消費端——`/wiki-lint` 6e 讀 `sourceStatus` 做來源健康檢查、`/pipeline-change-check` 讀各區塊條目數與 body 比率當解析健康 proxy、`scripts/daily_health_check.py` 驗該檔存在。「不再上站」是**呈現層**的承諾（`app.js` 有 `reader` 欄就整頁改渲染讀者版，新聞條目一個都不畫、搜尋索引也只收讀者版文字），不是把量測面板一起拆掉。

**為什麼退回而不是一次換掉：** 改版日之前的 137 份日報沒有讀者版，`build_web.py` 對沒有 `daily/<date>.md` 的日期照舊解析 `news/`、`app.js` 照舊渲染新聞式版面。歷史頁不可壞，而「新舊並存」在這裡不需要額外旗標——`reader` 欄在不在就是那個旗標。

**為什麼 💰 注入改成擇一：** `attach_market_signal()` 原本會在最新判讀日期等於某日日報時，於該日日報頁注入一則 💰 條目。讀者版的 `## 💼 商業` 節本來就會寫到 market-signals 的當日改動（它是 wiki diff 的一部分），兩邊都留就是同一件事出現兩次。做法：有讀者版的日期不注入，注入路徑只服務歷史頁。`MARKET_SIGNAL_RE` 與其 registry sync_pair 一字不動。

**乙-2（同日晚間）：今日聚焦與重點話題回到讀者版頂部。** 使用者看過首份讀者版樣本後的原話：「我發現我還是喜歡今日聚焦、重點話題」，另加一句「有些沒必要出現在頁面的字就不用出現」。判斷：改版乙的病灶是 📰 媒體報導把同一事件覆述七次，不是聚焦那 3–5 條——聚焦是舊格式裡校準最久、規則最嚴的一節（30 天存活率追蹤、防重複、行內連結）；而首份「學到什麼」樣本記的是拆頁、汰表這類知識庫自身的整理，讀起來像維護日誌，不像今天發生了什麼。做法：讀者版日期在網站上先畫 news/ 解析出的 focus 與前 5 則 topStories，再接六領域；技術更新／付費／媒體／討論仍不畫；搜尋索引跟著收聚焦文字與那 5 則標題。「沒必要的字」落實為：讀者版日期不畫來源標籤（`HN Repo Bridge` 這類內部來源名）、UTC 抓取時間、情緒符號，頁首也不印來源數與產生時間。`daily/*.md` 契約與 Step 2b 產出一字未動——聚焦不必抄進讀者版檔，`build_web.py` 兩邊資料本來就都有。歷史頁（無 reader 欄）渲染不變。


## 2026-09-13 丙

**日報改版「丙」：讀者版從「LLM 讀 wiki diff 重寫三段式」改成「各頁頂部當日 callout 的投影」**（`Step 2b：讀者版日報` 現行做法的立法依據）。

使用者提問原文：「請確認日報目前的 FORMAT，是不是可以改成列每個領域的最新動態？而不是 DIFF 又重新消化？」主編評估後提議「callout 成為唯一的家，日報只是投影」，並建議把 callout 定成固定形狀；使用者裁決：「我不想內容把他變成固定形狀，因為每個頁面重點可能不同。但我覺得可以放最新動態。」

**病灶：** 乙版的 Step 2b 拿 09-12 那份實測，每一條都對得上某頁頂部記者剛寫的 callout（安全政策那條＝`ai-agent-safety` 的「最新安全事件」，功能那條＝`claude-code` 的「最新動態」第一點，商業那條＝`market-signals` 的「最新判讀」）——同一件事寫了兩次，第二次還是 LLM 從 diff 重新消化、要另跑 200 字元閘與整理語閘。改版乙選 diff 而不選 callout，沿革只寫了「不靠歸因記錄」，沒評估過 callout 這條路。

**決策：** 外殼固定、內容自由。外殼＝`> **標籤**（YYYY-MM-DD）`——粗體標籤緊接全形括號、括號內緊接日期，這已是 `scripts/check_hierarchy.py` 驗「母頁不落後子頁」在用的形狀；標籤與內容不設規則（盤點 76 頁：17 頁用「最新動態」、約 10 頁用最新進展／最新判讀／本週衝擊等變體、57 頁沒有標籤化 callout——各頁重點本來就不同，強制統一會把「最新判讀」「本週衝擊」這些有資訊量的標籤壓掉）。Step 2b 改為 `scripts/build_reader_digest.py`：掃頁首、收括號日期＝TARGET_DATE 的 callout、按 frontmatter `domain` 分六節、`inbound_links` 排序、一頁一個 `### [[頁名|頁面標題]]` 小節、callout 原文照抄；不寫總結句（頂部已有今日聚焦）。格式閘 `check_reader_digest.py` 改看守「產出還被解析端認得」（節名、小節位置、wikilink 存在、callout 日期＝檔名日期），字數與整理語閘刪除——內容是各頁記者的事。`build_web.py` 解析端一頁一 item（page／name／label／date／body），`app.js` 以 mdToHtml 渲染 body，wikilink 變按鈕。

**連帶：** 記者規則「頂部 delta-first callout」加一條：今日有實質更新的任何頁（entities/ 也算），callout 日期必須寫成 TARGET_DATE，否則這頁當天不上讀者版；只改內文不動 callout 的頁，讀者版看不到（與乙版「整理不算學到」同一取捨）。Step 2b 不再依賴未 commit 的 diff，補跑歷史日期可直接重跑腳本。registry 原「條目三段式」配對換成「頁面小節」配對，另加「callout 首行形狀」配對把記者規則、三支讀者版腳本與 check_hierarchy 綁成一組。乙版手寫樣本 `daily/2026-09-12.md` 以腳本重產（09-11、09-12 兩日），舊樣本在 git 歷史。

**產生器實跑 WARN（交記者）：** `topics/skill-interest-watch` frontmatter 沒有 `domain`；`topics/safety-china-trust-dispute` 頁首 callout 沒有可解析日期。兩頁在修好前永遠不會進讀者版。（同日下午已由三位 Sonnet 記者補齊 16 頁 callout 外殼；skill-interest-watch 改為產生器退回讀標頭領域欄，其自介 callout 改「（快照 日期）」刻意不投影。）

**丙-2（同日晚間）：今日聚焦與重點話題搬進 `daily/`，重點話題剔重，聚焦漏收改機械 WARN。** 使用者原話：「另外日報我還是想要本日聚焦和重點話題」。判斷：聚焦答「今天最重要的三五件事」是排序過的頭版，六領域 callout 答「每個領域現在的狀態」是不排序的內頁，兩者互補不重複——前提是頭版夠短且連得到內頁；真正重疊的是 ⭐ 重點話題與聚焦（09-11 實測前 5 則有 2 則是聚焦已講完的同一事件，且用英文原標題）。做法：產生器把 `news/TARGET_DATE.md` 的 📌 條列行原樣搬到 `daily/` 檔首，⭐ 只留 URL 不在聚焦行內連結裡的、去來源行、最多 5 則；網站端 `build_web.reader_top_stories` 用 focus ref_urls 做同一套剔重放 `readerTopStories`，`app.js` 優先讀它。**不採**「聚焦改從當日 callout 挑」：聚焦的價值正是它在 ingest 之前、獨立於記者判斷，兩邊對不上才看得出誰漏了。順勢把乙版放棄的那層保險機械化：聚焦每條的來源 URL 既不在 `data/source_attribution.jsonl` 當日歸因、也沒出現在今日覆寫 callout 的頁正文 → WARN（09-11 實測 4 條中 1 條命中：Claude 消費版未成年年齡驗證，記者未歸因）。第一版用「URL 出現在今日頁正文」單一判準誤報 3/4（wiki 頁通常不貼來源 URL），故改以歸因帳本為主、頁正文為輔。

## 2026-09-13

**步驟檔拆成四個 skill。** .claude/commands/news-pipeline-steps.md（626 行）刪除，不留轉址殼；步驟語意搬進 `.claude/skills/`，格式與判準抽成 skill 同目錄的 reference。本檔續為那四份 skill 的共同沿革檔（標題保留舊路徑，供考古鏈 `[加入: 日期]` 對得上）。

使用者原則（原話）：

> 「SKILL 負責步驟。格式應該要放在 REFERENCE／RULE。」
> 「這個 SKILL 會用到的 DOC 盡量放到跟 SKILL 一樣的地方。」

以及：校準史、立法理由、`[加入: …]`／`[改版: …]` 的來龍去脈進本檔，skill 與 reference 正文不留敘事；每個事實只有一個家，拆完後只能存在一處，其他地方用一句路徑指過去。

**新舊對照：**

| 原檔的節 | 新家 |
|---|---|
| 檔首說明（兩個背景 agent 分讀、Step 2 不可包進背景 agent） | `.claude/skills/news-pipeline/SKILL.md`；「Step 2 不在本檔案」一句在 `.claude/skills/news-gather/SKILL.md` |
| `## 設定`（REPO_ROOT／PYTHON／模型／TARGET_DATE） | `.claude/skills/news-pipeline/references/dispatch.md` 的兩段 Agent prompt（單一家，skill 端只寫「由派工 prompt 傳入」） |
| `# Phase A 步驟`／`# Phase C 步驟` 標題 | `.claude/skills/news-pipeline/references/dispatch.md` 的 `## Phase A 步驟：`／`## Phase C 步驟：` |
| `## 本機與雲端的行為必須一致` | `.claude/skills/news-gather/SKILL.md` |
| `## Step 0`／`## Step 0b`／`## Step 1a`＋`### 補跑（backfill）注意事項`／`## Step 1c`／`## Step 2（不在本檔案）` | `.claude/skills/news-gather/SKILL.md` |
| `## Step 1b：生成日報` 的步驟（0-1／0-2／讀料／寫入／3a／3a-2／3b／3d／3e／3f／3g／commit） | `.claude/skills/news-digest/SKILL.md` |
| Step 1b 的「機械契約字串」表、輸出骨架、每條排版格式、檔尾兩行說明、📡 來源狀態表、System 語氣句 | `.claude/skills/news-digest/references/format.md` |
| Step 1b 的聚焦四標籤門檻、行內連結格式、重點話題三條准入、各區塊收錄條件（含 🧭 專頁雷達與廠商發布判準）、存量盤點寫法、聚焦防重複、分層原則、3a-2 禁詞清單 | `.claude/skills/news-digest/references/selection.md` |
| `## Step 2b：讀者版日報` 的步驟（取 diff／寫檔／`check_reader_digest.py`／內規外洩自檢／產出失敗退回） | `.claude/skills/reader-digest/SKILL.md` |
| Step 2b 的「機械契約字串」表、模板、每條 ≤200 字元等格式條件、「不算學到」清單、主詞規則、網站版面 | `.claude/skills/reader-digest/references/format.md` |
| `## Step 3`／`## Step 4`＋`### gate 擋下時的修復迴圈`／`## Step 5`／`## Step 6`／`## 完成摘要`＋`### 📋 待使用者裁示` | `.claude/skills/web-publish/SKILL.md` |
| `## 注意事項` | 逐條分進 news-gather 與 web-publish 的「本 skill 的邊界」節；Phase 劃分那一條回 `.claude/skills/news-pipeline/SKILL.md` |

**本次自條文搬進本檔的教訓敘事（正文只留判準句）：**

- 「2026-07-25 與 2026-09-03 都發生過規則被原樣印進日報」——原在 Step 1b 輸出結構的開頭警語（現 `.claude/skills/news-digest/references/selection.md` 檔首）。
- 「校準顯示此類條目 30 天存活率 0/9」（[新工具]）、「2026-08-01 校準顯示此類條目 30 天後續產出 0/2」（[持續追蹤]）、「2026-09-06 校準：此型 30 天存活率 0/2，樣本偏薄，下輪校準複核」（[社群趨勢]）——原在 Step 1b 聚焦選材門檻四條（現 `.claude/skills/news-digest/references/selection.md`「📌 今日聚焦」，只留判準句＋一行指回本檔）。
- 「冷讀者實測：抓取時刻的來源行時間戳讓最沒新聞性的條目看起來最新鮮」「2026-09-04 冷讀者實測」（星數千分位）——原在 Step 1b 存量盤點條目的寫法（現 `.claude/skills/news-digest/references/selection.md`）。
- 「2026-08-02 提出的 feature-radar 防霸榜裁示因此擱置 6 天」——原在完成摘要「📋 待使用者裁示」（現 `.claude/skills/web-publish/SKILL.md`，改指「起因見沿革檔 2026-08-08」）。
- 「2026-09-05 弄丟三位記者的成品」——原在 Step 5 的 `git stash` 禁令（現 `.claude/skills/web-publish/SKILL.md`，教訓仍指 `.claude/reporter-rules/shared.md`）。

**registry 同步：** `.claude/review-registry.json` 原 25 組指向舊檔的 sync_pair 逐組換家；其中三組原本靠「所有 pattern 都住同一檔」成立，拆檔後依 pattern 所在 skill 分組——步驟標題錨點對 runbook 那組分成四組、本機／雲端一致那組分成三組、Phase 劃分那組分成三組，pattern 逐字不動。wiki-lint 6g 指路的檔名 pattern 改指 `.claude/skills/news-digest/references/selection.md`；bare_references 的舊檔 line_allowlist 條目失效刪除（該檔本來就沒有裸露的根目錄規則檔引用）。


**2026-07-25 A**（本機／雲端行為一致）：冪等閘、push 重試最初只寫進雲端 runbook，等於本機跑同一條 pipeline 卻少了兩道保護。

**2026-07-24**（Step 1c 漏做的後果）：2026-07-14～07-24 雲端自動化期間，每日確認率幾乎為 0（僅本機手動執行的 07-19、07-22 為 100%），兩階段確認機制形同空轉，跨日去重完全靠 `seen_urls.json` 獨撐。

**2026-07-31**（web build gate 的由來）：舊規則是「整包測試過才建 web」。當日雲端日更因 3 個抓料端的 `ModuleNotFoundError` 判定失敗而跳過 build，網站整天停在前一天——但日報與 wiki 都已正常產出並 commit，那 3 個案例跟 `build_web.py` 的輸入毫無關係。

**2026-08-15**（多來源條目的來源欄）：記者依日報來源欄做歸因、`data/source_attribution.jsonl` 再餵 `scripts/source_scorecard.py` 的 wiki 率，於是低流量官方來源（幾乎必定輸給 HN／Google News）長期看起來零貢獻——當日 Anthropic Blog 供了最大條的浮水印報導，掛名全歸 HN。

**2026-08-26**（gate 擋下時的修復迴圈）：wiki 懸置探針含千分位逗號 `$1,125` 被切成 `$1` 而 FAIL，日報與 wiki 全部正常，網站卻停更一天，瑕疵本身也沒人修。

**2026-09-02**（append-only 衝突自動解）：雲端 17:00 UTC 班完整跑完日報＋wiki＋web，push 撞上本機同時間的 commit，衝突檔只有 `wiki/log.md`（兩側各自 append 段落，無語意衝突），依舊規則放棄整輪，22:00 班重做一遍。

## 2026-09-13（`/news-pipeline` 抽敘事）

`.claude/skills/news-pipeline/SKILL.md` 只留三段 Phase 表、兩條邊界條文與「TARGET_DATE 用 `date -u +%F`」一句，下列兩段敘事移入本檔。

**為何拆三段（巢狀背景的系統性限制）**：Step 2 需要用 Agent tool 呼叫記者 agent。若把這步包進背景 agent 內執行，「背景 agent 自己再派 agent」這個巢狀情境下，記者的完成通知會被系統送到最上層 session，而不是送回中間那層背景 agent——**即使呼叫時完全沒有設定 `run_in_background: true` 也一樣**，這是巢狀背景執行的系統性限制，不是措辭問題（已實際發生過一次）。因此 Step 2 由呼叫 `/news-pipeline` 的本 session 親自執行，且 `/news-pipeline` 本身也不可被包進背景 agent 呼叫。

**2026-08-29（TARGET_DATE 取本機時區會吃掉一整天的日報）**：本機若用台北日期，與雲端的 UTC 在**台北 00:00–08:00** 這個窗內會差一天——而深夜補跑正好落在那個窗裡。台北 00:44 跑的一次補跑，把 UTC 08-28 的資料標成 08-29 那天的日報檔名。那份日報裡 08/29 的條目**一則都沒有**（08/26 三則、08/27 十七則、08/28 廿一則），而它佔住了 08-29 的檔名，使當天真正的新聞被 `Step 0b：冪等閘` 擋在門外——**錯標一天不只是標籤錯，它會吃掉一整天的日報。**

## 2026-09-17

**讀者版涵蓋閘：`scripts/check_callout_coverage.py`**（`Step 2b：讀者版日報` 第 0 步與記者「機械自查」第三支的立法依據）。

使用者提問：「日報不是規定要顯示沉澱進 WIKI 的資訊嗎？」→「去 review 現在日報預期顯示什麼，目前呈現是否有照預期。沒有就請修正。」

**預期（丙版既有條文）：** 讀者版＝各頁頂部當日 callout 的投影；今日有實質更新的任何頁，callout 括號日期必須寫成 TARGET_DATE。只改內文、沒吃進新聞的整理不上日報，這是丙版認帳的取捨。

**實測：** 拿「標頭最後新聞更新＝當日」當「實質更新」的機械代理，對照各日 `daily/` 首版——09-13 漏 1 頁（jacob-coxon）、09-14 漏 1 頁（dario-amodei）、09-15 漏 6 頁（fable-5、mythos、opus-5、claude-code-experimental、community-tech-discussions、official-community-gap）、09-16 漏 3 頁（fable-5、claude-code-experimental、community-tech-patterns；另有機器頁 skill-interest-watch 每天命中，屬刻意不投影）。09-16 那天 🌐 社群與 🤖 模型兩節因此整節不見：社群記者新增 5 個專案，callout 日期卻寫成事件日 09-15；模型記者寫了時序沒動 callout；實驗功能頁只有自介型「（快照 …）」callout，新增 3 個旗標永遠進不了日報。

**病灶：** 條文只有一句「日期必須寫成 TARGET_DATE」，沒有任何機械看守；產生器只看得到「有當日 callout 的頁」，看不到「該有卻沒有的頁」，漏了不會 WARN。記者三種失手（沒動 callout／寫成事件日／頁面只有自介 callout）在回報上都長得像通過。

**決策：** 新腳本只問一件事——最後新聞更新＝TARGET_DATE 的頁，頁首有沒有當日 callout；頁首切法與 callout 形狀直接 import 產生器的函式，兩端不會各認各的。兩個掛點：記者收工自查（`--page`，失手的人當輪自己修）＋主編 Step 2b 產出前全庫跑（漏網的補派所屬記者，一輪仍紅不阻斷、進待裁示）。機器整頁覆寫的 skill-interest-watch 以具名豁免表排除，豁免必須寫理由。歷史日期無法從 wiki 現版重驗（頁面隔天再更新，「最後新聞更新」就不是那天了），所以不掃全部 `daily/`、不進 `run_tests.py` 的全庫檢查。

**連帶：** 實驗功能頁規則加一條「追蹤表有異動的那天，在自介 callout 下面覆寫一段帶 TARGET_DATE 的最新動態」。產生器兩個順手修：未知旗標（如 `--help`）原本會被忽略而直接寫檔，改為印用法 exit 2；凍結模式重跑會把既有頁按 slug 重排（凍結頁沒有 inbound 可比），改為既有頁照原順序、新補的頁排後面，沒變的重跑不再改檔。09-16 漏的三頁由主編補寫 callout 後以凍結模式補進 `daily/2026-09-16.md`。

**同日補強：涵蓋判定搬進產生器。** 第 0 步寫在 SKILL 裡、靠 session 照做，沒有 hook 強制；產生器則每天必跑。判定本體與豁免表改住 `build_reader_digest.py` 的 `coverage_gaps`，`generate()` 每次產出都把漏頁印成 WARN，`check_callout_coverage.py` 退成「會回非零結束碼的入口」——第 0 步就算被跳過，漏頁也會出現在產生器輸出與完成摘要裡。

## 2026-09-24 Phase C 改由本 session 直接執行；run_tests.py 預設安靜

實測 09-23：Phase C 背景 agent 花 162k token，其中約 120k 是把 `run_tests.py` 的 2,072 行輸出（逐案例、check_rules 680 行報告、存量 WARN 清單）整包讀進 context，閘紅重跑再讀一次；而消費端只需要 exit code 與最後一行。兩層修法：`run_tests.py` 預設安靜（閘綠只印最後一行、紅印全文、`--verbose` 保留舊行為，輸出降到 172 行）；news-pipeline Phase C 改由本 session 執行 web-publish Step 3–6，派工 prompt 降為備用。Phase A 仍派背景 agent（抓料與寫日報是真正的工作量）。

## 2026-09-25 日報跨日重複：快取過期根因＋聚焦跨日閘

使用者：「今天日報內容跟前幾天有點重複」「今日頭條你也審視一下」。

**量測：** 09-15～09-24 三十條聚焦裡 9 條是前幾天登過的故事（Suleyman 09-16／17、入侵 OpenAI 09-18／19、Accenture 與反壟斷訴訟 09-19／20、Chat 與 Cowork 合併 09-17／21、AGENTS.md 09-19／21）；重點話題的 GitHub issue 大多是老 issue，#6235 七月以來上 11 次、#34255 上 9 次，約兩週一次。

**根因一（程式，`emitted_cache.py`）：** 快取條目依 first_emitted 滿 14 天就刪，GitHub Issues 以 updated_at 抓，老 issue 天天被抓回，第 15 天即被當新條目；09-15 改內容雜湊鍵又讓舊裸 URL 條目對不上，09-16 一天重登 10 則。改依 last_seen 過期、裸 URL 條目代表內容鍵，補種 119 個歷史 issue。回放 09-13～09-24：GitHub issue 64 → 16。細節見 commit 14c9e4b5。

**根因二（選材，Step 1b）：** 爬蟲去重只合併同一 URL 與同日相似標題，跨日同一故事換一家媒體就是新 URL；選材規則也沒有「前幾天登過」這個維度，[持續追蹤] 被當成熱度標籤用（09-19 AGENTS.md 上線標 [持續追蹤]、09-15 單一來源也標）。

**決策：**
- `selection.md` 聚焦節：只放今天才發生的事；前 5 份登過的故事沒新進展不進聚焦也不進重點話題，有新進展標 `[持續追蹤]（續 MM-DD）`、一天至多一條；標籤照事件性質選；連結標籤要是真出處。禁詞加「同步收錄｜個管道」（09-19 聚焦句把來源計數原樣印出）。
- 新閘 `scripts/check_focus.py`：寫前 `--list` 印前 5 份聚焦供比對（Step 1a）；寫後擋字面相似 ≥ 0.30 而未標續報者、續報標記與 [持續追蹤] 不一致者、[HN] 標籤連錯者（Step 3a-3）。0.30 以 08-06～09-24 回放校準，命中約九成是真重登；換說法的重登抓不到，靠 1a 人工比對。

## 2026-09-25 GitHub 抓料窗口輪替：A/B per_page 8→30＋「近 14 天抓過就讓位」閘；C 窗加 `skills in:name`、每日 2→3

**起因：** 使用者點名 Tencent/WeKnora（29.8k★）全庫零命中後做盲點探針：GitHub 十條 topic 查詢撈 142 個候選，描述明寫 Claude／Anthropic／skills 的有 45 個，其中 **18 個本庫從未看過**（zeron 2.2k、HolyClaude 2.6k、fable-method 2.3k、claude_codex_bridge 3.5k、anything2explainer 2k；skills 側 ui-ux-pro-max-skill 130k、taste-skill 90k、awesome-openclaw-skills 53k、baoyu-skills 26k、distilly 25k…）。只在 README 提 Claude 或只有 MCP 的 65 個判定不收，正確。

**根因不是關鍵字：** A 窗（90 天內出生、≥100 星、降冪）每條 query 只讀 8 筆，前 8 名天天同一批；B 窗（500–5,000 星、升冪）永遠是剛過 500 的同一批；星史近 7 天每日看見 414 個 repo、7 天聯集只 438 個。已報導閘只擋進了日報的，被選材篩掉的明天又占滿 AB_WINDOW_CAP 的三個位子。C 窗 skills scope 只有 `"agent skills"` 片語，描述寫「AI skill」「Skills for …」的全漏；`skills in:name stars>3000` 探針 30 筆全切題。

**改法：** `AB_SEARCH_PER_PAGE=30`（同一次請求，零額外 API）；新增 `_recently_gathered_repo_urls()` 讀 `src/gathered_archive/` 近 14 天的 GitHub URL，`_window_should_skip()` 讓已抓過的讓位（失效模式回空集合＝回到舊行為，不會灌錯）；`_INVENTORY_SCOPES` 加 `skills in:name`（只進 C 窗，≥3000 星是品質過濾）；`INVENTORY_PER_DAY=3`。測試 `test_ab_window_rotation.py` 10 案例；`collection-scope.md` 同步。pipeline-change-check 基線：09-24 日報 68 則、六區塊 4/4/2/6/8/2，改後 149 份 digest 全數可解析、build 綠；連續 3 天留意 GitHub Search 條目數與新面孔比例。

## 2026-09-27（resolve_append_only 改部分解；scan_pending_verifications --dry-run 補說明與測試）

09-26 合併雲端週更 lint 時 35 檔衝突，僅 2 個是白名單內帳本，舊版「有白名單外衝突就整批拒絕」逼主編連這 2 個機械可解的也手工 union；改為白名單內照解並 `git add`、白名單外原樣列出不動，exit code 仍以白名單外有無衝突為準（純白名單衝突維持 exit 0）。web-publish Step 5 描述句同步。另：09-25 review agent 為量測重跑舊日期掃描，在 `data/pending-signals.jsonl` 留下 3 行標舊日期卻掃當日 wiki 的假紀錄（人工丟棄）——`--dry-run` 旗標其實早已存在，是沒被使用；本次補 docstring 說明量測用途，並加 CLI 端到端測試證明它不動真帳本。

## 2026-10-04（lint 待裁示處置：日報呈現、來源表口徑、被擋條目存檔、聚焦選材）

- **日報三件呈現缺陷**（10-03 冷讀者對抗輪）：缺「所以呢」、同一事實跨區塊重述（10-02 的 Mods 同檔五處）、版式不穩（💬 8→19 則、常設區塊時有時無）。format.md 新增「每則都要回答所以呢」與「版式穩定」兩節；selection.md「聚焦防重複」擴成跨區塊「一件事只講一次」；新增 3a-4 閘 `check_digest_layout.py`（不同區塊說明句漢字連續 12 字相同即判重述，以 62 份日報回溯校準：樣板句最長 8 字，不誤擋）。
- **來源表口徑**：標頭文章數（去重篩選後候選）與來源表條數（原始抓取）兩口徑擺在同一份檔，10-02 讀成 59 對 99。來源表改由 `digest_source_table.py` 產生「抓到｜進候選｜刊出」三欄，進候選合計＝標頭；第三欄維持原始抓到數，保住 lint 6e 與 build_web。
- **gathered_archive 存被擋條目**：缺席偵測（inquiry Q2）結構上無法逐條判「擋得對嗎」。根因不在 `archive_gathered.py`（它忠實複製），而在上游：`gathered_items.json` 只寫過完 dedup／relevance filter／emitted-cache 三層後的條目，三層丟棄只進日誌。三層各加選用 `dropped` 出參，`main.py` 寫 `blocked_items`（帶 `blocked_by`／`blocked_detail`），歸檔補 `archive_schema: 2`；`items` 格式不變，約 +33 KB／日。10-04 以前舊副本無此欄，Q2 只能驗數字。
- **web-publish 3g 清單**：Phase A 回報不帶 3g 輸出，完成摘要的清單無輸入來源；改由寫摘要者自己重跑 `scan_expiring_deadlines.py`（唯讀、exit 恆 0）。
- **聚焦選材校準**（2026-10 月度校準，回看 08-29~09-04）：命中率 39.3%（11/28），前兩次 76%／73.7%。主因是同一事件重複登聚焦（Sony 案 08-30、08-31、09-01 連三天，後續 30 天 0 件；4 組共 9 條）與單次官方公告標重大事件（0/4 存活）、版本小功能（0/2）。selection.md 加三條：無新數字／新動作的重述不進聚焦（連 [持續追蹤] 也不行）、[重大事件] 單次公告／狀態頁事件門檻、版本小功能歸 🔧。下輪複核：若「重複登聚焦」仍 >2 條／週，判為流程執行問題而非判準不足。

## 2026-10-08（pipeline 跨機互斥鎖）

- **起因**：使用者問「手動跑 pipeline 會不會影響雲端排程」。`Step 0b：冪等閘` 只在開跑瞬間看日報存在與否；本機跑到一半時雲端班次開跑（12／17／22 UTC），兩邊都判「還沒有」，各產一份日報與 wiki，後推者撞衝突、wiki 重複條目要人工挑。使用者裁示做雙向 mutex。
- **做法**：`scripts/pipeline_lock.py`，鎖放在遠端分支 `pipeline-lock`（非 master，不觸發網站部署）。搶鎖／放鎖各推一筆空樹 commit，靠 git 快轉檢查當 compare-and-swap（同時搶時後推者 non-fast-forward 被拒），不用 force、不刪分支（專案 hook 禁止）。HELD 逾 3 小時視為死班可接手（與 news-console 死班判準同值）。搶到後再看一次 origin/master 的 `news/<日期>.md`，別人剛做完就放鎖回 4。不做同 clone 重入：同一 clone 可能開兩個本機 session、共用權杖檔。
- **接點**：`news-digest` 0-3（新鮮度與原料健檢之後、動筆前取得；等料中止的班次不碰鎖）、`web-publish` Step 6（寫完 log 放鎖，所有結束路徑）。news-console 把 `pipeline lock held` 中止視為設計內讓位、不亮紅燈。
- **驗證**：`src/tests/test_pipeline_lock.py` 7 案（bare 遠端＋兩 clone：持有擋、放了可搶、逾時接手、同時搶後推者輸、日報已在 origin 回 4、未持有 release 不動遠端、非鎖訊息不解析）；對真實 GitHub 遠端煙霧測試 acquire→二次 acquire 被擋→release 通過。

## 2026-10-23（news-digest「所以呢」三問加成四問）

`.claude/skills/news-digest/references/format.md` 每則說明句末分句原只回答「影響誰／該做什麼／為什麼是今天」，範例全是「會撞到、先別升、不必動」的風險視角，記者會照範例寫。2026-10-20 目標讀者改為「有什麼新功能、值不值得用」後，加一問「值不值得用」（範例「想省 token 的人現在就能開」「只有 Max 方案拿得到，Pro 先不用管」），「影響誰」補一個非故障型範例。`build_reader_digest.py` 原樣搬運，不受影響。

## 2026-12-22（規則瘦身：雲端手冊）

`docs/cloud-runbooks/` 五份手冊由 4.27 萬字縮到 3.48 萬字。操作步驟、指令、失敗處置、心跳與 push 規定全數保留，只搬走事故敘述、日期戳與重複說明。搬出的內容：

- **薄殼規約的起因（`_shared.md`）**：2026-07-25 review 發現舊 trigger prompt 把步驟編號寫死，而舊 daily prompt 的列舉裡沒有 `Step 1c`（2026-07-13 漏失 25 則新聞後才補的防線）；雲端沒漏做只是因為 agent 讀檔時順著往下做。
- **環境補丁（`_shared.md`）**：`python-dotenv`、`feedparser`、`sgmllib3k` 三個缺口自 2026-07-14 起每次雲端執行都復現（07-14、07-21～07-24 至少五次），原本靠當場手動修；`sgmllib3k` 的 `setup.py install` 在 Python 3.11 觸發 distutils 錯誤，讓整包 `pip install -r` 失敗。2026-09-30 加 git 分支歸位（容器起跑 HEAD detached、本機 `master` 停在舊快取）。2026-10-07 映像不再預裝 `requests`，10-08 在雲端環境設定指令碼補上四個套件。
- **egress（`_shared.md`）**：網路存取分 None／Trusted／Custom／Full 四級（官方文件 `cloud-environments.md#network-access`），2026-09-12 改為探測式，理由是寫死「雲端一律跳過」的條文在環境改好之後不會自己好起來。
- **STARTED／心跳（`_shared.md`）**：2026-07-25 weekly lint 無聲失敗、死因不可考，07-27 加開跑標記與「no-op 也寫心跳」。
- **三班制（`daily.md`）**：GitHub 排程的派工延遲量到過 +16.4 小時；三班制取代 2026-08-29 短暫用過的「單班 + 11.6 小時緩衝」，那個緩衝在常態日是空等，讓送達由台北 21:00 變成隔日 06:00。
- **目標日期取自時鐘的裁決（`daily.md`，2026-08-29）**：曾讓目標日期取自資料（先 `gathered_items.json`，後 `gathered_archive/`）以補所有缺日。前者無效（延遲那批會被隔天抓料覆寫）；後者代價太大（壞掉的 archive 卡死其後日期、舊日報晚於新日報上站讓 wiki 逆序 prepend、多目標迴圈與單一 push 牴觸）。補跑的內容價值是零：`check_gap_lookback()` 在昨日缺件時把回看窗拉到 50 小時（08-29 的抓料含 13 則 08-28 發布的條目）。根因是消費者的緩衝小於生產者的實測變異。
- **`daily.md` 步驟表內的事故註記**：單槽檔 2026-08-29 現場停在 08-28；2026-07-14～07-24 雲端每日 emitted-cache 確認率幾乎為 0（漏 commit）；07-18～08-14 雲端無法載入自訂 `wiki-reporter-*` subagent_type，六次退回內嵌路徑，08-15 裁決轉正。
- **`weekly-lint.md`**：18 個日期戳移除；主編用 Opus 的理由（6 系列健檢、7b、6k 是判斷淺最吃虧處，2026-09-04 使用者裁決）；7b 淺 clone 靜默回空 2026-09-12 實際踩到；死鏈檢查 2026-08-20 移交 GitHub Actions（原本在雲端跑 `check_links.py` 會把全部連結誤判為死鏈）。
- **`watchdog-push.md`**：2026-07-31 web build 被跳過那次 GH watchdog 正確紅燈，但失敗信混在其他通知裡，使用者隔天開 Obsidian 才發現。2026-09-27 17:00 班撞帳號 5 小時用量上限（HTTP 429）連 ABORTED 都寫不出，靠 22:00 班補上；回溯另找出 09-02、09-14 兩次同樣死在 17:00 班。2026-08-11 routine 撞上手動大量推送、rebase 失敗，日報＋ingest 做完卻停在分支兩天。
- **`README.md`**：2026-07-12 文件記載的 trigger ID 不存在、routine 連兩天沒跑；2026-08-29 改點時本檔抄的五個 cron 全沒跟上，故不再抄 cron。自訂 subagent 探針經過：2026-09-12 雲端從 repo 根啟動、子目錄 `.claude/agents/` 不可用，促成專案分割為獨立 repo；2026-11-01 第 21 波頁面健檢開工探針實證可直接派 `wiki-reporter-features`。停用探針改列成表。
- **新增一句（`_shared.md`）**：「無論成功／no-op／中止」條末註明 `watchdog-push.md` 的安靜路徑是例外，原本兩檔字面互相牴觸。

## 2026-12-22（規則瘦身）

使用者：「整體週報是否有沒必要的規則，不然我怎麼都需要一直提醒」「日報和 wiki 的規則也一起重構」。比照 `docs/rules-changelog/weekly-report.md` 同日兩段的原則，精簡每日 pipeline 六個 skill（`.claude/skills/news-gather/`、`.claude/skills/news-digest/`、`.claude/skills/news-pipeline/`、`.claude/skills/reader-digest/`、`.claude/skills/web-publish/`、`.claude/skills/reader-note/`）。步驟編號、步驟標題、節名、指令、log 字串、機械契約字串表一字未動；沒有刪任何行為規定。整組 8.15 萬字 → 6.5 萬字。兩張機械契約表、指令區塊與完整路徑佔去大半，這組在 2026-09-13 拆 skill 時已整理過一輪，能砍的比週報少。

**從條文搬到這裡的理由與經過（條文只留做法）：**

- `news-gather`「本機與雲端的行為必須一致」：判斷標準的反例見本檔 2026-07-25 A。`Step 0b：冪等閘` 會被觸發的情境是手動觸發撞上排程、當日已補跑過、前次日報已產出但後段失敗；日報覆寫還能重生，wiki 重複條目要人工逐頁挑，所以排程模式中止。
- `news-gather` Step 1a 歸檔：`src/gathered_items.json` 不按日分檔，日報沒產出那天的原料隔天被蓋掉、來源視窗又已滾過去，那天就永久漏了。Step 1c：2026-07-13 曾因日報未產出導致 25 則新聞永久漏失；確認結果不進 git 的後果見本檔 2026-07-24。
- `news-gather` 補跑四點：還原 `src/gathered_items.json` 的時機太早會讓 Step 1c、Step 2 讀到錯的日期，太晚會讓 push 重試失效，所以只寫在 `web-publish` Step 5 一處。重抓的回看窗最多 50 小時，`--date` 補跑以「目標日 00:00 UTC 到現在」為窗再裁切回目標日，超過兩三天基本上補不回來，這是來源特性。補跑不套跨日去重快取是 `main.py` 明文（否則拿今日快取誤刪過去項目）。
- `news-digest` 0-1：本機剛跑完 Step 1a 時這道檢查必然通過，它保護的是 replay 路徑。0-2：新鮮度防線擋不住「抓到但殘缺」，10 個來源掛 9 個仍會生出看似正常、實則偏食的日報並沉澱進 wiki；門檻依 07-10~07-24 實績設在腳本。3e：預告掃描放在選材之後的理由（確認偏誤、月度校準獨立性）條文留一句，其餘見本檔 2026-08-02 前後各段與 registry 該配對的說明。
- `selection.md` 檔首：2026-07-25 與 2026-09-03 都發生過規則被原樣印進日報，所以有禁詞清單。聚焦跨日規則原有五條互相補丁（10-04 月度校準後加的「無新數字不進聚焦」與原第一條重複），合併成「先問多了哪個數字、狀態或動作」一問三分支；月度校準漏掉的型（Pentagon 供應鏈、IPO／S-1）是「反向」那條的來由。五條標籤門檻的校準依據（存活率樣本、下輪複核時點）見本檔 2026-10-04。`[N]` 腳注退場：5 分鐘讀者不會跳到檔尾再跳回來（2026-09-04 冷讀者實測），舊檔不回溯。
- `selection.md` 專頁雷達不套 Claude 關聯門檻：2026-08-05 Jeff Dean 等人離開 Google 創辦 Discovery Loop，因標題不提 Claude 漏了 8 天。存量盤點條目：原有四個正反例（原樣照抄前綴、整段刪掉、用「萬」），濃縮成一句規定加一個正例；星數不用「萬」是因為兩種計數法混用讀者無法橫向比。
- `format.md`（日報）：💰 排在媒體報導之前，冷讀者實測它排倒數第三時是「全篇最被低估的一條」。版式穩定的理由（區塊時有時無讀者分不出「今天沒有」與「改版了」；某區一天 8 則隔天 19 則）與生效日（2026-10-05 以後的日報，舊檔不回溯）。來源表三欄並列是為了解釋「標頭 59、表格加總 99」「表上 Reddit 10 條、正文 0 則」。多來源欄的教訓見本檔 2026-08-15。檔尾「選材門檻」附錄與「今日聚焦參考連結」清單已廢除。
- `web-publish` Step 4：修復迴圈的理由（擋下就放棄等於用「讀者今天看不到網站」懲罰一個格式瑕疵）見本檔 2026-08-26；gate 取代「測試失敗一律跳過 build」的理由見 2026-07-31。`enrich_attribution_publisher.py` 的背景：記者回報的 slug 只有斜線前半段，`google-news` 底下有 250 多家出版者。
- `web-publish` Step 5：GitHub Actions 排程實測延遲過 2 小時 42 分，時間緩衝不保證不撞；本 repo `rebase.autoStash` 為 false，工作樹髒時 `pull --rebase` 被前置檢查拒絕；雲端容器起跑時是 detached HEAD、本機 master 停在舊快取（2026-07-14、2026-09-29 實例）；append-only 自動解的起因見 2026-09-02、部分解見 2026-09-27；`emitted_items.json` 有兩個寫者（Actions 加入未確認條目、pipeline 翻確認欄位）。
- `news-pipeline` Phase B：巢狀背景下記者完成通知送到最上層 session 的實證見本檔 2026-08-29。Phase C 不派 agent 的理由（四段指令加一行 log，派 agent 的成本全在讀測試輸出）見 2026-09-24。
- `reader-digest`：投影設計的判準與取捨見本檔 2026-09-12、2026-09-13 丙；聚焦漏收 WARN 是乙版放棄的「記者漏收」保險的機械版。

**改成一句指向程式的：** 跨區塊重述的「連續 12 個漢字相同」判法（`scripts/check_digest_layout.py`）、聚焦跨日重登的字面比對（`scripts/check_focus.py`）、`scripts/pipeline_lock.py` 的機制與逾時判準、讀者版格式閘逐項檢查內容（`scripts/check_reader_digest.py`）。

**版面調整（不改行為）：** `web-publish` Step 6 的各情況 log 行由清單改成表；`push 失敗重試（強制）` 與「放行後依序執行」由粗體行改為小標；`reader-digest` 步驟 1 的 WARN 處置改成表。`.claude/skills/reader-note/SKILL.md` 未動；`.claude/skills/news-pipeline/references/dispatch.md` 只縮了兩句引言，prompt 本文未動。

## 2026-12-22（編輯台檢討：聚焦掉條、典藏摘要、官方變更漏站、index 上站——全部改程式，條文只動兩句）

九部門檢討，編輯台守門人報告的四項。都是「讀者看到的東西壞了、markdown 與測試全綠」。

- **聚焦掉條。** `scripts/build_web.py` 的 `FOCUS_RE` 要求標籤後有空白，`**[持續追蹤]**（續 12-21）` 這種寫法整則被丟、沒有錯誤訊息；09-25、10-06、12-22 各掉一則（全庫聚焦 970 → 973 則）。regex 改為容忍沒有空白，並明確擋掉兩種不是聚焦的行（標籤後接冒號的定義句、整行只有粗體的小標）。07-17、07-18 報告寫「各少 2 則」，查證後不是掉條：那兩天把「選材門檻」說明文字寫進了聚焦區，建置程式不收是對的，兩天各 5 則沒有變。寫入端 `scripts/check_focus.py` 加第 0 項：聚焦區每一行都要是建置程式認得的聚焦行，直接匯入同一條 regex；07-17、07-18 列入 `FORMAT_GRANDFATHERED`（`news/` 唯讀）。測試：全部日期「手數的聚焦條數＝網站資料的 `focus` 數」。格式契約（`.claude/skills/news-digest/references/format.md`）沒有動。
- **典藏摘要。** `attach_reader_digests` 用讀者版第一頁（站內連結數最高的頁）蓋掉聚焦第一則，12-22 Opus 5.6 發布日的典藏列寫的是「旗標清單連續第八版異常」。改成當日有聚焦就留聚焦第一則；`.claude/skills/reader-digest/references/format.md`「不寫總結句」一條同步。
- **官方變更漏站。** `news/` 的 🔧、💰 兩區不上站（2026-09-12 裁決），12-22「Opus 5.6 預設要求資料保留，ZDR 帳號直接回錯誤」歸因帳本登記在 `feature-radar`，頁上卻沒有，`daily/` 與 `wiki/` 都是 0 命中。`scripts/build_reader_digest.py` 加 WARN：兩區裡連到官方一手來源（claude.com、anthropic.com、`github.com/anthropics`、官方 npm 套件）的條目，在 wiki 讀者頁與既有日報都找不到就點名。算「找得到」的證據：來源連結在正文；或標題的版本號／issue 號／CVE 全部在正文；或內文反引號識別字全部在正文（至少兩個，或單一個 12 字元以上）。歸因帳本不算證據（這次就是帳本有、頁上沒有）。媒體與社群貼文不查——記者本來就可以判斷不收，點名只會讓 WARN 沒人看。以 11-01～12-22 回放：201 則官方條目點名 9 則，12-22 恰好一則。`.claude/skills/reader-digest/SKILL.md` WARN 處置表加一列。
- **index 上站。** `ROOT_PAGE_NO_PRODUCT` 把 `wiki/index.md` 排除，`#/wiki/index` 顯示「載入失敗：index.json」。改為產出 `index.json`，形狀與 overview 等根層頁相同，內文略過 H1 到第一條 `---` 之間給 agent 看的標頭（`ROOT_PAGE_SKIP_HEADER`）。
