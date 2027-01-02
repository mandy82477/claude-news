---
page: "topics/competitor-landscape"
kind: "topic"
status: "ongoing"
domain: "💼 商業"
last_updated: "2027-01-02"
last_news_update: "2026-12-31"
status_main: "ongoing"
days_since_news: 2
parent: null
children: "['topics/competitor-landscape-archive']"
page_role: "hub"
days_since_news_subtree: 2
inbound_links: 100
attribution_count: 440
attribution_last: "2026-12-31"
top_source: "blog"
pending_count: 2
pending_overdue: 0
pending_next_review: "2027-01-16"
pending_signalled: 1
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# AI 編碼工具競品動態

**狀態：** ongoing
**領域：** 💼 商業
**開始日期：** 2026-04
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-31
%% 拆頁評估 2026-10-31：不拆（理由：分不出群／每群太薄）。正文約 585 行，未過 600；各節所答＝摘要／對手雷達／硬答案／競品定價對照／雷達細節＝「各家競品現在站哪、誰衝擊最大」（約 200 行）；時序＝同一題的逐日證據（約 320 行，條目按對手分散在 10 餘家，每家不到 60 行，按對手切出來是 log 不是故事）。現況群與事件流答同一題，且雷達列的衝擊度靠時序支撐；30 天內無官方事件改變分法。時序已加月份分組層（日期錨點全庫無人連入）；2026-08 時段 11 月滿 3 個月後走蒸餾。 %%
**蒐集邊界：** 以 Claude 為參照系的競品動態為主，另針對競品發布與定價定向補抓（每日至多 2 則）；競品自身未與 Claude 對比的發布可能延遲或缺漏。**帶跑分數字的第三方對照評測收不到**——這類內容多發表於對照型部落格，不在本站蒐集範圍，因此本頁的競品能力比較以官方數字與社群並排實測為主，缺口處改指向外部活榜單（見 [[topics/model-comparison]] 的外部評測榜單節），不自行推算。

> **本週衝擊**（2026-12-31）
> - 🔴 **GPT-6.3 Astra：OpenAI 自報成本十分之一，Artificial Analysis 實測每任務約四分之一（$8.71 對 Fable 5.2 的 $32.67）**——指數 61 對 62，榜首是 Opus 5.6 的 65（2026-12-25 查）；牌價同為 $8／$40，差在每任務用量（推論），在意帳單者拿自己的任務試跑。
> - 🔴 **Microsoft 稱自研編碼模型 MAI Code 2 效能比得上 Claude Opus 5.5、成本僅其 5%**（ZDNET／GeekWire／Kingy AI 轉述）——目前只有廠商數字與媒體轉述，沒有官方牌價或第三方跑分，先別照這個比例重算預算。
> - 🔴 **Gemini 4 Neon 發布，DeepMind 稱程式撰寫能力追平 Opus 5.5，OODA Loop 稱 API 價比 Opus 5.5 低 25%**——成本與能力宣稱同時出現，在意兩者的人都該重新比價，但編碼追平屬官方自述；第三方 Artificial Analysis 智慧指數 Neon 為 59、GPT-6.3 Astra 61、Opus 5.6 為 65（2026-12-25 查）。

---

## 摘要

競爭的主戰場已從「誰更強」移到「誰更便宜」：Meta 以三層訂閱打價格戰、Google 推低價企業方案、中國市場出現「免費夠用」的論述。同一時間開源陣營把旗艦模型的權重也放了出來，低價層第一次同時具備可用的工具與可用的模型。對用 Claude 的人，眼前要判斷的不是換不換，而是自己所在的那一層有沒有出現可比的價格或能力落差——下方「對手雷達」即按這個標準排序。

## 對手雷達

> 想查某一家的模型「我用不用得到、怎麼跟 Claude 並用」，看 [[topics/other-models]]；本表只排「衝擊多大」。

> 衝擊度量的是「若這則屬實，你要不要改變什麼」；證據夠不夠硬是另一欄，兩者分開看。排序：衝擊度降序，同級以最新動態日期新者在上。

| 對手 | 最新動態（日期） | 衝擊面 | 衝擊度 | 這個消息有多硬 |
|---|---|---|---|---|
| **Google（Gemini）** 🏢 | 12-18 **Gemini Helium** 發布，每百萬 token $1.50／$7.50，同日上 GitHub Copilot；Neon（11-19）官方稱寫程式追平 Opus 5.5 → 低價位該重新比價 | 定價 | 🔴 | Helium 牌價為 Google 官方一手（12-20 查證），官方只與自家模型比、未與 Claude 比；Neon 的追平為 DeepMind 自述，價格對比僅 OODA Loop 轉述 |
| **Microsoft／GitHub** 🏢 | 12-17 Copilot 上 Xcode GA；AA 測 **Copilot Fusion** 每任務成本約 Claude Code 一半；自稱 **MAI Code 2** 成本僅 Opus 5.5 的 5% → API 計費者該比價 | 定價 | 🔴 | Fusion 有 AA 第三方數字，但評測由 GitHub 出資；MAI Code 2 只有廠商說法，無牌價或第三方跑分 |
| **OpenAI（Codex CLI／ChatGPT Work・GPT-6.3 Astra）** 🏢 | 12-11 發布 **GPT-6.3 Astra**；OpenAI 稱成本十分之一，AA 實測每任務約四分之一（$8.71 對 $32.67），指數 61 對 Fable 5.2 的 62 → 編碼帳單有感 | 定價 | 🔴 | AA 第三方評測（12-25 查證）；自報十分之一與 AA 四分之一測的是不同測試；12-20 時幻覺率 64% 高於 Fable 5.2 的 59% |
| **DeepSeek** 🏢 | 11-01 發布自主程式開發「超級 agent」挑戰 Claude Code；11-02 Techzine Global 稱為開源版替代品 → 權重開放範圍與發布規模待觀察 | 能力 | 🔴 | 跨 5 媒體同報（Bloomberg／南華早報／Investing.com／Stocktwits／Techzine Global），功能細節與定價均未附；V4-Pro 費率已查證 ⟨Q-01⟩（見「競品定價對照」） |
| **Moonshot AI（Kimi K3.1 Pro）** | 10-23 K3.1 Pro 上 Kimi API（權重未開源），The Decoder 稱逼近 Opus 5.5；K3 開源版成本約三分之一 → 逼近說法尚無數字可核 | 能力 | 🔴 | 弱訊號：媒體標題無量化數字，官方發布經 Simon Willison 轉述；K3 量化實測見雷達細節 |
| **xAI（Grok）** | 12-30 NYT 獨家：SpaceX 疑似蒸餾 Claude 訓練 Grok、一度遭中止存取；Musk 稱爭議已解決 → 顯示 Anthropic 嚴管蒸餾，API 訓練用途者注意 | 政策 | 🟡 | 12-30 NYT 獨家＋Gizmodo／Decrypt／The Information 等跟進；存取中止規模與期間未載，細節見 [[topics/anthropic-business-risks]] |
| **Alibaba（Qwen4／Qwen3.8）** | 12-07 媒體稱 **Qwen4** 在會計任務打平 Sonnet 5.5、成本僅 1/167；開放權重的 Qwen3.8-Max 仍免費 → 低價層多一個選項，先拿自己的任務試 | 能力 | 🟡 | Qwen4 僅 TIKR 標題，測試方法未附；Qwen3.8-Max 官方 benchmark 已查證 ⟨Q-03⟩ |
| **Cursor** 🏢 | 10-27 把自家 coding agent 包成 TypeScript SDK，開放任何人在自己程式裡呼叫建置 → 從「工具」升級為可嵌入他人產品的平台，評估自建 agent 的人多一個選項 | 生態 | 🟡 | Startup Fortune 單一來源，SDK 能力範圍與定價未載 |
| **OpenCode** | 10-17 起 Console 資安事件，存放的 Anthropic 等 API 金鑰可能外洩、初估波及約 1.4% 使用者（10-19 報導）→ 金鑰放在上面的人先換金鑰；仍是開源免費的替代選項 | 生態 | 🟡 | The Hacker News、XenoSpectrum 報導；「餘額歸零」一說查無官方，見 [[entities/opencode]] |
| **Meta（Muse Code／Muse Glimmer／Muse Wonder）** 🏢 | 官方發布新前沿模型 Muse Wonder／Full，主打法律、金融、健康等 agentic 任務並宣稱具 frontier coding 能力（10-12）→ 模型層再添一位對手，直接比拚 agentic coding | 能力 | 🟡 | Meta Newsroom 官方一手；benchmark、定價、與 Muse Code 整合關係均未見 |
| **Zhipu Z.AI** | GLM-5.3 主打資安、稱抓 bug 優於 Anthropic 與 OpenAI（08-17）→ 靠 Claude 做安全審查的人值得找機會實測對照 | 能力 | 🟡 | 2 家媒體，無方法論；10-05 所傳 Anthropic 背書不實，官方是就其網攻能力示警 ⟨Q-08⟩ |

- **Gemini 4 Carbon**：10-28 發布，Google 稱 AA Index v5.0 第一。
- **Microsoft／GitHub 為什麼是 🔴**：Copilot Fusion Max 每任務約 $5.59，Claude Code＋Opus 5.5 Max 約 $11.42（AA，2026-12-20 查證），是讀者已在用的編碼層出現可比的價差；MAI Code 2 若屬實，價差更大。
- **Zhipu Z.AI**：另稱 GLM-5.3 在 Cursor 找到「嚴重漏洞」（08-15），未見 Cursor 官方回應。免費 ZCode（07-06）對標 Cursor 與 Claude Code。
%% 維運備忘 2026-12-25：Zhipu 由 🔴 降 🟡，廠商自身動態停在 08-17、逾 90 天；雷達細節子節併回本表。 %%

**🏢 圖例**：具名企業採用記錄（見 [[topics/enterprise-tool-tracker]]）或官方企業方案，缺一不標。企業評估候選名單：雷達表帶 🏢 者；具名採用／退出記錄見 [[topics/enterprise-tool-tracker]]。

