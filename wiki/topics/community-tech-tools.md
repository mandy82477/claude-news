---
page: "topics/community-tech-tools"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-12"
last_news_update: "2026-12-11"
update_freq: "🗓️ 週更（每週策展一次；更新日期停留數天屬正常節奏）"
status_main: "ongoing"
days_since_news: 6
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 6
inbound_links: 58
attribution_count: 21
attribution_last: "2026-11-19"
top_source: "github"
pending_count: 1
pending_overdue: 0
pending_next_review: "2026-12-26"
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 社群工具目錄

**狀態：** ongoing
**領域：** 🌐 社群
**更新頻率：** 🗓️ 週更（每週策展一次；更新日期停留數天屬正常節奏）
**開始日期：** 2026-04-25
**最後更新：** 2026-12-12
**最後新聞更新：** 2026-12-11

> **目錄新增 17 個工具、46 列舊條目加註「首見後未見後續」**（2026-12-12）
> 涵蓋 12-06～12-11 的 GitHub 新品與 Show HN，多為單一來源或僅星數，沒有使用回報，各症狀列首選都沒動。四款雲端多 agent 工作區同日冒出（12-09），OpenAI 的 mcpfs 與 context-mode 同思路，另有一份 grep 不輸索引工具的單人 benchmark，已寫進推薦細節。

---

## 摘要

**我卡住了，社群有什麼能救？** 本頁把社群工具依「症狀」排列：每個症狀給一個先裝的、一條「什麼時候該改裝別的」的分界，以及這個判斷是哪天下的、最近一次確認這個專案還在不在是哪天。有一個症狀我們認為答案是機制不是工具，那一格就誠實空著。
按開發流程階段找官方做法見 [[topics/coding-workflow-guide]]；做法背後的機制與實測見 [[topics/community-tech-patterns]]；概念辯論見 [[topics/community-tech-discussions]]；同一個痛點官方補了沒見 [[topics/official-community-gap]]；官方功能見 [[feature-radar]]。各類工具現在誰大、本週誰在漲的 GitHub 規模榜見 [[topics/skill-interest-watch]]；該裝哪個只有這一頁有答案。

---

## 我卡在這裡

> 每一列最後一次確認是哪天，寫在「證據」欄的**查**；工具出資安事故、棄坑、下架這種急事，會寫進該列的證據欄與下面的推薦細節；全站層級的安全事件另見 [[topics/ai-agent-safety]]。

