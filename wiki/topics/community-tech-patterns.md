---
page: "topics/community-tech-patterns"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-16"
last_news_update: "2026-12-16"
status_main: "ongoing"
days_since_news: 0
parent: null
children: "['topics/community-cost', 'topics/community-guardrails', 'topics/community-integrations', 'topics/community-interfaces', 'topics/community-memory', 'topics/community-multi-agent', 'topics/community-skills', 'topics/community-tech-patterns-archive']"
page_role: "hub"
days_since_news_subtree: 0
inbound_links: 53
attribution_count: 280
attribution_last: "2026-12-16"
top_source: "github"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---

# Claude Code 社群工作流模式

**狀態：** ongoing
**領域：** 🌐 社群
**開始日期：** 2026-04-25
**最後更新：** 2026-12-17
**最後新聞更新：** 2026-12-17

> **記憶、規格驅動開發、創意工具三子頁各添一則；母頁未歸類添語音操作電腦 harness**（2026-12-17）
> - [[topics/community-memory]] 添 RooAGI/Membrick：只檢索「目前還成立」狀態的持久記憶層。
> - [[topics/community-guardrails]] 添 Druthulu/ProjectArchitect：想法到路線圖到完成專案的固定流程。
> - [[topics/community-creative-tools]] 添 PopostAI/popost：重製爆紅短影音與貼文的 agent 工具。
> - 母頁未歸類添 icodehq/icode-dive：語音優先、本機運行的多 agent 電腦操作 harness。

---

## 摘要

社群拿 Claude Code 玩出哪些做法、哪些已經站住腳、哪些還在試。二十一類做法依讀者會問的問題分成八個子頁，每頁有自己的目前結論與逐則證據，入口在下方「每一類做法住哪一頁」；本頁只留總覽：模式概覽表標每一類的成熟度與最後動態，「現在收斂到哪」寫跨類的結論。

