---
page: "topics/community-memory"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-17"
last_news_update: "2026-12-17"
status_main: "ongoing"
days_since_news: 2
parent: "topics/community-tech-patterns"
children: "[]"
page_role: "child"
days_since_news_subtree: 2
inbound_links: 7
attribution_count: 21
attribution_last: "2026-12-17"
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

社群讓 Claude Code 記得專案的做法：跨 session 記憶、CLAUDE.md 怎麼寫、context 怎麼不被撐爆。

**狀態：** ongoing
**領域：** 🌐 社群
**上層：** [[topics/community-tech-patterns]]
**開始日期：** 2026-07-10
**最後更新：** 2026-12-20
**最後新聞更新：** 2026-12-20

> **記憶與知識管理添求職場景應用：markdown＋git＋skill 撐起跨 session 記憶**（2026-12-20）
> dev.to 作者分享十週求職期間靠一份 markdown 檔＋git＋幾個 skill 撐起跨 session 記憶，拿到 offer（293 次 commit）。

---

## 摘要

最常見的做法是兩層：底層用官方 auto memory，讓 Claude 跨 session 自己記筆記（[官方 memory 文件](https://code.claude.com/docs/en/memory)；每個 session 載入多少、它不是強制設定，見 [[topics/community-large-codebase-workflow]] 第 3 線）；上層把已確定的決策寫回 repo——CLAUDE.md、spec、ADR——不靠模型自己記住。context 這邊的共識是少讀、按需取回，不預先塞滿。

收斂了沒：方向收斂了（[[topics/community-pattern-trends]] 趨勢九），做法沒有。七月以來每週都有新的記憶工具進來，格式互不相通，沒有一條路線經過第二方採用驗證。十月底一批本機記憶工具（scope-recall-hermes、open-second-brain 等）都主打「可檢視、可修正、來源可追溯」，仍是單篇佐證。該裝哪個先看 [[topics/community-tech-tools]]「每開新 session 都要重講一遍」那一列。

---

## 目前結論

- **記憶**：官方 auto memory＋把決策寫回 repo 是現在的底；2026-11-07 Anthropic 研究部落格首次公開「編碼—整併—取回」三階段設計框架，是官方對記憶該留什麼、該忘什麼的第一份一手說明，但機制細節未全載，還沒有社群實作拿來對照；
  - 社群工具（claude-mem、projectmem、memory-forge-rs、scope-recall-hermes、open-second-brain 等）各走一路，賣點多是記憶可檢視、可修正、來源可追溯，皆只有星數佐證。**接下來看什麼：** 有沒有人拿官方框架的三階段去評比這些工具，或在同一個專案上並排比較。
  - 2026-11-26 session-vault.dev 補的是另一層：用自有金鑰加密備份 session 逐字稿，避開官方預設 30 天自動清除、換機後可還原接續（HN 10 分、加密細節僅作者自述）；與 claude-tandem（搬移帳號身分）不同層次，皆單一作者。
- **Agent 寫出的文件**：2026-10-08 有人提出把規劃文件發布到可持久引用的連結，避免檔案被取代後脈絡消失；單一作者做法，還在試。
- **CLAUDE.md**：寫成規則而不是建議，違反架構的改動交給 CI 或 hook 攔；2026-11-04 Gauge 再加一層「用 agent 任務成功率回頭修文件」的驗證做法（HN 40 分）；要 100% 遵守的規則不該只放 CLAUDE.md，見 [[topics/community-guardrails]]。
- **Context**：即時取回優於預先載入；2026-11-02 context-mode 把工具輸出攔在本機 SQLite、只回傳搜尋結果，是同一方向的新做法；官方 2026-07-26 移除逾 80% Claude Code 系統提示詞，是這條路唯一的廠商一手依據（見下方 2026-07）。
- **你的選項：** 先用官方 auto memory，決策寫進 repo；要團隊共享或跨工具攜帶時才加社群工具，並記得它們都還沒有第二方驗證；逐字稿想超過 30 天，要自己備份。

**機制細節**
- **記憶與知識管理**：OKF 標準化 agent 知識格式供團隊共用；已否決方案未結構化記錄會導致 agent 重新實作已被殺掉的方案；OzBrain 主張取代傳統筆記/任務管理工具，鎖定團隊共用而非單一使用者記憶；Karpathy 式 LLM wiki 這條路線的設計對照見 [[topics/llm-wiki-pattern]]
  - 這一類公開實作的每日 GitHub 星數走勢見 [[topics/skill-interest-watch]]。

---

## 技術彙整

### 2026-12

#### Job hunting with Claude Code：十週求職、293 次 commit、一份 offer——靠 markdown 檔＋git＋幾個 skill 撐起跨 session 記憶（2026-12-18）

- **主線：** —
- **核心模式：** dev.to 作者分享十週求職過程使用 Claude Code 的經驗：用一份 markdown 檔記錄求職狀態、git 版控留下歷史紀錄、再搭配幾個 skill，讓原本每個 session 之間會忘記一切的 agent 維持跨 session 的連續性記憶，最終拿到一份 offer，累積 293 次 commit。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧一個「markdown＋git 當記憶後端、用在非程式碼任務（求職）」取向——既有做法多鎖定程式碼專案記憶，本則搬到求職這個非典型任務；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** dev.to 5 讚，依本類別規則以內容判斷而非讚數；具體 markdown 檔案結構、幾個 skill 各自的功能與踩雷細節僅標題與摘要可用，原文細節未載。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/chuckm/job-hunting-with-claude-code-ten-weeks-293-commits-and-an-offer-3kk3)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者第一手經驗分享，尚無其他使用者複現回饋）

#### RooAGI/Membrick：coding agent 用持久記憶層，專注檢索「目前還成立」的狀態而非全部歷史（2026-12-17）

