---
page: "topics/community-integrations"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-27"
last_news_update: "2026-12-23"
status_main: "ongoing"
days_since_news: 4
parent: "topics/community-tech-patterns"
children: "[]"
page_role: "child"
days_since_news_subtree: 4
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
**最後更新：** 2026-12-27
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
