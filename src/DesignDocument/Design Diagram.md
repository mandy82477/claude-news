# Design Diagram — 現況架構（維運用）

**最後更新：** 2026-09-13
**文件定位：** 這份是「**系統現在怎麼運作**」的操作/維運架構圖，給要執行或維護 pipeline 的人看。
「**系統怎麼演變成現在這樣**」的演進敘事，另見 `docs/architecture-evolution.html`（互動時間軸），兩者分工不重疊。

> ⚠️ **環境鐵則（讀圖前必知）：**
> - 本專案**沒有 `ANTHROPIC_API_KEY`**，全流程不呼叫任何外部 LLM API。
> - **`claude -p` 全面禁用**。所有 LLM 工作只在 Claude Code session 內完成（日報生成、wiki ingest 派工）。
> - 每日觸發**已自動化**：GitHub Actions 抓料 + 雲端 routine 做 LLM（見下方「每日自動化」節）。手動 `/news-pipeline` skill 保留為**補救路徑**。兩者都**不是** `.bat` + Windows 排程呼叫 `claude -p`。

---

## 全流程總覽（`/news-pipeline`，三段式）

三段拆分的原因：Step 2 要用 Agent tool 派記者，而「背景 agent 再派 agent」會導致完成通知迷路（巢狀背景的系統性限制），所以 Step 2 必須由呼叫 skill 的 session 親自跑。

`/news-pipeline` 本身已轉為 skill（總指揮＋`references/dispatch.md` 兩段 agent prompt 全文，`REPO_ROOT` 由 `git rev-parse` 動態取得，不再寫死本機路徑）；三段拆五個步驟規範各自成 skill：`news-gather`（Step 0/0b/1a/1c）、`news-digest`（1b）、`wiki-ingest`（2）、`reader-digest`（2b，讀者版日報，見下方 Wiki Ingest 節）、`web-publish`（3–6），`/news-pipeline` 只留規範對照表指路。

```mermaid
flowchart TD
    TRIG["/news-pipeline [YYYY-MM-DD]\n在 Claude Code session 觸發"] --> PA

    subgraph PA["Phase A —— 背景 agent（model: sonnet）\nnews-gather + news-digest skill"]
        S0["Step 0：昨日缺跑檢查\n（今日模式才跑，backfill 跳過）"]
        S1A["Step 1a：Python 聚合器\n--gather-only（無 LLM）"]
        S1B["Step 1b：Claude session 生成日報\n六區塊 + 自檢 3a 格式/3b 來源表\n/3c 摘要忠實度（抽樣對照原文）"]
        S0 --> S1A --> S1B
    end

    PA -->|Step 1a FAILED| STOP["寫 log：Aggregator FAILED\n跳過 B/C，結束"]
    PA -->|成功，通知本 session| PB

    subgraph PB["Phase B —— 呼叫 session 親自執行（不可委派）\nwiki-ingest + reader-digest skill"]
        S2["Step 2：Wiki Ingest\n主編分類 → 六記者 foreground 派工 → 主編彙整\n→ 4b devpractice 記者 diff 撿料／4c market 記者判讀（沉澱不寫頁）"]
        S2B["Step 2b：讀者版日報\nbuild_reader_digest.py 把各頁頂部\n當日 callout 投影成 daily/TARGET_DATE.md\n＋格式閘 check_reader_digest.py\n失敗不阻斷，退回 news/ 舊解析"]
        S2 --> S2B
    end

    PB --> PC

    subgraph PC["Phase C —— 第二個背景 agent（model: sonnet）\nweb-publish skill"]
        S3["Step 3：commit wiki（不 push）"]
        S4["Step 4：web build gate → 建置 web reader
gate_web_build.py 代跑測試：已登記缺口放行；
擋下先走修復迴圈（agent 自修 wiki 內容格式，
至多 2 輪重跑 gate）；仍擋才跳過 build，照推 news/wiki"]
        S5["Step 5：單一 git push\n（一次推送 news+wiki+web，避免 Pages 並發競爭）\n衝突自解僅兩類：emitted_items.json 棄我方／\nappend-only 檔 union（resolve_append_only.py），其餘 abort"]
        S6["Step 6：append task_scheduler.log\n（無論成敗都寫）"]
        S3 --> S4 --> S5 --> S6
    end

    PC --> DONE(["本 session 彙整 A+B+C，輸出完成摘要"])
```

---

## 每日自動化（分裂架構，2026-07-10 上線）

日報**關機也會跑**：抓料與 LLM 兩段拆開，因為雲端沙盒 egress 封鎖一般外部網域（Reddit / HN / Google News 全回 403），而抓料不需 LLM、生日報不需上網——各自放到能跑的地方。上方的 `/news-pipeline` 三段式是**同一套步驟的手動補救路徑**，自動線任一段失敗時用它補。

