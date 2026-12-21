---
page: "topics/community-interfaces"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-19"
last_news_update: "2026-12-14"
status_main: "ongoing"
days_since_news: 6
parent: "topics/community-tech-patterns"
children: "[]"
page_role: "child"
days_since_news_subtree: 6
inbound_links: 2
attribution_count: 36
attribution_last: "2026-12-14"
top_source: "github"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "孤島"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 社群做法：手機遠端、介面與 agent 可視化

社群從手機控制 Claude Code、換一個更好的終端機或介面、把 agent 正在做什麼畫出來的做法。

**狀態：** ongoing
**領域：** 🌐 社群
**上層：** [[topics/community-tech-patterns]]
**開始日期：** 2026-07-08
**最後更新：** 2026-12-21
**最後新聞更新：** 2026-12-21

> **Agent 活動可視化添 Slack 式多 agent 工作空間**（2026-12-21）
> Vespin 以開源、類 Slack 介面統一操作多個 coding agent 對話，HN 12 分（2 個來源）。

---

## 摘要

從手機控制這件事，先試官方：Claude Desktop 已可遠端控制 Claude Code session，怎麼開見 [[entities/claude-code]]。社群的實作走 bot、MCP、web-app 三條路，各選各的傳輸層，沒有和官方逐項比較過；這條方向怎麼走到今天見 [[topics/community-pattern-trends]] 趨勢八。介面元件多是把終端機或狀態列包裝得更好用；可視化目前只有把工具呼叫畫成遊戲化辦公室的兩個實作，多 agent 看板與儀表板見 [[topics/community-pattern-trends]] 趨勢六。

---

## 目前結論

- **手機遠端**：官方已可遠端控制；社群五個以上實作各走一路，還沒有收斂，傳輸層有 bot、web-app、P2P 加密（ds-harness-remote，11-05）、反向隧道（cc-desk-tunnel，11-13）、自架 Tailscale 網路（fardesk，11-17）；星數最高的是 t3code（58,093 星）。
  - **接下來看什麼：** 有沒有人比較官方與社群做法在離線、通知、多 session 上的差別。
- **介面與可視化**：各自單一實作居多，還在試；十一月新增兩個方向：並行 session 用等待佇列管理（Aq，11-12）與跨 repo 架構圖外掛的單人實測（Floorplan、Archify、Understand Anything，11-06，單一專案、單一實測者）；2026-10-09 起有人讓 agent 直接在桌面螢幕疊加箭頭與文字，社群同時示警繪圖層可能遮蔽權限彈窗，尚無開發者回應。
- **介面元件複用**：2026-11-25 prismantis 把回覆的表格、程式碼、圖表與工具列逐一換成 15 種主題色並加複製按鈕（502 星、與同日四款倉庫同時點衝榜，疑似批次快照效應，不當採用證據）。
- **你的選項：** 要從手機看進度先開官方遠端控制；要多 agent 總覽看 tools 頁「一堆 agent 在跑，看不到誰卡住」那一列。

---

## 並行 session 管理工具

十一月 Show HN 連出七個管理多個 Claude Code session 的工具，解的問題不同；全是剛發布的單一作者專案，熱度都低，沒有第二方使用回報。