已經定案的四類是 Skills 設計、Multi-agent 架構、CLAUDE.md 管理、Hooks 與自動化，定案的是四句話：隔離用 worktree、規則用 Hooks 強制、流程封裝成 skill、CLAUDE.md 寫規則不寫建議。還在試的十七類全數在 2026-10-01 起有新動靜（Agent 預算控制於 2026-10-23、可靠性測試於 2026-11-03、確定性 Agent 框架於 2026-11-07、跨 Repo 依賴可視化於 2026-11-06、安全架構於 2026-11-17 回到概覽表）。官方唯一一則一手依據是 Anthropic 2026-07-26 移除逾 80% Claude Code 系統提示詞那則，住 [[topics/community-tech-patterns-archive#2026-07]]。

已經收斂成方向的做法怎麼一步步走到今天、你現有設計可以回頭檢查什麼，見 [[topics/community-pattern-trends]]（那頁是策展過的結論，本頁與子頁是原始證據）。工具該裝哪個見 [[topics/community-tech-tools]]，**社群在吵哪些觀念、哪些吵出共識**見 [[topics/community-tech-discussions]]「現在吵到哪」，大型 codebase 的四條主線見 [[topics/community-large-codebase-workflow]]。

---

## 每一類做法住哪一頁

| 子頁 | 答什麼 | 收哪幾類 | 最後動態 |
|---|---|---|---|
| [[topics/community-multi-agent]] | 多個 agent 怎麼分工、隔離、協調；開到 10 個以上會怎樣、怎麼停下來；官方機制對照與缺口 | Multi-agent 架構、Agent 規模化、確定性 Agent 框架 | 2026-12-09 |
| [[topics/community-memory]] | 怎麼讓 agent 跨 session 記得專案、CLAUDE.md 怎麼寫才會被照做、context 怎麼不被撐爆 | 記憶與知識管理、CLAUDE.md 管理、Context 管理 | 2026-12-17 |
| [[topics/community-cost]] | 怎麼省 token、怎麼看見花了多少、哪種任務派哪個模型 | Token / 成本優化、模型使用策略、Agent 預算控制 | 2026-12-15 |
| [[topics/community-skills]] | skill 怎麼寫才會觸發、有哪些慣例與地雷、品質怎麼量 | Skills 設計、可靠性測試 | 2026-12-15 |
| [[topics/community-guardrails]] | 怎麼讓規則被強制而不只是建議、多 agent 的產出誰來審、怎麼防 agent 亂來或洩漏密鑰 | Hooks 與自動化、多代理 PR Review、規格驅動開發、架構邊界合約 | 2026-12-17 |
| [[topics/community-integrations]] | 社群接了哪些 MCP 與 plugin、MCP 斷線或逾時怎麼辦 | Plugin / MCP 整合 | 2026-12-16 |
| [[topics/community-creative-tools]] | agent 能不能接進影片剪輯、Blender 3D、遊戲引擎、音效與設計軟體 | 創意工具 Agent 整合 | 2026-12-17 |
| [[topics/community-interfaces]] | 能不能從手機控制、有沒有更好的終端機、怎麼看到 agent 正在做什麼 | 介面元件複用、行動裝置遠端控制、Agent 活動可視化、跨 Repo 依賴可視化 | 2026-12-14 |

一則做法若同時屬於兩類，住它第一個寫到的那一類的子頁；還分不出類的新做法，先放在本頁下方「技術彙整」的「未歸類」。

---

## 模式概覽

> 一類一列；「最後動態」是這一類最後一次有新做法進來的日期，「代表技巧」末的連結指那一則所在的子頁月份。

| 類別 | 代表技巧 | 成熟度 | 最後動態 | 核心概念 |
|---|---|---|---|---|
| ****Multi-agent 架構**** | Anthropic Projects、Claude Squad、ccteams、OtoDock、omnigent、intent 等（[[topics/community-multi-agent#2026-12]]） | ✅ 成熟 | 2026-12-09 | orchestrator 分派 ＋ 獨立 git worktree，防答案塌縮 |
| ****Skills 設計**** | BeautifulRust、boraoztunc/skills、claudeblattman、rederive 等（[[topics/community-skills#2026-12]]） | ✅ 成熟 | 2026-12-07 | description 自動觸發，把書籍與流程封裝成可複用 skill |
| ****Hooks 與自動化**** | PostToolUse 稽核、Git Hooks 品質門、精簡輸出外掛、排程自動化、super-board 等（[[topics/community-guardrails#2026-11]]） | ✅ 成熟 | 2026-11-28 | 強制執行勝過建議；CLAUDE.md 做偏好、Hooks 做邊界 |
| ****CLAUDE.md 管理**** | 精簡規則策略、Self-improving Rules、Gauge CLI、規則優先序對照實測等（[[topics/community-skills#2026-11]]） | ✅ 成熟 | 2026-11-21 | 寫成「規則」而非「建議」，CI 攔截違反架構的 PR |
| ****Plugin / MCP 整合**** | mcp-server-solidworks、claude-code-lsps、reverse-engineer-marketing 等（[[topics/community-integrations#2026-12]]） | ⚡ 活躍 | 2026-12-16 | 避免不必要的 context 載入；Claude Code 主導 MCP 工具鏈 |
| ****Context 管理**** | Just-in-Time @-file、Repo-as-Memory、nightshift、context antipattern 診斷清單、clipy 等（[[topics/community-memory#2026-12]]） | ⚡ 活躍 | 2026-12-11 | 即時取回優於預先載入；避免 context 過早飽和 |
| ****Token / 成本優化**** | MCP Code Execution、穴居人模式、ghostmode、leanprompt、Week Progress、cache-tax 等（[[topics/community-cost#2026-12]]） | ⚡ 活躍 | 2026-12-08 | HTML 轉 Markdown 降 80% token；快取不跨 session 是費用主因 |
| ****記憶與知識管理**** | claude-mem、projectmem、memory-forge-rs、avenoxbeyin、icm-architect 等（[[topics/community-memory#2026-12]]） | ⚡ 活躍 | 2026-12-08 | 跨 session、跨工具、跨機器的持久記憶協定；也有直接把資料夾結構本身當 agent 架構的取向 |
| ****模型使用策略**** | 分層模型、多模型路由、cheap-ag、antigravity-for-claude-code、jev-router、Atticus、HiRoute、GoModel 等（[[topics/community-cost#2026-12]]） | ⚡ 活躍 | 2026-12-02 | 依任務複雜度路由；社群轉載數字 46% 成本／96% 效能（非官方基準，見 [[entities/fable-5]]） |
| ****安全架構**** | Grepathy、OneCLI、agent-scan、safe-anything、外部沙盒等（[[topics/community-guardrails#2026-11]]） | ⚡ 活躍 | 2026-11-29 | 把 agent 與憑證、執行環境隔開，並追溯 agent 自己做的決策 |
| ****多代理 PR Review**** | 4-agent Code Review、對抗性審查、Read-Only Reviewer、interns-review-plugin、Venndetta 等（[[topics/community-guardrails#2026-11]]） | ⚡ 活躍 | 2026-11-28 | 架構師代理協調 ＋ 跨廠商模型交叉審查 |
| ****Agent 預算控制**** | allswebtech/hoprig、rbartoli/agent-usage-guard（[[topics/community-cost#2026-12]]） | ⏳ 新興 | 2026-12-12 | 以 hooks 在用量窗口超過門檻時防新 subagent，提前提示先壓縮再送出；或撞限後直接換供應商接續 |
| ****創意工具 Agent 整合**** | sprite-stacking、Universal-Dear-ImGui-Hook、TabRetake、cutaway 等（[[topics/community-creative-tools#2026-12]]） | ⏳ 新興 | 2026-12-15 | 把 agent 整合從程式碼場域擴到創作工具鏈 |
| ****規格驅動開發**** | spec-kit、ontology-driven-dev、Innei/ryugi、fast-anything、Elephant-Goldfish（[[topics/community-guardrails#2026-12]]） | ⏳ 新興 | 2026-12-11 | 先產出可審查的規格／計畫再讓 agent 依此實作（spec→plan→tasks→implement），取代直接下 vibe coding 提示 |
| ****行動裝置遠端控制**** | nanoclaw、fardesk、t3code、antigem、Termux 手機開發機 等（[[topics/community-interfaces#2026-12]]） | ⏳ 新興 | 2026-12-08 | 手機當 agent 控制介面，各自選不同傳輸層；10 月起也出現反向（agent 操作手機）取向 |
| ****可靠性測試**** | agnix、skill-validator、canary 失敗證據鏈、Hurdle 等（[[topics/community-skills#2026-12]]） | ⏳ 新興 | 2026-12-15 | agent 測試失敗時先分清是需求沒做到、還是測試寫得太綁死實作細節；也有第三方開源基準測試跨廠商對照模型 |
| ****Agent 活動可視化**** | claude-office、agent-office、ccdeck、Kettu、Frostbyte 等（[[topics/community-interfaces#2026-12]]） | ⏳ 新興 | 2026-12-07 | 把 agent 活動從純文字終端機輸出，改成遊戲化空間、並排視窗或人機共用任務板等不同視覺化呈現（推論） |
| ****Agent 規模化**** | 官方驗證方法論、20-instance 崩潰分析、agent-channels、Fleetlayer、localix-code 等（[[topics/community-multi-agent#2026-12]]） | ⏳ 新興 | 2026-12-07 | 逾 10 個並行 agent 需獨立 worktree ＋ orchestrator；官方指驗證迴圈才是前提 |
| ****介面元件複用**** | prismantis、Brainless、statuslin.es 等（[[topics/community-interfaces#2026-11]]） | ⏳ 新興 | 2026-11-25 | 把 AI coding 工具的介面美學封裝成可一鍵安裝的前端元件 |
| **確定性 Agent 框架** | AFK-surf/Comma、Agentic Orchestrator 混合架構（[[topics/community-multi-agent#2026-11]]） | ⏳ 新興 | 2026-11-19 | 自架、常駐、不設 session 邊界的通用 agent 框架，與把執行迴圈交給託管平台的取向相反 |
| **跨 Repo 依賴可視化** | Floorplan、Archify、Understand Anything、cross-repo blast radius 分析（[[topics/community-interfaces#2026-11]]） | ⏳ 新興 | 2026-11-06 | 多個 repo 的專案裡，用 Claude Code plugin 畫出跨 repo 的依賴與影響範圍圖 |

> 成熟度：✅ 成熟（社群廣泛實踐）／⚡ 活躍（持續演進中）／⏳ 新興（近期出現，尚在探索）

**四類已超過 60 天或算不出最近的動靜，原始條目仍在：**Agent 記憶保護（AGENTS.md 輸出持久化片段，最後動態 2026-10-08，已逾 60 天移出，原始條目見 [[topics/community-memory#2026-10]]）、Agent Loop 終止條件（Loop exit condition 設計模式，最後動態 2026-08-19，已逾 60 天移出，原始條目見 [[topics/community-multi-agent#2026-08]]）、Agent 版本控制（ADR 注入、架構決策文件先於實作，最後動態 2026-07-31，已逾 60 天移出，原始條目見 [[topics/community-tech-patterns-archive#2026-07]]）、跨環境 Agent 記憶（Core Memory Packet，代表技巧與「記憶與知識管理」重疊，已併入該列）。

**兩類仍在 60 天內、暫未列入概覽表：**架構邊界合約（HERO-Anti-OverDefense、ANMA YAML contracts、ISO 29148 規格驅動等，最後動態 2026-10-18，原始條目見 [[topics/community-guardrails#2026-10]]）、MCP 長 Session 穩健化（dev.to 三種隱性失效模式排查清單重新出現代表技巧，最後動態 2026-11-17，原始條目見 [[topics/community-integrations#2026-11]]）。

%% MCP 長 Session 穩健化出現新代表技巧，是否補回「模式概覽」表需比對現有 21 列留表優先序，留待 /wiki-lint 判定，2026-11-17 %%

%% 2026-11-28 lint 5k 複查：21 列最舊為 Agent 預算控制（2026-10-23，距今 36 天），無逾 60 天；表仍滿載。讓位候選為 MCP 長 Session 穩健化（⏳、最後動態 2026-11-17）。**主編裁決：不讓位，本輪表不動。** 留表優先序（成熟度 ＞ 最後動態 ＞ 實作數）是用來在「都夠格入表」的候選之間排序，不是用來判斷夠不夠格——MCP 長 Session 穩健化目前只有一篇 dev.to 排查清單、零代表實作，而本表每列都要填得出「代表技巧」那一格，沒有實作就填不出來。Agent 預算控制有實作（rbartoli/agent-usage-guard）且未逾 60 天退場線，留表。MCP 長 Session 穩健化留在表下，等它出現第一個代表實作、或與 Plugin／MCP 整合的證據合流時再評估。 %%

%% 2026-12-05 lint 5k 複查：21 列最舊為 Agent 預算控制（2026-10-23，距今 43 天），無逾 60 天、無合併；重算後 Hooks 與自動化、Token / 成本優化、模型使用策略、Agent 規模化、Multi-agent 架構五列最後動態與代表技巧已覆寫並重排。表下 Agent 記憶保護最後動態 2026-10-08（距今 58 天），2026-12-07 跨線，下一輪處理；MCP 長 Session 穩健化仍無代表實作，未有新證據，沿用 11-28 裁決。無讓位。 %%

%% 2026-12-12 lint 5k 複查：21 列最舊為 Agent 預算控制（2026-10-23，距今 50 天），無逾 60 天、無合併、無補位、表仍滿載。重算後 Skills 設計（12-04→12-07）、Multi-agent 架構（12-01→12-09）、Context 管理（11-02→12-11，錨點改 community-memory#2026-12）、創意工具 Agent 整合（12-04→12-11）、Agent 規模化（11-28→12-07，錨點改 community-multi-agent#2026-12）、規格驅動開發（11-22→12-11，錨點改 community-guardrails#2026-12）六列覆寫並重排。Agent 記憶保護最後動態 2026-10-08（距今 65 天）跨線，移出表下「60 天內」段、併入「逾 60 天」段。架構邊界合約最後動態 10-18（距今 55 天），2026-12-17 跨線。MCP 長 Session 穩健化仍無代表實作，沿用 11-28 主編裁決；無讓位。 %%

%% 未列入概覽表：表滿載，2026-11-22。架構邊界合約讓位給安全架構（主編採納 11-21 lint 5k 第一組；⏳→⚡ 成熟度較高、最後動態 11-17 較新，依留表優先序）。 %%

%% 未列入概覽表：表滿載，2026-11-14。Agent 記憶保護與安全架構讓位給重新出現代表技巧的跨 Repo 依賴可視化、架構邊界合約（同為 ⏳，最後動態較新），依 pages.md 第 1 條留表優先序。確定性 Agent 框架補位 1 列。 %%

---

## 現在收斂到哪、哪些還在試

- **已經定案的四類**（Skills 設計、Multi-agent 架構、CLAUDE.md 管理、Hooks 與自動化）：隔離用 worktree、規則用 Hooks 強制而非建議、流程封裝成 skill，近三個月沒出現反對意見。
  **接下來看什麼：** 各子頁之後的新做法是否還在複述這幾句，複述停了就是真的定案。
- **多 agent**：隔離已定案，隔離之後誰先合併、誰驗收還沒有官方答案，社群自己補。見 [[topics/community-multi-agent]]「目前結論」。
- **記憶、CLAUDE.md 與 context**：方向收斂成兩層（官方 auto memory＋把決策寫回 repo），工具與格式還沒收斂。見 [[topics/community-memory]]「目前結論」。
- **成本控制仍是多 agent 最大的未解項**：四個平行子代理耗掉約 200 萬 token（[[topics/community-multi-agent#2026-08]]），但把純 I/O 工作路由給便宜模型可降 90% token（[[topics/community-cost#2026-09]]）。
  - 同一個問題兩個相反答案，還沒收斂。官方數量級參照見 ⟨Q-06⟩：多 agent 系統約耗一般對話 15 倍 token。
- **Skills**：觸發寫法是最大的地雷，慣例與地雷整理在 [[topics/community-skills]]「慣例與地雷」。
- **規則、把關與安全**：強制勝過建議；「檢查型」與「強制型」把關的分界與各自破口見 [[topics/community-guardrails]]「目前結論」；agent 因一句模糊指令誤刪整個資料夾這類事故本身，與備份、確認閘門的建議見 [[topics/ai-agent-safety]]。
- **外部整合**：十月新做法最多的一群，但還沒有人篩過「哪個值得裝」；該裝哪個看 [[topics/community-tech-tools]]，逐則證據見 [[topics/community-integrations]]；接進影片、3D、遊戲引擎等創作工具的見 [[topics/community-creative-tools]]。
- **手機、介面與可視化**：先試官方的遠端控制；社群走 bot、MCP、web-app 三條路，沒有逐項比較。見 [[topics/community-interfaces]]「目前結論」。
- **還在試的十七類全數在 2026-10-01 起有新動靜**：最後動態最舊的是 Agent 預算控制（2026-10-23）；Agent Loop 終止條件逾 60 天已移出概覽表，確定性 Agent 框架、跨 Repo 依賴可視化、安全架構回到有新動靜的名單，架構邊界合約暫時讓位到表外。

**懸置細節**
- ⟨Q-06⟩ **「多 agent 約耗 15 倍 token」官方原文**：已查證（[Anthropic 官方部落格](https://www.anthropic.com/engineering/built-multi-agent-research-system)，2025-06-13 發布，查證日 2026-09-20）。
  - 原文：「agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats」。
  - [[topics/community-tech-patterns-archive]] 先前的轉述屬實。

> 概念辯論與設計哲學見 [[topics/community-tech-discussions]]

### 缺口追蹤：文獻主張 × Claude Code 現況

文獻主張的多 agent 機制，Claude Code 補了哪幾項、哪幾項還沒補，逐列見 [[topics/community-multi-agent#缺口追蹤：文獻主張 × Claude Code 現況]]。

---

## 技術彙整

> 每一則做法的原始證據依類別住在八個子頁（見上方「每一類做法住哪一頁」）。這裡只留還分不出類的新做法，以及早期月份的總結。

### 未歸類

#### icodehq/icode-dive：OpenAI Skydive 的開源替代，語音優先、本機運行的電腦操作 harness，供多款 coding agent 共用（2026-12-17）

- **主線：** —
- **核心模式：** 開源、語音優先、本機運行的電腦操作 harness，讓使用者直接用講的操作 Claude Code、Codex、Gemini CLI、Cursor、GitHub Copilot 等多達 12 款 coding agent；定位為 OpenAI Skydive 的開源替代品；GitHub Search 522 星。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是用語音控制多款 agent CLI 的電腦操作 harness，不是「行動裝置遠端控制」（那是手機操作或被操作）或「Agent 活動可視化」，先放未歸類，週更時再判是否另開類別；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（522★），無 forks／issues／近期 commit 佐證可查，未另行查證；語音辨識引擎、延遲與多 agent 切換機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/icodehq/icode-dive)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無第三方採用或複現數據）

#### trina-app/trina-ax：讓整間公司共用同一份 Claude Code／Codex 設定、team skills 與共用 AI session（2026-12-16）

- **主線：** —
- **核心模式：** 自架平台，讓公司一次設定、全員共用同一份 Claude Code 與 Codex 環境，整合公司內部檔案、team skills、MCP、共用 AI session，並支援依人分配的資料夾權限；GitHub Search 526 星。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是把 Claude Code／Codex 的設定、skills 與 session 整個做成公司級共用平台的取向，不是單一 MCP 整合或單一 Skill 設計，先放未歸類，週更時再判是否另開類別或併入 Plugin／MCP 整合；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 526★；forks／issues／近期 commit 未查；「per-person 資料夾權限」與「共用 AI session」實際隔離機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/trina-app/trina-ax)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無第三方採用或複現數據）

#### sepehr071/iran-mcp：147 個 MCP server、1,426 個工具與 29 組 Claude Code 工具包，鎖定伊朗在地網站（2026-12-16）

- **主線：** —
- **核心模式：** 集合 147 個 MCP server、1,426 個工具與 29 組 Claude Code 工具包，涵蓋 Digikala／Torob 比價、Divar 搜尋、Jajiga 訂房等伊朗在地網站，附波斯文與英文雙語 Agent Skills；GitHub Search 329 星。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是鎖定單一市場、大量垂直網站的 MCP／Skills 打包集合，不是單一可複用的整合機制，先放未歸類，週更時再判是否併入 Plugin／MCP 整合；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 329★；forks／issues／近期 commit 未查；147 個 MCP server 的個別品質與維護狀態未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/sepehr071/iran-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者打包集合，尚無第三方採用或複現數據）

#### 烏克蘭開發者 25 天內用 Claude Code 寫出 1:1 還原基輔的空防模擬遊戲，約 20 萬行程式碼（2026-12-13）

- **主線：** —
- **核心模式：** KarloBag.eu 與 Tom's Hardware 同日報導：一名烏克蘭開發者用 Claude Code 在 25 天內寫出約 20 萬行程式碼、1:1 還原基輔的空防模擬遊戲，報導稱若手寫約需八年；開發者表示這是因應現實空襲、取得「可控感」的心理調適專案。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是單人用 Claude Code 在短時間內產出大規模程式碼量的具體案例，不是既有 agent 協作或工具整合技巧，先放未歸類，週更時再判；單次個人專案、非多 agent 並行或跨 session 記憶的大型 codebase 痛點，主線填 —。
- **可信度註記：** 兩家媒體同日報導（Google News 轉引）；「20 萬行」與「手寫約需八年」的估算方法、遊戲是否公開可玩均未見報導（細節未載）。
- **來源：** Google News / KarloBag.eu、Tom's Hardware（2 個來源）；[KarloBag.eu 原文](https://news.google.com/rss/articles/CBMivgFBVV95cUxNeFJDWkhCWEFtOU8ybUl0NllZd3Z3VGhXdXBKbDZUdU5vMjlnSHdQSFl0Wm92aTNKWC1HNGkwNjZ4RlpueF9nN25ocGhWd3huQUc4NVNyYzhVeThCWHduM2F6c25UWXVpWEVrNVRBU0c0ZDItNk5hSEdQZk5fM2pYVS01aUZUeXpuY3BLMVVkNm9NX0YzLU1xMW1FaGRhbGZDMGs4MTJmSkljQlFLLTRPMnNLSkZQUy1hY2Jxeldn?oc=5)、[Tom's Hardware 原文](https://news.google.com/rss/articles/CBMijANBVV95cUxQejZjeEdmY0MxT0Y4ZFJtclFqUVY5UldVUVVZWHdwdnZSak1Zdm5hNEJsMVF4bkVha2xwc3BjbnNGVC1oZG5PdV9iSzM1NEhNS2xwaWVYaDlYNkdYbVBXcFpMY2xqV1gyUnN5M1pzZ3hyUlY5X0l1T1J0eUx2VXlFR2Jua3B3X3VMYzhEYWxiOHE1bU1NOWJiVkQxSnlZVlRZWGdIQ08tMGs4WDRacHhvMnRDWV9UZXY4RjlKdU1XVVVUV1BkdEQyaFpPN2YtSEdxUkZReFkwblZRWTZ6NzRsbWZuV0cwWjIwYmgwVFpKbWhub29Gb0ctdVFTUkVmVTFLSnhETVltS0xDMHQtZ004cGRVeU0td0MyNGctdV9waF9LYm5mXzFqSEZVNFBzaGN6TEltd0pCQkhBRUhxQkNBVHkzYlRPWFZ2c3VhR3FhQlVydE15Y25Sb3FZZ2dkM0h5eDNES3BlV3I3TUwwRC1vQUx0bmMyYnF3b2lyVklyS0ZsQ2VtdDVqWU1fdW8?oc=5)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一媒體轉引案例，僅標題與報導摘要可用，無第三方複現）

#### AkaraChen/cc-remote：讓 Claude Code 的模型跑在遠端主機執行，工具呼叫留在本機（2026-12-13）

- **主線：** —
- **核心模式：** 把 Claude Code 的模型推理放到遠端主機執行，但檔案讀寫與工具呼叫留在本機端處理，兩端分離達成「算力在雲、資料在地」；GitHub Search 506 星。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是把模型執行與工具執行拆成兩端的架構取向，不是既有行動裝置遠端控制（那是人用手機控制 agent）或 Plugin／MCP 整合，先放未歸類，週更時再判是否另開類別；單一工具案例，非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 506★；forks／issues／近期 commit 未查；具體傳輸協定與延遲實測未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/AkaraChen/cc-remote)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者專案，尚無第三方採用或複現數據）

#### liyupi/awesome-vibe-coding-websites：15 個 AI 模型打造的 670+ 原創網站模板與 1,470+ 線上展示合輯，附原始 prompt 與 DESIGN.md（2026-12-13）

- **主線：** —
- **核心模式：** 蒐羅 670 多個原創網站模板、1,470 多個線上展示，各由 15 個模型之一打造，附原始 prompt 與 DESIGN.md，可貼進 Claude Code 等工具生成落地頁、SaaS 網站等頁面；GitHub Search 501 星。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是現成提示詞與模板的資源合輯，不是一種可複用的 agent 工作流程或協作機制，先放未歸類，週更時再判是否需要新類別或維持僅供指路；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 501★；forks／issues／近期 commit 未查；15 個模型各自產出是否經篩選或評分未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/liyupi/awesome-vibe-coding-websites)
- **成熟度：** ⏳ 新興（本庫首次收錄，合輯型資源，尚無第三方採用或複現數據）

#### Earshot：第三方開發者用 Opus 5.5 將語音轉文字模型移植至 ONNX 並量化，做出瀏覽器端 WebAssembly 即時轉錄工具（2026-12-08）

- **主線：** —
- **核心模式：** Simon Willison 前一日撰文介紹 Cohere Transcript 2 Nano（933MB，體積過大難以在瀏覽器 WebAssembly 中即時轉錄）；開發者 Robert Wittams 隨後用 Opus 5.5 協助將該模型移植至 ONNX 格式並量化，做出 Earshot——語音轉文字始終留在裝置端（瀏覽器）執行、不上傳音檔。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是用 Claude 輔助既有 ML 模型做 ONNX 移植與量化、以縮小體積塞進瀏覽器 WebAssembly 的具體技術案例，不是既有 agent 協作或工具整合技巧，先放未歸類，週更時再判是否併入既有頁或另開類別；單次個人技術案例，非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 來源為 Blogroll 策展名單（Simon Willison 本人部落格，「via」轉引 Robert Wittams 的實作），非星數／留言數可比對；量化後實際模型體積、轉錄準確度與瀏覽器效能實測數字未見完整報導（細節未載）。
- **來源：** Blog／Simon Willison；[原文](https://simonwillison.net/2026/Dec/8/earshot/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單次個人技術案例，僅作者轉引可用，無第三方複現數據）

#### microsoft/FreeHand：微軟推出極簡 agent harness，約 200 字提示＋一個 bash 工具＋模型自編輯 context，號稱評測贏過 Claude Code 等同類工具（2026-12-06）

- **主線：** —
- **核心模式：** 微軟發布的 agent harness 把設計決策盡量交還給模型本身：僅用約 200 字提示、一個 bash 工具，context 由模型自己編輯，並附成本／時間／context 監看儀表；號稱在多款前沿模型測試中分數高於 Codex、Claude Code、Gemini CLI、OpenCode 等同類工具，GitHub Search 2,903 星。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是「刪減提示與工具清單、把判斷權交還模型」的極簡 agent harness 設計取向，與既有確定性框架（強調結構化流程）方向相反，先放未歸類，週更時再判是否另開類別；單一通用 harness，非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 2,903★；評測方法、題目集與各工具實際分數差距僅摘要層級可讀，未見完整報告（細節未載）；拿 Claude Code 作對照組但未附第三方覆核。
- **來源：** GitHub Search；[GitHub](https://github.com/microsoft/FreeHand)
- **成熟度：** ⏳ 新興（本庫首次收錄，官方大廠發布但評測方法與數據未全載，無第三方覆核）

#### PapilotAI/papilot：AI LaTeX 編輯器，支援 Claude Code、Codex、Cursor、Copilot 等多款 agent，可在 PDF 上註解並與 Overleaf 即時同步（2026-12-06）

- **主線：** —
- **核心模式：** AI LaTeX 編輯器，可在 PDF 上直接註解、比對排版後的差異，並與 Overleaf 即時同步；同時相容 Claude Code、Codex、Cursor、Copilot 等多款 coding agent，GitHub Search 500 星。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是把 agent 整合進學術寫作／排版工具鏈的具體應用，與既有創意工具 Agent 整合（影片、3D、遊戲引擎、音效）取向不完全對應，先放未歸類，週更時再判是否併入既有頁或另開類別；主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；多款 agent 的實際相容程度與具體整合方式未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/PapilotAI/papilot)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### Show HN: GitVolt 2.0——幾乎全程用 Opus 5.5 重寫的 GitKraken 替代品，架構由 Tauri+CEF 換成 GPUI（2026-12-05）

- **主線：** —
- **核心模式：** 開發者把自製 Git GUI 工具 GitVolt 2.0 幾乎全程交給 Opus 5.5 重寫，架構從 Tauri+CEF 換成 GPUI 以換取效能；release notes 附具體效能數字。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是單人用 Claude（Opus 5.5）大規模重寫既有專案架構的具體案例，不是既有 agent 協作或工具整合技巧，先放未歸類，週更時再判；單次個人專案重寫，非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Hacker News 17 分，具名開發者自述；release notes 附效能數字可查，但「幾乎全程」的實際人工介入比例未見量化（細節未載）。
- **來源：** Hacker News；[原文](https://gitvolt.com/)、[release notes](https://github.com/GitVoltApp/gitvolt/releases/tag/v2.0.0)
- **成熟度：** ⏳ 新興（本庫首次收錄，單次個人專案重寫，僅作者自述可用，無第三方複現）

#### Andrej Karpathy 用 Claude Code 跑 31 份美國聯邦資料集，拼出「文明尺度」美國地圖（2026-11-29）

- **主線：** —
- **核心模式：** [[entities/andrej-karpathy]] 用 Claude Code 處理 31 份美國聯邦政府資料集，整合成一份「文明尺度」（civilization-style）的美國地圖；今日至少 2 家媒體同日報導。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是單人用 Claude Code 做大規模公開資料整合的具體操作案例，不是既有 agent 協作／整合技巧，先放未歸類，週更時再判；資料集數量雖多但屬單一 agent 單次任務，非多 agent 並行或跨 session 記憶的大型 codebase 痛點，主線填 —。
- **可信度註記：** Google News／BigGo Finance 轉引，至少 2 個來源同日報導；具體使用了哪些 Claude Code 功能（單一 session 或多次呼叫）、31 份資料集清單與地圖呈現方式均未見完整報導（細節未載）。
- **來源：** Google News / BigGo Finance（2 個來源）；[原文](https://news.google.com/rss/articles/CBMidkFVX3lxTE50RWFsMXpGWk5QTmNscmp5VnpLNEVnTFB1MFl6eFkycGZmTmdMYTJJVG9janlWTHVTcnZrR2dCMVJwMG5icEVYZkdMd2lvRXp0aWxHamZ0LWhWelZFQjVEUDZYai1XSFhkVmJ0cVZZS2lFM1dRVHc?oc=5)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一人物案例，尚無技術細節可複現）

#### Simon Willison：用 Claude Fable 5.2 單一提示參考兩個既有外掛組合出新 Datasette 外掛；同日續推進 Datasette 1.0 里程碑（2026-11-15）

- **主線：** —
- **核心模式：** Simon Willison 用單一提示請 Claude Fable 5.2 參考兩個既有 Datasette 外掛、自由組合出新外掛 datasette-maplibre（整合 MapLibre GL 與 OpenFreeMap），提示中「發揮創意、跳出框架想」帶出了他沒預期到的功能。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是單人以 Claude Fable 5.2 對話協助撰寫既有專案外掛的具體案例，提示技巧（給創意自由＋指定兩個參考實作）值得留意但不是既有 agent 使用模式或工具整合技巧，先放未歸類，週更時再判；主線填 —。
- **可信度註記：** 具名開發者原文（Simon Willison，本站另有 [[entities/simon-willison]]），非匿名轉述或行銷稿；同日另發 datasette 1.0a43，同樣靠 Claude Fable 5.2 推進 1.0 里程碑（53% 完成），具體 prompt 全文未見完整報導（細節未載）。
- **來源：** Blog／Simon Willison；[datasette-maplibre](https://simonwillison.net/2026/Nov/15/datasette-maplibre/)、[datasette 1.0a43](https://simonwillison.net/2026/Nov/15/datasette/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單次個人實驗與持續性版本推進，僅作者自述可用，無第三方採用或複現數據）

#### Simon Willison：用 Claude（Opus 5.5）寫 SQLite parse_number() 擴充，比較 C 與 Rust 實作（2026-11-08）

- **主線：** —
- **核心模式：** Simon Willison 散步時起意，用 Claude Chat（Opus 5.5）協助撰寫 SQLite 自訂函式 `parse_number(value)`，把「-$1,234.56」「12.5%」這類字串轉成可排序、加總的數值；另寫一版 Rust 實作，比較兩種語言寫 SQLite 擴充的差異（原文截斷，具體比較結論未見報導）。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——這是單人以 Claude 對話協助撰寫原生語言 SQLite 擴充、並比較語言選擇的具體案例，不是既有 agent 使用模式或工具整合技巧，先放未歸類，週更時再判是否併入既有頁或另開類別；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 具名開發者原文（Simon Willison，本站另有 [[entities/simon-willison]]），非匿名轉述或行銷稿；原文截斷，具體 prompt 全文、Rust 版實作細節與兩種語言的比較結論均未見報導（細節未載）。
- **來源：** Blog／Simon Willison；[simonwillison.net](https://simonwillison.net/2026/Nov/8/sqlite-parse-number-c-vs-rust/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單次個人實驗，僅標題與開頭摘要可用，無第三方採用或複現數據）

#### Ansub/tv-detox：用 Claude Code／Codex 生成清理指令讓老舊 Android TV 恢復流暢，搭配無廣告簡化主畫面（2026-10-30）

- **主線：** —
- **核心模式：** Android TV 專用的無廣告簡化主畫面 app，搭配一份餵給 Claude Code 或 Codex 的提示詞，由 agent 針對裝置現況生成清理指令、移除預裝臃腫軟體，讓老舊 Android TV 盒子恢復流暢；GitHub Search 1,858 星。
- **與既有模式的關係：** 不屬於第 0 條路由表任何一類逐字命名的類別——它是 Claude Code／Codex 產出的終端消費應用（老舊硬體再利用），不是既有 agent 使用模式或工具整合技巧，先放未歸類，週更時再判是否併入既有頁或另開類別；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 1,858★，遠高於星數「高」門檻（≥1,000★）；查核近 30 天 commit 記錄（git clone），自 10-20 起幾乎每日有合併 PR、貢獻者時區分散，非單一帳號灌水；forks／issues 本次無 API 權限，未查。
- **來源：** GitHub Search；[GitHub](https://github.com/Ansub/tv-detox)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者專案起步，已有多名外部貢獻者送 PR，尚無第三方量化採用數據）

### 2026-07

2026-07 的完整記錄依類別分段，見 [[topics/community-tech-patterns-archive#2026-07]]；各子頁該月只留時段總結。

%% 拆頁評估 2026-10-09：已依讀者問題拆成七個子頁（第 18 波）。本節與上方「缺口追蹤」h3 兼作過渡錨點，給 coding-workflow-guide 的 #2026-07 與 official-community-gap 的 #缺口追蹤 兩條舊連結落腳；兩張轉知單結案後刪 h3，本節在 2026-07 蒸餾時改成時段總結。 %%

### 2026-06

多 agent 規模化與崩潰分析成為主軸：20 個並行 instance 的崩潰原因（共享資源競爭、context 洩漏至鄰近 agent）催生獨立 orchestrator 層與 git worktree 隔離的具體對策；Aharness（FSM 強制流程）、ANMA（YAML 邊界合約，實測 0/20 架構違規）等框架把「規則遵守」從建議層推進強制層，呼應本月「Hooks 取代 CLAUDE.md 規則」的核心共識。

Token/context 裁剪從討論走向實測：Compact Memory 提出 O(N²)→O(N) 壓縮，但後續查證未見獨立第三方重現（已標懸置）；Context 裁剪 tool output、Just-in-Time @-file Retrieval、Agent Context 上限主動管理三者共同指向「少讀、少存、按需取回」。跨 session 記憶方案百花齊放（OKF 物件鍵格式、beads 兩層規劃架構）但尚無收斂共識。

成本感知路由本月首見大規模採用訊號：Workweave Router（HN 181，本月社群工具最高分）針對 Opus 4.7 成本暴增問題以隱式難度評估取代手動路由規則。

仍具引用價值：Workweave Router、ANMA、Aharness、AgentWatch（runtime 預算攔截層）、Read-Only Reviewer Agent（唯讀審查者權限約束設計）。

原始條目見 [[topics/community-tech-patterns-archive#2026-06]]

### 2026-05

本頁草創期：CLAUDE.md 管理（領域化安全規則、各語言生態規則集同日密集出現、防腐爛機制）、multi-agent 架構（worktree/OS 帳號獨立隔離、11 條多 agent 衝突防範規則）、hooks 強制化（PostToolUse 生產稽核、Git hooks 代碼品質門檻）三大類別的首批案例集中於本月奠基。

跨環境記憶協定百花齊放但尚未收斂：ltm（JSON Core Memory Packet）、Memex（本地 RAG）、本機圖資料庫索引、Iantha（純 Markdown+git，後續查證未見獨立報導，已標懸置）——均解決「記憶不可跨 session/工具攜帶」，各自實作路線互不相通。

官方功能首次系統性採納社群既有模式：[[entities/managed-agents]] 的 Dreaming（記憶整合）、Outcomes（規格驅動執行）、20 路並行子代理三項機制被視為對社群做法（Dreamer、beads、Harness）的制度化；`/goal` fire-and-forget 指令發布後引發「Anthropic 抄自開源」爭議。

大規模並行實踐標竿：[[entities/boris-cherny]] 公開數千子代理夜間工作流，是 Managed Agents 並行能力在個人工作流的極端應用案例。

原始條目見 [[topics/community-tech-patterns-archive#2026-05]]

---

## 相關實體

- [[entities/claude-code]]
- [[entities/claude-skills]]（官方 Skills 產品線與生態單一入口——官方 bundle、平台支援、第三方移植；本頁只管 skill 設計面）
- [[entities/pricing]]（token 消耗與模型選擇策略相關）
- [[entities/managed-agents]]（官方 Agent 框架：Dreaming 記憶整合、20 路並行、Outcomes 規格驗證）
- **Project Deal**（Claude 代理人交易談判實驗，multi-agent 應用的商業探索；詳見 [[entities/claude-code]]）
- [[entities/claude-design]]（AI 設計工具，與 Claude Code + Figma MCP 工作流有定位重疊）
- [[topics/community-tech-discussions]]（概念辯論、設計哲學、實證研究）
- [[topics/community-tech-patterns-archive]]（2026-04-25～05-22 的社群時序流水帳，已併入該頁）
- [[topics/community-large-codebase-workflow]]（大型 codebase 規模化開發主題式主線：並行規模、Context/Token 管理、索引與記憶、除錯與分工，從本頁節點縫成）

## 參考來源

- [[news/2026-04-25]]
- [[news/2026-04-26]]
- [[news/2026-04-27]]
- [[news/2026-04-28]]
- [[news/2026-04-29]]
- [[news/2026-04-30]]
- [[news/2026-05-02]]
- [[news/2026-05-03]]
- [[news/2026-05-04]]
- [[news/2026-05-05]]
- [[news/2026-05-06]]
- [[news/2026-05-07]]
- [[news/2026-05-08]]
- [[news/2026-05-09]]
- [[news/2026-05-11]]
- [[news/2026-05-14]]
- [[news/2026-05-12]]
- [[news/2026-05-13]]
- [[news/2026-05-15]]
- [[news/2026-05-17]]
- [[news/2026-05-16]]
- [[news/2026-05-22]]
- [[news/2026-05-23]]