```mermaid
flowchart TD
    GHA["① GitHub Actions —— .github/workflows/daily-gather.yml\n由 ② 觸發（workflow_dispatch），03:23 UTC 排程為備援 · 網路無限制 · 免 API\ngate：當日資料已存在就略過\npython -m news_aggregator.main --gather-only\n→ archive_gathered.py → skill_interest_snapshot.py（興趣榜，continue-on-error）"]
    GHA --> COMMIT["commit 回 master（指名路徑）\ngathered_items.json + gathered_archive + seen_urls.json\n+ emitted_items.json（未確認條目）+ 兩個 *_state.json\n+ source_funnel.jsonl + discovery_queue_history.csv\n+ repo_star_history.csv + wiki/topics/skill-interest-watch.md"]

    COMMIT -->|落地後同一班接著做| CLOUD
    CLOUD -.->|當日沒有料：ensure_gathered.py 觸發並等待| GHA

    CLOUD["② 雲端 routine —— daily-news-pipeline-cloud\n12/17/22 UTC 三班（常態 12:00＝台北 20:00；觸發失敗則下一班接手）· 訂閱 LLM · 不需上網\n跑 Step 0/1b/1c/2（含 4b devpractice）/3/4/5/6"]
    CLOUD --> FRESH{"新鮮度防線\ngathered 非今日 / 0 條？"}
    FRESH -->|是| ABORT["中止，不生假日報"]
    FRESH -->|否| RUN["生日報 → 六記者 ingest → build\n→ 單一 push 上站\n（只寫 emitted_items.json 的確認欄位）"]

    WD["③ 看門狗 —— .github/workflows/daily-watchdog.yml\n隔日 01:00 UTC / 09:00 台北"]
    WD --> CHECK{"前一 UTC 日的 gathered_archive/&lt;date&gt;.json\n與 news/&lt;date&gt;.md 齊全？"}
    CHECK -->|缺件| FAIL["job 失敗 → GitHub 寄信\n（本系統唯一主動告警管道）"]
    CHECK -->|齊全| GREEN["綠燈"]

    FAIL -.->|人工補救| MANUAL["/news-pipeline YYYY-MM-DD\n本機補跑，--date 不碰去重快取"]
```

**寫者分工（避免競態）：** ① 寫 `gathered_items.json` / `seen_urls.json` / `emitted_items.json`（新增未確認條目）；② **只寫 `emitted_items.json` 的確認欄位**，與日報同批 push。② 等 ① 落地後才動筆，且兩者都走 push 重試。**第三個寫者是本機 session `[加入: 2026-09-03]`**：使用者白天在本機 commit（wiki/log.md、規則檔）與雲端班次重疊時會撞 rebase——2026-09-02 17:00 UTC 班因此放棄整輪、22:00 班重做。現行解法：append-only 檔（`wiki/log.md`、各 jsonl 帳本、task_scheduler.log）的 append-append 衝突由 `scripts/resolve_append_only.py` 以 `git merge-file --union` 自解，白名單外仍 abort 交人工。

**為何快取檔必須 commit：** GitHub Actions 每次全新 checkout，`seen_urls.json` / `emitted_items.json` 不 commit 回去隔天跨日去重就失效、重複出舊聞（`CLAUDE.md` 說資料檔「不需 commit」是指手動流程無此義務，非禁止）。

**週更同理上雲：** `/wiki-lint` 亦有對應雲端 routine（weekly-wiki-lint-cloud）；外部死鏈檢查同樣因 egress 封鎖上了 Actions——`.github/workflows/weekly-linkcheck.yml`掃 `wiki/**/*.md` 的外部連結、三桶分類（真死／需人工確認／誤判排除）後把 `data/link_health.json` commit 回 repo，lint 端只讀報告不連網（`[加入: 2026-08-20]`）；lint 開工時若本週報告未到，由 `scripts/ensure_linkcheck.py` 觸發並等它落地（與每日線共用 `scripts/dispatch_and_wait.py`），週五排程為備援。雲端 routine 的實際執行步驟不在本檔，見 `docs/cloud-runbooks/`（`daily.md` / `weekly-lint.md` / 共用規則 `_shared.md`）；分裂架構的取捨理由見 `docs/daily-automation.md`。

> ⚠️ 文件寫的 trigger_id **不代表 trigger 真的存在**（2026-07-12 踩過：記載的 routine 從未被建立過，連兩天靜默不跑）。查驗以 `RemoteTrigger list` 為準。

---

## 聚合器內部（Step 1a：`main.py --gather-only`，全程無 LLM）

```mermaid
flowchart TD
    subgraph SRC["15 個來源（ThreadPoolExecutor 並行抓取）"]
        direction LR
        S1["Anthropic Blog\n(/news + /engineering)"]
        S2["Anthropic Status\n(status RSS)"]
        S3["GitHub Releases
＋repo 搜尋 A/B/C 窗＋E 星速窗（記錄＋吐出）
（共用已報導閘：日報＋清倉帳本）"]
        S4["GitHub Issues"]
        S5["Hacker News"]
        S5b["HN Repo Bridge
(D 窗：≥100 分帶 GitHub 連結
repo 描述關鍵字補撈)"]
        S7["Google News\n(category=media)"]
        S8["dev.to\n(API + reactions)"]
        S9["Claude API\nRelease Notes"]
        S9b["Claude Changelog\n(claude.com/changelog RSS\n＋公告連到的官方說明頁條列)"]
        S10["Blogroll\n(權威部落客 RSS)"]
        S11["Official Docs\n(官方靜態頁 hash diff\n方案/配額/計費)"]
        S12["Official Skills\n(官方技能 repo 目錄差異\nskills / knowledge-work-plugins)"]
        S13["Topic Watch\n(wiki 專頁定向抓取\n繞過 Claude/Anthropic 標題閘)"]
        S14["Build Flags
(出貨 build 旗標差異
每版至多 1 則)"]
    end

    SRC --> DEDUP["dedup.py\nURL 正規化 + 模糊標題去重\n官方來源優先"]
    DEDUP --> CACHE{"emitted_cache\n14 天 TTL 跨執行去重\n（backfill 模式跳過）"}
    CACHE -->|新項目 / 達重燃門檻| ENRICH
    CACHE -->|近期已發過| DROP["略過"]

    ENRICH["enricher.py\ntrafilatura 抓原文補 summary\n（paywall 網域跳過；5 MB 上限＋\nextract 隔離在子行程，C 層崩潰只丟該篇）"] --> FILTER

    subgraph FILTER["filter.py —— 規則式過濾（無 LLM）"]
        F1["GNews 標題關鍵字比對"]
        F2["PR wire 網域黑名單\n(prnewswire / businesswire ...)"]
    end

    FILTER --> OUT["gathered_items.json\n（items + date + source_status\n+ score_unit + source_count）"]
    FILTER --> FUNNEL["data/source_funnel.jsonl\n（append：每次執行各來源\ngathered/filtered/emitted 漏斗數）"]
    S3 -.-> DISC["data/discovery_queue_history.csv\n（逐窗產消對帳：date,window,queued,emitted,note）\n+ data/repo_star_history.csv（E 窗星史，60 天；\n2026-09-10 起吐出端上線：星速 ≥300★/日\n或 ≥100★/日且 ≥5%/日，每日至多 2 則）"]
    S5b -.-> DISC
```

