---
page: "topics/community-integrations"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-20"
last_news_update: "2026-12-20"
status_main: "ongoing"
days_since_news: 0
parent: "topics/community-tech-patterns"
children: "['topics/community-creative-tools']"
page_role: "hub+child"
days_since_news_subtree: 0
inbound_links: 2
attribution_count: 47
attribution_last: "2026-12-20"
top_source: "github"
pending_count: 1
pending_overdue: 0
pending_next_review: "2026-12-26"
pending_signalled: 0
staleness_exempt: null
signal: "孤島"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 社群做法：MCP、plugin 與外部工具整合

社群把 Claude Code 接上外部服務與工具的 MCP／plugin 做法，以及 MCP 長時間連線怎麼不斷；接進影片、3D、遊戲引擎等創作軟體的另見 [[topics/community-creative-tools]]。

**狀態：** ongoing
**領域：** 🌐 社群
**上層：** [[topics/community-tech-patterns]]
**開始日期：** 2026-07-15
**最後更新：** 2026-12-22
**最後新聞更新：** 2026-12-22

> **外掛讓 Pi／Claude Code／OpenCode 遇拒絕回應自動換模型**（2026-12-22）
> day50-dev/unrefuse：撞到模型拒絕回應時自動切換到其他模型或 harness 續跑，Hacker News 79 分（3 個來源）。

---

## 摘要

這是十月新做法最多的一群：每週都有新的 MCP server 或 plugin 進來，多數是單一作者工具（推論），還沒有人篩過哪個值得裝——該裝哪個看 [[topics/community-tech-tools]]。共同的設計原則是避免不必要的 context 載入；MCP 長時間連線的三種失效（連線中斷、工具逾時、上下文失憶）對應心跳、重試、快照三種防護。官方怎麼裝 plugin、怎麼接 MCP，見 [官方 plugins 文件](https://code.claude.com/docs/en/plugins/overview) 與 [官方 MCP 文件](https://code.claude.com/docs/en/mcp)；官方新出的 plugin 與 MCP 功能見 [[feature-radar]]。

---

## 目前結論

- **整合面一直往外擴**：從程式碼工具鏈擴到手機與實體機器人（十月起；創作工具見 [[topics/community-creative-tools]]）；十一月出現大廠自己發 plugin（Notion 2026-11-05、Microsoft Windows 開發外掛集 11-08）與跨平台爬蟲 API 訂閱服務（EveryInfra，11-13，106 個平台 573 個 API）。
- **大廠官方 plugin 與單一作者 MCP server 並存**：前者出處明確，後者仍沒有人篩過；兩者都未見使用回報。
- **MCP 長 session 穩健化**：心跳、重試、快照三種防護的最後一則做法是 2026-08-14，之後 2026-11-17 出現一份診斷面的排查清單（schema token 膨脹、8MB 回應砍掉 stdio 伺服器、工具順序變動洗掉 prompt cache），仍是單篇 dev.to 整理，防護本身還沒有新的實測。
- **你的選項：** 先查 tools 頁有沒有對應症狀的首選；裝單一作者的 MCP server 前，先確認它會載入多少工具定義進 context。

---

## 技術彙整

> ⟨Q-nn⟩ 標的是這一則還沒查實的地方，完整說明在該月份分組最後的「懸置細節」。

### 2026-12

#### day50-dev/unrefuse：Pi、Claude Code 與 OpenCode 外掛，遇到拒絕回應時自動切換至其他模型或 harness（2026-12-22）

- **主線：** —
- **核心模式：** 外掛讓 Pi、Claude Code 與 OpenCode 在遇到模型拒絕回應（guardrail 誤殺、refusal）時，自動切換到其他模型或 harness 續跑，不中斷任務；Hacker News 79 分（3 個來源）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「依拒絕事件觸發跨工具切換」的取向——既有做法多接外部服務或資料來源，本則是在三個 coding agent harness 之間依「被拒絕」這個事件自動轉移任務；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Hacker News 79 分、3 個來源，具名作者第一手發布；討論串有留言稱「拒絕本身才是最好的結果，最壞的是默默把程式碼寫爛」，呼應安全防護誤殺引發的不滿（[[topics/community-tech-discussions]]）；切換後任務與 context 連續性如何維持未見報導（細節未載）。
- **來源：** Hacker News（3 個來源）；[GitHub](https://github.com/day50-dev/unrefuse)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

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

#### dev.to：三個 MCP 伺服器互喊「先查我」，Claude Code 與 Codex 全部照查、沒喊的反而被跳過（2026-12-17）

- **主線：** —
- **核心模式：** 作者延續前文追問跑了 120 次測試（2026-12-17，Claude Code 與 Codex，六種設定）：三個各自宣稱「先檢查我」的 MCP 伺服器，兩款 agent 全部三個都查了（40/40 次）；同一批設定中唯一沒有主動要求「先查我」的伺服器，則一次都沒被檢查（0/20 次）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「多伺服器自我推銷指令互踩」的量化實測取向——既有做法多聚焦單一 MCP server 要接什麼外部服務，本則回答「多個伺服器同時要求優先權時，指令會不會互相稀釋」這個此前只是猜測的問題；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** dev.to 第一手量化實測（依規則以內容判斷，非讚數，12 讚），附測試設計（120 次、六種設定）；六種設定的具體差異與 prompt 原文未見詳述（細節未載）。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/joshinamsterdamai/three-mcp-servers-each-told-claude-code-and-codex-to-check-them-first-both-checked-all-three-40-4748)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者實測，尚無第三方覆核）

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

#### dev.to：Workspace MCP 正式發布（GA）後的部署細節——每個 client 須標記為 AI agent，OAuth 主導整個流程（2026-12-11）

- **主線：** —
- **核心模式：** Workspace MCP 正式發布後，作者整理部署與設定細節：每個 Workspace MCP client 都必須標記為 AI-powered agent；部署流程由 OAuth 主導——需要一個 console client、每台機器各自一組密鑰，且每位使用者要完成九次同意。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「官方 GA 後的 OAuth 部署門檻清單」取向——既有代表技巧多是社群自架 MCP server，本則記錄串接官方 Workspace MCP 時的具體部署步驟與授權數量；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** dev.to 第一手部署筆記，13 讚（依規則以內容判斷不看讚數）；「九次同意」對應哪些權限範圍、能否經企業層級策略減免未見報導（細節未載）。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/gde/workspace-mcp-at-general-availability-deploying-and-configuring-it-with-claude-code-12cl)
- **成熟度：** ⏳ 新興（本庫首次收錄，單篇部署筆記，尚無第三方覆核或採用回饋）

