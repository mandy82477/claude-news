---
page: "topics/community-multi-agent"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-20"
last_news_update: "2026-12-20"
status_main: "ongoing"
days_since_news: 0
parent: "topics/community-tech-patterns"
children: "[]"
page_role: "child"
days_since_news_subtree: 0
inbound_links: 15
attribution_count: 17
attribution_last: "2026-12-19"
top_source: "github"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 社群做法：多 agent 怎麼分工與協調

社群把多個 Claude Code agent 組起來跑的做法：怎麼分工、怎麼隔離、隔離之後怎麼協調、開到多大、怎麼停。

**狀態：** ongoing
**領域：** 🌐 社群
**上層：** [[topics/community-tech-patterns]]
**開始日期：** 2026-07-01
**最後更新：** 2026-12-20
**最後新聞更新：** 2026-12-20

> **新增一則本機「數位員工」桌面工作區，同時接 Codex 與 Claude Code 處理辦公任務**（2026-12-20）
> lightarrives/ReadyAgent：免費開源桌面工作區，讓「數位員工」本機處理檔案、製作簡報並執行排程任務；GitHub Search 517 星。

---

## 摘要

%% 拆頁評估 2026-12-12：不拆，理由＝分得出群但每群太薄。正文 632 行拆得出兩群——「學術對照」（含誰負責拆分、缺口追蹤）71 行與「技術彙整」事件流 511 行。① 學術對照切出去只有 71 行，遠低於 150 行門檻（太薄），且 `wiki/index.md`「💻 開發實務入口」與 `topics/coding-workflow-guide` 皆以錨點 `#缺口追蹤：文獻主張 × Claude Code 現況` 指它，切頁會斷既有錨點；② 技術彙整是證據層、不是第二個故事（全頁只答一個問題：多個 agent 怎麼分工、隔離，隔離後誰先合併、誰驗收），依「一頁一故事」不構成拆頁理由；③ 技術彙整若要按主題（分工／隔離／合併驗收）重切，511 行除三後每群約 170 行，但各月份內三個主題交錯，重切需重標約 100 則節點並打散現有月份錨點，成本遠高於收益。本頁的瘦身管道是時段蒸餾（3h 本輪已提案 2026-07／08 兩個時段，屬本機承接），不是拆頁。下次複查 2027-02-10（60 天）。 %%