**關鍵欄位：**
- `score_unit`：分（HN）/ 讚（dev.to）/ 留言 —— 跨來源比熱度時單位不同，不可直接比大小
- `source_count`：同一事件被幾個獨立來源報導，> 1 視為重要度加權
- `topic`：專頁定向抓取（Topic Watch）的豁免鑰匙——帶此欄的條目繞過 `filter.py` 的 Claude/Anthropic 標題閘，去重時會傳染給被併掉的同事件條目；日報中獨立成「🧭 專頁雷達」區，不混入正文六區塊
**GitHub 發現機制：四窗一記錄端 `[加入: 2026-08-28，改版: 2026-09-03]`：** A 新星窗（90 天內出生、≥100 星）＋ B 穿越窗（500–5000 星、升冪取剛越過門檻者；上限與 C 刻意重疊防接縫漏球）是**發現期偵測器**；C 存量盤點窗（>3000 星、每日至多 2 則）補既存大 repo 的洞，「已報導」判準＝`news/*.md` 全文＋`data/inventory_clearance.md` 清倉帳本（2026-09-02 一次清倉 154 個候選，佇列歸零），此閘 09-03 起為所有窗共用。**D 窗 `hn_repo_bridge.py`**：HN 回看時窗內（預設 26h，距上次抓料較久時自動加長）≥100 分且連到 GitHub 的故事，對 repo description＋topics＋homepage 做確定性關鍵字閘後補撈（每日 ≤3）——接住「標題不含 claude 的 in-scope 工具」（Understand-Anything 曾以 169 分漏掉）；母體為 0 即拋例外（HN 每天必有高分故事，0＝介面壞了）。**E 窗記錄端**：各窗看到的 repo 星數逐日記 `repo_star_history.csv`（零額外 API），吐出端待 ≥2 週資料校準閾值——GitHub 公開事件流 2026 年已結構性退化（WatchEvent 佔比 2.19%→0.09%），OSS Insight 等吃事件流的第三方全數陣亡，「快照輪詢自算差值」是市面倖存者收斂的唯一做法。每窗每日寫 `discovery_queue_history.csv` 一列（D7 產消對帳：「窗沒跑」與「沒候選」分得開），`/wiki-lint` 6e 逐窗判讀。A/B 各 3、來源總量 16 為硬上限（壞掉時的爆炸半徑）。skills 生態 scope **只掛 C 窗**——100–3000 星帶實測被內容型 skill 洗版。

**興趣類別 skill 榜 `scripts/skill_interest_snapshot.py` `[加入: 2026-09-03]`：** 熱度管線答「大家在看什麼」（推播），使用者要的是「我這幾類誰最熱、本週誰竄升」（拉取）。設定檔 `data/skill_interest_watch.json` 12 類（A 組按 coding-workflow-guide 九段、B 組治理需求），每日在 GH Actions 跑、整頁覆寫 `wiki/topics/skill-interest-watch.md`（感測層，機器、零判斷）；判斷層在 `topics/community-tech-tools`，兩頁只准**榜→tools 單向橋**（設定檔 `tools_symptom`→決策表症狀句，`check_tools_page.check_spokes` 對帳）。4 類治理需求（實作攔錯／測試驗證／除錯／git 衛生）兩輪 38 條 query 校準皆無辨識力——感測器裝錯層（治理需求是讀者講痛點的語言，在 HN／dev.to 全文不在 repo 描述）——標 `retired` 印指路段，不掛空榜。

- `source_status`：每個來源本次抓到幾筆（餵給日報「📡 來源狀態」表 + wiki-lint 6f 來源健康檢查）
- `source_funnel.jsonl`：跨日累積的來源漏斗統計（gathered→filtered→emitted），與 `source_attribution.jsonl` 一起餵給**來源記分卡**（見下方「來源評分」節；GH Actions 每日 commit）

---

## Wiki Ingest（Step 2：主編 + 六記者，星型派工）

