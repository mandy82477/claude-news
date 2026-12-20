---
page: "topics/competitor-landscape"
kind: "topic"
status: "ongoing"
domain: "💼 商業"
last_updated: "2026-12-19"
last_news_update: "2026-12-19"
status_main: "ongoing"
days_since_news: 0
parent: null
children: "['topics/competitor-landscape-archive']"
page_role: "hub"
days_since_news_subtree: 0
inbound_links: 86
attribution_count: 425
attribution_last: "2026-12-19"
top_source: "blog"
pending_count: 6
pending_overdue: 0
pending_next_review: "2026-12-26"
pending_signalled: 3
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# AI 編碼工具競品動態

**狀態：** ongoing
**領域：** 💼 商業
**開始日期：** 2026-04
**最後更新：** 2026-12-20
**最後新聞更新：** 2026-12-20
%% 拆頁評估 2026-10-31：不拆（理由：分不出群／每群太薄）。正文約 585 行，未過 600；各節所答＝摘要／對手雷達／硬答案／競品定價對照／雷達細節＝「各家競品現在站哪、誰衝擊最大」（約 200 行）；查證快照＝一次性查證（到期日 2027-02-09 整節移除）；時序＝同一題的逐日證據（約 320 行，條目按對手分散在 10 餘家，每家不到 60 行，按對手切出來是 log 不是故事）。現況群與事件流答同一題，且雷達列的衝擊度靠時序支撐；30 天內無官方事件改變分法。時序已加月份分組層（日期錨點全庫無人連入）；2026-08 時段 11 月滿 3 個月後走蒸餾。 %%
**蒐集邊界：** 以 Claude 為參照系的競品動態為主，另針對競品發布與定價定向補抓（每日至多 2 則）；競品自身未與 Claude 對比的發布可能延遲或缺漏。**帶跑分數字的第三方對照評測收不到**——這類內容多發表於對照型部落格，不在本站蒐集範圍，因此本頁的競品能力比較以官方數字與社群並排實測為主，缺口處改指向外部活榜單（見 [[topics/model-comparison]] 的外部評測榜單節），不自行推算。

