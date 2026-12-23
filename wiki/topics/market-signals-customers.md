---
page: "topics/market-signals-customers"
kind: "topic"
status: "ongoing"
domain: "💼 商業"
last_updated: "2026-12-22"
last_news_update: "2026-12-20"
status_main: "ongoing"
days_since_news: 3
parent: "topics/market-signals"
children: "[]"
page_role: "child"
days_since_news_subtree: 3
inbound_links: 8
attribution_count: 21
attribution_last: "2026-12-20"
top_source: "google-news"
pending_count: 23
pending_overdue: 4
pending_next_review: "2026-12-26"
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 定價、通路與客戶這則怎麼判

價格怎麼改、客戶誰進誰出、對手怎麼比價，這則消息往毛利與成長率哪邊推。

**狀態：** ongoing
**領域：** 💼 商業
**上層：** [[topics/market-signals]]
**開始日期：** 2026-08-26
**最後更新：** 2026-12-22
**最後新聞更新：** 2026-12-20
%% 2026-11-02 第 22 波自 [[topics/market-signals]] 拆出：定價改版、企業採用等 16 條線 25 則，連同各自的回顧結算列與追蹤中的里程碑原文照搬，歸群照線別（同一條線的後續判讀寫進同一頁）。 %%

> ⚠️ **教學型事件研究，非投資建議**
> 本頁把消息面事件拆成分析師的六個問題練習判讀，不推薦任何標的、不下買賣指令。作者非持牌投資顧問，讀者自負決策責任。

> **最新判讀**（2026-12-20）
> - **shattered.io：Grok 與 Claude API 定價對比，$2/$6 比 $8/$40 每百萬 token**：僅標題層級，比較的 Claude 模型版本與效能對比未附。
>
> 前一輪（2026-12-12）：
> - **OpenAI 發布 GPT-6.3 Astra，自報 Terminal-Bench 4.1 贏過 Fable 5.2、成本僅十分之一，同步 GA 上線 GitHub Copilot**：基準為 OpenAI 自報；Artificial Analysis 12-11 評測指數 64 對 65、每任務成本約四分之一。

---

## 現在怎麼判