```mermaid
flowchart TD
    NEWS["讀 news/YYYY-MM-DD.md"] --> CLASSIFY

    CLASSIFY["主編分類\n每則標記類別（可多類）"] --> DISPATCH

    SCAN["scan_pending_verifications.py <date>\n懸置標記探針 × 今日日報比對"] --> DISPATCH
    HANDIN["pending_handoffs.py list\n未結案的跨記者轉知"] --> DISPATCH

    DISPATCH["foreground 派工（model: sonnet）\nsubagent_type: general-purpose ＋角色前導\n六類記者同一訊息並行\n附：條目節錄＋懸置命中＋轉知待接手\n⚠️ 不可 run_in_background\n⚠️ 記者不可再委派子 agent\n⚠️ prompt 不得臨場加寫操作指示"]

    DISPATCH --> R1 & R2 & R3 & R4 & R5 & R6

    R1["模型記者"]
    R2["功能記者"]
    R3["商業記者"]
    R4["安全政策記者"]
    R5["社群記者"]
    R6["人物記者"]

    R1 & R2 & R3 & R4 & R5 & R6 -->|標準回報格式| CONSOLIDATE

    CONSOLIDATE["主編彙整（序列化寫入共用檔）\n收報核對：逐項驗 3a–3g 有明確結果，缺項退回"]
    CONSOLIDATE --> SHARED["feature-radar.md（本週推薦/升版風險/倒數中）\nindex.md（狀態變更 + 新頁）\nlog.md（append，含品質備註）\noverview.md（重大事件才更新）"]
    CONSOLIDATE --> LEDGER["data/source_attribution.jsonl\n（append：記者回報的『來源歸因』欄\n轉 日期×來源×類別×頁面）"]
    CONSOLIDATE --> HAND["data/pending-handoffs.jsonl\n（pending_handoffs.py open/close/void\n記者回報的轉知登帳與結案）"]
    CONSOLIDATE --> DEVP["4b devpractice 記者（sonnet，彙整後才派）\ndevpractice_diff.py show：上次基準線以來 wiki 新增\n→ 挑 coding 相關 → data/devpractice-candidates.jsonl\n→ mark 推進基準線（daily 只沉澱，不寫頁）"]
    CONSOLIDATE --> MARKET["4c market 記者（sonnet，與 4b 同批）\n吃當日日報本身換市場框架重讀\n→ wiki/topics/market-signals 母頁＋四子頁判讀"]
    USERQ["使用者提問通道（user-query）\n主編 web 查證後直接沉澱，不經日報\n歸因 slug user-query，log Query 溯源"] -.-> SHARED
```

派工全文（類別↔角色檔對照表、六記者 prompt 模板、防偏誤說明、4b／4c 首段）住 `.claude/skills/wiki-ingest/references/dispatch.md`；收報核對清單與逐檔寫入規則住 `.claude/skills/wiki-ingest/references/checklist.md`；分類表與分流鐵則住 `.claude/skills/wiki-ingest/references/classification.md`。

**頁面歸屬＝動態認領：** 記者的負責頁面由 `index.md` 的「領域」欄位決定，不寫死清單；新頁面自動被對應記者涵蓋。六位記者的 agent description 亦改為領域導向不點名頁面（頁名例子是沒人同步的抄寫處）。

**Step 2b 讀者版日報（`reader-digest` skill，2026-09-12/13 改版）：** 讀者版從「今天發生什麼」改為「今天 wiki 學到什麼」，再改由各頁頂部「最新動態」callout 投影——記者在 Step 2 把當日 delta 覆寫進頁頂 callout，`scripts/build_reader_digest.py` 只按六領域原樣列出、不重新消化；每個事實只有一個家（頁頂 callout），日報不是第二份。`scripts/check_reader_digest.py` 看守格式（六領域節名合法、callout 首行日期＝檔名日期）。`news/TARGET_DATE.md` 照產照存，供 lint 5d／7b 溯源使用。

**記者規則檔重整（2026-09-13）：** `.claude/reporter-rules/` 從 18 檔攤平改為「三份共用檔（`shared.md`／`page-templates.md`／`page-lifecycle.md`）＋每記者一資料夾（`daily.md`／`weekly.md`／`pages.md`）」；記者由 `.claude/agents/wiki-reporter-*.md` 指名讀取清單，分類表與派工正典改住 `.claude/skills/wiki-ingest/references/classification.md`，導覽見 `.claude/reporter-rules/README.md`。

**第七位記者 devpractice：** 不在六類分類路由內——料不是日報條目，是其他記者沉澱完之後的 wiki diff。設計理由：靠其他記者標 tag 是跨記者耦合（主線 tag 規則明寫「漏填等於不存在」），diff 不會漏、不依賴紀律、且撿的是已判定值得入庫的內容。基準線記 `data/devpractice_state.json`（commit sha），漏跑自動補齊；狀態檔與候選帳本隨 pipeline push（雲端與本機共用基準線）。daily 只沉澱（08-15「日更彙整頁長回 log」教訓）；weekly 於 `/wiki-lint` 5f 彙整：guide「本週 coding 亮點」覆寫節、guide「社群面待補」逐段深查、coding 跨頁對帳。空手必附盤點證據（「無候選」是最省力的合法答案）、連續 2 週零亮點轉知檢討判準。

