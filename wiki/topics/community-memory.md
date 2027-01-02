---
page: "topics/community-memory"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2027-01-02"
last_news_update: "2027-01-01"
status_main: "ongoing"
days_since_news: 1
parent: "topics/community-tech-patterns"
children: "[]"
page_role: "child"
days_since_news_subtree: 1
inbound_links: 11
attribution_count: 25
attribution_last: "2027-01-01"
top_source: "github"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 社群做法：記憶、CLAUDE.md 與 context

社群讓 Claude Code 記得專案的做法：跨 session 記憶、context 怎麼不被撐爆的逐則證據。CLAUDE.md 怎麼寫不在這頁，見 [[topics/coding-workflow-guide#1. 一個沒被 Claude Code 碰過的 repo，要放哪些 md]]。

**狀態：** ongoing
**領域：** 🌐 社群
**上層：** [[topics/community-tech-patterns]]
**開始日期：** 2026-07-10
**最後更新：** 2027-01-02
**最後新聞更新：** 2027-01-01

> **新增一款跨 Claude Code／Codex／Cursor／任意 MCP client 共用的記憶系統**（2027-01-01）
> mirabase：檔案版本化保存＋可檢索長期記憶，編譯成單一、附引用、token 預算受限的情境包，供多個 client 共用同一 Space；GitHub Search 收錄時已 2,251 星。

---

## 摘要

最常見的做法是兩層：底層用官方 auto memory，讓 Claude 跨 session 自己記筆記（[官方 memory 文件](https://code.claude.com/docs/en/memory)；每個 session 載入多少、它不是強制設定，見 [[topics/community-large-codebase-workflow]] 第 3 線）；上層把已確定的決策寫回 repo——CLAUDE.md、spec、ADR——不靠模型自己記住。context 這邊的共識是少讀、按需取回，不預先塞滿。

收斂了沒：方向收斂了（[[topics/community-pattern-trends]] 趨勢九），做法沒有。七月以來每週都有新的記憶工具進來，格式互不相通，沒有一條路線經過第二方採用驗證。十月底一批本機記憶工具（scope-recall-hermes、open-second-brain 等）都主打「可檢視、可修正、來源可追溯」，仍是單篇佐證。該裝哪個先看 [[topics/community-tech-tools]]「每開新 session 都要重講一遍」那一列。

---

## 目前結論

跨 session 記憶該用哪一層、CLAUDE.md 怎麼寫，該怎麼做寫在 [[topics/coding-workflow-guide#1. 一個沒被 Claude Code 碰過的 repo，要放哪些 md]]（「東西該放哪一層」與官方的 include／exclude 清單）；context 怎麼讀得省在 [[topics/coding-workflow-guide#官方的 session 經營建議]]；規則怎麼保鮮在 [[topics/coding-workflow-guide#8. 規則怎麼不腐爛]]。本頁只留逐則證據。

**逐類證據摘要**（哪一類現在看到什麼、還缺什麼）
- **記憶**：官方 auto memory＋把決策寫回 repo 是現在的底；2026-11-07 Anthropic 研究部落格首次公開「編碼—整併—取回」三階段設計框架，是官方對記憶該留什麼、該忘什麼的第一份一手說明，但機制細節未全載，還沒有社群實作拿來對照；
  - 社群工具（claude-mem、projectmem、memory-forge-rs、scope-recall-hermes、open-second-brain 等）各走一路，賣點多是記憶可檢視、可修正、來源可追溯，皆只有星數佐證。**接下來看什麼：** 有沒有人拿官方框架的三階段去評比這些工具，或在同一個專案上並排比較。
  - 2026-11-26 session-vault.dev 補的是另一層：用自有金鑰加密備份 session 逐字稿，避開官方預設 30 天自動清除、換機後可還原接續（HN 10 分、加密細節僅作者自述）；與 claude-tandem（搬移帳號身分）不同層次，皆單一作者。
  - 2026-12-27 Mote 走「跨環境 Agent 記憶」：本地 Markdown＋Git 當共用後端，讓 Claude Code、Codex、Antigravity 三款工具換著用仍接得上脈絡（GitHub 502 星，單一作者）。
  - 2027-01-01 mirabase 再加一層：版本化檔案＋可檢索記憶編譯成附引用、token 預算受限的情境包，供 Claude Code、Codex、Cursor 與任意 MCP client 共用同一 Space（GitHub 2,251 星，單一作者）。
- **Agent 寫出的文件**：2026-10-08 有人提出把規劃文件發布到可持久引用的連結，避免檔案被取代後脈絡消失；單一作者做法，還在試。
- **CLAUDE.md 怎麼寫**：見 [[topics/coding-workflow-guide#1. 一個沒被 Claude Code 碰過的 repo，要放哪些 md]]，本頁不另寫一份；新證據見下方技術彙整 2026-11、2026-12 兩則（Gauge 用成功率回頭修文件；三組對照量測長度本身）。
- **Context**：即時取回優於預先載入；2026-11-02 context-mode 把工具輸出攔在本機 SQLite、只回傳搜尋結果，是同一方向的新做法；官方 2026-07-26 移除逾 80% Claude Code 系統提示詞，是這條路唯一的廠商一手依據（見下方 2026-07）。

**機制細節**
- **記憶與知識管理**：OKF 標準化 agent 知識格式供團隊共用；已否決方案未結構化記錄會導致 agent 重新實作已被殺掉的方案；OzBrain 主張取代傳統筆記/任務管理工具，鎖定團隊共用而非單一使用者記憶；Karpathy 式 LLM wiki 這條路線的設計對照見 [[topics/llm-wiki-pattern]]
  - 這一類公開實作的每日 GitHub 星數走勢見 [[topics/skill-interest-watch]]。

---

## 技術彙整

### 2027-01

#### mirabase/mirabase：把檔案匯入、版本化保存，編譯成單一、附引用且限制 token 預算的情境包，供 Claude Code、Codex、Cursor 與任意 MCP client 共用（2027-01-01）

- **主線：** 索引記憶
- **核心模式：** 開源的 AI agent 記憶與情境系統：檔案匯入後版本化保存、做成可檢索的長期記憶，任務開始時編譯成單一、附引用、限制 token 預算的情境包；一個 Space 由 Claude Code、Codex、Cursor 與任意 MCP client 共用。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧一個「版本化檔案＋可檢索記憶＋編譯成附引用 token 預算包」的實作取向；與 12-27 收錄的 Mote（純 Markdown＋Git 共用記憶）同屬跨工具共用記憶，差異在多一層「編譯成帶引用、限 token 預算的情境包」。
- **可信度註記：** 可照做的機制：檔案版本化保存＋可檢索長期記憶，編譯成單一、附引用、token 預算受限的情境包，供多個 client 共用同一 Space；GitHub Search 收錄時已有 2,251 星，forks／issues／近期 commit 佐證未見報導（細節未載）。
- **來源：** GitHub Search；[原文](https://github.com/mirabase/mirabase)
- **成熟度：** ⏳ 新興（本庫首次收錄，剛發布專案，尚無第三方使用回饋）

### 2026-12

#### How to Test Whether Your CLAUDE.md Is Too Long：三組對照測同一任務，量出自己的檔案從 326 bytes 長到 16,152 bytes（2026-12-26）

- **主線：** —
- **核心模式：** 用「不帶 CLAUDE.md／精簡版／完整版」三組對照跑同一個任務，量化比較 CLAUDE.md 長度對結果的影響，而非憑感覺砍規則。
- **與既有模式的關係：** 補上「CLAUDE.md 怎麼寫」既有代表技巧一個「用對照實驗量測，不是主觀判斷」的檢測方法；既有做法（Gauge 用成功率回頭修文件）量的是任務成功率，本則量的是檔案本身該不該砍。
- **可信度註記：** 量過的數字：作者自己的 CLAUDE.md 從 326 bytes 長到 16,152 bytes，用此法清理後降到 13,842 bytes，仍判斷有優化空間。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/burakboduroglu/how-to-test-whether-your-claudemd-is-too-long-4knh)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者第一手方法分享，尚無其他使用者複現回饋）

#### mcncarl/Mote：讓 Claude Code、Codex、Antigravity 共用同一份本地 Markdown 專案記憶（2026-12-27）

- **主線：** 索引記憶
- **核心模式：** 把專案決策、偏好與進度存成本地 Markdown 檔，作為 Claude Code、Codex、Antigravity 三款工具共用的專案記憶；換工具接著用、靠 Git 歷史追蹤變更，不綁定單一 agent 工具的私有格式。
- **與既有模式的關係：** 補上「跨環境 Agent 記憶」既有代表技巧一個以純 Markdown＋Git 為底、不依賴特定工具專屬格式的最小化實作；處理的是換 agent 工具時要重新交代脈絡的痛點。
- **可信度註記：** 可照做的機制：決策與進度落地為本地 Markdown，三款工具共讀共寫、以 Git 歷史取代額外資料庫層；GitHub Search 收錄時已有 502 星，forks／issues／近期 commit 佐證未見報導（細節未載）。
- **來源：** GitHub Search；[原文](https://github.com/mcncarl/Mote)
- **成熟度：** ⏳ 新興（本庫首次收錄，剛發布專案，尚無第三方使用回饋）

#### Job hunting with Claude Code：十週求職、293 次 commit、一份 offer——靠 markdown 檔＋git＋幾個 skill 撐起跨 session 記憶（2026-12-18）

- **主線：** —
- **核心模式：** dev.to 作者分享十週求職過程使用 Claude Code 的經驗：用一份 markdown 檔記錄求職狀態、git 版控留下歷史紀錄、再搭配幾個 skill，讓原本每個 session 之間會忘記一切的 agent 維持跨 session 的連續性記憶，最終拿到一份 offer，累積 293 次 commit。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧一個「markdown＋git 當記憶後端、用在非程式碼任務（求職）」取向——既有做法多鎖定程式碼專案記憶，本則搬到求職這個非典型任務。
- **可信度註記：** dev.to 5 讚，依本類別規則以內容判斷而非讚數；具體 markdown 檔案結構、幾個 skill 各自的功能與踩雷細節僅標題與摘要可用，原文細節未載。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/chuckm/job-hunting-with-claude-code-ten-weeks-293-commits-and-an-offer-3kk3)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者第一手經驗分享，尚無其他使用者複現回饋）

#### RinDig/icm-architect：把流程、想法或問題設計成「ICM workspace」，用資料夾結構本身當 agent 架構（2026-12-08）

- **主線：** —
- **核心模式：** Agent skill，把任何流程、想法或問題設計成一個「ICM workspace」——用資料夾結構本身承載 agent 架構，也能把既有資料夾重整成這種結構；近 2 天星速 +3,078（約 1,539 星/日）。
- **與既有模式的關係：** 補上「記憶與知識管理」（claude-mem、projectmem 等，[[topics/community-memory#2026-11]]）之外的「資料夾結構本身承載 agent 架構」取向——既有做法多靠額外儲存層記知識，本則讓資料夾層級直接表達流程拆解。
- **可信度註記：** 星速訊號為近 2 天 +3,078 星（約 1,539 星/日），非累積總星數；無 forks／issues／近期 commit 佐證可查，未另行查證，暴衝速度本身不足排除灌星可能。
- **來源：** GitHub Search；[GitHub](https://github.com/RinDig/icm-architect)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，星速暴衝但無第三方採用回饋佐證）

### 2026-11

#### session-vault.dev：Claude Code plugin 加密備份 session 逐字稿，跨機器接續對話（2026-11-26）

- **主線：** —
- **核心模式：** Claude Code plugin，用使用者自己機器產生的金鑰加密備份 session 逐字稿，避開官方預設 30 天自動清除，換新筆電或清空硬碟後可還原並接續對話；Show HN 當日，10 分。
- **與既有模式的關係：** 第 0 條路由表「跨環境 Agent 記憶」補一個「備份並還原會被清除的 session 本身」取向——與 altsang/claude-tandem（[[topics/community-memory#2026-11]]，搬移帳號身分）不同層次。
- **可信度註記：** Hacker News Show HN，10 分，單一來源；加密機制與金鑰保管方式僅作者自述，未見第三方稽核。
- **來源：** Hacker News；[session-vault.dev](https://session-vault.dev/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者 plugin，Show HN 當日，尚無社群採用回饋數據）

#### avenoxai/avenoxbeyin：Obsidian＋Claude Code 打造的「AI 第二大腦」，提供跨 session 持久記憶（2026-11-21）

- **主線：** —
- **核心模式：** 以單一指令啟動的開源系統，整合 Obsidian 與 Claude Code，提供跨 session 持久記憶，宣稱可作為使用者的「AI 第二大腦」。
- **與既有模式的關係：** 補上「記憶與知識管理」既有社群工具（claude-mem、projectmem 等，[[topics/community-memory#2026-10]]）一個「借用 Obsidian 筆記庫當記憶後端」取向——既有做法多自建儲存格式，本則直接接上既有 Obsidian 生態。
- **可信度註記：** 僅有 GitHub Search 星數（515★），無 forks／issues／近期 commit 佐證可查，未另行查證；「持久記憶」的寫入頻率與衝突處理機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/avenoxai/avenoxbeyin)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Anthropic Research：拆解 agent 記憶系統——編碼、整併（該留什麼、該忘什麼）、取回三階段設計框架（2026-11-07）

- **主線：** —
- **核心模式：** Anthropic 研究部落格提出為 agent 設計記憶系統的類人框架：仿海馬迴即時編碼經驗，區分哪些經驗該被保留、何時該整併或遺忘，再談取回時機，並以「人生只能回顧才看懂、卻必須向前活」的矛盾類比記憶設計本身的取捨。
- **與既有模式的關係：** 補上「記憶與知識管理」官方一手的設計框架，與既有社群工具（claude-mem、projectmem 等，[[topics/community-memory#2026-10]]）並列比較——官方首次公開談「編碼—整併—取回」三階段式設計哲學，而非單一記憶工具的實作細節；官方框架泛用於各規模場景。
- **可信度註記：** Anthropic 官方研究部落格一手來源；Hacker News 102 分，與 HN Repo Bridge 同日交叉報導（2 個來源）；本次摘要於機制細節處截斷，具體編碼／整併／取回判準未全載，僅可用摘要段落判讀。
- **來源：** Hacker News ＋ HN Repo Bridge；[Anthropic Research](https://www.anthropic.com/research/components-of-agent-memory)
- **成熟度：** ⏳ 新興（官方首次公開設計框架，具體機制細節待補，尚無社群實作驗證對照）

#### ericrisco/rsc-harness：meta-harness 讀專案證據後提出可審查安裝計畫，整合知識、工具存取、274 個 skill 與強制規則（2026-11-06）

- **主線：** —
- **核心模式：** CLI（`rsc`）讀證據提出安裝計畫（哪些裝/暫緩/排除，附理由），核准才寫入；分四層：知識 wiki、工具慣例、274 個漸進載入 skill、強制規則；依複雜度分唯讀／局部修改／規格先行三路徑；支援 18 款 assistant，含 Claude Code、Codex。
- **與既有模式的關係：** 補上「記憶與知識管理」一例——專案知識、工具慣例與規則整合成可審查安裝計畫；呼應「Skills 設計」漸進載入與「規格驅動開發」ASDD 規格先行鏈（同屬一類，[[topics/community-guardrails#2026-10]]）。
- **可信度註記：** GitHub Search 518★；git clone 查核近 30 天 commit，11 月以來近乎每日有合併 PR 並持續發版（3.7.1→4.0.5），作者本人與至少 2 位外部貢獻者提交，非單一帳號灌水；forks／issues 本次無 API 權限，未查。
- **來源：** GitHub Search；[GitHub](https://github.com/ericrisco/rsc-harness)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者主導且持續迭代，274 個 skill 目錄尚無第三方採用數據）

#### Show HN: Gauge——開源 CLI 用遞迴 hillclimbing 迴圈改善 coding agent 讀的文件（2026-11-04）

- **主線：** —
- **核心模式：** CLI 內建本機執行後端（免帳號即可試用），讓團隊設計「coding agent 會用到這份文件」的任務（例如「設定 Gauge CI 檢查」），跑任務、分析結果、回頭修文件，反覆迴圈逐步把文件改到讓 agent 真正做對。
- **與既有模式的關係：** 補上「CLAUDE.md 管理」一個「用任務結果反推文件缺口」的做法——既有共識是寫成規則而非建議，本則加一層持續驗證機制：文件對不對由 agent 任務成功率決定，不是人工審稿。
- **可信度註記：** Hacker News Show HN，40 分（2 個來源），非純星數訊號。
- **來源：** Hacker News；[GitHub](https://github.com/gauge-sh/gauge-cli)
- **成熟度：** ⏳ 新興（本庫首次收錄，團隊剛開源起步，尚無第三方採用回饋）

#### Graphicle-AI/graphicle：單一 Rust 程式為 coding agent 提供程式碼圖與記憶，相容 Claude Code／Codex／Cursor／任意 MCP client（2026-11-04）

- **主線：** 索引記憶
- **核心模式：** 用單一 Rust 程式為 coding agent 建立程式碼關聯圖與記憶層，讓 agent 不必每次重新讀整個 repo 來回答「這段程式碼跟哪裡有關」；相容 Claude Code、Codex、Cursor 與任意 MCP client。
- **與既有模式的關係：** 補上「記憶與知識管理」一個「程式碼圖＋記憶合一」的跨工具實作，與既有 context-mode（SQLite FTS5 全文索引，[[topics/community-memory#2026-11]]）同屬「索引取代重新讀取」一類，但本則聚焦程式碼關聯圖而非工具輸出；大型 repo 的 agent 最先撞到的是記不住跨檔案關聯。
- **可信度註記：** 僅 GitHub Search 星數可查（501★），forks／issues／近期 commit 佐證未查；描述僅標題可用，實際索引機制與效果未見第三方驗證。
- **來源：** GitHub Search；[GitHub](https://github.com/Graphicle-AI/graphicle)
- **成熟度：** ⏳ 新興（本庫首次收錄，僅標題可用，尚無社群採用回饋數據）

#### mksglu/context-mode：本機沙箱＋SQLite FTS5 全文搜尋，把工具輸出攔在 context 之外（2026-11-02）

- **主線：** Context 管理
- **核心模式：** 在本機沙箱執行工具呼叫，輸出改存 SQLite 並建 FTS5 全文索引，agent 只拿到搜尋結果而非整段輸出，稱可讓進 context 的位元組減少 99%；相容 Claude Code、Codex 等 10 款以上 agent。
- **與既有模式的關係：** 補上「Context 管理」既有代表技巧（Just-in-Time @-file、Repo-as-Memory 等，[[topics/community-memory#2026-10]]）一個 sandbox＋全文索引取代整段工具輸出的實作。
- **可信度註記：** 查核 git commit 記錄：2026-02-23～06-29 有十餘位具名貢獻者、逾 1,400 筆真人 commit，非單一帳號灌水；2026-11-18 仍有 mksglu 真人 commit（11-21 查證，見下方維護活躍度）；之後為機器人統計更新；GitHub 頁顯示約 2.4k forks、19 個開放 issue（11-21）。
- **近期維護活躍度**：2026-11-21 查 [GitHub commits](https://github.com/mksglu/context-mode/commits/main)：11-18 有 mksglu 與 Claude 共同署名的多筆真人 commit（#1401、#1402、#1406 修正與測試），11-19、11-20 為 GitHub Actions 機器人的統計更新；先前「06-29 後僅機器人提交」的判斷不成立，專案仍在維護。
- **來源：** GitHub Search；[GitHub](https://github.com/mksglu/context-mode)
- **成熟度：** ⏳ 新興（本庫今日首次收錄；曾有多人開發期，11-18 仍有維護者提交；採用規模待觀察）

#### altsang/claude-tandem：多組 Claude 帳號與 profile 管理，跨 Mac／iPhone 搬移 session 工作狀態（2026-11-02）

- **主線：** —
- **核心模式：** 桌面＋CLI 工具，管理多組 Claude 帳號與 profile，讓同一人能在多台 Mac、iPhone 同時跑多個 Claude 實例，並把某個 session 的工作狀態交接到另一台裝置繼續；Show HN 當日。
- **與既有模式的關係：** 本則跨裝置搬移的是帳號與 profile 身分，而非單純記憶內容，屬跨環境 Agent 記憶。 %% 歸類：路由表「跨環境 Agent 記憶」類別目前無代表技巧 %%
- **可信度註記：** HN 僅 1 分，尚無第三方使用回饋；查核近期 commit，作者今日仍有真人提交（1.1.2～1.1.4 版號迭代），非一次性發布後棄置。
- **來源：** Hacker News；[GitHub](https://github.com/altsang/claude-tandem)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，Show HN 當日，尚無社群採用回饋數據）

### 2026-10

2026-10 的 17 則逐則筆記已移出本頁，原文一字未改。

原始條目見 [[topics/community-tech-patterns-archive#2026-10]]

### 2026-09

2026-09 的 13 則逐則筆記已移出本頁，原文一字未改。

原始條目見 [[topics/community-tech-patterns-archive#2026-09]]

### 2026-08

2026-08 的 10 則逐則筆記已移出本頁，原文一字未改。

原始條目見 [[topics/community-tech-patterns-archive#2026-08]]

### 2026-07

- **官方一手依據：** Anthropic 部落格〈Claude 5 世代模型的 context engineering 新規則〉（07-26，HN 393）揭露官方已移除逾八成 Claude Code 系統提示詞，並建議自訂 agent 套用同一原則；補上社群「只給最小必要 context」直覺的第一份廠商側依據。
- CLAUDE.md 載入順序（07-31，依官方文件查證）：「Claude 忽略我的規則」的常見根因是規則寫在沒被載入的檔案；四層記憶範圍中，CLAUDE.local.md 在同層共用 CLAUDE.md 之後載入，適合放個人專屬設定。
- Context Window 診斷法（07-10）：長 session 中途變笨時先量 context 用量再究責，實測後原因並非 MCP（單一作者）。
- 工具三款：CodeAlmanac（07-22，YC S26）隨對話自動更新程式碼庫 wiki；session-indexer（07-12）把逐字稿索引進本地 SQLite 供跨 session 語意搜尋；Context 分支與合併（07-15）可從任一則訊息分支對話。
- 除官方與載入順序兩則外，皆為 ⏳ 新興、單一作者、無採用數據。
- 原始條目見 [[topics/community-tech-patterns-archive#2026-07]]