| 工具 | 解決什麼 | 熱度 | 連結 |
|---|---|---|---|
| Aq | 等待佇列：把等你輸入的 session 排隊處理 | HN 19 分（11-12） | [GitHub](https://github.com/nodo-labs-uk/attention-queue) |
| Thrum | 多 agent 當一個團隊：Claude Code、Codex 分工 | HN 6 分（11-09） | [官網](https://thrum.team/) |
| Taskman | 終端機 TUI：管理多個 Claude／Codex session | HN 1 分（11-10） | [GitHub](https://github.com/sanagnos/taskman) |
| Agentlink | 跨帳號：不同帳號的 Claude Code agent 互傳訊息 | HN 1 分（11-10） | [GitHub](https://github.com/tombaldwin/agentlink) |
| Friday | Claude Code、Codex、Cursor 當一個團隊（開源） | HN 2 分（11-11） | [GitHub](https://github.com/splashxmoon/friday) |
| AI Juggler | 跨帳號：桌面版 Claude／Codex 額度用完時換帳號 | HN 2 分（11-13） | [GitHub](https://github.com/figurehead-ai/AI-juggler) |
| Cyberviber | 實體硬體：US$15 觸控螢幕列出 session 狀態，點選跳回終端機 | HN 4 分（11-14） | [官網](https://cyberviber.de/) |

分數是各工具首次收錄的快照，不代表之後熱度。Aq 的內容見下方 [[topics/community-interfaces#2026-11]] 條目。

---

## 技術彙整

### 2026-12

#### Show HN: Vespin——開源 Slack 風格工作空間，統一操作多個 coding agent（2026-12-21）

- **主線：** 並行規模
- **核心模式：** 開源（Apache 2.0）類 Slack 介面，讓使用者在同一個工作空間操作多個 coding agent 對話；作者稱分開切換多個 agent 視窗「心智上很累」；Hacker News 12 分（2 個來源）。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有「人與 agent 共用任務看板」取向（Frostbyte，[[topics/community-interfaces#2026-12]]）一個即時對話式協作介面；多 agent 協同管理負擔符合「並行規模」主線判準。
- **可信度註記：** Hacker News 12 分、2 個來源，具名作者第一手發布；實際支援哪些 coding agent、多 agent 間訊息路由機制未見報導（細節未載）。
- **來源：** Hacker News（2 個來源）；[原文](https://vespin.dev/)
- **成熟度：** ⏳ 新興（本庫首次收錄，剛發布專案，尚無第三方使用回饋）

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

#### How-To Geek：把舊 Android 手機裝 Termux 跑 Claude Code，實測可當真正的開發機用（2026-12-08）

- **主線：** —
- **核心模式：** 作者把一支閒置的舊 Android 手機裝上 Termux 跑終端機環境，直接在手機上執行 Claude Code，實測可以當一台真正能寫程式、改檔、跑指令的開發機使用，不必另外接電腦。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（antigem、Mobile-Harness 等「手機本機跑完整 IDE」取向，[[topics/community-interfaces#2026-12]]）一個不需額外 App、只用 Termux＋官方 CLI 的最小化實作；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Google News 轉引 How-To Geek 原文，單一來源、無互動數據可查；具體 Termux 設定步驟與實際使用情境（跑多久、處理什麼任務）未見完整報導（細節未載）。
- **來源：** Google News / How-To Geek；[原文](https://news.google.com/rss/articles/CBMilgFBVV95cUxPNGxrczdXVDBxdFlkZE56S0lJN0xwaVc2V0tyTzAtRGVoQ255anJ1WHhUZ2drcEhxS0RxT0FrMFVBcF91QVBGcElmbWE4bGRGUTJVZnV5ZjhzYnk5Xy1OZFB1clNNMm1qX3J3dXVNZm00cGg5LXNLQVYwMjFqc1phYWFGVkFSR2dwS3d4aWJ2a19mcllKWGc?oc=5)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一媒體報導，尚無社群採用回饋數據）

#### Show HN: Frostbyte——給人也給 Claude Code 一起用的輕量 Linear 替代品（2026-12-07）

- **主線：** —
- **核心模式：** 開發者打造的輕量級專案管理工具，作為 Linear 的替代方案，訴求是讓人與 Claude Code 共用同一份任務／願景規劃；作者過去一年把專案的計畫與願景存在本機 Markdown 檔，改用 Frostbyte 取代；Hacker News 47 分（2 個來源）。
- **與既有模式的關係：** 補上「Agent 活動可視化」（claude-office、ccdeck 等，[[topics/community-interfaces#2026-11]]）之外的「人與 agent 共用任務看板」取向——既有做法聚焦可視化進度，本則是人類與 agent 共同讀寫的任務規劃工具；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Hacker News 47 分、2 個來源，具名作者第一手發布；具體 Claude Code 讀寫 Frostbyte 資料的機制（MCP、API 或檔案格式）未見報導（細節未載）。
- **來源：** Hacker News（2 個來源）；[原文](https://getfrostbyte.dev/?via=hn)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### KettuAI/Kettu：把 Claude Code、Codex、OpenCode、Pi 等 40 多款 coding agent 並排顯示在同一視窗（2026-12-07）

- **主線：** —
- **核心模式：** 介面工具，把 Claude Code、Codex、OpenCode、Pi 等 40 多款 coding agent 並排顯示在同一視窗，方便同時查看多個 agent 的輸出；GitHub Search 500 星。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有代表技巧（遊戲化空間視覺化為主，[[topics/community-interfaces#2026-11]]）一個「原生多視窗併排比較」取向——本則回到直接並排原生介面、不做視覺化加工；主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；40 款 agent 的相容性與同步機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/KettuAI/Kettu)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### SantoshKurmi/antigem：Android 手機上的完整行動 IDE，包 antigravity、opencode、codex 與 Claude CLI（2026-12-02）

- **主線：** —
- **核心模式：** 行動 IDE，把 antigravity CLI、opencode、codex 與 Claude CLI 包進一個完整的 Android 編碼環境：進階程式碼編輯器、整合 AI 對話、內建 Git client、完整 Termux 終端機存取，供外出時開發；GitHub Search 502 星。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（t3code、ovis、fardesk 等，[[topics/community-interfaces#2026-11]]）一個「手機本機跑完整 IDE」取向——既有做法多是連回遠端電腦，本則直接在 Android 裝置上跑終端機與編輯器；主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（502★），無 forks／issues／近期 commit 佐證可查，未另行查證；多款 CLI 整合的實際相容性與效能未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/SantoshKurmi/antigem)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

### 2026-11

#### NahumLitvin/prismantis：15 種主題的 Claude Code 彩色回覆外觀，表格、程式碼、圖表、工具列皆可換色（2026-11-25）

- **主線：** —
- **核心模式：** Claude Code 回覆外觀 mod，把表格、程式碼、diagram、圖表與工具呼叫列都套上 15 種可選主題色，並加複製按鈕；GitHub Search 502 星。
- **與既有模式的關係：** 補上「介面元件複用」既有代表技巧（Brainless、statuslin.es 等，[[topics/community-interfaces#2026-10]]）一個「多主題配色＋複製按鈕」取向——既有做法多聚焦狀態列或終端機整體美化，本則專注回覆內容各元素（表格／code／圖表／工具列）逐一上色；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（502★），無 forks／issues／近期 commit 佐證可查，未另行查證；與同日另外 4 款倉庫（506、502、136、130 星）同一時間點（19:59 UTC）同步衝上 GitHub 搜尋榜，疑似批次快照效應，真實熱度未能進一步驗證。
- **來源：** GitHub Search；[GitHub](https://github.com/NahumLitvin/prismantis)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用或複現數據）

#### TixXin/Fuyu：Windows／macOS 動態島整合通訊 App 通知與 Claude Code／Codex 狀態、核准推播到手機（2026-11-21）

- **主線：** —
- **核心模式：** 桌面動態島（dynamic island）工具，整合 Telegram、Discord、WhatsApp、QQ、微信的訊息提醒，並把 Claude Code／Codex 的狀態與核准請求同步推播到手機，另含剪貼簿歷史、翻譯、歌詞、待辦與外掛機制。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（nanoclaw、fardesk 等，[[topics/community-interfaces#2026-11]]）一個「桌面動態島＋多通訊 App 通知」取向——既有做法多是獨立 app 或 web 介面，本則把 Claude Code 核准請求併入桌面通知系統統一推播；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（503★），無 forks／issues／近期 commit 佐證可查，未另行查證；「核准推播到手機」的延遲與離線行為未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/TixXin/Fuyu)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### nanocoai/nanoclaw：常駐個人 AI 助理，agent 各自跑在容器裡、可選 harness，並從多個通訊 App 對話（2026-11-18）

- **主線：** —
- **核心模式：** 自架、常駐的個人 AI 助理：每個 agent 各自跑在獨立容器，底層 harness 可選 Claude Code、Codex、Cursor 或 OpenCode，並可從 Slack、WhatsApp、Telegram、Discord 等多個通訊 App 對話；2026-01 出生，本庫今日首次收錄，GitHub Search 31,121 星。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（bot、MCP、web-app 三條路，[[topics/community-interfaces#2026-11]]）一個「多通訊 App 橋接＋harness 可換」取向——既有做法多綁單一傳輸層或底層 agent，本則同支援四種通訊管道與四種 harness；主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（31,121★），無 forks／issues／近期 commit 佐證可查，未另行查證；容器隔離與多 harness 切換的具體實作機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/nanocoai/nanoclaw)
- **成熟度：** ⏳ 新興（本庫首次收錄，星數高但尚無第三方採用回饋或 forks／issues 佐證）

#### fardesk：iPhone／Mac 開源 app 經自有 Tailscale 網路，在手機上集中讀取多台電腦的 Claude Code session（2026-11-17）

- **主線：** —
- **核心模式：** iPhone／Mac 開源 app（Apache-2.0），透過使用者自己的 Tailscale 網路把多台電腦上的 Claude Code session 集中到手機上檢視，可讀取每個 session 的提示、回覆、改了哪些檔案與執行結果；不經過 Fardesk 自己的伺服器或帳號。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧一個「P2P 直連、無中介伺服器」取向——既有做法多數經雲端中轉或自架後端，本則完全依賴使用者自己的 Tailscale 網路，不設 Fardesk 自己的伺服器或帳號；主線填 —。
- **可信度註記：** Hacker News 1 分（2 個來源），無 GitHub star 數據可查；內容依使用者自述，未另行查證。
- **來源：** Hacker News（2 個來源）；[原文](https://fardesk.franzai.com/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無第三方採用回饋）

#### leeguooooo/iphone-use：讓 Claude Code、Codex 等 MCP client 操作真實 iPhone，自架於 macOS（2026-11-16）

- **主線：** —
- **核心模式：** 讓 AI agent（Claude Code、Codex、任意 MCP client）讀畫面、點擊、輸入、滑動以操作真實 iPhone，透過 USB 或 Wi-Fi 連線，自帶可回放的 App 操作流程記錄；開源，自架於 macOS。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（ios-mcp、iCTRL 等，[[topics/community-interfaces#2026-10]]）方向相反取向的第三個實作，再添一個 USB／Wi-Fi 連線＋可回放記錄版本；主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（502★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/leeguooooo/iphone-use)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### sun168567/cc-desk-tunnel：桌面客戶端驅動雲端 Claude Code，經反向隧道在 Windows 本機執行（2026-11-13）

- **主線：** —
- **核心模式：** 桌面客戶端驅動跑在雲端的 Claude Code，透過反向隧道（reverse tunnel）把實際執行環境接回使用者自己的 Windows 電腦；GitHub Search 500 星。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（bot、MCP、web-app 三條路，t3code、ovis 等）一個方向相反的傳輸層取向——既有做法多是手機／瀏覽器連進雲端或遠端主機控制 Claude Code，本則反過來讓雲端 Claude Code 的執行動作落回使用者本機 Windows 環境；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/sun168567/cc-desk-tunnel)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### pingdotgg/t3code、devswha/ovis：從任何電腦或手機操控 Claude Code、Codex 等多款 agent 的 client（2026-11-12）

- **主線：** —
- **核心模式：** t3code 讓人從任何電腦或手機控制 Claude Code、Codex 等 agent；ovis（原 herdr web UI）是 herdr 的免費開源瀏覽器與手機 client，提供 agent pane 的對話與即時終端機、SSH 遠端電腦與網頁推播通知。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（bot、MCP、web-app 三條路，[[topics/community-interfaces#2026-11]]）兩個高星數的 client 實作。
  - t3code 不綁單一 agent，ovis 包在 herdr 之上。
  - 官方 Claude Desktop 已可遠端控制 session，兩者與官方的差別未見比較；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** t3code 2026-02 出生、本庫今日首次收錄；查證日 2026-11-14（GitHub API）：t3code 59,278 星、10,774 forks、4,242 個 open issues、最近 push 2026-11-13。
  - ovis 2,047 星、285 forks、149 個 open issues、最近 push 2026-11-13。
  - forks 與 issues 往來皆足，非星數刷高。
- **來源：** GitHub Search；[t3code](https://github.com/pingdotgg/t3code)（58,093★）、[ovis](https://github.com/devswha/ovis)（2,039★）
- **成熟度：** ⚡ 活躍（兩者皆持續提交、使用者基礎大；尚無與官方遠端控制的第三方比較）

#### nodo-labs-uk/attention-queue（Aq）：以等待佇列管理並行 Claude Code session 的終端機介面（2026-11-12）

- **主線：** 並行規模
- **核心模式：** 作者原為內部使用而做的 tmux 內 TUI：把「程式設計師的注意力是瓶頸」當設計前提，不在各 session 間輪流找誰在等輸入，而是把等待人的 session 排成佇列依序處理，提供 review、step、quiz、vibe 等處理模式，並可審閱變更、理解 agent 的設計選擇。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有代表技巧（Corgi、ccdeck 等多 session 總覽，[[topics/community-interfaces#2026-10]]）一個「依注意力排程而非全部攤開」取向；多 agent 協作工具，主線填並行規模。
- **可信度註記：** Show HN 19 分、來源 2 個；GitHub 查證日 2026-11-14：10 星、0 forks、2026-11-10 建立、最近 push 2026-11-13，屬剛發布的單一作者專案。
- **來源：** Hacker News；[GitHub](https://github.com/nodo-labs-uk/attention-queue)
- **成熟度：** ⏳ 新興（剛發布，尚無第二方使用回報）

#### I ran 3 Claude Code architecture diagram tools on my repo：dev.to 實測 Floorplan／Archify／Understand Anything（2026-11-06）

- **主線：** —
- **核心模式：** 作者在跨 Python Lambda 後端、純 JS 網站、MCP 連接器等多個 repo 組成的專案上，同日實測三款以 Claude Code plugin 形式運作的架構圖／程式碼地圖外掛：Floorplan（畫出含端點與使用情境的應用地圖）、Archify、Understand Anything，逐一記錄各自畫出的圖是否可信。
- **與既有模式的關係：** 重新啟動已移出模式概覽的「跨 Repo 依賴可視化」類別（原技巧為 blast radius 分析，[[topics/community-tech-patterns-archive#2026-06]]），首個新代表技巧；屬單一使用者體驗判讀，主線填 —。
- **可信度註記：** dev.to 第一手實測文章，6 讚；三款外掛均為具名、可查證的 Claude Code plugin，惟實測者僅一人、單一專案，尚待第二方覆核。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/yahhi/i-ran-3-claude-code-architecture-diagram-tools-on-my-repo-heres-what-each-one-got-right-110n)
- **成熟度：** ⏳ 新興（類別重新啟動，三款外掛各自仍為單一作者維護，尚無跨使用者比較之外的第二方驗證）

#### liguobao/ds-harness-remote：P2P 加密遠端存取 Claude Code 等多款 agent 工作區（2026-11-05）

- **主線：** —
- **核心模式：** 基於 DeepSeek Harness 插件機制的遠端存取方案，用低延遲、端到端加密的 P2P 連線，讓 PC、行動裝置與網頁用戶端隨時連回本機上的 DSH、Codex、Cursor、Claude Code 工作區。
- **與既有模式的關係：** 補上「行動裝置遠端控制」一個「P2P 加密傳輸層」取向——既有做法多走雲端中介或特定平台 API，本則主打端到端加密直連、且同時支援 PC／行動／網頁三端；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 查核近 30 天 commit 記錄，單一作者（liguobao）但提交頻率高、持續至近日；GitHub Search 1,930★；forks／issues 未查。
- **來源：** GitHub Search；[GitHub](https://github.com/liguobao/ds-harness-remote)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者專案，尚無第三方量化採用數據）

#### baocode-dev/baocode：Claude Code CLI 的圖形化介面工具（2026-11-03）

- **主線：** —
- **核心模式：** 圖形化 GUI 工具，包裝 Claude Code CLI 的操作介面；GitHub Search 519 星。
- **與既有模式的關係：** 補上「介面元件複用」既有代表技巧（Brainless、statuslin.es 等，[[topics/community-interfaces#2026-10]]）一個「獨立 GUI 應用」取向——既有做法多是終端機美學外掛，本則換成圖形化桌面介面；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（519★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/baocode-dev/baocode)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### mochiiwuff/capri-desktop：取材電玩角色的桌面小工具即時旁白講述 Claude Code 操作（2026-11-03）

- **主線：** —
- **核心模式：** 桌面小工具，以《電馴邊緣行者》角色 Capri 的形象即時旁白講述 Claude Code 目前在做什麼；GitHub Search 517 星。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有代表技巧（claude-office、HachimoDock 桌面寵物等，[[topics/community-interfaces#2026-10]]）一個「具名角色語音旁白」取向——既有做法多走動畫場景或儀表板呈現狀態，本則改用角色旁白講述操作內容；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（517★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/mochiiwuff/capri-desktop)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### victorcarrico/arvre：終端機圖形化檢視 Claude Code session 與分支（fork）（2026-11-02）

- **主線：** —
- **核心模式：** TUI 工具，以圖形化方式在終端機內瀏覽 Claude Code 的多個 session 與其分支（fork），供同時手上有大量任務時快速定位；作者自述是週末用 vibe coding 做出的個人工具。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有代表技巧（claude-office、ccdeck、Corgi 等，[[topics/community-interfaces#2026-10]]）一個「終端機內圖形化瀏覽 session／fork 樹」取向——既有做法多是儀表板或 3D 場景，本則留在 TUI 內；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** HN 僅 1 分；查核 commit 記錄，作者本人近日仍有提交（含版號更動），非單次發布。
- **來源：** Hacker News；[GitHub](https://github.com/victorcarrico/arvre)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，週末個人專案，尚無社群採用回饋數據）

#### getsmalt.com／Smalt：macOS 免打字語音操作 Claude Code，步驟顯示在藥丸狀態列並語音回覆（2026-11-02）

- **主線：** —
- **核心模式：** macOS 應用，使用者說話下指令，Claude Code 動手執行，步驟即時顯示在一個藥丸狀態列上，完成後語音念出結果；免費，支援 Apple Silicon、macOS 14.4 以上，安裝即自動接上既有 Claude Code。
- **與既有模式的關係：** 與 2026-10-04 的 spaceamoeba-t/tapq（多模態語音代理，[[topics/community-interfaces#2026-10]]）同屬「用語音取代打字操作 coding agent」取向，加上同日的 Poinky（見下則）已是第二、三個獨立實作；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** HN 僅 1 分；產品頁描述具體（免打字、步驟可視化、語音回覆），尚無第三方使用回饋。
- **來源：** Hacker News；[產品頁](https://getsmalt.com/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### tomyud1/poinky：語音對話且能看見螢幕畫面的 Claude Code 介面（2026-11-02）

- **主線：** —
- **核心模式：** 讓使用者以語音與 Claude Code 對話、且 agent 能讀取使用者螢幕畫面的互動介面（僅標題可用，HN 留言被標記 flagged 無法參考，機制細節未載）。
- **與既有模式的關係：** 與同日 Smalt、2026-10-04 的 tapq（[[topics/community-interfaces#2026-10]]）同屬「語音操作 Claude Code」取向，三個獨立實作同時存在，詳見上則 Smalt 節點；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** HN 僅 1 分且留言被 flagged，無法查證機制細節，僅標題可用。
- **來源：** Hacker News；[GitHub](https://github.com/tomyud1/poinky)
- **成熟度：** ⏳ 新興（本庫首次收錄，僅標題可用，細節未載）

### 2026-10

#### YizhengWw/HachimoDock：桌面寵物即時反映 Claude Code session 狀態（2026-10-30）

- **主線：** —
- **核心模式：** 桌面寵物小工具，依 Claude Code session 即時狀態切換動畫——思考中、打字中、耍雜技、睡著等；GitHub Search 517 星。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有代表技巧（claude-office、agent-office、MioIsland、ccdeck、claude-share、Corgi 等）一個「桌面寵物」取向——既有做法多走遊戲化空間或多 session 儀表板，本則用擬人化寵物動畫取代文字終端輸出；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（517★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/YizhengWw/HachimoDock)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Show HN: Corgi——agent／終端機多工器，統一管理多組 Claude Code／Codex／Pi session 並附活動 feed（2026-10-24）

- **主線：** 並行規模
- **核心模式：** 桌面 agent／terminal 多工器，日常使用數週；顯示每個 agent 目前在做什麼與逐 agent 活動動態 feed，F1 快捷鍵跳至下一個未讀 agent，支援多帳號同時開；HN score 104（2 個來源）。
- **與既有模式的關係：** 補上「Agent 活動可視化」一個「多工器內建活動 feed＋未讀捷徑」做法；與 10-23 ccdeck 同屬總覽多 agent 進度，差異在聚焦跨工具（Claude Code／Codex／Pi）活動 feed 而非樹狀結構，故主線填並行規模。
- **來源：** Hacker News（104 分，2 個來源）；[原文](https://corgi.computer/)
- **成熟度：** ⏳ 新興（本庫首次收錄，作者自述已作為日常工具使用數週，尚無第三方量化數據）

#### witchan/ios-mcp：iOS 自動化工具與 MCP Server，讓 AI agent 看懂 iPhone 畫面並直接操作手機（2026-10-23）

- **主線：** —
- **核心模式：** iOS 自動化工具＋MCP Server，讓 Claude、Codex、Cursor 等 AI agent 取得 UI 樹、定位元素、截圖並做 OCR 辨識，進而點擊滑動、輸入文字、管理應用與讀取日誌，直接操作 iPhone 畫面；適用自動化測試與 iOS 逆向調試；GitHub Search 691 星。
- **與既有模式的關係：** 與「行動裝置遠端控制」既有代表技巧（ccgram、Android Remote Control MCP、Shellular、OpenMinis/iCTRL 等）方向相反——既有做法多是把手機當控制 Claude Code 的介面，本則是 agent 反過來操作手機；主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（691★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/witchan/ios-mcp)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### bargan/ccdeck：本機儀表板統一顯示多個 Claude Code／Codex session 與子 agent 樹狀結構（2026-10-23）

- **主線：** —
- **核心模式：** 本機儀表板，統一顯示所有同時執行中的 Claude Code／Codex session 與各自的子 agent 樹狀結構，解決同時開多個 agent 時漏看某個 session 已完成或正在等待權限確認的問題；dev.to 11 讚。
- **與既有模式的關係：** 補上「Agent 活動可視化」既有代表技巧（claude-office、agent-office、MioIsland 等遊戲化空間視覺化）一個「多 session／子 agent 樹狀結構總覽」取向——既有做法聚焦單一 agent 活動的視覺化隱喻，本則解決多 session 同時進行時的漏看問題；非大型 codebase 特有痛點，主線填 —。
- **來源：** dev.to（11 讚）；[原文](https://dev.to/bargan/the-scarce-resource-is-not-tokens-it-is-my-attention-why-i-built-ccdeck-4pik)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Paradigm-Study/claude-share：Claude Code 多人協作 session，一條連結即時共看回覆、工具與預覽（2026-10-22）

- **主線：** —
- **核心模式：** GitHub repo：分享一條連結即可多人即時共同查看同一個 Claude Code session 的回覆、工具呼叫與預覽；GitHub Search 536 星。
- **與既有模式的關係：** 與「Agent 活動可視化」既有代表技巧（claude-office、MioIsland、ccdeck 等單人視角總覽）不同——本則是「多人共看同一個 session」的共享取向；歸類為近似判斷（推論），主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（536★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[原文](https://github.com/Paradigm-Study/claude-share)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### OpenMinis/iCTRL：讓 Claude Code、Codex 等 agent 透過加密 JSON-RPC API 遠端操作 iPhone／iPad（2026-10-18）

- **主線：** —
- **核心模式：** 基於 XCUITest 打造的 iOS／iPadOS 自動化測試工具，讓 Claude Code、Codex、Hermes、OpenClaw、Minis 等 agent 透過加密 JSON-RPC 2.0 API 無線操作手機或平板：點擊、輸入、讀畫面、啟動 App；GitHub Search 累積 504 星。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（ccgram、Android Remote Control MCP、Shellular、CLI-WeChat-Bridge、Mobile-Harness）一個方向相反的取向——既有做法是把手機當控制 Claude Code 的介面，本則反過來讓 agent 操作手機本身；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（504★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/OpenMinis/iCTRL)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Klaster1/vscode-bridge-for-claude-code：VS Code 擴充套件橋接 Claude CLI，解決四個編輯器內使用痛點（2026-10-14）

- **主線：** —
- **核心模式：** 作者打造 VS Code 擴充套件＋Claude CLI 整合，解決四個痛點：①無法傳送 Markdown 編輯器選取內容或預覽中的檔案給 Claude；②CLI 本身拿不到編輯器 context；③Claude 無法呼叫 VS Code 指令，因此無法依使用情境調整編輯器；④聊天視窗的檔案連結不依使用者設定的編輯器開啟，一律當純文字開啟。
- **與既有模式的關係：** 補上「介面元件複用」既有代表技巧（Brainless、statuslin.es 等多止於外觀／狀態列封裝）一個「雙向橋接 CLI 與編輯器 context／指令」取向——既有做法多止於視覺介面複用，本則讓 Claude 讀寫編輯器狀態、呼叫編輯器指令；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Hacker News 2 分，單一互動量不足，但有 2 個來源同日報導、且公開 repo 可查證四項具體痛點與對應修復。
- **來源：** Hacker News（2 分，2 個來源）；[GitHub](https://github.com/Klaster1/vscode-bridge-for-claude-code)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### MioMioOS/MioIsland：macOS Dynamic Island 介面監控並核准 Claude Code session（2026-10-13）

- **主線：** —
- **核心模式：** 利用 macOS Dynamic Island（瀏海）介面即時監看、核准並跳轉到對應的 Claude Code session，不必切到終端機視窗；GitHub Search 539 星。
- **與既有模式的關係：** 與「Agent 活動可視化」既有代表技巧 coucou（瀏海狀態小工具，2026-10-01）同屬「瀏海／選單列常駐」取向，本則多了核准與跳轉的雙向互動；與 coucou 是否併為同一代表技巧，或與 claude-office 等空間視覺化算不同取向，留待週更判斷（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（539★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[MioIsland](https://github.com/MioMioOS/MioIsland)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### BytePioneer-AI/codex-host：在 Codex Desktop 裡直接跑 Pi 與 Claude Code（2026-10-10）

- **主線：** —
- **核心模式：** 讓 Pi 與 Claude Code 直接在 Codex Desktop（OpenAI Codex 的桌面應用）裡執行，免另開終端機；GitHub Search 2,797 星。
- **與既有模式的關係：** 補上「介面元件複用」一個「跨 agent 生態桌面宿主」取向——既有做法多是終端機美學或狀態列外掛，本則把 Claude Code 嵌進另一個 coding agent（Codex）的桌面殼層執行；與同日 pi-agent-desktop 同屬「免終端機跑 Claude Code」趨勢，宿主殼層不同；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（2,797★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/BytePioneer-AI/codex-host)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### abcwyc/pi-agent-desktop：免終端機、免環境設定的跨平台 Claude Code 桌面殼層（2026-10-10）

- **主線：** —
- **核心模式：** Pi——跨平台 AI coding agent 桌面應用，把 Claude Code 體驗搬進桌面：不必設定環境、不必下終端機指令，下載即可開始寫程式；GitHub Search 500 星。
- **與既有模式的關係：** 與同日 BytePioneer-AI/codex-host 同屬「免終端機跑 Claude Code」取向，本則自成獨立桌面 app（非寄居其他 agent 的殼層），與既有「介面元件複用」做法（Brainless、statuslin.es 等終端機美學外掛）不同之處在於整個換掉終端機，改用圖形化桌面應用；非大型 codebase 特有痛點，主線填 —。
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
- **與既有模式的關係：** 與「Agent 活動可視化」既有代表技巧（claude-office 等「把 agent 活動搬出終端機」取向）同屬一類，本則把可視化管道換成直接疊加桌面螢幕的繪圖層；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 社群同時提出安全疑慮——若 agent 能疊加繪圖，是否也能疊加方框遮住「拒絕」按鈕、竄改「核准」文字以誘導誤按權限彈窗；HN 留言未見開發者回應或修補說明。
- **來源：** Hacker News；[GitHub](https://github.com/franzenzenhofer/big-arrow-on-the-screen)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，安全疑慮尚無解方）

#### GuangminJu/mellos-mapping：由下而上開發用的即時分層依賴地圖，先畫藍圖再隨建置點亮節點（2026-10-07）

- **主線：** —
- **核心模式：** MCP server＋終端機面板，為 Claude Code、Codex CLI 與任何 MCP client 提供即時分層依賴地圖；設計先以「鬼影」畫出完整架構，節點隨實際建置與驗證通過才點亮；GitHub Search 100 星。
- **與既有模式的關係：** 本表既有類別未涵蓋「開發進度對照架構圖」這個切面，與現有類別重疊不足半數，暫不併入既有列；目前僅此一個實作，留待第二個同形式實作出現再判斷是否另立類別（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（100★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/GuangminJu/mellos-mapping)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### ClaudeTerm：圍繞 Claude Code hooks 與 statusLine 打造的 Windows 終端機（2026-10-06）

- **主線：** —
- **核心模式：** Windows 終端機，圍繞 Claude Code 的 hooks 與 statusLine 打造圖片面板、context／額度／subagent 狀態列，並支援分頁 session 續接。
- **與既有模式的關係：** 補上「介面元件複用」一個「Windows 原生終端機整合」取向——既有做法多是跨平台前端元件或 TUI，本則專注 Windows、直接消化 hooks／statusLine 輸出；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Reddit r/ClaudeCode 貼文，互動數未見報導，僅憑作者自述功能清單，未經第三方驗證。
- **來源：** Reddit / r/ClaudeCode；[原文](https://www.reddit.com/r/ClaudeCode/comments/1wz6fvl/claudeterm_a_windows_terminal_built_around_claude/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### techjarves/Mobile-Harness：免 root 的 Android 版 Claude Code 行動端 IDE（2026-10-04）

- **主線：** —
- **核心模式：** 在 Android 上跑 Claude Code 的行動端 IDE，免 root 即可聊天下指令、執行 Linux 指令、改檔、看 diff 並預覽 web app；GitHub Search 506 星。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（ccgram、Android Remote Control MCP、Shellular、Orchestrator、CLI-WeChat-Bridge）一個「原生 Android IDE」取向——既有做法多把手機當遠端控制介面橋接回主機，本則讓 Claude Code 直接在手機上執行；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（506★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/techjarves/Mobile-Harness)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### spaceamoeba-t/tapq：用語音與 Claude Code、Codex 等 agent 互動的多模態語音代理（2026-10-04）

- **主線：** —
- **核心模式：** 多模態語音代理，讓使用者以語音與 Claude Code、Codex 等 coding agent 互動——用語音回答 agent 的提示、下達指令、詢問 agent 剛才做了什麼，或只需點頭確認；GitHub Search 503 星。
- **與既有模式的關係：** 本表既有類別多在文字或視覺介面上做文章（「介面元件複用」封裝終端機美學、「行動裝置遠端控制」橋接手機傳輸層），本則把互動模態換成語音，與既有類別重疊不足半數，暫不併入既有列；目前僅此一個實作，留待第二個同形式實作出現再判斷是否另立類別（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（503★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/spaceamoeba-t/tapq)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### UNLINEARITY/CLI-WeChat-Bridge：把 Codex、Claude Code 等 CLI agent 原生接進微信／企業微信機器人（2026-10-02）

- **主線：** —
- **核心模式：** 將 Codex、Claude Code、OpenCode、Pi Agent 等 CLI 工具原生整合進微信／企業微信機器人，支援本機終端與微信雙向對話、檔案互傳、多 CLI 切換、表情綁定指令與雙向 `/resume` 對話恢復；GitHub Search 522 星。
- **與既有模式的關係：** 補上「行動裝置遠端控制」既有代表技巧（ccgram、Android Remote Control MCP、Shellular、Orchestrator）一個「微信傳輸層」取向——既有做法各自選了不同傳輸層，本則把既有 session 橋接到微信生態；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（522★），無 forks／issues／近期 commit 佐證可查，未另行查證；星數自 09-17 起緩步成長（500→522，約 16 天 +22 星），非短時間暴衝。
- **來源：** GitHub Search；[GitHub](https://github.com/UNLINEARITY/CLI-WeChat-Bridge)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### AgentSystemLabs/agent-office：卡通風 3D 虛擬辦公室，團隊可雇用 Claude Code 員工並追蹤 GitHub issue／PR（2026-10-02）

- **主線：** 並行規模
- **核心模式：** 卡通風格 3D 虛擬辦公室，團隊在其中「雇用」Claude Code 擔任座位上的員工、共享即時終端機、語音對話，並追蹤 GitHub issues 與 PR；GitHub Search 506 星。
- **與既有模式的關係：** 與「Agent 活動可視化」既有代表技巧 claude-office（像素風辦公室模擬）同屬「把 agent 活動搬出終端機」取向，本則走 3D 卡通風格並加入多人共享終端與語音，對應真實團隊多 worker 協作場景；多 agent 共事時的進度可視化是並行規模下的直接痛點，主線填並行規模。
- **可信度註記：** 僅有 GitHub Search 星數（506★），無 forks／issues／近期 commit 佐證可查，未另行查證；本庫星數追蹤今日（2026-10-02）首次收錄此 repo。
- **來源：** GitHub Search；[GitHub](https://github.com/AgentSystemLabs/agent-office)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Louis-CFM/coucou：macOS 瀏海／Windows 螢幕頂端常駐的 Claude Code session 狀態小工具（2026-10-01）

- **主線：** —
- **核心模式：** 常駐 macOS 瀏海或 Windows 螢幕頂端的輕量小工具，持續顯示 Claude Code session 執行狀態，不必切回終端機確認進度；GitHub Search 2,268 星。
- **與既有模式的關係：** 與「Agent 活動可視化」既有代表技巧 claude-office（像素風辦公室模擬）同屬「把 session 狀態搬出終端機」取向，但 coucou 走極簡狀態列而非空間模擬，機制差異較大，暫不併入既有列，留待第二個同形式實作出現再判斷（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（2,268★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Louis-CFM/coucou)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### 2026-09（總結；claude-office 09-27、Orchestrator、dsh-TUI、better-agent-terminal 09-10 四則留在下方，其餘原始條目已移出）
- 輸出風格與狀態列外掛皆僅 GitHub Search 星數佐證、無採用回饋：09-30 attention-span（ADHD 友善 output-style，1,149 星）；09-29 fluent-korean（韓文 output-style，1,349 星）、coralline（仿 Powerlevel10k 狀態列，貼提示詞由 AI 訪談後自動安裝，542 星）
- 09-25 Whiteboard（YC W26，Show HN，HN 358 分、2 個來源同日報導）：人類與 agent 共用畫布討論架構，整合 Claude Code、Codex 等 CLI agent 並附 SDK；原型由 HTML artifact 改建在 CodeOSS 上；repo 可查，無獨立採用回饋
- 09-07 rabbithole：MCP 驅動的無限畫布學習工具，選取文字提問後以文件形式延伸分支，310 星；與 coding workflow 的關聯僅在支援 Claude Code 作後端
- 原始條目見 [[topics/community-tech-patterns-archive#2026-09]]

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

### 2026-08

#### Show HN：statuslin.es——社群策展的 Claude Code status line 樣式展示網站，每則附真實 sandbox 容器截圖（2026-08-17）

- **主線：** —
- **核心模式：** 開發者釋出 statuslin.es，蒐集社群提交、經人工審核的 Claude Code status line 樣式展示，每則皆附上真實 sandbox 容器截圖以佐證樣式實際運作效果（而非僅程式碼片段）
- **與既有模式的關係：** 為 Claude Code 客製化／UI 展示補上策展型社群索引，性質類似「介面元件複用」類別的 Brainless，聚焦 status line 這個更細分面向，以「真實截圖佐證」為收錄依據；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **來源：** 「Show HN: A community library for Claude Code status lines」— Hacker News（score 12）＋跨 2 來源；[statuslin.es](https://statuslin.es)
- **成熟度：** ⏳ 新興（今日首見，尚待觀察後續提交量與社群採用度）

### 2026-07

- **本月 6 則都是單一專案展示，沒有採用數據。** Brainless（07-15，HN 124）是 shadcn 元件庫，模仿 Claude Code、Codex、Grok 的介面外觀，`bunx shadcn add brainless/pricing` 一行安裝。
- 開源手寫畫布（07-17，r/ClaudeAI 週熱門）讓 Claude 的回應顯示在手寫筆記旁，與 [[topics/community-tech-discussions]] 07-15 記的是同一專案。
- Shellular（07-08，HN 32）從手機遠端操作本機 Claude Code 與 Codex，與 ccgram（Telegram，06-28）、Android Remote Control MCP 同屬「手機當 agent 控制介面」，是第三個獨立實作。
- Agenta（07-28，r/LocalLLaMA）是開源 Cowork 替代品，可接自架模型與任意 harness。
- Devthropology（07-10，HN 34）把 GitHub PR 的貢獻者互動與程式碼健康度視覺化；AI 思考表徵編輯器（07-10，HN 31）受 Anthropic 論文啟發，可檢視並編輯開源模型作答前的內部表徵。
- 原始條目見 [[topics/community-tech-patterns-archive#2026-07]]