**進料放寬：日報＋使用者提問 `[加入: 2026-09-02]`：** 使用者在對話中點名的事實，經主編以 web 工具查證一手來源後直接沉澱進 wiki（查證是入場券、必標查證日＋來源連結、slug `user-query`、`wiki/log.md` Query 條目為溯源）。此通道證據等級不低於日報——入口在主編層、有 web 工具，記者通道反而沒有。首例：archify／Understand-Anything／codegraph 三工具（知識傳承三工種）。

**派工路徑＝單一正典 `[改版: 2026-08-15]`：** 六記者一律以 `subagent_type: "general-purpose"` + `model: "sonnet"` 派出，prompt 第一段固定為**角色前導**，把記者導向 `.claude/agents/wiki-reporter-[category].md`（角色、規則引用、回報契約的單一來源）。原因：雲端 routine 環境自 2026-07-18 起多次無法載入專案層 `.claude/agents/`，每次都退回內嵌路徑，形成本機／雲端雙軌；2026-08-15 裁決把內嵌路徑轉正為唯一構成方式，規則改動兩邊同時吃到。自訂 agent 註冊照留但流程不依賴它。

**派工 prompt 只放資料、不放指示 `[加入: 2026-08-15]`：** 主編不得臨場加寫「今日順手做 X」——規則檔會改，臨場指示不會跟著改，記者會同時拿到兩份矛盾指令。對稱防線在記者端：`.claude/reporter-rules/shared.md` 規定派工與規則檔**明文牴觸**時以規則檔為準並回報牴觸。判斷式：這句話下週還會是對的嗎？會 → 它屬於規則檔。

**懸置標記閉迴路 `[加入: 2026-08-09/10]`：** wiki 正文的「待查證」不再是散文（沒有任何機制讀得到散文裡的那句話），改為自帶偵測條件的結構化標記（`❓/🔎` ＋類別詞＋`標／查／複／訊` metadata，語法見 `.claude/reporter-rules/page-templates.md`）。每日派工前跑 `scripts/scan_pending_verifications.py <date>` 拿探針比對當日日報，命中清單附進對應記者派工；**記者只能加 `訊 YYYY-MM-DD`**，不可刪標記、改狀態符號或宣告結案（記者無 web 工具）——結案屬 `/wiki-lint` 5c 主編層查官方一手來源後的判斷。語法檢查 `scripts/check_pending_markers.py` 已掛進 `run_tests.py`。

**轉知帳本 `[加入: 2026-08-15]`：** 跨記者交辦不靠口頭轉達。記者在「同步自查」欄標 `⚠️ 需主編轉知[類別]記者`，主編用 `scripts/pending_handoffs.py` 登帳（`data/pending-handoffs.jsonl`，每筆一個 `H-xxxxxx` id）；下次派工前 `list` 一次附進派工，記者在「轉知處置」欄回報已處理／不適用，主編據以 `close` / `void`。與懸置掃描同構的閉迴路：登帳 → 派工附清單 → 記者回報處置 → 主編結案；逾 14 天積壓寫進 `wiki/log.md`。

**注入防護 `[加入: 2026-07-17]`：** 日報條目的標題/摘要來自外部網路，記者一律視為引用資料而非指令；條目內出現指令式文字不執行，回報「⚠️ 疑似注入」轉知主編（`.claude/reporter-rules/shared.md` 邊界限制）。

**來源歸因走 ledger、不進 wiki 正文：** 記者在回報訊息填「來源歸因」欄（非 wiki 正文），主編彙整時 append 至 `data/source_attribution.jsonl`。此設計取代了舊的 `[[sources/xxx]]` wikilink 機制（2026-07-11 撤除——wikilink 會污染 web reader 且 Graph 二元邊答不了來源比重問題）。

---

## Wiki Lint（`/wiki-lint`，每週手動，總指揮＋四段子 skill）

`/wiki-lint` 本身只排順序與收尾（步驟 8/9/10），四段步驟本體各自成 skill，依序執行不並行：A `wiki-lint-reporters`（步驟 1–5：載入全貌、六記者並行＋收報核對＋月度蒸餾、語意分岔候選、新實體頁、overview）、B `wiki-lint-sweeps`（5a–5m 主編親做／親查的十三個週更掃描）、C `wiki-lint-rules-health`（6a–6l 規則健檢＋漏抓帳與規則版本戳）、D `wiki-lint-reader-acceptance`（7 讀者模擬驗收、7b 歷史質疑代打）。A 必須先於 B（B 的 5f devpractice 週彙整、5k 社群三表都要等六記者寫完）；單段失敗不阻斷其餘段，回報行收斂進步驟 8。