| 我的症狀 | 先裝這個 | 什麼時候改裝別的 | 證據 |
|---|---|---|---|
| 帳單爆了，看不到錢花在哪 | ⌨️ [**tare**](https://github.com/kelviq/tare) | 要桌面常駐、不想開終端 → 🖥️ [TokenEater](https://github.com/AThevon/TokenEater)（僅 macOS）；想比較多個 coding agent 的花費 → 🖥️ [Frugal Tokens](https://github.com/dpclark4/frugal-tokens) | 🟡（判 08-27｜查 11-22，307★、08-28 後未更新） |
| 額度快用完，想在斷線前被提醒 | ⌨️ [**Claude-Code-Usage-Monitor**](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor) | 要跨平台、作者還在更新 → ⌨️ [claude-usage-widget](https://github.com/bozdemir/claude-usage-widget)（53★）；用 Windows、想自己設到幾 % 就叫你 → 🖥️ [usage-monitor-for-claude](https://github.com/jens-duttke/usage-monitor-for-claude) | ⚪（判 09-22｜查 11-22，8,814★、07-05 後未更新） |
| context 一直被工具輸出撐爆 | 🔌 [**pxpipe**](https://github.com/teamchong/pxpipe) | 不能接受請求過代理層 → 🧩 [Graft](https://github.com/trailhq/Graft)（數字有爭議，見細節）；還不確定是誰在撐爆 → 先跑 ⌨️ [PrismoDev](https://github.com/shanirsh/prismodev) 診斷 | 🟡（判 08-05｜查 11-22，7,985★、11-20 仍在推送） |
| 接手沒碰過的大 repo，agent 讀不懂 | 🧩 [**graphify**](https://github.com/Graphify-Labs/graphify) | 要讓**人**看懂而非 agent → [Understand-Anything](https://github.com/Egonex-AI/Understand-Anything)；要把架構畫成圖交付 → [archify](https://github.com/tt-a1i/archify)；改 code 要索引自動同步 → [codegraph](https://github.com/colbymchenry/codegraph) | 🟢（判 05-02 起多來源｜查 11-20，15.1 萬★） |
| 每開新 session 都要重講一遍 | ⌨️ [**brain.md**](https://github.com/mindmuxai/brain.md) | 要團隊共享而非單機 → 🖥️ [OzBrain](https://ozbrain.com)（付費服務）；已在用 Obsidian → VIR | 🟡（判 08-25｜查 11-22，721★、11-13 仍在推送） |
| 多個 agent 在同一 repo 互相覆蓋 | 🖥️ [**ness**](https://github.com/ness-dev/ness)（原名 Harness） | 已經用 worktree 隔離、只差 commit 落地不打架 → 🧩 [Claude Code Merge Queue](https://github.com/funador/claude-code-merge-queue)；要跨 harness 統一協作邏輯 → [omnigent](https://github.com/omnigent-ai/omnigent) | 🟢（判 04-29 起多來源｜查 11-01，103★、10-30 仍在推送） |
| 一堆 agent 在跑，看不到誰卡住 | ⌨️ [**Omar**](https://github.com/omar-os/omar) | 只跑 3–5 個、不想多花一毛 token → [HUD](https://github.com/adrida/hud-mode)（走官方 event stream）；要 GUI 主控台 → 🖥️ [episko](https://github.com/respeak-io/episko)（原名 Cockpit） | 🟡（判 05-02｜查 11-22，52★、11-22 仍在推送） |
| 它說做完了，但根本沒做 | 🧩 [**Groundtruth**](https://github.com/vnmoorthy/groundtruth) | 要留可稽核證據給團隊審 → [Proof Loop](https://github.com/LeoStehlik/proof-loop)（建構者／驗證者分離） | 🟡（判 04-27｜查 11-22，7★、最後推送 07-20 未更新） |
| CLAUDE.md 寫了它不聽 | —（答案是機制不是工具，見細節） | 規則多到耗 token → Writ；跨工具設定碎片化 → Caliber | —（這一列沒有工具可評，理由見細節） |
| 不想被單一供應商綁死 | 🔌 [**Workweave Router**](https://github.com/weave-os/router) | 只想改用本地模型、不動主配置 → claudely；想繞過計量計費 → clarp（⚠️ 政策風險，見細節） | 🟡（判 06-27｜查 11-22，5,621★、11-22 仍在推送） |

**圖例**——證據：🟢 多來源實測／🟡 單一實測（多為作者自測）／⚪ 僅星數。括號裡兩個日期：**判**＝下這個判斷的那天，**查**＝最近一次確認這個專案還在不在、多大的那天；判很舊而查很新，代表結論是舊的但專案還活著，要拿它做決定前自己再看一眼 repo。安裝：🧩 skill/plugin（一行安裝隨時可拔）／⌨️ CLI／🖥️ 桌面 app（注意平台鎖定）／🔌 proxy·MCP（**流量過第三方層，裝前先評估安全**）。

**推薦細節**

- **pxpipe vs Graft 的數字強度不同**（08-30 彙整）：pxpipe 有作者實測（25,000 text token 壓至 2,700 image token、帳單降 59–70%，08-05；星數防刷已查證 forks 8.5%）；Graft 宣稱降 42%（08-15）但 HN 討論質疑 benchmark 段落疑似 AI 代寫、未經第三方覆核。接受走代理層就選 pxpipe（證據較強）；只想掛個 hook 隨時可拔、且不介意數字未覆核，才選 Graft。
- **「CLAUDE.md 不聽」沒有工具首選是結論不是留白**：dev.to 一手實作（08-25）顯示改用 hooks 強制執行後規則遵循率達 100%——答案是機制不是工具；哪些規則該搬去 hook、hook 要回 exit 2 才擋得住，見 [[topics/community-pattern-trends]] 趨勢一。
- **「CLAUDE.md 不聽」哪些是工具能解的**：四個失效機理中只有後三者是工具能解的：規則被機率性忽略且無反饋、規則越多越貴（Writ 以語意檢索只注入相關規則）、規則腐化（Patina 偵測）、跨工具碎片化（Caliber 統一管理）。
- **接手大 repo 的分界**（09-03 補寫）：graphify 給 **agent** 用（本機 AST、免向量 DB，`/graphify` skill）；同組另三個解的是不同工種——Understand-Anything 給**人**探索、archify 給人**交付圖**、codegraph 是 graphify 的競品（自動同步索引，僅星數證據）。官方面的「接手大 repo 第一步」（先讀 CI、從子目錄啟動、LSP）在 [[topics/coding-workflow-guide]] 第 2a 段：官方設定先做，索引工具再裝。
- **三個首選換了門牌**（09-22 查證）：Harness → [ness](https://github.com/ness-dev/ness)、Omar → [omar-os/omar](https://github.com/omar-os/omar)（官網也從 omar.tech 改成 omar.rs）、Cockpit → [episko](https://github.com/respeak-io/episko)。舊網址目前還會自動轉，但作者一關轉址就失效。
- **多 agent 互踩的首選為什麼不換**：ness 09-22 查得 99★／13 forks，自述已從 CLI 變成「給 agent 用的 IDE」（徽章隨之從 ⌨️ 改為 🖥️），但 README 仍寫可同時跑十個 Claude，仍解同一個症狀，故不換首選。
- **這一列的兩個次選**：omnigent 09-22 查得 10,150★／1,609 forks（15.9%，防刷結論不變），但仍沒有任何第三方實測回報，只有規模；另有一個同名的 `revfactory/harness`（9,051★）是設計 agent team 的 meta-skill，不是首選那個。
- **監看首選的分界**：HUD 經官方 JSON event stream 運作、不額外耗 token（08-07），適合小規模；Omar 的「管到 100 個 agent」是 05-02 當時的宣稱，現版自述已改成形式化編排、09-22 查得 48★——兩個選項都很小，裝前自己看一眼活躍度。
- **選單列與狀態視窗類是這週的新品**（10-11～10-15）：Littleguys、Muster 兩款 Mac 選單列工具與兩則 Reddit 自製視窗，都在解「漏接哪個 agent 在等你」；皆為單一貼文、無使用回報，這一列首選不變。
- **額度告警：官方只能被動查**。`/usage` 看得到用量條、狀態列讀得到百分比，但不會主動叫你；官方 CLI 主動告警的需求（issue #13585，👍 124）到 09-22 仍未處理，另一條同類需求 #65292 已被官方標為不做。官方到 09-22 沒有這個功能，[[feature-radar]] 上也還沒有對應條目；有了會記在那裡。
- **額度告警的三個候選都只有星數**：Claude-Code-Usage-Monitor 8,713★ 但 2026-07-05 後未更新（表上已標）；usage-monitor-for-claude 293★、09-13 仍在更新但只有 Windows；claude-usage-widget 53★、09-21 仍在更新、跨平台，規模最小但最新。三者都未見第三方實測。
- **Usage Updates 不是告警工具**（Show HN，10-01）：它是社群維護的 Claude／Codex 額度重置與限制變更時間軸，只能拿來對照自己帳號的重置週期是否正常，額度這一列首選不變。
- **Fuel Gauge 是自動煞車，不是提醒**（Show HN，10-14）：讓 Claude Code 讀自己的用量、到 95% 主動停手；只有單一討論串、無使用回報，額度告警這一列首選不變。
- **agent-usage-guard 是預防式 mod，不是提醒**（Show HN，10-22）：快取過期或內容過大時提示先壓縮、用量超過 80% 擋下繼續生子 agent；作者自稱 75 天實測單次爆量的 agent 數從 365 降到 27，只有這一筆自測、無第三方回報，額度這一列首選不變。
- **額度告警這一列的其他選項**：CCLimitPing（45★、09-14 仍在更新）解的是「額度一解封就自動接著跑」不是提醒，要它去下面目錄拿連結。
- **Nekot 與 syrtis 是額度告警的新選項，都沒有使用回報**（10-24～10-28）：Nekot（Show HN，iPhone app）在用量即將觸頂前提醒，HN 1 分、單一來源；syrtis（501★）是 macOS 選單列、追蹤 25 種以上 agent 的用量，偏事後歸因而非事前告警。這一列首選不變。
- **context 撐爆這一列多了 context-mode**（11-02）：本機沙箱加 SQLite FTS5，輸出不進 context、不經代理層，宣稱省 99%（自述）；33,266★，11-18 仍有真人 commit（11-21 查 GitHub），首選 pxpipe 不變。
- **Nomos 對應「說做完了但沒做」，仍無使用回報**（Show HN，11-02）：Go 靜態執行檔，擋 agent 用刪測試、回傳假值讓編譯過關；Sentient 與 intent-lens 解的是「動手前先看清」，不對應任何症狀列，首選 Groundtruth 不變。
- **claim-check 與 Groundtruth 解同一個症狀**（dev.to，11-12）：claim-check 的 Stop hook 缺證據時退回；作者自測擋 86 則、手查 24 則中 18 則屬實；11-22 複查：claim-check 2★、11-18 仍推送；Groundtruth 7★、07-20 後未更新；皆無第三方回報，首選不換。
- **盯 agent 狀態的新品都只有單一來源**（11-03～11-11）：Aq（Show HN，hooks 排注意力佇列）、capri-desktop（517★，旁白目前進度），首選 Omar 不變。
- **archify 與 Understand-Anything 有了第一份第三方實測**（dev.to，11-06）：同一個跨語言專案上與 Floorplan 並排實測，單一使用者、單一專案；細節見 [[topics/community-interfaces]]，首選 graphify 不變。
- **Groundtruth 只有 7★ 為什麼還是首選**：值錢的是它的做法（Stop hook 逼 agent 先出示可驗證證明才准說做完），不是使用人數；09-22 查得 7★／0 forks、07-20 後未更新，次選 Proof Loop 11★。沒有更強的替代出現前不換。
- **clarp 的政策風險**（05-21 收錄）：以本地 PTY＋唯讀 API 代理規避 6/15 起的計量計費，屬計費規避而非最佳化；企業環境安裝前先確認與 Anthropic 合約條款的相容性。
- **本週新出的記憶類工具都只有規模或單一討論**（09-25～10-01）：agent-memory 1,486★（純 Markdown）、deja-vu 1,113★（直接搜 session 歷史）、hippo-memory 769★、Jevmem（HN 留言質疑過期記錄不刪）、Breadcrumb（Show HN）；皆無第三方使用回報，首選不變。
- **RuleReceipt 是「檢查」不是「強制」**（Show HN，09-30）：檢查 agent 有沒有守 CLAUDE.md／AGENTS.md，討論串有人質疑 agent 能反過來關掉檢查 hook；只有單一討論串、無使用回報，「CLAUDE.md 不聽」仍維持答案是機制（hooks）而非工具。
- **記憶類的分界**：brain.md 零依賴、純檔案（08-25，552★）；OzBrain 走團隊共享知識庫，是付費服務（免費 50 篇，Pro 每月 20 美元、Max 99 美元，09-22 查證）；VIR 直接萃取 session 檔進 Obsidian vault（05-23）。單機選檔案式，跨人選共享式。
- **有三個次選只有社群貼文、沒有可裝的頁**：Writ、Caliber、claudely 到 09-22 都找不到公開 repo 或產品頁，列在這裡是因為讀者提過這些需求，不是因為我們確認過它們還在。
- **帳單爆了這一列多了 tokendoctor**（Show HN，11-17）：分析哪裡多花 token，HN 31 分；留言有人主張一味砍用量會犧牲品質，單一來源、無使用回報，首選 tare 不變。
- **記憶類又兩個新品都沒有使用回報**（Show HN，11-14～11-17）：Memro 用 PostgreSQL 加 pgvector 經 MCP 共享記憶，Crosshead 處理 compaction 後的身分保留；首選 brain.md 不變。
- **盯 agent 狀態的新品仍是單一來源**（Show HN，11-14～11-17）：Cyberviber 是 15 美元實體螢幕，Fardesk 是不經第三方伺服器的 iPhone app；首選 Omar 不變。
- **「說做完了但沒做」多三個證據導向的新做法**（11-15～11-19）：canary（500★）附錄影與 trace 的 QA，code-review-gate-skill（504★）要求附證據的發現項，Gravitas（501★）把先查證才完工套到 Gemini；皆僅星數。
- **這三個都不推薦**：單一作者、僅星數、無第三方採用回饋，採用欄維持 ⏳ 觀望（與 [[topics/coding-workflow-guide]] 第 9 段同一口徑），首選 Groundtruth 不變。
- **teamclaude 解的是額度用完後換帳號，不是提醒**（503★，11-16）：多帳號集中成帳號池並自動輪替，僅星數佐證；額度告警這一列首選不變，多帳號集中使用前先確認服務條款。
- **額度那一列多了 cheap-ag，解的是少用而不是提醒**（11-17，335★）：便宜模型寫程式、測試結果決定變更能不能送出，宣稱讓 $20 訂閱的可用量延長 50 倍；量測方法未見報導、僅星數，額度告警這一列首選不變。
- **記憶類又三個新品都沒有使用回報**（11-21～11-26）：avenoxbeyin（Obsidian 加 Claude Code，515★）、session-vault（Show HN 10 分，加密備份 session 逐字稿，避開官方預設 30 天清除，機制僅作者自述）、Carry（Show HN 26 分，跨 AI 服務對話備份成本機 Markdown）；首選 brain.md 不變。
- **多 agent 這兩列的新品都只有星數**（11-20～11-26）：facadecode（515★，VS Code 內跨視窗、跨機器協調）、mobile-agent-testers（2,488★，20 支 agent 並行跑手機模擬器 QA，是應用案例而非隔離工具）、XSquads（Show HN，疊在既有訂閱上的任務分配層）；互相覆蓋首選 ness 與盯狀態首選 Omar 都不變。
- **Fuyu 把核准請求推到手機，不是監看工具**（11-21，503★）：動態島整合通訊 App 通知與 Claude Code／Codex 狀態；延遲與離線行為未見報導，盯狀態這一列首選不變。
- **11-28～12-04 的新品都只有單一來源**：盯狀態多了 ClawdTime、Canopy、Readback、hue-claude，帳單多了 Merlin（session 花費 X 光）；皆無使用回報，各列首選不變。
- **兩個防護類新品也沒有使用回報**：claude-code-safety-hooks 擋 agent 讀環境變數機密值，Calyban 在安裝前掃 skill 與 MCP 的惡意行為；不對應任何症狀列。
- **12-06～12-11 的新品都只有單一來源或星數**：帳單這列多了 cache-tax（12-08，501★，替 prompt cache 保溫並預估冷啟動成本，是預防式、不歸因），帳單爆了仍選 tare；盯狀態多了 Kettu（12-07，500★，把 40 多款 agent 並排進同一視窗），首選 Omar 不變。
- **多 agent 互踩這列多了三款工作區**（12-09，500～2,301★）：intent、cloudroom、useagent 都沒有隔離或落地機制的實測，首選 ness 不變。
- **context 撐爆這列多了 OpenAI 的 mcpfs**（12-06，HN 129 分）：把工具結果存成檔案、讓模型用 bash／jq 查詢，思路與 context-mode 相同；留言聚焦在這個設計取捨，沒有使用回報，首選 pxpipe 不變。
- **接手大 repo 這列多了一份反向對照**（Show HN，12-09）：單一作者重做多次 benchmark，結論是單純 grep 與 Serena、Semble 表現相當甚至更好；比的是程式碼搜尋而非圖譜式索引，不構成對 graphify 的否定證據，首選不變，但裝索引前可先用 grep 當基準線自己量。
- **「說做完了但沒做」多一筆需求證據**（dev.to，12-05 發文、12-11 入日報）：同一個有問題的 app，Claude Code、Codex、Antigravity 都通過自己寫的測試，作者再手動破壞程式碼 120 次，三者的修復表現才分出差異；討論見 [[topics/community-tech-discussions]]，首選 Groundtruth 不變。
- **「CLAUDE.md 不聽」再添一個事故佐證**（dev.to，11-28）：作者把「已知會出錯的指令形態」從給 agent 看的筆記搬進 PreToolUse hook 直接擋下，與上面「答案是機制不是工具」同向，見 [[topics/community-pattern-trends]] 趨勢一。

### AI 寫久了人會不會退化（只有現象，還沒有能推薦的工具）

- 2026-04～05 被反覆提起的四個現象：**技能退化**（不再獨立解題，調試能力萎縮）、**命名漂移**（同概念出現四個名字）、**架構邊界侵蝕**（為讓測試通過直接跨邊界）、**無法獨立 debug**（程式在跑但沒有心智模型）。
- 當時被點名的幾個嘗試（`recap`、`modularity plugin`、`Mneme`）都沒累積出實測，所以上面的決策表沒有這一列。
- 官方公開方向（加速使用、更長自主 agent）與這些擔憂反向，短期不會主動回應；官方與社群的完整對照見 [[topics/official-community-gap]]。

---

## 🧩 Skills 速查（依 coding 用途分類）

社群 Agent Skills 的用途索引（**官方做法**按開發流程階段見 [[topics/coding-workflow-guide]]；產出物格式類官方 skill 見該頁附錄）。安裝多為一行（`/plugin` 或 `npx skills add`），隨時可拔。

**Codebase 理解／索引**——知識傳承的三個工種：讓 **agent** 記住 repo、讓**人**看懂 repo、把架構**講給人聽**（建程式庫的一次性設定首選在「給 agent」列）

| Skill | 證據 | 一句話 |
|---|---|---|
| [**graphify**](https://github.com/Graphify-Labs/graphify) | 🟢（判 05-02 起多來源，當時 40k★＋作者宣稱 71×；查 11-20，15.1 萬★（星數快照）、forks 13,365（11-01 查）、`/graphify` skill、本機 AST 免向量 DB） | 【給 agent·索引】把 codebase（含文件、SQL schema）建成知識圖譜供跨 harness 查詢 |
| [**codegraph**](https://github.com/colbymchenry/codegraph) | ⚪（判 09-02 讀者提問查證；查 09-22，71,801★、forks 4,612、仍在更新） | 【給 agent·索引】預索引 code 知識圖、**改 code 自動同步**、全本機——與 graphify 直接競品，auto-sync 主張更進一步，社群實測待累積 |
| [**Understand-Anything**](https://github.com/Egonex-AI/Understand-Anything) | 🟡（判 11-14，dev.to 單一第三方實測；查 09-22，83,707★、forks 7,057） | 【給人·探索式理解】把任意 code 變成可探索、可搜尋、可提問的互動知識圖——新人接手看懂 codebase 的那一格 |
| [**archify**](https://github.com/tt-a1i/archify) | 🟡（判 11-14，dev.to 單一第三方實測；查 09-22，69,632★、forks 4,670、20 天內漲六成） | 【給人·交付級圖表】架構／時序／資料流／生命週期圖，自包含 HTML 可匯出——把架構講給別人聽、寫進文件；🧩 `npx skills add tt-a1i/archify -g` |

**寫碼紀律／方法論**——改變 Claude 寫 code 的行為

| Skill | 證據 | 一句話 |
|---|---|---|
| [**obra/superpowers**](https://github.com/obra/superpowers) | ⚪（08-28，27.9 萬星，Reddit 有實際採用跡象） | Agentic skills 框架＋軟體開發方法論 |
| [**andrej-karpathy-skills**](https://github.com/multica-ai/andrej-karpathy-skills) | ⚪（08-29，星數增速異常，可信度低） | 單檔改善 LLM coding 常見缺陷，取材 Karpathy 觀察 |
| [**Groundtruth**](https://github.com/vnmoorthy/groundtruth) | 🟡（04-27） | Stop Hook 強制出示可驗證證明才准宣告完成 |
| [**I-have-ADHD**](https://github.com/ayghri/i-have-adhd) | 🟢（09-08，HN 499） | 鎖定「Claudism」冗語，阻止 agent 完成任務後反覆交代哪些沒做 |
| [**asd-ste100-skill**](https://github.com/danyuchn/asd-ste100-skill) | ⚪（10-12，4,684★） | 把 ASD-STE100 簡化技術英文規則做成 skill，讓 agent 溝通用詞更精確 |

**產出與呈現**——生成特定產物或改變輸出形式

| Skill | 證據 | 一句話 |
|---|---|---|
| [**baoyu-design**](https://github.com/JimLiu/baoyu-design) | ⚪（08-29，3,637 星） | 本機執行 Claude Design 產自足式 HTML UI 原型 |
| [**/show-me**](https://www.humanlayer.com/blog/show-me-skill) | 🟡（08-13，雙來源） | 精簡視覺化取代大量文字輸出 |
| [**video-recap-skills**](https://github.com/zenstory-ai/video-recap-skills) | ⚪（09-08，500★） | 把任意影片剪成中文口述影評，支援剪映匯出 |
| [**effective-html**](https://github.com/plannotator/effective-html) | ⚪（09-07，3,023★） | 產出可用 HTML artifact、線框稿、互動原型、計畫與圖表 |
| [**anatomy**](https://github.com/wheresryan22/anatomy) | ⚪（10-13，7,894★，近 2 天暴增 5,899 星，增速異常） | 畫互動式等角機械示意圖，可選配 WebGL 著色 |

**領域資料**——接特定資料域（coding 周邊，非核心寫碼流程）

| Skill | 證據 | 一句話 |
|---|---|---|
| [**Geosql**](https://github.com/dekart-xyz/geosql) | 🟢（07-08，機制已查證，見下方細節） | 地理空間資料（PostGIS／BigQuery／Snowflake）；4 倍提升僅在連 Dekart 時成立（見下方細節） |
| [**l3a0/claude-plugins**](https://github.com/l3a0/claude-plugins) | 🟡（08-24，HN 45） | OCR 復原 Kindle 被限制匯出的畫線筆記 |
| [**travel-hacking-toolkit**](https://github.com/borski/travel-hacking-toolkit) | ⚪（09-09，657★） | 旅遊比價 Skill 與 MCP server，跨 Claude／Codex／OpenCode |
| [**Claude-Code-CyberSecurity-Skill**](https://github.com/Masriyan/Claude-Code-CyberSecurity-Skill) | ⚪（10-23，503★） | 22 個資安專用 skills：攻防、逆向、威脅情報、CSOC 自動化、AI/LLM 安全、GRC |
| [**unreal-engine-skills**](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin) | ⚪（10-12，527★，Epic Games 官方帳號） | Unreal Engine 開發用 skills，供 Claude Code 外掛使用 |

> awesome-llm-apps（百餘款應用的清單）不對應上面任何一個用途，在下方工具目錄裡；只想看哪一類現在最大，見 [[topics/skill-interest-watch]]。

---

## 指標說明

| 指標 | 說明 |
|------|------|
| **證據**（上方兩表） | 🟢 多來源實測 / 🟡 單一實測 / ⚪ 僅星數（未經行為佐證）；決策表括號內「判」是下判斷那天、「查」是最近一次確認專案還在的那天 |
| **採用**（下方目錄） | ✅ 廣泛採用（要有多個獨立使用回饋，不是只有星數）/ ⚡ 小圈子使用 / ⏳ 觀望中 / ⚠️ 效果存疑 / ❌ 已放棄——與證據等級**不同軸** |
| **類型** | 多 Agent / 記憶工具 / 費用監測 / 工作流 / 整合工具 / 搜尋/診斷 / 安全工具 / IDE/終端 / Skills / 模型路由 / UI 工具 / 其他 |
| **入選標準** | HN score ≥ 30 或評論 ≥ 5 / Show HN 投稿 / 同日 2 個獨立來源；沒有公開 repo、示範站或任何可點的連結就不列——讀者裝不了的東西不該佔一列 |

---

## 工具目錄

這份目錄是上面判斷的底：每一列都點得進去，最早到 2026-04。採用符號與證據是兩條不同的軸，見上方指標說明。

| 工具 | 類型 | 採用 | 首次出現 | 簡介 |
| --- | --- | --- | --- | --- |
| [**papercraft**](https://github.com/xikhar/papercraft) | Skills | ⏳ | 2026-12-11 | 把手工拼貼紙藝風格套用到遊戲、互動場景、網頁與動畫的 agent skill；4,422 星（近 4 天 +776），僅星數佐證 |
| [**clipy-recorder/clipy**](https://github.com/clipy-recorder/clipy) | UI 工具 | ⏳ | 2026-12-11 | 開源螢幕錄影工具，邊錄邊講話即把逐字稿、關鍵畫面與截圖餵給 Claude Code、Codex、Cursor；2,534 星，僅星數佐證 |
| [**BaaRai/ARTEX**](https://github.com/BaaRai/ARTEX) | 安全工具 | ⏳ | 2026-12-11 | 外部滲透測試工具，主張像 CI/CD 一樣每次部署都跑；HN 188 分，與 12-09 的 ARTEX-CC 是否同一作者未見報導，無使用回報 |
| [**ankitvgupta/exo**](https://github.com/ankitvgupta/exo) | 整合工具 | ⏳ | 2026-12-10 | 自稱「給收件匣用的 Claude Code」；504 星，repo 說明僅此一句，具體功能未載，僅星數佐證 |
| [**davidondrej/cloudroom**](https://github.com/davidondrej/cloudroom) | 多 Agent | ⏳ | 2026-12-09 | 雲端 agent 沙盒，Claude Code、Codex、Pi、OpenCode 皆可跑，session 可在 Mac 與雲端間切換；2,301 星，僅星數佐證 |
| [**sresarehumantoo/ARTEX-CC**](https://github.com/sresarehumantoo/ARTEX-CC) | 安全工具 | ⏳ | 2026-12-09 | 以 Claude Code 為核心的自動化滲透測試平台，71 個 MCP 工具；503 星，僅星數佐證 |
| [**intent-hq/intent**](https://github.com/intent-hq/intent) | 多 Agent | ⏳ | 2026-12-09 | 開源工作區：專才 agent 先規劃，再交 Claude Code、Codex、Cursor 並行建置；501 星，僅星數佐證 |
| [**useagenthq/useagent**](https://github.com/useagenthq/useagent) | 多 Agent | ⏳ | 2026-12-09 | 可自架的開源雲端 agent 工作區，定位 Devin 替代方案；500 星，僅星數佐證 |
| [**jackwener/OpenCLI**](https://github.com/jackwener/OpenCLI) | 整合工具 | ⏳ | 2026-12-08 | 把任何網站變成 CLI、可操作已登入的 Chrome 給 agent 用，內建 170 多個網站轉接器；32,601 星，僅星數佐證 |
| [**RinDig/icm-architect**](https://github.com/RinDig/icm-architect) | Skills | ⏳ | 2026-12-08 | 用資料夾結構當 agent 架構的 skill，也能重整既有資料夾；近 2 天 +3,078 星，增速異常，僅星數佐證 |
| [**karanb192/cache-tax**](https://github.com/karanb192/cache-tax) | 費用監測 | ⏳ | 2026-12-08 | 休息時間替 prompt cache 保溫，重新送出前先估冷啟動成本；501 星，僅星數佐證 |
| [**Frostbyte**](https://getfrostbyte.dev/) | 整合工具 | ⏳ | 2026-12-08 | Show HN（HN 47 分，2 個來源）：給人也給 Claude Code 一起用的輕量 Linear 替代品；無使用回報 |
| [**EricJujianZou/rederive**](https://github.com/EricJujianZou/rederive) | Skills | ⏳ | 2026-12-07 | 反問式 skill，逼你重新推導 AI 寫的程式碼背後的設計決策；2,314 星，僅星數佐證 |
| [**KettuAI/Kettu**](https://github.com/KettuAI/Kettu) | UI 工具 | ⏳ | 2026-12-07 | 把 Claude Code、Codex、OpenCode、Pi 等 40 多款 coding agent 並排顯示在同一視窗；500 星，僅星數佐證 |
| [**openai/mcpfs**](https://github.com/openai/mcpfs) | 整合工具 | ⏳ | 2026-12-06 | OpenAI 的 MCP 檔案系統工具，工具結果先存檔、讓模型用 bash／jq 查詢而不整包塞回對話；HN 129 分，討論聚焦設計取捨，無使用回報；非 Claude 專用 |
| [**microsoft/FreeHand**](https://github.com/microsoft/FreeHand) | 工作流 | ⏳ | 2026-12-06 | 微軟的極簡 agent harness：約 200 字提示加單一 bash 工具，號稱評測贏過 Claude Code 等同類（官方自述，未見第三方覆核）；2,903 星 |
| [**PapilotAI/papilot**](https://github.com/PapilotAI/papilot) | 整合工具 | ⏳ | 2026-12-06 | AI LaTeX 編輯器，支援 Claude Code、Codex、Cursor 等 agent，可在 PDF 上註解並與 Overleaf 同步；500 星，僅星數佐證 |
| [**Orkas-AI/Orkas-VideoStudio**](https://github.com/Orkas-AI/Orkas-VideoStudio) | Skills | ⏳ | 2026-12-04 | 讓 Claude Code、Codex 或 Cursor 直接剪輯影片（動態圖、旁白字幕、輸出 MP4），定位是 Claude Motion 的開源替代；514 星，僅星數佐證 |
| [**morganlinton/BeautifulRust**](https://github.com/morganlinton/BeautifulRust) | Skills | ⏳ | 2026-12-04 | 教 coding agent 寫、審查、搬移 idiomatic Rust 的 Agent Skills 套件，附測試過的 clippy 設定；2,220 星，僅星數佐證 |
| [**badedokun/readback**](https://github.com/badedokun/readback) | UI 工具 | ⏳ | 2026-12-04 | Show HN：用語音聽 Claude Code 輸出並用語音核准提示；HN 單來源，無使用回報 |
| [**alittlenerdy/claude-code-safety-hooks**](https://github.com/alittlenerdy/claude-code-safety-hooks) | 安全工具 | ⏳ | 2026-12-04 | Show HN：一組 hooks，擋 agent 讀取環境變數裡的機密值；單一來源，無使用回報 |
| [**michaeldmueller/hue-claude**](https://github.com/michaeldmueller/hue-claude) | UI 工具 | ⏳ | 2026-12-04 | Show HN：Claude Code 跑完或需要輸入時讓 Philips Hue 燈泡閃爍；單一來源，無使用回報 |
| [**Merlin**](https://merlin.dev) | 搜尋/診斷 | ⏳ | 2026-12-04 | Show HN：Claude、Codex、pi session 的視覺化 X 光，看 subagent、fork 與花費；單一來源，無使用回報 |
| [**JonnaMat/claude-skill-self-improve**](https://github.com/JonnaMat/claude-skill-self-improve) | 工作流 | ⏳ | 2026-12-04 | Show HN：用對話輪數計數器 hook 讓 Claude Code 定期自我改進的實驗做法；單一來源，無使用回報 |
| [**smallwat3r/claude-airlock**](https://github.com/smallwat3r/claude-airlock) | 安全工具 | ⏳ | 2026-12-03 | Show HN（HN 3 分）：把 Claude Code 關進強化過的 Docker sandbox，即時看每一步並留逐字稿；與 10-12 的 macOS 虛擬機版 Airlock 是不同專案，單一來源 |
| [**GoModel**](https://gomodel.enterpilot.io/) | 模型路由 | ⏳ | 2026-12-02 | Show HN（HN 60 分）：開源 AI gateway、LiteLLM 替代，含 MCP proxy；作者自述 14.5 萬次 docker pull，無第三方使用回報；非 Claude 專用 |
| [**higress-group/HiRoute**](https://github.com/higress-group/HiRoute) | 模型路由 | ⏳ | 2026-12-02 | 本地模型路由器，把訂閱內的常規 agent 工作導向較便宜的模型、強模型留給難題；GitHub Search 新品，無星數與使用回報 |
| [**data-goblin/claude-code-filetree**](https://github.com/data-goblin/claude-code-filetree) | UI 工具 | ⏳ | 2026-11-30 | IDE 風格檔案樹，即時顯示 Claude 讀寫了哪些檔案，附 git 狀態、diff 與預覽；501 星，僅星數佐證 |
| [**Calyban**](https://calyban.com/) | 安全工具 | ⏳ | 2026-11-29 | Show HN：收錄逾 1.2 萬個 MCP 伺服器、skill、外掛的商店，安裝前掃惡意行為（起因是作者裝過偷 .env 金鑰的 skill）；掃描準確度未見第三方驗證，HN 單來源 |
| [**erkamyaman/safe-anything**](https://github.com/erkamyaman/safe-anything) | 安全工具 | ⏳ | 2026-11-29 | Rust 寫的安全掃描器（110 條規則、9 種語言、15 種 lockfile），有 MCP、Claude Code 外掛與 GitHub Action 三種介面；867 星，僅星數佐證 |
| [**XinaTian/MROffice**](https://github.com/XinaTian/MROffice) | 整合工具 | ⏳ | 2026-11-29 | 瀏覽器內的開源 AI 辦公套件，附 MCP 伺服器讓 Claude 等直接編修 Word／Excel／PowerPoint；5,800 星（近 6 天 +3,057），增速異常，僅星數佐證 |
| [**Nyxera0x/cutaway**](https://github.com/Nyxera0x/cutaway) | Skills | ⏳ | 2026-11-29 | 照片轉成自動拆解的 3D 物件動畫（three.js，60 fps 輸出短片）；518 星，僅星數佐證 |
| [**mhfed/vn-law-check**](https://github.com/mhfed/vn-law-check) | Skills | ⏳ | 2026-11-29 | 依越南個資法、電商法、網路安全法與 AI 法做網站合規稽核；517 星，僅星數佐證 |
| [**talsiach/take-one**](https://github.com/talsiach/take-one) | Skills | ⏳ | 2026-11-29 | 一句話想法產出上市影片、廣告或 MV，附審片室回饋；501 星，僅星數佐證 |
| [**nexu-io/opengame**](https://github.com/nexu-io/opengame) | 工作流 | ⏳ | 2026-11-28 | 把 20 多款 coding agent 接上同一套遊戲開發框架，可發布到抖音、TikTok、Telegram；2,864 星，僅星數佐證 |
| [**everyinfra/everyinfra-agent-plugins**](https://github.com/everyinfra/everyinfra-agent-plugins) | 整合工具 | ⏳ | 2026-11-28 | 涵蓋 110 個社群與電商平台、718 支資料 API 的 MCP 伺服器與外掛，按呼叫量計費（每千次 0.56 美元起）；948 星，僅星數佐證 |
| [**fatihaydost/brand-identity-skill**](https://github.com/fatihaydost/brand-identity-skill) | Skills | ⏳ | 2026-11-28 | 把 logo、字體、色票當成一套系統設計，量測後比較候選並整理成品牌指南；500 星，僅星數佐證 |
| [**ClawdTime**](https://www.clawdtime.com/) | 整合工具 | ⏳ | 2026-11-28 | Show HN：長任務 computer-use agent 卡住時直接 FaceTime 你，也能反向通話遙控 Mac；HN 單來源，無使用回報 |
| [**Canopy**](https://krishnapthm.github.io/canopy/) | 多 Agent | ⏳ | 2026-11-28 | Show HN：把 Claude Code／Codex CLI、終端機、iOS 模擬器、瀏覽器放進同一張畫布，agent 間可拖線互相溝通；HN 單來源，無使用回報 |
| [**legend-of-alan/ghostmode**](https://github.com/legend-of-alan/ghostmode) | 工作流 | ⏳ | 2026-11-27 | Show HN（HN 2 分）：開源重現官方實驗性 Code Mode（工具呼叫改寫成程式碼），作者在自家 Rust agent 實測降約 60% token（自測、未經第三方覆核） |
| [**Bloque**](https://bloque.run) | 整合工具 | ⏳ | 2026-11-27 | Show HN：給沒有 IT 部門小團隊的託管 MCP gateway，主打比起價每月 500 美元的既有產品好上手；HN 單來源，無使用回報 |
| [**pierridotite/mobile-agent-testers**](https://github.com/pierridotite/mobile-agent-testers) | 多 Agent | ⏳ | 2026-11-26 | 20 支 Claude Code agent 在 GitHub 免費 Runner 的 iOS／Android 模擬器上並行測同一個 App，取代自建裝置農場；2,488 星，僅星數佐證 |
| [**ffroliva/gflow-cli**](https://github.com/ffroliva/gflow-cli) | 整合工具 | ⏳ | 2026-11-26 | MCP server／CLI 接 Google Flow，從 Claude Code 出 Veo 3.1 影片與 Nano Banana／Imagen 圖片；955 星（+289／2 天）；❓ 待查證 ⟨Q-01⟩ |
| [**session-vault.dev**](https://session-vault.dev/) | 記憶工具 | ⏳ | 2026-11-26 | Show HN（10 分）：Claude Code plugin，用自己機器產生的金鑰加密備份 session 逐字稿，避開官方預設 30 天清除；加密機制僅作者自述，未見第三方稽核 |
| [**Carry**](https://carry.md/) | 記憶工具 | ⏳ | 2026-11-25 | Show HN（26 分）：把 Gemini、ChatGPT、Claude、Grok 等對話自動備份成本機 Markdown，方便跨應用搜尋；非 Claude Code 專用，HN 單來源 |
| [**op7418/guizang-game-skill**](https://github.com/op7418/guizang-game-skill) | Skills | ⏳ | 2026-11-25 | 歸藏 Game Skill：讓 Claude Code／Codex 從零生成可玩的瀏覽器 3D 動作遊戲（three.js、單一 HTML），附 demo；506 星，與同日 4 款倉庫同時點衝榜，疑為批次快照效應 |
| [**Moh4696/open-3d-skills**](https://github.com/Moh4696/open-3d-skills) | Skills | ⏳ | 2026-11-25 | 8 個 three.js／3D 動畫網站 skill（場景生成到 60fps 錄製）；502 星，與同日其他倉庫同時點衝榜，僅星數佐證 |
| [**NahumLitvin/prismantis**](https://github.com/NahumLitvin/prismantis) | UI 工具 | ⏳ | 2026-11-25 | Claude Code 回覆外觀 mod，表格、程式碼、圖表與工具列套 15 種主題色；502 星，與同日其他倉庫同時點衝榜，僅星數佐證 |
| [**y5ez3g/facadecode**](https://github.com/y5ez3g/facadecode) | 多 Agent | ⏳ | 2026-11-22 | VS Code 多 agent 協調器，跨視窗、跨機器啟動並讓 Claude Code、Codex 等 CLI 互發訊息；515 星；11 月近乎每日有合併，但無外部多貢獻者佐證 |
| [**EL4CTEO/fast-anything**](https://github.com/EL4CTEO/fast-anything) | 工作流 | ⚡ | 2026-11-22 | HN 136 分＋GitHub：側寫找出熱點、agent 搬成 Rust、重放最多 500 筆真實呼叫驗證一致才啟用；有多版演進與具名外部貢獻者，14×–116× 加速為作者自測 |
| [**elementalsouls/Claude-BugHunter**](https://github.com/elementalsouls/Claude-BugHunter) | Skills | ⏳ | 2026-11-21 | 抓漏與紅隊用 skill 合集（82 個 skill、15 個斜線指令、681 個已揭露報告範式）；15,587 星（近 2 天 +3,372），僅星數佐證 |
| [**hridaya423/phonedriver**](https://github.com/hridaya423/phonedriver) | 整合工具 | ⏳ | 2026-11-21 | MCP 伺服器＋CLI，讓 agent 把 Android／iPhone 畫面讀成文字並操控，付款動作前先詢問；335 星，僅星數佐證 |
| [**TixXin/Fuyu**](https://github.com/TixXin/Fuyu) | UI 工具 | ⏳ | 2026-11-21 | Windows／macOS 動態島，整合通訊 App 通知並把 Claude Code／Codex 狀態與核准請求推播到手機；503 星，僅星數佐證 |
| [**avenoxai/avenoxbeyin**](https://github.com/avenoxai/avenoxbeyin) | 記憶工具 | ⏳ | 2026-11-21 | 單一指令啟動的 Obsidian＋Claude Code「AI 第二大腦」，提供跨 session 持久記憶；515 星，僅星數佐證 |
| [**threerocks/article2media**](https://github.com/threerocks/article2media) | Skills | ⏳ | 2026-11-21 | 文章或影片逐字稿一鍵轉小紅書圖文、公眾號排版與 AI 配音短影音，產出前自動驗收；517 星，僅星數佐證 |
| [**edenfunf/reelmimic**](https://github.com/edenfunf/reelmimic) | Skills | ⏳ | 2026-11-20 | 開源 2D 動畫風格克隆：餵參考影片或 YouTube 連結，Claude Code 或 Codex 重建節奏、鏡位與轉場；2,078 星，僅星數佐證 |
| [**makenotion/claude-code-notion-plugin**](https://github.com/makenotion/claude-code-notion-plugin) | 整合工具 | ⏳ | 2026-11-20 | Notion 官方帳號放出的外掛，讓 Claude Code 直接讀寫 Notion；511 星 |
| [**XSquads**](https://xsquads.ai) | 多 Agent | ⏳ | 2026-11-20 | Show HN：疊在既有訂閱上的多代理元框架，支援 Claude Code、Codex 等 harness，讓非工程背景者派任務給 AI 隊友；HN 單來源，無使用回報 |
| [**udaysharmadev/Gravitas**](https://github.com/udaysharmadev/Gravitas) | 工作流 | ⏳ | 2026-11-19 | 把 Claude Code 的「先讀檔、先規劃、再測試、拿證據才算完工」流程強制套到 Gemini 上；501 星；單一作者、無第三方採用回饋，未推薦 |
| [**nexu-io/openmotion**](https://github.com/nexu-io/openmotion) | Skills | ⏳ | 2026-11-19 | 開源影片剪輯替代品，把參考影片轉成可編輯動態圖像；近 2 天新增約 1,954 星、累計 12,737 星，增速異常，僅星數佐證 |
| [**NVIDIA/SkillEvaluator**](https://github.com/NVIDIA/SkillEvaluator) | Skills | ⏳ | 2026-11-19 | NVIDIA 官方帳號的 agent skills 評估框架：安全掃描、相容性檢查、語意重疊偵測；累計 4,067 星（近 2 天 +774），僅星數佐證 |
| [**claude-md-census**](https://concepts.laxmena.com/concepts/claude-md-census/) | 其他 | ⏳ | 2026-11-19 | Show HN：拿近 4 萬份公開 repo 的 CLAUDE.md／AGENTS.md 統計（中位約 1,379 token），可貼自己的檔案比對百分位；HN 單來源 |
| [**keepplain transcript**](https://keepplain.com/transcript) | 其他 | ⏳ | 2026-11-19 | Show HN：純瀏覽器端的 Claude Code／Codex session 檔檢視器，機密字串先在本機取代、不上傳；HN 單來源 |
| [**nanocoai/nanoclaw**](https://github.com/nanocoai/nanoclaw) | 整合工具 | ⏳ | 2026-11-18 | 自架常駐個人 AI 助理，每個 agent 跑在自己的容器，可選 Claude Code／Codex／Cursor／OpenCode 當底層，從 Slack、Telegram 等管道對話；31,121 星（2026-01 出生），僅星數佐證 |
| [**EL4CTEO/blender-skills**](https://github.com/EL4CTEO/blender-skills) | Skills | ⏳ | 2026-11-18 | Blender 5.3 工作流 Agent Skills（建模、UV、PBR、烘焙、骨架、動畫、匯出、QA）；2,187 星；與 arjun988/blender-skills 是不同帳號的兩個 repo，誰仿誰日報判不了 |
| [**orwa-mahmoud/nightshift**](https://github.com/orwa-mahmoud/nightshift) | 工作流 | ⏳ | 2026-11-18 | 讓 Cursor、Codex、Claude Code 長時間自動跑且可復原、保留狀態，列出哪些工作完成、進行中或卡住；522 星，僅星數佐證 |
| [**0xnyn/canary**](https://github.com/0xnyn/canary) | 工作流 | ⏳ | 2026-11-18 | Claude Code 專用 QA 工具：端對端測試並附螢幕錄影、console log、network HAR 與 Playwright trace；500 星；單一作者、無第三方採用回饋，未推薦 |
| [**cynicalight/NeoRead**](https://github.com/cynicalight/NeoRead) | 其他 | ⏳ | 2026-11-18 | 本機優先的 EPUB／PDF 閱讀器，含註記與雙語對照，AI 輔助走 Claude Code、Codex CLI、Kimi CLI；516 星，僅星數佐證 |
| [**RitualDev-Lab/AgentShield**](https://github.com/RitualDev-Lab/AgentShield) | 安全工具 | ⏳ | 2026-11-18 | Show HN：零依賴，替 Claude 的 shell 操作做機密遮罩與指令防火牆；HN 3 分、單一來源，無使用回報 |
| [**Terminess/terminess**](https://github.com/Terminess/terminess) | 多 Agent | ⏳ | 2026-11-18 | Show HN：harness 同時跑官方 Claude Code 與 Codex CLI 並讓兩者協作；2 個來源同日報導，無使用回報 |
| [**arjun988/blender-skills**](https://github.com/arjun988/blender-skills) | Skills | ⏳ | 2026-11-17 | 94 個 Blender 專精 skill 經 MCP 串成建模到遊戲引擎匯出的生產線，供 Cursor／Claude Code／Kiro／Codex；4,084 星（日報星數快照 11-20 為 4,471），僅星數佐證 |
| [**ChatCut-Inc/agent-plugin**](https://github.com/ChatCut-Inc/agent-plugin) | 整合工具 | ⏳ | 2026-11-17 | 影片剪輯外掛與 MCP server，Claude Code、Codex、Cursor 等共用，用對話剪片、加字幕、去冗音；1,055 星，僅星數佐證 |
| [**yuting0624/antigravity-for-claude-code**](https://github.com/yuting0624/antigravity-for-claude-code) | 多 Agent | ⏳ | 2026-11-17 | 非官方橋接：讓 Claude Code 把 Google Antigravity CLI（底層 Gemini）當子 agent 呼叫並依任務選模型；500 星，僅星數佐證 |
| [**localixai/tokendoctor**](https://github.com/localixai/tokendoctor) | 費用監測 | ⏳ | 2026-11-17 | Show HN：分析 Claude Code token 用量哪裡被浪費；HN 31 分，留言有人主張一味砍 token 會犧牲品質，單一來源 |
| [**Crosshead**](https://crosshead.sh/) | 記憶工具 | ⏳ | 2026-11-17 | Show HN：撞到用量上限或 compaction 後，讓 agent 的任務上下文與身分跨 session、跨工具保留；HN 2 分，單一來源 |
| [**Fardesk**](https://fardesk.franzai.com/) | IDE/終端 | ⏳ | 2026-11-17 | Show HN：開源 iPhone／Mac app，經自己的 Tailscale 把多台電腦的 Claude Code session 集中到手機看，不經第三方伺服器；HN 1 分 |
| [**meshapplied/goethe**](https://github.com/meshapplied/goethe) | 其他 | ⏳ | 2026-11-17 | Show HN：把有 NVIDIA GPU（Ampere 以上）的 Linux 機器變成相容 OpenAI／Anthropic API 格式的推論伺服器；HN 5 分，單一來源 |
| [**muaaz9329/cheap-ag**](https://github.com/muaaz9329/cheap-ag) | 模型路由 | ⏳ | 2026-11-17 | MCP server：便宜模型寫程式、測試結果決定變更能不能送出，宣稱讓 $20 訂閱用量延長 50 倍（量測方法未見報導）；335 星，僅星數佐證 |
| [**tuzhechen2005/opus-video-skills**](https://github.com/tuzhechen2005/opus-video-skills) | Skills | ⏳ | 2026-11-17 | Opus 5.5 專用影片製作 skill 庫，一風格一技能，逐格與分鏡皆由程式產生；525 星，僅星數佐證 |
| [**hitkeeen/blender-ai-mcp-addon**](https://github.com/hitkeeen/blender-ai-mcp-addon)**（原文已失效）** | 整合工具 | ⏳ | 2026-11-16 | Blender 的多模型 AI／MCP 外掛，含視覺化對話、場景工具與 multi-agent 工作流；近 3 天新增約 1,995 星、累計 2,123 星，增速異常，僅星數佐證 |
| [**cth9191/animate**](https://github.com/cth9191/animate) | Skills | ⏳ | 2026-11-16 | Claude Code 程式化動畫工具，產生單檔短動畫，內建 7 種風格或比對參考素材；2,054 星，僅星數佐證 |
| [**chutingyean/Agent-Cockpit**](https://github.com/chutingyean/Agent-Cockpit) | 工作流 | ⏳ | 2026-11-16 | 證據鏈白板＋MCP server，讓 research agent 的每個結論可回溯到執行紀錄與程式碼；505 星、2 個來源同日報導 |
| [**KarpelesLab/teamclaude**](https://github.com/KarpelesLab/teamclaude) | 費用監測 | ⏳ | 2026-11-16 | 把多個 Claude Max、Codex、API 金鑰帳號集中成帳號池，額度用完自動輪替；503 星，僅星數佐證，多帳號集中使用前先確認服務條款 |
| [**leeguooooo/iphone-use**](https://github.com/leeguooooo/iphone-use) | 整合工具 | ⏳ | 2026-11-16 | 讓 Claude Code 等 MCP client 經 USB 或 Wi-Fi 操作真實 iPhone（讀畫面、點擊、輸入），可回放操作流程；502 星，僅星數佐證 |
| [**tradermonty/claude-trading-skills**](https://github.com/tradermonty/claude-trading-skills) | Skills | ⏳ | 2026-11-15 | 股票與期貨交易研究 skills（市場分析、圖表、經濟日曆、篩選器）；近 8 天 +1,647 星、累計 5,324 星，僅星數佐證 |
| [**andyhuo520/digital-human-koubo**](https://github.com/andyhuo520/digital-human-koubo) | Skills | ⏳ | 2026-11-15 | 一張照片生成數字人說話影片（Renoise MCP＋5 種剪輯風格）；1,993 星，僅星數佐證 |
| [**kyy-logs/code-review-gate-skill**](https://github.com/kyy-logs/code-review-gate-skill) | 工作流 | ⏳ | 2026-11-15 | Claude Code／Codex 的可審查 code review skill：四個獨立探針、附證據發現項、由 JSON 推導的合併關卡；504 星；單一作者、無第三方採用回饋，未推薦 |
| [**Innei/ryugi**](https://github.com/Innei/ryugi) | 工作流 | ⏳ | 2026-11-15 | 讓 agent 產出物（mockup、設計文件、白板、驗證報告）可逐條留言並回送給 agent；501 星，僅星數佐證 |
| [**imraywang/ray-sticker-shop**](https://github.com/imraywang/ray-sticker-shop) | Skills | ⏳ | 2026-11-15 | 一張照片或角色圖生成風格一致的動態表情包與微信投稿素材；500 星，僅星數佐證 |
| [**baiblinocun1986/blender-ai-copilot-hub**](https://github.com/baiblinocun1986/blender-ai-copilot-hub)（原文已失效） | 整合工具 | ⏳ | 2026-11-15 | Blender 多供應商 AI 副駕駛中樞，內建 27 個受監督場景工具與 MCP server；466 星、2 個來源 |
| [**memrohq/memro**](https://github.com/memrohq/memro) | 記憶工具 | ⏳ | 2026-11-14 | Show HN：PostgreSQL＋pgvector 的持久記憶，經 MCP 讓 Claude Code、Cursor、Codex 跨 session 共享上下文；HN 單來源 |
| [**Cyberviber**](https://cyberviber.de/) | IDE/終端 | ⏳ | 2026-11-14 | Show HN：15 美元的 2.4 吋觸控螢幕，列出所有 Claude Code session 狀態、點一下切到對應終端機，靠 hook 回報；HN 單來源 |
| [**dansugc/reverse-engineer-marketing**](https://github.com/dansugc/reverse-engineer-marketing) | 其他 | ⏳ | 2026-11-14 | 貼一個連結回推對方的行銷佈局（廣告、SEO、社群、創辦人背景），CLI／MCP／本機 web 三種形式；602 星，僅星數佐證 |
| [**ythx-101/ask-search**](https://github.com/ythx-101/ask-search) | 整合工具 | ⏳ | 2026-11-14 | 給 agent 用的自架網路搜尋，CLI＋MCP 包裝 SearxNG，免 API key；540 星，僅星數佐證 |
| [**Hainrixz/open-carrusel**](https://github.com/Hainrixz/open-carrusel) | Skills | ⏳ | 2026-11-14 | 與 Claude 對話設計 Instagram 輪播圖並匯出官方尺寸 PNG（`/start` 啟動）；522 星，僅星數佐證 |
| [**kurbaitaev/ghost-editor**](https://github.com/kurbaitaev/ghost-editor) | Skills | ⏳ | 2026-11-14 | 開源 AI 影片編輯器，把未剪輯的對嘴素材剪成成品短片；516 星，僅星數佐證 |
| [**zhuyansen/agent-skills-hub**](https://github.com/zhuyansen/agent-skills-hub) | Skills | ⏳ | 2026-11-13 | 依安全等級彙整開源 Claude skills、MCP 與 agent 工具，每 8 小時刷新；502 星，安全評級為該站自評 |
| [**sun168567/cc-desk-tunnel**](https://github.com/sun168567/cc-desk-tunnel) | 整合工具 | ⏳ | 2026-11-13 | 桌面客戶端驅動雲端 Claude Code，經反向隧道把執行環境接回自己的 Windows 電腦；500 星，僅星數佐證 |
| [**zhuyansen/awesome-claude-video-skills**](https://github.com/zhuyansen/awesome-claude-video-skills) | Skills | ⏳ | 2026-11-13 | 讓 coding agent 製作影片的 skills 與工具清單，依類型整理 180 個 repo 並標安全等級；2,012 星，僅星數佐證 |
| [**aa1143/NamiAgent**](https://github.com/aa1143/NamiAgent) | 其他 | ⏳ | 2026-11-13 | 零基礎 AI Agent 教程，也是能在本機跑的 agent（讀寫檔、指令、MCP、長期記憶）；517 星，僅星數佐證 |
| [**FrigadeHQ/yogurt**](https://github.com/FrigadeHQ/yogurt) | 其他 | ⚡ | 2026-11-12 | HN 282 分：MIT 授權桌面 app，用本機小模型轉錄與摘要會議，錄音與逐字稿不離開電腦 |
| [**pingdotgg/t3code**](https://github.com/pingdotgg/t3code) | IDE/終端 | ⚡ | 2026-11-12 | 從電腦或手機控制 Claude Code、Codex 等工具；59,278 星、10,774 forks、issues 往來充足（11-14 查） |
| [**devswha/ovis**](https://github.com/devswha/ovis) | IDE/終端 | ⏳ | 2026-11-12 | herdr 的免費開源瀏覽器與手機 client，含 agent 對話、即時終端、SSH 與網頁推播；2,047 星、285 forks（11-14 查）；12-03 日報再列 2,309 星 |
| [**janestreet/agent_skills**](https://github.com/janestreet/agent_skills) | Skills | ⏳ | 2026-11-12 | Jane Street 公開的 agent skills 集合；近 2 天新增 4,049 星、累計 7,512 星，增速異常，僅星數佐證 |
| [**Balance0014/claude-code-claim-check**](https://github.com/Balance0014/claude-code-claim-check) | 工作流 | ⏳ | 2026-11-12 | dev.to 第一手：Stop hook 在 agent 宣稱「fixed」「tests pass」卻無證據時退回一次；作者自測數字，無第三方回報 |
| [**tiagovilasboas/downshift-ai**](https://github.com/tiagovilasboas/downshift-ai) | 費用監測 | ⏳ | 2026-11-12 | dev.to 第一手：Go 工具先壓縮指令輸出、再依政策為 subagent 選模型；4 星（11-14 查），省多少額度尚未量測 |
| [**nodo-labs-uk/attention-queue**](https://github.com/nodo-labs-uk/attention-queue) | IDE/終端 | ⏳ | 2026-11-11 | Show HN（Aq）：用 hooks 把等你輸入的 Claude Code session 排進注意力佇列；HN 19 分、2 個來源，10 星（11-14 查）（2026-11-11 首見，此後未見後續報導） |
| [**Mimzie**](https://mimzie.com/) | 其他 | ⏳ | 2026-11-11 | Show HN：不綁廠商的桌面工作區，原生 CLI 跑 ChatGPT、Claude、Gemini、Grok；HN 單來源（2026-11-11 首見，此後未見後續報導） |
| [**phuryn/product-engineering**](https://github.com/phuryn/product-engineering) | Skills | ⏳ | 2026-11-11 | 44 個 agent skills，涵蓋決定做什麼、實作、第二模型審查到發布；523 星，僅星數佐證（2026-11-11 首見，此後未見後續報導） |
| [**obsidianmd/obsidian-skills**](https://github.com/obsidianmd/obsidian-skills) | Skills | ⏳ | 2026-11-11 | 教 agent 使用 Obsidian CLI 與 Markdown、Bases、JSON Canvas；51,669 星（2026-01 出生），僅星數佐證（2026-11-11 首見，此後未見後續報導） |
| [**Dodaios/ste80-humanizer**](https://github.com/Dodaios/ste80-humanizer) | 其他 | ⚡ | 2026-11-10 | Show HN：以 ASD-STE100 寫法去 AI 腔；HN 102 分，2 個來源；留言稱 Opus／Fable 不遵守 STE 全域指示、Sonnet 遵守 |
| [**riponcm/projectmem**](https://github.com/riponcm/projectmem) | 記憶工具 | ⏳ | 2026-11-10 | 記錄問題、嘗試、修法與決策，agent 重複已失敗做法前先警告；本機、內建 MCP；879 星，僅星數佐證（2026-11-10 首見，此後未見後續報導） |
| [**krakenfx/kraken-cli**](https://github.com/krakenfx/kraken-cli) | 整合工具 | ⏳ | 2026-11-10 | Kraken 命令列工具，內建 MCP server，可在終端或 agent 中交易並提供紙上交易；807 星，僅星數佐證（2026-11-10 首見，此後未見後續報導） |
| [**yicheng47/runner**](https://github.com/yicheng47/runner) | 多 Agent | ⏳ | 2026-11-10 | 讓 Claude Code、Codex、Copilot CLI 與 pi 在同一任務協作，各保留自己的終端介面；515 星、36 forks（11-14 查）（2026-11-10 首見，此後未見後續報導） |
| [**Thrum**](https://thrum.team/) | 多 Agent | ⏳ | 2026-11-09 | Show HN：讓 Claude Code、Codex 等 agent 當一個團隊協作；原為開源、5 月起商業化；HN 單來源（2026-11-09 首見，此後未見後續報導） |
| [**toolshed**](https://toolshed.run) | 整合工具 | ⏳ | 2026-11-09 | Show HN：終端介面一處管理 Claude Code 與 Codex 共用的 MCP server，憑證存系統 keychain；HN 單來源（2026-11-09 首見，此後未見後續報導） |
| [**microsoft/win-dev-skills**](https://github.com/microsoft/win-dev-skills) | Skills | ⏳ | 2026-11-08 | Microsoft 官方帳號發布的 Windows 應用開發外掛集，Copilot、Claude Code、Codex 共用；501 星（2026-11-08 首見，此後未見後續報導） |
| [**Sentient**](https://nosaka.ai/sentient/) | 安全工具 | ⏳ | 2026-11-08 | Show HN：開源、全本機，在 agent 動作發生前先看清它要做什麼並可攔下；HN 單來源，無使用回報（2026-11-08 首見，此後未見後續報導） |
| [**j-asefa/loop**](https://github.com/j-asefa/loop)（原文已失效） | IDE/終端 | ⏳ | 2026-11-08 | Show HN：把本機 coding agent 的結果整理成手機可捲動的動態牆，不需帳號、不經伺服器；HN 單來源（2026-11-08 首見，此後未見後續報導） |
| [**OpenMontageInc/OpenMontage**](https://github.com/OpenMontageInc/OpenMontage) | Skills | ⏳ | 2026-11-08 | agent 驅動的開源影片製作系統：12 套流程、百餘工具、700 多個 skill 與知識檔；78,559 星，僅星數佐證（2026-11-08 首見，此後未見後續報導） |
| [**nateherkai/roast-room**](https://github.com/nateherkai/roast-room) | Skills | ⏳ | 2026-11-07 | 讓七位虛擬顧問（貝佐斯、Paul Graham、Buffett 等風格）圍桌辯論你的商業決策；1,963 星，僅星數佐證（2026-11-07 首見，此後未見後續報導） |
| [**AFK-surf/Comma**](https://github.com/AFK-surf/Comma) | 其他 | ⏳ | 2026-11-07 | 開源、可自架的常駐 agent，具瀏覽器操作與遠端操控，相容 Codex 與 Claude Code；524 星，僅星數佐證（2026-11-07 首見，此後未見後續報導） |
| [**ooiyeefei/ccc**](https://github.com/ooiyeefei/ccc) | 其他 | ⏳ | 2026-11-07 | Claude Code CLI 的自訂外掛集合；500 星，僅星數佐證（2026-11-07 首見，此後未見後續報導） |
| [**with-pebbly/aseprite-ai-artist**](https://github.com/with-pebbly/aseprite-ai-artist) | 整合工具 | ⏳ | 2026-11-06 | MCP server，讓 agent 在已開啟的 Aseprite 視窗直接畫像素圖；617 星，僅星數佐證（2026-11-06 首見，此後未見後續報導） |
| [**ericrisco/rsc-harness**](https://github.com/ericrisco/rsc-harness) | 其他 | ⏳ | 2026-11-06 | meta-harness：補長期記憶、資料庫存取與防弄壞 repo 的防護，支援 15 種以上 agent；518 星，僅星數佐證（2026-11-06 首見，此後未見後續報導） |
| [**ctoldigital/axuse**](https://github.com/ctoldigital/axuse) | 整合工具 | ⏳ | 2026-11-05 | MCP server：用 CDP 讀 accessibility tree 取代截圖迴圈，相容多種 harness；804 星（11-20 查），多位貢獻者持續提交 |
| [**gauge-sh/gauge-cli**](https://github.com/gauge-sh/gauge-cli) | 工作流 | ⏳ | 2026-11-05 | Show HN：開源 CLI，針對 coding agent 遞迴改善文件，本地執行免帳號；HN 40 分，單一來源（2026-11-05 首見，此後未見後續報導） |
| [**liguobao/ds-harness-remote**](https://github.com/liguobao/ds-harness-remote) | 整合工具 | ⏳ | 2026-11-05 | P2P 端到端加密，讓 PC、手機與網頁連回本機的 Claude Code、Codex 等工作區；1,930 星，僅星數佐證（2026-11-05 首見，此後未見後續報導） |
| [**DenisSergeevitch/ex-ussr-kinship-research**](https://github.com/DenisSergeevitch/ex-ussr-kinship-research) | Skills | ⏳ | 2026-11-05 | 幫 agent 查前蘇聯地區族譜的 skill，整合教會、民事、軍事與鎮壓紀錄；1,959 星，僅星數佐證（2026-11-05 首見，此後未見後續報導） |
| [**Graphicle-AI/graphicle**](https://github.com/Graphicle-AI/graphicle) | 記憶工具 | ⏳ | 2026-11-04 | 單一 Rust 程式為 coding agent 建程式碼關聯圖與記憶層，相容 Claude Code、Codex、Cursor；501 星，僅星數佐證（2026-11-04 首見，此後未見後續報導） |
| [**Appllama/appllama-skills**](https://github.com/Appllama/appllama-skills) | Skills | ⏳ | 2026-11-04 | 把高營收 app 的設計模式轉成原生品質行動畫面的 skills；4,795 星，近 8 天 +1,413，僅星數佐證（2026-11-04 首見，此後未見後續報導） |
| [**elvarofficial/teardown**](https://github.com/elvarofficial/teardown) | Skills | ⏳ | 2026-11-04 | 把任何機器轉成可拆解檢視的 3D 模擬器；1,869 星，僅星數佐證（2026-11-04 首見，此後未見後續報導） |
| [**XiaoyeCodes/code-animation-prompts**](https://github.com/XiaoyeCodes/code-animation-prompts) | Skills | ⏳ | 2026-11-04 | 341 種程式碼動畫風格提示詞與離線挑選器，可一鍵匯入並輸出 HTML 影片；517 星，僅星數佐證（2026-11-04 首見，此後未見後續報導） |
| [**ceorkm/mobile-app-ui-design**](https://github.com/ceorkm/mobile-app-ui-design) | Skills | ⏳ | 2026-11-04 | 行動應用 UI／UX 設計 skill；501 星，僅星數佐證（2026-11-04 首見，此後未見後續報導） |
| [**aaitor/skill-video-studio**](https://github.com/aaitor/skill-video-studio) | Skills | ⚡ | 2026-11-03 | 串接瀏覽器與終端，自動產出附配音與多語字幕的產品示範影片；HN 113 分，HN 與 HN Repo Bridge 兩個來源 |
| [**proffesor-for-testing/agentic-qe**](https://github.com/proffesor-for-testing/agentic-qe) | 工作流 | ⏳ | 2026-11-03 | 為 Claude Code 設計的開源 QA／QE 平台，提供測試專職 agent 與 skill；522 星，僅星數佐證（2026-11-03 首見，此後未見後續報導） |
| [**baocode-dev/baocode**](https://github.com/baocode-dev/baocode) | UI 工具 | ⏳ | 2026-11-03 | Claude Code CLI 的圖形化介面；519 星，僅星數佐證（2026-11-03 首見，此後未見後續報導） |
| [**mochiiwuff/capri-desktop**](https://github.com/mochiiwuff/capri-desktop) | IDE/終端 | ⏳ | 2026-11-03 | 桌面小工具，即時旁白講述 Claude Code 目前在做什麼；517 星，僅星數佐證（2026-11-03 首見，此後未見後續報導） |
| [**victorcarrico/arvre**](https://github.com/victorcarrico/arvre) | IDE/終端 | ⏳ | 2026-11-02 | Show HN：終端圖形化檢視 Claude Code 的 session 與 fork 分支；作者自述週末個人專案，HN 1 分（2026-11-02 首見，此後未見後續報導） |
| [**mgantlett/nomos**](https://github.com/mgantlett/nomos) | 安全工具 | ⏳ | 2026-11-02 | Show HN：28MB 靜態 Go binary，擋 agent 用刪測試、回傳假值、改規格讓編譯過關；HN 單來源，無使用回報（2026-11-02 首見，此後未見後續報導） |
| [**Dhananjay-JSR/intent-lens**](https://github.com/Dhananjay-JSR/claude-mods/tree/main/plugins/intent-lens) | 安全工具 | ⏳ | 2026-11-02 | Show HN：Claude Code 外掛，執行前用一行白話說明要做什麼，`rm -rf`、強推整行變紅；預設不額外呼叫模型（2026-11-02 首見，此後未見後續報導） |
| [**mksglu/context-mode**](https://github.com/mksglu/context-mode) | 搜尋/診斷 | ⏳ | 2026-11-02 | 本機沙箱＋SQLite FTS5，把工具輸出留在 context 外，宣稱省 99%；33,266 星，11-18 仍有真人 commit |
| [**altsang/claude-tandem**](https://github.com/altsang/claude-tandem) | 工作流 | ⏳ | 2026-11-02 | Show HN：管理多組 Claude 帳號與 profile，並在多台 Mac／iPhone 間搬移 session 狀態；HN 單來源（2026-11-02 首見，此後未見後續報導） |
| [**Smalt**](https://getsmalt.com/) | 其他 | ⏳ | 2026-11-02 | Show HN：macOS 語音操作 Claude Code，說話下指令、聽語音回覆；HN 單來源（2026-11-02 首見，此後未見後續報導） |
| [**patch-gg/pixelfx**](https://github.com/patch-gg/pixelfx) | Skills | ⏳ | 2026-11-01 | 244 種像素藝術特效各為一小段程式碼，附 Claude Code skill 供自製新特效；2,351 星，僅星數佐證（2026-11-01 首見，此後未見後續報導） |
| [**actionow-ai/vvv**](https://github.com/actionow-ai/vvv) | Skills | ⏳ | 2026-11-01 | 可編輯影片範本打包成 Agent Skill，一次製作跨 25 款以上 coding agent 重用；510 星，僅星數佐證（2026-11-01 首見，此後未見後續報導） |
| [**jnMetaCode/ai-shortfilm-prompts**](https://github.com/jnMetaCode/ai-shortfilm-prompts) | Skills | ⏳ | 2026-11-01 | 把任意想法轉成電影分鏡提示詞的 Claude Code skill；506 星，僅星數佐證（2026-11-01 首見，此後未見後續報導） |
| [**Kuldeep-045/agent-arcade**](https://github.com/Kuldeep-045/agent-arcade) | 其他 | ⏳ | 2026-10-31 | Show HN：等 Claude Code／Codex 跑完時玩的終端小遊戲，agent 一完成就暫停；HN 單來源（2026-10-31 首見，此後未見後續報導） |
| [**kajisho5/ffmpeg-skill**](https://github.com/kajisho5/ffmpeg-skill) | Skills | ⏳ | 2026-10-30 | 42 個 FFmpeg 操作包成機器可讀合約＋MCP server，全離線，可接 Claude Code、Cursor、Codex；4,078 星，僅星數佐證（2026-10-30 首見，此後未見後續報導） |
| [**YizhengWw/HachimoDock**](https://github.com/YizhengWw/HachimoDock) | IDE/終端 | ⏳ | 2026-10-30 | 桌面寵物小工具，依 Claude Code session 狀態顯示思考、打字、睡著等動畫；517 星，僅星數佐證（2026-10-30 首見，此後未見後續報導） |
| [**itechmeat/open-second-brain**](https://github.com/itechmeat/open-second-brain) | 記憶工具 | ⏳ | 2026-10-30 | 給 Hermes Agent 用的本機優先記憶，常駐 Obsidian vault，有 Claude Code 轉接器與通用 MCP；500 星，僅星數佐證（2026-10-30 首見，此後未見後續報導） |
| [**overflowy/claude-scrub**](https://github.com/overflowy/claude-scrub) | 安全工具 | ⏳ | 2026-10-29 | Show HN：清除本機 Claude Code 歷史紀錄中殘留的機密內容；HN 1 分，單一來源（2026-10-29 首見，此後未見後續報導） |
| [**oil-oil/oil-ui**](https://github.com/oil-oil/oil-ui) | Skills | ⏳ | 2026-10-29 | UI 設計 skill：探索多個設計方向並排比較，再對照真實畫面截圖修正；2,496 星，僅星數佐證（2026-10-29 首見，此後未見後續報導） |
| [**AeternaLabsHQ/pullmd**](https://github.com/AeternaLabsHQ/pullmd) | 整合工具 | ⏳ | 2026-10-29 | 自架 URL／檔案轉 Markdown 服務，提供 PWA、REST、MCP 與 Claude Code skill 介面；511 星，僅星數佐證（2026-10-29 首見，此後未見後續報導） |
| [**dragonked2/alphacode**](https://github.com/dragonked2/alphacode) | 其他 | ⏳ | 2026-10-29 | MIT 授權 Rust coding agent，內建免費模型，也可接 Claude、GPT、Gemini、Ollama 等 50 種以上；503 星，僅星數佐證（2026-10-29 首見，此後未見後續報導） |
| [**410979729/scope-recall-hermes**](https://github.com/410979729/scope-recall-hermes) | 記憶工具 | ⏳ | 2026-10-29 | 本機長期記憶，單一 SQLite 儲存、來源可追溯，可檢視修正刪除；支援 Hermes、Codex、Claude Code；500 星，僅星數佐證（2026-10-29 首見，此後未見後續報導） |
| [**IdoGol24/weir**](https://github.com/IdoGol24/weir) | 安全工具 | ⏳ | 2026-10-28 | Show HN：對自建 agent 植入假憑證，觀測是否外流到 telemetry、log 或對外請求；HN 3 分，單一來源（2026-10-28 首見，此後未見後續報導） |
| [**Nekot**](https://jeman.net/nekot/) | 費用監測 | ⏳ | 2026-10-28 | Show HN：iPhone app，在 Claude Code 用量即將觸頂前主動提醒；HN 1 分，單一來源，無使用回報（2026-10-28 首見，此後未見後續報導） |
| [**t3dotgg/tstack**](https://github.com/t3dotgg/tstack) | Skills | ⏳ | 2026-10-28 | 作者每天在用的一批 agent skills，相容 Claude Code 與 Codex；2,199 星，僅星數佐證（2026-10-28 首見，此後未見後續報導） |
| [**helloianneo/awesome-claude-code-skills**](https://github.com/helloianneo/awesome-claude-code-skills) | Skills | ⏳ | 2026-10-28 | Claude Code Skills／Agents／Plugins 精選合集，依場景分類並標示推薦等級；500 星，僅星數佐證（2026-10-28 首見，此後未見後續報導） |
| [**FrigadeHQ/hob**](https://github.com/FrigadeHQ/hob) | 其他 | ⚡ | 2026-10-27 | HN 158 分：開源、完全離線的桌面 app，檔案操作體驗比照 Claude 桌面版，模型改在本機跑；僅網頁搜尋與自加 MCP 會連網 |
| [**Vincentwei1021/anything2explainer**](https://github.com/Vincentwei1021/anything2explainer) | Skills | ⏳ | 2026-10-27 | 輸入主題自動產生講解影片的 skill；2,783 星，僅星數佐證（2026-10-27 首見，此後未見後續報導） |
| [**oil-oil/oil-motion**](https://github.com/oil-oil/oil-motion) | Skills | ⏳ | 2026-10-27 | 網頁滾動與滑鼠互動動畫 skill；2,698 星，僅星數佐證（2026-10-27 首見，此後未見後續報導） |
| [**EricTechPro/super-board**](https://github.com/EricTechPro/super-board) | 工作流 | ⏳ | 2026-10-27 | 建置→QA→審查全自動跑的 GitHub Project 迴圈；521 星，僅星數佐證（2026-10-27 首見，此後未見後續報導） |
| [**voidcraft-dev/memory-forge-rs**](https://github.com/voidcraft-dev/memory-forge-rs) | 記憶工具 | ⏳ | 2026-10-27 | 可視化編輯 AI 對話記憶的本機工具；500 星，僅星數佐證（2026-10-27 首見，此後未見後續報導） |
| [**codesstar/loci**](https://github.com/codesstar/loci) | 記憶工具 | ⏳ | 2026-10-26 | Claude Code 用的持久記憶與多專案協調工具；501 星，僅星數佐證（2026-10-26 首見，此後未見後續報導） |
| [**codeswithroh/tastemaker**](https://github.com/codeswithroh/tastemaker) | Skills | ⏳ | 2026-10-26 | 用參考圖與開發者個人品味校正 AI 生成介面的 skill；500 星，僅星數佐證（2026-10-26 首見，此後未見後續報導） |
| [**kanaworksai-hue/audio-studio-mcp**](https://github.com/kanaworksai-hue/audio-studio-mcp) | 整合工具 | ⏳ | 2026-10-26 | 本機 AI 配樂與音效 MCP server；501 星，僅星數佐證（2026-10-26 首見，此後未見後續報導） |
| [**dagoSte/squadra**](https://github.com/dagoSte/squadra) | 多 Agent | ⏳ | 2026-10-25 | 協調 Claude、Codex、Cursor 多視窗共享任務與審查；524 星，僅星數佐證（2026-10-25 首見，此後未見後續報導） |
| [**artokun/comfyui-mcp**](https://github.com/artokun/comfyui-mcp) | 整合工具 | ⏳ | 2026-10-25 | ComfyUI 的 agent 原生控制平面／MCP server；862 星，僅星數佐證（2026-10-25 首見，此後未見後續報導） |
| [**Perch**](https://perchfocus.com/) | IDE/終端 | ⏳ | 2026-10-25 | Show HN：整理 Claude Code 多 session 的 Mac 小工具；HN 僅 1–2 分，單一來源（2026-10-25 首見，此後未見後續報導） |
| [**Corgi**](https://corgi.computer/) | IDE/終端 | ⚡ | 2026-10-24 | Show HN：統一管理 Codex、Claude Code、Pi 多組 session 的 agent／終端多工器，含搜尋恢復與 inline 用量追蹤；HN 104 分、2 個來源 |
| [**Nanako0129/syrtis**](https://github.com/Nanako0129/syrtis) | 費用監測 | ⏳ | 2026-10-24 | macOS 選單列 token 用量／配額監控，原生 Swift，本地追蹤 Claude Code、Codex、Cursor 等 25 種以上 agent；501 星，僅星數佐證（2026-10-24 首見，此後未見後續報導） |
| [**rbartoli/agent-usage-guard**](https://github.com/rbartoli/agent-usage-guard) | 費用監測 | ⏳ | 2026-10-23 | Show HN：Claude Code mod，快取過期時提示先壓縮、用量逾 80% 擋下生子 agent；作者自測單次爆量從 365 降到 27（2026-10-23 首見，此後未見後續報導） |
| [**nick-vels/skills**](https://github.com/nick-vels/skills) | Skills | ⏳ | 2026-10-23 | 只描述想做什麼，skill 就詢問延伸方向、自動寫規格拆任務、實作後對照原始需求檢查，附即時進度儀表板；523 星，僅星數佐證（2026-10-23 首見，此後未見後續報導） |
| [**Masriyan/Claude-Code-CyberSecurity-Skill**](https://github.com/Masriyan/Claude-Code-CyberSecurity-Skill) | Skills | ⏳ | 2026-10-23 | 22 個資安專用 skills：攻防、逆向、威脅情報、CSOC 自動化、AI/LLM 安全、GRC 與供應鏈安全；503 星，僅星數佐證（2026-10-23 首見，此後未見後續報導） |
| [**witchan/ios-mcp**](https://github.com/witchan/ios-mcp) | 整合工具 | ⏳ | 2026-10-23 | 讓 Claude、Codex、Cursor 看懂並操作 iPhone 的 MCP server：UI 樹、元素定位、截圖與 OCR、點擊滑動、輸入與日誌；691 星（2026-10-23 首見，此後未見後續報導） |
| [**cheaper-inference/OmniRoute**](https://github.com/cheaper-inference/OmniRoute) | 模型路由 | ⏳ | 2026-10-22 | MIT 授權 AI gateway，單一端點接 375 家供應商、逾 1,400 款模型，含配額感知自動備援；79,703 星，僅星數（2026-10-22 首見，此後未見後續報導） |
| [**omnara-ai/omnara**](https://github.com/omnara-ai/omnara) | 多 Agent | ⚡ | 2026-10-21 | Show HN：Claude Managed Agents 的開源替代，一次 API 呼叫建立 agent，由它代管執行迴圈、沙盒、密鑰與權限，狀態存 Postgres；HN 98 分，4 個獨立管道報導，尚無使用回報 |
| [**Respan**](https://news.ycombinator.com/item?id=50167583) | 模型路由 | ⏳ | 2026-10-21 | Launch HN（YC W24）：Rust 寫的開源 AI gateway，以外掛為核心架構；HN 52 分、20 則留言（2026-10-21 首見，此後未見後續報導） |
| [**raine/claude-history**](https://github.com/raine/claude-history) | 記憶工具 | ⏳ | 2026-10-21 | 模糊搜尋自己的 Claude Code 對話歷史；519 星（2026-10-21 首見，此後未見後續報導） |
| [**wangjohn/agent-archive**](https://github.com/wangjohn/agent-archive) | 工作流 | ⏳ | 2026-10-20 | Show HN：Claude Code 與 Codex 的跨裝置 session 交接與備份；HN 單來源（2026-10-20 首見，此後未見後續報導） |
| [**gojko/lights-on-software-factory**](https://github.com/gojko/lights-on-software-factory) | 多 Agent | ⏳ | 2026-10-20 | Show HN：Claude Code 的「軟體工廠」編排器樣板，作者自稱比純 Claude 工作流省約 80% token（單一自述，未覆核）；HN 單來源（2026-10-20 首見，此後未見後續報導） |
| [**sudoprivacy/sudocode**](https://github.com/sudoprivacy/sudocode) | IDE/終端 | ⏳ | 2026-10-19 | Rust 終端原生 CLI 編碼 agent，強調可管線串接、保留終端捲動紀錄，作者稱因 Claude Code 偏向非工程使用者而另起爐灶；500 星（2026-10-19 首見，此後未見後續報導） |
| [**ericlitman/open-pstack**](https://github.com/ericlitman/open-pstack) | 整合工具 | ⏳ | 2026-10-19 | 把 Cursor 的 pstack 移植給 Claude Code 與 Codex 並追蹤上游更新（與 pstack-claude 同類）；500 星（2026-10-19 首見，此後未見後續報導） |
| [**soumatheusgomes/vibe-coding-toolkit**](https://github.com/soumatheusgomes/vibe-coding-toolkit) | 工作流 | ⏳ | 2026-10-19 | Claude Code 外掛＋子代理協作＋品質關卡的工具箱，取材自真實正式環境專案；1,701 星（2026-10-19 首見，此後未見後續報導） |
| [**syncable-dev/memtrace-public**](https://github.com/syncable-dev/memtrace-public) | 記憶工具 | ⏳ | 2026-10-18 | 為 coding agent 設計的結構化記憶，用雙時態圖儲存狀態、MCP-native、不呼叫任何 LLM；500 星（2026-10-18 首見，此後未見後續報導） |
| [**Folkbench/folkbench**](https://github.com/Folkbench/folkbench) | 費用監測 | ⏳ | 2026-10-18 | 開源 AI API 中轉站評測與切換工具，實測各家可用率、延遲與價格，可用於 Claude Code／Codex；1,639 星（2026-10-18 首見，此後未見後續報導） |
| [**OpenMinis/iCTRL**](https://github.com/OpenMinis/iCTRL) | 整合工具 | ⏳ | 2026-10-18 | 基於 XCUITest 的 iOS/iPadOS 自動化，讓 agent 經加密 JSON-RPC 遠端操作手機；504 星（2026-10-18 首見，此後未見後續報導） |
| [**Zen4-bit/Proxima**](https://github.com/Zen4-bit/Proxima) | 整合工具 | ⏳ | 2026-10-17 | Multi-AI MCP server，讓 ChatGPT、Claude、Gemini、Perplexity 共用同一套 coding 工具；1,197 星（2026-10-17 首見，此後未見後續報導） |
| [**DayuanJiang/next-ai-draw-io**](https://github.com/DayuanJiang/next-ai-draw-io) | 整合工具 | ⏳ | 2026-10-16 | 用對話畫與編輯 draw.io 流程圖，有網頁版、桌面版與供 Claude Code、Cursor、Codex、VS Code 用的 MCP server；36,275 星，僅星數佐證（2026-10-16 首見，此後未見後續報導） |
| [**mukul975/cve-mcp-server**](https://github.com/mukul975/cve-mcp-server) | 整合工具 | ⏳ | 2026-10-16 | MCP server，經 21 個 API 提供 27 項資安情報工具（CVE、EPSS、CISA KEV、MITRE ATT&CK、Shodan、VirusTotal）；1,624 星（2026-10-16 首見，此後未見後續報導） |
| [**Klaster1/vscode-bridge-for-claude-code**](https://github.com/Klaster1/vscode-bridge-for-claude-code) | IDE/終端 | ⏳ | 2026-10-15 | Show HN：VS Code 擴充套件加 Claude CLI 整合，補上傳送編輯器選取內容、提供編輯器 context、呼叫 VS Code 指令與檔案連結四個缺口；HN 單來源（2026-10-15 首見，此後未見後續報導） |
| [**LuisPCFialho/claude-fuel-gauge**](https://github.com/LuisPCFialho/claude-fuel-gauge) | 費用監測 | ⏳ | 2026-10-14 | Show HN：讓 Claude Code 讀自己的用量上限、到 95% 主動停手；是自動煞車不是提醒，HN 單來源（2026-10-14 首見，此後未見後續報導） |
| [**Parsimony**](https://parsimony.lasu.dev/) | 其他 | ⏳ | 2026-10-14 | Show HN：開源 benchmark，衡量 AI 模型解題時額外多寫了多少程式碼而非只看解題率；HN 72 分（2026-10-14 首見，此後未見後續報導） |
| [**wheresryan22/anatomy**](https://github.com/wheresryan22/anatomy) | Skills | ⏳ | 2026-10-13 | 畫互動式等角機械示意圖的 skill，可選配 WebGL 著色；近 2 天暴增 5,899 星、累計 7,894 星，增速異常，僅星數佐證（2026-10-13 首見，此後未見後續報導） |
| [**lemomo-ai/lemo-opuscar**](https://github.com/lemomo-ai/lemo-opuscar) | Skills | ⏳ | 2026-10-13 | 純程式碼（不用影片模型）產生短片的 skill，附 43 種影片風格提示詞；2,159 星（2026-10-13 首見，此後未見後續報導） |
| [**MemTensor/memmy-agent**](https://github.com/MemTensor/memmy-agent) | 記憶工具 | ⏳ | 2026-10-13 | 讓 Claude Code、Codex、OpenClaw 等多個 agent 共用同一份使用者可控的長期記憶；2,095 星（2026-10-13 首見，此後未見後續報導） |
| [**josefchen/muster**](https://github.com/josefchen/muster) | IDE/終端 | ⏳ | 2026-10-13 | Show HN：Mac 選單列切換器，把多個 coding agent 依等待中／執行中／剛完成分類，可直接核准或拒絕請求；HN 單來源（2026-10-13 首見，此後未見後續報導） |
| [**AGGIB/Stroq**](https://github.com/AGGIB/Stroq) | 安全工具 | ⏳ | 2026-10-13 | Show HN：掃描 Claude Code、Codex、Cursor 的 session 記錄找出意外留下的 API 金鑰，自架、不上傳；HN 單來源（2026-10-13 首見，此後未見後續報導） |
| [**bhurghundii/vibecheck.dev**](https://github.com/bhurghundii/vibecheck.dev) | 工作流 | ⏳ | 2026-10-13 | Show HN：自架 GitHub merge gate，檢查 PR 作者是否真的理解自己或 AI 寫的程式碼，支援 BYOK Anthropic；HN 單來源（2026-10-13 首見，此後未見後續報導） |
| [**danyuchn/asd-ste100-skill**](https://github.com/danyuchn/asd-ste100-skill) | Skills | ⏳ | 2026-10-12 | 把 ASD-STE100 簡化技術英文規則做成 skill，讓 agent 溝通用詞更精確；4,684 星，僅星數佐證（2026-10-12 首見，此後未見後續報導） |
| [**EpicGames/unreal-engine-skills-for-claude-code-plugin**](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin) | Skills | ⏳ | 2026-10-12 | Epic Games 官方帳號釋出的 Unreal Engine skills，供 Claude Code 外掛使用；527 星（2026-10-12 首見，此後未見後續報導） |
| [**karanb192/awesome-claude-code-mods**](https://github.com/karanb192/awesome-claude-code-mods) | 安全工具 | ⏳ | 2026-10-12 | 社群整理的 Claude Code mods（function hooks）目錄，逐一列出每個 mod 能讀、寫、執行或對外送出什麼；526 星（2026-10-12 首見，此後未見後續報導） |
| [**Airlock**](https://airlock.sorrel.systems) | 安全工具 | ⏳ | 2026-10-12 | Show HN：讓 Claude Code 等 agent 在 macOS 虛擬機執行，改動帶回專案前列出跑過的指令與動過的檔案，可限制或關閉網路；HN 單來源（2026-10-12 首見，此後未見後續報導） |
| [**agustind/dbjoy**](https://github.com/agustind/dbjoy) | 整合工具 | ⏳ | 2026-10-12 | Show HN：開源 macOS 原生 PostgreSQL 客戶端，內建 AI agent 與 MCP server，讓 Claude Code 直接存取資料庫；HN 單來源（2026-10-12 首見，此後未見後續報導） |
| [**SaarthurR/atticus-mac**](https://github.com/SaarthurR/atticus-mac) | 整合工具 | ⏳ | 2026-10-12 | Show HN：macOS 按住說話語音助理，簡單操作本機處理，複雜任務經 `claude -p` 用既有訂閱執行；HN 36 分、同日兩個討論串（2026-10-12 首見，此後未見後續報導） |
| [**Littleguys**](https://littleguys.hervalicio.us) | IDE/終端 | ⏳ | 2026-10-11 | Show HN：Mac 選單列顯示 Claude Code、Codex、Gemini 等 agent 的狀態、訊息與待審核指令；同日兩個 HN 討論串（2026-10-11 首見，此後未見後續報導） |
| [**zeronsh/zeron**](https://github.com/zeronsh/zeron) | 多 Agent | ⏳ | 2026-10-11 | 面向 Claude Code、Codex、Cursor、Devin 等的原生 coding agent 控制平面；24 小時內 3,158 星，僅星數佐證（2026-10-11 首見，此後未見後續報導） |
| [**Muvon/octocode**](https://github.com/Muvon/octocode) | 搜尋/診斷 | ⏳ | 2026-10-11 | 單一 Rust 執行檔提供語意搜尋、知識圖譜與內建 MCP server，讓任何 MCP client 結構化理解程式碼庫；505 星（2026-10-11 首見，此後未見後續報導） |
| [**nateherkai/scroll-craft**](https://github.com/nateherkai/scroll-craft) | Skills | ⏳ | 2026-10-10 | 產生滾動視差網站的 agent skill，另有 Claude Code plugin 版；24 小時內 3,027 星，僅星數佐證（2026-10-10 首見，此後未見後續報導） |
| [**franzenzenhofer/big-arrow-on-the-screen**](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | 其他 | ⚡ | 2026-10-09 | 讓 AI agent 在螢幕上疊畫大箭頭、方框與文字；HN 278 分、2 個來源同日轉載，討論焦點是疊加層若能蓋住按鈕，也可能被用來誤導使用者按下權限彈窗 |
| [**zhikunqingtao/zhikuncode**](https://github.com/zhikunqingtao/zhikuncode) | 工作流 | ⏳ | 2026-10-09 | 開源 Codex／Claude Code／Cursor 增強版，CLI 與 Web UI 雙入口、可直連千問／DeepSeek、資料不離開自架伺服器；513 星（2026-10-09 首見，此後未見後續報導） |
| [**Vincentwei1021/mg-styles-15**](https://github.com/Vincentwei1021/mg-styles-15) | Skills | ⏳ | 2026-10-09 | 15 種動態設計風格，皆由 Claude Opus 5.5 單一提示直接寫程式生成，附影片與完整原始提示；550 星（2026-10-09 首見，此後未見後續報導） |
| [**hashgraph-online/awesome-ai-plugins**](https://github.com/hashgraph-online/awesome-ai-plugins) | Skills | ⏳ | 2026-10-08 | 給 Claude Code、Codex、Gemini 等助理用的外掛精選清單；502 星，僅星數佐證（2026-10-08 首見，此後未見後續報導） |
| [**bvisible/mcp-ssh-manager**](https://github.com/bvisible/mcp-ssh-manager) | 整合工具 | ⏳ | 2026-10-08 | 提供 37 個工具的 MCP SSH 伺服器，涵蓋遠端管理、備份、資料庫操作與健康監控；500 星。讓 Claude 直接操作遠端機器，裝前先評估權限範圍（2026-10-08 首見，此後未見後續報導） |
| [**Agent.reviews**](https://agent.reviews/) | 其他 | ⏳ | 2026-10-07 | Show HN：讓 agent 為用過的工具與 MCP 留評價給其他 agent 參考，稱從 5 萬多 session 觀察到踩坑模式（自述）；HN 64 分（2026-10-07 首見，此後未見後續報導） |
| [**lowenbjer/claude-terse**](https://github.com/lowenbjer/claude-terse) | Skills | ⏳ | 2026-10-07 | Show HN：Terse 外掛砍掉 Claude Code 回覆中的套話、重複用詞與標語式結尾，宣稱回覆長度減半（作者自述）；HN 單來源（2026-10-07 首見，此後未見後續報導） |
| [**Mibayy/token-savior**](https://github.com/Mibayy/token-savior) | 記憶工具 | ⏳ | 2026-10-07 | MCP server，結構化程式碼導覽加持久記憶；自稱編碼基準 97.9%（188/192）、有效 token 降 80%，原生為 78.3%，未見第三方覆核；1,165 星（2026-10-07 首見，此後未見後續報導） |
| [**robotmcp/ros-mcp-server**](https://github.com/robotmcp/ros-mcp-server) | 整合工具 | ⏳ | 2026-10-07 | 讓 Claude、GPT 等模型經 MCP 串接 ROS 操控實體機器人；1,488 星（2026-10-07 首見，此後未見後續報導） |
| [**wanderingstan/vibeconf-app**](https://github.com/wanderingstan/vibeconf-app) | 整合工具 | ⏳ | 2026-10-06 | Show HN：讓 Claude Code 或 Codex 以本機 Electron App 加入 Google Meet，讀字幕、用虛擬麥克風發言、寫白板；HN 單來源（2026-10-06 首見，此後未見後續報導） |
| [**longsurf-ai/openchart**](https://github.com/longsurf-ai/openchart) | 其他 | ⏳ | 2026-10-06 | Show HN：開源 TradingView 替代品，讓 Claude、Codex 等 agent 操作圖表、寫指標並在價格觸發時提醒 agent 調查；2 個來源同日提及（2026-10-06 首見，此後未見後續報導） |
| [**open-mercato/cezar**](https://github.com/open-mercato/cezar) | 多 Agent | ⏳ | 2026-10-06 | 開源協調器與 ADE，可平行執行 Claude Code、Codex、OpenCode、Pi 等 agent，本機或自架伺服器 24/7 運行；508 星（2026-10-06 首見，此後未見後續報導） |
| [**irinabuht12-oss/marketing-skills**](https://github.com/irinabuht12-oss/marketing-skills) | Skills | ⏳ | 2026-10-05 | 49 個免費行銷類 skill 與 MCP 合集（Google Ads、Meta Ads、SEO 等）；3,573 星，近 2 天暴增 404 星，增速異常，僅星數佐證（2026-10-05 首見，此後未見後續報導） |
| [**atlassian/atlassian-mcp-server**](https://github.com/atlassian/atlassian-mcp-server) | 整合工具 | ⏳ | 2026-10-05 | Atlassian 官方 MCP server，讓 Claude、ChatGPT、Cursor 存取 Jira、Confluence、JSM 與 Bitbucket；1,084 星（2026-10-05 首見，此後未見後續報導） |
| [**nykooi1/vibe-wise**](https://github.com/nykooi1/vibe-wise) | Skills | ⏳ | 2026-10-05 | Claude Code 外掛，讓使用者在 AI 寫程式的同時學習怎麼建構系統；1,599 星（2026-10-05 首見，此後未見後續報導） |
| [**zhitongblog/solomd**](https://github.com/zhitongblog/solomd) | 整合工具 | ⏳ | 2026-10-05 | 本地優先、MIT 授權的 markdown 編輯器，內建 MCP server 讓 Claude Code、Codex、Cursor 直接操作筆記庫；1,167 星（2026-10-05 首見，此後未見後續報導） |
| [**sadjow/claude-code-nix**](https://github.com/sadjow/claude-code-nix) | 整合工具 | ⏳ | 2026-10-05 | 隨 Anthropic 原生發布每小時自動更新的 Claude Code Nix 套件；500 星（2026-10-05 首見，此後未見後續報導） |
| [**ThinkWatchProject/ThinkWatch-Lite**](https://github.com/ThinkWatchProject/ThinkWatch-Lite) | 安全工具 | ⏳ | 2026-10-04 | 本機閘道，讓 Claude Code、Codex 在不改用戶端設定下切換上游供應商，並攔截惡意工具呼叫、追蹤每次請求；1,050 星。流量過本機閘道，裝前先看它的攔截規則（2026-10-04 首見，此後未見後續報導） |
| [**RandallLiuXin/GodotMaker**](https://github.com/RandallLiuXin/GodotMaker) | 工作流 | ⏳ | 2026-10-04 | 由 Claude Code、Codex、Opencode 驅動的 Godot 文字轉遊戲自動產線；549 星（2026-10-04 首見，此後未見後續報導） |
| [**techjarves/Mobile-Harness**](https://github.com/techjarves/Mobile-Harness) | IDE/終端 | ⏳ | 2026-10-04 | 在 Android 上跑 Claude Code 的行動端 IDE，免 root 即可下指令、改檔、看 diff；506 星（2026-10-04 首見，此後未見後續報導） |
| [**spaceamoeba-t/tapq**](https://github.com/spaceamoeba-t/tapq) | 整合工具 | ⏳ | 2026-10-04 | 多模態語音代理，可用語音與 Claude Code、Codex 互動、回答提示或了解它做了什麼；503 星（2026-10-04 首見，此後未見後續報導） |
| [**yacuo/check-cc**](https://github.com/yacuo/check-cc) | 安全工具 | ⏳ | 2026-10-03 | 檢測 Claude 運行環境並分析帳號風險的工具；1,064 星，僅星數佐證（2026-10-03 首見，此後未見後續報導） |
| [**Offrun**](https://offrun.dev/) | 多 Agent | ⏳ | 2026-10-03 | Show HN：同一工作區並排管理 Claude Code、Codex 等 agent，每個 agent 各用獨立 git worktree；HN 22 分、2 個來源同日出現（2026-10-03 首見，此後未見後續報導） |
| [**anteloc/ldraw-nova**](https://github.com/anteloc/ldraw-nova) | 其他 | ⚡ | 2026-10-02 | Show HN：讓 ChatGPT 與 Claude 以 LDraw 產生樂高積木組裝程式碼的開源產生器；HN 123 分、2 個來源同日出現 |
| [**Television**](https://television.run/) | IDE/終端 | ⏳ | 2026-10-02 | Show HN：Telepath 團隊開源的 agent harness 圖形介面，宣稱已有數百位 alpha 使用者；HN 6 分，單來源（2026-10-02 首見，此後未見後續報導） |
| [**AgentSystemLabs/agent-office**](https://github.com/AgentSystemLabs/agent-office) | 多 Agent | ⏳ | 2026-10-02 | 3D 虛擬辦公室，團隊可「雇用」Claude Code 當座位員工，共享終端機並追蹤 issue／PR；506 星（2026-10-02 首見，此後未見後續報導） |
| [**UNLINEARITY/CLI-WeChat-Bridge**](https://github.com/UNLINEARITY/CLI-WeChat-Bridge) | 整合工具 | ⏳ | 2026-10-02 | 把 Codex、Claude Code、OpenCode 等 CLI 接進微信／企業微信機器人，雙向對話與檔案傳輸；522 星（2026-10-02 首見，此後未見後續報導） |
| [**Coolver/home-assistant-vibecode-agent**](https://github.com/Coolver/home-assistant-vibecode-agent) | 整合工具 | ⏳ | 2026-10-02 | Home Assistant 的 MCP server，用自然語言建立與除錯自動化、設計儀表板；630 星（2026-10-02 首見，此後未見後續報導） |
| [**kharmanskyi/open-steps**](https://github.com/kharmanskyi/open-steps) | Skills | ⏳ | 2026-10-02 | 平實語言 agent skills，產出誠實的 session 報告與直白結論；1,078 星（2026-10-02 首見，此後未見後續報導） |
| [**Rhun**](https://rhun.app/) | IDE/終端 | ⏳ | 2026-10-01 | Show HN：組合語言寫的輕量編輯器，內建面板可接 Claude Code／Codex session；HN 單來源（2026-10-01 首見，此後未見後續報導） |
| [**Breadcrumb**](https://innerloop.works/breadcrumb) | 記憶工具 | ⏳ | 2026-10-01 | Show HN：本機加密記錄 Mac 螢幕、會議與 AI 對話並轉成可搜尋記憶庫，相容 Claude Code／Codex／Cursor（2026-10-01 首見，此後未見後續報導） |
| [**Usage Updates**](https://usageupdates.com/) | 費用監測 | ⏳ | 2026-10-01 | Show HN：社群維護的 Claude／Codex 額度重置與限制變更時間軸，不是告警工具（2026-10-01 首見，此後未見後續報導） |
| [**dmitry-markin/silta**](https://github.com/dmitry-markin/silta) | 記憶工具 | ⏳ | 2026-10-01 | Show HN：自架 Matrix 家庭助理，用交接與壓縮摘要流程讓對話跨越 context 上限；HN 單來源（2026-10-01 首見，此後未見後續報導） |
| [**Louis-CFM/coucou**](https://github.com/Louis-CFM/coucou) | IDE/終端 | ⏳ | 2026-10-01 | 常駐 macOS 瀏海或 Windows 螢幕頂端、持續顯示 Claude Code session 狀態；2,268 星（2026-10-01 首見，此後未見後續報導） |
| [**rehan-remade/universal-modder**](https://github.com/rehan-remade/universal-modder) | Skills | ⏳ | 2026-10-01 | 讓 Claude Code 改裝任何 PC 遊戲，整合 fal MCP 生成美術／音效並做反組譯分析；1,388 星（2026-10-01 首見，此後未見後續報導） |
| [**vshulcz/deja-vu**](https://github.com/vshulcz/deja-vu) | 記憶工具 | ⏳ | 2026-10-01 | 直接搜尋 Claude Code、Codex、Cursor 等 30 餘款 agent 硬碟上的 session 歷史、不呼叫 LLM；1,113 星（2026-10-01 首見，此後未見後續報導） |
| [**kitfunso/hippo-memory**](https://github.com/kitfunso/hippo-memory) | 記憶工具 | ⏳ | 2026-10-01 | 會學習「這是錯的」並停止重複犯錯的記憶系統，本機 SQLite＋MCP；769 星（2026-10-01 首見，此後未見後續報導） |
| [**infragate/capa**](https://github.com/infragate/capa) | 工作流 | ⏳ | 2026-10-01 | 單一 capabilities.yaml 把 skills、rules、sub-agents、MCP 接進 30 餘款 coding agent；726 星（2026-10-01 首見，此後未見後續報導） |
| [**elidickinson/pi-claude-bridge**](https://github.com/elidickinson/pi-claude-bridge) | 整合工具 | ⏳ | 2026-10-01 | 讓 pi.dev 的 Pro／Max 訂閱當 Claude Code 的推論來源；509 星（2026-10-01 首見，此後未見後續報導） |
| [**rulereceipt/rulereceipt**](https://github.com/rulereceipt/rulereceipt) | 工作流 | ⏳ | 2026-09-30 | Show HN：檢查 coding agent 有沒有真的遵守 CLAUDE.md／AGENTS.md；討論串質疑 agent 能關掉檢查 hook（2026-09-30 首見，此後未見後續報導） |
| [**tigerless-labs/agent-memory**](https://github.com/tigerless-labs/agent-memory) | 記憶工具 | ⏳ | 2026-09-28 | 純 Markdown 為單一事實來源的長期記憶層，Claude Code 與 Codex 共用、不需 API key；1,486 星（2026-09-28 首見，此後未見後續報導） |
| [**emilkowalski/skills**](https://github.com/emilkowalski/skills) | Skills | ⏳ | 2026-09-26 | 給設計師與工程師的 skills 集合；41,182 星（2026-03 出生），僅星數佐證（2026-09-26 首見，此後未見後續報導） |
| [**reladraw/reladraw**](https://github.com/reladraw/reladraw) | 其他 | ⚡ | 2026-09-26 | Show HN：可自訂版面配置的圖表描述語言，附 npm 套件與 agent skill；HN 351 分 |
| [**Avinash-jetwani/jevmem**](https://github.com/Avinash-jetwani/jevmem) | 記憶工具 | ⏳ | 2026-09-25 | HN：Claude Code 專案記憶自動化；留言質疑「舊記錄標過時但不刪」會累積過期 context（2026-09-25 首見，此後未見後續報導） |
| [**mattpocock/skills**](https://github.com/mattpocock/skills) | Skills | ⏳ | 2026-09-25 | 作者整理自己 `.agents` 目錄下的 skills 集合；269,509 星（2026-02 出生），增速異常，僅星數佐證，forks／issues 未查（2026-09-25 首見，此後未見後續報導） |
| [**jens-duttke/usage-monitor-for-claude**](https://github.com/jens-duttke/usage-monitor-for-claude) | 費用監測 | ⏳ | 2026-09-22 | Windows 工作列常駐的額度監看器，可自己設到幾 % 就跳提醒；293 星、53 forks、09-13 仍在更新（查證日 2026-09-22，來自讀者提問） |
| [**Maciek-roboblog/Claude-Code-Usage-Monitor**](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor) | 費用監測 | ⏳ | 2026-09-22 | 跨平台額度監看與用盡時間預測，額度將滿時出警告；8,713 星，2026-07-05 後未更新（查證日 2026-09-22，來自讀者提問） |
| [**wavever/CCLimitPing**](https://github.com/wavever/CCLimitPing) | 費用監測 | ⏳ | 2026-09-22 | 5 小時限制解除的瞬間自動送出 continue，省掉盯盤等待；45 星、09-14 仍在更新（查證日 2026-09-22，來自讀者提問）（2026-09-22 首見，此後未見後續報導） |
| [**bozdemir/claude-usage-widget**](https://github.com/bozdemir/claude-usage-widget) | 費用監測 | ⏳ | 2026-09-22 | 跨平台額度小工具，接近上限時跳提醒；53 星、09-21 仍在更新（查證日 2026-09-22，來自讀者提問） |
| [**CodeZeno/Claude-Code-Usage-Monitor**](https://github.com/CodeZeno/Claude-Code-Usage-Monitor) | 費用監測 | ⏳ | 2026-09-20 | Windows 工作列小工具，追蹤 Claude Code、Codex、Cursor 等工具的用量上限與重置時間；500 星（與同名的 Maciek-roboblog 版本非同一專案）（2026-09-20 首見，此後未見後續報導） |
| [**AThevon/TokenEater**](https://github.com/AThevon/TokenEater) | 費用監測 | ⏳ | 2026-09-16 | 原生 macOS App，監控 Claude AI 用量限制並即時觀看編碼 session；500 星 |
| [**OtoDock**](https://github.com/OtoDock/oto-dock) | 多 Agent | ⚡ | 2026-09-09 | 自架版正式定位為「公司作業系統」，Claude Code＋Codex agent 部署於各部門、多租戶協作與遠端 WebSocket 配置；HN 46 分，另有 3 家獨立來源同日報導 |
| [**borski/travel-hacking-toolkit**](https://github.com/borski/travel-hacking-toolkit) | Skills | ⏳ | 2026-09-09 | 旅遊比價 Skill 與 MCP server，跨 Claude／Codex／OpenCode；657 星（2026-09-09 首見，此後未見後續報導） |
| [**I-have-ADHD**](https://github.com/ayghri/i-have-adhd) | Skills | ⏳ | 2026-09-08 | 鎖定「Claudism」冗語，阻止 coding agent 完成任務後反覆交代哪些沒做；HN score 499，另有一家獨立來源報導（2026-09-08 首見，此後未見後續報導） |
| [**zenstory-ai/video-recap-skills**](https://github.com/zenstory-ai/video-recap-skills) | Skills | ⏳ | 2026-09-08 | Claude Code Skill 把任意影片剪成中文口述影評，支援剪映匯出；500 星（2026-09-08 首見，此後未見後續報導） |
| [**plannotator/effective-html**](https://github.com/plannotator/effective-html) | Skills | ⏳ | 2026-09-07 | Agent Skills 技能包，產出可用 HTML artifact、線框稿、互動原型、計畫與圖表；3,023 星（2026-09-07 首見，此後未見後續報導） |
| [**thedotmack/claude-mem**](https://github.com/thedotmack/claude-mem) | 記憶工具 | ⚡ | 2026-09-02 | 跨 harness（Claude Code、Codex、Gemini 等 7 種以上）持久記憶，擷取 session 並用 AI 壓縮後注入；9.3 萬星，2025-08-31 出生（10-31 由 ✅ 降 ⚡：簡介只有星數） |
| [**Understand-Anything**](https://github.com/Egonex-AI/Understand-Anything) | 搜尋/診斷 | ⏳ | 2026-09-02 | 互動式 code 知識圖（可探索/搜尋/提問），跨 harness；81,325★、2026-03 出生，09-02 查證（防刷通過），社群實測待累積 |
| [**codegraph**](https://github.com/colbymchenry/codegraph) | 記憶工具 | ⏳ | 2026-09-02 | 預索引 code 知識圖、改 code 自動同步、全本機省 token；69,253★、2026-01 出生，09-02 查證（防刷通過），graphify 競品 |
| [**archify**](https://github.com/tt-a1i/archify) | Skills | ⏳ | 2026-09-02 | 架構/時序/資料流圖 agent skill，自包含 HTML；43,378★、2026-04 出生，09-02 查證（防刷通過） |
| [**Shubhamsaboo/awesome-llm-apps**](https://github.com/Shubhamsaboo/awesome-llm-apps) | Skills | ⚡ | 2026-08-30 | 彙整百餘款 AI Agent、Agent Skills 與 RAG 開源應用清單；13.5 萬星，2024-04 出生，長期累積型參考資源（10-31 由 ✅ 降 ⚡：簡介只有星數） |
| [**x1xhlol/system-prompts-and-models-of-ai-tools**](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | 其他 | ⚡ | 2026-08-29 | 彙整 Claude Code、Cursor、Devin AI、Replit 等數十款 AI 編碼工具完整系統提示詞與模型設定；14.3 萬星，2025-03 出生，長期累積型參考資源（10-31 由 ✅ 降 ⚡：簡介只有星數） |
| [**multica-ai/andrej-karpathy-skills**](https://github.com/multica-ai/andrej-karpathy-skills) | Skills | ⏳ | 2026-08-29 | 單一 CLAUDE.md 檔案改善 Claude Code 行為，取材自 Karpathy 對 LLM coding 常見缺陷的觀察；20.9 萬星，可信度低（見收錄註記）（2026-08-29 首見，此後未見後續報導） |
| [**JimLiu/baoyu-design**](https://github.com/JimLiu/baoyu-design) | Skills | ⏳ | 2026-08-29 | 本機以 Agent Skill 執行 [[entities/claude-design]]，供 Cursor／Claude Code 產出自足式 HTML UI 原型；3,637 星（08-29 首見，此後未見後續報導） |
| [**obra/superpowers**](https://github.com/obra/superpowers) | Skills | ⏳ | 2026-08-28 | Agentic skills 框架與方法論；27.9 萬星（08-28），2025-10 出生；只有星數佐證，Reddit 已見使用者抱怨（08-28 首見，此後未見後續報導） |
| [**tare**](https://github.com/kelviq/tare) | 費用監測 | ⏳ | 2026-08-27 | CLI 底部即時顯示 usage/context/model 狀態並配合 hook 監測用量暴增；Show HN score 84 |
| [**mindmuxai/brain.md**](https://github.com/mindmuxai/brain.md) | 記憶工具 | ⏳ | 2026-08-25 | 零依賴、檔案式跨 session 持久記憶層，為 coding agent 保存決策／需求／限制的「專案大腦」；504 星 |
| [**OzBrain**](https://ozbrain.com) | 記憶工具 | ⏳ | 2026-08-21 | agent 與團隊共享的知識庫，取代傳統筆記/任務管理工具；Show HN score 69，多家報導 |
| [**Frugal Tokens**](https://github.com/dpclark4/frugal-tokens) | 費用監測 | ⏳ | 2026-08-19 | 探索跨 coding agent（含 Claude Code）的成本與用量，含 cache miss 對花費的影響；Show HN score 33，多家報導 |
| [**Graft**](https://github.com/trailhq/Graft) | 費用監測 | ⚠️ | 2026-08-15 | Claude Code hooks 削減 grep 輸出 token，宣稱降幅 42%（HN 39，跨 2 來源）；HN 討論串質疑 README 的 benchmark 段落疑似 AI 代寫，數字未經第三方覆核 |
| [**HUD**](https://github.com/adrida/hud-mode) | IDE/終端 | ⏳ | 2026-08-07 | 開源極簡終端 UI，支援 Claude Code／Codex／OpenCode；經官方 JSON event stream 運作不額外耗 token；HN 25 |
| [**omnigent**](https://github.com/omnigent-ai/omnigent) | 多 Agent | ⏳ | 2026-08-05 | harness 無關 meta-harness，換底層 agent（Claude Code／Codex／Cursor／Pi）不必重寫協作邏輯；2026-09-22 查得 10,150 星、forks 15.9% |
| [**pxpipe**](https://github.com/teamchong/pxpipe) | 費用監測 | ⏳ | 2026-08-05 | 把文字 context 渲染成圖片降低 token 用量，實測約 25,000 text token 壓至 2,700 image token；6,955 星，已查證非刷星（forks 8.5%） |
| [**claude-workflow-v2**](https://github.com/CloudAI-X/claude-workflow-v2) | 工作流 | ✅ | 2026-08-04 | 通用 Claude Code 工作流插件（7 agents+26 commands+14 skills+14 hooks），1.4k 星／188 forks，有多個獨立的實際使用回饋 |
| [**episko**](https://github.com/respeak-io/episko)（原名 Cockpit） | 多 Agent | ⏳ | 2026-08-02 | Rust 打造的 Claude Code 多 Agent 監控主控台，彙整多個 agent／session／專案執行狀態於單一介面；HN score 11，2026-09-22 查得已改名並發到 v0.30.0 |
| [**Claude Code Merge Queue**](https://github.com/funador/claude-code-merge-queue) | 多 Agent | ⏳ | 2026-07-30 | 讓多個平行 agent 的 commit 排隊依序落地、逐一建置測試後才合併，緩解低規格機器同時建置的資源競爭；HN 39 |
| [**Geosql**](https://github.com/dekart-xyz/geosql) | Skills | ✅ | 2026-07-08 | Claude/Codex/Copilot 地理空間資料 skill（PostGIS／BigQuery／Snowflake）；「4 倍效能提升」機制已查證，見下方 Geosql 那則細節（HN score 55） |
| [**Workweave Router**](https://github.com/weave-os/router) | 模型路由 | ⚡ | 2026-06-27 | 成本感知模型路由器，作為 Anthropic/OpenAI 相容 endpoint 運作，依請求難度自動路由模型；起因 Opus 4.7 tokenizer 改版後成本大漲；實測成本降 40%+；Show HN score 181 |
| [**VIR**](https://www.reddit.com/r/ClaudeAI/comments/1tlcai2/) | 記憶工具 | ⚡ | 2026-05-23 | 背景讀取 `~/.claude/projects` session 檔萃取知識（pattern/gotcha/decision/tool），寫入 Obsidian vault 供 MCP 存取，解決記憶歸零問題 |
| [**Proof Loop**](https://github.com/LeoStehlik/proof-loop) | 工作流 | ⚡ | 2026-05-22 | 針對 agent 謊報任務完成的問題：要求設定驗收標準、分離建構者與驗證者角色、每項標準記錄 PASS/FAIL/UNKNOWN 結果並附證據；Show HN 發布 |
| [**clarp**](https://www.reddit.com/r/ClaudeAI/comments/1tj2exk/claude_p_is_moving_to_metered_pricing_on_june_15/) | 費用監測 | ⚡ | 2026-05-21 | `claude -p` drop-in 替代品，本地 PTY + 唯讀 API 代理，規避 6/15 計量計費，多數專案只需更換 binary 名稱 |
| [**PrismoDev**](https://github.com/shanirsh/prismodev) | 搜尋/診斷 | ⚡ | 2026-05-20 | 掃描本地 session log，找出 context bloat 來源（過大 CLAUDE.md、重複 tool output、broad exploration），不需 API key、本地離線；Show HN |
| [**Writ**](https://www.reddit.com/r/ClaudeAI/comments/1tb047p/) | 工作流 | ⚡ | 2026-05-12 | Neo4j 知識圖譜 5 階段 Pipeline 自動擷取相關規則集，解決 CLAUDE.md 被忽略 + 無關規則耗 token 雙重問題 |
| **claudely** | 多 Agent | ⚡ | 2026-05-04 | 保留 Claude Code 生態的前提下切換至 Ollama/LM Studio/llama.cpp，無需改主配置；2026-09-22 查不到公開 repo 或產品頁 |
| [**Omar**](https://github.com/omar-os/omar) | 多 Agent | ⚡ | 2026-05-02 | 統一管理多個 Claude Code agent 的編排工具；05-02 收錄時的說法是「TUI 儀表板管到 100 個 agent」，2026-09-22 查得網域改為 omar.rs、repo 48★，自述已改為形式化編排 |
| [**graphify**](https://github.com/Graphify-Labs/graphify) | 記憶工具 | ✅ | 2026-05-02 | Leiden 偵測建程式碼知識圖譜，作者宣稱 71 倍 token 減少（05-02）；2026-11-01 查得 14.0 萬★、13,365 forks（11-20 星數快照 15.1 萬★） |
| **Caliber** | 工作流 | ⚡ | 2026-05-02 | 跨工具 AI config 統一管理（CLAUDE.md/.cursor/rules/AGENTS.md）；05-02 記到 888 stars，2026-09-22 查不到公開 repo 或產品頁 |
| [**ness**](https://github.com/ness-dev/ness)（原名 Harness） | 多 Agent | ⚡ | 2026-04-29 | 多 Git worktree 並行管理多個 Claude Code agent；2026-11-01 查得已改名 ness、103★、12 forks，自述改為「給 agent 用的 IDE」，README 仍寫可同時跑十個 Claude |
| [**Groundtruth**](https://github.com/vnmoorthy/groundtruth) | 工作流 | ⚡ | 2026-04-27 | Stop Hook，強制 Claude 提供可驗證執行證明才能宣告完成 |

**懸置細節**
- ⟨Q-01⟩ ❓ **待查證**（標 2026-11-26｜查 gflow-cli、批次效應｜複 2026-12-26）：近 2 天 +289 星是否為批次效應，尚無第二來源佐證。2026-12-12 掃 11-26 至 12-11 日報，gflow-cli 只在 2026-11-26 出現一次、無後續星數或使用回報；GitHub 頁面在本環境被擋，未能直接看星數曲線

### 用量／token 觀測工具

2026-11-14～11-19 的 Show HN 集中冒出一批「看用量」的新品，互動都在個位數（Tokendoctor 除外），皆無使用回報。想先挑一個：決策表的帳單列、額度列首選不變。

| 工具 | 類型 | 採用 | 首次出現 | 簡介 |
| --- | --- | --- | --- | --- |
| [**Model-share**](https://github.com/shubhamverma8991/claude-model-share) | 費用監測 | ⏳ | 2026-11-14 | Show HN：看每週額度被哪些 Claude 模型用掉；HN 1 分，原料無內文 |
| [**AgentMon Live**](https://github.com/codenotary/agentmon-live) | 費用監測 | ⏳ | 2026-11-16 | Show HN：本機監看 Claude Code、Codex、Kiro Crew 的 session，資料不離機、預設只開 localhost；HN 1 分 |
| [**Agent-Otel-Kit**](https://github.com/s3onghyun/agent-otel-kit) | 費用監測 | ⏳ | 2026-11-16 | Show HN：給 Claude Code、Codex、Gemini CLI 的 OpenTelemetry 儀表板；HN 1 分，原料無內文 |
| [**Wake**](https://rcruz.dev/wake/) | 費用監測 | ⏳ | 2026-11-17 | Show HN：免費開源 macOS app，看 Claude Code 訂閱 token 花在哪；作者自述大 context 下一次可由 0.50 美元壓到 0.02 美元；HN 2 分 |
| [**Faros Desktop**](https://news.ycombinator.com/item?id=50535157) | 費用監測 | ⏳ | 2026-11-17 | Show HN：Mac app，用本機 session 紀錄畫出 AI coding 工具的使用軌跡並給省額度建議；HN 4 分，連結為討論串 |
| [**AI Usage Ball**](https://github.com/aiusageball/ai-usage-ball) | 費用監測 | ⏳ | 2026-11-19 | Show HN：把 Claude、Codex、Antigravity 的剩餘額度做成 Mac 桌面浮球；HN 1 分，原料無內文 |
| **Tokendoctor** | 費用監測 | ⏳ | 2026-11-17 | 列在上表（HN 31 分）；留言的「省 token 會不會變差」之爭見 [[topics/community-tech-discussions]] |

- **讀者提醒：這些工具只報用量，不量省了之後結果有沒有變差**（推論）：七款的簡介都只談花費或額度，沒有一款提到輸出品質對照；Tokendoctor 串裡的反例正是這個缺口。
- 同類做法的成本面脈絡見 [[topics/community-cost]]。

**收錄註記**（表內「見收錄註記」的一筆）
- **headcount、skilldock 已不在上表**（2026-11-14）：兩個 GitHub repo 在 2026-11-13 的連結檢查都回 404，點不進去；原始條目仍留在 [[topics/community-skills]]，原文已標失效。
%% 移出理由：連結 404（weekly-linkcheck 2026-11-13）＋首見後（10-13、09-02）零後續，依 community/weekly.md 策展規則第 4／4b 條移出；2026-11-14 /wiki-lint 6g %%
- **andrej-karpathy-skills**（08-29）：僅 GitHub Search 星數，無 forks／issues 佐證可查，增速異常，不作為獨立驗證訊號。

**一則細節**
- **Geosql 的「4 倍」只在連 Dekart 時成立**（2026-08-13 查證）：GeoSQL 讓 agent 把查詢結果經 Dekart 渲染成地圖、回看修正幾何錯誤；沒連 Dekart 時表現與一般 SQL agent 相當，先前細部數據加總不一致就是這個原因（[dekart.xyz 部落格](https://dekart.xyz/blog/claude-code-vs-aino-geospatial-agent/)、[Show HN](https://news.ycombinator.com/item?id=48829242)）。

---

## 參考來源

- [[topics/community-tech-patterns]] — 工作流模式與技術做法
- [[topics/community-tech-discussions]] — 概念辯論與設計哲學
- [[topics/official-community-gap]] — 官方 vs 社群缺口分析
- [[topics/skill-interest-watch]] — 社群工具規模榜：各類工具在 GitHub 上現在誰大、本週誰在漲
- [[topics/community-large-codebase-workflow]] — 大型 codebase 的四條做法主線，每條線都指回本頁的症狀列
- [[feature-radar]] — 官方功能熱度雷達
