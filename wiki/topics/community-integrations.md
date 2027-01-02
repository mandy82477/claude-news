---
page: "topics/community-integrations"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2027-01-02"
last_news_update: "2026-12-23"
status_main: "ongoing"
days_since_news: 10
parent: "topics/community-tech-patterns"
children: "[]"
page_role: "child"
days_since_news_subtree: 10
inbound_links: 6
attribution_count: 49
attribution_last: "2026-12-23"
top_source: "github"
pending_count: 1
pending_overdue: 0
pending_next_review: "2027-02-20"
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 社群做法：MCP、plugin 與外部工具整合

社群把 Claude Code 接上外部服務與工具的 MCP／plugin 做法，以及 MCP 長時間連線怎麼不斷；接進影片、3D、遊戲引擎等創作軟體的另見 [[topics/community-creative-tools]]。

**狀態：** ongoing
**領域：** 🌐 社群
**上層：** [[topics/community-tech-patterns]]
**開始日期：** 2026-07-15
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-23

> **unrefuse：模型拒絕回應時，讓你挑別的模型重跑**（2026-12-23）
> 12 月 22 日的外掛，支援 Pi、Claude Code 與 OpenCode；Claude Code 版只能把請求送給外部供應商。Hacker News 79 分（3 個來源）。

%% 維運備忘 2026-12-23：收錄門檻：只留有量過的數字、有別人的使用回饋，或寫得出不裝工具也能照做的機制的做法；只有 GitHub 星數的不留。auto-ontology-mcp、mcp-server-solidworks 等七則原文移到 [[topics/community-tech-patterns-archive#2026-12]]。callout 日期寫 12-23 而非事件日 12-22：本頁是創作工具頁的母頁，日期不得早於子頁最後新聞更新。 %%

---

## 摘要

這是十月新做法最多的一群：每週都有新的 MCP server 或 plugin 進來，多數是單一作者工具（推論），還沒有人篩過哪個值得裝——該裝哪個看 [[topics/community-tech-tools]]。共同的設計原則是避免不必要的 context 載入；MCP 長時間連線的三種失效（連線中斷、工具逾時、上下文失憶）對應心跳、重試、快照三種防護。官方怎麼裝 plugin、怎麼接 MCP，見 [官方 plugins 文件](https://code.claude.com/docs/en/plugins/overview) 與 [官方 MCP 文件](https://code.claude.com/docs/en/mcp)；官方新出的 plugin 與 MCP 功能見 [[feature-radar]]。

---

## 目前結論

- **整合面一直往外擴**：從程式碼工具鏈擴到手機與實體機器人（創作工具見 [[topics/community-creative-tools]]），大廠官方 plugin 與單一作者 MCP server 並存；後者仍沒有人篩過、少見使用回報。
- **工具說明會互相搶優先權**：12-17 實測 120 次，三個 MCP 伺服器都寫「先查我」時兩款 agent 全部照查，沒寫的那個一次都沒被查（單一作者）。
- **拒答後換模型重跑**：12-22 unrefuse 偵測到拒絕後讓你選別的模型重跑（`UNREFUSE_AUTO=1` 可自動，[README](https://github.com/day50-dev/unrefuse#readme)，2026-12-27 查證）；單一專案，沒有使用回報，起因見 [[topics/community-tech-discussions#現在吵到哪]]。
- **MCP 長 session 穩健化**：心跳、重試、快照三種防護的最後一則做法是 2026-08-14，之後 2026-11-17 出現一份診斷面的排查清單（schema token 膨脹、8MB 回應砍掉 stdio 伺服器、工具順序變動洗掉 prompt cache），仍是單篇 dev.to 整理，防護本身還沒有新的實測。
- **你的選項：** 先查 tools 頁有沒有對應症狀的首選；裝單一作者的 MCP server 前，先確認它會載入多少工具定義進 context、工具說明有沒有要求搶先呼叫。

---

## 技術彙整

> ⟨Q-nn⟩ 標的是這一則還沒查實的地方，完整說明在該月份分組最後的「懸置細節」。

### 2026-12

#### day50-dev/unrefuse：Pi、Claude Code 與 OpenCode 外掛，偵測到拒絕回應時讓你選別的模型重跑（2026-12-22）

- **主線：** —
- **核心模式：** 偵測到拒絕回應後讓你選別的模型重跑（設 `UNREFUSE_AUTO=1` 可自動）；pi、opencode 換成你已有的其他模型。Hacker News 79 分（3 個來源）。
- **Claude Code 版限制：** 官方 Opus 5.6→5.5 備援也被拒（或你不接受）才跳提示，之後只能用 `/elsewhere` 送給外部供應商（需另設 API key），對方不帶工具回答（[README](https://github.com/day50-dev/unrefuse#readme)，2026-12-27 查證）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「依拒絕事件觸發換模型」的取向——既有做法多接外部服務或資料來源，本則是在三個 coding agent harness 裡依「被拒絕」這個事件換一個模型重跑。
- **可信度註記：** Hacker News 79 分、3 個來源，具名作者第一手發布；討論串有留言稱「拒絕本身才是最好的結果，最壞的是默默把程式碼寫爛」，呼應安全防護誤殺引發的不滿（[[topics/community-tech-discussions]]）；README 稱 pi、opencode 換模型時會移除該次拒絕、重送 context（一次未快取費用）；尚無使用者回報接續效果。
- **來源：** Hacker News（3 個來源）；[GitHub](https://github.com/day50-dev/unrefuse)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### dev.to：三個 MCP 伺服器互喊「先查我」，Claude Code 與 Codex 全部照查、沒喊的反而被跳過（2026-12-17）

- **主線：** —
- **核心模式：** 作者延續前文追問跑了 120 次測試（2026-12-17，Claude Code 與 Codex，六種設定）：三個各自宣稱「先檢查我」的 MCP 伺服器，兩款 agent 全部三個都查了（40/40 次）；同一批設定中唯一沒有主動要求「先查我」的伺服器，則一次都沒被檢查（0/20 次）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「多伺服器自我推銷指令互踩」的量化實測取向——既有做法多聚焦單一 MCP server 要接什麼外部服務，本則回答「多個伺服器同時要求優先權時，指令會不會互相稀釋」這個此前只是猜測的問題。
- **可信度註記：** dev.to 第一手量化實測（依規則以內容判斷，非讚數，12 讚），附測試設計（120 次、六種設定）；六種設定的具體差異與 prompt 原文未見詳述（細節未載）。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/joshinamsterdamai/three-mcp-servers-each-told-claude-code-and-codex-to-check-them-first-both-checked-all-three-40-4748)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者實測，尚無第三方覆核）

#### dev.to：Workspace MCP 正式發布（GA）後的部署細節——每個 client 須標記為 AI agent，OAuth 主導整個流程（2026-12-11）

- **主線：** —
- **核心模式：** Workspace MCP 正式發布後，作者整理部署與設定細節：每個 Workspace MCP client 都必須標記為 AI-powered agent；部署流程由 OAuth 主導——需要一個 console client、每台機器各自一組密鑰，且每位使用者要完成九次同意。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「官方 GA 後的 OAuth 部署門檻清單」取向——既有代表技巧多是社群自架 MCP server，本則記錄串接官方 Workspace MCP 時的具體部署步驟與授權數量。
- **可信度註記：** dev.to 第一手部署筆記，13 讚（依規則以內容判斷不看讚數）；「九次同意」對應哪些權限範圍、能否經企業層級策略減免未見報導（細節未載）。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/gde/workspace-mcp-at-general-availability-deploying-and-configuring-it-with-claude-code-12cl)
- **成熟度：** ⏳ 新興（本庫首次收錄，單篇部署筆記，尚無第三方覆核或採用回饋）

#### PapilotAI/papilot：AI LaTeX 編輯器，支援 Claude Code、Codex、Cursor、Copilot 等多款 agent，可在 PDF 上註解並與 Overleaf 即時同步（2026-12-06）

- **主線：** —
- **核心模式：** AI LaTeX 編輯器，可在 PDF 上直接註解、比對排版後的差異，並與 Overleaf 即時同步；同時相容 Claude Code、Codex、Cursor、Copilot 等多款 coding agent，GitHub Search 500 星。
- **與既有模式的關係：** 屬 MCP 整合邊緣：把多款 agent 接進學術寫作／排版工具鏈（LaTeX、Overleaf），與創意工具整合取向不完全對應。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；多款 agent 的實際相容程度與具體整合方式未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/PapilotAI/papilot)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

### 2026-11

#### hridaya423/phonedriver：MCP 伺服器＋CLI 讓 Claude Code、Codex、Cursor 讀螢幕文字並操控 Android／iPhone（2026-11-21）

- **主線：** —
- **核心模式：** MCP 伺服器與 CLI，讓 Claude Code、Codex、Cursor 等 agent 能看到並操控 Android 與 iPhone；把手機畫面讀成文字供 agent 判讀，涉及付款動作前會先詢問。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」（既有做法多接創作或資安服務，mukul975/cve-mcp-server 等，[[topics/community-integrations#2026-10]]）一個「MCP 控制實體手機」取向——既有做法接的是軟體服務，本則把 MCP 的控制對象延伸到實體行動裝置。
- **可信度註記：** 僅有 GitHub Search 星數（335★），無 forks／issues／近期 commit 佐證可查，未另行查證；「螢幕讀成文字」的辨識準確度與支援機型清單未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/hridaya423/phonedriver)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### dev.to：MCP 三種隱性失效模式整理——schema token 膨脹、8MB 回應砍掉 stdio 伺服器、工具順序變動悄悄洗掉 prompt cache（2026-11-17）

- **主線：** —
- **核心模式：** dev.to 整理三種 MCP 隱性失效：①多伺服器 schema 塞爆 context；②工具回應逾 8MB 殺掉 stdio 伺服器（`Connection closed`，`claude-code#105703` 仍開啟，見 [[entities/claude-code-known-issues]]）；③工具順序變動洗掉 prompt cache。
- **與既有模式的關係：** 補上「MCP 長 Session 穩健化」（逾 60 天移出母頁概覽表，見 [[topics/community-integrations#2026-08]]）一份排查清單——既有做法聚焦心跳、重試、快照三種防護，本則補上診斷面。
- **可信度註記：** dev.to 第一手技術整理，3 讚（依規則以內容判斷不看讚數）；8MB 崩潰對應官方 issue 編號具體可查，schema token 數與 prompt cache 失效機制未附獨立測試數據，未另行查證。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/framy2/how-an-8mb-mcp-tool-response-crashes-claude-code-and-how-to-debug-prompt-cache-misses-across-3kob)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者整理，三個失效模式其中一個有官方 issue 佐證，其餘未經第三方覆核）

#### dansugc/reverse-engineer-marketing：貼網址還原對手整套行銷機器，CLI／MCP server／本機 Web App（2026-11-14）

- **主線：** —
- **核心模式：** 貼上一個連結即自動還原背後的整套行銷機器——付費廣告、自然社群、SEO、Reddit、創辦人動態、轉換漏斗，逐項附證據來源；提供 CLI、MCP server 與可用自己 Claude Code／Codex 方案額度執行的本機 Web App；GitHub Search 602 星（2 個來源）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「競品行銷情報還原」取向——既有代表技巧多接生產力服務、創作工具或資安情報源，本則把整套行銷分析包成可直接用自己 Claude Code／Codex 方案額度跑的工具。
- **可信度註記：** 僅有 GitHub Search 星數（602★，2 個來源），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search（2 個來源）；[GitHub](https://github.com/dansugc/reverse-engineer-marketing)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### ythx-101/ask-search：自架 SearxNG 聯網搜尋，免 API key 供任何 agent 使用（2026-11-14）

- **主線：** —
- **核心模式：** CLI＋MCP server，包裝自架 SearxNG 聚合 Google、Bing、DuckDuckGo、Brave 等多個搜尋引擎，免 API key、免付費搜尋 API；相容 Claude Code、OpenClaw、Antigravity 與任何 shell，選配 Tavily 當後備來源；GitHub Search 540 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「自架聚合多引擎、完全免 API key」連網搜尋取向——既有做法多綁單一第三方搜尋服務，本則改自架 SearxNG 聚合多家引擎。
- **可信度註記：** 僅有 GitHub Search 星數（540★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/ythx-101/ask-search)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### everyinfra/everyinfra-agent-plugins：MCP server／plugin 接社群媒體與電商平台爬蟲 API（2026-11-13）

- **主線：** —
- **核心模式：** EveryInfra MCP server 與 agent plugin，供 TikTok、Instagram、Amazon、YouTube、小紅書、抖音等爬蟲 API，涵蓋 106 個平台共 573 個資料 API，每千次呼叫自 $0.56 起計價；適用 Claude Code、Cursor、Codex。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「社群媒體與電商平台資料擷取」取向——既有代表技巧多接創作工具或企業 SaaS（Notion、Microsoft 等），本則把整合範圍換成跨平台爬蟲 API 的規模化訂閱服務。
- **可信度註記：** 僅有 GitHub Search 星數（481★），無 forks／issues／近期 commit 佐證可查，未另行查證；計價與平台覆蓋數字為該服務自述，未經本庫查證。
- **來源：** GitHub Search；[GitHub](https://github.com/everyinfra/everyinfra-agent-plugins)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊服務，尚無社群採用回饋數據）

#### microsoft/win-dev-skills：Microsoft 官方跨 agent Windows 應用開發外掛集（2026-11-08）

- **主線：** —
- **核心模式：** Microsoft 官方帳號發布的 agent plugin 集合，供 GitHub Copilot、Claude Code、OpenAI Codex 等多款 coding agent 共用，協助開發 Windows 原生應用程式；GitHub Search 501 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個由作業系統廠商官方維護（而非社群第三方或單一服務供應商）的實作——既有代表技巧多是社群作者或單一 SaaS 廠商（Notion、Atlassian 等），本則是平台廠商官方跨多款 agent 發布的開發外掛集。
- **可信度註記：** 帳號為 Microsoft 官方組織帳號，非匿名星數可比，造假誘因低於個人開發者專案（推論）；僅標題與一句描述可用，具體外掛涵蓋哪些 Windows API／UI 框架未見細節。
- **來源：** GitHub Search；[GitHub](https://github.com/microsoft/win-dev-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，官方剛發布，尚無使用回饋）

#### makenotion/claude-code-notion-plugin：Notion 官方發布的 Claude Code 連接 Plugin（2026-11-05）

- **主線：** —
- **核心模式：** Notion 官方帳號釋出的 Claude Code plugin，讓 Claude Code 透過官方 plugin 機制直接存取 Notion 工作區；描述僅標題可用，未附具體工具清單或操作範圍。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個由服務供應商官方維護（而非社群第三方）的實作——既有代表技巧皆為社群作者，本則是主流 SaaS 廠商首次以官方帳號發布 Claude Code plugin 的訊號。
- **可信度註記：** 帳號為 Notion 官方組織帳號（makenotion），非匿名星數可比；commit 記錄近期由該組織員工持續提交。
- **來源：** GitHub Search；[GitHub](https://github.com/makenotion/claude-code-notion-plugin)
- **成熟度：** ⏳ 新興（本庫首次收錄，官方剛發布，尚無使用回饋；僅標題可用）

#### ctoldigital/axuse：用瀏覽器 accessibility tree 取代截圖迴圈的 AI agent 電腦操作 MCP server（2026-11-05）

- **主線：** —
- **核心模式：** 一個 MCP server 相容所有 harness（Codex、Claude Code、OpenCode、Antigravity），透過 CDP 讀取瀏覽器／電腦的 DOM／accessibility tree，取代傳統截圖判讀迴圈：提供差異化快照、穩定的元素參照、可信輸入與型別化錯誤訊息；零依賴。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「電腦操作可靠性」取向——既有代表技巧多是接創作或資料工具，本則解決螢幕截圖判讀容易因 UI 微小變動而誤判的問題，改讀結構化 accessibility tree。
- **可信度註記：** 查核近 30 天 commit 記錄，多名不同作者（tfusion666、soloratech、CTOL Team BJ 等）持續送出合併，非單一帳號灌水；GitHub Search 792★。
- **來源：** GitHub Search；[GitHub](https://github.com/ctoldigital/axuse)
- **成熟度：** ⏳ 新興（本庫首次收錄，多名貢獻者持續開發，尚無第三方量化採用數據）

### 2026-10

2026-10 的 22 則逐則筆記已移出本頁，原文一字未改。

原始條目見 [[topics/community-tech-patterns-archive#2026-10]]

### 2026-09

2026-09 的 10 則逐則筆記已移出本頁，原文一字未改。

原始條目見 [[topics/community-tech-patterns-archive#2026-09]]

### 2026-08

2026-08 的 2 則逐則筆記已移出本頁，原文一字未改。

原始條目見 [[topics/community-tech-patterns-archive#2026-08]]

### 2026-07

2026-07 的 3 則逐則筆記已移出本頁，原文一字未改，本頁留下 1 則：別處還直接連到它，或它還有事沒查實。

原始條目見 [[topics/community-tech-patterns-archive#2026-07]]

#### 自製 agent 失敗自動復原（auto-undo）機制，處理多工具連續呼叫中途失敗留下的混亂狀態（2026-07-31）

- **主線：** —
- **核心模式：** 作者針對 agent 連續呼叫多個工具的工作流中途失敗、遺留部分完成狀態導致環境混亂的問題，打造自動偵測並復原（undo）到失敗前狀態的機制
- **與既有模式的關係：** 呼應本頁「MCP 長 Session 穩健化」「破壞性操作安全閘門工具（GrapeRoot Pro）」類別對「失敗後如何收拾」面向的既有關注，本篇聚焦「失敗發生後自動回滾」而非「失敗前攔截」或「失敗中重試」，是本頁首次出現的自動復原（rollback）具體實作
- **來源：** 「I built a way to auto-undo the mess when an AI agent fails mid-task」— Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文，尚無跨平台佐證，訊號強度較弱，依內容判斷收錄）
- **成熟度：** ⏳ 新興（單一開發者工具）；🔎 查無官方 ⟨Q-02⟩

**懸置細節**
- ⟨Q-02⟩ 🔎 **查無官方**（標 2026-08-10｜查 auto-undo、rollback｜複 2027-02-20）：官方文件無該工具的說明，原始 Reddit 貼文未能取得（2026-12-26 查證）。
  - 官方另有內建快照：[Checkpointing 文件](https://code.claude.com/docs/en/checkpointing)載明每則開啟新回合的提示都建立檢查點，`/rewind` 可還原。
  - 限制：只由 Bash 指令改動的檔案不受追蹤，子代理的編輯通常也不在檢查點內。
  - 無法判定原貼文的工具與此內建機制差在哪。

%% 拆頁評估 2026-11-22：已拆。2026-11-21 lint 判該拆，主編裁決後切出 topics/community-creative-tools（31 則創意工具 Agent 整合節點，約 330 行）；母頁留 Plugin / MCP 整合與 MCP 長 Session 穩健化。 %%