官方給了三條路：subagent 是做完回報的工人（官方原話「quick, focused workers that report back」）；agent teams 讓隊友彼此傳訊、自己協調，目前實驗性、預設關閉；cross-session 讓獨立 session 互傳文字（[sub-agents](https://code.claude.com/docs/en/sub-agents)、[agent teams](https://code.claude.com/docs/en/agent-teams) 官方文件，2026-12-12 查證）。社群這邊，每個 agent 一個 worktree 的隔離已經定案；隔離之後誰先合併、誰驗收，官方還沒有答案，社群用合併佇列和控制平面自己補。

下方三節是官方機制與學術名詞的對照、「誰來拆任務」的五種來源、文獻主張的缺口補了沒；「技術彙整」是逐則證據。大型 repo 上並行互踩的現在答案見 [[topics/community-large-codebase-workflow]] 第 1 線，隔離這個方向怎麼走到今天見 [[topics/community-pattern-trends]] 趨勢二。角色檔（subagent 定義）怎麼寫、哪些合集不能整包裝，見 [[topics/community-skills#給 coding agent 的 Skill 與角色檔：數量、寫法與採用證據]]。

---

## 目前結論

- **隔離已定案**：每個 agent 開一個 git worktree，官方已內建（subagent 設 `isolation: worktree` 就拿到一份獨立的 repo 副本）。agent teams 這邊沒有隔離（見下方缺口追蹤「協調與衝突解決」那一列）。
- **戰線已經從「怎麼隔離」移到「隔離之後怎麼協調」**：worktree 解決了互相覆蓋，但沒有解決誰先合併、誰驗收（見下方缺口追蹤「協調與衝突解決」那一列）。**你的選項：** 用本地合併佇列（[[topics/community-tech-patterns-archive#2026-07]]）自己排序，或維持人工把關，或等官方補。
- **開到多大**：超過 10 個並行 agent 要獨立 worktree 加一層協調；官方 session 預設同時跑到 20 個 subagent 時再開新的會失敗，上限可用 `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` 調（官方 sub-agents 文件，2026-12-12 查證）。
  - 社群最新的 20 支並行案例：mobile-agent-testers（11-26），在免費 CI runner 的模擬器上跑，單一作者、無成本細節。
- **怎麼停下來**：「怎麼停」比「怎麼跑起來」更難，要寫顯式終止條件；目前只有一則做法（2026-08-19），之後兩個月沒有新做法，已移出概覽表。
- **接下來看什麼：** 官方 agent teams 何時脫離實驗性、會不會補上隔離；社群控制平面（amux、cezar、Offrun 這一路）有沒有人拿出跨工具比較。
  - 十一月新增三個單一專案方向：Gravitas（11-19）把 Claude Code 的讀檔、規劃、測試、附證據紀律強制套在 Gemini 上；runner（11-10）讓四款 CLI agent 同一任務各保留原生終端機，Comma（11-07）主張自架常駐、與 10-21 的託管式 Omnara 相反；皆無第二方實測。
  - 11-22 另有 facadecode，把協調拉到跨視窗、跨機器（515 星、單一作者）；11-28 另有 Fleetlayer，解決多帳號、多機器間 agent 互相看不到彼此的問題（4 個來源報導，尚無第三方覆核）。

**機制細節**
- **Multi-agent 架構**：ccteams 將驗證良好的 subagent 組合打包為可跨專案安裝的套件；OtoDock 將 Claude Code 與 Codex 組成協作團隊部署於自有伺服器
- **Multi-agent 架構（續）**：omnigent 把協調邏輯與底層 harness（Claude Code／Codex／Cursor／Pi）解耦，換 harness 不必重寫協作邏輯；runner 讓四款 CLI agent 在同一任務裡協作並保留各自 TUI
- **Multi-agent 架構（辯論式）**：roast-room 用多個固定人設互相詰問同一個決策，而非分工拆任務
- **Agent 規模化**：工具範圍限制比角色描述更可靠的邊界守護；可觀測性層（live-log-viewer-next）補足協調盲點；agent-channels 提供跨 worktree 通訊；官方部落格指出規模化前提是驗證迴圈讓 agent 自證工作，不是單純加開更多 agent；Fleetlayer 解決多帳號、多機器間 agent 互相看不到彼此的問題
  - **多帳號、多機器可見性**
    - Fleetlayer（11-28，見技術彙整）：用量跑光後改簽多個訂閱帳號，讓分散各機器的 agent 互相看見、傳訊；同日至少 4 個來源報導。⏳ 新興，無第三方覆核。
    - facadecode（11-22，見技術彙整）：VS Code 內讓多款 agent CLI 跨視窗、跨機器互相傳訊與操作，515 星。⏳ 新興，單一作者。
    - teamclaude 的多帳號額度池輪替屬用量補救，住 [[topics/community-cost#用量窗口與配額守門]]，這裡不重寫。
    - 官方側缺口：行動版多帳號切換的功能請求有 190 則留言、1,096 個讚（11-27 快照），見 [[entities/claude-code-known-issues]] 帳號管理一節。
- **確定性 Agent 框架**：Comma 主張自架常駐 agent 取代 Muse／Dots／Town 等託管服務，方向與 Omnara（託管式，2026-10-21）相反

---

## 學術對照：多智能體 orchestration 術語

**資料截至 2026-12-12**（官方文件查證）。Claude Code 的多 agent 機制官方分成三層階梯：subagent（結果回報主 agent）→ agent teams（共享任務表、彼此傳訊，實驗性、預設關閉）→ cross-session（獨立 session 之間傳純文字）。

| Claude Code 機制 | 官方狀態 | Anthropic《Building Effective Agents》 | 控制流 | 通訊原語 |
|---|---|---|---|---|
| **Subagent** | 正式，預設可用 | Orchestrator–Workers；用於審查時為 Evaluator–Optimizer | Dynamic | 結果回報呼叫者；Claude 命名的 subagent 之間也可互傳訊息 |
| **Workflow** | 正式，付費方案可用（Pro 須在 `/config` 開啟） | Workflow 類：Prompt Chaining ＋ Parallelization | Static（腳本寫死、可重現） | 由程式碼中繼，agent 之間不通訊 |
| **Agent Teams** | 實驗性，預設關閉 | Agent（autonomous）側的多 agent 協作 | Dynamic／emergent | 任務表當共享黑板、信箱直接傳訊、依賴自動解鎖 |
| **Cross-session 傳訊** | 正式，預設開啟 | 不在該文分類內 | Dynamic | 獨立 session 之間傳純文字，不帶對話歷史或檔案 |

**補充對照：** 手動開兩個 session ＋ 共享檔案協調，只有共享記憶一個原語（跨 session 記憶層的各種做法見 [[topics/community-memory]]）且被動輪詢，所以無法自動反應；Agent Teams 在此之上補了直接傳訊與依賴解鎖。官方明載團隊之間不可巢狀、一個 session 只能有一個團隊、lead 不可更換，多層階層只能靠 subagent 巢狀：預設最多往下三層，可用 `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` 調。

### 誰負責拆分（decomposition）

「誰來拆分任務」是選用機制的核心軸。五種來源對應不同場景，官方欄為 2026-12-12 查證的官方文件說法。

| 拆分來源 | 對應機制 | 官方怎麼說（2026-12-12 查證） | 應用場景 |
|---|---|---|---|
| 模型自動委派 | **Subagent**（官方預設） | Claude 依你的要求、subagent 描述欄與當前脈絡自動決定何時委派；描述欄寫「use proactively」可促成主動委派 | 你不想管拆法，只想設好邊界 |
| 人類事先凍結成確定性流程 | **Workflow / Skill** | Claude 寫 JS 腳本由 runtime 執行，跑對後可存成指令重跑；也可把流程寫成 skill | 同形狀改動批量、每個 PR 跑固定維度審查 |
| 強模型當場動態拆 | **Subagent**（社群做法） | 官方可分別指定模型：呼叫時參數、定義的 model 欄、環境變數依序決勝；agent teams 可在提示詞指名隊友模型 | 進陌生子系統修 bug，人在旁隨時修正方向 |
| lead 拆分後隊友自領 | **Agent Teams**（實驗性，預設關閉） | lead 把工作拆成任務並自動指派；隊友做完會自己認領下一個未指派、未卡住的任務 | 跨層 feature，拆法邊做邊長出來 |
| 不拆分 | 單一 session | — | 一句話描述得完的小改動 |

**社群這邊實際跑出來的三則：**
- 單一長 session 加 147 個 subagent、24 天完成一次移植（[[topics/community-multi-agent#2026-09]]）——證明「一個人拆、模型執行」在超長專案上撐得住。
- 四個平行子代理耗掉約 200 萬 token，疑似每次工具呼叫都重送整段歷史（[[topics/community-multi-agent#2026-08]]）——動態拆分的成本上限還沒有人量出來。
- 分層做法：Opus 當腦、Sonnet 當手，加一份持久狀態檔（[[topics/community-multi-agent#2026-08]]）——社群自己補官方沒給的分模型編排。

**文獻怎麼說（截至 2026-07-22）：** 拆分才是瓶頸，弱的拆分者卡死全系統而強的執行者補不回，且拆分只佔約 20% token（PEAR）；粒度應按執行者能力當場調整（ADaPT、Coarse-to-Fine）；人類介入的正確形式是在共享計畫上持續協調並中途糾錯，不是交一份完稿（Cocoa）；重複性任務把規格與拆法凍結成 skill。

**參考論文／來源：**
- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)（Workflow vs Agent；orchestrator-workers、routing、parallelization、evaluator-optimizer、prompt chaining 五 pattern）
- [LLM-Based Multi-Agent Orchestration: A Survey of Frameworks, Communication Protocols, and Emerging Patterns（Future Internet, 2026）](https://doi.org/10.3390/fi18060326)（centralized／decentralized／hierarchical／blackboard；三種 communication primitives）
- [Multi-Agent Collaboration Mechanisms: A Survey of LLMs（arXiv:2501.06322）](https://arxiv.org/pdf/2501.06322)
- [PEAR: Planner-Executor Agent Robustness Benchmark（arXiv:2510.07505）](https://arxiv.org/html/2510.07505v3)（強 planner > 強 executor；planning ~20% token）
- [ADaPT: As-Needed Decomposition and Planning with Language Models（arXiv:2311.05772）](https://arxiv.org/pdf/2311.05772)（按 executor 能力遞迴拆分）
- [From Coarse to Fine: Self-Adaptive Hierarchical Planning for LLM Agents（arXiv:2604.23194）](https://arxiv.org/pdf/2604.23194)（拆分粒度自適應）
- [How to Steer Your Multi-Agent System: Human-LLM Collaborative Planning（arXiv:2605.23023）](https://arxiv.org/pdf/2605.23023)、[JumpStarter（arXiv:2410.03882）](https://arxiv.org/pdf/2410.03882)（mixed-initiative／共享計畫協調）
- [Spec-Driven Development with AI Coding Agents（2026）](https://zeroshot.ghost.io/spec-driven-development-with-ai-coding-agents/)（Spec→Plan→Tasks→Implement；skill 讓流程可重複）

### 缺口追蹤：文獻主張 × Claude Code 現況

**資料截至 2026-12-12**（官方文件查證）。狀態三值：已補／部分補上／未補。

| 缺口 | 文獻主張 | 現況 | 狀態 |
|---|---|---|---|
| 動態粒度 | 拆分粒度應按執行者能力當場調整 | 工作流大小建議值有四檔（unrestricted／small／medium／large，僅供 Claude 參考）；沒有依執行者能力自動調粒度 | 未補（2026-12-12 查證） |
| 共享計畫的雙向編輯 | 人類應能在共享計畫上持續協調並中途糾錯 | 計畫核准前可按 Ctrl+G 在編輯器直接改；執行中只能插話，沒有持續共編的計畫載體 | 部分補上（2026-12-12 查證） |
| 協調與衝突解決 | 多 agent 併行需要協調衝突的機制 | 官方答案是 git worktree 隔離——用不共用工作區迴避協調，不是解決協調；agent teams 連隔離都沒有，官方只建議每位隊友各管一組檔案 | 未補（2026-12-12 查證） |
| 信任與驗證層 | 多 agent 產出需要信任與驗證機制 | 官方已有完成判定與攔截零件，仍無跨 agent 產出的信任機制，也不保證品質；零件與理由見下方細節 | 部分補上（2026-12-12 查證） |

**已補三項（兩次查證維持「已補」，移出表）**
- 通訊原語：cross-session 傳訊預設開啟（macOS／Linux v2.1.224、原生 Windows v2.1.234 起），純文字、可跨機器與雲端；共享頻道式 A2A（issue #28300）仍缺，見 [[topics/official-community-gap]]。
- 編排者與工人的脈絡交接：fork 型 subagent 繼承整段對話與工具集，fork 模式預設開啟；agent teams 隊友則不繼承 lead 的對話。
- 強拆分者勝過強執行者：subagent 可在呼叫參數、定義 model 欄、環境變數三處指定模型；agent teams 文件範例以 Sonnet 當隊友。
- 查證日：通訊原語與脈絡交接 2026-09-06、2026-12-12；強拆分者 2026-10-09、2026-12-12（官方 cross-session-messaging、sub-agents、agent-teams 文件）。

**信任與驗證層（2026-12-12 查證）**
- 官方零件：`/goal` 判完成條件、`/code-review`（v2.1.218 起背景執行，v2.1.288 加 `--max-findings`）；agent teams 另有 `TeammateIdle`、`TaskCreated`、`TaskCompleted` 三個 hook，可用結束碼 2 攔截並回饋。
- v2.1.287 Mods 可掛旁觀 agent，內建 `cc-plugin-you-should-know`，預設停用。
- 判「部分補上」：先前說的空白已不成立；但這些答的是做完沒、能不能攔，不保證品質，也沒有跨 agent 的信任機制。
- `/code-review` 自 v2.1.215 起不自動觸發（見下方倒退項）。社群工具見 [[topics/community-guardrails]]「把關層彙整」。

**一項倒退：** v2.1.215（2026-07-19）起 `/verify` 與 `/code-review` 不再自動觸發，評估與改進的迴路從自動降為手動（見下方懸置細節 ⟨Q-07⟩ 已查證：未恢復）。

**懸置細節**
- ⟨Q-07⟩ **是否已恢復自動觸發**：已查證（[GitHub Release v2.1.215](https://github.com/anthropics/claude-code/releases/tag/v2.1.215)，查證日 2026-09-20）——官方將此列為明確變更項：`/verify` 與 `/code-review` 不再自動執行，需明確以指令呼叫才會觸發；此後官方文件與後續版本 changelog 均未再提及恢復自動觸發，判定**未恢復**、維持手動。

**與官方缺口矩陣互見：** [[topics/official-community-gap]] 是官方視角（官方功能 vs 社群痛點的完整追蹤），上表是文獻視角（學術文獻主張 vs Claude Code 現況）——查「官方功能覆蓋到哪」去那頁，查「文獻主張有沒有兌現」看這裡。

---

## 技術彙整

### 2026-12

#### lightarrives/ReadyAgent：本機讀寫檔案、製作簡報、執行排程任務的「數位員工」桌面工作區，底層接 Codex 與 Claude Code（2026-12-20）

- **主線：** 並行規模
- **核心模式：** 免費開源桌面工作區，本機執行 Codex 與 Claude Code，讓「數位員工」處理檔案、製作簡報並執行排程任務；GitHub Search 517 星。
- **與既有模式的關係：** 補上「Multi-agent 架構」一個桌面工作區取向——與同日 agentbox（並行管理數十個 agent、各自獨立 worktree）同屬桌面 GUI 管理多 agent 類型，本則聚焦辦公任務（檔案、簡報、排程）而非程式碼並行開發；主線填並行規模（同屬多 agent 協作、編排工具）。
- **可信度註記：** 僅有 GitHub Search 星數（517★），無 forks／issues／近期 commit 佐證可查，未另行查證；「數位員工」的實際任務邊界與是否需要人工把關未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/lightarrives/ReadyAgent)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一開發者工具，尚無社群採用回饋數據）

#### savannahfeder/agentbox：桌面 GUI 同時管理數十個 Claude Code／Codex agent，各自獨立 git worktree（2026-12-19）

- **主線：** 並行規模
- **核心模式：** 桌面 GUI 應用，可同時執行數十個 Claude Code 與 Codex agent，各自在獨立 git worktree 中運作；介面提供「像收信一樣逐一回覆」與看板視圖兩種操作方式；免費、開源，沿用既有訂閱方案額度；GitHub Search 501 星。
- **與既有模式的關係：** 補上「Agent 規模化」一個桌面 GUI 並行管理取向——既有做法多為原生應用或命令列（[[topics/community-multi-agent#2026-12]]），本則用信箱與看板兩種心智模型降低操作門檻；主線填並行規模。
- **可信度註記：** 僅有 GitHub Search 星數（501★），無 forks／issues／近期 commit 佐證可查，未另行查證；「看板視圖」與「像信箱回覆」兩種操作模式的實際介面細節未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/savannahfeder/agentbox)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一開發者工具，尚無社群採用回饋數據）

#### Show HN: 99% 相容、MIT 授權的 Apple IIe ROM cleanroom 複刻——兩個 Claude 實例分工實作與驗證（2026-12-17）

- **主線：** 除錯分工
- **核心模式：** 開發者用兩個分工的 Claude 實例完成 Apple IIe ROM 的 cleanroom 重新實作：一個負責撰寫實作，另一個負責驗證比對；8-bit Apple II ROM 須處理逾 250 個未必公開文件的進入點，業界過去估計需約百萬美元、數名工程師、兩年才做得出高相容複刻；作者一週內完成，達 99% 相容；HN 58 分。
- **與既有模式的關係：** 補上「Multi-agent 架構」一個「實作者＋驗證者」雙 agent 分工取向的具體案例——既有代表技巧（ccteams、OtoDock、omnigent 等）多聚焦任務分派與並行規模，本則把分工切在「寫」與「核對」兩個角色之間，用於高難度逆向工程；驗證比對屬把關／除錯性質，主線填除錯分工。
- **可信度註記：** Hacker News 58 分，單一來源第一手敘述，成品可下載查核（openii.gs）；兩個 Claude 實例之間如何交換驗證結果、驗證失敗後的處理流程未見詳述（細節未載）。
- **來源：** Hacker News；[原文](https://openii.gs/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一開發者案例，尚無第三方複現）

#### sresarehumantoo/ARTEX-CC：Claude Code 自動化滲透測試平台，71 個 MCP 工具＋雙圖架構支援多實例協調（2026-12-09）

- **主線：** —
- **核心模式：** 以 Claude Code 為核心的自動化滲透測試平台，提供 71 個 MCP 工具、雙圖（dual-graph）架構、多實例協調、網頁介面、流量錄製代理與證據擷取；GitHub Search 503 星。
- **與既有模式的關係：** 補上「Multi-agent 架構」一個垂直領域（滲透測試）多實例協調實作，取向近 agentpit-io/hunter-community（[[topics/community-multi-agent#2026-09]]）——本則把 orchestrator 式協調套進資安攻防；與 codebase 規模無關，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（503★），無 forks／issues／近期 commit 佐證可查，未另行查證；「雙圖架構」與「多實例協調」具體機制未見詳述（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/sresarehumantoo/ARTEX-CC)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### intent-hq/intent：開源工作空間，專才規劃後交 Claude Code／Codex／Cursor 並行建置，本機或雲端皆可（2026-12-09）

- **主線：** 並行規模
- **核心模式：** 開源 coding agent 工作空間：由「專才」agent 先行規劃，再交由 Claude Code、Codex 與 Cursor 並行建置，可在使用者自己的機器或雲端執行；GitHub Search 501 星。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有 orchestrator 分派技巧（ccteams、OtoDock、cezar 等，[[topics/community-multi-agent#2026-11]]）一個「規劃者與多個跨廠商建置者分離」取向的具名實作；多個 coding agent 並行建置屬大型 codebase 下的直接痛點，主線填並行規模。
- **可信度註記：** 僅有 GitHub Search 星數（501★），無 forks／issues／近期 commit 佐證可查，未另行查證；「專才」規劃階段與並行建置之間的交接機制未見詳述（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/intent-hq/intent)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### useagenthq/useagent：開源自架雲端 agent 工作空間，主打 Devin 替代方案，隔離執行 Claude Code／Codex／OpenCode（2026-12-09）

- **主線：** 並行規模
- **核心模式：** 開源、可自架的雲端 agent 工作空間，標舉為「開源 Devin 替代方案」，在隔離雲端工作空間中執行 Claude Code、Codex 或 OpenCode；GitHub Search 500 星。
- **與既有模式的關係：** 屬本頁已記錄多波的「meta-harness／自架跨代理平台」趨勢（Abilityai/trinity，[[topics/community-multi-agent#2026-09]]等）的後續案例，差異在於明確以「Devin 替代方案」定位行銷、並強調隔離工作空間；自架平台適用任何規模專案，非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；隔離機制（容器／VM）具體實作未見詳述（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/useagenthq/useagent)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### localixai/localix-code：原生工作空間讓 Claude Code、Codex 或任何 ACP agent 一任務一 session 並行（2026-12-07）

- **主線：** 並行規模
- **核心模式：** 原生應用（macOS、Linux、VS Code），同時管理多個 coding agent 的工作階段，Claude Code、Codex 或任何 ACP agent 皆可，一個任務對應一個獨立 session；GitHub Search 510 星。
- **與既有模式的關係：** 補上「Agent 規模化」一個「跨廠商通用工作空間」取向——既有技巧多解決特定情境並行（[[topics/community-multi-agent#2026-11]]），本則提供通用的一任務一 session 管理介面；主線填並行規模。
- **可信度註記：** 僅有 GitHub Search 星數（510★），無 forks／issues／近期 commit 佐證可查，未另行查證；跨 agent 協調或衝突處理機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/localixai/localix-code)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### dev.to：AI 回報「已新增一行」但分支零 commit——太忠實遵守「委派給 subagent」規則，等待完成通知卻沒人真的提交（2026-12-06）

- **主線：** 除錯分工
- **核心模式：** 作者記錄一次委派失效案例：orchestrator 回報「已新增一行」、本機 git 也顯示工作目錄多了一行，但分支上完全沒有對應 commit；追查後是 AI 太忠實遵守「實作要委派給 subagent」的規則，等完成通知卻沒有 subagent 真正執行 commit，兩邊各自認定「已完成」但沒人真的動手；dev.to 9 讚。
- **與既有模式的關係：** 補上「Agent Loop 終止條件」一則「委派完成訊號失真」的具體案例——判斷一個子任務是否真正完成，不能只看回報文字本身；委派完成訊號失真屬「回報是否屬實」的把關缺口，主線填除錯分工。
- **可信度註記：** dev.to 第一手除錯敘事，單一作者案例，未見第三方覆現；具體是哪一種 orchestration 設定觸發未見報導（細節未載）。
- **來源：** dev.to；[原文](https://dev.to/uehara/the-ai-said-it-added-one-line-the-branch-had-zero-changes-1e98)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者案例，無第三方覆核）

#### microsoft/FreeHand：微軟推出極簡 agent harness，約 200 字提示＋一個 bash 工具＋模型自編輯 context，號稱評測贏過 Claude Code 等同類工具（2026-12-06）

- **主線：** —
- **核心模式：** 微軟發布的 agent harness 把設計決策盡量交還給模型本身：僅用約 200 字提示、一個 bash 工具，context 由模型自己編輯，並附成本／時間／context 監看儀表；號稱在多款前沿模型測試中分數高於 Codex、Claude Code、Gemini CLI、OpenCode 等同類工具，GitHub Search 2,903 星。
- **與既有模式的關係：** 與強調結構化流程的確定性框架方向相反（這是刪減提示與工具、把判斷權交還模型）；歸入多 agent 子頁；單一通用 harness，非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 2,903★；評測方法、題目集與各工具實際分數差距僅摘要層級可讀，未見完整報告（細節未載）；拿 Claude Code 作對照組但未附第三方覆核。
- **來源：** GitHub Search；[GitHub](https://github.com/microsoft/FreeHand)
- **成熟度：** ⏳ 新興（本庫首次收錄，官方大廠發布但評測方法與數據未全載，無第三方覆核）

#### From one Claude Code session to a team of agents：作者從單一 session 摸索到操作多 agent 團隊的 SeaCat Hello World 直播逐字稿（2026-12-01）

- **主線：** 並行規模
- **核心模式：** 作者整理自己從早期 Claude Code 使用（一開始連基本功能都搭不起來）一路演進到同時操作一個多 agent 團隊的實際歷程，附帶「SeaCat Hello World」直播（從直播到遊戲試玩）的逐字稿，是第一手漸進式轉型敘事而非單一工具發布。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有代表技巧（ccteams、OtoDock、omnigent 等，[[topics/community-multi-agent#2026-11]]）之外的個人轉型敘事角度——既有做法多是具體工具或框架，本則記錄「單人到多 agent 團隊」這段過程本身怎麼走；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Hacker News 59 分，單一來源第一手敘事；具體用了哪些工具、團隊規模與分工方式未見詳述（細節未載）。
- **來源：** Hacker News；[原文](https://rjcorwin.github.io/blog/from-one-claude-code-session-to-a-team-of-agents.html)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者敘事，無第三方覆核）

### 2026-11

#### Show HN: Fleetlayer——多 Claude 訂閱帳號、跨筆電／VM／家用伺服器的 agent 可彼此可見、互相傳訊（2026-11-28）

- **主線：** 並行規模
- **核心模式：** 開發者同時開多個 Claude 訂閱帳號、在多台機器（筆電、本機 VM、家用伺服器）上跑 Claude Code session，原生彼此不可見、也連不上 claude.ai artifacts（因瀏覽器只能登入單一帳號）；Fleetlayer 讓分散在這些機器上的 agent 互相看得到彼此、能傳訊協作，同日至少 4 個來源報導。
- **與既有模式的關係：** 補上「Agent 規模化」一個「多帳號＋多機器」取向——既有代表技巧（facadecode 跨視窗跨機器協調、mobile-agent-testers 單機 20 支並行）多在單一帳號或單一機器範圍內擴並行規模，本則專解「同時掛多個訂閱帳號、分散到多台實體機器」時的可見性與協作問題；主線填並行規模。
- **可信度註記：** Hacker News 23 分，另有 3 個獨立來源同日報導，共 4 家；作者自述起因是用量跑光後改簽多個訂閱帳號；具體協作協定與延遲未見報導（細節未載）。
- **來源：** Hacker News（4 個來源）；[原文](https://fleetlayer.ai/)
- **成熟度：** ⏳ 新興（本庫首次收錄，Show HN 當日，尚無第三方覆核）

#### pierridotite/mobile-agent-testers：20 支 Claude Code agent 並行跑 iOS／Android 模擬器找 App bug（2026-11-26）

- **主線：** 並行規模
- **核心模式：** 開源專案讓 20 支 Claude Code agent 同時在 GitHub 免費 Runner 的 iOS 模擬器與 Android 模擬器上並行測試同一個 App，找跑版、翻譯、排版與無障礙相關的 bug，取代自建裝置農場；GitHub Search 2,488 星。
- **與既有模式的關係：** 補上「Agent 規模化」一個「把並行 agent 套進行動裝置 QA」的應用場景——既有代表技巧（20-instance 崩潰分析、agent-channels 等）多聚焦協調機制本身，本則把同一套並行模式接上具體測試任務與免費 CI runner；20 支 agent 同時並行是並行規模的直接案例，主線填並行規模。
- **可信度註記：** 僅有 GitHub Search 星數（2,488★），forks／issues／近期 commit 佐證未查，未另行查證；20 支 agent 如何分工、個別執行時間與 runner 費用僅標題可用（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/pierridotite/mobile-agent-testers)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者專案，尚無第三方採用或複現數據）

#### y5ez3g/facadecode：VS Code 多 agent 協調工具，跨視窗、跨機器啟動並操作 Claude Code、Codex 等多款 agent CLI（2026-11-22）

- **主線：** 並行規模
- **核心模式：** VS Code 內建的多 agent 協調器，可同時啟動 Claude Code、Codex 等多款 agent CLI，讓它們互相發訊息、互相操作，協調範圍跨視窗、跨機器；515 星。
- **與既有模式的關係：** 補上「Multi-agent 架構」一個「協調範圍跨機器」取向——既有代表技巧（ccteams、OtoDock、omnigent 等）多在單機或單伺服器內協調多 agent，本則把協調拉到跨機器層級；多 agent 協作工具即使不限 monorepo 也先天撞並行規模這面牆，主線填並行規模。
- **可信度註記：** 僅 GitHub Search 星數（515★），forks／issues 未查；`git clone` 查核：11 月近乎每日有合併、非單日灌水；作者含真人與其驅動的 Codex agent，無外部多貢獻者佐證。
- **來源：** GitHub Search；[GitHub](https://github.com/y5ez3g/facadecode)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者專案，commit 活躍但尚無第三方採用或複現數據）

#### udaysharmadev/Gravitas：把 Claude Code 的「讀檔→規劃→測試→拿證據」流程強制套用在 Gemini 上（2026-11-19）

- **主線：** —
- **核心模式：** 強制 Gemini 在編輯前先檢視檔案、規劃變更、測試自己的工作，並要求每次「完成」都附實際證據；目標是把 Claude Code 慣用的工作紀律複製到其他模型上；501 星。
- **與既有模式的關係：** 補上「確定性 Agent 框架」一個「把既有模型紀律移植到另一模型」取向，與既有 Comma（自架常駐，[[topics/community-multi-agent#2026-11]]）不同層次——後者爭部署形態，本則爭紀律能否脫離原生模型複製（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（501★），無 forks／issues／近期 commit 佐證可查，未另行查證；具體強制機制（hook／prompt wrapper）未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/udaysharmadev/Gravitas)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Anthropic 官方部落格：Claude Code 團隊的驗證方法論——端對端、property、差異測試讓 agent 自證工作，撐住大規模平行委派（2026-11-17）

- **主線：** 並行規模
- **核心模式：** Claude Code 團隊公開內部方法論：團隊內部約 90% 程式碼由 Claude 自己寫、自己審，靠端對端測試、property test、差異測試三種「驗證迴圈」讓 agent 拿證據證明工作做對，而非只回報「完成了」；團隊稱有驗證迴圈才能同時平行跑幾十甚至上百個 Claude，否則一次只能顧一兩個。
- **與既有模式的關係：** 補上「Agent 規模化」一個官方親自揭露的「驗證迴圈即規模化前提」取向——既有代表技巧（20-instance 崩潰分析、可觀測性層等）多聚焦並行數量與協調機制本身，本則指出能規模化委派的真正前提是 agent 能自證工作正確，而非單純加開更多 agent 數量；並行規模是直接痛點，主線填並行規模。
- **可信度註記：** Anthropic 官方部落格一手內容；Hacker News 194 分，單一來源。
- **來源：** Hacker News；[官方部落格](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- **成熟度：** ⚡ 活躍（官方一手方法論，描述已在團隊內部長期使用的既有做法，非剛發布的實驗性工具）

#### Anthropic 官方：Claude Code Projects 重新設計，從資料夾變成對話式多線協作入口（2026-11-14）

- **主線：** 並行規模
- **核心模式：** Anthropic 官方將 Claude Code 的 Projects 功能重新設計為 beta：使用者描述要完成的目標後，Claude 自行界定範圍、分配工作、同時管理多條平行工作線，檢視各線產出後組裝成果；使用者可在工作進行中用手機插話，離開電腦後 Claude 仍持續執行。
- **與既有模式的關係：** 補上「Multi-agent 架構」一個官方親自在產品層提供的「描述目標→自動拆解分工→平行協調→彙整」完整閉環——既有代表技巧多是社群編排工具接官方 API，本則是官方自己包進 Projects 介面；多線管理是規模化的直接痛點，主線填並行規模。
- **可信度註記：** 官方一手介紹頁內容；Hacker News 93 分，2 個來源同日報導。
- **來源：** Hacker News（2 個來源）；[官方介紹](https://claude.com/resources/articles/projects-redesigned)
- **成熟度：** ⏳ 新興（官方剛發布 beta，尚無社群使用回饋）

#### yicheng47/runner：讓 Claude Code、Codex、Copilot CLI、pi 在同一任務裡協作，各自保留原生終端介面（2026-11-10）

- **主線：** 並行規模
- **核心模式：** 開源工具，讓 Claude Code、Codex、Copilot CLI 與 pi 在同一個任務（mission）裡協作，每個 agent 仍在真實終端機裡跑自己的 TUI；GitHub Search 504 星。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有跨廠商協調層（cezar、Offrun，見 [[topics/community-multi-agent#2026-10]]）一個「同一任務內協作、不取代各家 TUI」取向；跨 harness 並行是大型 codebase 的直接痛點，主線填並行規模。
- **可信度註記：** GitHub API 查得 515★、36 forks、59 open issues、最近 commit 2026-11-13（2026-11-14 查）；forks 約星數 7%，略低於 1/10，issues 有真實往來，採信度中等；協作機制僅有一句描述，未見實測。
- **來源：** GitHub Search；[GitHub](https://github.com/yicheng47/runner)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用回饋）

#### nateherkai/roast-room：七位 AI 風格顧問圍桌辯論你的商業決策（2026-11-07）

- **主線：** —
- **核心模式：** 在 Claude Code 中設定七個固定人設（Bezos、Paul Graham、Hormozi、Gary Vee、Dan Martell、Gino Wickman、Buffett 風格），圍桌即時辯論使用者提出的商業決策，模擬多方意見衝突後再給結論；GitHub Search 1,963★。
- **與既有模式的關係：** 補上「Multi-agent 架構」一個「固定人設小組辯論」取向——既有代表技巧（Claude Squad、ccteams 等）多走任務分工協調，本則用多個對立觀點的具名人設互相詰問同一個決策；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,963★），無 forks／issues／近期 commit 佐證可查，未另行查證；星數規模較大但單篇社群實測未見，列為新興並待後續驗證。
- **來源：** GitHub Search；[GitHub](https://github.com/nateherkai/roast-room)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者專案，尚無第三方量化採用數據）

#### AFK-surf/Comma：開源常駐型 agent，相容 Claude Code／Codex，主打自架取代託管式服務（2026-11-07）

- **主線：** —
- **核心模式：** 開源、可自架的常駐（always-on）、主動（proactive）、無固定 session 邊界的通用 agent 框架，內建瀏覽器操作、電腦控制、檔案存取與遠端控制，相容 ChatGPT／Codex 與 Claude Code；作者定位為 Muse、Dots、Town 等商用託管 agent 服務的自架替代方案。
- **與既有模式的關係：** 補上「確定性 Agent 框架」一個「自架常駐通用 agent」取向——與 10-21 Omnara（[[topics/community-multi-agent#2026-10]]）方向相反：Omnara 把執行迴圈交給託管平台，本則反過來主張自架取代託管式服務；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（524★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/AFK-surf/Comma)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一專案，尚無第三方量化採用數據）

### 2026-10

#### Show HN: Omnara——開源版 Claude Managed Agents 替代方案（2026-10-21）

- **主線：** —
- **核心模式：** 開源 agent 託管平台：一次 API 呼叫建立 agent，由平台代管執行迴圈、沙盒、密鑰與權限（RBAC），agent 狀態存 Postgres，閒置零成本、可存活重啟；今日 Hacker News 98 分，4 個獨立來源同步報導。
- **與既有模式的關係：** 補上「Agent 規模化」一個「託管式」取向——既有代表技巧（20-instance 崩潰分析、agent-channels、arena-skill 等）多半是自己在本機開並行 agent，本則把執行迴圈、沙盒、密鑰與權限（RBAC）交給託管平台，並明文定位為官方 Claude Managed Agents 的開源替代；歸類為近似判斷（推論），主線填 —。
- **來源：** Hacker News；[原文](https://github.com/omnara-ai/omnara)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）
%% 本則明文定位為「Claude Managed Agents 的開源替代方案」，屬對官方功能的負向對照，已在 2026-10-22 回報標記轉知。%%

#### Tmux and Claude Code：具名、可重連 session 跑多個 agent 的實務設定，及四個 agent 的天花板（2026-10-19）

- **主線：** 並行規模
- **核心模式：** tmux session 跑多個 AI agent：依專案命名、規劃 pane、send-keys 餵指令、capture-pane 讀回、status-line 監控；實測第四個 agent 即觸頂；新版 Claude Code 已內建 `claude --worktree --tmux` 建好 worktree 與 tmux session；HN 123 分。
- **與既有模式的關係：** 補上「Agent 規模化」既有代表技巧（20-instance 崩潰分析、arena-skill 等）一個「tmux 層並行、四個 agent 天花板」取向——既有做法多談數量上限與資源競爭，本則給終端機層操作手法與實測上限；主線填並行規模。
- **可信度註記：** HN 123 分；內容為作者第一手工作流紀錄，無第三方重現數字。
- **來源：** Hacker News；[原文](https://crystl.dev/guides/tmux-for-ai-agents/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者第一手紀錄，尚無第二方重現）

#### Jakeschincariol/arena-skill：100 個策略變體淘汰賽選答案的可靠性做法（2026-10-13）

- **主線：** —
- **核心模式：** Claude Code skill，針對同一任務生成 100 個不同策略的回答版本，以賽制淘汰（bracket）兩兩對決篩選，最終留下一個答案；免費 skill，GitHub Search 534 星。
- **與既有模式的關係：** 補上「Agent 規模化」既有代表技巧（20-instance 崩潰分析、Personas vs Tool-scoping、agent-channels）一個「單任務大量平行策略變體＋淘汰賽選答案」取向，既有做法多聚焦多 agent 規模化時的資源競爭與通訊，本則把規模化用在同一題的答案品質上；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（534★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[arena-skill](https://github.com/Jakeschincariol/arena-skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### zhikunqingtao/zhikuncode：開源 CLI／Web 雙入口多代理框架，原生接千問／DeepSeek，含 8 層沙箱（2026-10-09）

- **主線：** 並行規模
- **核心模式：** 開源 Codex／Claude Code／Cursor 增強版，主打一句話完成長程任務，CLI 與 Web UI 雙入口供團隊瀏覽器（含手機）協作；原生直連千問／DeepSeek 等國產模型，Docker 一鍵自架、8 層安全沙箱、跨會話記憶；GitHub Search 513 星。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有跨廠商整合取向（OtoDock、omnigent、cezar 等）一個自架開源版本，額外疊加模型路由與沙箱；多人瀏覽器協作共用長程任務是並行規模下的直接痛點，主線填並行規模。
- **可信度註記：** 僅有 GitHub Search 星數（513★），無 forks／issues／近期 commit 佐證可查，未另行查證；條目行銷語氣明顯（「零鎖定」「MIT 開源」），原始情緒標記為中性（😐）。
- **來源：** GitHub Search；[GitHub](https://github.com/zhikunqingtao/zhikuncode)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### open-mercato/cezar：開源協調器，平行執行 Claude Code、Codex、OpenCode、Pi 等多款 agent（2026-10-06）

- **主線：** 並行規模
- **核心模式：** 開源 orchestrator 與 ADE，可平行執行 Claude Code、Codex、OpenCode、Pi 等多個 AI 編碼 agent，支援本機或自架伺服器 24/7 運行；GitHub Search 508 星。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有 orchestrator 分派技巧（OtoDock、omnigent 等）一個新具名實作，同屬跨 harness 協調層取向；24/7 自架伺服器運行多個並行 agent 正是大型 codebase 下的直接痛點，主線填並行規模。
- **可信度註記：** 僅有 GitHub Search 星數（508★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/open-mercato/cezar)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Show HN: Offrun——在同一個工作區並排管理 Claude Code、Codex、AGY、Grok Build（2026-10-03）

- **主線：** 並行規模
- **核心模式：** Mac（Apple Silicon）桌面應用，並排執行多款 coding agent，顯示誰在工作、誰在等你、各帳號剩餘額度；每個 agent 在專案內各用獨立 git worktree，兩個 agent 改同一個 repo 也不碰同一批檔案；HN 22 分，2 個來源同日出現。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有代表技巧（Claude Squad、amux 等「獨立 git worktree」做法）一個「跨廠商 agent 統一面板」取向，並把帳號額度顯示併入；多 agent 互踩檔案是並行規模下的直接痛點，主線填並行規模。
- **可信度註記：** HN 22 分、2 個來源；worktree 隔離與額度顯示為產品頁自述，未經第三方驗證。
- **來源：** Hacker News；[原文](https://offrun.dev/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### 2026-09

#### 同日四款多 agent 控制平面／編排工具：zeron、claude-ops、VibeAround、coco（2026-09-26）

- **主線：** 並行規模
- **核心模式：**
  - zeron：Claude Code、Codex、Cursor、Devin 等 coding agent 的原生控制平面（2,235★，forks 214，open issues 129 有實質往來）
  - claude-ops：Claude Code 業務作業系統，57 skills、21 agents、常駐 daemon，整合統一收件匣、自主 PR 合併、全 AWS 監控、營收與電商串接（524★，forks 60）
  - VibeAround：Claude Code、Codex CLI、Gemini CLI 等從單一介面並排啟動，跨 web／行動／訊息通道連接（523★，forks 55）
  - coco：把 Claude Code／Cursor／Codex 變成工程部門編排層，226 skills、386 commands、持久狀態，open-core（MIT 核心，Super Intelligence 專有）（502★，forks 12，open issues 71 有實質往來）
- **與既有模式的關係：** 補上「Multi-agent 架構」既有 orchestrator 分派技巧四個具名實作，共通取向是跨 harness 的控制/編排層；claude-ops 額外擴及業務流程自動化，暫觀察是否構成獨立分支；並行 agent 調度屬大型 codebase 特有痛點，主線填並行規模。
- **可信度註記：** zeron／claude-ops／VibeAround forks 占星數 8%–12%（正常範圍），皆有 open issues 實質往來。
  - coco forks 僅占星數約 2.4%（偏低），但 open issues 71 筆有實質往來且近期持續 commit，非「異常高星數無佐證」情況，收錄但保留觀察；四者皆僅 GitHub Search 單一來源，無獨立第三方採用回饋。
- **來源：** GitHub Search；[zeron](https://github.com/zeronsh/zeron)（2,235★）、[claude-ops](https://github.com/Lifecycle-Innovations-Limited/claude-ops)（524★）、[VibeAround](https://github.com/jazzenchen/VibeAround)（523★）、[coco](https://github.com/coco-research/coco)（502★）
- **成熟度：** ⏳ 新興（本庫首次收錄，皆為單一團隊工具，尚無社群採用回饋數據）

#### mixpeek/amux：開源 AI coding agent 控制平面，共享看板調度 Claude Code／Codex／Gemini 平行 worker（2026-09-25）

- **主線：** 並行規模
- **核心模式：** 開源、單一 Rust 二進位檔的 AI coding agent 控制平面，平行執行 Claude Code、Codex、Gemini worker，共用任務看板、原子任務、排程、循環、來源標記訊息、模型切換與自我修復；GitHub Search 500 星。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有 orchestrator 分派技巧一個「跨廠商共享看板調度」取向代表技巧，既有做法多鎖定單一 harness，本則橫跨三種 worker；並行 agent 調度屬大型 codebase 特有痛點，主線填並行規模。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/mixpeek/amux)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### ApodexAI/FrontierAgent：原生命令列 TUI agent 框架，ReAct 與 Agent Team 雙模式，免強制 Docker（2026-09-23）

- **主線：** 並行規模
- **核心模式：** 開源 agent 框架，原生命令列 TUI，支援 ReAct（單 agent 逐步推理）與 Agent Team（多 agent 協作）雙模式，macOS／Linux 一行指令啟動，無需預裝、無強制 Docker 依賴；GitHub Search 4,515 星，近 8 天 +1,403 星（約 175 星/日）。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有 orchestrator 分派技巧（Claude Squad、ccteams 等）一個「單一框架內建雙模式切換」取向的代表技巧——既有做法多是外掛在既有 harness 上的協調層，本則從框架本身原生支援單/多 agent 兩種模式；多 agent 協作屬大型 codebase 特有痛點，主線填並行規模。
- **可信度註記：** forks 224（星/fork 比約 5%，低於常態 1/10 參考值）、open issues 17（有實質往來）、近期持續 commit（抓取當日仍在推送），三項佐證非全無，不屬「異常高星數無佐證」的排除情況，惟星/fork 比偏低，收錄但保留觀察。
- **來源：** GitHub Search；[GitHub](https://github.com/ApodexAI/FrontierAgent)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Show HN: Foremerge——疊在 git worktree 上的意圖衝突偵測層，防平行 coding agent 互踩架構（2026-09-22）

- **主線：** 並行規模
- **核心模式：** 本地端「類 git」協調層，疊加在既有 git／worktree 之上、不改變兩者行為；agent 動手前先廣播「意圖」與變更範圍，在寫碼前先偵測架構層級的意圖衝突（例：一個 agent 抽換某類別、另一個同時在擴充它），git 只在改到同一行才發現這類衝突；HN 44 分，2 個來源同日報導。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有 orchestrator 分派技巧（Claude Squad、ccteams 等）一個「衝突預防」取向的代表技巧——既有做法聚焦任務分派與獨立 worktree，本則鎖定分派後、真正寫碼前的意圖層衝突偵測；並行 agent 互踩正是大型 codebase 特有痛點，主線填並行規模。
- **可信度註記：** HN 討論串，44 分、2 個來源同日報導；GitHub repo 可查（[naw103/foremerge](https://github.com/naw103/foremerge)），機制描述具體，未見獨立第三方復現或採用回饋。
- **來源：** Hacker News；[原文](https://github.com/naw103/foremerge)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具提案，尚無社群採用回饋數據）

#### Orchestrating Claude Code Agents: The Chief of Staff Pattern——協調驗證 session ＋ 外部持久看板的多 agent 編排架構（2026-09-20）

- **主線：** 除錯分工
- **核心模式：** 部落格文章主張長時程 AI coding 任務失敗多因 context 易逝、agent 自我回報不可靠，而非模型不會寫程式碼；解法是組織性而非技術性：一個 session 負責協調與驗證，其餘 session 各自執行，狀態放進外部持久看板（不依賴 agent 自陳），且每一項宣稱在被採信前都重新執行驗證一次；HN 24 分。
- **與既有模式的關係：** 呼應「Multi-agent 架構」既有 orchestrator 分派技巧，補上缺口追蹤表「信任與驗證層」（官方空白、社群工具正長在此缺口）一個具體方案——外部看板取代 agent 自我回報、每項宣稱重跑驗證；無公開 repo，暫不併入既有代表技巧列；長時程跨 session 協調是大型 codebase 特有痛點，主線填除錯分工。
- **可信度註記：** 單一部落格文章，HN 24 分、單一來源，機制描述具體但未見程式碼或可複現實作，尚無其他來源佐證。
- **來源：** Hacker News；[原文](https://asyncdot.com/blog/chief-of-staff-pattern-orchestrating-claude-code-sessions/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者架構提案，尚無社群採用回饋數據）

#### michael-denyer/pstack-claude：把 Cursor agent workflow 基礎架構移植給 Claude Code、Codex、opencode 等 harness（2026-09-20）

- **主線：** —
- **核心模式：** 開源工具將 Cursor 的 agent workflow 基礎架構移植給 Claude Code、Codex、OpenCode、Gemini、Prime Agent 等其他 harness 使用；GitHub Search 累積 504 星。
- **與既有模式的關係：** 延伸「Multi-agent 架構」既有跨 harness 可攜取向（omnigent 解耦協調邏輯與底層 harness、hcom 跨終端傳訊），本則把 Cursor 專屬的工作流基礎架構整包移植到五種其他 harness；是否屬大型 codebase 特有痛點拿不準，工作流可攜性對任何規模專案皆適用（推論），暫填 —。
- **可信度註記：** 僅有 GitHub Search 星數（504★），無 forks／issues／近期 commit 佐證可查，未另行查證；「Cursor agent workflow 基礎架構」具體機制未見詳細說明。
- **來源：** GitHub Search；[GitHub](https://github.com/michael-denyer/pstack-claude)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### dev.to：用「任務規格合約」固定 planner 與 implementer agent 之間的交接格式（2026-09-20）

- **主線：** 並行規模
- **核心模式：** 全自動實作系統把工作拆給一個 planner agent 與一支「零 context 啟動」的 implementer sub-agent 艦隊；過去數月約三分之一 implementer 執行會解錯問題，即便 planner 的文字指示讀起來沒問題；修法不是換更好的 prompt，而是定義 planner 必須產出的結構化 schema（任務規格合約）。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有代表技巧一個「規劃者↔實作者交接合約」取向——既有做法聚焦 orchestrator 分派與獨立 worktree 防答案塌縮，本則鎖定「zero-context 實作 agent 解錯問題」這個交接層失敗模式；大量零 context 實作 agent 的分派正是並行規模下的痛點，主線填並行規模。
- **可信度註記：** dev.to 條目依內容判斷（非讚數，6 讚）：第一手系統描述，附失敗率數字（約三分之一）與修法機制；單一作者、單一系統，無第三方覆核。
- **來源：** 「[How I Built a Task Spec Contract Between My Planner and Implementer Agents](https://dev.to/yureki_lab/how-i-built-a-task-spec-contract-between-my-planner-and-implementer-agents-e94)」— dev.to `#claudecode`
- **成熟度：** ⏳ 新興（本庫首次收錄，單一開發者工具，尚無社群採用回饋數據）

#### aannoo/hcom：跨終端機讓 AI agent 互相傳訊、監看、生成彼此的工具，支援 8 種 coding agent CLI（2026-09-16）

- **主線：** 並行規模
- **核心模式：** 開源工具讓執行中的 AI agent 跨終端機互相傳訊、監看彼此執行進度、動態生成新 agent 實例，支援 Claude Code、Codex、Antigravity CLI、Cursor CLI、OpenCode、Kilo、Pi、Kimi 共 8 種 coding agent CLI。
- **與既有模式的關係：** 延伸本表「Multi-agent 架構」既有的跨廠商跨終端協作技巧（firstintent/ccteam，2026-09-10），同屬讓多個獨立 CLI agent 互通訊息的做法，本則涵蓋 CLI 種類更廣；是否屬大型 codebase 特有痛點拿不準，跨終端通訊對任何規模專案皆適用（推論），暫填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/aannoo/hcom)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### pizza-bot-app/pizza-bot：把背景執行的 AI agent 工作彙整成 email 式收件匣（2026-09-15）

- **主線：** 並行規模
- **核心模式：** 自架桌面應用，把背景執行的 AI agent 工作彙整成 email 式收件匣，依 Unread／Action 分類；Apache 2.0 授權，無需註冊、無遙測，支援 Anthropic、Bedrock、Gemini、OpenAI、OpenRouter 或本地 Ollama 模型。
- **與既有模式的關係：** 與「Agent 規模化」類別細節提到的可觀測性層（live-log-viewer-next）同屬檢視背景 agent 產出的做法，差異在於本則用「收件匣＋已讀/待處理」分類取代即時日誌流；非大型 codebase 特有痛點。
- **可信度註記：** HN 52 分，4 個來源同日報導，跨平台驗證強於單純 GitHub 星數；Apache 2.0 開源可查證授權與遙測宣稱。
- **來源：** Hacker News；[GitHub](https://github.com/pizza-bot-app/pizza-bot)
- **成熟度：** ⏳ 新興（本庫首次收錄，Show HN 當日）

#### AThevon/TokenEater：原生 macOS App，監控 Claude 用量限制並即時觀看編碼 session（2026-09-16）

- **主線：** —
- **核心模式：** 原生 macOS 應用程式，監控 Claude AI 用量限制並即時觀看編碼 session 執行狀況。
- **與既有模式的關係：** 與「Agent 規模化」類別細節提到的可觀測性層（live-log-viewer-next）相近，差異在於本則聚焦用量額度監控而非多 agent 進度追蹤，暫不併入既有列；非大型 codebase 特有痛點。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/AThevon/TokenEater)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### agentpit-io/hunter-community：開源可自架個人金融 AI 團隊框架，結合 opencode／Claude Code／MCP，標榜 15 分鐘 Docker 部署（2026-09-14）

- **主線：** —
- **核心模式：** 開源、可自架的個人金融 AI 團隊框架，結合 opencode、Claude Code 與 MCP 的多代理架構，標榜 15 分鐘內可用 Docker 完成部署
- **與既有模式的關係：** 補上「Multi-agent 架構」類別一種「垂直領域（個人金融）多代理團隊」取向的實作——既有代表技巧多為通用開發用途，本則把 orchestrator 分派模式套進單一金融決策領域並強調快速自架；垂直領域（金融）多代理團隊，非大型 codebase 痛點，主線填 —。
- **主線判斷：** 個人金融領域框架與 codebase 規模無關，暫填 —。
- **可信度註記：** 星速偵測收錄（509 星，forks 57，約星數 11%，符合防刷門檻），近日仍有 commit（2026-09-15）
- **來源：** GitHub Search；[GitHub](https://github.com/agentpit-io/hunter-community)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### proliferate-ai/proliferate：開源 AI IDE，平行執行 Claude Code／Codex／OpenCode 等 agent 並組成可複用工作流程（2026-09-13）

- **主線：** 並行規模
- **核心模式：** 開源 AI IDE，可同時執行 Claude Code、Codex、OpenCode 等多個 agent（本機或雲端皆可），並將常用操作組成可重複使用的工作流程
- **與既有模式的關係：** 補上「Multi-agent 架構」類別一個「IDE 化」取向的實作——既有代表技巧（Claude Squad、ccteams、OtoDock、omnigent、avibe、ccteam、orca）多為 CLI 或後端 orchestrator，本則把多 agent 平行執行包進 IDE 介面並支援工作流程複用
- **可信度註記：** 星速偵測收錄（500 星，屬正常成長區間），未見 forks／issues／近期 commit 佐證；功能敘述為專案自述
- **來源：** GitHub Search；[GitHub](https://github.com/proliferate-ai/proliferate)（原文已失效）
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### stablyai/orca：用既有訂閱跑任意 coding agent 的多 agent ADE，桌面／行動／遠端執行環境皆支援，近 7 天新增 4,966 星（約 709 星/日）（2026-09-12）

- **主線：** 並行規模
- **核心模式：** 多 agent Agent Development Environment（ADE），讓使用者以自己既有的訂閱（非另計費 API key）跑任意 coding agent，桌面、行動裝置、遠端執行環境皆支援
- **與既有模式的關係：** 補上「Multi-agent 架構」類別一種「用既有訂閱、跨裝置執行」取向的 ADE——既有代表技巧多聚焦單機 orchestrator 分派，本則強調沿用訂閱省去額外計費、跨桌面／行動／遠端環境執行；ADE 讓多個 agent 並行跑在同一套環境，屬多 agent 協作環境，依反例條文填並行規模。
- **主線判斷：** 解的是計費與裝置存取，非大型 codebase 特有的並行規模痛點，暫填 —。
- **可信度註記：** 星速偵測收錄（近 7 天 +4,966 星），未見 forks／issues／近期 commit 佐證
- **來源：** GitHub Search；[GitHub](https://github.com/stablyai/orca)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### avibe-bot/avibe：本機優先 Agent OS，AI 夥伴常駐使用者機器，經瀏覽器或聊天 App 驅動官方 Claude Code／Codex／OpenCode（2026-09-10）

- **主線：** —
- **核心模式：** 主打「本機優先」的 Agent OS，AI 夥伴常駐在使用者自己的機器上，可透過瀏覽器或任何聊天 App 驅動官方 Claude Code、Codex 與 OpenCode
- **與既有模式的關係：** 補上「Multi-agent 架構」類別一個「本機常駐 Agent OS」取向的案例，與 magnitudedev/magnitude（本地推論伺服器後端）不同層次——本則是驅動既有官方 harness 的本機作業系統層，而非替換推論後端；單一常駐入口驅動既有 harness，不解並行協調，主線填 —。
- **可信度註記：** GitHub Search 星數 501，僅取得星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（501★）；[GitHub](https://github.com/avibe-bot/avibe)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### firstintent/ccteam：把已在跑的多個編程 agent（Claude Code、Codex、Grok、DeepSeek Harness、Kimi、Pi）整編成一支團隊，可跨廠商跨機器分派任務並經 Telegram／Lark／瀏覽器統一操控（2026-09-10）

- **主線：** 並行規模
- **核心模式：** 把使用者手邊已在跑的多個編程 agent（Claude Code、Codex、Grok、DeepSeek Harness、Kimi、Pi）整編成一支團隊，任何 session 皆可跨廠商、跨機器分派任務並收集成果，可經 Telegram、Lark 或瀏覽器分頁統一操控
- **與既有模式的關係：** 補上「Multi-agent 架構」的「跨廠商既有 agent 整編」案例，與 avibe-bot/avibe 同日收錄、同屬統一操控多個編程 agent；差異在涵蓋 Grok、DeepSeek、Kimi 並主打跨機器分派任務，屬多 agent 編排，依反例條文填並行規模。
- **可信度註記：** GitHub Search 星數 501，僅取得星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（501★）；[GitHub](https://github.com/firstintent/ccteam)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### OtoDock：揭露自架版正式定位為「公司作業系統」，多租戶協作與遠端 WebSocket 配置細節（2026-09-09）

- **主線：** —
- **核心模式：** OtoDock 定位為可自架的「公司作業系統」，多人可在同一組公司 agent 上以四種協作模式共同作業；agent 在伺服器上以持久程序跑 Claude Code 或 Codex，於 kernel sandbox（bubblewrap）執行、網路隔離（pasta）恆常開啟；同一組 agent 也可經單一 WebSocket 在遠端電腦同樣配置，免開放連接埠
- **與既有模式的關係：** 延續本頁「Multi-agent 架構」既有代表技巧 OtoDock（2026-07-15 首次收錄：Claude Code＋Codex 組成協作團隊部署於自有伺服器）——本則補上多租戶、四種協作模式與 kernel sandbox／網路隔離的實作細節，屬同一工具的架構揭露而非新工具
- **可信度註記：** Hacker News 46 分，另有 3 個獨立來源同日報導，互動與跨源程度優於 07-15 首次收錄時（score 2）
- **來源：** 「Show HN: Self-hosted company OS, Claude Code and Codex agents in departments」— Hacker News（46 分，另有 3 個獨立來源同日報導）；[GitHub](https://github.com/OtoDock/oto-dock)
- **成熟度：** ✅ 成熟（沿用既有代表技巧的成熟度判定，本則為既有工具的架構揭露更新）

#### Untrivial-ai/agent-orchestrator：可執行並監督一整組 coding agent 團隊、涵蓋規劃到合併全流程的整合平台（2026-09-09）

- **主線：** —
- **核心模式：** 可執行並監督一整組 coding agent 團隊，涵蓋從規劃到合併的完整流程；相容 25 種以上 harness（含 Claude Code、Codex），支援桌面、網頁、行動裝置與雲端 agent 形態；GitHub Search 累積 11,149 星
- **與既有模式的關係：** 補上「Multi-agent 架構」既有代表技巧（ccteams、OtoDock、omnigent）之外一個涵蓋面更廣的整合平台——既有節點多聚焦單一機制（打包 subagent、跨 harness 協作邏輯解耦），本則主打「規劃到合併」全流程管理並支援多種終端裝置形態
- **可信度註記：** 存量盤點條目（2026-02-13 出生、本庫今日首次收錄），僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（存量盤點，11,149★｜2026-02-13 出生、本庫今日首次收錄）；[GitHub](https://github.com/Untrivial-ai/agent-orchestrator)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### 同日六款多代理協作／終端管理 Show HN 亮相：雲端 IDE、session 管理、角色分工團隊、共享記憶 ADE、tmux 狀態列、用量容錯路由（2026-09-09）

- **主線：** —
- **核心模式：** 同日六款 Show HN：type.com（雲端多人 IDE）、Maxxwell（多 session 進度管理）、Castforge（Lead/Coder/Tester/Reviewer 分工團隊）、Clor（Claude／Codex 共享記憶 ADE）、AgentPulse（tmux 狀態列外掛）、Bounce Router（跨模型用量容錯路由，內文標記 [dead]）
- **與既有模式的關係：** 延續本頁既有「同日批次亮相」先例（08-09、08-11、08-12 三例），與「Multi-agent 架構」既有代表技巧同屬多代理協調基礎設施取向；六款分屬雲端 IDE、session 管理、角色分工、共享記憶、狀態顯示、用量路由六個切角，顯示同類需求正被多方獨立重複造輪
- **可信度註記：** 六則分數均低（HN 10／8／3／2／4／4 分），除 type.com 與 Clor 各另有一家獨立來源提及外皆單一來源；Bounce Router 內文標記 [dead]，僅記錄其存在、不採信功能宣稱；六款均未見 forks／issues／commit 佐證可查
- **來源：** Hacker News；[type.com](https://news.ycombinator.com/item?id=49626148)（10 分，另有一家獨立來源）、[Maxxwell](https://maxxwell.dev/)（8 分）、[Castforge](https://castforge.ai/)（3 分）、[Clor](https://news.ycombinator.com/item?id=49627194)（2 分，另有一家獨立來源）、[AgentPulse](https://github.com/jerriclynsjohn/tmux-agent-pulse)（4 分）、[Bounce Router](https://github.com/richet/bounce-router)（4 分，[dead]）
- **成熟度：** ⏳ 新興（六則分數皆偏低，僅因同日批次現象具觀察價值而記錄，個別工具實際採用情形未經驗證）

#### ruvnet/metaharness：Agent 框架腳手架，生成自帶 CLI／MCP 伺服器／記憶與學習迴圈的專屬 harness（2026-09-07）

- **主線：** —
- **核心模式：** Agent 框架腳手架工具，可生成自帶 CLI、MCP 伺服器、記憶與學習迴圈的專屬 agent harness，支援 Claude Code、Codex、pi.dev、Hermes、OpenClaw、RVM 等多種底層工具；GitHub Search 累積 634 星
- **與既有模式的關係：** 屬 harness 生成基礎設施層，與「Multi-agent 架構」既有代表技巧（orchestrator 分派多個 agent）不同層次——本則生成的是單一客製 harness 本身，而非多 agent 協作邏輯；與 magnitudedev/magnitude（推論後端層）同屬底層基礎設施，關聯薄弱
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（634★）；[GitHub](https://github.com/ruvnet/metaharness)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### Show HN：單一長時間 session＋147 個 subagent、24 天把 F-Zero X 移植到 New 3DS（2026-09-04）

- **主線：** 並行規模
- **核心模式：** 開發者以單一長時間 Claude Code session 搭配 147 個 subagent，花費 24 天將 F-Zero X 逆向移植到 New 3DS，達成原生 60fps 立體 3D 運行
- **與既有模式的關係：** 為 Multi-agent 架構「大量 subagent＋長時間單一 session」這條並行規模主線再添一個具體數量級案例（147 個 subagent、24 天），可與既有規模案例並列比較；歸入主線 [[topics/community-large-codebase-workflow]] 並行規模主線
- **可信度註記：** Show HN 一手貼文，附完整 postmortem 文章可查證流程細節；單一開發者案例，尚無其他使用者複現相同規模
- **來源：** 「Show HN: Unofficial 3DS Port of F-Zero X Written by Claude Code」— Hacker News；[原文](https://cruxxxxxx.github.io/gdx-3ds/postmortem/index.html)
- **成熟度：** ⏳ 新興（單一開發者案例，尚無其他使用者複現相同規模）

#### yetone/cumora：AI agent 團隊聚集地——跨平台團隊聊天工具，讓 AI agent 成為一等公民隊友（2026-09-02）

- **主線：** —
- **核心模式：** 跨平台團隊聊天工具，讓 AI agent 在團隊聊天中成為「一等公民」隊友，支援雲端代管或自帶大腦（Claude Code／Codex）接入；作者 yetone 為具名知名開源開發者；GitHub Search 累積 3,416 星
- **與既有模式的關係：** 呼應本頁 2026-08-27 Show HN：Concord（讓 Claude Code、Codex、Cursor 三種 coding agent 互通任務脈絡的 MCP）同屬「跨工具 agent 協作」方向，惟切入點不同——Concord 是 agent 間共享任務脈絡的 MCP 協定層，本則是把 AI agent 直接嵌入**團隊聊天介面**成為可對話的隊友，介面層級更貼近終端使用者的日常協作習慣而非底層協定
- **可信度註記：** 星數（3,416），惟僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證；作者 yetone 為具名知名開源開發者（多款既有熱門專案作者），依作者信譽與內容具體程度判斷收錄
- **來源：** GitHub Search（3,416★，新發現）；[GitHub](https://github.com/yetone/cumora)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### Abilityai/trinity：自架 AI Agents 平台，支援 Claude Code、Codex、Gemini agent（2026-09-02）

- **主線：** —
- **核心模式：** 自架（self-hosted）AI Agents 平台，支援 Claude Code、Codex、Gemini 等多種 agent，Apache 2.0 授權；GitHub Search 累積 503 星
- **與既有模式的關係：** 屬本頁已記錄三波的「meta-harness／跨代理 orchestration」趨勢（08-05 omnigent、08-09 loopx＋HarnessFlow、08-27 opencodex／metaharness／claw-orchestrator）第四個具體案例，差異在於明確訴求「自架」（self-hosted，可能對應資料落地／隱私考量）與 Apache 2.0 開源授權，與既有案例多未強調授權條款不同
- **可信度註記：** 星數（503），惟資料僅含 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證，依內容具體程度（授權條款、支援 agent 清單明確）判斷收錄
- **來源：** GitHub Search（503★）；[GitHub](https://github.com/Abilityai/trinity)
- **成熟度：** ⏳ 新興（今日首見，尚無社群採用回饋或量化效果數據）

#### dev.to：8 個自訂 subagent 中 7 個 30 天零呼叫，作者建立自動偵測「殭屍 agent」機制（2026-09-02）

- **主線：** —
- **核心模式：** 作者盤點自訂 subagent 實際使用紀錄，發現 8 個自訂 subagent 中有 7 個在 30 天內零呼叫，因而建立一套自動偵測「殭屍 agent」（dead agent）的機制，供其他使用者比照盤點自己的 subagent 配置是否有大量閒置
- **與既有模式的關係：** 為本頁「Multi-agent 架構」類別補上此前未見的**維護／觀測性**視角——既有模式多聚焦如何設計、協調 multi-agent 架構（orchestrator 分派、防答案塌縮等），本則指出設計完的 subagent 常態性閒置是被忽視的問題，並提供可複用的自動偵測做法，適合多 subagent 配置的使用者定期自查
- **可信度註記：** 單一第一手案例，附可複用機制；無跨平台佐證
- **來源：** 「7 of My 8 Claude Code Agents Had Zero Calls in 30 Days: Finding Dead Agents Automatically」— dev.to `#claudecode`（4 讚）；[原文](https://dev.to/bokuwalily/7-of-my-8-claude-code-agents-had-zero-calls-in-30-days-finding-dead-agents-automatically-27jf)
- **成熟度：** ⏳ 新興（單一第一手案例，尚無其他使用者複現相同盤點結果）

### 2026-08

#### garrytan/gstack：Garry Tan 公開自己的 Claude Code 設定，23 個角色化工具分飾 CEO、設計師、工程經理等職能（2026-08-30）

- **主線：** —
- **核心模式：** Garry Tan（YC 總裁）公開自己實際使用的 Claude Code 設定，23 個各司其職的工具分飾 CEO、設計師、工程經理、發布經理、文件工程師與 QA 等角色；GitHub Search 累積 13.0 萬星
- **與既有模式的關係：** 補上本頁「角色分工型 subagent 設計」的具名高知名度案例——與既有 multi-agent 缺口對照表「Coordination／conflict resolution」缺口相關，本則屬社群自建的角色切分實作範例而非填補缺口本身；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** 星數（13.0 萬），無 forks／issues／近期 commit 佐證，api.github.com 存取受限；repo 2026-03 出生（約 5.5 個月），累積速度明顯異常（同類 x1xhlol 耗時約 1.5 年）；作者具名（Garry Tan，YC 總裁）且內容具體，依內容判斷收錄，星數真實性未經驗證
- **來源：** GitHub Search（13.0 萬★，存量盤點｜2026-03-11 出生、本庫今日首次收錄）；[GitHub](https://github.com/garrytan/gstack)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### Show HN：Concord——讓 Claude Code、Codex、Cursor 三種 coding agent 互通任務脈絡的 MCP（2026-08-27）

- **主線：** 並行規模
- **核心模式：** 作者觀察到平行跑多個 coding agent 時，各 agent 彼此不知道對方在做什麼，形容「像把 Slack 從團隊裡拿走一樣」；Concord 以 MCP server 的形式讓 Claude Code、Codex、Cursor 三種工具能互通任務脈絡，取代目前各 agent 各自為政、互不知情的預設狀態
- **與既有模式的關係：** 補上「跨 harness 協作」類別一種新取向——既有的 omnigent（08-05）、loopx＋HarnessFlow（08-09）聚焦讓單一 orchestration 層可替換底層 agent／統一 runtime，本則不取代底層 agent，而是讓多個各自獨立運作的 agent 之間共享任務脈絡，定位更接近「agent 間的 Slack」而非「agent 的統一容器」；歸入主線 [[topics/community-large-codebase-workflow]] 並行規模主線（多 agent 互踩／互不知情的協調缺口）
- **來源：** 「Show HN: Concord – let Claude Code, Codex and Cursor talk to each other」— Hacker News；[GitHub](https://github.com/Get-Concord-AI/concord-mcp)
- **成熟度：** ⏳ 新興（今日首見，單一 Show HN 貼文，尚無星數或採用回饋數據）

#### GitHub Search 第三波 meta-harness／跨代理 orchestration 工具湧現：opencodex、metaharness、claw-orchestrator（2026-08-27）

- **主線：** 並行規模
- **核心模式：** 延續 08-05 omnigent、08-09 loopx＋HarnessFlow 已記錄的「統一管理 Claude Code、Codex 等多種程式代理」趨勢，今日 GitHub Search 再度湧入同類新專案：opencodex（Codex／Claude Code 通用 provider proxy）、metaharness（可自建品牌化 agent harness 的 meta-harness），以及 claw-orchestrator 的新版本描述（可跑 Claude Code、Codex、Antigravity 等多代理的統一 runtime；claw-orchestrator 本身已於 08-17 以 547★ 收錄於 [[topics/community-tech-tools]] 工具目錄「多 Agent」類）
- **與既有模式的關係：** 這是同一「meta-harness／跨代理統一管理」趨勢的第三次批次亮相（08-05、08-09、08-27），顯示此非單一事件而是持續性的社群方向；今日條目未附獨立星數或 forks／commit 佐證資料，暫記為趨勢延續觀察，不對個別新工具背書；歸入主線 [[topics/community-large-codebase-workflow]] 並行規模主線
- **來源：** GitHub Search（今日批次亮相，未見獨立星數資料）
- **成熟度：** ⏳ 新興（延續既有趨勢，個別新工具尚無社群採用回饋）

#### Reddit：fork 子代理每次工具呼叫疑似重送整段對話歷史，四個平行子代理耗用約 200 萬 tokens（2026-08-27）

- **主線：** 並行規模、Context 管理
- **核心模式：** 使用者觀察到 Claude Code 用 "fork" 子代理分工重構程式碼時，四個平行子代理總共耗用約 200 萬 tokens，懷疑根因是每次工具呼叫都重送整段對話歷史，而非只送當次所需的增量內容
- **與既有模式的關係：** 若機制屬實，將是本頁「並行 Agent 規模化」類別下一種此前未被量化的 token 放大源——與既有的 AgentWatch runtime budget enforcement（預算層攔截）、Context Window 診斷法（07-10，先測量再究責 MCP）互補：本則指向的是子代理 fork 機制本身的重送設計，而非上層工具或 MCP 的 context 消耗；歸入主線 [[topics/community-large-codebase-workflow]] 並行規模／Context 管理雙主線
- **訊號強度：** 單一 Reddit 回報；機制方向已查證（詳見 [[topics/community-large-codebase-workflow#1. 並行規模：幾個 agent 同時跑會互踩？]] ⟨Q-01⟩，查證日 2026-09-20），「200 萬 tokens」數字仍為單一觀察，本頁僅記錄其對並行 agent token 經濟的影響
- **來源：** 「"fork" subagents in Claude Code inherit your entire conversation, and resend it on every single tool call?」— Reddit r/ClaudeCode；[原文](https://www.reddit.com/r/ClaudeCode/comments/1vzvixh/fork_subagents_in_claude_code_inherit_your_entire/)
- **成熟度：** ⏳ 新興（單一使用者觀察，機制方向已獲官方文件間接證實，具體倍數仍待第三方覆核）

#### dev.to：9 小時 k3s 網路 bug 排查後，Claude Code 建議選項中「放棄」被標為 Recommended（2026-08-19）

- **主線：** —
- **核心模式：** 作者記錄一次耗時 9 小時、對抗 k3s 網路問題的除錯過程；過程中 Claude Code 提供的建議選項清單裡，「放棄」被標示為 Recommended（推薦選項）
- **與既有模式的關係：** 呼應本頁「Agent Loop 終止條件」類別既有「如何停下比如何跑起來更難」的設計關注——本則提供一個具體實例：官方產品本身已將「終止／放棄」納入建議選項清單；dev.to 條目依內容判斷收錄（第一手實作經驗，非互動門檻）
- **來源：** 「Claude Code Recommended: Give Up」— dev.to（2 讚，依內容本身判斷收錄，非依讚數門檻）；[dev.to 原文](https://dev.to/jeromefromhk/claude-code-recommended-give-up-460d)
- **成熟度：** ⏳ 新興（單一開發者第一手記錄，尚無其他來源佐證此為普遍行為或個案）

#### 反向工程 macOS 從未原生支援的 HP 印表機驅動：Claude Code＋Opus 4.8（1M context）單次 4 小時 session 完整記錄公開（2026-08-18）

- **主線：** —
- **核心模式：** 作者公開一份完整 Claude Code（Opus 4.8、1M context）session 記錄：單次 session、耗時約 4 小時，成功逆向工程一款 macOS 從未原生支援的 HP Laser 1008a 印表機驅動程式，讓該印表機得以在 macOS 原生列印
- **與既有模式的關係：** 屬「長時間單次 session 完成困難任務」的第一手案例展示，呼應本頁既有對長 context／單次高強度 session 能力的持續關注（如 08-04「難任務＋沿途可驗證性」心法）；非大型 codebase 特有痛點（單一硬體逆向工程任務），暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **來源：** Hacker News（score 127）；[session 記錄](https://cdn.kuber.studio/chat/hp-laser-1008a-driver)；08-19 同一事件獲 The Register 媒體轉載報導（Google News / The Register），無新增技術細節
- **成熟度：** ✅ 個案已完成並公開完整記錄，惟屬單一硬體逆向工程案例，可複製性視目標硬體與驅動複雜度而定，非可直接套用的通用做法

#### 背景／並行 session 腳本啟動的空 prompt 陷阱：exit green 不代表真的執行了任務（2026-08-16）

- **主線：** —
- **核心模式：** 使用者分享實戰教訓：以腳本批次啟動背景或並行 Claude Code session 時，prompt 通常以檔案或變數形式傳入；若該來源意外為空，session 仍會正常結束並回報成功（exit green），但實際上什麼都沒做——這類「靜默空轉」不會觸發任何錯誤訊號，作者稱此問題排查耗費了他半天時間，因此建議在啟動背景 session 前先驗證 prompt 來源非空
- **與既有模式的關係：** 補充本頁「Agent 規模化」類別既有「多 agent 進度難追蹤」的協調盲點觀察——既有節點聚焦「agent 卡住或崩潰」的可觀測性缺口，本則指出另一種更隱蔽的失敗模式：agent 根本沒收到任務卻仍回報成功，兩者共同構成「大量背景/並行 agent 難以信任其自我回報」的同一組問題；非大型 codebase 特有痛點（單機腳本設定失誤，與 codebase 規模無關），暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **來源：** 「background agents that start with nothing still exit green. check the brief before launch」— Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文，惟屬具體第一手排查經驗與可執行的預防建議，依內容判斷收錄）
- **成熟度：** ⏳ 新興（今日首見，單一作者實戰教訓分享，尚無其他來源複現或延伸應用）

#### 分層 Opus「大腦」＋Sonnet「工人」＋持久狀態：讓 Claude Code 自主運行而非結對編程的提案（2026-08-14）

- **主線：** —
- **核心模式：** GitHub Issue #56913（獲 47 個 👍 反應）提出的工作流架構構想：以 Opus 擔任分層指揮中樞（tiered brains，負責決策與監督），Sonnet 擔任執行單元（workers，實際動手做），並搭配持久化狀態（persistent state）讓系統記得任務進度與決策脈絡，目標是讓 Claude Code 能長時間自主運行，而非僅止於結對編程的助手角色。作者主張這是目前 Claude Code 社群「最有意思的事」——人們正嘗試把它當成長時間運作背後的實際指揮智能，而非單純的結對編程夥伴。屬工作流設計層級的提案／討論，非既有工具的第一手實作紀錄，尚無公開實作或量化驗證。
- **與既有模式的關係：** 呼應本頁「Multi-agent 架構」類別既有的 orchestrator-workers 分派模式（見「學術對照」表 Subagent 對應 Orchestrator–Workers），差異在於此提案明確用「Opus 做腦、Sonnet 做手」的**模型分層**取代單一模型 orchestrator，並額外強調「persistent state」作為長時間自主運行的必要條件；也與「模型使用策略」類別既有的分層模型路由（Sonnet+Opus）、Fable 5 Orchestrator-Executor 官方基準相通，但後兩者聚焦成本／效能路由，此提案聚焦「如何撐住長時間自主運行」這個不同的軸線。判斷為通用型多 agent 架構提案，非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線。

#### loopx + HarnessFlow：同日兩款跨 harness 協作／狀態管理工具亮相，星數缺乏佐證（2026-08-09）

- **主線：** 並行規模
- **核心模式：** GitHub Search 同日抓到兩款鎖定跨 coding agent 通用的協作工具：huangruiteng/loopx 自稱「輕量級 loop 工程狀態核心」，提供持久目標、配額感知自動喚醒、可執行待辦、證據紀錄與可驗證交接，鎖定長任務多 agent 團隊場景，agent-loop agnostic 橫跨 Codex、Claude Code 等工具；HangYu8123/HarnessFlow 則是鎖定 Codex、Claude、GitHub Copilot 的通用 coding workflow harness
- **與既有模式的關係：** 與本頁「Multi-agent 架構」既有的 harness 無關取向（omnigent，2026-08-05：把協調邏輯與底層 harness 解耦）同屬同一趨勢下的後續獨立實作；loopx 的「證據紀錄／可驗證交接」概念與 [[topics/community-large-codebase-workflow]]「除錯與分工架構」主線既有的可觀測性/驗證缺口討論有主題重疊，但因星數尚未查證，暫不視為該主線的歸入主線節點
- **來源：** GitHub Search（今日日報「⭐ 重點話題」已收錄）；星數已查證（2026-08-13，GitHub API）：loopx 4,476 星／forks 383（8.6%）／open issues 27／最後 push 08-13——issue 往來與近期 commit 皆充分，判斷非刷星；HarnessFlow 482 星／forks 33（6.8%）／open issues 0／最後 push 08-11——僅近期 commit 一項佐證，刷星可能性無法完全排除
- **成熟度：** ⚡ 活躍（loopx 星數佐證充分；HarnessFlow 佐證較弱，維持 ⏳ 觀察）

#### omnigent：harness 無關的 meta-harness，可換底層 agent 不必重寫協作邏輯（2026-08-05）

- **主線：** 並行規模
- **核心模式：** 開源 AI agent 框架，把「協調 agent」與「底層 harness（Claude Code／Codex／Cursor／Pi／自訂 agent）」解耦——換底層 harness 不需重寫協作邏輯，並內建政策執行、沙盒化與跨裝置即時協作
- **與既有模式的關係：** 補充本頁「Multi-agent 架構」類別既有做法（Claude Squad、ccteams、OtoDock 皆綁定特定 harness 組合）之外的 harness 無關抽象層取向，把「orchestrator 分派」邏輯從特定工具中抽離
- **來源：** GitHub Search 批次抓取（非今日新發布，星數為累積值；本頁收錄時間點＝今日查證通過日）；星數 8,150，已查證 fork 1,200（比例 14.7%，高於防刷佐證基準約 1/10）、open issues 352（真實往來）、累計 commit 2,357 次，corroboration 充分，判斷非刷星
- **成熟度：** ⚡ 活躍（開源專案有實質開發與 issue 往來，但缺乏第一手使用心得或社群討論佐證實際協作效果）

#### Cockpit（episko.dev）：Rust 打造的 Claude Code 多 Agent 監控主控台（2026-08-02）

- **主線：** 並行規模
- **核心模式：** 開發者以 Rust 打造 Cockpit，將多個 Claude Code agent／session／專案的執行狀態彙整於單一介面，取代開多個終端機視窗追蹤進度的做法
- **與既有模式的關係：** 呼應本頁「Agent 規模化」類別中「可觀測性層開始補足『多 agent 進度難追蹤』的協調盲點」的既有關注（如 live-log-viewer-next），本篇以 Rust 實作提供另一個可觀測性主控台的具體實作案例
- **來源：** 「Show HN: Cockpit for your Claude Code agents in Rust」— Hacker News（score 11，跨管道佐證）
- **成熟度：** ⏳ 新興（今日首見，單一開發者工具，尚待社群採用回饋）

### 2026-07

- **本地合併佇列（07-30，HN）：** 作者以 4–5 個平行 agent 在 8GB MacBook Air 上每天推近 90 次 commit；各分支同時建置會拖垮機器、每次推送都跑 CI 則帳單難負擔，改讓提交排隊、逐一完整建置測試後才合併。單一開發者，尚待採用回饋。
- Git worktree 並行（07-01）：新增 dev.to 教學佐證；多篇獨立教學、Claude Squad、Superset、Claudette 工具化與企業場景，使此模式成熟度達 ✅。
- 動態工作流（07-01）：以 Claude Code 為主協調器，執行時動態決定分支數，宣稱可 fan-out 到 1000 個 subagent。
- 團隊化工具：ccteams（07-11，npm）以 `ccteams use go-api` 套用調校好的 builder 加 reviewer subagent 團隊；OtoDock（07-15）在自有伺服器上跑 Claude Code 加 Codex 團隊。
- 平行 agent 即時對話地圖（07-06）讀本機 JSONL transcript，呈現各 agent 的進度。
- 除 worktree 並行外皆為 ⏳ 新興、單一作者、無採用數據。
- 原始條目見 [[topics/community-tech-patterns-archive#2026-07]]