#### PapilotAI/papilot：AI LaTeX 編輯器，支援 Claude Code、Codex、Cursor、Copilot 等多款 agent，可在 PDF 上註解並與 Overleaf 即時同步（2026-12-06）

- **主線：** —
- **核心模式：** AI LaTeX 編輯器，可在 PDF 上直接註解、比對排版後的差異，並與 Overleaf 即時同步；同時相容 Claude Code、Codex、Cursor、Copilot 等多款 coding agent，GitHub Search 500 星。
- **與既有模式的關係：** 屬 MCP 整合邊緣：把多款 agent 接進學術寫作／排版工具鏈（LaTeX、Overleaf），與創意工具整合取向不完全對應；歸入整合子頁；主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；多款 agent 的實際相容程度與具體整合方式未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/PapilotAI/papilot)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

### 2026-11

#### hridaya423/phonedriver：MCP 伺服器＋CLI 讓 Claude Code、Codex、Cursor 讀螢幕文字並操控 Android／iPhone（2026-11-21）

- **主線：** —
- **核心模式：** MCP 伺服器與 CLI，讓 Claude Code、Codex、Cursor 等 agent 能看到並操控 Android 與 iPhone；把手機畫面讀成文字供 agent 判讀，涉及付款動作前會先詢問。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」（既有做法多接創作或資安服務，mukul975/cve-mcp-server 等，[[topics/community-integrations#2026-10]]）一個「MCP 控制實體手機」取向——既有做法接的是軟體服務，本則把 MCP 的控制對象延伸到實體行動裝置；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（335★），無 forks／issues／近期 commit 佐證可查，未另行查證；「螢幕讀成文字」的辨識準確度與支援機型清單未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/hridaya423/phonedriver)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### dev.to：MCP 三種隱性失效模式整理——schema token 膨脹、8MB 回應砍掉 stdio 伺服器、工具順序變動悄悄洗掉 prompt cache（2026-11-17）

- **主線：** —
- **核心模式：** dev.to 整理三種 MCP 隱性失效：①多伺服器 schema 塞爆 context；②工具回應逾 8MB 殺掉 stdio 伺服器（`Connection closed`，`claude-code#105703` 仍開啟，見 [[entities/claude-code-known-issues]]）；③工具順序變動洗掉 prompt cache。
- **與既有模式的關係：** 補上「MCP 長 Session 穩健化」（逾 60 天移出母頁概覽表，見 [[topics/community-integrations#2026-08]]）一份排查清單——既有做法聚焦心跳、重試、快照三種防護，本則補上診斷面；主線填 —。
- **可信度註記：** dev.to 第一手技術整理，3 讚（依規則以內容判斷不看讚數）；8MB 崩潰對應官方 issue 編號具體可查，schema token 數與 prompt cache 失效機制未附獨立測試數據，未另行查證。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/framy2/how-an-8mb-mcp-tool-response-crashes-claude-code-and-how-to-debug-prompt-cache-misses-across-3kob)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者整理，三個失效模式其中一個有官方 issue 佐證，其餘未經第三方覆核）

#### dansugc/reverse-engineer-marketing：貼網址還原對手整套行銷機器，CLI／MCP server／本機 Web App（2026-11-14）

- **主線：** —
- **核心模式：** 貼上一個連結即自動還原背後的整套行銷機器——付費廣告、自然社群、SEO、Reddit、創辦人動態、轉換漏斗，逐項附證據來源；提供 CLI、MCP server 與可用自己 Claude Code／Codex 方案額度執行的本機 Web App；GitHub Search 602 星（2 個來源）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「競品行銷情報還原」取向——既有代表技巧多接生產力服務、創作工具或資安情報源，本則把整套行銷分析包成可直接用自己 Claude Code／Codex 方案額度跑的工具；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（602★，2 個來源），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search（2 個來源）；[GitHub](https://github.com/dansugc/reverse-engineer-marketing)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### ythx-101/ask-search：自架 SearxNG 聯網搜尋，免 API key 供任何 agent 使用（2026-11-14）

- **主線：** —
- **核心模式：** CLI＋MCP server，包裝自架 SearxNG 聚合 Google、Bing、DuckDuckGo、Brave 等多個搜尋引擎，免 API key、免付費搜尋 API；相容 Claude Code、OpenClaw、Antigravity 與任何 shell，選配 Tavily 當後備來源；GitHub Search 540 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「自架聚合多引擎、完全免 API key」連網搜尋取向——既有做法多綁單一第三方搜尋服務，本則改自架 SearxNG 聚合多家引擎；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（540★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/ythx-101/ask-search)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### everyinfra/everyinfra-agent-plugins：MCP server／plugin 接社群媒體與電商平台爬蟲 API（2026-11-13）

- **主線：** —
- **核心模式：** EveryInfra MCP server 與 agent plugin，供 TikTok、Instagram、Amazon、YouTube、小紅書、抖音等爬蟲 API，涵蓋 106 個平台共 573 個資料 API，每千次呼叫自 $0.56 起計價；適用 Claude Code、Cursor、Codex。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「社群媒體與電商平台資料擷取」取向——既有代表技巧多接創作工具或企業 SaaS（Notion、Microsoft 等），本則把整合範圍換成跨平台爬蟲 API 的規模化訂閱服務；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（481★），無 forks／issues／近期 commit 佐證可查，未另行查證；計價與平台覆蓋數字為該服務自述，未經本庫查證。
- **來源：** GitHub Search；[GitHub](https://github.com/everyinfra/everyinfra-agent-plugins)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊服務，尚無社群採用回饋數據）

#### microsoft/win-dev-skills：Microsoft 官方跨 agent Windows 應用開發外掛集（2026-11-08）

- **主線：** —
- **核心模式：** Microsoft 官方帳號發布的 agent plugin 集合，供 GitHub Copilot、Claude Code、OpenAI Codex 等多款 coding agent 共用，協助開發 Windows 原生應用程式；GitHub Search 501 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個由作業系統廠商官方維護（而非社群第三方或單一服務供應商）的實作——既有代表技巧多是社群作者或單一 SaaS 廠商（Notion、Atlassian 等），本則是平台廠商官方跨多款 agent 發布的開發外掛集；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 帳號為 Microsoft 官方組織帳號，非匿名星數可比，造假誘因低於個人開發者專案（推論）；僅標題與一句描述可用，具體外掛涵蓋哪些 Windows API／UI 框架未見細節。
- **來源：** GitHub Search；[GitHub](https://github.com/microsoft/win-dev-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，官方剛發布，尚無使用回饋）

#### makenotion/claude-code-notion-plugin：Notion 官方發布的 Claude Code 連接 Plugin（2026-11-05）

- **主線：** —
- **核心模式：** Notion 官方帳號釋出的 Claude Code plugin，讓 Claude Code 透過官方 plugin 機制直接存取 Notion 工作區；描述僅標題可用，未附具體工具清單或操作範圍。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個由服務供應商官方維護（而非社群第三方）的實作——既有代表技巧皆為社群作者，本則是主流 SaaS 廠商首次以官方帳號發布 Claude Code plugin 的訊號；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 帳號為 Notion 官方組織帳號（makenotion），非匿名星數可比；commit 記錄近期由該組織員工持續提交。
- **來源：** GitHub Search；[GitHub](https://github.com/makenotion/claude-code-notion-plugin)
- **成熟度：** ⏳ 新興（本庫首次收錄，官方剛發布，尚無使用回饋；僅標題可用）

#### ctoldigital/axuse：用瀏覽器 accessibility tree 取代截圖迴圈的 AI agent 電腦操作 MCP server（2026-11-05）

- **主線：** —
- **核心模式：** 一個 MCP server 相容所有 harness（Codex、Claude Code、OpenCode、Antigravity），透過 CDP 讀取瀏覽器／電腦的 DOM／accessibility tree，取代傳統截圖判讀迴圈：提供差異化快照、穩定的元素參照、可信輸入與型別化錯誤訊息；零依賴。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「電腦操作可靠性」取向——既有代表技巧多是接創作或資料工具，本則解決螢幕截圖判讀容易因 UI 微小變動而誤判的問題，改讀結構化 accessibility tree；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 查核近 30 天 commit 記錄，多名不同作者（tfusion666、soloratech、CTOL Team BJ 等）持續送出合併，非單一帳號灌水；GitHub Search 792★。
- **來源：** GitHub Search；[GitHub](https://github.com/ctoldigital/axuse)
- **成熟度：** ⏳ 新興（本庫首次收錄，多名貢獻者持續開發，尚無第三方量化採用數據）

### 2026-10

#### kajisho5/ffmpeg-skill：本機影片編輯工具，42 個 FFmpeg 操作包成機器可讀合約＋MCP server（2026-10-30）

- **主線：** —
- **核心模式：** 本機影片編輯工具，把 42 個 FFmpeg 操作封裝成機器可讀合約與 MCP server，支援剪輯、字幕、重新裁切畫面比例、音量正規化與各平台匯出格式；可接 Claude Code、Cursor、Codex，全程不連雲端、不需 API key；GitHub Search 4,078 星（2 個來源）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「本機影片編輯」取向——既有做法多接生產力服務、創作軟體或遊戲引擎，本則把 FFmpeg 操作包成 MCP server 讓 agent 直接剪輯影片；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（4,078★，2 個來源），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search（2 個來源）；[GitHub](https://github.com/kajisho5/ffmpeg-skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### AeternaLabsHQ/pullmd：自架 URL／檔案轉 Markdown 服務，支援 MCP 與 Claude Code skill（2026-10-29）

- **主線：** —
- **核心模式：** 自架的 URL／檔案轉 Markdown 服務，支援網頁、文件、圖片、音訊與 YouTube，提供 PWA、REST、MCP 與 Claude Code skill 四種介面，另支援 Reddit 解析與可刷新的分享連結；GitHub Search 511 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「內容轉 Markdown 自架服務」取向——既有做法多接既有服務或創作軟體，本則把「轉成 Markdown 餵給 agent」這一步包成可自架的服務，透過 MCP 或 skill 讓任何 agent 直接取用；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（511★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/AeternaLabsHQ/pullmd)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### kanaworksai-hue/audio-studio-mcp：本機 AI 配樂與音效 MCP server，免雲端免 API key（2026-10-26）

- **主線：** —
- **核心模式：** MCP server 讓 Claude Code 與其他 MCP client 用 Stable Audio 3 在本機生成背景音樂與音效，支援 Apple Silicon（MLX）與 Windows NVIDIA GPU（PyTorch），全程不連雲端、不需 API key。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「本機生成式音訊」取向——既有代表技巧多接既有服務（WhatsApp、CVE 情報庫）或既有創作軟體，本則把生成模型本身（Stable Audio 3）包成 MCP server 讓 agent 直接產出素材；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** GitHub Search 501 星，無 forks／issues／近期 commit 佐證可查；星數未見異常增長，暫依現有數字收錄。
- **來源：** GitHub Search；[GitHub](https://github.com/kanaworksai-hue/audio-studio-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### alchaincyf/huashu-chrome：MCP＋Chrome 擴充套件，讓 agent 帶著使用者登入態操控瀏覽器（2026-10-22）

- **主線：** —
- **核心模式：** MCP server ＋ Chrome 瀏覽器擴充套件，讓 Claude Code、Codex、Cursor、Gemini CLI 等任何 AI agent 操控使用者自己的 Chrome，並帶著既有全部登入態（cookies／session），不需另外登入；GitHub Search 503 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「瀏覽器自動化、保留使用者登入態」取向——既有做法多接生產力服務或創作工具，本則讓 agent 直接沿用使用者自己已登入的瀏覽器狀態操作網頁；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（503★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/alchaincyf/huashu-chrome)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### marvkr/better-design：開源設計 MCP server＋shadcn/ui registry，一行指令裝 31 套品牌級佈景主題（2026-10-20）

- **主線：** —
- **核心模式：** 開源設計 MCP server＋shadcn/ui registry，供 Claude Code、Cursor、Codex 等 MCP client 用；31 套品牌級佈景主題＋設計 tokens／UI 原則／WCAG 規則，一行指令裝元件；GitHub Search 504 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「設計系統／UI 元件庫 MCP 化」取向——既有做法多接生產力服務或程式碼本身，本則把品牌設計系統與 shadcn/ui 元件庫包成 MCP server 供任何相容 client 直接安裝；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（504★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/marvkr/better-design)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### soumatheusgomes/vibe-coding-toolkit：結合外掛、子代理協同作業與品質關卡的「vibe coding」工具箱（2026-10-19）

- **主線：** —
- **核心模式：** 工具箱整合 Claude Code 外掛、子代理協同作業與品質關卡（quality gates），並附可直接複製使用的提示詞，取材自真實正式環境專案；GitHub Search 累積 1,701 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「外掛＋子代理協同＋品質關卡」綜合工具箱取向；子代理協同一面與「Multi-agent 架構」、品質關卡一面與「Hooks 與自動化」兩類既有做法重疊，暫依外掛為主歸入本類，週更再判是否該拆列或多類並列；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,701★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/soumatheusgomes/vibe-coding-toolkit)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### finereli/whatsapp-mcp：免費在 Cloudflare 上運行的 WhatsApp MCP server，讓 Claude 讀取個人訊息（2026-10-18）

- **主線：** —
- **核心模式：** 開發者打造完全免費、在 Cloudflare 上運行的 WhatsApp MCP server，讓行動版 Claude 存取個人 WhatsApp 訊息，並串接 Google 帳號補齊聯絡人姓名；HN 143 分（2 個來源：Hacker News＋HN Repo Bridge）。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「個人即時通訊 MCP、免費雲端部署」取向——既有代表技巧多接生產力或創作服務，本則把私人聊天記錄接進 MCP 供 Claude 讀取；留言區對把對話上傳第三方 AI 公司訓練模型表達隱私疑慮，尚無開發者正式回應；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** HN 143 分，2 個來源同日報導（Hacker News＋HN Repo Bridge）；公開 repo 可查證，但無 forks／issues／commit 數字佐證，未另行查證。
- **來源：** Hacker News＋HN Repo Bridge；[GitHub](https://github.com/finereli/whatsapp-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### ericlitman/open-pstack：把 Cursor 的 pstack 工具移植給 Claude Code 與 Codex 使用（2026-10-19）

- **主線：** —
- **核心模式：** 將原本僅支援 Cursor 的 pstack 工具移植到同時支援 Claude Code 與 Codex，並持續追蹤 Cursor 上游版本更新；GitHub Search 累積 500 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「跨工具移植既有生態工具」取向；pstack 實際功能細節未載（僅標題與一句描述可用），分類暫依「把其他 agent 生態的工具搬進 Claude Code」此一既有大方向歸入，週更時視功能細節再判是否該歸入其他類；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；原始描述僅一句話可用（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/ericlitman/open-pstack)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### DayuanJiang/next-ai-draw-io：透過對話畫與編輯 draw.io 流程圖，含網頁版、桌面版與多工具 MCP 伺服器（2026-10-16）

- **主線：** —
- **核心模式：** 透過與 AI 對話畫與編輯 draw.io 流程圖；提供網頁版、桌面版，並附一個可供 Claude Code、Cursor、Codex、VS Code 使用的 MCP 伺服器；GitHub Search 累積 36,275 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「對話式繪圖應用＋MCP」取向——與「Skills 設計」類別既有的 drawio-skill（程式碼/規格轉 draw.io 架構圖、走 CI 同步）、reladraw（圖表描述語言）不同形態，本則是完整網頁／桌面應用，MCP 伺服器只是其中一個介面；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 存量盤點條目，2025-03 出生、本庫今日首次收錄，累積時間跨度逾一年半；僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search（存量盤點）；[GitHub](https://github.com/DayuanJiang/next-ai-draw-io)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### mukul975/cve-mcp-server：MCP 伺服器讓 Claude 透過 21 個 API 使用 27 項資安情報工具（2026-10-16）

- **主線：** —
- **核心模式：** 生產級 MCP 伺服器，讓 Claude 透過 21 個外部 API 使用 27 項資安情報工具，涵蓋 CVE 查詢、EPSS 評分、CISA KEV、MITRE ATT&CK、Shodan、VirusTotal 等；GitHub Search 1,624 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」一個「資安情報垂直整合」取向——既有代表技巧多接生產力或創作服務，本則把多個外部資安資料源整進單一 MCP 供 Claude 直接查詢，而非防護 Claude Code 自身（那是「安全架構」類別，Grepathy、agent-scan 等）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅取得 GitHub Search 星數（1,624★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/mukul975/cve-mcp-server)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Muvon/octocode：單一 Rust 執行檔的結構化程式碼智能，語意搜尋＋知識圖譜＋內建 MCP server（2026-10-11）

- **主線：** 索引記憶
- **核心模式：** 單一 Rust 執行檔提供語意搜尋、知識圖譜與內建 MCP server，讓 Claude、Cursor 等任何 MCP client 對程式碼庫有結構化理解；GitHub Search 505 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「程式碼結構智能」取向——既有 MCP 整合多接外部服務或創作工具，本則把 MCP 用在程式碼庫本身的語意搜尋與知識圖譜；大型 codebase 建立跨檔案理解是直接痛點，主線填索引記憶。
- **可信度註記：** 僅有 GitHub Search 星數（505★），無 forks／issues／近期 commit 佐證可查；星數未見異常增長，暫依現有數字收錄。
- **來源：** GitHub Search；[GitHub](https://github.com/Muvon/octocode)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### robotmcp/ros-mcp-server：MCP server 串接 Claude、GPT 與 ROS 機器人（2026-10-07）

- **主線：** —
- **核心模式：** MCP server 讓 Claude、GPT 等模型透過 MCP 協定與 ROS（Robot Operating System）串接，操控實體機器人；GitHub Search 1,488 星。
- **與既有模式的關係：** 本表既有類別皆聚焦軟體開發或創作工具鏈，本則首次把 agent 整合延伸到實體機器人控制，與現有類別重疊不足半數，暫不併入既有列；目前僅此一個實作，留待第二個同形式實作出現再判斷是否另立類別（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,488★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/robotmcp/ros-mcp-server)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### alchaincyf/huashu-doubao-search：用豆包搜索補上國產模型版 Claude Code 缺少的連網能力（2026-10-07）

- **主線：** —
- **核心模式：** MCP server 以豆包搜索（字節系信源）替國產模型版 Claude Code 補上連網搜尋能力，每月 500 次免費額度；GitHub Search 105 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「特定供應商連網能力補位」取向——針對換成國產模型後遺失的官方連網功能，用第三方搜尋 MCP 補回；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（105★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/alchaincyf/huashu-doubao-search)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Stupidoodle/swissdevjobs-cli：零依賴 Python CLI＋MCP server＋Claude Code 外掛，供 agent 搜尋並應徵跨 7 國的透明薪資職缺（2026-10-07）

- **主線：** —
- **核心模式：** 零依賴 Python CLI，搭配 MCP server 與 Claude Code 外掛，讓終端機或 AI agent 搜尋並應徵約 4,700 個跨 7 國（瑞士、德國、英國、美國、加拿大、荷蘭、法國）的薪資透明技術職缺；GitHub Search 102 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「垂直應用三件套（CLI＋MCP＋plugin）」取向——把特定領域（求職）包成可讓 agent 直接操作的完整工具鏈，而非開發流程本身的輔助；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（102★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Stupidoodle/swissdevjobs-cli)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 〈How I Made My Autonomous Coding Agent Survive API Rate Limits and Outages〉：錯誤分類器＋抖動重試預算＋跨 agent 斷路器＋存檔暫停，取代直接崩潰（2026-10-06）

- **主線：** —
- **核心模式：** 作者記錄讓 24/7 執行的自動化編碼 agent 系統挺過 API 429 與過載錯誤的做法：錯誤分類器區分可重試與不可重試錯誤、帶隨機抖動的重試預算、跨平行 agent 共用的斷路器，以及「存檔後暫停」取代直接崩潰。
- **與既有模式的關係：** 本表既有類別中雖有處理長時間執行穩健性的做法，但鎖定協定層的連線與工具呼叫；本則處理的是模型 API 本身的限流與過載，機制（斷路器、重試預算、跨 agent 共享狀態）不同，與現有類別重疊不足半數，暫不併入既有列；目前僅此一個實作，留待第二個同形式實作出現再判斷是否另立類別（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 作者第一手實作心得，無量化數據或第三方驗證，屬方法論而非工具。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/yureki_lab/how-i-made-my-autonomous-coding-agent-survive-api-rate-limits-and-outages-3912)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者方法論，尚無社群採用回饋數據）

#### pipeboard-co/meta-ads-mcp：Meta 廣告 MCP server，Pipeboard 五平台家族的 Meta 節點（2026-10-06）

- **主線：** —
- **核心模式：** Meta 廣告 MCP server，支援 Claude、ChatGPT、Perplexity、Cursor；屬 Pipeboard 五平台 MCP 家族（另含 Google、TikTok、Snap、Reddit）的 Meta 節點，託管免自架、免費方案；GitHub Search 1,293 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧（atlassian-mcp-server 等官方自建 remote MCP）之外一個「第三方託管、多平台家族、免自架」取向——既有做法是供應商自建或本機工具橋接，本則是獨立公司把同一套託管模式複製到五個廣告平台；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,293★），無 forks／issues／近期 commit 佐證可查，未另行查證；Meta Business Partner 標章為自述。
- **來源：** GitHub Search；[GitHub](https://github.com/pipeboard-co/meta-ads-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一公司產品家族，尚無社群採用回饋數據）

#### nykooi1/vibe-wise：陪使用者一起學系統設計的 Claude Code 外掛（2026-10-05）

- **主線：** —
- **核心模式：** Claude Code 外掛，在 AI 寫程式的同時向使用者解釋設計決策，目標是讓委託 AI 寫程式的人同步學會怎麼建構系統；GitHub Search 1,599 星。
- **與既有模式的關係：** 本表既有類別多聚焦「讓 agent 做得更好」，本則是少見的「讓人在旁邊跟著學」取向，與現有類別重疊不足半數，暫不併入既有列；目前僅此一個實作，留待第二個同形式實作出現再判斷是否另立類別（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,599★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/nykooi1/vibe-wise)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### zhitongblog/solomd：本地優先 markdown 編輯器，內建 MCP 橋接 Claude Code／Codex／Cursor（2026-10-05）

- **主線：** —
- **核心模式：** 本地優先、MIT 授權 markdown 編輯器（約 15MB），內建 MCP server 讓 Claude Code、Codex、Cursor 直接操作筆記庫，支援 14 家 LLM 供應商自帶金鑰；GitHub Search 1,167 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧（docsagent 等）一個「筆記應用本身即 MCP 橋接」取向——把既有編輯器變成 agent 可直接操作的資料層，而非另建獨立記憶服務；筆記應用的 MCP 橋接，與 codebase 規模無關，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,167★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/zhitongblog/solomd)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### atlassian/atlassian-mcp-server：Atlassian 官方 remote MCP server，串 Jira／Confluence／Bitbucket（2026-10-05）

- **主線：** —
- **核心模式：** Atlassian 官方推出的 remote MCP server，讓 Claude、ChatGPT、Cursor、VS Code 等工具以 OAuth 2.1 或 API token 直接存取 Jira、Confluence、Jira Service Management、Bitbucket、Compass；GitHub Search 1,084 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧一個「供應商官方自建 remote MCP」取向——不是社群拼裝，是廠商自己發布的正式整合層；供應商 remote MCP 連接器，與 codebase 規模無關，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,084★），無 forks／issues／近期 commit 佐證可查，未另行查證；官方供應商發布，造假誘因低於個人開發者項目（推論）。
- **來源：** GitHub Search；[GitHub](https://github.com/atlassian/atlassian-mcp-server)
- **成熟度：** ⏳ 新興（本庫首次收錄，官方供應商發布，尚無社群採用回饋數據）

#### sadjow/claude-code-nix：隨 Anthropic 原生發布每小時自動更新的 Claude Code Nix 套件（2026-10-05）

- **主線：** —
- **核心模式：** Nix 套件，每小時輪詢 Anthropic 原生發布並自動同步最新版本，免去手動包裝 Claude Code 版本落後的問題；GitHub Search 500 星。
- **與既有模式的關係：** 本表既有類別未涵蓋「套件分發自動化」這個切面，與現有類別重疊不足半數，暫不併入既有列；目前僅此一個實作，留待第二個同形式實作出現再判斷是否另立類別（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/sadjow/claude-code-nix)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### desktop-commander/remote-desktop-commander：Desktop Commander 官方 remote MCP server，OAuth 連回自己的電腦（2026-10-05）

- **主線：** —
- **核心模式：** Desktop Commander 官方 remote MCP server，讓 claude.ai、ChatGPT、Cursor 等用戶端透過 OAuth 連回使用者自己的電腦執行操作；GitHub Search 137 星。
- **與既有模式的關係：** 與本則同批的 atlassian-mcp-server 同屬「供應商官方自建 remote MCP」取向，併入「Plugin / MCP 整合」既有代表技巧；供應商 remote MCP 連接器，與 codebase 規模無關，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（137★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/desktop-commander/remote-desktop-commander)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Coolver/home-assistant-vibecode-agent：Home Assistant 的 MCP server agent，讓 IDE 用自然語言管理智慧家庭（2026-10-02）

