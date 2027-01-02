---
page: "topics/community-tech-patterns"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-31"
last_news_update: "2026-12-30"
status_main: "ongoing"
days_since_news: 1
parent: null
children: "['topics/community-cost', 'topics/community-creative-tools', 'topics/community-guardrails', 'topics/community-integrations', 'topics/community-interfaces', 'topics/community-memory', 'topics/community-multi-agent', 'topics/community-skills', 'topics/community-tech-patterns-archive']"
page_role: "hub"
days_since_news_subtree: 0
inbound_links: 54
attribution_count: 282
attribution_last: "2026-12-20"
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
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-30

> **[[topics/community-memory]]、[[topics/community-skills]] 各添新做法**（2027-01-01）
> 跨工具共用記憶新增「編譯成附引用、token 預算包」取向（mirabase）；skill 應用範圍從程式碼延伸到 App 上架雜務（vibe-aso）。

%% 維運備忘 2026-12-23：新做法進子頁的門檻改為除了星數，還要有一個量過的數字、一個別人的使用回饋，或一句不裝這個工具也能照做的機制。12 月 9 日以來不符合的 35 則原文移到 [[topics/community-tech-patterns-archive#2026-12]]，子頁留下 13 則。「子頁是證據、結論以手冊為準」正文摘要已寫，callout 不重複。 %%

---

## 摘要

已經定案的四類是 Skills 設計、Multi-agent 架構、CLAUDE.md 管理、Hooks 與自動化，定案的是四句話：隔離用 worktree、規則用 Hooks 強制、流程封裝成 skill、CLAUDE.md 寫規則不寫建議。還在試的十七類全數在 2026-11-06 起有新動靜（最舊的是跨 Repo 依賴可視化 2026-11-06，其次確定性 Agent 框架 2026-11-19）。官方唯一一則一手依據是 Anthropic 2026-07-26 移除逾 80% Claude Code 系統提示詞那則，住 [[topics/community-tech-patterns-archive#2026-07]]。

已經收斂成方向的做法怎麼一步步走到今天、你現有設計可以回頭檢查什麼，見 [[topics/community-pattern-trends]]（那頁是策展過的結論，本頁與子頁是原始證據）。工具該裝哪個見 [[topics/community-tech-tools]]，**社群在吵哪些觀念、哪些吵出共識**見 [[topics/community-tech-discussions]]「現在吵到哪」，大型 codebase 的四條主線見 [[topics/community-large-codebase-workflow]]。

這頁是總覽：二十一類做法依讀者會問的問題分成八個子頁。子頁是逐則證據；「所以該怎麼做」的結論寫在 [[topics/coding-workflow-guide]]，照開發流程的階段查。只有手冊沒有對應段落的三頁（外部整合、創作工具、介面與手機）保留自己的結論。下方依序是跨類的結論「現在收斂到哪」、子頁入口「每一類做法住哪一頁」，以及標出每一類成熟度與最後動態的模式概覽表。

---

## 現在收斂到哪、哪些還在試

- **已經定案的四類**（Skills 設計、Multi-agent 架構、CLAUDE.md 管理、Hooks 與自動化）：隔離用 worktree、規則用 Hooks 強制而非建議、流程封裝成 skill，近三個月沒出現反對意見。
  **接下來看什麼：** 各子頁之後的新做法是否還在複述這幾句，複述停了就是真的定案。
- **多 agent**：隔離已定案，隔離之後誰先合併、誰驗收還沒有官方答案，社群自己補。該怎麼做見 [[topics/coding-workflow-guide#並行多個 agent]]，證據見 [[topics/community-multi-agent]]。
- **記憶、CLAUDE.md 與 context**：方向收斂成兩層（官方 auto memory＋把決策寫回 repo），工具與格式還沒收斂。該怎麼做見 [[topics/coding-workflow-guide#東西該放哪一層]]，證據見 [[topics/community-memory]]。
- **成本控制仍是多 agent 最大的未解項**：四個平行子代理耗掉約 200 萬 token（[[topics/community-multi-agent#2026-08]]），但把純 I/O 工作路由給便宜模型可降 90% token（[[topics/community-cost#2026-09]]）。
  - 同一個問題兩個相反答案，還沒收斂。官方數量級參照見 ⟨Q-06⟩：多 agent 系統約耗一般對話 15 倍 token。
- **Skills**：觸發寫法是最大的地雷，該怎麼寫見 [[topics/coding-workflow-guide#東西該放哪一層]]，出處整理在 [[topics/community-skills]]「慣例與地雷」。
- **規則、把關與安全**：強制勝過建議，該怎麼做見 [[topics/coding-workflow-guide#4. 實際動手寫 — 錯誤何時被攔]]，各種把關的破口見 [[topics/community-guardrails]]；agent 因一句模糊指令誤刪整個資料夾這類事故本身，與備份、確認閘門的建議見 [[topics/ai-agent-safety]]。
- **外部整合**：十月新做法最多的一群，但還沒有人篩過「哪個值得裝」；該裝哪個看 [[topics/community-tech-tools]]，逐則證據見 [[topics/community-integrations]]；接進影片、3D、遊戲引擎等創作工具的見 [[topics/community-creative-tools]]。
- **手機、介面與可視化**：先試官方的遠端控制；社群走 bot、MCP、web-app 三條路，沒有逐項比較。見 [[topics/community-interfaces]]「目前結論」。
- **還在試的十七類全數在 2026-11-06 起有新動靜**：最舊的是跨 Repo 依賴可視化（2026-11-06），其次確定性 Agent 框架（2026-11-19）；Context 管理與架構邊界合約逾 60 天沒有新做法，不在概覽表上。

**懸置細節**
- ⟨Q-06⟩ **「多 agent 約耗 15 倍 token」官方原文**：已查證（[Anthropic 官方部落格](https://www.anthropic.com/engineering/built-multi-agent-research-system)，2025-06-13 發布，查證日 2026-09-20）。
  - 原文：「agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats」。
  - [[topics/community-tech-patterns-archive]] 先前的轉述屬實。

> 概念辯論與設計哲學見 [[topics/community-tech-discussions]]

### 缺口追蹤：文獻主張 × Claude Code 現況

文獻主張的多 agent 機制，Claude Code 補了哪幾項、哪幾項還沒補，逐列見 [[topics/community-multi-agent#缺口追蹤：文獻主張 × Claude Code 現況]]。

---

## 每一類做法住哪一頁

子頁是證據，結論在手冊：前五頁的「所以該怎麼做」寫在 [[topics/coding-workflow-guide]] 的對應段落（列在「答什麼」欄末），子頁只留逐則做法與出處；後三頁手冊沒有對應段落，結論留在子頁自己的「目前結論」。

| 子頁 | 答什麼 | 收哪幾類 | 最後動態 |
|---|---|---|---|
| [[topics/community-multi-agent]] | 多個 agent 怎麼分工、隔離、協調；開到 10 個以上會怎樣、怎麼停下來；官方機制對照與缺口（結論在手冊第 2a、6 段） | Multi-agent 架構、Agent 規模化、Agent Loop 終止條件、確定性 Agent 框架 | 2026-12-23 |
| [[topics/community-memory]] | 社群怎麼讓 agent 跨 session 記得專案、context 怎麼不被撐爆（結論與 CLAUDE.md 怎麼寫在手冊第 1、2a、8 段） | 記憶與知識管理、CLAUDE.md 管理 | 2027-01-01 |
| [[topics/community-cost]] | 怎麼省 token、怎麼看見花了多少、哪種任務派哪個模型（結論在手冊第 2a、5 段） | Token / 成本優化、模型使用策略、Agent 預算控制 | 2026-12-30 |
| [[topics/community-skills]] | skill 怎麼寫才會觸發、有哪些慣例與地雷、品質怎麼量（結論在手冊第 1、8 段） | Skills 設計、可靠性測試 | 2027-01-01 |
| [[topics/community-guardrails]] | 怎麼讓規則被強制而不只是建議、多 agent 的產出誰來審、怎麼防 agent 亂來或洩漏密鑰（結論在手冊第 4、5、6、9 段） | Hooks 與自動化、多代理 PR Review、規格驅動開發 | 2026-12-31 |
| [[topics/community-integrations]] | 社群接了哪些 MCP 與 plugin、MCP 斷線或逾時怎麼辦（結論在本子頁） | Plugin / MCP 整合 | 2026-12-23 |
| [[topics/community-creative-tools]] | agent 能不能接進影片剪輯、Blender 3D、遊戲引擎、音效與設計軟體（結論在本子頁） | 創意工具 Agent 整合 | 2026-12-23 |
| [[topics/community-interfaces]] | 能不能從手機控制、有沒有更好的終端機、怎麼看到 agent 正在做什麼（結論在本子頁） | 介面元件複用、行動裝置遠端控制、Agent 活動可視化、跨 Repo 依賴可視化 | 2026-12-31 |

一則做法若同時屬於兩類，住它第一個寫到的那一類的子頁；還分不出類的新做法，先放在本頁下方「技術彙整」的「未歸類」。

---

## 模式概覽

> 一類一列；「最後動態」是這一類最後一次有新做法進來的日期，「代表技巧」末的連結指那一則所在的子頁月份。

| 類別 | 代表技巧 | 成熟度 | 最後動態 | 核心概念 |
|---|---|---|---|---|
| **Skills 設計** | BeautifulRust、claudeblattman、rederive、vibe-aso 等（[[topics/community-skills#2027-01]]） | ✅ 成熟 | 2027-01-01 | description 自動觸發，把書籍與流程封裝成可複用 skill |
| **Hooks 與自動化** | PostToolUse 稽核、Git Hooks 品質門、精簡輸出外掛、排程自動化、rm Hook argv 解析等（[[topics/community-guardrails#2026-12]]） | ✅ 成熟 | 2026-12-25 | 強制執行勝過建議；CLAUDE.md 做偏好、Hooks 做邊界 |
| **Multi-agent 架構** | Anthropic Projects、Claude Squad、ccteams、OtoDock、omnigent、四檔案固定角色團隊 等（[[topics/community-multi-agent#2026-12]]） | ✅ 成熟 | 2026-12-23 | orchestrator 分派 ＋ 獨立 git worktree，防答案塌縮 |
| **CLAUDE.md 管理** | 精簡規則策略、Self-improving Rules、Gauge CLI、規則優先序對照實測等（[[topics/community-skills#2026-11]]） | ✅ 成熟 | 2026-11-21 | 寫成「規則」而非「建議」，CI 攔截違反架構的 PR |
| **記憶與知識管理** | claude-mem、projectmem、memory-forge-rs、icm-architect、mirabase 等（[[topics/community-memory#2027-01]]） | ⚡ 活躍 | 2027-01-01 | 跨 session、跨工具、跨機器的持久記憶協定；也有直接把資料夾結構本身當 agent 架構的取向 |
| **安全架構** | Grepathy、OneCLI、agent-scan、safe-anything、外部沙盒、Realdetector MCP 等（[[topics/community-guardrails#2026-12]]） | ⚡ 活躍 | 2026-12-31 | 把 agent 與憑證、執行環境隔開，並追溯 agent 自己做的決策 |
| **Token / 成本優化** | MCP Code Execution、穴居人模式、ghostmode、leanprompt、cache-tax、多 agent 成本對照實測等（[[topics/community-cost#2026-12]]） | ⚡ 活躍 | 2026-12-30 | HTML 轉 Markdown 降 80% token；快取不跨 session 是費用主因 |
| **Plugin / MCP 整合** | unrefuse、三個 MCP 伺服器互喊「先查我」實測、reverse-engineer-marketing 等（[[topics/community-integrations#2026-12]]） | ⚡ 活躍 | 2026-12-22 | 避免不必要的 context 載入；Claude Code 主導 MCP 工具鏈 |
| **模型使用策略** | 分層模型、多模型路由、cheap-ag、antigravity-for-claude-code、jev-router、Atticus、HiRoute、GoModel 等（[[topics/community-cost#2026-12]]） | ⚡ 活躍 | 2026-12-02 | 依任務複雜度路由；社群轉載數字 46% 成本／96% 效能（非官方基準，見 [[entities/fable-5]]） |
| **多代理 PR Review** | 4-agent Code Review、對抗性審查、Read-Only Reviewer、interns-review-plugin、Venndetta 等（[[topics/community-guardrails#2026-11]]） | ⚡ 活躍 | 2026-11-28 | 架構師代理協調 ＋ 跨廠商模型交叉審查 |
| **規格驅動開發** | spec-kit、Innei/ryugi、fast-anything、Elephant-Goldfish、rust-anything 等（[[topics/community-guardrails#2026-12]]） | ⏳ 新興 | 2026-12-31 | 先產出可審查的規格／計畫再讓 agent 依此實作（spec→plan→tasks→implement），取代直接下 vibe coding 提示 |
| **行動裝置遠端控制** | nanoclaw、fardesk、t3code、antigem、Termux 手機開發機、esp32-iphone-agent 等（[[topics/community-interfaces#2026-12]]） | ⏳ 新興 | 2026-12-31 | 手機當 agent 控制介面，各自選不同傳輸層；10 月起也出現反向（agent 操作手機）取向 |
| **介面元件複用** | prismantis、Brainless、statuslin.es、OpenDesign-MCP 等（[[topics/community-interfaces#2026-12]]） | ⏳ 新興 | 2026-12-31 | 把 AI coding 工具的介面美學封裝成可一鍵安裝的前端元件 |
| **Agent 活動可視化** | claude-office、agent-office、ccdeck、Kettu、Vespin、my-virtual-office 等（[[topics/community-interfaces#2026-12]]） | ⏳ 新興 | 2026-12-27 | 把 agent 活動從純文字終端機輸出，改成遊戲化空間、並排視窗或人機共用任務板等不同視覺化呈現（推論） |
| **可靠性測試** | AI reviewer 對照寫死規則、埋 bug 測 QA agent、agnix、skill-validator、Hurdle 等（[[topics/community-skills#2026-12]]） | ⏳ 新興 | 2026-12-27 | agent 測試失敗時先分清是需求沒做到、還是測試寫得太綁死實作細節；也有第三方開源基準測試跨廠商對照模型 |
| **Agent 預算控制** | Allowance、rbartoli/agent-usage-guard（[[topics/community-cost#2026-12]]） | ⏳ 新興 | 2026-12-21 | 以 hooks 在用量窗口超過門檻時防新 subagent，提前提示先壓縮再送出；或不碰登入憑證、另外設一道用量上限 |
| **創意工具 Agent 整合** | TabRetake、cutaway、Orkas-VideoStudio 等（[[topics/community-creative-tools#2026-12]]） | ⏳ 新興 | 2026-12-14 | 把 agent 整合從程式碼場域擴到創作工具鏈 |
| **Agent 規模化** | 官方驗證方法論、20-instance 崩潰分析、agent-channels、Fleetlayer、localix-code 等（[[topics/community-multi-agent#2026-12]]） | ⏳ 新興 | 2026-12-07 | 逾 10 個並行 agent 需獨立 worktree ＋ orchestrator；官方指驗證迴圈才是前提 |
| **Agent Loop 終止條件** | Loop exit condition 設計模式、委派完成以分支上的實際 commit 驗證等（[[topics/community-multi-agent#2026-12]]） | ⏳ 新興 | 2026-12-06 | 先寫明成功、失敗、重試上限與人工介入點；回報「完成」不等於產出存在 |
| **確定性 Agent 框架** | AFK-surf/Comma、Agentic Orchestrator 混合架構（[[topics/community-multi-agent#2026-11]]） | ⏳ 新興 | 2026-11-19 | 自架、常駐、不設 session 邊界的通用 agent 框架，與把執行迴圈交給託管平台的取向相反 |
| **跨 Repo 依賴可視化** | Floorplan、Archify、Understand Anything、cross-repo blast radius 分析（[[topics/community-interfaces#2026-11]]） | ⏳ 新興 | 2026-11-06 | 多個 repo 的專案裡，用 Claude Code plugin 畫出跨 repo 的依賴與影響範圍圖 |

> 成熟度：✅ 成熟（社群廣泛實踐）／⚡ 活躍（持續演進中）／⏳ 新興（近期出現，尚在探索）

**五類已超過 60 天或算不出最近的動靜，原始條目仍在**：Context 管理（Just-in-Time @-file、Repo-as-Memory、nightshift、context-mode 等，最後動態 2026-11-02，原始條目見 [[topics/community-memory#2026-11]]）、架構邊界合約（HERO-Anti-OverDefense、ANMA YAML contracts、ISO 29148 規格驅動等，最後動態 2026-10-18，2026-12-26 併入本段，原始條目見 [[topics/community-guardrails#2026-10]]）、Agent 記憶保護（AGENTS.md 輸出持久化片段，最後動態 2026-10-08，已逾 60 天移出，原始條目見 [[topics/community-memory#2026-10]]）、Agent 版本控制（ADR 注入、架構決策文件先於實作，最後動態 2026-07-31，已逾 60 天移出，原始條目見 [[topics/community-tech-patterns-archive#2026-07]]）、跨環境 Agent 記憶（Core Memory Packet，代表技巧與「記憶與知識管理」重疊，已併入該列）。

**一類仍在 60 天內、暫未列入概覽表**：MCP 長 Session 穩健化（dev.to 三種隱性失效模式排查清單重新出現代表技巧，最後動態 2026-11-17，原始條目見 [[topics/community-integrations#2026-11]]）。

%% MCP 長 Session 穩健化出現新代表技巧，是否補回「模式概覽」表需比對現有 21 列留表優先序，留待 /wiki-lint 判定，2026-11-17 %%

%% 2026-11-28 lint 5k 複查：21 列最舊為 Agent 預算控制（2026-10-23，距今 36 天），無逾 60 天；表仍滿載。讓位候選為 MCP 長 Session 穩健化（⏳、最後動態 2026-11-17）。**主編裁決：不讓位，本輪表不動。** 留表優先序（成熟度 ＞ 最後動態 ＞ 實作數）是用來在「都夠格入表」的候選之間排序，不是用來判斷夠不夠格——MCP 長 Session 穩健化目前只有一篇 dev.to 排查清單、零代表實作，而本表每列都要填得出「代表技巧」那一格，沒有實作就填不出來。Agent 預算控制有實作（rbartoli/agent-usage-guard）且未逾 60 天退場線，留表。MCP 長 Session 穩健化留在表下，等它出現第一個代表實作、或與 Plugin／MCP 整合的證據合流時再評估。 %%

%% 2026-12-05 lint 5k 複查：21 列最舊為 Agent 預算控制（2026-10-23，距今 43 天），無逾 60 天、無合併；重算後 Hooks 與自動化、Token / 成本優化、模型使用策略、Agent 規模化、Multi-agent 架構五列最後動態與代表技巧已覆寫並重排。表下 Agent 記憶保護最後動態 2026-10-08（距今 58 天），2026-12-07 跨線，下一輪處理；MCP 長 Session 穩健化仍無代表實作，未有新證據，沿用 11-28 裁決。無讓位。 %%

%% 2026-12-12 lint 5k 複查：21 列最舊為 Agent 預算控制（2026-10-23，距今 50 天），無逾 60 天、無合併、無補位、表仍滿載。重算後 Skills 設計（12-04→12-07）、Multi-agent 架構（12-01→12-09）、Context 管理（11-02→12-11，錨點改 community-memory#2026-12）、創意工具 Agent 整合（12-04→12-11）、Agent 規模化（11-28→12-07，錨點改 community-multi-agent#2026-12）、規格驅動開發（11-22→12-11，錨點改 community-guardrails#2026-12）六列覆寫並重排。Agent 記憶保護最後動態 2026-10-08（距今 65 天）跨線，移出表下「60 天內」段、併入「逾 60 天」段。架構邊界合約最後動態 10-18（距今 55 天），2026-12-17 跨線。MCP 長 Session 穩健化仍無代表實作，沿用 11-28 主編裁決；無讓位。 %%

%% 2026-12-19 lint：重算最後動態（Multi-agent 架構、Skills 設計、Plugin / MCP 整合、記憶與知識管理、創意工具 Agent 整合、規格驅動開發、行動裝置遠端控制、Agent 活動可視化 共 8 列）；21 列最舊為跨 Repo 依賴可視化（11-06，距今 43 天），無逾 60 天、無合併、無補位；未歸類 14 則中 8 則依最近子頁分派，6 則留待主編裁決。 %%

%% 未列入概覽表：表滿載，2026-11-22。架構邊界合約讓位給安全架構（主編採納 11-21 lint 5k 第一組；⏳→⚡ 成熟度較高、最後動態 11-17 較新，依留表優先序）。 %%

%% 未列入概覽表：表滿載，2026-11-14。Agent 記憶保護與安全架構讓位給重新出現代表技巧的跨 Repo 依賴可視化、架構邊界合約（同為 ⏳，最後動態較新），依 pages.md 第 1 條留表優先序。確定性 Agent 框架補位 1 列。 %%

%% 2026-12-26 lint 5k 複查：21 列重算最後動態與表上一致、無逾 60 天（最舊 Context 管理 11-02，2027-01-01 跨線）、無合併、無補位。架構邊界合約 10-18（69 天）併入表下「逾 60 天」段，路由表「收哪幾類」同步拿掉。MCP 長 Session 穩健化仍無代表實作；無讓位。主線 tag：本輪重判 20 則填「—」者，0 改；非「—」46／260。 %%

%% 2027-01-02 lint 5k 複查：重算後 Skills 設計、記憶與知識管理、Token / 成本優化、可靠性測試、Agent 活動可視化五列覆寫並重排。Context 管理 11-02（61 天）退場；Agent Loop 終止條件（12-06 有關係行寫出類別名）補位。無合併、無讓位；MCP 長 Session 穩健化仍無代表實作。跨 Repo 依賴可視化 11-06，2027-01-06 跨線。主線 tag：重判 2026-12-04～11-26 填「—」的 20 則，0 改；非「—」26／159。 %%

---

## 技術彙整

> 每一則做法的原始證據依類別住在八個子頁（見上方「每一類做法住哪一頁」）。這裡只留還分不出類的新做法，以及早期月份的總結。

### 未歸類

目前沒有分不出類的做法。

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

