---
page: "topics/community-tech-tools"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2027-01-02"
last_news_update: "2027-01-02"
update_freq: "🗓️ 週更（每週策展一次；更新日期停留數天屬正常節奏）"
status_main: "ongoing"
days_since_news: 0
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 0
inbound_links: 70
attribution_count: 21
attribution_last: "2026-11-19"
top_source: "github"
pending_count: 0
pending_overdue: 0
pending_next_review: null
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
**最後更新：** 2027-01-02
**最後新聞更新：** 2027-01-02

> **12/26～1/01 的記憶、監看與 hook 新品都還沒有使用回報，各症狀首選不變**（2027-01-02）
> 多數只有星數或單一貼文；裝之前先自己看一眼。自己寫 rm 防護 hook 的人注意：只比對字串會連 git commit 一起擋。

%% 維運備忘 2026-12-22：目錄只留有人實際在用的 30 個。還在觀望、沒有使用回報的不列進目錄；它們與哪個症狀有關、為什麼還不推薦，寫在各症狀的推薦細節並附連結。各症狀列首選都沒動。 %%

---

## 摘要

**我卡住了，社群有什麼能救？** 本頁把社群工具依「症狀」排列：每個症狀給一個先裝的、一條「什麼時候該改裝別的」的分界，以及這個判斷是哪天下的、最近一次確認這個專案還在不在是哪天。有一個症狀我們認為答案是機制不是工具，那一格就誠實空著。
按開發流程階段找官方做法見 [[topics/coding-workflow-guide]]；做法背後的機制與實測見 [[topics/community-tech-patterns]]；概念辯論見 [[topics/community-tech-discussions]]；同一個痛點官方補了沒見 [[topics/official-community-gap]]；官方功能見 [[feature-radar]]。各類工具現在誰大、本週誰在漲的 GitHub 規模榜見 [[topics/skill-interest-watch]]；該裝哪個只有這一頁有答案。

---

## 我卡在這裡

症狀句與 [[topics/coding-workflow-guide]]「我想問的是⋯⋯」那張表一致：那張是主表，答每個症狀在開發流程的哪一段、官方怎麼做；這張只答同一個症狀要不要另外裝工具、先裝哪個。

> 「證據」欄先寫這個判斷的強度與哪天下的，再寫最近一次確認專案還在的日期與當時看到的狀況；工具出資安事故、棄坑、下架這種急事，會寫進該列的證據欄與下面的推薦細節；全站層級的安全事件另見 [[topics/ai-agent-safety]]。

