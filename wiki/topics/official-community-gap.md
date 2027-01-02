---
page: "topics/official-community-gap"
kind: "topic"
status: "ongoing"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-26"
last_news_update: "2026-12-15"
status_main: "ongoing"
matrix_role: "追蹤頁"
days_since_news: 16
parent: null
children: "['topics/official-community-gap-archive']"
page_role: "hub"
days_since_news_subtree: 16
inbound_links: 48
attribution_count: 21
attribution_last: "2026-12-15"
top_source: "github-issues"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 官方功能 vs 社群痛點缺口分析

**狀態：** ongoing
**領域：** 🛠️ 工具/功能
**對照角色：** 追蹤頁
**開始日期：** 2026-05-17
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-15

> **官方補了沒更新**（2026-12-15）
> - **它說做完了，但品質夠不夠**：v2.1.347 新增 `/eval-builder`（beta），可測試 REVIEW.md 調整後 `/code-review` 準確度；仍是自評，非多模型對抗審查的公開對照數據。

## 摘要

**18 個痛點裡，6 個官方已有正式功能可直接用、7 個補了一半、5 個目前沒有任何對應**（2026-12-26 對過官方 CHANGELOG，到 v2.1.358）。還沒補的五個：Cowork 移除本機資料夾、CLAUDE.md 寫了它不聽、用久了技能退化、一個地方操作好幾家 agent、Linear 工單觸發雲端 agent。