**懸置細節**
- ⟨Q-06⟩ 已查證（2026-09-20，[antigravity.google/docs/plans](https://antigravity.google/docs/plans/)）：企業存取走 Gemini Enterprise Agent Platform，Google Cloud 消費制計費，無固定席位價，不支援 BYO-key／合約制組織方案。
- 個人方案不變：Pro ~$20／Ultra ~$100／Ultra 20x $200。
- ⟨Q-07⟩ 已查證（2026-10-17，[OpenAI 定價頁](https://developers.openai.com/api/docs/pricing)，以搜尋摘要讀取，直連失敗）：GPT-6.1 Sol 標準價 $2 input／$0.10 快取／$10 output 每百萬 token，GPT-6 Astra $10／$1／$50，Sol 約為 Astra 的五分之一。
  - 對照 Claude 官方定價：Sol 與 Sonnet 5.5（$2／$10）同價，約為 Opus 5.5（$4／$20）的一半。「改預設」是否見於官方 Codex 更新紀錄，2026-10-17 未查得。
- ⟨Q-08⟩ 已查證（2026-12-26）：「Cursor、Anthropic 雙重背書」（finance.biggo.com）不成立。Anthropic [09-29 研究](https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities)是就 GLM-5.3 網攻能力示警，不是背書。
  - Cursor 側有佐證（檢索摘要）：[Cursor 文件](https://cursor.com/docs/models/glm-5-3)列 GLM 5.3 為 Z.ai 最新開放權重編碼模型（需手動加入、計第三方額度池）；Cursor 10-01 的 X 貼文稱 GLM 5.3 Max 是其內部 CursorBench 4.0 得分最高的開放權重模型（SmartScope 轉述）。「雙重背書」只有 Cursor 一半有跡可循。

%% 維運備忘：上表上限 12 列，⚪ 級一律不佔列，動態只記在下方清單。2026-12-31：xAI 因 SpaceX／Grok 蒸餾爭議重新升表（🟡，政策面），表由 10 列增至 11 列，未觸發讓位。 %%
**未列入上表**（⚪ 級）：Kiro（AWS，08-03，spec-driven 編碼 agent，Free 至 Power $200 五級訂閱，官網定價 08-13 查證，標題並列的 80.8% SWE-bench 歸屬未獲證實；逾 90 天無新動態）、Proton（Lumo Code，12-10 推出，開源「隱私優先」編碼代理，直接對標 Claude Code，功能與隱私設計細節未見報導，尚無對比對象）、Amazon（Ergo 1.0，12-01 推出主打比 Anthropic 與 OpenAI 更低價；12-07 第三方基準 Code Review Bench／Kodus 稱其每 token 成本低於 Opus 5.5／Sonnet 5，$/token 數字與審查準確度對照未附，HN 32 分）、Hob（FrigadeHQ，10-26，MIT 授權本地端桌面 app，比照 Claude／ChatGPT 桌面版但模型於本機執行，尚無對比對象）、Base44（Wix，09-28，Base Code 直接對標 Claude Code 與 Cursor，具體定價與能力未見）、騰訊 Hy4（08-29，開放權重 770B、不含視覺，尚無對比對象）、Slack Code（Salesforce，08-26 官方確認，整合 Claude 與 ChatGPT 而非取代）、Inherent（08-23，公司自宣）、Thinking Machines Inkling（07-20 首款開源權重模型）、Perplexity（12-18 推出自家 vibe coding 工具，SiliconANGLE 稱直接對打 Claude Code 與 Cursor，功能與定價未附；The New Stack 同日稱該工具於一項主流程式碼基準測試勝過 Claude Code 與 Antigravity，測試名稱與分數未附；9to5Mac 12-19 稱 Perplexity for Mac 新增一鍵匯入既有 Codex／Claude Code 設定，匯入範圍未附）、中國 360 Tulongfeng（06-28，網路安全 AI，對標 Mythos 5）、Sakana AI Fugu（06-28，宣稱對標 Fable 5）、Google 未命名競品（Sergey Brin 主導，04 月起無新動態）、Reflection（10-06，開源權重新創，NYT 稱崛起為 Anthropic 新挑戰者，模型與數字未見）；AgentConnect（新聞稿自宣）依准入不入表。

## 硬答案

> 每條都要能回答「依據是什麼、哪天查的」；跨家跑分數字不寫在這裡，見 [[topics/model-task-leaderboard]]。

- **GPT-6.3 Astra 真的只要十分之一成本嗎？** 第三方量到的是約四分之一——Artificial Analysis 實測每任務 $8.71 對 Fable 5.2 的 $32.67，指數 61 對 62；牌價同為 $8／$40，「十分之一」是 OpenAI 自報、測的是不同測試（2026-12-25 查證）。
- **跨模型路由（GitHub Copilot Fusion）會不會改變選 Claude Code 的成本論點？** 會動到 API 成本的比較，動不到訂閱比價——Artificial Analysis 評測：Fusion Max 60 分、每任務約 $5.59，對 Claude Code＋Opus 5.5 Max 62 分、約 $11.42（2026-12-20 查證）。
  - 「一半」是 API 每任務成本、不是訂閱價，不能拿來重算訂閱比價；評測由 GitHub 委託並出資，FrontierCode 單項 Fusion 51 對 56（[評測原文](https://artificialanalysis.ai/articles/github-copilot-fusion-orchestrates-anthropic-and-openai-models-to-balance-performance-and-cost)）。見「對手雷達」Microsoft／GitHub 列。
- **Claude Code 比 Codex 貴多少？** shattered.io 稱 Claude Code 每百萬 token 約 $8（輸入）／$40（輸出），Codex 約 $2／$10，價差達 4 倍；方法論、對應模型版本與是否與官方牌價同一口徑均未載，單一來源（2026-11-26 查證）。
- **Astra 6.2 比 Fable 5.2 便宜快，代表更強嗎？** 不一定——BigGo Finance 稱 OpenAI Astra 6.2 在速度與 API 成本上勝過 Claude Fable 5.2，但 12 項任務裡輸了 7 項；任務清單與方法論未附（2026-11-19 查證）。
- **Claude Code 是不是最貴？** 是，也最快——Composio 以 30 項真實工具任務實測：Claude Code $0.195／任務（122 秒，最快），OpenCode $0.073／任務（約 2.7 倍價差）（2026-08-13 查證，此後未回訪）。
- **Gemini CLI 還免費嗎？** 不是——2026-06-18 起免費／Pro／Ultra 帳號停止 Gemini CLI，併入 Antigravity CLI，個人開發者需轉付費 API key（2026-08-13 查證，此後未回訪）。

%% 維運備忘 2026-11-26：汰除「GitHub Copilot Pro+ $39 比 Claude 便宜嗎」（2026-05-06 查證），結論已見「競品定價細節」久未更新註記。 %%
%% 維運備忘 2026-12-22：照上限 6 條汰除三條 2026-08-13 查證的舊條——「Codex 和 Claude Code 誰強」（無單一答案，指向已刪的查證快照）、「Kiro 標題那個 $200」（是 Kiro 自身 Power 方案月費，雷達表 Kiro 列已載）、「便宜的 harness 真的省嗎」（Databricks 實測 GLM 5.2 省約 34%、Pi harness 在 Opus 4.8 high 下便宜約 2.08 倍；舉例模型已換代，結論仍見 2026-07 時段總結「成本實測」）。上限與層數由 scripts/check_competitor_page.py 看守。 %%
%% 查證紀錄（Fusion，原掛在條目下）：10-29 The New Stack 稱 Fusion 勝 Claude Code、成本減半；2026-11-14 查得數字源自 AA Coding Agent Index。11-21 搜尋摘要：GitHub 11-17 changelog 稱 Fusion Max 在 Terminal-Bench 4.1 為 71.2%（GitHub 自稱）、Coding Agent Index 60 分、較 Claude Code＋Opus 5.5 Max 低約 2 分而每任務成本約一半；AA 10-28 評測用的是 Terminal-Bench 4.0（71 分），兩版本不可直接比較。12-05 複查：github.blog、artificialanalysis.ai 兩個原頁仍讀不到，屬搜尋摘要層級。評測綜合指數等權計 Terminal-Bench 4.0、FrontierCode、SWE-Atlas-QnA-AA；每任務約 720 萬 token、約為 Opus 5.5 的一半；「快約 40%」為 GitHub 自稱、AA 未獨立驗證（The New Stack https://thenewstack.io/github-copilot-fusion/）。12-16 日報再見 GitHub 宣稱 Fusion Max 成本勝過競品，對照對象與測試方法未附。12-19 搜尋摘要：AA Coding Agent Index v2.1（12-04）Fusion Max 60 分居 17 個 agent 之首、每任務約 $4.13，對 Claude Code＋Opus 5.5 Max 約 $12.61（媒體稱 FourWeekMBA、Unite.ai；AA 原頁未讀）。官方 changelog 只確認 10-28 GA。12-20 讀到 AA 評測原文：Coding Agent Index v2.0 三項測試等權合併，成本依模型 token 計價。 %%

## 競品定價對照

> 這裡回答「競品各多少錢」。Claude 自身方案價格不重複列，完整版本見 [[entities/pricing]]「我的方案現在有什麼」。數字均回溯 `news/` 原文查證；查無具體公開數字者依懸置標記語法標示，不可假設。
> **vs Claude** 欄基準取自 [[entities/pricing]] 2026-08-20 牌價（Sonnet 5 $2/$10 per Mtok），比例隨兩邊調價變動；訂閱制或免費工具無按 token 計費基礎，標 `—` 並註明理由。

| 工具/模型 | 定價 | vs Claude | vs Claude 定位 | 來源日期 |
|---------|------|-----------|--------------|---------|
| Gemini 4 Argon（Google） | $2／$10 per Mtok（API，input／output） | 1.0×／1.0×（與 Sonnet 5 $2/$10 per Mtok 同價） | 官方稱 Vals Index 多項基準第一；Vals 榜 68.90% 居首、領先 Sonnet 5.5 的 67.04%（12-05 查） | 2026-10-13（官方） |
| Muse Wonder Full（Meta） | $50／月（消費者訂閱） | —（訂閱制，非按 token 計費，不可比） | 主打法律、金融、健康等 agentic 任務；與編碼工具 Muse Code 定位不同，官方未掛牌獨立頁 | 2026-10-13（Google News/Kingy AI，僅標題可用）|
| Muse Code / Muse Spark 1.2 / Muse Glimmer（Meta）| 按量計費：標準層 $1.25／$4.25、Contributor 層 $0.10／$0.20（每 M token）；Glimmer 開源免費 | 標準層≈0.43×、Contributor 層≈0.02×（對 Sonnet 5.5 $10/Mtok 輸出）；Glimmer 免費 | 明確對標 Claude Code 與 Codex，第一步策略是價格而非能力 | 2026-09-01（定價數字為媒體整理，2026-08-13 查證）|
| DeepSeek（V4-Pro／V4 Flash／Lindy 案例）| 官方查證：V4-Pro 輸入 $0.66／輸出 $1.98（離峰，每 M token，快取未命中；尖峰時段雙倍）；V4 Flash（官方頁列「DeepSeek-Flash」）輸入 $0.15／輸出 $0.60（離峰） | V4-Pro 輸出≈0.198×、V4 Flash 輸出≈0.06×（對 Sonnet 5 $10/Mtok 輸出，離峰價） | 低價 Flash／高價 Pro 雙軌已證實；Lindy 全量切換每月省數百萬美元 | 2026-08-14 上線（Google News/VentureBeat）；定價 2026-09-20 查證（[DeepSeek 官方定價頁](https://api-docs.deepseek.com/quick_start/pricing/)）|
| Alibaba Qwen3.8-Max（已查證 ⟨Q-03⟩）| 免費開放權重（Hugging Face／ModelScope） | 免費（無倍數可算） | 2.4 兆參數（95B 啟用），Terminal-Bench 2.1 得 86.6（Opus 4.8／Fable 5 同 84.6），細節見下方 | 2026-08-04 首報；08-03 發布＋benchmark 09-20 查證 |
| Cursor | Hobby 免費／Pro $20／Pro+ $60／Ultra $200／Teams $40/user／Enterprise 客製 | —（訂閱制，不可比） | 已查證：SpaceX 收購後未見因收購而生的定價異動，6 級方案為既有架構延續 | 2026-08-13 查證（收購確認 2026-06-17）|
| OpenAI Codex CLI | Free（試用）／Go $8／Plus $20／Pro 5x $100／Pro 20x $200／Business $30/user／Enterprise 客製 | —（訂閱制，不可比） | 已查證：2026-04-02 起改按 token 用量計費，非固定訊息數 | 2026-08-13 查證（多方比較站彙整）|
| GitHub Copilot（加購 AI credits） | $10 ＝ 1,500 credits（加購制，非月費） | —（credit 制非按 token 計費，不可比；單個 credit 對應的底層模型與 token 量未載） | 2026 年方案彙整頁換算，與既有 Pro+ $39 月費訂閱層屬不同計費面，關係未載 | 2026-10-23（shattered.io，單一來源，僅標題可用）|
| Gemini CLI / Gemini 系列 | 已查證：Free $10 一次性／Pro $60/月／Max $200/月；2026-06-18 起免費層併入 Antigravity CLI | —（訂閱制，不可比） | 免費層緊縮後，個人開發者需轉 Antigravity CLI 或付費 API key | 2026-08-13 查證（多方比較站彙整）|
| Grok 4.5（xAI） | $2／$6 per Mtok（input／output） | 輸入 1.0×、輸出 ≈0.6×（對 Sonnet 5 $2/$10 per Mtok） | 官方自報 SWE-Bench Pro 64.7%，低於 Opus 4.8 的 69.2% | 2027-01-02 查證（[xAI 公告](https://x.ai/news/grok-4-5)，搜尋摘要） |
| MAI Code 2（Microsoft） | 未見官方掛牌價；廠商稱效能比得上 Opus 5.5、成本僅其 5% | ≈0.05×（對 Opus 5.5 $4/$20 per Mtok，比例為廠商概估，非官方 $ 數字） | 首次由 Microsoft 自研編碼模型直接對比 Claude 定價；具體牌價與第三方跑分未見 | 2026-11-17（Google News/ZDNET；GeekWire；Kingy AI）|
| GPT-6.3 Astra（OpenAI API） | 272K 輸入 token 以下 $8／$40 per Mtok；以上 $16／$60 | 輸出 2.0×（對 Opus 5.5 $4/$20）；牌價與 Fable 5.2 同為 $8／$40 | AA 實測每任務成本約 Fable 5.2 的四分之一（$8.71 對 $32.67） | 2026-12-11（Artificial Analysis，12-25 查證）|

**競品定價細節**
- ⟨Q-01⟩ 已查證（2026-09-20，[DeepSeek 官方定價頁](https://api-docs.deepseek.com/quick_start/pricing/)）：V4-Pro 輸入 $0.66／輸出 $1.98（離峰，快取未命中）；V4 Flash 輸入 $0.15／輸出 $0.60（離峰）。
- V4-Pro 輸出約為 V4 Flash 的 3.3 倍，確認雙軌定價策略屬實；尖峰時段（UTC 01:00–04:00、06:00–10:00 週一至五）雙倍。
- **DeepSeek 雙軌與對比對象**：V4-Pro 隨開源工具 Harness 同步上線，API 定價較 V4 Flash 高，可能為「低價 Flash／高價 Pro」雙軌策略（推論）；KuCoin「逼近 Claude 3 Opus」是 DeepSeek 對 Claude 的比較，與內部兩模型互比不可混用。
- 🔎 **查無官方**（標 2026-08-13｜查 DeepSeek V4 Pro、Claude 3 Opus｜複 2027-02-02｜訊 2026-09-06）：09-06 日報（tech-insider.org）標題稱 V4-Pro 對 Opus 5、Gemini 3.1 有「15 分差距」；官方未載。
  - 2027-01-02 查：[官方模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)（僅見搜尋摘要）對照的是 Opus 4.8：Terminal-Bench 2.1 87.9 對 85.0，HLE 無工具 42.7 對 49.8（廠商自報）。
  - 此前對標為 Claude 3 Opus（KuCoin）；DeepSeek API 文件站 2027-01-02 仍連不上。
- **Lindy 案例（06-29，CNBC）**：AI 新創 Lindy 100% 流量自 Claude 切至 DeepSeek，每月省下數百萬美元，屬企業級大規模用量的相對節省，非單一訂閱價格對比。
- **Muse Code 定價來源**：定價數字為媒體整理（Wavect、The New Stack），Meta 官方獨立掛牌頁未見（2026-08-13 查證）；09-01 三訂閱層與「20x」折扣層的實際費率均未公布。
- ⟨Q-03⟩ 已查證（2026-09-20）：08-04 Decrypt 所稱「免費最強模型」即 08-03 正式發布的 **Qwen3.8-Max**——2.4 兆參數（95B 啟用）MoE、1M context，權重開源。
- 官方 benchmark：31 項文字測試 Fable 5 奪 15 冠、GPT-5.6 Sol 9 冠、Qwen 7 冠；Terminal-Bench 2.1 得 86.6（Opus 4.8／Fable 5 同 84.6）。「幾乎追平」與官方數字大致吻合，非誇大。
- **Kiro 的 80.8% SWE-bench**：該分數歸屬（Kiro 或 Claude Code）查證後仍未見官方或後續報導證實，kiro.dev 官網未列此分數。
- ⟨Q-04⟩ 已查證（2026-09-20）：5.4 倍統計基礎為 npm registry 公開下載數字——2026-07-31 止 30 天窗口 Claude Code 44,264,901 次 vs OpenCode 8,245,142 次，方法公開可驗證，非黑箱推算，脈絡見 [[entities/opencode]]。
- ⟨Q-05⟩ 已查證（2026-09-20，[Cline 官方 FAQ](https://cline.bot/faq)）：Cline 工具免費、僅收所接模型 token 費；官方載明免費模型（如 Gemini）常遇 rate limit，惟未公布量化上限數字。
- **已移出表**：GitHub Copilot Pro+（$39/月，Opus 採 27 倍加價換算）來源日期 2026-05-06 已逾 90 天，結論保留於「硬答案」；Kimi K3、HydraFusion 僅有相對成本的定性宣稱、無掛牌價，改記於「對手雷達」硬度欄與「雷達細節」。
- **GPT-6.3 Astra（2026-12-11 發布，取代 GPT-6.2 Astra；[Artificial Analysis 評測](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)，2026-12-20 查證）**：牌價 272K 輸入 token 以下每百萬 $8／$40、以上 $16／$60；每個 Index 任務當時為 $6.13，Fable 5.2 為 $26.54。
  - 約四分之一，不是 OpenAI 自報的十分之一；兩者比的是不同測試。
  - **現值（2026-12-25 查，[AA 排行榜](https://artificialanalysis.ai/leaderboards/models)）**：Opus 5.6 為 65、Fable 5.2 為 62、GPT-6.3 Astra 61、Gemini 4 Neon 與 Sonnet 5.6 同為 59。
  - 每任務花費現值：GPT-6.3 Astra $8.71、Fable 5.2 $32.67、Opus 5.6 $11.54、Neon $7.54。
  - 評測文當時（12-20 查）：Astra 64、Fable 5.2 為 65、Neon 62；幻覺率 Astra 64%、Fable 5.2 為 59%。
  - **Neon 為何有過三個分數**：61 是 12-05、62 是 12-20 當時的讀數，現值 59；同站分數後來有調整，原因排行榜頁未載。
  - 牌價與 Fable 5.2 同為 $8／$40，每任務成本差來自用量而非單價（推論）。
  - 該頁註明 12-18 有新版指數 v5.1、當時 Fable 5.2 仍微幅領先；OrcaRouter 對照原文僅標題可用。
- **Gemini Helium（2026-12-18，[Google 官方](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)，2026-12-20 查證）**：每百萬 token 輸入 $1.50／輸出 $7.50，輸出約 Opus 5.5 $20 的 0.38×；context 1M。
  - 定位高用量、平行 subagent、日常複雜任務；可用於 Gemini API、AI Studio、Antigravity、Gemini app；官方只與自家 Hydrogen、Neon 比，未與 Claude 比。
- **Gemini 4 Carbon（2026-11-10，Simon Willison，單一來源）**：上線價 $2／$10 per Mtok，12-01 起翻倍為 $4／$20；對 Claude 輸出約 1.0×（對 Sonnet 5 $10/Mtok）上線期間、2.0× 後（12-01 起）約同 Opus 5.5 $4／$20。官方牌價頁未查證；定價對照表已逾 12 列，未新增列。
- **GitHub Copilot 加購 credits（2026-10-23，shattered.io，僅標題可用）**：$10 可換 1,500 AI credits；credit 與底層模型、token 量的對應關係未見報導，與已移出表之 Pro+ $39 月費（27 倍加價換算，2026-05-06 查證）是否同一套計費口徑待查。
- **久未更新（2026-10-13，表滿 12 列換手，讓位給 Gemini 4 Argon、Muse Wonder Full）**：Antigravity（Google）Free／Pro ~$20／Ultra ~$100／Ultra Max $200，依附 Google AI 訂閱框架（2026-07-23，2026-08-13 查證）。
- **久未更新（2026-11-18，表滿 12 列換手，讓位給 MAI Code 2、GPT-6.2 Astra）**：GPT-5.6（OpenAI，07-30 查證，已被 GPT-6.2 世代取代）、Kiro（AWS，08-13 查證）、OpenCode（08-01，完整脈絡見 [[entities/opencode]]）。
- Cline 免費工具、token 費用另計，介於 Claude Code 與 Copilot 間的免費替代（2026-07-22，Google News/tech-insider.org）。兩者均訂閱制／免費工具，不可按 token 換算 vs Claude。
- **Cline $9.99／月 = ClinePass（2026-12-12 查證）**：Cline 官方 [ClinePass 頁](https://cline.bot/cline-pass)稱標準價 $9.99／月（頁面提到促銷期但未載促銷價；$4.99 僅見他處說法，官方頁沒有這個數字），為**選配的開源權重模型存取包**
- ClinePass 補充：包含 Z.ai、Moonshot、DeepSeek、MiniMax、Qwen 等開源權重模型，宣稱用量為標準 API 的 2–5 倍；Cline 本體仍免費、不需 ClinePass，其他模型照 API 費率另計。shattered.io 稱「Cline 月費 $9.99」的說法不精確；與 09-20 官方 FAQ（免費＋token 費）不矛盾
- ClinePass 官方頁已於 2026-12-12 直讀：含 14 個開源權重模型，用量為標準 API 限額的 2～5 倍，可隨時取消、續約前仍可用至當期結束
- **pi-coding-agent**：低成本編碼 agent 的成本數字已升格為「硬答案」條目（Databricks，2026-08-13 查證）。
- **Grok vs Claude 對照改用 $8／$40 基準（2026-12-19，shattered.io，僅標題可用）**：同一報導稱「Claude」為 $8／$40 per Mtok，對應型號未指明；該數字與本頁 Fable 5.2 官方牌價一致（見 [[entities/pricing#模型 API 定價現況]]），Grok 自身價格（$2／$6）與既有查證一致，無新數字。
- **GLM-5.2 外部榜單佐證**：FrontierSWE 74.4 vs Opus 4.8 75.1、Terminal-Bench 2.1 81.0、SWE-bench Pro 62.1；單一外部來源、非日報進料，使用者 2026-07-17 手動查證，詳見 [[log]] 該日 Query 條目。

已查證（2026-09-20）｜**中美 AI 定價戰現已有具體數字**：08-14 FT／The Information 報導的定價戰敘事，後續已有量化佐證——OpenAI 官方將輕量版 GPT-5.6 Luna 降價 80%，API 費率降至 $0.20／$1.20（每 M token，輸入／輸出）；Anthropic 以 Opus 5 回應，官方定價約為前代旗艦的一半。中國開源模型仍以低 60–90% 每 token 定價施壓，惟截至 2026 年中，美中閉源模型定價差距已收斂至輸入 19%、輸出 14%（第三方統計）。本頁既有多筆「中國模型較 Claude 便宜數十至上百倍」的訊號（如 DeepSeek V4 Flash「降逾 100 倍」定性描述）與此處官方降價後的實際倍率需分開看——降價後價差已顯著收斂，不可再套用降價前的舊倍數。

## 雷達細節

> 只為衝擊度 🔴 的對手開節，每節只寫「現在」；軌跡看下方「時序」。

### Google（Gemini）
**現在的答案**
- 11-19 **Gemini 4 Neon** 發布：DeepMind 稱帶來前沿級智慧、跨軟體工程／知識工作／科學工作流的快速端到端任務完成；AA 智慧指數當時 61 分、列全球第 3（12-25 查為 59、並列第 4），Agent Arena 可操控性排名第 2（DeepMind 官方）。
  - 程式撰寫能力追平 Claude Opus 5.5（DeepMind 官方稱）；OODA Loop 稱 API token 價比 Opus 5.5 低 25%；同日全面上線 GitHub Copilot（Blog/GitHub Copilot Changelog；OODA Loop）。
  - Simon Willison 指出 Gemini 4 系列定價更混亂：現售價由貴到便宜依序為 Carbon（現打五折）、Neon（$3／百萬 input、$15／百萬 output，目前實際最貴）、Hydrogen（$1 起），官方新圖未再提及既有 Argon 系列（Blog/Simon Willison）。
- 11-12 **Gemini 4 Hydrogen** 發布：Google 稱主打日常 coding 與 agentic 工作流的速度與效率。
  - Carbon、Argon 則留給長程推理。
  - 官方稱 Artificial Analysis 智慧指數預設高思考等級 51（Argon 50），xhigh 達 54。
  - 開放 AI Studio 各層級、Gemini API 與 Google Antigravity 付費訂閱者，價格未載（Blog/Google DeepMind Blog）。
- 11-10 **Gemini 4 Carbon** 對開發者、企業、科學家與消費者正式開放，官方稱資安與長程 agent 工作流達前沿水準；VentureBeat 標題稱 API 價低於 Claude Fable 5.2、Opus 5.5。上線價與 12-01 起翻倍的說法見「競品定價細節」。
- 10-28 官方發布新一代前沿模型 **Gemini 4 Carbon**，稱 Artificial Analysis Intelligence Index v5.0 第一（59 分），資安攻防基準 SEC-bench Pro／ExploitGym／CWE-bench 大幅領先。
- 10-13 Gemini 4 Argon 全面開放（API／AI Studio／Gemini app），定價 $2／$10 per Mtok 同 Sonnet 5；10-14 再 GA 上架 GitHub Copilot，進入 Claude Code 既有優勢的工具層戰場。
- 官方稱 Argon 於 Vals Index 多項財金、法務、程式基準排名第一。
- 2026-12-05 查 Vals 榜（第三方）：Argon 68.90% 居 41 個模型之首，領先 Sonnet 5.5（67.04%）、Opus 5.5（66.97%）；但兩兩對照頁順序反轉，細節見 [[topics/market-signals-customers]]。
**還沒解決**
- Carbon 與 Argon 兩代模型的對應關係（取代或並行）未見報導。
- AA Intelligence Index v5.0 的具體方法論與 Vals 兩種榜單口徑差異（綜合榜 vs 對照頁）未見說明；Vals 為第三方自測，社群另行複測未見。

### Meta（Muse Code／Muse Glimmer／Muse Wonder）
**現在的答案**
- 10-12 官方推出新前沿模型 Muse Wonder／Muse Wonder Full，主打法律、金融、健康等專業 agentic 任務，並宣稱具備「frontier coding performance」；與既有編碼產品 Muse Code／模型層 Muse Glimmer 為不同子產品，官方未說明彼此關係
- Meta 內部使用（已查證 2026-10-07，The Information）：Muse Code 內部逾 6,000 使用者；另有內部專用工具 MetaCode 逾 3 萬，兩者是不同工具。詳見 [[topics/enterprise-tool-tracker#企業工具使用現況]]。
- 09-28 官方推出 Meta Enterprise Platform，將 Muse Code 導入企業客戶服務，直接對標 Claude Code 企業定位——服務範圍、定價、客戶名單均未見報導。
- 09-01 結束 beta、三訂閱層主打價格戰；按量計費層已可比價：標準層 $1.25／$4.25，Contributor 層以「資料可能用於訓練 Meta 模型」換 $0.10／$0.20。
- 08-11 起旗艦模型 Muse Glimmer 開源，Meta 的戰線同時涵蓋產品層與模型層權重。
**還沒解決**
- 企業導入規模、成本與 Claude Code 客戶流失情形；三訂閱層費率、「20x」折扣層對應價格均未見報導。
- Muse Wonder Full 月費 $50（Kingy AI，僅標題可用，非官方掛牌），benchmark 數字、是否取代或併入 Muse Code 仍未見官方說明。

### DeepSeek
**現在的答案**
- 11-01 發布自主程式開發「超級 agent」挑戰 Claude Code，彭博／南華早報等 4 家媒體同日定位為直接競爭動作，恰在 Anthropic 預期 IPO 前數週推出，功能細節未附（跨 4 媒體同報）。
- 11-02 Techzine Global 定位此「超級 agent」為開源版 Claude Code 替代品；權重／原始碼開放範圍與發布規模仍未見細節，僅標題可用。
- 低價層已有可用替代：開源工具 Harness 上線，10-04 新增 Claude Code Mods 相容層（實驗性，Pandaily）。
- V4-Pro 費率已查證（見「競品定價對照」）；V4 Flash 僅有「較 Claude API 降低逾 100 倍」的定性描述。
**還沒解決**
- 新「超級 agent」是否基於 Harness／V4-Pro、確切開源範圍、定價與可用性均未見報導；Mods 相容層是否進正式版亦未見。

### OpenAI（Codex CLI／ChatGPT Work・GPT-6.3 Astra）
**現在的答案**
- 12-11：OpenAI 發布新旗艦 **GPT-6.3 Astra**，官方稱 Terminal-Bench 4.1 贏過 Claude Fable 5.2 與 Gemini 4 Neon、成本十分之一；同步 GA 上線 GitHub Copilot（Blog/OpenAI News；Blog/GitHub Copilot Changelog，官方一手來源）。
  - 第三方 Artificial Analysis（12-25 查）：智慧指數 61 對 Fable 5.2 的 62；每任務 $8.71 對 $32.67，約四分之一而非十分之一。牌價見競品定價細節。
  - Simon Willison 轉述官方跑分，未獨立覆核；OrcaRouter 對照原文僅標題可用（Blog/Simon Willison；Google News/OrcaRouter）。
- 12-11：OpenAI 官方案例研究：Mozilla 用 GPT-6 Cyber 約三週測試在 Firefox 找到 146 個漏洞，瀏覽器工程師仍會複核與修復（Blog/OpenAI News，官方一手來源）。
- 11-17：Simon Willison 確認 GPT-6.2 Astra input 價 $8/Mtok（前代八折），output 數字原文截斷未完整引用；同日 GPT-6.2 Astra／Sol 全面上線 GitHub Copilot，主打 agentic coding 與程式碼審查優於前代（Blog/Simon Willison；Blog/GitHub Copilot Changelog）。
- 11-18：OpenAI 公開 Codex sandbox 技術文件，說明如何在 macOS／Linux／Windows 執行指令並由使用者控制檔案系統與網路存取限制（OpenAI 官方）。
- 選型看任務類型：不同基準測不同能力面向，無單一「孰優孰劣」結論（當時的數字見 [[topics/competitor-landscape-archive#查證快照（2026-08-13）]]）。
- **Anthropic 官方對照（Opus 5.5 發布文，09-22）**：Terminal-Bench 4.0 Opus 5.5 66.4%、GPT-6 Astra 57.9%、GPT-5.6 Sol 37.3%；FrontierCode 54.4／53.3／47.5%。
- 同表 AutomationBench（41.4% vs 40.0%）與 Terminal-Bench-Science（64.6% vs 58.7%）GPT-6 Astra 領先；GPT 分數為 OpenAI 自報，TB 4.0 Opus 用 xhigh、Astra 用 high（[官方](https://www.anthropic.com/claude-opus-5-5)，查證 10-03）。
- 定價面持續下修：GPT-5.6 Luna 降 80%、Terra 降 20%（07-30）；GPT-6.1 Sol 以 Astra 五分之一標準價逼近其智能水準，快取輸入降至 $0.10/M tokens，同步全面開放 GitHub Copilot（09-29，官方）。
- 企業側戰線已擴至資料隱私：08-20「零資料保留」承諾明確定位為爭奪 Anthropic 企業客戶。
- OpenAI 官方自曝案例已累積至少五則（Perplexity 09-13；V7 機構記憶 89% 準確率 09-21；Proaction 導入 Codex 銷售成長 60% 09-25；Oracle 全流程導入 10-08；Sophos 資安調查時間降 96% 10-09）：均為官方自報、無第三方驗證，共同指向 Claude Code 的自主任務與長期記憶定位。
**還沒解決**
- 「零資料保留」的技術實作與涵蓋範圍、以及 OpenAI 企業用戶「追近」的量化數字均未見。
- GPT-6 Astra／GPT-6.1 Sol 全面上線 Pro／Enterprise／API 的具體規格（絕對牌價已於 2026-10-17 查得，見競品雷達細節 ⟨Q-07⟩）、V7 的產品化時程與是否對外開放均未見報導，89% 準確率的測試方法論未載。
- GPT-6.3 Astra 的 Terminal-Bench 4.1 完整任務清單與方法論未見報導。

### Microsoft／GitHub
**現在的答案**
- 12-17：GitHub Copilot 隨 Xcode 27.3 正式 GA 支援，不必再安裝 beta 版 Xcode 即可用其內建編碼助理的 agentic coding 能力；Claude Code 仍無官方 Xcode 原生整合（Blog/GitHub Copilot Changelog）。
- 12-10：GitHub Copilot CLI、VS Code 與 Copilot SDK 開放選用「程式化工具呼叫」公開預覽，可將工具呼叫寫成程式邏輯串接（Blog/GitHub Copilot Changelog，官方一手來源）。
- 12-04：GitHub 新增 repository 層級程式碼覆蓋率檢視，public preview；Claude Code 目前無對應的內建覆蓋率視圖（Blog/GitHub Copilot Changelog，官方一手來源）。
- 12-03：GitHub Copilot server-to-server 驗證正式 GA（10 月起 public preview），企業串接 Copilot SDK 不必再綁個人帳號；Claude Code 企業整合時可比較一項能力（Blog/GitHub Copilot Changelog，官方一手來源）。
- 11-24：Visual Studio Magazine 報導 VS Code 正在補強電腦操作（computer use）能力以追上 Claude 等既有工具；具體功能與時程未見報導。
- 11-17：Microsoft 稱自研編碼模型 MAI Code 2 效能比得上 Claude Opus 5.5、成本僅其 5%（ZDNET／GeekWire／Kingy AI 轉述；Fello AI 另整理 benchmark 與定價），官方牌價與第三方跑分未見。
- 11-04：Copilot 正式整合進 Xcode 內建程式碼助理，公開預覽階段；Claude Code 目前無官方 Xcode 原生整合（GitHub 官方 changelog）。
- 10-28／29：Copilot Fusion 跨模型智慧路由正式 GA；The New Stack 稱其基準測試勝 Claude Code、API 成本減半；12-05 複查：評測由 GitHub 委託出資、FrontierCode 單項 Fusion 落後 5 分，條件見上方 Fusion 條。
- 10-22：VS 版 Copilot 新增聊天內瀏覽 PR、切換信任 AI 模型、偵測弱點套件自動修補；同日官方確認 09-24／25 公布之全域預設開啟政策現已正式 GA 生效——四者 Claude Code 在 VS 內均無對應。
- 已查證（09-20）：自研模型取代已獲官方高層證實動機（Microsoft AI 執行長 Suleyman，Bloomberg 專訪 2026-06-04，[TNW](https://thenextweb.com/news/microsofts-ai-chief-says-the-company-wants-to-eliminate-what-it-pays-anthropic)），非僅傳聞，詳見 [[topics/anthropic-business-risks#還沒過去的風險]]。
**還沒解決**
- Fusion 基準測試的任務類型與逐項分數未見報導（總分與每任務成本見上）；棄用型號完整清單、all-in-one Copilot app 定價亦未見完整報導。

### Moonshot AI（Kimi K3／K3.1 Pro）
**現在的答案**
- K3.1 Pro 於 2026-10-23 上線 Kimi API，權重尚未開源；The Decoder 標題稱其逼近 Opus 5.5，未附量化數字（媒體標題，弱訊號，Google News/The Decoder；Blog/Simon Willison）。
- OrcaRouter 另整理在 Claude Code／Codex 中切換使用 K3.1 Pro 的設定與踩坑（Google News/OrcaRouter，僅標題可用）。
- 開源權重可直接取用（07-27），不必依賴 API；官方規格為 2.8 兆參數、100 萬 token context、原生視覺。
- 第三方量化實測：效果與 Fable 5 相當，成本約三分之一但速度慢約 4 倍——性價比構成威脅，時間敏感的工作不受影響。
- 官方自陳整體表現仍落後 Fable 5 與 GPT-5.6 Sol，社群「超越」說法未獲實測支持。
**還沒解決**
- 開源授權條款、下載規模與訓練成本未見細節。

## 相關頁面

- [[topics/model-comparison]] — 決定「我這份工作該用哪個模型」；本頁只管外面出現了什麼。
- [[topics/model-task-leaderboard]] — 跨家能力的活榜單——跨家跑分數字看那一頁，本頁只寫「這對選型代表什麼」。
- [[entities/pricing]] — Claude 自身方案與計費規則；本頁只列競品價格。
- [[topics/anthropic-business]] — Anthropic 自己的融資、合作、估值與資本支出。
- [[topics/enterprise-tool-tracker]] — 具名企業採用／退出的事件層；本頁只留一句結論。
- [[topics/ai-talent-flow]] — 人才流動與各公司戰力影響。
- [[topics/anthropic-government-policy]] — 出口管制、地理封鎖與其實效（含繞過與灰市）。
- [[topics/market-signals]] — 這些消息的市場面判讀；本頁只寫產品語言。
- [[entities/claude-code]]、[[entities/google-investment]]、[[entities/opencode]]、[[topics/enterprise-cost-management]] — 對應實體與成本主題。

## 時序

### 2026-12

#### 2026-12-30
- **xAI**：NYT 獨家報導 SpaceX 疑似蒸餾 Claude 訓練 Grok、一度遭中止存取，Musk 稱爭議已解決；已更新「對手雷達」xAI 列，商業面細節見 [[topics/anthropic-business-risks]]（NYT；多家跟進）

#### 2026-12-27
- **Google（DeepMind）**：發布密碼學分析（cryptanalysis）專屬安全防護，限制 Gemini 被用於破解加密機制；呼應近期 Claude 同類限制引發的爭議，顯示此類限制非 Claude 獨有（推論）（Blog/Google DeepMind Blog）

#### 2026-12-18
- **Google**：發布 Gemini Helium（每百萬 token 輸入 $1.50／輸出 $7.50），同日在 GitHub Copilot 正式開放，已更新「對手雷達」Google 列（Blog/Google；Blog/GitHub Copilot Changelog）

#### 2026-12-17
- **Microsoft／GitHub（官方一手）**：GitHub Copilot Changelog 公告 Xcode 27.3 內建程式碼助理正式 GA 支援 Copilot，不必再裝 beta 版 Xcode；已更新「對手雷達」Microsoft／GitHub 列，見 [[#對手雷達]]（Blog/GitHub Copilot Changelog）

#### 2026-12-14
- **OpenAI（Skydive，官方一手）**：推出可即時操作 Mac 的 agent「Skydive」，以打字或語音指令引導其代操；對 Claude 的電腦操作能力是不是直接競爭，還要看後續（Blog/OpenAI News）
  - 後續（2026-12-20 查證，[官方](https://openai.com/index/meet-skydive/)）：用語音或文字直接操作電腦；12-14 先上 macOS 版 ChatGPT 桌面 App，12-18 加 Windows；首發 Pro（歐洲經濟區、英國、瑞士除外）與 Business Premium。
  - 用量從既有 ChatGPT／Codex 額度扣，全額用在 Skydive 時 Pro 100 每週 5 小時、Pro 200 為 10 小時、Pro 500 為 25 小時；同日 ChatGPT 與 Codex 在 Plus、Pro、Business 改共用一份用量（[release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)）。

#### 2026-12-13
- **Microsoft／GitHub（GitHub Copilot Changelog，官方一手）**：CLI／SDK 公開預覽「決策模型」，agent 用一次分類／路由呼叫取代完整對話，Claude Code 尚無對應機制，已更新「對手雷達」列，見 [[#對手雷達]]（Blog/GitHub Copilot Changelog）

#### 2026-12-12
- **OpenAI（GPT-6.3 Astra 發布，官方一手）**：新旗艦官方稱 Terminal-Bench 4.1 贏過 Fable 5.2、Neon，成本僅十分之一，同步 GA 上線 Copilot，已更新「對手雷達」OpenAI 列，見 [[#對手雷達]]（Blog/OpenAI News；Blog/GitHub Copilot Changelog；Blog/Simon Willison）
  - 後續（2026-12-20 查證）：Artificial Analysis 實測每任務成本約 Fable 5.2 的四分之一，非自報的十分之一；指數當時 64 對 65，現值見競品定價細節。

#### 2026-12-11
- **OpenAI（官方案例研究，官方一手）**：Mozilla 用 GPT-6 Cyber 在約三週測試中找到 146 個 Firefox 漏洞，工程師仍需複核與修復；Claude 目前無對應公開資安挖漏案例展示，已更新「對手雷達」OpenAI 列，見 [[#對手雷達]]（Blog/OpenAI News）
- **Proton（跟進，非新事實）**：BigGo Finance 跟進報導 12-10 已記錄之開源編碼代理 Lumo Code 發布，未見新增功能或定價細節，不重複列入「未列入上表」清單（Google News/BigGo Finance）

#### 2026-12-10
- **Microsoft／GitHub（GitHub Copilot Changelog，官方一手）**：CLI、VS Code 與 Copilot SDK 開放選用「程式化工具呼叫」公開預覽，工具呼叫可寫成程式邏輯串接，已更新「對手雷達」Microsoft／GitHub 列，見 [[#對手雷達]]（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（GitHub Copilot Changelog，官方一手）**：圖片生成功能轉為正式版（GA），可在 chat 直接描述需求、取得檔案放進專案，是 Claude 目前還沒有的內建能力，見 [[#對手雷達]]（Blog/GitHub Copilot Changelog）

#### 2026-12-09
- **中國低價模型（分析文，無具名對手）**：WSJ 報導 OpenAI 與 Anthropic 面臨使用者大規模轉向便宜中國模型的壓力，具體數據與時間線未載，無具名產品可入表（Google News/WSJ）
- **Amazon（Ergo 1.0，定價／能力，單一來源）**：第三方開源基準 Code Review Bench（Kodus）把 Ergo 1.0 與 Claude Opus 5.5／Sonnet 5 跑同套程式碼審查任務對照，稱每 token 成本較低，完整準確度對照未附；更新「未列入上表」清單，HN 32 分（Hacker News）

#### 2026-12-07
- **Alibaba**：TIKR 標題稱 Qwen4 在會計任務打平 Claude Sonnet 5.5、成本僅 1/167，測試方法未附（Google News/TIKR.com）
- **Google（分析文，非新增事實）**：The Information 稱 Google 新一代模型正帶動其重返 Anthropic／OpenAI 對手格局，未附新增能力或定價數字，既有事實已見「對手雷達」Google 列（Google News/The Information）

#### 2026-12-01
- **Amazon（分析文，無具體定價數字）**：Amazon 推出新模型，主打比 Anthropic 與 OpenAI 更低價；未見具體價格或 benchmark 數字，列入「對手雷達」表下「未列入上表」⚪ 級（Google News/The Telegraph）

### 2026-11

#### 2026-11-30
- **Microsoft／GitHub（Claude 模型下架）**：Copilot 11-30 起在所有體驗下架 Claude Opus 4.8（fast），選它的人須改選別的模型；第一方 API 同日移除，見 [[entities/pricing#乘數：會互相疊乘]]；不列入雷達表（Blog/GitHub Copilot Changelog）

#### 2026-11-19
- **OpenAI**：BigGo Finance 稱 GPT-6.2 Astra 速度與 API 成本勝過 Claude Fable 5.2，但 12 項任務中輸 7 項，見 [[#硬答案]]（BigGo Finance）

#### 2026-11-18
- **Google DeepMind**：正式發布 **Gemini 4 Neon**，同日全面上線 GitHub Copilot；詳見「對手雷達」Google 列與「雷達細節」更新（Blog/Google DeepMind Blog；Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：Microsoft 稱自研編碼模型 MAI Code 2 效能比得上 Claude Opus 5.5、成本僅其 5%；ZDNET／GeekWire／Kingy AI 同期報導，Fello AI 另整理定價與 benchmark；官方牌價與第三方跑分均未見（Google News/ZDNET；GeekWire；Kingy AI）
- **OpenAI**：Simon Willison 確認 GPT-6.2 Astra input 價 $8/Mtok（前代八折）；同日 GPT-6.2 Astra／Sol 全面上線 GitHub Copilot，主打 agentic coding 與程式碼審查優於前代（Blog/Simon Willison；Blog/GitHub Copilot Changelog）

#### 2026-11-17
- **Microsoft／GitHub**：Copilot Fusion 擴大可用模型、擴及更多 Copilot 平台，並公布兩個 Terminal-Bench 排行榜成績，跨模型路由選型的人多兩筆可查證分數（Blog/GitHub Copilot Changelog）
- **OpenAI**：發布 GPT-6.2 Astra／Sol，稱 ChatGPT Work、Codex、API 全面降成本並提升程式能力與 computer use（Blog/OpenAI News）

#### 2026-11-16
- **Microsoft／GitHub**：正式停用 Chat、inline edits、ask／agent 模式與 code completions 多數體驗的一批舊模型；11-13 公告原訂 12-14 生效，提前至今執行，完整停用清單未見報導（Blog/GitHub Copilot Changelog）
- **OpenAI**：擴大 ChatGPT for Academic Researchers 方案，免費開放前沿模型給全球 20 萬名研究者；申請資格與涵蓋範圍未見細節（Blog/OpenAI News）

#### 2026-11-13
- **Microsoft／GitHub**：Copilot app 新增 GitHub Enterprise Server（GHES）帳號整合，可在 app 內直接操作 GHES 的 repo／issue／PR；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（Google Gemini 4 Hydrogen）**：Gemini 4 Hydrogen 於 Copilot 全面開放，主打快速 agentic coding 與多步驟工作流；模型發布本身見 11-12（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：官方公告將於 12-14 跨 Copilot Chat／inline edits／agent 模式／code completions 棄用部分模型，具體模型名稱未見完整列表（Blog/GitHub Copilot Changelog）
- **OpenAI**：推出 ChatGPT Wallet，讓 agent 在 ChatGPT Work、Codex 與 dots 中經使用者核准、用既有卡片保護完成購買；OpenAI 列見「對手雷達」（Blog/OpenAI News）

#### 2026-11-12
- **Google（Gemini）**：Gemini 4 Hydrogen 發布，定位為日常 coding 與 agentic 工作流的快速款，AA 智慧指數 51 高於 Argon 的 50；詳見「雷達細節」Google 節（Blog/Google DeepMind Blog）
- **OpenAI（Codex）**：Holiday Extras 客戶案例稱以 Codex 把客戶專長轉成更好的 app、提高訂位轉換率；官方客戶故事，無量化數字（Blog/OpenAI News）

#### 2026-11-11
- **OpenAI（ChatGPT Plus 促銷）**：官方稱已有逾 2 萬名退伍軍人與轉職軍人領取一年免費 ChatGPT Plus；屬廠商自宣，不影響 Claude 方案選擇（Blog/OpenAI News）
- **GitHub Copilot**：GitHub App 可呼叫企業層 Copilot 席位管理 API，管理員工具更新，與 Claude 無直接對照（11-10 changelog，Blog/GitHub Copilot Changelog）

#### 2026-11-10
- **Google（Gemini）**：Simon Willison 稱 Gemini 4 Carbon 上線價 $2／$10 per Mtok、12-01 起翻倍為 $4／$20，與 Sonnet 級、Opus 5.5 牌價各對應一階；單一來源，詳見「競品定價細節」（Blog/Simon Willison）
- **Microsoft／GitHub**：Gemini 4 Carbon 於 Copilot 正式提供，主打複雜 coding、agentic 與推理並強調安全程式碼生成；Copilot 用戶多了可與 Claude 並列的模型選項（Blog/GitHub Copilot Changelog）
- **Google（Gemini）**：Gemini 4 Carbon 正式對開發者與企業開放；VentureBeat 稱 API 價低於 Claude Fable 5.2 與 Opus 5.5，詳見「對手雷達」Google 列（Blog/Google DeepMind Blog；Google News/VentureBeat）
- **Meta**：Muse Ember 發布，Simon Willison 稱其為 Meta 對標 Claude Haiku／GPT Luna 的最小、最省模型；規格與定價未載（Blog/Simon Willison）
- **Microsoft／GitHub**：Claude Fable 5.2 在 Copilot 正式提供，官方稱適用跨大型程式庫的多步驟編碼（11-09，Blog/GitHub Copilot Changelog）；C++ language server 自動設定 MSBuild 建置，非編碼模型異動（11-10，同來源）

#### 2026-11-05
- **Microsoft／GitHub**：Copilot 正式整合進 Xcode 內建程式碼助理，公開預覽階段；對比之下 Claude Code 無官方 Xcode 原生整合，Microsoft／GitHub 列見「對手雷達」與「雷達細節」（Blog/GitHub Copilot Changelog）

#### 2026-11-03
- **Microsoft／GitHub**：Copilot 新增 JetBrains Air 原生整合，支援委派程式任務、引導執行與審查結果；衝擊力不如「對手雷達」現列 10-28/29 Fusion GA，暫不列入該表（Blog/GitHub Copilot Changelog）
- **Cogent Security**：🔎 **查無官方**（標 2026-11-03｜查 Cogent Security、VR-1.1｜複 2027-01-16）｜**VR-1.1 聲稱漏洞修補測試勝 Claude Code 與 Codex**：媒體稱（Unite.AI、RuntimeWire，11-21 搜尋摘要
  - 公司原頁未讀）在 LiveCVEBench 190 題中 VR-1.1 修復 57.9%、Claude Code（Opus 5.5）與 Codex 各 45.3%，為 Cogent 自家執行，推論預算三方不同，且對手訓練截止日晚於部分 CVE 公布日、可能見過修補
  - 尚無獨立重現
  - 2026-12-05 複查：搜尋摘要補到 SiliconANGLE 11-03 獨家報導（[原文](https://siliconangle.com/2026/11/03/exclusive-cogent-securitys-vr-1-1-model-outscores-claude-code-and-codex-on-vulnerability-repair/)）；對手為 Claude Code（Opus 5.5）與 Codex（GPT-5.6-Cyber）
    - Cogent 稱三方輸入設定相同、每題三次、封鎖外網、評分測試隱藏，需漏洞與功能檢查皆過才算；公司原頁與方法論全文仍未讀，數字為自家執行、無獨立重現（媒體稱，不升格官方）
  %% 新進入者，是否開「對手雷達」新列待主編裁示：表已滿 12 列、無 ⚪ 可汰，記者不自行汰除 🟡 %%

#### 2026-11-02
- **DeepSeek**：Techzine Global 稱 11-01 發布的「超級 agent」為開源版 Claude Code 替代品，權重開放範圍與發布規模未見細節；DeepSeek 列見「對手雷達」與「雷達細節」（Google News/Techzine Global）

#### 2026-11-01
- **DeepSeek**：發布自主程式開發「超級 agent」，4 家媒體同日定位為直接挑戰 Claude Code，恰在 IPO 前數週推出；DeepSeek 列見「對手雷達」（Google News/Bloomberg.com）

### 2026-10

#### 2026-10-29
- **Microsoft／GitHub**：The New Stack 報導 Copilot Fusion 基準測試顯示其勝 Claude Code、API 成本僅一半；承接 10-28 GA 公告，詳見「對手雷達」Microsoft／GitHub 列與雷達細節更新（Google News/The New Stack）
- **Google（DeepMind）**：發布新一代前沿模型 Gemini 4 Carbon，稱 AA Intelligence Index v5.0 第一（59分），資安基準 SEC-bench Pro／ExploitGym／CWE-bench 領先；詳見「對手雷達」Google 列（Blog/Google DeepMind Blog）

#### 2026-10-28
- **Microsoft／GitHub**：Copilot Fusion 跨模型智慧路由正式 GA；同日 GitHub Enterprise 新增內建 Copilot 存取權（企業可透過既有授權取得），另發布跨 repo／Universe 相關更新；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog ×3）

#### 2026-10-27
- **Microsoft／GitHub**：Copilot「輔助式權限」（assisted permissions）於 CLI／App／VS Code 正式 GA；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **OpenAI（GitHub Copilot）**：GPT-6.1 Terra 正式 GA 進駐 Copilot，官方定位比 Sol 更便宜、適合日常 agentic coding 與終端機工作；OpenAI 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Cursor**：把自家 coding agent 包成任何人都能呼叫的 TypeScript SDK；Cursor 列見「對手雷達」（Google News/Startup Fortune）

#### 2026-10-23
- **Moonshot AI**：Kimi K3.1 Pro 上線 Kimi API（權重未開源），The Decoder 稱逼近 Opus 5.5；OrcaRouter 整理在 Claude Code／Codex 切換使用的設定與踩坑，均無量化數字（Google News/The Decoder；Google News/OrcaRouter；Blog/Simon Willison）
- **Microsoft／GitHub**：VS 版 Copilot 9 月更新支援聊天內瀏覽 PR、切換信任 AI 模型、即時修補弱點套件；同日官方確認 09-24／25 公布之全域預設開啟政策現已正式 GA；Microsoft／GitHub 列見「對手雷達」與「雷達細節」（Blog/GitHub Copilot Changelog ×2）
- **OpenAI**：官方推出 Decisions API 正式版（GPT-6 Luna 模型），宣稱比 Responses API 快 10 倍、聚焦低成本快速決策，並提供美歐資料落地選項；OpenAI 列見「對手雷達」（Blog/OpenAI News）

#### 2026-10-19
- **OpenCode**：Console 資料外洩，存放的 OpenAI、Anthropic、Google API 金鑰可能受波及，初估約 1.4% 使用者（The Hacker News；XenoSpectrum）
- **Microsoft／GitHub**：09-19 預告之部分 Copilot 模型停用今日正式生效，涵蓋 Chat、inline edits、ask／agent 模式與程式碼補全，完整型號清單見官方 changelog；詳見「對手雷達」Microsoft／GitHub 列（Blog/GitHub Copilot Changelog）

#### 2026-10-16
- **具名企業退出事件（非本頁收錄範圍）**：Replit 執行長表示已不再與 Anthropic 合作，事件層詳見 [[topics/enterprise-tool-tracker]]（Google News/TechCrunch）。執行長稱 OpenAI 的 Sol／Astra 在從零建 app 上表現較好，但匿名知情人士否認合作已結束，狀態有爭議
- **OpenAI**：官方部落格發布 Itaú（巴西零售銀行）導入案例，以對話介面 ia.i 與治理平台 IARA 推動全客群生成式 AI；廠商自宣客戶案例，具體規模與效益數字未見報導，不進「對手雷達」（Blog/OpenAI News）
- **Microsoft／GitHub**：Copilot in Slack and Teams 新增多 repo 單一對話支援；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：官方公告 11-16 起全平台棄用部分 GitHub Copilot 模型，具體型號清單見官方 changelog；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）

#### 2026-10-15
- **Microsoft／GitHub**：Agentic autofix for code scanning alerts 正式 GA；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **OpenAI（Codex CLI）**：GPT-6.1 Sol 成為 Codex CLI 預設模型，宣稱成本降 77%；單一來源，OpenAI 列見「對手雷達」與 ⟨Q-07⟩（Google News/tech-insider.org）

#### 2026-10-14
- **Microsoft／GitHub**：HydraFusion 更新模型池並新增 HydraFusion Max 方案；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Google**：Gemini 4 Argon 今日 GA 上架 GitHub Copilot，DeepMind 另發表模型負責任開發與安全說明文章；Google 列見「對手雷達」與「雷達細節」（Blog/GitHub Copilot Changelog；Blog/Google DeepMind Blog）

#### 2026-10-13
- **Google**：DeepMind 官方推出 Gemini 4 Argon 全面開放，定價 $2／$10 per Mtok，另一篇聚焦機器人應用場景；Google 列見「對手雷達」與「雷達細節」（Blog/Google DeepMind Blog ×2）
- **Meta（透過比較報導）**：Kingy AI 發表「Is Muse Wonder Full Worth $50 a Month?」，首度揭露 Muse Wonder Full 月費 $50；相關列見「競品定價對照」（Google News/Kingy AI）

#### 2026-10-12
- **Meta**：官方推出新前沿模型 Muse Wonder／Muse Wonder Full，主打法律、金融、健康等專業 agentic 任務並宣稱具「frontier coding performance」；Meta 列見「對手雷達」與「雷達細節」（Blog/Meta Newsroom）

#### 2026-10-09
- **OpenAI**：發布 Sophos 導入 Daybreak 案例，資安威脅調查時間降 96%、52% MDR 案件自動化處理並保留人工監督；廠商自宣客戶案例，具體規模與效益數字未經第三方驗證，不進「對手雷達」（Blog/OpenAI News）

#### 2026-10-08
- **OpenAI**：發布 Oracle 導入 ChatGPT Work 與 Codex 案例，涵蓋招募、工程、營運流程效率提升；廠商自宣客戶案例，具體規模與效益數字未見報導，不進「對手雷達」（Blog/OpenAI News）

#### 2026-10-07
- **Microsoft／GitHub**：Copilot 新增專門偵測外洩機密的模型，屬 Copilot 目前差異化功能之一，具體偵測範圍與準確率未見報導（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：Copilot CLI、桌面版與 VS Code Agent Host 的本機沙盒功能正式 GA，提供安全執行環境，與 09-22／23 已記錄之本地沙箱 GA 範圍差異未見報導（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：Copilot 更新 IDE 修復 agent 活動誤算進用量指標下滑的問題，屬統計修正，非能力或定價變動（Blog/GitHub Copilot Changelog）

#### 2026-10-06
- **OpenAI**：與 Atlassian 擴大合作，將前沿模型接入 Jira、Confluence 等企業知識庫協助團隊規劃與交付（Blog/OpenAI News）
- **Reflection**：紐約時報報導開源權重模型新創崛起為 Anthropic 新挑戰者，具體模型規格與數字未見報導（Google News/The New York Times）

#### 2026-10-05
- **Zhipu Z.AI**：finance.biggo.com 傳 GLM-5.3 獲 Cursor、Anthropic 雙重背書；僅 Cursor 側有跡可循，Anthropic 側是就網攻能力示警、非背書（12-26 查），見「對手雷達」⟨Q-08⟩
- **OpenAI**：官方部落格說明因應歐盟文字來源標示規則的作法，聚焦浮水印適用範圍與偵測機制（Blog/OpenAI News）
- **OpenAI**：官方部落格推出 ChatGPT 新視覺廣告格式，並擴充衡量工具與品牌歸因合作（Blog/OpenAI News）
- **產業趨勢**：fortune.com 報導 OpenAI、Anthropic 因資料隱私爭議促使更多企業轉向開源模型與「主權 AI」，未點名具體企業或數字（Google News/fortune.com）

#### 2026-10-04
- **DeepSeek**：Harness v0.2.1-alpha.1 新增 Claude Code Mods 相容層（實驗性）；DeepSeek 列見「對手雷達」與「雷達細節」（Google News/Pandaily）

#### 2026-10-02
- **Microsoft／GitHub**：Copilot code review 可透過 REST 與 GraphQL API 請求並逐次設定 effort 等級，Balanced 成為新預設（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：GitHub 自 10 月 2 日起在所有 Copilot 介面（Chat、inline edits、ask／agent 模式、程式碼補全）停用部分模型，清單未載入原料（Blog/GitHub Copilot Changelog）

#### 2026-10-01
- **Microsoft／GitHub**：GitHub Copilot CLI 與桌面版（macOS／Windows）公開預覽新增 computer use，可代操作桌面應用程式；見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：Copilot CLI、App 與 SDK 新增可用程式碼定義的動態工作流程編排功能；見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：GitHub Copilot in VS Code 9 月彙整（v1.136–v1.140），聚焦從實作到 PR 合併的 agent 導向開發流程精簡，未點名單一新能力，僅彙整層級可用（Blog/GitHub Copilot Changelog）
- **Google DeepMind**：發布新一代前沿模型 Gemini 4 Argon，主打 agentic software engineering、企業知識工作與資安防禦場景，先限量開放 Fairwind Program 予受信任網路防禦者；Google 列見「對手雷達」（Blog/Google DeepMind Blog）
- **OpenAI**：發布 Albertsons Cos. 導入 ChatGPT Enterprise 與 OpenAI API 案例，用於加速內部團隊工作與零售流程；廠商自宣客戶案例，具體規模與效益數字未見報導，不進「對手雷達」（Blog/OpenAI News）

### 2026-09（總結；09-25、09-19、09-01 三則留在下方，其餘原始條目已移出）
- **OpenAI**：09-05 GPT-6 Astra 全面上線 Pro、Enterprise、API（原文未取得）；09-29 GPT-6.1 Sol 以 Astra 五分之一價逼近智能，快取輸入 $0.10/M；官方案例 09-13 Perplexity、09-21 V7 機構記憶、09-26 Proaction。
- **xAI**：09-07 Grok 4.5 定價 $2/$6 per Mtok，宣稱優於 GPT-5 與 Claude（單一來源）；09-21 Grok 4.7 上線 GitHub Copilot。
- **Microsoft／GitHub**：09-29 GPT-6.1 Sol 與 Claude Sonnet 5.5 同日開放於 Copilot；09-23 code review 全面 GA、Copilot app 本地沙箱與 OpenTelemetry；09-17 預算增加請求 GA、用量指標 API；09-15 auto model selection 三檔。
- **Google**：09-16 Gemini 3.8 Live；09-12 HN 單一討論串稱 Gemini 2.5 Pro／Flash 十月停用，長文件利基無替代（19 分，無官方佐證）。
- **中國與新進者**：09-23 Gizmodo 報中國當局調查 DeepSeek、Moonshot，起因是 Anthropic 指控其請求轉發給 Claude（推論）；09-18 中國頭部模型營收僅 OpenAI 與 Anthropic 合計的 10%；09-26 FT 報低價新模型 Jev，數據未見。
- **編碼工具與募資**：09-28 Base44（Wix）推出 Base Code 對標 Claude Code；09-08 Cognition 完成 $20 億 Series E，估值 $480 億，年化營收近 $9 億（09-26 查證）；09-04 Cursor 斷供傳聞（Reddit 單一來源）。
- **比較文（多僅標題）**：09-27 Kingy AI 的 GPT-6 Astra 對 Opus 5.5、ChatGPT Pro 對 Claude Max；09-26 Muse Code、Claude Code、Cursor 三方比較。
- 原始條目見 [[topics/competitor-landscape-archive#2026-09]]

#### 2026-09-25
- **Microsoft／GitHub**：CNBC／GeekWire 報導 Microsoft 推出 all-in-one Copilot app，整合旗下商用 AI 功能，劍指 Anthropic 與 OpenAI，盼加速企業採用；詳見「對手雷達」與「雷達細節」更新（Google News/CNBC；Google News/GeekWire）
- **Microsoft／GitHub**：GitHub 官方 changelog 宣布 Copilot Business／Enterprise 帳號推出全域預設開啟政策，涵蓋已 GA 功能與支援的用戶端能力；詳見「對手雷達」與「雷達細節」更新（Blog/GitHub Copilot Changelog）
- **Google（Gemini）**：DeepMind 官方部落格發布 Gemini 3.8 Live 的 Live Avatar 即時視覺化身功能，鎖定企業客服與互動導覽情境；見「對手雷達」（Blog/Google DeepMind Blog）

#### 2026-09-19
- **Microsoft／GitHub**：Copilot code review 改版——版本演進呈現更清楚、自動解決建議更聰明、accept 時產生 commit 訊息；詳見「對手雷達」與「雷達細節」更新（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：官方公告 10/19 起停用部分 Copilot 模型，涵蓋 Chat、inline edits、ask／agent 模式與程式碼補全；詳見「雷達細節」（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：09-14 週報彙整——新增模型選擇選項、code review 更新、App 內 Sentry 整合，另有 agent 新功能（Blog/GitHub Copilot Changelog）
- **OpenAI**：官方發布《澳洲青少年安全藍圖》（Australian Youth Safety Blueprint），六大支柱路線圖，聚焦青少年 AI 使用安全，非產品或定價異動（Blog/OpenAI News）

#### 2026-09-01
- **Meta**：另一篇報導聚焦其「20x」折扣層對比 Claude Code 加購方案（Google News/The New Stack；Google News/Intelligent Living）

### 2026-08

#### 2026-08-31
- **DeepSeek**：36Kr 報導中國市場出現以 Harness 為核心的免費替代方案討論，質疑付費編碼 agent 訂閱是否仍值得（Google News/36Kr）
- **Google**：CNBC 以影音再報「低價 AI 方案劍指 Anthropic 與 Microsoft」，未見新增方案名稱或費率（Google News/CNBC）

#### 2026-08-29
- **騰訊**：Simon Willison 轉引騰訊發布開放權重模型 Hy4 Preview，約 770B 參數、不含視覺能力（Blog/Simon Willison）

#### 2026-08-27
- **Google**：CNBC 報導 Google 推出低價 AI 方案，對 Anthropic 與 Microsoft 的企業客戶形成價格壓力，無具體費率（Google News/CNBC）

#### 2026-08-26
- **Google**：Business Insider 報導 Google 加入法律 AI 賽道，與 Anthropic、OpenAI 競爭；Anthropic 側佈局見 [[topics/anthropic-business]]（Google News/Business Insider）
- **AgentConnect**：24-7 Press Release Newswire 新聞稿宣傳其為開源多代理替代方案、對標 Claude Tag，非獨立媒體報導（Google News/24-7 Press Release Newswire）
- **Slack Code**：International Business Times 報導 Salesforce 官方以自身名義確認推出 Slack Code，整合 Claude 與 ChatGPT（Google News/International Business Times）

#### 2026-08-24
- **一般消費者端價格敏感度**：Financial Times 報導 Anthropic 旗艦模型在一般消費者市場不敵較低價競品，dev.to 與 Simon Willison 同期轉引，未見流失規模數字（dev.to；Blog/Simon Willison）

#### 2026-08-23
- **OpenAI**：inc.com 稱 OpenAI 拓展企業用戶速度已超越 Anthropic，主張此比估值更能反映競爭力，無量化數字；公司層級的採用率數字與資料日期見 [[topics/anthropic-business]]「現在的數字」（Google News/inc.com）
- **Inherent**：TechCrunch 報導 DeepMind 校友創立的 Inherent 自宣其 AI「隊友」在複現研究任務上超越 Anthropic 與 OpenAI，未經第三方驗證（Google News/TechCrunch）
- **灰市轉售**：the-decoder.com 報導中國以遠低於官方定價轉售 Claude API token 額度，管制實效面見 [[topics/anthropic-government-policy]]（Google News/the-decoder.com）

#### 2026-08-01～08-22（時段總結）

- **Meta 進場**：Muse Code／Muse Spark 1.2 發布，明確對標 Claude Code 與 Codex（08-05、08-07）；08-11 開源旗艦 Muse Glimmer，戰線從產品層擴大到模型權重。
- **中國陣營**：Alibaba 免費開放「最強」模型（08-04，即 Qwen3.8-Max）；Zhipu GLM-5.3 主打資安並點名 Anthropic、OpenAI（08-14～08-17）。
- **DeepSeek**：公開組建團隊挑戰 Claude Code、V4 Pro 經 OpenRouter 上線（08-13）；開源工具定名 Harness、V4-Pro 開放 API 定價（08-14）。
- **OpenAI 企業戰線**：新客戶資料隱私承諾（08-19）、「零資料保留」搶 Anthropic 企業客戶（08-20）；36Kr 提出「Codex 是否開始反擊」（08-22）。
- **GitHub／Cursor／Slack**：Copilot 終結「無限量」方案（08-17）；Cursor 推出 Origin 託管平台（08-17）；Slack Code 讓 Claude 與 ChatGPT 進同一頻道（08-20、08-21）。
- **定價與成本**：FT／The Information 稱中美定價戰成形（08-14，後續數字見「雷達細節」）；the-decoder 稱 Claude Code 最快但成本近最便宜對手三倍（08-06，已查證數字見「硬答案」）；Kiro、OpenCode 比較文（08-02、08-03）。
- **評測與估算**：Supabase Evals、quasa.io 彙整（08-01，數字見 [[topics/competitor-landscape-archive#查證快照（2026-08-13）]]）；SemiAnalysis 稱 Microsoft 每 GW 推理商機達千億美元（08-10，機構自家估算）。
- xAI／Grok 新版的查證結果見下方。

原始條目見 [[topics/competitor-landscape-archive#2026-08]]

#### 2026-08-13（xAI／Grok）
- **xAI 08-12 發布 Grok 4.6**：官方稱聚焦長時間運行 agent，Artificial Analysis 綜合指數與 GPT-5.6 Sol 持平（廠商自報；[公告](https://x.ai/news/grok-4-6)，2027-01-02 查證，僅見搜尋摘要）。
  - $2／$6 per Mtok、context 50 萬 token（同上）。Barron's 08-13「加壓 Anthropic 與 OpenAI」所指應即此版（推論）。
  - 01-01 日報（Livemint）：xAI 推出 Grok 5 beta，Musk 稱工程測試勝過 Claude Opus 5.6；屬廠商說法，非 Barron's 原指版本。
  - 09-21 日報：Grok 4.7 已上線 GitHub Copilot（GitHub changelog），主打 agentic coding。
- 後續（依 09-07 日報）：shattered.io 稱 **Grok 4.5** 定價 $2／$6、優於 GPT-5 與 Claude。**後續（2027-01-02）**：[官方公告](https://x.ai/news/grok-4-5)價格相同；SWE-Bench Pro 64.7%，低於 Opus 4.8 的 69.2%（廠商自報，搜尋摘要）。
- **訊 2026-09-07**：Grok 4.5 官方定價 $2/$6 per Mtok，宣稱優於 GPT-5 與 Claude（shattered.io，單一來源），為此前訊號補上版本號與定價，相關列見「競品定價對照」與「對手雷達」。
- **訊 2026-09-21**：Grok 4.7（基於 4.6，主打 agentic coding／複雜工作流）於 GitHub Copilot 上線，官方一手來源（GitHub Copilot Changelog），惟未提供 benchmark 或定價，未直接證實 Barron's 稱「加壓 Anthropic 與 OpenAI」的具體效果，相關列見「對手雷達」。

---

### 2026-07（時段總結）

- **Moonshot AI**：Kimi K3 07-17 發布；官方規格 2.8 兆參數、100 萬 token context，自陳仍落後 Fable 5 與 GPT-5.6 Sol（07-18）；The New Stack 實測效果與 Fable 5 相當、成本三分之一、速度慢 4 倍（07-21）；07-27 權重開源。
- **Alibaba**：Qwen3.8 預覽宣稱能力僅次於 Fable 5（07-20）；Claude 自稱 Qwen 引發蒸餾雙標批評（07-22）。
- **OpenAI**：ChatGPT Work＋GPT-5.6 主打價格與速度（07-09）；07-30 Luna 降 80%、Terra 降 20%、Sol 提速 2.5 倍，數字見「競品定價對照」。
- **Microsoft**：SiliconANGLE／Bloomberg 報以自研模型取代部分 OpenAI 與 Anthropic 模型，官方無回應（07-08）；傳向客戶淡化兩家優勢（07-15）；[[entities/satya-nadella|Nadella]] 批評蒸餾（07-13）與 Fable「受編輯層面控制」（07-17）。
- **編碼工具圍攻**：Cursor「Sand」對標 Cowork（07-09、07-13）；Perplexity 低調開發編碼工具（07-08）；Z.ai 免費 ZCode（07-06）；Meta 進場（07-09）。
- **成本實測**：Databricks 官方：GLM 5.2 與 Opus 4.8 品質持平，成本 $1.28 vs $1.94／任務（省約 34%）；Pi harness 因 context 傳遞量約 1/3 而便宜約 2.08 倍（07-10）。
- **DeepSeek**：生態推出開源 agent 工具「Deep Code」對標 Claude Code（07-07，finance.biggo.com）。
- **表態**：Musk 稱 Anthropic 為「領導者」並承認先前判斷有誤（07-09、07-13、07-19）；Palantir CEO Karp 批評兩家「竊取客戶 IP」（07-02）；David Sacks 稱 Anthropic 開源立場是「匕首」（07-26）。
- **黏著度**：The Information 稱 Codex 與開源討論度上升，但 Claude Code 黏著度仍領先，無量化數字（07-29）。

原始條目見 [[topics/competitor-landscape-archive#2026-07]]

---

### 2026-06（時段總結）

- **亞洲競品同時湧現**：中國 360 發布 Tulongfeng（網路安全 AI）、日本 Sakana AI 發布 Fugu，均宣稱對標 Mythos／Fable 5（06-28，TechCrunch HN 256 分）；WSJ 同步稱中國已在網路安全 AI 追平 Anthropic。
- **定價邏輯首度被打破**：DeepSeek V4 Flash（開源，成本較 Claude API 降低逾 100 倍）動搖「以較高 API 定價補貼自家 agent 服務」的前提，Microsoft 等已切換執行層（06-26）。
- **最省錢 > 最強模型的具名案例**：Lindy CEO 宣告 100% 流量自 Claude 切至 DeepSeek，每月省下數百萬美元（06-29，CNBC）——高吞吐 API 客戶的價格敏感度自此可量化。
- **管制空窗成為追趕加速器**：Zhipu Z.AI 趁出口管制與法律審查期快速縮小差距，走開源路線繞開管制（06-27，CNBC）。
- **法律戰開場**：Anthropic 正式指控阿里巴巴以約 25,000 個假帳號、2,880 萬次對話進行蒸餾攻擊，多家媒體同步報導（06-25，HN 605 分）；後續法律戰見 [[topics/anthropic-government-policy]]。
- **管制實效遭第一手推翻**：Wired 揭露中國用戶長期以 VPN 等手段繞過地理限制（06-28）；該線索的完整脈絡見 [[topics/anthropic-government-policy]]。
- **格局重塑**：SpaceX 以 600 億美元完成收購 Cursor（06-19 確認），Cursor 的 Claude 依賴度與生態歸屬自此進入觀察期。
- 人才流動對競爭格局的影響（誰流失、誰承接、戰力意涵）詳見 [[topics/ai-talent-flow]]。

原始條目見 [[topics/competitor-landscape-archive#2026-06]]

---

### 2026-05（時段總結）

- **Microsoft 退出是當月主線**：去年 12 月起向數千名員工開放的 Claude Code 授權因成本陸續取消、改推 GitHub Copilot CLI（05-15 首報；The Verge 05-22 報導 HN 493 分、05-23 續報 330 分）；dev.to 內部揭露記為「開發者愛它，財務殺了它」（05-19）。
- **企業採用同時創高**：Ramp AI Index 顯示 Anthropic 企業採用率首次超越 OpenAI（34.4% vs 32.3%，05-15）；Business Insider 稱新創圈 Claude Code 已勝出、Cursor 消退（05-23）——大企業因成本退出、新創因效果採用的分層自此成形。
- **競品整棧化**：DeepSeek 宣告要做「模型到開發工具」全棧並招募 Agent Harness 工程師（05-21～05-22）；Qwen3.7-Max 宣稱支援 Claude Code harness、可自主運行 35 小時（05-22）；Codex 下載量首度超越 Claude Code（8,610 萬次 +1,397% vs 720 萬次 −38%，05-05）。
- **成本分流工具化**：vibe-skill 以 Claude 規劃＋Mistral 執行，10 天省 57M tokens、成本降逾九成（05-21）；6/15 programmatic 用量改按 API 費率加速轉換（05-14，見 [[entities/pricing]]）；OpenCode 達 157,000 名開發者（05-12）。
- **整合面擴張**：UiPath、Signadot、Adobe Lightroom Linux 移植（05-12～05-17）；GitHub Copilot 新應用首次以產品名直接對標 Claude Code（05-16）。

原始條目見 [[topics/competitor-landscape-archive#2026-05]]

---

### 2026-04（時段總結）

- 早期格局以「Claude Code vs Codex 誰更好」為軸：HN「Is Anybody Using Codex?」認為 Claude Code 討論量遠超 Codex（04-30，此判斷已由 05-05 下載量數據取代）；大型 Python monolith 實測作者偏好 Codex（04-29）；XDA 四工具橫向評測（04-28）。
- 採用面：哈佛 FAS 以 Claude 取代 ChatGPT Edu（04-28）、GameMaker 整合（04-30）。
- 競爭訊號：Sergey Brin 親自主導 Google 版 Claude Code 競品、「投資者即競爭者」引發討論（04-25～26）；Anthropic CPO Mike Krieger 辭去 Figma 董事會（04-24）。

原始條目見 [[topics/competitor-landscape-archive#2026-04]]