- **主線：** 索引記憶
- **核心模式：** 持久記憶層，供 Claude Code、Codex、Gemini CLI 等 coding agent 使用，檢索時只回傳「目前還成立」的當下狀態，而非把所有歷史紀錄都丟給模型；GitHub Search 511 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（claude-mem、projectmem 等，[[topics/community-memory#2026-12]]）一個「只檢索當下仍成立狀態」取向——既有做法多存決策供日後讀取，本則額外過濾「舊決策是否已被推翻」；大型 codebase 常見 agent 記不住跨 session 決策，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（511★），無 forks／issues／近期 commit 佐證可查，未另行查證；「目前還成立」的判定機制（如何偵測舊決策已被推翻）未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/RooAGI/Membrick)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無第三方採用或複現數據）

#### clipy-recorder/clipy：開源 AI 原生螢幕錄影工具，邊錄邊講話即可把逐字稿、關鍵畫面與截圖餵給 coding agent（2026-12-11）

- **主線：** —
- **核心模式：** 開源、AI 原生的螢幕錄影工具：使用者邊錄螢幕邊口述，Claude Code、Codex、Cursor 等 coding agent 可直接拿到逐字稿、關鍵畫面與截圖當 context，取代純文字描述問題；GitHub Search 2,534 星。
- **與既有模式的關係：** 補上「Context 管理」既有代表技巧（Just-in-Time @-file、Repo-as-Memory 等，[[topics/community-memory#2026-11]]）之外的「錄影＋語音取代文字餵 context」取向——既有做法聚焦文字型 context 的即時取回，本則把輸入模態換成螢幕錄影與口述；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（2,534★），無 forks／issues／近期 commit 佐證可查，未另行查證；逐字稿與關鍵畫面的擷取機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/clipy-recorder/clipy)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### davidondrej/cloudroom：雲端 agent 沙盒平台，支援 Claude Code／Codex／Pi／OpenCode，session 可在 Mac 與雲端間接續（2026-12-09）

- **主線：** —
- **核心模式：** 開源平台，讓 Claude Code、Codex、Pi、OpenCode 等多款 coding agent 在隔離雲端沙盒中執行，live session 可在使用者的 Mac 與雲端之間接續；GitHub Search 2,301 星。
- **與既有模式的關係：** 補上第 0 條路由表「跨環境 Agent 記憶」一個雲端沙盒＋跨裝置接續取向——與既有 altsang/claude-tandem（[[topics/community-memory#2026-11]]）不同層次，本則提供多 harness 相容與雲端執行環境；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（2,301★），無 forks／issues／近期 commit 佐證可查，未另行查證；session 接續的同步機制（即時或定期快照）未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/davidondrej/cloudroom)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### RinDig/icm-architect：把流程、想法或問題設計成「ICM workspace」，用資料夾結構本身當 agent 架構（2026-12-08）

- **主線：** —
- **核心模式：** Agent skill，把任何流程、想法或問題設計成一個「ICM workspace」——用資料夾結構本身承載 agent 架構，也能把既有資料夾重整成這種結構；近 2 天星速 +3,078（約 1,539 星/日）。
- **與既有模式的關係：** 補上「記憶與知識管理」（claude-mem、projectmem 等，[[topics/community-memory#2026-11]]）之外的「資料夾結構本身承載 agent 架構」取向——既有做法多靠額外儲存層記知識，本則讓資料夾層級直接表達流程拆解；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 星速訊號為近 2 天 +3,078 星（約 1,539 星/日），非累積總星數；無 forks／issues／近期 commit 佐證可查，未另行查證，暴衝速度本身不足排除灌星可能。
- **來源：** GitHub Search；[GitHub](https://github.com/RinDig/icm-architect)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，星速暴衝但無第三方採用回饋佐證）

### 2026-11

#### session-vault.dev：Claude Code plugin 加密備份 session 逐字稿，跨機器接續對話（2026-11-26）

- **主線：** —
- **核心模式：** Claude Code plugin，用使用者自己機器產生的金鑰加密備份 session 逐字稿，避開官方預設 30 天自動清除，換新筆電或清空硬碟後可還原並接續對話；Show HN 當日，10 分。
- **與既有模式的關係：** 第 0 條路由表「跨環境 Agent 記憶」補一個「備份並還原會被清除的 session 本身」取向——與 altsang/claude-tandem（[[topics/community-memory#2026-11]]，搬移帳號身分）不同層次；主線填 —。
- **可信度註記：** Hacker News Show HN，10 分，單一來源；加密機制與金鑰保管方式僅作者自述，未見第三方稽核。
- **來源：** Hacker News；[session-vault.dev](https://session-vault.dev/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者 plugin，Show HN 當日，尚無社群採用回饋數據）

#### avenoxai/avenoxbeyin：Obsidian＋Claude Code 打造的「AI 第二大腦」，提供跨 session 持久記憶（2026-11-21）

- **主線：** —
- **核心模式：** 以單一指令啟動的開源系統，整合 Obsidian 與 Claude Code，提供跨 session 持久記憶，宣稱可作為使用者的「AI 第二大腦」。
- **與既有模式的關係：** 補上「記憶與知識管理」既有社群工具（claude-mem、projectmem 等，[[topics/community-memory#2026-10]]）一個「借用 Obsidian 筆記庫當記憶後端」取向——既有做法多自建儲存格式，本則直接接上既有 Obsidian 生態；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（515★），無 forks／issues／近期 commit 佐證可查，未另行查證；「持久記憶」的寫入頻率與衝突處理機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/avenoxai/avenoxbeyin)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Anthropic Research：拆解 agent 記憶系統——編碼、整併（該留什麼、該忘什麼）、取回三階段設計框架（2026-11-07）

- **主線：** —
- **核心模式：** Anthropic 研究部落格提出為 agent 設計記憶系統的類人框架：仿海馬迴即時編碼經驗，區分哪些經驗該被保留、何時該整併或遺忘，再談取回時機，並以「人生只能回顧才看懂、卻必須向前活」的矛盾類比記憶設計本身的取捨。
- **與既有模式的關係：** 補上「記憶與知識管理」官方一手的設計框架，與既有社群工具（claude-mem、projectmem 等，[[topics/community-memory#2026-10]]）並列比較——官方首次公開談「編碼—整併—取回」三階段式設計哲學，而非單一記憶工具的實作細節；官方框架泛用於各規模場景、非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Anthropic 官方研究部落格一手來源；Hacker News 102 分，與 HN Repo Bridge 同日交叉報導（2 個來源）；本次摘要於機制細節處截斷，具體編碼／整併／取回判準未全載，僅可用摘要段落判讀。
- **來源：** Hacker News ＋ HN Repo Bridge；[Anthropic Research](https://www.anthropic.com/research/components-of-agent-memory)
- **成熟度：** ⏳ 新興（官方首次公開設計框架，具體機制細節待補，尚無社群實作驗證對照）

#### ericrisco/rsc-harness：meta-harness 讀專案證據後提出可審查安裝計畫，整合知識、工具存取、274 個 skill 與強制規則（2026-11-06）

- **主線：** —
- **核心模式：** CLI（`rsc`）讀證據提出安裝計畫（哪些裝/暫緩/排除，附理由），核准才寫入；分四層：知識 wiki、工具慣例、274 個漸進載入 skill、強制規則；依複雜度分唯讀／局部修改／規格先行三路徑；支援 18 款 assistant，含 Claude Code、Codex。
- **與既有模式的關係：** 補上「記憶與知識管理」一例——專案知識、工具慣例與規則整合成可審查安裝計畫；呼應「Skills 設計」漸進載入與「規格驅動開發」ASDD 規格先行鏈（同屬一類，[[topics/community-guardrails#2026-10]]）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 518★；git clone 查核近 30 天 commit，11 月以來近乎每日有合併 PR 並持續發版（3.7.1→4.0.5），作者本人與至少 2 位外部貢獻者提交，非單一帳號灌水；forks／issues 本次無 API 權限，未查。
- **來源：** GitHub Search；[GitHub](https://github.com/ericrisco/rsc-harness)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者主導且持續迭代，274 個 skill 目錄尚無第三方採用數據）

#### Show HN: Gauge——開源 CLI 用遞迴 hillclimbing 迴圈改善 coding agent 讀的文件（2026-11-04）

- **主線：** —
- **核心模式：** CLI 內建本機執行後端（免帳號即可試用），讓團隊設計「coding agent 會用到這份文件」的任務（例如「設定 Gauge CI 檢查」），跑任務、分析結果、回頭修文件，反覆迴圈逐步把文件改到讓 agent 真正做對。
- **與既有模式的關係：** 補上「CLAUDE.md 管理」一個「用任務結果反推文件缺口」的做法——既有共識是寫成規則而非建議，本則加一層持續驗證機制：文件對不對由 agent 任務成功率決定，不是人工審稿；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Hacker News Show HN，40 分（2 個來源），非純星數訊號。
- **來源：** Hacker News；[GitHub](https://github.com/gauge-sh/gauge-cli)
- **成熟度：** ⏳ 新興（本庫首次收錄，團隊剛開源起步，尚無第三方採用回饋）

#### Graphicle-AI/graphicle：單一 Rust 程式為 coding agent 提供程式碼圖與記憶，相容 Claude Code／Codex／Cursor／任意 MCP client（2026-11-04）

- **主線：** 索引記憶
- **核心模式：** 用單一 Rust 程式為 coding agent 建立程式碼關聯圖與記憶層，讓 agent 不必每次重新讀整個 repo 來回答「這段程式碼跟哪裡有關」；相容 Claude Code、Codex、Cursor 與任意 MCP client。
- **與既有模式的關係：** 補上「記憶與知識管理」一個「程式碼圖＋記憶合一」的跨工具實作，與既有 context-mode（SQLite FTS5 全文索引，[[topics/community-memory#2026-11]]）同屬「索引取代重新讀取」一類，但本則聚焦程式碼關聯圖而非工具輸出；大型 repo 的 agent 最先撞到的是記不住跨檔案關聯，主線填索引記憶。
- **可信度註記：** 僅 GitHub Search 星數可查（501★），forks／issues／近期 commit 佐證未查；描述僅標題可用，實際索引機制與效果未見第三方驗證。
- **來源：** GitHub Search；[GitHub](https://github.com/Graphicle-AI/graphicle)
- **成熟度：** ⏳ 新興（本庫首次收錄，僅標題可用，尚無社群採用回饋數據）

#### mksglu/context-mode：本機沙箱＋SQLite FTS5 全文搜尋，把工具輸出攔在 context 之外（2026-11-02）

- **主線：** Context 管理
- **核心模式：** 在本機沙箱執行工具呼叫，輸出改存 SQLite 並建 FTS5 全文索引，agent 只拿到搜尋結果而非整段輸出，稱可讓進 context 的位元組減少 99%；相容 Claude Code、Codex 等 10 款以上 agent。
- **與既有模式的關係：** 補上「Context 管理」既有代表技巧（Just-in-Time @-file、Repo-as-Memory 等，[[topics/community-memory#2026-10]]）一個 sandbox＋全文索引取代整段工具輸出的實作；主線填 Context 管理。
- **可信度註記：** 查核 git commit 記錄：2026-02-23～06-29 有十餘位具名貢獻者、逾 1,400 筆真人 commit，非單一帳號灌水；2026-11-18 仍有 mksglu 真人 commit（11-21 查證，見下方維護活躍度）；之後為機器人統計更新；GitHub 頁顯示約 2.4k forks、19 個開放 issue（11-21）。
- **近期維護活躍度**：2026-11-21 查 [GitHub commits](https://github.com/mksglu/context-mode/commits/main)：11-18 有 mksglu 與 Claude 共同署名的多筆真人 commit（#1401、#1402、#1406 修正與測試），11-19、11-20 為 GitHub Actions 機器人的統計更新；先前「06-29 後僅機器人提交」的判斷不成立，專案仍在維護。
- **來源：** GitHub Search；[GitHub](https://github.com/mksglu/context-mode)
- **成熟度：** ⏳ 新興（本庫今日首次收錄；曾有多人開發期，11-18 仍有維護者提交；採用規模待觀察）

#### altsang/claude-tandem：多組 Claude 帳號與 profile 管理，跨 Mac／iPhone 搬移 session 工作狀態（2026-11-02）

- **主線：** —
- **核心模式：** 桌面＋CLI 工具，管理多組 Claude 帳號與 profile，讓同一人能在多台 Mac、iPhone 同時跑多個 Claude 實例，並把某個 session 的工作狀態交接到另一台裝置繼續；Show HN 當日。
- **與既有模式的關係：** 第 0 條路由表「跨環境 Agent 記憶」類別目前無代表技巧；本則是把帳號與 profile 身分、而非單純記憶內容，跨裝置搬移的實作，歸入跨環境 Agent 記憶；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** HN 僅 1 分，尚無第三方使用回饋；查核近期 commit，作者今日仍有真人提交（1.1.2～1.1.4 版號迭代），非一次性發布後棄置。
- **來源：** Hacker News；[GitHub](https://github.com/altsang/claude-tandem)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，Show HN 當日，尚無社群採用回饋數據）

### 2026-10

#### itechmeat/open-second-brain：本機優先記憶常駐 Obsidian vault，夜間「dream pass」把重複修正沉澱成帶信心分數的偏好（2026-10-30）

- **主線：** 索引記憶
- **核心模式：** 給 Hermes Agent 用的本機優先記憶系統，常駐使用者的 Obsidian vault 記住專案脈絡；每晚跑「dream pass」，把重複出現的修正自動沉澱成帶信心分數的偏好設定；提供 Claude Code、Codex、OpenClaw 轉接器，其餘透過通用 MCP server 接入；GitHub Search 500 星。
- **與既有模式的關係：** 補上「記憶與知識管理」一個「夜間 dream pass 把重複修正轉信心分數偏好」取向——與 10-29 scope-recall-hermes 同支援 Hermes Agent，差異在本則用 Obsidian vault、修正為自動沉澱而非人工逐筆；跨 session 記住脈絡屬大型 codebase 痛點，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/itechmeat/open-second-brain)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 410979729/scope-recall-hermes：跨 agent 本機長期記憶，單一 SQLite 儲存＋來源可追溯回憶（2026-10-29）

- **主線：** 索引記憶
- **核心模式：** 給 Hermes、Codex、Claude Code、WorkBuddy、dsh 等 agent 用的本機長期記憶工具：單一 SQLite 儲存、回憶內容附來源，並提供檢視、修正或刪除記憶內容的工具；GitHub Search 500 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（claude-mem、projectmem、memory-forge-rs 等）一個「回憶來源可追溯、可人工修正」取向——既有做法多聚焦擷取、搜尋或可視化編輯記憶，本則強調每筆回憶可查來源、記錯可刪，涵蓋多款 agent 工具；跨工具持久記憶核心概念相符，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/410979729/scope-recall-hermes)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### voidcraft-dev/memory-forge-rs：本機 session 管理器，可視化編輯 AI 對話記憶，涵蓋 Claude Code 等多款工具（2026-10-27）

- **主線：** 索引記憶
- **核心模式：** 用 Tauri + Rust 打造的 100% 離線本機工具，讓使用者直接可視化編輯／改寫 AI 對話的記憶內容，而非放棄已進行到一半的對話重開；支援 Claude Code、Codex、OpenCode、Gemini CLI、Kiro CLI、pi、Cursor；GitHub Search 500 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（claude-mem、projectmem、jatechan/ai-data-extractor 等）一個「記憶可視化直接改寫」取向——既有做法多聚焦擷取、搜尋或持久化記憶，本則讓使用者手動編修記憶內容本身，涵蓋多款 agent 工具；跨工具持久記憶核心概念相符，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/voidcraft-dev/memory-forge-rs)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### jatechan/ai-data-extractor：跨 5 款 AI coding agent 的對話歷史擷取工具，含 Claude Code（2026-10-21）

- **主線：** 索引記憶
- **核心模式：** 開源免費擷取工具，解析本機已存的 AI coding assistant 對話歷史並匯出，支援 Claude Code、Cursor、Windsurf、Aider、Cline／Roo Code 等多款工具；GitHub Search 526 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（raine/claude-history 等）一個「單一工具覆蓋多款 agent」取向——既有做法多鎖定 Claude Code 單一 agent，本則廣度優先支援 5 款工具的對話歷史擷取；跨工具持久記憶核心概念相符，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（526★），無 forks／issues／近期 commit 佐證可查，未另行查證；具體擷取格式與匯出機制未見細節。
- **來源：** GitHub Search；[GitHub](https://github.com/jatechan/ai-data-extractor)**（原文已失效）**
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### syncable-dev/memtrace-public：雙時態圖儲存 AI coding agent 結構化記憶，MCP-native 且不呼叫任何 LLM（2026-10-18）

- **主線：** —
- **核心模式：** 用雙時態圖（bi-temporal graph）儲存 AI coding agent 的結構化記憶，MCP-native，查詢與寫入過程不呼叫任何 LLM；支援 Cursor、Claude Code、Codex、DeepSeek Harness、Hermes、VS Code、Windsurf；GitHub Search 累積 500 星。
- **與既有模式的關係：** 補上「記憶與知識管理」一個「零 LLM 呼叫的結構化圖儲存」取向——既有做法多靠 LLM 摘要記憶內容，本則改用純圖資料結構，同時涵蓋「跨環境 Agent 記憶」跨工具持久的特性；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/syncable-dev/memtrace-public)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 《Your Game Is A Harness》：讓遊戲對 AI agent 更「可讀」、加快 agentic 迭代的實戰做法（2026-10-14）

- **主線：** —
- **核心模式：** 部落格文章整理作者在 Indie Rodeo 研討會的演講，分享讓遊戲專案對 coding agent 更易讀（legible）、加快 agentic 迭代速度的具體做法；Hacker News 160 分。
- **與既有模式的關係：** 呼應「Context 管理」——把目標系統（遊戲專案）整理成對 agent 更易讀，與即時取回優於預先載入同方向，另涉及架構邊界合約的設計約束；聚焦遊戲開發垂直領域，歸類為近似判斷（推論），主線填 —。
- **來源：** Hacker News；[原文](https://kylekukshtel.com/ai-harness-engineering-game-development-claude-code)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Avoid These 4 Claude Code Context Antipatterns：四種會污染 context 的壞習慣與對應解法（2026-10-13）

- **主線：** Context 管理
- **核心模式：** 文章整理四種會悄悄污染 Claude Code context 的壞習慣，並給出對應解法：用 `/clear` 清空、用 `/rewind` 回溯、拆成 subagent 隔離、寫精簡的 CLAUDE.md。
- **與既有模式的關係：** 補上「Context 管理」既有代表技巧（Just-in-Time @-file、Repo-as-Memory 等）一個「反面診斷清單」取向——既有做法多講「該怎麼做」，本則從常見壞習慣倒過來列出四個具體 antipattern 與各自解法；context 被工具輸出撐爆是大型 codebase 的典型痛點，主線填 Context 管理。
- **可信度註記：** 作者第一手實戰整理（dev.to，3 讚），無量化數據佐證，屬方法論彙整；同作者前作見下方 2026-10-06「冰箱」比喻一則。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/iggredible/avoid-these-4-claude-code-context-antipatterns-27e2)
- **成熟度：** ⚡ 活躍（沿用「Context 管理」既有分類，本則補充四種反面診斷清單）

#### codesstar/loci：Memory Palace，持久記憶延伸到身分與多專案協調（2026-10-11）

- **主線：** 索引記憶
- **核心模式：** 開源 Memory Palace 工具，為 Claude Code 提供跨 session 持久記憶、身分（identity）與多專案（multi-project）協調；GitHub Search 508 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（claude-mem、projectmem 等）一個「身分＋多專案協調」取向——既有做法多止於單一專案記住決策，本則額外處理跨多個專案的身分一致性；僅標題與簡短摘要可用，細節未載，主線暫填 —。
- **可信度註記：** 僅 GitHub Search 508 星，無 forks／issues／近期 commit 佐證可查；星數未見異常增長，暫依現有數字收錄。
- **來源：** GitHub Search；[GitHub](https://github.com/codesstar/loci)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Your coding agent's work is lost in .md file：三個 AGENTS.md 片段防規劃文件隨檔案遺失（2026-10-08）

- **主線：** —
- **核心模式：** 作者指出 coding agent 產出的規劃文件（rollout plan、函式庫比較、遷移檢查清單）常只存在單一 `.md` 檔案裡，檔案被取代或遺失後脈絡一併消失、隔日 session 從零開始；提出三個 AGENTS.md 修補片段，本則僅確認其一：強制把產出發布到可持久引用的連結（gist、靜態站台或 agent 內建分享），其餘未載。
- **與既有模式的關係：** 補上「Agent 記憶保護」既有做法一個「輸出持久化」取向——既有做法多討論模型怎麼記得決策，本則處理 agent 寫出的文件本身怎麼不因檔案被取代而遺失；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 作者第一手實作心得（dev.to，3 讚），原文截斷，僅查得三個修補片段中的第一個。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/anupa/your-coding-agents-work-is-lost-in-md-file-4emd)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者方法論，尚無社群採用回饋數據）

#### Mibayy/token-savior：結構化程式碼導覽＋持久記憶引擎，自稱將 Claude 編碼基準成績推到 97.9%（2026-10-07）

- **主線：** 索引記憶
- **核心模式：** MCP server 以結構化程式碼導覽加持久記憶引擎，作者自測在實測編碼基準讓 Claude 達 97.9%（188/192），相較原生 78.3%；同時宣稱有效 token 用量降 80%、耗時降 83%；相容所有 MCP client；GitHub Search 1,165 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（OKF、projectmem 等）一個「結構化導覽＋記憶、附量化基準數字」取向——既有做法多描述機制本身，本則額外給出具體基準成績；跨 session 記憶降低重複探索成本，主線填索引記憶。
- **可信度註記：** 97.9%／-80%／-83% 均為作者自測數字，無第三方覆核；基準名稱、測試環境與對照方法均未見細節；僅有 GitHub Search 星數（1,165★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Mibayy/token-savior)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 〈Claude Code Context Is Like a Fridge〉：主對話容量有限，判斷何時該把工作移到 subagent、第二個 session 或 headless 迴圈（2026-10-06）

- **主線：** Context 管理
- **核心模式：** 文章把主對話比喻成容量有限的冰箱，只放「易腐」的當下工作；提出判斷依據：何時該把工作留在主對話，何時該移到 subagent、第二個 session 或 headless 迴圈執行。
- **與既有模式的關係：** 補上「Context 管理」既有代表技巧（Just-in-Time @-file、Repo-as-Memory 等）一個「任務分流判斷框架」取向——既有做法多解決「怎麼少佔 context」，本則解決「哪些工作根本不該留在主對話」；context 被工具輸出撐爆是大型 codebase 直接痛點，主線填 Context 管理。
- **可信度註記：** 作者第一手實作心得，無量化數據佐證，屬方法論而非工具。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/iggredible/claude-code-context-is-like-a-fridge-put-only-perishable-items-in-it-f1p)
- **成熟度：** ⚡ 活躍（沿用「Context 管理」既有分類，本則補充任務分流判斷框架）

#### raine/claude-history：模糊搜尋 Claude Code 對話歷史的 CLI 工具（2026-10-06）

- **主線：** 索引記憶
- **核心模式：** CLI 工具，對本機已存的 Claude Code 對話歷史做模糊搜尋（fuzzy search）；GitHub Search 500 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧一個「窄化到 Claude Code 單一 agent、模糊搜尋介面」取向——deja-vu（2026-10-01）已覆蓋跨 30 餘款 agent 的免 LLM 純搜尋，本則鎖定 Claude Code 自身並強調 fuzzy search 查詢體驗；避免人／agent 記不住跨 session 內容，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；僅標題與簡短描述可用，具體搜尋機制未見細節。
- **來源：** GitHub Search；[GitHub](https://github.com/raine/claude-history)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### riponcm/projectmem：記錄失敗嘗試、在 agent 重蹈覆轍前先警告的本機記憶 MCP server（2026-10-03）

- **主線：** 索引記憶
- **核心模式：** 開源 coding agent 記憶工具，記下問題、嘗試、修法與決策，agent 要重走一條已失敗的路時先出聲警告；原生 MCP server，支援 Claude Code、Cursor、Antigravity、Codex；全本機、無雲端、無遙測，MIT 授權；GitHub Search 849 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（OKF、deja-vu、Breadcrumb 等）一個「記失敗路徑」取向——既有做法多存對話歷史或知識，本則專記已否決方案，對應該列「已否決方案未結構化記錄會讓 agent 重做被殺掉的方案」的痛點；跨 session 決策記憶，主線填索引記憶。
- **可信度註記：** GitHub API 查得 849★、46 forks、0 open issues、最近 commit 2026-10-03（2026-10-03 查）；forks 約星數 5%，低於 1/10 的常態，issues 無往來，採信度中等。
- **來源：** GitHub Search；[GitHub](https://github.com/riponcm/projectmem)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Show HN: Breadcrumb——記錄 Mac 螢幕／會議／AI 對話並轉成可搜尋記憶庫（2026-10-01）

- **主線：** 索引記憶
- **核心模式：** 本機加密工具，記錄 Mac 螢幕、會議與 AI 對話紀錄，轉換成可搜尋記憶庫；相容 Claude Code／Codex／Cursor／opencode；可用對話方式教它規則，讓規則依情境自動浮現；HN 20 分，2 個來源同日報導。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（claude-mem、deja-vu、hippo-memory 等）一個「全螢幕活動錄製＋語音對話建規則」取向——既有做法多鎖定 session 文字歷史或結構化筆記，本則額外涵蓋螢幕畫面與會議語音；跨工具、跨 session 的持久記憶協定核心概念相符，主線填索引記憶。
- **可信度註記：** HN 討論串，20 分、2 個來源同日報導；本機加密為專案自述設計，未經第三方驗證。
- **來源：** Hacker News；[原文](https://innerloop.works/breadcrumb)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### vshulcz/deja-vu：免 LLM 的跨 agent session 歷史搜尋記憶工具（2026-10-01）

- **主線：** 索引記憶
- **核心模式：** 直接搜尋 Claude Code、Codex、Cursor 等 30 餘款 agent 已存在本機硬碟上的 session 歷史，不呼叫 LLM、單一 Go binary 運作，號稱最準確、最便宜、最快；GitHub Search 1,113 星。
- **與既有模式的關係：** 補上「記憶與知識管理」一個「免 LLM、純搜尋既有 session 歷史」取向——既有做法多需額外寫入或結構化記憶，本則直接索引硬碟上已有的原始記錄；避免 agent 記不住跨 session 決策，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（1,113★），無 forks／issues／近期 commit 佐證可查，未另行查證；「最準確、最便宜、最快」為自述宣稱，未見第三方獨立複現。
- **來源：** GitHub Search；[GitHub](https://github.com/vshulcz/deja-vu)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### kitfunso/hippo-memory：會學習「這是錯的」並停止重複犯錯的 agent 記憶系統（2026-10-01）

- **主線：** 索引記憶
- **核心模式：** 本機 SQLite 儲存＋MCP server，標記某則記憶為錯誤後不再出現、新事實覆蓋舊事實，可跨 session 持久保存；`hippo init` 可接進 Claude Code、Codex、Cursor、OpenClaw、OpenCode、Pi；GitHub Search 769 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧一個「主動糾錯型記憶」取向——既有做法多是單向累積記憶，本則額外補上「標記錯誤即停止重複」的淘汰機制；大型 codebase 下避免 agent 重犯已知錯誤是直接痛點，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（769★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/kitfunso/hippo-memory)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### infragate/capa：單一 capabilities.yaml 把能力宣告接進 30 餘款 AI coding agent（2026-10-01）

- **主線：** —
- **核心模式：** 用單一 `capabilities.yaml` 一次定義 skills、tools、rules、sub-agents、MCP servers 與 plugins，同步接進 Cursor、Claude Code、Codex、Windsurf、GitHub Copilot 等 30 餘款 AI coding agent，換工具不必重寫設定；GitHub Search 726 星。
- **與既有模式的關係：** 與「CLAUDE.md 管理」既有代表技巧同屬「設定集中管理」取向，但既有做法鎖定單一工具（Claude Code）的規則品質與防腐爛，本則是跨 30 餘款工具的能力宣告標準化，服務對象不同，暫不併入既有列；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（726★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/infragate/capa)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### 2026-09

#### ruc-datalab/EvoOntology：為 Claude Code／Codex 資料 agent 打造的自我演化本體層（2026-09-29）

- **主線：** 索引記憶
- **核心模式：** 為 Claude Code／Codex 這類資料 agent 打造的自我演化本體（ontology）層插件，讓 agent 建立並持續進化結構化知識表示；GitHub Search 528 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧一個「結構化本體隨用隨演化」取向，與既有 OKF（標準化知識格式）方向相近但走本體論路線、且強調自我演化而非靜態格式；跨 session 累積結構化知識屬大型 codebase／資料 agent 常見痛點，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（528★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/ruc-datalab/EvoOntology)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### tigerless-labs/agent-memory：純 Markdown 為單一事實來源的跨工具長期記憶（2026-09-28）

- **主線：** 索引記憶
- **核心模式：** 為 agent 打造的長期記憶執行層，以純 Markdown 作為單一事實來源，本地排序檢索，另有獨立的 sleep-time Manage 層做記憶整理；Claude Code 與 Codex 可共用同一份記憶庫，不需 API key；GitHub Search 1,486 星。
- **與既有模式的關係：** 補上既有「記憶與知識管理」代表技巧一個「純 Markdown 事實來源＋跨工具共用」取向，與同類 memmy-agent（2026-09-27 新增）皆主打跨 agent 共用記憶，差異在本則明確分離「檢索」與「sleep-time 整理」兩層；agent 記不住跨 session 決策屬大型 codebase 特有痛點，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（1,486★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/tigerless-labs/agent-memory)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### MemTensor/memmy-agent：跨 AI 共享的本地記憶 hub（2026-09-27）

- **主線：** —
- **核心模式：** 個人 AI agent 與本地記憶 hub，讓所有 AI agent 共用同一份、完全可控的記憶與持久 context；現支援 Claude Code、Codex、OpenClaw、Hermes Agent 等；GitHub Search 1,988 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧一個「跨工具共享單一記憶庫」取向實作，與既有 claude-mem／second-brain-os 等單工具記憶方案不同之處在於明確主打跨 agent 共用；本質是通用記憶協定，非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,988★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/MemTensor/memmy-agent)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### undefined-ui/second-brain-os：自我維護的 AI second brain，Claude Code＋Obsidian 自組織知識庫（2026-09-25）

- **主線：** 索引記憶
- **核心模式：** 「AI second brain that maintains itself」，附完整指南、起始 vault、agent skills 與腳本，在 Claude Code 與 Obsidian 上建立自組織知識庫；GitHub Search 517 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧一個「Obsidian vault 當 Claude Code 記憶層」取向實作，與 2026-08-24 已收「手動維護 Obsidian vault 取代 Claude Code 內建自動記憶」同屬一線、本則號稱自我維護；跨 session 記憶屬大型 codebase 特有痛點，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（517★），無 forks／issues／近期 commit 佐證可查，未另行查證；與 [[topics/llm-wiki-pattern]] 現有實作路線同屬 Obsidian vault 取向，是否構成獨立新路線尚無法判斷。
- **來源：** GitHub Search；[GitHub](https://github.com/undefined-ui/second-brain-os)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### aoci-spec/aoci-code：程式庫與資料庫結構持久化 Git 版控索引，供 coding agent 動手前先讀（2026-09-20）

- **主線：** 索引記憶
- **核心模式：** 開源 local-first MCP server＋CLI（Go），把程式庫與資料庫結構做成持久化 Git 版控索引，供 Claude Code、Codex、Cursor、opencode 等 agent 動手前先讀，訴求跨 session 長期 context 與程式碼完整性；GitHub Search 446 星。
- **與既有模式的關係：** 補上「記憶與知識管理」類別一種「治理化程式碼知識索引」取向的做法——既有代表技巧（OKF、hister 等）多聚焦團隊知識格式或個人瀏覽歷史，本則鎖定「codebase 本身結構＋資料庫 schema」做成 agent 可讀的持久索引；大型 codebase 下 agent 記不住跨 session 決策正是此類工具要解的痛點，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（446★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/aoci-spec/aoci-code)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### asciimoo/hister：離線個人化搜尋索引＋MCP 端點供 agent 整合，作者現身 AMA（2026-09-18）

- **主線：** —
- **核心模式：** 開源工具把瀏覽紀錄、書籤、本機檔案與爬取網頁建成個人化搜尋索引，離線也能存取內容快照，支援全文與語意搜尋，含 web 介面與 CLI 工具，另附 MCP 端點供 agent 整合；可完全在自己機器上執行；HN Repo Bridge 668 分，作者現身 AMA
- **與既有模式的關係：** 補上「記憶與知識管理」類別一種「個人瀏覽歷史索引化」取向的做法——既有代表技巧（OKF、OzBrain 等）多聚焦團隊共用或跨 session agent 記憶，本則鎖定單一使用者跨來源（瀏覽/書籤/本機檔案）的個人知識可檢索性，MCP 端點是額外提供的 agent 整合層而非核心設計；個人知識索引與專案規模無關，非大型 codebase 特有痛點，暫填 —。
- **可信度註記：** HN Repo Bridge 668 分且作者現身 AMA 回應提問，社群驗證訊號強於單純星數
- **來源：** HN Repo Bridge；[GitHub](https://github.com/asciimoo/hister)
- **成熟度：** ⏳ 新興（本庫首次收錄，作者當日 AMA 互動熱烈，尚無長期採用數據）

#### Launch HN: Skillsync（YC W26）——讓 AI chat session 跨 coding agent 搬遷延續（2026-09-17）

- **主線：** —
- **核心模式：** YC W26 新創 Skillsync 把對話 session（含訊息、推理過程、工具呼叫）在不同 coding agent 之間搬遷延續，訴求避免被單一供應商鎖住；HN 59 分
- **與既有模式的關係：** 補上「記憶與知識管理」類別「跨 harness session 可攜」取向——與 08-24 已記錄的跨 harness 記憶可攜性實作方向一致，差異在本則為新創產品化方向，訴求明確指向「避免供應商鎖定」；session 可攜性解的是換工具痛點，與 codebase 規模無關，暫填 —。
- **可信度註記：** YC W26 背書 + HN 59 分，屬新創產品發布，機制細節未見完整技術文件
- **來源：** Hacker News；[Launch HN](https://news.ycombinator.com/item?id=49743049)
- **成熟度：** ⏳ 新興（YC 剛畢業新創，本庫今日首次收錄，尚無社群採用回饋數據）

#### Shaurya-Sethi/nightshift：不限廠商的 Rust CLI，以任務相依圖（DAG）調度協調 GitHub Issues，作者稱官方 `/goal` 有 context rot 架構缺陷改自製（2026-09-10）

- **主線：** Context 管理
- **核心模式：** Agent-agnostic 的 Rust CLI 工具，用任務相依圖（DAG）調度協調完成 GitHub Issues；具備多層 context 管理方案——持久性 context chaining（PCC）記憶、本地向量嵌入 RAG、滑動視窗
- **與既有模式的關係：** 補上「Context 管理」類別一種「多層方案疊加」取向的做法——既有代表技巧（Just-in-Time @-file、Repo-as-Memory、對話分支與合併）多聚焦單一機制，本則疊加 PCC 記憶＋本地向量 RAG＋滑動視窗三層因應複雜多 issue 工作流的 context rot
- **可信度註記：** 作者具名指出官方 `/goal` 功能在複雜多 issue 工作流中有 context 管理架構缺陷，屬單一開發者對官方功能的負向對照，未見獨立第三方複測
- **來源：** 「Show HN: Nightshift – Rust CLI to Orchestrate GitHub Issue Resolution with Dags」— Hacker News；[GitHub](https://github.com/Shaurya-Sethi/nightshift)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Gentleman-Programming/gentle-ai：一套設定讓 Claude Code／Cursor／OpenCode／Codex 共用持久記憶＋規格驅動開發（2026-09-06）

- **主線：** 索引記憶
- **核心模式：** 為多款既有 AI coding agent（Claude Code、Cursor、OpenCode、Codex 等）提供統一設定，可選配持久記憶、Spec-Driven Development、精選 skill／agent 套件；GitHub Search 累積 6,304 星
- **與既有模式的關係：** 補上「記憶與知識管理」類別一種「一套設定跨多工具」的取向——既有方案（claude-mem、OKF、OzBrain）多聚焦記憶機制本身，本則把記憶、SDD、skill 套件打包成單一設定層；歸入主線 [[topics/community-large-codebase-workflow]] 索引記憶主線
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（6,304★）；[GitHub](https://github.com/Gentleman-Programming/gentle-ai)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### EliaAlberti/cpr-compress-preserve-resume：跨 session 儲存、搜尋並還原對話上下文（2026-09-06）

- **主線：** 索引記憶
- **核心模式：** 為 Claude Code 提供持久記憶功能，可跨 session 儲存、搜尋並還原對話上下文；GitHub Search 累積 508 星
- **與既有模式的關係：** 與「記憶與知識管理」既有方案（claude-mem、OKF）同屬跨 session 記憶取向，差異點是明確標榜「壓縮—保存—還原」三段式流程；歸入主線 [[topics/community-large-codebase-workflow]] 索引記憶主線
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（508★）；[GitHub](https://github.com/EliaAlberti/cpr-compress-preserve-resume)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### dev.to 實測：Claude Code 內建記憶與作者自建記憶系統的跨 session 持久測試（2026-09-01）

- **主線：** 索引記憶
- **核心模式：** 以「教一個只在自己世界為真的事實，關閉後在新 session 回來看記不記得住」的方法，重複測試 Claude Code 內建記憶功能與作者自建記憶系統是否都能跨 session 記住特定事實，兩者本輪測試皆通過
- **與既有模式的關係：** 為「記憶與知識管理」類別補上一種可複製的驗證方法（教事實→關閉→跨 session 回測→計次），而非新工具；樣本僅單一使用者、單次測試回合，結論不宜推廣為通則
- **可信度註記：** dev.to 第一手實作與測試方法文章，非新聞轉述；單一作者、單一測試回合，無第三方覆核
- **來源：** 「I tested Claude Code's memory against mine. They are not doing the same job.」— dev.to；[原文](https://dev.to/heinrichneb/i-tested-claude-codes-memory-against-mine-they-are-not-doing-the-same-job-35jb)
- **成熟度：** ⏳ 新興（單一使用者測試方法，尚待其他使用者覆核）

#### thedotmack/claude-mem：跨 harness 持久記憶，擷取 session 過程並用 AI 壓縮，注入後續 session 作為上下文（2026-09-02）

- **主線：** 索引記憶
- **核心模式：** 為每個 agent 提供跨 session 的持久記憶——擷取 session 過程並以 AI 壓縮，注入後續 session 作為上下文；支援 Claude Code、OpenClaw、Codex、Gemini、Hermes、Copilot、OpenCode 等多種 harness；GitHub Search 累積 9.3 萬星
- **與既有模式的關係：** 補上本頁「記憶與知識管理」類別一種尚未涵蓋的取向——既有方案（ltm、NanoBrain、OKF、mindmuxai/brain.md、OzBrain）多鎖定單一 harness（多為 Claude Code）；本則明確支援 7 種以上不同 harness，且核心機制是「AI 壓縮 session 過程」而非單純結構化存檔，屬「跨 harness 記憶可攜性」的具體實作；歸入主線 [[topics/community-large-codebase-workflow]] 索引記憶主線
- **可信度註記：** 星數（9.3 萬），僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證；屬本庫首次收錄的既有大型 repo（2025-08-31 出生、本庫今日首次收錄，累積時間跨度逾 1 年），依內容具體程度（多 harness 支援清單明確可查證）判斷收錄
- **來源：** GitHub Search（9.3 萬★，存量盤點｜2025-08-31 出生、本庫今日首次收錄）；[GitHub](https://github.com/thedotmack/claude-mem)
- **成熟度：** ✅ 廣泛採用（9.3 萬星且已存在逾 1 年，多 harness 支援顯示廣泛跨工具採用）

#### dev.to：作者第一手實測比較 Claude Code 內建記憶與自己的認知記憶差異（2026-09-02）

- **主線：** 索引記憶
- **核心模式：** 作者以自己單一用戶的第一手實測，比較 Claude Code 內建記憶功能與自己（人類）認知記憶的差異，結論是內建記憶確實有效，但兩者做的並非同一件事——人類記憶與工具記憶在功能定位上不可互相取代
- **與既有模式的關係：** 補上本頁「記憶與知識管理」類別一種此前未見的評估角度——既有方案（ltm、NanoBrain、OKF、mindmuxai/brain.md、否決記錄機制）聚焦記憶系統**該怎麼建**，本則從使用者第一手體驗角度回答「內建記憶系統實際解決了什麼、沒解決什麼」，屬評測而非新工具；歸入主線 [[topics/community-large-codebase-workflow]] 索引記憶主線
- **可信度註記：** 單一作者第一手實測；無跨平台佐證
- **來源：** 「I tested Claude Code's memory against mine (they are not doing the same job)」— dev.to `#claudecode`（14 讚）；[原文](https://dev.to/heinrichneb/i-tested-claude-codes-memory-against-mine-they-are-not-doing-the-same-job-35jb)
- **成熟度：** ⏳ 新興（單一第一手評測，尚無其他使用者回報相同結論）

### 2026-08

#### agent 記憶需要「否決記錄」：可驗證、防竄改的「此路已被否決」機制（2026-08-31）

- **主線：** 索引記憶
- **核心模式：** 作者主張 agent 記憶系統除了記住「怎麼做」，更需要明確記住「這條路已經被否決過」，且此類否決紀錄必須以**可驗證、防竄改**的方式保存（而非僅存在人類記憶或散落討論串中），避免 agent 反覆重踩已被排除的方案
- **與既有模式的關係：** 與本頁 2026-08-07「已否決方案的隱形重工成本」同屬「agent 不記得什麼不該再做一次」議題軸線；本則補上具體的實作要求——否決紀錄要**可驗證**（能查證確有此決策）且**防竄改**（沒人能悄悄改掉或移除），把 08-07 的概念性觀察推進一步到「這個索引本身該長什麼樣」；歸入主線 [[topics/community-large-codebase-workflow]] 索引記憶主線
- **可信度註記：** 論述型主張，未附具體工具或實作程式碼
- **來源：** 「[Your agent's memory needs the word 'no' — and a way to prove nobody edited it](https://dev.to/masondelan/your-agents-memory-needs-the-word-no-and-a-way-to-prove-nobody-edited-it-2kg8)」— dev.to `#claudecode`（5 讚；依規則以第一手論述內容判斷，非讚數）
- **成熟度：** ⏳ 新興（今日首見，概念性主張，尚無具體工具或量化案例佐證）

#### multica-ai/andrej-karpathy-skills：單一 CLAUDE.md 檔案改善 Claude Code 行為，取材自 Karpathy 對 LLM coding 缺陷的觀察（2026-08-29）

- **主線：** —
- **核心模式：** 單一 CLAUDE.md 檔案改善 Claude Code 行為，內容取材自 Andrej Karpathy 對 LLM coding 常見缺陷的觀察整理；GitHub Search 累積 20.9 萬星
- **與既有模式的關係：** 呼應本頁「CLAUDE.md 該裝什麼、不該裝什麼」（2026-08-04）已建立的「內容歸屬判斷」框架——本則是把單一具體來源（Karpathy 對 LLM 缺陷的觀察）濃縮進 CLAUDE.md 的一個具體實例，而非提出新的分層原則；亦與 [[entities/andrej-karpathy]] 既有 CLAUDE.md 論述形成呼應；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** 星數（20.9 萬），僅取得 GitHub Search 星數，api.github.com 存取受限、無 forks／issues／近期 commit 佐證可查，未另行查證；依內容具體程度（單一 CLAUDE.md、來源明確）判斷收錄，星數本身不作為獨立驗證訊號
- **來源：** GitHub Search（20.9 萬★，存量盤點｜2026-01-27 出生、本庫今日首次收錄）；[GitHub](https://github.com/multica-ai/andrej-karpathy-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### Show HN：ambient-context——用 Accessibility API 讀取螢幕文字寫成純 Markdown 日誌，取代截圖／OCR 的螢幕記憶（2026-08-25）

- **主線：** —
- **核心模式：** macOS 選單列工具 ambient-context 透過 Accessibility API 每隔數秒讀取當前作用中視窗的文字內容，不使用截圖、影片或 OCR，寫成純 Markdown、每日一檔存入使用者指定資料夾；讓 Claude Code 等具檔案存取能力的工具讀取該資料夾後回答「那天做了什麼」或建立跨專案的工作記憶
- **與既有模式的關係：** 補上本頁「記憶與知識管理」類別一種此前未見的擷取機制——既有方案（ltm、NanoBrain、OKF、OzBrain、08-24 手動 Obsidian vault）聚焦 agent 對話／決策層級的記憶結構化，本則改從作業系統層級持續擷取使用者實際操作文字作為記憶原始素材，定位更偏「個人跨專案活動日誌」而非「單一專案決策記憶」，與下則 mindmuxai/brain.md 互補而非重疊；HN 留言區提及 Littlebird、HeyClicky 等既有類似產品（HeyClicky 已下架同類功能），顯示此非首創機制；非大型 codebase 特有痛點（個人跨專案活動記憶，與 codebase 規模無關），暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **來源：** 「Show HN: Screen memory without screenshots, just text to Markdown」— Hacker News（score 51）＋跨 2 來源；[GitHub](https://github.com/dragthelake/ambient-context)
- **成熟度：** ⏳ 新興（今日首見，個人開發者工具，尚無社群採用回饋或量化效果數據）

#### mindmuxai/brain.md：零依賴、檔案式跨 session 持久記憶層，為 coding agent 建立「專案大腦」（2026-08-25）

- **主線：** 索引記憶
- **核心模式：** mindmuxai/brain.md 是一個零依賴、以檔案為基礎的持久記憶層，透過零依賴 CLI 為 Claude Code、Codex 等 coding agent 提供跨 session 保存決策、需求與限制的「專案大腦」，GitHub Search 累積 504 顆星
- **與既有模式的關係：** 呼應本頁「記憶與知識管理」類別既有跨 session 記憶方案（ltm、NanoBrain、OKF、OzBrain、08-24 手動 Obsidian vault），差異在於明確鎖定「零依賴、檔案式 CLI」的輕量實作路線，且聚焦「決策／需求／限制」三類專案層級持久資訊——與 OzBrain 鎖定團隊共享、Obsidian vault 走人工策展路線不同，補上第三種實作取向；歸入主線 [[topics/community-large-codebase-workflow]] 索引記憶主線
- **可信度註記：** 星數（504），惟資料僅含 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證，依內容具體程度（明確功能敘述、零依賴架構）判斷收錄，星數本身不作為獨立驗證訊號
- **來源：** 「A persistent, file-based memory layer for coding agents」— GitHub Search（504★）；[GitHub](https://github.com/mindmuxai/brain.md)
- **成熟度：** ⏳ 新興（今日首見，單一開源專案，尚無社群採用回饋或第三方驗證）

#### 用手動維護的 Obsidian vault（LLM Wiki 形式）取代 Claude Code 內建自動記憶（2026-08-24）

- **主線：** 索引記憶
- **核心模式：** 使用者分享改採手動維護 Obsidian vault、以「LLM Wiki」形式取代 Claude Code 內建自動記憶功能的實作心得，主張自己策展的知識庫比官方自動記憶更可控、更可信賴
- **與既有模式的關係：** 呼應本頁「記憶與知識管理」類別既有跨 session 記憶方案（ltm／本機圖資料庫／NanoBrain／OKF／08-21 OzBrain 跨 agent 共享知識庫），差異在於本則明確**捨棄官方自動記憶功能**、改由使用者手動策展取代，是既有「補充官方記憶」取向之外的「取代官方記憶」路線；歸入主線 [[topics/community-large-codebase-workflow]] 索引記憶主線
- **來源：** Reddit r/ClaudeAI（今日日報「技術熱度討論」已收錄）；[原文](https://www.reddit.com/r/ClaudeAI/comments/1vwx5i6/i_replaced_claude_codes_automemory_with_an/)
- **成熟度：** ⏳ 新興（今日首見，單一使用者實作心得，尚無其他來源複現或延伸應用）

#### Show HN：OzBrain——為 agent 與團隊打造的跨 session 共享知識庫（2026-08-21）

- **主線：** 索引記憶
- **核心模式：** 作者釋出 OzBrain，主張為 agent 與團隊建立跨 session 共享知識庫，取代傳統筆記與任務管理工具；作者論點：agent-first 聊天介面將成為主要軟體型態、繁忙的儀表板式 UI 將式微，因此知識應「跟著使用者走」而非留在為人類設計的筆記/任務管理系統中
- **與既有模式的關係：** 補充本頁「記憶與知識管理」類別既有 ltm／本機圖資料庫／NanoBrain／OKF 等跨 session 記憶方案；差異在於明確鎖定「團隊共用」而非單一使用者跨 session 記憶，且主張取代既有筆記/任務管理工具而非僅作為 agent 的輔助記憶層；歸入主線 [[topics/community-large-codebase-workflow]] 索引記憶主線
- **來源：** [Show HN: OzBrain, a shared brain for knowledge between agents and your team](https://ozbrain.com)（Hacker News，score 69）＋跨 2 來源（跨來源佐證）
- **成熟度：** ⏳ 新興（今日首見，尚無具體採用回饋或量化效果數據）

#### 讓 Claude Code 維護 MISTAKES.md 記錯清單：setup 簡單、附後續使用回饋（2026-08-13）

- **主線：** —
- **核心模式：** 使用者分享讓 Claude Code 在工作過程中維護一份 MISTAKES.md 檔案，記錄曾犯過的錯誤並作為後續任務的提醒，作者記錄了實際導入的 setup 步驟（簡單）與後續使用回饋
- **與既有模式的關係：** 呼應本頁「記憶與知識管理」類別既有「已否決方案索引」（08-07，[[topics/community-large-codebase-workflow]] Codebase 索引與記憶主線）——同樣是把「不該再犯／不該再做」的知識結構化記錄進 agent 可讀取的檔案而非依賴人類記憶；差異在於「已否決方案索引」記的是「已被否決的方案」，MISTAKES.md 記的是「已知會重複發生的錯誤模式」，兩者互補而非重疊；本則屬個人單機使用習慣、非大型 codebase 多 agent 協作場景，暫不視為該主線的歸入主線節點
- **來源：** 「I make Claude Code keep a MISTAKES.md file. Here's what actually happened.」— Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文，惟屬具體第一手實作經驗與後續使用回饋，依內容判斷收錄）
- **成熟度：** ⏳ 新興（今日首見，單一作者實作分享，尚無其他來源複現或延伸應用）

#### 「留麵包屑而非寫筆記」：回顧半年筆記系統演化的第一手反思（2026-08-07）

- **主線：** —
- **核心模式：** 作者回頭讀自己過去六個月的工作日誌，發現期間累積了三套不同的筆記系統，其中只有一套是自己「有意識決定要建立」的——文章反思大量資訊輸入實際上如何改變了個人筆記習慣，而非事先設計的結果
- **與既有模式的關係：** 補充「記憶與知識管理」類別既有偏工具／架構取向的節點（ltm、OKF、CodeAlmanac 等）之外的**個人層面**視角——既有節點多談「agent 如何記得住」，本篇談的是「人類自己的筆記習慣如何被 AI 加速開發帶來的資訊量牽著走」；性質更接近反思隨筆而非可複用工具或架構，與 [[topics/community-tech-discussions]]「Skill Atrophy 與技藝認同」長期議題的個人反思取向相近，但主題聚焦筆記系統而非能力退化，暫記於此、非該議題的正式收斂
- **來源：** 「The Year I Started Leaving Breadcrumbs Instead of Notes」— dev.to（24 讚；依規則以第一手反思內容判斷，非讚數；屬個人筆記習慣反思，非大型 codebase 協作痛點，暫不歸入主線）
- **成熟度：** ⏳ 新興（第一手個人反思，無具體工具或量化數據，較適合作為現象觀察而非可複用模式）

#### 已否決方案的隱形重工成本：agent 不記得團隊已經殺掉的做法（2026-08-07）

- **主線：** 索引記憶
- **核心模式：** 文章指出一種代價高昂卻常被忽視的失敗模式——agent 重新實作一個團隊先前已明確否決（killed）的方案，因為「這個方案已被否決」這件事只存在於人類記憶或散落的討論串中，未被結構化記錄進 agent 可讀取的知識來源，導致重工與後續信任成本
- **與既有模式的關係：** 呼應「記憶與知識管理」類別既有 Repo-as-Memory／CodeAlmanac 等「把決策外化成 agent 可讀文件」的既有方向，補上更具體的失敗案例類型：不是「agent 不記得怎麼做」，而是「agent 不記得什麼不該再做一次」——已否決方案的索引，是既有記憶方案目前較少著墨的子類別；與 [[topics/community-large-codebase-workflow]] Codebase 索引與記憶主線相關
- **來源：** 「The expensive failure is an agent re-implementing something your team already killed」— dev.to（1 讚；依規則以第一手實作討論內容判斷，非讚數）
- **成熟度：** ⏳ 新興（今日首見，概念性觀察討論，尚無具體工具或量化案例佐證）

#### CLAUDE.md 該裝什麼、不該裝什麼：以「context 稅」與四層寄放地判斷內容歸屬（2026-08-04）

- **主線：** Context 管理
- **核心模式：** 作者指出 CLAUDE.md 會被自動載入每次請求的 context，因此每一行都是對每個請求課的「稅」，且指令本質上只是建議、越多條反而讓每條的約束力越弱；提出應以「這條規則值不值得永久佔一個 context 席位」取代籠統的「CLAUDE.md 該寫什麼」提問，並整理 Claude Code 提供的四種寄放 guidance 位置（CLAUDE.md／skills／hooks／docs），各自有不同的成本模型
- **與既有模式的關係：** 呼應本頁「CLAUDE.md 管理」類別既有「精簡規則策略」「防腐爛機制」的既有共識，本篇補上更系統化的判準——依「guidance 該多常觸發、值不值得常駐 context」決定放進 CLAUDE.md、skill、hook 或 docs 四者之一，而非籠統的「精簡」原則
- **來源：** 「What actually belongs in CLAUDE.md — and what to move to skills, hooks, or docs」— dev.to / rulestack（依 dev.to 內容判斷原則收錄：第一手工程判準與具體機制說明，非行銷稿；0 讚不作為排除理由）
- **成熟度：** ⚡ 活躍（延續既有「CLAUDE.md 設計哲學」長期議題，補上可操作的四層判準框架）

### 2026-07

- **官方一手依據：** Anthropic 部落格〈Claude 5 世代模型的 context engineering 新規則〉（07-26，HN 393）揭露官方已移除逾八成 Claude Code 系統提示詞，並建議自訂 agent 套用同一原則；補上社群「只給最小必要 context」直覺的第一份廠商側依據。
- CLAUDE.md 載入順序（07-31，依官方文件查證）：「Claude 忽略我的規則」的常見根因是規則寫在沒被載入的檔案；四層記憶範圍中，CLAUDE.local.md 在同層共用 CLAUDE.md 之後載入，適合放個人專屬設定。
- Context Window 診斷法（07-10）：長 session 中途變笨時先量 context 用量再究責，實測後原因並非 MCP（單一作者）。
- 工具三款：CodeAlmanac（07-22，YC S26）隨對話自動更新程式碼庫 wiki；session-indexer（07-12）把逐字稿索引進本地 SQLite 供跨 session 語意搜尋；Context 分支與合併（07-15）可從任一則訊息分支對話。
- 除官方與載入順序兩則外，皆為 ⏳ 新興、單一作者、無採用數據。
- 原始條目見 [[topics/community-tech-patterns-archive#2026-07]]
