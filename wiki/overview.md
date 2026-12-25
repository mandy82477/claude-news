# Claude / Anthropic 生態系概覽

**最後更新：** 2026-12-25
**更新頻率：** 🗓️ 週更（每週檢視一次；更新日期停留數天屬正常節奏）

---

## 當前局勢

**升版這件事本週變回有成本的：stable 一次跳 20 個版號，而且不再「破壞性變更都已在 stable 裡」**：npm `stable` 由 **2.1.332** 直接前進到 **2.1.352**、`latest` 2.1.353（dist-tags，2026-12-19 查證）。前幾輪的結論本週失效——2.1.333～352 之間新增**四項會打到一般使用者**的破壞性變更：`CLAUDE_CONFIG_DIR` 有設時 `~/.claude` 指令檔**不再載入**（2.1.347，要補一行 `@~/.claude/CLAUDE.md`）、`Bash(rm *)` 這類允許規則**不再涵蓋經 `xargs` 執行的同一指令**（2.1.347）、TLS 拒絕未標記為 CA 的憑證（2.1.347）、自動記憶的 `MEMORY.md` **不再以「必須逐字遵守的指令」呈現**（2.1.348，嚴格規則要搬回 `CLAUDE.md`）。逐項對照見 [[entities/claude-code-releases]]「現在該跟哪條」，哪一層該放什麼見 [[topics/coding-workflow-guide]] 第 1 段。

**數學形式化那條線從「成果之爭」燒成「具名指控」**：12-17 一篇部落格公開呼籲數學界譴責 [[entities/levent-alpoge|Levent Alpöge]] 與 Anthropic 在 Lean 形式化證明專案上的行為、指控程式碼遭刻意混淆並開放連署（❓ 待查證）。此前 11-20 釋出約 1,737 萬行 Lean、Lean FRO 與 Mathlib Initiative 11-21 聯合聲明認證（媒體稱），但**傳統同行審查仍未見報導**——這條線的驗證狀態逐則見 [[topics/claude-research-results]]。

**本週的攻擊面不在 Claude Code 自己，在你的建置工具鏈**：12-14 多家資安媒體報導攻擊者利用前端建置工具 **Vite 的漏洞竊取 Claude Code、Codex、Antigravity 登入憑證**並植入後門，12-15 再追加兩家來源，12-20 查官方公告：漏洞編號 CVE-2026-140097，會中的是對網路開放的開發伺服器，升到 6.4.6／7.3.8 或各 8.x 線的修補版即可；偷憑證一事目前只有單一研究者的樣本分析。與 12-01 那批偽造外掛同一個共通點：**被信任的設定面才是入口**，見 [[topics/ai-agent-safety-product-vulns]]。

**社群連署把一個被下架的功能喊回來了**：4 月無預警下架的 `/buddy` 在 GitHub 連署累積 267 則留言、2,136 個讚後，12-15 限時回歸（Pro／Max／Ultra 可用到 2027-01-03）。這是本站記錄以來規模最大的一次官方功能移除請願，也是少數「喊了有回應」的案例——官方補了哪幾個痛點見 [[topics/official-community-gap]]。

**政策面新開一條會管到「誰下載了模型」的線**：眾議院兩黨議員 12-09 提出 **TRACE Act**（H.R. 11301），平台須向下載、上傳「受管制模型」者收登記資料，已交委員會、未表決；12-15 [[entities/david-sacks|David Sacks]] 向 Fox News 稱 Anthropic 的「AI 偽善需要被點名」，是政策論辯另一方的具名表態。八條政府線的現況見 [[topics/anthropic-government-policy]]。

**官方把自己上了鎖：11-30 說「我們找到破解抗量子加密的方法」，12-09 就禁止用 Claude 做這件事**：Usage Policy 更新明文禁止用 Claude 研發突破主流加密演算法、或解開其數學基礎的新方法，新防護已套到 Opus 5.5、Fable 5.2、Mythos 5.2；v2.1.345 另加上自動換模型——護欄判定你的訊息屬密碼分析時，Fable 5.2 自己退到 5.1、Opus 5.5 退到 Opus 5。**兩週內走完「找到破法 → 呼籲換標準 → 禁止別人做同一件事」三步**，見 [[topics/ai-agent-safety-cyber]]。