| 我的症狀 | 先裝這個 | 什麼時候改裝別的 | 證據 |
|---|---|---|---|
| 帳單爆了，看不到錢花在哪 | ⌨️ [**tare**](https://github.com/kelviq/tare) | 要桌面常駐、不想開終端 → 🖥️ [TokenEater](https://github.com/AThevon/TokenEater)（僅 macOS）；想比較多個 coding agent 的花費 → 🖥️ [Frugal Tokens](https://github.com/dpclark4/frugal-tokens) | 🟡 單一實測（08-27 判定）；11-22 確認：307★、08-28 後未更新 |
| 額度快用完，想在斷線前被提醒 | ⌨️ [**Claude-Code-Usage-Monitor**](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor) | 要跨平台、作者還在更新 → ⌨️ [claude-usage-widget](https://github.com/bozdemir/claude-usage-widget)（53★）；用 Windows、想自己設到幾 % 就叫你 → 🖥️ [usage-monitor-for-claude](https://github.com/jens-duttke/usage-monitor-for-claude) | ⚪ 僅星數（09-22 判定）；11-22 確認：8,814★、07-05 後未更新 |
| context 一直被工具輸出撐爆 | 🔌 [**pxpipe**](https://github.com/teamchong/pxpipe) | 不能接受請求過代理層 → 🧩 [Graft](https://github.com/trailhq/Graft)（數字有爭議，見細節）；還不確定是誰在撐爆 → 先跑 ⌨️ [PrismoDev](https://github.com/shanirsh/prismodev) 診斷 | 🟡 單一實測（08-05 判定）；11-22 確認：7,985★、11-20 仍在推送 |
| 接手沒碰過的大 repo，agent 讀不懂 | 🧩 [**graphify**](https://github.com/Graphify-Labs/graphify) | 要讓**人**看懂而非 agent → [Understand-Anything](https://github.com/KnowifyLab/Understand-Anything)；要把架構畫成圖交付 → [archify](https://github.com/tt-a1i/archify)；改 code 要索引自動同步 → [codegraph](https://github.com/colbymchenry/codegraph) | 🟢 多來源實測（05-02 起）；12-19 確認：12-18 發版 0.9.131；15.1 萬★ 為 11-20 數字 |
| 每開新 session 都要重講一遍 | ⌨️ [**brain.md**](https://github.com/mindmuxai/brain.md) | 要團隊共享而非單機 → 🖥️ [OzBrain](https://ozbrain.com)（付費服務）；已在用 Obsidian → VIR | 🟡 單一實測（08-25 判定）；11-22 確認：721★、11-13 仍在推送 |
| 多個 agent 在同一 repo 互相覆蓋 | 🖥️ [**ness**](https://github.com/ness-dev/ness)（原名 Harness） | 已經用 worktree 隔離、只差 commit 落地不打架 → 🧩 [Claude Code Merge Queue](https://github.com/funador/claude-code-merge-queue)；要跨 harness 統一協作邏輯 → [omnigent](https://github.com/omnigent-ai/omnigent) | 🟢 多來源實測（04-29 起）；12-19 確認：12-18 仍在推送；103★ 為 11-01 數字 |
| 一堆 agent 在跑，看不到誰卡住 | ⌨️ [**Omar**](https://github.com/omar-os/omar) | 只跑 3–5 個、不想多花一毛 token → [HUD](https://github.com/adrida/hud-mode)（走官方 event stream）；要 GUI 主控台 → 🖥️ [episko](https://github.com/respeak-io/episko)（原名 Cockpit） | 🟡 單一實測（05-02 判定）；12-19 確認：12-18 仍在推送；52★ 為 11-22 數字 |
| 它說做完了，但根本沒做 | 🧩 [**Groundtruth**](https://github.com/vnmoorthy/groundtruth) | 要留可稽核證據給團隊審 → [Proof Loop](https://github.com/LeoStehlik/proof-loop)（建構者／驗證者分離） | 🟡 單一實測（04-27 判定）；12-19 確認：預設分支最後 commit 04-27；7★ 為 11-22 數字 |
| CLAUDE.md 寫了它不聽 | —（答案是機制不是工具，見細節） | 規則多到耗 token → Writ；跨工具設定碎片化 → Caliber | —（這一列沒有工具可評，理由見細節） |
| 不想被單一供應商綁死 | 🔌 [**Workweave Router**](https://github.com/weave-os/router) | 只想改用本地模型、不動主配置 → claudely；想繞過計量計費 → clarp（⚠️ 政策風險，見細節） | 🟡 單一實測（06-27 判定）；11-22 確認：5,621★、11-22 仍在推送 |

**圖例**——證據：🟢 多來源實測／🟡 單一實測（多為作者自測）／⚪ 僅星數。「判定」是下這個判斷的那天，「確認」是最近一次去看專案還在不在、多大的那天；判定很舊而確認很新，代表結論是舊的但專案還活著，要拿它做決定前自己再看一眼 repo。安裝：🧩 skill/plugin（一行安裝隨時可拔）／⌨️ CLI／🖥️ 桌面 app（注意平台鎖定）／🔌 proxy·MCP（**流量過第三方層，裝前先評估安全**）。

**推薦細節**

- **pxpipe vs Graft 的數字強度不同**（08-30 彙整）：pxpipe 有作者實測（25,000 text token 壓至 2,700 image token、帳單降 59–70%，08-05；星數防刷已查證 forks 8.5%）；Graft 宣稱降 42%（08-15）但 HN 討論質疑 benchmark 段落疑似 AI 代寫、未經第三方覆核。接受走代理層就選 pxpipe（證據較強）；只想掛個 hook 隨時可拔、且不介意數字未覆核，才選 Graft。
- **「CLAUDE.md 不聽」沒有工具首選是結論不是留白**：dev.to 一手實作（08-25）顯示改用 hooks 強制執行後規則遵循率達 100%——答案是機制不是工具；哪些規則該搬去 hook、hook 要回 exit 2 才擋得住，見 [[topics/community-pattern-trends]] 趨勢一。
- **「CLAUDE.md 不聽」哪些是工具能解的**：四個失效機理中只有後三者是工具能解的：規則被機率性忽略且無反饋、規則越多越貴（Writ 以語意檢索只注入相關規則）、規則腐化（Patina 偵測）、跨工具碎片化（Caliber 統一管理）。
- **接手大 repo 的分界**（09-03 補寫）：graphify 給 **agent** 用（本機 AST、免向量 DB，`/graphify` skill）；同組另三個解的是不同工種——Understand-Anything 給**人**探索、archify 給人**交付圖**、codegraph 是 graphify 的競品（自動同步索引，僅星數證據）。官方面的「接手大 repo 第一步」（先讀 CI、從子目錄啟動、LSP）在 [[topics/coding-workflow-guide]] 第 2a 段：官方設定先做，索引工具再裝。
- **三個首選換了門牌**（09-22 查證）：Harness → [ness](https://github.com/ness-dev/ness)、Omar → [omar-os/omar](https://github.com/omar-os/omar)（官網也從 omar.tech 改成 omar.rs）、Cockpit → [episko](https://github.com/respeak-io/episko)。舊網址目前還會自動轉，但作者一關轉址就失效。
- **多 agent 互踩的首選為什麼不換**：ness 09-22 查得 99★／13 forks，自述已從 CLI 變成「給 agent 用的 IDE」（徽章隨之從 ⌨️ 改為 🖥️），但 README 仍寫可同時跑十個 Claude，仍解同一個症狀，故不換首選。
- **這一列的兩個次選**：omnigent 09-22 查得 10,150★／1,609 forks（15.9%，防刷結論不變），但仍沒有任何第三方實測回報，只有規模；另有一個同名的 `revfactory/harness`（9,051★）是設計 agent team 的 meta-skill，不是首選那個。
- **監看首選的分界**：HUD 經官方 JSON event stream 運作、不額外耗 token（08-07），適合小規模；Omar 的「管到 100 個 agent」是 05-02 當時的宣稱，現版自述已改成形式化編排、09-22 查得 48★——兩個選項都很小，裝前自己看一眼活躍度。
- **選單列與狀態視窗類是這週的新品**（10-11～10-15）：[Littleguys](https://littleguys.hervalicio.us)、Muster 兩款 Mac 選單列工具與兩則 Reddit 自製視窗，都在解「漏接哪個 agent 在等你」；皆為單一貼文、無使用回報，這一列首選不變。
- **額度告警：官方只能被動查**。`/usage` 看得到用量條、狀態列讀得到百分比，但不會主動叫你；官方 CLI 主動告警的需求（issue #13585，👍 124）到 09-22 仍未處理，另一條同類需求 #65292 已被官方標為不做。官方到 09-22 沒有這個功能，[[feature-radar]] 上也還沒有對應條目；有了會記在那裡。
- **額度告警的三個候選都只有星數**：Claude-Code-Usage-Monitor 8,713★ 但 2026-07-05 後未更新（表上已標）；usage-monitor-for-claude 293★、09-13 仍在更新但只有 Windows；claude-usage-widget 53★、09-21 仍在更新、跨平台，規模最小但最新。三者都未見第三方實測。
- **[Usage Updates](https://usageupdates.com/) 不是告警工具**（Show HN，10-01）：它是社群維護的 Claude／Codex 額度重置與限制變更時間軸，只能拿來對照自己帳號的重置週期是否正常，額度這一列首選不變。
- **Fuel Gauge 是自動煞車，不是提醒**（Show HN，10-14）：讓 Claude Code 讀自己的用量、到 95% 主動停手；只有單一討論串、無使用回報，額度告警這一列首選不變。
- **[agent-usage-guard](https://github.com/rbartoli/agent-usage-guard) 是預防式 mod，不是提醒**（Show HN，10-22）：快取過期或內容過大時提示先壓縮、用量超過 80% 擋下繼續生子 agent；作者自稱 75 天實測單次爆量的 agent 數從 365 降到 27，只有這一筆自測、無第三方回報，額度這一列首選不變。
- **額度告警這一列的其他選項**：[CCLimitPing](https://github.com/wavever/CCLimitPing)（45★、09-14 仍在更新）解的是「額度一解封就自動接著跑」不是提醒。
- **[Nekot](https://jeman.net/nekot/) 與 [syrtis](https://github.com/Nanako0129/syrtis) 是額度告警的新選項，都沒有使用回報**（10-24～10-28）：Nekot（Show HN，iPhone app）在用量即將觸頂前提醒，HN 1 分、單一來源；syrtis（501★）是 macOS 選單列、追蹤 25 種以上 agent 的用量，偏事後歸因而非事前告警。這一列首選不變。
- **context 撐爆這一列多了 [context-mode](https://github.com/mksglu/context-mode)**（11-02）：本機沙箱加 SQLite FTS5，輸出不進 context、不經代理層，宣稱省 99%（自述）；33,266★，11-18 仍有真人 commit（11-21 查 GitHub），首選 pxpipe 不變。
- **Nomos 對應「說做完了但沒做」，仍無使用回報**（Show HN，11-02）：Go 靜態執行檔，擋 agent 用刪測試、回傳假值讓編譯過關；[Sentient](https://nosaka.ai/sentient/) 與 [intent-lens](https://github.com/Dhananjay-JSR/claude-mods/tree/main/plugins/intent-lens) 解的是「動手前先看清」，不對應任何症狀列，首選 Groundtruth 不變。
- **claim-check 與 Groundtruth 解同一個症狀**（dev.to，11-12）：claim-check 的 Stop hook 缺證據時退回；作者自測擋 86 則、手查 24 則中 18 則屬實；11-22 複查：claim-check 2★、11-18 仍推送；Groundtruth 7★、07-20 後未更新；皆無第三方回報，首選不換。
- **盯 agent 狀態的新品都只有單一來源**（11-03～11-11）：Aq（Show HN，hooks 排注意力佇列）、[capri-desktop](https://github.com/mochiiwuff/capri-desktop)（517★，旁白目前進度），首選 Omar 不變。
- **archify 與 Understand-Anything 有了第一份第三方實測**（dev.to，11-06）：同一個跨語言專案上與 Floorplan 並排實測，單一使用者、單一專案；細節見 [[topics/community-interfaces]]，首選 graphify 不變。
- **Groundtruth 只有 7★ 為什麼還是首選**：值錢的是它的做法（Stop hook 逼 agent 先出示可驗證證明才准說做完），不是使用人數；09-22 查得 7★／0 forks、07-20 後未更新，次選 Proof Loop 11★。沒有更強的替代出現前不換。
- **clarp 的政策風險**（05-21 收錄）：以本地 PTY＋唯讀 API 代理規避 6/15 起的計量計費，屬計費規避而非最佳化；企業環境安裝前先確認與 Anthropic 合約條款的相容性。
- **本週新出的記憶類工具都只有規模或單一討論**（09-25～10-01）：[agent-memory](https://github.com/tigerless-labs/agent-memory) 1,486★（純 Markdown）、[deja-vu](https://github.com/vshulcz/deja-vu) 1,113★（直接搜 session 歷史）、[hippo-memory](https://github.com/kitfunso/hippo-memory) 769★、Jevmem（HN 留言質疑過期記錄不刪）、[Breadcrumb](https://innerloop.works/breadcrumb)（Show HN）；皆無第三方使用回報，首選不變。
- **RuleReceipt 是「檢查」不是「強制」**（Show HN，09-30）：檢查 agent 有沒有守 CLAUDE.md／AGENTS.md，討論串有人質疑 agent 能反過來關掉檢查 hook；只有單一討論串、無使用回報，「CLAUDE.md 不聽」仍維持答案是機制（hooks）而非工具。
- **記憶類的分界**：brain.md 零依賴、純檔案（08-25，552★）；OzBrain 走團隊共享知識庫，是付費服務（免費 50 篇，Pro 每月 20 美元、Max 99 美元，09-22 查證）；VIR 直接萃取 session 檔進 Obsidian vault（05-23）。單機選檔案式，跨人選共享式。
- **有三個次選只有社群貼文、沒有可裝的頁**：Writ、Caliber、claudely 到 09-22 都找不到公開 repo 或產品頁，列在這裡是因為讀者提過這些需求，不是因為我們確認過它們還在。
- **帳單爆了這一列多了 [tokendoctor](https://github.com/localixai/tokendoctor)**（Show HN，11-17）：分析哪裡多花 token，HN 31 分；留言有人主張一味砍用量會犧牲品質，單一來源、無使用回報，首選 tare 不變。
- **11-14～11-19 另有六款只報用量的新品，都沒有使用回報**（Show HN）：[Model-share](https://github.com/shubhamverma8991/claude-model-share)、[AgentMon Live](https://github.com/codenotary/agentmon-live)、[Agent-Otel-Kit](https://github.com/s3onghyun/agent-otel-kit)、[Wake](https://rcruz.dev/wake/)、[Faros Desktop](https://news.ycombinator.com/item?id=50535157)、[AI Usage Ball](https://github.com/aiusageball/ai-usage-ball)；它們只報花費或額度，不量省了之後結果有沒有變差，成本面脈絡見 [[topics/community-cost]]，帳單列與額度列首選不變。
- **記憶類又兩個新品都沒有使用回報**（Show HN，11-14～11-17）：Memro 用 PostgreSQL 加 pgvector 經 MCP 共享記憶，[Crosshead](https://crosshead.sh/) 處理 compaction 後的身分保留；首選 brain.md 不變。
- **盯 agent 狀態的新品仍是單一來源**（Show HN，11-14～11-17）：[Cyberviber](https://cyberviber.de/) 是 15 美元實體螢幕，[Fardesk](https://fardesk.franzai.com/) 是不經第三方伺服器的 iPhone app；首選 Omar 不變。
- **「說做完了但沒做」多三個證據導向的新做法**（11-15～11-19）：[canary](https://github.com/0xnyn/canary)（500★）附錄影與 trace 的 QA，[code-review-gate-skill](https://github.com/kyy-logs/code-review-gate-skill)（504★）要求附證據的發現項，[Gravitas](https://github.com/udaysharmadev/Gravitas)（501★）把先查證才完工套到 Gemini；皆僅星數。
- **這三個都不推薦**：單一作者、僅星數、無第三方採用回饋，還在觀望、不進下方目錄（與 [[topics/coding-workflow-guide]] 第 9 段同一口徑），首選 Groundtruth 不變。
- **[teamclaude](https://github.com/KarpelesLab/teamclaude) 解的是額度用完後換帳號，不是提醒**（503★，11-16）：多帳號集中成帳號池並自動輪替，僅星數佐證；額度告警這一列首選不變，多帳號集中使用前先確認服務條款。
- **額度那一列多了 [cheap-ag](https://github.com/muaaz9329/cheap-ag)，解的是少用而不是提醒**（11-17，335★）：便宜模型寫程式、測試結果決定變更能不能送出，宣稱讓 $20 訂閱的可用量延長 50 倍；量測方法未見報導、僅星數，額度告警這一列首選不變。
- **記憶類又三個新品都沒有使用回報**（11-21～11-26）：[avenoxbeyin](https://github.com/avenoxai/avenoxbeyin)（Obsidian 加 Claude Code，515★）、session-vault（Show HN 10 分，加密備份 session 逐字稿、避開官方 30 天清除，僅作者自述）、[Carry](https://carry.md/)（Show HN 26 分，跨 AI 服務對話備份成本機 Markdown）；首選 brain.md 不變。
- **多 agent 這兩列的新品都只有星數**（11-20～11-26）：[facadecode](https://github.com/y5ez3g/facadecode)（515★，VS Code 內跨視窗、跨機器協調）、[mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)（2,488★，20 支 agent 並行跑手機模擬器 QA，是應用案例）、[XSquads](https://xsquads.ai)（Show HN，疊在既有訂閱上的任務分配層）；互相覆蓋首選 ness 與盯狀態首選 Omar 都不變。
- **[Fuyu](https://github.com/TixXin/Fuyu) 把核准請求推到手機，不是監看工具**（11-21，503★）：動態島整合通訊 App 通知與 Claude Code／Codex 狀態；延遲與離線行為未見報導，盯狀態這一列首選不變。
- **11-28～12-04 的新品都只有單一來源**：盯狀態多了 [ClawdTime](https://www.clawdtime.com/)、[Canopy](https://krishnapthm.github.io/canopy/)、Readback、[hue-claude](https://github.com/michaeldmueller/hue-claude)，帳單多了 [Merlin](https://merlin.dev)（session 花費 X 光）；皆無使用回報，各列首選不變。
- **兩個防護類新品也沒有使用回報**：[claude-code-safety-hooks](https://github.com/alittlenerdy/claude-code-safety-hooks) 擋 agent 讀環境變數機密值，[Calyban](https://calyban.com/) 在安裝前掃 skill 與 MCP 的惡意行為；不對應任何症狀列。
- **12-06～12-11 的新品都只有單一來源或星數**：帳單這列多了 [cache-tax](https://github.com/karanb192/cache-tax)（12-08，501★，替 prompt cache 保溫並預估冷啟動成本，是預防式、不歸因），帳單爆了仍選 tare；盯狀態多了 [Kettu](https://github.com/KettuAI/Kettu)（12-07，500★，把 40 多款 agent 並排進同一視窗），首選 Omar 不變。
- **多 agent 互踩這列多了三款工作區**（12-09，500～2,301★）：[intent](https://github.com/intent-hq/intent)、[cloudroom](https://github.com/davidondrej/cloudroom)、[useagent](https://github.com/useagenthq/useagent) 都沒有隔離或落地機制的實測，首選 ness 不變。
- **context 撐爆這列多了 OpenAI 的 [mcpfs](https://github.com/openai/mcpfs)**（12-06，HN 129 分）：把工具結果存成檔案、讓模型用 bash／jq 查詢，思路與 context-mode 相同；留言聚焦在這個設計取捨，沒有使用回報，首選 pxpipe 不變。
- **接手大 repo 這列多了一份反向對照**（Show HN，12-09）：單一作者重做多次 benchmark，結論是單純 grep 與 Serena、Semble 表現相當甚至更好；比的是程式碼搜尋而非圖譜式索引，不構成對 graphify 的否定證據，首選不變，但裝索引前可先用 grep 當基準線自己量。
- **「說做完了但沒做」多一筆需求證據**（dev.to，12-05 發文、12-11 入日報）：同一個有問題的 app，Claude Code、Codex、Antigravity 都通過自己寫的測試，作者再手動破壞程式碼 120 次，三者的修復表現才分出差異；討論見 [[topics/community-tech-discussions]]，首選 Groundtruth 不變。
- **「CLAUDE.md 不聽」再添一個事故佐證**（dev.to，11-28）：作者把「已知會出錯的指令形態」從給 agent 看的筆記搬進 PreToolUse hook 直接擋下，與上面「答案是機制不是工具」同向，見 [[topics/community-pattern-trends]] 趨勢一。

- **12-12～12-18 的新品都只有單一來源或星數**：各列首選都不變；帳單這列多了 [Flamerix](https://dev.to/alexr/flamerix-a-bun-preload-that-stops-claude-code-burning-tokens-on-status-lines-1j0d)（dev.to，12-15），額度與多 agent 兩列沒有新首選。
- **Flamerix 是預防式，不歸因**（dev.to，12-15）：用約 70 行 Bun preload 關掉每 30 秒重送對話產生狀態列的計時器；作者自估占花費 16.4%，他人測得約 8–26%。
- **[hoprig](https://github.com/allswebtech/hoprig) 解的是撞限後換供應商，不是提醒**（12-12，503★）：把各 session 併進同一儀表板，用量上限一到就把工作移到另一家；額度告警首選不變。
- **「CLAUDE.md 不聽」多了檢查工具 [agnix](https://github.com/agent-sh/agnix)**（12-15，521★）：只驗 CLAUDE.md、SKILL.md、hooks 與 MCP 設定的寫法，不保證規則被遵守；答案仍是機制（見 [[topics/community-pattern-trends]] 趨勢一）。
- **Understand-Anything 的網址改列 KnowifyLab**（12-15，96,471★）：推論與原專案是同一個（同名、2026-03 出生），決策表連結已換；首選 graphify 不變。
- **12-19～12-25 的新品都只有單一討論或星數**：各列首選不變。帳單與額度多了 [Allowance](https://github.com/simoneamico-ux-dev/allowance)（12-21，不碰登入憑證即可管用量上限）與 [claude-lean](https://github.com/JacobTheJacobs/claude-lean)（12-23，506★，減少背景請求）。
- **unrefuse 解的是拒答，不是供應商綁定**（12-22）：拒絕後讓你選模型重跑；Claude Code 版要自備外部供應商 API key、對方不帶工具（[README](https://github.com/day50-dev/unrefuse#readme)，2026-12-27 查證）。沒有使用回報，首選不換。
- **記憶與多 agent 的新品沒有使用回報**：[MemoSync](https://github.com/SLEEPYBQ/MemoSync)（12-25，504★）跨 session 共管記憶；[Relais](https://github.com/DimitriBouriez/relais)（12-24，僅 Linux）與 [Vespin](https://vespin.dev/)（12-21，HN 12 分）集中管理多個 agent。首選 brain.md、Omar 不變。
- **帳單首選 tare 的來歷**（08-27）：作者自己的 Claude 額度 10 分鐘就用完，做了它來查原因（Show HN）；證據僅作者自測。
- **額度首選 Claude-Code-Usage-Monitor 的理由只有規模**：三個候選裡星數最多（11-22 查得 8,814★），沒有實測；它 07-05 後未更新，在意維護就改裝分界欄的另外兩個。
- **12-26～01-01 的記憶類新品只有星數**：[Mote](https://github.com/mcncarl/Mote)（12-27，502★）與 [mirabase](https://github.com/mirabase/mirabase)（01-01，2,251★）讓多個 agent 工具共用記憶，首選 brain.md 不變。
- **監看類新品也沒有使用回報**：[my-virtual-office](https://github.com/eliautobot/my-virtual-office)（12-27，519★）與 [agent-hud-open](https://github.com/jazzenchen/agent-hud-open)（12-28，看配額與 session）；首選不變。
- **rm 防護 hook 容易寫錯**（dev.to，12-25）：只比對指令含不含 `rm`，會連 `git commit` 一起擋；要解析實際執行的程式。
- **驗證者也會誤判**（dev.to，12-27）：Haiku QA agent 抓到全部 7 個埋入的 bug，乾淨案例 3 次卻有 2 次誤判失敗；首選 Groundtruth 不變。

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
| [**graphify**](https://github.com/Graphify-Labs/graphify) | 🟢 多來源實測（05-02 起，當時 40k★＋作者宣稱 71×）；11-20 確認：15.1 萬★（星數快照）、forks 13,365（11-01 查）、`/graphify` skill、本機 AST 免向量 DB | 【給 agent·索引】把 codebase（含文件、SQL schema）建成知識圖譜供跨 harness 查詢 |
| [**codegraph**](https://github.com/colbymchenry/codegraph) | ⚪ 僅星數（09-02 判定，讀者提問後查證）；09-22 確認：71,801★、forks 4,612、仍在更新 | 【給 agent·索引】預索引 code 知識圖、**改 code 自動同步**、全本機——與 graphify 直接競品，auto-sync 主張更進一步，社群實測待累積 |
| [**Understand-Anything**](https://github.com/KnowifyLab/Understand-Anything) | 🟡 單一實測（11-14 判定，dev.to 第三方實測）；12-15 確認：96,471★（推論同專案，網址改列 KnowifyLab） | 【給人·探索式理解】把任意 code 變成可探索、可搜尋、可提問的互動知識圖——新人接手看懂 codebase 的那一格 |
| [**archify**](https://github.com/tt-a1i/archify) | 🟡 單一實測（11-14 判定，dev.to 第三方實測）；09-22 確認：69,632★、forks 4,670、20 天內漲六成 | 【給人·交付級圖表】架構／時序／資料流／生命週期圖，自包含 HTML 可匯出——把架構講給別人聽、寫進文件；🧩 `npx skills add tt-a1i/archify -g` |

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

> 只想看哪一類現在最大，見 [[topics/skill-interest-watch]]。

---

## 指標說明

| 指標 | 說明 |
|------|------|
| **證據**（上方兩表） | 🟢 多來源實測 / 🟡 單一實測 / ⚪ 僅星數（未經行為佐證）；決策表先寫判定日，再寫最近一次確認專案還在的日期 |
| **採用**（下方目錄） | ✅ 廣泛採用（要有多個獨立使用回饋，不是只有星數）/ ⚡ 小圈子使用 / ⚠️ 效果存疑——與證據等級**不同軸**；還在觀望的不進目錄 |
| **類型** | 多 Agent / 記憶工具 / 費用監測 / 工作流 / 整合工具 / 搜尋/診斷 / 安全工具 / IDE/終端 / Skills / 模型路由 / UI 工具 / 其他 |
| **入選標準** | 至少有小圈子實際在用的跡象（多次被提到、有使用回饋）；只有發表貼文或星數的先寫在推薦細節觀望；沒有公開 repo、示範站或任何可點的連結就不列——讀者裝不了的東西不該佔一列 |

---

## 工具目錄

這份目錄只列已經有人實際在用的工具，最早到 2026-04；還在觀望的新品不在這裡，寫在上面各症狀的推薦細節。採用符號與證據是兩條不同的軸，見上方指標說明。

| 工具 | 類型 | 採用 | 首次出現 | 簡介 |
| --- | --- | --- | --- | --- |
| [**EL4CTEO/fast-anything**](https://github.com/EL4CTEO/fast-anything) | 工作流 | ⚡ | 2026-11-22 | HN 136 分＋GitHub：側寫找出熱點、agent 搬成 Rust、重放最多 500 筆真實呼叫驗證一致才啟用；有多版演進與具名外部貢獻者，14×–116× 加速為作者自測 |
| [**FrigadeHQ/yogurt**](https://github.com/FrigadeHQ/yogurt) | 其他 | ⚡ | 2026-11-12 | HN 282 分：MIT 授權桌面 app，用本機小模型轉錄與摘要會議，錄音與逐字稿不離開電腦 |
| [**pingdotgg/t3code**](https://github.com/pingdotgg/t3code) | IDE/終端 | ⚡ | 2026-11-12 | 從電腦或手機控制 Claude Code、Codex 等工具；59,278 星、10,774 forks、issues 往來充足（11-14 查） |
| [**Dodaios/ste80-humanizer**](https://github.com/Dodaios/ste80-humanizer) | 其他 | ⚡ | 2026-11-10 | Show HN：以 ASD-STE100 寫法去 AI 腔；HN 102 分，2 個來源；留言稱 Opus／Fable 不遵守 STE 全域指示、Sonnet 遵守 |
| [**aaitor/skill-video-studio**](https://github.com/aaitor/skill-video-studio) | Skills | ⚡ | 2026-11-03 | 串接瀏覽器與終端，自動產出附配音與多語字幕的產品示範影片；HN 113 分，HN 與 HN Repo Bridge 兩個來源 |
| [**FrigadeHQ/hob**](https://github.com/FrigadeHQ/hob) | 其他 | ⚡ | 2026-10-27 | HN 158 分：開源、完全離線的桌面 app，檔案操作體驗比照 Claude 桌面版，模型改在本機跑；僅網頁搜尋與自加 MCP 會連網 |
| [**Corgi**](https://corgi.computer/) | IDE/終端 | ⚡ | 2026-10-24 | Show HN：統一管理 Codex、Claude Code、Pi 多組 session 的 agent／終端多工器，含搜尋恢復與 inline 用量追蹤；HN 104 分、2 個來源 |
| [**omnara-ai/omnara**](https://github.com/omnara-ai/omnara) | 多 Agent | ⚡ | 2026-10-21 | Show HN：Claude Managed Agents 的開源替代，一次 API 呼叫建立 agent，由它代管執行迴圈、沙盒、密鑰與權限，狀態存 Postgres；HN 98 分，4 個獨立管道報導，尚無使用回報 |
| [**franzenzenhofer/big-arrow-on-the-screen**](https://github.com/franzenzenhofer/big-arrow-on-the-screen) | 其他 | ⚡ | 2026-10-09 | 讓 AI agent 在螢幕上疊畫大箭頭、方框與文字；HN 278 分、2 個來源同日轉載，討論焦點是疊加層若能蓋住按鈕，也可能被用來誤導使用者按下權限彈窗 |
| [**anteloc/ldraw-nova**](https://github.com/anteloc/ldraw-nova) | 其他 | ⚡ | 2026-10-02 | Show HN：讓 ChatGPT 與 Claude 以 LDraw 產生樂高積木組裝程式碼的開源產生器；HN 123 分、2 個來源同日出現 |
| [**reladraw/reladraw**](https://github.com/reladraw/reladraw) | 其他 | ⚡ | 2026-09-26 | Show HN：可自訂版面配置的圖表描述語言，附 npm 套件與 agent skill；HN 351 分 |
| [**OtoDock**](https://github.com/OtoDock/oto-dock) | 多 Agent | ⚡ | 2026-09-09 | 自架版正式定位為「公司作業系統」，Claude Code＋Codex agent 部署於各部門、多租戶協作與遠端 WebSocket 配置；HN 46 分，另有 3 家獨立來源同日報導 |
| [**Graft**](https://github.com/trailhq/Graft) | 費用監測 | ⚠️ | 2026-08-15 | Claude Code hooks 削減 grep 輸出 token，宣稱降幅 42%（HN 39，跨 2 來源）；HN 討論串質疑 README 的 benchmark 段落疑似 AI 代寫，數字未經第三方覆核 |
| [**claude-workflow-v2**](https://github.com/CloudAI-X/claude-workflow-v2) | 工作流 | ✅ | 2026-08-04 | 通用 Claude Code 工作流插件（7 agents+26 commands+14 skills+14 hooks），1.4k 星／188 forks，有多個獨立的實際使用回饋 |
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


**收錄註記**
- **headcount、skilldock 已不在上表**（2026-11-14）：兩個 GitHub repo 在 2026-11-13 的連結檢查都回 404，點不進去；原始條目仍留在 [[topics/community-skills]]，原文已標失效。
%% 移出理由：連結 404（weekly-linkcheck 2026-11-13）＋首見後（10-13、09-02）零後續，依 community/weekly.md 策展規則第 4／4b 條移出；2026-11-14 /wiki-lint 6g %%
- **andrej-karpathy-skills**（08-29）：僅 GitHub Search 星數，無 forks／issues 佐證可查，增速異常，不作為獨立驗證訊號。

**一則細節**
- **Geosql 的「4 倍」只在連 Dekart 時成立**（2026-08-13 查證）：GeoSQL 讓 agent 把查詢結果經 Dekart 渲染成地圖、回看修正幾何錯誤；沒連 Dekart 時表現與一般 SQL agent 相當，先前細部數據加總不一致就是這個原因（[dekart.xyz 部落格](https://dekart.xyz/blog/claude-code-vs-aino-geospatial-agent/)、[Show HN](https://news.ycombinator.com/item?id=48829242)）。

%% 2027-01-02 移出 claude-mem、awesome-llm-apps、system-prompts-and-models-of-ai-tools 三列：首見超過 120 天且近 8 週日報零提及（community/weekly.md 4c）；原列在 git 歷史，claude-mem 另見 community-memory。 %%

%% 2026-12-22 主編裁決：目錄門檻改為 ⚡ 以上，268 列 ⏳ 與「用量／token 觀測工具」子表一次移出（無 archive 頁，原列在 git 歷史）；推薦細節點名過的 45 個補上連結。gflow-cli 那一則的附註隨列移除。 %%

---

## 參考來源

- [[topics/community-tech-patterns]] — 工作流模式與技術做法
- [[topics/community-tech-discussions]] — 概念辯論與設計哲學
- [[topics/official-community-gap]] — 官方 vs 社群缺口分析
- [[topics/skill-interest-watch]] — 社群工具規模榜：各類工具在 GitHub 上現在誰大、本週誰在漲
- [[topics/community-large-codebase-workflow]] — 大型 codebase 的四條做法主線，每條線都指回本頁的症狀列
- [[feature-radar]] — 官方功能熱度雷達