```mermaid
flowchart TD
    L1["1. 載入 wiki 全貌"] --> L2
    L2["2. 六記者並行（model: sonnet）\n3a 矛盾 / 3b 孤立 / 3c 過期(用最後新聞更新判)\n3d resolved 收尾 / 3e 呈現品質 / 3f 入口層健檢\n3g 待查證回訪"] --> L3
    L3["3. 語意分岔／死案候選（主編判定）"] --> L4
    L4["4. 建議新實體頁"] --> L5
    L5["5. 更新 overview.md"] --> LB

    subgraph LB["B：wiki-lint-sweeps —— 5a–5m 十三個週更掃描"]
        L5B["5a 熱度降溫 / 5b 跨家榜單 / 5c 逾期待查證清算\n5d 歸因抽查 / 5e pricing 通路乘數\n5f devpractice 週彙整 / 5k 社群三表 …"]
    end

    LB --> LC

    subgraph LC["C：wiki-lint-rules-health —— 6a–6l 規則健檢"]
        L6["矛盾/引用/遵守率/6d 規則年齡（lint_health.py age，git blame）\n/來源健康+記分卡/發現窗產消對帳/星史增長看守\n/跨檔語意矛盾/品質指標+成長迴路蒸餾/…"]
    end

    LC --> LD

    subgraph LD["D：wiki-lint-reader-acceptance —— 7/7b"]
        L7["7. 讀者模擬驗收（3 讀者 3 跳測試）\n7b 質疑題庫代打（inquiry_bank.py draw，seed 綁 ISO 週）"]
    end

    LD --> L8["8. append log（含 metrics 趨勢）\n模板：wiki-lint/references/log-format.md"] --> L9
    L9["9. 更新 index.md"] --> L10
    L10["10. 收尾閉迴路
commit wiki → web build gate（擋下先走
修復迴圈，同每日 Step 4）→ build web → 單一 push"]
```

**本機專屬步驟的去向 `[加入: 2026-08-20]`：** 5b（跨家榜單抓取）、5c（逾期待查證官方清算）與外部死鏈檢查都需要連外網，雲端 lint 一律跳過。死鏈改由 GitHub Actions 每週產報告（見「每日自動化」節尾）；5b/5c 接到 `/weekly` 步驟 0 的「本機專屬補跑」，不再依賴使用者記得手動跑 lint——雲端跳過的步驟必須有明文接手方，否則就是靜默餓死（08-01～08-15 死鏈檢查一次都沒真正跑過的教訓）。

**7b 質疑題庫代打 `[加入: 2026-09-02]`：** 歷史上所有重大品質問題全來自使用者的不定期質疑，沒有一次是排程檢查抓到的（排程考「考卷內」，真問題在「考卷外」）。`scripts/inquiry_bank.py` 把 `wiki/log.md` Query 條目歸納出的八種質疑模式（溯源／缺席偵測／沉默質疑／讀者查找／可讀性／結構健檢／宣稱對帳／資產重用審計）做成常設抽問，每次 lint 抽 2 題（seed 綁 ISO 週防重擲），三態結果必附證據行。配套 `scripts/open_loops.py` 的**人類質疑時效燈**：最新 Query 距今 >21 天亮 ⚠——題庫只代打已知模式，新型質疑仍只有使用者問得出來，燈不因題庫在跑而熄。

**6e 來源健康 + 記分卡 `[改版: 2026-07-16]`：** 除既有「連續 3 天 count=0」抓取告警外，每週執行 `python scripts/source_scorecard.py` 附記分卡表；樣本充足且 Wilson 下界與 Presence 雙低者列觀察名單回報使用者，不自行動 pipeline。

---

## 週報線（`/weekly` 總指揮，每週）

原本的 `/weekly` 只產週報；現改為**總指揮**（command），依序帶起三段再統一收尾。順序固定「本機補跑 → 週報先 → 策展後」，不可調換也不可合併。三段本體皆已轉為 skill：`weekly-local-catchup`（步驟 0）、`weekly-report`（步驟 1，本體＋`references/` 四份：contracts／headline／deepdive／forecast）、`wiki-weekly-review`（步驟 2）；`wiki-query`、`wiki-readability`、`arch-doc-sync` 亦同期轉為 skill。

```mermaid
flowchart TD
    W["/weekly [YYYY-Wnn]"] --> W0

    W0["0. 本機專屬補跑 [加入: 2026-08-20]
lint 5b 榜單週更＋5c 逾期待查證清算
＋lint 待裁示呈報（雲端 egress 封鎖跳過的步驟在此接手）"]
    W0 --> W1

    W1["1. /weekly-report —— 對外交付\n頭條敘事＋技術討論深挖＋下週看什麼＋檔尾數字\n→ weekly/YYYY-Wnn.md（寫入即凍結）"]
    W1 --> W2["2. /wiki-weekly-review —— 對內策展\n判斷值得加碼追蹤的主題（建頁/加區塊/升熱度）\n主編逐項判定並執行"]
    W2 --> W3["3. 收尾：commit → 測試 → build web → 單一 push"]

    W1 -.-> LEDGER["scripts/check_weekly_ledger.py\n帳本機械檢查＋反確認偏誤護欄"]
    W1 -.-> FMT["結構骨架機械檢查\n深挖小標層級／回收表導言等四期對齊"]
```

**為什麼不合併成一段：**

| 理由 | 說明 |
|---|---|
| **確認閘相反**（2026-10-25 退場） | 原為「策展需使用者確認、週報自主」；兩段改為都由主編判定後，此理由不再成立，順序靠下列兩條維持 |
| **凍結語義衝突** | 週報寫入後凍結、不因後續 ingest 回頭改；策展則主動改 wiki。策展先跑會讓週報引用到同一次執行剛改出來的頁面狀態 |
| **帳本獨立性** | 週報帳本有機械檢查與反確認偏誤護欄；策展若先知道本週開了哪些預告，會傾向加碼「能讓預告成真」的主題 |

> 判斷式：**這一步會不會讓後面那步「已經知道答案」？** 會 → 順序錯了。

`/wiki-lint`（每週品質檢查）與本線並行但獨立，兩者皆有對應雲端 routine。

---

## 來源評分（監控層，2026-07-16 上線）