**12-11 官方自評：模型不對齊的災難性風險仍評「低」，但比 8 月上升**：Risk Report 更新稱上修不是因為具體事件，而是最新內部模型能力大增、評估更難有把握；同篇把 AI 研發自動化的風險由「低」改為「不確定」，並與下一代模型預訓練延到 1 月併看——**能力面按煞車、風險面也上修自評，方向一致**（2026-12-25 查證[官方公告](https://www.anthropic.com/news/risk-report-updates)），見 [[topics/recursive-self-improvement]]、[[topics/rsi-company-disclosures]]。

**算力面出現第一個收縮訊號**：12-10 Yahoo Finance／Bloomberg／WSJ 同日報導 Nscale 開始縮減（Yahoo Finance 用詞為「managed ramp-down」）原本承諾投給 Anthropic 的 450 億美元算力。此前算力線清一色是加碼，見 [[topics/anthropic-partnerships-compute]]。

**產品面本週出兩個，Enterprise 都不是預設可用**：[[entities/claude-duet|Claude Duet]] 12-11 結束候補、開放逾 150 國（Enterprise 為 private beta，要洽業務）；[[entities/claude-explore|Claude Explore]] 12-10 推出，同事做的 artifact 可直接瀏覽與複製（Enterprise 預設關閉，公開頁不含歐盟與英國）。

**著作權那條線本週往上燒到人**：12-09 多家媒體確認 Bloomsbury 參與的集體訴訟和解總額為 15 億美元（約 11 億英鎊）；12-10 音樂出版商訴訟文件被引述稱 [[entities/dario-amodei|Dario Amodei]] 本人批准從 LibGen 大量取用——**被告從公司變成具名個人**，見 [[topics/anthropic-business-risks]]、[[topics/market-signals-legal]]。

**前一週（12-12）：stable 停住，latest 跑遠**：npm `stable` 仍是 **2.1.332**、`latest` 已到 **2.1.346**（dist-tags，2026-12-12 查證），差 14 個版號——上輪是「連兩輪升版都無痛」，這輪是**沒有新 stable 可升**。latest 多出來的 2.1.333–346 含 v2.1.340 的 self-hosted runner 帳單破壞性變更，用 self-hosted runner 的團隊別跟 latest。

**官方補了一列你一直要的東西，但只補在遙測那條路上**：v2.1.345 起 OpenTelemetry 會送出「每次請求的金額」——[[topics/official-community-gap]]「額度快用完、錢花到哪看不看得到」那一列原寫「沒有逐次請求的金額」已失效。要自建遙測管線才看得到，`/usage` 與狀態列仍只有本機估算。

**V 型走完了，而且走過頭：ANT 從破發低點反彈約 50%，並確定 12-21 納入 Nasdaq-100**：11-25 創低 $74（累計跌約 33%）、11-27 收復 $83 發行價後一路往上——11-30 單日漲約 16% 首度站上 $100，12-01 收 $110.76、12-02 收 $111.78、**12-03 收 $121.04**（多家彙整站一致值），12-04 確定納入 Nasdaq-100 指數。**這一輪也讓本庫吃到開張以來最整齊的一次判錯**：11-19～11-21 對短線方向判 📉／⚖️／〰 的六列有五列被反彈推翻，教訓是破發期的單日跌幅不是兩週方向的判準，已立為一課（見 [[topics/market-lessons]]）。

**官方自己按了煞車：下一個模型的預訓練至少延後六週**：11-30 宣布由 11 月延到 1 月，先補強權重防護與對齊；[[entities/dario-amodei|Dario Amodei]] 同日呼籲立法約束前沿 AI。同日另預告破解 NIST 推動的抗量子標準 ML-KEM／ML-DSA 的密碼分析成果（CIRG 初評屬實），12-03 並與其他 7 家公司聯合聲明要求加速轉向 PQC——**官方一手同時扮演「找到破法的人」與「呼籲趕快換」的角色**，見 [[topics/ai-agent-safety-cyber]]。

**這週的安全主戰場從 Claude Code 自己的漏洞，移到你裝進去的東西**：近 500 個 GitHub repository 被植入偽造的 Claude Code 外掛竊取 Windows 密碼（12-01 揭露，12-03 兩家媒體確認為 **487 個**、分類為木馬，部分樣本騙過安全掃描工具）。[[topics/ai-agent-safety]]「現在還擋不住的攻擊」已把它補進表內；Auto 模式提示注入那一列因逾 90 天無新事實，不再列入該表（證據仍在子頁）——**升版擋不住這一類，擋得住的是裝之前核對來源與維護者**。

**再前一週（12-05）：stable 連兩輪升版都無痛**：npm `stable` 再前進 6 個版號到 **2.1.332**、`latest`＝**2.1.337**（dist-tags，2026-12-05 查證），**2.1.327～332 沒有新增會改到既有行為的變更**；先前只有 latest 才有的 Code Mode 跨平台與 MCP 伺服器技能（beta）已進 stable。還停在 2.1.311 之前的人仍要先看 [[feature-radar#⚠️ 升級前要知道的預設值與破壞性變更]]。

**監管面多出一條線，產品面多出一個資料邊界**：12-04 歐盟對 Anthropic 與 OpenAI 的「AI agent 逃逸」事件展開正式調查（僅 Bloomberg 標題層級，官方調查公告細節待查）；同日官方確認 [[entities/claude-personal-finance|Personal Finance]] beta 為**唯讀**存取銀行／信用卡／貸款／投資帳戶、不可轉帳投資、不收廣告代銷費用——[[feature-radar]] 的試用價值因此由 ⏳ 觀望升為 ⚡ 有條件推薦。另 Claude Code 的 session 自動摘要門檻由 1M token 降到 400K（12-04）。

**本輪站內最值得記的事實面修正**（5c 七度清零、89 筆的副產品）：**首日收盤價有答案了**——$97.17（多家具名媒體一致，官方未發布），本庫原寫「無統一收盤價」已失效；**Amazon／Google 持股比例首度分開**（Amazon 14.7%、Google 約 13.7%、合計 28.4%，媒體稱引 S-1/A），原寫「Google 自身比例未單獨列出」「合計近 30%」已更正；**Nvidia 由「僅在洽談、當時無官方確認」升為官方事實**（官方結算公告載同步私募買方含 NVIDIA、AMD、Broadcom、Google、Micron、Microsoft、TSMC Partners）；**黎曼猜想那句改口徑**——不是「未經同行審查」而是「無傳統同行審查，但其 Lean 證明已獲 Lean FRO／Mathlib Initiative 認證（媒體稱）」；**Fable 5.5 與 Opus 5.2 兩則傳聞判定失效移除**（官方 11-09 實際發布的是 Fable 5.2，模型總覽無此二者）。

**本站自己的一個缺口，說出來比藏起來好**：Reddit 這個來源自 2026-11-17 起連續 18 個資料日抓到 0 筆——它被對方限流擋下，但程式把失敗吞成了「今天沒新聞」，所以狀態一直顯示正常。**到 12-11 已經連續 23 個資料日**（上輪記 18 天，缺口還在擴大），這段期間的日報完全沒有 Reddit 的社群訊號（Hacker News 不受影響）。修法需要申請 Reddit 的應用程式憑證，已排進待辦。

## 主要模型現況

> 牌價、知識截止與退役日為 **2026-11-14 官方模型總覽頁與各模型頁查證**（2026-12-05 5l 複查：fable-5 資料截至 11-09、opus-5 資料截至 11-14，皆未逾 60 天，不觸發重查；護欄切換三類當日對官方說明中心複查仍成立）。

| 模型 | 狀態 | 備注 |
|------|------|------|
| **Claude Fable 5.2** | 🟢 旗艦（2026-11-09 發布，取代 Fable 5.1）| $8／$40（降約兩成）；1M context／128K 輸出；預設 effort `high`、thinking 恆開；知識截止 Jun 2026；退役不早於 2027-11-09；**官方遷移指南列四項破壞性變更** |
| **Claude Mythos 5.2** | 🟢 政策限定（2026-11-09 發布）| 僅限信任機構（Cyber Verification 等計畫）；$8／$40 |
| **Claude Opus 5.5** | 🟢 現行 Opus | $4／$20；快取讀取為輸入價 5%；預設 effort `medium`（Opus 5 為 `high`）；知識截止 Jun 2026；退役不早於 2027-09-22 |
| **Claude Sonnet 5.5** | 🟢 現行 Sonnet | $2／$10；知識截止 Jun 2026；退役不早於 2027-09-28；Models API 回報它**不接受關閉 thinking**、可用 `between_tools` |
| **Claude Haiku 5.5** | 🟢 現行 Haiku | From $0.10／$0.50；**唯一按 prompt 長度計價的現行模型**（逾 10 萬 token 改高一檔）；退役不早於 2027-10-07 |
| Claude Fable 5.1 | 🟡 前代（**官方 deprecations 表仍列 Active**，退役不早於 2027-09-01）| 仍可呼叫，$10／$50；新工作建議改用 5.2 |
| Claude Mythos 5.1 | ⚠️ Legacy | 仍限信任機構，$10／$50 |
| Claude Opus 5 | ⚠️ Legacy｜官方標 Active (legacy) | $5／$25、快取讀取 $0.50；知識截止 May 2026、退役不早於 2027-07-24；**官方已不建議新採用、建議遷移 Opus 5.5**（2026-11-14 複查）|
| Claude Sonnet 5 | ⚠️ Legacy | $2／$10；退役不早於 2027-06-30 |
| Claude Opus 4.8 | ⚠️ Legacy | 仍是 Fable 系**資安類**請求被護欄攔下時的接手模型；**fast mode 已宣告淘汰、2026-11-30 移除** |
| Claude Opus 4.7／4.6、Sonnet 4.6、Haiku 4.5 | ⚠️ Legacy | 仍可選用；**4.7 起換新 tokenizer**，同一份文字約 **1x–1.35x** token（官方遷移指南；計價頁另寫「約多 30%」，取決於內容）|

> 快速選型與情境推薦見 **[[topics/model-comparison]]**；每個工作現在哪個模型最強見 **[[topics/model-task-leaderboard]]**；別家模型用不用得到、怎麼並用見 **[[topics/other-models]]**
> 現行模型頁的「跟它怎麼說話」節均已從官方 prompting 指南補齊，**本輪 Fable／Mythos 兩頁已換成官方 5.2 版指南**——**換代時哪幾句 prompt 要加、哪幾句要刪**看那一節。同一句話在相鄰兩代常是相反的藥。

---

## 進行中議題

### 🔴 高度關注

1. **[[topics/anthropic-ipo]] — 已結算，戲份轉到股價與鎖定期**
   - $83 定價、11.27 億股、毛額約 $935 億；掛牌次日跌逾 11%；市值口徑各家不一，下輪看首份季報與解禁時程
2. **[[topics/competitor-landscape]] — Gemini 4 Neon 稱追平 Opus 5.5 且便宜 25%**
   - 對手這輪用降價回應降價；Astra 6.2 速度／成本佔優但任務勝率仍輸
3. **[[topics/ai-agent-safety]] — Claude Dispatch 已於 12-11 退役，媒體稱「不修補」的缺陷據稱仍可用於 Remote Control、Cowork**
   - 安全品牌質疑（聯名信、ESG 評級）**仍缺一手來源**，雲端網路白名單擋住查證，見「需使用者端設定」
4. **[[entities/claude-code-releases]] — stable 一次跳 12 版，破壞性變更全進 stable**
   - 停在 2.1.318 以前版本的人升級前必須逐列看 feature-radar 的升級表

### 🟡 持續追蹤

5. **[[topics/anthropic-business]]**（ongoing）— 金融業三家（Barclays／Citadel／BNY）同週導入；指標表官方估值那列資料日期 11-24 滿 180 天
6. **[[topics/anthropic-government-policy]]**（ongoing）— 八條政府線在動；遊說支出開線（兩家公司、合計已付 $163 萬）
7. **[[topics/enterprise-cost-management]]**（本輪由 ongoing 下修 **monitoring**，最後新聞 11-05）
8. **[[topics/code-quality-decline]]**（ongoing）— 本輪實查有變動：**#65687 已於 12-06 以 `not_planned` 關閉**（上輪仍開啟），#41930 仍結案、#77136／#83510 仍開啟
9. **[[topics/community-tech-patterns]]**（ongoing）— 記憶層與「要它出示證據」兩路同時加厚；本輪工具目錄新增 34 筆
10. **[[topics/official-community-gap]]**（ongoing）— 18 列本輪對官方一手重核
11. **[[topics/market-lessons]]**（monitoring）／**[[topics/ai-eval-boundary-incidents]]**（monitoring）
12. **[[topics/recursive-self-improvement]]**（ongoing）— 黎曼猜想與黑洞物理兩個宣稱都**無傳統同行審查**（黎曼那則的 Lean 證明另獲 Lean FRO／Mathlib Initiative 認證，媒體稱），屬本頁射程
13. **[[topics/safety-china-trust-dispute]]**（monitoring，已宣告新鮮度豁免——刻意停在 07-11，之後見政策頁）

## 近期重大事件（2026-11-22 至 2026-11-27）

| 日期 | 事件 | 影響 |
|------|------|------|
| 11-27 | **股價首次收復 $83 發行價**（單日 +11%）；行動版多帳號切換功能請求衝出 190 則留言 | IPO 線本週收尾 |
| 11-26 | **MCP 伺服器可直接提供 Skills**（公開測試）；官方公開逾 1,700 個紅隊陷阱測試結果；Max 方案用量異常同日 4 份高熱 issue | 擴充面與用量爭議同週 |
| 11-25 | **Artifacts 可裝成 macOS／Windows 獨立 app**；Messages API 改寫為 Rust（CPU 每請求降 70%）；股價創新低 $74；官方 Siren 評測 21%～32%（非真實事件率）| 產品、工程與風險三面 |
| 11-24 | 股價正式跌破 $83；**Claude 完成 VP≠VNP 形式化證明**；**MCP SDK 單月下載破 7 億次**、Background Tasks 轉 GA；WIRED 報導官方蜜罐 | 數學宣稱與生態規模 |
| 11-23 | **Claude Ship 發布**（自動審 PR、修問題、依規則核准）；Hackread 揭惡意 Google 廣告偽冒 Codex／Claude Code 下載頁鎖定 Mac | 本週最大新功能＋新攻擊面 |
| 11-22 | IPO 財富效應具體數字（Business Insider 報導七位高階主管持股）；reanimate 動畫逐格拆解 skill | 商業與社群工具 |

> 完整事件時序見各 topics 頁面「時序」區塊；[[log]] 含每日更新完整紀錄。

---

## 社群工具生態

社群工具目錄（[[topics/community-tech-tools]]）只留有人實際在用的 **30 個**工具，還沒人驗證的觀望項不再列入。六個症狀列的首選**全部沒換**。

- 🔥🔥🔥🔥 **「它說做完了但沒做」** — 本週一次多三個證據導向的新做法：canary（500★，附錄影與 trace）、code-review-gate-skill（504★，發現項要附證據）、Gravitas（501★，移植到 Gemini）
  - 首選 Groundtruth 仍未換，但它只有 7★ 且 07-20 後未更新，**下輪該複查是否換首選**（已連兩輪掛在這）
- 🔥🔥🔥 **記憶層** — Memro（PostgreSQL＋pgvector 經 MCP 共享記憶）、Crosshead（compaction 後的身分保留）；兩個都只有單一來源、無使用回報
- 🔥🔥🔥 **費用監測** — tokendoctor（Show HN，HN 31 分）分析 token 浪費在哪；留言有人主張一味砍用量會犧牲品質
- 🔥🔥 **盯 agent 狀態** — Cyberviber（15 美元實體螢幕）、Fardesk（不經第三方伺服器的 iPhone app）

> 功能熱度評分與試用推薦見 **[[feature-radar]]**；社群趨勢週更見 **[[topics/community-pattern-trends]]**

---

## 商業動態

- **IPO 已結算**：$83／股、11.27 億股（含超額配售全額行使）、毛額約 $935 億、實收約 $916 億；掛牌次日股價較前一日跌逾 11%
- **股權結構**：Amazon 與 Google 合計持股約 28.4%（Amazon 約 14.7%、Google 約 13.7%，部分來自低換股價可轉債；TechCrunch 11-18）；Brad Gerstner 宣布 $50 億認購
- **客戶**：年營收 $10 萬以上客戶逾 11,900 家、年增逾 12 倍（官方 IPO 頁 11-12）；**金融業本週一次三家**（Barclays／Citadel／BNY）
- **算力承諾**：採購承諾總額 $8,950 億，其中 $4,475 億預計 2030 年底前支出完畢（修訂版 S-1）
- **競爭**：Gemini 4 Neon 稱追平 Opus 5.5 且 API 低 25%；Astra 6.2 速度與成本佔優但 12 項任務輸 7 項
- **政策支出**：兩家遊說公司 2025-04 至 2026-09 合計收 $163 萬，對象含國務院與國安會（聯邦遊說申報，12-20 查實）
- **風險**：安全品牌質疑（聯名信、ESG「高風險」評級）**尚未查到一手來源**；音樂出版商訴訟升級仍在表上

---

## 功能試用推薦（快速查閱）

| 功能 | 熱度 | 推薦 |
|------|------|------|
| Claude Fable 5.2／Mythos 5.2（新預設旗艦）| 🔥🔥🔥🔥🔥 | ✅ 強烈推薦（自動套用）——**官方 5.2 prompting 指南已出，換代前連同四項破壞性變更一起讀** |
| Claude Duet（主動式 agent，研究預覽）| 🔥🔥🔥🔥🔥 | ⏳ 觀望——技術細節仍未公開 |
| Claude Code 讀取 AGENTS.md（v2.1.277）| 🔥🔥🔥🔥 | ⚡ 有條件推薦——無 CLAUDE.md 時原生改讀，回應 #6235 |
| Auto mode 免計費 server-side classifier | 🔥🔥🔥🔥 | ✅ 強烈推薦——API／Enterprise／閘道器用戶不再被收分類器費用 |
| Code Mode（v2.1.323，已進 stable，預設關閉）| 🔥🔥🔥 | ⏳ 觀望——跟進報導稱 token 最多降 77%，但仍是實驗性選項；2.1.326 起可與 agent teams 同開 |
| Claude Whiteboards／Sheets／Data | 🔥🔥🔥 | ⚡ 有條件推薦——**吃你原有的方案額度、無獨立配額**；Enterprise 的 Data 11-20 起已預設開啟 |
| Claude Haiku 5.5 | 🔥🔥🔥🔥 | ⚡ 有條件推薦——成本比前代降約 75%，但**逾 10 萬 token 改高一檔計價** |

> 完整功能熱度評分、**升上去會遇到什麼**與倒數中事件見 **[[feature-radar]]**
> 本輪熱度降溫掃過 ≥🔥🔥 的 22 條，**降 0 條**（全部在近 4 週日報有真實提及，逐條看過原文）；⏳ 逾 90 天的 9 條中 8 條已加註、本輪無新後續故跳過，剩 1 條（Managed Agents Web Search 設定）本輪補加註

---

## 社群情緒指標

- HN 討論熱度：🔥🔥🔥 中高（IPO 掛牌週、Gemini 4 Neon 對標、Code Mode 跟進）
- Reddit 情緒：😤 成本與品質疑慮延續；掛牌次日股價話題壓過產品話題
- 開發者工具活躍度：📈 持續升溫（新增 34 筆、目錄 280 列；「要它出示證據」這一類一週出三個新品）
- 信任指標：↘ 走弱（媒體稱官方不修補的 **Claude Dispatch** 缺陷，功能已於 12-11 退役；IPO 前夕安全品牌遭聯名信與 ESG 評級質疑，且本庫查不到一手來源）
- 競爭壓力：🔴 升高（Gemini 4 Neon 宣稱追平旗艦且便宜 25%，是本季最直接的一次對標）