本頁只答一件事：社群喊的痛，官方補了哪幾個、哪幾個還沒補、為什麼沒補，沒補的你現在有什麼選項。**要裝哪個社群工具，答案不在本頁**——看 [[topics/community-tech-tools]]「我卡在這裡」；官方積木各自怎麼用、怎麼疊看 [[topics/anthropic-agent-stack]]；學術文獻主張與 Claude Code 現況的落差是另一個視角，見 [[topics/community-multi-agent#缺口追蹤：文獻主張 × Claude Code 現況]]。

最近新增的一列（2026-10-01）：Cowork 專案無法移除已加入的本機資料夾（issue #40043）——目前僅能新增，無移除機制，官方仍無對應。

---

## 官方補了沒

> ✅ 官方有正式功能、能直接用｜🧪 官方有東西但受限（測試中、須申請、只給企業端）｜❌ 官方目前無對應
> 「核對日」＝這一列最後一次對過官方文件或 CHANGELOG 的日期；`—` 代表還沒對過，要拿它做決定時建議自己再查一次官方文件。
> 每個 issue 現在多少人在吵、官方回了什麼，見 [[entities/claude-code]]。
> 本表最近一次對官方 CHANGELOG 是 2027-01-02（仍到 v2.1.358，期間官方未發新版）：2.1.354～358 沒有讓任何一列換狀態。

%% 每週掃描紀錄（維運備忘，不上讀者正文；最新在上）

**2027-01-02 掃描**：官方 CHANGELOG 仍停在 **v2.1.358**（`cat ../claude-code/CHANGELOG.md`；npm dist-tags 同日查證 latest＝2.1.358，期間未發新版），故無新版本可讓任何一列換狀態。表上四個 issue 號以 REST 實查，狀態與上輪一致：#12925 open、#24316 closed/completed（2026-08-17，早已知）、#28300 open、#40043 open。**18 列核對日皆為 2026-12-26（距今 7 天），無一逾 30 天**，故本輪未逐列重對官方文件站，逐列核對日維持 12-26；本輪實際重查的是 CHANGELOG 與四個 issue 狀態。另：功能記者本輪 5c 查實 #28300 可經 Remote Control 跨機器傳訊（官方 cross-session-messaging 文件），已在該列補「後續」。

**2026-12-26 掃描**：官方 CHANGELOG 已掃到 **v2.1.358**（`cat ../claude-code/CHANGELOG.md`，第二個 source 的 sparse clone），新版本（2.1.354～358）**沒有補上任何一列的缺口**：2.1.354 是 Opus 5.6／Sonnet 5.6 上線並接手多數方案與供應商的預設（Enterprise 初始關閉、由管理員開啟，預設暫留 Opus 5.5；effort 於 5.6 改由 medium 起算，5.5 存的設定不沿用），2.1.355～357 是修錯與穩定性，2.1.358 是 Windows auto mode 改為檢查 Git Bash 中未寫明目標的 `rm`（如 `cd out && rm -rf *`）而非直接詢問或拒絕——四項都落在本表各列的痛點之外。**本輪只對 CHANGELOG 增量與 `gh api` 的 issue 狀態，18 列的官方文件頁未逐頁重讀**（上輪 12-19 才逐列對過，核對日未逾 30 天）。

**2026-12-19 掃描**：官方 CHANGELOG 已掃到 **v2.1.353**，新版本（2.1.347～353）**沒有補上任何一列的缺口**——逐列關鍵詞比對後無任何列由 ❌ 轉 🧪 或由 🧪 轉 ✅。兩列的「官方給的是什麼」有細節增補（見表下）：**「新開一個 session 它就忘光」**那一列，v2.1.348 起自動記憶的 `MEMORY.md` **不再以「必須逐字遵守的指令」呈現給 Claude**，官方要你把嚴格規則放回 `CLAUDE.md`——這反而讓**「CLAUDE.md 寫了它不聽」**那一列更吃重，而該列仍是 ❌（沒有強制生效機制）；**「額度快用完、錢花到哪」**那一列，v2.1.353 修掉 OpenTelemetry `api_request` 事件的 `cost_usd` 把同一次請求的前幾次重試算進去的問題，每次嘗試現在各有自己的事件，要加總才是總額。issue 狀態複查（`gh api` REST）：[#40043](https://github.com/anthropics/claude-code/issues/40043)（Cowork 移除資料夾）仍 open、34 則留言；[#28300](https://github.com/anthropics/claude-code/issues/28300)（共享頻道式 A2A）仍 open、62 則留言；[#6235](https://github.com/anthropics/claude-code/issues/6235)（AGENTS.md）仍為 2026-08-17 completed 關閉。**核對日逾 30 天的列：0 列**。

**2026-12-12 掃描**：官方 CHANGELOG 已掃到 **v2.1.346**，新版本（2.1.338～346）補上一列的一半——**「額度快用完、錢花到哪」那一列**：v2.1.345 把「每次請求的金額」送進 OpenTelemetry，本頁原寫「沒有逐次請求的金額」已失效（改寫見該列；仍非 `/usage` 內可見，故維持 🧪）。其餘各列逐列關鍵詞比對後未被補上：2.1.345 新增的自動換模型（安全護欄判定為密碼分析時 Fable 5.2→5.1、Opus 5.5→Opus 5）是官方端強制切換、不是「自己決定哪段用哪個模型」那一列要的使用者路由；`/workflows` 恢復失敗工作流程、`sandbox.allowNewRepositories`、auto mode 檢查 hook 會跑的腳本等，都落在已判 ✅ 的列上。issue 狀態沿用 2026-11-28 的 `gh api` 實查（未逾 30 天，本輪未逐列重查）。

**2026-12-05 掃描**：官方 CHANGELOG 已掃到 **v2.1.337**，新版本（2.1.333～337）**沒有補上任何一列的缺口**——逐列關鍵詞比對後，新增項全落在外（`/plugin install <git 位址>`、mods 的 pane／process／picture card、`Interrupt` hook、`/claude-api harness-audit`、`/access` 查驗證計畫、Enterprise Admin Console 的 hooks 與 status line、`claude mcp add --web`、雲端 session 讀 repo 內 `.claude/skills`）。與既有列最接近的兩項也不構成補上：auto mode 改為「review more Bash and PowerShell commands」只是加強已判 ✅ 的破壞性指令那一列，`claude mcp add --web` 是新增連接器的途徑、不是「一個地方操作好幾家 agent」。issue 狀態沿用上輪 2026-11-28 的 `gh api` 實查（未逾 30 天，本輪未逐列重查）。

%%

| 你痛的是什麼 | 官方補了沒 | 官方給的是什麼 | 還缺什麼、你現在能怎麼辦 | 核對日 |
|---|---|---|---|---|
| Cowork 專案想移除已加入的本機資料夾 | ❌ | 無——Cowork 專案目前只能新增本機資料夾，截至 2026-10-01 官方文件未見移除機制 | 社群提出刪除／重新整理需求待補；issue [#40043](https://github.com/anthropics/claude-code/issues/40043) 累積 34 則留言、111 個讚（11-28 快照，仍 open） | 2026-12-26 |
| CLAUDE.md 寫了它不聽 | ❌ | 沒有強制生效的機制，只有一支健檢：`/doctor prompt-audit`（v2.1.283）掃 CLAUDE.md／skills／agents／commands，先列失效路徑、失效指令與互相牴觸的指示檔 | 官方給的是「找出哪裡寫壞了」，不是「保證它會照做」；為什麼一直沒補見下一節 | 2026-12-26 |
| 用 AI 寫久了技能退化、技術債變快 | ❌ | 無——截至 2026-09-19 官方文件未見，官方公開說法的方向與此相反 | 你能做的是自己量，見下一節 | 2026-12-26 |
| 想在一個地方操作好幾家 agent | ❌ | 無——官方只管 Claude Code 自己的 session，截至 2026-09-19 官方文件未見 | 只有社群工具，08-24 起一個月冒出 10 款 ⟨G-11⟩ | 2026-12-26 |
| 把 Linear 工單指派給 Claude Code 就觸發雲端 agent | ❌ | 無——僅 GitHub Issues 可指派觸發雲端工作流；截至 2026-09-24 官方文件未見 Linear 對應支援，issue 見 [[entities/claude-code]] | 社群自接官方 Linear MCP＋本地 Lanes MCP 橋接 issue-to-code；官方尚未排入路線圖，issue #12925 累積 156 讚（11-28 快照，仍 open） | 2026-12-26 |
| 新開一個 session 它就忘光 | 🧪 | Claude Code 的 auto memory（依你的更正與偏好自己寫筆記，`/memory` 管理，子代理也各有一份） | 跨工具、跨模型、團隊共享仍要靠社群工具；要自己接外部記憶層，四個 session／compact hook 都能用 ⟨G-05⟩ | 2026-12-26 |
| 額度快用完、錢花到哪看不看得到 | 🧪 | `/usage` 的分項百分比與每 loop token、狀態列 `rate_limits`、VS Code 警示橫幅；**v2.1.345 起 OpenTelemetry 送出每次請求的金額** | 逐次請求金額現在拿得到，但只在 OpenTelemetry 那條路上——要自建遙測管線才看得到，`/usage` 與狀態列仍只有本機估算、不含其他裝置與 claude.ai；告警門檻仍不能自訂 ⟨G-07⟩ | 2026-12-26 |
| 想自己決定哪段用哪個模型、不被鎖住 | 🧪 | `opusplan`＋`CLAUDE_CODE_SUBAGENT_MODEL`、`CLAUDE_CODE_SUBAGENT_EFFORT`（v2.1.316）；企業端另有 org default model | 三者皆是**固定指定**，動態選模型的路由官方文件未見；細節見下方 ⟨G-13⟩ | 2026-12-26 |
| 一堆 agent 在跑，看不到誰卡住 | 🧪 | Agent view（研究預覽）每個 session 一列，標出它在跑、在等你、還是做完了；提示列會顯示還有幾個 agent 在等你；`--forward-subagent-text` 可帶出子代理文字 | 看得到單一 session 的狀態，看不到誰在等誰這種依賴關係的全圖 ⟨G-09⟩ | 2026-12-26 |
| Agent 之間直接傳訊 | 🧪 | 跨 session 訊息 `ListAgents`＋`SendMessage`（v2.1.224 起，原生 Windows v2.1.234），可達他機與雲端 | 點對點已跨機器；共享頻道式 A2A（issue #28300 仍開著）與自動依賴排序沒有 ⟨G-10⟩ | 2026-12-26 |
| 它說做完了，但品質夠不夠 | 🧪 | `/goal` 判完成條件（一般功能）、`/code-review`（v2.1.218 起背景執行）；Outcomes 規格驗證屬 Managed Agents，仍是 beta、要帶 beta header | 答的是「做完沒」不是「寫得好不好」；社群的多模型對抗審查無公開對照數據 ⟨G-06⟩ | 2026-12-26 |
| 手機或瀏覽器用得到嗎 | 🧪 | 用得到但不完整：Artifacts 可把成果輸出成網頁分享；Cowork 網頁／行動版自 2026-07-07 起逐步開放（beta，先給 Max 用戶），任務在雲端續跑 | 官方明說桌面版才是完整體驗——只有桌面能讓它用你本機的檔案與瀏覽器 | 2026-12-26 |
| 把多 agent 工作流寫成能重跑的腳本 | ✅ | Dynamic workflows 全部付費方案可用（Pro 要在 `/config` 打開），最多 1,000 平行子代理；Claude Code Projects 2026-11 改版為對話式自動指派任務（beta） | Projects 還是 public beta、只給 Pro 與 Max；本庫因 UltraCode 1.7M token 事件在 [[feature-radar]] 標為暫不推薦，官方未就此發過說明 ⟨G-02⟩ | 2026-12-26 |
| 別家 agent 的 AGENTS.md，它讀不讀 | ✅ | v2.1.277（2026-09-18）起原生讀 `AGENTS.md`；v2.1.281 起 Bedrock／Vertex／Foundry／LLM gateway／關閉遙測的 session 也讀得到 | 只剩預設順序這一項：有 `CLAUDE.md` 時預設只讀 `CLAUDE.md`，要兩者並讀在 `/config` 設 `claude-md-and-agents-md` ⟨G-08⟩ | 2026-12-26 |
| 它需要你輸入時會不會叫你 | ✅ | 接上 Remote Control 可推手機通知、桌面閒置通知、`Notification` hook、`waitingFor` 可見性 | 社群補的是終端機標籤變色、實體燈號這類形式 ⟨G-03⟩ | 2026-12-26 |
| 把活分給 subagent、編排它們 | ✅ | Managed Agents（beta，須帶 beta header）、`/fork`／`/subtask`、subagent forking 預設開啟（v2.1.232） | 隊友可指名 `.claude/agents/` 的定義（#24316 已於 08-17 出貨），但 `skills`／`mcpServers` 不套用 ⟨G-01⟩ | 2026-12-26 |
| 它會不會跑出破壞性指令 | ✅ | auto mode 封鎖破壞性 git（v2.1.183）、Sandboxing、`hard_deny`、worktree 隔離（v2.1.222）、擋跨目錄寫入（v2.1.314）、skill 內嵌 shell 可攔（2.1.332） | git 層與寫入路徑已補；更廣的資源限制仍靠社群沙盒 ⟨G-04⟩ | 2026-12-26 |
| Slack 裡要一個 AI 隊友 | ✅ | [[entities/claude-tag\|Claude Tag]]（2026-06-24，Slack 原生） | 這一列的社群前驅稀薄、官方主導色彩強，放在這裡只供對照 | 2026-12-26 |

- **「錢花到哪」那一列的細節（2026-12-12 查官方 CHANGELOG）**：v2.1.345 把每次請求的金額與 context window 大小送進 OpenTelemetry trace span；v2.1.346 另把 VS Code 用量橫幅的警示門檻改成與 claude.ai 一致。
- **v2.1.353 修正金額算法（2026-12-19 查）**：OpenTelemetry `api_request` 事件的 `cost_usd` 不再把同一次請求的前幾次重試算進去，每次嘗試各有自己的事件，要加總才是總額。
- **「新開一個 session 它就忘光」那一列的細節（2026-12-19 查）**：v2.1.348 起自動記憶的 `MEMORY.md` 不再以「必須逐字遵守的指令」呈現給 Claude，嚴格規則要放回 `CLAUDE.md`——而「CLAUDE.md 寫了它不聽」那一列仍是 ❌。

---

## 目前結論

**官方為什麼還沒補**

上面三個 ❌ 裡有兩個、加上「花費估不準」這一面，原因不是「還沒排到」，而是官方的動機本身指向別的方向。但它們說的是**到目前為止**的理由，不是預言——AGENTS.md 曾經也在這一節裡，2026-09-18 官方補了。

**花費為什麼還是估不準**：六個以上的成本監測工具（CostHawk、Usage4Claude、tare、Frugal Tokens、TokenEater 等）反映的焦慮是真的。官方現在給得出歸因——`/usage` 能拆到哪個 skill、哪個子代理、哪個 MCP server 吃掉幾成，但給不出「這一次請求花了多少錢」，而且那些數字是這台機器的本機估算，不含你其他裝置與 claude.ai。官方的產品方向（讓 agent 自主執行更久）在結構上讓花費更難預估，6/15 信用池改制又加了一層。這不是技術做不到，是商業模式：用量變多對 Anthropic 有利。

**CLAUDE.md 寫了它不聽**：Writ（語意規則注入）、Caliber（跨工具設定統一）、Patina（腐化偵測）問的是同一件事——怎麼讓 AI 的行為邊界持久、可維護。官方對複雜 CLAUDE.md 幾乎沒有文件指引，`/doctor`（v2.1.206，2026-07-10）只會建議你把已提交的 CLAUDE.md 寫短，沒有碰到「規則被當成參考脈絡而遭略過」這個核心。

**用 AI 寫久了的副作用**：recap（技能退化）、modularity plugin（技術債加速）、AI 命名一致性（命名漂移）指的是長期隱憂。官方公開敘事（Cat Wu 的「AI 主動性」、Boris Cherny 的「數千子代理深度工作」）方向相反，承認這件事會削弱它自己的說法。

剩下那個 ❌（想在一個地方操作好幾家 agent）不在這一節——它太新，官方連表態都還沒有，沒有可寫的理由。

**你的選項**：這三件目前都得自己來——花費自己量（企業端的做法見 [[topics/enterprise-cost-management]]）、規則寫短並搭社群的注入工具、副作用靠自己定期回頭讀 agent 寫出來的東西。

---

**缺口細節**

> 下面提到的社群工具是當時的代表案例，不是現在的推薦；要裝哪個一律看 [[topics/community-tech-tools]]「我卡在這裡」。

- ⟨G-01⟩ 把活分給 subagent、編排它們：2026-07-17 官方把「背景多開新 session」（`/fork`）與「同 session 委派子任務」（`/subtask`）拆成兩個指令；v2.1.232（08-13）讓 `subagent_type: "fork"` 預設繼承完整對話與 prompt cache。
  - 子項缺口已補：issue #24316（自訂 `.claude/agents/` 定義無法當隊友）官方 2026-08-17 關閉，答「spawning a teammate 時可指名 `.claude/agents/` 的定義，隊友照該定義的 `tools` 白名單與 `model`」。
  - 同一則官方留言明說 `skills` 與 `mcpServers` frontmatter 不套用到隊友。代表社群工具：Claude Squad、Harness（multi-worktree）；Boris Cherny 2026-05-13 揭露內部「數千子代理夜間跑批」工作流。
- ⟨G-02⟩ 把多 agent 工作流寫成能重跑的腳本：官方文件現在寫 Dynamic workflows「所有付費方案、Anthropic API、Bedrock、Google Cloud Agent Platform 與 Microsoft Foundry 皆可用」，Pro 要自己在 `/config` 的 Dynamic workflows 那一列打開——已不再標研究預覽。
  - **2026-11-14 改版**：Projects 從「資料夾」變成「對話」——描述目標後 Claude 自動拆解任務、指派執行、平行協調多條工作線、檢視產出後組裝成果，可從手機插話，人離開電腦後仍繼續跑；beta（[官方介紹](https://claude.com/resources/articles/projects-redesigned)）。
  - 同一份文件寫：某個 agent 撞到你的 claude.ai 用量上限時，那一次執行會暫停而不是讓該 agent 失敗。
  - Claude Code Projects（public beta）讓一個對話協調多個平行雲端 session，原只給 Pro 與 Max；Help Center release notes 2026-11-30 載明新版 Projects 開放 Team 與 Enterprise 方案 beta（官方摘要未註明是否即此產品）。
  - 手機遠端操控那條線已經收掉：issue #28322（`/rc` 不被辨識）官方 2026-08-19 關閉，答 v2.1.76 修好「Unknown skill」、v2.1.206 讓 `/remote-control` 一律解析得到。
  - issue #29006（Desktop 遠端控制 Claude Code session）2026-08-17 關閉，答遠端控制已可用，在「設定 > Claude Code > 預設啟用遠端控制」打開。
  - 代表社群工具：Gorchestra、TBD（agent-channels）、Superset。UltraCode 1.7M token 退款爭議官方沒有專文，這一輪查不到它現在算不算解決。
- ⟨G-03⟩ 它需要你輸入時會不會叫你：官方現在有四種——接上 Remote Control 後長任務結束或需要你決定時推手機通知（2026 第 16 週公告）、桌面閒置通知、`Notification` hook、`waitingFor` 可見性（v2.1.162）。社群工具補的是形式面：claude-needs-input（終端機標籤變色）、氛圍狀態燈（實體 LED）。
- ⟨G-04⟩ 破壞性指令防護：官方對 git 層級防護已完整覆蓋且評價高（🔥🔥🔥 ✅ 推薦）；社群沙盒工具仍在更廣泛的資源限制場景（非僅 git）補位。
- ⟨G-05⟩ 新開一個 session 它就忘光：Claude Code 自己的官方記憶是 **auto memory**——依你的更正與偏好自己寫筆記，`/memory` 管理，子代理也各自維護一份，且跨 git worktree 共享。
  - Dreaming 是 Managed Agents（API 產品）那邊的功能，在 beta 之內還是更受限的研究預覽、須另外申請。
  - 要自己接外部記憶層：`PreCompact`／`PostCompact`（v2.1.76 起）／`SessionStart`／`SessionEnd` 四個 hook 官方確認都有，`SessionStart` 可回傳 `additionalContext` 把記憶注回來。
  - issue #14227（session 間持久記憶）官方 2026-05-25 以 not planned 關閉，見 [[entities/claude-code]]。
- ⟨G-05b⟩ 社群那邊沒有變少：ltm、VIR、CoreMem、OKF、OzBrain、ambient-context、mindmuxai/brain.md、deja-vu、hippo-memory、mirabase 各走不同路——OKF 跨工具跨模型，OzBrain 鎖團隊共享，ambient-context 走被動螢幕記錄，brain.md 走顯式寫入（後兩者 10-01 新收錄）。
  - 它們解的不是 auto memory 解的那一題，所以 auto memory 上線後數量沒有下降。
- ⟨G-06⟩ 它說做完了，但品質夠不夠：官方的 Outcomes 規格驗證現在標 Beta，跟 Managed Agents 共用同一個 beta header；`/goal` 文件沒有預覽或 beta 標示，但它的 check-ins 要 v2.1.234 以上。`/code-review` 自 v2.1.218 起改在背景以子代理執行。
  - 這幾個答的是「任務條件成不成立」，不是「這段程式碼寫得好不好」。社群的 adamsreview、Mira、Read-Only Reviewer Agent 補的是後者，但「多模型對抗審查抓到更多真 bug」的說法雙方都沒有公開對照數據。
  - **12-15 補**：v2.1.347 新增 `/eval-builder`（beta，限付費方案），可用過去 PR 測試 REVIEW.md 調整後 `/code-review` 準確度有沒有提升；仍是自評，非多模型對抗審查的公開對照數據。
- ⟨G-07⟩ 額度快用完、錢花到哪看不看得到：官方 `/usage` 現在會拆到 skills、子代理、外掛與個別 MCP server 各佔幾成，標出佔比 ≥10% 的行為旗標，也給每個 loop 的 token 數；狀態列可讀 `rate_limits.five_hour.used_percentage` 與 `seven_day` 自己做顯示。
  - VS Code 另有額度警示橫幅，門檻 70%；企業端有 Spend Controls（2026-07-04 宣布，控管粒度未公開，見 [[topics/enterprise-cost-management]]）。
  - 官方自己註明：這些數字是從這台機器的本機 session 紀錄算出來的近似值，不含你其他裝置或 claude.ai 的用量。
  - 還缺的比原先寫的窄：沒有逐次請求的金額，也沒有主動推到手機或桌面的額度告警、門檻似乎不能自訂（官方文件未見此設定，不是官方明說沒有）。代表社群工具：LimitBar、CCLimitPing。
- ⟨G-08⟩ 別家 agent 的 AGENTS.md，它讀不讀：**已補**。Claude Code v2.1.277（2026-09-18）起可直接把 `AGENTS.md` 當專案指示讀，官方文件寫「works without adding a `CLAUDE.md`, an import, or a setting」。
  - 三個邊界：有 `CLAUDE.md` 或 `CLAUDE.local.md` 時預設只讀 `CLAUDE.md`；要兩者並讀，把 `/config` 的「Project instructions」設成 `claude-md-and-agents-md`。
  - **Bedrock／Vertex／Foundry 與關掉遙測的 session 已經讀得到（v2.1.281）**：官方 CHANGELOG 該版寫 AGENTS.md 支援擴及這四類環境，不再需要 `@AGENTS.md` import 繞路（2026-09-26 查證）。
  - issue #6235 官方已於 2026-08-17 關閉，當時給的是 import／symlink 做法，原生支援是一個月後的事。
  - **09-22 補（HN 327 分）**：關掉 telemetry 讀不到的成因是載入器卡在一道遠端 feature flag 後，且不會有任何警告訊息；官方 issue #95690 已追蹤並標記修復，修復版本號尚未見於官方 changelog。
  - 社群另回報 `.agents/skills` 資料夾不在原生支援範圍內（HN 討論，2026-09-19；官方文件未提）。
- ⟨G-09⟩ 多平行 agent 即時可觀測性／協調地圖：官方 Agent View 為**列表式** session 管理，非跨 agent 即時狀態流的 live map；當數十至上千平行 agent 併跑時「誰卡住、誰在等、彼此依賴」缺乏即時可觀測面，社群自建地圖式檢視器補位，官方無對應方向。2026-07-15 v2.1.211 新增 `--forward-subagent-text` 旗標與 `CLAUDE_CODE_FORWARD_SUBAGENT_TEXT` 環境變數，讓 `stream-json` 輸出包含 subagent 文字與思考內容，為社群建構觀測工具提供官方資料來源；2026-07-17 v2.1.212 將 `/fork` 改為建立獨立背景 session（`claude agents` 自成一列），原同 session 子 agent 行為更名 `/subtask`，使多開背景任務與同 session 委派的列表可見度更清楚拆分，但本身仍非官方 live map 產品，狀態未變。
- ⟨G-10⟩ Agent 間直接通訊協定：與上一列「即時可觀測性／協調地圖」的區別：協調地圖是**被動觀測**（讀 transcript/log，agent 本身不互相收送訊息）；本列是**主動通訊**（agent 間或跨機器交換訊息以協調依賴順序），先前只能靠檔案系統或外部工具中繼。
  - 2026-08-09 官方文件確認跨 session 訊息功能，對應 issue #24798（[[entities/claude-code]] 已知問題轉 ✅ 已修復 v2.1.224）；留言持續累積（60→75→78），核心訴求其實是「依相依性排序高階流程步驟」的工作流編排。
  - 2026-09-19 查證：**跨機器已涵蓋**——同機走本機 socket（Windows 為 named pipe），他機與雲端 session 經 Remote Control 由 Anthropic 伺服器轉送，v2.1.225 起可主動發起。
  - 仍未涵蓋：issue #28300 要的 MCP 為底共享頻道／工作區（A2A 協定），文件只給純文字點對點訊息；自動依賴排序也沒有（`ListAgents`／`SendMessage` 僅是原語），故狀態維持 🧪 部分產品化。
  - 11-28 社群佐證：Fleetlayer（多帳號跨機器 agent 可見與傳訊，詳見 [[topics/community-multi-agent]]）顯示「跨機器已涵蓋」的前提其實是同一帳號——開多個 Claude 訂閱帳號時 `ListAgents`／`SendMessage` 原語仍互相看不到；4 個來源報導，尚無第三方覆核。
  - 2026-08-24 issue #86069（Windows/MSIX 1.28929.0）：訊息送進目標 session 輸入框卻不會自動送出、該 session 無回應；文件載明原生 Windows 自 v2.1.234 起支援，但未載明桌面 MSIX 版是否適用，見 [[entities/claude-code]] 已知問題。
- ⟨G-11⟩ 跨 harness 統一操作層：缺執行期統一操作面，非設定檔互通（⟨G-08⟩）。08-24 起密集湧現，官方僅涵蓋 CC 自身 session。09-10 再添 avibe、ccteam；09-12 再添 orca（ADE，7 天 +4,966★，日增最快），官方狀態不變，見 [[topics/community-tech-tools]]「多 agent 協調混亂」。
  - 10-03 再添 Offrun：跨廠商 agent 統一面板＋額度顯示，HN 22 分，官方狀態不變。

- ⟨G-12⟩ Agent 跟 agent 做生意、吵架怎麼判：目前只有 internet-court-skill 一個社群方案在談這件事（自然語言協議＋ERC-7710 委任權限＋x402 支付＋履約爭議仲裁），證據還撐不起單獨成一列，工具本身見 [[topics/community-tech-tools]]。
- ⟨G-13⟩ 想自己決定哪段用哪個模型、不被鎖住：個人端官方有 `opusplan`（規劃用 Opus、執行換 Sonnet）；另有 `CLAUDE_CODE_SUBAGENT_MODEL` 統一指定 subagent／teammate／workflow agent 的預設模型（官方 model-config 文件，2026-09-23 查）。
  - org default model（v2.1.196，2026-06-29）與 `enforceAvailableModels`（v2.1.175）都是企業管理端的設定。
  - 依成本或任務動態挑模型，官方文件未見——model-config 文件明載除上述固定指定機制外並無 automatic difficulty-based model routing。
  - 代表社群工具：Workweave Router（HN 181，實測降 40%+）、Dragoman、Council、Ungate、Rayline、jev-router（依任務路由到最便宜模型，2026-09-30 新收錄）。
  - The Information（2026-09-15）與 Dealroom（2026-09-16）均報導開發者正把 Claude Code 接到非 Anthropic 模型後端執行，兩則都沒有規模數字。這件事對 Anthropic 收入的那一面（收不到對應 token 費用）記在 [[topics/anthropic-business]]。

---

## 技術彙整

### ✅ 高度對應：多 agent 執行能力

4/28 至 5/16 幾乎每天都有 agent 相關功能（Managed Agents、`/goal`、Agent View、`/loop`/`/batch`/`/background`、`claude agents` 細粒度旗標）。官方與社群在此痛點上罕見同步，但方向略有差異：

- **官方**著重「讓 agent 能自主執行更久、更可靠」
- **社群**著重「讓人能監控和控制 agent」（Omar、HiveTerm、CC-Canary）

兩者互補，但 agent 監控需求官方仍未主動回應。

### 🧪 部分對應：安全邊界（原列「✅ 高度對應」，2026-10-30 更正範圍）

Claude Code Sandboxing（OS 層隔離）、`hard_deny`（不可覆蓋的提示層邊界）、Claude Security（公開 Beta）在 5/06–5/10 集中發布，與 CVE-2026-39861 沙箱逃逸漏洞（5/08）的時間高度吻合，解決的是**執行層**邊界（防誤操作、沙箱逃逸）。**外部內容信任邊界**（來源標記、套件名驗證、寫入確認——prompt injection、惡意 `.git` 等攻擊面）官方至今未推出對應機制，見 [[topics/ai-agent-safety#官方現在擋到哪]]；原「社群工具需求降溫」一句無一手出處，已移除。

### 🧪 部分對應：輸出品質驗證

Outcomes 規格驗證與 `/goal` 解決了「任務是否完成」的機器可驗證問題，但未解決「程式碼品質是否足夠」的更主觀需求。`adamsreview`、`lipstyk`、`Pilot Shell` 填補的是後者，官方目前沒有對應方向。

### 🧪 部分對應：跨 session 記憶

Claude Code 自己的官方記憶是 auto memory（依你的更正與偏好自己寫筆記，`/memory` 管理，子代理也各自維護一份），官方有這一面了，但還有已知毛病（見 [[entities/claude-code]]）。Dreaming 是 Managed Agents 那邊更受限的研究預覽，不等於「每次開新對話可以繼續上次」。社群 8+ 記憶工具在 auto memory 上線後沒有減少，說明兩者解決的不是同一個問題。差距仍大。

**2026-08-04 社群訴求成型：** GitHub issue [#47023](https://github.com/anthropics/claude-code/issues/47023)「Expose compact/session lifecycle hooks for external memory layers」彙整 5 個既有開放 issue（#14227、#32627、#34192、#34556、#46138），指出社群已自行拼湊三層式 markdown 架構、知識圖譜等替代方案，訴求官方開放 compact／session 生命週期 hook 供外部記憶層串接——這是社群首次把散落的持久化記憶需求收斂為單一具體 API 訴求（hook 介面），而非各自繼續造輪子；#47023 已於 2026-08-17 CLOSED／COMPLETED，官方答四個 hook（`PreCompact`／`PostCompact`／`SessionStart`／`SessionEnd`）今天都有；彙整清單中的 #14227 為 CLOSED／NOT_PLANNED（2026-05-25）。

**2026-08-09 缺口的兩個切面各自累積：** #47023 彙整清單中的兩個成員本日各自延燒——跨 session 記憶訴求 [#14227](https://github.com/anthropics/claude-code/issues/14227) 累積至 34 則留言、跨 compaction 記憶訴求 #34556 累積至 62 則留言，合計 96 則留言；兩者訴求範圍不同（跨 session vs. 單一 session 內跨壓縮），但同屬本缺口，官方仍無回應，狀態不變。

**2026-10-04 補兩筆證據：** 功能請求 [#11455](https://github.com/anthropics/claude-code/issues/11455)（Session Handoff／Continuity，10-03）累積 37 則留言、25 個讚，要的是新 session 能接續上一個 session 的工作；[#42542](https://github.com/anthropics/claude-code/issues/42542)（10-01）累積 28 則留言，回報 1M context 下三種機制靜默清除工具結果，同一個 session 內的脈絡也留不住。兩筆本站來源均未見官方回應，狀態不變。

### 🧪 部分對應：平台可及性

Claude Code Artifacts（2026-06-18）讓工作階段進度可即時輸出為可共享互動網頁（PR 摘要、系統說明文件、儀表板、釋出清單），任何人可在瀏覽器直接瀏覽，無需安裝工具。這部分解決了「非工程師團隊成員無法看到 Claude 工作成果」的共享缺口。

**2026-06-25 進展：** Anthropic 曾測試 Claude Cowork 行動（mobile）版本，BleepingComputer 與 Techzine 等多家媒體確認報導，當時仍為測試階段。

**2026-07-07 beta access：** Claude Cowork 官方 blog 發布日為 2026-07-07，用詞是 beta access，首波開放 Max 訂閱用戶，任務可在雲端持續執行、闔上筆電或關閉裝置也不中斷，此次擴展也涵蓋政府機構客戶；The Verge、TechCrunch、WIRED、NBC News、The New Stack 等多家媒體同步報導。這是「輸入操作」面的首次正式填補——使用者可在手機或瀏覽器直接指派任務給 Cowork，不再僅限 Artifacts 的輸出共享。官方明言桌面版才是完整體驗，網頁與行動版用不到本機檔案與瀏覽器；矩陣狀態維持 🧪。

### 🧪 部分對應：多模型路由 / 鎖定防禦

v2.1.196（2026-06-29）新增 org default model 功能，企業管理員可在 org console 統一設定組織預設模型，使用者在 `/model` 看到「Org default」選項。v2.1.175 的 `enforceAvailableModels` 則可強制限制可用模型清單。個人端官方有 `opusplan` 這一種固定切換（規劃用 Opus、執行換 Sonnet），另有 `CLAUDE_CODE_SUBAGENT_MODEL` 可統一指定 subagent／teammate／workflow agent 的預設模型（官方 model-config 文件，2026-09-23 查）。

這三個功能給的都是**固定指定**（依角色或組織身分決定用哪個模型），與社群訴求（依成本或任務難度**動態**路由）仍有本質差距——官方 model-config 文件明載除上述指定機制外，並無 automatic difficulty-based model routing。社群工具（Dragoman、Council、Ungate）填補的是後者，官方目前無對應方向。The Information（2026-09-15，僅標題）報導部分開發者正找方法在 Claude Code 中繞開官方模型、改接其他供應商，方向與本列社群訴求一致，惟原文無可讀內文，具體手法與規模未載。Dealroom（2026-09-16，2 個來源同日報導）同向補充：開發者傾向把 Claude Code 接到非 Anthropic 模型後端執行，Anthropic 因此收不到對應 token 費用，惟同樣未附具體規模數字。

---

## 相關實體

- [[topics/community-tech-tools]] — 該裝哪個社群工具，答案只在這裡（「我卡在這裡」症狀決策表）
- [[topics/anthropic-agent-stack]] — 官方的 agent 積木各自為什麼出、怎麼疊起來
- [[topics/community-tech-patterns]] — 社群拿這些工具玩出哪些做法、哪些已經站住腳
- [[topics/community-tech-discussions]] — 社群在吵的觀念問題（「該不該這樣用」；本頁答的是「有沒有這個功能」）
- [[feature-radar]] — 這禮拜官方動了什麼、值不值得現在跟
- [[entities/claude-code]] — Claude Code 現在有哪些毛病、哪些修了，以及每個 issue 的留言與讚數

## 時序

%% 2027-01-02：H-eaa345 轉知評估——mirabase（跨 client 版本化記憶＋情境包）併入 ⟨G-05b⟩；vibe-aso（App 上架素材與定價 skill）是應用範圍擴充，不對應本頁痛點。兩者皆不新增矩陣列 %%

%% 2026-11-29：H-6c2a6e 轉知評估——Fleetlayer（多帳號跨機器 agent 可見與傳訊，詳見 [[topics/community-multi-agent]]）已併入 ⟨G-10⟩ 細節（跨機器已涵蓋但跨帳號未涵蓋的證據）；dev.to PreToolUse hook 事故案例（單一作者第一手筆記改寫紀錄）無 ≥2 獨立案例佐證、亦非對應官方缺口痛點，且表已滿 18/18 列，不開新列、不併入既有列，維持現狀 %%

%% 2026-11-20：H-03e408 轉知評估——NVIDIA/SkillEvaluator（skill 安裝前品質篩選工具）、product-launch-motion＋video-director（兩款 code-rendered 影片 skill）、openmotion（Claude Motion／CapCut 開源替代品）、Gravitas（把 Claude Code 讀檔-規劃-測試-證據流程移植到 Gemini）四者分屬不同主題：前三者均為單一工具（openmotion、SkillEvaluator）或非針對「Claude Code／Anthropic 產品行為缺口」（兩款影片 skill 是創意應用擴充，非官方功能缺口）；Gravitas 甚至是反向案例——證明 Claude Code 流程值得移植到別家模型，不是在指出 Claude 的缺口。四者均無 ≥2 獨立社群工具或 ≥100 讚 issue 佐證同一痛點，且表已滿 18/18 列，不開新列，維持現狀 %%

%% 2026-11-14：H-6db5d4 轉知評估——NamiAgent（教程型 agent）、agent-skills-hub（skills 目錄站）、cc-desk-tunnel（雲端 Claude Code 接回本機 Windows）、everyinfra-agent-plugins（爬蟲 API MCP）四者各指向不同痛點，同一痛點無 ≥2 獨立社群工具、亦無 ≥100 讚 issue，且表已滿 18/18 列，不開新列 %%

%% 2026-11-10：H-a6e390、H-6ef202 轉知評估——microsoft/win-dev-skills 是 Microsoft 自家跨 Copilot／Claude Code／Codex 的 Windows 開發 plugin 集，是單一來源的生態擴充，不是對 Claude Code 行為的痛點，亦無 ≥2 獨立社群工具或 ≥100 讚 issue；Simon Willison 把 agent 開的 PR 說明收進 `<details>` 折疊是單一個人做法，無對應官方缺口。兩者皆不開新列，維持現狀 %%

%% 2026-10-17：H-987f57 轉知評估——next-ai-draw-io（聊天畫 draw.io 流程圖/MCP，36,275★）、cve-mcp-server（27 項資安情報工具/MCP，1,624★）、seo-skills（SEO 全流程 skill，506★）、SeeCode（JSON 規格→動態圖表，515★）均為單一工具，無既有矩陣列可對應（無 ≥2 獨立方案或 ≥100 讚 issue 佐證同一痛點），不開新列，維持現狀 %%

%% 2026-10-10：H-51df5d 轉知評估——zhikuncode（多代理＋國產模型路由＋8 層沙箱＋跨會話記憶）對應既有 G-13（路由）、沙箱與記憶列，單一工具未達開新列門檻；big-arrow-on-the-screen（agent 疊加螢幕箭頭）為單一工具、無對應官方缺口痛點，兩者皆不新增矩陣列，維持現狀 %%

%% 2026-10-02：H-7c3708、H-30f7ac 轉知評估——09-28／10-01 新增 13 款社群工具逐一核對，deja-vu、hippo-memory 併入 G-05b，jev-router 併入 G-13；其餘 10 款不對應本頁既有痛點、亦未達開新列門檻（單一工具，無 ≥2 獨立方案或 ≥100 讚 issue），不開新列 %%

### 2026-10-01
- **新增一列：Cowork 專案想移除已加入的本機資料夾**：GitHub issue #40043 累積 32 則留言、103 個讚；Cowork 專案 context 目前僅能新增本機資料夾，無移除機制，官方尚未回應。表由 17 列增為 18 列。

### 2026-09 時段總結（09-20 一則留在下方，其餘原始條目已移出）
- 矩陣列數：09-23 併入原獨立對照矩陣（CLAUDE.md 規則失效、AI 輔助開發副作用兩個 ❌，平台可及性 🧪），13 列增為 16 列；09-24 新增 Linear 觸發雲端 agent 列（#12925，152 讚，❌），17 列。
- 09-03 internet-court-skill（5,317★）一度評為新增矩陣列，官方無對應；其後處置見下方 09-20 條目。
- 09-19 Agent 間直接通訊：⟨Q-01⟩ 結案，跨機器已涵蓋、原生 Windows 自 v2.1.234 起；#28300 共享頻道式 A2A 仍缺，維持 🧪。`.agents/skills` 不在 AGENTS.md 支援內（社群回報，官方文件未提）。
- 09-23 ⟨G-13⟩ 補上 `CLAUDE_CODE_SUBAGENT_MODEL`，官方文件明載無 automatic difficulty-based model routing，缺口判定不變；09-16 Dealroom 報導與 The Information 方向一致，狀態維持 ⚡ 部分對應。
- 09-11、09-12 社群工具評估：avibe、ccteam、orca（7 天 +4,966★）併入 ⟨G-11⟩；spec-kit 不新增列；comet（3,023★）僅一行摘要，證據不足暫不處置；Nightshift 記於 [[entities/claude-code]]。
- 09-03 dev.to「7 of My 8 Claude Code Agents Had Zero Calls」屬單一使用者實測，不新增矩陣列，待更多獨立案例再評估。
- 原始條目見 [[topics/official-community-gap-archive#2026-09]]

### 2026-09-20
- **AGENTS.md 由缺口轉為已補**：Claude Code v2.1.277（09-18）起原生讀 `AGENTS.md`，本頁該列自 ❌ 改 ✅ 並補三個邊界；同時更正 08-17 官方一次關閉的五個 issue（#6235、#24798、#47023、#24316、#29006）與 #14227（05-25 標為不打算做），本頁原先仍當它們是進行中的社群壓力。
- **「通知」與「額度監控」兩列低估官方**：手機推播（2026 第 16 週）、桌面閒置通知、`Notification` hook 使前者改 ✅；`/usage` 的歸因拆解、狀態列 `rate_limits`、VS Code 70% 警示橫幅使後者的缺口收窄為「沒有逐次請求金額、不含其他裝置、告警不能自訂」。
- **「跨 session 記憶」比錯了對象**：Claude Code 使用者的官方記憶是 auto memory，不是 Managed Agents 的 Dreaming；四個 session／compact hook 官方確認都存在。
- **另有四列狀態更正**：Dynamic workflows 已開放所有付費方案、不再是研究預覽（另收 Claude Code Projects public beta）；Agent view 是研究預覽而非「官方無對應」；Outcomes 為 beta；個人端模型切換官方只有 `opusplan`。
- **Cowork 網頁／行動版的範圍問到了**：官方發布日為 2026-07-07、用詞是 beta access（先開放 Max），且明說桌面才是完整體驗——網頁與行動版用不到你本機的檔案與瀏覽器；這條線因此獨立成一列，本頁原記的「正式擴展（07-08）」與「功能範圍是否等同桌面待觀察」兩點就此結清。
- **internet-court-skill 的採用程度查過了**：5,855★、106 forks，但只有 9 位 watcher、4 筆 commit、1 位貢獻者，2026-08-19 後未再更新；星數不足以當作被採用的證據，該列改為據實記載。
- **「agent 跟 agent 做生意」這條線先不單獨列**：2026-09-19 查 internet-court-skill 本身——5,855★、106 forks，但只有 9 位 watcher、1 位貢獻者、4 筆 commit，2026-08-19 後未再更新。
- 一個工具的星數撐不起一整條缺口，等有第二個獨立方案再說；工具本身見 [[topics/community-tech-tools]]。
- **同一個痛點不再有兩個互相打架的狀態**：先前「多模型路由」一處寫「官方無對應」、另一處寫「部分對應」，跨 session 記憶也有兩個狀態；現在每個痛點只有一個狀態，並標出最後一次對過官方的日期。
- **「Slack 裡要一個 AI 隊友」這一列開始計時**：這一列的社群前驅一直只有 Ano 一個，開列日在本頁時序上查不到；自 2026-09-20 起算，若往後 90 天社群這邊仍無新東西、官方也沒動，就把它移出表。

### 2026-08 時段總結
- 「Agent 間直接通訊協定」列從媒體報導（08-08，❌ 升 🧪）到官方文件確認（08-09，v2.1.224 以上、macOS／Linux、`ListAgents`＋`SendMessage`），#24798 修復；跨機器 A2A（#28300）涵蓋範圍未載。**後續（2027-01-02）**：跨機器傳訊已有官方文件，開放 A2A 協定仍未載
- 官方補強：v2.1.232 subagent forking 預設開啟（08-13）、v2.1.222 worktree session 隔離漏洞修復（08-04）；「跨 session 記憶」新增 OzBrain、ambient-context、brain.md 等社群工具，#14227 與 #34556 合計 96 則留言，狀態維持 ⏳／🧪
- 原始條目見 [[topics/official-community-gap-archive#2026-08]]

### 2026-07 時段總結
- 「Subagent 派工/編排」「多平行 agent 即時可觀測性」持續補強：v2.1.211 `--forward-subagent-text`（07-15）、v2.1.212 `/fork` 背景 session 化與 `/subtask`（07-17），但仍無 live map，維持 ❌；`/code-review` 改背景 subagent（v2.1.218，07-22）
- Claude Cowork 擴展至行動裝置與網頁版（07-08，首波 Max），「平台可及性」輸入面首度填補，維持 ⚡
- 原始條目見 [[topics/official-community-gap-archive#2026-07]]

### 2026-06 時段總結
- 「平台可及性」缺口本月首度部分填補：Claude Code Artifacts（06-18，輸出共享）升矩陣狀態至 ⚡；官方研究揭露 40 萬場 session 顯示領域專業度是效能倍增器（06-26），並同步測試 Cowork 行動版
- 「多模型路由/鎖定防禦」本月首度部分填補：v2.1.196 org default model（06-30）供企業端統一設定預設模型，個人用戶動態路由缺口仍未解
- 原始條目見 [[topics/official-community-gap-archive#2026-06]]

### 2026-05 時段總結
- 05-17 初版建立缺口矩陣：識別 5 個官方未對應的核心缺口並分析結構性原因
- 同日新增「CLAUDE.md 規則失效」缺口佐證：Claude Skills `ask_user_input_v0` 靜默限制、Skills 觸發子 agent 派生問題，以及 HN 廣泛討論 CLAUDE.md／AGENTS.md 維護效益、指令常被忽略
- 原始條目見 [[topics/official-community-gap-archive#2026-05]]