- **現在的答案**：價格在降（Opus 5.5、Haiku 5.5 牌價下修），客戶有進有出，但沒有一則被財報拆出對毛利率的影響；這頁的線很散，單看一則看不出方向。
- **這週變了什麼**：對手開始比價——12-12 OpenAI 自報 GPT-6.3 Astra 成本只有十分之一，12-20 有報導拿 Grok 的 $2/$6 對比 Claude 的 $8/$40（比的是哪個 Claude 模型未附）。
- **讀的時候注意**：具名擴大與具名縮減並存，金額多數未經官方證實；「獨家」「十分之一」這類字眼先回官方頁對一次再用。
- 一眼、結算與里程碑的記號怎麼讀見 [[topics/market-signals#近期判讀]]；你買得到的標的見 [[topics/market-signals#買得到的標的]]。

%% 2026-12-22 收斂成四條以前的條目（備查，讀者版不顯示）：
- **價格在降**：Opus 5.5、Haiku 5.5 牌價下修，Managed Agents 改毫秒計費；對毛利率的影響至今沒有一則被財報或 S-1 拆出來。
- **客戶兩邊都有**：具名擴大（Barclays、JPMorgan、Novo Nordisk）與具名縮減（Meta、Microsoft、Replit、Accenture 每月 29 美元上限）並存，金額多數未經官方證實。
- **線很散**：16 條線裡 14 條只有一則，單一消息很難看出方向，要對照「買得到的標的」表的同一列看。
- **「獨家」這個詞要自己去官方頁對一次**：Schwab 那條線的判讀建立在「獨家合作」上，但官方 Schwab Advisor Services 連接器頁沒有「獨家」措辭、也沒列具名 AI 平台（2026-11-28 查證）——該列的前提目前只有媒體說法。
%%

---

## 近期判讀

### 💰 shattered.io：Grok 與 Claude API 定價對比，$2/$6 比 $8/$40 每百萬 token（2026-12-20）

**一眼**：📉 負面（數字型，動到競品成本效益基準，首次出現 Grok 與 Claude 的具體逐 token 價差對比）｜誰有感：Anthropic（NASDAQ: ANT，本體；xAI 未上市無法交易）｜硬度：單一標題（shattered.io）｜線：競品定價對標 ▸ 第 4 則

**為什麼這樣判**：新資訊是本線首次出現 Grok 與 Claude 的具體逐 token 價格對比——shattered.io 報導 Grok API 定價為每百萬 token 輸入 $2、輸出 $6，Claude 為輸入 $8、輸出 $40，價差達 4～6.7 倍；此前本線三則（10-13 Gemini 4 Argon、11-19 Gemini 4 Neon／Astra 6.2、12-12 GPT-6.3 Astra）比較的對手都是 Google 與 OpenAI，本則首次把 xAI 的 Grok 納入同一套定價對標框架。判負面是因為若價差屬實，直接凸顯 Claude 在逐 token 計價上明顯高於 Grok，可能壓縮 Claude 在價格敏感客群的空間；但報導僅標題層級，未指明比較的是哪一款 Claude 模型（$8／$40 與既有 Fable 5.2 官方牌價一致，推論），也未附任務類型或效能對比。事實見 [[topics/competitor-landscape]]、[[entities/pricing]]。

**下一個催化劑**：原文或其他媒體是否指明比較的是哪一款 Claude 模型；是否有第三方測試同時比較兩者在相同任務下的效能與成本效益。

**你的選項**：(a) 什麼都不做，比較對象的具體 Claude 模型未指名，效能對比也未見報導；(b) 正在評估模型選型的開發者，先確認自己實際使用的是哪一款 Claude 模型，再對照這組價格比較是否適用。

**一課｜價差要先問比較的是誰**
- 概念：對手與「Claude」的價格對比，若未指名具體模型版本，不同代數價差可能差好幾倍，比較基準不明時數字本身意義有限。
- 機制：Claude 旗艦與入門模型的逐 token 價格可以差到 10 倍以上，報導省略模型名稱時，讀者容易誤把價差當成全系列的差距。
- 下次怎麼認：看到「對手比 Claude 便宜 X 倍」卻沒寫模型版本，先查數字是否剛好對上某一代的牌價，再判斷比較基準。

### 💰 GPT-6.3 Astra 發布：OpenAI 自報 Terminal-Bench 4.1 贏過 Fable 5.2 與 Gemini 4 Neon，成本僅十分之一，同步 GA 上線 GitHub Copilot（2026-12-12）

**一眼**：📉 負面（數字型，動到競品成本效益基準，首次出現具體十倍價差宣稱）｜誰有感：Microsoft（NASDAQ: MSFT，GitHub Copilot GA 上線，已列標的）、Alphabet（NASDAQ: GOOGL，Gemini 4 Neon 同列對照）｜硬度：官方一手＋跨媒體（OpenAI／GitHub 官方部落格發布，OrcaRouter 另文比價，Simon Willison 獨立引述彙整；基準為 OpenAI 自報，未見第三方獨立複現）｜線：競品定價對標 ▸ 第 3 則

**為什麼這樣判**：新資訊是 OpenAI 發布新旗艦模型 GPT-6.3 Astra，自報 Terminal-Bench 4.1 分數高於 Gemini 4 Neon 與 Claude Fable 5.2、且只要 Fable 十分之一的單任務成本，同日已同步 GA 上線 GitHub Copilot（GitHub 官方部落格證實）；此前 11-19（第 2 則）記錄的是前代 Astra 6.2 與 Fable 5.2 對標、12 項任務輸 7 項，本則首次出現「贏過」而非「輸多贏少」的宣稱，且首次附上具體十倍價差數字。判負面是因為若十分之一成本的宣稱屬實，直接壓縮 Claude Fable 系列在同價格帶的定價空間，且已經是可購買的 GA 產品、不是測試版；但 Terminal-Bench 4.1 分數為 OpenAI 自家公布，測試方法論、題目選取與第三方獨立複現均未見報導，OrcaRouter 的比價是否採用官方牌價或促銷價也未載。事實見 [[topics/competitor-landscape]]。

**下一個催化劑**：社群或第三方評測站（如 Artificial Analysis）是否獨立複現 Terminal-Bench 4.1 分數與成本比較；Anthropic 是否調整 Fable 系列定價或推出對應回應。

**後續（2026-12-20）**：Artificial Analysis 12-11 評測（[原文](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)）：Intelligence Index 為 Astra（max）64、Fable 5.2 為 65，Astra 居第二；每個 Index 任務成本 $6.13 對 $26.54，約四分之一，與 OpenAI 自報的十分之一是不同測試。Fable 5.2 定價 12-20 仍為 $8／$40 per MTok，未見調整。上方判斷為當時所寫，不改。

**你的選項**：(a) 什麼都不做，分數與成本比較均為 OpenAI 自報，獨立複現前不必當作定論；(b) 正在評估模型選型的開發者，留意第三方是否用同一測試集複現，再決定是否切換。

**一課｜複習：自家基準測試先打折看**
- 這一則跟 10-29 Copilot Fusion 那則不一樣在哪：那次是「以一半成本打敗」，這次是「十分之一成本＋分數更高」，宣稱幅度更大，且已是 GA 產品而非測試階段，但測試方法論一樣由發布方自己選。
- 下次怎麼認：看到「十分之一成本」「打平還更便宜」這類放大版宣稱，先確認是不是已經 GA、能不能被第三方花錢驗證。

### 💰 Intuit／Anthropic 宣布擴大合作，QuickBooks 記帳功能以外掛形式整合進 Claude（2026-12-08）

**一眼**：〰 未定（敘事型，未動任何數字，新增具名通路夥伴整合）｜誰有感：Intuit（NASDAQ: INTU，QuickBooks 母公司）｜硬度：跨媒體與社群多來源（TradingView、Yahoo Finance、Investing.com、Unite.AI 同日轉述同一篇公告）｜線：Intuit QuickBooks 整合 ▸ 開線

**為什麼這樣判**：新資訊是 Intuit 與 Anthropic 今天宣布擴大合作，把 QuickBooks 記帳功能以外掛形式整合進 Claude，四家財經媒體同日跟進報導，本頁「買得到的標的」首次收錄 Intuit。判未定是因為公告未揭露合約金額、開放對象的方案層級與時程，看不出動到哪個數字；多家媒體同日報導同一篇官方公告，屬轉述擴散而非各自獨立查證。事實見 [[topics/enterprise-tool-tracker]]。

**下一個催化劑**：整合對哪些 Claude 方案開放（Free／Pro／Team／Enterprise）是否經官方說明；是否有使用規模或營收貢獻數字揭露。

**你的選項**：(a) 什麼都不做，公告未附金額與開放範圍；(b) 用 QuickBooks 記帳也用 Claude 的人，可留意官方何時把這個外掛開放給自己的方案。

**一課｜複習：具名客戶擴散比合約金額更早出現**
- 這一則跟 12-04 那兩則不一樣在哪：Capital Group、NEC 都不是本頁可追蹤的美股標的；這次 Intuit 是 NASDAQ 掛牌公司，同一套「沒有金額」的訊號首次出現在表上真的買得到的標的身上。
- 下次怎麼認：看到「美股公司整合 Claude」卻無金額，先確認該公司上不上美股、能不能進表，再套用「金額通常要等財報」的老規則。

### 💰 TechRepublic：Claude 使用額度（usage credits）改為 12 個月後過期（2026-12-08）

**一眼**：⚖️ 兩面（數字型，動到遞延收入入帳時點與使用者留存）｜誰有感：Anthropic（NASDAQ: ANT，本體）｜硬度：單一標題（TechRepublic）｜線：使用額度到期規則 ▸ 開線

**為什麼這樣判**：新資訊是 TechRepublic 報導 Claude 的使用額度現在改成 12 個月後過期，此前本頁記錄的額度消息都是「新增多少額度」（10-08 Max／Team 月度 API credits、10-29 Financial Advisors 額度），本則首次是「到期規則」本身的變動。判兩面是因為額度過期把帳上的遞延收入轉成已認列收入，對財報數字是正面，但也可能讓手上有未用額度的使用者覺得權益被收走、影響續約與口碑，兩個方向互相牴觸；報導僅標題層級，是哪種方案的額度、是否回溯適用既有額度都未附。事實見 [[entities/pricing]]。

**下一個催化劑**：官方是否說明適用的方案範圍與是否回溯既有額度；使用者端是否出現具體金額損失的案例報導。

**你的選項**：(a) 什麼都不做，報導僅標題層級、適用範圍未定；(b) 手上有預付或贈送額度的人，可查詢自己帳戶內的額度到期日。

**一課｜額度到期＝遞延收入轉現**
- 概念：使用額度這種「先收錢後消費」的設計，在會計上先掛遞延收入，到期沒用完時才轉成已認列收入。
- 機制：到期規則縮短，轉認列的時間點提前，短期財報數字會好看，但長期可能讓使用者覺得被收走權益而減少續約。
- 下次怎麼認：看到「額度／點數到期規則變動」的消息，先問這對遞延收入入帳時點是提前還是延後，再問對使用者留存是正是負。

### 💰 Bloomberg：Tecan 因與 Anthropic 合作案成為 AI 藥物研發熱門選股（2026-12-08）

**一眼**：〰 未定（敘事型，未動任何數字，合作內容未揭露）｜誰有感：無（Tecan Group 在瑞士 SIX 交易所上市〔SIX: TECN〕，非美股標的，不列入本頁追蹤範圍）｜硬度：單一標題（Bloomberg）｜線：Tecan AI 藥物研發題材 ▸ 開線

**為什麼這樣判**：新資訊是 Bloomberg 報導 Tecan 因與 Anthropic 的合作案，成為 AI 藥物研發題材股中的熱門選股，此前「買得到的標的」表沒有這筆合作關係，本線首次出現。判未定是因為報導僅標題層級，合作內容與是否有交易金額均未附，「成為熱門選股」是市場敘事描述而非量化股價數字，看不出動到哪個數字；Tecan 在瑞士 SIX 交易所上市，非美股標的，比照既有 NEC 處理方式不列入「買得到的標的」表。事實見 [[topics/enterprise-tool-tracker]]。

**下一個催化劑**：合作內容細節（哪個藥物研發環節使用 Claude）是否經官方或 Tecan 揭露；是否有其他藥廠或生技股出現同類「題材股」報導。

**你的選項**：(a) 什麼都不做，報導僅標題層級、Tecan 也非美股標的買不到；(b) 追蹤 Anthropic 異業合作版圖的人，留意這則合作是否牽動其他藥廠股價表現。

**一課｜題材股≠業務合作金額**
- 概念：「因合作成為熱門選股」是市場敘事，描述股價被買盤追捧的現象，不是合作本身的業務規模或金額。
- 機制：媒體把「AI 概念」與個股連結時，常是先有股價異動才回頭找敘事理由，敘事本身不保證合作已達到能撐住股價的規模。
- 下次怎麼認：看到「因與 X 合作成為熱門股」這類標題，先問報導有沒有附上合作的業務內容或金額，沒有就是敘事型，不是數字型。

---

## 回顧結算

已結算 33 列：✅ 7、❌ 2、～ 仍懸 19、— 不可驗證 5，逐列在 [[topics/market-signals-archive#結算：定價、通路與客戶]]。下表只留還沒到結算日的；怎麼讀、四頁合計見 [[topics/market-signals#回顧結算]]。

| 判讀日 | 線 | 當時判斷 | 催化劑（結算日） | 兩週後 | 對錯 |
|---|---|---|---|---|---|
| 2026-12-20 | 競品定價對標 | ANT 📉（第 4 則） | 原文或其他媒體是否指明比較的 Claude 模型版本；第三方效能與成本效益對比是否出現（2027-01-03） | ⏳ | ⏳ |
| 2026-12-12 | 競品定價對標 | MSFT／GOOGL 📉（第 3 則） | 社群或第三方評測站是否獨立複現 Terminal-Bench 4.1 分數與成本比較；Anthropic 是否調整定價（12-26） | ⏳ | ⏳ |
| 2026-12-08 | Intuit QuickBooks 整合 | INTU 〰（開線） | 整合開放的 Claude 方案範圍是否經官方進一步說明（12-22） | ⏳ | ⏳ |
| 2026-12-08 | 使用額度到期規則 | ANT ⚖️（開線） | 官方是否說明適用方案範圍與是否回溯既有額度（12-22） | ⏳ | ⏳ |
| 2026-12-08 | Tecan AI 藥物研發題材 | 本體不可買；Tecan 非美股標的 〰（開線） | 合作內容細節是否經官方或 Tecan 揭露（12-22） | ⏳ | ⏳ |

---

## 追蹤中的里程碑

- ❓ **待查證**（標 2026-12-20｜查 Grok、per Million Tokens｜複 2027-01-03）｜**比較的是哪一款 Claude 模型、是否有第三方測試效能與成本效益對比**：shattered.io 報導僅標題層級，模型版本與測試方法論均未見報導。
- ❓ **待查證**（標 2026-12-08｜查 Intuit、QuickBooks｜複 2026-12-22）｜**Intuit／Anthropic 整合開放的 Claude 方案範圍與時程是否經官方進一步說明**：TradingView、Yahoo Finance 等財經媒體同日轉述同一篇公告，方案範圍、合約金額與時程均未見報導。
- ❓ **待查證**（標 2026-12-08｜查 usage credits、12 個月後過期｜複 2026-12-22）｜**Claude 使用額度改 12 個月到期適用的方案範圍、是否回溯既有額度是否經官方說明**：TechRepublic 報導僅標題層級，適用方案與回溯範圍均未附。
- ❓ **待查證**（標 2026-12-08｜查 Tecan、藥物研發｜複 2026-12-22）｜**Tecan 與 Anthropic 的合作內容與是否有交易金額是否經官方揭露**：Bloomberg 報導僅標題層級，合作範疇未附。
- 🔎 **查無官方**（標 2026-12-04｜查 Capital Group、理財顧問｜複 2027-01-02）｜**Capital Group AI 連接器的導入規模與費用是否經官方或 Capital Group 進一步揭露**：FF News 報導僅標題層級，技術細節、導入規模與是否付費採購均未見報導。
  - 2026-12-19 再查：官方 [claude.com Capital Group 連接器頁](https://claude.com/connectors/capital-group)僅載需 Capital Ideas Pro 帳號與登入，無導入規模、用戶數與價格；Capital Group 官網本環境連不上，其 12-02 新聞稿僅見搜尋摘要（稱建議搭配 Claude Enterprise）。
- 🔎 **查無官方**（標 2026-11-20｜查 Citadel、金融業工作流｜複 2027-01-02）｜**Citadel、BNY 導入 Claude 的席位數與費用，官方站未載**：2026-12-05 查，[anthropic.com 金融服務頁](https://www.anthropic.com/news/claude-for-financial-services)（2025-07-15 發布、2026-04-10 更新）頁內未點名 Citadel 或 BNY，亦無席位或價格數字。
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)與 [claude.com/blog](https://claude.com/blog) 標題清單（至 12-18）無 Citadel、BNY 席位或費用稿，仍未載。
- 搜尋摘要稱 [claude.com 金融服務頁](https://claude.com/solutions/financial-services)載有客戶引言——Citadel（核心工程主管稱分析師用於建立與更新覆蓋模型）、BNY（CIO 稱與自家 Eliza 平台合作讓流程有「數位員工」），範疇僅止於引言層級，原頁本環境未開。導入深度、席位數與費用無官方公告。
- 🔎 **查無官方**（標 2026-11-13｜查 自建 MCP、agentic AI｜複 2026-12-26）｜**Schwab 自建 MCP 伺服器後，獨家合作條款是否已變動、是否接入其他 LLM 供應商**：RIABiz 報導僅標題可用，具體時程、範圍與獨家條款現況均未見官方說法。
  - 2026-11-28 讀官方 [Claude 市集 Schwab Advisor Services 連接器頁](https://claude.com/marketplace/connectors/schwab-advisor-services)（2026-10 上架）：唯讀存取 Schwab Advisor Center 的部位、交易與警示，需 Schwab 託管顧問、經事務所負責人核可；
  - 未列任何具名 AI 平台（僅稱 approved third-party tools and AI services）、自稱非 AI 模型，全頁無「獨家」措辭。此為顧問端連接器，與 Schwab 11-12 公告的客戶端 MCP 伺服器（媒體稱僅對選定 Claude 用戶試行、日後支援其他 AI 平台，見上方 2026-12-05 已查證條）是否同一產品，頁面未載；
  - Schwab 新聞稿原頁本環境仍未取得；2026-12-05 搜尋摘要所見 11-12 稿內容見上方「已查證（2026-12-05…）」條：試行僅限 Claude 用戶、日後增加平台，無具名平台或時程。
- 🔎 **查無官方**（標 2026-11-09｜查 Fable 5.2、快取讀取｜複 2026-12-26）｜**Fable 系列營收與毛利率是否拆分揭露，快取讀取降價對重度快取客戶帳單的實際影響是否有數字佐證**：官方文件只載費率，未載帳單影響或系列拆分。
  - 2026-11-28 讀官方 [定價文件](https://platform.claude.com/docs/en/about-claude/pricing)：快取讀取每百萬 token——Fable 5.2／Mythos 5.2 $0.20（基礎輸入 $8 的 0.025 倍）、Fable 5.1／Mythos 5.1 $0.25（基礎 $10 的 0.025 倍）、Fable 5／Mythos 5 $1（0.1 倍）。
  - 0.025 倍自 5.1 起，5.2 沿用；5.2 較 5.1 降 20%（只隨基礎價下降）、較 Fable 5 降 80%。原題「降至 0.025 倍」前提有誤，已在 11-09 事件段加註更正。S-1 原文本環境連不上，系列拆分未核對。
- 🔎 **查無官方**（標 2026-11-09｜查 IBM Concert、Cisco AI Defense｜複 2026-12-26）｜**IBM Concert、Cisco AI Defense 導入 Mythos 5.2 是否正式上線並公布時程或合約金額**：IBM、Cisco Blogs 報導僅標題可用，上線時程、整合深度與是否為付費採購均未見官方說法。
  - 2026-11-28 查：Anthropic 官方站無 IBM 或 Cisco 導入公告（[Project Glasswing 頁](https://www.anthropic.com/glasswing)只載 Cisco 為 2026-04-07 的啟動夥伴、使用 Mythos Preview，未載 IBM）；
  - 官方 [IBM 公告](https://www.ibm.com/new/announcements/ibm-plans-to-bring-anthropic-s-claude-mythos-cyber-reasoning-into-ibm-concert)與 Cisco 部落格只稱「計畫（plans to）」、未載上線日期（2026-11-28 於 [[topics/ai-agent-safety-cyber]] 同題查證；
  - 本環境連不上 ibm.com、blogs.cisco.com，未自行開啟）。
  - 媒體稱（Network World、Le Monde Informatique、Unite.AI 等）：兩家 11-09 各自宣布，是兩項獨立整合——Cisco 把 Mythos 加入 AI Defense 做自適應紅隊測試（僅限已註冊授權目標）；
  - IBM 計畫把 Mythos 資安推理加入 Concert Protect，媒體稱目標 2027 年初正式上市（GA），官方公告未載日期；均未見合約金額，各報未載「5.2」版本，僅稱 Mythos。
- 🔎 **查無官方**（標 2026-10-29｜查 4,800、Financial Advisors｜複 2027-01-02）｜**Anthropic 向 Claude for Financial Advisors 用戶提供 4,800 美元額度抵用的適用範圍與期限是否經官方說明**：官方新聞室至 11-10 未載，前提需更正。
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)（至 12-18 貼文）無相關稿，仍未載。
  - 媒體稱（[InvestmentNews](https://www.investmentnews.com/transformation/schwab-offers-4800-credit-to-cover-claude-enterprise-seat-cost-for-rias/268779)）：4,800 美元額度由 Schwab 提供、非 Anthropic，等於 20 席企業方案一年最低消費，11 月 30 日前簽約者適用，token 用量費另計；是否延長未見報導。
- 🔎 **查無官方**（標 2026-10-28｜查 Mithril Medicine、匿名創辦人｜複 2027-01-02）｜**Anthropic 收購 Mithril Medicine 的金額與條款是否經官方揭露，創辦人真實身分是否公開**：官方 10-27 研究文章未載收購價與條款。
  - 2026-12-19 再查：創辦人已具名 Cody Tranbarger（見 [[topics/anthropic-partnerships-compute]]，WBUR、Techstrong 檢索摘要同）；交易金額與條款媒體亦未報，[官方新聞室](https://www.anthropic.com/news)（至 12-18 貼文）亦未載。
  - 2026-11-14 讀 [官方文章](https://www.anthropic.com/research/early-progress-drug-development)：載明已收購 Mithril（一人公司，研發兩種罕見肌肉萎縮症療法），未載日期、價格、條款。
  - 創辦人已具名為 Cody Tranbarger（用 Claude 整理合約、後勤與 11 間外部實驗室實驗，現於 Anthropic 繼續研究），「匿名創辦人」前提不成立。
- 🔎 **查無官方**（標 2026-10-24｜查 Schwab、小型顧問｜複 2026-12-22）｜**Anthropic 是否降低企業方案 20 席下限、Schwab 額度 11-30 到期後如何安排是否經官方說明**：RIABiz 報導僅標題可用；Anthropic 官方站無相關貼文（2026-11-22 查）。
  - 2026-11-08 查證（[InvestmentNews](https://www.investmentnews.com/transformation/schwab-offers-4800-credit-to-cover-claude-enterprise-seat-cost-for-rias/268779)）：**更正前提——20 席是 Anthropic 企業方案的最低席位，不是 Schwab 追加的門檻**。
    - Schwab 的角色是提供 4,800 美元額度（等於 20 席一年 $20／席／月），僅限新簽企業方案者，11 月 30 日止（原文 available through Nov. 30）；token 用量費另計。
    - 約 1.1 萬家、佔近 1.7 萬家 RIA 的小型事務所常不足 20 位顧問。生效日期、降席位計畫、Orion 是否跟進：報導均未載。
    - 2026-11-22 查證（InvestmentNews 10-28）：Schwab AI 主管 Alison Dooher 稱企業方案的合規與安全功能對顧問較合適；Anthropic 未就 20 席下限發官方說明。
    - 媒體稱（聚合媒體 aichatdaily 轉述，原文未取得）：Anthropic 人員一說無意取消 20 席下限、另一說正研究降低，口徑互相矛盾。
- 🔎 **查無官方**（標 2026-10-17｜查 Replit、終止合作｜複 2027-01-02）｜**Replit 終止合作的說法有爭議，Anthropic 與 Replit 皆無正式聲明**：
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)（至 12-18 貼文）無相關稿，仍未載。
  - [TechCrunch](https://techcrunch.com/2026/10/20/replit-is-no-longer-working-with-anthropic-ceo-says/)（原文已失效） 載 Replit 執行長 Masad 在 Disrupt 稱已不再與 Anthropic 合作（理由成本、合作與效能，偏好 OpenAI），但知情人士稱合作仍在，Replit 模型選單仍列 Claude；Anthropic 官方站無回應（2026-10-31 查）。只能當「執行長單方說法」。
  - 2026-12-05 再查：搜尋摘要所見後續（媒體稱，TechCrunch 後續與聚合媒體）：Masad 事後稱客戶仍可選 Claude、Replit 仍屬 model agnostic，同時把 OpenAI 列為 Replit Agent 的「preferred partner」。
  - Replit 的澄清未說 Claude 是否自產品移除，Anthropic 仍無公開回應（anthropic.com/news 9–12 月貼文清單無相關稿）。
- 🔎 **查無官方**（標 2026-10-16｜查 Accenture、支出上限｜複 2027-01-02）｜**Accenture $29 月上限屬媒體報導，Accenture 與 Anthropic 皆無官方說明**：404 Media 看過內部公告（The Next Web 轉述）：
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)（至 12-18 貼文）無相關稿，仍未載。
  - 自 2026-10-01 起集中出資的 Claude Enterprise 每人每月 $29，超額須掛專案或團隊預算；此前部分員工月耗 $500–1,000；是否涵蓋 Claude Code 未載。Anthropic 於 09-18 官方公告的是[另案 Accenture 合作](https://www.anthropic.com/news)，與此上限無關（2026-10-31 查）。
  - 2026-12-05 再查：仍無 Accenture 或 Anthropic 官方說明；後續報導（TechRadar、Cybernews 等）皆引 404 Media，涵蓋 Claude Code 與否、受上限約束人數、Accenture 向 Anthropic 付費額均未載。
- 🔎 **查無官方**（標 2026-10-09｜查 Azure Marketplace、17,600｜複 2026-12-26）｜**Microsoft／Anthropic 是否回應 Marketplace 轉售帳務爭議**：10-24 查 [定價文件](https://platform.claude.com/docs/en/about-claude/pricing)：Foundry 經 Azure Marketplace 以 CCU 計量、月出帳後付，未載贊助額度是否適用；兩家對此案無公開聲明。
  - 媒體稱（The Register、Microsoft 社群討論串）：新創 Vegalabs 帳單約 $17,600（稅前），Microsoft 稱市集夥伴收費無法調整，Anthropic 立場據創辦人轉述為看不到 Foundry 用量、無法退款；Microsoft 贊助額度條款排除經市集購買的 Anthropic 模型。
  - 2026-11-28 再讀 [定價文件](https://platform.claude.com/docs/en/about-claude/pricing)：Foundry 經 Azure Marketplace 以 CCU（每 CCU $0.01）計量、每小時回報、月出帳、僅事後付款（無預付額度）；仍無贊助額度是否適用的說明，anthropic.com 檢索也未見兩家針對此案的聲明。
- 🔎 **查無官方**（標 2026-10-07｜查 Grok、Midjourney、Suno、整合細節｜複 2026-12-26）｜**Grok Bot 整合 Claude／Midjourney／Suno 的範圍是否獲官方證實**：2026-10-24 檢索未見 Anthropic、Suno 的公開聲明。
  - 媒體稱（AI Musicpreneur 轉述 Musk 在 X 的貼文）：Grok @Bot 將依任務選用最佳後端模型，含 Claude Opus 5.5、Midjourney、Suno；屬計畫陳述，不是已確認的產品整合，任務路由範圍、計費與時程均未載。
  - 2026-11-28 再查：Anthropic 官方站仍無相關稿；x.ai 官方頁本環境連不上。媒體稱（The Next Web、Music Business Worldwide 轉述 Musk 10-07 的 X 貼文）；數家媒體稱一週後 Grok Bot 產品頁未列 Claude、Midjourney、Suno，Suno 啟用時程未定，資料共享條款未公布。
- 🔎 **查無官方**（標 2026-10-05｜查 Meta、Microsoft、減少內部使用｜複 2026-12-26）｜**Meta、Microsoft 內部使用限縮政策是否獲官方證實**：10-24 查證：兩家與 Anthropic 均無官方稿；金額與動機見上方判讀，多家二手轉述一致，兩家均未取消合約。日報 10-07 `訊` 為探針假命中，已移除。
  - 媒體稱（The Information 引知情人士，經 Dealroom、Let's Data Science 等轉述）：Microsoft 發言人確認內部預設編碼模型改用 OpenAI、工程師仍可選 Claude；Meta 與 Anthropic 均無公開說法。
  - 2026-11-28 再查：anthropic.com 與 support.claude.com 無相關稿，Meta、Microsoft 亦無公開聲明；上方結論不變，與 [[topics/market-lessons]] 兩處同步為 複 2026-12-26。
- 🔎 **查無官方**（標 2026-10-01｜查 Barclays、採用率｜複 2027-01-15）｜**Barclays 2026 年底開發者採用率 50% 目標是否達成**：2026-11-14 重查 [Anthropic 官方稿](https://anthropic.com/news/barclays-scales-claude)（10-01），50% 是預期目標，不是已達成數字。
  - 年底前不會有可查的達成數字，故複查日設在 2027-01-15；2026-11-14 重讀官方稿原文無變。
  - 官方原文：「expects Claude Code adoption to reach 50% of its developer population by the end of 2026」。合約金額與席位數官方稿無此項；達成與否要等年底後才有可查的數字。
- 🔎 **查無官方**（標 2026-09-23｜查 GPT-6 Sol、毛利率｜複 2027-01-02）｜**Opus 5.5 定價下修對 Anthropic 整體毛利率的實際影響是否揭露**
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)（至 12-18 貼文）無毛利率揭露，仍未載。
  - 2026-11-21 重查官方 [anthropic.com/news](https://www.anthropic.com/news) 至 11-20 貼文，只載牌價、未載毛利率；WebSearch 補：媒體稱（Decrypt、FourWeekMBA 轉述 S-1/A）價格調降與折扣在 Q3 抵銷約 $6 億營收，公司稱未改變其他季度趨勢。
  - 毛利率二手口徑互相矛盾（Forrester 自行推算上半年約 85%，其他分析估約 44～60%），皆非公司逐項揭露，不採；Opus 5.5 單獨對毛利率的影響未見拆分。
  - 官方 [models overview](https://platform.claude.com/docs/en/about-claude/models/overview) 只載牌價（Opus 5.5 $4／$20、快取讀取 5%），無任何毛利率或成本結構揭露，官方稱運算成本降 40%、牌價僅降 20%，暗示單位毛利率上升，但下一份財報或 S-1 尚未出現，OpenAI GPT-6 Sol／Luna 正式定價亦未見公告。
  - OpenAI GPT-6 Sol／Luna 正式定價仍未見官方公告；sec.gov 本輪環境無法連，S-1/A 原文未讀。
  - 2026-12-05 再查（搜尋摘要，S-1/A 經媒體轉述，原文未核）：媒體稱 S-1/A 把約 $6 億的 Q2→Q3 營收減少歸因於新模型版本降價與合約折扣，未按模型或產品拆分，並載 Opus 5.5 使客戶每任務成本較 Opus 5 降約 40%（混合降價與效率）。
  - Q3 運算毛利率媒體稱約 42%（Q2 約 52%，Renaissance Capital），另有媒體以補充表自算九個月毛利率 85.5%，定義不同不可比。Opus 5.5 單獨對毛利率的影響仍無揭露。
- 🔎 **查無官方**（標 2026-09-17｜查 JPMorgan、摩根大通、支出上限｜複 2027-01-02）｜**JPMorgan 合約規模／席位數與更多受監管金融機構跟進，官方站未見說明**：查證 2026-10-31，Anthropic 官方站（anthropic.com、claude.com）仍未見 JPMorgan 合約規模或席位數；
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)與 [claude.com/blog](https://claude.com/blog) 標題清單（至 12-18）無新增 JPMorgan 合約規模或席位數稿，仍未載。
  - 媒體僅有 JPMorgan 內部平台使用量與 2026-06 FT 報導其限制香港員工使用 Claude（原因與授權條款措辭有關，雙方未說明）。
  - 媒體稱（Business Insider，經 Newsquawk 等轉述）部分工程師設每月 2,000 美元 Claude Code 支出上限、約 8,000 人持授權，均為媒體數字，非官方。
  - 2026-12-05 查：Anthropic 官方 [JPMorganChase 擴大 Claude Code 文章](https://claude.com/blog/jpmorganchase-expands-claude-code)（2026-11-09）載全行推出 Claude、擴及工程師以外員工（商業與投資銀行、基礎設施與營運、資安、資產與財富管理等），Claude Code 於 Devspace 受控環境執行。
  - 文中未載席位數、合約規模或支出上限。2,000 美元上限仍僅見 Business Insider 單一來源，官方未證實；更多受監管金融機構跟進亦無官方彙整。
- 🔎 **查無官方**（標 2026-09-16｜查 Novo Nordisk、諾和諾德｜複 2027-01-02）｜**諾和諾德與 Anthropic 合作的合約費用，官方站未見財務條款**：查證 2026-10-31，09-16 合作公告（Claude Science 用於特定 R&D 流程、AI 軟體開發）各報導均載「財務條款未揭露」。
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)（至 12-18 貼文）無相關稿，仍未載。
  - 官方說法僅限範疇——Novo 以 Anthropic 模型與 Claude Science 試行 R&D 工作流程、並強化軟體開發，設資料治理與人工監督。
  - 官方站未見金額、費用或期間。
  - 2026-12-05 再查：搜尋所見各報（BioPharma Dive、Euronews、Pharmaceutical Executive 等）仍載財務條款未揭露，亦無治療計畫、基準或時程；無新增官方費用資訊。
  - 來源範圍：anthropic.com 無對應公告頁，[claude.com 客戶案例](https://claude.com/customers/novo-nordisk)亦未提；Novo 官網新聞稿僅經搜尋摘要所見，直接開啟遭 egress 封鎖。
- 🔎 **查無官方**（標 2026-09-16｜查 Dealroom、token 費用外流｜複 2027-01-02）｜**Anthropic 官方未量化「開發者繞道非官方模型致 token 費用流失」**：查證 2026-10-31，官方一手來源（[Claude Code 文件](https://code.claude.com/docs/en/llm-gateway)）未提營收外流；
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)（至 12-18 貼文）無相關稿，仍未載。
  - Dealroom 彙整 The Information 稱 Claude Code 主管 Boris Cherny 表示不禁止搭配其他模型的 harness、但不支援 proxy，營收衝擊僅為創辦人估計，無官方數字。
  - 官方僅載明 Anthropic 不支援經任何 gateway 將 Claude Code 導向非 Claude 模型；使用 gateway 憑證時流量按 token 計費給憑證持有者。規模數字仍無官方說法；Dealroom 原文直接開啟遭 egress 封鎖。
  - 2026-12-05 再查（搜尋摘要）：[Dealroom 彙整頁](https://app.dealroom.co/news/note/developers-run-claude-code-on-non-anthropic-models-anthropic-loses-the-token-bill)稱 Claude Code 搭配逾 366 種模型（OpenRouter 儀表板快照，非審計數據），未給使用者占比或營收損失；Cherny 立場（不禁 harness、不支援 proxy）僅轉述 The Information，無一手出處。
- 🔎 **查無官方**（標 2026-09-14｜查 Nvidia、Palantir、Booz Allen、資料外洩｜複 2027-01-02）｜**Anthropic 官方未就三家企業限縮使用個案回應**：
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)與 [claude.com/blog](https://claude.com/blog) 標題清單（至 12-18）無就三家企業限縮使用的回應稿，仍未載。
  - 查證 2026-10-31，官方一手來源（[Covered Models 資料保留說明](https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models)、[Enterprise Frontier Safeguards](https://www.anthropic.com/news/enterprise-frontier-safeguards)）仍未點名三家；The Information 原文在付費牆後，Bloomberg Government 轉述稱三家要求新保證、縮減最先進模型用量，細節未核。
  - 官方一般性說法：自 2026-06-09 起 Covered Models（Fable／Mythos 5 系列）的 prompts 與輸出保留 30 天，ZDR 組織須在 workspace 啟用保留；
  - 09-01 官方稱許多受監管客戶因隱私反對此政策，故推出 EFS（資料存客戶自有雲、客戶管金鑰、僅自動監控），預計今秋起分階段推出。
  - 媒體稱（PYMNTS、Yahoo Finance 等）三家限縮與此保留政策有關：Nvidia 限低風險任務、Palantir 要求不保留承諾、Booz Allen 限專有資安工作；因果為媒體說法，非官方。
  - 2026-12-05 再查：Anthropic 仍未公開點名或回應三家；媒體稱（聚合媒體）Palantir 促使 Anthropic 同意跨模型「不可撤銷」零資料保留保證，但同批報導另稱 Anthropic 是否回應 Palantir 要求並無報導，口徑矛盾、單一來源，不採。官方側仍只有 EFS（客戶自有雲存放、客戶管金鑰、僅自動監控）。

---

## 相關

- [[topics/market-signals]] — 買得到的標的、四頁合計的命中率
- [[entities/pricing]] — 訂閱與 API 計費事實
- [[topics/enterprise-tool-tracker]] — 具名企業採用與退出
- [[topics/competitor-landscape]] — 競品動態與定價對照
- [[topics/market-lessons]] — 課程表與消息線走向（週更）

%% 拆頁評估 2026-11-21：不拆，理由＝分不出群。616 行、事件流佔比 0%，與 market-signals-ipo 同一個版面：逐則判讀／回顧結算／里程碑三層一個故事。客戶線的子題（企業採用、競品定價對標、通路）彼此共用同一組標的與同一張結算表，分開後每頁都要複製那張表。 %%