> **本週衝擊**（2026-12-20）
> - 🔴 **OpenAI 發布新旗艦 GPT-6.3 Astra，官方稱 Terminal-Bench 4.1 贏過 Claude Fable 5.2 與 Gemini 4 Neon、只十分之一成本，同步 GA 上線 GitHub Copilot**（Simon Willison 轉述 OpenAI 官方；GitHub Copilot Changelog）——用 Fable 5.2 跑編碼任務、在意跑分與帳單的人直接受影響，但分數與成本比例均為業者自報，Simon Willison 僅轉述未獨立覆核。
> - 🔴 **Microsoft 稱自研編碼模型 MAI Code 2 效能比得上 Claude Opus 5.5、成本僅其 5%**（ZDNET／GeekWire／Kingy AI 轉述）——目前只有廠商數字與媒體轉述，沒有官方牌價或第三方跑分，先別照這個比例重算預算。
> - 🔴 **Gemini 4 Neon 發布，DeepMind 稱程式撰寫能力追平 Opus 5.5，OODA Loop 稱 API 價比 Opus 5.5 低 25%**——成本與能力宣稱同時出現，在意兩者的人都該重新比價，但編碼追平屬官方自述；第三方 Artificial Analysis 智慧指數 Neon 61、GPT-6.2 Astra 62，近乎持平（2026-12-05 查，見 [[topics/market-signals-customers]]）。
> - 11-25 新增 GitHub Copilot code review 計費政策改動（12-30 起未選計費方式者預設算組織帳）；11-26 新增 shattered.io 的 Claude Code vs Codex 定價對照（見 [[topics/competitor-landscape#硬答案]]）；11-30 新增 GitHub Copilot 下架 Opus 4.8（fast）、OpenAI 客戶案例 Netomi（廠商自宣）；12-02 新增 OpenAI 經濟研究與客戶案例、GitHub Copilot 三項帳務 API 調整、Meta Dating×Instagram 整合；12-03/12-04 新增 GitHub Copilot server-to-server 驗證 GA 與 repository 程式碼覆蓋率檢視預覽（已更新「對手雷達」Microsoft／GitHub 列）、OpenAI 加州政府採購優惠、GitHub CodeQL 改版、Meta 反勒索／WhatsApp 互通，後四者皆非對手雷達等級變化；12-06 新增 OpenAI 與 Anthropic 聯合加密聲明（廠商自宣）；12-07 新增 Meta 澳洲社群媒體禁令週年合規報告（分析文）、Alibaba Qwen4 會計任務成本宣稱（單一來源分析文）、Google 新模型重返對手敘事（分析文，非新增事實），三者均非對手雷達等級變化；12-08 新增 GitHub Copilot Fusion 跟進報導（非新事實）、OpenAI 客戶案例 Millennium（廠商自宣）、Meta WhatsApp 詐騙警示／性勒索防治宣導／Close Friends Only 新集（三則皆非編碼工具），均非對手雷達等級變化；12-09 新增 OpenAI 漏洞應變部落格、WSJ 中國低價模型分析文、Amazon Ergo 1.0 第三方基準對照細節更新，三者均非對手雷達等級變化；12-10 更新「對手雷達」Microsoft／GitHub 列為 GitHub Copilot 圖片生成功能轉正式版（GA），並新增 Proton 開源編碼代理 Lumo Code（⚪ 級新進入者，列入「未列入上表」清單）；12-10/12-11 更新「對手雷達」Microsoft／GitHub 列為 GitHub Copilot CLI／VS Code／SDK 開放選用程式化工具呼叫公開預覽、OpenAI 列為官方案例研究 Mozilla 用 GPT-6 Cyber 抓 146 個 Firefox 漏洞，另新增 GitHub Copilot issue 狀態與看板預覽改進、issue artifacts 轉 GA（均非對手雷達等級變化）、BigGo Finance 跟進報導 Proton Lumo Code（非新事實）、Google DeepMind 電網壅塞 ML 模型發布（非編碼工具）；12-12 新增 GitHub Copilot usage reporting 兩項計數修正（非對手雷達等級變化）；12-13 更新「對手雷達」Microsoft／GitHub 列為 Copilot CLI／SDK 公開預覽「決策模型」，另新增第三方成本基準測試分析文（僅標題，不列入對手雷達表）；12-14 新增 npm 終止繞過 2FA 直接發布權杖公告、GitHub package firewall 擴及 Python／PyPI 套件、OpenAI 推出可操作 Mac 的 agent「Skydive」、OpenAI／NORAD 耶誕活動「NORAD Tracks Santa」、OpenAI 人類監督 AI 研究政策論述，五者皆非對手雷達等級變化；12-16 新增 GitHub Copilot 排程週掃 AI scan、secret scanning 新增 Datadog／Siemens 偵測器與擴及 VS Code Chat、Meta Muse 消費端助理於印度上線與反詐騙基礎設施行動、OpenAI 客戶案例 Deutsche Telekom 與資安研究部落格及政策論述文、Google DeepMind 音樂模型 Lyria 4 與科研案例、IT Brief Australia 跟進 Copilot Fusion Max 成本宣稱，均非對手雷達等級變化；12-17 新增 **GitHub Copilot 正式 GA 支援 Xcode 27.3**（已更新「對手雷達」Microsoft／GitHub 列）、OpenAI 客戶案例 PerfectTed、GitHub CLI 權杖過期政策、GitHub Enterprise 團隊席位上限提至 1.5 萬、Google DeepMind 語音模型 Gemini Live 1／Live Duplex 1 與資安模型 Gemini Titanium、Meta 青少年安全標準與 Muse Image/Video 功能，除首項外均非對手雷達等級變化；12-18 新增 GitHub Copilot 用量指標 API 新增 app 版本資訊並修正 VS Code agent 重複計數、GitHub MCP 伺服器新增 `list_code_quality_findings` 工具、OpenAI 全球選舉後報告、**Perplexity 推出自家 vibe coding 工具**（⚪ 級新進入者，列入「未列入上表」清單），前三者均非對手雷達等級變化；12-19 新增 Glean 為 Claude Code／Codex 加自動模型路由、Raycast Agents 把兩者裝進同一個 Mac app、**The New Stack 跟進報導 Perplexity 新 coding agent 稱贏過 Claude Code 與 Google Antigravity**（測試名稱與分數未附）、Google Gemini Helium 於 GitHub Copilot GA、GitHub 全面停用一批 Copilot 模型、GitHub Apps 新增信任 Actions workflows 為憑證，以及 OpenAI 數篇非編碼部落格文章，除 Perplexity 跟進外均非對手雷達等級變化；12-19 另新增 shattered.io 重申 Grok vs Claude 定價對照（已更新「競品定價對照」Grok 列來源日期）、9to5Mac 報導 Perplexity for Mac 新增一鍵匯入既有 Codex／Claude Code 設定，兩者均非對手雷達等級變化，詳見 [[topics/competitor-landscape#時序]]。

---

## 摘要

競爭的主戰場已從「誰更強」移到「誰更便宜」：Meta 以三層訂閱打價格戰、Google 推低價企業方案、中國市場出現「免費夠用」的論述。同一時間開源陣營把旗艦模型的權重也放了出來，低價層第一次同時具備可用的工具與可用的模型。對用 Claude 的人，眼前要判斷的不是換不換，而是自己所在的那一層有沒有出現可比的價格或能力落差——下方「對手雷達」即按這個標準排序。

## 對手雷達

> 衝擊度量的是「若這則屬實，你要不要改變什麼」；證據夠不夠硬是另一欄，兩者分開看。排序：衝擊度降序，同級以最新動態日期新者在上。

| 對手 | 最新動態（日期） | 衝擊面 | 衝擊度 | 這個消息有多硬 |
|---|---|---|---|---|
| **Google（Gemini）** 🏢 | 11-19 **Gemini 4 Neon** 發布，DeepMind 稱程式撰寫能力追平 Opus 5.5，OODA Loop 稱 API 價比 Opus 5.5 低 25% → 成本與能力都有感，該重新比價 | 定價 | 🔴 | DeepMind 官方一手（AA 智慧指數 61 分列第 3）；API 價格對比僅 OODA Loop 轉述，官方牌價頁與基準未查證 |
| **Microsoft／GitHub** 🏢 | 12-17 **GitHub Copilot 隨 Xcode 27.3 正式 GA**，不必再裝 beta 版 Xcode 即可用其 agentic coding → Claude Code 仍無官方 Xcode 原生整合 | 能力 | 🟡 | 官方 changelog 一手來源，由公開預覽轉 GA，惟無第三方對比數字 |
| **DeepSeek** 🏢 | 11-01 發布自主程式開發「超級 agent」挑戰 Claude Code；11-02 Techzine Global 稱為開源版替代品 → 權重開放範圍與發布規模待觀察 | 能力 | 🔴 | 跨 5 媒體同報（Bloomberg／南華早報／Investing.com／Stocktwits／Techzine Global），功能細節與定價均未附；V4-Pro 費率已查證 ⟨Q-01⟩（見「競品定價對照」） |
| **OpenAI（Codex CLI／ChatGPT Work・GPT-6.3 Astra）** 🏢 | 12-11 發布新旗艦 **GPT-6.3 Astra**，官方稱 Terminal-Bench 4.1 贏過 Fable 5.2、Neon，成本僅十分之一，同步 GA 上線 Copilot → 用 Fable 5.2 編碼者直接受影響 | 定價 | 🔴 | 官方確認發布與上線；跑分與成本比例為 OpenAI 自報，Willison 僅轉述未覆核；OrcaRouter 定價對照僅標題可用 |
| **Zhipu Z.AI** | GLM-5.3 主打資安、稱抓 bug 優於 Anthropic 與 OpenAI（08-17）→ 靠 Claude 做安全審查的人值得找機會實測對照 | 能力 | 🔴 | 2 家媒體，無方法論；10-05 另傳獲 Anthropic 背書，Anthropic 側查無官方 🔎 查無官方 ⟨Q-08⟩ |
| **Moonshot AI（Kimi K3.1 Pro）** | 10-23 K3.1 Pro 上 Kimi API（權重未開源），The Decoder 稱逼近 Opus 5.5；K3 開源版成本約三分之一 → 逼近說法尚無數字可核 | 能力 | 🔴 | 弱訊號：媒體標題無量化數字，官方發布經 Simon Willison 轉述；K3 量化實測見雷達細節 |
| **Cursor** 🏢 | 10-27 把自家 coding agent 包成 TypeScript SDK，開放任何人在自己程式裡呼叫建置 → 從「工具」升級為可嵌入他人產品的平台，評估自建 agent 的人多一個選項 | 生態 | 🟡 | Startup Fortune 單一來源，僅標題可用，SDK 能力範圍與定價未載 |
| **Meta（Muse Code／Muse Glimmer／Muse Wonder）** 🏢 | 官方發布新前沿模型 Muse Wonder／Full，主打法律、金融、健康等 agentic 任務並宣稱具 frontier coding 能力（10-12）→ 模型層再添一位對手，直接比拚 agentic coding | 能力 | 🟡 | Meta Newsroom 官方一手；benchmark、定價、與 Muse Code 整合關係均未見 |
| **xAI（Grok 4.7）** | Grok 4.7（基於 4.6，主打 agentic coding／複雜工作流）於 GitHub Copilot 上線（09-21）→ 經 Copilot 生態擴大觸及，多一個推理模型選項 | 生態 | 🟡 | GitHub 官方 changelog 一手來源，惟無 benchmark 或定價資訊 |
| **Alibaba（Qwen3.8）** | 免費開放「最強」模型、稱幾乎追平 Claude（08-04）→ 低價層再多一個免費選項，能力宣稱待證 | 能力 | 🟡 | Decrypt 單一來源，無模型名稱、無 benchmark（🔎 見下方定價細節） |
| **Kiro（AWS）** | spec-driven 編碼 agent，Free 至 Power $200 五級訂閱（08-03）→ 已在 AWS 生態的人可直接比價 | 定價 | 🟡 | 官網定價已查證（08-13）；標題並列的 80.8% SWE-bench 歸屬未獲證實 |
| **OpenCode** | 開源免費替代，社群採用規模仍是主要訊號（08-01）→ 想離開訂閱制時的第一個候選 | 定價 | 🟡 | 下載量倍數的統計方法未揭露，完整脈絡見 [[entities/opencode]] |

- **Gemini 4 Carbon**：10-28 發布，Google 稱 AA Index v5.0 第一。

**🏢 圖例**：具名企業採用記錄（見 [[topics/enterprise-tool-tracker]]）或官方企業方案，缺一不標。企業評估候選名單：雷達表帶 🏢 者；具名採用／退出記錄見 [[topics/enterprise-tool-tracker]]。

**懸置細節**
- ⟨Q-06⟩ 已查證（2026-09-20，[antigravity.google/docs/plans](https://antigravity.google/docs/plans/)）：企業存取走 Gemini Enterprise Agent Platform，Google Cloud 消費制計費，無固定席位價，不支援 BYO-key／合約制組織方案。
- 個人方案不變：Pro ~$20／Ultra ~$100／Ultra 20x $200。
- ⟨Q-07⟩ 已查證（2026-10-17，[OpenAI 定價頁](https://developers.openai.com/api/docs/pricing)，以搜尋摘要讀取，直連失敗）：GPT-6.1 Sol 標準價 $2 input／$0.10 快取／$10 output 每百萬 token，GPT-6 Astra $10／$1／$50，Sol 約為 Astra 的五分之一。
  - 對照 Claude 官方定價：Sol 與 Sonnet 5.5（$2／$10）同價，約為 Opus 5.5（$4／$20）的一半。「改預設」是否見於官方 Codex 更新紀錄，本輪未查得。
- ⟨Q-08⟩ 🔎 **查無官方**（標 2026-10-05｜查 GLM-5.3、雙重背書｜複 2026-12-26）：finance.biggo.com 稱 GLM-5.3 獲 Cursor、Anthropic 雙重背書；2026-10-24、11-28 兩度檢索未見 Anthropic 對 GLM-5.3 的任何背書；Cursor 官方文件僅列為可自行加入的模型，未載雙重背書。
  - Cursor 側有佐證（檢索摘要）：[Cursor 文件](https://cursor.com/docs/models/glm-5-3)列 GLM 5.3 為 Z.ai 最新開放權重編碼模型（需手動加入、計第三方額度池）；Cursor 10-01 的 X 貼文稱 GLM 5.3 Max 是其內部 CursorBench 4.0 得分最高的開放權重模型（SmartScope 轉述）。「雙重背書」只有 Cursor 一半有跡可循。

%% 維運備忘：上表固定 12 列，⚪ 級一律不佔列，動態只在時序累積。2026-09-07：騰訊 Hy4（唯一 ⚪ 列）讓位給新進 xAI（Grok 4.5，🟡），移入下方未列入清單。 %%
**未列入上表**（⚪ 級，動態仍記在下方時序）：Proton（Lumo Code，12-10 推出，開源「隱私優先」編碼代理，直接對標 Claude Code，功能與隱私設計細節未見報導，尚無對比對象）、Amazon（Ergo 1.0，12-01 推出主打比 Anthropic 與 OpenAI 更低價；12-07 第三方基準 Code Review Bench／Kodus 稱其每 token 成本低於 Opus 5.5／Sonnet 5，$/token 數字與審查準確度對照未附，HN 32 分）、Hob（FrigadeHQ，10-26，MIT 授權本地端桌面 app，比照 Claude／ChatGPT 桌面版但模型於本機執行，尚無對比對象）、Base44（Wix，09-28，Base Code 直接對標 Claude Code 與 Cursor，具體定價與能力未見）、騰訊 Hy4（08-29，開放權重 770B、不含視覺，尚無對比對象）、Slack Code（Salesforce，08-26 官方確認，整合 Claude 與 ChatGPT 而非取代）、Inherent（08-23，公司自宣）、Thinking Machines Inkling（07-20 首款開源權重模型）、Perplexity（12-18 推出自家 vibe coding 工具，SiliconANGLE 稱直接對打 Claude Code 與 Cursor，功能與定價未附；The New Stack 同日稱該工具於一項主流程式碼基準測試勝過 Claude Code 與 Antigravity，測試名稱與分數未附；9to5Mac 12-19 稱 Perplexity for Mac 新增一鍵匯入既有 Codex／Claude Code 設定，匯入範圍未附）、中國 360 Tulongfeng（06-28，網路安全 AI，對標 Mythos 5）、Sakana AI Fugu（06-28，宣稱對標 Fable 5）、Google 未命名競品（Sergey Brin 主導，04 月起無新動態）、Reflection（10-06，開源權重新創，NYT 稱崛起為 Anthropic 新挑戰者，模型與數字未見）；AgentConnect（新聞稿自宣）依准入不入表。

## 硬答案

> 每條都要能回答「依據是什麼、哪天查的」；跨家跑分數字不寫在這裡，見下方「查證快照」與 [[topics/model-task-leaderboard]]。

- **Claude Code 是不是最貴？** 是，也最快——Composio 以 30 項真實工具任務實測：Claude Code $0.195／任務（122 秒，最快），OpenCode $0.073／任務（約 2.7 倍價差）（2026-08-13 查證）。
- **Codex 和 Claude Code 誰強？** 沒有單一答案——不同基準測不同能力面向，該看的是任務類型對應的基準與 [[topics/model-task-leaderboard]] 本週快照；當時的實測數字見下方「查證快照」節（2026-08-13 查證）。
- **便宜的 harness 真的省嗎？** 省，且差異多來自 harness 而非模型——Databricks 實測 GLM 5.2 省約 34%；Pi harness 在 Opus 4.8 high 下便宜約 2.08 倍，主因傳遞 context 量約為 Claude Code 的 1/3（2026-08-13 查證）。
- **Kiro 標題那個 $200 是跟 Claude Max 比嗎？** 不是——那是 Kiro 自身 Power 方案的月費，非跨產品比較（2026-08-13 查證 kiro.dev）。
- **Gemini CLI 還免費嗎？** 不是——2026-06-18 起免費／Pro／Ultra 帳號停止 Gemini CLI，併入 Antigravity CLI，個人開發者需轉付費 API key（2026-08-13 查證）。
- **Astra 6.2 比 Fable 5.2 便宜快，代表更強嗎？** 不一定——BigGo Finance 稱 OpenAI Astra 6.2 在速度與 API 成本上勝過 Claude Fable 5.2，但 12 項任務裡輸了 7 項；任務清單與方法論未附（2026-11-19 查證）。
- **跨模型路由（GitHub Copilot Fusion）會不會改變選 Claude Code 的成本論點？** 10-29 The New Stack 稱 Fusion 勝 Claude Code、成本減半。
  - 媒體稱數字源自 Artificial Analysis 的 Coding Agent Index：Fusion Max 60 分、每任務約 $5.59，對 Claude Code＋Opus 5.5 Max 62 分、約 $11.42（2026-11-14 查證）。
  - 「一半」是 API 每任務成本、不是訂閱價，不能拿來重算訂閱比價；見「對手雷達」Microsoft／GitHub 列。
  - 🔎 **查無官方**（標 2026-11-01｜查 Copilot Fusion、The New Stack｜複 2027-01-16｜訊 2026-12-16）｜**Fusion 成本與勝負的測試條件**：The New Stack、VentureBeat 皆稱出自 Artificial Analysis 指數（媒體稱，評測原頁未讀）
    - 12-16 日報再見 GitHub 宣稱 Fusion Max 成本勝過競品，僅標題層級，對照對象與測試方法未附
    - 2026-12-19 搜尋摘要：Artificial Analysis Coding Agent Index v2.1（12-04）Fusion Max 60 分居 17 個 agent 之首、每任務約 $4.13，對 Claude Code＋Opus 5.5 Max 約 $12.61（媒體稱 FourWeekMBA、Unite.ai；AA 原頁未讀；GitHub 出資、API 成本非訂閱價）
    - 官方 changelog 只確認 10-28 GA
    - 11-21 搜尋摘要顯示 GitHub 11-17 changelog 稱 Fusion Max 在 Terminal-Bench 4.1 為 71.2%（GitHub 自稱）、Coding Agent Index 為 60 分、較 Claude Code＋Opus 5.5 Max 低約 2 分而每任務成本約一半
    - Artificial Analysis 10-28 評測用的是 Terminal-Bench 4.0（71 分），兩版本不可直接比較（github.blog、artificialanalysis.ai 本輪 egress 不通，原頁未讀，數字不升格為官方確認）
    - 2026-12-05 複查：兩個原頁（github.blog、artificialanalysis.ai）egress 仍不通、仍未讀；以下為搜尋摘要層級、非官方確認
    - 評測由 GitHub 委託並出資、非獨立；綜合指數等權計 Terminal-Bench 4.0、FrontierCode、SWE-Atlas-QnA-AA；FrontierCode 單項 Fusion 51 對 Opus 5.5 Max 56
    - 每任務約 720 萬 token、約為 Opus 5.5 的一半；「快約 40%」為 GitHub 自稱、AA 未獨立驗證（[The New Stack](https://thenewstack.io/github-copilot-fusion/)；[Artificial Analysis 評測頁](https://artificialanalysis.ai/articles/github-copilot-fusion-orchestrates-anthropic-and-openai-models-to-balance-performance-and-cost)，頁面存在、內文未讀）
- **Claude Code 比 Codex 貴多少？** shattered.io 稱 Claude Code 每百萬 token 約 $8（輸入）／$40（輸出），Codex 約 $2／$10，價差達 4 倍；方法論、對應模型版本與是否與官方 Sonnet／Opus 牌價同一口徑均未載，單一來源（2026-11-26 查證）。

%% 維運備忘 2026-11-26：本節累積上限 6 條，滿了依規則汰除查證日最舊者；汰除「GitHub Copilot Pro+ $39 比 Claude 便宜嗎」（2026-05-06 查證，此後未回訪），結論已見「競品定價細節」久未更新註記，未遺失事實。 %%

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
| Grok 4.5（xAI） | $2／$6 per Mtok（input／output） | 輸入 1.0×、輸出 ≈0.6×（對 Sonnet 5 $2/$10 per Mtok） | 宣稱優於 GPT-5 與 Claude，對標哪個 Claude 模型未指明，無 benchmark 佐證 | 2026-12-19（shattered.io 重申，單一來源）|
| MAI Code 2（Microsoft） | 未見官方掛牌價；廠商稱效能比得上 Opus 5.5、成本僅其 5% | ≈0.05×（對 Opus 5.5 $4/$20 per Mtok，比例為廠商概估，非官方 $ 數字） | 首次由 Microsoft 自研編碼模型直接對比 Claude 定價；具體牌價與第三方跑分未見 | 2026-11-17（Google News/ZDNET；GeekWire；Kingy AI）|
| GPT-6.2 Astra（OpenAI API） | input $8/Mtok（官方降為前代 6 Astra 的八折）；output 數字原文截斷未完整引用 | 輸入 2.0×（對 Opus 5.5 $4/Mtok 輸入）；output 未確認，暫無法換算 | 新一代旗艦降價但輸出牌價缺，對 Claude 的完整頭對頭成本待補 | 2026-11-17（Blog/Simon Willison）|

**競品定價細節**
- ⟨Q-01⟩ 已查證（2026-09-20，[DeepSeek 官方定價頁](https://api-docs.deepseek.com/quick_start/pricing/)）：V4-Pro 輸入 $0.66／輸出 $1.98（離峰，快取未命中）；V4 Flash 輸入 $0.15／輸出 $0.60（離峰）。
- V4-Pro 輸出約為 V4 Flash 的 3.3 倍，確認雙軌定價策略屬實；尖峰時段（UTC 01:00–04:00、06:00–10:00 週一至五）雙倍。
- **DeepSeek 雙軌與對比對象**：V4-Pro 隨開源工具 Harness 同步上線，API 定價較 V4 Flash 高，可能為「低價 Flash／高價 Pro」雙軌策略（推論）；KuCoin「逼近 Claude 3 Opus」是 DeepSeek 對 Claude 的比較，與內部兩模型互比不可混用。
- ❓ **待查證**（標 2026-08-13｜查 DeepSeek V4 Pro、Claude 3 Opus｜複 2027-01-02｜訊 2026-09-06）：09-06 日報（tech-insider.org，09-05）標題稱 V4-Pro 對 Opus 5、Gemini 3.1 有「15 分差距」，僅標題可用，方法論與分數未見（日報條目確認指此事）；官方一手仍未查到。
  - 2026-12-19 搜尋 DeepSeek／Anthropic 官方域未見並列比較；第三方評測數字互不一致、模型版本標示不一。
  - 此前對標對象為非最新旗艦 Claude 3 Opus（KuCoin）；DeepSeek 官方頁 2026-11-14 連不上。
- **Lindy 案例（06-29，CNBC）**：AI 新創 Lindy 100% 流量自 Claude 切至 DeepSeek，每月省下數百萬美元，屬企業級大規模用量的相對節省，非單一訂閱價格對比。
- **Muse Code 定價來源**：定價數字為媒體整理（Wavect、The New Stack），Meta 官方獨立掛牌頁未見（2026-08-13 查證）；09-01 三訂閱層與「20x」折扣層的實際費率均未公布。
- ⟨Q-03⟩ 已查證（2026-09-20）：08-04 Decrypt 所稱「免費最強模型」即 08-03 正式發布的 **Qwen3.8-Max**——2.4 兆參數（95B 啟用）MoE、1M context，權重開源。
- 官方 benchmark：31 項文字測試 Fable 5 奪 15 冠、GPT-5.6 Sol 9 冠、Qwen 7 冠；Terminal-Bench 2.1 得 86.6（Opus 4.8／Fable 5 同 84.6）。「幾乎追平」與官方數字大致吻合，非誇大。
- **Kiro 的 80.8% SWE-bench**：該分數歸屬（Kiro 或 Claude Code）查證後仍未見官方或後續報導證實，kiro.dev 官網未列此分數。
- ⟨Q-04⟩ 已查證（2026-09-20）：5.4 倍統計基礎為 npm registry 公開下載數字——2026-07-31 止 30 天窗口 Claude Code 44,264,901 次 vs OpenCode 8,245,142 次，方法公開可驗證，非黑箱推算，脈絡見 [[entities/opencode]]。
- ⟨Q-05⟩ 已查證（2026-09-20，[Cline 官方 FAQ](https://cline.bot/faq)）：Cline 工具免費、僅收所接模型 token 費；官方載明免費模型（如 Gemini）常遇 rate limit，惟未公布量化上限數字。
- **已移出表**：GitHub Copilot Pro+（$39/月，Opus 採 27 倍加價換算）來源日期 2026-05-06 已逾 90 天，結論保留於「硬答案」；Kimi K3、HydraFusion 僅有相對成本的定性宣稱、無掛牌價，改記於「對手雷達」硬度欄與「雷達細節」。
- **GPT-6.3 Astra（2026-12-11，官方發布）**：取代 GPT-6.2 Astra 為新旗艦，同步 GA 上線 GitHub Copilot；OrcaRouter 整理其與 Opus 5.5 的定價對照，惟原文僅標題可用，具體金額未附（Google News/OrcaRouter）。
  - 上表 GPT-6.2 Astra 既有查證牌價（input $8/Mtok）是否沿用本輪未查得。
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
- 11-19 **Gemini 4 Neon** 發布：DeepMind 稱帶來前沿級智慧、跨軟體工程／知識工作／科學工作流的快速端到端任務完成；AA 智慧指數 61 分列全球第 3，Agent Arena 可操控性排名第 2（DeepMind 官方）。
  - 程式撰寫能力追平 Claude Opus 5.5（DeepMind 官方稱）；OODA Loop 稱 API token 價比 Opus 5.5 低 25%；同日全面上線 GitHub Copilot（Blog/GitHub Copilot Changelog；OODA Loop）。
  - Simon Willison 指出 Gemini 4 系列定價更混亂：現售價由貴到便宜依序為 Carbon（現打五折）、Neon（$3／百萬 input、$15／百萬 output，目前實際最貴）、Hydrogen（$1 起），官方新圖未再提及既有 Argon 系列（Blog/Simon Willison）。
- 11-12 **Gemini 4 Hydrogen** 發布：Google 稱主打日常 coding 與 agentic 工作流的速度與效率，。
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

### OpenAI（Codex CLI／ChatGPT Work・GPT-6.1 Sol）
**現在的答案**
- 12-11：OpenAI 發布新旗艦 **GPT-6.3 Astra**，官方稱 Terminal-Bench 4.1 分數贏過 Claude Fable 5.2 與 Gemini 4 Neon、只十分之一成本；同步 GA 上線 GitHub Copilot（Blog/OpenAI News；Blog/GitHub Copilot Changelog，官方一手來源）。
  - Simon Willison 轉述上述官方跑分與成本比例，未獨立覆核；OrcaRouter 另整理與 Claude Opus 5.5 的定價對照，原文僅標題可用，具體金額未附（Blog/Simon Willison；Google News/OrcaRouter）。
- 12-11：OpenAI 官方案例研究：Mozilla 用 GPT-6 Cyber 約三週測試在 Firefox 找到 146 個漏洞，瀏覽器工程師仍會複核與修復（Blog/OpenAI News，官方一手來源）。
- 11-17：Simon Willison 確認 GPT-6.2 Astra input 價 $8/Mtok（前代八折），output 數字原文截斷未完整引用；同日 GPT-6.2 Astra／Sol 全面上線 GitHub Copilot，主打 agentic coding 與程式碼審查優於前代（Blog/Simon Willison；Blog/GitHub Copilot Changelog）。
- 11-18：OpenAI 公開 Codex sandbox 技術文件，說明如何在 macOS／Linux／Windows 執行指令並由使用者控制檔案系統與網路存取限制（OpenAI 官方）。
- 選型看任務類型：不同基準測不同能力面向，無單一「孰優孰劣」結論（數字見「查證快照」）。
- **Anthropic 官方對照（Opus 5.5 發布文，09-22）**：Terminal-Bench 4.0 Opus 5.5 66.4%、GPT-6 Astra 57.9%、GPT-5.6 Sol 37.3%；FrontierCode 54.4／53.3／47.5%。
- 同表 AutomationBench（41.4% vs 40.0%）與 Terminal-Bench-Science（64.6% vs 58.7%）GPT-6 Astra 領先；GPT 分數為 OpenAI 自報，TB 4.0 Opus 用 xhigh、Astra 用 high（[官方](https://www.anthropic.com/claude-opus-5-5)，查證 10-03）。
- 定價面持續下修：GPT-5.6 Luna 降 80%、Terra 降 20%（07-30）；GPT-6.1 Sol 以 Astra 五分之一標準價逼近其智能水準，快取輸入降至 $0.10/M tokens，同步全面開放 GitHub Copilot（09-29，官方）。
- 企業側戰線已擴至資料隱私：08-20「零資料保留」承諾明確定位為爭奪 Anthropic 企業客戶。
- OpenAI 官方自曝案例已累積至少五則（Perplexity 09-13；V7 機構記憶 89% 準確率 09-21；Proaction 導入 Codex 銷售成長 60% 09-25；Oracle 全流程導入 10-08；Sophos 資安調查時間降 96% 10-09）：均為官方自報、無第三方驗證，共同指向 Claude Code 的自主任務與長期記憶定位。
**還沒解決**
- 「零資料保留」的技術實作與涵蓋範圍、以及 OpenAI 企業用戶「追近」的量化數字均未見。
- GPT-6 Astra／GPT-6.1 Sol 全面上線 Pro／Enterprise／API 的具體規格（絕對牌價已於 2026-10-17 查得，見競品雷達細節 ⟨Q-07⟩）、V7 的產品化時程與是否對外開放均未見報導，89% 準確率的測試方法論未載。
- GPT-6.3 Astra 的官方牌價、Terminal-Bench 4.1 完整任務清單與方法論、OrcaRouter vs Opus 5.5 對照的具體金額均未見報導。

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

### Zhipu Z.AI
**現在的答案**
- 差異化訴求已定在資安與除錯：GLM-5.3 主打進階資安能力，並稱已在 Cursor 找到一個「嚴重漏洞」（08-15）。
- 能力宣稱已從點名單一工具升級為正面對比 Anthropic 與 OpenAI 兩家模型商（08-17，The Register）。
- 產品層另有免費 ZCode（07-06）對標 Cursor 與 Claude Code，價格施壓對象是個人開發者與新創。
**還沒解決**
- 是否為同一款 GLM-5.3、測試方法論、benchmark 數字均未見；Cursor 官方亦未回應該漏洞宣稱。

### Moonshot AI（Kimi K3／K3.1 Pro）
**現在的答案**
- K3.1 Pro 於 2026-10-23 上線 Kimi API，權重尚未開源；The Decoder 標題稱其逼近 Opus 5.5，未附量化數字（媒體標題，弱訊號，Google News/The Decoder；Blog/Simon Willison）。
- OrcaRouter 另整理在 Claude Code／Codex 中切換使用 K3.1 Pro 的設定與踩坑（Google News/OrcaRouter，僅標題可用）。
- 開源權重可直接取用（07-27），不必依賴 API；官方規格為 2.8 兆參數、100 萬 token context、原生視覺。
- 第三方量化實測：效果與 Fable 5 相當，成本約三分之一但速度慢約 4 倍——性價比構成威脅，時間敏感的工作不受影響。
- 官方自陳整體表現仍落後 Fable 5 與 GPT-5.6 Sol，社群「超越」說法未獲實測支持。
**還沒解決**
- 開源授權條款、下載規模與訓練成本未見細節。

## 查證快照（2026-08-13）

%% 維運備忘：本節不新增、不回訪。到期日 2027-02-09（建立日 +180 天），屆時整節移除 %%
> 本節是 2026-08-13 那一天查到的數字，**之後沒有再更新**；要看最新排名請去 [[topics/model-task-leaderboard]]。
>
> 當時可引用的四組數字（不同基準測不同能力面向，無單一結論）：
> - Supabase Evals：Build 階段 Opus 5／Kimi K3 均 100%，其他模型經 skills 輔助追平
> - SWE-bench Verified：兩者持平 ~88.6–88.7%，Opus 5 發布後 Claude 升至 97.0%
> - SWE-bench Pro：Claude Opus 4.8 領先 69.2% vs 58.6%
> - Terminal-Bench：Codex 領先 82.7% vs 69.4%

| 日期 | 來源 | 內容 | 量化數字 |
|------|------|------|---------|
| 2026-08-22 | 36Kr | 「Codex 是否開始反擊 Claude Code？」產業競爭態勢觀察，與同日 HN 高分貼文呼應同一主題（另見 [[topics/community-tech-discussions]]，詳見下方細節） | 性質已定論（見下） |
| 2026-07-15 | HackerNoon（跨 2 來源） | 「Claude Code vs Codex vs OpenCode：全端工程師誠實裁決」，三方比較文 | 性質已定論（見下） |
| 2026-07-22 | South China Morning Post（跨 2 來源） | 中國 Qiushi Engine（浙江大學團隊）於 ResearchClawBench 自主研究排行榜奪冠，Claude Code 第三、Open Science Desktop 第二 | 已查證：2026-08-13，[SCMP 原文](https://www.scmp.com/news/china/science/article/3361370/chinese-ai-agent-outperforms-anthropics-claude-code-autonomous-research) |
| 2026-07-25 | SitePoint | 「Codex 5.3 生產環境工作流——何時該選它而非 Claude 做複雜重構」，工作流選型建議文 | 性質已定論（見下） |
| 2026-07-29 | The Information（跨 3 來源） | 儘管 Codex／開源模型討論度上升，Claude Code 採用黏著度仍領先 | 🔎 查無官方 ⟨Q-11⟩ |
| 2026-08-01 | MarkTechPost | Supabase 推出開源評測套件 Evals，以真實 Supabase 任務對 Claude Code、Codex、OpenCode 評分比較 | 已查證（08-13）：Build 階段 Opus 5／Kimi K3 均 100%；Sonnet 5 skills 輔助 78%→100%（詳見下方細節） |
| 2026-08-01 | [quasa.io](https://news.google.com/rss/articles/CBMilwFBVV95cUxQc3VGQXhIUWNkSElXb2swMFRjVlFscUE1ZTNuTXlwNjdTVGlVNmcyN0dMNk05NnJKdjZkeXpZa2dWdHkwYzRIdEh1LUFDelo5UTNPVjdWQm9lQmxRSTV3N0dWUUdsd3Y5Wk5tS1dnSEh3VTVwd3VlY0s5Mnk2VEVBX2EwOWpRbG9BOHQyVjNYWFZGd2tfYXlR?oc=5)（2026-07-31 22:00 UTC） | 「Claude Code vs OpenAI Codex: What Published Coding Tests Actually Show」——整理已公開的程式碼測試結果比較兩者實測表現 | 已查證（08-13）：SWE-bench Verified 持平 ~88.7%；SWE-bench Pro Claude 領先；Terminal-Bench Codex 領先（詳見下方細節）|

**查證快照細節**
- **36Kr（08-22）**：「Codex 是否開始反擊 Claude Code？」產業競爭態勢觀察報導，與同日 Hacker News 高分貼文「Quick impressions: A week of using Codex more than Claude」呼應同一主題（該則個人觀察角度另見 [[topics/community-tech-discussions]]）。
- 36Kr 該篇性質已定論（2026-11-14、12-19 結案）：延伸查證 36Kr 同系列報導確認此篇性質為產業競爭態勢觀察評論，非帶方法論的評測文章，站內未見任何一篇 36Kr 報導提供 Codex vs Claude Code 的量化分數或測試方法；判定此則本質上不存在可查證的「評測方法論」，非官方未公開。
- **HackerNoon 三方比較文的評分數據**（08-10、10-17、11-14 三度查證，2026-12-19 結案）：08-10 查證結論為工程師個人觀點比較文、未見具體評分數據；10-17、11-14 網搜再查仍搜不到該文可驗證的評分。
- **SitePoint 選型建議文的評測方法論或分數**（08-10、10-17、11-14 三度查證，2026-12-19 結案）：08-10 查證結論為工作流選型建議文、未見具體評測方法論或分數；10-17、11-14 網搜再查仍搜不到該文可驗證的數字。
- ⟨Q-11⟩ 🔎 **查無官方**（標 2026-08-10｜查 The Information、留存率｜複 2027-01-16）｜**Claude Code 留存率與活躍用戶數的量化揭露**：08-10 查證結論為留存率、活躍用戶數等量化數字未見報導揭露；10-17、11-14 網搜再查仍未見引述 The Information 的留存數字。
  - 2026-12-19 再查：The Information 原文為付費牆、可見標題無留存數字；36Kr 轉述只有「截至 08-10 近四週 Claude Code 成長 5.2%」與「工程師仍不願切換」的間接說法（二手）。
- **MarkTechPost（08-01）**：Supabase Evals 已查證（2026-08-13）——Build 階段 Opus 5／Kimi K3 均 100%（未輔助）；Sonnet 5 經 skills 輔助由 78%→100%、GPT-5.6 Sol 由 89%→100%（[supabase.com/evals](https://supabase.com/blog/introducing-supabase-evals)）。
- **quasa.io（08-01）**：第三方彙整已查證（2026-08-13）——SWE-bench Verified 兩者持平 ~88.6–88.7%（Opus 5 於 07 月發布後 Claude 升至 97.0%）。
- **quasa.io 其餘兩組**：SWE-bench Pro Claude Opus 4.8 領先 69.2% vs 58.6%；Terminal-Bench Codex 領先 82.7% vs 69.4%（2026-08-13 查證）。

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

#### 2026-12-19
- **xAI（跟進，僅標題可用）**：shattered.io 重申 Grok 4.5 輸入／輸出價格 $2／$6 per Mtok，對照「Claude」稱 $8／$40，對應型號未指明；已更新「競品定價對照」Grok 列來源日期，見 [[#競品定價對照]]（Google News/shattered.io）
- **Perplexity（生態整合，僅標題可用）**：9to5Mac 報導 Perplexity for Mac 新增可一鍵匯入既有 Codex 與 Claude Code 設定；匯入範圍未附，不列入「對手雷達」表（Google News/9to5Mac）

#### 2026-12-18
- **Meta（官方年度回顧，非編碼工具）**：Meta Newsroom 發布 2026 年度回顧，介紹個人 AI agent Muse、新款 AI 眼鏡與擴大 AI 基礎建設等年度重點；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）
- **Perplexity（跟進，比較報導，僅標題可用）**：The New Stack 稱其新 coding agent 在一項主流基準測試贏過 Claude Code 與 Antigravity；測試名稱與分數未附，承接同日 SiliconANGLE 的同款工具發布，不列入「對手雷達」表（Google News/The New Stack）
- **Glean（生態整合，僅標題可用）**：Unite.AI 報導企業搜尋平台 Glean 新增自動模型路由功能，可依任務在 Claude Code 與 Codex 間自動切換；路由判準與涵蓋範圍未見報導，不列入「對手雷達」表（Google News/Unite.AI）
- **Raycast（生態整合，僅標題可用）**：9to5Mac 報導 Raycast Agents 讓 Claude Code 與 Codex 同時出現在一個 Mac app 裡；功能細節與定價未附，不列入「對手雷達」表（Google News/9to5Mac）
- **Google（Gemini Helium，官方一手）**：Google 的 Gemini Helium 模型正式在 GitHub Copilot 開放，主打多步驟工具呼叫的 agentic coding；具體效能與定價未見報導，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（官方一手）**：GitHub Copilot Changelog 公告今日起全面停用多款模型，橫跨 Chat、inline edits、ask／agent 模式與程式碼補全；具體停用清單未見報導，承接 11-16 已記錄之同類停用，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（供應鏈安全，官方一手，非編碼能力異動）**：GitHub Apps 新增信任 GitHub Actions workflows 作為憑證（workload federation，公開預覽），讓受信任的 workflow 取得 app 權杖而不必管理長期憑證；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **OpenAI（分析文，非編碼工具）**：官方部落格說明如何量測 agent 主導 AI 研究時的人類監督程度，追蹤 Codex 設計實驗的決策與研究者能否辨識；非編碼能力或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（分析文，非編碼工具）**：官方部落格說明如何用新回應格式、伺服端編譯器與用戶端 runtime 打造 ChatGPT 的 Intelligent UI；非編碼能力或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（分析文，非編碼工具）**：發布 GPT-Live-1.2，為 ChatGPT 與 API 帶來全雙工視訊，能邊看使用者分享的畫面邊即時回應；非編碼能力或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Microsoft／GitHub（GitHub Copilot Changelog，官方一手，非對手雷達等級變化）**：用量指標 API 新增可見每位使用者的 Copilot app 版本號；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（GitHub Copilot Changelog，官方一手，非對手雷達等級變化）**：修正 VS Code 中 Copilot agent 用量重複計算的 bug，開發者實際用量未變、只是算法修正；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（GitHub MCP 伺服器，官方一手，非對手雷達等級變化）**：新增 `list_code_quality_findings` 工具，讓 AI agent 可直接列出並處理 GitHub Code Quality 發現，不必先手動查編號；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **OpenAI（分析文，非編碼工具）**：官方發布 2026 年全球選舉後報告，檢視 ChatGPT 協助選民獲取可靠資訊的成效，並說明防杜 AI 濫用與保護選舉系統的努力；非編碼能力或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Perplexity（分析文／⚪，新進入者）**：SiliconANGLE 報導 Perplexity 推出自家 vibe coding 工具，視為直接對打 Claude Code 與 Cursor 的競品；報導僅標題層級，功能範圍與定價未附，列入「未列入上表」清單（Google News/SiliconANGLE）

#### 2026-12-17
- **Microsoft／GitHub（官方一手）**：GitHub Copilot Changelog 公告 Xcode 27.3 內建程式碼助理正式 GA 支援 Copilot，不必再裝 beta 版 Xcode；已更新「對手雷達」Microsoft／GitHub 列，見 [[#對手雷達]]（Blog/GitHub Copilot Changelog）
- **OpenAI（客戶案例，廠商自宣）**：官方案例介紹抹茶品牌 PerfectTed 如何用 ChatGPT、Codex 與 OpenAI API 自動化工作流程、放大創意產出；方法論與可複製性未見獨立驗證，不列入「對手雷達」表（Blog/OpenAI News）
- **Microsoft／GitHub（生態政策，非編碼能力異動）**：GitHub CLI 2.108 起 `gh auth login` OAuth device flow 預設改發短效權杖；供應鏈安全政策調整，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（企業治理，非編碼能力異動）**：GitHub Enterprise Cloud 企業團隊成員上限由 5,000 提高至 1.5 萬，免分拆團隊即可管理與指派席位；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Google DeepMind（消費端產品，非編碼工具）**：發布即時語音／視訊對話模型 Gemini Live 1 與 Gemini Live Duplex 1，主打跨 70 多種語言、2,000 多種聲音的大規模語音 agent；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Google DeepMind Blog）
- **Google DeepMind（資安模型，非編碼工具）**：發布前沿資安防禦模型 Gemini Titanium，透過新設 Fairwind Beacon 層向已核准夥伴開放；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Google DeepMind Blog）
- **Meta（分析文，非編碼工具）**：公布對 Instagram、Facebook 青少年與家長的最嚴格保護標準，並呼籲同業跟進；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）
- **Meta（分析文，非編碼工具）**：推出 Muse Image 2、Muse Video 2 新創作功能；消費端影像生成產品，與編碼工具 Muse Code 無直接關聯，不列入「對手雷達」表（Blog/Meta Newsroom）

#### 2026-12-16
- **Microsoft／GitHub（GitHub Copilot Changelog，官方一手，非對手雷達等級變化）**：新增可排程、每週自動對預設分支跑一次全倉庫 AI 掃描的功能，免每次手動啟動；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（官方一手，安全功能，非對手雷達等級變化）**：secret scanning 新增 Datadog v2 application keys 與 Siemens code tokens 偵測器（GA）；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（官方一手，安全功能，非對手雷達等級變化）**：on-demand secret scanning 擴及 VS Code Chat 的 Copilot harness session，此前僅 CLI／App／SDK 整合支援；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Meta（消費端產品，非編碼工具）**：個人 AI 助理 Muse 正式在印度上線，協助購物、規劃等日常任務；不列入「對手雷達」表（Blog/Meta Newsroom ×2）
- **Meta（信任與安全，非編碼工具）**：公布打擊緬甸詐騙中心網路連線基礎設施的行動；不涉 AI 產品競爭，不列入「對手雷達」表（Blog/Meta Newsroom）
- **OpenAI（客戶案例，廠商自宣）**：官方案例研究稱 Deutsche Telekom 用 OpenAI 模型與 Codex 把即時 AI 翻譯嵌進電話通話；具體導入規模與費用未見報導，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（資安研究，官方一手，非編碼能力異動）**：用 GPT-6 Cyber 與動態 weird machine programming 評估一項 NGINX HTTP/2 漏洞，稱部分漏洞可能比先前認為的更可靠可被利用；不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（政策論述／分析文，官方一手）**：部落格文章〈The judgement bubble〉探討即便有超級智能 AI，人類判斷仍有其存在空間；非競品能力或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Google DeepMind（產品發布，非編碼工具）**：發布新音樂生成模型 Lyria 4，定位為工作室共同創作者；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Google DeepMind Blog）
- **Google DeepMind（客戶案例，廠商自宣，非編碼工具）**：官方部落格描述科學家透過 Google Antigravity 平台用 Gemini 模型加速研究的案例；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Google DeepMind Blog）
- **Microsoft／GitHub（跟進，非新事實）**：IT Brief Australia 重申 GitHub 稱 Copilot Fusion Max 成本上勝過競品，對照對象與測試方法未附，與既有 10-29／11-14 Fusion 成本宣稱同一線，未見新數字，不列入「對手雷達」表（Topic Watch／competitor-landscape）

#### 2026-12-14
- **npm（生態政策，非 GitHub 自家產品）**：npm 預計 2027-02-28 終止允許繞過雙重驗證的直接發布權杖，屆時自動撤銷這類權杖，影響整個 npm 套件發布生態的安全性；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（GitHub Copilot Changelog，官方一手，非編碼能力異動）**：package firewall 現將 Python／PyPI 套件也納入企業政策比對範圍，此前僅涵蓋 npm；屬供應鏈安全功能擴充，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **OpenAI（Skydive，官方一手）**：推出可即時操作 Mac 的 agent「Skydive」，以打字或語音指令引導其代操；是否構成與 Claude 電腦操作能力的直接競爭待觀察，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（廠商自宣，非編碼工具）**：與 NORAD 合作推出耶誕節主題活動「NORAD Tracks Santa」，含換裝精靈、設計玩具等互動功能；消費端行銷活動，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（政策論述，官方一手，非編碼能力異動）**：發布部落格說明打算如何讓 AI 研究維持人類主導、為何不走向完全遞迴自我改進；安全政策論述，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-12-13
- **Microsoft／GitHub（GitHub Copilot Changelog，官方一手）**：CLI／SDK 公開預覽「決策模型」，agent 用一次分類／路由呼叫取代完整對話，Claude Code 尚無對應機制，已更新「對手雷達」列，見 [[#對手雷達]]（Blog/GitHub Copilot Changelog）
- **OpenAI（Sol，explainx.ai 基準測試，單一來源）**：explainx.ai 稱「Superpowers」plugin 測試顯示 Sol 執行成本 $2.19、對照方案 $0.75，比較對象與測試方法均未載（Sol 疑為既有追蹤的 GPT-6.1 Sol，未經確認），不列入「對手雷達」表（Topic Watch）

#### 2026-12-12
- **OpenAI（GPT-6.3 Astra 發布，官方一手）**：新旗艦官方稱 Terminal-Bench 4.1 贏過 Fable 5.2、Neon，成本僅十分之一，同步 GA 上線 Copilot，已更新「對手雷達」OpenAI 列，見 [[#對手雷達]]（Blog/OpenAI News；Blog/GitHub Copilot Changelog；Blog/Simon Willison）
- **OpenAI（OrcaRouter，單一來源，僅標題可用）**：整理 GPT-6.3 Astra 與 Opus 5.5 定價對照，原文僅標題可讀，金額未附，見「競品定價對照」細節（Google News/OrcaRouter）
- **Microsoft／GitHub（官方一手，非對手雷達等級變化）**：修正 Copilot code review 誤計入 cloud agent 用量的 bug，改為每次審查只計一次，用量報告的雲端 agent 數字可能因此下降（Blog/GitHub Copilot Changelog）

#### 2026-12-11
- **OpenAI（官方案例研究，官方一手）**：Mozilla 用 GPT-6 Cyber 在約三週測試中找到 146 個 Firefox 漏洞，工程師仍需複核與修復；Claude 目前無對應公開資安挖漏案例展示，已更新「對手雷達」OpenAI 列，見 [[#對手雷達]]（Blog/OpenAI News）
- **Google DeepMind（分析文，非編碼工具）**：官方部落格發布 CANOS-PST、CANOS-Switch 兩款電網壅塞緩解 ML 模型；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Google DeepMind Blog）
- **Proton（跟進，非新事實）**：BigGo Finance 跟進報導 12-10 已記錄之開源編碼代理 Lumo Code 發布，未見新增功能或定價細節，不重複列入「未列入上表」清單（Google News/BigGo Finance）

#### 2026-12-10
- **Microsoft／GitHub（GitHub Copilot Changelog，官方一手）**：CLI、VS Code 與 Copilot SDK 開放選用「程式化工具呼叫」公開預覽，工具呼叫可寫成程式邏輯串接，已更新「對手雷達」Microsoft／GitHub 列，見 [[#對手雷達]]（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（工作流功能，非編碼能力異動）**：GitHub 推出 issue artifacts 正式版（GA），可將 agent 產出的計畫、研究、連結直接附加在 issue 上；同日 issue 狀態與 repository 看板公開預覽功能亦有改進；均非編碼能力或定價異動，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（GitHub Copilot Changelog，官方一手）**：圖片生成功能轉為正式版（GA），可在 chat 直接描述需求、取得檔案放進專案，是 Claude 目前還沒有的內建能力，見 [[#對手雷達]]（Blog/GitHub Copilot Changelog）
- **Proton（分析文／⚪，新進入者）**：The New Stack 報導 Proton 推出開源編碼代理 Lumo Code，主打「隱私優先」，定位挑戰 Claude Code；報導僅標題層級，具體功能與隱私設計細節未見報導，列入「對手雷達」表下「未列入上表」清單（Google News/The New Stack）

#### 2026-12-09
- **OpenAI（分析文，非編碼工具）**：官方部落格說明如何用 Codex 協調漏洞應變、在修補上線前先評估風險與測試防禦；Claude Code 側是否有對應公開做法尚待比較，不列入「對手雷達」表（Blog/OpenAI News）
- **中國低價模型（分析文，無具名對手）**：WSJ 報導 OpenAI 與 Anthropic 面臨使用者大規模轉向便宜中國模型的壓力，具體數據與時間線未載，無具名產品可入表（Google News/WSJ）
- **Amazon（Ergo 1.0，定價／能力，單一來源）**：第三方開源基準 Code Review Bench（Kodus）把 Ergo 1.0 與 Claude Opus 5.5／Sonnet 5 跑同套程式碼審查任務對照，稱每 token 成本較低，完整準確度對照未附；更新「未列入上表」清單，HN 32 分（Hacker News）

#### 2026-12-08
- **Microsoft／GitHub（跟進，非新事實）**：MLQ.ai 報導 GitHub 推出 Copilot Fusion、宣稱基準測試拿下頂尖成績，與既有 10-28/29 Fusion GA 記錄同一事件，未見新增分數或細節，不列入「對手雷達」表（MLQ.ai）
- **OpenAI（客戶案例，廠商自宣）**：避險基金 Millennium 依多年期協議擴大採用 ChatGPT 與 Codex，OpenAI 工程師持續與該機構團隊合作；不列入「對手雷達」表（Blog/OpenAI News）
- **Meta（分析文，非編碼工具）**：WhatsApp 推出詐騙警示功能，並與印度證券交易委員會（SEBI）加強合作提升投資詐騙防範意識；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）
- **Meta（分析文，非編碼工具）**：推出新家長提醒與教育宣導，持續打擊「性勒索」（sextortion）詐騙，延續近期大規模下架可疑帳號與執法合作行動；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）
- **Meta（分析文，非編碼工具）**：Instagram 原創節目 Close Friends Only 推出首位國際嘉賓（印度演員 Aneet Padda、Ahaan Panday）新集；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）

#### 2026-12-07
- **Meta（分析文，非編碼工具）**：發布澳洲社群媒體禁令一週年合規進度報告，列出帳號下架數據與今年新增防護措施；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）
- **Alibaba（分析文，單一來源）**：TIKR.com 稱 Qwen4 在會計類任務打平 Claude Sonnet 5.5、成本僅其 1/167，標題帶「對 Anthropic 是壞消息」評論框架，測試方法與樣本未附，不列入「對手雷達」表（Google News/TIKR.com）
- **Google（分析文，非新增事實）**：The Information 稱 Google 新一代模型正帶動其重返 Anthropic／OpenAI 對手格局，未附新增能力或定價數字，既有事實已見「對手雷達」Google 列（Google News/The Information）

#### 2026-12-06
- **OpenAI（聯合聲明，廠商自宣）**：與 Anthropic 聯合發布聲明，稱測試各自未發表模型時各自發現網路加密機制背後數學原理的弱點，已通報美國政府並協調揭露時程，不影響 NIST 後量子標準；不列入「對手雷達」表（Anthropic Blog／The Decoder）

#### 2026-12-04
- **OpenAI（政府採購優惠，廠商自宣）**：官方公告加州州與地方政府機構可取得 ChatGPT Enterprise 免月費平台費＋用量 5 折；不列入「對手雷達」表（Blog/OpenAI News）
- **Microsoft／GitHub（資安工具改版，非編碼能力異動）**：CodeQL 2.27.5／2.27.6 提升靜態分析精度並更新內建 JDK；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Meta（分析文，非編碼工具）**：加強偵測機制並與執法機關合作打擊金融性勒索（sextortion）詐騙；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）
- **Meta（分析文，非編碼工具）**：WhatsApp 在歐洲開放第三方應用程式群組訊息互通，回應歐盟數位市場法；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）

#### 2026-12-02
- **OpenAI（經濟研究，廠商自宣）**：OpenAI Economic Research 發布研究，分析企業使用前沿推理模型的成長趨勢與職能／能力差異；不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（客戶案例，廠商自宣）**：官方案例稱 Leave a Nest CIO George Yoshida 用其 ChatGPT「dot」抓出過時投影片、並協助處理 Slack 上的 IT 需求；方法論與可複製性未見獨立驗證，不列入「對手雷達」表（Blog/OpenAI News）
- **Microsoft／GitHub（帳務 API 異動，非編碼能力異動）**：GitHub Copilot Changelog 同日公告三項帳務 API 調整——逐模型 token 拆解、user_id 欄位、帳務報表 2027-01-01 起僅留近 24 個月；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Meta（分析文，非編碼工具）**：Facebook Dating 深化與 Instagram 整合，用 IG 個人資料與興趣協助建立交友檔案；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）

#### 2026-12-01
- **Amazon（分析文，無具體定價數字）**：Amazon 推出新模型，主打比 Anthropic 與 OpenAI 更低價；未見具體價格或 benchmark 數字，列入「對手雷達」表下「未列入上表」⚪ 級（Google News/The Telegraph）
- **Microsoft／GitHub（治理政策，非編碼能力異動）**：GitHub Copilot Changelog 公告明年 1 月起關閉「指定組織可用哪些模型」規則預覽，企業需改用別的方式治理員工可用模型；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（平台政策，非編碼能力異動）**：GitHub 公告 2027-01-05 起對企業與組織關鍵功能引入平台限制，以維護平台穩定性與效能；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Google DeepMind（分析文，非編碼工具）**：官方發表 Google Antigravity 新增科學文獻精確資料彙整與引文驗證功能，供研究者使用；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Google DeepMind Blog）
- **OpenAI（分析文，非編碼能力異動）**：OpenAI 與 AWS 在 re:Invent 宣布擴大合作，協助企業強化資安防護並把 AI 帶進生產環境；廠商自宣，不列入「對手雷達」表（Blog/OpenAI News）

### 2026-11

#### 2026-11-30
- **Microsoft／GitHub（Claude 模型下架）**：Copilot 11-30 起在所有體驗下架 Claude Opus 4.8（fast），選它的人須改選別的模型；第一方 API 同日移除，見 [[entities/pricing#乘數：會互相疊乘]]；不列入雷達表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（JetBrains 外掛，僅標題可用）**：Copilot for JetBrains 新增自動化、更多模型選項與擴大的變更審查；是否含 Claude 模型、具體功能細節未載，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **OpenAI（安全標準提案，非編碼能力異動）**：OpenAI 提出 AI 安全共通標準的起點，主張人類須保有控制權；內容細節未載，政策面見 [[topics/anthropic-government-policy]]，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（客戶案例，廠商自宣）**：官方案例稱 Smart Biz iT 的創辦人以 dots 協調任務與跟進、發現問題，同時開發 SecuriNav；方法論與可複製性未見獨立驗證，不列入「對手雷達」表（Blog/OpenAI News）
- **Meta（分析文，非編碼工具）**：Meta Newsroom 記述 Shah Rukh Khan 於孟買 House of Instagram 2026 的活動內容與新曲發布；與編碼能力或定價無關，不列入「對手雷達」表（Blog/Meta Newsroom）
- **OpenAI（客戶案例，廠商自宣）**：官方案例稱 Netomi 以 Agentic Digital Experience Studio 塑造品牌的數位世界體驗，陪同每位顧客探索；方法論與可複製性未見獨立驗證，不列入「對手雷達」表（Blog/OpenAI News）
- **Google（第三方用量數據，僅標題可用）**：OpenRouter 稱前一日平台上花在 Google 模型的金額超過 Anthropic，討論串猜測個人開發者多把 Anthropic 用量留在訂閱；Yahoo Finance 同日轉述；不列入雷達表（Hacker News；Google News/Yahoo Finance）

#### 2026-11-27
- **Meta（分析文，非編碼工具）**：Instagram for TV 將登陸印度，主打與朋友一起觀看創作者 Reels 的社交看劇功能；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）

#### 2026-11-26
- **OpenAI（Codex，比價分析文，僅標題可用）**：shattered.io 稱 Claude Code 每百萬 token 約 $8／$40（輸入／輸出），Codex 約 $2／$10，價差達 4 倍；方法論未附，見 [[#硬答案]]（shattered.io）

#### 2026-11-25
- **Microsoft／GitHub（計費政策，非編碼能力異動）**：GitHub Copilot Changelog 公告，12-30 起未自行選擇計費方式的 Copilot code review 用量將預設算到組織帳上；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）

#### 2026-11-24
- **Microsoft／GitHub（分析文，非編碼能力異動）**：Visual Studio Magazine 報導 VS Code 正在補強電腦操作（computer use）相關能力以追上 Claude 等既有工具；具體功能與時程未見報導，不列入「對手雷達」表（Google News/Visual Studio Magazine）
- **Meta（分析文，非編碼工具）**：個人 AI 代理 Muse 正式於英國上線，可處理行事曆、退款、採購等任務型工作；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）
- **OpenAI（客戶案例，廠商自宣）**：官方案例稱外送平台 iFood 以 Remote Agents Platform 將工程任務轉為 API 呼叫、覆蓋 15,000 個程式庫，平均每次執行成本約 $0.04；方法論與可複製性未見獨立驗證，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-11-23
- **Meta（分析文，非編碼工具）**：官方擴大學術合作，開放 Muse Glimmer、SAM3、DINOv3、Brain2Qwertyv2 供研究者投入醫學研究；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）
- **Google DeepMind（分析文，非編碼工具）**：官方發表以 agent 團隊與形式驗證尋找更快量子演算法的研究，應用於核融合、化學與酶學建模；非編碼能力或定價異動，不列入「對手雷達」表（Blog/Google DeepMind Blog）
- **OpenAI（分析文，非編碼工具）**：官方發表法務團隊導入 AI 的連結智能案例，探討如何串連商業情境、建立可重複使用的工作流；屬廠商自宣客戶案例，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（分析文，非編碼工具）**：官方客戶案例稱 Richpanel 以 GPT-6 Astra、GPT-6.1 Sol、GPT-6 Luna 讓客服自動化比例於 30 天內達 50%；屬廠商自宣客戶案例，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-11-22
- **OpenAI（分析文，非編碼工具）**：官方部落格文章〈Perplexity and Intelligence〉探討以 perplexity 指標衡量模型進展、能否成為業界共通評測基準；非產品或定價異動，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-11-20
- **未具名競爭對手**：TechCrunch 報導一家 Anthropic 競爭對手主張多數企業其實不需要用最貴的旗艦模型即可滿足需求；標題未點名該對手，具體論據與數字未見報導，僅標題可用（Google News/TechCrunch）

#### 2026-11-19
- **OpenAI**：BigGo Finance 稱 GPT-6.2 Astra 速度與 API 成本勝過 Claude Fable 5.2，但 12 項任務中輸 7 項，見 [[#硬答案]]（BigGo Finance）

#### 2026-11-18
- **Google DeepMind**：正式發布 **Gemini 4 Neon**，同日全面上線 GitHub Copilot；詳見「對手雷達」Google 列與「雷達細節」更新（Blog/Google DeepMind Blog；Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（生態擴張，非編碼能力異動）**：Copilot 新增 Supabase、Box、Calendly 等 8 個 GitHub 驗證 MCP connector 公開測試，累計已可連結逾 25 個服務；屬連接器生態擴張，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：Microsoft 稱自研編碼模型 MAI Code 2 效能比得上 Claude Opus 5.5、成本僅其 5%；ZDNET／GeekWire／Kingy AI 同期報導，Fello AI 另整理定價與 benchmark；官方牌價與第三方跑分均未見（Google News/ZDNET；GeekWire；Kingy AI）
- **OpenAI**：Simon Willison 確認 GPT-6.2 Astra input 價 $8/Mtok（前代八折）；同日 GPT-6.2 Astra／Sol 全面上線 GitHub Copilot，主打 agentic coding 與程式碼審查優於前代（Blog/Simon Willison；Blog/GitHub Copilot Changelog）
- **OpenAI（分析文，非編碼能力異動）**：官方說明 Codex sandbox 如何在 macOS／Linux／Windows 執行指令，並由使用者控制檔案系統與網路存取限制；屬既有功能說明文件，非新能力或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（分析文，非編碼工具）**：官方部落格發表觀點文章，探討更強 AI 如何重塑社會治理；非產品或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（分析文，非編碼工具）**：官方部落格稱以 GPT-6 Astra 最佳化 Jalapeño 晶片電路與 RISC-V 核心設計；晶片設計研究展示，非編碼能力或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Google DeepMind（分析文，非編碼工具）**：Genie 4 互動世界生成工具正式對 Google AI Ultra 訂閱者開放；非 AI 編碼工具競品，不列入「對手雷達」表（Blog/Google DeepMind Blog）
- **Meta（分析文，非編碼工具）**：公布暫緩後的 commercial terms of service 修訂方式，聚焦網路爬蟲政策；非 AI 編碼工具競品，不列入「對手雷達」表（Blog/Meta Newsroom）
- **Meta（分析文，非編碼工具）**：加拿大零售商 Loblaw 成為 Muse 首個加拿大零售連結夥伴；消費者助理產品的通路擴張，與編碼工具 Muse Code 無直接關聯，不列入「對手雷達」表（Blog/Meta Newsroom）
- **分析文（非編碼能力異動）**：FT 稱 Jensen Huang 政治失勢連帶衝擊「開放」模型陣營，對 Anthropic 與 OpenAI 相對有利；屬競爭格局評論，非具名產品動態，不列入「對手雷達」表（Hacker News／FT）

#### 2026-11-17
- **Microsoft／GitHub**：Copilot Fusion 擴大可用模型、擴及更多 Copilot 平台，並公布兩個 Terminal-Bench 排行榜成績，跨模型路由選型的人多兩筆可查證分數（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（分析文，非編碼能力異動）**：Copilot app 新增 Azure DevOps 儲存庫、GitHub Enterprise Server 實例與瀏覽器內支援；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（分析文，非編碼能力異動）**：Copilot code review 新增依 PR 大小自動調整審查力度（adaptive effort）與秘密偵測；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft（獨立於 GitHub Copilot，僅標題可用）**：Reuters／Axios 報導 Microsoft 推出一批更便宜、更專精的 AI 模型，瞄準編碼與資安應用，標題稱挑戰 Anthropic 與 OpenAI；具體模型規格與定價未附，不列入「對手雷達」表（Google News/Reuters；Google News/Axios）
- **OpenAI**：發布 GPT-6.2 Astra／Sol，稱 ChatGPT Work、Codex、API 全面降成本並提升程式能力與 computer use（Blog/OpenAI News）
- **OpenAI（Codex，比價分析文，僅標題可用）**：NeoTeo 以專文比較 Codex 與 Claude Code 的訂閱方案用量限制，未附比較表或具體數字（Google News/NeoTeo）
- **Alibaba（Qwen，僅標題可用）**：Yahoo Finance 稱阿里巴巴新一代 Qwen 模型對 Anthropic 構成挑戰，未附效能或定價數字；對手雷達既有 Alibaba（Qwen3.8）列維持不動（Google News/Yahoo Finance）

#### 2026-11-16
- **Microsoft／GitHub**：正式停用 Chat、inline edits、ask／agent 模式與 code completions 多數體驗的一批舊模型；11-13 公告原訂 12-14 生效，提前至今執行，完整停用清單未見報導（Blog/GitHub Copilot Changelog）
- **OpenAI**：擴大 ChatGPT for Academic Researchers 方案，免費開放前沿模型給全球 20 萬名研究者；申請資格與涵蓋範圍未見細節（Blog/OpenAI News）
- **非編碼競品**：OpenAI 公布兒少性剝削防治新工具與合作夥伴、發表 1,800 名科學家使用 ChatGPT 的研究報告；Meta 公布新加坡中小企業 AI 需求調查，皆非 AI 編碼工具競品，不列入「對手雷達」表（Blog/OpenAI News；Blog/Meta Newsroom）

#### 2026-11-13
- **Microsoft／GitHub**：Copilot app 新增 GitHub Enterprise Server（GHES）帳號整合，可在 app 內直接操作 GHES 的 repo／issue／PR；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（Google Gemini 4 Hydrogen）**：Gemini 4 Hydrogen 於 Copilot 全面開放，主打快速 agentic coding 與多步驟工作流；模型發布本身見 11-12（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：官方公告將於 12-14 跨 Copilot Chat／inline edits／agent 模式／code completions 棄用部分模型，具體模型名稱未見完整列表（Blog/GitHub Copilot Changelog）
- **OpenAI**：推出 ChatGPT Wallet，讓 agent 在 ChatGPT Work、Codex 與 dots 中經使用者核准、用既有卡片保護完成購買；OpenAI 列見「對手雷達」（Blog/OpenAI News）
- **OpenAI（透過客戶案例，Amplitude／Wave）**：官方部落格報導 Amplitude 以 OpenAI 模型打造主動式產品 agent「Wave」，1–2 天內交付產品改版；屬廠商自宣客戶案例，具體規模與效益數字未見，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-11-12
- **Google（Gemini）**：Gemini 4 Hydrogen 發布，定位為日常 coding 與 agentic 工作流的快速款，AA 智慧指數 51 高於 Argon 的 50；詳見「雷達細節」Google 節（Blog/Google DeepMind Blog）
- **OpenAI（Codex）**：Holiday Extras 客戶案例稱以 Codex 把客戶專長轉成更好的 app、提高訂位轉換率；官方客戶故事，無量化數字（Blog/OpenAI News）
- **Google（Gemini Decisions API，Simon Willison 11-11）**：稱 Google 加入決策模型 API 類別，支援三類問題，每百萬計價與 GPT-6 Luna 決策模型相同；非 AI 編碼工具，不列入「對手雷達」表（Blog/Simon Willison）
- **非編碼競品**：Meta 與水泥、鋼鐵、貨運、再生塑膠簽長期採購承諾（資料中心供應鏈）、OpenAI 投入 $200 萬美元兒少安全研究，皆非 AI 編碼工具競品，不列入「對手雷達」表

#### 2026-11-11
- **OpenCode（比價分析文，僅標題可用）**：shattered.io 比較 OpenCode Go $10 與 Claude Pro $20（Google News/shattered.io）
- **OpenAI（ChatGPT Plus 促銷）**：官方稱已有逾 2 萬名退伍軍人與轉職軍人領取一年免費 ChatGPT Plus；屬廠商自宣，不影響 Claude 方案選擇（Blog/OpenAI News）
- **GitHub Copilot**：GitHub App 可呼叫企業層 Copilot 席位管理 API，管理員工具更新，與 Claude 無直接對照（11-10 changelog，Blog/GitHub Copilot Changelog）
- **非編碼競品**：Google DeepMind 的 AlphaGenome 2（DNA 序列模型）與 OpenAI 的 Gilbert + Tobin 律所客戶案例，皆非 AI 編碼工具競品，不列入「對手雷達」表

#### 2026-11-10
- **Google（Gemini）**：Simon Willison 稱 Gemini 4 Carbon 上線價 $2／$10 per Mtok、12-01 起翻倍為 $4／$20，與 Sonnet 級、Opus 5.5 牌價各對應一階；單一來源，詳見「競品定價細節」（Blog/Simon Willison）
- **Microsoft／GitHub**：Gemini 4 Carbon 於 Copilot 正式提供，主打複雜 coding、agentic 與推理並強調安全程式碼生成；Copilot 用戶多了可與 Claude 並列的模型選項（Blog/GitHub Copilot Changelog）
- **比價分析文（僅標題可用）**：Tom's Guide 比較 OpenAI Codex 與 Claude Code 的使用上限，標題稱兩邊 $20 方案各有但書；Fello AI 比較 ChatGPT Pro 與 Claude Max／Ultra 的 $100／$200 方案（Google News/Tom's Guide；Google News/Fello AI）
- **Google（Gemini）**：Gemini 4 Carbon 正式對開發者與企業開放；VentureBeat 稱 API 價低於 Claude Fable 5.2 與 Opus 5.5，詳見「對手雷達」Google 列（Blog/Google DeepMind Blog；Google News/VentureBeat）
- **Meta**：Muse Ember 發布，Simon Willison 稱其為 Meta 對標 Claude Haiku／GPT Luna 的最小、最省模型；規格與定價未載（Blog/Simon Willison）
- **Microsoft／GitHub**：Claude Fable 5.2 在 Copilot 正式提供，官方稱適用跨大型程式庫的多步驟編碼（11-09，Blog/GitHub Copilot Changelog）；C++ language server 自動設定 MSBuild 建置，非編碼模型異動（11-10，同來源）
- **自架 vs 雲端（分析文）**：HackerNoon 比較本機與雲端 coding agent 的基準、硬體成本與效能，僅標題可用（Topic Watch）
- **Google DeepMind／OpenAI（非編碼工具）**：AlphaProof Code（形式驗證 Signal 密碼協定）、Gemini Robotics 2.5，以及 OpenAI 的看護者／教育／自由工作者研究，皆非 AI 編碼工具競品，不列入「對手雷達」表

#### 2026-11-07
- **Microsoft／GitHub（分析文，非編碼能力異動）**：Copilot code review 設定新增 REST／GraphQL API 管理，企業可從組織層級統一下放政策到各 repo；review overview 留言呈現同步更新；非編碼能力或定價異動，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（分析文，非編碼能力異動）**：Copilot 用量儀表板的 Agent 採用率圖表新增 Chat 與 VS Code Agents 視窗，企業可橫向比較九種 Copilot 使用情境的採用狀況；屬用量分析功能，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（週報彙整，非新事實）**：官方週報彙整本週更新，含已記錄之 JetBrains Air（11-03）、Xcode 公開預覽（11-05），另提 Agent Merge 等 PR 管理功能；不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Meta（分析文，非編碼工具）**：Meta Newsroom 介紹 Muse App 新增「spaces」個人化功能，可依描述建立客製互動體驗（如假期禮物追蹤、每日文字遊戲）；消費者個人化功能非 AI 編碼工具競品，不列入「對手雷達」表（Blog/Meta Newsroom）

#### 2026-11-06
- **Microsoft／GitHub（分析文，非編碼能力異動）**：Copilot 用量指標 API 新增 code review 回饋細節與「已處理率」欄位，企業可追蹤 code review 建議被接受的比例；非編碼能力或定價異動，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub（分析文，非編碼能力異動）**：Copilot 用量指標 API 新增旗標，標示缺少用戶端 telemetry 或 IDE／擴充套件版本低於最低需求的使用者；非編碼能力或定價異動，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **OpenAI（透過客戶案例，Codex，非編碼能力異動）**：官方部落格報導 Cult.fit 用 Codex 跨部門建置內部工具、加快流程；屬廠商客戶案例自宣，具體規模與效益數字未見，不列入「對手雷達」表（Blog/OpenAI News）
- **Meta（分析文，非編碼工具）**：官方部落格宣布個人 AI agent「Muse」新增語音對話功能，於 App／網頁／Mac 開放；消費者助理產品非 AI 編碼工具競品，不列入「對手雷達」表（Blog/Meta Newsroom）
- **OpenAI（透過客戶案例，非編碼工具）**：官方部落格報導澳洲多所大學擴大 ChatGPT 使用、把 AI 帶入教學；教育場域採用案例非編碼工具或定價異動，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-11-05
- **Microsoft／GitHub**：Copilot 正式整合進 Xcode 內建程式碼助理，公開預覽階段；對比之下 Claude Code 無官方 Xcode 原生整合，Microsoft／GitHub 列見「對手雷達」與「雷達細節」（Blog/GitHub Copilot Changelog）

#### 2026-11-04
- **OpenAI（分析文，非編碼能力異動）**：官方宣布收購 Pierre Computer Company，稱將擴充 Codex 在建置、理解與審查程式碼方面的工具，具體功能與上線時間未見報導，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（分析文，非編碼工具）**：GPT-5.6 Cyber（Daybreak Red）經 Amazon Bedrock 在 AWS GovCloud（US-East）上線，供經授權客戶執行網路安全工作，非編碼能力或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Microsoft／GitHub（分析文，非編碼能力異動）**：Copilot 用量 API 新增可分辨 BYOK（自帶金鑰）與 Copilot 代管模型的用量統計，企業用量報表可拆分兩種來源，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）

#### 2026-11-03
- **Microsoft／GitHub**：Copilot 新增 JetBrains Air 原生整合，支援委派程式任務、引導執行與審查結果；衝擊力不如「對手雷達」現列 10-28/29 Fusion GA，暫不列入該表（Blog/GitHub Copilot Changelog）
- **Google（分析文，非編碼領域）**：DeepMind 部落格介紹 Google Antigravity 與 Cheminformatics Skills 加速藥物探索工作流、搜尋化合物並提出新巨環分子；非編碼領域、未直接對比 Claude，屬廠商自宣，不列入「對手雷達」表（Blog/Google DeepMind Blog）
- **OpenAI（分析文，非編碼工具）**：官方部落格宣布籌備下一輪內部安全衝刺，與 Cathedral Systems 合作測試並強化防禦；非編碼工具或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（分析文，非編碼工具）**：官方部落格宣布提高資安漏洞懸賞金額，新增報告品質、忠誠度與優先專案加成；非編碼工具或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（案例，透過 ChatGPT Enterprise／Codex，非編碼能力異動）**：官方部落格報導 Heimstaden 用 ChatGPT Enterprise 與 Codex 轉型房地產管理、降低成本；屬廠商客戶案例自宣，非編碼能力或定價對比，不列入「對手雷達」表（Blog/OpenAI News）
- **Cogent Security**：🔎 **查無官方**（標 2026-11-03｜查 Cogent Security、VR-1.1｜複 2027-01-16）｜**VR-1.1 聲稱漏洞修補測試勝 Claude Code 與 Codex**：媒體稱（Unite.AI、RuntimeWire，11-21 搜尋摘要
  - 公司原頁未讀）在 LiveCVEBench 190 題中 VR-1.1 修復 57.9%、Claude Code（Opus 5.5）與 Codex 各 45.3%，為 Cogent 自家執行，推論預算三方不同，且對手訓練截止日晚於部分 CVE 公布日、可能見過修補
  - 尚無獨立重現
  - 2026-12-05 複查：搜尋摘要補到 SiliconANGLE 11-03 獨家報導（[原文](https://siliconangle.com/2026/11/03/exclusive-cogent-securitys-vr-1-1-model-outscores-claude-code-and-codex-on-vulnerability-repair/)）；對手為 Claude Code（Opus 5.5）與 Codex（GPT-5.6-Cyber）
    - Cogent 稱三方輸入設定相同、每題三次、封鎖外網、評分測試隱藏，需漏洞與功能檢查皆過才算；公司原頁與方法論全文仍未讀，數字為自家執行、無獨立重現（媒體稱，不升格官方）
  %% 新進入者，是否開「對手雷達」新列待主編裁示：表已滿 12 列、無 ⚪ 可汰，記者不自行汰除 🟡 %%

#### 2026-11-02
- **DeepSeek**：Techzine Global 稱 11-01 發布的「超級 agent」為開源版 Claude Code 替代品，權重開放範圍與發布規模未見細節；DeepSeek 列見「對手雷達」與「雷達細節」（Google News/Techzine Global）
- **OpenAI（分析文，非編碼工具）**：官方部落格宣布 Grid Protectors Program，與電力公司合作協助未來運算園區支援電網穩定並保護消費者電價；非編碼工具或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（分析文，非編碼工具）**：推出 LifeVal 基準，衡量 AI 協助托育、理財、政府文書等日常任務的表現；非編碼工具競品異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Qodo（透過 Codex 整合，⚪）**：官方部落格報導 Qodo 把公司知識與程式規範帶入 Codex 的 AI code review，協助開發者在 PR 前抓到 P0 問題；屬第三方整合生態擴張，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-11-01
- **DeepSeek**：發布自主程式開發「超級 agent」，4 家媒體同日定位為直接挑戰 Claude Code，恰在 IPO 前數週推出；DeepSeek 列見「對手雷達」（Google News/Bloomberg.com）

### 2026-10

#### 2026-10-30
- **OpenAI（分析文，透過觀察）**：Simon Willison 觀察 OpenAI 已跟進推出與 Anthropic Max／Team 訂閱相同額度的 API credits 福利（$100／$200／$500，隨 ChatGPT 方案層級對應）；具體到期日與適用方案細節未見，不列入「對手雷達」表（Blog/Simon Willison）
- **Mistral（分析文，僅標題可用）**：ZDNET 稱開源模型 Le Chonk 已擠進頂尖開源編碼模型之列，與 Codex GPT-6.1 Terra 並列；具體榜單與分數未附，不列入「對手雷達」表
- **OpenAI（分析文，非競品動態）**：官方部落格發布更新版 Model Spec，提出五項核心價值引導 AI 走向更穩健判斷、人類自主與忠於使用者意圖；非編碼工具或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Meta（分析文，非編碼工具）**：官方部落格宣布與加拿大非營利組織 INCA 合作，支援當地視障、聾盲及弱視人士；非 AI 編碼工具競品異動，不列入「對手雷達」表（Blog/Meta Newsroom ×2，英法雙語版）

#### 2026-10-29
- **Meta（分析文，非編碼工具）**：官方部落格宣布捐助美國五所大學（加州理工、俄亥俄州立大學醫學院、LSU、印第安納大學、UTHealth Houston）共200萬美元，供以其模型加速醫學與科學研究；非編碼工具或定價異動，不列入「對手雷達」表（Blog/Meta Newsroom）
- **Microsoft／GitHub**：The New Stack 報導 Copilot Fusion 基準測試顯示其勝 Claude Code、API 成本僅一半；承接 10-28 GA 公告，詳見「對手雷達」Microsoft／GitHub 列與雷達細節更新（Google News/The New Stack）
- **Google（DeepMind）**：發布新一代前沿模型 Gemini 4 Carbon，稱 AA Intelligence Index v5.0 第一（59分），資安基準 SEC-bench Pro／ExploitGym／CWE-bench 領先；詳見「對手雷達」Google 列（Blog/Google DeepMind Blog）

#### 2026-10-28
- **Microsoft／GitHub**：Copilot Fusion 跨模型智慧路由正式 GA；同日 GitHub Enterprise 新增內建 Copilot 存取權（企業可透過既有授權取得），另發布跨 repo／Universe 相關更新；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog ×3）
- **OpenAI（透過客戶案例，Legora）**：官方部落格報導法律科技公司 Legora 用 OpenAI 模型打造「法律 agentic 作業系統」，與 Claude for Legal Artifacts 同日發布正面相撞；屬廠商自報客戶案例，非編碼工具或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Meta（分析文，非編碼工具）**：個人 AI agent「Muse」正式於新加坡上線，可連結 Gmail、Google Calendar、Instagram 等應用；消費者助理產品非 AI 編碼工具競品，不列入「對手雷達」表（Blog/Meta Newsroom）
- **Google（DeepMind，非編碼工具）**：發表世界模型 Genie 4，主打即時互動模擬與多模態生成；非 AI 編碼 agent 或定價異動，不列入「對手雷達」表（Blog/Google DeepMind Blog）
- **OpenAI（透過客戶案例，非編碼工具）**：官方部落格報導語音 agent 平台 Retell 用 GPT-6 Astra 稱居語音 agent 基準測試之首，並稱 Codex 協助其達成每人年營收 160 萬美元；非 AI 編碼工具自身異動，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-10-27
- **Microsoft／GitHub**：Copilot「輔助式權限」（assisted permissions）於 CLI／App／VS Code 正式 GA；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **OpenAI（GitHub Copilot）**：GPT-6.1 Terra 正式 GA 進駐 Copilot，官方定位比 Sol 更便宜、適合日常 agentic coding 與終端機工作；OpenAI 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **OpenAI（分析文，透過觀察）**：Simon Willison 觀察 GPT-6.1 Terra 主打視覺推理與電腦操作，市場定位類似 Claude Sonnet——非最便宜也非最貴，難判斷何時該用，不列入「對手雷達」表（Blog/Simon Willison）
- **Cursor**：把自家 coding agent 包成任何人都能呼叫的 TypeScript SDK；Cursor 列見「對手雷達」（Google News/Startup Fortune）
- **Greptile（透過比較報導，⚪）**：OpenAI 官方部落格介紹 Greptile 以 GPT-6 Astra 的電腦操作能力，把測試範圍從讀程式碼擴大到實際跑一遍使用者流程；Greptile 本身非 Anthropic 直接對標對象，具體與 Claude 的對比未見報導，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（分析文，非競品動態）**：官方部落格分享與學術社群合作驗證 Kakeya 猜想、指數時間假設、量子色動力學等模型研究成果；非編碼工具或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Hob（開源新進者，⚪）**：FrigadeHQ 作者於 HN 發布 MIT 授權本地端桌面 app，操作檔案方式比照 Claude／ChatGPT 桌面版，模型改在使用者自己電腦執行（Gemma 4／gpt-oss），尚無對比對象，不列入「對手雷達」表（Hacker News／HN Repo Bridge）

#### 2026-10-26
- **OpenAI（分析文，非競品動態）**：官方部落格宣布與 Fanatics 合作「Shop the Look」電商個人化功能，測試約 3 萬件 MLB 商品，互動率提升 10%；非編碼工具或定價異動，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-10-24
- **Claude Duet 市場定位比較（透過比較報導）**：Computerworld 與 Fortune 同步整理 Claude Duet 與 Muse、Dots 之市場定位比較，承上 10-23 Barron's 同類文章，具體比較內容與結論均未見報導，僅標題可用（Google News/Computerworld）
- **Microsoft／GitHub**：Copilot 用量指標 API 新增回報透過其他工具（如 OpenCode）使用模型的用量，先前未被納入報表；屬企業用量分析功能，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：Teams 新上線 GitHub app，將頻道／群組通知與 Copilot 串接，可直接把問題轉為修復提交；分發通路擴張，具體能力對比未見報導，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **OpenAI（分析文，非競品動態）**：官方部落格說明如何擴充儲存架構服務逾 10 億 ChatGPT 用戶（Habitat／Azure Cosmos DB，讀取提速 12 倍）；基礎設施技術文章，非編碼工具或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Meta（分析文，非競品動態）**：官方部落格推出 Forum 社群管理新工具（admin AI、Admin Assist），延續 09-29 已記錄之 Forum app 上線；非 AI 編碼工具競品異動（Blog/Meta Newsroom）
- **OpenAI（透過比較報導）**：shattered.io 發表「Opus 5.5 vs Sol」定價降幅比較文，稱兩者降幅分別為 40% 與 50%；具體口徑是否與既有 ⟨Q-07⟩ 查證之 GPT-6.1 Sol 牌價一致未見報導，僅標題可用（Google News/shattered.io）

#### 2026-10-23
- **Moonshot AI**：Kimi K3.1 Pro 上線 Kimi API（權重未開源），The Decoder 稱逼近 Opus 5.5；OrcaRouter 整理在 Claude Code／Codex 切換使用的設定與踩坑，均無量化數字（Google News/The Decoder；Google News/OrcaRouter；Blog/Simon Willison）
- **Microsoft／GitHub**：shattered.io 整理 2026 年 GitHub Copilot 方案定價，稱 $10 可換 1,500 AI credits；相關列見「競品定價對照」，單一來源僅標題可用
- **Microsoft／GitHub**：VS 版 Copilot 9 月更新支援聊天內瀏覽 PR、切換信任 AI 模型、即時修補弱點套件；同日官方確認 09-24／25 公布之全域預設開啟政策現已正式 GA；Microsoft／GitHub 列見「對手雷達」與「雷達細節」（Blog/GitHub Copilot Changelog ×2）
- **Microsoft／GitHub**：Copilot 用量指標 API 新增顯示組織自建 skills、custom agents、MCP servers、slash commands 與 plugins 的具體名稱，不再合併計算；屬企業用量分析功能，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **OpenAI**：官方推出 Decisions API 正式版（GPT-6 Luna 模型），宣稱比 Responses API 快 10 倍、聚焦低成本快速決策，並提供美歐資料落地選項；OpenAI 列見「對手雷達」（Blog/OpenAI News）
- **OpenAI（分析文，非競品動態）**：官方部落格宣布與波蘭 NASK 機構合作推進 AI 安全、資安與技術研究，強化防護與數位韌性；非編碼工具或定價異動，不列入「對手雷達」表（Blog/OpenAI News）
- **Meta（透過比較報導）**：Barron's 發表「Claude Duet 與 Meta Muse 比較」文章，具體比較內容與結論未見報導，僅標題可用（Google News/Barron's）

#### 2026-10-21
- **OpenAI（分析文，非競品動態）**：官方部落格宣布旗下模型（含 Codex 工作流程）將透過 Google Cloud Marketplace 的 Model Garden 提供；純通路擴張，未見與 Claude 的對比數字，不列入「對手雷達」表（Blog/OpenAI News）
- **OpenAI（分析文，非競品動態）**：ChatGPT Ads 擴展至 26 個新國家，官方稱累計逾 10 萬廣告主使用；廣告業務擴張，非編碼/模型能力變動，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-10-20
- **Microsoft／GitHub**：Copilot 新推出四模型組合，報導稱正拉近與 Cursor 的差距；具體模型清單與對比數字未見報導，僅標題可用（Google News/tech-insider.org）

#### 2026-10-19
- **Microsoft／GitHub**：Copilot 新增 REST API，供企業、企業團隊、企業應用與組織查詢並更新模型使用政策（GET／PATCH 端點）；屬企業治理功能，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：09-19 預告之部分 Copilot 模型停用今日正式生效，涵蓋 Chat、inline edits、ask／agent 模式與程式碼補全，完整型號清單見官方 changelog；詳見「對手雷達」Microsoft／GitHub 列（Blog/GitHub Copilot Changelog）

#### 2026-10-18
- **ForgeCode（分析文，廠商自宣）**：Startup Fortune 報導 ForgeCode 宣稱效能勝過 Claude Code 與 Codex，但細則另有保留；具體數字與測試方法未見報導，僅標題可用，不列入「對手雷達」表（Google News/Startup Fortune）

#### 2026-10-16
- **具名企業退出事件（非本頁收錄範圍）**：Replit 執行長表示已不再與 Anthropic 合作，事件層詳見 [[topics/enterprise-tool-tracker]]（Google News/TechCrunch）。執行長稱 OpenAI 的 Sol／Astra 在從零建 app 上表現較好，但匿名知情人士否認合作已結束，狀態有爭議
- **OpenAI**：官方部落格發布 Itaú（巴西零售銀行）導入案例，以對話介面 ia.i 與治理平台 IARA 推動全客群生成式 AI；廠商自宣客戶案例，具體規模與效益數字未見報導，不進「對手雷達」（Blog/OpenAI News）
- **Microsoft／GitHub**：Copilot in Slack and Teams 新增多 repo 單一對話支援；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：官方公告 11-16 起全平台棄用部分 GitHub Copilot 模型，具體型號清單見官方 changelog；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **OpenAI（分析文，非競品動態）**：官方部落格推出 Rosalind Academic Plan，向學術實驗室提供贊助的 GPT-Rosalind 存取與生命科學研究工具；非編碼領域、未直接對比 Claude，屬廠商自宣，不列入「對手雷達」表（Blog/OpenAI News）
- **Google（分析文，非競品動態）**：DeepMind 部落格介紹 Google Antigravity 用於加速抗菌胜肽研究的科學工作台應用；非編碼領域、未直接對比 Claude，屬廠商自宣，不列入「對手雷達」表（Blog/Google DeepMind Blog）

#### 2026-10-15
- **Microsoft／GitHub**：Agentic autofix for code scanning alerts 正式 GA；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **OpenAI（Codex CLI）**：GPT-6.1 Sol 成為 Codex CLI 預設模型，宣稱成本降 77%；單一來源，OpenAI 列見「對手雷達」與 ⟨Q-07⟩（Google News/tech-insider.org）
- **Meta（分析文，非競品動態）**：Yahoo Finance 稱 Meta 握有 OpenAI、Anthropic 無法複製的 AI 優勢，具體優勢未見報導，僅標題可用（Google News/Yahoo Finance）

#### 2026-10-14
- **Microsoft／GitHub**：HydraFusion 更新模型池並新增 HydraFusion Max 方案；Microsoft／GitHub 列見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Google**：Gemini 4 Argon 今日 GA 上架 GitHub Copilot，DeepMind 另發表模型負責任開發與安全說明文章；Google 列見「對手雷達」與「雷達細節」（Blog/GitHub Copilot Changelog；Blog/Google DeepMind Blog）
- **OpenAI（分析文，非競品動態）**：官方部落格發表「The EU's next chapter in AI is agentic」，分析歐盟企業 agentic AI 採用趨勢，未直接對比 Claude，屬廠商自宣分析文，不列入「對手雷達」表（Blog/OpenAI News）

#### 2026-10-13
- **Google**：DeepMind 官方推出 Gemini 4 Argon 全面開放，定價 $2／$10 per Mtok，另一篇聚焦機器人應用場景；Google 列見「對手雷達」與「雷達細節」（Blog/Google DeepMind Blog ×2）
- **Meta（透過比較報導）**：Kingy AI 發表「Is Muse Wonder Full Worth $50 a Month?」，首度揭露 Muse Wonder Full 月費 $50；相關列見「競品定價對照」（Google News/Kingy AI）
- **Microsoft／GitHub**：Copilot 企業端新增 managed settings 強制即時取得伺服器端政策設定，不再信任本機快取版本；企業治理功能持續堆疊，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **AI Coding Agents（整體產業，非競品）**：研究指出 AI coding agent 普遍讓程式碼量增加三成，但不代表軟體完工度或品質同步提升，具體方法論未見報導，僅標題可用

#### 2026-10-12
- **Meta**：官方推出新前沿模型 Muse Wonder／Muse Wonder Full，主打法律、金融、健康等專業 agentic 任務並宣稱具「frontier coding performance」；Meta 列見「對手雷達」與「雷達細節」（Blog/Meta Newsroom）
- **Microsoft／GitHub**：Copilot 新增企業端可用的用戶歸因遙測功能，且不蒐集提示詞或回應內容本身；屬企業治理差異化功能，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）

#### 2026-10-10
- **Microsoft／GitHub**：Copilot 週報彙整（10/5 週）——多帳號、多環境切換更簡便，擴大使用者對 agent 可存取範圍與工作方式的控制；內容提及 Claude Haiku 但完整細節未揭露，僅彙整層級可用，不列入「對手雷達」（Blog/GitHub Copilot Changelog）

#### 2026-10-09
- **OpenAI**：發布 Sophos 導入 Daybreak 案例，資安威脅調查時間降 96%、52% MDR 案件自動化處理並保留人工監督；廠商自宣客戶案例，具體規模與效益數字未經第三方驗證，不進「對手雷達」（Blog/OpenAI News）

#### 2026-10-08
- **OpenAI**：發布 Oracle 導入 ChatGPT Work 與 Codex 案例，涵蓋招募、工程、營運流程效率提升；廠商自宣客戶案例，具體規模與效益數字未見報導，不進「對手雷達」（Blog/OpenAI News）
- **OpenAI（透過比較報導）**：WSJ 稱 AI 定價戰加劇，OpenAI 在對 Anthropic 的競爭中逐漸追上，具體數字與方法論未見報導，僅標題可用（Google News/WSJ）
- **OpenAI**：官方部落格說明阻止兩起冒用新聞機構／智庫身分散布地緣政治訊息的 AI 影響力操弄行動，非編碼工具或定價異動（openai.com）
- **Meta**：官方部落格反駁資料中心常見迷思（用水、耗能等），非 AI 編碼工具競品異動（about.fb.com）
- **Meta**：捐贈 1,000 支 AI 眼鏡予新加坡失能者社群，非 AI 編碼工具競品異動（about.fb.com）

#### 2026-10-07
- **Microsoft／GitHub**：Claude Haiku 5.5 全面上線 GitHub Copilot，定位快速子代理、快速編輯與終端機任務；屬 Claude 經競品平台擴大觸及而非競品自身能力異動，不列入「對手雷達」表（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：Copilot 新增專門偵測外洩機密的模型，屬 Copilot 目前差異化功能之一，具體偵測範圍與準確率未見報導（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：Copilot CLI、桌面版與 VS Code Agent Host 的本機沙盒功能正式 GA，提供安全執行環境，與 09-22／23 已記錄之本地沙箱 GA 範圍差異未見報導（Blog/GitHub Copilot Changelog）
- **Meta**：基礎架構負責人談資料中心在 AI 佈局中的重要性，非 AI 編碼工具競品異動（about.fb.com）
- **Microsoft／GitHub**：Copilot 更新 IDE 修復 agent 活動誤算進用量指標下滑的問題，屬統計修正，非能力或定價變動（Blog/GitHub Copilot Changelog）

#### 2026-10-06
- **OpenAI**：與 Atlassian 擴大合作，將前沿模型接入 Jira、Confluence 等企業知識庫協助團隊規劃與交付（Blog/OpenAI News）
- **Reflection**：紐約時報報導開源權重模型新創崛起為 Anthropic 新挑戰者，具體模型規格與數字未見報導（Google News/The New York Times）

#### 2026-10-05
- **Zhipu Z.AI**：finance.biggo.com 傳 GLM-5.3 獲 Cursor、Anthropic 雙重背書；2026-10-24 查證僅 Cursor 側有跡可循、Anthropic 側查無官方，見「對手雷達」⟨Q-08⟩
- **OpenAI**：官方部落格說明因應歐盟文字來源標示規則的作法，聚焦浮水印適用範圍與偵測機制（Blog/OpenAI News）
- **OpenAI**：官方部落格推出 ChatGPT 新視覺廣告格式，並擴充衡量工具與品牌歸因合作（Blog/OpenAI News）
- **產業趨勢**：fortune.com 報導 OpenAI、Anthropic 因資料隱私爭議促使更多企業轉向開源模型與「主權 AI」，未點名具體企業或數字（Google News/fortune.com）

#### 2026-10-04
- **DeepSeek**：Harness v0.2.1-alpha.1 新增 Claude Code Mods 相容層（實驗性）；DeepSeek 列見「對手雷達」與「雷達細節」（Google News/Pandaily）
- **OpenAI（透過比較報導）**：quasa.io 發表 Claude Code 與 Codex CLI 分數與任務成本對照文，具體數字未見報導，僅標題可用（Google News/quasa.io）
- **Startup Fortune**：發表 AI 編碼代理訂閱定價分析，點出重度使用者用量成本對供應商毛利的壓力，未點名具體工具或數字，僅標題可用

#### 2026-10-02
- **Microsoft／GitHub**：Copilot code review 可透過 REST 與 GraphQL API 請求並逐次設定 effort 等級，Balanced 成為新預設（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：GitHub 自 10 月 2 日起在所有 Copilot 介面（Chat、inline edits、ask／agent 模式、程式碼補全）停用部分模型，清單未載入原料（Blog/GitHub Copilot Changelog）

#### 2026-10-01
- **Microsoft／GitHub**：GitHub Copilot CLI 與桌面版（macOS／Windows）公開預覽新增 computer use，可代操作桌面應用程式；見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：Copilot CLI、App 與 SDK 新增可用程式碼定義的動態工作流程編排功能；見「對手雷達」（Blog/GitHub Copilot Changelog）
- **Microsoft／GitHub**：GitHub Copilot in VS Code 9 月彙整（v1.136–v1.140），聚焦從實作到 PR 合併的 agent 導向開發流程精簡，未點名單一新能力，僅彙整層級可用（Blog/GitHub Copilot Changelog）
- **Google DeepMind**：發布新一代前沿模型 Gemini 4 Argon，主打 agentic software engineering、企業知識工作與資安防禦場景，先限量開放 Fairwind Program 予受信任網路防禦者；Google 列見「對手雷達」（Blog/Google DeepMind Blog）
- **OpenAI**：發布 Albertsons Cos. 導入 ChatGPT Enterprise 與 OpenAI API 案例，用於加速內部團隊工作與零售流程；廠商自宣客戶案例，具體規模與效益數字未見報導，不進「對手雷達」（Blog/OpenAI News）
- **OpenAI（透過比較報導）**：TechRepublic 發表 Claude Code vs OpenAI Codex 選型比較文，主張優劣不只看跑分；具體論點與數字未見報導，僅標題可用（Google News/TechRepublic）

### 2026-09（總結；09-25、09-19、09-01 三則留在下方，其餘原始條目已移出）
- **OpenAI**：09-05 GPT-6 Astra 全面上線 Pro、Enterprise、API（原文未取得）；09-29 GPT-6.1 Sol 以 Astra 五分之一價逼近智能，快取輸入 $0.10/M；官方案例 09-13 Perplexity、09-21 V7 機構記憶、09-26 Proaction。
- **xAI**：09-07 Grok 4.5 定價 $2/$6 per Mtok，宣稱優於 GPT-5 與 Claude（單一來源）；09-21 Grok 4.7 上線 GitHub Copilot。
- **Meta**：09-28 Meta Enterprise Platform 將 Muse Code 導入企業客戶服務；09-15 Meta One 為消費訂閱，非編碼工具。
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
- **Claude Code（生態相容性）**：36Kr 稱 Claude Code 拒採 AGENTS.md 業界標準，官方回應引發開發者不滿，僅標題可用；社群反應見 [[topics/community-tech-discussions]]（Google News/36Kr）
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
- **評測與估算**：Supabase Evals、quasa.io 彙整（08-01，數字見「查證快照」）；SemiAnalysis 稱 Microsoft 每 GW 推理商機達千億美元（08-10，機構自家估算）。
- xAI／Grok 新版的懸置標記仍在下方。

原始條目見 [[topics/competitor-landscape-archive#2026-08]]

#### 2026-08-13（懸置：xAI／Grok）
- ❓ **待查證**（標 2026-08-13｜查 Grok、SpaceX｜複 2027-01-02｜訊 2026-09-21）｜**xAI/Grok 新版發布，加壓 Anthropic 與 OpenAI**：Barron's 僅標題可用，能力提升內容仍未見（Google News/Barron's）
  - 09-21 日報載 GitHub changelog 稱 Grok 4.7 上線 Copilot（主打 agentic coding）；是否即 Barron's 所指新版未確認（github.blog 原頁 egress 不通未讀）
  - 09-21 日報：Grok 4.7 已上線 GitHub Copilot（GitHub changelog），主打 agentic coding——新版確有發布；媒體稱（Decrypt 等，2026-11-14 查）定價 $2／$6 per Mtok、context 50 萬 token，能力數字為 xAI 自報，xAI 官方頁 2026-11-14 連不上，未查證
- 後續（依 09-07 日報）：版本號為 **Grok 4.5**，shattered.io 稱定價每百萬 token 輸入 2 美元／輸出 6 美元、優於 GPT-5 與 Claude；該說法僅見媒體標題，xAI 官方頁面未查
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