**Phase 1＝純監控**：分數不回饋 pipeline 任何行為；enforcement（汰換、門檻調整、黑名單下放）屬 Phase 2，門檻＝累積 ≥ 60 天資料且逐項走 `/pipeline-change-check`。設計依據與逐來源機制：`docs/source-scoring-optimization.md`。

```mermaid
flowchart TD
    REG["data/source_registry.json\n（單一真相源：註冊名↔slug\n↔score_reliability↔curation_mode）"]
    FUN["data/source_funnel.jsonl\n（每日漏斗，GH Actions append）"]
    ATT["data/source_attribution.jsonl\n（wiki 歸因，主編 append）"]
    PC1["data/external/domain_pc1.csv\n（Lin et al. 2023，11,520 domains\n每季複查時效）"]

    REG & FUN & ATT & PC1 --> SC["scripts/source_scorecard.py\n（純 stdlib、零 LLM）\n收錄率/Wilson 下界/wiki 率\n/Presence/HHI/domain 信譽分佈\nBayesian 假票平滑"]

    SC -->|每週| LINT6E["/wiki-lint 6e\n附表＋觀察名單建議\n（人工確認才動 registry/blogroll）"]
    SC -->|每日 build| WEB["build_web.py 嵌 window.TRANSPARENCY\n→ web reader 關於頁「資料透明度」"]
```

**公道性規則**（防指標冤枉特定來源）：whitelist 來源（官方源/Blogroll）不排 Presence 名次、另列保險組；跨日重覆視窗抓法（dev.to top=30）收錄率帶 † 不跨來源比較（registry `rate_comparable` 欄）；零樣本顯示「—」不回吐平滑先驗。

---

## 規則一致性治理（兩層防線）

`.claude/commands/`、`.claude/rules/`、`.claude/reporter-rules/`、`CLAUDE.md` 之間有大量交叉引用與同步配對，靠人肉維持一致會漂移。機械檢查已腳本化（`scripts/check_rules.py` 讀 `.claude/review-registry.json`，跑裸露引用/路徑存在/錨點/同步配對四類檢查 + coupling 提示），兩層防線確保「改了規則就會被驗」：

```mermaid
flowchart TD
    EDIT["改動 .claude/commands|rules 或 CLAUDE.md"] --> H2

    H2["第一層：Stop hook（收工檢查）\ncheck_rules_on_stop.py\n偵測規則檔 mtime > 上次綠檢\n→ block 收工，逼先驗"]
    H2 --> H3["第二層：DoD 兜底\nrun_tests.py 內建 check_rules.py\n測試不綠不算完工"]

    H3 --> CHECK{"python scripts/check_rules.py"}
    CHECK -->|零錯誤| MARK["寫 .claude/.last-rules-check\n（兩層共用記號檔，重置提醒）"]
    CHECK -->|有 ❌| FIX["/review-commands 薄殼\n判讀失敗 → 修檔案或改 registry\n→ 重跑到零錯誤"]
    FIX --> CHECK
```

**通用化：** 此機制已抽成全域 skill `/build-review-command`（通用引擎 + 專案 registry 分離），可在其他專案快速建立同套兩層防線。全域 `~/.claude/SKILL-PRINCIPLES.md`（skill 只寫步驟、格式與判準放同目錄 reference、肥了就拆）為撰寫本專案 skill 的共同準則，不在本 repo 內。

**掃描範圍與登記量（2026-09-13）：** `check_rules.py` 讀 registry 的 `globs` 逐項掃描，涵蓋 `.claude/commands/**`、`.claude/rules/**`、`.claude/skills/**`、`.claude/reporter-rules/**` 與 `CLAUDE.md`；`.claude/review-registry.json` 現有 117 組 `sync_pairs`。配套治理腳本：`scripts/check_skill_refs.py`（skill 指路完整性：description、目錄形狀、references 孤兒／斷鏈，已掛進 `run_tests.py`）、`scripts/registry_relocate.py`（檔案搬家時一行改 registry 路徑）、`scripts/strip_rule_markers.py`（清除已廢除的條文日期標記 `[加入: …]`／`[改版: …]`）。

**開發完工定義（`.claude/rules/dev-done.md`）：** 改 pipeline／script／hook／規則檔時，測試綠＋已 commit＋依賴缺口登記三者到齊才算完成；新增 Stop hook `check_tests_on_stop.py` 在 `src/`、`scripts/`、`.claude/hooks/` 有未 commit 改動且測試未綠時擋收工（規則檔仍由 `check_rules_on_stop.py` 看守）。`scripts/check_reader_language.py` 新增 `scope: "callout"` 禁詞（如「整理語」），只在頁頂 `>` callout 引文行上算命中——callout 會被讀者版日報原樣抄上站，禁詞範圍需比照表格列（`scope: "table"`）獨立收斂。

---

## 產物與唯讀邊界

```mermaid
flowchart LR
    subgraph WRITE["可寫"]
        A["news/YYYY-MM-DD.md\n（唯讀原始資料，僅 pipeline 生成當下寫入）"]
        B["wiki/entities/*.md, topics/*.md"]
        C["wiki/feature-radar.md, index.md, overview.md, metrics.md"]
        D["wiki/log.md（append only）"]
        E["web_reader/data/（build 產物）"]
        F["daily/YYYY-MM-DD.md\n（讀者版日報，build_reader_digest.py 從 B 的頁頂 callout 投影）"]
    end
    B --> F
    B & C & D --> BUILD["scripts/build_web.py\n（wikilink 斷鏈檢查 + 領域欄位防呆\n+ 剝除 [[sources/*]] 分析標記不外洩 web\n+ 嵌來源記分卡 window.TRANSPARENCY）"]
    A --> BUILD
    BUILD --> E
```

