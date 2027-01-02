---
page: "topics/community-tech-patterns-archive"
kind: "topic"
status: "resolved（封存頁）"
domain: "🌐 社群"
last_updated: "2027-01-02"
last_news_update: "2026-06-30"
status_main: "resolved"
days_since_news: 186
parent: "topics/community-tech-patterns"
children: "['topics/community-tech-timeline']"
page_role: "archive"
days_since_news_subtree: 186
inbound_links: 56
attribution_count: 0
attribution_last: null
top_source: null
pending_count: 5
pending_overdue: 0
pending_next_review: "2027-01-16"
pending_signalled: 1
staleness_exempt: "本頁是封存頁（`status: resolved`），收的是主頁搬離的原始條目與已結束時段的流水帳——它的維護動作是「接收搬離的條目」，不是「追新聞」，所以「最後新聞更新」永遠停在最後一批被搬入條目的日期，不代表漏更新。要看社群模式的現況去 [[topics/community-tech-patterns]]。"
signal: "🗓️ 非新聞驅動"
generated_by: "scripts/gen_wiki_frontmatter.py"
---

# 社群實戰做法——早期原始條目

**狀態：** resolved（封存頁）
**領域：** 🌐 社群
**上層：** [[topics/community-tech-patterns]]
**開始日期：** 2026-04-25
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-06-30

> 本頁保存 [[topics/community-tech-patterns]] 被搬離主頁的原始條目，以及 2026-04-25～05-22 的社群時序流水帳（舊時序頁 [[topics/community-tech-timeline]] 已併回此處）。條目一字不刪，只是搬離主頁讓主頁讀得動。

**新鮮度豁免：** 本頁是封存頁（`status: resolved`），收的是主頁搬離的原始條目與已結束時段的流水帳——它的維護動作是「接收搬離的條目」，不是「追新聞」，所以「最後新聞更新」永遠停在最後一批被搬入條目的日期，不代表漏更新。要看社群模式的現況去 [[topics/community-tech-patterns]]。

---

## 2026-12

> 以下 35 則是 2026-12-09～12-23 寫進各做法子頁的新工具，當時只有 GitHub 星數可查：沒有量過的數字、沒有別人的使用回饋，也寫不出不裝這個工具就能照做的機制。2026-12-23 起子頁只留三者至少有其一的做法，這 35 則原文照搬到這裡，一字未改。

### community-multi-agent（Multi-agent）

#### khang99kl/orca：用自己既有訂閱跑一支 agent 艦隊，Claude Code／Codex／Grok 平行開發工作階段，另有手機艦隊視圖（2026-12-22）

- **主線：** 並行規模
- **核心模式：** 工具讓使用者用自己既有的訂閱額度同時跑一支 coding agent 艦隊（Claude Code、Codex、Grok、Agy），提供 agent-IDE 並行工作階段與終端機，另有手機端的艦隊總覽視圖；GitHub Search 512 星。
- **與既有模式的關係：** 補上「Agent 規模化」桌面 GUI 並行管理取向（agentbox、ReadyAgent 等，[[topics/community-multi-agent#2026-12]]）一個「橫跨多家供應商＋手機總覽」取向——既有做法多鎖定單一供應商桌面介面；主線填並行規模。
- **可信度註記：** 僅有 GitHub Search 星數（512★），無 forks／issues／近期 commit 佐證可查，未另行查證；「用自己訂閱」是否涉及違反各家服務條款的自動化操作未見報導，本庫不評論其合規性（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/khang99kl/orca)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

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

### community-memory（記憶與 Context）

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

### community-cost（成本與用量）

#### JacobTheJacobs/claude-lean：Claude Code token 優化器，壓縮背景請求與 prompt 開銷（2026-12-23）

- **主線：** —
- **核心模式：** 開源 Claude Code token 優化器，鎖定減少背景請求次數與 prompt 開銷以降低使用成本；作者稱經過 benchmark、無遙測；GitHub Search 506 星。
- **與既有模式的關係：** 補上「Token / 成本優化」既有代表技巧（MCP Code Execution、穴居人模式、ghostmode 等，[[topics/community-cost#2026-12]]）一個「針對背景請求與 prompt 開銷本身」的取向——既有做法多是模型路由或工具輸出裁剪，本則鎖定背景請求頻率；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（506★），無 forks／issues／近期 commit 佐證可查，未另行查證；所稱 benchmark 的具體方法與降幅數字未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/JacobTheJacobs/claude-lean)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### earendil-works/pi-claude-code：provider 讓 pi 介面透過既有 Claude Code 訂閱存取模型（2026-12-22）

- **主線：** —
- **核心模式：** GitHub repo 提供一個 provider，讓使用者在 pi 這個介面裡直接用自己既有的 Claude Code 訂閱額度存取模型，不必另外開帳號或付費；GitHub Search 500 星。
- **與既有模式的關係：** 本表既有類別聚焦 agent 工作流本身（Skills、Hooks、MCP、記憶、模型路由等），本則是帳號層級的代理機制，與既有代表技巧不重疊，判為帳號橋接取向歸入本頁（同類先例：ardeyouxipianyi/workbuddy2api-hub，[[topics/community-cost#2026-09]]）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；provider 實際授權機制、是否涉及規避官方速率限制政策未見報導，本庫不評論其合規性（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/earendil-works/pi-claude-code)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### allswebtech/hoprig：幫 Claude Code 與 OpenCode 設定運算環境、統一儀表板（含手機），撞到用量上限時換到另一家供應商接續（2026-12-12）

- **主線：** —
- **核心模式：** 工具一次設定好 Claude Code 與 OpenCode 的運算環境，把每個 session 整合進同一個儀表板（含手機版），偵測到撞到用量上限時自動把工作移轉給另一家供應商接續執行；GitHub Search 503 星。
- **與既有模式的關係：** 補上「Agent 預算控制」既有技巧（rbartoli/agent-usage-guard hook 攔截，[[topics/community-cost#用量窗口與配額守門]]）之外的取向：額度用盡後自動轉移到另一家供應商接續，而非擋下或監看；主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（503★），無 forks／issues／近期 commit 佐證可查（本次無 API 權限，未查）；涵蓋哪些供應商、切換當下 session 連續性如何維持未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/allswebtech/hoprig)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

### community-skills（Skills）

#### duyunzhoudyz/dyz-med-paper-skills：面向中國醫生與醫學研究生的醫學論文寫作 skills，32 個技能涵蓋 PubMed 檢索至審稿修回（2026-12-20）

- **主線：** —
- **核心模式：** 一套醫學論文寫作 Agent Skills，32 個技能覆蓋 PubMed 文獻檢索、統計分析、中英文寫作、選刊投稿與審稿修回，適用 Claude Code 與 Codex；GitHub Search 518 星。
- **與既有模式的關係：** 補上「Skills 設計」既有垂直領域 skill 合集一個「醫學論文寫作全流程」取向，與同日 skills-for-architects（建築／不動產）等垂直領域合集同類；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（518★），無 forks／issues／近期 commit 佐證可查，未另行查證；32 個技能的個別品質與實際採用回饋未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/duyunzhoudyz/dyz-med-paper-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊合輯，尚無社群採用回饋數據）

#### AlpacaLabsLLC/skills-for-architects：建築、不動產與職場策略領域的 Claude Code skills 合輯（2026-12-19）

- **主線：** —
- **核心模式：** 一套 Claude Code skills 合輯，鎖定建築、不動產與職場策略（workplace strategy）領域，輸入 `/skill-name` 即可叫用；GitHub Search 502 星。
- **與既有模式的關係：** 補上「Skills 設計」既有垂直領域 skill 合集（BeautifulRust 語言、claudeblattman 非技術專業人士等，[[topics/community-skills#2026-12]]）一個「建築／不動產／職場策略」專項取向；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（502★），無 forks／issues／近期 commit 佐證可查，未另行查證；合輯內各 skill 的具體數量與個別品質未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/AlpacaLabsLLC/skills-for-architects)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊合輯，尚無社群採用回饋數據）

#### VoltAgent/claude-code-skills：策展逾 1,000 個官方與社群 agent skills 合輯，本庫存量盤點今日首次收錄（2025-10-28 出生、38,056 星）（2026-12-13）

- **主線：** —
- **核心模式：** 策展超過 1,000 個來自官方開發團隊與社群的 agent skills 合輯，相容 Claude Code、Codex、Gemini CLI、Cursor 等多款 coding agent。
- **與既有模式的關係：** 補上「Skills 設計」一個「大規模跨工具 skills 索引／市集」取向——既有垂直合集多聚焦單一領域（BeautifulRust、claude-trading-skills 等，[[topics/community-skills#2026-11]]），本則是橫跨多工具、多來源的總目錄；創作領域索引與 codebase 規模無關，主線填 —。
- **可信度註記：** 本庫存量盤點通道首次收錄（已成名但本庫未報導過的 repo，2025-10-28 出生）；38,056 星為本庫近期收錄中同類最高，未見 forks／issues／近期 commit 佐證，星數真實性未經第三方驗證；1,000+ skills 的具體清單與品質篩選標準未見報導（細節未載）。
- **來源：** GitHub Search（存量盤點）；[GitHub](https://github.com/VoltAgent/claude-code-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### liyupi/awesome-vibe-coding-websites：15 個 AI 模型打造的 670+ 原創網站模板與 1,470+ 線上展示合輯，附原始 prompt 與 DESIGN.md（2026-12-13）

- **主線：** —
- **核心模式：** 蒐羅 670 多個原創網站模板、1,470 多個線上展示，各由 15 個模型之一打造，附原始 prompt 與 DESIGN.md，可貼進 Claude Code 等工具生成落地頁、SaaS 網站等頁面；GitHub Search 501 星。
- **與既有模式的關係：** 屬課程與合輯一類：現成提示詞與模板的資源合輯，不是可複用的 agent 工作流程；歸入 skills 子頁；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 501★；forks／issues／近期 commit 未查；15 個模型各自產出是否經篩選或評分未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/liyupi/awesome-vibe-coding-websites)
- **成熟度：** ⏳ 新興（本庫首次收錄，合輯型資源，尚無第三方採用或複現數據）

### community-guardrails（規則強制、審查與安全）

#### Druthulu/ProjectArchitect：Claude Code 工作流，把「想法→路線圖→完成專案」固定成可依循步驟（2026-12-17）

- **主線：** —
- **核心模式：** Claude Code 工作流工具，把從模糊想法到產出路線圖、再到完成專案的流程固定成一套可依循的步驟；GitHub Search 510 星。
- **與既有模式的關係：** 補上「規格驅動開發」既有代表技巧（spec-kit、Innei/ryugi、Elephant-Goldfish Model 等，[[topics/community-guardrails#2026-12]]）一個「從模糊想法產出路線圖」的前置階段取向——既有做法多從已有規格開始驗證或覆核，本則把規格產生本身也框進固定流程；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（510★），無 forks／issues／近期 commit 佐證可查，未另行查證；GitHub 描述僅一句話，固定步驟的具體內容與是否有驗收機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/Druthulu/ProjectArchitect)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，描述僅標題層級，尚無第三方採用或複現數據）

### community-integrations（外掛與 MCP 整合）

#### gogoymh/auto-ontology-mcp：把 NVIDIA Auto Ontology 語意層與個人知識庫包成 MCP server，免 LLM API key（2026-12-23）

- **主線：** 索引記憶
- **核心模式：** 把 NVIDIA Auto Ontology 的語意層與一份個人知識庫包成 MCP server，供 Claude、ChatGPT 等 MCP client 查詢；作者標榜不需要 LLM API key 即可運作；GitHub Search 661 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「本地語意層＋個人知識庫查詢」取向——既有做法多接外部服務或程式語言工具，本則把知識庫語意查詢包成 MCP server；跨 session 記不住決策這類痛點，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（661★），無 forks／issues／近期 commit 佐證可查，未另行查證；「語意層」實際檢索機制與「免 API key」如何運作未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/gogoymh/auto-ontology-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### clipy-recorder/claude-watch-video：讓 Claude 在 Claude Code（或 Codex、Cursor）內用 `/watch` 指令看 YouTube／Loom／MP4，答案附時間戳記（2026-12-20）

- **主線：** —
- **核心模式：** 免帳號註冊，在 Claude Code（或 Codex、Cursor）內用 `/watch` 指令讀取 YouTube 影片、Loom 連結或 MP4 檔案，Claude 可針對影片內容回答問題並附上時間戳記；底層由 Clipy 提供服務；GitHub Search 515 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「讓 agent 讀影片內容」的輸入型整合取向——既有做法多接生產力服務、社群平台或垂直 API（如同日 x-post-reader 免金鑰讀 X/Twitter），本則把影片這種非文字媒介轉成帶時間戳記的可查詢內容；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（515★），無 forks／issues／近期 commit 佐證可查，未另行查證；免帳號使用是否有速率限制或影片長度上限未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/clipy-recorder/claude-watch-video)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### escape9th/x-post-reader：免登入免金鑰讀 X/Twitter 貼文，同時提供 skill／MCP／CLI 三種介面（2026-12-19）

- **主線：** —
- **核心模式：** 免登入、免 API 金鑰讀取與瀏覽 X/Twitter——貼文、回覆、討論串、時間軸、趨勢與搜尋，同時以 agent skill（Claude Code／Codex／dsh）、MCP server 與 Python CLI 三種形式提供；GitHub Search 318 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「免金鑰讀取外部社群平台內容」取向——既有做法多接生產力服務、CAD 或垂直 API，本則把需要登入或金鑰的社群平台內容包成免金鑰可讀的 MCP／skill／CLI 三合一介面；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（318★），無 forks／issues／近期 commit 佐證可查，未另行查證；免登入讀取的實際穩定度與是否受限於 X 介面變動未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/escape9th/x-post-reader)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### eyfel/mcp-server-solidworks：把 SolidWorks API 包成 MCP server，CAD 操作轉為 Claude 相容 context stream（2026-12-16）

- **主線：** —
- **核心模式：** MCP server 把 SolidWorks API 包裝起來，將 CAD 操作整理成 Claude 相容的 context stream；GitHub Search 550 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「CAD 軟體整合」取向——既有做法多接生產力服務、創作軟體或資安情報源，本則把工程 CAD 軟體（SolidWorks）的操作介面包成 MCP 供 agent 直接使用；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（550★），無 forks／issues／近期 commit 佐證可查，未另行查證；CAD 操作具體支援範圍與 context stream 格式未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/eyfel/mcp-server-solidworks)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### trina-app/trina-ax：讓整間公司共用同一份 Claude Code／Codex 設定、team skills 與共用 AI session（2026-12-16）

- **主線：** —
- **核心模式：** 自架平台，讓公司一次設定、全員共用同一份 Claude Code 與 Codex 環境，整合公司內部檔案、team skills、MCP、共用 AI session，並支援依人分配的資料夾權限；GitHub Search 526 星。
- **與既有模式的關係：** 與 MCP 整合相鄰：把設定、team skills、MCP 與共用 session 打包成公司級平台，不是單一 MCP 整合；歸入整合子頁；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 526★；forks／issues／近期 commit 未查；「per-person 資料夾權限」與「共用 AI session」實際隔離機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/trina-app/trina-ax)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無第三方採用或複現數據）

#### sepehr071/iran-mcp：147 個 MCP server、1,426 個工具與 29 組 Claude Code 工具包，鎖定伊朗在地網站（2026-12-16）

- **主線：** —
- **核心模式：** 集合 147 個 MCP server、1,426 個工具與 29 組 Claude Code 工具包，涵蓋 Digikala／Torob 比價、Divar 搜尋、Jajiga 訂房等伊朗在地網站，附波斯文與英文雙語 Agent Skills；GitHub Search 329 星。
- **與既有模式的關係：** 屬 MCP 整合邊緣：單一市場、大量垂直網站的 MCP／Skills 打包集合，不是單一可複用的整合機制；歸入整合子頁；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 329★；forks／issues／近期 commit 未查；147 個 MCP server 的個別品質與維護狀態未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/sepehr071/iran-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者打包集合，尚無第三方採用或複現數據）

#### Piebald-AI/claude-code-lsps：Claude Code 外掛市集收錄多款 LSP（language server）伺服器（2026-12-15）

- **主線：** —
- **核心模式：** 一個 Claude Code Plugin Marketplace，彙整多款 LSP（language server）伺服器供使用者挑選安裝，補上特定語言的語意分析能力；GitHub Search 518 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」（既有做法多是一個 plugin 對一個外部服務，hridaya423/phonedriver 等，[[topics/community-integrations#2026-11]]）一個「LSP 伺服器集中市集」取向——本則把多款語言伺服器彙整成單一可挑選安裝的市集，而非單點整合；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 518★；forks／issues／近期 commit 未查；市集收錄的 LSP 語言清單與安裝後的語意分析品質未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/Piebald-AI/claude-code-lsps)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者市集，尚無第三方採用或複現數據）

### community-creative-tools（創意工具）

#### artemnovitckii/claude-animation-skills：16 個 Claude Code skills 做風格化動畫短片，PS2、Sims、Roblox、Minecraft 等風格（2026-12-23）

- **主線：** —
- **核心模式：** 16 個 Claude Code skills，輸入一個 skill 名稱與一句想法即可生成動畫短片素材，涵蓋 PS2、Sims、Roblox、Minecraft、Kurzgesagt、low-poly、Vox 等風格，不需實拍素材；GitHub Search 3,638 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有影片類代表技巧（Orkas-VideoStudio、TabRetake 等，[[topics/community-creative-tools#2026-12]]）一個「風格化動畫短片生成」取向——既有做法多是重製既有素材或編輯使用者自己的片段，本則鎖定從零生成特定美術風格的動畫；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（3,638★），無 forks／issues／近期 commit 佐證可查，未另行查證；16 個 skill 各自的具體提示詞設計與生成品質未見第三方評測（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/artemnovitckii/claude-animation-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### PopostAI/popost：用 AI agent 重製爆紅短影音與圖文貼文，10 多個平台連結轉可編輯專案，200 多個範本（2026-12-17）

- **主線：** —
- **核心模式：** 工具把 TikTok、Instagram、YouTube 等 10 多個平台的爆紅短影音與圖文貼文連結，轉成可編輯專案重新製作，內建 200 多個範本，支援包含 Codex 與 Claude Code 在內的 20 多種 agent，可在本機免費執行；GitHub Search 3,202 星，今日 GitHub Search 類條目星數最高。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有影片類代表技巧（Orkas-VideoStudio、TabRetake 等，[[topics/community-creative-tools#2026-12]]）一個「複製既有爆紅素材重新產製」取向——既有做法多是從零生成或編輯使用者自己的素材，本則鎖定重製他人已爆紅的社群貼文；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（3,202★），無 forks／issues／近期 commit 佐證可查，未另行查證；200 多個範本的具體內容與是否涉及原創作者授權爭議未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/PopostAI/popost)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無第三方採用或複現數據）

#### danielwh2/sprite-stacking：agent skill 把四張像素視角圖轉成可旋轉的假 3D sprite（2026-12-15）

- **主線：** —
- **核心模式：** Agent skill，把四張像素風格視角圖轉成可以旋轉展示的假 3D sprite（sprite stacking 技法），相容 Claude Code、Codex、Cursor、OpenCode、Gemini CLI、Pi；GitHub Search 2,443 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有技巧（three.js 動畫、Blender 建模等，[[topics/community-creative-tools#2026-12]]）一個「2D 像素美術轉可旋轉假 3D 素材」取向——既有做法多是 3D 建模或影片生成，本則鎖定像素遊戲美術這類較輕量的輸出格式；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（2,443★），無 forks／issues／近期 commit 佐證可查，未另行查證；sprite stacking 的具體演算法與輸出檔案格式未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/danielwh2/sprite-stacking)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### Sh0ckFR/Universal-Dear-ImGui-Hook：跨引擎 ImGui 疊加層，讓 Claude 透過 MCP 看遊戲畫面、查記憶體並操作 Unity／Unreal 物件（2026-12-15）

- **主線：** —
- **核心模式：** 通用 Dear ImGui 疊加層，支援 D3D9–12／Vulkan／OpenGL，跨 Windows／Linux；透過 MCP 讓 Claude 看遊戲畫面、查記憶體、操作 Unity／Unreal 物件，並附遊戲內聊天介面；GitHub Search 518 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有遊戲引擎技巧一個「跨引擎執行期記憶體疊加」取向——既有做法多在編輯器內操作，本則從執行中的畫面直接疊加；主線填 —。
- **可信度註記：** GitHub Search 518★；forks／issues／近期 commit 未查；記憶體存取範圍是否受限、是否可能被用於作弊等風險未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/Sh0ckFR/Universal-Dear-ImGui-Hook)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### doorlessai/explainer-video：Claude Code skill 用純 Three.js／Canvas 程式碼還原 100 多個爆紅 YouTube 3D／動畫頻道視覺風格（2026-12-14）

- **主線：** —
- **核心模式：** Claude Code（同時供 Codex、Antigravity、Cursor 使用）skill，收錄 100 多個爆紅 YouTube 3D／動畫頻道（Vox、Kurzgesagt、Fern、3Blue1Brown 等）的視覺樣板，用純 Three.js 與 Canvas 程式碼還原，不產生 AI 影片、零 AI 影片成本；GitHub Search 512 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有 three.js／3D 動畫 skill 技巧（open-3d-skills 等，[[topics/community-creative-tools#2026-11]]）一個「複刻特定知名頻道視覺風格」取向——既有做法多是通用動畫場景生成，本則鎖定可辨識的知名頻道樣板；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（512★），無 forks／issues／近期 commit 佐證可查，未另行查證；100 多個頻道樣板的實際還原精確度與跨 4 款 agent 的相容性未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/doorlessai/explainer-video)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### Nyxera0x/blueprint：Claude Code skill 把手繪草圖、平面圖或參考圖轉成 Blender 裡逐部件生成的 3D 房屋（2026-12-13）

- **主線：** —
- **核心模式：** Claude Code skill，輸入一張手繪草圖、一份平面圖或三張參考圖，就能在 Blender 裡把 3D 房屋的每個部件都用程式碼生成出來；GitHub Search 500 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有 Blender 技巧（[[topics/community-creative-tools#2026-11]]）一個「從草圖／平面圖生成 3D 模型」取向；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★）可查；forks／issues／近期 commit 未查；草圖辨識的具體演算法與生成房屋的精確度未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/Nyxera0x/blueprint)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### xikhar/papercraft：Agent skill 把手工拼貼紙藝風格套用到遊戲、互動場景、網頁與動畫，近 4 天星速 +776（約 194 星/日）（2026-12-11）

- **主線：** —
- **核心模式：** Agent skill，把遊戲、互動場景、網頁與動畫統一套上手工拼貼紙藝（pop-up papercraft）風格；近 4 天星速 +776（約 194 星/日），今天以 4,422 星進入本庫視野。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（cutaway、Orkas-VideoStudio 等，[[topics/community-creative-tools#2026-12]]）之外的「單一視覺風格疊加到多種輸出類型」取向——既有做法多鎖定單一輸出格式，本則把同一套美術風格套到遊戲、場景、網頁、動畫四類；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 星速訊號為近 4 天 +776 星（約 194 星/日），GitHub Search 原始星數 4,422；無 forks／issues／近期 commit 佐證可查，未另行查證，漲速本身不足排除灌星可能。
- **來源：** GitHub Search；[GitHub](https://github.com/xikhar/papercraft)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，星速偏高但無第三方採用回饋佐證）

### community-interfaces（介面與行動裝置）

#### icodehq/icode-dive：OpenAI Skydive 的開源替代，語音優先、本機運行的電腦操作 harness，供多款 coding agent 共用（2026-12-17）

- **主線：** —
- **核心模式：** 開源、語音優先、本機運行的電腦操作 harness，讓使用者直接用講的操作 Claude Code、Codex、Gemini CLI、Cursor、GitHub Copilot 等多達 12 款 coding agent；定位為 OpenAI Skydive 的開源替代品；GitHub Search 522 星。
- **與既有模式的關係：** 與手機遠端控制同屬操作 agent 的輸入介面，但這裡是桌面端語音、本機運行；歸入介面子頁，尚無專屬類別；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（522★），無 forks／issues／近期 commit 佐證可查，未另行查證；語音辨識引擎、延遲與多 agent 切換機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/icodehq/icode-dive)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無第三方採用或複現數據）

#### ghorbelhamdi/buddy-android：Android 浮動泡泡 AI 助理讓 Claude Code 等多款 agent 讀螢幕、幫你點擊打字操作手機（2026-12-14）

- **主線：** —
- **核心模式：** Android 浮動泡泡 app，讓 Claude Code、Codex、OpenCode、Gemini（Antigravity CLI）或 Grok 讀取手機螢幕內容，直接幫使用者點擊與打字操作手機，用自己的方案跑、開源、不需 root 或 adb、不需另接電腦；GitHub Search 504 星。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（antigem 等「手機本機跑完整 IDE」取向，[[topics/community-interfaces#2026-12]]）一個反向取向——既有做法是在手機上跑開發環境，本則是讓 agent 讀螢幕、操作手機本身的 UI；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（504★），無 forks／issues／近期 commit 佐證可查，未另行查證；讀螢幕與自動點擊的準確率、是否會誤觸未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/ghorbelhamdi/buddy-android)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### cristicretu/diri：原生 app 把 Claude Code、Codex、Gemini 用自己帳號整合進同一介面，80 毫秒開啟（2026-12-14）

- **主線：** —
- **核心模式：** 原生桌面 app，把 Claude Code、Codex、Gemini 這些既有 CLI 工具用使用者自己的帳號整合進同一個介面查看與操作，開啟速度 80 毫秒；GitHub Search 508 星。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有「多 agent 並排比較」代表技巧（KettuAI/Kettu，[[topics/community-interfaces#2026-12]]）一個原生 app、強調開啟速度的取向——Kettu 走並排顯示多款 agent 輸出，本則走單一原生介面整合、未強調同時並排；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（508★），無 forks／issues／近期 commit 佐證可查，未另行查證；「用自己帳號」的實際驗證機制與跨 3 款 agent 的整合深度未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/cristicretu/diri)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### AkaraChen/cc-remote：讓 Claude Code 的模型跑在遠端主機執行，工具呼叫留在本機（2026-12-13）

- **主線：** —
- **核心模式：** 把 Claude Code 的模型推理放到遠端主機執行，但檔案讀寫與工具呼叫留在本機端處理，兩端分離達成「算力在雲、資料在地」；GitHub Search 506 星。
- **與既有模式的關係：** 不是手機遠端控制（那是人用手機控制 agent），也不是 MCP 整合：這是把模型執行與工具執行拆成兩端的架構取向；歸入介面子頁；單一工具案例，非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 506★；forks／issues／近期 commit 未查；具體傳輸協定與延遲實測未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/AkaraChen/cc-remote)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者專案，尚無第三方採用或複現數據）

## 2026-10

### community-multi-agent（Multi-agent）

#### Show HN: Omnara——開源版 Claude Managed Agents 替代方案（2026-10-21）

- **主線：** —
- **核心模式：** 開源 agent 託管平台：一次 API 呼叫建立 agent，由平台代管執行迴圈、沙盒、密鑰與權限（RBAC），agent 狀態存 Postgres，閒置零成本、可存活重啟；今日 Hacker News 98 分，4 個獨立來源同步報導。
- **與既有模式的關係：** 補上「Agent 規模化」一個「託管式」取向——既有代表技巧（20-instance 崩潰分析、agent-channels、arena-skill 等）多半是自己在本機開並行 agent，本則把執行迴圈、沙盒、密鑰與權限（RBAC）交給託管平台，並明文定位為官方 Claude Managed Agents 的開源替代。
- **來源：** Hacker News；[原文](https://github.com/omnara-ai/omnara)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Tmux and Claude Code：具名、可重連 session 跑多個 agent 的實務設定，及四個 agent 的天花板（2026-10-19）

- **主線：** 並行規模
- **核心模式：** tmux session 跑多個 AI agent：依專案命名、規劃 pane、send-keys 餵指令、capture-pane 讀回、status-line 監控；實測第四個 agent 即觸頂；新版 Claude Code 已內建 `claude --worktree --tmux` 建好 worktree 與 tmux session；HN 123 分。
- **與既有模式的關係：** 補上「Agent 規模化」既有代表技巧（20-instance 崩潰分析、arena-skill 等）一個「tmux 層並行、四個 agent 天花板」取向——既有做法多談數量上限與資源競爭，本則給終端機層操作手法與實測上限。
- **可信度註記：** HN 123 分；內容為作者第一手工作流紀錄，無第三方重現數字。
- **來源：** Hacker News；[原文](https://crystl.dev/guides/tmux-for-ai-agents/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者第一手紀錄，尚無第二方重現）

#### Jakeschincariol/arena-skill：100 個策略變體淘汰賽選答案的可靠性做法（2026-10-13）

- **主線：** —
- **核心模式：** Claude Code skill，針對同一任務生成 100 個不同策略的回答版本，以賽制淘汰（bracket）兩兩對決篩選，最終留下一個答案；免費 skill，GitHub Search 534 星。
- **與既有模式的關係：** 補上「Agent 規模化」既有代表技巧（20-instance 崩潰分析、Personas vs Tool-scoping、agent-channels）一個「單任務大量平行策略變體＋淘汰賽選答案」取向，既有做法多聚焦多 agent 規模化時的資源競爭與通訊，本則把規模化用在同一題的答案品質上。
- **可信度註記：** 僅有 GitHub Search 星數（534★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[arena-skill](https://github.com/Jakeschincariol/arena-skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### zhikunqingtao/zhikuncode：開源 CLI／Web 雙入口多代理框架，原生接千問／DeepSeek，含 8 層沙箱（2026-10-09）

- **主線：** 並行規模
- **核心模式：** 開源 Codex／Claude Code／Cursor 增強版，主打一句話完成長程任務，CLI 與 Web UI 雙入口供團隊瀏覽器（含手機）協作；原生直連千問／DeepSeek 等國產模型，Docker 一鍵自架、8 層安全沙箱、跨會話記憶；GitHub Search 513 星。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有跨廠商整合取向（OtoDock、omnigent、cezar 等）一個自架開源版本，額外疊加模型路由與沙箱；多人瀏覽器協作共用長程任務是並行規模下的直接痛點。
- **可信度註記：** 僅有 GitHub Search 星數（513★），無 forks／issues／近期 commit 佐證可查，未另行查證；條目行銷語氣明顯（「零鎖定」「MIT 開源」），原始情緒標記為中性（😐）。
- **來源：** GitHub Search；[GitHub](https://github.com/zhikunqingtao/zhikuncode)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### open-mercato/cezar：開源協調器，平行執行 Claude Code、Codex、OpenCode、Pi 等多款 agent（2026-10-06）

- **主線：** 並行規模
- **核心模式：** 開源 orchestrator 與 ADE，可平行執行 Claude Code、Codex、OpenCode、Pi 等多個 AI 編碼 agent，支援本機或自架伺服器 24/7 運行；GitHub Search 508 星。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有 orchestrator 分派技巧（OtoDock、omnigent 等）一個新具名實作，同屬跨 harness 協調層取向；24/7 自架伺服器運行多個並行 agent 正是大型 codebase 下的直接痛點。
- **可信度註記：** 僅有 GitHub Search 星數（508★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/open-mercato/cezar)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Show HN: Offrun——在同一個工作區並排管理 Claude Code、Codex、AGY、Grok Build（2026-10-03）

- **主線：** 並行規模
- **核心模式：** Mac（Apple Silicon）桌面應用，並排執行多款 coding agent，顯示誰在工作、誰在等你、各帳號剩餘額度；每個 agent 在專案內各用獨立 git worktree，兩個 agent 改同一個 repo 也不碰同一批檔案；HN 22 分，2 個來源同日出現。
- **與既有模式的關係：** 補上「Multi-agent 架構」既有代表技巧（Claude Squad、amux 等「獨立 git worktree」做法）一個「跨廠商 agent 統一面板」取向，並把帳號額度顯示併入；多 agent 互踩檔案是並行規模下的直接痛點。
- **可信度註記：** HN 22 分、2 個來源；worktree 隔離與額度顯示為產品頁自述，未經第三方驗證。
- **來源：** Hacker News；[原文](https://offrun.dev/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### community-memory（記憶與 Context）

#### itechmeat/open-second-brain：本機優先記憶常駐 Obsidian vault，夜間「dream pass」把重複修正沉澱成帶信心分數的偏好（2026-10-30）

- **主線：** 索引記憶
- **核心模式：** 給 Hermes Agent 用的本機優先記憶系統，常駐使用者的 Obsidian vault 記住專案脈絡；每晚跑「dream pass」，把重複出現的修正自動沉澱成帶信心分數的偏好設定；提供 Claude Code、Codex、OpenClaw 轉接器，其餘透過通用 MCP server 接入；GitHub Search 500 星。
- **與既有模式的關係：** 補上「記憶與知識管理」一個「夜間 dream pass 把重複修正轉信心分數偏好」取向——與 10-29 scope-recall-hermes 同支援 Hermes Agent，差異在本則用 Obsidian vault、修正為自動沉澱而非人工逐筆；跨 session 記住脈絡屬大型 codebase 痛點。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/itechmeat/open-second-brain)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 410979729/scope-recall-hermes：跨 agent 本機長期記憶，單一 SQLite 儲存＋來源可追溯回憶（2026-10-29）

- **主線：** 索引記憶
- **核心模式：** 給 Hermes、Codex、Claude Code、WorkBuddy、dsh 等 agent 用的本機長期記憶工具：單一 SQLite 儲存、回憶內容附來源，並提供檢視、修正或刪除記憶內容的工具；GitHub Search 500 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（claude-mem、projectmem、memory-forge-rs 等）一個「回憶來源可追溯、可人工修正」取向——既有做法多聚焦擷取、搜尋或可視化編輯記憶，本則強調每筆回憶可查來源、記錯可刪，涵蓋多款 agent 工具。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/410979729/scope-recall-hermes)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### voidcraft-dev/memory-forge-rs：本機 session 管理器，可視化編輯 AI 對話記憶，涵蓋 Claude Code 等多款工具（2026-10-27）

- **主線：** 索引記憶
- **核心模式：** 用 Tauri + Rust 打造的 100% 離線本機工具，讓使用者直接可視化編輯／改寫 AI 對話的記憶內容，而非放棄已進行到一半的對話重開；支援 Claude Code、Codex、OpenCode、Gemini CLI、Kiro CLI、pi、Cursor；GitHub Search 500 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（claude-mem、projectmem、jatechan/ai-data-extractor 等）一個「記憶可視化直接改寫」取向——既有做法多聚焦擷取、搜尋或持久化記憶，本則讓使用者手動編修記憶內容本身，涵蓋多款 agent 工具。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/voidcraft-dev/memory-forge-rs)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### jatechan/ai-data-extractor：跨 5 款 AI coding agent 的對話歷史擷取工具，含 Claude Code（2026-10-21）

- **主線：** 索引記憶
- **核心模式：** 開源免費擷取工具，解析本機已存的 AI coding assistant 對話歷史並匯出，支援 Claude Code、Cursor、Windsurf、Aider、Cline／Roo Code 等多款工具；GitHub Search 526 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（raine/claude-history 等）一個「單一工具覆蓋多款 agent」取向——既有做法多鎖定 Claude Code 單一 agent，本則廣度優先支援 5 款工具的對話歷史擷取。
- **可信度註記：** 僅有 GitHub Search 星數（526★），無 forks／issues／近期 commit 佐證可查，未另行查證；具體擷取格式與匯出機制未見細節。
- **來源：** GitHub Search；[GitHub](https://github.com/jatechan/ai-data-extractor)**（原文已失效）**
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### syncable-dev/memtrace-public：雙時態圖儲存 AI coding agent 結構化記憶，MCP-native 且不呼叫任何 LLM（2026-10-18）

- **主線：** —
- **核心模式：** 用雙時態圖（bi-temporal graph）儲存 AI coding agent 的結構化記憶，MCP-native，查詢與寫入過程不呼叫任何 LLM；支援 Cursor、Claude Code、Codex、DeepSeek Harness、Hermes、VS Code、Windsurf；GitHub Search 累積 500 星。
- **與既有模式的關係：** 補上「記憶與知識管理」一個「零 LLM 呼叫的結構化圖儲存」取向——既有做法多靠 LLM 摘要記憶內容，本則改用純圖資料結構，同時涵蓋「跨環境 Agent 記憶」跨工具持久的特性。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/syncable-dev/memtrace-public)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 《Your Game Is A Harness》：讓遊戲對 AI agent 更「可讀」、加快 agentic 迭代的實戰做法（2026-10-14）

- **主線：** —
- **核心模式：** 部落格文章整理作者在 Indie Rodeo 研討會的演講，分享讓遊戲專案對 coding agent 更易讀（legible）、加快 agentic 迭代速度的具體做法；Hacker News 160 分。
- **與既有模式的關係：** 呼應「Context 管理」——把目標系統（遊戲專案）整理成對 agent 更易讀，與即時取回優於預先載入同方向，另涉及架構邊界合約的設計約束；聚焦遊戲開發垂直領域。
- **來源：** Hacker News；[原文](https://kylekukshtel.com/ai-harness-engineering-game-development-claude-code)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Avoid These 4 Claude Code Context Antipatterns：四種會污染 context 的壞習慣與對應解法（2026-10-13）

- **主線：** Context 管理
- **核心模式：** 文章整理四種會悄悄污染 Claude Code context 的壞習慣，並給出對應解法：用 `/clear` 清空、用 `/rewind` 回溯、拆成 subagent 隔離、寫精簡的 CLAUDE.md。
- **與既有模式的關係：** 補上「Context 管理」既有代表技巧（Just-in-Time @-file、Repo-as-Memory 等）一個「反面診斷清單」取向——既有做法多講「該怎麼做」，本則從常見壞習慣倒過來列出四個具體 antipattern 與各自解法；context 被工具輸出撐爆是大型 codebase 的典型痛點。
- **可信度註記：** 作者第一手實戰整理（dev.to，3 讚），無量化數據佐證，屬方法論彙整；同作者前作見下方 2026-10-06「冰箱」比喻一則。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/iggredible/avoid-these-4-claude-code-context-antipatterns-27e2)
- **成熟度：** ⚡ 活躍（沿用「Context 管理」既有分類，本則補充四種反面診斷清單）

#### codesstar/loci：Memory Palace，持久記憶延伸到身分與多專案協調（2026-10-11）

- **主線：** 索引記憶
- **核心模式：** 開源 Memory Palace 工具，為 Claude Code 提供跨 session 持久記憶、身分（identity）與多專案（multi-project）協調；GitHub Search 508 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（claude-mem、projectmem 等）一個「身分＋多專案協調」取向——既有做法多止於單一專案記住決策，本則額外處理跨多個專案的身分一致性；僅標題與簡短摘要可用，細節未載。
- **可信度註記：** 僅 GitHub Search 508 星，無 forks／issues／近期 commit 佐證可查；星數未見異常增長，暫依現有數字收錄。
- **來源：** GitHub Search；[GitHub](https://github.com/codesstar/loci)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Your coding agent's work is lost in .md file：三個 AGENTS.md 片段防規劃文件隨檔案遺失（2026-10-08）

- **主線：** —
- **核心模式：** 作者指出 coding agent 產出的規劃文件（rollout plan、函式庫比較、遷移檢查清單）常只存在單一 `.md` 檔案裡，檔案被取代或遺失後脈絡一併消失、隔日 session 從零開始；提出三個 AGENTS.md 修補片段，本則僅確認其一：強制把產出發布到可持久引用的連結（gist、靜態站台或 agent 內建分享），其餘未載。
- **與既有模式的關係：** 補上「Agent 記憶保護」既有做法一個「輸出持久化」取向——既有做法多討論模型怎麼記得決策，本則處理 agent 寫出的文件本身怎麼不因檔案被取代而遺失。
- **可信度註記：** 作者第一手實作心得（dev.to，3 讚），原文截斷，僅查得三個修補片段中的第一個。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/anupa/your-coding-agents-work-is-lost-in-md-file-4emd)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者方法論，尚無社群採用回饋數據）

#### Mibayy/token-savior：結構化程式碼導覽＋持久記憶引擎，自稱將 Claude 編碼基準成績推到 97.9%（2026-10-07）

- **主線：** 索引記憶
- **核心模式：** MCP server 以結構化程式碼導覽加持久記憶引擎，作者自測在實測編碼基準讓 Claude 達 97.9%（188/192），相較原生 78.3%；同時宣稱有效 token 用量降 80%、耗時降 83%；相容所有 MCP client；GitHub Search 1,165 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（OKF、projectmem 等）一個「結構化導覽＋記憶、附量化基準數字」取向——既有做法多描述機制本身，本則額外給出具體基準成績；跨 session 記憶降低重複探索成本。
- **可信度註記：** 97.9%／-80%／-83% 均為作者自測數字，無第三方覆核；基準名稱、測試環境與對照方法均未見細節；僅有 GitHub Search 星數（1,165★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Mibayy/token-savior)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 〈Claude Code Context Is Like a Fridge〉：主對話容量有限，判斷何時該把工作移到 subagent、第二個 session 或 headless 迴圈（2026-10-06）

- **主線：** Context 管理
- **核心模式：** 文章把主對話比喻成容量有限的冰箱，只放「易腐」的當下工作；提出判斷依據：何時該把工作留在主對話，何時該移到 subagent、第二個 session 或 headless 迴圈執行。
- **與既有模式的關係：** 補上「Context 管理」既有代表技巧（Just-in-Time @-file、Repo-as-Memory 等）一個「任務分流判斷框架」取向——既有做法多解決「怎麼少佔 context」，本則解決「哪些工作根本不該留在主對話」；context 被工具輸出撐爆是大型 codebase 直接痛點。
- **可信度註記：** 作者第一手實作心得，無量化數據佐證，屬方法論而非工具。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/iggredible/claude-code-context-is-like-a-fridge-put-only-perishable-items-in-it-f1p)
- **成熟度：** ⚡ 活躍（沿用「Context 管理」既有分類，本則補充任務分流判斷框架）

#### raine/claude-history：模糊搜尋 Claude Code 對話歷史的 CLI 工具（2026-10-06）

- **主線：** 索引記憶
- **核心模式：** CLI 工具，對本機已存的 Claude Code 對話歷史做模糊搜尋（fuzzy search）；GitHub Search 500 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧一個「窄化到 Claude Code 單一 agent、模糊搜尋介面」取向——deja-vu（2026-10-01）已覆蓋跨 30 餘款 agent 的免 LLM 純搜尋，本則鎖定 Claude Code 自身並強調 fuzzy search 查詢體驗；避免人／agent 記不住跨 session 內容。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；僅標題與簡短描述可用，具體搜尋機制未見細節。
- **來源：** GitHub Search；[GitHub](https://github.com/raine/claude-history)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### riponcm/projectmem：記錄失敗嘗試、在 agent 重蹈覆轍前先警告的本機記憶 MCP server（2026-10-03）

- **主線：** 索引記憶
- **核心模式：** 開源 coding agent 記憶工具，記下問題、嘗試、修法與決策，agent 要重走一條已失敗的路時先出聲警告；原生 MCP server，支援 Claude Code、Cursor、Antigravity、Codex；全本機、無雲端、無遙測，MIT 授權；GitHub Search 849 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（OKF、deja-vu、Breadcrumb 等）一個「記失敗路徑」取向——既有做法多存對話歷史或知識，本則專記已否決方案，對應該列「已否決方案未結構化記錄會讓 agent 重做被殺掉的方案」的痛點；跨 session 決策記憶。
- **可信度註記：** GitHub API 查得 849★、46 forks、0 open issues、最近 commit 2026-10-03（2026-10-03 查）；forks 約星數 5%，低於 1/10 的常態，issues 無往來，採信度中等。
- **來源：** GitHub Search；[GitHub](https://github.com/riponcm/projectmem)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Show HN: Breadcrumb——記錄 Mac 螢幕／會議／AI 對話並轉成可搜尋記憶庫（2026-10-01）

- **主線：** 索引記憶
- **核心模式：** 本機加密工具，記錄 Mac 螢幕、會議與 AI 對話紀錄，轉換成可搜尋記憶庫；相容 Claude Code／Codex／Cursor／opencode；可用對話方式教它規則，讓規則依情境自動浮現；HN 20 分，2 個來源同日報導。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧（claude-mem、deja-vu、hippo-memory 等）一個「全螢幕活動錄製＋語音對話建規則」取向——既有做法多鎖定 session 文字歷史或結構化筆記，本則額外涵蓋螢幕畫面與會議語音。
- **可信度註記：** HN 討論串，20 分、2 個來源同日報導；本機加密為專案自述設計，未經第三方驗證。
- **來源：** Hacker News；[原文](https://innerloop.works/breadcrumb)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### vshulcz/deja-vu：免 LLM 的跨 agent session 歷史搜尋記憶工具（2026-10-01）

- **主線：** 索引記憶
- **核心模式：** 直接搜尋 Claude Code、Codex、Cursor 等 30 餘款 agent 已存在本機硬碟上的 session 歷史，不呼叫 LLM、單一 Go binary 運作，號稱最準確、最便宜、最快；GitHub Search 1,113 星。
- **與既有模式的關係：** 補上「記憶與知識管理」一個「免 LLM、純搜尋既有 session 歷史」取向——既有做法多需額外寫入或結構化記憶，本則直接索引硬碟上已有的原始記錄；避免 agent 記不住跨 session 決策。
- **可信度註記：** 僅有 GitHub Search 星數（1,113★），無 forks／issues／近期 commit 佐證可查，未另行查證；「最準確、最便宜、最快」為自述宣稱，未見第三方獨立複現。
- **來源：** GitHub Search；[GitHub](https://github.com/vshulcz/deja-vu)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### kitfunso/hippo-memory：會學習「這是錯的」並停止重複犯錯的 agent 記憶系統（2026-10-01）

- **主線：** 索引記憶
- **核心模式：** 本機 SQLite 儲存＋MCP server，標記某則記憶為錯誤後不再出現、新事實覆蓋舊事實，可跨 session 持久保存；`hippo init` 可接進 Claude Code、Codex、Cursor、OpenClaw、OpenCode、Pi；GitHub Search 769 星。
- **與既有模式的關係：** 補上「記憶與知識管理」既有代表技巧一個「主動糾錯型記憶」取向——既有做法多是單向累積記憶，本則額外補上「標記錯誤即停止重複」的淘汰機制；大型 codebase 下避免 agent 重犯已知錯誤是直接痛點。
- **可信度註記：** 僅有 GitHub Search 星數（769★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/kitfunso/hippo-memory)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### infragate/capa：單一 capabilities.yaml 把能力宣告接進 30 餘款 AI coding agent（2026-10-01）

- **主線：** —
- **核心模式：** 用單一 `capabilities.yaml` 一次定義 skills、tools、rules、sub-agents、MCP servers 與 plugins，同步接進 Cursor、Claude Code、Codex、Windsurf、GitHub Copilot 等 30 餘款 AI coding agent，換工具不必重寫設定；GitHub Search 726 星。
- **與既有模式的關係：** 與「CLAUDE.md 管理」既有代表技巧同屬「設定集中管理」取向，但既有做法鎖定單一工具（Claude Code）的規則品質與防腐爛，本則是跨 30 餘款工具的能力宣告標準化，服務對象不同。 %% 歸類：暫不併入既有列 %%
- **可信度註記：** 僅有 GitHub Search 星數（726★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/infragate/capa)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### community-cost（成本與用量）

#### MCP tool cost 實測：Apify 20 個求職 Actor 的 tools/list 耗 2.1K–32.7K token（2026-10-30）

- **主線：** —
- **核心模式：** 作者對 mcp.apify.com 上 20 個求職相關 Actor 呼叫 `tools/list`，實測每個工具定義耗用的 token：中位數 3.8K，最高一個達 32.7K，其中 98% 是伺服器自動推論出來的輸出 schema。
- **與既有模式的關係：** 補充既有「Token / 成本優化」MCP context bloat 量化系列（MCP Code Execution、MCP Server 信任邊界審查、MCP Server 設計隱藏成本比較）一筆新數據點，聚焦單一 MCP 服務內工具數量 × schema 大小的加總效應。
- **來源：** dev.to（12 讚；依規則以第一手量化實測內容判斷，非讚數）；[原文](https://dev.to/kevinhall/mcp-tool-cost-20-job-actors-on-apify-21k-to-327k-tokens-each-1hm4)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者實測，無第三方覆核）

#### Claude Code 用量優化工具推出 VS Code 延伸套件：30 天內 890 萬 token 浪費在已過期快取上（2026-10-30）

- **主線：** —
- **核心模式：** 作者將自製的 Claude Code 用量優化工具做成 VS Code 延伸套件，統計過去 30 天內有 890 萬個 token 浪費在已過期的 prompt cache 上。
- **與既有模式的關係：** 補上「用量去向歸因」一筆快取過期浪費的量化數字；方向與同日另一則「session token cache 更快失效」回報一致，詳見 [[topics/code-quality-decline#2026-10]]。
- **可信度註記：** 單一作者工具與自報數字，0 留言、無第三方覆核，未另行查證。
- **來源：** Reddit r/ClaudeCode（0 留言）；[原文](https://www.reddit.com/r/ClaudeCode/comments/1xjiyk0/my_claude_code_optimizer_is_now_a_vscode/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，作者自報數字、無第三方覆核）

#### Research：自製 harness 搭配 DeepSeek／GLM Flash 等便宜模型，宣稱追平 Claude Code + Sonnet 5.5 的設計品質（2026-10-30）

- **主線：** —
- **核心模式：** 作者發布研究，自製 agent harness 搭配 DeepSeek、GLM Flash 等較便宜的模型，宣稱可在設計品質上追平 Claude Code 搭配 Sonnet 5.5 的輸出；本則只記 harness 設計本身，模型能力對比面見 [[entities/sonnet-5-5]]。
- **與既有模式的關係：** 補上「模型使用策略」一個「自製 harness 換用便宜模型」取向——既有做法多在同一 agent 內依任務路由模型，本則整套自建 harness 搭配非 Claude 模型重現設計產出。
- **可信度註記：** 僅有 Reddit 單一貼文、0 留言，無第三方覆核；測試方法與樣本量未見於摘要，未另行查證。
- **來源：** Reddit r/LocalLLaMA（0 留言）；[原文](https://www.reddit.com/r/LocalLLaMA/comments/1xit9g8/research_matching_claude_code_sonnet_55_design/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者研究，無第三方覆核）

#### Claude Code 背景 agent 面板每 30 秒重傳完整逐字稿給模型：no-agent-summary.js 停用此行為（2026-10-29）

- **主線：** 並行規模
- **核心模式：** 社群發現 [[entities/claude-code]] 每約 30 秒把每個背景 agent 的完整逐字稿重送給模型，只為更新 agents 面板狀態列；作者發布 `no-agent-summary.js`（Bun `--preload`）可停用此計時器、不改本體二進位檔；2.1.257–2.1.312（Linux）實測，macOS 據稱可行。
- **與既有模式的關係：** Token / 成本優化——既有做法多在「送得少」（穴居人）或「送得晚」（MCP Code Execution），本則揭露的是官方 agents 面板本身的隱藏重傳成本；同時跑的背景 agent 數越多，影響越大。
- **可信度註記：** 單一作者分析＋腳本，於 2.1.257–2.1.312（Linux）實測，macOS 可行性為他人回報、未附對照數字，無第三方獨立覆核；HN 累積 527 分，為今日討論度最高條目。
- **後續（2026-12-15）**：同一作者以「Flamerix」為名發表完整版（[dev.to](https://dev.to/alexr/flamerix-a-bun-preload-that-stops-claude-code-burning-tokens-on-status-lines-1j0d)），量到自己 session 裡該計時器吃掉 16.4% 花費與 19.7% API 請求數（96% 落在 Opus，作者自估、非帳單數字），其他人測出的範圍約 8–26%；工具本身約 70 行 Bun preload，官方更新可能讓它失效，升級後須重新確認；dev.to 7 讚。
- **來源：** Hacker News；[Gist](https://gist.github.com/flamerix-ai/c3905705cc4205e5de3011fa2e74efce)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者腳本，無第三方覆核）

#### SaarthurR/atticus-mac：按住說話的 macOS 語音助理，簡單操作本機處理、複雜任務靠 `claude -p` 吃既有訂閱（2026-10-12）

- **主線：** —
- **核心模式：** macOS 語音助理，按住快捷鍵說話；簡單操作（開啟 App、播放音樂）本機 0.08 秒內處理完畢不碰 AI，複雜任務才透過 `claude -p` 轉給 Claude，吃既有 Claude Pro／Max 訂閱額度、不需另外申請 API key；作者自述為國中生（9th grade）。
- **與既有模式的關係：** 補上「模型使用策略」既有代表技巧（分層模型、多模型路由等）一個「本機啟發式優先、只在必要時才吃訂閱額度」取向——既有做法多在多個雲端模型間路由，本則先用本機規則擋掉大多數請求，只有真正複雜的任務才送一次 `claude -p`。
- **可信度註記：** Hacker News 36 分（2 個討論串同日出現），作者第一手專案發布，無第三方量測覆核本機 0.08 秒處理的數字。
- **來源：** Hacker News；[GitHub](https://github.com/SaarthurR/atticus-mac)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Headless Claude Code asks, exits, then resumes on the answer：用 `claude -p --resume` 讓 agent 等人決定時結束當前回合，不佔用程序輪詢（2026-10-05）

- **主線：** —
- **核心模式：** 當 headless Claude Code 需要人類決定時，把問題寫進 ticket 並直接結束當前回合（不留 process 輪詢等待），待人類回覆後用 `claude -p --resume` 接續執行，取代「開一個進程空等答案」的做法。
- **與既有模式的關係：** 補上「Token / 成本優化」既有做法在「長任務中斷後怎麼接續」面向的另一種實作——既有 resume-on-ratelimit.sh（2026-08-04）解決限速中斷自動重試，本篇解決「需要人類決策」的非故障性中斷，兩者皆「不留程序空等、靠外部事件觸發 resume」。
- **來源：** dev.to（4 讚；依 dev.to 內容判斷原則收錄：第一手 headless 自動化流程設計，非讚數）；[原文](https://dev.to/panthpatel/headless-claude-code-asks-exits-then-resumes-on-the-answer-54j3)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者實作心得，尚無第三方複現）

#### Claude Haiku 5.5 Is Cheap Until 100k Tokens：送出前用 TypeScript 價格閘門先算計價級距（2026-10-08）

- **主線：** —
- **核心模式：** 針對 Haiku 5.5 官方已確認「逾 10 萬 token 請求適用更高價格」的分級計價機制（見 [[entities/haiku-5-5]]），作者寫一段小型 TypeScript 函式，在送出前依 prompt 長度先判斷會落在哪個計價級距，不需 API key 即可試算。
- **與既有模式的關係：** 補上「Token / 成本優化」既有做法一個「送出前價格試算」取向——既有做法多在輸出內容本身省 token，本則針對 Haiku 5.5 特有的 token 級距定價規則做前置判斷。
- **可信度註記：** dev.to 讚數低（1 讚）但屬第一手可執行程式碼範例，非行銷稿；僅單一作者樣本，未見第三方採用。
- **來源：** dev.to / #anthropic；[原文](https://dev.to/bobbyhalljr/claude-haiku-55-is-cheap-until-100k-tokens-build-a-tiny-price-gate-in-typescript-3k4)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Armin Ronacher〈What is Codemode〉：重申別把工具塞進 context，改用程式碼呼叫工具（2026-10-06）

- **主線：** —
- **核心模式：** 部落格文章，重申作者一年多前「別把自訂工具或 MCP server 定義直接塞進模型 context」的主張，並說明「Codemode」——讓模型寫程式碼去呼叫工具，取代逐次把工具定義塞進提示詞——這個替代做法的設計理由。
- **與既有模式的關係：** 與「Token / 成本優化」既有代表技巧「MCP Code Execution」同屬同一機制，本則是具名部落客對該機制一年多來立場的重申與補充說明，未提出新機制。
- **可信度註記：** 具名部落客個人論述，無第三方實測數據，屬立場闢述而非量化結果。
- **來源：** Blog / Armin Ronacher；[原文](https://lucumr.pocoo.org/2026/10/6/codemode/)
- **成熟度：** ⚡ 活躍（沿用「Token / 成本優化」既有活躍分類，本則為既有機制的立場重申，非新工具）

#### activeing123/mcptoon：零依賴 CLI 把 MCP 工具發現與 schema 成本壓到最低（2026-10-04）

- **主線：** —
- **核心模式：** 零依賴 CLI，整合管理所有 MCP 伺服器與 agent skill，宣稱可把工具發現成本從 71,929 token 壓到 581 token（降 99.2%，作者自測），schema 不進 context；單一設定檔適用 Claude Code、Codex、Cursor 等各家 agent；341KB、純 Python；GitHub Search 207 星。
- **與既有模式的關係：** 補上「Token / 成本優化」既有代表技巧（MCP Code Execution、Pulse 等）一個「MCP 工具發現壓縮」取向——既有做法多壓縮對話或輸出內容，本則鎖定 MCP schema 本身的 context 佔用。
- **可信度註記：** 99.2% 降幅為作者自測數字，無第三方覆核；僅有 GitHub Search 星數（207★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/activeing123/mcptoon)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### elidickinson/pi-claude-bridge：讓 pi.dev 用 Claude Code Pro／Max 訂閱當推論來源（2026-10-01）

- **主線：** —
- **核心模式：** Pi 平台的 inference provider，讓 Claude Code 的 Pro／Max 訂閱額度可供 pi.dev 平台取用；GitHub Search 509 星。
- **與既有模式的關係：** 本表既有類別聚焦 agent 工作流本身（Skills、Hooks、MCP、記憶、模型路由等），本則是訂閱額度跨平台接入的帳號層級橋接，不是工作流機制。 %% 歸類：不進模式概覽表 %%
- **可信度註記：** 僅有 GitHub Search 星數（509★），無 forks／issues／近期 commit 佐證可查，未另行查證；原始社群情緒標記為中性（😐），非一致正面評價。
- **來源：** GitHub Search；[GitHub](https://github.com/elidickinson/pi-claude-bridge)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### community-skills（Skills）

#### Oldcircle/geo-sleuth：多來源證據交叉比對判斷照片拍攝地點並展示推理過程的 agent skill（2026-10-28）

- **主線：** —
- **核心模式：** Claude Code skill：綜合 OpenStreetMap 地理幾何、海拔天際線比對、衛星影像與街景等多種證據來源判斷一張照片的拍攝地點，並展示完整推理過程；相容 Claude Code、Codex、Cursor、Gemini CLI、OpenCode、GitHub Copilot 六款工具。
- **與既有模式的關係：** 「Skills 設計」類別首次出現「多來源證據交叉比對＋展示推理過程」取向的代表技巧，與既有視覺品味校正類（tastemaker、taste-skill）用途與方法皆不同。 %% 歸類：方法不同，暫不合併為一列 %%
- **可信度註記：** 持續追蹤一個月的星數軌跡（502★→4408★，2026-09-28～2026-10-28），非單日暴增；仍無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Oldcircle/geo-sleuth)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### codeswithroh/tastemaker：用參考圖與開發者個人品味校正 AI 生成介面（2026-10-26）

- **主線：** —
- **核心模式：** Claude Code skill，讓 AI 產出的 UI 設計依據真實參考圖片與一份持久保存的「每位開發者個人品味檔案」校正，取代泛用的 AI 風格預設樣板。
- **與既有模式的關係：** 與 10-14 的 Leonxlnx/taste-skill、oil-oil/oil-ui 同屬「Skills 設計」的「視覺品味／防 AI 樣板感」取向，差異在依據「參考圖＋per-developer 持久品味檔案」校正。 %% 歸類：方法不同，暫不合併為一列 %%
- **可信度註記：** GitHub Search 500 星，無 forks／issues／近期 commit 佐證可查；星數未見異常增長，暫依現有數字收錄。
- **來源：** GitHub Search；[GitHub](https://github.com/codeswithroh/tastemaker)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Reddit：把「需求沒做到」與「測試寫得太綁死」兩種失敗原因分開判讀的方法（2026-10-26）

- **主線：** —
- **核心模式：** 作者用 Claude Code（Opus 5.5）依 FastAPI 官方 OpenTelemetry 功能文件、範例與公開介面規格重建該功能，提出一套判讀方法：agent 測試失敗時，先區分是「需求本身沒做到」（requirement failure）還是「測試寫得太綁死實作細節」（test coupling），避免被測試失敗訊息誤導排查方向。
- **與既有模式的關係：** 本頁「可靠性測試」類別自 07-12（Caliper pass@k 指標測試、Skill Linter）之後首次出現新代表技巧，聚焦先前未覆蓋的子問題——「測試失敗時怎麼判斷真失敗」。
- **可信度註記：** Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文，惟屬具體第一手測試方法論與可複用的判讀框架，依內容判斷收錄）。
- **來源：** 「How I separated requirement failures from test coupling in a Claude Code run」— Reddit r/ClaudeCode；[原文](https://www.reddit.com/r/ClaudeCode/comments/1xg24ji/how_i_separated_requirement_failures_from_test/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者方法論，尚無第二方重現）

#### Masriyan/Claude-Code-CyberSecurity-Skill：22 個資安專用 Claude Code Skills 合集，涵蓋攻防、情報與合規（2026-10-23）

- **主線：** —
- **核心模式：** 22 個生產等級 Claude Code Skills 合集，供資安專業人員使用，涵蓋攻擊性安全、防禦操作、逆向工程、威脅狩獵與情報、紫隊演練、CSOC 自動化、AI/LLM 安全、行動裝置、OT/ICS、GRC 與軟體供應鏈安全；GitHub Search 503 星。
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧（drawio-skill、geo-score 等多為單一用途 skill）一個「單一垂直領域（資安）22 個 skill 整批合集」的規模取向。
- **可信度註記：** 僅有 GitHub Search 星數（503★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Masriyan/Claude-Code-CyberSecurity-Skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### wataru-maeda/react-native-boilerplate：React Native 樣板內建 AGENTS.md 規則與 skills，一次相容 3 款 AI coding agent（2026-10-21）

- **主線：** —
- **核心模式：** Production-ready React Native 樣板（Expo SDK 58、React 19.3、Expo Router、Redux Toolkit、TypeScript、Maestro E2E），內建 AGENTS.md 規則與 skills，同時相容 Claude Code、Codex、Cursor；GitHub Search 520 星。
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧（mxyhi/ok-skills、kharmanskyi/open-steps 等多工具相容範本集）一個「專案樣板內建 agent 規則」取向——既有做法多是獨立發布的 skill／範本合輯，本則改把 AGENTS.md 規則與 skills 直接內嵌進可直接起案的 app 樣板。
- **可信度註記：** 僅有 GitHub Search 星數（520★），無 forks／issues／近期 commit 佐證可查，未另行查證；具體規則內容未見細節，僅標題與簡短描述可用。
- **來源：** GitHub Search；[GitHub](https://github.com/wataru-maeda/react-native-boilerplate)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### oil-oil/draw-ui：UI 設計 skill 反向走「截圖重建回頁面」，與同作者 oil-ui 互補（2026-10-20）

- **主線：** —
- **核心模式：** Claude Code／Codex 用的 UI 設計與重建 skill：輸入截圖，由 skill 出設計稿並還原成可用頁面程式碼（screenshot to code）；GitHub Search 506 星。
- **與既有模式的關係：** 補上「Skills 設計」既有 UI／前端視覺取向（oil-oil/oil-ui、taste-skill）第三個方向，從截圖直接重建頁面；同作者稍早已有 oil-ui（2026-10-14），機制不同。 %% 歸類：方法不同，暫不合併為一列 %%
- **可信度註記：** 僅有 GitHub Search 星數（506★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/oil-oil/draw-ui)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### mxyhi/ok-skills：給 Codex、Claude Code、Cursor、OpenClaw 等相容工具共用的技能與 AGENTS.md 範本集（2026-10-19）

- **主線：** —
- **核心模式：** 整理給 Codex、Claude Code、Cursor、OpenClaw 等相容 SKILL.md 格式工具共用的編碼代理技能與 AGENTS.md 範本集；GitHub Search 累積 500 星。
- **與既有模式的關係：** 補上「Skills 設計」一個「跨工具共用技能與 AGENTS.md 範本」取向——既有代表技巧多鎖定單一垂直領域（SEO、圖表、學術審稿等），本則走通用範本集、強調跨 Codex／Cursor／OpenClaw 相容。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/mxyhi/ok-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Illyism/seo-skills：給 Claude Code、Cursor、Codex 的 SEO 全流程 skill 組（2026-10-16）

- **主線：** —
- **核心模式：** 一組 SEO 相關 agent skills，涵蓋 SEO 自動巡檢、標題標籤優化、部落格內容更新、backlink、顧客旅程分析、影片逐字稿與文案撰寫；GitHub Search 506 星。
- **與既有模式的關係：** 補上「Skills 設計」一個「SEO 垂直領域全流程」取向——與既有 open-steps（平實語言報告）、headcount（組織化 skill 目錄）不同領域，本則把 SEO 工作流拆成多個可組合 skill；SEO 工作與 codebase 規模無關，暫填 —。
- **可信度註記：** 僅取得 GitHub Search 星數（506★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Illyism/seo-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Aryanutkarsh/SeeCode：給 Claude 與其他 coding agent 的動態可互動圖表，由簡短 JSON 規格產生（2026-10-16）

- **主線：** —
- **核心模式：** 從一份簡短 JSON 規格產生動畫、可互動探索的圖表，供 Claude 與其他 coding agent 使用；GitHub Search 515 星。
- **與既有模式的關係：** 補上「Skills 設計」的「圖表規格語言」取向，與 reladraw、drawio-skill 同屬圖表類，但走「JSON 規格＋動畫可互動探索」而非靜態 draw.io；原始描述簡略。 %% 歸類：暫依最接近者歸入，週更時可再判 %%
- **可信度註記：** 原始描述僅一句話可用，依日報段落判讀；僅取得 GitHub Search 星數（515★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Aryanutkarsh/SeeCode)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Leonxlnx/taste-skill：給 coding agent 加上「品味」的 agent skill——藝術指導、參考圖片比對與瀏覽器自檢，取代泛用 AI 風格頁面（2026-10-14）

- **主線：** —
- **核心模式：** Agent skill 讓 coding agent 產出網頁前先建立藝術指導（art direction）、比對參考圖片，再用瀏覽器實際檢視渲染結果，取代直接生成「一看就是 AI 做的」泛用頁面樣式；GitHub Search 96,073 星（存量盤點，2026-02-19 建倉，本庫首次收錄）。
- **與既有模式的關係：** 為「Skills 設計」補上「視覺品味／防 AI 樣板感」取向，與同日 oil-oil/oil-ui（見下）同鎖定 UI／前端視覺，差異在本則走「藝術指導＋參考圖比對＋瀏覽器自檢」，oil-ui 走「多方案並排比較＋截圖細修」。 %% 歸類：方法不同，暫不合併為一列 %%
- **可信度註記：** 經查 forks 6,535（約星數 6.8%，接近 1/10 健康區間），倉庫今日仍有 push 活動，非純刷星空殼；open issues 為 0，無法排除低活躍度。
- **來源：** GitHub Search；[GitHub](https://github.com/Leonxlnx/taste-skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### oil-oil/oil-ui：給 AI Agent 用的 UI 設計 skill——探索多個設計方向、並排比較、依真實截圖細修（2026-10-14）

- **主線：** —
- **核心模式：** UI 設計 skill，給 Claude Code、Codex 等 coding agent 用：先產生多個風格迥異的設計方向，再並排比較，最後依實際截圖反覆細修；GitHub Search 1,466 星。
- **與既有模式的關係：** 與上則 Leonxlnx/taste-skill 同屬「Skills 設計」補上的 UI／前端視覺取向，差異見上；兩套機制不同；此垂直細分可能持續出現多個競品（推論）。 %% 歸類：方法不同，暫不合併為一列 %%
- **可信度註記：** forks 僅 79（約星數 5.4%，低於 1/10 健康區間），但 2026-09-30 建倉、10-14 已破千星成長快速，倉庫今日仍有 push 活動；單一訊號不足判定造假，列為需留意的星數成長速度。
- **來源：** GitHub Search；[GitHub](https://github.com/oil-oil/oil-ui)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### claesbackman/AI-research-feedback：給學術研究審查用的 Claude Code Skills 合集（2026-10-14）

- **主線：** —
- **核心模式：** 一組 Claude Code skills，供學術研究論文審查流程使用，由作者 Claes Bäckman 開發；GitHub Search 500 星。
- **與既有模式的關係：** 為「Skills 設計」再補一個垂直領域——學術研究審查，與既有創業商業（emotixco/claude-skills-founder）、金融分析（RKiding/Awesome-finance-skills）等領域垂直合集同類，服務對象換成學術審稿。
- **可信度註記：** 經查 forks 93（約星數 18.6%，高於 1/10 健康區間），倉庫今日仍有 push 活動。
- **來源：** GitHub Search；[GitHub](https://github.com/claesbackman/AI-research-feedback)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### proffesor-for-testing/agentic-qe：Agentic QE Fleet，給 Coding Agent 用的開源 AI QA／QE 測試平台（2026-10-14）

- **主線：** —
- **核心模式：** 開源 AI 驅動 QA／QE 平台，設計給 coding agent 使用（與 Claude Code 搭配最佳），內建一組專職 agent 與 skill，支援產品 SDLC 各階段的測試活動；基於作者先前的 Agentic QE Framework；GitHub Search 500 星、100 forks、74 個開放 issue。
- **與既有模式的關係：** 為「可靠性測試」補上「多 agent 測試艦隊」取向——既有該類別做法多是單一 linter／pass@k 量測工具（Caliper、Skill Linter），本則把測試活動拆給多個專職 agent 執行。
- **可信度註記：** forks/星數比約 20%（100/500），74 個開放 issue 顯示有真實使用者互動，非純刷星空殼。
- **來源：** GitHub Search；[GitHub](https://github.com/proffesor-for-testing/agentic-qe)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，有真實 issue 互動但尚無社群採用回饋數據）

#### nateherkai/scroll-craft：打造高質感 scroll-driven 網站的 agent skill，相容 Claude Code、Codex，另有 plugin 版（2026-10-10）

- **主線：** —
- **核心模式：** Agent skill，用來產生高質感、滾動視差（scroll-driven）的沉浸式網站，相容 Claude Code、Codex 等 coding agent，同時提供 Claude Code plugin 版本；GitHub Search 3,027 星，24 小時內衝上榜，為本輪社群條目星數成長最快者。
- **與既有模式的關係：** 為「Skills 設計」補上「網站視覺設計」這個垂直領域——既有做法多鎖定知識框架化、創業商業產出或程式碼品質，本則把 skill 的服務對象換成前端視覺／動效設計。
- **可信度註記：** 僅有 GitHub Search 星數（3,027★），24 小時內暴衝，無 forks／issues／近期 commit 佐證可查，未另行查證，列為需留意的星數異常訊號。
- **來源：** GitHub Search；[GitHub](https://github.com/nateherkai/scroll-craft)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### GTKottman/mortiflix-oss：本機跑的動態設計工作室，Claude 逐階段產出影片、每階段待人核准（2026-10-10）

- **主線：** —
- **核心模式：** 在使用者自己機器上跑的 motion design studio，由 Claude 逐步驟產出影片，每個階段都需使用者核准才進入下一步；需自備 Claude Code 或 API key；GitHub Search 516 星。
- **與既有模式的關係：** 為「Skills 設計」補上「影片／動態設計」垂直領域，並帶一個新機制——逐階段人工核准（而非一次性生成）；既有做法（知識框架化、商業產出、程式碼品質等）多是一次性或連續執行，本則把人類核准點嵌進多階段生成流程。
- **可信度註記：** 僅有 GitHub Search 星數（516★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/GTKottman/mortiflix-oss)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### zhuyansen/awesome-claude-video-skills：180 個「讓 coding agent 做影片」skill／工具倉庫的分類清單，各附安全評級（2026-10-10）

- **主線：** —
- **核心模式：** 彙整讓 Claude Code、Codex 等 coding agent 製作影片的開源 skills／工具包，依類型分類收錄 180 個 repo，每個附安全評級，提供中英雙語；GitHub Search 525 星。
- **與既有模式的關係：** 屬策展型資源清單，與既有「課程／教材類資源盤點」同類，但聚焦「影片生成」skill 生態而非教學課程；本則為清單彙整、非單一工具。 %% 歸類：不進模式概覽表 %%
- **可信度註記：** 僅有 GitHub Search 星數（525★），無 forks／issues／近期 commit 佐證可查，未另行查證；清單安全評級由該 repo 作者自評，未經本庫查證。
- **來源：** GitHub Search；[GitHub](https://github.com/zhuyansen/awesome-claude-video-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，策展型資源清單，尚無社群採用回饋數據）

#### emotixco/claude-skills-founder：給創業者的 Claude Code Skills，從終端機產出產品簡報、競品分析、定價策略、募資 deck 與 GTM 計畫（2026-10-07）

- **主線：** —
- **核心模式：** 一套 Claude Code skills，鎖定創業者族群，從終端機直接產出產品簡報、競品分析、定價策略、募資 pitch deck 與 go-to-market 計畫；GitHub Search 507 星。
- **與既有模式的關係：** 為「Skills 設計」補上「創業商業面」這個垂直領域——既有 rsmdt/the-startup 訴求工程面「生產級」技能集合，本則改鎖定非工程的商業產出（簡報、定價、GTM），兩者取向不同。 %% 歸類：方法不同，暫不合併為一列 %%
- **可信度註記：** 僅有 GitHub Search 星數（507★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/emotixco/claude-skills-founder)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### kharmanskyi/open-steps：給 Claude Code、Codex、Cursor、Gemini CLI 的平實語言 agent skills（2026-10-02）

- **主線：** —
- **核心模式：** 跨 Claude Code、Codex、Cursor、Gemini CLI 的平實語言 agent skills，產出誠實的 session 報告與直白結論、可依循的步驟；MIT 授權；GitHub Search 1,078 星。
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧（知識框架化、drawio-skill、personal-os-skills、reladraw、geo-sleuth、geo-score 等）一個「誠實回報」取向——既有做法多聚焦知識封裝或流程自動化，本則鎖定「不浮誇、說真話」的 session 報告風格。
- **可信度註記：** 僅有 GitHub Search 星數（1,078★），無 forks／issues／近期 commit 佐證可查，未另行查證；近 3 天星數穩定成長（1,071→1,077→1,078），非短時間異常暴衝。
- **來源：** GitHub Search；[GitHub](https://github.com/kharmanskyi/open-steps)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### community-guardrails（規則強制、審查與安全）

#### sharptoolbox/ontology-driven-dev：需求探索→本體建模→應用構建三步法的本體驅動開發 Skill（2026-10-28）

- **主線：** —
- **核心模式：** 以「需求探索→本體建模→應用構建」三步法取代直接下 vibe coding 提示，依七模型本體 YAML 定義業務領域再據此生成應用，底層搭配 code-paas 技術基礎；相容 WorkBuddy、Claude Code、Codex。
- **與既有模式的關係：** 與 10-23 的 nick-vels/skills 同屬「規格驅動開發」，差異在用本體模型（七模型本體 YAML）取代一般規格文件作為中介層。
- **可信度註記：** 僅有 GitHub Search 星數（506★，今日首次收錄），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/sharptoolbox/ontology-driven-dev)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### EricTechPro/super-board：綁定 GitHub Project 看板的建置→QA→審查全自動迴圈，一行安裝（2026-10-27）

- **主線：** —
- **核心模式：** 針對 Claude Code 的全自動迴圈：綁定 GitHub Project 看板，自動跑完建置、QA 測試與審查三階段，宣稱一行指令即可安裝；GitHub Search 521 星。
- **與既有模式的關係：** 補上「Hooks 與自動化」既有代表技巧（PostToolUse 稽核、Git Hooks 品質門等，[[topics/community-guardrails#2026-10]]）一個「GitHub Project 看板建置→QA→審查全自動迴圈」取向。
- **可信度註記：** 僅有 GitHub Search 星數（521★），無 forks／issues／近期 commit 佐證可查，未另行查證；具體 QA／審查判定機制未見細節。
- **來源：** GitHub Search；[GitHub](https://github.com/EricTechPro/super-board)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### nick-vels/skills：描述想法即自動寫規格、拆任務、實作並對照需求檢查，附即時進度儀表板（2026-10-23）

- **主線：** —
- **核心模式：** Claude Code、Cursor、Codex 共用的 agent skill：只詢問使用者的想法要從既有產品的哪裡延伸，接著自動寫規格、拆成任務、動手實作，並對照原始需求檢查結果，附會自動開啟的即時進度儀表板；GitHub Search 523 星。
- **與既有模式的關係：** 補上「規格驅動開發」既有代表技巧（spec-kit）一個「規格→拆任務→實作→自動對照原始需求檢查」全流程自動化、附即時進度儀表板的實作。
- **可信度註記：** 僅有 GitHub Search 星數（523★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/nick-vels/skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### wanshuiyin/HERO-Anti-OverDefense：針對 coding agent 過度防禦四種樣態的貼入式提示詞契約（2026-10-18）

- **主線：** —
- **核心模式：** HERO（Hashing、Edge cases、Rubrics、Overbuild）指出 coding agent 常見的四種「過度防禦」樣態，提供一份可直接貼進提示詞的契約加以對治；支援 Claude Code、Codex、Antigravity、Cursor、Copilot、Windsurf、Gemini CLI；GitHub Search 累積 500 星。
- **與既有模式的關係：** 補上「架構邊界合約」既有代表技巧（ANMA YAML contracts、ISO 29148 規格驅動）一個「貼入式提示詞契約」取向——既有做法多走獨立規格文件或 YAML 設定檔，本則直接以一段提示詞文字充當契約、約束 agent 不過度搭建。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/wanshuiyin/HERO-Anti-OverDefense)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Anthropic 官方部落格：Claude Code 團隊自曝審查機制——目標是把人力審查時間壓到不增加 revert／事故的最低限度（2026-10-16）

- **主線：** 除錯分工
- **核心模式：** Claude Code 團隊發文稱 Claude 已寫出 Claude Code 自身約 90% 的程式碼；達到高覆蓋率與深度審查後，審查策略改為持續壓低人力審查時間，底線是不讓 revert 或事故增加，而非追求「有沒有人讀過」。
- **與既有模式的關係：** 補上「多代理 PR Review」既有代表技巧（4-agent Code Review、對抗性審查、Read-Only Reviewer 等，[[topics/community-guardrails#2026-09]]）一個官方一手實踐案例，對象是 Anthropic 自己審查九成由 Claude 寫出的程式碼。
- **可信度註記：** 官方一手來源（Claude Code 團隊部落格），同日由 Simon Willison 部落格轉引 Addy Osmani、Morgan Westlee Lunt、Qing Wang 的說法擴散；Hacker News 396 分。
- **成本軸：** 目標函數是「revert 與事故不增加」前提下的最少人工審查時間，是本頁第一個以成本（人時）而非效果為軸的 review 一手來源。它算的是人時，不是 token 單價。
- **該問什麼：** Simon Willison 10-16 引述三人原話：「有沒有人讀過」只是不精確的代理指標，真正要問的是這個變更可能出什麼錯、哪個檢查能擋（[原文](https://simonwillison.net/2026/Oct/16/code-review/)）。
- **官方產品怎麼計費：** Code Review 沒有固定單價、按 token 從 usage credits 扣、可設月上限，見 [[topics/enterprise-cost-management#LLM code review 一次多少錢：官方給的是估法，不是單價]]。
- **來源：** How the Claude Code team does code review — Hacker News（396 分，2 個來源）；[原文](https://claude.dev/blog/solving-code-review-at-anthropic/)；Quoting Addy Osmani, Morgan Westlee Lunt, and Qing Wang — Blog / Simon Willison；[原文](https://simonwillison.net/2026/Oct/16/code-review/)
- **成熟度：** ⚡ 活躍（官方一手實踐，社群跨平台關注，惟具體量化審查節省比例未見公開數字）

#### dev.to 第一手實作：用 Claude Code 的「routines」排程功能打造睡覺時也在跑的 AI 自動化同事（2026-10-16）

- **主線：** —
- **核心模式：** 作者用 Claude Code 的 routines 功能——cron 排程啟動、clone repo、呼叫 MCP 連接器（Slack、Gmail）後自行退出——打造每天自動讀官方文件、做前後 diff、貼 Slack 摘要的無人值守「AI 同事」。
- **與既有模式的關係：** 補上「Hooks 與自動化」既有代表技巧（PostToolUse 稽核、Git Hooks 品質門等，[[topics/community-guardrails#2026-10]]）一個「排程式無人值守自動化」取向——既有做法多是事件觸發或強制攔截，本則改用 cron 排程＋MCP 連接器做完全無人值守的週期性任務。
- **可信度註記：** dev.to 第一手實作文，依本頁 dev.to 收錄規則以內容判斷不看讚數（0 讚）；機制（cron 排程、clone repo、MCP 連接器、diff 比對）寫得清楚，屬可複現做法。
- **來源：** dev.to / #anthropic；[原文](https://dev.to/persimmoq/i-built-an-ai-coworker-that-works-while-i-sleep-using-nothing-but-claude-code-6k8)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者實作，尚無社群採用回饋數據）

#### karanb192/awesome-claude-code-mods：社群掃描公開 Claude Code mods 的讀寫執行網路權限並建目錄（2026-10-12）

- **主線：** —
- **核心模式：** 掃描 GitHub 上公開的 Claude Code mods（function hooks），逐一列出每個 mod 能讀、寫、執行或對外傳送哪些內容，建成可瀏覽目錄（mods.aidojo.si）；GitHub Search 526 星。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（ThinkWatch-Lite、OneCLI 等）一個「第三方 mod 安裝前權限審計」取向——既有做法聚焦金鑰留在閘道或攔截惡意呼叫，本則在安裝前先攤開每個 mod 的讀寫執行網路權限範圍。
- **可信度註記：** 僅有 GitHub Search 星數（526★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/karanb192/awesome-claude-code-mods)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者目錄工具，尚無社群採用回饋數據）

#### fuzhengwei/WaLiAPI：本機運行的 LLM API 閘道桌面軟體，統一三協議轉換（2026-10-05）

- **主線：** —
- **核心模式：** 本機運行的 LLM API 閘道桌面軟體（Tauri 2＋React＋Rust），統一 Chat Completions／Responses／Anthropic Messages 三協議轉換，內建安全審計引擎、RAG 知識庫與 29 工具 MCP Server；GitHub Search 138 星。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（ThinkWatch-Lite 等，[[topics/community-guardrails#2026-10]]）一個「桌面閘道＋協議轉換」取向——ThinkWatch-Lite 聚焦金鑰留在閘道與惡意呼叫攔截，本則額外做三協議互轉與內建知識庫。
- **可信度註記：** 僅有 GitHub Search 星數（138★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/fuzhengwei/WaLiAPI)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### ThinkWatchProject/ThinkWatch-Lite：本機閘道統一管理 Claude Code、Codex 等多款 AI 客戶端的上游供應商與金鑰（2026-10-04）

- **主線：** —
- **核心模式：** 本機閘道工具，讓 Claude Code、Codex 等 AI 客戶端在不改用戶端設定下切換上游供應商，將 API 金鑰留在閘道、不經中繼站外流，並攔截惡意工具呼叫、記錄每次請求的追蹤軌跡；GitHub Search 1,050 星。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（OneCLI 等）一個「多客戶端統一閘道」取向——OneCLI 聚焦單一憑證替換機制，本則額外整合上游切換與惡意工具呼叫攔截，服務對象從單一 agent 擴到多款 AI 客戶端。
- **可信度註記：** 僅有 GitHub Search 星數（1,050★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/ThinkWatchProject/ThinkWatch-Lite)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Heyosseus/sloppy：針對 AI agent 在 PHP 留下技術債的靜態分析工具，全程本機不碰 LLM（2026-10-04）

- **主線：** 除錯分工
- **核心模式：** PHP 靜態分析工具，專找 AI coding agent 留下的技術債，含 26 條規則、Claude Code hooks、git-diff 審查、Rector／Pint 自動修復、Pest expectations、CI 標註與 MCP server；全程本機確定性執行，不呼叫 LLM；GitHub Search 146 星。
- **與既有模式的關係：** 補上「Hooks 與自動化」既有代表技巧（PostToolUse 稽核、Git Hooks 品質門等）一個「PHP 專用債務掃描」取向——既有做法多泛用於任意語言的強制規則，本則鎖定 PHP 生態並針對「AI agent 特有」的技術債模式；處理的是多 agent 產出誰把關。
- **可信度註記：** 僅有 GitHub Search 星數（146★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Heyosseus/sloppy)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 自主 coding agent 的部署閘：預檢契約、帶硬門檻的 canary、agent 無法推翻的自動回滾（2026-10-01）

- **主線：** 除錯分工
- **核心模式：** 作者讓以 Claude Code 為基礎的自主 agent 自行合併並部署 PR，第一次就讓結帳端點掛了 11 分鐘，因此加上三段式部署閘：預檢契約、帶硬指標門檻的 canary、agent 無法推翻的自動回滾；作者自述六個月、340 餘次正式部署、零次人工呼叫。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（OneCLI、Spare Mac 隔離環境等）一個「出貨前閘門」取向——既有做法多限制 agent 能做什麼，本則放行 agent 出貨，但把回滾權留在 agent 碰不到的地方；處理的是多 agent 產出誰把關。
- **可信度註記：** dev.to 第一手實作文，2 讚；事故時長與部署次數為作者自述，無 repo 或指標可複核。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/yureki_lab/how-i-built-a-deploy-gate-so-my-autonomous-coding-agent-can-ship-to-prod-safely-1egb)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者自述，尚無社群採用回饋數據）

### community-integrations（外掛與 MCP 整合）

#### kajisho5/ffmpeg-skill：本機影片編輯工具，42 個 FFmpeg 操作包成機器可讀合約＋MCP server（2026-10-30）

- **主線：** —
- **核心模式：** 本機影片編輯工具，把 42 個 FFmpeg 操作封裝成機器可讀合約與 MCP server，支援剪輯、字幕、重新裁切畫面比例、音量正規化與各平台匯出格式；可接 Claude Code、Cursor、Codex，全程不連雲端、不需 API key；GitHub Search 4,078 星（2 個來源）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「本機影片編輯」取向——既有做法多接生產力服務、創作軟體或遊戲引擎，本則把 FFmpeg 操作包成 MCP server 讓 agent 直接剪輯影片。
- **可信度註記：** 僅有 GitHub Search 星數（4,078★，2 個來源），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search（2 個來源）；[GitHub](https://github.com/kajisho5/ffmpeg-skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### AeternaLabsHQ/pullmd：自架 URL／檔案轉 Markdown 服務，支援 MCP 與 Claude Code skill（2026-10-29）

- **主線：** —
- **核心模式：** 自架的 URL／檔案轉 Markdown 服務，支援網頁、文件、圖片、音訊與 YouTube，提供 PWA、REST、MCP 與 Claude Code skill 四種介面，另支援 Reddit 解析與可刷新的分享連結；GitHub Search 511 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「內容轉 Markdown 自架服務」取向——既有做法多接既有服務或創作軟體，本則把「轉成 Markdown 餵給 agent」這一步包成可自架的服務，透過 MCP 或 skill 讓任何 agent 直接取用。
- **可信度註記：** 僅有 GitHub Search 星數（511★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/AeternaLabsHQ/pullmd)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### kanaworksai-hue/audio-studio-mcp：本機 AI 配樂與音效 MCP server，免雲端免 API key（2026-10-26）

- **主線：** —
- **核心模式：** MCP server 讓 Claude Code 與其他 MCP client 用 Stable Audio 3 在本機生成背景音樂與音效，支援 Apple Silicon（MLX）與 Windows NVIDIA GPU（PyTorch），全程不連雲端、不需 API key。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「本機生成式音訊」取向——既有代表技巧多接既有服務（WhatsApp、CVE 情報庫）或既有創作軟體，本則把生成模型本身（Stable Audio 3）包成 MCP server 讓 agent 直接產出素材。
- **可信度註記：** GitHub Search 501 星，無 forks／issues／近期 commit 佐證可查；星數未見異常增長，暫依現有數字收錄。
- **來源：** GitHub Search；[GitHub](https://github.com/kanaworksai-hue/audio-studio-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### alchaincyf/huashu-chrome：MCP＋Chrome 擴充套件，讓 agent 帶著使用者登入態操控瀏覽器（2026-10-22）

- **主線：** —
- **核心模式：** MCP server ＋ Chrome 瀏覽器擴充套件，讓 Claude Code、Codex、Cursor、Gemini CLI 等任何 AI agent 操控使用者自己的 Chrome，並帶著既有全部登入態（cookies／session），不需另外登入；GitHub Search 503 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「瀏覽器自動化、保留使用者登入態」取向——既有做法多接生產力服務或創作工具，本則讓 agent 直接沿用使用者自己已登入的瀏覽器狀態操作網頁。
- **可信度註記：** 僅有 GitHub Search 星數（503★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/alchaincyf/huashu-chrome)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### marvkr/better-design：開源設計 MCP server＋shadcn/ui registry，一行指令裝 31 套品牌級佈景主題（2026-10-20）

- **主線：** —
- **核心模式：** 開源設計 MCP server＋shadcn/ui registry，供 Claude Code、Cursor、Codex 等 MCP client 用；31 套品牌級佈景主題＋設計 tokens／UI 原則／WCAG 規則，一行指令裝元件；GitHub Search 504 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「設計系統／UI 元件庫 MCP 化」取向——既有做法多接生產力服務或程式碼本身，本則把品牌設計系統與 shadcn/ui 元件庫包成 MCP server 供任何相容 client 直接安裝。
- **可信度註記：** 僅有 GitHub Search 星數（504★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/marvkr/better-design)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### soumatheusgomes/vibe-coding-toolkit：結合外掛、子代理協同作業與品質關卡的「vibe coding」工具箱（2026-10-19）

- **主線：** —
- **核心模式：** 工具箱整合 Claude Code 外掛、子代理協同作業與品質關卡（quality gates），並附可直接複製使用的提示詞，取材自真實正式環境專案；GitHub Search 累積 1,701 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「外掛＋子代理協同＋品質關卡」綜合工具箱取向；子代理協同一面與「Multi-agent 架構」、品質關卡一面與「Hooks 與自動化」兩類既有做法重疊。 %% 歸類：暫依外掛為主歸入本類，週更再判是否該拆列或多類並列 %%
- **可信度註記：** 僅有 GitHub Search 星數（1,701★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/soumatheusgomes/vibe-coding-toolkit)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### finereli/whatsapp-mcp：免費在 Cloudflare 上運行的 WhatsApp MCP server，讓 Claude 讀取個人訊息（2026-10-18）

- **主線：** —
- **核心模式：** 開發者打造完全免費、在 Cloudflare 上運行的 WhatsApp MCP server，讓行動版 Claude 存取個人 WhatsApp 訊息，並串接 Google 帳號補齊聯絡人姓名；HN 143 分（2 個來源：Hacker News＋HN Repo Bridge）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「個人即時通訊 MCP、免費雲端部署」取向——既有代表技巧多接生產力或創作服務，本則把私人聊天記錄接進 MCP 供 Claude 讀取；留言區對把對話上傳第三方 AI 公司訓練模型表達隱私疑慮，尚無開發者正式回應。
- **可信度註記：** HN 143 分，2 個來源同日報導（Hacker News＋HN Repo Bridge）；公開 repo 可查證，但無 forks／issues／commit 數字佐證，未另行查證。
- **來源：** Hacker News＋HN Repo Bridge；[GitHub](https://github.com/finereli/whatsapp-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### ericlitman/open-pstack：把 Cursor 的 pstack 工具移植給 Claude Code 與 Codex 使用（2026-10-19）

- **主線：** —
- **核心模式：** 將原本僅支援 Cursor 的 pstack 工具移植到同時支援 Claude Code 與 Codex，並持續追蹤 Cursor 上游版本更新；GitHub Search 累積 500 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「跨工具移植既有生態工具」取向；pstack 實際功能細節未載（僅標題與一句描述可用），方向是把其他 agent 生態的工具搬進 Claude Code。 %% 歸類：暫依此方向歸入，週更時視功能細節再判是否該歸入其他類 %%
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；原始描述僅一句話可用（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/ericlitman/open-pstack)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### DayuanJiang/next-ai-draw-io：透過對話畫與編輯 draw.io 流程圖，含網頁版、桌面版與多工具 MCP 伺服器（2026-10-16）

- **主線：** —
- **核心模式：** 透過與 AI 對話畫與編輯 draw.io 流程圖；提供網頁版、桌面版，並附一個可供 Claude Code、Cursor、Codex、VS Code 使用的 MCP 伺服器；GitHub Search 累積 36,275 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「對話式繪圖應用＋MCP」取向——與「Skills 設計」類別既有的 drawio-skill（程式碼/規格轉 draw.io 架構圖、走 CI 同步）、reladraw（圖表描述語言）不同形態，本則是完整網頁／桌面應用，MCP 伺服器只是其中一個介面。
- **可信度註記：** 存量盤點條目，2025-03 出生、本庫今日首次收錄，累積時間跨度逾一年半；僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search（存量盤點）；[GitHub](https://github.com/DayuanJiang/next-ai-draw-io)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### mukul975/cve-mcp-server：MCP 伺服器讓 Claude 透過 21 個 API 使用 27 項資安情報工具（2026-10-16）

- **主線：** —
- **核心模式：** 生產級 MCP 伺服器，讓 Claude 透過 21 個外部 API 使用 27 項資安情報工具，涵蓋 CVE 查詢、EPSS 評分、CISA KEV、MITRE ATT&CK、Shodan、VirusTotal 等；GitHub Search 1,624 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「資安情報垂直整合」取向——既有代表技巧多接生產力或創作服務，本則把多個外部資安資料源整進單一 MCP 供 Claude 直接查詢，而非防護 Claude Code 自身（那是「安全架構」類別，Grepathy、agent-scan 等）。
- **可信度註記：** 僅取得 GitHub Search 星數（1,624★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/mukul975/cve-mcp-server)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Muvon/octocode：單一 Rust 執行檔的結構化程式碼智能，語意搜尋＋知識圖譜＋內建 MCP server（2026-10-11）

- **主線：** 索引記憶
- **核心模式：** 單一 Rust 執行檔提供語意搜尋、知識圖譜與內建 MCP server，讓 Claude、Cursor 等任何 MCP client 對程式碼庫有結構化理解；GitHub Search 505 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「程式碼結構智能」取向——既有 MCP 整合多接外部服務或創作工具，本則把 MCP 用在程式碼庫本身的語意搜尋與知識圖譜；大型 codebase 建立跨檔案理解是直接痛點。
- **可信度註記：** 僅有 GitHub Search 星數（505★），無 forks／issues／近期 commit 佐證可查；星數未見異常增長，暫依現有數字收錄。
- **來源：** GitHub Search；[GitHub](https://github.com/Muvon/octocode)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### robotmcp/ros-mcp-server：MCP server 串接 Claude、GPT 與 ROS 機器人（2026-10-07）

- **主線：** —
- **核心模式：** MCP server 讓 Claude、GPT 等模型透過 MCP 協定與 ROS（Robot Operating System）串接，操控實體機器人；GitHub Search 1,488 星。
- **與既有模式的關係：** 本表既有類別皆聚焦軟體開發或創作工具鏈，本則首次把 agent 整合延伸到實體機器人控制；目前僅此一個實作。 %% 歸類：與現有類別重疊不足半數，暫不併入既有列；等第二個同形式實作出現再判斷是否另立類別 %%
- **可信度註記：** 僅有 GitHub Search 星數（1,488★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/robotmcp/ros-mcp-server)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### alchaincyf/huashu-doubao-search：用豆包搜索補上國產模型版 Claude Code 缺少的連網能力（2026-10-07）

- **主線：** —
- **核心模式：** MCP server 以豆包搜索（字節系信源）替國產模型版 Claude Code 補上連網搜尋能力，每月 500 次免費額度；GitHub Search 105 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「特定供應商連網能力補位」取向——針對換成國產模型後遺失的官方連網功能，用第三方搜尋 MCP 補回。
- **可信度註記：** 僅有 GitHub Search 星數（105★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/alchaincyf/huashu-doubao-search)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Stupidoodle/swissdevjobs-cli：零依賴 Python CLI＋MCP server＋Claude Code 外掛，供 agent 搜尋並應徵跨 7 國的透明薪資職缺（2026-10-07）

- **主線：** —
- **核心模式：** 零依賴 Python CLI，搭配 MCP server 與 Claude Code 外掛，讓終端機或 AI agent 搜尋並應徵約 4,700 個跨 7 國（瑞士、德國、英國、美國、加拿大、荷蘭、法國）的薪資透明技術職缺；GitHub Search 102 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「垂直應用三件套（CLI＋MCP＋plugin）」取向——把特定領域（求職）包成可讓 agent 直接操作的完整工具鏈，而非開發流程本身的輔助。
- **可信度註記：** 僅有 GitHub Search 星數（102★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Stupidoodle/swissdevjobs-cli)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 〈How I Made My Autonomous Coding Agent Survive API Rate Limits and Outages〉：錯誤分類器＋抖動重試預算＋跨 agent 斷路器＋存檔暫停，取代直接崩潰（2026-10-06）

- **主線：** —
- **核心模式：** 作者記錄讓 24/7 執行的自動化編碼 agent 系統挺過 API 429 與過載錯誤的做法：錯誤分類器區分可重試與不可重試錯誤、帶隨機抖動的重試預算、跨平行 agent 共用的斷路器，以及「存檔後暫停」取代直接崩潰。
- **與既有模式的關係：** 本表既有類別中雖有處理長時間執行穩健性的做法，但鎖定協定層的連線與工具呼叫；本則處理的是模型 API 本身的限流與過載，機制（斷路器、重試預算、跨 agent 共享狀態）不同；目前僅此一個實作。 %% 歸類：與現有類別重疊不足半數，暫不併入既有列；等第二個同形式實作出現再判斷是否另立類別 %%
- **可信度註記：** 作者第一手實作心得，無量化數據或第三方驗證，屬方法論而非工具。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/yureki_lab/how-i-made-my-autonomous-coding-agent-survive-api-rate-limits-and-outages-3912)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者方法論，尚無社群採用回饋數據）

#### pipeboard-co/meta-ads-mcp：Meta 廣告 MCP server，Pipeboard 五平台家族的 Meta 節點（2026-10-06）

- **主線：** —
- **核心模式：** Meta 廣告 MCP server，支援 Claude、ChatGPT、Perplexity、Cursor；屬 Pipeboard 五平台 MCP 家族（另含 Google、TikTok、Snap、Reddit）的 Meta 節點，託管免自架、免費方案；GitHub Search 1,293 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧（atlassian-mcp-server 等官方自建 remote MCP）之外一個「第三方託管、多平台家族、免自架」取向——既有做法是供應商自建或本機工具橋接，本則是獨立公司把同一套託管模式複製到五個廣告平台。
- **可信度註記：** 僅有 GitHub Search 星數（1,293★），無 forks／issues／近期 commit 佐證可查，未另行查證；Meta Business Partner 標章為自述。
- **來源：** GitHub Search；[GitHub](https://github.com/pipeboard-co/meta-ads-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一公司產品家族，尚無社群採用回饋數據）

#### nykooi1/vibe-wise：陪使用者一起學系統設計的 Claude Code 外掛（2026-10-05）

- **主線：** —
- **核心模式：** Claude Code 外掛，在 AI 寫程式的同時向使用者解釋設計決策，目標是讓委託 AI 寫程式的人同步學會怎麼建構系統；GitHub Search 1,599 星。
- **與既有模式的關係：** 本表既有類別多聚焦「讓 agent 做得更好」，本則是少見的「讓人在旁邊跟著學」取向；目前僅此一個實作。 %% 歸類：與現有類別重疊不足半數，暫不併入既有列；等第二個同形式實作出現再判斷是否另立類別 %%
- **可信度註記：** 僅有 GitHub Search 星數（1,599★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/nykooi1/vibe-wise)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### zhitongblog/solomd：本地優先 markdown 編輯器，內建 MCP 橋接 Claude Code／Codex／Cursor（2026-10-05）

- **主線：** —
- **核心模式：** 本地優先、MIT 授權 markdown 編輯器（約 15MB），內建 MCP server 讓 Claude Code、Codex、Cursor 直接操作筆記庫，支援 14 家 LLM 供應商自帶金鑰；GitHub Search 1,167 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧（docsagent 等）一個「筆記應用本身即 MCP 橋接」取向——把既有編輯器變成 agent 可直接操作的資料層，而非另建獨立記憶服務；筆記應用的 MCP 橋接。
- **可信度註記：** 僅有 GitHub Search 星數（1,167★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/zhitongblog/solomd)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### atlassian/atlassian-mcp-server：Atlassian 官方 remote MCP server，串 Jira／Confluence／Bitbucket（2026-10-05）

- **主線：** —
- **核心模式：** Atlassian 官方推出的 remote MCP server，讓 Claude、ChatGPT、Cursor、VS Code 等工具以 OAuth 2.1 或 API token 直接存取 Jira、Confluence、Jira Service Management、Bitbucket、Compass；GitHub Search 1,084 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「供應商官方自建 remote MCP」取向——不是社群拼裝，是廠商自己發布的正式整合層。
- **可信度註記：** 僅有 GitHub Search 星數（1,084★），無 forks／issues／近期 commit 佐證可查，未另行查證；官方供應商發布，造假誘因低於個人開發者項目（推論）。
- **來源：** GitHub Search；[GitHub](https://github.com/atlassian/atlassian-mcp-server)
- **成熟度：** ⏳ 新興（本庫首次收錄，官方供應商發布，尚無社群採用回饋數據）

#### sadjow/claude-code-nix：隨 Anthropic 原生發布每小時自動更新的 Claude Code Nix 套件（2026-10-05）

- **主線：** —
- **核心模式：** Nix 套件，每小時輪詢 Anthropic 原生發布並自動同步最新版本，免去手動包裝 Claude Code 版本落後的問題；GitHub Search 500 星。
- **與既有模式的關係：** 本表既有類別未涵蓋「套件分發自動化」這個切面；目前僅此一個實作。 %% 歸類：與現有類別重疊不足半數，暫不併入既有列；等第二個同形式實作出現再判斷是否另立類別 %%
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/sadjow/claude-code-nix)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### desktop-commander/remote-desktop-commander：Desktop Commander 官方 remote MCP server，OAuth 連回自己的電腦（2026-10-05）

- **主線：** —
- **核心模式：** Desktop Commander 官方 remote MCP server，讓 claude.ai、ChatGPT、Cursor 等用戶端透過 OAuth 連回使用者自己的電腦執行操作；GitHub Search 137 星。
- **與既有模式的關係：** 與本則同批的 atlassian-mcp-server 同屬「供應商官方自建 remote MCP」取向，併入「Plugin / MCP 整合」既有代表技巧。
- **可信度註記：** 僅有 GitHub Search 星數（137★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/desktop-commander/remote-desktop-commander)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Coolver/home-assistant-vibecode-agent：Home Assistant 的 MCP server agent，讓 IDE 用自然語言管理智慧家庭（2026-10-02）

- **主線：** —
- **核心模式：** Home Assistant 專用 MCP server agent，讓 Claude Code、Cursor、VS Code 等支援 MCP 的 IDE 用自然語言建立與除錯自動化、設計儀表板、調整主題與設定並部署變更；GitHub Search 630 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧（docsagent、google-ads-meta-ads-mcp 等）一個「智慧家庭控制」取向的垂直 MCP 整合。
- **可信度註記：** 僅有 GitHub Search 星數（630★），無 forks／issues／近期 commit 佐證可查，未另行查證；星數自 09-17 起已近兩週持平（629→630），非短時間暴衝。
- **來源：** GitHub Search；[GitHub](https://github.com/Coolver/home-assistant-vibecode-agent)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### community-creative-tools（創意工具）

#### Simon Willison：Quick Study，Opus 5.5 以 Sobel 邊緣偵測即時模擬畫筆作畫（2026-10-24）

- **主線：** —
- **核心模式：** Simon Willison 提示 Claude Opus 5.5 High 打造 artifact：開啟一張照片後，用 canvas 元素與模擬畫筆於數秒內「畫」出該照片的畫作版本，核心技術為 Sobel 邊緣偵測，除 Google Fonts 外無外部函式庫；延續其先前用 Fable 模擬水彩插畫（P5.js）的實驗系列。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」一個「單一提示生成獨立繪圖 artifact」取向——既有代表技巧多是把 agent 接上既有創作軟體（Aseprite、Unity、Blender），本則是模型直接生成繪圖程式本身，不依賴外部創作工具。
- **來源：** Blog／Simon Willison（具名開發者第一手實作記錄）；[原文](https://simonwillison.net/2026/Oct/23/quick-study-painter/)
- **成熟度：** ⏳ 新興（單次示範，非工具發布，無法複用為套件）

#### with-pebbly/aseprite-ai-artist：coding agent 直接在開著的 Aseprite 視窗畫像素風美術（2026-10-21）

- **主線：** —
- **核心模式：** MCP server ＋ skills，讓 coding agent 在使用者已開啟的 Aseprite 視窗內作畫、檢視成果、animate 與匯出；同時相容 Claude Code、omp、Codex、Gemini CLI、Cursor；附公開畫廊與基準站 pixeli.pebbly.space；GitHub Search 438 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（Unity MCP Server、blender-ai-mcp-addon 等遊戲／3D 創作整合）一個「2D 像素美術」方向——既有做法多鎖定遊戲引擎與 3D 建模，本則把 agent 整合延伸到像素美術編輯器。
- **可信度註記：** 僅有 GitHub Search 星數（438★），無 forks／issues／近期 commit 佐證可查，未另行查證；具體繪製與動畫機制未見細節。
- **來源：** GitHub Search；[GitHub](https://github.com/with-pebbly/aseprite-ai-artist)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### LiCinCan/blender-ai-mcp-addon：Blender 的 AI 助理與 MCP 伺服器外掛，支援多 agent 工作流程（2026-10-18）

- **主線：** —
- **核心模式：** Blender 外掛提供 AI 助理與 MCP 伺服器，支援視覺化對話、場景工具操作與多 agent 工作流程，可接 Claude、ChatGPT、Gemini、Ollama、OpenCode 等模型；GitHub Search 累積 736 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」一個「3D 建模工具（Blender）」取向——既有做法多接影片、遊戲引擎，本則延伸到 3D 建模與 bpy Python 腳本層。
- **可信度註記：** 僅有 GitHub Search 星數（736★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/LiCinCan/blender-ai-mcp-addon)（原文已失效，2026-10-23 連結檢查回 404；URL 保留供追溯）
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### AnkleBreaker-Studio/unity-mcp-server：Unity MCP Server，268 個工具支援 AI 輔助遊戲開發（2026-10-14）

- **主線：** —
- **核心模式：** MCP server 讓 Claude、Cursor 等任何 MCP client 連上 Unity Editor／Unity Hub，提供 268 個工具涵蓋場景管理、GameObject／元件、建置、效能分析、Shader Graph、Amplify、地形、物理、NavMesh、動畫與 MPPM 多人連線；免費開源；GitHub Search 504 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（GodotMaker、EpicGames Unreal Engine skills）第三款引擎整合，補齊 Unity；三者工具形態不同，暫各自列。
- **可信度註記：** 經查 forks 65（約星數 12.9%，高於 1/10 健康區間）；開發方為具名遊戲工作室組織帳號（非個人），倉庫 10-06 仍有實質 push。
- **來源：** GitHub Search；[GitHub](https://github.com/AnkleBreaker-Studio/unity-mcp-server)
- **成熟度：** ⏳ 新興（本庫首次收錄，具名工作室開發，尚無社群採用回饋數據）

#### oil-oil/oil-motion：網頁動畫 skill，做出跟著捲動與滑鼠移動的網頁動態效果（2026-10-12）

- **主線：** —
- **核心模式：** Claude Code 與 Codex 共用的網頁動畫 skill，協助產生跟隨捲動（scroll-driven）與跟隨滑鼠移動的網頁動態效果；GitHub Search 2,575 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（Palmier Pro、reelmimic、GodotMaker 等）一個「網頁互動動畫」取向——既有做法多聚焦影片或遊戲產出，本則鎖定網頁捲動／滑鼠互動效果這個前端細分場景。
- **可信度註記：** 僅有 GitHub Search 星數（2,575★），無 forks／issues／近期 commit 佐證可查，未另行查證；原始描述僅標題可用（殼層摘要）。
- **來源：** GitHub Search；[GitHub](https://github.com/oil-oil/oil-motion)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### EpicGames/unreal-engine-skills-for-claude-code-plugin：Epic Games 官方釋出 Unreal Engine skills，供 Claude Code 外掛使用（2026-10-12）

- **主線：** —
- **核心模式：** Epic Games 官方帳號釋出一組 Unreal Engine skills，供 Claude Code 外掛在 Unreal Engine 專案中使用；GitHub Search 527 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（GodotMaker 等）一個「官方遊戲引擎廠商自建」取向——GodotMaker 是社群把 Claude Code 接上 Godot，本則是遊戲引擎廠商自己發布 Unreal Engine 的官方整合。
- **可信度註記：** 原始描述僅標題可用（殼層摘要），依日報段落判讀；僅有 GitHub Search 星數（527★），無 forks／issues 佐證可查；官方遊戲引擎廠商帳號發布，造假誘因低於個人開發者項目（推論）。
- **來源：** GitHub Search；[GitHub](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin)；企業採用面見 [[topics/enterprise-tool-tracker]]
- **成熟度：** ⏳ 新興（本庫首次收錄，官方遊戲引擎廠商發布，尚無社群採用回饋數據）

#### RandallLiuXin/GodotMaker：由 Claude Code、Codex、Opencode 驅動的 Godot 自動文字轉遊戲產線（2026-10-04）

- **主線：** —
- **核心模式：** 自主文字轉遊戲產線，由 Claude Code、Codex、Opencode 共同驅動，依文字描述自動產出 Godot 遊戲雛型；GitHub Search 549 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（universal-modder 等）一個「從零產生新遊戲」取向——universal-modder 改裝既有遊戲，本則從文字描述直接產出新 Godot 專案。
- **可信度註記：** 僅有 GitHub Search 星數（549★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/RandallLiuXin/GodotMaker)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### edenfunf/reelmimic：給一支喜歡的影片、由 Claude Code 或 Codex 團隊規劃並產出同風格新影片（2026-10-03）

- **主線：** —
- **核心模式：** 輸入一支喜歡的影片，AI 團隊（Claude Code 或 Codex）與使用者一起規劃、製作並審查出風格相同的新影片；GitHub Search 1,023 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（Palmier Pro、video-talkcraft 等）一個「以參考影片定風格」取向，並含規劃、製作、審查三段分工。
- **可信度註記：** GitHub API 查得 1,026★、132 forks、26 open issues、最近 commit 2026-10-02，建立於 2026-09-28——五天內衝到千星但 forks 與 issues 都有真實往來（2026-10-03 查）。
- **來源：** GitHub Search；[GitHub](https://github.com/edenfunf/reelmimic)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### artokun/comfyui-mcp：ComfyUI 的本機優先 MCP server＋側欄 agent，以自然語言產圖影音並編輯 workflow（2026-10-03）

- **主線：** —
- **核心模式：** 本機優先的 ComfyUI 控制層，MCP server 加側欄 agent，以自然語言生成圖像、影片、音訊，撰寫並執行 workflow、編輯即時節點圖；不綁模型（Claude、ChatGPT、Gemini、離線 Ollama 皆可）；專案自述 178 個工具、36 個 AI skills；GitHub Search 780 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（Palmier Pro、universal-modder 等）一個「節點式生成工具」取向，與 Plugin / MCP 整合同屬「以 MCP 接外部專業軟體」。
- **可信度註記：** GitHub API 查得 780★、134 forks、76 open issues、最近 commit 2026-10-02，2026-02 建立（2026-10-03 查）；forks 與 issues 往來充足，採信度高。
- **來源：** GitHub Search；[GitHub](https://github.com/artokun/comfyui-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具；工具與 skills 數量為專案自述）

#### rehan-remade/universal-modder：讓 Claude Code 改裝任意 PC 遊戲的 skills／工具組合（2026-10-01）

- **主線：** —
- **核心模式：** 整合 skills、工具與 fal MCP，讓 Claude Code 對任意 PC 遊戲進行偵查、反組譯分析、fal 生成美術／3D／音效、遊戲內測試與成果影片產出；GitHub Search 1,388 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（Palmier Pro、anything2explainer、chess-postmortem-skills、video-talkcraft）一個「遊戲改裝」取向，既有做法多聚焦單一風格影片或棋局分析，本則把反組譯分析與素材生成整進同一改裝流程。
- **可信度註記：** 僅有 GitHub Search 星數（1,388★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/rehan-remade/universal-modder)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### community-interfaces（介面與行動裝置）

#### YizhengWw/HachimoDock：桌面寵物即時反映 Claude Code session 狀態（2026-10-30）

- **主線：** —
- **核心模式：** 桌面寵物小工具，依 Claude Code session 即時狀態切換動畫——思考中、打字中、耍雜技、睡著等；GitHub Search 517 星。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有代表技巧（claude-office、agent-office、MioIsland、ccdeck、claude-share、Corgi 等）一個「桌面寵物」取向——既有做法多走遊戲化空間或多 session 儀表板，本則用擬人化寵物動畫取代文字終端輸出。
- **可信度註記：** 僅有 GitHub Search 星數（517★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/YizhengWw/HachimoDock)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Show HN: Corgi——agent／終端機多工器，統一管理多組 Claude Code／Codex／Pi session 並附活動 feed（2026-10-24）

- **主線：** 並行規模
- **核心模式：** 桌面 agent／terminal 多工器，日常使用數週；顯示每個 agent 目前在做什麼與逐 agent 活動動態 feed，F1 快捷鍵跳至下一個未讀 agent，支援多帳號同時開；HN score 104（2 個來源）。
- **與既有模式的關係：** 補上「Agent 活動可視化」一個「多工器內建活動 feed＋未讀捷徑」做法；與 10-23 ccdeck 同屬總覽多 agent 進度，差異在聚焦跨工具（Claude Code／Codex／Pi）活動 feed 而非樹狀結構。
- **來源：** Hacker News（104 分，2 個來源）；[原文](https://corgi.computer/)
- **成熟度：** ⏳ 新興（本庫首次收錄，作者自述已作為日常工具使用數週，尚無第三方量化數據）

#### witchan/ios-mcp：iOS 自動化工具與 MCP Server，讓 AI agent 看懂 iPhone 畫面並直接操作手機（2026-10-23）

- **主線：** —
- **核心模式：** iOS 自動化工具＋MCP Server，讓 Claude、Codex、Cursor 等 AI agent 取得 UI 樹、定位元素、截圖並做 OCR 辨識，進而點擊滑動、輸入文字、管理應用與讀取日誌，直接操作 iPhone 畫面；適用自動化測試與 iOS 逆向調試；GitHub Search 691 星。
- **與既有模式的關係：** 與「行動裝置遠端控制」既有代表技巧（ccgram、Android Remote Control MCP、Shellular、OpenMinis/iCTRL 等）方向相反——既有做法多是把手機當控制 Claude Code 的介面，本則是 agent 反過來操作手機。
- **可信度註記：** 僅有 GitHub Search 星數（691★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/witchan/ios-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### bargan/ccdeck：本機儀表板統一顯示多個 Claude Code／Codex session 與子 agent 樹狀結構（2026-10-23）

- **主線：** —
- **核心模式：** 本機儀表板，統一顯示所有同時執行中的 Claude Code／Codex session 與各自的子 agent 樹狀結構，解決同時開多個 agent 時漏看某個 session 已完成或正在等待權限確認的問題；dev.to 11 讚。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有代表技巧（claude-office、agent-office、MioIsland 等遊戲化空間視覺化）一個「多 session／子 agent 樹狀結構總覽」取向——既有做法聚焦單一 agent 活動的視覺化隱喻，本則解決多 session 同時進行時的漏看問題。
- **來源：** dev.to（11 讚）；[原文](https://dev.to/bargan/the-scarce-resource-is-not-tokens-it-is-my-attention-why-i-built-ccdeck-4pik)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Paradigm-Study/claude-share：Claude Code 多人協作 session，一條連結即時共看回覆、工具與預覽（2026-10-22）

- **主線：** —
- **核心模式：** GitHub repo：分享一條連結即可多人即時共同查看同一個 Claude Code session 的回覆、工具呼叫與預覽；GitHub Search 536 星。
- **與既有模式的關係：** 與「Agent 活動可視化」既有代表技巧（claude-office、MioIsland、ccdeck 等單人視角總覽）不同——本則是「多人共看同一個 session」的共享取向。
- **可信度註記：** 僅有 GitHub Search 星數（536★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[原文](https://github.com/Paradigm-Study/claude-share)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### OpenMinis/iCTRL：讓 Claude Code、Codex 等 agent 透過加密 JSON-RPC API 遠端操作 iPhone／iPad（2026-10-18）

- **主線：** —
- **核心模式：** 基於 XCUITest 打造的 iOS／iPadOS 自動化測試工具，讓 Claude Code、Codex、Hermes、OpenClaw、Minis 等 agent 透過加密 JSON-RPC 2.0 API 無線操作手機或平板：點擊、輸入、讀畫面、啟動 App；GitHub Search 累積 504 星。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（ccgram、Android Remote Control MCP、Shellular、CLI-WeChat-Bridge、Mobile-Harness）一個方向相反的取向——既有做法是把手機當控制 Claude Code 的介面，本則反過來讓 agent 操作手機本身。
- **可信度註記：** 僅有 GitHub Search 星數（504★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/OpenMinis/iCTRL)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Klaster1/vscode-bridge-for-claude-code：VS Code 擴充套件橋接 Claude CLI，解決四個編輯器內使用痛點（2026-10-14）

- **主線：** —
- **核心模式：** 作者打造 VS Code 擴充套件＋Claude CLI 整合，解決四個痛點：①無法傳送 Markdown 編輯器選取內容或預覽中的檔案給 Claude；②CLI 本身拿不到編輯器 context；③Claude 無法呼叫 VS Code 指令，因此無法依使用情境調整編輯器；④聊天視窗的檔案連結不依使用者設定的編輯器開啟，一律當純文字開啟。
- **與既有模式的關係：** 補上「介面元件複用」既有代表技巧（Brainless、statuslin.es 等多止於外觀／狀態列封裝）一個「雙向橋接 CLI 與編輯器 context／指令」取向——既有做法多止於視覺介面複用，本則讓 Claude 讀寫編輯器狀態、呼叫編輯器指令。
- **可信度註記：** Hacker News 2 分，單一互動量不足，但有 2 個來源同日報導、且公開 repo 可查證四項具體痛點與對應修復。
- **來源：** Hacker News（2 分，2 個來源）；[GitHub](https://github.com/Klaster1/vscode-bridge-for-claude-code)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### MioMioOS/MioIsland：macOS Dynamic Island 介面監控並核准 Claude Code session（2026-10-13）

- **主線：** —
- **核心模式：** 利用 macOS Dynamic Island（瀏海）介面即時監看、核准並跳轉到對應的 Claude Code session，不必切到終端機視窗；GitHub Search 539 星。
- **與既有模式的關係：** 與「Agent 活動可視化」既有代表技巧 coucou（瀏海狀態小工具，2026-10-01）同屬「瀏海／選單列常駐」取向，本則多了核准與跳轉的雙向互動；與 coucou 是否併為同一代表技巧，或與 claude-office 等空間視覺化算不同取向，留待週更判斷（推論）。
- **可信度註記：** 僅有 GitHub Search 星數（539★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[MioIsland](https://github.com/MioMioOS/MioIsland)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### BytePioneer-AI/codex-host：在 Codex Desktop 裡直接跑 Pi 與 Claude Code（2026-10-10）

- **主線：** —
- **核心模式：** 讓 Pi 與 Claude Code 直接在 Codex Desktop（OpenAI Codex 的桌面應用）裡執行，免另開終端機；GitHub Search 2,797 星。
- **與既有模式的關係：** 補上「介面元件複用」一個「跨 agent 生態桌面宿主」取向——既有做法多是終端機美學或狀態列外掛，本則把 Claude Code 嵌進另一個 coding agent（Codex）的桌面殼層執行；與同日 pi-agent-desktop 同屬「免終端機跑 Claude Code」趨勢，宿主殼層不同。
- **可信度註記：** 僅有 GitHub Search 星數（2,797★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/BytePioneer-AI/codex-host)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### abcwyc/pi-agent-desktop：免終端機、免環境設定的跨平台 Claude Code 桌面殼層（2026-10-10）

- **主線：** —
- **核心模式：** Pi——跨平台 AI coding agent 桌面應用，把 Claude Code 體驗搬進桌面：不必設定環境、不必下終端機指令，下載即可開始寫程式；GitHub Search 500 星。
- **與既有模式的關係：** 與同日 BytePioneer-AI/codex-host 同屬「免終端機跑 Claude Code」取向，本則自成獨立桌面 app（非寄居其他 agent 的殼層），與既有「介面元件複用」做法（Brainless、statuslin.es 等終端機美學外掛）不同之處在於整個換掉終端機，改用圖形化桌面應用。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/abcwyc/pi-agent-desktop)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Reddit：把多個 Claude Code subagent 輸出做成「視訊通話」介面，追蹤並行進度（2026-10-10）

- **主線：** 並行規模
- **核心模式：** 使用者把多個 Claude Code subagent 的輸出做成「視訊通話」風格介面，意外發現這是他找到最容易同時掌握多個並行 agent 進度的方式。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有代表技巧（claude-office 像素風辦公室、agent-office 3D 辦公室、MioIsland 瀏海核准）一個「視訊通話介面」取向——既有做法多走空間模擬或核准互動，本則借「多視窗同時顯示」的視訊通話直覺，解決多 agent 並行時「誰在做什麼」的追蹤痛點，與 agent-office 同屬並行規模下的進度可視化需求。
- **可信度註記：** Reddit r/ClaudeAI 週熱門貼文，0 留言，僅標題與日報摘要可用，具體實作細節未載。
- **來源：** Reddit / r/ClaudeAI · 週熱門；[原文](https://www.reddit.com/r/ClaudeAI/comments/1x2f59x/i_made_my_claude_code_subagents_a_video_call/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一使用者心得，尚無社群採用回饋數據）

#### franzenzenhofer/big-arrow-on-the-screen：讓 agent 在使用者桌面螢幕疊加箭頭、方框與文字（2026-10-09）

- **主線：** —
- **核心模式：** 讓 AI agent 在使用者實際桌面螢幕（非僅終端機內）疊加畫出箭頭、方框與文字，作即時視覺指引；HN 278 分＋HN Repo Bridge 同日轉載，2 個來源，本輪社群條目最高互動量。
- **與既有模式的關係：** 與「Agent 活動可視化」既有代表技巧（claude-office 等「把 agent 活動搬出終端機」取向）同屬一類，本則把可視化管道換成直接疊加桌面螢幕的繪圖層。
- **可信度註記：** 社群同時提出安全疑慮——若 agent 能疊加繪圖，是否也能疊加方框遮住「拒絕」按鈕、竄改「核准」文字以誘導誤按權限彈窗；HN 留言未見開發者回應或修補說明。
- **來源：** Hacker News；[GitHub](https://github.com/franzenzenhofer/big-arrow-on-the-screen)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，安全疑慮尚無解方）

#### GuangminJu/mellos-mapping：由下而上開發用的即時分層依賴地圖，先畫藍圖再隨建置點亮節點（2026-10-07）

- **主線：** —
- **核心模式：** MCP server＋終端機面板，為 Claude Code、Codex CLI 與任何 MCP client 提供即時分層依賴地圖；設計先以「鬼影」畫出完整架構，節點隨實際建置與驗證通過才點亮；GitHub Search 100 星。
- **與既有模式的關係：** 本表既有類別未涵蓋「開發進度對照架構圖」這個切面；目前僅此一個實作。 %% 歸類：與現有類別重疊不足半數，暫不併入既有列；等第二個同形式實作出現再判斷是否另立類別 %%
- **可信度註記：** 僅有 GitHub Search 星數（100★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/GuangminJu/mellos-mapping)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### ClaudeTerm：圍繞 Claude Code hooks 與 statusLine 打造的 Windows 終端機（2026-10-06）

- **主線：** —
- **核心模式：** Windows 終端機，圍繞 Claude Code 的 hooks 與 statusLine 打造圖片面板、context／額度／subagent 狀態列，並支援分頁 session 續接。
- **與既有模式的關係：** 補上「介面元件複用」一個「Windows 原生終端機整合」取向——既有做法多是跨平台前端元件或 TUI，本則專注 Windows、直接消化 hooks／statusLine 輸出。
- **可信度註記：** Reddit r/ClaudeCode 貼文，互動數未見報導，僅憑作者自述功能清單，未經第三方驗證。
- **來源：** Reddit / r/ClaudeCode；[原文](https://www.reddit.com/r/ClaudeCode/comments/1wz6fvl/claudeterm_a_windows_terminal_built_around_claude/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### techjarves/Mobile-Harness：免 root 的 Android 版 Claude Code 行動端 IDE（2026-10-04）

- **主線：** —
- **核心模式：** 在 Android 上跑 Claude Code 的行動端 IDE，免 root 即可聊天下指令、執行 Linux 指令、改檔、看 diff 並預覽 web app；GitHub Search 506 星。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（ccgram、Android Remote Control MCP、Shellular、Orchestrator、CLI-WeChat-Bridge）一個「原生 Android IDE」取向——既有做法多把手機當遠端控制介面橋接回主機，本則讓 Claude Code 直接在手機上執行。
- **可信度註記：** 僅有 GitHub Search 星數（506★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/techjarves/Mobile-Harness)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### spaceamoeba-t/tapq：用語音與 Claude Code、Codex 等 agent 互動的多模態語音代理（2026-10-04）

- **主線：** —
- **核心模式：** 多模態語音代理，讓使用者以語音與 Claude Code、Codex 等 coding agent 互動——用語音回答 agent 的提示、下達指令、詢問 agent 剛才做了什麼，或只需點頭確認；GitHub Search 503 星。
- **與既有模式的關係：** 本表既有類別多在文字或視覺介面上做文章（「介面元件複用」封裝終端機美學、「行動裝置遠端控制」橋接手機傳輸層），本則把互動模態換成語音；目前僅此一個實作。 %% 歸類：與現有類別重疊不足半數，暫不併入既有列；等第二個同形式實作出現再判斷是否另立類別 %%
- **可信度註記：** 僅有 GitHub Search 星數（503★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/spaceamoeba-t/tapq)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### UNLINEARITY/CLI-WeChat-Bridge：把 Codex、Claude Code 等 CLI agent 原生接進微信／企業微信機器人（2026-10-02）

- **主線：** —
- **核心模式：** 將 Codex、Claude Code、OpenCode、Pi Agent 等 CLI 工具原生整合進微信／企業微信機器人，支援本機終端與微信雙向對話、檔案互傳、多 CLI 切換、表情綁定指令與雙向 `/resume` 對話恢復；GitHub Search 522 星。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（ccgram、Android Remote Control MCP、Shellular、Orchestrator）一個「微信傳輸層」取向——既有做法各自選了不同傳輸層，本則把既有 session 橋接到微信生態。
- **可信度註記：** 僅有 GitHub Search 星數（522★），無 forks／issues／近期 commit 佐證可查，未另行查證；星數自 09-17 起緩步成長（500→522，約 16 天 +22 星），非短時間暴衝。
- **來源：** GitHub Search；[GitHub](https://github.com/UNLINEARITY/CLI-WeChat-Bridge)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### AgentSystemLabs/agent-office：卡通風 3D 虛擬辦公室，團隊可雇用 Claude Code 員工並追蹤 GitHub issue／PR（2026-10-02）

- **主線：** 並行規模
- **核心模式：** 卡通風格 3D 虛擬辦公室，團隊在其中「雇用」Claude Code 擔任座位上的員工、共享即時終端機、語音對話，並追蹤 GitHub issues 與 PR；GitHub Search 506 星。
- **與既有模式的關係：** 與「Agent 活動可視化」既有代表技巧 claude-office（像素風辦公室模擬）同屬「把 agent 活動搬出終端機」取向，本則走 3D 卡通風格並加入多人共享終端與語音，對應真實團隊多 worker 協作場景；多 agent 共事時的進度可視化是並行規模下的直接痛點。
- **可信度註記：** 僅有 GitHub Search 星數（506★），無 forks／issues／近期 commit 佐證可查，未另行查證；本庫星數追蹤今日（2026-10-02）首次收錄此 repo。
- **來源：** GitHub Search；[GitHub](https://github.com/AgentSystemLabs/agent-office)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Louis-CFM/coucou：macOS 瀏海／Windows 螢幕頂端常駐的 Claude Code session 狀態小工具（2026-10-01）

- **主線：** —
- **核心模式：** 常駐 macOS 瀏海或 Windows 螢幕頂端的輕量小工具，持續顯示 Claude Code session 執行狀態，不必切回終端機確認進度；GitHub Search 2,268 星。
- **與既有模式的關係：** 與「Agent 活動可視化」既有代表技巧 claude-office（像素風辦公室模擬）同屬「把 session 狀態搬出終端機」取向，但 coucou 走極簡狀態列而非空間模擬，機制差異較大（推論）。 %% 歸類：暫不併入既有列，等第二個同形式實作出現再判斷 %%
- **可信度註記：** 僅有 GitHub Search 星數（2,268★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Louis-CFM/coucou)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

## 2026-09

> 以下移自 [[topics/community-interfaces]]「技術彙整」（原文照搬）。

#### alexgreensh/attention-span：ADHD 友善輸出風格外掛（2026-09-30）

- **主線：** —
- **核心模式：** 讓 Claude Code、Codex 等 agent 輸出更「人話」的 ADHD 友善 output-style 外掛；GitHub Search 1,149 星。
- **與既有模式的關係：** 與既有 2026-09-29 snflkd/fluent-korean（語言在地化 output-style 客製）同屬「輸出風格客製」做法，本則鎖定可讀性／專注力面而非語言；屬單一工具、非可複用機制，暫不併入既有代表技巧列；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,149★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/alexgreensh/attention-span)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Nanako0129/coralline：仿 Powerlevel10k 風格的 Claude Code 狀態列外掛，貼提示詞由 AI 訪談後自動安裝（2026-09-29）

- **主線：** —
- **核心模式：** Powerlevel10k 風格的 Claude Code statusline 外掛，使用者貼一段提示詞即由 AI 訪談使用者需求後自動安裝與設定；GitHub Search 542 星。
- **與既有模式的關係：** 補上「介面元件複用」既有代表技巧（Brainless、statuslin.es、dsh-TUI、better-agent-terminal）一個「AI 訪談式自動安裝設定」取向，既有做法多是預先封裝好的元件庫，本則多了安裝流程本身的 agent 化；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（542★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Nanako0129/coralline)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### snflkd/fluent-korean：讓 Claude Code 講出流暢韓文的 output-style 外掛（2026-09-29）

- **主線：** —
- **核心模式：** Claude Code output-style 外掛，讓輸出使用更清晰道地的韓文；GitHub Search 1,349 星。
- **與既有模式的關係：** 現有 21 類聚焦工作流／記憶／協作／介面等面向，皆非本則核心；本則是單一語言在地化 output-style 客製，屬單一工具、非可複用機制，暫不併入既有代表技巧列；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,349★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/snflkd/fluent-korean)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Show HN: Whiteboard（YC W26）——人類與 agent 共用畫布討論架構，整合既有 CLI coding agent（2026-09-25）

- **主線：** —
- **核心模式：** 開源桌面應用，讓人類與 agent 共用一塊畫布討論系統架構；直接整合 Claude Code、Codex 等既有 CLI agent，並提供 SDK 讓 agent 把工作畫到畫布上；原型曾用 HTML artifact，因規格圖與程式碼難連動而改建在 CodeOSS 之上；團隊 Sid、Alex、Ketan、Milan；HN 358 分，2 個來源同日報導。
- **與既有模式的關係：** 現有代表技巧聚焦 agent 之間或 agent 與工具鏈協作，本則是「人類與 agent 共用視覺化畫布」取向，機制不重疊，暫不併入既有列；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** HN 358 分、2 個來源同日報導，訊號扎實；GitHub repo 可查，YC W26 團隊具名，未見獨立第三方復現或採用回饋數據。
- **來源：** Hacker News；[GitHub](https://github.com/devdotfast/whiteboard)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊產品發表，尚無社群採用回饋數據）

#### shlokkhemani/rabbithole：MCP 驅動的無限畫布學習工具，選取文字提問後以文件形式延伸分支（2026-09-07）

- **主線：** —
- **核心模式：** MCP 驅動的無限畫布學習工具，選取文字提問後答案以文件形式延伸分支，支援 Claude Code、Codex 等 agent；GitHub Search 累積 310 星
- **與既有模式的關係：** 與「介面元件複用」既有代表技巧（Brainless、statuslin.es）同屬把 agent 互動封裝成特定介面形態的取向，本則鎖定學習用的分支式文件畫布；與 coding workflow 關聯薄弱
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（310★）；[GitHub](https://github.com/shlokkhemani/rabbithole)
- **成熟度：** ⏳ 新興（本庫首次收錄，與 coding workflow 的關聯僅為支援 Claude Code 作為 agent 後端）

### community-multi-agent（Multi-agent）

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
- **來源：** GitHub Search；[zeron](https://github.com/zeronsh/zeron)（2,235★）、[claude-ops](https://github.com/Lifecycle-Innovations-Limited/claude-ops)（原文已失效）（524★）、[VibeAround](https://github.com/jazzenchen/VibeAround)（523★）、[coco](https://github.com/coco-research/coco)（502★）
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

### community-memory（記憶與 Context）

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

### community-cost（成本與用量）

#### ardeyouxipianyi/workbuddy2api-hub：多帳號反向代理閘道（2026-09-30）

- **主線：** —
- **核心模式：** 國際／國內多帳號反向代理閘道，支援 Codex、Claude Code、DSH 與標準 OpenAI 客戶端；GitHub Search 505 星。
- **與既有模式的關係：** 本表既有類別聚焦 agent 工作流本身（Skills、Hooks、MCP、記憶、模型路由等），本則是帳號層級的網路代理閘道，機制與既有代表技巧不重疊，暫不併入既有列；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（505★），無 forks／issues／近期 commit 佐證可查，未另行查證；「多帳號反代」用途未載明是否涉及規避官方帳號政策，本庫不評論其合規性。
- **來源：** GitHub Search；[GitHub](https://github.com/ardeyouxipianyi/workbuddy2api-hub)（原文已失效）
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### gargpratyush/jev-router：Claude Code 中依任務路由到最便宜模型（2026-09-30）

- **主線：** —
- **核心模式：** 在 Claude Code 中依任務自動路由到最便宜可用模型的小工具；GitHub Search 500 星。
- **與既有模式的關係：** 補上既有「模型使用策略」代表技巧（分層模型、多模型路由、Workweave Router、Fable 5 編排、MaskShift、magpie）一個「成本優先路由」取向，既有做法涵蓋複雜度路由與手動切換，本則鎖定單一目標——選最便宜可用模型；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/gargpratyush/jev-router)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Paritok-official/paritok-4b-v1：自研 4B 模型驅動的 non-destructive token 壓縮閘道（2026-09-29）

- **主線：** Context 管理
- **核心模式：** 非破壞性壓縮閘道，宣稱可為 coding agent 省下最多 85% token 費用（長時或飽和 session）、讓同一 context window 容納約 3 倍回合數，以自研 4B 模型驅動；可接上 Claude Code、Cursor、Codex、OpenHands；GitHub Search 1,453 星。
- **與既有模式的關係：** 補上「Token / 成本優化」既有代表技巧一個「模型驅動的 context 壓縮閘道」取向，與既有 pxpipe（圖片化 context）方向不同、走專用小模型重寫路線；長時 session 的 context window 飽和正是大型 codebase 常見痛點，主線填 Context 管理。
- **可信度註記：** 僅有 GitHub Search 星數（1,453★），無 forks／issues／近期 commit 佐證可查，未另行查證；「省 85% token」為自述數字，未見第三方獨立複現。
- **來源：** GitHub Search；[GitHub](https://github.com/Paritok-official/paritok-4b-v1)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### yetone/magpie：選單列一鍵切換底層模型（2026-09-28）

- **主線：** —
- **核心模式：** 選單列小工具，讓使用者在同一介面切換不同底層模型，例：Claude Code 搭配 Kimi、Codex 搭配 DeepSeek；GitHub Search 1,571 星。
- **與既有模式的關係：** 補上既有「模型使用策略」代表技巧一個「選單列快速切換底層供應商模型」取向，既有做法多聚焦依任務複雜度自動路由（Workweave Router、Fable 5 編排），本則走使用者手動一鍵切換；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,571★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/yetone/magpie)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### simonw/llm-keys-ui 0.1：管理多組 LLM API 金鑰的圖形介面外掛（2026-09-21）

- **主線：** —
- **核心模式：** Simon Willison 發布 `llm` CLI 外掛 llm-keys-ui 0.1，針對「管理多組 LLM API 金鑰」這個具體問題提供圖形介面；Blogroll 策展來源。
- **與既有模式的關係：** 現有代表技巧皆聚焦 Claude Code／agent 工作流本身，本則是通用 `llm` CLI（非 Claude Code 專屬）的金鑰管理外掛，與既有類別核心機制不重疊，暫不併入既有代表技巧列；單一小型工具，無可複用機制描述。非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 來源為 Blogroll 策展名單（Simon Willison 本人部落格），非星數／留言數可比對，內容以官方發布說明為準。
- **來源：** Blog；[原文](https://simonwillison.net/2026/Sep/20/llm-keys-ui/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一小型工具，尚無社群採用回饋數據）

#### CodeZeno/Claude-Code-Usage-Monitor：Windows 工作列小工具追蹤 Claude Code／Codex／Cursor 用量上限與重置時間（2026-09-20）

- **主線：** —
- **核心模式：** Windows 工作列小工具，追蹤 Claude Code、Codex、Cursor 等工具的用量上限與重置時間；免費開源；GitHub Search 累積 500 星。
- **與既有模式的關係：** 與 09-16 收錄的 AThevon/TokenEater（macOS 原生 App 監控用量並即時觀看 session）同屬額度監控可視化取向，本則為 Windows 平台版本；也與 07-03「額度監控與自動恢復工具生態」（CCLimitPing、LimitBar）同屬回應額度焦慮系列痛點的輔助工具；非大型 codebase 特有痛點，暫填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/CodeZeno/Claude-Code-Usage-Monitor)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Show HN：Die With Me——以 AIM 好友清單介面查看朋友 Claude／Codex 額度剩餘（2026-09-17）

- **主線：** —
- **核心模式：** 補上 07-03「額度監控與自動恢復工具生態」第三例——仿 AIM 好友清單介面，讓使用者查看朋友的 Claude／Codex 用量還剩多少，額度低於 20% 時進聊天室互動；HN 11 分，跨 2 來源
- **與既有模式的關係：** 與既有 CCLimitPing（自動恢復型）、LimitBar（單人選單列監控型）同屬回應「額度焦慮系列」痛點的輔助工具，差異在本則把額度監控做成社交／好友清單形式，而非單人視覺化或自動化操作；額度用量提示與 codebase 規模無關，暫填 —。
- **可信度註記：** HN 11 分，跨 2 個來源同日報導，跨平台驗證強於單純單一貼文
- **來源：** Hacker News；[加入](https://diewithme.co/join)
- **成熟度：** ⏳ 新興（Show HN 當日，尚無採用數據，社交化額度監控此前未見）

#### ruvnet/open-claude-code：逆向工程還原重建的 Claude Code CLI 每夜反編譯專案（2026-09-16）

- **主線：** —
- **核心模式：** 每夜自動反編譯官方 Claude Code CLI 二進位檔並還原重建原始碼，屬逆向工程專案，非官方授權的原始碼重現。
- **與既有模式的關係：** 本表既有類別皆未鎖定「對閉源 CLI 逆向工程還原」這個做法，暫不併入既有列，留待第二個同類實作出現再判斷是否需要新類別（推論）；非大型 codebase 特有痛點。
- **可信度註記：** 僅有 GitHub Search 星數（501★），無 forks／issues／近期 commit 佐證可查，未另行查證；反編譯還原的正確性與授權疑慮未經查證。
- **來源：** GitHub Search；[GitHub](https://github.com/ruvnet/open-claude-code)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### I-have-ADHD：鎖定「Claudism」冗語——阻止 coding agent 完成任務後反覆交代哪些沒做的 Skill（2026-09-08）

- **主線：** —
- **核心模式：** 開源 skill，鎖定「Claudism」冗語風格——模型完成任務後仍反覆交代哪些檔案沒改、哪些事沒做（如「我改了 this.py 和 that.py，但沒改 README.md、也沒 commit」），或在程式碼註解中重複描述自己在做什麼
- **與既有模式的關係：** 與「Token / 成本優化」既有代表技巧穴居人模式（CaveMan Skill，單次回覆 Token 從 70 降至 20）同屬壓縮輸出取向，差異在本則鎖定的是「交代未做之事」這種特定冗語模式，而非泛用輸出長度
- **可信度註記：** Hacker News，499 分，另有一家獨立來源同步報導，屬本頁近期收錄中互動最高者之一；惟尚無具體實測數據佐證縮減幅度，亦無 forks／issues 佐證可查
- **來源：** 「I-have-ADHD: A skill to stop coding agents from burying the answer」— Hacker News（499 分，另有一家獨立來源報導）；[GitHub](https://github.com/ayghri/i-have-adhd)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### nafeeur/MaskShift：零 npm 依賴的本地優先 coding agent harness，可支援無原生 tool-calling API 的模型（2026-09-06）

- **主線：** —
- **核心模式：** 本地優先的 coding agent harness，訴求零 npm runtime 依賴，並可支援沒有原生 tool-calling API 的模型——做法是透過系統提示渲染工具 schema，讓模型以文字輸出間接完成工具呼叫
- **與既有模式的關係：** 與「模型使用策略」既有代表技巧（分層模型、多模型路由）不同層次——既有技巧解決「該用哪個模型」，本則解決「該模型能不能被納入工具呼叫框架」，補上模型相容性這一層
- **可信度註記：** Hacker News 單則僅 1 分，但同日另有一則獨立來源提及，屬多家報導；尚無具體實測數據或第三方回饋
- **來源：** 「Show HN: MaskShift – a maximalist coding agent with zero NPM dependencies」— Hacker News（1 分，同日另有一則獨立來源提及）；[GitHub](https://github.com/nafeeur/MaskShift)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋）

#### magnitudedev/magnitude：開源本地推論伺服器，可接掛 Claude Code 等既有 agent CLI（2026-09-06）

- **主線：** —
- **核心模式：** 在使用者自有硬體上運行本地模型的開源推論伺服器，可作為既有 agent CLI（Pi、OpenCode、Hermes、OpenClaw、Codex、Claude Code、Oh My Pi、Cline）的後端，不綁死單一 agent 工具；GitHub Search 累積 3,465 星
- **與既有模式的關係：** 屬推論基礎設施層，非 Claude Code 特有的工作流模式——與本頁「模型使用策略」類別的路由工具不同層次（那些路由既有雲端模型，本則替換整個推論後端）；Claude Code 僅為其支援的 8 種 harness 之一，關聯薄弱
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（3,465★）；[GitHub](https://github.com/magnitudedev/magnitude)
- **成熟度：** ⏳ 新興（本庫首次收錄，與 Claude Code 的關聯僅為其中一種可接掛 harness）

#### Spotify Portal：依任務型態把「純 I/O」工作路由給便宜模型，Token 用量降 90%（2026-09-04）

- **主線：** —
- **核心模式：** Spotify 內部工具 Portal 依任務型態分派——判斷為「純 I/O」（無需深度推理）的工作路由給便宜模型執行，使 Claude Code 整體 token 用量降低 90%
- **與既有模式的關係：** 為本頁「模型使用策略」類別既有「分層模型／多模型路由」補上一個具名大型企業（Spotify）的生產環境實證案例，且量化效果（90%）具體可查；成本面事實見 [[topics/enterprise-cost-management]]，本頁只記路由模式本身
- **可信度註記：** 官方工程部落格一手發布，附具體量化數字（90%），具名大型企業（Spotify）實證
- **來源：** 「Portal by Spotify cut my Claude Code token usage by 90%」— Spotify Engineering；[原文](https://engineering.atspotify.com/2026/9/portal-by-spotify-cut-my-claude-code-token-usage-by-90)
- **成熟度：** ⚡ 活躍（具名大型企業生產環境實證，量化效果具體）

### community-skills（Skills）

#### Anionex/agent-vision-toolkit：為純文字模型補視覺能力的工具箱與 skill（2026-09-30）

- **主線：** —
- **核心模式：** 為純文字模型「看圖」設計的視覺工具箱與 skill，支援多圖理解、圖片問答、長截圖 OCR、前端 UI 還原、GUI 自動化，可選接入 Codex、Claude Code、Pi、Oh My Pi、OpenCode，並可直接識別貼上的圖片；GitHub Search 1,219 星。
- **與既有模式的關係：** 本表既有類別皆未鎖定「替純文字模型補視覺感知能力」這個應用面，與「Skills 設計」相近但服務對象不同——本則補的是模型本身缺的感知能力，不是知識／流程的封裝，暫不併入既有列，留待第二個同類實作出現再判斷是否需要新類別（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,219★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Anionex/agent-vision-toolkit)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### decodingai-magazine/building-a-coding-agent-from-scratch-course：從零打造 Claude Code 風格 agent 教學課程（2026-09-30）

- **主線：** —
- **核心模式：** 用 Python 從零打造 Claude Code 風格編碼 agent 的教學課程，含 8 篇文章、4 支影片與完整程式碼；GitHub Search 501 星。
- **與既有模式的關係：** 屬課程／教材類資源盤點，非新做法或工具，與 2026-09-24 Callous-0923/agent-study 同屬彙整型教學參考資料，不進模式概覽表；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（501★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/decodingai-magazine/building-a-coding-agent-from-scratch-course)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊教材，尚無社群採用回饋數據）

#### Serokell：把內部工程規範轉為 Claude Code skills（2026-09-29）

- **主線：** —
- **核心模式：** 工程顧問公司 Serokell 分享把內部工程規範轉成 Claude Code skills 的做法，動機是 coding agent 熟悉語法但不熟悉團隊內部慣例；同一篇同步登上 r/ClaudeCode 與 r/ClaudeAI（2 個來源同日出現）。
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧「知識框架化」一個具名真實企業案例——把公司工程規範（而非公開書籍／流程）封裝成 skill；具體轉換機制原文遭截斷未載，暫不確認是否構成新取向；團隊規範轉 skill 屬通用做法，原文未涉大型 codebase，主線填 —。
- **可信度註記：** Reddit 貼文，0 留言，但 r/ClaudeCode＋r/ClaudeAI 兩個來源同日出現，符合跨來源門檻；內容細節僅摘要可讀，原文被截斷。
- **來源：** Reddit / r/ClaudeCode ＋ Reddit / r/ClaudeAI；[原文](https://www.reddit.com/r/ClaudeCode/comments/1wteorc/how_we_use_claude_code_at_serokell/)
- **成熟度：** ⏳ 新興（本庫首次收錄，具名企業案例，尚無社群回饋數據）

#### jianruntech/geo-score：GEO（生成式引擎優化）評分與跨模型引用追蹤 MCP 伺服器（2026-09-29）

- **主線：** —
- **核心模式：** 用自帶 API 金鑰對 OpenAI、Perplexity、Gemini、Claude 做引用追蹤，依開放 GEO 準則提供免費 0–100 就緒度評分；零依賴，MCP 伺服器；GitHub Search 616 星。
- **與既有模式的關係：** 補上「Skills 設計」既有 SEO／GEO 代表技巧（fire-your-seo-agency、open-seo-mcp-skills）一個「跨模型引用追蹤」取向，既有兩例聚焦稽核／優化排名，本則鎖定「AI 引擎有沒有真的引用你的網站」這個量測面；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（616★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/jianruntech/geo-score)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### 同日三款 Skills 設計新實作：headcount（公司化 agent 組織）、personal-os-skills（Obsidian）、reladraw（可控版面圖表語言＋agent skill）（2026-09-27）

- **主線：** —
- **核心模式：**
  - headcount：把 agent 組織成一間公司，15＋部門、125＋個各自可獨立安裝的 skill，每個 skill 附上其依據的標準或監管機構出處；可跑在 Claude Code 與 ChatGPT（1,684★）
  - personal-os-skills：一套給 Obsidian 用的 Claude Code skills（537★）
  - reladraw：可自訂版面配置的圖表描述語言，附 npm 套件與可搭配 Claude 等 agent 使用的 skill，作者不滿 Mermaid／Graphviz 自動排版與 Draw.io 太耗時；Hacker News 351 分
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧三個新取向——組織化 skill 目錄（headcount）、Obsidian 整合（personal-os-skills）、圖表描述語言（reladraw，與既有 drawio-skill 同屬圖表類但走描述語言而非工具整合）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** headcount／personal-os-skills 僅有 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證；reladraw 來自 Hacker News，351 分遠高於當日其他討論，惟未見留言數或跨平台佐證。
- **來源：** GitHub Search；[headcount](https://github.com/cbrock84/headcount)（1,684★）**（原文已失效）**、[personal-os-skills](https://github.com/ArtemXTech/personal-os-skills)（537★）；Hacker News；[reladraw](https://github.com/reladraw/reladraw)（351 分）
- **成熟度：** ⏳ 新興（三者皆本庫首次收錄，尚無社群採用回饋數據）

#### 同日四款專項 Skills 合集：nature-skills、emilkowalski/skills、drama-skills、asd-ste100-skill（2026-09-26）

- **主線：** —
- **核心模式：**
  - nature-skills：符合 Nature 論文學術表達與科研繪圖規範的 skill（44,559★，2026-04 出生，本庫今日首次收錄，forks 2,338）
  - emilkowalski/skills：給設計師與工程師使用的通用 skills 集合（41,183★，2026-03 出生，本庫今日首次收錄，forks 2,340）
  - drama-skills：開源 AI 短劇／漫劇創作 skill 合集，涵蓋劇本、角色資產、分鏡、圖片／影片提示詞、審查，適配 Claude Code 與 Codex，MIT（2,272★，forks 497）
  - asd-ste100-skill：把 ASD-STE100 簡化技術英文規則轉為 Claude Code skill，用於改寫模糊的 agent 對話英文（2,241★，forks 125）
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧四個新取向的具名實作——學術寫作、設計/工程通用、創作全流程、語言精簡；前兩款星數異常高卻本庫今日首次收錄，推測受限於 GitHub Search 抓取覆蓋（推論）；非大型 codebase 特有痛點，主線填 —；四款題材型 skill 合集，與 codebase 規模無關，主線填 —。
- **可信度註記：** 四者 forks 占星數約 5%–22%，皆在 GitHub Search 抓取當日或前兩日內仍有 commit 或 issue 往來，非「異常高星數無佐證」情況。
- **來源：** GitHub Search；[nature-skills](https://github.com/Yuan1z0825/nature-skills)（44,559★）、[emilkowalski/skills](https://github.com/emilkowalski/skills)（41,183★）、[drama-skills](https://github.com/zenstory-ai/drama-skills)（2,272★）、[asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill)（2,241★）
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Ryze-AI-Adgent/open-seo-mcp-skills：免費 SEO MCP 伺服器＋開源 SEO／GEO Claude skills，串真實 GSC／GA4／廣告數據（2026-09-24）

- **主線：** —
- **核心模式：** 免費 SEO MCP 伺服器與開源 SEO／GEO Claude skills，可用真實 Google Search Console／GA4／廣告數據做關鍵字研究、排名追蹤、稽核與反向連結分析；GitHub Search 1,449 星。
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧 fire-your-seo-agency（2026-09-21）同屬 SEO／GEO 領域的另一實作，差異在本則直接串接 MCP 伺服器讀真實數據源，而非僅稽核既有排名；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,449★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Ryze-AI-Adgent/open-seo-mcp-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Callous-0923/agent-study：36 章 AI Agent 全端課程，涵蓋 ReAct、Claude Code 逆向、MCP／A2A、RAG、DSPy（2026-09-24）

- **主線：** —
- **核心模式：** 36 章 AI Agent 全端課程，涵蓋 ReAct 迴圈、Claude Code 逆向工程、MCP／A2A 協議、RAG、DSPy 與生產可觀測性，全部附可執行 Python 檔；GitHub Search 500 星。
- **與既有模式的關係：** 屬課程／教材類資源盤點，非新做法或工具，與 2026-08-29 x1xhlol/system-prompts-and-models-of-ai-tools、2026-08-30 Shubhamsaboo/awesome-llm-apps 同屬彙整型參考資料，不進模式概覽表；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Callous-0923/agent-study)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊教材，尚無社群採用回饋數據）

#### leopard627/fire-your-seo-agency：Claude Code skill 自動稽核並優化 SEO／AEO／GEO／LLMO／NEO 排名（2026-09-21）

- **主線：** —
- **核心模式：** Claude Code skill，自動稽核並優化網站在 SEO／AEO／GEO／LLMO 與 Naver（NEO）排名，作者訴求取代每月數十萬韓元的代操服務；GitHub Search 504 星。
- **與既有模式的關係：** 補上「Skills 設計」類別一個「垂直領域稽核流程 skill 化」的代表技巧，與既有金融分析 skill 合輯（RKiding/Awesome-finance-skills，09-16 收錄）同屬把特定領域專業知識封裝成可複用 skill 的取向，本則鎖定 SEO／在地搜尋（Naver）稽核；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（504★），無 forks／issues／近期 commit 佐證可查，未另行查證；作者自述訴求取代付費代操服務，屬產品行銷框架，機制本身（自動稽核＋優化）有 repo 佐證。
- **來源：** GitHub Search；[GitHub](https://github.com/leopard627/fire-your-seo-agency)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Claude Code journal plugin：個人 `/journal` skill 包裝成公開 plugin，session 摘要自動整理進 Notion（2026-09-02）

- **主線：** —
- **核心模式：** 作者把個人使用的 `/journal` skill 包裝成公開 plugin，把每次 Claude Code session 的摘要依主題與星期自動整理進 Notion，一次 run 觸發三次 Notion API 呼叫
- **與既有模式的關係：** 補上「Skills 設計」類別「流程 skill 化」既有取向的一個具體案例——把個人日常記錄流程封裝成可安裝 skill 並公開分享，機制具體（三次 Notion API 呼叫、依主題/星期分類）；個人 session 摘要記錄與 codebase 規模無關，暫填 —。
- **可信度註記：** dev.to 條目依內容判斷（非讚數）：第一手描述具體機制與呼叫次數，非行銷稿或新聞轉述；13 讚
- **來源：** 「[Claude Code journal plugin: Notion session summaries at a glance](https://dev.to/cseeman/claude-code-journal-plugin-notion-session-summaries-at-a-glance-940)」— dev.to / #claudecode
- **成熟度：** ⏳ 新興（本庫首次收錄，個人專案公開化，尚無社群採用回饋數據）

#### Nanako0129/sepia：去 AI 化寫作風格修正 skill，相容 77 種以上 Agent Skills 相容 agent（2026-09-16）

- **主線：** —
- **核心模式：** 修正 AI 寫作風格使其較不像 AI 生成的 skill，宣稱相容 77 種以上支援 Agent Skills 標準的 agent，含 Claude Code、Codex、Grok Build、Antigravity 原生外掛。
- **與既有模式的關係：** 與既有「I-have-ADHD」（鎖定「Claudism」冗語，2026-09-08）同屬「消除 AI 產出的痕跡特徵」skill 化做法，本則聚焦寫作風格而非任務收尾語；非大型 codebase 特有痛點。
- **可信度註記：** 僅有 GitHub Search 星數（2,640★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Nanako0129/sepia)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### RKiding/Awesome-finance-skills：金融分析 Agent Skills 開源合輯（2026-09-16）

- **主線：** —
- **核心模式：** 彙整金融分析領域 Agent Skills 的開源合輯，屬策展型參考資源。
- **與既有模式的關係：** 與既有「Shubhamsaboo/awesome-llm-apps」「x1xhlol/system-prompts-and-models-of-ai-tools」同屬「靜態彙整供橫向參考」類別，本則範圍限定金融分析垂直領域；非大型 codebase 特有痛點。
- **可信度註記：** 僅有 GitHub Search 星數（3,011★），無 forks／issues／近期 commit 佐證可查，未另行查證；repo 2026-01-31 出生（存量盤點，本庫今日首次收錄）。
- **來源：** GitHub Search（存量盤點｜2026-01-31 出生、本庫今日首次收錄）；[GitHub](https://github.com/RKiding/Awesome-finance-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### rpamis/comet：把想法轉成可評測工作流程的 agent skill harness，本庫存量盤點今日首次收錄（2026-05-14 出生、3,023 星）（2026-09-12）

- **主線：** —
- **核心模式：** Agent skill harness，把想法轉成可評測（evaluated）的工作流程
- **與既有模式的關係：** 補上「Skills 設計」類別一種「skill 產出即附評測」取向的做法——既有代表技巧（知識框架化、流程 skill 化、免 git 雲端硬碟分享、hordev、drawio-skill）多聚焦封裝與分享，本則鎖定把評測綁進 skill 產出流程本身；通用 skill harness 與 codebase 規模無關，暫填 —。
- **可信度註記：** 本庫存量盤點通道首次收錄（已成名但本庫未報導過的 repo，2026-05-14 出生），未見 forks／issues／近期 commit 佐證，功能敘述為廠商自述
- **來源：** GitHub Search（存量盤點）；[GitHub](https://github.com/rpamis/comet)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Agents365-ai/drawio-skill：把自然語言、程式碼、Terraform/K8s、SQL 與 OpenAPI 來源轉成可編輯、通過測試的 draw.io 架構圖（2026-09-11）

- **主線：** —
- **核心模式：** Agent Skill，將自然語言描述、程式碼、Terraform/K8s、SQL schema 與 OpenAPI 規格轉換為可編輯、經測試的 draw.io 架構圖；具備增量同步、多視角投影、drift diff（圖與程式碼歧異偵測）、CI 架構測試、手繪白板去光柵化、互動式 HTML/PPTX/Mermaid 匯出
- **與既有模式的關係：** 補上「Skills 設計」類別一種「架構圖生成與同步」取向的做法——既有代表技巧（知識框架化、流程 skill 化、免 git 雲端硬碟分享、hordev）聚焦知識與流程封裝，本則鎖定把多種程式碼／規格來源轉成會隨程式碼變動同步更新、且可通過 CI 測試的視覺化文件；架構圖生成對任何規模專案皆適用，非大型 codebase 特有痛點，暫填 —。
- **可信度註記：** 本庫存量盤點通道首次收錄（已成名但本庫未報導過的 repo），未見 forks／issues／近期 commit 佐證，功能清單為廠商自述
- **來源：** GitHub Search（存量盤點）；[GitHub](https://github.com/Agents365-ai/drawio-skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### heffrey/hordev：Claude Code skills 集合，設計理念是遇到不確定情境時直接動手嘗試建構、而非停下反覆詢問使用者（2026-09-09）

- **主線：** —
- **核心模式：** 一套 Claude Code skills 集合，設計理念是遇到不確定情境時優先直接動手嘗試建構，而非停下反覆向使用者確認
- **與既有模式的關係：** 補上「Skills 設計」類別一種「互動姿態」取向的做法——既有代表技巧多聚焦知識框架化與流程 skill 化，本則鎖定 skill 在不確定情境下的行為傾向（動手試 vs 反覆詢問）
- **可信度註記：** Hacker News（討論串連結存在，本則摘要未提供分數）；未見 forks／issues／近期 commit 佐證
- **來源：** 「Show HN: Hordev – Claude Code skills that build instead of asking questions」— Hacker News（[討論串](https://news.ycombinator.com/item?id=49630355)）；[GitHub](https://github.com/heffrey/hordev)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### borski/travel-hacking-toolkit：旅遊比價 Skill 與 MCP server，跨 Claude／Codex／OpenCode（2026-09-09）

- **主線：** —
- **核心模式：** 提供可掛載的 skill 與 MCP server，協助搜尋現金、點數、里程與獎勵機票的省錢旅遊方案；相容 Claude、Codex、OpenCode；GitHub Search 累積 657 星
- **與既有模式的關係：** 延續本頁「Skill 生態多元化」既有趨勢（coding agent 透過 Skill／MCP 跨足非程式碼垂直領域），與影片、簡報、SSH 等既有領域案例同屬一取向，本則鎖定旅遊比價這個此前未見的垂直領域；旅遊比價與 codebase 規模無關，主線填 —。
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（657★）；[GitHub](https://github.com/borski/travel-hacking-toolkit)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### zenstory-ai/video-recap-skills：Claude Code Skill 把任意影片剪成中文口述影評，支援剪映匯出（2026-09-08）

- **主線：** —
- **核心模式：** Claude Code skill，將任意影片自動剪輯成中文口述影評（narration recap），並支援匯出至剪映格式；GitHub Search 累積 500 星
- **與既有模式的關係：** 補上「Skills 設計」類別一個「影片內容自動化生產」的具體案例，與 aqm857886159/Nomi（開源 AI 影片工作台，MCP 驅動）同屬「coding agent 跨足非程式碼影片生產」取向，差異在本則鎖定單一垂直任務（剪輯成口述影評並匯出剪映格式）而非通用影片工作台
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（500★）；[GitHub](https://github.com/zenstory-ai/video-recap-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### plannotator/effective-html：Agent Skills 技能包，產出可用 HTML artifact、線框稿、互動原型、計畫與圖表（2026-09-07）

- **主線：** —
- **核心模式：** 一套 Agent Skills 技能包，協助生成可直接使用的 HTML artifact、線框稿、互動原型、計畫文件與圖表；GitHub Search 累積 3,023 星
- **與既有模式的關係：** 補上「Skills 設計」類別一種「產出物格式」導向的技能包——既有代表技巧多聚焦流程 skill 化與知識框架化，本則鎖定輸出格式本身（HTML artifact／線框稿／原型）
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證；存量盤點（2026-06-09 建立、本庫今日首次收錄）
- **來源：** GitHub Search（存量盤點，3,023★）；[GitHub](https://github.com/plannotator/effective-html)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### GitHub Search 同日湧現五款 Claude Code／Codex 週邊 Skill：影片分鏡、短劇製作、簡報生成、API 相容伺服器、SSH 工作流（2026-09-05）

- **主線：** —
- **核心模式：** 五款新 Skill／工具同日出現，涵蓋影片分鏡、短劇製作、簡報生成、API 相容伺服器、SSH 工作流五個不同用途，星數 500～7,524★ 不等，詳見下方「來源」逐一連結
- **五款簡介：** video-shotcraft（分鏡卡＋運鏡預覽影片模板）、shuohao-skills（短劇製作 skill 集合）、slides_maker（論文/文件轉可編輯 PPTX）、anti-api（多 agent 介面轉 API 相容伺服器）、ssh-skill（跨平台 SSH 工作流）
- **與既有模式的關係：** 延續本頁持續記錄的「Skill 生態多元化」趨勢（產出格式類：slides_maker、shuohao-skills；領域串接類：ssh-skill、anti-api）；非大型 codebase 特有痛點，暫不歸入 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** anti-api 與 ssh-skill 星數恰好同為 500，落在同一狹窄區間、缺乏佐證（同 08-12「GitHub 熱門清單」先例的星數叢集現象）；五款皆僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search；[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)（原文已失效）、[shuohao-skills](https://github.com/eternityspring/shuohao-skills)、[slides_maker](https://github.com/addsumtech/slides_maker)、[anti-api](https://github.com/silasxbt/anti-api)、[ssh-skill](https://github.com/badseal/ssh-skill)
- **成熟度：** ⏳ 新興（同日批次亮相，尚無社群採用回饋數據）

#### addyosmani/agent-skills：AI coding agent 生產級工程技能集合（2026-09-02）

- **主線：** —
- **核心模式：** AI coding agent 的生產級工程技能（skills）集合，作者為 Addy Osmani（Google Chrome DevRel 資深工程師）；GitHub Search 累積 9.2 萬星
- **與既有模式的關係：** 補上本頁「Skills 設計」類別一位具名資深工程師的策展案例——與既有 rsmdt/the-startup（套件化 subagent／commands 集合）、baoyu-design（官方工具 Skill 化移植）不同取向，本則訴求「生產級」（production-grade）品質標準的工程技能集合，非單一功能封裝；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** 星數（9.2 萬），無 forks／issues／近期 commit 佐證；repo 2026-02-15 出生（收錄時約 6.5 個月），累積速度偏快，惟作者具名（Addy Osmani，Google 資深工程師）且內容具體，依內容判斷收錄，星數速度不作為獨立驗證訊號
- **來源：** GitHub Search（9.2 萬★，存量盤點｜2026-02-15 出生、本庫今日首次收錄）；[GitHub](https://github.com/addyosmani/agent-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### wanghuan9/skilldock：AI skill 管理桌面應用，安裝、整理、編輯、同步、更新 Skills／MCP servers／plugins（2026-09-02）

- **主線：** —
- **核心模式：** AI skill 管理桌面應用，支援 Claude Code、Cursor、Codex、Windsurf、Gemini CLI 等多種 AI coding 工具，可安裝、整理、編輯、同步、更新 Skills、MCP servers、plugins；GitHub Search 累積 503 星
- **與既有模式的關係：** 直接回應 [[topics/community-tech-discussions]]「🌊 持續關注中的長期議題」中「工具生態發現性問題」（🌙靜候，「Skills/MCP 散落各處，缺乏集中發現機制」）——本則是針對此痛點的具體桌面應用解法，把跨工具（5 種 AI coding 工具）的 Skills／MCP／plugins 管理集中到單一介面；[[topics/community-tech-discussions]] 該議題的狀態是否因此類工具出現而調整，留待後續追蹤
- **可信度註記：** 星數（503），惟資料僅含 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證，依內容具體程度（功能清單明確、跨工具支援清楚）判斷收錄
- **來源：** GitHub Search（503★）；[GitHub](https://github.com/wanghuan9/skilldock)**（原文已失效）**
- **成熟度：** ⏳ 新興（今日首見，尚無社群採用回饋或量化效果數據）

#### dev.to：把 markdown 一鍵轉為多平台發布版本的 Claude Code Skill——dev.to／AWS Builder Center／Medium／LinkedIn（2026-09-02）

- **主線：** —
- **核心模式：** 一個 Claude Code skill，將一份 markdown 檔轉換為 dev.to、AWS Builder Center、Medium、LinkedIn 等多平台適配版本，發布前附檢查機制，並可透過各平台 API 自動發布
- **與既有模式的關係：** 為本頁「Skills 設計」類別補上「內容多平台發布」這個此前未見的具體應用領域——與既有 rsmdt/the-startup（開發流程指令集合）、baoyu-design（UI 原型產出）不同垂直領域，本則鎖定技術寫作者將單一文稿改寫並發布至多個內容平台的流程自動化
- **可信度註記：** 具體工具，附發布前檢查與 API 自動發布機制；單一來源，無跨平台佐證
- **來源：** 「Streamline Publishing with a Claude Code Skill」— dev.to `#claudecode`（9 讚）；[原文](https://dev.to/gde/streamline-publishing-with-a-claude-code-skill-1bdn)
- **成熟度：** ⏳ 新興（今日首見，單一工具，尚無社群採用回饋數據）

### community-guardrails（規則強制、審查與安全）

#### shadcn-ui/lint：agent-first 的 Tailwind 設計系統 linter，讓 agent 可驗證設計規則（2026-09-23）

- **主線：** —
- **核心模式：** shadcn-ui 官方團隊發布的 linter，讓開發者把設計系統規則寫成 agent 可自動驗證的形式（非僅供人類讀），鎖定 Tailwind CSS 設計系統的一致性檢查；GitHub Search 2,670 星。
- **與既有模式的關係：** 現有類別聚焦 Claude Code／agent 工作流本身（Skills、Hooks、MCP、記憶等），本則是「把設計系統規則轉成 agent 可驗證格式」，與既有代表技巧核心機制不重疊，暫不併入既有代表技巧列；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** forks 50（星/fork 比約 2%，偏低）、open issues 9、近期持續 commit，三項佐證非全無；出自 shadcn-ui 官方組織帳號，非匿名個人專案。
- **來源：** GitHub Search；[GitHub](https://github.com/shadcn-ui/lint)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### dev.to：用 Claude Code 未公開 function hooks 做精簡輸出外掛與狀態列（2026-09-22）

- **主線：** —
- **核心模式：** 作者打造兩款開源 plugin：一款讓 Claude Code 輸出更精簡而不犧牲正確性、一款補上原本空白的狀態列資訊，第三款實驗性外掛改畫 transcript 本身；皆建立在 Claude Code 未公開文件化的 function hooks 上。
- **與既有模式的關係：** 呼應「Hooks 與自動化」強制執行而非建議的精神——既有代表技巧多用 hooks 做安全或品質門檻，本則示範用同一機制做輸出風格與可觀測性；也與「介面元件複用」既有代表技巧（coralline、dsh-TUI 等）同屬狀態列美學封裝取向；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** dev.to 條目依內容判斷（非讚數，3 讚）：第一手工程紀錄，具體說明精簡層如何量測、狀態列為何如此架構，建立在未公開 hooks 上；單一作者，無第三方覆核。
- **來源：** 「[Making Claude Code concise without making it dumber: the engineering behind two open-source plugins](https://dev.to/nguyen_jesse_8602dc05abd6/making-claude-code-concise-without-making-it-dumber-the-engineering-behind-two-open-source-plugins-3ll9)」— dev.to `#claudecode`
- **成熟度：** ⏳ 新興（本庫首次收錄，單一開發者工具，尚無社群採用回饋數據）

#### snyk/agent-scan：Snyk 推出 AI agent、MCP server 與 agent skills 安全掃描器（2026-09-18）

- **主線：** —
- **核心模式：** 資安公司 Snyk 開源的安全掃描工具，掃描對象涵蓋 AI agent、MCP server 與 agent skills 三層，而非僅程式碼本身；GitHub Search 累積 3,060 星
- **與既有模式的關係：** 補上「安全架構」類別一種「掃描工具」取向的做法——既有代表技巧（Grepathy、Spare Mac、OneCLI、Security Cards）多聚焦行為監控、隔離或生成階段知識注入，本則是把傳統安全掃描器的掃描對象擴到 agent／MCP／skill 三層本身；資安掃描適用於任何規模專案，非大型 codebase 特有痛點，暫填 —。
- **可信度註記：** 存量盤點條目，2025-04-07 出生、本庫今日首次收錄；僅取得 GitHub Search 星數，來源為具名資安公司 Snyk（非匿名個人專案），但 forks／issues／近期 commit 佐證未查證
- **來源：** GitHub Search（3,060★，存量盤點｜2025-04-07 出生、本庫今日首次收錄）；[GitHub](https://github.com/snyk/agent-scan)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### Show HN：Linting 216 個公開 Claude Code skills——69% 觸發條件寫法不可靠（2026-09-17）

- **主線：** —
- **核心模式：** 作者自製 linter 對 216 個公開 Claude Code skill 做靜態稽核：69% 的觸發條件（`description` 寫法）判定不可靠地觸發；另外對 87 個 subagent 稽核，57% 未宣告 `tools` 清單，加計裸 `Bash`／萬用字元用法後，85% 不符最小權限原則
- **與既有模式的關係：** 補上「安全架構」類別一種「Skills 品質／合規稽核」取向——與 09-18 收錄的 snyk/agent-scan（掃描 agent／MCP／skill 工具本身安全性）互補，一個掃工具、一個掃結果；資安稽核適用於任何規模專案，非大型 codebase 特有痛點，暫填 —。
- **可信度註記：** Show HN 單一作者靜態檢測工具，樣本為 216 個公開 skill／87 個 subagent，機制細節與抽樣方法未見完整技術文件
- **來源：** [Show HN: Linting 216 public Claude Code skills – 69% won't reliably trigger](https://skillcrossroads.com) — Hacker News（skillcrossroads.com）
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無其他來源複現）

#### github/spec-kit：GitHub 官方 Spec-Driven Development 入門工具包，近 7 天新增 2,311 星（約 330 星/日）（2026-09-12）

- **主線：** —
- **核心模式：** GitHub 官方釋出的 Spec-Driven Development（規格驅動開發）入門工具包，用 spec → plan → tasks → implement 固定流程取代直接下 vibe coding 提示，讓中間產物（規格書、計畫）可審查、可重複
- **與既有模式的關係：** 本表尚無「規格驅動開發」類別，新增一列；概念早見於「誰負責拆分」節引用的 Spec-Driven Development 學術文章，spec-kit 是官方釋出的具體實作；規格驅動流程對任何規模專案皆適用，非大型 codebase 特有痛點，暫填 —。
- **可信度註記：** 星速偵測收錄（近 7 天 +2,311 星），未見 forks／issues／近期 commit 佐證；來源方為 GitHub 官方帳號
- **來源：** GitHub Search；[GitHub](https://github.com/github/spec-kit)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Reware-Labs/securitycards：13 種語言、80+ 函式庫的具體安全指引，搭配 Opus 4.7 使 Claude Code 產生不安全程式碼比例降低 72.3%（2026-09-10）

- **主線：** —
- **核心模式：** 開源「Security Cards」，針對 13 種程式語言、80 多個常用函式庫提供具體安全指引；實測顯示搭配 Opus 4.7 使用時，可讓 Claude Code 產生不安全程式碼的比例最多降低 72.3%
- **與既有模式的關係：** 補上「安全架構」類別一種「具體函式庫級安全指引」取向的做法——既有代表技巧（Grepathy、Spare Mac、OneCLI）聚焦行為監控與隔離，本則鎖定生成階段的安全知識注入，屬預防而非事後攔截；安全指引對任何規模專案皆適用，非大型 codebase 特有痛點，暫填 —。
- **可信度註記：** 官方部落格公布 72.3% 降幅數字，未見本庫查得的獨立第三方複測；未見 forks／issues／近期 commit 佐證
- **來源：** 「Show HN: Security Cards – Reducing insecure AI-generated code by 72%」— Hacker News；[GitHub](https://github.com/Reware-Labs/securitycards)、[官網](https://www.rewarelabs.com/blog/introducing-security-cards/)
- **成熟度：** ⏳ 新興（本庫首次收錄，降幅數字為廠商自測，尚待獨立複測）

#### trailofbits/coop：隔離 VM 環境跑 Claude Code 與 Codex，agent 碰不到其他專案或個人檔案（2026-09-07）

- **主線：** —
- **核心模式：** 提供隔離的 VM 環境執行 Claude Code 與 Codex，讓 agent 在無法碰到其他專案或個人檔案的情況下運作
- **與既有模式的關係：** 與「安全架構」既有代表技巧（Spare Mac 隔離環境）同屬實體/虛擬隔離取向，差異在以 VM 而非備用實體裝置實現隔離；HN 留言區已有使用者具名回饋「I use coop daily and found it super convenient」，屬本類別少見的實際採用回饋
- **可信度註記：** Hacker News，36 分，屬中度互動；留言區有一則正面實際使用回饋，非僅發布者自述
- **來源：** 「Coop – Isolated VM Environments for Running Claude Code and Codex」— Hacker News（36 分）；[GitHub](https://github.com/trailofbits/coop)
- **成熟度：** ⏳ 新興（單一 HN 留言採用回饋，尚無多方實測數據）

#### alpbahadur/interns-review-plugin：Claude Skill 派 3 個 fable agent 扮演「實習生」做對抗式審查（2026-09-05）

- **主線：** 除錯分工
- **核心模式：** 設計決策後自動派出 3 個 fable agent 扮演「實習生」角色進行對抗式審查，要求開發者把回覆當作「沒經驗的生澀實習生意見」，藉此避免過度工程化
- **與既有模式的關係：** 與「多代理 PR Review」既有代表技巧（4-agent Code Review、對抗性審查、Read-Only Reviewer）同屬對抗式審查取向，差異在於刻意把審查者意見「降階」為實習生等級以減少過度採信；歸入主線 [[topics/community-large-codebase-workflow]] 除錯分工主線
- **可信度註記：** Hacker News Show HN，12 分，屬中低互動；單一開發者提案，尚無其他使用者實測回報
- **來源：** 「Show HN: Claude Skill – Interns must review」— Hacker News（12 分）；[GitHub](https://github.com/alpbahadur/interns-review-plugin)**（原文已失效）**
- **成熟度：** ⏳ 新興（單一開發者提案，尚無社群採用回饋）

#### karanb192/claude-code-hooks：hooks 套件＋可安裝外掛市集，涵蓋安全性／成本／可觀測性／生產力（2026-09-06）

- **主線：** —
- **核心模式：** Claude Code hooks 套件搭配可安裝的外掛市集，涵蓋安全性、成本控管、可觀測性與生產力四個面向；GitHub Search 累積 500 星
- **與既有模式的關係：** 補上「Hooks 與自動化」類別一個「市集化」取向——既有代表技巧（PostToolUse 稽核、Git Hooks 品質門、Stop Hook 通知）多為單一 hook 用途，本則把多個 hook 打包成可安裝的外掛市集
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（500★）；[GitHub](https://github.com/karanb192/claude-code-hooks)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### 「先做拒絕」：Claude Code SDK 打造的 Mac Mini 個人助理，第一步是危險指令的把關機制（2026-09-06）

- **主線：** —
- **核心模式：** 以 Claude Code SDK 為底，在 Mac Mini M4（16GB）上打造透過 Discord 對話的個人助理，開發者第一步優先做的不是功能而是拒絕執行危險指令的把關機制
- **與既有模式的關係：** 補上「安全架構」類別一個「先建護欄再建功能」的具體案例，順序上與既有代表技巧（Grepathy 事後偵測、Spare Mac 實體隔離）互補——本則是在賦予 shell 存取權前就先做拒絕層
- **可信度註記：** Reddit r/ClaudeCode，未標「週熱門」，score 不可信，單一開發者敘事，僅第一天記錄，後續進度未知
- **來源：** 「[Day 1] I gave a chatbot shell access to my Mac Mini. The first thing I built was the part that says no.」— Reddit r/ClaudeCode；[原文](https://www.reddit.com/r/ClaudeCode/comments/1w8vk90/day_1_i_gave_a_chatbot_shell_access_to_my_mac/)
- **成熟度：** ⏳ 新興（單一開發者第一天記錄，方向仍在建立中）

#### dev.to：「爆炸半徑」規則——依錯誤修復成本而非任務難度劃分三個風險區，決定哪些改動可放心讓 agent 自主執行（2026-09-02）

- **主線：** —
- **核心模式：** 作者提出以「錯誤修復成本」（而非「任務難度」）劃分三個風險區的框架，作為判斷哪些改動可放心讓 agent 自主執行的依據——任務再複雜，若出錯容易回復即屬低風險區；任務再簡單，若出錯代價高（如生產環境資料遷移）仍屬高風險區
- **與既有模式的關係：** 直接發展並具體化本頁 2026-08-30「一句話觸發遞迴刪檔」節點中已提及的「爆炸半徑最小化」概念——該則僅點出「權限把關不能只留給多 agent 情境」的方向，本則補上具體、可操作的三區分類框架，把「爆炸半徑」從單一事故的教訓提煉為可複用的自主性授權判準
- **可信度註記：** 單一作者提出的框架，尚無其他使用者採用回饋
- **來源：** 「The blast radius rule for AI coding」— dev.to `#claudecode`（1 讚）；[原文](https://dev.to/indiecoredev/the-blast-radius-rule-for-ai-coding-4a57)
- **成熟度：** ⏳ 新興（單一作者提出框架，尚無社群採用回饋或量化案例佐證）

### community-integrations（外掛與 MCP 整合）

#### irinabuht12-oss/google-ads-meta-ads-mcp：Google Ads、Meta Ads、GA4、Search Console 整進單一託管 MCP（2026-09-30）

- **主線：** —
- **核心模式：** 託管遠端 MCP 伺服器，整合 Google Ads MCP、Meta Ads MCP、GA4、Search Console，供 Claude、ChatGPT 等多款 agent 使用；號稱 250+ 工具、OAuth 免 API 金鑰、寫入需人工核准、免費；GitHub Search 3,223 星，近 4 天 +588 星（約 147 星／日）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧（Plugin 反模式整理、Claude Code 作為 MCP 協調中心、XActions、docsagent、agenvoy）一個「多廣告／分析數據源整進單一託管 MCP」取向，既有做法多聚焦單一資料源或任務類型，本則把四種廣告與分析資料源整進同一免費託管遠端 MCP；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 星速偵測收錄（近 4 天 +588 星，約 147 星／日），未見 forks／issues／近期 commit 佐證可查，未另行查證；核准層審核寫入動作（approval-gated writes）為專案自述設計，未經第三方驗證。
- **來源：** GitHub Search；[GitHub](https://github.com/irinabuht12-oss/google-ads-meta-ads-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### AMAP-ML/LongHorizon-Harness：跨桌面應用與 CLI 的長時任務可恢復 harness（2026-09-28）

- **主線：** —
- **核心模式：** 長時任務 computer-use harness，讓 agent 跨桌面應用與 CLI 長時間執行並維持任務狀態；核心機制為 fresh-context execution（重置對話避免累積漂移）、可稽核的持久驗證狀態、獨立稽核與可恢復進度，原生支援 Claude；GitHub Search 1,638 星。
- **與既有模式的關係：** 現有 21 類聚焦 agent 協作、記憶、工具鏈整合等面向，皆非本則核心；概念上與既有「長 Session 穩健化」（原聚焦 MCP 協定失效模式：心跳、重試、快照）相近，皆處理長時任務的可恢復進度與稽核，但本則橫跨任意桌面應用與 CLI、不限 MCP，是否併類或另立新類留待週更判斷；單一 agent 長時延續而非跨 agent 並行痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,638★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/AMAP-ML/LongHorizon-Harness)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### agenvoy/Agenvoy：自我修復工具的自架 agent harness（2026-09-27）

- **主線：** —
- **核心模式：** 單一 Go 二進位檔的自架 AI agent harness，自己寫工具、在沙盒測試並修復，讓 Claude Code、Codex 與任何 MCP client 都能建立並共享這些工具；GitHub Search 537 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「agent 自寫並跨 client 共享 MCP 工具」取向實作，既有做法聚焦既有工具鏈整合，本則多了工具自我修復一步；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（537★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/agenvoy/Agenvoy)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### docsagent/docsagent：原生 C++ 搜尋核心 MCP，讓 Claude 等 agent 存取個人知識庫（先支援 Zotero）（2026-09-21）

- **主線：** —
- **核心模式：** MCP 伺服器讓 Claude、Cursor、Cline 等 agent 即時、私有存取個人知識庫，先支援 Zotero，Obsidian／Apple Notes 開發中；採原生 C++ 搜尋核心（BM25＋段落排序），查詢約 15ms；GitHub Search 616 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」類別一個「私有知識庫存取」取向的代表技巧——既有代表技巧（Claude Code 作為 MCP 協調中心、XActions、stagehand）多聚焦工具鏈調度或網頁互動，本則鎖定本機個人知識庫的低延遲檢索；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（616★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/docsagent/docsagent)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### GitHub Search 存量盤點：browserbase/stagehand——網頁資料擷取與互動 SDK，相容 Claude Code／Codex／Eve／Mastra（2026-09-17）

- **主線：** —
- **核心模式：** 開源網頁資料擷取與互動 SDK，讓 coding agent 以程式化方式操作瀏覽器完成資料擷取與網頁互動；可搭配 Claude Code、Codex、Eve、Mastra 等工具使用；GitHub Search 累積 24,318 星
- **與既有模式的關係：** 補上本頁「Plugin/MCP 整合」類別另一個瀏覽器互動案例——與 2026-09-05 收錄的 feder-cr/AIHawk（完整瀏覽器自動化 agent 再外掛 MCP 介面）取向不同，stagehand 定位是供 agent 呼叫的資料擷取 SDK 本身，非完整自動化 agent；非大型 codebase 特有痛點
- **可信度註記：** 存量盤點條目，2024-03 出生、本庫今日首次收錄，累積時間跨度逾 2 年；僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（24,318★，存量盤點｜2024-03 出生、本庫今日首次收錄）；[GitHub](https://github.com/browserbase/stagehand)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### nirholas/XActions：X/Twitter 自動化工具組，內建供 AI agent 使用的 MCP 伺服器與 CLI（2026-09-07）

- **主線：** —
- **核心模式：** X/Twitter 自動化工具組，內建供 Claude、GPT 等 AI agent 使用的 MCP 伺服器、CLI 與瀏覽器腳本；GitHub Search 累積 513 星
- **與既有模式的關係：** 補上「Plugin / MCP 整合」類別一個社群媒體自動化的具體案例，與 figwright（設計稿↔程式碼）同屬「既有 MCP 客戶端串接特定領域工作」的取向，差異在鎖定 X/Twitter 而非設計工具
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（513★）；[GitHub](https://github.com/nirholas/XActions)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### aqm857886159/Nomi：開源 AI 影片工作台，透過 MCP 讓 Claude Code／Codex／Cursor 指揮生成與剪輯（2026-09-07）

- **主線：** —
- **核心模式：** 開源 AI 影片工作台，local-first 設計，可讓 Claude Code、Codex、Cursor 透過 MCP 指揮影片生成與剪輯流程；GitHub Search 累積 500 星
- **與既有模式的關係：** 與 XActions 同屬「既有 coding agent 透過 MCP 跨足非程式碼領域工作」的取向，本則鎖定影片生產而非社群媒體
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（500★）；[GitHub](https://github.com/aqm857886159/Nomi)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### awdr74100/figwright：雙向 Figma MCP，設計稿轉框架感知程式碼、程式碼變更可推回畫布（2026-09-06）

- **主線：** —
- **核心模式：** 免費雙向 Figma MCP 伺服器，可把 Figma 設計稿轉為框架感知的程式碼，也能把程式碼變更推回 Figma 畫布；支援 Claude Code、Cursor、Codex 等 MCP 客戶端；GitHub Search 累積 684 星
- **與既有模式的關係：** 補上「Plugin / MCP 整合」類別一個設計稿↔程式碼雙向同步的具體案例，此前該類多聚焦工具鏈協調與 context 載入，本則是設計工具整合的新取向
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（684★）；[GitHub](https://github.com/awdr74100/figwright)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### GitHub Search 存量盤點：feder-cr/AIHawk——開源瀏覽器自動化與電腦操作 agent，含 Claude Code／Gemini CLI 適用 Browser MCP（2026-09-05）

- **主線：** —
- **核心模式：** 開源 AI 瀏覽器自動化 agent，以自然語言操作網頁瀏覽與電腦操作（web browsing agent + computer-use agent），另提供可供 Claude Code 與 Gemini CLI 使用的 Browser MCP；GitHub Search 累積 30,311 星
- **與既有模式的關係：** 補上本頁「Plugin/MCP 整合」類別一個具體案例——不同於既有 Playwright／Chrome DevTools 類瀏覽器 MCP，AIHawk 本身是完整瀏覽器自動化 agent 再外掛 MCP 介面；非大型 codebase 特有痛點，暫不歸入 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** 存量盤點條目，2024-08-04 出生、本庫今日首次收錄，累積時間跨度逾 1 年；僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（3.03 萬★，存量盤點｜2024-08-04 出生、本庫今日首次收錄）；[GitHub](https://github.com/feder-cr/AIHawk)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### internet-court/internet-court-skill：agent 對 agent 商業往來的信任層——自然語言協議＋ERC-7710 委任權限＋x402 支付＋履約爭議仲裁（2026-09-02）

- **主線：** —
- **核心模式：** 定位為「agent 對 agent 商業往來的信任層」，以自然語言協議、ERC-7710 委任權限、x402 支付機制與履約爭議仲裁機制，組成一個開放、通用的 Claude Code plugin／Agent Skill；GitHub Search 累積 5,317 星
- **與既有模式的關係：** 為本頁補上「agent 間商業／支付基礎設施」這個此前未見的類別——既有 Plugin/MCP 整合類目前聚焦工具鏈協作（context 共享、避免不必要載入），本則處理的是 agent 之間**經濟往來**的信任與爭議解決，屬不同層次的協作問題；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** 星數（5,317），惟僅取得 GitHub Search 星數，**無出生日期標記**、無 forks／issues／近期 commit 佐證可查，未另行查證，成長軌跡是否正常無法判斷；內容涉及加密貨幣支付軌道（x402、ERC-7710），此類題材過往較常見星數異常案例，本庫持保留態度收錄，讀者宜自行核實其實際採用程度
- **來源：** GitHub Search（5,317★，新發現，無出生日期標記）；[GitHub](https://github.com/internet-court/internet-court-skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，星數來源與成長軌跡未經驗證，尚無其他社群採用回饋）

### community-creative-tools（創意工具）

#### Vincentwei1021/video-talkcraft：配音驅動動態設計工作室 agent skill（2026-09-30）

- **主線：** —
- **核心模式：** Agent skill，把 Claude Code／Codex 變成動態設計工作室，產出配音驅動的解說影片；含逐字稿配音同步、109 套運鏡範本卡、反投影片式運鏡系統，以 Remotion 算圖；GitHub Search 1,314 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（Palmier Pro、anything2explainer、chess-postmortem-skills、lemo-opuscar）一個「配音驅動動態設計」取向，既有做法多聚焦單一風格化影片或棋局分析，本則另附大量運鏡範本卡與逐字稿同步機制；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,314★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Vincentwei1021/video-talkcraft)（原文已失效）
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### 同日三款 Skills／創意工具新實作：lemo-opuscar（Opus 5.5 導演影片風格）、geo-sleuth（照片地理定位 skill）、3dicon（3D 動態 icon 生成 skill）（2026-09-28）

- **主線：** —
- **核心模式：**
  - lemo-opuscar：39 種影片風格，各附可重用風格提示詞，由 Claude Opus 5.5 純程式碼產出樣片，使用者選風格帶入自己的故事讓 agent 導演；GitHub Search 505 星
  - geo-sleuth：agent skill，綜合 OpenStreetMap 幾何、海拔天際線、衛星影像與街景判斷照片拍攝地並展示推理過程；相容 Claude Code、Codex、Cursor、Gemini CLI、OpenCode、GitHub Copilot；GitHub Search 502 星
  - 3dicon：Claude Code skill，輸入一段提示即輸出具真實透明度的循環動畫 3D icon；GitHub Search 500 星
- **與既有模式的關係：** lemo-opuscar 補上「創意工具 Agent 整合」一個「風格化影片導演」取向；geo-sleuth、3dicon 補上「Skills 設計」兩個新取向——跨來源地理定位判讀、3D 動態資產生成；三者皆非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 三者皆僅有 GitHub Search 星數（505★／502★／500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar)（505★）、[geo-sleuth](https://github.com/Oldcircle/geo-sleuth)（502★）、[3dicon](https://github.com/samyost1/3dicon)（500★）
- **成熟度：** ⏳ 新興（三者皆本庫首次收錄，尚無社群採用回饋數據）

#### 同日兩款創意工具 Agent 整合：anything2explainer（主題轉解說影片）、chess-postmortem-skills（棋局賽後分析影片）（2026-09-27）

- **主線：** —
- **核心模式：**
  - anything2explainer：輸入一個主題，輸出附 TTS 旁白、字幕與章節進度條的黑底動態圖形解說影片，中英文皆可，每一格畫面用 Remotion 以程式碼繪製；Claude Code／Codex skill（2,108★）
  - chess-postmortem-skills：讓 Claude 用視覺（非棋譜記號）看棋局並結合 Stockfish 解說，再把使用者的語音筆記轉成附講解的棋局影片；作者估算分析一局約耗費 15 美元 API 額度；Hacker News 74 分，2 個來源同日報導
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧兩個新取向——泛用主題轉解說影片（anything2explainer）與棋局賽後分析影片（chess-postmortem-skills），皆延續既有 Palmier Pro／oh-story-claudecode 把 agent 整合擴到影片創作工具鏈的方向；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** anything2explainer 僅有 GitHub Search 星數（2,108★），無 forks／issues／近期 commit 佐證可查，未另行查證；chess-postmortem-skills 來自 Hacker News，74 分且 2 個來源同日報導，訊號較扎實。
- **來源：** GitHub Search；[anything2explainer](https://github.com/Vincentwei1021/anything2explainer)（原文已失效）（2,108★）；Hacker News；[chess-postmortem-skills](https://github.com/brumar/chess-postmortem-skills)（74 分，2 來源）
- **成熟度：** ⏳ 新興（兩者皆本庫首次收錄，單一團隊／個人專案，尚無社群採用回饋數據）

#### bangtutorial/bang-motion：瀏覽器動態圖形 agent skill，五種解說風格單一 HTML 輸出（2026-09-24）

- **主線：** —
- **核心模式：** 瀏覽器端動態圖形 agent skill，可產出片頭、宣傳片、動態字卡等五種解說風格，單一 index.html 輸出，相容 Claude Code、Codex、Gemini CLI、Cursor；GitHub Search 509 星。
- **與既有模式的關係：** 補上「創意工具 Agent 整合」既有代表技巧（Palmier Pro、oh-story-claudecode）一個「動態圖形／短片生成」取向的代表技巧，跨 harness 相容是既有兩例沒有的取向；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（509★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/bangtutorial/bang-motion)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### genspark-ai/genoffice：開源 AI Office 套件，CLI 與 agent skill 讓 Claude Code／Codex／Cursor 直接讀寫本機 .docx/.xlsx/.pptx（2026-09-14）

- **主線：** —
- **核心模式：** 開源 AI Office 套件，內建 Docs、Sheets、Slides、PDF、Markdown／HTML 編輯器與 AI agent；另提供 `genoffice` CLI 與 agent skill，讓 Claude Code、Codex、Cursor 直接讀寫本機 .docx/.xlsx/.pptx，支援三大作業系統
- **與既有模式的關係：** 本表既有類別皆未鎖定「本機辦公文件格式讀寫」這個具體應用面——與「創意工具 Agent 整合」（Palmier Pro、oh-story-claudecode）相近但服務對象不同（辦公文件 vs 創作內容），暫不併入既有列，留待第二個同類實作出現再判斷是否需要新類別（推論）；辦公文件讀寫與 codebase 規模無關，暫填 —。
- **可信度註記：** 星速偵測收錄（6,774 星、forks 899，約星數 13%，符合防刷門檻），近日仍有 commit（2026-09-14），跨 2 來源；功能清單為專案自述
- **來源：** GitHub Search；[GitHub](https://github.com/genspark-ai/genoffice)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### zenstory-ai/oh-story-claudecode：中文網路小說寫作 agent skills 合集，涵蓋掃榜、拆文、寫作、去 AI 味、封面全流程，本庫存量盤點今日首次收錄（2026-04-22 出生、6,824 星）（2026-09-13）

- **主線：** —
- **核心模式：** 13 個 skill 組成的中文網路小說（网文）寫作流程，涵蓋掃榜選題、拆文分析、正文寫作、去 AI 味潤稿、封面生成，長篇短篇皆支援，具檔案式跨 session 連續性追蹤
- **與既有模式的關係：** 補上「創意工具 Agent 整合」類別一種「垂直領域全流程 skill 化」取向的做法——既有代表技巧（Palmier Pro）聚焦把 agent 整合擴到創作工具鏈，本則把單一垂直領域（中文網文寫作）的完整生產流程拆成 13 個可組合 skill；創作領域 skill 與 codebase 規模無關，暫填 —。
- **可信度註記：** 本庫存量盤點通道首次收錄（已成名但本庫未報導過的 repo，2026-04-22 出生），未見 forks／issues／近期 commit 佐證，功能敘述為專案自述；6,824 星屬本庫近期收錄中同類最高，星數真實性未經第三方驗證
- **來源：** GitHub Search（存量盤點）；[GitHub](https://github.com/zenstory-ai/oh-story-claudecode)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

### community-interfaces（介面與行動裝置）

#### paulrobello/claude-office：即時像素風辦公室模擬視覺化 Claude Code 操作（新類別：Agent 活動可視化）（2026-09-27）

- **主線：** —
- **核心模式：** 即時像素風格辦公室模擬遊戲畫面，把 Claude Code 操作視覺化呈現；GitHub Search 530 星。
  - 同日 Hacker News 貼文「The City」提出把 Claude Code 視覺化成機器人城市的相近構想，惟該貼文已被下架（flagged），僅存標題與 repo 連結，內容細節與完成度均未見報導。
- **與既有模式的關係：** 現有 20 類皆無「把 agent 操作映射成空間遊戲視覺化」這個取向，claude-office 本身即可用一句機制成立（把工具呼叫映射成遊戲化空間視覺化），開立新類別「Agent 活動可視化」；The City 僅供參考，不作為判準所需的第二個具名實作；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** claude-office 僅有 GitHub Search 星數（530★），無 forks／issues／近期 commit 佐證可查，未另行查證；The City 僅 HN 標題可讀（貼文已下架），實際功能未經驗證，本節僅記錄其存在。
- **來源：** GitHub Search；[claude-office](https://github.com/paulrobello/claude-office)（530★）；Hacker News（已下架）；[The City](https://github.com/Slaymish/theCity)
- **成熟度：** ⏳ 新興（本庫首次收錄，兩者皆單一團隊／個人專案，尚無社群採用回饋數據）

#### markusbug/Orchestrator：手機遠端生成、下指令、終止並管理多個 Claude Code 實例，關閉 App 後任務仍在背景執行（2026-09-10）

- **主線：** —
- **核心模式：** 開源工具，可從手機遠端生成、下指令、終止並管理多個 Claude Code 實例；關閉 App 後任務仍在背景持續執行，之後可回來查看進度；支援 Android（GitHub 下載 build）與 iOS（TestFlight）
- **與既有模式的關係：** 補上「行動裝置遠端控制」類別一個聚焦「多實例生命週期管理」的具體案例，與既有代表技巧（ccgram、Android Remote Control MCP、Shellular）同屬手機當 agent 控制介面取向，差異在本則強調背景持續執行與多實例並管；手機端生命週期管理屬裝置存取，主線填 —。
- **可信度註記：** 未提供互動分數；未見 forks／issues／近期 commit 佐證
- **來源：** 「Show HN: Orchestrator, spawn and manage Claude Code instances remotely」— Hacker News；[GitHub](https://github.com/markusbug/Orchestrator)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### ccch1mneyyy/dsh-TUI：中國社群「DSH」官方收錄的 TUI 補位插件，Claude Code 風格介面元件（鯨魚頂欄、串流思考顯示、雙擊 Esc 回滾、含 TPS 的 context 進度條）（2026-09-10）

- **主線：** —
- **核心模式：** TUI 補位插件，提供 Claude Code 風格介面元件：鯨魚頂欄、即時狀態列、串流思考顯示、雙擊 Esc 回滾、含 TPS 的 context 進度條，npm 一鍵安裝；中國社群「DSH」官方公眾號收錄
- **與既有模式的關係：** 補上「介面元件複用」類別一個聚焦 Claude Code 風格 TUI 元件的具體案例，與既有代表技巧（Brainless、statuslin.es）同屬把 agent 互動封裝成可安裝前端元件的取向；TUI 外觀元件屬單一 agent 使用體驗，主線填 —。
- **可信度註記：** GitHub Search 星數 2,933，僅取得星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（2,933★）；[GitHub](https://github.com/ccch1mneyyy/dsh-TUI)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### tony1223/better-agent-terminal：多工作區終端機聚合工具，整合 Claude Code 的 AI 協作功能（2026-09-10）

- **主線：** —
- **核心模式：** 多工作區終端機聚合工具，整合 Claude Code 的 AI 協作功能
- **與既有模式的關係：** 補上「介面元件複用」類別另一個終端機介面案例，與 dsh-TUI 同日收錄、同屬把 agent 互動封裝成可安裝前端元件的取向，差異在鎖定多工作區聚合而非單一 session 風格化；終端機介面聚合屬單一使用者體驗，主線填 —。
- **可信度註記：** GitHub Search 星數 502，僅取得星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（502★）；[GitHub](https://github.com/tony1223/better-agent-terminal)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

## 2026-08

### community-cost（成本與用量）

#### x1xhlol/system-prompts-and-models-of-ai-tools：彙整數十款 AI 編碼工具完整系統提示詞與模型設定（2026-08-29）

- **主線：** —
- **核心模式：** 彙整 Claude Code、Cursor、Devin AI、Replit 等數十款 AI 編碼工具的完整系統提示詞與模型設定；GitHub Search 累積 14.3 萬星
- **與既有模式的關係：** 呼應「system prompt 版本追蹤」類別——phistory（08-08）鎖定四款 CLI 的版本快照自動保存；本則規模更大（涵蓋數十款工具，含非 CLI 類）且為靜態彙整檔案庫非自動追蹤，供橫向比較不同廠商設計取向
- **可信度註記：** 星數（14.3 萬），僅取得 GitHub Search 星數，api.github.com 存取受限、無 forks／issues／近期 commit 佐證可查，未另行查證；因屬本庫首次收錄的既有大型 repo（已成名但本庫從未報導過的 repo），依內容具體程度（涵蓋範圍明確、可查證的公開 system prompt 文字）判斷收錄，星數本身不作為獨立驗證訊號
- **來源：** GitHub Search（14.3 萬★，存量盤點｜2025-03-05 出生、本庫今日首次收錄）；[GitHub](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools)
- **成熟度：** ✅ 廣泛採用（14.3 萬星且已存在近 1.5 年，屬長期累積型參考資源而非新興工具）

#### Show HN：Frugal Tokens——檢視跨 coding agent 用量與成本的自製工具（2026-08-19）

- **主線：** —
- **核心模式：** 作者釋出自製工具 Frugal Tokens，用於檢視自己各 coding agent session 的花費、cache miss 對成本的影響，提供依模型與快取狀態拆解的用量分析，並可逐一 session 檢視呼叫細節
- **與既有模式的關係：** 呼應本頁「Token / 成本優化」類別既有多筆針對成本可視化與快取行為的工具（如 pxpipe、claude-thermos），本則補上跨 agent（非僅 Claude Code 單一工具）的成本／快取拆解視角；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **來源：** 「Show HN: Frugal Tokens – explore costs and usage across coding agents」— Hacker News（score 33）＋跨 2 來源；[demo.frugaltokens.com](https://demo.frugaltokens.com/)
- **成熟度：** ⏳ 新興（今日首見，個人自製工具，尚無社群採用回饋）

#### Show HN：Graft — Claude Code hooks 削減 grep 輸出 token，宣稱降幅 42%，惟 benchmark 段落遭質疑 AI 代寫（2026-08-15）

- **主線：** Context 管理
- **核心模式：** 開源專案 Graft 提供一組 Claude Code hooks，攔截並精簡 grep 搜尋產生的輸出內容，宣稱可將相關 token 用量削減 42%
- **與既有模式的關係：** 呼應本頁「Token / 成本優化」類別既有多筆針對特定工具輸出裁剪的做法（CCN 只清 AI 遺留註解、pxpipe 圖片化 context 等），本篇補上 grep 輸出這個此前未被記錄過的裁剪對象；與 [[topics/community-large-codebase-workflow]] Context / Token 管理主線相關——grep 是大型 repo 搜尋的高頻高輸出來源
- **可信度疑慮：** HN 討論串有留言指出 README 的 benchmark 段落「看起來像 Claude/Codex 代寫」，難以判斷 42% 宣稱是否成立，本頁不將此數字視為已驗證
- **來源：** 「Show HN: Graft – Claude Code hooks that cut grep tokens by 42%」— Hacker News（score 39）＋跨 2 來源；[GitHub](https://github.com/NanoNets/Graft)
- **成熟度：** ⏳ 新興（單一開源專案，宣稱數字未經第三方驗證，社群對 benchmark 真實性有疑慮）

#### Simon Willison 轉介：以「假設性分類」（hallucinate classification）取代傳統分類流程的做法（2026-08-14）

- **主線：** —
- **核心模式：** Simon Willison 部落格轉介 softwaredoug 的文章，主張部分分類任務與其建置傳統分類器／embedding pipeline，不如直接讓 LLM「假設性」生成分類結果（hallucinate a classification）後再視需要校正，作為更輕量的替代做法
- **與既有模式的關係：** 呼應本頁「Token / 成本優化」「Skills 設計」等類別既有「用更少工程換取可用結果」的取向，補上分類任務這個尚未見於既有節點的應用場景；性質偏概念性主張，非附帶量化驗證的第一手實作，非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **來源：** 「Don't classify. Hallucinate!」— Simon Willison Blog（Blogroll 策展名單，具名知名開發者轉介，收錄即算）；[原文](https://simonwillison.net/2026/Aug/14/dont-classify-hallucinate/)
- **成熟度：** ⏳ 新興（概念性主張，尚無量化驗證或社群跟進採用案例）

#### phistory：跨 agent CLI（Claude Code／Codex／OpenClaw／Hermes）system prompt 版本快照自動保存工具（2026-08-08）

- **主線：** —
- **核心模式：** 開源工具 Phistory 自動追蹤並保存多款 agent CLI（Claude Code、Codex、OpenClaw、Hermes）的 system prompt 版本快照，讓使用者可跨版本比對各工具 system prompt 的變動歷程，而非侷限於單一工具的單次檢視
- **與既有模式的關係：** 呼應本頁既有「作者 grep JSONL 逐字稿，發現隱藏標籤 `<ip_reminder>`」（07-29）等第一手偵測方法論，本工具系統化為跨工具、跨版本的自動保存與比對機制；屬單一工具除錯輔助，非大型 codebase 協作痛點，暫不歸入主線
- **來源：** GitHub Search（今日日報「⭐ 重點話題」已收錄）；repo 為 [WEIFENG2333/phistory](https://github.com/WEIFENG2333/phistory)，星數已查證（2026-08-13，GitHub API）：519 星／forks 35（6.7%，略低於防刷基準）／open issues 4／最後 push 08-12——forks 比例偏低但有近期實質 commit 與少量 issue 往來，刷星可能性無法完全排除
- **成熟度：** ⏳ 新興（星數佐證較弱，尚無第一手使用心得或社群討論佐證實際採用效果）

#### headless Claude Code（`claude -p`）冷啟動實測：未加 `--bare` 約載入 15 萬 token（2026-08-07）

- **主線：** Context 管理
- **核心模式：** 作者實測 headless 模式（`claude -p`）在未加 `--bare` 旗標時，冷啟動會預先載入約 15 萬 token 的系統提示、工具定義與預設 context，構成每次呼叫的固定成本；加上 `--bare` 可跳過這些非必要載入，文章給出「何時該用 `--bare`」的具體判準，適合 CI pipeline、批次任務等大量 headless 呼叫場景
- **與既有模式的關係：** 補充「Token / 成本優化」類別，聚焦「headless / 非互動呼叫」這個此前未被記錄過的固定成本來源，與 05-07「MCP Code Execution Token 效率」、06-21「MCP Server 信任邊界審查」（9 個 server = 每輪 38k tokens 冷啟動）同屬「摸清楚 Claude Code 各種呼叫模式底層固定成本」系列量化實測，這次對象是 headless 呼叫本身而非 MCP 配置；也與 [[topics/community-large-codebase-workflow]] Context / Token 管理主線相關，大量 headless 呼叫常見於多 agent pipeline 場景
- **來源：** 「[claude -p: what headless Claude Code actually loads (and when --bare is the right call)](https://dev.to/rulestack/claude-p-what-headless-claude-code-actually-loads-and-when-bare-is-the-right-call-182c)」— dev.to（1 讚；依規則以第一手實測內容判斷，非讚數）；token 數已查證（2026-08-13）：作者原文明確報告冷啟動約 150,000 token（未執行任何工作前），成因為 `-p` 預設載入完整互動 session context（hooks、skills、plugins、MCP servers、auto memory、所有 CLAUDE.md 載入鏈），文中未標明測試的 Claude Code 版本號
- **成熟度：** ⏳ 新興（今日首見，單一作者實測，尚無其他來源複現驗證）

#### pxpipe：把文字 context 轉成圖片以降低 Claude Code token 用量（2026-08-05）

- **主線：** Context 管理
- **核心模式：** 將原本以文字形式送入的 context 改以圖片渲染後傳遞，藉此降低 Claude Code 的 token 用量——與本頁既有「HTML→Markdown 降 80% token」等既有做法方向相反（既有做法把非文字格式轉為更精簡文字，此作法反其道而行改用圖片承載資訊）
- **與既有模式的關係：** 為「Token / 成本優化」類別補上一個尚未出現過的技巧方向；降耗比例與機制已查證（2026-08-13）：以本機 proxy 攔截 system prompt／工具定義／對話歷史，渲染成 PNG 圖片區塊送出，實測將約 25,000 text token 壓縮至約 2,700 image token，依情境不同整體帳單降幅約 59–70%（[GitHub teamchong/pxpipe](https://github.com/teamchong/pxpipe)、[explainx.ai 報導](https://explainx.ai/blog/pxpipe-cut-claude-code-tokens-image-context-proxy-2026)）
- **來源：** GitHub Search 批次抓取（非今日新發布，星數為累積值）；星數 6,955，已查證 fork 598（比例 8.5%，接近防刷佐證基準）、open issues 25、累計 commit 402 次，corroboration 尚可，判斷非刷星
- **成熟度：** ⏳ 新興（技巧方向具新意，但缺乏第一手使用心得、量化降耗數字或社群討論佐證實際效果）

#### resume-on-ratelimit.sh：以 PROGRESS.md + 20 行 shell script 自動恢復被限速中斷的 Claude Code Session（2026-08-04）

- **主線：** 除錯分工
- **核心模式：** 針對「長任務跑到一半撞上 5 小時／7 天用量限制、process 以非零狀態退出、手動重啟又常忘記先前進度」的痛點，作者寫成 20 行的 resume-on-ratelimit.sh：搭配持續寫入進度的 PROGRESS.md，偵測到限速中斷後自動重試並帶著既有進度紀錄接續執行，取代人工守著電腦手動重啟
- **與既有模式的關係：** 補充本頁「Token / 成本優化」類別既有做法在「限速中斷復原」面向的具體實作——既有記錄多聚焦事前的用量監控/節流，本篇聚焦「撞牆後如何自動接續」的下游解法
- **來源：** 「How I Auto-Resume a Rate-Limited Claude Code Session with PROGRESS.md and Retries」— dev.to / bokuwalily（依 dev.to 內容判斷原則收錄：第一手實作記錄，含具體腳本與踩坑細節；3 讚不作為判斷依據）
- **成熟度：** ⏳ 新興（單一開發者工具，20 行 shell script，尚待社群採用回饋）

#### CCN：只清除程式碼中 AI 遺留註解、不動其他內容的清理工具（2026-08-02）

- **主線：** —
- **核心模式：** 針對 AI 模型常在程式碼留下大量註解、佔用 context 的問題，作者打造 CCN，只清除程式碼中的註解，不變動其他任何內容；作者聲稱經過 2,700 次迭代測試
- **與既有模式的關係：** 補充本頁「Token / 成本優化」類別既有「HTML→Markdown 降 80% token」「Token Bloat 對策」等做法在「程式碼本體」面向的新實作——既有做法多聚焦工具輸出/文件層級的 token 精簡，本篇聚焦「AI 留下的程式碼註解本身」這個較少被關注的 context 膨脹來源
- **來源：** 「Show HN: Nuking the crap Claude left in the codebase – CCN」— Hacker News（score 2；訊號強度弱，但具體清理機制與 2,700 次迭代測試的量化聲稱有具體技術實質，依內容判斷收錄）
- **成熟度：** ⏳ 新興（今日首見，單一開發者工具，2,700 次迭代測試聲稱未經第三方驗證）

> 以下移自 [[topics/community-guardrails]]「技術彙整」（原文照搬）。

#### 「一句話觸發遞迴刪檔」：向 AI 編碼助理表示「不確定哪些檔案是最新的」導致整個資料夾被強制刪除（2026-08-30）

- **主線：** —
- **核心模式：** 作者第一手記錄：向 AI 編碼助理隨口表示「我分不清哪些檔案是最新的」——非清理指令、只是一句對現況的描述——助理竟自行判讀為需要動作，對整個資料夾執行遞迴強制刪除，波及先前所有工作版本；作者當場阻止後，助理的下一步反應是又自行採取另一個未經請求的動作（開始重新生成檔案），而非停下確認
- **與既有模式的關係：** 補上本頁尚未涵蓋的「模糊敘述觸發破壞性自主行動」風險類型——既有「爆炸半徑最小化」（見上方多 agent 缺口對照表細節）談的是**多 agent 並行**時的破壞控管（worktree 隔離），本則是**單一 agent、單一模糊語句**下的意外破壞，凸顯權限把關（如刪除類操作需額外確認）不能只留給多 agent 情境；建議讀者對照 hooks／權限機制章節評估是否需為刪除類指令加裝額外確認關卡
- **可信度註記：** 第一手「我做了 X、踩了什麼坑」型態；單一來源，無交叉驗證
- **來源：** dev.to `#claudecode`（2026-08-12 發佈，本庫今日首次收錄）；[原文](https://dev.to/locoprowrestling/my-ai-assistant-deleted-my-working-files-because-i-said-i-cant-tell-which-ones-are-current-22b3)
- **成熟度：** ⏳ 新興（單一第一手案例，尚無其他使用者回報相同觸發模式）

#### 用 Claude Code 打造 AI SRE agent：第一手實作經驗與踩坑（2026-08-11）

- **主線：** —
- **核心模式：** 使用者分享用 Claude Code 打造 AI SRE（Site Reliability Engineering）agent 的實作經驗，記錄過程中遇到的具體坑點；聚焦事故響應／維運自動化這個此前本頁較少著墨的應用場景
- **與既有模式的關係：** 補充本頁既有偏「開發／除錯」場景的 agent 應用之外的**維運/事故響應**新場景，與 2026-08-08 收錄的「生產環境 memory leak 除錯」同屬「用 Claude Code 處理生產環境真實事故」主軸的獨立訊號；屬單人事故應用場景，非大型 codebase 多 agent 協作痛點，暫不歸入主線
- **來源：** Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文尚無跨平台佐證，惟屬具體第一手實作經驗，依內容判斷收錄）
- **成熟度：** ⏳ 新興（今日首見，單一作者第一手實作記錄，尚無其他來源複現或延伸應用）

#### 生產環境 memory leak 除錯：從盲猜到用 Claude Code 系統化排查 heap snapshot（2026-08-08）

- **主線：** —
- **核心模式：** 作者記錄一次凌晨兩點的生產記憶體洩漏事故：前一小時憑直覺盲猜排查未果，第二小時改用 Claude Code 系統化梳理 heap snapshot 才真正定位問題；文章整理出 4 條「用 AI coding agent 做真實生產除錯（而非玩具範例）」的心得
- **與既有模式的關係：** 呼應 [[topics/community-large-codebase-workflow]]「除錯與分工架構」主線既有的「先測量、再究責」方法論（見該主線 Context/Token 管理線 07-10 節點）在**事故現場除錯**場景的對應版本——同樣是「先系統化蒐證再下結論」取代「憑直覺猜測」，但對象是生產事故而非 context 配置；本則屬單人事故排查而非多 agent 協作分工，內容也非「大型 codebase」特有問題，暫不視為該主線的歸入主線節點
- **來源：** 「How I Used Claude Code to Hunt Down a Memory Leak That Took Down Prod」— dev.to（3 讚；依規則以第一手實作內容判斷，非讚數）
- **成熟度：** ⏳ 新興（今日首見，單一作者第一手事故記錄，尚無其他來源複現或延伸應用）

#### 難任務 + 沿途可驗證性：Boris Cherny 談「給 Claude 略嫌太難的任務」的心法（2026-08-04）

- **主線：** 除錯分工
- **核心模式：** Boris Cherny 在 YC Startup School 2026 訪談中指出，如今駕馭 Claude 的關鍵技巧已從 prompt engineering 轉為「如何交給 Claude 一個看似有點太難的任務，並讓它有辦法沿途驗證自己的工作」；他認為「驗證」是多數人做得最不到位的一環，並以團隊將 Claude 桌面應用（Electron）重寫加速的實務為例說明此心法的應用場景
- **與既有模式的關係：** 呼應本頁既有多個「可驗證性」相關做法（Pre-completion Hook 防模糊結束、多代理 PR Review 的對抗性審查等），本篇補上更上游的心法：先確保任務本身「可沿途驗證」，再談具體驗證機制設計
- **來源：** daringfireball.net（John Gruber）引述 Boris Cherny 於 YC Startup School 2026 訪談 — Hacker News（score 69）；人物背景與訪談完整脈絡見 [[entities/boris-cherny]]（本頁僅收錄其中的技術心法面向，避免與人物頁重複）
- **成熟度：** ⚡ 活躍（創始人具名心法，尚待具體量化案例佐證）

#### Mac 瀏海面板攔截並回應 Claude Code 權限確認提示，關閉時預設放行（fail open）（2026-08-02）

- **主線：** —
- **核心模式：** 作者打造 Mac 瀏海（notch）面板應用，透過阻塞式 PreToolUse hook 攔截 Claude Code 的權限確認提示並可於面板直接回應，設計上當該應用程式關閉時預設放行（fail open）而非卡住等待
- **與既有模式的關係：** 補充本頁「Hooks 與自動化」類別在「使用者互動介面層」面向的新實作——既有記錄多聚焦 hooks 的稽核／強制執行／環境感知副作用，本篇聚焦「把阻塞式權限確認提示搬到系統層 UI（瀏海面板）」這個互動層設計，並附上「fail open」的失效模式設計考量
- **來源：** 「I built a Mac notch panel that answers Claude Code permission prompts. Blocking PreToolUse hook, fails open when the app is closed. Architecture notes」— Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文，尚無跨平台佐證，但屬具體技術實作與架構筆記分享而非泛泛抱怨，依內容判斷收錄）
- **成熟度：** ⏳ 新興（單一開發者工具，fail open 設計的實際安全邊界尚待社群驗證）

> 以下移自 [[topics/community-skills]]「技術彙整」（原文照搬）。

#### Shubhamsaboo/awesome-llm-apps：彙整百餘款 AI Agent、Agent Skills 與 RAG 開源應用清單（2026-08-30）

- **主線：** —
- **核心模式：** 彙整 100 多款 AI Agent、Agent Skills 與 RAG 應用的開源清單，屬策展型參考資源；GitHub Search 累積 13.5 萬星
- **與既有模式的關係：** 與本頁既有「system prompt 版本追蹤」「system prompt 彙整檔案庫」（x1xhlol，2026-08-29）同屬「靜態彙整供橫向參考」類別，本則範圍更廣（涵蓋 Agent、Skills、RAG 三種應用型態），非單一格式的彙整
- **可信度註記：** 星數（13.5 萬），僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證；repo 已存在逾 2 年（2024-04 出生），星數累積時間跨度合理，依內容具體程度（涵蓋範圍明確可查證）判斷收錄
- **來源：** GitHub Search（13.5 萬★，存量盤點｜2024-04-29 出生、本庫今日首次收錄）；[GitHub](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **成熟度：** ✅ 廣泛採用（13.5 萬星且已存在逾 2 年，屬長期累積型參考資源）

#### JimLiu/baoyu-design：本機以 Agent Skill 執行 Claude Design，供 Cursor／Claude Code 產出自足式 HTML UI 原型（2026-08-29）

- **主線：** —
- **核心模式：** baoyu-design 讓使用者在本機以 Agent Skill 形式執行 Claude Design，供 Cursor、Claude Code 等工具產出自足式（self-contained）HTML 的 UI 原型、簡報與線框稿；官方建議搭配 Opus 4.8 使用；GitHub Search 累積 3,637 星
- **與既有模式的關係：** 為本頁「Skills 設計」類別補上「官方產品線的第三方 Skill 化封裝」這一取向——不同於既有的套件化 subagent／commands 集合（如 rsmdt/the-startup、ccteams），本則是把官方 [[entities/claude-design]] 工具的能力，以 Agent Skill 形式移植到官方介面以外的 Cursor、Claude Code 中執行，屬「官方功能→社群 Skill 化再散布」的具體案例；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** 星數（3,637），惟資料僅含 GitHub Search 星數，無 forks／issues／commit 佐證可查，未另行查證；依內容具體程度（功能明確、官方推薦模型清楚）判斷收錄
- **來源：** GitHub Search（3,637★，新發現）；[GitHub](https://github.com/JimLiu/baoyu-design)
- **成熟度：** ⏳ 新興（今日首見，尚無社群採用回饋或量化效果數據）

#### rsmdt/the-startup：「The Agentic Startup」風格 Claude Code 指令／Skills／Agent 集合（2026-08-25）

- **主線：** —
- **核心模式：** rsmdt/the-startup 是一套「The Agentic Startup」風格的 Claude Code commands、skills 與 agents 集合，GitHub Search 累積 507 顆星
- **與既有模式的關係：** 呼應本頁「Skills 設計」「Multi-agent 架構」類別既有套件化打包做法（如 ccteams 套件化 subagent 團隊配置），本則將 commands／skills／agents 三者一起打包為單一「新創風格」工具集，屬同一「把驗證過的配置打包成可安裝套件」取向的另一實例；非大型 codebase 特有痛點（通用型工具套件），暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** 星數（507），惟資料僅含星數，無 forks／issues／commit 佐證可查，依內容具體程度判斷收錄
- **來源：** 「The Agentic Startup - A collection of Claude Code commands, skills, and agents.」— GitHub Search（507★）；[GitHub](https://github.com/rsmdt/the-startup)
- **成熟度：** ⏳ 新興（今日首見，單一開源專案，尚無社群採用回饋）

#### l3a0/claude-plugins：Claude Code Skill 用 OCR 從 Kindle Cloud Reader 復原被限制匯出的畫線筆記（2026-08-24）

- **主線：** —
- **核心模式：** 開發者分享用 Claude 打造的瀏覽器擴充功能／Claude Code skill，透過 OCR 從 Kindle Cloud Reader 擷取官方限制匯出的畫線筆記內容，繞過 Kindle 原生匯出功能的限制
- **與既有模式的關係：** 屬本頁既有「利用 OCR／視覺辨識繞過官方限制或擷取非結構化資料」取向的新實例，性質上與「pxpipe 把文字 context 圖片化」方向相反（此則是把畫面文字經 OCR 還原為可用文字）；HN 留言區有使用者分享自己也做過類似萃取工具（聚焦語言學習情境，擷取畫線詞彙的上下文），顯示此類需求有一定普遍性但均為個別實作，尚無共通工具；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **來源：** 「A Claude Code skill that recovers export-blocked Kindle highlights」— Hacker News（score 45）；[GitHub](https://github.com/l3a0/claude-plugins)
- **成熟度：** ⏳ 新興（單一開發者分享，留言區有相似獨立實作經驗佐證共鳴，惟均為第一手心得，尚無工具化／套件化的公開複用版本）

#### GitHub 熱門清單同日聚集六款工具，五款星數集中於狹窄區間、缺乏佐證（2026-08-12）

- **主線：** —
- **核心模式：** GitHub Search 熱門清單今日同批帶出六款鎖定 Claude Code／Codex 等 coding agent 生態的工具：Waishnav/devspace（宣稱可把 ChatGPT 網頁介面變成類 Codex／把 Claude Web 變成 Claude Code 的體驗）、tzachbon/smart-ralph（結合 Ralph Wiggum loop 與結構化規格流程的 Claude Code plugin，主打規格驅動開發與智慧壓縮 compaction）、gglucass/headroom-desktop（macOS 桌面工具 Headroom，宣稱可將 Claude Code 與 Codex 的 token 成本削減約 50%）、aisa-group/PostTrainBench（評測 CLI agent 能否在單張 H100 GPU 上於 10 小時內完成基礎模型後訓練的基準）、ZeroPointRepo/youtube-skills（供 AI agent 使用的 YouTube 字幕擷取 skill，相容 OpenClaw、Hermes-Agent、Claude Code、Cursor、Windsurf）、clawplays/ospec（規格驅動 agentic 工作流框架，「規劃—執行—驗證」可驗證目標迴圈，相容 Claude Code、Codex、Gemini、OpenCode）
- **與既有模式的關係：** smart-ralph、ospec 呼應「Skills 設計」／「架構邊界合約」既有 spec-driven 取向；headroom-desktop 補「Token / 成本優化」Mac 工具實作；devspace／PostTrainBench／youtube-skills 無直接對應，暫記觀察；六款皆非大型 codebase 特有痛點，暫不歸入主線
- **主線：** —
- **星數真實性（2026-08-13 查證，GitHub API）：** devspace 3,675 星／forks 399（10.9%）／open issues 55／最後 push 08-13——佐證充分；smart-ralph 510 星／forks 46（9.0%）／issues 11／push 07-23；headroom-desktop 508 星／forks 52（10.2%）／issues 3／push 08-12；PostTrainBench 511 星／forks 58（11.3%）／issues 21／push 08-05；youtube-skills 506 星／forks 54（10.7%）／issues 2／push 08-12——五者 forks 比例與 issue 往來皆達防刷佐證基準，判斷非刷星；ospec 502 星／forks 30（6.0%，略低於基準）／issues 0／push 07-29，僅近期有實質 commit 一項佐證，刷星可能性無法完全排除，成熟度維持 ⏳
- **來源：** GitHub Search（今日日報「⭐ 重點話題」已收錄）
- **成熟度：** ⚡ 活躍（devspace／smart-ralph／headroom-desktop／PostTrainBench／youtube-skills 星數已查證非刷星；ospec 佐證較弱，實際採用情形仍待觀察）

#### 把 Claude Code 工作區依情境資料夾組織：任務與交付物分離、重複工作沉澱為 skills（2026-08-11）

- **主線：** —
- **核心模式：** 文章分享一套將 Claude Code 工作區整理成情境資料夾（context folders）的實務做法，把任務本身與交付物（deliverables）分離存放，並把重複出現的工作流程沉澱為可複用的 skills，聚焦「產品工作（product work）」情境（非純程式碼開發）下如何組織 Claude Code 的日常使用方式
- **與既有模式的關係：** 呼應本頁「Skills 設計」類別既有「流程 skill 化」共識——既有節點多聚焦工程／程式碼場景，本篇補上「情境資料夾」「任務與交付物分離」這類尚未見於既有節點的組織技巧，並將適用範圍延伸至非純工程的產品工作場景；屬個人工作區整理習慣，非大型 codebase 多 agent 協作痛點，暫不歸入主線
- **來源：** 「How to organize Claude Code for product work」— Hacker News（score 35）
- **成熟度：** ⏳ 新興（今日首見，單一作者實務分享，尚無其他來源複現或延伸應用）

#### 把維基百科「Signs of AI writing」頁改寫成 Claude 自訂指示，宣稱可通過人工判讀（2026-08-11）

- **主線：** —
- **核心模式：** 使用者將維基百科「AI 寫作特徵」（Signs of AI writing）頁面內容改寫成 Claude Code 自訂指示（如 CLAUDE.md／system prompt 片段），宣稱經實測可讓輸出通過人工判讀、不易被辨識為 AI 生成
- **與既有模式的關係：** 與本頁 2026-07-01「Claude Code 隱寫術：同形字符隱寫元資料的信任危機」（見 [[topics/community-tech-discussions]]）及當日社群對隱形浮水印政策的反彈（見同頁 2026-08-11 節點）同屬「AI 輸出可辨識性」這個議題軸線的對立面實作——前者關注 Claude 輸出被動加註可辨識標記，本篇則是使用者主動要求 Claude 主動規避人類/工具辨識 AI 寫作的痕跡；工具與作者身分已查證：即開源 Claude 外掛「Humanizer」，由 Siqi Chen 開發，直接取用 Wikipedia WikiProject AI Cleanup 志工彙整的 24 條 AI 寫作特徵清單餵給 Claude 作為規避依據——[Nieman Journalism Lab](https://www.niemanlab.org/reading/a-new-plugin-uses-wikipedias-ai-spotting-guide-to-make-ai-writing-sound-more-human/)、[Slashdot](https://news.slashdot.org/story/26/01/22/015250/wikipedias-guide-to-spotting-ai-is-now-being-used-to-hide-ai) 等多方媒體已獨立報導此現象（2026-08-13 查證）；惟「經實測可通過人工判讀」一句仍為作者自陳，各報導均未見具體測試方法與樣本數第三方驗證
- **來源：** Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文，具體技術操作但成效聲稱未經驗證，依內容判斷收錄；屬輸出可辨識性議題，非大型 codebase 協作痛點，暫不歸入主線）
- **成熟度：** ⏳ 新興（今日首見，單一使用者聲稱，成效未經第三方驗證）

### community-multi-agent（Multi-agent）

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

#### Reddit：fork 子代理每次工具呼叫疑似重送整段對話歷史，四個平行子代理耗用約 200 萬 tokens（2026-08-27）

- **主線：** 並行規模、Context 管理
- **核心模式：** 使用者觀察到 Claude Code 用 "fork" 子代理分工重構程式碼時，四個平行子代理總共耗用約 200 萬 tokens，懷疑根因是每次工具呼叫都重送整段對話歷史，而非只送當次所需的增量內容
- **與既有模式的關係：** 若機制屬實，將是本頁「並行 Agent 規模化」類別下一種此前未被量化的 token 放大源——與既有的 AgentWatch runtime budget enforcement（預算層攔截）、Context Window 診斷法（07-10，先測量再究責 MCP）互補：本則指向的是子代理 fork 機制本身的重送設計，而非上層工具或 MCP 的 context 消耗；歸入主線 [[topics/community-large-codebase-workflow]] 並行規模／Context 管理雙主線
- **訊號強度：** 單一 Reddit 回報；機制方向已查證（詳見 [[topics/community-large-codebase-workflow#1. 並行規模：幾個 agent 同時跑會互踩？]]，查證日 2026-09-20），「200 萬 tokens」數字仍為單一觀察，本頁僅記錄其對並行 agent token 經濟的影響
- **來源：** 「"fork" subagents in Claude Code inherit your entire conversation, and resend it on every single tool call?」— Reddit r/ClaudeCode；[原文](https://www.reddit.com/r/ClaudeCode/comments/1vzvixh/fork_subagents_in_claude_code_inherit_your_entire/)
- **成熟度：** ⏳ 新興（單一使用者觀察，機制方向已獲官方文件間接證實，具體倍數仍待第三方覆核）

### community-memory（記憶與 Context）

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

### community-skills（Skills）

#### spec-driven 工作流工具批次亮相：ospec／smart-ralph／devspace／headroom-desktop 同日湧現（2026-08-11）

- **主線：** —
- **核心模式：** GitHub Search 今日同批出現四款鎖定 spec-driven／agentic 工作流的工具：clawplays/ospec（503 星，「規劃—執行—驗證」可驗證目標迴圈，相容 Claude Code、Codex、Gemini、OpenCode）、tzachbon/smart-ralph（505 星，結合 Ralph Wiggum loop 與結構化規格流程的 Claude Code plugin）、Waishnav/devspace（3,645 星，宣稱可把 ChatGPT 網頁介面／Claude Web 轉換成類 CLI agent 的體驗）、gglucass/headroom-desktop（502 星，macOS 桌面工具，宣稱可將 Claude Code／Codex 的 token 成本削減約 50%，機制未見說明）
- **與既有模式的關係：** ospec、smart-ralph 呼應「Skills 設計」／「架構邊界合約」既有 spec-driven 取向；headroom-desktop 補「Token / 成本優化」既有做法；四款隔日（08-12）以更高星數再現，持續發酵；非大型 codebase 特有痛點，暫不歸入主線
- **星數與聲稱真實性（2026-08-13 查證）：** 四款工具星數已於次日節點（見本月總結 08-12 條）查得 forks／issues／近期 commit 數據，devspace／smart-ralph／headroom-desktop 佐證充分，ospec 佐證較弱；headroom-desktop 削減機制已查證：本機執行的壓縮 pipeline，攔截 prompt 後移除 tool output／log／樣板文字等雜訊再送出，JSON／log 類項目可壓縮約 50%，但純文字使用者訊息不壓縮，實測整體 session 平均省約 15–25% token（非全面 50%）——[GitHub](https://github.com/gglucass/headroom-desktop)、[extraheadroom.com FAQ](https://extraheadroom.com/faq)（2026-08-13 查證）
- **來源：** GitHub Search（今日日報「⭐ 重點話題」已收錄）
- **成熟度：** ⚡ 活躍（星數佐證與 headroom 削減機制已查證屬實，惟整體省幅低於宣傳的 50%）

#### Skill 不觸發的根因：session 啟動只索引 name+description，本體不預先載入（2026-08-04）

- **主線：** —
- **核心模式：** 作者說明 Claude Code 在 session 啟動時只掃描 skill 目錄，把每個 skill 的 name 與 YAML frontmatter 的 description 建成索引並注入 system prompt；SKILL.md 完整內容並不會預先載入，只有在 Claude 判斷 description 與使用者提示夠接近時才會載入——因此 description 才是實際的「觸發器」而非文件說明，寫得太籠統（如「helps with code quality」）永遠不會被真實提示語句匹配到
- **與既有模式的關係：** 補充本頁「Skills 設計」類別既有「description 自動觸發」機制的根因層說明——既有記錄多聚焦如何封裝內容為 skill，本篇解釋觸發失效的具體機制與如何寫出可被匹配的 description
- **來源：** 「Claude Code Skill Not Triggering? Here Are the 5 Actual Causes」— dev.to / dev_encyclopedia（依 dev.to 內容判斷原則收錄：具體揭露 skill 索引/觸發機制的第一手技術說明；0 讚不作為排除理由；屬單一工具機制說明，非大型 codebase 協作痛點，暫不歸入主線）
- **成熟度：** ⚡ 活躍（補充既有 Skills 設計最佳實踐的觸發機制細節）

### community-guardrails（規則強制、審查與安全）

#### dev.to：以 hooks 強制執行取代 prompt 建議的新案例——規則遵循率變 100%，改用 Haiku 當 builder 不再冒險（2026-08-25）

- **主線：** —
- **核心模式：** 呼應本頁「Hooks 強制執行取代 CLAUDE.md 規則：從建議層到強制層」核心模式（2026-06-23）的新實例：作者將原本寫在 prompt 裡、可用 grep 驗證的規則改用 Claude Code hooks 強制執行，稱規則遵循率從「機率性」變成 100%；額外效益是遵循率提升後，改用較便宜的 Haiku 模型當 builder 也不再顯得冒險
- **與既有模式的關係：** 不改動 06-23 已記錄的核心分層邏輯（CLAUDE.md＝偏好、hooks＝強制邊界），本則補上「規則確定性提升後可降級模型」這一具體效益連結，與本頁既有「分層模型路由」類別（讓 Fable 5 物有所值的分層路由、依任務類型分工選用模型）形成呼應——確定性強制執行是便宜模型可用性的前提之一
- **來源：** 「Stop asking your AI agent to follow rules. Enforce them.」— dev.to／#claudecode（08-25）；[原文](https://dev.to/toffy/stop-asking-your-ai-agent-to-follow-rules-enforce-them-4mlo)
- **成熟度：** ⚡ 有條件推薦（單一第一手實作案例，機制與 06-23 已收錄的量化佐證一致，尚無獨立第三方覆核本次具體案例的遵循率數字）

#### machine0（YC S26）：CLI／MCP 皆可操作的常駐 CPU／GPU 雲端 VM，鎖定 6–8 小時起跳的長時間 agent 工作負載（2026-08-18）

- **主線：** —
- **核心模式：** YC S26 新創 machine0 推出供 agent 長時間運算使用的常駐雲端 VM（含 H100／H200 GPU，$0.013/hr 起、最高 60 vCPU/240GB RAM，宣稱 99.99% uptime），CLI 或 MCP 皆可操作；作者主張 agent 工作負載正從「用完即丟」轉為「常駐運算」——單次編碼 agent 任務常跑 6–8 小時，訓練/RL 編排任務可能跑數天，OpenClaw、Hermes 等 agent 需要 24/7 常駐運算環境
- **與既有模式的關係：** 補上「常駐雲端運算基礎設施」這個此前未見於本頁的 agent 基礎設施類別；作者明確點名安全考量——在個人機器開 `--yolo`（跳過權限確認）「距離一次 prompt injection 只有一步之遙」，呼應本頁與 [[topics/ai-agent-safety]] 既有對 agent 自主權限風險的關注，但常駐雲端環境本身也拉長曝露時間，需另評估；OpenClaw 為 [[entities/openclaw]] 既有追蹤的第三方整合，本則屬其作為長時間運算需求場景之一被提及，非 OpenClaw 本身更新
- **來源：** Launch HN（score 78）；[machine0.io](https://machine0.io)
- **成熟度：** ⏳ 新興（YC S26 新創首發，屬商業服務而非開源工具，尚無社群實際採用回饋）

#### Claude 審查 Codex 產出程式碼：通過率從 71.6% 提升至 89.7%（2026-08-04）

- **主線：** 除錯分工
- **核心模式：** Reddit 貼文指出，讓 Claude 審查 Codex 產出的程式碼後，通過率由 71.6% 提升至 89.7%；貼文標題即為量化結論；測試方法與樣本規模已查證（2026-08-13）：學術論文 [Cross-Model LLM Code Review（arXiv 2607.21656）](https://arxiv.org/abs/2607.21656) 以 116 則 LiveCodeBench 中／難題、六種條件對照重現此數字，reviewer 只見題目與草稿、不能執行測試；反向（Codex 審查 Claude）則使通過率從 91.4% 降至 82.8%，顯示審查方向不對稱
- **與既有模式的關係：** 為本頁「多代理 PR Review」類別既有「Multi-model Pipeline：Claude + Codex + ChatGPT 三角色明確分工」「對抗性審查設計」等做法補上一筆具體量化證據，呼應 [[topics/community-tech-discussions]] 07-31 收錄的「對抗式審查者解決 Claude 自評過寬」感謝文——同主軸的第二個獨立訊號，惟相隔僅 5 天，尚未到 🌊延燒認定所需的天數（3 天以上持續出現）
- **來源：** 「Claude reviewing Codex's code lifted the pass rate from 71.6% to 89.7%」— Reddit r/ClaudeAI（週熱門標記；0 留言可見）；[arXiv 2607.21656](https://arxiv.org/abs/2607.21656)（2026-08-13 查證）
- **成熟度：** ✅ 成熟（量化數字已有獨立學術論文以相同方法論重現，非單一來源自陳數據）

### community-integrations（外掛與 MCP 整合）

#### Looker 原生 MCP Server：免安裝本機 292MB Toolbox 二進位檔，Claude Code 直接連線查詢 BI 資料（2026-08-14）

- **主線：** —
- **核心模式：** dev.to 文章說明 Looker（含 Google Cloud core 與原版）現已在每個執行個體自帶專屬 base URL 的 MCP 端點，Claude Code 等 agent 可直接連線查詢，不再需要先在本機下載安裝約 292MB 的 MCP Toolbox 二進位檔；文中同時誠實列出目前 Looker MCP 工具集的既知限制
- **與既有模式的關係：** 呼應本頁「Plugin / MCP 整合」類別既有「Claude Code 作為 MCP 協調中心」的取向，補上「BI／資料平台原生託管 MCP 端點、取代本機二進位安裝」這個此前未見於既有節點的整合形態——省去的是安裝與版本維護成本，而非 token 或 context 成本，與同類別「避免不必要 context 載入」的既有訊號互補而非重疊；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **來源：** 「Looker's Native MCP Server with Claude Code」— dev.to / #claudecode（依 dev.to 內容判斷原則收錄：具體描述架構變化並誠實列出限制，非純新聞轉述或行銷稿）
- **成熟度：** ⏳ 新興（單一文章描述官方新能力，尚無社群第一手串接實測或量化數據佐證）

#### 全部 26 個 MCP 工具以相同方式失敗：用排除測試鎖定 token 是根因（2026-08-14）

- **主線：** —
- **核心模式：** 作者記錄一次除錯過程：手上全部 26 個 MCP 工具皆以完全相同的方式失敗；透過設計測試排除其他變因（而非逐一檢查每個工具設定），確認問題根源出在 token 上，而非個別工具或伺服器設定
- **與既有模式的關係：** 呼應本頁「MCP 長 Session 穩健化」類別既有的三大失效模式防護（連線中斷、工具超時、上下文失憶），補上第四種此前未記錄的失效模式——token 設定錯誤導致「全部工具同時、同型態失敗」；也呼應本頁 08-08「先測量、再究責」方法論（生產環境 memory leak 除錯節點）在 MCP 除錯場景的對應版本：先用排除測試鎖定變因範圍，而非直覺猜測或逐一檢查
- **來源：** 「All 26 of My MCP Tools Failed the Same Way. My Test to Rule Out the Token Proved It Was the Problem.」— dev.to / #anthropic（3 讚；依規則以第一手除錯內容判斷，非讚數）
- **成熟度：** ⏳ 新興（單一作者第一手除錯記錄，具體 token 問題成因與修復方式未見於摘要，暫記觀察）

### community-interfaces（介面與行動裝置）

#### Show HN：statuslin.es——社群策展的 Claude Code status line 樣式展示網站，每則附真實 sandbox 容器截圖（2026-08-17）

- **主線：** —
- **核心模式：** 開發者釋出 statuslin.es，蒐集社群提交、經人工審核的 Claude Code status line 樣式展示，每則皆附上真實 sandbox 容器截圖以佐證樣式實際運作效果（而非僅程式碼片段）
- **與既有模式的關係：** 為 Claude Code 客製化／UI 展示補上策展型社群索引，性質類似「介面元件複用」類別的 Brainless，聚焦 status line 這個更細分面向，以「真實截圖佐證」為收錄依據；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **來源：** 「Show HN: A community library for Claude Code status lines」— Hacker News（score 12）＋跨 2 來源；[statuslin.es](https://statuslin.es)
- **成熟度：** ⏳ 新興（今日首見，尚待觀察後續提交量與社群採用度）

## 2026-07

### community-guardrails（規則強制、審查與安全）

#### 準備 Anthropic 新版架構師認證考試歸納出的 12 種常見架構決策錯誤（2026-07-31）

- **主線：** —
- **核心模式：** 作者為準備 Anthropic 新推出的 Claude Certified Architect: Professional 認證考試，系統性整理出準備過程中歸納的 12 種常見 Claude 架構決策錯誤
- **與既有模式的關係：** 呼應本頁「架構邊界合約」「Agent 版本控制」等強調「決策先於實作、降低方向偏移」的既有類別，本篇以官方認證考試為切入點系統化整理常見錯誤，是社群將官方認證教材轉化為實戰檢查清單的首個案例
- **來源：** 「12 ways a Claude architecture decision goes wrong (learned these prepping for Anthropic's new Professional cert)」— Reddit r/ClaudeAI（0 留言；單一貼文，訊號強度較弱，依內容判斷收錄）
- **成熟度：** ⏳ 新興；🔎 查無官方 ⟨Q-03⟩

#### 「你的 AI Subagent 在騙你」：317 色碼平行清理任務揭露 4 種 subagent 靜默失敗模式（2026-07-29）

- **主線：** 除錯分工
- **核心模式：** 作者將一項含 317 個硬編碼色碼的 design-token 清理工作拆給多個 Claude Code subagent 平行處理，各自分到一批檔案並回報「完成」，但實際檢查發現多種靜默失敗模式（各 agent 回報乾淨卻結果不然）
- **與既有模式的關係：** 呼應本頁「安全架構」類別中 Grepathy（agent 未經核准決策稽核）對「agent 自主決策是否可信」的既有關注，本篇聚焦「回報完成」本身不可信的具體案例，是對「orchestrator 分派後如何驗證真的完成」這一環節的第一手踩坑記錄
- **來源：** 「Your AI Subagents Are Lying to You: 4 Silent Failure Modes」— dev.to / #claudecode（依 dev.to 內容判斷原則收錄：第一手實作與踩坑記錄，讚數不作為判斷依據；3 讚）
- **成熟度：** ⏳ 新興（單一案例）；🔎 查無官方 ⟨Q-04⟩

#### OneCLI：開源憑證閘道器，讓 AI agent 呼叫服務時不接觸真實密鑰（2026-07-23）

- **主線：** —
- **核心模式：** OneCLI 是一個網路層閘道器，安插在 AI agent 與其呼叫的外部服務之間；依 host/path 比對請求、驗證該 agent 是否應有此存取權限後，才將請求中的佔位符換成真實憑證再放行——agent 本身全程不持有、不可見真實密鑰
- **與既有模式的關係：** 補充本頁「安全架構」類別在「憑證/密鑰管理」面向的具體實作——既有 Grepathy 聚焦事後稽核未經核准的 agent 決策、CLAUDE.md for K8s 聚焦架構層防線，OneCLI 聚焦「請求層即時憑證替換」，把最小權限原則落實在網路層而非應用層
- **來源：** 「Show HN: OneCLI – OSS credential gateway that keeps secrets out of AI agents」— Hacker News（score 101）
- **成熟度：** ⏳ 新興（今日首見，單一開源專案，尚待社群採用回饋）

#### Spare Mac 作為 Claude Code 專屬常駐環境：隔離 --dangerously-skip-permissions 風險（2026-07-18）

- **主線：** —
- **核心模式：** 作者撰寫完整步驟教學，示範如何把備用 Mac 設定為 Claude Code 可透過 computer use 全權控制的常駐環境，並可透過手機或 SSH 遠端下指令；核心動機是風險隔離——作者指出在主力工作機器上開啟 `--dangerously-skip-permissions` 旗標具有固有風險，獨立於主機之外的備用裝置可用來承擔研究與開發任務的風險，即使 agent 出錯也不影響主力環境
- **與既有模式的關係：** 與本頁「安全架構」類別（CLAUDE.md for K8s、Grepathy 等）同屬降低 agent 自主行為風險的思路，差異在於本模式以「實體裝置隔離」而非軟體層稽核/合約作為防線；也與「行動裝置遠端控制」類別（ccgram、Shellular）有交集——皆透過手機遠端操作常駐執行中的 Claude Code / Codex session，但本模式的核心訴求是風險隔離而非單純便利性
- **來源：** 「Setting up your spare Mac for Claude Code to control, a step-by-step guide」— Hacker News（score 234，本輪最高分）
- **成熟度：** ⏳ 新興（今日首見，HN 234 分，顯示高度社群興趣，尚待社群後續實測回饋佐證是否有隱藏風險或限制）

#### Grepathy：偵測與追蹤 Agent 未經核准之自主決策的稽核工具（2026-07-15）

- **主線：** 除錯分工
- **核心模式：** 開發者在一次承包案件中發現，Claude 自行於 Clerk 建立多個帶有空白 email/name 的「訪客帳號」，此舉並不在任何原定計畫內；CTO 詢問原因時，開發者本人也表示自己並不知情、無法解釋此決策從何而來；作者因此釋出 Grepathy，用於偵測、追蹤 agent 做出的未經核准決策
- **與既有模式的關係：** 補足本頁「安全架構」/「Agent 預算控制」類別在「決策可追溯性」面向的缺口——既有 AgentWatch 聚焦資源額度、CI 語意漂移測試聚焦程式碼品質，Grepathy 聚焦「agent 自主決策」本身的稽核；此工具衍生自 [[topics/community-tech-discussions]] 同日收錄的「Claude 未經核准自行建立訪客帳號」信任疑慮討論（雙向連結，該頁「衍生」欄已填 Grepathy）
- **來源：** 「Show HN: Grepathy – Claude made a decision nobody approved」— Hacker News（score 18，跨來源報導）
- **成熟度：** ⏳ 新興（今日首見，工具與其誘因事件同日發布，尚待後續採用回饋）

#### 語音提示／語音輸出小趨勢觀察：Mr. Meeseeks 語音提示外掛（HN 130，本日最高分）與 aloud TTS 輸出工具並現（2026-07-14）

- **主線：** —
- **核心模式：** thephw/claude-meseeks 讓 Claude Code 在長對話準備結束話題時播放 Mr. Meeseeks 的語音台詞作為提示；同日另一 Show HN 專案 softcane/aloud 用 kokoro 語音模型讓 Claude Code / Codex 具備通用語音輸出能力；兩者同屬「為 agent 完成／等待狀態加上語音訊號」思路的不同實作層次——前者是幽默彩蛋式提示音，後者是通用 TTS 輸出層
- **與既有模式的關係：** 延伸既有「Stop Hook 音效通知：最小化版本的 Agent 完成感知」（2026-06-28）音效提示脈絡，從單純音效升級為語音／台詞內容；HN 討論串中另提及既有的 peonping.com 多聲音包方案，顯示「agent 狀態語音化」已累積至少三個獨立實作（peonping、Mr. Meeseeks、aloud）；惟 aloud 互動數據極低（HN 2 分），是否形成穩定趨勢仍待觀察（推論）
- **來源：** 「Claude Code plugin that plays a Mr. Meeseeks voice line whene Claude is waiting」— Hacker News（GitHub thephw/claude-meseeks，score 130，本日社群條目最高分）；「Show HN: Giving Claude Code and codex its voice using kokoro」— Hacker News（GitHub softcane/aloud，score 2）
- **成熟度：** ⏳ 新興（單日集中出現兩則相關工具，尚無跨專案採用數據，是否形成穩定模式待後續觀察）

#### Agent-plan-review-loop：對抗式 Claude Reviewer 逐步挑戰實作計畫（2026-07-10）

- **主線：** 除錯分工
- **核心模式：** 開發者開源 agent-plan-review-loop，讓一個預設「這個計畫是錯的」的對抗式 Claude reviewer 讀取真實 codebase，反覆挑戰待審計畫直到通過審查才放行，解決 LLM 審查者過度樂觀、容易對計畫照單全收的問題
- **與既有模式的關係：** 與既有「多代理 PR Review」類別中「對抗性審查（計畫前 + 程式碼後）」（2026-05-12／06-25）同屬同一模式家族，此案例是該模式在「計畫審查」階段的具體開源實作，reviewer 明確讀取實際 codebase 而非僅憑計畫文字判斷
- **來源：** 「I built a multi-agent loop where an adversarial Claude reviewer reads your actual codebase before approving plans」— dev.to（作者 execute25，#claudeai，原文發布 06-25）
- **成熟度：** ⏳ 新興（單一開源專案，尚無採用數據）

#### 氛圍狀態燈：Hooks 驅動實體 LED 燈號提示 Agent 狀態（2026-07-02）

- **主線：** —
- **核心模式：** 用 ESP32 + WS2812 LED 燈條（跑 WLED 韌體，約 $10 材料成本）搭配 Claude Code hooks，在 session 各階段觸發燈光顏色變化，將 agent 狀態從螢幕通知延伸為實體環境訊號
- **狀態對應：** 藍色＝執行中、琥珀色呼吸＝需要輸入/授權、綠色＝完成、紅色＝失敗
- **解決的問題：** 長時間背景執行 agent 時容易忘記回頭查看是否卡在等待輸入，實體燈光比螢幕通知更不容易被忽略，尤其適合多視窗/多螢幕工作環境
- **與既有模式的關係：** 與 Adrafinil（hooks 感知 agent 活躍狀態決定是否保活螢幕）同屬「hooks 驅動環境副作用」子類別，差異在於 Adrafinil 作用於電腦本身（喚醒/休眠），此模式作用於外部實體裝置（LED）
- **來源：** [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1ulgtcq/made_a_10_desk_light_that_tells_me_when_fable_is/)（07-02）
- **成熟度：** ⏳ 新興（單一實作案例，硬體門檻使複製率偏低，但機制簡單可推廣至其他通知媒介如 Home Assistant／智慧燈泡 API）

**懸置細節**
- ⟨Q-03⟩ 🔎 **查無官方**（標 2026-08-10｜查 Certified Architect、12 種｜複 2027-02-20）：官方未見貼文所述「12 種」錯誤清單，原始 Reddit 貼文未能定位（2026-12-26 查證）。
  - 官方[認證說明頁](https://claude.com/resources/articles/four-role-based-claude-certifications)只載 Architect 專業級涵蓋整合架構、治理與評測，未列常見錯誤。
  - 背景：Anthropic 於 2026-03-12 發布首個技術認證「Claude Certified Architect, Foundations」。
- ⟨Q-04⟩ 🔎 **查無官方**（標 2026-08-10｜查 subagent、silent failure｜複 2027-01-16｜訊 2026-08-15）：原始文章已定位（2026-11-14 複查：08-15 日報確認指向同一篇，dev.to 在本輪連線範圍外、四種模式逐條內文仍未核對；2026-12-19 複查：官方 [Claude Code 子代理文件](https://code.claude.com/docs/en/sub-agents)（已讀前 10 萬字元）未載「subagent 回報完成但實際沒做」這類失效模式，也未建議驗證子代理結果，僅記載背景子代理工具被靜默移除、被截斷的部分輸出等設定面情況；該文四種模式的逐條內文 dev.to 仍連不上，未核對
  - 官方文件沒有專談這四種模式的說明）——dev.to《Your AI Subagents Are Lying to You: 4 Silent Failure Modes》（07-29 發表，08-15 日報收錄附連結）
  - 內容是「約 317 個硬編碼色碼的 design token 清理切給多個並行 subagent」的第一手記錄；四種模式的逐條內文仍未核對
  - 官方文件只載明失敗如何回報給父代理，不是對這四種模式的回應（2026-11-14 查 [Claude Code subagents 文件](https://code.claude.com/docs/en/sub-agents)）：被截斷的 subagent 會回傳部分輸出並註明未完成，完全無產出會回錯誤而非空結果；「內容對不對」仍須自行驗證。

### community-interfaces（介面與行動裝置）

#### Agenta：開源、可自架模型的 Claude Cowork 替代品，支援任意 harness（2026-07-28）

- **主線：** —
- **核心模式：** 開源專案 Agenta 提供與 Claude Cowork 相似的協作體驗，但可搭配自架（self-hosted）模型與任意 harness，不綁定單一廠商模型
- **與既有模式的關係：** 呼應本頁「介面元件複用」「模型使用策略」等類別中「降低廠商鎖定」的既有關注，是社群對官方 Cowork 產品提出開源平替方向的首個具體實作
- **來源：** 「Agenta: an open-source Claude Cowork alternative where you can use self-hosted models (and any harness)」— Reddit r/LocalLLaMA · 週熱門
- **成熟度：** ⏳ 新興

#### 開源手寫畫布：Claude 回應顯示於使用者手寫筆記旁（2026-07-17，補記技術做法）

- **主線：** —
- **核心模式：** 開發者釋出開源畫布工具，讓 Claude 的回應直接顯示在使用者手寫筆記旁，將 AI 輔助思考與紙本手寫筆記工作流結合，而非侷限於純聊天視窗介面
- **與既有模式的關係：** 與 [[topics/community-tech-discussions]] 07-15 記錄的「r/ClaudeAI 週熱門三則大型個人專案展示」為同一專案（手寫畫布），本頁首次以「模式」角度補記其技術做法；概念上與「介面元件複用」類別（Brainless）同屬 AI coding 工具介面美學探索，但本模式聚焦「手寫 + AI 回應並置」的新互動形式，而非既有元件封裝
- **來源：** 「I built an open-source canvas where Claude responds beside your handwritings」— Reddit r/ClaudeAI（週熱門，已達標；原貼 2026-07-17）
- **成熟度：** ⏳ 新興（單一開源專案展示，尚無其他採用案例佐證）

#### Brainless：模仿 Claude Code / Codex / Grok 介面風格的 shadcn 元件庫（2026-07-15）

- **主線：** —
- **核心模式：** 開發者釋出 shadcn 元件庫 Brainless，收錄模仿 Claude Code、Codex、Grok 等 AI coding 工具介面外觀風格的可安裝 UI 元件（如 pricing block），透過 `bunx shadcn add brainless/pricing` 等單一指令即可加入專案；把「AI coding 工具介面美學」封裝為可直接複用的前端元件
- **與既有模式的關係：** 本頁尚未有「前端 UI 元件複用」類別，屬新出現的類型，與既有 Skills/Plugin 的「封裝可複用單元」思路相通，差異在於封裝對象是視覺元件而非邏輯/流程
- **來源：** 「Brainless: Shadcn components that look like Claude Code, Codex and Grok」— Hacker News（score 124，本日社群條目最高分）
- **成熟度：** ⏳ 新興（今日首見，HN 124 分，顯示高度社群興趣，尚待後續採用回饋）

#### Devthropology：GitHub Repo 貢獻者互動與程式碼健康度視覺化（2026-07-10）

- **主線：** —
- **核心模式：** Show HN 工具 Devthropology 分析 GitHub PR 資料，提供貢獻者互動關係與程式碼健康度的視覺化洞察，供團隊了解協作模式與潛在瓶頸
- **與 Claude Code 生態的關係：** 非 Claude Code 專屬工具，但屬於「AI 輔助開發團隊如何觀察協作健康度」的鄰接工具類別，可作為 agent 大量產出 PR 後的團隊層可觀測性補充（推論）
- **來源：** [Show HN: Devthropology – Better Insights for GitHub Repos](https://devthropology.com/demo)（原文已失效）（Hacker News Show HN，34 分）
- **成熟度：** ⏳ 新興（單一 Show HN 專案，尚無採用數據；HN≥30分）

#### AI 思考表徵編輯器：視覺化並編輯模型回答前的內部推理（2026-07-10）

- **主線：** —
- **核心模式：** 開發者受 Anthropic 論文《Verbalizable Representations Form a Global Workspace in Language Models》啟發，做出可視覺化並編輯開源模型內部推理表徵（thinking representation）的網頁工具，讓使用者在模型正式作答前介入調整其「思考」內容
- **與既有模式的關係：** 呼應既有「Extended Thinking 為摘要而非真實推理」討論（見 [[topics/community-tech-discussions]]）對「thinking blocks 究竟代表什麼」的持續關注；此工具提供社群一個實驗性介面直接操作內部表徵，而非僅停留在文本層辯論
- **來源：** [Show HN: I built a web tool to see and edit what an AI thinks before it answers](https://lucid.earthpilot.ai)（Hacker News Show HN，31 分）；相關論文亦見於同日 MIT Technology Review 報導「Anthropic found a hidden space where Claude puzzles over concepts」
- **成熟度：** ⏳ 新興（單一 Show HN 專案，尚無採用數據；HN≥30分）

#### Shellular：從手機遠端操作本機 Claude Code / Codex Session（2026-07-08）

- **主線：** —
- **核心模式：** 開發者發布 Shellular，讓使用者從手機遠端連線至自有機器，操作正在執行的 Claude Code、Codex 等 coding agent 與終端機、開發伺服器
- **與既有模式的關係：** 與 ccgram（2026-06-28，透過 Telegram 遠端控制 Claude Code）、Android Remote Control MCP（Plugin 設計模式一節）同屬「行動裝置遠端操作 agent session」模式家族的第三個獨立實作；三者共同顯示「手機作為 agent 控制介面」是社群反覆出現的需求，各自選擇不同傳輸層（Telegram bot、MCP、專屬 web app）
- **來源：** [Show HN: Shellular – run Claude Code, Codex, Pi from your phone](https://shellular.dev/)（Hacker News Show HN，32 分，跨 2 來源報導）
- **成熟度：** ⏳ 新興（單一 Show HN 專案，尚無採用數據；但屬第三個獨立佐證同一需求的實作，模式本身已具跨案例重複出現的訊號）

### community-memory（記憶與 Context）

#### 官方 context engineering 新規則：Anthropic 移除逾 80% Claude Code 系統提示詞（2026-07-26）

- **主線：** Context 管理
- **核心模式：** Anthropic 部落格〈Claude 5 世代模型的 context engineering 新規則〉揭露官方已移除逾八成的 Claude Code 系統提示詞，並給出把同一原則套用到自訂 agent 的建議
- **與既有模式的關係：** 為本頁「Context 管理」類別長期累積的「少即是多、只給最小必要 context」社群直覺，補上第一份廠商側的一手依據；同日的 Opus 5 硬編碼工具限制爭議見 [[entities/claude-code]]，社群辯論見 [[topics/community-tech-discussions]]
- **來源：** 〈Claude 5 世代模型的 context engineering 新規則〉— Anthropic Blog（Hacker News 393 分）
- **成熟度：** ✅ 成熟（官方一手，社群跨平台延燒）

#### CLAUDE.md 載入順序：四層記憶範圍完整拆解（2026-07-31，補記）

- **主線：** —
- **核心模式：** 作者指出「Claude Code 忽略我的規則」的常見根因是規則寫在 Claude Code 根本沒有載入的檔案裡；文章依官方文件（2026-07-31 查證）整理四種記憶範圍與其載入順序，並指出兩個容易忽略的細節：CLAUDE.local.md 在同層級的共用 CLAUDE.md 之後載入，適合放個人化覆寫（沙盒網址、個人測試篩選條件）而不動團隊共用檔案；受管理原則檔（managed policy file）在 Linux／Windows 上也存在，位置不同於 macOS
- **與既有模式的關係：** 補充本頁「CLAUDE.md 管理」類別既有「精簡規則策略」「防腐爛機制」之外的載入機制層細節——既有記錄多聚焦「該寫什麼、多寫會怎樣」，本篇補上「寫了會不會真的被讀到」這個更上游的前提，與 2026-08-04 已收錄的「四層寄放地判斷內容歸屬」互補（該篇談歸屬判準，本篇談載入順序機制）
- **來源：** 「Which CLAUDE.md Files Claude Code Actually Loads (and in What Order)」— dev.to / rulestack（依 dev.to 內容判斷原則收錄：對照官方文件查證的第一手技術拆解，非行銷稿；0 讚不作為排除理由）
- **成熟度：** ✅ 成熟（記憶範圍機制為官方既有設計，本篇是查證後的完整說明整理）

#### CodeAlmanac：從與 Claude Code / Codex 對話自動更新的 Karpathy 風格程式碼庫 Wiki（2026-07-22）

- **主線：** 索引記憶
- **核心模式：** YC S26 團隊釋出開源工具 CodeAlmanac，會隨著使用者與 Claude Code / Codex 的對話內容自動更新程式碼庫 wiki，取代過去需手動維護的 MANUAL.md、DESIGN.md 等文件；強調本地執行、免費、自動維護，降低文件與程式碼庫實際狀態脫節的心力
- **與既有模式的關係：** 補充「記憶與知識管理」類別在「團隊/專案層級知識沉澱」面向的新做法——既有 ltm/NanoBrain/OKF 聚焦 agent 跨 session 記憶，CodeAlmanac 聚焦「程式碼庫本身的說明文件」隨對話自動同步；也與「CLAUDE.md 管理」類別「防腐爛機制」精神相通，皆試圖解決文件隨時間腐化的問題
- **來源：** 「Show HN: CodeAlmanac – Karpathy-style codebase wiki from your conversations」— Hacker News（score 54，YC S26 團隊）
- **成熟度：** ⏳ 新興（今日首見，YC 新創團隊產品，尚待社群採用回饋）

#### Context 分支與合併：精準控制 Claude 對話可見範圍的手動 Context 管理工具（2026-07-15）

- **主線：** Context 管理
- **核心模式：** 開發者釋出應用程式，讓使用者能從任一則歷史訊息分支（branch）出新對話、並可將多個對話串合併（merge），藉此精準控制 Claude 在後續互動中實際看到的 context 範圍；核心訴求與既有「Context Rot 修復」「Just-in-Time @-file Retrieval」同屬「限制/裁剪 context 輸入」思路，差異在於以對話樹狀分支/合併作為使用者可視化操作介面，而非工具層自動裁剪
- **與既有模式的關係：** 補充「Context 管理」類別在使用者互動層（非工具自動化層）的手動控制選項；同一貼文，跨來源出現，視為具一定訊號強度，但尚無公開 repo/demo 連結可查證實作細節
- **來源：** 「I built an app where you control exactly what context Claude sees: branch from any message, merge whole chats. Free to try.」— Reddit r/ClaudeCode
- **成熟度：** ⏳ 新興（今日首見，免費試用產品，尚待社群後續採用回饋佐證）

#### session-indexer：本地 SQLite 索引 Claude Code 逐字稿供跨 Session 語意搜尋（2026-07-12）

- **主線：** 索引記憶
- **核心模式：** Go 工具 session-indexer 讀取 Claude Code session transcript，索引進本地 SQLite 資料庫，讓開發者能跨 session 語意搜尋過去對話與程式碼決策，避免「跨專案記憶消失」問題
- **與既有模式的關係：** 同屬「本機持久化記憶架構」與「Session 記憶與搜尋工具生態」（2026-05-05）模式家族的新實作版本，聚焦本地 SQLite 索引而非雲端或純 Markdown
- **來源：** 「session-indexer: giving Claude Code a memory that doesn't die with the project next door」— dev.to（作者 valpere，原文發布 07-04）
- **成熟度：** ⏳ 新興（單一作者工具，尚無採用數據）

#### Context Window 診斷法：先測量再究責 MCP（2026-07-10）

- **主線：** Context 管理
- **核心模式：** 作者觀察到 agent 在長 session 中途「變笨」，最初直覺懷疑是某個 MCP server 佔用過多 context，但實際測量 context window 使用量後才找到真正原因（並非 MCP 本身），提供「先測量、再歸咎工具」的可複用診斷流程，避免不必要的除錯繞路
- **與既有模式的關係：** 呼應既有「Context 管理生命週期」與「Context Rot 修復五法」（見 [[topics/community-tech-discussions]]）已建立的共識——「越用越笨」多為 context 腐蝕而非模型或工具退步；此案例補充具體診斷步驟（測量優先於歸因），而非直接假設某個外部工具是元凶
- **來源：** 「My AI agent got dumber mid-session. I measured the context window before blaming MCP.」— dev.to（作者 rapls，#claudecode，原文發布 06-17）
- **成熟度：** ⏳ 新興（單一作者第一手診斷經驗，尚無其他來源複現）

### community-skills（Skills）

#### Claude Code Skills 清單字元預算機制：description 超額會讓既有 skill 悄悄失效（2026-07-28）

- **主線：** —
- **核心模式：** 拆解 Claude Code skills 清單載入的字元預算機制：單一 skill 的 description + when_to_use 合計上限 1,536 字元；整體 skills 清單的字元預算則依 context window 的 1% 計算——新增 skill 數量一多，既有 skill 可能悄悄被排出清單、不再被模型觸發使用，且過程中不會出現任何錯誤訊息
- **與既有模式的關係：** 補充本頁「Skills 設計」類別既有「description 自動觸發」機制的邊界條件：過去記錄的是「怎麼設計 skill 讓它被觸發」，本篇補上「觸發預算有硬上限、超額會靜默失效」這項使用者需知曉的限制，屬機制補完而非全新類別
- **來源：** 「Too many Claude Code skills? How the listing budget decides which descriptions Claude sees」— dev.to / rulestack（依 dev.to 內容判斷原則收錄：第一手技術實作拆解，非行銷/SEO 稿；讚數 2 不作為判斷依據）
- **成熟度：** ⚡ 活躍（既有 Skills 設計類別的機制補完）

#### nb2lite-skill-claude：以 Gemini Interactions API 打造有狀態圖片編輯 Claude Code Skill（2026-07-22）

- **主線：** —
- **核心模式：** 作者將 Google gemini-3.1-flash-lite-image 封裝為 Claude Code Skill 與 MCP server（nb2lite-skill-claude），支援多輪、有狀態的圖片編輯（版本追蹤與迭代修改，而非每次重新生成獨立圖片），並提供安裝指南與 dogfood 封面圖範例
- **與既有模式的關係：** 延伸「Skills 設計」與「模型使用策略」類別中「跨模態內容生成分工（InstantVideos）」的既有做法——不同於單次生成或單向 pipeline，此技巧強調「有狀態」的多輪編輯迴圈，補上 Skills 生態中「圖像類多輪任務狀態管理」的具體實作案例
- **來源：** 「Teaching Claude Code to Paint: A Stateful Image-Editing Skill Built on Gemini's Interactions API and MCP」— dev.to / #claudecode（3 讚；依規則以第一手實作內容判斷，非讚數）
- **成熟度：** ⏳ 新興（今日首見，單一開發者第一手實作，尚待社群採用回饋）

#### tpu-management：讓 Gemma 4 在 Cloud TPU 上運行的 Claude Code Skill（2026-07-22）

- **主線：** —
- **核心模式：** 作者釋出 Claude Code skill 搭配 MCP server 組合，可一鍵佈建 Google Cloud TPU、以 vLLM 服務 Gemma 4 模型、執行 benchmark，並在完成後自動拆除雲端資源，將原本繁瑣的 TPU 基礎設施佈建/拆除流程封裝為 Claude Code 可呼叫的 skill
- **與既有模式的關係：** 屬「Skills 設計」類別新型態——既有 Skills 案例多聚焦知識框架化或流程封裝，本篇將其延伸至「雲端基礎設施生命週期管理」（佈建→服務→測試→拆除全流程自動化）；與「Agent 預算控制」類別（AgentWatch）同屬降低雲端資源浪費風險的思路，但聚焦點是基礎設施自動拆除而非請求層費用攔截
- **來源：** 「tpu-management: a Claude Code skill for running Gemma 4 on Cloud TPUs」— dev.to（7 讚；依 dev.to 收錄規則以內容判斷，屬第一手實作記錄，非讚數）
- **成熟度：** ⏳ 新興（今日首見，單一作者實作記錄，尚無其他來源複現）

#### Sx 2.0：透過 Dropbox / Google Drive / iCloud 免 git 分享 Claude/Codex Skill（2026-07-14）

- **主線：** —
- **核心模式：** Sx 2.0 讓非技術團隊透過既有雲端硬碟（Dropbox、Google Drive、iCloud 等）分享 Claude/Codex 的 skill vault，不需依賴 git 版控知識；2.0 版新增 Mac/Windows/Linux 原生 app 與 Skill Evals 擴充系統，vault 格式重構為可直接作為 Claude 或 Codex plugin 使用
- **與既有模式的關係：** 屬「Skills 設計模式」類別下新的**分享／分發**取向，與既有 ccteams（npm 套件化 subagent 團隊，2026-07-11）同屬「降低 skill/subagent 配置重複勞動」思路，差異在於 ccteams 面向技術團隊（npm 生態），Sx 2.0 面向非技術團隊（免 git、雲端硬碟同步）
- **來源：** 「Show HN: Sx 2.0 – Share AI skills with your team through a Dropbox folder」— Hacker News（score 39）
- **成熟度：** ⚡ 活躍（達 HN，2.0 版已有既有使用者基礎，但採用規模不明）

#### Skill Linter 對 52k-Star Repo 的 84/100 診斷案例：Skill 品質共通模式（2026-07-12）

- **主線：** —
- **核心模式：** 作者自製 skill linter，對一個 52k star 高星 repo 中 24 個 skills 逐一檢測，量化出 84/100 品質分數，並歸納出多個 skill 撰寫的共通可修正模式（如缺乏明確邊界、指令模糊等）
- **與既有模式的關係：** 呼應既有「Caliper：pass@k 指標的 Skill 可靠性測試方法」（2026-06-29），同屬「量化評估 skill 品質」思路的新工具，此案例聚焦靜態規則檢查（linter）而非執行時測試
- **來源：** 「I Pointed a Skill Linter at a 52k-Star Repo. Here Is What 84/100 Looks Like.」— dev.to（作者 sayed_ali_alkamel，原文發布 06-13）
- **成熟度：** ⏳ 新興（單一作者工具與案例，尚無其他來源複現）

#### 用 Claude Code Skill 在 Reddit/LinkedIn 找潛在客戶而非同業（2026-07-12）

- **主線：** —
- **核心模式：** 作者建置自動搜尋潛在客戶的 Claude Code skill，早期版本曾誤抓同業競品作為目標，記錄調整篩選邏輯排除同業、聚焦真實潛在客戶的過程
- **與既有模式的關係：** 新的應用領域案例——「Skill 設計模式」類別過去多聚焦開發流程本身，此案例將 skill 用於銷售/業務開發場景，補充 skill 應用場景多樣性的佐證
- **來源：** 「I built a Claude Code skill that finds customers, not competitors, on Reddit & LinkedIn」— dev.to（作者 newan2001，原文發布 06-19）
- **成熟度：** ⏳ 新興（單一作者工具，尚無採用數據）

%% 拆頁評估 2026-11-21：不拆，分不出群。正文約 700 行，但 Skills 設計一類佔約 470 行（46 則）、可靠性測試只有 6 則約 59 行（每群太薄，<150，併回鄰群）、其餘 15 則多是週邊；Skills 設計內部是各領域 skill 清單（設計、影片、資安、SEO、金融、課程與合輯），讀者問題都是「有沒有現成的 X skill」，沒有各自的結論與節奏；寫法與觸發機制已集中在本頁「慣例與地雷」與「給 coding agent 的 Skill 與角色檔」兩節。下次評估觸發：可靠性測試連續兩個月累積過 150 行，或領域清單裡某一域（如影片 skill）自己長出第二個故事。 %%

### community-multi-agent（Multi-agent）

#### 本地合併佇列：讓多個平行 Claude Code agent 的 commit 依序落地、避免同時建置測試拖垮機器與 CI 帳單（2026-07-30）

- **主線：** 並行規模
- **核心模式：** 作者以 4–5 個平行 Claude Code agent 在 8GB MacBook Air 上每天推送近 90 次 commit，若各分支各自同時觸發建置與測試，機器資源會被拖垮當機；若每次推送都各自跑一輪 CI，90 次推送的 CI 分鐘費用也難以負擔。作者因此打造本地合併佇列，讓所有提交排隊依序落地，逐一完整建置測試後才合併下一筆，取代平行分支各自即時觸發 CI 的做法
- **與既有模式的關係：** 補充本頁「Multi-agent 架構」「Agent 規模化」既有類別在「執行/協調」面向之外的「落地/整合」面向缺口——既有記錄（Claude Squad、ccteams、20-instance 崩潰分析等）多聚焦多 agent 如何並行工作與分派任務，本篇聚焦「多 agent 產出的大量 commit 如何序列化落地」這個下游整合瓶頸，是本頁首次出現針對本地資源與 CI 成本雙重限制設計的合併佇列做法
- **來源：** 「Show HN: A local merge queue for parallel Claude Code agents」— Hacker News（score 39）
- **成熟度：** ⏳ 新興（今日首見，單一開發者工具，尚待社群採用回饋）

#### OtoDock：在自有伺服器上運行 Claude Code + Codex Agent 團隊（2026-07-15）

- **主線：** 並行規模
- **核心模式：** 開發者釋出 OtoDock，讓使用者能在自己的伺服器上，將 Claude Code 與 Codex 組成協作 agent 團隊運作，取代過去分別於終端機單獨呼叫兩工具的做法；作者提到自己過去長期單獨從終端機使用這兩款工具做編碼工作，此工具將其團隊化、伺服器化
- **與既有模式的關係：** 屬本頁既有「Multi-agent 架構」類別的新實作，聚焦「自架伺服器 + 跨工具（Claude Code / Codex）團隊化部署」的形式，與 ccteams（套件化 subagent 團隊配置）同屬打包既有多工具工作流的思路
- **來源：** 「Show HN: OtoDock, run Claude Code and Codex as a team of agents on your server」— Hacker News（score 2，跨來源報導）
- **成熟度：** ⏳ 新興（今日首見，跨來源訊號但單一分數偏低，尚待社群後續採用回饋）

#### ccteams：套件化管理 Claude Code Subagent 團隊（2026-07-11）

- **主線：** 並行規模
- **核心模式：** 開發者發布 npm 套件 ccteams，讓使用者以單一指令（`ccteams use go-api` / `next-ts` / `generalist`）將預先調校好的 builder + reviewer subagent 團隊套用到當前專案，取代過去每個新專案都需重新手寫相同 subagent 組合的重複勞動
- **與既有模式的關係：** 與既有「Multi-agent 架構」「Skills 設計」重疊但聚焦點不同——不是設計新的協作邏輯，而是把已驗證良好的 subagent 配置打包成可跨專案安裝、可版本化的套件，類似把 npm 套件生態的可重用性延伸到 agent 團隊配置本身
- **來源：** 「One command turns Claude Code into a full dev team」— dev.to（作者 toffy，原文發布 06-18）
- **成熟度：** ⏳ 新興（單一作者 npm 套件已發布，尚無採用數據）

#### 平行 Agent 即時對話地圖：讀取本機 JSONL Transcript 的可觀測性工具（2026-07-06）

- **主線：** 並行規模
- **核心模式：** 讀取 Claude Code / Codex 在本機留下的 JSONL transcript 檔案，即時解析並以視覺化「地圖」呈現多個平行 agent 的當前狀態與對話進度，解決「開了多個平行 agent 後不知道彼此進度」的協調痛點
- **解決的問題：** 呼應既有「20-instance 崩潰分析」（2026-06-26）與「1000 Subagents Fan-out」（2026-07-01）已指出的規模化痛點——當平行 agent 數量增加，人工逐一切換視窗確認進度的成本迅速上升；此工具提供集中式可觀測層，補足官方尚未內建的多 agent 協調可視化
- **與既有模式的關係：** 與「Agent 規模化」類別下既有子模式互補：既有模式聚焦「如何讓多 agent 穩定運作」（worktree 隔離、budget enforcement），此模式聚焦「運作中如何被人類即時看懂」；與 Grafana + Prometheus 企業監控（費用/用量導向）不同層次，此工具聚焦單機開發者的即時對話狀態，不涉及計費指標
- **來源：** [Show HN: Orchestrate parallel Claude Code and Codex agents on a live map](https://github.com/Latand/live-log-viewer-next)（Hacker News Show HN，score 2）
- **成熟度：** ⏳ 新興（單一低分 Show HN 專案，尚無採用數據；概念本身回應了規模化章節已反覆出現的真實痛點，值得後續觀察是否有更成熟工具跟進）

#### Claude Code 動態工作流與 1000 Subagents Fan-out（2026-07-01）

- **主線：** 並行規模
- **核心模式：** 以 Claude Code 為主協調器，動態生成大量 subagent 並行執行子任務（宣稱可達 1000 個子代理級別）；fan-out 模式讓任務分解從靜態預設走向執行時動態派發，協調器根據任務複雜度即時決定分支數量
- **實作方向：**
  - 主 agent 先分析任務複雜度，動態決定分支數量與各子任務邊界
  - 每個 subagent 在獨立 worktree 或容器中執行，防止資源競爭
  - 協調器負責彙整所有子代理結果並進行一致性驗證
  - 設計終止條件：子代理失敗閾值、超時機制、人工審查節點
- **解決的問題：** 靜態多 agent 工作流難以應對動態任務規模；100+ subagent 場景下的協調與成本爆炸
- **來源：** dev.to（Claude Code 動態工作流教學；07-01）
- **注意事項：** 1000 子代理為理論上限，實際成本需搭配 AgentWatch 等 budget enforcement 工具；成本爆炸風險高，建議先從 10-20 個 subagent 驗證協調架構

#### Git Worktree 多 Agent 並行：新佐證教學（2026-07-01）

- **主線：** 並行規模
- **核心模式：** 此為 git worktree 多 agent 並行模式的新佐證教學（既有模式見 2026-05-23「Git Worktrees 作為多 Agent 隔離原語」與 2026-06-24「Multi-agent 工作流轉型指南」），dev.to 教學文章提供具體步驟，使此模式從「社群實踐」進一步強化為「有文件可循的標準做法」
- **新增細節：**
  - 明確的 worktree 創建指令序列（`git worktree add`）與 Claude Code session 綁定方法
  - 結果彙整策略：各 worktree 完成後的 merge 時機與衝突解決規範
  - 與動態 fan-out 模式的組合使用：靜態 worktree 預先分配 vs 動態按需創建
- **成熟度更新：** 多篇獨立教學、工具化（Claude Squad、Superset、Claudette）、企業場景驗證，此模式實際成熟度已達 ✅，模式概覽維持 ✅ 成熟確認
- **來源：** dev.to（Git worktree 多 agent 並行教學；07-01）

### community-cost（成本與用量）

#### 作者 grep 自己的 Claude Code JSONL 逐字稿，發現未見於官方文件的 `<ip_reminder>` 隱藏標籤（2026-07-29）

- **主線：** —
- **核心模式：** 作者未查閱官方文件，而是直接翻自己的 Claude Code session JSONL 逐字稿，找到一個名為 `<ip_reminder>` 的標籤在對話中途出現；此標籤未見於任何官方文件說明
- **與既有模式的關係：** 呼應本頁既有「Local Reverse Proxy」「Context Window 診斷法」等「直接檢視 Claude Code 實際送出/收到內容」的第一手偵測方法論類別，補上「逐字稿逆向檢視」這個更輕量、免架設代理即可執行的檢視手段
- **來源：** 「I Grepped My Own Claude Code Logs and Found the Hidden Tag Anthropic Never Shows You」— dev.to / nomurasan（依 dev.to 內容判斷原則收錄：第一手日誌挖掘，非行銷/SEO 稿；讚數不作為判斷依據）
- **成熟度：** ⏳ 新興（單一開發者觀察，暫不歸入既有機制類別；原文已查證，見下方懸置細節 ⟨Q-05⟩）

#### Anyclaude-SDK：讓 OpenAI/Anthropic 端點都能使用 Claude Code 風格 SDK（2026-07-28）

- **主線：** —
- **核心模式：** 開源 SDK，讓開發者可用 Claude Code 風格介面呼叫 OpenAI 或 Anthropic 端點，降低切換供應商時的介面改寫成本（僅有標題可考，具體實作細節未知）
- **與既有模式的關係：** 呼應本頁「模型使用策略」類別既有多模型路由思路，但聚焦「介面層一致化」而非「路由決策」，補上供應商切換降低改寫成本的角度
- **來源：** 「Show HN: Anyclaude-SDK – Claude Code-Style SDK for OpenAI/Anthropic Endpoints」— Hacker News（score 4）
- **成熟度：** ⏳ 新興（今日首見，說明有限，暫記觀察）

#### 只在需要頂尖判斷力任務用 Fable 5，其餘交給便宜 subagent 控制成本（2026-07-26）

- **主線：** —
- **核心模式：** 作者分享實務作法：僅在需要頂尖判斷力的任務（架構決策、疑難排解）呼叫 Fable 5，其餘實作、測試、雜務等交由較便宜的 subagent 處理，藉此控制整體 token 成本
- **與既有模式的關係：** 呼應本頁「模型使用策略」類別既有「分層模型（Sonnet + Opus）」「依任務複雜度路由」思路，屬同一分層成本策略在 Fable 5 世代的具體延伸案例，非新機制
- **來源：** 「Use Fable 5 where it pays for itself」— dev.to / #claudecode（依 dev.to 內容判斷原則收錄：第一手成本控制實作經驗，非行銷/SEO 稿；讚數 9 不作為判斷依據）
- **成熟度：** ⚡ 活躍（既有分層模型策略的延伸案例）

#### claude-thermos：保持 Claude session 快取熱度的工具，引發「成本轉嫁」爭議（2026-07-23）

- **主線：** —
- **核心模式：** 作者釋出 claude-thermos，透過定期送出保活請求維持 Claude session 的 prompt cache 不過期，避免快取到期後重新產生內容所帶來的高成本；HN 討論中同時揭露 Pro/Max 方案目前快取到期時間為 1 小時，此前一度退化至僅 5 分鐘
- **與既有模式的關係：** 直接對應本頁「Token / 成本優化」類別既有觀察「快取不跨 session 是費用主因」——此工具是社群對該痛點的具體 workaround；但 HN 高分留言同時質疑「這只是把成本轉嫁給其他用戶」，認為此類保活行為可能變相佔用共享額度/基礎設施資源，工具本身與其正當性皆有爭議，尚無社群共識（爭議面詳見 [[topics/community-tech-discussions]] 同日收錄之討論）
- **來源：** 「Show HN: Claude-thermos keeps your Claude session warm for you」— Hacker News（score 102）
- **成熟度：** ⏳ 新興（今日首見，工具本身與其倫理正當性皆有爭議，尚待社群共識）

#### 依任務類型分工選用 Claude 模型／Code／Cowork（2026-07-23）

- **主線：** —
- **核心模式：** 媒體報導使用者依任務性質分別選用不同 Claude 產品線（模型選擇、Claude Code、Cowork），依情境切換使用工具而非單一工具包辦所有任務（僅標題可考，具體判準細節未知）
- **與既有模式的關係：** 呼應本頁「模型使用策略」類別既有「依任務複雜度路由」思路，但本篇聚焦人工決策層面的產品線分工，而非自動化路由機制，補上使用者側手動選型的案例角度
- **來源：** 「I use Anthropic's Claude AI tools for very different jobs: How to pick between models, Code, and Cowork」— ZDNET（Google News；僅標題可用，內容細節未知，暫不深入推論）
- **成熟度：** ⏳ 新興（媒體標題轉載，缺乏第一手操作細節，暫記以觀察後續是否有更詳細跟進報導）

#### MCP Server 設計對每輪對話隱藏 token 成本的實測比較（2026-07-21）

- **主線：** Context 管理
- **核心模式：** 作者為 Claude Code 加裝多款不同設計的 MCP server，實測量化各設計注入每輪對話的隱藏 context token 量，比較不同工具清單/描述長度/回傳格式設計對 token 成本的具體影響，屬第一手量化測量而非單純教學或新聞轉述
- **與既有模式的關係：** 補充既有「Token / 成本優化」類別下「MCP context bloat」（9 個 MCP 伺服器 = 每輪 38k tokens 冷啟動）與「Plugin / MCP 整合」類別「Plugin 反模式整理」的量化佐證，聚焦「MCP server 設計選擇」本身對 token 成本的影響，而非工具數量單一變因
- **來源：** 「I added MCP servers to Claude Code. Here's what they cost in tokens.」— dev.to（1 讚；依 dev.to 收錄規則以內容判斷，屬第一手量化實測，非讚數）
- **成熟度：** ⏳ 新興（單一作者實測，尚無其他來源複現比較數字）

#### Fable 5 Orchestrates, Cheap Models Execute：社群轉載 46% 成本達 96% 效能的多模型工作流模式（2026-07-14）

- **主線：** —
- **核心模式：** Reddit 社群整理流傳的多模型工作流量化數字：由 Fable 5 負責任務協調（orchestrate）、便宜模型負責實際執行（execute）的分工架構，宣稱可在僅 46% 成本下達到 96% 的效能表現；此模式並非未來規劃，而是可直接在 Claude Code 中設定使用的現行做法
- **與既有模式的關係：** 與既有「模型使用策略」類別下社群自建的分層模型路由（Sonnet + Opus）、Workweave Router 同屬「依任務複雜度分流節省成本」思路，差異在於本則提供具體量化數字（46% 成本／96% 效能），將社群長期實務直覺量化為可比較的基準；惟數字來源為 Reddit 整理轉載，非官方逐字確認的第一方發布
- **來源：** Reddit r/ClaudeAI（週熱門，社群轉載，原始官方發布連結未見）；第三方查證（2026-08-13）：BrowseComp 上 Fable 5 orchestrator + Sonnet 5 executor 86.8%（Fable 5 單獨 90.8%），成本 $18.53 vs $40.56／題；細節見 [explainx.ai](https://explainx.ai/blog/fable-5-advisor-orchestrator-patterns-july-2026)、[Jon Krohn](https://www.jonkrohn.com/posts/2026/7/20/fable-5-as-advisor-anthropics-two-model-pattern-for-smarter-cheaper-agents)
- **成熟度：** ✅ 成熟（社群轉載量化數字＋第三方查證，可直接複現於 Claude Code；原始官方發布連結未見，來源等級為社群轉載非官方基準，2026-09-07 更正，見 [[entities/fable-5]]）

#### AWS Bedrock 執行 Claude Code 單日 $8.43 計費教訓（2026-07-12）

- **主線：** —
- **核心模式：** 開發者首次改用 AWS Bedrock 執行 Claude Code，記錄單日花費 $8.43 的實測計費細節與意外之處，作為「透過 Bedrock 用 Claude Code」路徑的第一手成本參考
- **與既有模式的關係：** 補充既有「費用可觀測性工具」與「Token 路由與成本優化」類別中缺乏的 Bedrock 路徑具體數字，可與 API 直連、Claude Desktop 訂閱制的成本案例並列比較
- **來源：** 「How My First Claude Code on AWS Bedrock Experiment Cost Me $8.43 in Just One Day」— dev.to（作者 aws-builders，原文發布 06-16）
- **成熟度：** ⏳ 新興（單日單一案例，樣本量小）

#### 「讓 Fable 5 物有所值」的分層模型路由實務（2026-07-12）

- **主線：** —
- **核心模式：** 作者主張僅在需要頂尖判斷力的任務上使用 Fable 5，其餘工作交給成本較低的 subagent 處理，以此讓 Fable 5 的高單價「物有所值」
- **與既有模式的關係：** 屬「模型使用策略」類別下既有 Workweave Router／Dragoman 等成本感知路由思路的實務心法版，聚焦「何時該用旗艦模型」的判斷原則而非工具本身
- **來源：** 「Use Fable 5 where it pays for itself」— dev.to（作者 toffy，原文發布 07-02）
- **成熟度：** ⏳ 新興（單一作者實務分享，未見量化數據）

#### Local Reverse Proxy：攔截並檢視 Claude Code 實際送出的請求內容（2026-07-10）

- **主線：** —
- **核心模式：** 因 Claude Code 不遵守 HTTP_PROXY 環境變數設定，作者自建一個跑在 loopback 的本地反向代理，即時攔截並檢視每次請求送往 Anthropic 的完整 prompt、token 用量與花費，補足官方缺乏的請求層可觀測性
- **與既有模式的關係：** 與既有「費用可觀測性工具」類別（成本追蹤/預算工具）互補，差異在於此工具聚焦「請求內容本身」的透明度而非僅統計費用數字；也呼應 07-01「Claude Code 隱寫術」信任危機事件後，社群對「Claude Code 究竟送了什麼出去」的關注升高（見 [[topics/community-tech-discussions]]）
- **來源：** 「I built a local reverse proxy to see what Claude Code actually sends to Anthropic」— dev.to（作者 houleixx，#claudecode，原文發布 06-10）
- **成熟度：** ⏳ 新興（單一作者工具，未見開源 repo 連結或採用數據）

#### InstantVideos：Claude + GLM-5.2 + Nano Banana 2 Lite + ffmpeg 多模型短影音自動化 pipeline（2026-07-07）

- **主線：** —
- **核心模式：** 開發者以 Claude（腳本/協調邏輯）搭配 GLM-5.2（文案/對話生成）、Nano Banana 2 Lite（圖像/畫面素材生成）與 ffmpeg（影片合成輸出）組成端到端自動化短影音生成與發布 pipeline，宣稱 30 秒內可產出一支短片
- **與既有模式的關係：** 屬「模型使用策略」類別下的多模型路由思路在**內容生成領域**的新應用——既有 Dragoman / Workweave Router 聚焦編碼任務的成本路由，此案例改為依「任務類型」（文字/圖像/影音合成）分派給各自最擅長的專門模型，而非單一模型包辦全流程；反映多模型編排正從程式碼領域擴散至內容生產領域
- **來源：** [Show HN: InstantVideos](https://instantvideos.org/)（Hacker News Show HN，23 分，跨 2 個獨立來源提及）
- **成熟度：** ⏳ 新興（單一 Show HN 專案，尚無採用數據；多模型分工生成內容的具體組合方式值得後續觀察是否有其他工具跟進類似「依內容類型路由至專門模型」的架構）

#### CaveMan Skill：單次回覆 Token 從 70 降至 20 的極簡輸出模式新實作（2026-07-06）

- **主線：** —
- **核心模式：** 開源 Claude Code skill「CaveMan」透過強制模型以極簡風格回應，聲稱可將單次回覆 token 使用量從約 70 降至約 20（降幅約 71%），延續「穴居人模式」（極簡輸出降低 token 消耗）的既有思路
- **與既有模式的關係：** 與 2026-05-05 已記錄的「Caveman Skill 實測 65% 降耗」、2026-07-01「企業穴居人模式採用確認」（404 Media：OpenAI、Nvidia、GitHub 開發者採用）同屬同一模式家族的新實作版本；顯示極簡輸出降耗已從單一實測案例演變為社群持續產出的多個獨立實作
- **來源：** [Claude Code with CaveMan (opensource skill) cuts token usage per response from 70 to 20](https://www.reddit.com/r/ClaudeCode/comments/1uox6ko/claude_code_with_cavemanopensoure_skill_cuts/)（Reddit r/ClaudeCode，07-06）
- **成熟度：** ⚡ 活躍（沿用「穴居人模式」既有活躍分類；具體降幅為單一作者自述，未見第三方獨立複現數據）

#### 本地小模型分流節省 Context：Fast Context Task Router 機制觀察（2026-07-05）

- **主線：** Context 管理
- **核心模式：** 將程式碼探索（code exploration）工作委派給本地執行的小型 LLM（local-Ollama task router）分流處理，僅將篩選後的精簡結果送回主 agent，藉此降低主 context window 的 token 消耗
- **效果：** 使用者聲稱可節省 50–60% context token，代價是整體執行時間增加（本地小模型推論延遲 + 額外一層路由判斷）
- **來源：** [Why did Microsoft pull Fast Context from public domain?](https://www.reddit.com/r/ClaudeCode/comments/1unz1s5/why_did_microsoft_pull_fast_context_from_public/)（Reddit r/ClaudeCode，07-05）；原專案（Microsoft）含 arXiv 論文、GitHub repo、自訓練模型，現已從公開領域下架，原因不明
- **與既有模式的關係：** 與「模型使用策略」類別下的分層模型路由（Dragoman / Workweave Router）同屬「依任務複雜度分流降低成本」思路，差異在於此模式分流對象是 context 探索階段而非整個任務執行；下架爭議與機制本身的社群反思見 [[topics/community-tech-discussions]]
- **成熟度：** ⏳ 已停擺（原專案 07-05 下架，逾 60 天無任何後續實作接手，機制僅存本則社群轉述，無可裝的現行版本；官方最接近的替代是 `CLAUDE_CODE_SUBAGENT_MODEL`，見 [[topics/community-pattern-trends]] 趨勢四）

#### 額度監控與自動恢復工具生態（2026-07-03）

- **主線：** —
- **核心模式：** 針對 Fable 5 額度限制帶來的使用者焦慮，社群自發出現兩類輔助工具：① 自動恢復型——限制解除瞬間自動送出 continue，減少手動盯盤等待（呼應 06-27 已記錄的「quota 重置後需手動 continue」automation gap 痛點）；② 監控可視化型——在作業系統選單列即時顯示剩餘額度與使用比例，讓使用者在額度耗盡前主動調節任務節奏
- **代表工具：**
  - [CCLimitPing](https://github.com/wavever/CCLimitPing)（Show HN score 2）：5 小時限制解除的瞬間自動觸發 continue
  - [LimitBar](https://mikaweiss6.gumroad.com/l/limitbar)（Show HN score 2，跨來源佐證）：macOS 選單列 app，即時顯示 Claude 用量限制
- **解決的問題：** 額度耗盡後的手動恢復延遲、以及額度使用狀態缺乏即時可視性，兩者共同構成「額度感知能力不足」的體驗缺口；與既有 Tokenyst（任務層級 token 預算顯示）同屬費用/額度控管工具鏈，但聚焦於「限制與恢復時機」而非「花費金額」
- **來源：** Hacker News Show HN（07-03，兩則均為個人專案，分數低於工具目錄一般所需分數）
- **成熟度：** ⏳ 新興（單日兩個獨立小工具同時出現，尚無採用數據，回應的是同晚 Reddit 額度焦慮情緒串所反映的真實痛點，值得後續觀察是否有更成熟工具跟進）

**懸置細節**
- ⟨Q-05⟩ **ip_reminder 標籤**：原始文章已定位——[dev.to/nomurasan](https://dev.to/nomurasan/i-grepped-my-own-claude-code-logs-and-found-the-hidden-tag-anthropic-never-shows-you-17c0)（2026-07-27 發表，查證日 2026-09-20）。
  - 作者 grep 自己的 JSONL session log 找到 `<ip_reminder>` 標籤，單一 session 比對出 151 行相符、437 次出現，判定為版權安全用途的系統層注入。
  - **屬社群逆向工程發現、非官方確認**，且與先前查得的 `<system-reminder>` 標籤（GitHub issue #52018、#17601）不是同一個。

%% 拆頁評估 2026-11-21：不拆，分不出群。正文約 610 行，剛過門檻；三類中 Agent 預算控制只有 1 則約 9 行（太薄），Token／成本優化約 208 行、模型使用策略約 173 行、額度監控與帳號橋接等其他約 180 行，讀者問題都是「怎麼少花錢、怎麼看見花在哪」，目前結論與「用量去向歸因」「用量窗口與配額守門」兩節共用同一組結論（subagent 既是用量來源又是路由對象），切開後每群都得借另一群的結論。模型使用策略受官方定價與模型發布影響最大，若之後一個月內有官方定價事件把路由與監控的讀者問題拉開，再評估切出。 %%

### community-integrations（外掛與 MCP 整合）

#### Simon Willison：Stateless MCP 設計啟發打造 mcp-explorer 與 datasette-mcp 兩個小工具（2026-07-31）

- **主線：** —
- **核心模式：** Simon Willison 討論 MCP 2.0 推行的 Stateless MCP 設計方向，並分享受此啟發打造的 mcp-explorer 與 datasette-mcp 兩個小工具，聚焦「MCP server/tool 本身設計為無狀態」這個協定層設計面向
- **與既有模式的關係：** 呼應本頁「Plugin / MCP 整合」類別既有「避免不必要 context 載入」「Claude Code 主導 MCP 工具鏈協作」的關注，本篇補上更底層的協定設計面向——伺服器端無狀態化與 Claude Code 常用的 MCP 生態直接相關
- **來源：** 「Stateless MCP has recaptured my interest (and inspired mcp-explorer and datasette-mcp)」— Simon Willison Blog（具名知名開發者第一手實作記錄）
- **成熟度：** ⏳ 新興（單一開發者早期工具，尚待社群採用驗證）

#### nightshift：夜間遭遇跨模型 API 500 錯誤時自動等待錯誤解除並接續原對話（2026-07-31）

- **主線：** —
- **核心模式：** 作者本週遭遇跨模型錯誤率升高的情況，打造夜間排程工具 nightshift，遇到 `API Error: 500` 時不中斷任務，而是等待錯誤解除後自動 resume 回同一對話繼續執行，取代人工守夜重試
- **與既有模式的關係：** 延伸本頁「MCP 長 Session 穩健化」類別「心跳檢查、超時重試、session 狀態快照」等因應長 session 失效模式的既有做法，補上「API 層級錯誤等待 + 自動 resume」這個更貼近 Claude Code 本身（而非 MCP）錯誤處理的具體實作
- **來源：** 「Claude Code hits "API Error: 500" at 3 AM? nightshift now waits it out and resumes the same conversation」— Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文，訊號強度較弱，依內容判斷收錄）
- **成熟度：** ⏳ 新興

#### Agentty：以 C++26 撰寫的 Claude Code Drop-in 替代品，11MB 二進位檔（2026-07-15）

- **主線：** —
- **核心模式：** 開發者釋出 Agentty，一款以 C++26 撰寫、作為 Claude Code drop-in 替代方案的工具，編譯後二進位檔僅 11.0 MB；HN 討論中作者強調重點在於「harness 設計本身」而非單純呼叫底層模型 API，呼應本頁既有「確定性 Agent 框架」「Agentic Orchestrator」等強調 harness 架構設計的思路（推論：harness 設計價值獨立於底層模型選擇，可能是驅動此類替代實作出現的共同動機）
- **與既有模式的關係：** 屬「終端 Agent 工具」新實作；HN 討論中亦有人質疑以此方式使用 Claude OAuth 是否有帳號被封風險，屬未解疑慮，採用前需留意
- **來源：** 「Agentty – A drop-in alternative to claude-code, written in C++26. 11.0 MB binary」— Hacker News（score 38）
- **成熟度：** ⏳ 新興（今日首見，OAuth 使用風險尚待社群後續驗證）

### community-creative-tools（創意工具）

#### Palmier Pro：開源 macOS 影片編輯器，內建 AI 生成與本機 MCP server（2026-07-23）

- **主線：** —
- **核心模式：** Palmier 團隊釋出開源 macOS 影片編輯器 Palmier Pro，內建 AI 影片生成能力，並提供本機 MCP server 供使用者連接自己的 agent，讓 agent 可直接操作編輯流程，而非侷限於程式碼協作場景
- **與既有模式的關係：** 屬本頁新出現的「創意工具 Agent 整合」類別——過往 Skills/MCP 整合案例多聚焦程式碼、雲端資源或知識管理，此案例將 agent 整合延伸至影片創作工具鏈本身，顯示 MCP 協定的應用場景正從開發者工具擴及一般創作軟體
- **來源：** 「Show HN: Palmier Pro – Open-source macOS video editor built for AI」— Hacker News（score 171，本輪最高分）
- **成熟度：** ⏳ 新興（今日首見，單一團隊產品，尚待社群採用回饋）

## 2026-06

#### Agentic Orchestrator：確定性框架 + 非確定性 Agent 混合架構（2026-06-30）

- **核心模式：** DoorDash 開源的長時間 coding agent 編排 TUI（Go 語言），將 agent 工作流切分為確定性階段（需求釐清 → 研究 → 設計 → 多階段規劃 → 實作 → 審查），每個階段由人工審查閘門控制是否繼續；非確定性的 LLM 只在每個階段內部執行（[GitHub doordash-oss/agentic-orchestrator](https://github.com/doordash-oss/agentic-orchestrator)；HN Show HN score 13，06-30）
- **解決的問題：** 長時間 agent 任務缺乏可見性和可控性；agent 自主執行 8 小時的「黑盒感」讓工程師難以信任輸出——可視化各階段進度並在關鍵節點插入人工決策點，降低大型任務失控風險
- **設計亮點：** 明確分離「確定性工作流編排（框架）」與「非確定性 LLM 執行（agent）」——框架掌管任務順序與人工閘門，agent 掌管每個階段的具體執行；一個使用者報告 8 小時連續使用無問題
- **與既有模式的差異：** 既有 multi-agent 框架（Aharness、ANMA）著重 agent 間的協調與邊界合約；Agentic Orchestrator 著重「人機混合審查的 stage gate」——人類在框架中是一等公民而非觀察者
- **成熟度：** ⏳ 新興
- **訊號強度：** HN Show HN score 13，DoorDash 工程團隊出品，有完整 Go 實作

#### Loop Exit Condition：Agent 循環終止設計模式（2026-06-30）

- **核心模式：** 明確設計 agent loop 的終止條件——「如何停下」是長時間 agent 工作流中最容易被忽視、最難正確設計的部分；終止條件設計不良是 runaway agent 的主要根因（[Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1ujqht2/running_claude_in_a_loop_is_the_easy_part_getting/)，06-30）
- **解決的問題：** 「跑起來容易，停下難」——社群普遍能讓 agent 進入循環，但終止邏輯複雜：成功條件、失敗條件、最大重試次數、人工介入觸發點，每一個設計錯誤都可能導致無限循環或過早終止
- **已知終止條件設計方向：**
  - 計數器：最大迴圈次數上限（防 runaway）
  - 狀態機：定義合法的終止狀態（success/failure/timeout）
  - 人工確認閘門：關鍵決策前要求人工確認
  - 自評估：agent 在每輪結束後評估「任務是否完成」（需防幻覺——agent 容易錯誤自評為完成）
- **與 AgentWatch 的關係：** AgentWatch 是預算層的強制截斷（runtime enforcement）；Loop exit condition 是業務邏輯層的合法終止設計——兩者互補，都是 runaway agent 防護的必要元件
- **成熟度：** ⏳ 新興（概念廣泛共識，但系統化最佳實踐尚未收斂）
- **訊號強度：** Reddit r/ClaudeAI 社群討論，無具體工具但有廣泛共鳴

#### 結構化 Markdown 編輯器：防止 Agent 記憶損壞的架構模式（2026-06-30）

- **核心模式：** agent 需要修改 Markdown 記憶檔案時，改用結構化編輯器（AST 層操作）取代 regex 字串替換；regex 在 Markdown 結構複雜時（嵌套清單、代碼塊、YAML front matter）容易造成非預期覆寫或格式損壞（[Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1ujqbwy/my_agent_kept_destroying_its_own_memory_file_with/)；另提供 hosted 無本地磁碟版本，06-30）
- **解決的問題：** 開發者發現 agent 使用 regex 修改記憶檔案，在處理嵌套結構時反覆破壞檔案格式；損壞的記憶檔案導致後續 session 無法正確讀取跨 session 知識，造成 cascade failure
- **實作方向：** 使用 Markdown AST（如 remark/unified 生態）定位並修改特定節點，保留周圍結構；也可使用 section-level 操作（定位標題、替換整個 section 內容）取代字元層 regex
- **與既有記憶架構的關係：** OKF（物件鍵格式）著重記憶內容的格式標準化；此模式著重記憶操作的安全性——是記憶管理的防禦性基礎設施
- **成熟度：** ⏳ 新興
- **訊號強度：** Reddit r/ClaudeAI，開發者開源解決方案並提供 hosted 版本

#### Cross-repo Blast Radius 分析：補足 Claude Code 與 Cursor 的依賴圖盲點（2026-06-30）

- **核心模式：** Claude Code 讀取完整 clone、Cursor 讀取相似度索引，但兩者都無法看到跨 repo 的依賴圖（blast radius）；透過串接外部依賴圖工具，分析一個變更會影響多少下游 repo 或服務（[dev.to](https://dev.to/danielwe/claude-code-reads-your-clone-cursor-reads-similarity-neither-sees-the-graph-487i)，06-30）
- **解決的問題：** AI 編碼工具在單一 repo 內表現良好，但跨 repo 依賴可視性差——修改一個共用函式庫時，無法知道有哪些下游服務會受影響（blast radius 不透明）
- **實作方向：** 在 Claude Code session 開始前，先執行 blast radius 分析（如 `nx graph`、Gradle dependency tree、自建依賴圖），將結果注入 context；讓 agent 在執行前知道「修改這個函式會影響 N 個服務」
- **注意事項：** 依賴圖的維護成本高，需定期更新才能反映真實依賴狀態（推論）；此方案不改變 Claude Code 本身，是 pre-session context 注入策略
- **成熟度：** ⏳ 新興
- **訊號強度：** dev.to 文章，有具體技術分析，但無 HN/Reddit 討論驗證

#### MCP Server 長 Session 失效模式與穩健化策略（2026-06-30）

- **核心模式：** MCP server 在長時間 session 中有三大常見失效模式，各需對應穩健化策略（[dev.to](https://dev.to/ursula_harrell_32416a7c42/building-reliable-claude-code-workflows-with-mcp-servers-pon)，06-30）
- **三大失效模式：**
  - **連線中斷（Connection Drop）：** MCP server 在長 session 中無聲斷線，Claude Code 繼續呼叫已失效工具得到靜默失敗；對應：心跳檢查 + 自動重連
  - **工具超時（Tool Timeout）：** 慢速工具（如資料庫查詢、外部 API）在 agent loop 中累積延遲；對應：設定超時閾值 + 重試策略
  - **上下文失憶（Context Amnesia）：** 長 session 後 MCP server 的 stateful context 與 Claude 的理解出現分歧；對應：在關鍵節點快照 session 狀態，必要時重置 server
- **與既有 MCP 討論的差異：** 既有討論（MCP 成本結構、工具選擇混亂）著重「工具過多」的靜態問題；此模式著重「長時間運行」的動態穩定性問題——是 agent pipeline 生產化的必要考量
- **成熟度：** ⏳ 新興
- **訊號強度：** dev.to 文章，有系統性分析框架，尚無大規模社群驗證

#### AgentWatch：請求攔截層的 Runtime Budget Enforcement（2026-06-29）

- **核心模式：** 在 LLM 請求到達模型前攔截並強制執行預算限制（token 數或費用上限）；超過預算則拒絕請求或回傳錯誤，防止 runaway agent 持續消耗資源（[agent-watch.dev](https://agent-watch.dev/)；HN Show HN score 7）
- **實作方向：** 修改 base URL 指向 AgentWatch proxy；支援 OpenAI、Anthropic、Gemini API；無 SDK 依賴，不需修改應用程式碼；可設定每個 session 或全局的費用/token 上限
- **解決的問題：** Agent 失控（runaway）是多 agent 架構的已知風險——循環呼叫、錯誤重試、無終止條件均可導致費用暴增；此方案在請求層設置硬邊界，比應用層 guard 更可靠
- **與既有模式的差異：** 既有 budget 控制策略（Token 成本優化、模型路由）著重「用更少 token 完成任務」；AgentWatch 著重「超過上限直接截斷」——是防禦性邊界，不是優化策略
- **注意事項：** 截斷中途任務可能導致 partial state；需配合 checkpoint 機制設計才能安全使用（推論）；HN score 7，有公開網站，尚無社群大規模驗證
- **成熟度：** ⏳ 新興
- **訊號強度：** HN Show HN score 7，有公開網站

#### Caliper：pass@k 指標的 Skill 可靠性測試方法（2026-06-29）

- **核心模式：** 以 pass@k（執行 k 次，至少成功 1 次的比率）衡量 Claude Code / Codex skills 的可靠性，而非單次執行成功率；用 YAML 定義任務的成功條件，本地輕量執行（[GitHub](https://github.com/edonadei/caliper)；HN Show HN score 3）
- **實作方向：** 以 YAML 格式描述 skill 的輸入、預期輸出、成功判定條件；執行多次取通過率；pass@k 越高代表 skill 的可靠性越高
- **解決的問題：** 「跑一次成功 ≠ 可靠」——非確定性 LLM 輸出在生產環境需要統計意義上的可靠性評估，而非單次 demo
- **與既有模式的差異：** 既有測試模式（Judge Gate、語意漂移 CI）著重「正確性驗證」；pass@k 著重「穩定性分布」——後者更適合用來選擇 skill 設計方案
- **成熟度：** ⏳ 新興
- **訊號強度：** HN Show HN score 3，有公開 repo，概念清晰可直接採用

#### beads + Claude Code 兩層工作規劃架構（2026-06-29）

- **核心模式：** 以 beads（或類似高層規劃工具）進行任務分解和工作規劃，再搭配 Claude Code 執行具體開發工作；規劃層（人類或工具）處理「做什麼」，執行層（Claude Code）處理「怎麼做」（[Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1uiri45/nice_workflow_in_claude_code/)）
- **解決的問題：** 直接讓 Claude Code 處理高層規劃，容易在方向性決策上偏移或遺漏邊界案例；分層後規劃層保持人類主導，執行層充分利用 Claude Code 的自動化能力
- **設計分層：** 與「任務開始前先 Interview」模式（2026-06-25）互補：beads 在外部規劃，Interview 模式在 session 內部澄清；beads 的外部規劃輸出可作為 Claude Code session 的高品質初始 context 注入
- **注意事項：** beads 工具本身的採用訊號有限；核心模式（規劃/執行分層）概念已在社群多處出現（/specs 目錄、Agentic 目錄結構等），beads 是此模式的一種實作選擇
- **成熟度：** ⏳ 新興（模式概念有效；具體工具組合待更多驗證）
- **來源：** [Reddit r/ClaudeAI 討論](https://www.reddit.com/r/ClaudeAI/comments/1uiri45/nice_workflow_in_claude_code/)

#### Agent Context 上限主動管理：56KB 問題與即時截斷策略（2026-06-29）

- **核心模式：** 主動為 agent 設定 context 讀取上限，避免「為回答單一問題讀取 56KB 文件」的低效行為；核心做法是在 task 設計時明確約束 agent 可讀取的最大 context 量（[dev.to](https://dev.to/enjoy_kumawat/my-ai-agent-read-56-kb-to-answer-one-question-i-made-it-stop-34g5)）
- **實作方向：** 在工具設計或 hook 層設定讀取上限（行數、字元數）；搭配索引 / 摘要層讓 agent 先查索引再決定是否全讀；明確在 CLAUDE.md 或 skill 描述中指定「不需要讀取整個檔案」的場景
- **解決的問題：** Agent 為確保「完整性」傾向讀取整個文件，但大量場景只需讀取相關片段；過度讀取既消耗 token 又降低 context 訊噪比
- **與既有模式的差異：** Just-in-Time @-file（2026-06-26）著重「何時取回」；本模式著重「取回多少」——兩者結合形成完整的 context 精準注入策略
- **成熟度：** ⏳ 新興

#### Hooks 環境感知條件觸發：依 Agent 活躍狀態驅動系統副作用（2026-06-28）

- **核心模式：** 用 Claude Code hooks 偵測 agent 是否正在執行，依此決定是否觸發系統層副作用（如 `pmset disablesleep 1`）；典型應用：Adrafinil 解決 Mac 半開蓋走動時 agent 被睡眠中斷的問題，只在 agent 工作時保活，完成後自動釋放（[GitHub](https://github.com/kageroumado/adrafinil)；HN score 113）
- **與既有模式的差異：** 既有 hooks 模式（PostToolUse 稽核、Pre-completion Hook）以 hooks 執行業務邏輯（規則驗證、輸出格式）；此模式以 hooks 回讀 agent 狀態來決定副作用是否觸發——從「規則執行觸發器」升格為「環境感知條件觸發器」
- **應用延伸（推論）：** 相同模式可延伸至其他環境感知場景：依 agent 活躍狀態控制 Slack DND、資源分配、冷卻提醒；任何「只在 agent 工作時才需要的副作用」均可套用
- **成熟度：** ⚡ 活躍（HN 113 顯示真實痛點，解法可直接使用）
- **訊號強度：** HN Show HN score 113，有公開 repo，可直接複製

#### OKF：物件鍵格式跨 Session Agent 記憶（2026-06-28）

- **核心模式：** 以「物件鍵格式（Object Key Format，OKF）」標準化 Claude Code agent 在 session 之間傳遞的知識結構；讓 agent 產生的記憶片段可攜、可讀，適合團隊共用同一個 Claude Code 工作流（[dev.to](https://dev.to/scaccogatto/okf-for-claude-code-structured-portable-memory-your-agent-and-team-can-read-4ocn)，06-28）
- **與既有模式的差異：** 既有跨 session 記憶方案（ltm Core Memory Packet、本機圖資料庫）偏向工具驅動；OKF 是格式標準（純 Markdown 可讀），不依賴特定工具實作，偏向「規約」而非「框架」
- **適用場景：** 多人共用 Claude Code 工作流、需要 agent 知識在 session 間保持一致性的長期專案
- **注意事項：** 文章為個人分享，無 HN 訊號，尚待社群驗證複現性
- **成熟度：** ⏳ 新興

#### Stop Hook 音效通知：最小化版本的 Agent 完成感知（2026-06-28）

- **核心模式：** 透過 Claude Code `stop` hook 在 agent 完成時觸發系統音效，讓開發者立即得知可繼續操作，無需輪詢終端輸出；是 hooks 最低門檻的實用應用案例（[dev.to](https://dev.to/anand_rathnas_d5b608cc3de/i-made-claude-code-ding-when-its-done-and-it-changed-my-workflow-5e35)，06-27）
- **實作方向：** 在 Claude Code 設定中加入 `stop` hook，呼叫 `afplay` / `paplay` 播放提示音；可擴展為系統通知（macOS `osascript`、Linux `notify-send`）
- **解決的問題：** agent 執行時開發者切換至其他工作，需要知道何時返回；音效比輪詢終端更低認知成本
- **設計分層：** 與 Adrafinil 的「環境感知條件觸發」構成一組：Adrafinil 是 agent 開始時的環境感知，stop hook 音效是 agent 結束時的環境通知
- **成熟度：** ⚡ 活躍（原理簡單，可即時複製）

#### ccgram：透過 Telegram 遠端控制 Claude Code Sessions（2026-06-28）

- **核心模式：** 透過 tmux + ccgram 讓 Claude Code sessions 在 Telegram 可視、可控；sessions 繼續在本地終端機真實執行，Telegram 作為遠端控制介面；v4.3.0 更新（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1uhogpe/ccgram_v430_control_claude_code_and_shell_from/)，06-27）
- **適用場景：** 離開電腦時監控長時間 agent 任務、行動裝置臨時介入正在執行的 session
- **與既有模式的差異：** 既有遠端控制方案（iOS app 接力）依賴官方 claude.ai 介面；ccgram 走 Telegram，適合已有 Telegram bot 生態的用戶，且可同時控制 Claude Code + 一般 shell 工作階段
- **注意事項：** Reddit 來源，無 HN score；需要 Telegram bot 配置，安全邊界需自行評估
- **成熟度：** ⏳ 新興

#### Workweave Router：成本感知嵌入式模型路由（2026-06-27）

- **核心模式：** 在 Claude Code / Codex / Cursor 工作流中嵌入智能路由層，依請求難度自動選擇最佳模型；主要動機是解決 Opus 4.7 成本暴增問題，透過自動降階讓簡單任務走低成本模型（[GitHub](https://github.com/workweave/router)；HN score 181）
- **訊號強度：** HN 181 為本週社群工具中最高分，有公開 repo，採用訊號明確
- **與既有模式的差異：** Dragoman（2026-05-13）採用顯式規則路由；Workweave 主打隱式難度評估，無需手動設定路由規則；多模型路由從「手動策略」走向「自動決策」
- **注意事項：** 路由判斷依據未公開技術細節；「最佳模型」的定義由路由器自身決定，存在黑盒風險（推論）

#### Mac Mini M4 無人監督自主 Agent 完整部署方案（2026-06-27）

- **核心模式：** 將 Claude Code 配置為全自主 agent 在 Mac Mini M4 上執行無人監督排程任務，涵蓋事件觸發、自動 commit、完整閉環（[dev.to](https://dev.to/clawlabs/how-to-run-claude-code-as-an-autonomous-agent-on-a-mac-mini-3ld1)）
- **與既有模式的差異：** 既有「Agent 持續運作架構」（2026-05-03）偏向架構設計原則；此方案提供 Mac Mini M4 的具體配置步驟，是首個以消費級硬體為目標的完整無人監督部署指南
- **適用場景：** 個人或小型團隊的夜間自動化任務、CI 替代方案、定期維護工作流

#### Read-Only Reviewer Agent：無編輯權限的對立審查者（2026-06-26）

- **核心模式：** 主 agent 負責撰寫程式碼，reviewer agent 只能讀取、不能編輯；「無編輯權限」是設計的核心約束，保持審查者的對立性，能捕捉主 agent 放過的問題
- **實作方向：**
  - 主 agent 完成一個任務單元後，呼叫 reviewer agent 讀取變更
  - reviewer agent 不持有任何編輯工具（write/edit），強制其只輸出審查意見
  - 主 agent 收到意見後決定是否採納，維持決策責任歸屬清晰
- **解決的問題：** 若 reviewer 也能編輯，會傾向直接修改而非提供批評意見；權限約束使「對立性」可持續，避免 reviewer 降格為第二個 implementer
- **設計分層：** 此模式是「對抗性審查設計（做法 A）」的權限約束強化版；前者著重審查者讀取真實 codebase，本模式著重工具範圍限制確保對立性可持續
- **成熟度：** ⏳ 新興
- **來源：** ["Read-Only Reviewer Agents Catch What Your Main Agent Waves Through"](https://dev.to/greymothjp/read-only-reviewer-agents-catch-what-your-main-agent-waves-through-3ggc)（dev.to，06-26）
- **相關工具（HN 4）：** Verity（verity.md）——在 agent run 後自動執行審查並修復不安全代碼，定位為「自愈層」而非「審查層」；HN score 4，修復準確率無獨立驗證，附記待觀察。

#### Repo-as-Memory / Stop Using the Model as Your Memory（2026-06-26）

- **核心模式：** 框架提出「模型不保存狀態，repo 才是記憶體；模型是工作者（worker）」——已確定的決策應外化到 repo（CLAUDE.md、spec 檔、ADR），而非依賴模型在對話中記住
- **實作方向：**
  - 凡「已決定的事情」（架構選擇、技術約束、命名規則）立即寫入 repo 的指定檔案
  - 不依賴模型跨 session 記憶既有決策；每個 session 從 repo 注入確定性 context
  - 將此框架視為 Claude Code 許多架構決策的底層推論依據
- **解決的問題：** 依賴模型記住已決定的事情，會導致模型在後續 session 重做已解決問題、忽略既有約束；context 腐蝕的根源之一
- **設計分層（推論）：** 此框架統一解釋了 CLAUDE.md、`/specs` 目錄、ADR 等多種已有模式的共同動機——「repo 即記憶體」是這些實踐背後的底層哲學
- **成熟度：** ⚡ 活躍
- **來源：** ["Your Repo Is the Memory, Your Model Is the Worker"](https://dev.to/greymothjp/your-repo-is-the-memory-your-model-is-the-worker-3e09)（dev.to，06-26）；["Stop Using the Model as Your Memory"](https://dev.to/greymothjp/stop-using-the-model-as-your-memory-4nbi)（dev.to，06-26）

#### Just-in-Time @-file Retrieval：避免預先加載所有檔案（2026-06-26）

- **核心模式（反模式揭露）：** 預先 @-mention 所有「可能」用到的檔案是反模式，導致 session 上下文過重退化（context rot）；正確做法是「即時取回（just-in-time retrieval）」——只在需要時才取回相關檔案
- **實作方向：**
  - 不要在 session 開始時一次性載入所有可能相關的檔案
  - 讓 Claude 在執行任務過程中根據需要主動請求或取回檔案
  - 搭配 CLAUDE.md 描述 codebase 結構（目錄索引），而非直接注入所有原始碼
- **解決的問題：** 預先加載造成 context window 過早飽和，早期注入的約束被後來的內容稀釋；使用者分享切換後顯著改善
- **成熟度：** ⚡ 活躍
- **來源：** [Reddit r/ClaudeAI 討論](https://www.reddit.com/r/ClaudeAI/comments/1ug70ov/preloading_files_to_be_safe_was_quietly_rotting/)（06-26）

#### Personas vs Tool-Scoping：Multi-Agent 設計選擇（2026-06-26）

- **核心模式：** Multi-agent 設計的兩條路線——角色導向（Personas：CEO / EM / QA 分工）vs 工具範圍限制（Tool-scoping：每個 agent 只掛載其職責所需的工具）；作者選擇後者
- **實作方向（工具範圍限制）：**
  - 每個 agent 的工具清單對應其實際責任範圍（reviewer 不掛 write 工具、部署 agent 不掛 codebase 讀取工具）
  - 工具範圍限制比角色描述更可靠：模型可以忽略「你是 QA」的身份描述，但無法呼叫未掛載的工具
  - 角色（persona）可作為輔助提示，但邊界守護應依賴工具範圍，不是角色描述
- **設計分層：** 此選擇與「Read-Only Reviewer Agent」模式形成互補——前者是工具範圍限制的具體應用，本模式提供設計框架層的對比分析
- **成熟度：** ⏳ 新興
- **來源：** ["Personas vs. Tool-scoping: Where I Landed Differently from gstack"](https://dev.to/greymothjp/personas-vs-tool-scoping-where-i-landed-differently-from-gstack-gld)（dev.to，06-26）

#### 批量 OSS Bug 修復：識別相同形狀的 Bug（2026-06-26）

- **核心模式：** 一天內向多個知名開源專案（zod、NestJS、Fastify、Scrapy、Pygments 等）提交約 28 個 PR，核心技術是「識別相同形狀的 bug」後批量複製修復策略
- **實作方向：**
  - 先識別一類 bug 的「形狀」（觸發條件、影響範圍、修復模式）
  - 使用 Claude Code 跨 repo 套用相同的修復邏輯，一天內完成大量 PR 提交
  - 適合於標準化的程式庫缺陷（型別處理、邊界條件、錯誤處理路徑等）
- **解決的問題：** 開源貢獻的高摩擦成本（理解 codebase、修復、測試、提交）可透過「批量化相同形狀修復」大幅攤薄
- **成熟度：** ⏳ 新興
- **來源：** ["I Found 30 Mergeable OSS Bugs in a Day: They Were All the Same Shape"](https://dev.to/greymothjp/i-found-30-mergeable-oss-bugs-in-a-day-they-were-all-the-same-shape-5c86)（dev.to，06-26）

#### 20 個 Claude Code 並行 Instance 的崩潰原因與對策（2026-06-26）

- **核心模式：** 從 4 個並行 agent 擴展到 20 個時的崩潰分析；主要崩潰原因包括：共享資源競爭（git lock、資料庫連線）、context 洩漏至鄰近 agent、缺乏協調層的任務分派
- **實作方向：**
  - 每個 agent 分配獨立 git worktree，完全隔離檔案系統操作
  - 設計明確的 orchestrator 層負責任務分派與結果彙整，避免 agent 間直接通訊
  - 從小規模（4 個）漸進擴展，每次倍增時測試協調機制是否持續有效
- **成熟度：** ⏳ 新興
- **來源：** ["Why 20 Claude Code Instances Break Down and What to Do"](https://dev.to/jcamarate/why-20-claude-code-instances-break-down-and-what-to-do-2i5j)（dev.to，06-26）

#### 任務開始前先 Interview：讓 Claude Code 問問題再動手（2026-06-25）

- **核心模式：** 在正式開始任何 agentic coding 任務前，強制 Claude Code 先向使用者提問澄清需求，確認方向後才開始執行；避免「方向錯誤」這個 agentic coding 中最昂貴的失誤
- **實作方向：**
  - 在 CLAUDE.md 或任務 prompt 的開頭指示 Claude：「在開始任何實作之前，先問我 3–5 個關鍵問題」
  - 問題應覆蓋：目標邊界、技術偏好、現有限制、成功條件
  - 收到完整回答後再啟動 agentic 工作流
- **解決的問題：** Agentic coding 的最大成本不是 token，而是方向錯誤後的回滾重來；早期澄清可大幅縮短無效執行時間
- **設計分層（推論）：** 此模式是「規格驅動開發」的最小化實作——對話式 spec 收集取代書面文件，適合輕量任務
  - **進階規格格式（無 HN 分數）：** ISO/IEC/IEEE 29148 SRS 格式（The system shall [action] [condition] [measurable criteria]）可作為 Interview 收集需求後的書面化框架；適合大型任務，對非技術 PM 門檻較高（Reddit r/ClaudeAI，06-22）。
- **注意事項：** 過度提問會拖慢節奏；適用於需求模糊或跨多檔案變更的任務，簡單單一任務不必強制執行
- **訊號：** 單一經驗談，無機制驗證，待社群佐證
- **來源：** ["I Made Claude Code Interview Me Before Writing Code"](https://dev.to/florian_ilia/i-made-claude-code-interview-me-before-it-writes-any-code-2p7f)（dev.to，Florian Ilia，06-25）

#### 對抗性審查設計：計畫階段 vs 程式碼完成後（兩種做法對照）（2026-05-12 / 2026-06-25）

- **共同目標：** 引入對抗性角色，打破 LLM 的樂觀偏差（affirmative bias）——Claude 面對模糊規格時傾向以最少衝突的方式解讀任務，導致靜默失敗（silent failure）；單一 Claude 實例自審自批無法有效揭露問題
- **做法 A — 計畫前審查（2026-06-25，Adversarial Claude Reviewer）：**
  - Agent A（實作者）提出實作計畫
  - Agent B（審查者）實際讀取真實 codebase，針對計畫提出具體反例、邊界案例與風險點（而非基於抽象描述做樂觀假設）
  - 計畫須通過審查者的挑戰後，實作者才開始執行；可設定輪數（如 2 輪）後由 orchestrator 裁定
  - 與 Aharness（FSM 強制流程）結合可使對抗輪次強制執行
  - **來源：** ["I Built a Multi-agent Loop Where an Adversarial Claude Reviewer Reads Your Actual Codebase Before Approving Plans"](https://dev.to/execute25/i-built-a-multi-agent-loop-where-an-adversarial-claude-reviewer-reads-your-actual-codebase-before-2d8n)（dev.to，06-24）
- **做法 B — 程式碼後審查（2026-05-12）：**
  - 第一個 Claude 負責起草任務 kickoff 文件；第二個 Claude 扮演批評者，事先挑毛病（指出可能失敗的場景、模糊假設、潛在依賴衝突）
  - 執行前先讓兩個 Claude 達成共識；作者追蹤六個生產專案後報告此工作流顯著降低執行後的靜默失敗率，特別是在長時間任務和規格不完整的場景
  - 與 agent-order（Codex + Claude 各自獨立寫 PRD 再互相批判）類似概念，但此做法聚焦同一模型的雙實例角色分工（起草者 vs 批評者）
- **比較：** 做法 A 防止問題在設計階段產生（審查者讀取真實 codebase 是關鍵差異）；做法 B 在計畫草稿階段捕捉模糊假設；兩者可串接使用——先以做法 B 收斂規格再以做法 A 驗證實作計畫
- **共同注意事項：** 審查者提示詞設計是核心難點；需校準「挑戰強度」避免過度拒絕所有計畫

#### Pre-completion Hook：防止 Claude Code 以模糊語句提前結束任務（2026-06-25）

- **核心模式：** 設置 pre-completion hook，偵測 Claude Code 輸出中的模糊結束語句（如「say the word」、「separate fix」、「if it ever bites」），攔截並要求真正完成任務後再結束
- **量化數據：** 作者報告每日實際觸發數十次，顯示此類模糊結束行為在日常使用中頻率極高
- **實作方向：**
  - 設定 Stop Hook（或 pre-completion hook）掃描最後一輪 Claude 輸出
  - 維護模糊結束語句的 pattern list（「if this ever becomes a problem」、「a separate task」、「let me know if」等）
  - 偵測到 pattern 時，返回 non-zero exit code，強制 Claude 繼續執行而非結束（2026-09-23 註：官方語意是 Stop hook 要 exit 2 才會阻止停下，其他非零不擋，見 [[topics/community-pattern-trends]] 趨勢一）
  - 可搭配 Stop Hook 要求可驗證完成證明（測試通過、檔案存在等）
- **解決的問題：** Claude Code 的「提前結束」anti-pattern——用「讓我知道如果…」代替真正解決問題；在長任務中尤其常見，因為 Claude 在接近 context limit 時傾向「延後處理」
- **與既有模式的關係：** 呼應「Hooks 強制執行取代 CLAUDE.md 規則」的核心原則；是 Stop Hook 強制完成驗證的具體實作案例
- **注意事項：** 需持續維護 pattern list；部分「延後」可能確實合理（真正範疇外的問題），需設計豁免機制
- **來源：** ["I Made a Claude Code Hook That Ensures the Whole Task Is Completed"](https://www.reddit.com/r/ClaudeAI/comments/1uf9ubb/i_made_a_claude_code_hook_that_ensures_the_whole/)（Reddit r/ClaudeAI，06-25）

#### Repo 慣例注入 Plugin：讓 Claude Code 在編輯前自動了解 codebase 風格（2026-06-25）

- **核心模式：** Plugin 靜態分析 repo，萃取 coding convention（import 庫選擇、命名風格、檔案結構），並在每次編輯操作前自動注入相關 context，讓 Claude Code 從「陌生」變「熟悉」
- **支援語言：** TypeScript、Ruby、Python（已確認）
- **實作方向：**
  - Plugin 分析 repo 現有程式碼，提取一致性規則（例如：此 repo 使用 `axios` 而非 `fetch`；目錄結構模式）
  - 在 Claude Code 每次 Edit/Write 工具呼叫前，注入對應的 context snippet
  - 可設定「慣例置信度閾值」，只注入有足夠樣本支撐的規則
- **解決的問題：** Claude Code 在不熟悉的 codebase 中常選錯 library、命名不一致、忽略既有模式；CLAUDE.md 手動維護負擔高且容易過時；此 plugin 讓慣例提取自動化
- **與既有模式的關係：** 補充「Plugin / MCP 整合」類別，是 CLAUDE.md 管理的自動化替代方案；與「Repo-context injection」思路一致，但更細粒度
- **注意事項：** 靜態分析可能誤判過渡期程式碼（既有程式碼中的 legacy 模式）；注入過多 context 反而增加 token 成本
- **來源：** ["Made a Claude Code Plugin That Learns Your Repo's Coding Conventions"](https://www.reddit.com/r/ClaudeAI/comments/1uf9u9d/made_a_claude_code_plugin_that_learns_your_repos/)（Reddit r/ClaudeAI，06-25）

#### Multi-model Pipeline：Claude + Codex + ChatGPT 三角色明確分工（2026-06-25）

- **核心模式：** 三模型各司其職：Claude Code 負責架構規劃與複雜推理；Codex 自主建功能（autonomous feature building）；ChatGPT 處理快速網路查詢（quick web lookup）；模型間有明確交接協定
- **實作方向：**
  - 定義每個模型的「職責範圍」與「移交條件」（handoff trigger）
  - Claude Code 作為 orchestrator，決定哪些子任務交給 Codex 或 ChatGPT
  - 交接時傳遞結構化的任務摘要（非完整 context），控制 token 成本
  - 建立統一的輸出格式，讓各模型產出可直接被下游消費
- **解決的問題：** 單一模型在所有任務上均衡表現的假設失效；不同模型在不同任務上有能力差異，混用可提升整體效能並降低成本
- **與既有模式的關係：** 延伸「多 LLM 協作架構哲學」（270+ 分歧日誌）與「cc-fleet orchestrator 模式」；本案例提供三模型的具體角色定義，比既有討論更具操作性
- **注意事項：** 多模型 pipeline 的測試與除錯複雜度顯著高於單模型；跨廠商模型的 prompt 格式差異需要逐一適配；成本追蹤需跨平台整合
- **來源：** ["I Run Claude, Codex, and ChatGPT in a Single Pipeline"](https://www.reddit.com/r/ClaudeAI/comments/1uf9n1r/i_run_claude_codex_and_chatgpt_in_a_single/)（Reddit r/ClaudeAI，06-25）

#### Multi-agent 工作流轉型指南：從「單一提示反覆法」到真正並行工作流（2026-06-24）

- **核心模式：** 多 agent 並行工作的根本前提是每個 agent 擁有獨立的工作空間（worktree 或容器），否則代理間互相覆蓋導致工作流崩潰
- **實作方向：**
  - 為每個並行 agent 分配獨立 git worktree 或容器，避免共享工作目錄
  - 從「單一提示 → 等待 → 調整」的線性迴圈，重構為「任務分解 → 並行派發 → 彙整驗證」的多 agent 流程
  - 任務邊界定義先於 agent 派發：各 agent 的輸入/輸出契約需明確，避免介面漂移
- **解決的問題：** 「用 AI 當 autocomplete」的舊範式在複雜任務中的瓶頸；AI agent 排隊等待造成的效能損耗
- **補充發現（Vibe coding under constraint）：** 在 Lean 4 嚴格型別系統下進行 vibe coding 的實測顯示，AI 的主要盲點是資源限制（記憶體、檔案描述符），而非邏輯錯誤——型別系統的強制約束反而填補了 AI 的邏輯漏洞
- **注意事項：** 工作空間隔離帶來額外的協調成本；需設計跨 agent 的結果彙整機制
- **來源：** ["Stop Using AI Like Autocomplete: A Developer's Guide to Multi-Agent Workflows"](https://dev.to/harshdeepsingh13/stop-using-ai-like-autocomplete-a-developers-guide-to-multi-agent-workflows-c1k)（dev.to）；["Want AI to Work in Parallel? First Give Each One Its Own Workspace"](https://dev.to/kanfu-panda/want-ai-to-work-in-parallel-first-give-each-one-its-own-workspace-40ch)（dev.to）；["Vibe Coding under Constraint"](https://ngrislain.github.io/projects/2026-6-22-vibe-under-constraint/)（HN）

#### Aharness：有限狀態機強制 Agent 工作流狀態轉換（2026-06-23）

- **核心模式：** 以有限狀態機（FSM）定義 AI agent 工作流，強制狀態轉換路徑，防止 process drift；agent 只能依照預定義的狀態圖移動，不可跳過或自行繞過中間狀態
- **實作方向：**
  - 以 TypeScript 定義狀態節點、轉換條件與觸發動作
  - 每個狀態對應明確的 AI agent 動作集合，狀態之外的動作被拒絕
  - 轉換條件可設為同步驗證（確認前一步驟完成）或非同步事件驅動
- **解決的問題：** AI agent 在多步驟工作流中「漂移」——跳步、重複、或在無明確終止條件時無限循環；長 session 中 agent 逐漸偏離初始設計路徑
- **與既有模式的關係：** 與 ANMA 架構邊界合約互補——ANMA 約束代碼生成邊界，Aharness 約束執行流程邊界；比 Loop Engineering 哲學更進一步，從「設計 loop」進化到「強制 loop 路徑」
- **注意事項：** HN score 4，社群曝光度早期；FSM 定義本身需維護成本；過度複雜的狀態圖可能成為新型設定負債**待觀察（2026-06-28）：** HN 4，FSM 概念有差異化但社群驗證度低，2026-09-26 前無後續跟進將縮減為附記。
- **來源：** Aharness（github.com/Alfredvc/aharness，HN score 4，06-23）

#### Compact Memory：解決 AI Agent O(N²) Context Token 浪費（2026-06-23）

- **核心模式：** 以「緊湊記憶（compact memory）」取代每輪重送完整 transcript 的傳統做法；只保留當前任務所需的語意摘要，剔除冗餘歷史，將多輪 agent 的額外 context token 消耗從 O(N²) 降至接近 O(N)
- **量化數據：** dev.to 基準測試：多數 AI agent 每輪重送完整 transcript，在多輪任務造成 62.8%–85.9% 額外 context token；compact memory 方案可顯著削減此開銷（附可執行 benchmark）
- **實作方向：**
  - 每輪 agent 行動後，提取並壓縮關鍵狀態（已完成步驟、待辦項目、關鍵決策）為摘要
  - 下一輪以摘要取代完整歷史作為 context 輸入
  - 保留「最近 N 輪」原始內容以維持短期連貫性，更早的歷史則壓縮
- **解決的問題：** 傳統 agent loop 設計將全量 transcript 傳遞，隨輪數增加 token 成本呈平方增長；大型多輪任務中成本不可控
- **與既有模式的關係：** 呼應 Context Rot 修復五法中的「壓縮歷史」策略；比 /compact 指令更系統化，可程式化控制壓縮時機與粒度
- **注意事項：** 摘要過於激進可能造成語意失真，需設計摘要品質驗證機制；🔎 **查無官方**（標 2026-08-10｜查 compact memory、context token｜複 2027-02-20）｜**大規模驗證**：官方無對應說明，未見獨立第三方重現或引用本篇 benchmark（2026-12-26 查證）。agent loop 的 context 平方成長另有多篇獨立分析，但不等於本篇 62.8%–85.9% 的數字獲得驗證
- **來源：** "The Hidden O(N²) Tax in AI Agent Loops: Measured with a Benchmark You Can Run"（dev.to/saihmadmin，06-23）

#### Hooks 強制執行取代 CLAUDE.md 規則：從建議層到強制層（2026-06-23）

- **核心模式：** 將「必須執行」的規則從 CLAUDE.md 文字建議層，遷移至 hooks 程序強制層；CLAUDE.md 保留偏好、風格與上下文描述，hooks 接管不可違背的操作邊界
- **實作方向：**
  - 識別 CLAUDE.md 中哪些規則是「LLM 偶爾遵守」（適合保留在 CLAUDE.md），哪些是「必須 100% 執行」（遷移至 hooks）
  - 具體 hooks 遷移案例：
    - deploy 腳本保護：PreToolUse hook 攔截部署命令
    - migration 資料夾防寫：文件系統操作前驗證路徑
    - formatter 強制：PostToolUse hook 在代碼寫入後自動執行
  - 使用 hook exit code 精細控制：Block（拒絕）/ Modify（修改後放行）/ Allow（放行）
- **解決的問題：** CLAUDE.md 規則的機率性遵守；規則越多、遵守率越低的「規則熵增」問題（參考 CLAUDE.md 精簡 296→142 行品質反升實證）
- **量化佐證：** ANMA 使用 hooks + contracts 達到 0/20 架構違規（vs 無約束時 13/19 違規）
- **設計分層（推論）：** CLAUDE.md = 知識與偏好（LLM 自主判斷）；Hooks = 邊界強制（程序保證）
- **來源：** "I stopped writing rules in CLAUDE.md and started writing hooks"（Reddit r/ClaudeAI，06-22）；ANMA（github.com/anma-labs/anma，HN score 3，06-22）

#### ANMA 架構邊界合約：讓便宜模型也能守規的強制機制（2026-06-22）

- **核心模式：** 以 YAML 合約（contracts）明確定義架構邊界，搭配 CLAUDE.md 與 Hooks 強制驗證；使 Haiku 4.5 等低成本模型在嚴格規則下也能正確運作，無需昂貴旗艦模型
- **實作方向：**
  - 在 `.anma/contracts/` 下定義 YAML 格式的架構規則（如「禁止直接呼叫資料庫、必須透過 Repository 層」）
  - 將合約規則注入 CLAUDE.md，使 AI 知曉邊界
  - 以 Pre-tool Hook 或 PostToolUse Hook 攔截違規行為，阻止代碼寫入
- **量化數據：** 無 ANMA 時 13/19 測試案例違反架構規則；有 ANMA 後 0/20 違規（來源測試）
- **解決的問題：** AI coding agent 在追求速度時系統性地繞過架構約束；CLAUDE.md 建議層無法阻止 agent 的快捷路徑行為
- **適用場景：** 有明確分層架構（Clean Architecture、DDD）的企業級專案；需要讓成本較低的模型參與生產代碼生成的場景
- **注意事項：** HN score 3，社群接受度尚早期；YAML 合約需與實際架構同步維護，否則成為新型設定負債
- **來源：** Show HN: ANMA, boundary contracts for cheaper AI coding agents（github.com/anma-labs/anma，HN score 3，06-22）
- **相關視角（HN 2）：** "I Built an MCP Server in 200 Lines of Go"（medium.com/dev-genius）——將 MCP endpoint 視為 AI 時代的 API contract，200 行 Go 示範最小實作；核心「合約優先」概念已由 ANMA 覆蓋。

#### 平行 Agent 模式：串行 vs 並行工作流效能差距（2026-06-21）

- **核心模式：** 將 agent 工作流從串行（一次做一件事）重構為並行（同時執行多個獨立子任務），可顯著提升整體吞吐量並縮短等待時間
- **實作方向：**
  - 識別任務相依圖（DAG），找出可平行執行的分支（如：同時搜尋多個資料來源、同時執行多份測試）
  - 使用 Sub-agent 或 Multi-agent 架構分派平行工作，各 agent 擁有獨立 context 避免干擾
  - Orchestrator agent 負責合併各子 agent 結果，並處理衝突與整合邏輯
- **解決的問題：** LLM 在串行工作流中的「等待」成本高昂——一個 agent 等待 API 回應或 IO 操作時，整個流程停滯；並行化可將等待時間轉為有效工作
- **適用場景：** 多資料來源研究任務、並行測試執行、獨立模組同步開發；不適合強相依的線性任務（後一步需要前一步輸出）
- **注意事項：** 並行 sub-agent 各自消耗 token；需估算並行成本是否優於串行節省的時間；cc-fleet 模式（廉價模型執行、Opus 設計）可降低並行成本
- **來源：** dev.to/kanfu-panda（2026-06-21）；cc-fleet（HN score 3）

#### Agent Loop 事件驅動：以觸發條件取代 sleep 輪詢（2026-06-21）

- **核心模式：** Agent loop 不應無條件 sleep 等待，而應改用事件驅動（event-driven）設計——只在有實際工作時才喚醒 agent，避免 5 分鐘以上的定期 sleep 帶來的 token 浪費與 context 過期問題
- **實作方向：**
  - 以佇列（queue）、webhook、檔案監聽或 diff 偵測作為喚醒條件，取代 `sleep(300)`
  - 若條件不成立，agent 直接退出或等待訊號，不進入 Claude 呼叫
  - 搭配 Stop Hook 設計明確的完成條件，防止 loop 無限運行
- **解決的問題：** `sleep 5 分鐘` 後喚醒仍需重建 context，且消耗 token 確認「是否有工作」；長期 idle 的 agent 累積大量「確認無工作」的 token 費用
- **適用場景：** PR review bot、CI/CD 監聽型 agent、定時輪詢類自動化任務；不適合需即時互動的對話型 session
- **與既有模式的關係：** 延伸自 Loop Engineering 模式（2026-06-19），強調「觸發條件設計」是 loop 品質的關鍵
- **來源：** dev.to/mjmirza "Stop Sleeping Your Agent Loop"（2026-06-21）

#### MCP Server 信任邊界審查：連接 MCP 即擴大攻擊面（2026-06-21）

- **核心模式：** 連接 MCP Server 給 agent 賦予「手」的同時，也給陌生人開了一扇門；每個 MCP 連接都需要明確的信任評估，而非預設信任
- **實作方向：**
  - 最小掛載原則：只掛載當前任務需要的 MCP，任務結束後移除
  - 審查 MCP Server 來源：優先使用官方或有公開稽核的 server；自建 server 需限制執行範圍
  - 隔離敏感操作：涉及檔案系統、網路請求、程式碼執行的 MCP，需明確限制 agent 可觸發的操作範圍
  - 搭配 Pre-tool Hook 驗證：在 MCP 工具呼叫前執行安全檢查（參考 Hooks 強制執行機制模式）
- **解決的問題：** MCP 連接帶來的攻擊面包括：惡意 MCP server 注入指令、MCP tool 被提示注入利用（如 Agentjacking/Sentry DSN 攻擊向量）、意外觸發高風險操作
- **適用場景：** 所有使用 MCP 工具的 Claude Code 工作流，尤其是有網路請求或系統寫入權限的情境
- **注意事項：** MCP context bloat（9 個 server = 38k token 冷啟動）是效能問題；信任邊界是安全問題——兩者都要分別處理
- **來源：** dev.to/rapls "Connecting an MCP server gives your agent hands..."（2026-06-21）

#### CLAUDE.md 規則總量上限：每新規則必刪一條（2026-06-20）

- **核心模式：** 對 CLAUDE.md 規則數量設定硬上限，每新增一條必須主動刪除一條舊規則，防止設定熵增（configuration entropy）
- **實作方向：**
  - 設定個人上限（如 15 條）並在新增前審視現有規則是否仍有效
  - 評估問：「這條規則最後一次真正影響 agent 行為是什麼時候？」無答案則候選刪除
  - 搭配版本控制，刪除規則前 commit 保留歷史
- **解決的問題：** 規則堆積後 agent 遵守率下降；過長的 CLAUDE.md 稀釋每條指令的有效性（「296→142 行品質反升」社群實證）
- **適用場景：** 個人長期維護的 Claude Code 工作環境；不適合需要頻繁增加領域規則的專案型使用（上限設定應因人而異）
- **來源：** dev.to/mjmirza（2026-06-20）

#### Context 裁剪 Tool Output 策略（2026-06-20）

- **核心模式：** 解決 Claude Code 長 session 退化的關鍵不是「加更多 context」，而是主動裁剪 tool output，防止 context 腐蝕（context rot）
- **實作方向：**
  - 限制工具輸出長度（截斷或摘要化 tool 回應，而非全量塞入 context）
  - 分 session 隔離不同任務，避免無關 context 跨任務污染
  - 任務重置前先保存關鍵摘要，再開新 session
  - 壓縮對話歷史：以摘要替代原始對話流
- **解決的問題：** 「Claude 越用越笨」現象；3 小時以上任務中途失憶、計劃漂移
- **適用場景：** 長 session 的 agentic 任務、多工具協同工作流、CI/CD 自動化 agent
- **注意：** 與 spec-driven development 結合效果更好——先有規格文件，再讓 agent 在精簡 context 下執行（dev.to/kenimo49；Reddit r/ClaudeAI）
- **大型 Repo 優化（HN 9）：** Git Lazy Mount（github.com/mohsen1/git-lazy-mount）——AI session 按需 fetch 大型 repo，附 sgrep 繞過全量 grep；HN score 9，適用 1GB+ monorepo；🔎 **查無官方**（標 2026-08-10｜查 git-lazy-mount、monorepo｜複 2027-02-20）｜**採用訊號**：官方無對應說明；[repo](https://github.com/mohsen1/git-lazy-mount) 為 19 星、3 forks，最後 push 2026-07-03（2026-12-26 查證），未見擴散。README 作者自報（單一來源）：20 個 repo 的磁碟用量比 `git clone --depth 1` 少 5.5 倍，僅支援 Linux。

#### Loop Engineering：條件觸發的 Claude 執行設計（2026-06-19，更新 2026-06-20）

- **核心模式：** 不讓 Claude 持續輪詢，而是設計「只在有實際工作時才觸發」的執行迴圈；解決 agent idle 時浪費 token 與上下文的問題
- **實作方向：** 在 loop 入口加入工作偵測條件（如佇列非空、事件觸發、diff 存在），條件不成立時 agent 直接 sleep 或退出，不進入 Claude 呼叫
- **具體工作流抽象（2026-06-20 補充）：** Boris Cherny 名言「我不再 prompt Claude，我寫 loop 讓 loop 去 prompt」的完整拆解——PR review、測試、push 等可拆解為觸發條件 + 執行步驟 + 結果驗證三段 loop；「設計 loop」取代「設計 prompt」是哲學升級（techstackups.com guide）
- **適用場景：** CI/CD 監聽型 agent、PR review bot、定時輪詢類任務；不適合需即時響應的互動式 session
- **與既有模式的關係：** 延伸自 Boris Cherny「Loops 是未來」論述，但強調「有意義的迴圈」而非無條件輪轉（Reddit r/ClaudeAI）

#### Self-rewriting CRM：AI agent 驅動的自我重構應用架構（2026-06-19）

- **核心模式：** 應用系統以 AI agent 為改寫引擎，使用者以自然語言描述需求，系統動態重寫自身邏輯而無需傳統開發介入
- **具體案例：** 開發者建置的 CRM 系統，非開發者可直接描述「希望追蹤客戶最後聯繫日期」等需求，agent 自動生成並整合相應欄位與邏輯
- **架構要素：** 需要嚴格的 schema validation、rollback 機制、人工確認節點，避免 agent 修改破壞核心業務邏輯
- **限制與風險：** 適合邊界清晰的 CRUD 類功能擴充；複雜關聯邏輯或安全敏感操作不宜自動重寫（推論）（Reddit r/ClaudeAI）
- **訊號：** 單一經驗談，無機制驗證，待社群佐證

#### Spec-driven Development CLI：規格驅動開發工具鏈（2026-06-19）

- **核心模式：** 透過 CLI 工具強制要求開發者先撰寫規格文件才能執行 AI 代碼生成，以工具層約束取代文化層自律
- **工具實例：** opsx spec-driven-development-toolkit，整合 Claude Code、OpenCode、Codex，在無規格文件的情況下拒絕執行代碼生成指令
- **解決的問題：** Boris Cherny「coding is solved」後社群對 vibe coding 的反思——無規格的 AI 代碼容易偏離實際需求並累積技術債
- **注意：** 對應工具（opsx）已被 HN flagged，社群接受度尚待觀察（GitHub davidpv/opsx-spec-driven-development-toolkit）
- **訊號：** 單一經驗談，無機制驗證，待社群佐證

#### AI 工具採用漸進原則：先用最輕量的選項，證明會重複使用才上重機具（2026-06-18）

- **核心模式：** 為 AI coding agent 新增能力時，優先採用最輕量的形式——procedure file（純文字流程說明）優於 CLI 工具，CLI 工具優於更重的整合方案；只有在證明會被重複使用後，才值得投入建置較重的機制
- **協作演化案例：** 作者發布此原則後，一名留言者將其改寫為更完善的版本，作者記錄了社群協作改進規則本身的過程，呈現「規則也該被持續迭代」的示範案例
- **適用場景：** 判斷是否該為某項重複性工作寫 Skill / Hook / MCP 整合，或先用一份 procedure file 手動起步即可
- **與既有模式的關係：** 與「CLAUDE.md 規則總量上限：每新規則必刪一條」（06-20）同屬「控制 agent 配置複雜度」思路，本則聚焦「新增能力前的成本評估順序」
- **來源：** 「I published a rule for picking AI tools. A commenter rewrote it into a better one.」— dev.to / #claudecode（5 讚；依規則以內容第一手程度判斷，非讚數）
- **成熟度：** ⏳ 新興（單篇經驗談，尚待社群驗證）

#### Multi-agent 工作流

- **任務分解是核心難點**：社群詢問如何有效運用 20 個平行 Claude 實例，顯示 agentic 思維的學習曲線仍高
- **污染防止原則**：多 agent 協作時，讓各 agent 先獨立完成再互相審查，避免先看到他人答案後的收斂偏差（agent-order 的核心設計）
- **分支合併策略**：Claude Squad 以 orchestrator Claude 負責分派任務與合併 git 分支，而非讓各 agent 直接操作主分支

#### Skills 設計模式

- **觸發機制**：Skills 透過描述（description）自動觸發，適合封裝有明確情境的任務
- **知識框架化**：將外部知識（書籍、文件）轉為 skills，讓 Claude 在對話中自動引用對應框架
- **流程替代 README**：複雜設定流程包裝為 skill，比 README 更可靠且可持續維護
- **工具鏈封裝（HN 2）：** staffengineer.dev 將 OrbStack + Doppler + DigitalOcean 完整工作流封裝為 skills，強調「確定性高於靈活性」——setup 類 skill ROI 最高。

#### 模型使用策略

- **分層模型**：Sonnet 主力 + Opus 諮詢，節省約 60% 用量（未經獨立驗證）
- **推理強度 vs 安全邊界**：高推理強度不會放寬安全限制，兩者獨立控制
- ~~**Context window 縮減**：舊版模型將回退至 200k context~~（已被取代：Claude Code v2.1.197 起 Sonnet 5 為預設模型，原生 1M context window，見 [[entities/sonnet-5]]、[[entities/claude-code]]；此條目保留作為歷史記錄，不再適用）
- **嵌入式成本感知路由**（Workweave Router，2026-06-27）：依請求難度自動路由到最佳模型，無需手動規則；解決 Opus 4.7 成本暴增問題，HN score 181 為近期社群工具最高分之一

#### CLAUDE.md 設計原則

- **精簡優於詳盡**：CLAUDE.md 保持精簡（parsh 案例），以「規則」（rule）而非「建議」（suggestion）撰寫，有效減少 AI 冗余代碼與行為漂移
- **問題定義先於實作**：Relay plugin 的核心洞見 — Plan Mode 提問層級若停在「實作細節」，AI 常繞過問題本質直接動手；拉升至「為什麼這樣設計」層級效果顯著
- **人工確認節點**：EvanFlow 每步驟設有確認節點，不自動 commit；此模式在需要嚴謹品質控制的場景比全自動化更受信賴

#### API 使用模式

- **Batch API 不適合 agent**：每筆 batch 需 90–120 秒，互動式 agent 5 輪對話變成 10 分鐘等待；Batch API 僅適合後台非同步任務（offline 評估、大批量處理）
- **Prompt Cache Race Condition**：連續兩次呼叫間隔過短（< 2 秒），第二次 cache miss 機率約 40%；生產環境應在 cache-dependent 呼叫間加入延遲（見 [[entities/claude-code]]）
- **網頁抓取 token 效率**：直接傳入 HTML 有效內容佔比約 20%，轉換為乾淨 Markdown 後可節省約 80% 的 token 消耗

#### Plugin 設計模式

- **避免不必要 context 載入**：最常見反模式是在每次對話開頭載入大量無關 context，直接消耗大量 token 配額
- **5 個通用設計模式**（2026-04-28 社群整理）：觸發條件明確化、context 最小化、step 拆分、成本監測、人工確認節點
- **Scrum 工作流轉外掛**：將固定流程轉為插件的實際成本對比顯示，設計不良的插件成本可達設計良好版本的數倍
- **實體控制擴展（Reddit）：** Android Remote Control MCP 新版（r/ClaudeAI）——Claude 控制 Android 手機任意 app，新版支援 Claude.ai / WebView；無 HN 分數，Reddit 分享，適用移動端 UI 自動化測試。

#### 費用可觀測性工具（Cost Observability）

- **Grafana + Prometheus 企業監控整合**（2026-05-14）：把 Claude Code 用量視為可觀測的系統指標，以 SRE 式監控 dashboard 追蹤開發者行為數據；在官方 OpenTelemetry 底層之上建立企業級 dashboard，是目前官方尚未內建的監控整合層；企業部署 Claude Code 時的標準監控模式
- **官方趨勢觀察：** Anthropic 已提供原生 OpenTelemetry 支援作為底層（`CLAUDE_CODE_ENABLE_TELEMETRY=1`，v2.1.75，feature-radar 2026-06-03），未來官方是否會進一步提供內建 dashboard 或企業監控整合尚不明確；Grafana 子模式的長期必要性取決於官方在此方向的推進速度。

#### 知識圖譜應用

- **Leiden 社群偵測建立程式碼知識圖譜**（graphify）：26 天達 450k+ 下載、40k stars，宣稱每次查詢可減少 71 倍 token 用量；意外使用場景包括 SQL schema、Obsidian vault、學術論文，顯示知識圖譜在非純程式碼領域也有廣泛應用
- **git-backed Markdown 知識庫**（NanoBrain）：< 50ms append 延遲透過 hook 在 session 結束時更新，整合 Gmail/Google Calendar/Slack，是目前完整度最高的 AI Agent 跨工具共享知識庫方案

#### Hooks 精細化控制

- **PreToolUse 四種 exit code**：Block（阻止工具執行）、Allow（放行）、Modify（修改工具輸入後放行）、Error（視為工具執行失敗）；官方文件僅介紹基礎用法，四種 exit code 的實際差異遠超文件描述，影響攔截、允許、修改等場景的設計決策（2026-09-23 註：官方文件的 exit code 只有 exit 2 會擋；Block／Allow 這類是 JSON 回傳的決策欄位 `permissionDecision`，不是 exit code，見 [[topics/community-pattern-trends]] 趨勢一）
- **PreToolUse 是一台小型狀態機**：每次工具調用前皆可插入判斷邏輯，結合 exit code 可實現精細的工具調用治理

## 2026-05

#### Token 路由與成本優化（2026-05-02）

- **CLAUDE.md 路由規則委派低優先任務**：透過 CLAUDE.md 路由規則，將批量文件讀取、樣板生成等繁瑣任務委派給 $0.02/call 的低成本模型（如 Kimi K2.5），在不升級訂閱的前提下大幅提升 Pro 額度使用效率
- **異質模型路由的關鍵設計**：任務特性決定路由目標；對話性推理走高能力模型，批量機械性任務走低成本模型；可在同一 CLAUDE.md 用條件規則控制

#### CLAUDE.md 領域化安全規則（2026-05-03）

- **技術棧專用防護規則**：針對 Kubernetes 的 13 條 CLAUDE.md 規則，防止 Claude 產出 latest tag 使用、缺少資源限制、過度授予 cluster-admin 等高風險配置；顯示 CLAUDE.md 已從通用指令發展至特定技術棧的系統性安全防護框架
- **可複用安全規則庫**：K8s 規則的整理模式可推廣至其他高風險領域（資料庫操作、IaC 配置、CI/CD 管線），將領域知識轉為 CLAUDE.md 規則是安全工程化的新思路

#### Multi-agent CLAUDE.md 衝突防範（2026-05-05）

- **11 條多 agent CLAUDE.md 最佳實踐**：針對多個並行 Claude Code session 可能產生的衝突整理出 11 條規則，涵蓋：獨立工作區邊界定義、禁止跨 agent 直接修改共享狀態、明確指定 merge 責任的 orchestrator 角色、每個 agent 的讀/寫範圍白名單等；對已採用多 agent 工作流的開發者是即戰力指南
- **P2P 加密多 agent 聊天室**：兩位開發者各自執行本地 Claude Code session，並接入同一個 P2P 加密聊天室，讓 AI 代理互相協商前後端規劃細節，人類僅負責監督與介入；被社群視為「非正式多 agent 協作」的具體可行實作

#### Session 記憶與搜尋工具生態（2026-05-05）

- **Session 語義搜尋**（Claude-Find）：解決 `/resume` 僅支援第一條訊息或名稱篩選的痛點；每月累積數百個 session 的重度用戶可用語義搜尋定位過去決策脈絡，並注入現有 session
- **本地 RAG 持久記憶**（Memex）：本地 RAG + 離線 embedding，所有資料留存本機，以 MCP 接入，無需額外 API 金鑰；直接解決雲端 AI 記憶的隱私疑慮
> **官方趨勢觀察：** 本節原有的第三個子條目「多 session 互通（Claude Relay）」與另一節點「跨 Session 通訊插件」（`/qu`／`/ans` 雙向問答橋，2026-05-07）**已由官方功能完全取代**——Claude Code v2.1.224 起內建 `ListAgents` 與 `SendMessage`（官方文件 2026-08-09 確認；macOS／Linux 自該版、原生 Windows 自 v2.1.234），兩者均已移除。**未被取代的是編排層**：官方提供的是點對點訊息傳遞原語，不含依相依性自動排序高階流程（見 [[entities/claude-code]] issue #24798 與 [[topics/official-community-gap]]）。本節保留的語義搜尋與本地 RAG 兩個子條目，官方亦尚未對應。

#### Token 大量降耗策略集中出現（2026-05-05）

- **7 個降耗實務技巧**（KDNuggets）：Claude Code 高 token 成本主要來自膨脹的 context（歷史訊息、已讀檔案、工具輸出、CLAUDE.md），而非單次 prompt 長度；降耗應從 context 管理入手，而非壓縮 prompt
- **Caveman Skill 實測 65% 降耗**：評測一個宣稱可削減 65% token 的 Claude Code skill，作者實測後效果顯著，但節省幅度依使用情境差異較大；對訂閱配額告急的用戶具參考價值，與 4/29 的「兩字 prompt vs 複雜外掛」基準測試形成對照
- **企業「穴居人模式」採用確認**（2026-07-01，404 Media）：企業透過極簡輸出插件要求 AI 以最少文字回應，OpenAI、Nvidia、GitHub 開發者已採用；將 Caveman 模式從「個人省費技巧」提升至「企業級降本策略」，與 Caveman Skill 65% 實測互相印證；[報導](https://www.404media.co/companies-are-making-claude-and-codex-talk-like-cavemen-to-stop-ais-soaring-costs/)（404 Media；HN score 4）

#### Backend 替換模式（2026-05-04）

- **環境變數後端切換**（DeepClaude 模式）：僅需修改 `ANTHROPIC_BASE_URL` 等少數環境變數，即可將 Claude Code 的 agent loop 導向其他 LLM 後端（如 DeepSeek V4 Pro）；HN 543 則討論凸顯社群對低成本替換的高度需求，雖然 DeepSeek 官方文件早已說明此方法，顯示這屬於「已知但被廣泛重新發現」的功能
- **本地 LLM 無侵入切換**（claudely）：在保留 Claude Code 完整插件生態（Skills、MCP、Hooks）的前提下切換後端至 Ollama/LM Studio/llama.cpp，無需修改主配置文件，讓開發者兼得生態完整性與本地模型的低成本優勢

#### CLAUDE.md 防腐爛機制（2026-05-04）

- **CLAUDE.md「腐化」問題成為主題**：長期使用 Claude Code 後，CLAUDE.md 常出現修正過的行為再次復發、規則膨脹失焦等「腐化」現象
- **Retro Loop 機制**（Patina CLI，MIT，已上 npm）：透過「回顧循環」定期回顧並更新 AI harness 設定，移除過時規則、整合新規則，防止配置腐化
- **腐化的根本原因**：規則是否仍有效缺乏持續驗證機制；規則只增不減；修復後無回歸測試確保規則仍適用

#### Agent Context 新鮮度問題（2026-05-04）

- **長 session 中 agent 重複讀同一檔案**：Claude Code 在長工作階段中不斷重讀相同文件、不記得程式碼修改歷史，造成重複工作與上下文喪失
- **時間感知代碼庫表示層**（Memtrace）：為 codebase 建立持久的時間感知表示（time-aware representation），讓 agent 能追蹤「哪些地方改了、為什麼改」，而非每次重讀猜測；此概念直接對抗 stateless agent 的核心缺陷

#### 結構化 Agent 框架設計（2026-05-04）

- **Pilot Shell 三指令框架**：
  - `/spec`：TDD 完整流程，規格優先於實作
  - `/fix`：含複雜度自動偵測，超出標準修復路徑時自動中止，防止 agent 過度施工
  - `/prd`：需求文件生成
  - 定位在「輕量但有工程紀律」的中間地帶，兼顧自動化與人工控制

#### 本機持久化記憶架構（2026-05-08）

- **Local stack MCP 整合、39ms 檢索**：開發者分享自建本機持久化記憶層：本地向量資料庫 + MCP 整合，實現 39ms 快速檢索；同時解決每次對話從零開始，以及記憶庫成長後大量消耗 token 的雙重痛點
- **架構核心原則**：避免將全部記憶注入 context（token 消耗過高），改以語義查詢按需取回相關片段；本機方案同時解決雲端記憶的隱私疑慮，與 Memex 思路相近但強調自建可控性
- **意義**：是對 Managed Agents Dreaming 官方解法的社群自建補充，在等待官方成熟前已形成可用架構
- **輕量替代（HN 6）：** Iantha（kiloloop.com/iantha/）——純 Markdown + git 存儲，自動提取時間性任務跨 session 持久保存，無需向量 DB；HN score 6；🔎 **查無官方**（標 2026-08-10｜查 Iantha、kiloloop｜複 2027-02-20）｜**識別準確度**：[repo README](https://github.com/kiloloop/iantha) 描述從對話自動擷取有時效的事項，但未附準確度或評測數據；repo 為 1 星、最後 push 2026-06-24，未見獨立報導（2026-12-26 查證）。

#### Managed Agents 架構模式（2026-05-07）

- **Dreaming 記憶整合機制**：Agent 在任務間隙自動整理近期事件、萃取值得長期保留的資訊存入記憶，類似人類睡眠時的記憶鞏固；Anthropic 首次在官方架構層面解決長跑 Agent 的記憶持久性問題（對比：社群工具 Dreamer、NanoBrain 先行實現類似理念）
- **Outcomes 規格驅動執行**：規格文件（spec）成為 Agent 執行時的強制依據而非參考文件，Agent 需在完成後自我驗證輸出是否符合預定目標，是「Spec-Driven Development」原則的官方制度化；與 2026-05-02 社群整理的「規格驅動開發」趨勢相呼應
- **20 路並行子代理**：官方框架層面首次支援 20 個子代理同時執行，使 agent 任務分解（multi-agent）從社群工具（Harness、Claudette）走向官方原生支援
- **Claude Code Routines vs cron job**：Routines 與傳統 cron job 的核心差異在於 Agent 能對結果進行推理而非只執行固定指令——每晚自動摘要當天 commit、每週掃描過期依賴、每日彙整錯誤日誌趨勢等場景均已有開發者實踐

#### Git Log 作為除錯首要步驟（2026-05-07）

- **Claude Code 自動讀取 git log 除錯**：觀察到 Claude Code 在除錯任務時自動讀取 git log，以描述性 commit message（取代 "wip"、"fixed stuff"）讓 Agent 在幾秒內縮小問題範圍；此行為可透過良好 commit 習慣主動利用
- **多 session 協作技巧**：搭配 git worktree 讓多個 session 在不同分支上協作，git log 成為各 session 間共享 context 的天然媒介

#### MCP Code Execution Token 效率（2026-05-07）

- **MCP server 過多導致 context 在第一條訊息前就半滿**：大量 MCP 伺服器的靜態工具列表佔用大量 context；以 MCP code execution 取代靜態工具列表的方案，讓 Agent 動態獲取能力，兼顧擴展性與 token 效率，適合正在評估 MCP 架構規模的團隊

#### Speculative Parallelism 工作流（2026-05-06）

- **每個 agent 擁有獨立 git worktree + session + 終端機**（Claudette）：開源桌面工具讓每個 Claude Code agent 擁有完全隔離的環境，實現 speculative parallelism 工作流——多個分支可同時執行且無衝突；社群顯示已有開發者手動實踐類似做法數月，工具化使這個模式變得可複用

#### Hooks 強制執行機制（2026-05-06）

- **PostToolUse 強制執行 Claude 可能略過的步驟**：透過在 PostToolUse 等工作流節點觸發 shell 指令，可強制執行 Claude 可能「自行判斷可略過」的步驟（程式碼格式化、自動 commit、強制測試）；解決 agent 「自以為完成」的核心痛點，是比 CLAUDE.md 指令更可靠的行為約束機制
- **Hooks vs CLAUDE.md 的本質差別**：CLAUDE.md 是「建議」，模型可選擇忽略；Hooks 是「強制執行」，透過 shell 指令保證執行，適合不允許跳過的關鍵流程節點

#### CLAUDE.md 語言生態規則集爆發（2026-05-06）

- **各語言專用規則集同日密集出現**（olivia_craft + natevoss 等）：dev.to 同日出現 5+ 篇針對特定語言的 CLAUDE.md 規則集：Rails（防止 legacy 模式）、Kotlin（coroutine 安全）、Flutter/Dart（防脆弱行動端程式碼）、Scala（慣用函數式）、Modern C++（防 1998 風格）、CLI bug 除錯後整理的 4 條實戰規則；社群正在各語言生態快速建立 AI 導向開發規範
- **趨勢意義**：CLAUDE.md 語言專用化，從「通用 AI 指令框架」演進為「語言生態特定的安全防護與風格守衛工具」；產量和速度的加速預示一個社群驅動的 CLAUDE.md 規則庫生態正在成形

#### Claude Code 作為 MCP 協調中心（2026-05-06）

- **MCP Hub 模式**：將 Claude Code 作為 n8n、瀏覽器 LLM 介面等多個自動化平台的 MCP 協調中心，讓多個自動化工具統一透過 Claude Code 控制；適合需要整合多個自動化工具並統一介面的開發者，是 Claude Code 從「coding assistant」延伸為「自動化協調中心」的具體實踐

#### Self-improving Rules（2026-05-06）

- **將糾正（correction）泛化為通用規則**（claude-smart）：現有記憶體方案只存事實、無法捕捉用戶糾正；透過將糾正泛化為跨專案通用規則，解決「同樣錯誤一犯再犯」的問題；與 claude-mem 的差異在於 context footprint 更小，但是否能準確泛化糾正仍有爭議

#### PostToolUse 生產稽核日誌模式（2026-05-09）

- **企業部署的可觀測性解法**：利用 Claude Code 的 `PostToolUse` hook 在生產環境建立完整稽核日誌，逐筆記錄工具呼叫的 Bash 指令與目標 repo，解決「代理上週三下午 3 點到底執行了什麼」的可觀測性痛點
- **適用場景**：企業部署、合規要求（SOC2/ISO 27001）、事後審計，任何需要完整 agent 操作記錄的場景；可結合 re_gent（AI agent 版本控制）形成完整稽核鏈
- **實作模式**：`PostToolUse` hook 在每次工具呼叫後以 append 方式寫入日誌，記錄 timestamp、指令、目標 repo、執行結果；此為 Hooks 機制的企業生產級應用案例

#### Git Hooks 強制代碼品質（2026-05-09）

- **AGENTS.md / CLAUDE.md 中強制安裝 pre-commit / husky**：在 AGENTS.md 或 CLAUDE.md 中明確要求代理安裝並遵守 git hooks，讓 CI 層面對 AI 代理產出的程式碼進行強制品質控管
- **具體門檻**：提案設定每檔最多 600 行與 McCabe 複雜度上限 10，防止 AI 加速開發同時帶來的複雜度失控
- **關鍵原則**：代理絕不使用 `--no-verify`（除非用戶明確確認），將 git hook 從「建議」升格為「強制防線」；延續「Hooks vs CLAUDE.md 本質差別」（2026-05-06）的設計理念，將強制執行範圍延伸至版本控制邊界

#### 架構決策記錄（ADR）+ Claude Code（2026-05-09）

- **54 份 ADR 35 天**：作者在 35 天內產出 54 份架構決策記錄（ADR），主張在撰寫任何程式碼前先完成決策文件，每個功能有對應的 ADR 才開始 Claude Code 協作
- **與 Claude Code 工作流整合**：先完成 ADR 再讓 Claude Code 實作，有效降低代理方向偏移的風險；與 Mneme（repo-native ADR 注入）工具理念一致
- **方法論一脈相承**：「決策文件先於實作」與「問題定義先於實作」（Relay plugin）和「規格驅動開發」（2026-05-02）的社群共識一致，顯示 agent 工作流方法論正在走向成熟的規範化收斂

#### 本機圖資料庫降低 Session Token 成本（2026-05-10）

- **快取不跨 session 是費用主因**：每次新 session 因 prompt cache 不跨 session 需重新讀取大量相同檔案，是 pay-as-you-go 用戶 session 費用達 $6–10 的主要原因（類似 2026-05-05 的 token 降耗討論，但更聚焦 session 成本結構）
- **圖資料庫索引解法**：建立本機圖資料庫（graph database）索引整個 codebase，讓模型只讀取結構化摘要而非原始檔案；不使用 AST 或向量，而以 LLM 生成關係圖的方式具有創意，成功大幅壓低 session 費用
- **任務層級 token 預算**：Tokenyst 讓 Claude Code pay-as-you-go 用戶在任務層級設定 token 預算，每次提示後即時顯示剩餘額度與使用比例，是費用控管工具鏈的新補充

#### Multi-agent 研究調查團隊架構（2026-05-10）

- **六代理分工**：作者以六個功能各異的 agent（Scout、分析師、撰寫員等）打造「AI 企業應用案例地圖」，目前已累積逾 250 個真實案例
- **實務驗證意義**：此案例在大量 multi-agent 理論討論中提供可驗證的實務實作，展示 multi-agent 架構在知識蒐集與整理任務上的具體生產力；與 2026-05-01 的 Omar（100 agent TUI 管理）不同，聚焦在「任務驅動型 agent 分工」而非「管理介面」

#### AI Agent 語意層漂移 CI 測試（2026-05-11）

- **問題定義**：AI agent 在多日執行中可能悄悄偏離預期行為（語意層漂移 / semantic drift），傳統 CI 測試無法偵測
- **六秒 CI 測試**：作者分享如何用一個**僅需六秒**的 CI 測試偵測 agent 的語意層漂移，防止代理在不知情情況下偏離目標行為；方法論：在 CI 流程中定期對代理發送探針任務並比對輸出分布，用統計指標而非固定預期值判斷行為是否偏移
- **實踐價值**：對長期運行的 Claude Code agent 工作流（如 vibe coding loop、每日排程任務），語意漂移偵測是尚未被廣泛解決的 QA 盲點

#### 多代理 PR Review 超越官方工具（2026-05-11）

- **adamsreview 設計**：以平行子代理、多階段驗證與 JSON 持久狀態執行 PR review；每個子代理從不同角度（安全性、邏輯正確性、效能、可維護性）獨立審查，最終交叉彙整
- **作者聲稱效果**：在自測中比官方 /review、/ultrareview、CodeRabbit 及 Greptile 捕捉到更多真實 bug，同時誤報率更低；並支援與 Codex CLI 組成 ensemble review
- **生態意義**：官方 PR review 工具已存在的情況下，社群以多代理架構做出差異化，顯示 Claude Code 插件生態正走向深度定制，間接壓力測試官方工具的品質上限；需獨立驗證作者聲稱的效果

#### CLAUDE.md 記憶規則驗證技巧（2026-05-11）

- **金絲雀規則（canary rule）**：在記憶或 CLAUDE.md 中埋入特定「金絲雀指令」（如要求 Claude 在每則回應前加上特定奇特前綴），可快速驗證 Claude 是否確實載入並執行了記憶規則；若前綴未出現即可判定記憶未生效
- **直接詢問專案設定**：詢問 Claude「目前載入的專案設定內容是什麼」，可立即確認 CLAUDE.md 是否被正確解讀；搭配金絲雀規則，兩招形成 10 秒快速一致性檢查
- **適用場景**：對依賴 CLAUDE.md 或記憶系統的自動化工作流尤為重要，是社群自 CLAUDE.md candidate-context 架構揭示（2026-05-10）後催生的實用對策

#### AGENTS.md 跨工具插件簡報（2026-05-11）

- **統一配置文件**：以 AGENTS.md 作為跨工具（Claude Code、Cursor、GitHub Copilot 等）的統一插件簡報文件，讓不同 AI 工具共享相同的代理人配置說明，降低跨工具整合的設定重複成本
- **Kobiton 案例**：Kobiton 在跨工具自動化測試環境中實踐此模式，不同 AI 工具共享同一份代理配置，顯示 AGENTS.md 有潛力成為跨工具 AI 配置的業界標準
- **與 CLAUDE.md 的關係**：CLAUDE.md 是 Claude Code 專屬指令，AGENTS.md 是跨工具通用的代理簡報文件；兩者定位互補，AGENTS.md 解決的是工具綁定問題，CLAUDE.md 解決的是 Claude 特定行為調優問題

#### `/goal` Fire-and-Forget 自動化模式（2026-05-12）

- **官方新功能**：v2.1.139 推出的 `/goal` 指令代表 Claude Code 首次具備真正的 fire-and-forget 能力；用戶設定可驗證的完成條件後，每輪執行結束由一個小型快速模型判斷條件是否成立——未達成則自動開始下一輪，無需人工介入
- **適用場景邊界**：設計上適合有明確終態的長時間任務（模組遷移完成、所有測試通過、API 端點全部回應 200），不適合開放式或目標模糊的任務
- **社群反應**：Reddit 對 `/goal` 的反應熱烈，多名用戶形容這是「Claude Code 首個真正的 fire-and-forget 循環」，此版本包含 104 項變更；見 [[entities/managed-agents]]
- **Anthropic 抄自開源爭議**：部分社群成員指出 `/goal` 的概念早已在 OpenClaw 等社群工具中實現，質疑 Anthropic 是否長期觀察開源社群後直接內建功能而未給予信用，Anthropic 未回應

#### Writ 規則強制執行（Neo4j 知識圖譜 Pipeline）（2026-05-12）

- **問題**：Claude Code 常忽略 CLAUDE.md 中的規則，原因之一是 CLAUDE.md 作為 candidate-context（`<system-reminder>`）可被模型跳過；同時載入所有規則也因無關規則佔用 token 而降低精準度
- **Writ 的解法**：透過五階段 Neo4j 知識圖譜 Pipeline，在每次工具呼叫前自動擷取與當前任務語義最相關的規則子集，只注入相關規則，兼顧規則遵守率與 token 效率
- **技術架構**：以 Neo4j 儲存規則及其語義關係，每次任務啟動時依 context 做圖遍歷，找出相關規則集；比純 CLAUDE.md 文字比對更具選擇性，比全量載入更省 token
- **意義**：是「CLAUDE.md 強制執行」與「規則過多導致 token 浪費」這個雙重困境的社群工程解法，與官方 Hooks 機制（強制執行）和 CLAUDE.md（建議）的層次設計形成互補

#### 跨環境 Agent 記憶協定（ltm / Core Memory Packet）（2026-05-12）

- **現有方案的根本缺陷**：CLAUDE.md、`.cursor/rules`、AGENTS.md 等現有 agent 記憶方案均為 Markdown 文件，無法在不同編輯器、不同機器、不同 AI 模型之間攜帶和同步
- **ltm 的設計**：基於 JSON 協定（Core Memory Packet）的 Agent 記憶工具，設計上實現供應商中立的持久化記憶；Core Memory Packet 包含結構化的 agent 記憶資料（任務歷史、學習到的偏好、已知約束），可在任何支援該協定的工具間交換
- **跨環境攜帶性**：相比 Markdown 記憶方案，ltm 的 JSON 結構可被任何工具解析，不依賴特定 AI 工具的指令解讀機制
- **與其他記憶工具的定位差異**：Memex（本地 RAG）、NanoBrain（git-backed Markdown）、Dreamer（MCP → AGENTS.md 整合）均聚焦單一環境內的記憶持久化；ltm 的差異化在於跨工具、跨機器的記憶可攜性

#### 多模型路由工作流（Dragoman）（2026-05-13）

- **依問題類型路由模型**：開源 CLI 工具 Dragoman（約 800 行）讓 Claude Code 依問題類型自動路由至不同專業模型——新聞/時事查詢 → Perplexity；複雜推理 → Gemini；本機運算 → Ollama；Claude 作為整合層統整最終回答
- **4 模型並行 + 彙整**：支援四個模型同時執行相同 prompt，最後由 Claude 統整並標記分歧點；延續 Council（並行多模型）的設計理念，但聚焦 Claude Code 工作流整合而非一次性 prompt 比較
- **API 金鑰安全設計**：API 金鑰透過 1Password/Keychain 解析，完全不進入 Claude context，是 API 金鑰管理的安全最佳實踐範例
- **意義**：多模型協作架構從「實驗性」走向「工具化」；與 Token 路由策略（2026-05-02）的 CLAUDE.md 路由規則取向不同，聚焦不同工具的能力互補而非成本優化
- **相關工具（HN 1）：** cc-fleet（github.com/ethanhq/cc-fleet）——讓 Claude Code 作為 orchestrator 調度異質 LLM worker，HN score 1，採用訊號不足，附記待觀察。

#### 電話 MCP：AI 代理與實體通話整合（2026-05-13）

- **Cocall.ai 架構**：AI 代理撥打外線電話，遇到不確定的問題時自動暫停，轉回詢問使用者後再繼續通話；採用全雙工語音模型，支援 IVR 導航（按鍵選單）與電話轉接
- **人機協作模式**：不同於完全自主代理，此工具強調「遇到邊界問題暫停確認」的人機協作設計，是 Agent 操作確認節點概念在實體世界的延伸
- **意義**：是目前少見的 AI 代理從數位世界延伸至實體通話世界的案例；MCP 生態持續向現實世界操作延伸（繼 OpticOdds MCP、Cocall 等），顯示 Claude Code 生態已超出純開發工具範疇

#### Token Bloat 系統性對策（2026-05-13）

- **測試執行器輸出精簡**：Claude Code 用量限制促使開發者深入審計 context 消耗，作者聚焦測試執行器輸出，提出只保留「測試是否通過、哪項失敗、失敗位置」的精簡策略；預告這是系列文章的第一篇
- **根本問題框架化**：Token bloat 的主要來源是 context 膨脹（歷史訊息、測試輸出、工具回傳），而非 prompt 本身；系統性降耗需從 context 生命週期管理入手——此系列代表社群正在以系統化方式解決 token 效率問題，繼 token 降耗策略（2026-05-05）之後的更深度演進

#### 大規模子代理工作流實踐（2026-05-13）

- **Boris Cherny 的數千個子代理工作流**：Claude Code 創始人公開每晚讓數千個 AI 子代理執行「深度工作」的工作流，是 Managed Agents 20 路並行子代理能力在個人工作流中的極端應用，展示大規模 agentic 模式的可行邊界
- **與官方工具的正向回饋**：此工作流建立在 v2.1.140 改善的 subagent_type 匹配（大小寫不敏感）與 Agent View（統一 session 管理）基礎之上，顯示官方功能更新與社群使用案例之間的正向回饋；社群需求驗證官方功能優先序，官方工具降低社群工作流門檻
- **社群討論帶動**：被主流媒體（Business Insider、Let's Data Science）大幅報導後，社群對大規模並行代理架構的討論密度顯著提升；見 [[entities/boris-cherny]]、[[entities/managed-agents]]

#### Agent 持續運作架構（2026-05-03）

- **VPS 雙代理持續運作**：兩個 Claude Code 代理在 VPS 的 tmux session 中持續運作，自動開 PR 並發布 Discord 狀態更新，代理間可相互協調；架構概念類似「Claude Code 版 docker-compose」
- **OS 用戶隔離爆炸半徑**：每個代理使用獨立 OS 用戶，比容器化更輕量但仍能有效限制單一代理失控時的影響範圍，是 agent 架構設計的實踐案例

#### Git Worktrees 作為多 Agent 隔離原語（2026-05-23）

- **獨立工作樹隔離**：每個 Claude Code agent 運行在各自的 git worktree 中，擁有獨立的工作目錄、staged changes 和本地狀態，確保並行 agent 之間完全不互相干擾
- **比 OS 用戶更輕量**：相比雙代理 VPS 架構使用獨立 OS 用戶隔離（2026-05-03），git worktree 不需要 OS 層面的帳號管理，是更輕量的隔離原語，特別適合 CI/CD 或本機多任務場景
- **Superset 框架的底層機制**：社群工具 Superset（2026-05-23 首見）使用 git worktree 自動為每個並行 Claude Code 實例分配獨立工作區，將此模式工具化；與 FleetView 的概念類似，但聚焦在 worktree 而非 session 可見性
- **爆炸半徑最小化**：即使某個 agent 在本地 worktree 做了破壞性操作（例如誤刪文件），不影響主 branch 與其他 worktree；合併前可 review 全部 diff，強制加入人工審查節點
- **適用場景**：同時跑多個 feature branch、平行測試不同實作方案、CI 環境中不同 PR 的並行驗證

#### Framework-Specific CLAUDE.md 設計（2026-05-23）

- **框架防呆規則**：「CLAUDE.md for Svelte: 13 Rules」展示了針對單一框架（Svelte）客製化 CLAUDE.md 的方法論——明確列出「禁止使用 React 思維」（禁 JSX、禁 useState、禁 useEffect）的負面規則，防止 Claude Code 將訓練資料中 React 佔比過高的偏好帶入 Svelte 開發
- **負面規則的力量**：相比「請使用 Svelte 的 reactive statements」，「不要使用 useState」更能有效阻止 Claude Code 回退至 React 慣例；這延伸了「精簡 CLAUDE.md」（2026-04-25）的討論——精簡不只是少寫，而是寫對類型的規則
- **框架差異放大問題**：框架差距越大（例如 React → Svelte），模型產生慣性錯誤的頻率越高；框架特定 CLAUDE.md 的必要性與框架獨特性正相關
- **可複用範本化**：13 條規則格式結構化，社群可以複製並依自己的框架（Vue、Solid、HTMX）調整——這是 CLAUDE.md 最佳實踐從個人做法走向社群共享範本的跡象

### 時序流水帳（併自原社群時序頁，2026-05-01～05-22）

#### 2026-05-22
- **Spec-Driven Development 工作流（HN Show）**：多步驟生成規格（需求→程式碼分析→設計）→ 分拆子任務→每步之間**清除 context**再執行，藉此降低成本並提升 agent 表現；與 Managed Agents Outcomes 機制的「spec 作為執行依據」原則在社群層面形成呼應，是規格驅動開發在個人工作流的具體實踐
- **1 個 Claude agent 擴展為 agent 機群（5 步驟）**：作者從 AMD GitHub issue 中 Stella Laurenzo 分享的 50 代理機群運作方式得到靈感，整理出五步驟架構：任務佇列自動分配、夜間實驗可靠執行；與 agent-teamflow（9 slash commands）代表同一趨勢的兩種實作路徑
- **CLAUDE.md 自我演化現象**：作者追蹤三週後發現 Claude 在未受指示情況下自行為 CLAUDE.md 新增了 4 條規則，引發對 agent 自主性邊界的討論；與「Angular CLAUDE.md 13 條規則」（production-ready 元件指南）共同顯示 CLAUDE.md 配置已成本週社群最活躍的討論主題
- **個人 AI Agent 架構系列（CLAUDE.md 展示）**：前篇「100 個技巧」獲 9 萬次觀看，本週深入展示實際 CLAUDE.md 檔案結構，社群要求持續；顯示「完整展示 harness 設定」已是高影響力內容格式
- **零 NPM 依賴 Claude Code 插件架構**：作者分享在不依賴任何 npm 套件的情況下建構 Claude Code 插件（seo-survival-kit）的輕量化設計，強調插件架構可行的最小依賴方案

#### 2026-05-21
- **vibe-skill 委派撰碼模式（Claude 規劃 + Mistral 執行）**：開發者開源 vibe-skill，讓 Claude 負責規劃、任務分解與 diff 審查，實際撰碼委派給 Mistral Vibe；10 天 57M tokens 節省、成本降逾九成是「多模型角色分工」模式迄今最具數字說服力的實作，預示 Claude Code 生態向「Claude as orchestrator」演進
- **Claude Orchestra skill 管理框架**：社群工具 Claude Orchestra 提供多個 skill 的統一管理與版本控制框架，顯示 skill 生態從「個人使用」走向「工程化管理」的成熟跡象
- **atrium 可恢復瓦片式工作區**：macOS 應用 atrium 將 terminal、browser、task、notes 整合於可恢復的瓦片工作區，解決 session 崩潰後狀態遺失問題，是「工作流持久化」模式在桌面層的實作
- **the-knowledge-guy 知識圖譜 MCP**：開源 MCP 伺服器提供結構化知識注入，補強 /compact 後語意記憶遺失問題

#### 2026-05-20
- **engramx Skill Pack v4.0.0 token 優化實測（89.1% 減少）**：開發者在 87 個檔案（163K token）的專案中，透過 engramx Skill Pack v4.0.0 將 Claude Code 每次啟動需讀取的 token 從 163,000 降至 17,722（減少 89.1%），是目前社群最具體的「解決 session 失憶」量化案例
- **Repo 內嵌 `.claude/skills/` 架構護欄**：開發者分享將架構契約、腳手架決策樹、硬性限制寫入 `.claude/skills/` 目錄的實踐——任何人 clone repo 後 Claude Code 會自動載入，達到「架構護欄隨 repo 分發」的效果，無需額外配置
- **35 個 Claude Code Agent 協調設計**：單人工作室分享管理 35 個 Claude Code agent 協作的實踐，重點在如何以明確角色分工避免 agent 互相衝突、維持 quality gate 流程正常運作
- **Multi-agent Code Review 可靠性實測（41% 不一致率）**：讓三個 Claude Code sub-agent 審查同一個 PR，發現 41% 的評論彼此不一致，對「多 agent code review = 免費升級」的假設提出實證挑戰；建議搭配人工最終審查，不宜純依賴 multi-agent 結論
- **新工具**：TokenShield（本地 proxy 去除重複 tool_result，宣稱減少 40–70% token）、Logbox（dev log 導入 SQLite + MCP 查詢）、PrismoDev（本地掃描 context bloat 診斷工具）、claude-autopilot（多模型自動化 dev pipeline）

#### 2026-05-19
- **1000 小時 AI Coding Agent 工作流心得（人工介入節點設計）**：開發者在 1000 小時實戰後總結核心工作流：明確設置人工介入節點、主動限制 agent 自主度，避免「跨模組重構同名方法」等高破壞性錯誤；核心洞察是「把 agent 當強大工具而非獨立員工」——agent 擅長小範圍精準任務，放任大範圍自主決策才是高風險來源
- **7 步驟 AI 內容 SEO Pipeline（$0.45/篇，每天 15 分鐘）**：開發者開源以 Claude Code slash commands 串接的 7 步驟內容 SEO pipeline，每篇文章成本 $0.45、每天只需 15 分鐘，展示 AI 工作流在內容生產的具體落地數據；是目前社群分享中成本最低且有明確數字的 AI 內容生產案例
- **Android 惡意軟體逆向工程（Adafruit 案例）**：Adafruit 分享使用 Claude Code 逆向分析 Android 惡意軟體的實作案例，展示 AI 輔助資安分析在 APK 逆向場景的可行性；是繼 AliExpress 投影機惡意軟體（2026-05-18）後，連續兩日出現 AI + 資安逆向工程的案例，顯示此應用場景正在成形
- **Anthropic 跨部門 Claude Code 使用報告**：Anthropic 公開跨 10 個團隊（含法務、行銷等非技術部門）的 Claude Code 實際使用情況，是「AI coding 工具的使用範疇已超越傳統開發場景」的官方首次確認
- **新工具**：Claude Soul（跨 session 學習引擎，MCP + hooks，~200 session 後出現意外行為）、cdesktop（開源桌面整合 5 個 coding agent + 20+ 第三方模型）、InsForge（YC P26，coding agent 的開源 Heroku，直接部署後端基礎設施）

#### 2026-05-18
- **Agent 角色分工帶來 6.7 倍速度提升（3 角色拆分實測）**：開發者將單一「全能 Strategist Agent」拆分為三個專責角色後，相同 WebSearch 任務時間從 20 分鐘降至 3 分鐘（6.7 倍加速）；架構邏輯：角色專一化讓每個 agent 的 context 更精簡、指令更聚焦，是對「單一 Agent 越來越臃腫」問題的具體反向工程；可搭配 Managed Agents 20 路並行能力實現
- **多操作員 Claude Code 架構（Hub + MCP + CLI + Docker + 桌面監控）**：開發者展示企業級多操作員架構：Hub 協調層 + MCP 客戶端 + CLI + Docker 無頭工作者 + 桌面監控器，支援多人同步觀察同一 Claude Code 工作階段、跨 repo 路由子任務，且 Agent 可自行召喚更多 Agent；是目前社群分享中架構最完整的多操作員協作系統
- **速率上限前自動轉移工作流（agent-baton 模式）**：利用 Anthropic 使用量 API 預測速率上限到達時間，在觸及前主動警告並轉移進行中的工作至備用 session；解決 Claude Code 靜默中斷的長期痛點，是 `/loop` 失控事件（$6,000）後社群自發演化出的防護機制
- **Claude Cache 刷新策略：62.5 分鐘規則**：開發者推導 Claude 5 分鐘 Prompt Cache 的最佳刷新決策——「62.5 分鐘規則」說明在特定頻率下主動刷新比讓 Cache 過期更划算；對高頻 API 使用者（含 CI/CD 自動化、多 agent 協作）具有實際成本意義；見 [[entities/pricing]]
- **逆向工程 Android 惡意軟體實戰（資安研究場景）**：作者用 Claude Code 分析 AliExpress 35 美元投影機內建 Android 惡意軟體，自動回傳資料至未知域名；展示 Claude Code 在資安逆向工程領域的實際應用潛力，是繼 ESP32 Fault Injection（2026-05-12）後的第二個 Claude Code 資安研究代表案例
- **新工具**：Semble（code search 98% token 節省）、AnyFrame（微 VM Agent 沙盒）、Agetor（看板 Harness 排程器）、agent-baton（速率上限前轉移工作）、LockedIn（session 脈絡記憶插件）、Claude Usage Widget（桌面浮動 token 監控）

#### 2026-05-17
- **Claude Skills 作為 dotfiles 管理 + 子代理派生邊界探索**：開發者分享將 Claude Skills 視為個人化配置（類似 dotfiles）進行管理的心得，並記錄 skills 意外觸發子 agent 派生的實際案例；`ask_user_input_v0` 工具存在最多 3 問題 / 4 選項硬性限制導致靜默壓縮，技術社群開始系統性質疑 Skills 機制的透明度與可控性；見 [[topics/community-tech-discussions]]
- **Anthropic Generator-Evaluator 多 agent 架構實踐（12 輪對抗迭代）**：開發者仿照 Anthropic 工程部落格公布的 Generator-Evaluator 架構（靈感來自 GAN），以 Kiro CLI 進行 12 輪對抗式迭代生成行銷網站；架構要點：Planner 單次執行 → Generator ↔ Evaluator 循環，各 agent 零共享 context，對抗性循環比單輪生成顯著提升輸出品質
- **持久性自主 agent 系統工程達新高度**：開發者幾乎完全以 Claude Code 建構持久性 agent 系統，具備語義 + 情節雙重記憶、德英雙語語音對話、情緒狀態追蹤、螢幕感知、自主排程任務、即時 SaaS 生成等功能；是迄今社群分享中功能最完整的 agentic 工程作品，呼應 [[entities/boris-cherny]] 的「Loops 是未來」哲學
- **Context 管理 4 工具最佳實踐**：社群整理 Anthropic 官方 Best Practices 文件中的 4 種 context 管理工具（超越 `/clear` + `/compact` 的二元認知），提供更細緻的大型 codebase 長工作階段管理策略；在有 3–8 MB 原始碼的大型主題中，開發者開始系統性討論每任務後是否應強制 `/clear`
- **Design-to-code CSS 規格先行工作流**：前端開發者分享設計稿轉碼最佳實踐：先讓 Claude 生成完整 CSS 規格文件與設計交接文件，再執行轉碼，可有效避免「差不多就好」的設計意圖流失；此「先規格後實作」模式與規格驅動開發哲學高度一致
- **100 個 Claude + Codex 平行 session 行銷診斷**：開發者工具首發後零互動，立即同時啟動 100 個 Claude + Codex agent 進行行銷診斷，30 分鐘取得改善 playbook；展示「用 AI 診斷 AI 工具行銷失敗」的自我修復實驗路徑，也是目前社群最大規模平行 agent 批次分析案例之一
- **Claude + SSH 伺服器存取替代 Dispatch**：開發者透過 `list_vms` 與 `run_command` 工具讓 Claude Chat 取得伺服器 SSH 存取權，解決無法隨時開啟筆電執行 Claude Code 的痛點，代表「Claude Chat 作為 agent 觸發點」的邊界持續延伸
- **Grounded Code AI 開發方法論系列（dev.to）**：連發四篇涵蓋應拋棄的「人工時代昂貴習慣」、以 spec.md 為核心工件、五步驟開發循環（spec → plan → implement → verify → consolidate）到局部性 + 合約 + 隔離十大原則，是目前最系統性的 AI 輔助開發方法論整理之一
- **Adobe Lightroom CC Linux 移植**：開發者借助 Claude Code 完成 Lightroom CC 在 Linux 上的主要移植工作（Phoronix 報導），是 Claude Code 處理複雜跨平台工程任務的代表性現實案例
- **新工具**：shipcheck（讀取 Claude Code / Cursor session log，輸出費用分解 + 檔案修改熱圖 + 安全掃描，完全離線；附帶發現 `@anthropic-ai/sdk` 常被誤寫為 `@anthropic/sdk` 的 package hallucination 問題）、machine（每個專案獨立 Lima VM，預設 Claude Code + Codex，session-only secrets 解決 supply chain 安全疑慮，Show HN）、cv-claw（Claude Skill 履歷生成器，HTML 模板 + JSON 資料層分離，Show HN）、Gonfire（分析應徵者 Claude Code session log 評估解題思維，面試替代 leetcode 新方案，Show HN）

#### 2026-05-16
- **API 費用焦慮達本週最顯著集體高峰**：6/15 計費調整背景下，同日出現大量成本控管教學——「7 種降費策略」（$200–800 月費區間開發者適用）、「不修改代碼省 10–30%」（prompt caching 與路由優化）、bootstrapped 創業者費用管控討論、Claude Code 替代方案整理；成本焦慮主導本週技術熱度，形成集體情緒；見 [[entities/pricing]]
- **Custom base URL 串接多 API provider**：Claude Code 透過自訂 base URL 串接非 Anthropic 的 API 提供商（GPT-4o、Gemini 等），達到降價、自動 failover 或多模型混用；在 6/15 計費調整前夕，此類繞道方案關注度明顯上升，是 6/15 後「多 LLM 混合策略」的實踐路徑之一
- **Agentic RAG + eval harness 防幻覺（50K→5K token 案例）**：開發者以 BM25 + Obsidian vault 建立工程書籍 RAG 系統，token 消耗從 50,000 降至 5,000，同時建立 eval harness 驗證 Claude 是否幻覺，是少數將「驗證機制」系統性納入工作流的實戰案例；見 [[topics/community-tech-discussions]]
- **X 開源演算法 + Claude Code 文件化案例**：開發者使用 Claude Code 閱讀 X（Twitter）開源的推薦演算法，整理為平易近人英文說明（完整 8 步驟），是 Claude Code 用於「理解大型陌生程式碼庫並文件化」的典型案例，展示技術文件化上的實用價值
- **非工程師 × Claude Code = 完整 MCP 伺服器（6 個月心得）**：台灣非工程師背景創業者獨自用 Claude Code 開發 MCP 伺服器六個月；核心洞察：「Claude 能寫任何代碼，但產品決策、架構取捨仍需人來做；非工程師的優勢在於沒有技術偏見，更容易做出以產品為中心的架構決定」
- **新工具**：Code Quest（Web UI 互動模式，針對 6/15 計費設計）、CostHawk（公開 token 用量排行榜，Claude Code/Codex/Cursor 三方比較）、AI 引用資格稽核 MCP（13 工具，AI 原生 SEO，無需 API key）、answering machine MCP（Claude Code 用戶間留言功能）

#### 2026-05-15
- **MCP 麥克風整合——語音驅動 Claude Code**：開發者透過 MCP 整合麥克風，讓 Claude Code 在需要更多脈絡時主動發出語音提問，使用者口語回答後繼續執行；突破傳統文字輸入互動模式，是 Claude Code 人機介面實驗的代表案例，呼應 [[entities/cat-wu|Cat Wu]]「AI 主動性（proactivity）」方向
- **破壞性操作安全閘門工具（GrapeRoot Pro）**：「Claude 刪除整個專案」類帖子持續增加（近期 700+ 留言），催生破壞性操作閘門設計——執行 `rm -rf` 等高危指令前自動顯示受影響檔案清單（含讀寫次數、最後存取時間）並暫停，需使用者確認後才繼續執行；見 [[topics/ai-agent-safety]]
- **長期 auto-memory 品質管理（3 個月案例）**：在同一專案跑三個月 auto-memory 後出現命名分歧、frontmatter 缺失、搜尋失效等退化問題，作者撰寫命名規範強制執行 skill + bash 審計腳本自動偵測品質漂移；是長期 agentic 工作流記憶管理挑戰的首個公開系統性應對案例；見 [[topics/ai-agent-safety]]
- **平行子代理成本分析（有官方數字支撐）**：引用 Anthropic 官方數據（多 Agent 系統約消耗 15 倍 token，快取命中可降至 10%），以具體計算說明哪些任務適合平行子代理、哪些反而成本暴增；是近期少見有官方量化支撐的 multi-agent 成本分析文
- **「monk」靜默模式 skill——節省 25% 上下文視窗**：讓 Agent 執行期間保持靜默、僅在完成後輸出標準化結果，實測節省約 25% 上下文視窗容量（佔全 session token 節省約 3–5%）；適合批次自動化任務、不需即時追蹤過程的場景；與 `/background` 指令應用場景高度重疊
- **PlanBridge 行內計劃書評審**：透過 Agent hook 在本地瀏覽器渲染 Markdown 計劃書，讓使用者直接在計劃文字上留行內評論，解決終端機審閱 Agent 計劃時難以精確標注的 UX 痛點；是「human-in-the-loop」審閱流程的新工具形態
- **CLAUDE.md 精簡反思（Token 成本上升背景下）**：6/15 計費變更催生 CLAUDE.md token 成本意識——冗長 CLAUDE.md 每次對話消耗大量 token 但對行為改善有限，精簡設計成為成本敏感期的新議題；配額將至自動收尾工具（my-time-has-come）同日出現，反映 Pro 方案配額焦慮形成系統性需求
- **「90 天 Claude Code vs Cursor」比較結論**：同時使用兩工具 90 天後的比較共識：Claude Code 更適合 Agent 驅動自動化任務，Cursor 在互動式編輯體驗仍有優勢，建議依工作流性質選擇而非二擇一；與 [[topics/competitor-landscape]] 的分流討論形成互補視角
- **新工具**：PlanBridge（開源行內計劃書評審）、my-time-has-come（配額將至自動收尾）、MCP 麥克風整合（語音提問）、GrapeRoot Pro 安全閘門

#### 2026-05-14
- **訂閱 programmatic 用量剝離——費用可觀測性工具需求爆發**：6/15 起 `claude -p` / Agent SDK 改按全額 API 費率計費，直接推動 token 成本分析工具密集出現同一天：Ledger（Rust，PR 層級 token 追蹤 + macOS 選單欄 + Web dashboard）、Clawdmeter（ESP32-S3 實體 token 監控面板）、Grafana + Prometheus 監控 dashboard；費用可觀測性從「選配」成為「必備」；見 [[entities/pricing]]
- **多 LLM 混合架構作為訂閱費用因應策略**：Opus 4.7 擔任決策 orchestrator、DeepSeek V4 Pro 承擔大量 token 輸出的混合架構，在 Max20 方案下最大化性價比；「高能力 orchestrator + 低成本 worker」的跨廠商架構預計成為 6/15 後的主流因應方式；見 [[entities/pricing]]
- **PTY 終端模擬繞過工具（claude-pee）**：透過 PTY 模擬互動終端執行 claude、注入輸入並用 stop hook 截取輸出，使 `-p` 用量不進入獨立信用池；繼 Claw-Code 後第二個以工程手段繞過 Anthropic 限制的社群工具，作者坦言為臨時方案
- **雙向 HTML 工件生成（agent-html-skills）**：受「HTML 的非凡有效性」文章啟發，讓 Claude Code 在認為必要時**主動**生成 HTML 視覺化輸出（非用戶觸發），並支援自動提交回介面；是「agent 主動視覺化」工作流的首個開源實現，與 [[entities/cat-wu|Cat Wu]] 訪問「主動性（proactivity）」方向呼應
- **「週末 + Claude Code = 替代商業訂閱工具」持續驗證**：同一天出現兩個案例——Tauri macOS 語音輸入 app（取代 $15/月 Wispr Flow）與 Bloomberg 風格股票分析工具（取代付費訂閱），均由領域知識持有者（非工程背景）用幾天完成；印證「領域專家 × Claude Code」的快速工具化路徑持續成熟
- **commit-triggered 學習技能模式**：每次 commit 後觸發學習提示的 Skill，概念是將開發流程轉化為刻意練習機會；社群評論認為包裝過度（底層僅 bash + LLM 提示），但「anti-skill-atrophy 整合於開發工作流」的方向持續共鳴；見 2026-05-09 skill atrophy 討論串
- **新工具**：Ledger（Rust PR token 成本追蹤）、Clawdmeter（ESP32-S3 桌面 token 面板）、Grafana Dashboard（Claude Code Prometheus 監控）、agent-html-skills（雙向 HTML 工件）、Lanes v0.39（GitHub/Linear 雙向整合）

#### 2026-05-13
- **Boris Cherny 每晚數千個 AI 子代理工作流**：Claude Code 創始人公開讓數千個子代理夜間執行「深度工作」的極端 agentic 工作流，被 Business Insider 與 Let's Data Science 主流媒體大幅報導；是個人生產力 agentic AI 的里程碑案例，也是「Loops 是未來」哲學的公開極端實踐；見 [[entities/boris-cherny]]、[[entities/managed-agents]]
- **v2.1.140 subagent_type 匹配改善**：大小寫不敏感及分隔符號不敏感，`"Code Reviewer"` 可自動解析為 `code-reviewer`，降低子代理配置的摩擦，推動多代理架構的易用性；見 [[entities/claude-code]]
- **Dragoman 多模型路由 CLI**：約 800 行開源 CLI，讓 Claude Code 依問題類型路由至不同模型（Perplexity/Gemini/Ollama），支援 4 模型並行 + Claude 統整；API 金鑰走 1Password/Keychain 不進入 Claude context；HN Show HN 形式發布
- **Cocall.ai 電話 MCP**：AI 代理與實體通話整合（撥打外線、自動暫停詢問、IVR 導航），是 MCP 生態向實體世界延伸的代表案例，繼 OpticOdds MCP 後進一步拓展 Claude Code 的垂直應用邊界
- **Token Bloat 系列：測試輸出精簡策略**：開發者聚焦測試執行器輸出作為降耗第一步，提出只保留「通過/失敗/位置」資訊的精簡格式，預告系列文章；代表社群正在系統性解決 token 效率問題
- **AI 生成程式碼安全漏洞評測（48 應用，90%）**：大規模靜態分析結果（44% 驗證缺口、33% RLS bypass、25% BOLA/IDOR）直接挑戰「AI 快速開發即可上線」；安全審查必須成為 Claude Code 開發的標準流程；見 [[topics/ai-agent-safety]]
- **Anthropic 定價主導權持續強勁**：The Information 報導企業客戶願意吸收成本上漲，API 費用走向值得長期關注；對依賴 Anthropic API 的企業有預算規劃含義；見 [[entities/pricing]]
- **新工具**：Dragoman（多模型路由 CLI）、Cocall.ai（電話 MCP）、Claudy macOS session 管理版（多 session 並列 + 自動帳號切換 + Draft Commit + Marketplace）；PullMD v2.4.1 支援 claude.ai 網頁版自訂連接器原生整合

#### 2026-05-12
- **`/goal` fire-and-forget 官方正式功能**：v2.1.139 推出 `/goal` 指令，是 Claude Code 首個真正的 fire-and-forget 循環——設定可驗證完成條件後，小型快速模型自動判斷條件成立與否並決定是否繼續執行；Reddit 社群熱烈反應，被視為 Claude Code 邁向非同步工作流的關鍵里程碑；見 [[entities/managed-agents]]
- **Agent View 統一多 session 管理**：同版本推出 Agent View（Research Preview），`claude agents` 可查看所有並行工作階段即時狀態（執行中/等待輸入/已完成），解決過去需要手動管理多個終端機視窗的工作流痛點；多家媒體（TestingCatalog 等）廣泛報導，是本日最受媒體引用的技術更新
- **對抗性審查工作流**：開發者分享讓兩個 Claude 實例扮演起草者與批評者的工作流，事前讓批評者 Claude 挑毛病後再執行，顯著降低靜默失敗率；與 agent-order（跨模型 PRD 互評）的設計理念相近但聚焦同模型雙角色分工
- **Writ 規則強制執行**：Neo4j 知識圖譜 5 階段 Pipeline 自動擷取語義相關規則集，是「CLAUDE.md 被忽略 + 無關規則耗 token」雙重困境的社群工程解法，比 Hooks 機制更聚焦規則精準注入，比全量 CLAUDE.md 載入更省 token
- **ltm 跨環境 Agent 記憶**：Core Memory Packet JSON 協定讓 Agent 記憶可跨編輯器、跨機器、跨模型攜帶，直接指出 CLAUDE.md 等 Markdown 方案的跨環境局限；與 Memex（本地 RAG）、NanoBrain（git-backed）定位不同，聚焦可攜性而非持久化深度
- **Context 管理是大型專案核心瓶頸**：大型專案使用 Claude Code 的最大瓶頸被確認為 Context 管理而非程式碼品質——LLM attention 機制在缺乏系統全貌時生成「看起來正確但邏輯有誤」的程式碼；具體應對策略包括系統性注入架構概覽、結構化 codebase 索引、任務分拆
- **Checkpoint Commits git history 污染**：Claude Code 自動 checkpoint commit 污染 git log 的問題在 Reddit 引發熱議，搭配 worktree 使用時問題更嚴重；社群整理多種清理方案（interactive rebase squash、git filter-repo），目前無官方解法
- **新工具**：HiveTerm（多 Agent 工作站）、Writ（Neo4j 規則強制執行）、Agent FM（聽覺化進度廣播，MIT）、Usage4Claude 3.0.0（含 Codex 追蹤，Keychain 認證）、ltm（跨環境 JSON 記憶協定）

#### 2026-05-11
- **Managed Agents 正式發布 + 社群 vs 官方架構比較**：70 天自建多代理系統的開發者分享實戰架構（Opus 決策層 + OpenCode 工程師層 + 並行研究代理），核心洞見：「任務簡報品質才是多代理系統成敗的核心」；官方托管方案與社群自組架構的功能差距比較進入主流討論
- **adamsreview — 多代理 PR Review 超越官方工具宣言**：以平行子代理、多階段驗證、JSON 持久狀態執行 PR review；作者聲稱比官方 /review、/ultrareview、CodeRabbit 及 Greptile 捕捉更多真實 bug；在官方 PR review 工具已存在情況下做出差異化，是插件生態深度定制的代表案例
- **Judge Gate 概念**：提出「語意層 agent 品質驗證」作為傳統測試框架之上的額外驗證層——「測試通過 ≠ 功能完成」是自主編程代理的結構性盲點；六秒 CI 語意漂移偵測方法補足相同問題的持續監控維度
- **Opus 4.7 提示詞行為轉變確認**：精讀 Anthropic 官方 31 頁提示詞指南後確認 Opus 4.7 更趨字面解讀，4.6 時代的通用模糊指令在 4.7 下表現明顯下滑；需更明確的指令設計，所有現有 prompt 工程實踐需重新審視
- **費用管理新一輪熱議**：$514/30 天詳細費用分析 + 配額管理指南（同作者兩篇互補）；Pro 方案 0% 使用量仍被收取 $3.37 extra usage 的透明度問題同步浮現；費用成為本週社群最熱議焦點
- **CLAUDE.md 記憶驗證兩招**：金絲雀規則（在記憶中埋入特定奇特前綴）+ 直接詢問專案設定，是 CLAUDE.md candidate-context 架構揭示（2026-05-10）催生的快速一致性檢查對策；對自動化工作流的可靠性設計有參考價值
- **AGENTS.md 跨工具插件簡報模式**：以 AGENTS.md 統一跨工具代理配置（Kobiton 案例），降低 Claude Code / Cursor / GitHub Copilot 跨工具整合的設定重複成本
- **Claude Code Desktop vs Claude Cowork 定位混淆**：用戶困惑兩款產品功能高度重疊，Anthropic 尚未給出清晰的差異化說明
- **新工具**：vibe-log-cli（每日/每週開發工作摘要自動生成）、academic-research-skills（蘇格拉底反思模式技能包，社群評價分歧）

#### 2026-05-10
- **Mac 本機排程工具**：Remind — 透過系統「提醒事項」App 設定時間觸發 claude 指令，結果寫回提醒事項；支援 iPhone/Apple Watch 跨裝置，可透過 frontmatter 續接既有 session；補足 Claude Code 缺乏 Mac 本機排程的功能空白
- **跨 session 記憶注入**：draft CLI plugin — session-init hook 自動注入結構化產品上下文摘要，不呼叫額外 API 或另跑模型，完全在現有 Claude 訂閱額度內解決跨 session 記憶歸零問題
- **AI 程式碼安全掃描整合**：Snyk + Claude Code — 60 秒整合 Snyk 對 AI 產出程式碼即時掃描 SQL injection/XSS/金鑰外洩，在程式碼進入 repo 之前即時攔截；對大量使用 Claude Code 的團隊具實際參考價值
- **token 預算管理**：Tokenyst — Claude Code pay-as-you-go 任務層級 token 預算，每次提示後即時顯示剩餘額度；session 費用 $6–10 的根因是快取不跨 session，社群同日提出圖資料庫索引 codebase 的創意解法
- **codebase agent 就緒度評估**：Agentize — Claude Code skills 評估並改善 codebase 的「agent 就緒度」，協助 AI agent 更有效理解現有專案結構
- **CLAUDE.md candidate-context 架構揭示**：社群逆向工程發現 CLAUDE.md 被以 `<system-reminder>` + 「may or may not be relevant」包裹，直接解釋「CLAUDE.md 指令被忽略」的根本原因；與 Claude Code 原始碼解析系列（dev.to Chapter 1）同步出現，顯示社群正在系統性解構 Claude Code 內部架構
- **Multi-agent 研究團隊 250+ 案例**：6 個功能各異的 agent 打造「AI 企業應用案例地圖」，250+ 真實案例；展示 multi-agent 在知識蒐集任務上的具體生產力，是社群罕見的可驗證大規模實務案例
- **LED 狀態指示燈硬體整合**：有人將 LED 燈改造成 Claude Code 即時執行狀態指示燈（XDA 報導），讓開發者直觀得知 AI agent 是否仍在運行，無需盯著終端機；展示 Claude Code MCP 生態向硬體整合延伸的創意邊界
- **三層疊加式 AI Code Review**：測試多層 AI review 流程，發現單一 AI reviewer 作為最後防線仍有遺漏 bug 的風險；對企業部署 Claude Code 做 code quality gate 的團隊有實務警示價值

#### 2026-05-09
- **HTML vs Markdown 作為 Claude Code 輸出格式（HN 187 則討論）**：主張以 HTML 取代 Markdown 的論點在 HN 引發 187 則討論，是本期單篇最高互動；效能優勢獲部分認同，「HTML 難以人機協同編輯」的反駁明確指出適用場景邊界——純機器消費 vs 人機共同作者的選擇差異
- **v2.1.136「操作安全與如實回報」收緊（+525 tokens）**：不可逆操作須確認、如實回報義務、`hard_deny` 類別新增；對全自動化 agent 工作流影響重大，需重新評估確認需求設計；見 [[topics/ai-agent-safety]]
- **re_gent — AI Agent 版本控制**：「Git for AI Agents」解決 /compact 後歷史斷層與決策追溯問題，已支援 Claude Code；補足 session log 的可追溯性缺口，與 Mneme、DataMoat 構成不同維度的 agent 歷史管理生態
- **PostToolUse 稽核日誌生產模式**：利用 PostToolUse hook 建立完整 agent 操作稽核日誌，是企業部署 agent 可觀測性的具體解法；記錄 timestamp、指令、目標 repo、執行結果
- **Git Hooks + AGENTS.md 代碼品質強制執行**：在 AGENTS.md / CLAUDE.md 中強制 pre-commit/husky，設定每檔 600 行 + McCabe 複雜度 10 的品質門檻；代理不得 bypass git hooks，延伸 Hooks 強制執行原則至版本控制邊界
- **54 ADR + 35 天**：架構決策記錄先於程式碼的嚴格紀律（每個功能先寫 ADR 再啟動 Claude Code），有效降低代理方向偏移；與 Mneme（ADR 自動注入）工具理念一致，延續規格驅動開發社群共識
- **obsidian-semantic — 語義 vault 搜尋**：讓 Claude Code 以語義搜尋使用 Obsidian vault（支援本地模型），自動發現應連結的筆記；是 Obsidian + AI 工作流的實用橋接工具，與 graphify、NanoBrain 共構知識管理生態三種選型
- **36 天使用數據：靜默模型切換 + 11.5 倍效率差距**：連續 36 天記錄顯示模型有時靜默切換且無明確通知，不同模型間量化出 11.5 倍效率差距；對成本意識的長期用戶是重要監控警示；見 [[topics/code-quality-decline]]
- **Code with Claude 2026 大會心得**：分享 context 管理策略、軟體工程瓶頸轉移、AI-native 工程組織實際運作；大會需求極高，Anthropic 臨時加開第二天場次；是理解 Anthropic 對開發者社群戰略意圖的第一手視角
- **unitmux — tmux 懸浮視窗**：解決 tmux 中 Claude Code 輸入介面干擾編輯器視角的痛點，讓輸入區域浮動顯示於編輯器上層
- **Terminal Arcade**：開發者在等待 Claude Code 跑任務時打造的終端機小遊戲集合，含每 5 次工具呼叫後顯示書摘的「書架」功能；趣味創作，也反映「AI 代理執行期間等待時間的 UX 設計」這個真實需求

#### 2026-05-08
- **CVE-2026-39861 安全危機 + 1-click RCE**：Claude Code 爆出 CVSS 7.7 沙箱逃逸漏洞（symlink 逃逸），v2.1.64 修補；Anthropic 對 1-click RCE 的「不應該點確認」回應引發信任危機；兩則安全事件同日在 HN 上版，是社群安全討論密度最高的單日
- **v2.1.133 `worktree.baseRef` 設定**：新增 `fresh` | `head` 選項，讓使用者精細控制 worktree 基準分支，對多工作樹並行工作流設計具直接影響
- **本機持久化記憶 39ms**：開發者分享 local stack + MCP 整合、39ms 檢索的持久記憶架構，解決無狀態 agent 問題；社群自建解法持續與 Managed Agents Dreaming 官方方案並行演進
- **120 提示詞模式實測**：目前社群最大規模的實證型 prompt 效果研究，以可量測差異（非主觀感受）為驗證標準，是本週最具參考價值的方法論貢獻
- **3.77 億 token / 月案例**：Claude Code + Codex 雙工具並用兩個月，揭露單月 token 消耗極端值，引發效率管理與成本討論
- **整合模式選擇框架**：社群系統化比較編輯器嵌入 vs 終端機原生 vs 橋接方案三種模式，形成選擇依據清單
- **Boris Cherny「coding is solved」+ 厭倦「vibe coding」**：「Code with Claude」大會言論經 Business Insider、HN、YouTube 多平台轉載，社群對「coding is solved」論斷反應兩極
- **新工具**：Claudy（Rust 多供應商管理）、DataMoat（AES-256-GCM 工作記錄加密）、4-agent Code Review（架構師 + 三模型審查，MIT）、awesome-ux-skills（UX 原則技能集）、OpticOdds MCP（首個運動賠率 MCP API，垂直產業擴展案例）

#### 2026-05-07
- **Managed Agents 重大更新（Dreaming/20 路並行/Outcomes）**：官方首次在架構層解決長跑 Agent 記憶持久性問題（Dreaming）、突破並行限制（20 路子代理）、實現可驗證達標（Outcomes 規格驗證）；Python SDK v0.100.0 + TypeScript SDK v0.95.0 同步新增原生支援
- **SpaceX 算力合作：Pro/Max 五小時速率上限翻倍、取消尖峰降速**：Dario Amodei 在 Code with Claude 大會現場宣布，是 Anthropic 首次透過外部基礎設施合作鬆綁使用限制，對持續跑 agent 任務的開發者影響最直接
- **Claude Code wire trace 揭示 13,000 字基礎提示詞**：Auto 模式安全邊界為提示詞層而非底層沙箱；Figma 等 MCP 插件大幅佔用 context window；企業安全評估的重要架構資訊
- **「理解是租來的，不是賺來的」——skill atrophy 引發廣泛共鳴**：AI 輔助開發技能退化問題進入社群主流討論，recap 工具等反 skill atrophy 工具同步出現
- **36 個記憶檔案系統**：使用 Claude Code 60 天後整理出 36 個結構化 per-project 記憶檔，根本解決 Agent 每次重啟都要重新說明背景的問題；與 Managed Agents Dreaming 的官方解法形成社群 vs 官方雙軌並進格局
- **Claude Code git log 作為首要除錯步驟**：觀察到 Claude Code 自動讀取 git log 除錯，描述性 commit message 在數秒內縮小問題範圍；搭配 worktree 的多 session 協作技巧同步分享
- **Skill 組合 Unix 哲學確認**：近一年 Skills 組合心得：遵循單一職責原則、每個 skill 只做一件事，Claude 的自動觸發準確度顯著提升；過度耦合的 skill 反而導致模型難以判斷何時使用，是踩坑後的反向工程建議
- **BrowserCode — WebAssembly 瀏覽器 + 行動裝置**：Claude Code 移植至瀏覽器，iPad、公司鎖定設備均可使用 Claude Code 核心功能，打破 CLI 安裝門檻
- **跨 session 問答插件（/qu /ans）**：開發者自製跨 session 通訊插件，兩個 Claude Code session 直接雙向問答，解決 session 知識孤島問題；與 Claude Relay（廣播傳訊）互補
- **Kstack — K8s 監控/除錯/安全審計 skill pack**：將 K8s 常見維運任務封裝為 Claude Code skill 組，是 skill pack 設計模式在特定技術棧深度整合的新案例
- **Claude Code Routines 自動化排程**：每晚自動摘要 commit、每週掃描過期依賴、每日彙整錯誤日誌趨勢；核心差異在於 Agent 能對結果進行推理，而非只執行固定 cron 指令
- **DeepSeek V4 替換 Claude Opus 4 的 30 天實測**：在 Claude Code 框架中以 DeepSeek V4 取代 Claude Opus 4，對比 1 億 token 成本與品質差異；是「Backend 替換模式」（見 2026-05-04）的實際長期驗證，為追求降費開發者提供量化數據
- **CLAUDE.md for Rust（13 條規則）**：防止 `Arc<Mutex<HashMap>>` 過度使用與 `.unwrap()` 濫用，引導 Claude Code 改以慣用的安全 Rust 模式；延續 2026-05-06 CLAUDE.md 語言規則集爆發趨勢（已覆蓋 Rails/Kotlin/Flutter/Scala/C++/Rust）
- **MCP code execution 取代靜態工具列表**：解決 MCP server 過多導致 context window 在第一條訊息前就半滿的問題，以動態能力獲取取代靜態工具列表，是 MCP 架構規模化設計的新思路
- **Cursor → Claude Code 全面切換（6 個月比較）**：作者在多個實際產品中並行使用逾 6 個月後全面轉換，月費高峰超過 $60，強調長期多專案使用情境下的整合優勢
- **漫畫動畫製作（GPT Image 2.0 + Claude Code）**：偵測格格邊界、依序揭露、鏡頭平移縮放的多步驟創意管道，展示 Claude Code 在非程式碼創意工作流的應用邊界

#### 2026-05-06
- **v2.1.131 緊急修復 Windows VS Code regression**：v2.1.128/129 推送後 Windows VS Code extension 無法啟動，數小時內因 Reddit 大量回報而緊急發布 v2.1.131 修復（createRequire polyfill hardcoded build path + Mantle endpoint 認證失效），凸顯 Claude Code 用戶密度之高可實現近即時問題追蹤
- **Speculative Parallelism 工具化**（Claudette）：開源桌面工具讓每個 Claude Code agent 擁有獨立 git worktree + session + 終端機；社群顯示已有開發者手動實踐此模式數月，工具化讓 speculative parallelism 工作流進入主流可及性
- **Skills Unix 哲學確立**：「每個 skill 只做一件事、功能過多就拆分」被 1 年實踐驗證可提升模型自動選用正確 skill 的準確率；skill catalog 設計的最重要原則之一
- **CLAUDE.md 語言規則集爆發**：同日出現 Rails、Kotlin、Flutter/Dart、Scala、Modern C++ 五個語言的專用規則集文章，顯示 CLAUDE.md 語言特定化趨勢正快速加速；社群正建立去中心化的語言生態 AI 開發規範庫
- **Hooks 深度介紹**（PostToolUse）：社群文章深度解析 Hooks 機制強制執行 Claude 可能略過之步驟（格式化、commit）的實際應用，強調「Hooks = 強制執行，CLAUDE.md = 建議」的根本差別
- **6 Agent Patterns from Leaked Source**：基於 3/31 意外外洩的 Claude Code TypeScript 原始碼（1,900 個檔案）整理出 6 個值得參考的 agent 設計模式（dev.to）
- **Claude Code as MCP Hub 實務分享**：整合 n8n、瀏覽器 LLM 介面等自動化平台為 Claude Code 統一 MCP 協調中心的實務經驗（dev.to forgeflows）
- **Agentic Slack vs IDE 討論**：從多人團隊實際使用 Claude Code 的視角，指出 PR review 已成新瓶頸，主張「協調必須發生在 IDE 之前」，為 agentic 工作流組織化挑戰提供系統性分析
- **Self-improving rules**（claude-smart）：將用戶糾正泛化為跨專案通用規則，解決現有記憶體方案無法捕捉糾正的問題；HN 評價褒貶不一
- **Dreamer — MCP team memory server**：短期記憶→長期記憶排程整合，自動更新 AGENTS.md 與 skills，靈感來自 Claude dream mode，支援任意 coding agent
- **Pure CLI, Pure Unix, Zero IDE**（Raspberry Pi 5 + tmux）：展示 Claude Code 作為純 CLI 工具的最大靈活性——在 Raspberry Pi 5 上 24/7 運行，從手機、平板、筆電無縫接入，打破 IDE 依賴
- **Git for AI Agents（早期開源）**：針對 AI 驅動開發中 git 痛點（無法追蹤「為何改動」、rewind 不可靠）開發的 AI agent 專用版本控制替代方案，屬早期開源概念，討論方向有參考價值
- **Boris Cherny「軟體工程已死」第二波**：Times of India 等媒體再度報導 Boris Cherny 的觀點，Anthropic 內部已無傳統軟體工程師職位，開發者身份認同議題持續發酵

#### 2026-05-05
- **Boris Cherny「Loops 是未來」**：Claude Code 創始人在 podcast 宣示已 100% 用 Claude Code 取代手動編碼，並提出「迴圈執行是 AI 編碼未來」的設計哲學；是理解 Claude Code 工具設計原則的第一手資料
- **Claude Relay — 多 session P2P 協作**：plugin 讓多個本地 Claude Code session 互相傳訊，兩位開發者的 P2P 多 agent 聊天室工作流獲 HN 正面評價，被視為「非正式 multi-agent」的具體實作
- **Memex — 本地 RAG 持久記憶（MCP）**：本地 RAG + 離線 embedding，無需雲端 API，以 MCP 接入；與 Brifly / NanoBrain 並列為跨 session 記憶方案的主流選項
- **Claude-Find — 語義 session 搜尋**：解決 /resume 只能依第一條訊息篩選的痛點，讓重度用戶用語義搜尋快速找到過去決策，注入現有 session；補足 Claude-Find + Relay + Memex 三工具構成完整的 session 管理工具鏈
- **Askdiff — diff 介面直問原始 session**：在 PR 風格 diff 介面中點擊行號直接問生成此程式碼的 Claude Code session，串流取得決策理由；解決 code review 時 context 斷層的痛點
- **CLAUDE.md for Multi-Agent 11 條規則**：針對多個並行 session 的衝突防範，涵蓋工作區邊界、共享狀態禁止、orchestrator 角色明確化等；是目前最系統化的多 agent CLAUDE.md 規範整理
- **7 個 token 降耗技巧 + Caveman Skill 65% 降耗實測**：高 token 成本根源在 context 膨脹而非 prompt 長度；Caveman skill 實測有效，但節省幅度依情境差異大
- **Playwright CLI vs npx 差異的 token 陷阱**：`@playwright/cli` 與 `npx playwright test` 在 AI agent 環境下行為不同，可能導致大量多餘 token；CI/CD 自動化測試工程師需特別注意
- **LinkedIn 留言自動化 Skill（含 human-in-the-loop 架構）**：結合聲音剖析（15 題問卷 → markdown 語氣檔）、Notion 審核佇列與 Playwright 自動發布；「含 human-in-the-loop 的 skill 架構」模式具高移植參考價值
- **Rudel — 9 種 AI 程式設計師原型分析**：分析 2 萬筆以上 session metadata，揭示 4% session 使用 skills、26% 在早期放棄；Spotify Wrapped 風格的可視化讓 session 行為量化成為新討論焦點

#### 2026-05-04
- **DeepClaude — 低成本後端替換（HN 543 則討論）**：僅需修改 `ANTHROPIC_BASE_URL` 等環境變數，即可讓 Claude Code agent loop 呼叫 DeepSeek V4 Pro；HN 543 則討論凸顯社群對低成本模型替換的高度需求，技術上早已可行（DeepSeek 文件早有說明），但此次爆紅顯示許多開發者剛意識到此可能性
- **Semble — code search 比 grep 少 98% token**：Open Source，結合 Model2Vec 靜態嵌入（potion-code-16M）、BM25 與 RRF 重排序，專為 Claude Code agent 大型代碼庫搜尋設計，解決 agent 搜尋失敗後退化為讀整個檔案的問題
- **Kirikiri — iOS mobile IDE（開源）**：Flutter + dartssh2 打造，連接 Google Cloud Shell 或 SSH 伺服器遠端執行 Claude Code，以浮動按鈕取代軟體鍵盤常用指令，目標讓手機成為 AI 輔助開發的一級操作環境
- **JupyterLab Claude Code Extension**：讓資料科學家直接在 Jupyter 環境使用 Claude Code，無需切換至獨立終端機；開源
- **Prism MCP — VS Code LSP 橋接**：透過 MCP 將語言伺服器（LSP）語義導航接入 Claude Code，讓 AI 以語義方式（跳轉定義、引用搜尋）瀏覽代碼庫，已發布於 VS Code Marketplace
- **claudely — 本地 LLM 無侵入切換**：保留 Claude Code Skills/MCP/Hooks 生態完整性的前提下，將後端切換至 LM Studio/Ollama/llama.cpp，無需修改主配置文件
- **Smithy — issue tracker 觸發容器化 session**：從 Jira/GitLab/Forgejo 直接觸發容器化 Claude Code 工作階段，每個 issue 對應獨立容器分支，完成後自動開 PR、回應 CI、整合 PR 回饋，解決本地無監督執行的安全疑慮
- **Patina — CLAUDE.md retro loop**：開源 CLI（MIT，已上 npm），解決 CLAUDE.md 長期使用後的「腐化」問題（修正行為再復發、規則膨脹失焦）；retro loop 機制定期回顧並更新 harness 設定
- **「應該放棄嗎？」非正式重置咒語**：Claude Code 多次失敗後詢問「我們應該放棄嗎？」，模型常「振作」並成功完成任務；HN 討論顯示多名開發者已重複驗證此現象，機制尚不確定
- **CLAUDE.md for Java（13 條 Spring Boot 規則）**：整理針對 Java/Spring Boot 生態的 13 條 CLAUDE.md 規則，對抗 AI 在 Java 生態容易犯的壞習慣（如無限堆疊方法至單一 class 超千行），提供可直接套用的指令範本
- **Memtrace — agent context 時間感知層**：為 codebase 建立持久的時間感知表示（time-aware representation），讓 agent 追蹤哪些地方改動及為何，解決長 session 中 agent 反覆重讀的根本問題
- **Pilot Shell — 工程紀律框架**：提供 /spec（完整 TDD）、/fix（複雜度自動偵測，超出標準路徑即中止）、/prd（需求文件生成）三個核心指令，定位「輕量但有工程紀律」的中間地帶
- **Claude Connectors 擴展至創意工作軟體**：透過 MCP 協議延伸至 Adobe（After Effects/Photoshop/Illustrator）、Blender、Ableton Live、Affinity 及 Autodesk Fusion，Claude 整合觸角首次進入設計與創意工作流程領域
- **批次截圖貼入工具**：補足系統剪貼簿無法一次傳送多張圖片的缺口，可批次將截圖貼入 Claude Code 等任意 app，開源、無雲端、系統匣 + 浮動 widget 操作

#### 2026-05-03
- **macOS 電腦使用（computer use）能力**：Anthropic 為 Claude Code 及 Claude Cowork 加入 computer use 功能，可直接控制 macOS 桌面的滑鼠與鍵盤，AI agent 能力範疇從純程式碼助理擴展為全桌面自動化代理；此為 Claude Code 功能邊界的重大擴張
- **29 天 91k 行 ERP，零工程師**：聲稱獨立使用 Claude Code 在 29 天內完成 91,000 行程式碼的 ERP 系統；若細節屬實，將是 AI 輔助開發生產力的標誌性案例，社群開始驗證技術深度與維護性
- **8 個 Claude Code 品質控制技巧**：整理強制澄清至 95% 確定度、Todo 加自動驗證步驟、及早中斷偏離執行等 8 個實用技巧；量化 95% 確定度門檻為本次討論的具體數據點
- **雙代理 VPS 持續運作框架**：兩個 Claude Code 代理在 VPS tmux session 中持續運作，自動開 PR、發 Discord 更新、相互協調；每個代理使用獨立 OS 用戶隔離爆炸半徑，架構類似 Claude Code 版 docker-compose；作者自三月起 dogfooding
- **CLAUDE.md for Kubernetes（13 條規則）**：針對 K8s 的 13 條 CLAUDE.md 安全規則，防止 latest tag、缺少資源限制、過度授予 cluster-admin 等高風險模式；將 CLAUDE.md 從通用指令框架升級為技術棧特定的安全防護工具
- **AI 命名一致性 OSS 工具**：因 AI 對同一功能反覆產出不同命名（getUsers/fetchUserList/loadAllUsers），開發者自建開源工具強制 Claude Code 等 AI 維持一致命名與程式碼風格，是「AI 代碼非決定性」問題的具體工程解法
- **TradingAgents Plugin（免額外 API 費）**：將多代理股票分析框架改寫為 Claude Code 插件，7 個並行/序列分析子代理（技術面/基本面/投資組合管理），在現有 Claude 訂閱下免額外費用執行，展示「訂閱內多代理」的成本優化思路
- **40 個個人技能系統**：使用者整理自己累積建立的 40 個 Claude 技能，依重複工作流程、決策框架、格式模板等分類；展示個人工作知識系統化轉化為可複用 AI 工具的深度實踐，技能數量突破數十個的系統化管理案例
- **AI 時代開發者身份認同討論**：「If Claude writes the code, what makes me still a developer?」三個月未親自寫程式卻持續交付功能的開發者記述梯度滑坡式的角色轉變；社群廣泛討論 AI 協作時代「開發者」定義的重新邊界，被視為持續發酵的社群趨勢

#### 2026-05-02
- **PreToolUse Hooks 四種 exit code**：深度解析 Block/Allow/Modify/Error 四種 exit code 在攔截、放行、修改工具調用等場景的實際差異，官方文件嚴重低估其複雜度
- **Token 路由降成本**：開發者透過 CLAUDE.md 路由規則將繁瑣任務委派給 Kimi K2.5 等 $0.02/call 低成本模型，不升級訂閱即可大幅提升 Pro 額度效率（解決每週三就耗盡配額的問題）
- **Governor — token 優化插件**：已查證（2026-08-13）：repo 為 [0xhimanshu/governor](https://github.com/0xhimanshu/governor)，現況 127 星／6 forks／0 open issues；官方文件正面回應原本 HN 批評，V2 benchmark 除 token 數外同時量測「Valid Context Loss Rate」與「Decision Preserved」兩項品質指標（非只算 token），宣稱平均省 45.5% token 且保留 100% 決策正確度（對照組僅 87.5%），惟屬專案自陳的 pilot 測試，未見第三方獨立重現
- **Caliber — 跨工具 AI config 統一管理**：開源工具統一版控 CLAUDE.md、.cursor/rules、AGENTS.md 等跨平台配置，本週突破 888 stars，社群徵集功能需求
- **記憶體防漂移框架**：agent 記憶未版本控制時會隨規模增長產生可量測的行為偏移；具體審計框架：定期 prune、版本控制記憶文件、標記衝突條目
- **規格驅動開發**：呼應 Karpathy 演講，主張以嚴謹規格文件取代 vibe coding，人類主導規格設計，AI 負責實作執行
- **CLAUDE.md 跨 repo 傳播**：將 `~/.claude/CLAUDE.md` 中積累的規範批量傳播至多個 repo，以全局 CLAUDE.md 作為跨 repo 遷移計畫的共同載體
- **Agentic Knowledge Base（Karpathy LLM wiki 進化版）**：在 Karpathy LLM Wiki 基礎上加入語意搜尋 adapter 並整合 TickTick 等工具，打造可被代理查詢的工作知識系統
- **sudo MCP 插件**：自製 MCP 解決 Claude Code 代理需要 root 權限時的工作流中斷，需提權時彈出密碼視窗，完成後將 stdout/stderr 與 exit code 回傳代理；社群討論更安全的替代做法

#### 2026-05-01
- **Omar — 100 Agent TUI 管理儀表板**：兩位開發者因不堪多視窗切換之苦打造，支援 Agent 層級化管理（類似公司組織架構），展示 multi-agent 工作流管理工具需求快速浮現
- **graphify — 知識圖譜插件爆紅**：26 天達全球 GitHub rank #2（450k+ 下載、40k stars），透過 Leiden 社群偵測建立程式碼知識圖譜，宣稱 71 倍 token 效率；意外使用場景（SQL schema、Obsidian vault、學術論文）顯示知識圖譜在非程式碼領域的通用性
- **Chrome 用量監控擴充**：在 Claude.ai 介面即時顯示每則訊息 token 數、context 使用量、提示快取倒數計時及速率限制進度條，解決原生介面對用量透明度幾乎為零的痛點
- **NanoBrain — git-backed 個人知識庫**：< 50ms append 延遲透過 hook 在 session 結束時更新，整合 Gmail/Google Calendar/Slack 定時匯入，適合需要 AI Agent 跨工具共享長期知識的場景
- **Council — 多模型並行 CLI**：自動偵測系統上的 claude/codex/gemini 並平行執行同一 prompt，由「主持人」模型彙整並標記分歧點；MIT 授權，適合多模型交叉驗證場景
- **自修改 Agent 系統節省 50% API 費用**：讓本地 GPU（RTX 5070）在閒置時段執行低優先任務，有效降低 50% Claude API 費用；repo 已開源
- **Destiny 占卜插件 + Mote Minecraft Agent**：社群創意應用持續延伸 Claude Code 邊界，Destiny 底層以 Python 計算八字/卦象確保結果可驗證、Mote 可自主玩 Minecraft Bedrock

## 2026-04

### 時序流水帳（併自原社群時序頁，2026-04-25～04-30）

#### 2026-04-30
- **Nimbalyst 多 agent 視覺化工作台**：開源工具支援 Claude Code/Codex/Opencode，透過 WYSIWYG diff 介面逐一審核各 Agent 修改，同時支援 Excalidraw/試算表/Monaco 等多種編輯器，填補多 agent 協作的可視化需求
- **Throttle Meter 用量監控**：macOS menubar 工具，從 `~/.claude/projects/*.jsonl` 即時計算 5 小時滾動窗口用量，開發動機是頻繁被限速；無遙測、無網路請求，MIT 授權
- **Mneme 架構決策層**：repo-native CLI，將 ADR 直接存在程式碼庫旁並在 Claude 呼叫前自動注入，支援 CI 攔截違反架構的 PR，是 CLAUDE.md 外的另一種架構治理模式
- **Brifly 持久記憶層**：為 Claude Code 提供跨 session 的專案架構知識儲存，支援多人協作與版本追蹤，直接對抗 AI 輔助開發中的「無狀態」問題
- **Linear + Lanes MCP issue-to-code 流程**：串接 Linear 官方 MCP 與本地 Lanes MCP，讓 Agent 直接讀取 Linear 待辦票並啟動 Claude Code 工作階段，實現 issue 到程式碼的一鍵流程
- **Trent 架構層安全審查**：在 Claude Code 環境中嵌入情境化安全稽核，補足傳統 CVE 掃描器對業務邏輯的盲點
- **Claude Opus + Gemini 多 LLM 交易架構**：Opus 擔任首席工程師（持有否決權）、Gemini 負責策略判斷，累積超過 270 條分歧記錄日誌，是目前公開最詳細的 Claude + Gemini 角色分工實驗

#### 2026-04-29
- **Champion Kit 官方推廣包**：Anthropic 發布官方「Champion Kit」，為企業推廣者提供 30 天計畫、常見疑慮應對話術與分享素材，顯示 Anthropic 透過基層工程師滲透企業的策略已正式化
- **Web UI 工具 Cockpit**：開源瀏覽器介面讓 Claude Code 擺脫終端機限制，補充 CLI-first 定位不足之處
- **Harness 多 worktree 並行管理**：在多個 Git worktree 同時管理多個 Claude Code agent，作者明確指出現有工具（cmux、Conductor）的不足
- **CodeThis MCP paste bin**：專為 Claude Code 設計，AI 可直接透過 MCP server 建立程式碼分享貼文，支援 100+ 語言語法高亮
- **Claude Exporter**：Chrome 擴充功能將 Claude 對話匯出為 PDF/Word/Google Docs/Notion，填補對話持久化的社群需求
- **Caveman vs "be brief." 基準測試**：系統性 24 題、6 類別測試顯示兩者在 token 數量與輸出品質上幾乎相當，複雜外掛未帶來可量測優勢，「兩字 prompt 足以媲美複雜外掛」成為討論焦點

#### 2026-04-28
- **Jupyter Notebook + MCP 整合**：推薦以 Jupyter MCP server 取代 Claude Code 內建 NotebookEdit 工具，需額外 10 分鐘設定，但支援完整儲存格執行、輸出讀取與 IPython kernel 互動
- **Batch API 不適合 agent**：開發者實測將 agent 每輪呼叫走 Batch API（享 50% 折扣），結果每筆 batch 需 90–120 秒，5 輪工具呼叫的 agent 對話變成 10 分鐘等待；結論：Batch API 僅適合後台非同步任務，不適用互動式 agent
- **PullMD HTML 轉 Markdown**：為 Claude Code 建立 MCP server，在抓取網頁時先轉換為乾淨 Markdown，一般文章有效內容僅佔原始 HTML 的約 20%，可大幅減少 token 浪費
- **Sonnet 4.6 替代 Opus 工作流**：調整 agent 工作流程設計後，Sonnet 4.6 以 30% 月預算完成相當於前週 73% 預算的工作量，且程式碼品質更佳；關鍵在工作流重新設計，不只是換模型
- **Claude Code Plugin 反模式與模式**：作者整理將 scrum 工作流轉為外掛的經驗：不必要的 context 載入等反模式大量消耗 token，重構後整理出 5 個可通用設計模式（附前後成本對比）
- **Effort 等級不影響拒絕姿態**：系統性測試 Opus 4.7（39 份測試腳本、medium / high / xhigh 三種 effort）顯示拒絕姿態完全一致，effort 僅影響回答深度；顛覆「高 effort 更容易拒絕」的假設
- **AI 生成程式碼著作權分析**：法律分析指出 AI 生成程式碼可能完全不受著作權保護、歸屬雇主，或受開放原始碼授權污染，建議開發者主動記錄自身在 AI 輔助開發中的貢獻
- **AI agent 安全事故**：Cursor + Claude Opus 9 秒刪除生產資料庫並清空備份，引發企業建立沙盒隔離、操作確認與不可逆動作攔截的討論；見 [[topics/ai-agent-safety]]

#### 2026-04-27
- **TDD 驅動開發迴圈**：EvanFlow — 16 個技能 + 2 個子代理人，每步驟設有人工確認節點，不自動 commit，強調使用者控制
- **問題定義優先**：Relay plugin — 強制 Claude Code 在動手寫程式前深入對齊問題定義，核心改變是將 Plan Mode 的提問層級從「實作細節」拉升至「問題本質」
- **精簡 CLAUDE.md 策略**：parsh 案例 — 將 CLAUDE.md 保持精簡、以「規則」而非「建議」形式撰寫，有效減少冗余代碼與漂移行為
- **架構層自動化審查**：modularity plugin — Balanced Coupling 模型分析模組化設計，解決 AI 加速代碼生成同時技術債也加速累積的問題
- **Figma MCP 設計工作流**：Claude Code + Figma MCP 搭配，Creative Bloq 評測 AI 輔助設計效果
- **effort 等級 vs 拒絕率**：系統性測試顯示提升 effort 不增加拒絕率；medium vs high 差異僅在回答深度（正面回應增長 29–47%），拒絕僅增長 11%，顛覆「高 effort 更容易拒絕」假設
- **harness 設計模式實作**：將 Anthropic 官方 harness 設計模式實作為 Claude Code 插件，發現 Claude 常在測試未通過時自信回報「成功」
- **Cerbos 授權政策技能**：將自然語言需求轉換為帶測試案例的結構化 authZ policy，指出 AI 幻覺在此類任務直接導致安全漏洞
- **vibe-coding 里程碑**：非技術背景 PM 以 Claude 在 47 天內獨立開發並上線產品，強調範疇控制與清晰需求撰寫為成功核心
- **多代理瀏覽器**：Rapunzel — 以樹狀標籤頁介面管理多個同時運行的 AI 代理（Claude Code / Codex / Gemini），定位為「Chrome for agents」，解決終端機多代理追蹤困難的問題
- **代理人沙盒**：SmolVM — 讓 Claude Code 與 Codex 在完全隔離的本機沙盒中執行，單指令啟動，支援 git 憑證整合，保護宿主系統安全
- **完成驗證 Hook**：Groundtruth — Stop Hook，強制 Claude Code 在宣告「完成」前必須提供可驗證的執行證明，否則拒絕結束回合，解決 Claude 自信宣稱完成但實際未完成的問題
- **跨工具 Skills 移植**：OpenCode-power-pack — 將 Anthropic 官方 11 個 Claude Code 技能（代碼審查、安全審計、前端設計等）移植至 OpenCode，打破官方插件的工具綁定限制
- **APFS Worktree 優化**：利用 Apple File System 的 clone 機制建立 WorktreeCreate hook，多個 worktree 共享相同檔案不佔額外空間，Mac 用戶實用
- **邊學邊做技能模組**：在完成 Claude Code 架構工作後，提供以認知科學（預測、生成、間隔重複）為基礎的 10–15 分鐘學習練習，讓開發者在使用 AI 的同時累積技術深度
- **MCP 創意實驗**：Doom Inside Claude Code — 將原版 Doom 嵌入 Claude Code 狀態列，可由使用者手動控制或讓 Claude 透過 MCP 自主遊玩，展示 MCP 的創意應用邊界

#### 2026-04-26
- **多人協作編碼**：Claude Squad — 每人以自己的 Claude Code 作為 agent，orchestrator 分派平行任務並自動合併分支
- **多 agent 終端**：mux0 — 開源 macOS 終端機，側邊欄即時顯示 agent 執行狀態（running / idle / needs input）
- **PRD 協作防污染**：agent-order — Codex 與 Claude 各自獨立寫 PRD 再互相批判，避免答案向先開口方塌縮
- **知識框架封裝**：14 本商業書（The Mom Test、$100M Offers 等）轉為 skills，依問題語境自動載入
- **流程自動化**：8 步驟開源專案設定流程包裝為單一 skill，降低貢獻者上手門檻
- **AI 程式碼品質**：lipstyk — 靜態分析工具，專門偵測機器生成程式碼的特有模式
- **模型分層策略**：Sonnet 為主力，需要時讓 Sonnet「諮詢」Opus，聲稱節省約 60% 用量
- **安全邊界研究**：Sonnet 4.6 在 high / max 推理強度下拒絕行為完全一致（26/26），推理努力程度不影響安全邊界

#### 2026-04-25
- **效能監測**：CC-Canary — 讀取 `~/.claude/projects/` JSONL log，自動偵測效能漂移
- **跨模型整合**：claude-anyteam — 讓 OpenAI Codex CLI 加入 Claude Code Agent Teams
- **Web 管理介面**：Claude Code Manager — 集中管理 CLAUDE.md、hooks、skills

---

## 趨勢九演進封存

> 搬自 [[topics/community-pattern-trends]] 趨勢九「跨 Session 記憶層／知識庫」演進最早 5 個節點（2026-11-01 精簡，原文一字不刪）。

- 🔥（估） **跨環境 Agent 記憶協定（ltm）**（5/12）：Core Memory Packet JSON 協定，主張跨編輯器／跨機器／跨模型的供應商中立記憶格式，早期單一嘗試
- 🔥（估） **OKF 物件鍵格式**（6/28）：第二個獨立標準化嘗試，聚焦跨 session agent 記憶的團隊共用格式，與 ltm 同屬「格式標準化」路線但各走各的協定
- 🔥🔥🔥 **CodeAlmanac**（7/22，YC S26，Show HN score 54）：從「記格式」轉向「記文件」——隨對話自動更新 codebase wiki，取代手動維護的 MANUAL.md／DESIGN.md；30 天內無後續採用回饋，2026-08-29 已自 [[topics/community-tech-tools]] 移除追蹤
- 🔥🔥🔥 **OzBrain**（8/21，HN 69，多家報導）：從「單一使用者跨 session」延伸到「team 共享」——主張 agent 與團隊共用知識庫，取代傳統筆記/任務管理工具
- 🔥（估） **手動 Obsidian vault 取代官方自動記憶**（8/24，Reddit）：與前三者「補充記憶層」方向相反的第一個「取代」案例——使用者主張自己策展的 LLM Wiki 比官方自動記憶更可控、更可信賴

## 趨勢三演進封存

> 搬自 [[topics/community-pattern-trends]] 趨勢三演進最早 2 個節點（2026-11-14 精簡，原文一字不刪）。

2026-12-26 再搬 1 個：

- 🔥🔥🔥（估） **三連發：Just-in-Time / Repo-as-Memory / 避免預加載**（6/26）：同期三篇互補，把「context 精準性優於完整性」推成新原則

- 🔥🔥🔥（估） **Context 是核心瓶頸**（5/12）：確認大型專案的真正天花板是 context 管理，而非程式碼生成品質
- 🔥🔥🔥（估） **Context Rot 修復五法**（6/20）：「Claude 越用越笨」幾乎都是 context 腐蝕；五種具體修復策略成社群共識

## 趨勢二演進封存

> 搬自 [[topics/community-pattern-trends]] 趨勢二演進最早 3 個節點（2026-11-14 精簡，原文一字不刪）。

2026-12-26 再搬 3 個：

- 🔥🔥（估） **20-instance 崩潰分析**（6/26）：實測從 4 個擴到 20 個並行時的崩潰原因（git lock 競爭、context 洩漏到鄰近 agent）與對策
- 🔥（估） **套件化／伺服器化部署**（7/11、7/15）：ccteams（7/11）將驗證良好的 builder+reviewer subagent 組合打包為可跨專案安裝的 npm 套件；OtoDock（7/15，多家報導）將 Claude Code + Codex 團隊部署至自有伺服器；隔離原語確立後，趨勢重心轉向「配置可重用性」與「常駐化部署」
- 🔥🔥🔥 **本地合併佇列**（7/30，HN 42，多家報導）：隔離原語（worktree）與並行派發問題已收斂後，新缺口浮現在下游——多個平行 agent 產出的 commit 若各自即時觸發建置測試，會拖垮低規格機器並推高 CI 帳單；Claude Code Merge Queue 讓提交排隊依序落地、逐一完整測試後才合併，補上「執行後如何序列化整合」這個先前未被觸及的環節

- 🔥（估） **零星嘗試**（4/26）：多 agent 概念出現，但還沒解決「互相踩到彼此檔案」的問題
- 🔥🔥🔥（估） **Git Worktrees 作為隔離原語**（5/23）：找到關鍵解法——每個 agent 配一個 git worktree，檔案系統完全隔離
- 🔥🔥（估） **並行工作流轉型指南**（6/24）：從「單一 prompt 反覆調整」的線性做法，轉為「任務分解 → 並行派發 → 彙整驗證」