- **主線：** —
- **核心模式：** Home Assistant 專用 MCP server agent，讓 Claude Code、Cursor、VS Code 等支援 MCP 的 IDE 用自然語言建立與除錯自動化、設計儀表板、調整主題與設定並部署變更；GitHub Search 630 星。
- **與既有模式的關係：** 補上「Plugin / MCP 整合」既有代表技巧（docsagent、google-ads-meta-ads-mcp 等）一個「智慧家庭控制」取向的垂直 MCP 整合；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（630★），無 forks／issues／近期 commit 佐證可查，未另行查證；星數自 09-17 起已近兩週持平（629→630），非短時間暴衝。
- **來源：** GitHub Search；[GitHub](https://github.com/Coolver/home-assistant-vibecode-agent)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### 2026-09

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

### 2026-08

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

### 2026-07

#### Simon Willison：Stateless MCP 設計啟發打造 mcp-explorer 與 datasette-mcp 兩個小工具（2026-07-31）

- **主線：** —
- **核心模式：** Simon Willison 討論 MCP 2.0 推行的 Stateless MCP 設計方向，並分享受此啟發打造的 mcp-explorer 與 datasette-mcp 兩個小工具，聚焦「MCP server/tool 本身設計為無狀態」這個協定層設計面向
- **與既有模式的關係：** 呼應本頁「Plugin / MCP 整合」類別既有「避免不必要 context 載入」「Claude Code 主導 MCP 工具鏈協作」的關注，本篇補上更底層的協定設計面向——伺服器端無狀態化與 Claude Code 常用的 MCP 生態直接相關
- **來源：** 「Stateless MCP has recaptured my interest (and inspired mcp-explorer and datasette-mcp)」— Simon Willison Blog（具名知名開發者第一手實作記錄）
- **成熟度：** ⏳ 新興（單一開發者早期工具，尚待社群採用驗證）

#### 自製 agent 失敗自動復原（auto-undo）機制，處理多工具連續呼叫中途失敗留下的混亂狀態（2026-07-31）

- **主線：** —
- **核心模式：** 作者針對 agent 連續呼叫多個工具的工作流中途失敗、遺留部分完成狀態導致環境混亂的問題，打造自動偵測並復原（undo）到失敗前狀態的機制
- **與既有模式的關係：** 呼應本頁「MCP 長 Session 穩健化」「破壞性操作安全閘門工具（GrapeRoot Pro）」類別對「失敗後如何收拾」面向的既有關注，本篇聚焦「失敗發生後自動回滾」而非「失敗前攔截」或「失敗中重試」，是本頁首次出現的自動復原（rollback）具體實作
- **來源：** 「I built a way to auto-undo the mess when an AI agent fails mid-task」— Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文，尚無跨平台佐證，訊號強度較弱，依內容判斷收錄）
- **成熟度：** ⏳ 新興（單一開發者工具）；🔎 查無官方 ⟨Q-02⟩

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

**懸置細節**
- ⟨Q-02⟩ 🔎 **查無官方**（標 2026-08-10｜查 auto-undo、rollback｜複 2026-12-26）：複查（2026-10-24、2026-11-28）原始 Reddit 貼文仍未能取得（reddit.com 網域對本工具封鎖擷取）；官方文件無對應說明。
  - 補充查得官方確有自動快照機制：[Checkpointing 文件](https://code.claude.com/docs/en/checkpointing)載明每次送出提示前自動快照檔案、`/rewind` 可還原至任一檢查點。
  - 但無法比對原貼文所指是否即為此機制。

%% 拆頁評估 2026-11-22：已拆。2026-11-21 lint 判該拆，主編裁決後切出 topics/community-creative-tools（31 則創意工具 Agent 整合節點，約 330 行）；母頁留 Plugin / MCP 整合與 MCP 長 Session 穩健化。 %%