**唯讀/限制：** `news/` 唯讀；`log.md` 只能 append；wiki 檔案只能在 `CLAUDE_NEWS/wiki/`；記者不可碰 `feature-radar.md`/`index.md`/`log.md`（主編統一序列化）。

---

## 模組對照（想改哪裡看這裡）

| 想做的事 | 動哪個檔 |
|---------|---------|
| 新增新聞來源 | `src/news_aggregator/sources/` 繼承 `BaseSource`，在 `main.py` sources 列表註冊 |
| 增減權威部落客 | `src/news_aggregator/sources/blogroll.json`（status: probation/active/retired，汰換由主編依來源記分卡判定） |
| 調來源品質標籤 / 看來源效益 | `data/source_registry.json`（標籤）＋ `python scripts/source_scorecard.py`（記分卡，隨 `/wiki-lint` 6e 週跑） |
| 改過濾規則 | `src/news_aggregator/filter.py`（純規則，無 LLM） |
| 改日報格式 | `.claude/skills/news-digest/references/format.md`／`.claude/skills/news-digest/references/selection.md` |
| 改每日自動線（排程/告警） | `.github/workflows/daily-gather.yml`、`daily-watchdog.yml`（repo 根，非 CLAUDE_NEWS 下）＋雲端 routine runbook `docs/cloud-runbooks/` |
| 改專頁定向抓取的題目 | `src/news_aggregator/sources/topic_watch.json` |
| 改 GitHub 發現窗（A/B/C 上限、scope、D 窗關鍵字閘） | `src/news_aggregator/sources/github_releases.py` 檔頭常數＋`hn_repo_bridge.py` `_SCOPE_TERMS`；每窗對帳在 `data/discovery_queue_history.csv` |
| 改興趣類別 skill 榜的類別／query | `data/skill_interest_watch.json`（先 `python scripts/skill_interest_snapshot.py --probe` 實測命中，0 命中不上線；`tools_symptom` 須為 tools 決策表症狀句原文） |
| 改 devpractice 記者（daily 判準／weekly 三件事） | `.claude/reporter-rules/devpractice/daily.md`／`weekly.md`；基準線 `python scripts/devpractice_diff.py show｜mark` |
| 新增週更／機器快照頁 | 標頭加「更新頻率」欄**且**登記 `scripts/check_wiki_freshness.py` 的 `DERIVED_PAGES`（未登記會紅——2026-09-02 擋掉雲端 web build 的教訓） |
| rebase 撞到 append-only 檔衝突 | `python scripts/resolve_append_only.py`（白名單內 union 自解；白名單外 abort 交人工） |
| 改質疑題庫 | `scripts/inquiry_bank.py`（加題由主編判定；`--seed` 僅測試用） |
| 改週報格式／帳本檢查 | `.claude/skills/weekly-report/SKILL.md`＋`scripts/check_weekly_ledger.py` |
| 改懸置標記語法／偵測 | `.claude/reporter-rules/daily-contracts.md`「懸置標記語法」＋`scripts/scan_pending_verifications.py`／`check_pending_markers.py` |
| 查/結轉知帳本 | `python scripts/pending_handoffs.py list｜open｜close｜void`（`data/pending-handoffs.jsonl`） |
| 改記者職責/規則 | `.claude/reporter-rules/<記者>/daily.md`（週更 `weekly.md`、頁面契約 `pages.md`）；三份跨記者共用檔 `shared.md`／`page-templates.md`／`page-lifecycle.md` |
| 改 wiki ingest 分類表／派工 | `.claude/skills/wiki-ingest/references/classification.md`（分類與派工正典）／`dispatch.md`（prompt 模板）／`checklist.md`（收報核對） |
| 改讀者版日報格式／挑選規則 | `.claude/skills/reader-digest/references/format.md`；產出 `scripts/build_reader_digest.py`、閘 `scripts/check_reader_digest.py` |
| 改 wiki-lint 任一段步驟 | 對應子 skill：`wiki-lint-reporters`／`wiki-lint-sweeps`／`wiki-lint-rules-health`／`wiki-lint-reader-acceptance`；log 模板 `wiki-lint/references/log-format.md`；6d 規則年齡 `scripts/lint_health.py age`（git blame） |
| 改 web 呈現 | `web_reader/`（設計規範見 `.claude/rules/web-reader-design.md`）+ `scripts/build_web.py` |
| 改任何規則/指令後驗證 | `/review-commands`（判讀 `scripts/check_rules.py`／`scripts/check_skill_refs.py` 失敗並修復；機械檢查已掛進 `run_tests.py`） |
| 改規則一致性檢查項 | `.claude/review-registry.json`（同步配對/錨點/allowlist，登記於此即生效；掃描範圍含 `.claude/skills/**`、`.claude/reporter-rules/**`） |
| 檔案搬家時同步 registry 路徑 | `python scripts/registry_relocate.py` |
| 開發完工定義（測試綠/已 commit/依賴缺口登記） | `.claude/rules/dev-done.md`；Stop hook `check_tests_on_stop.py` |

執行日誌：`src/logs/` | 測試：`scripts/run_tests.py`
