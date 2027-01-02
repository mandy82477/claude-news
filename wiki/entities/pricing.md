---
page: "entities/pricing"
kind: "entity"
type: "policy"
status: "active（持續調整中）"
domain: "💼 商業"
last_updated: "2026-12-27"
last_news_update: "2026-12-27"
status_main: "active"
days_since_news: 4
parent: null
children: "['entities/pricing-archive', 'entities/pricing-history', 'entities/pricing-incidents']"
page_role: "hub"
days_since_news_subtree: 4
inbound_links: 219
attribution_count: 205
attribution_last: "2026-12-23"
top_source: "google-news"
pending_count: 4
pending_overdue: 2
pending_next_review: "2027-01-05"
pending_signalled: 1
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Anthropic 訂閱方案與計費政策

Claude 現在怎麼收你的錢，以及最近哪幾件事改變了這個答案——帳單出錯在 [[entities/pricing-incidents]]、價格沿革在 [[entities/pricing-history]]，各往下鑽。

**類型：** policy
**狀態：** active（持續調整中）
**領域：** 💼 商業
**首次出現：** 2026-04-25
**最後更新：** 2027-01-02
**最後新聞更新：** 2027-01-01
%% 拆頁評估 2026-11-02：已拆（第 24 波，`docs/page-audits/ledger.md` 裁決紀錄）。事故＋配額與速率＋灰色市場 → entities/pricing-incidents；定價與促銷＋成本案例 → entities/pricing-history；計費切割風波死案歸檔 entities/pricing-archive。母頁留方案、牌價、還沒確定、生效規則、通路與乘數、三路分流；正文上限 300 行，逾線時下一刀是 API 塊（一小時、模型 API 定價、通路與乘數連續三節，整塊切出）。 %%

> **最新計費政策異動**（2027-01-01）
> - **iOS App 內購一度失敗或延遲（12-31），今日已解決**，詳見 [[entities/pricing-incidents]]
> - **已存的額度重置券有人未用就消失或兌換失敗**（使用者回報，#120099、#111743），詳見 [[entities/pricing-incidents]]
> - **降級或取消會讓未用的重置券失效**：降到較低方案或 Free 後不能用（官方說明中心）
> - **方案用量用盡不再跳 API credits 提示**：只想用方案額度者需自行到 Settings > Usage 關閉 usage credits
> - **部分 Team 方案新增團隊總量上限**：團隊額度用完，未開 usage credits 要等重置
> - **直接購買的 usage credits 多了退款例外**：升級 Team／併入組織／Start fresh 時可退，一般取消或刪除帳戶仍不退

## 現況

**所有付費方案仍是訂閱配額制；週配額 09-14 換軌後約為加成期間的 83%**：同樣的工作，`Settings > Usage` 的用量百分比多跑約 20%（1 ÷ 0.83），5 小時上限的計算方式不變（[官方說明中心](https://support.claude.com/en/articles/15910845-claude-code-may-august-2026-weekly-limits-promotion)，09-14 確認）。旗艦 Fable 在訂閱裡分兩層：Max、Ultra 與 Team premium 標配、上限為週用量的 50%（2026-11-02 方案頁查證）；Pro 與 Team standard 走 usage credits 按 API 費率付費。Agent SDK、`claude -p` 照計訂閱配額——原定 06-15 的計費切割已於 06-16 暫停、重推時間未定（經過見 [[entities/pricing-archive#計費切割風波]]）。

**升級能多拿多少、你的選項**：官方不公布週配額的絕對量，方案頁只寫倍數——Max 為 Pro 的 5 倍、Ultra 為 10 倍（2026-11-02 查證）。選項：把重活挪進 5 小時窗／升 Max 或 Ultra／開 usage credits 補量，但開之前先設月上限（開了之後上限不再是硬停止，見下方警語）。

## 往下鑽：帳單出錯與價格沿革

| 子頁 | 答什麼 | 最後動態 |
|---|---|---|
| [[entities/pricing-incidents]] | 帳單出錯、額度掉得快：官方認了沒、現在還在不在、你能先做什麼 | 2027-01-01 |
| [[entities/pricing-history]] | 價格、方案與促銷什麼時候變的，最近三個月改了什麼 | 2026-12-23 |

2026-04～06 的原始條目與已暫停的計費切割風波在 [[entities/pricing-archive]]。

---

## 我的方案現在有什麼

> **資料截至 2026-12-25**（[claude.com/pricing](https://claude.com/pricing) 查證模型可用範圍、旗艦上限、API credits 與 Enterprise 席位費）。Free／Pro／Max／Ultra 的美元月費與 Team 兩列這次未重查，沿用 2026-11-02 的查證。「可領優惠」欄的月度 API credits 只能用在 Claude Platform 自建的 App／Agent，**不付 Claude Code 與 Claude apps 的超量**（[官方文件](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers)）。「訂閱內含／需另計費」的分界會隨陣容換代改變，模型名以當期實際情形填寫。旗艦型號與牌價對齊下方「模型 API 定價現況」（Fable 5.2 自 2026-11-09 起）。

| 方案 | 月費 | 訂閱內含 | 需另計費 | 可領優惠 | 你該做的動作 |
|------|------|---------|---------|---------|------------|
| Free | $0 | 基本額度；含 Design／Slides／Docs／Sheets，不含 Opus | — | — | 09-14 起週配額 +25% 不適用本方案 |
| Pro | $20（年繳 $17／月）| 全模型，**Fable 旗艦除外**（免另計費最強為 Opus 5.6）| **Fable 5.2** — $8／$40 per Mtok，走 usage credits | 無月度 API credits | 至 `Settings > Usage` 確認 auto-reload 未開 |
| Max | $100 | Pro 的 5 倍用量；**旗艦（Fable 5.2）上限為週用量 50%** | 超出後走 usage credits | 每月 $100 API credits | 留意旗艦誤要求購點問題（見 [[entities/pricing-incidents]]）|
| Ultra（原 Max 20x） | $200 | 每週 Pro 的 10 倍用量、驗證帳號無 5 小時上限；旗艦上限同 Max | 同上 | 每月 $200 API credits | 用量上限集體訴訟進行中（訴的是 Max 20x 時期的宣稱） |
| Team standard seat | $20（年繳）／$25（月繳）每席 | 同 Pro | 同 Pro | 每席 $20 計入全隊共用池，上限 $500／月 | 年繳需達最低 20 席（2026-10-15 新增門檻）|
| Team premium seat | $100（年繳）／$125（月繳）每席 | Standard 席的 5 倍用量（官方未給相對 Pro 的倍數） | 同 Max | 每席 $100 計入同一池 | — |
| Enterprise | $20／席，未稅（年繳，20 席起） | 席位費不含用量；舊制席位制比照 standard／premium 分層 | 用量按 API 費率；舊制同對應層 | — | 07-04 起可用支出控管；可依承諾支出談折扣 |

**⚠️ usage credits 一開，方案用量上限就不再是硬停止**：額度用盡後照常回答、從 credits 扣款，體感與額度內無異。靠硬上限控管支出者，開之前先設月上限、確認 auto-reload（每日兌換上限 $2,000）未開；規則本文與來源見 [[#當前生效的計費規則]]。

### 方案細節

- **各方案能用哪些模型（2026-12-25 官方方案頁查證）**：Opus 在 Free 不能用，Pro、Max、Ultra 可用；Sonnet、Haiku 四方案都可用。
  - Fable：Free 不能用；Pro 走 usage credits；Max、Ultra 內含，上限為每週用量的 50%。
  - 方案頁只寫「Opus」、未標版本；「Opus 5.6」依 [[entities/opus-5-6]]（官方模型設定文件，2026-12-23 查證）。
  - Claude Code 包含在所有付費方案，與方案共用額度。
- **台灣看到的是新台幣含稅價（2026-12-25 官方方案頁）**：Pro 年繳 NT$525／月、月繳 NT$630；Max NT$3,200；Ultra NT$6,300。
- **Claude Sheets 全面開放，含 Free 方案在內（2026-12-17 Claude Changelog）**：任一對話皆可請 Claude 建立 tracker、預算表或財務模型，使用者、團隊與 Claude 可共同編輯；與下條 12-18 頁面 diff（移除 beta 標示）屬同一次 GA，本條補上「含 Free」的明確出處（[Claude Changelog](https://claude.com/changelog/claude-sheets-is-generally-available)）
- **Plans & Pricing 頁正式收錄 Claude Sheets、Claude Motion，Whiteboards／Motion 的「(beta)」標示消失（2026-12-18 diff 偵測）**：對應官方同日公告兩者轉為正式發布，計費規則是否因此變動未載，沿革見 [[entities/pricing-history#定價與促銷（模型定價、方案設計）]]
- **Claude profiles／用戶名稱（beta）擴大至 Max 方案（2026-12-15）**：原僅 Ultra 可用，Max 訂閱戶現可設 @用戶名並於 claude.ai/u/你的用戶名 分享 artifacts（[Claude Changelog](https://claude.com/changelog/claude-profiles-on-max-plans)）
- **Plans & Pricing 頁新增「Claude Duet」段落（private beta，邀請制，2026-12-10）**：內含於 Pro、Max、Ultra、Team 方案，與其他 Claude 用量共用同一份方案上限，無獨立配額或額外計費（[claude.com/pricing](https://claude.com/pricing)，diff 偵測）
- **定價頁文案重新列出既有規則（2026-11-23）**：Pro 條列寫明「Fable 以用量額度支付」、Max 寫明「Fable 內含（至多半週額度）」與「每月 $100 API 額度」；與本頁表格數字一致，屬文案重新確認、非新規則（[claude.com/pricing](https://claude.com/pricing)）
- **Plans & Pricing 頁新增 Extensions「Claude in Chrome」段落（2026-10-21 diff，同日查證）**：僅「Claude for Chrome」改名，方案可用範圍（Pro 以上）與定價不變
- **同次 diff：「Models Mythos」改名「Mythos (including Fable)」、新增 Managed Agents 連結**：均為命名／導覽調整，Managed Agents 費率仍是既載 $0.08／session-hour，非新費率
- **Team 年繳最低 20 席（2026-10-15 生效）**：小型團隊年繳前先確認席數達標；其他席位與付款摩擦見 [[entities/pricing#方案可用性與帳務摩擦]]
- **09-28 官方 Plans & Pricing 頁 Batch processing 範例模型換代**：頁面把 Batch processing 選項的示範模型從 Opus 4.8／Opus 5 換成 Sonnet 5、Fable 5；屬頁面範例更新，不代表 Batch 折扣費率本身變動（Official Docs）
- **credits 購買方式歧異（未收斂）**：官方寫「Add funds，自行輸入金額」，XenoSpectrum 則稱為固定包（$45 買 $50、$200 買 $250、$700 買 $1,000）。兩者對不上，媒體數字不採信，以官方為準
- **Pro 年繳**：$200 一次預付，折合 $17／月（來源：[claude.com/pricing](https://claude.com/pricing)，2026-08-08 查證）
- **Team／Enterprise 月費（2026-11-02 官方查證）**：Team 可混搭席位，standard $20／premium $100（年繳；月繳 $25／$125），年繳 20 席起；Enterprise $20／席年繳、20 席起，用量按 API 費率（[claude.com/pricing](https://claude.com/pricing)）
- **Free／Pro 功能組成（2026-08-12 官方查證，原文於 Max 段落截斷）**：Free 含 web 搜尋、記憶、桌面擴充、connector；Pro 另含 Claude Code／Cowork／Design／Science、無限 projects、Research、更多模型選擇、Microsoft 365 整合。此為功能清單補充，不影響上表的月費／計費規則；Max／Team／Enterprise 段落待後續查證（來源：[claude.com/pricing](https://claude.com/pricing)）
- **各方案最強「免另計費」模型（2026-07-24 起，2026-09-22 由 [[entities/opus-5-5|Opus 5.5]] 接手，Opus 5 改列 Legacy）**：Pro 免另計費最強現為 Opus 5.6（2026-12-21 上線）；旗艦 Fable 5.2 走 usage credits 額外計費（見上表）。Opus 5.5 當時同步為 Max 新預設
- **旗艦分界同時適用 Fable 5 與 5.1（2026-09-07 補列）**：07-20 生效的官方規則（Max／Team premium 週用量 50% 內免費、Pro／Team standard 走 usage credits）兩代通用；07-19 到期的免費促銷僅適用 Fable 5，5.1 上線時（見 [[entities/fable-5]]）即直接適用付費分界，無促銷期
- **Ultra（原 Max 20x）的差異不只用量**：context window、Claude Code 額度、優先排隊等有結構性差異，不只是倍數不同
- **Enterprise 附加功能**：含 Compliance API、Enterprise Gateway 等；合作分級 Select／Preferred 差異未公開。Team 方案於 2026-06-19 官方速率翻倍時同步適用
- **usage credits 僅可在網頁版開通（2026-08-11 官方查證）**：官方說明中心 usage-credits 條目載明，行動 App（iOS／Android）訂閱者無法直接於 App 內開啟 usage credits，須改至網頁版 `Settings > Usage` 操作；額度用盡後可切換按量計費（API 標準費率）不中斷服務。此為既有「credits 為 opt-in、預設關閉」規則（見上方 2026-08-08 條目）的補充限制（來源：support.claude.com usage-credits 條目，2026-08-11）
- **09-17 官方 Plans & Pricing 頁大改版**：新增 Claude Academy、Docs／Slides（beta）／Design 說明；移除舊版 token 定價與 context window 對照，均為前代模型過期資訊（Official Docs，09-17）
- **Design／Slides／Docs 是方案內含功能，沒有獨立定價（2026-10-03 官方定價頁查證）**：Pro、Max、Team、Enterprise 皆內含（Free 自 10-17 起也含，見下條）；官方未對這三項列出任何單獨費率或加購項，因此它們不會在帳單上獨立出現一列（來源：[claude.com/pricing](https://claude.com/pricing)）
- **更正（2026-10-17 官方定價頁查證）：Free 現已含 Design／Slides／Docs**：官方定價頁 Free 方案條列已新增「Claude Design, Slides, Docs」，與上方 2026-10-03 查證的「Free 不含」結論不再成立；Pro 條列仍列出相同三項，故此變動不影響付費方案（來源：[claude.com/pricing](https://claude.com/pricing)）
- 已查證（2026-10-17，[claude.com/pricing](https://claude.com/pricing)）｜**Free 不含 Opus、Pro 可用**：官方方案表 Opus 列 Free 為 No，Pro、Max 5x／20x、Team、Enterprise 皆為 Yes，與 shattered.io 的說法一致。
  - 方案表只寫 Opus、未逐版本標示；[Opus 5.5 發布稿](https://www.anthropic.com/claude-opus-5-5)（09-22）也未逐方案列出可用範圍。
  - **更正（2026-12-25 官方方案頁查證）**：本頁曾寫 Pro 在 Claude Code 用不到 Opus，是錯的。Pro 含 Opus，Claude Code 也在付費方案內。選模型見 [[topics/coding-workflow-guide#模型與 effort]]
- **同日 Cowork 與 chat 合併為單一 Claude，Docs／Slides（beta）上線**：Design 整合進對話，先在 Pro、Max 陸續開放；官方部落格公告，HN 226 分，Axios、Reuters、VentureBeat、Fortune、TechCrunch、Computerworld 等多家媒體同步報導（2026-09-17）
- **Plans & Pricing 頁新增「Claude Dashboards（beta）」（2026-10-09）**：無獨立費率，但官方說明中心載明算進方案用量上限（2026-10-11 查證），見 [[entities/claude-design]]

---

## 一小時／一個月大概多少

本頁給的是「一小時多少」，[[topics/model-comparison#同一份工作，換設定差多少]] 給的是「這一件工作多少」。

> 本表假設：**一小時 agent 工作 ＝ 50k 輸入 ＋ 15k 輸出 token ＋ 一個 session-hour**，取自官方 Managed Agents 算例。**2026-10-14 官方範例模型已從 Opus 5 換成 Opus 5.5**（WebFetch 官方定價頁逐字查證），下表數字除另註明外皆為推算，**不是實測**。資料截至 2026-11-09（Fable 行改用 5.2 牌價；Managed Agents 為 beta，須 beta header）。

| 模型 | 一小時 | 一個月（每天 4 小時 × 22 天） | 這個數字哪來的 |
|------|--------|------|------|
| Opus 5.5（5.6 同價） | 約 $0.58 | 約 $51 | **官方算例逐字確認**（input $0.20＋output $0.30＋session-hour $0.08，2026-10-14 WebFetch 查證）|
| Fable 5.2（2026-11-09 取代 5.1 為旗艦） | 約 $1.08 | 約 $95 | 推算（$8/$40 牌價代入同一 token 量；5.1 同算式為 $1.33／$117，已被取代）|
| Sonnet 5.6（5.5、5 同價）| 約 $0.33 | 約 $29 | 推算（$2/$10 牌價代入同一 token 量）|

**已查證的官方新數字（2026-10-14，WebFetch 逐字核對官方定價頁）**：官方算例確認無快取情境總成本為 **$0.58**（input $0.20＋output $0.30＋session-hour $0.08），40k／50k 輸入走快取情境下總成本為 **$0.428**（uncached input $0.04＋cache read $0.008＋output $0.30＋session-hour $0.08），兩者皆較 Opus 5 時代同情境下降：Opus 5 無快取 $0.705、快取 $0.525（已被取代，供對照）。

**$100 買得到多少 API 用量**：以上表口徑（透過 Managed Agents 跑），$100 約等於 Fable 5.2 的 **93 小時**、Opus 5.5 的 **172 小時**；直接呼叫 API 沒有 $0.08 的 session-hour，同一份工作量約 **100 小時**與 **200 小時**（Fable 5.1 時代為 75／80 小時，已被 5.2 取代）。**這不是「訂閱划不划算」的答案**——Max 的 $100 買的是週配額，其中旗艦（Fable 5）只能用到週用量的 50%，超出後一樣按 API 費率扣 usage credits（見上方「我的方案現在有什麼」）。兩種貨幣不可直接相除。

**這個表沒告訴你什麼**

- **你的實際 token 量不會是 50k／15k**。要估自己的，先用 `count_tokens` 量一次真實的 prompt，再照上表比例縮放。
- **一整個月的真實落差有人量過，數字比這裡大得多**：訂閱與純 API 之間最高 40 倍，具名企業案例與方法論見 [[topics/enterprise-cost-management]]，本頁不重複列。
- **上表沒有算乘數**。快取命中、Batch、資料落地都會再乘一次，見下方「通路與乘數」。
- **換一個模型跑同一件工作差多少**（含 tokenizer 換代讓同一段文字多產生約 30% token）不在本頁，見 [[topics/model-comparison#同一份工作，換設定差多少]]。

---

## 模型 API 定價現況

| 模型 | Input / Output per Mtok | 備注 |
|------|------|------|
| Claude Opus 5.6 | **$4 / $20**（與前代相同，Simon Willison 確認，2026-12-21） | 2026-12-21 發布，能力見 [[entities/opus-5-6]]；Fast mode 可用通路含 Google Cloud（Anthropic 代管），逐字牌價未附（官方定價文件 diff，2026-12-22） |
| Claude Opus 5.5 | **$4 / $20** | 2026-09-22 發布，較 Opus 5 執行成本省 40%；快取讀取 5%（$0.20/Mtok），Batch 5 折。Opus 5、Fable 5 列為 legacy（[官方](https://www.anthropic.com/claude-opus-5-5)） |
| Claude Sonnet 5.6 | **$2 / $10**（沿用 5.5） | 2026-12-21 發布；快取讀取 $0.10/Mtok，Batch 五折（官方模型頁，2026-12-23 查證，出處見 [[entities/sonnet-5-6]]） |
| Claude Sonnet 5.5 | **$2 / $10** | 2026-09-28 上線；`sonnet` 別名已改指 5.6；支援 1M context，快取讀取 $0.10/Mtok；Batch 半價 $1／$5，無方案分層（10-17 [官方定價文件](https://platform.claude.com/docs/en/about-claude/pricing)查證） |
| Claude Sonnet 5 | $2 / $10 | **標準定價**：$2/$10 永久化（2026-08-10）；2026-09-28 起預設改為 Sonnet 5.5（同價），Sonnet 5 仍可用 |
| Claude Fable 5.2 | **$8 / $40** | 2026-11-09 發布，較 5.1 降兩成；快取命中 ×0.025（$0.20/Mtok）；Fast mode 另計見下方細節區。Mythos 5.2 同價，僅限授權機構（[官方](https://www.anthropic.com/claude-fable-and-mythos-5-2)） |
| Claude Fable 5.1 | $10 / $50 | 已被 5.2 取代為旗艦；快取命中 ×0.025，Batch $5/$25。Mythos 5.1 同價但僅限授權機構 |
| Claude Fable 5 | $10 / $50 | Pro／Team standard 走此費率以 usage credits 計費；Max／Team premium 為標配（週用量 50% 內）。訂閱端分界見上方「我的方案現在有什麼」|
| Claude Opus 5 | **$5 / $25** | 官方文件逐字確認，與 Opus 4.8 相同；Fast mode 另計 $10/$50 |
| Claude Opus 4.8 | **$5 / $25** | 官方載明 Opus 5 定價「unchanged from Claude Opus 4.8」；2026-07-24 起次旗艦地位被 Opus 5 取代，各平台仍可用 |
| Claude Sonnet 4.6 | **$3 / $15** | 前代 Sonnet，官方列為 legacy 仍可用；1M context / 128k 輸出。（Sonnet 5 原訂 8/31 後回到此價位的計畫已取消）|
| Claude Haiku 5.5 | **$0.10 / $0.50**（≤100K）；$0.50 / $2.50（>100K） | 陣容最低價；依 prompt 長度分兩檔，快取命中 $0.01／$0.05（2026-11-02 官方查證）；細節見 [[entities/haiku-5-5#實付成本]] |
| Claude Haiku 4.5 | **$1 / $5** | 200K context / 64k 輸出（非 1M，與其餘四者不同）。適合高頻批量與延遲敏感的 sub-agent |

**官方「如何選模型」建議改向先用 Opus、再降 effort level（2026-12-11 首見，2026-12-26 複查已換代）**：API 定價文件「Use appropriate models」段落現寫「多數工作負載先用 Claude **Opus 5.6**，再試較低 effort level 或較低成本的 **Sonnet 5.6／Haiku 5.5**，並比較每件完成工作的成本」，12-11 首見時寫的是 5.5 世代，12-21 發布 5.6 後官方已同步換代（[官方定價頁](https://platform.claude.com/docs/en/about-claude/pricing)，2026-12-26 查證）；舊版「簡單任務用 Haiku、多數生產工作用 Sonnet、最複雜用 Opus」已移除。

**Opus 5.5「省 40%」與「省 60%」不是同一個比較（2026-09-23）**：官方「40%」比的是 Opus 5.5 對 Opus 5 的執行成本（$5/$25 → $4/$20）；VentureBeat 報導的「60%」比的是 Opus 5.5 對 Fable 5.1 的 API 定價（$10/$50 → $4/$20）。兩者基準模型不同，不可互換引用。

**Opus 5 定價「歧異」已解消（2026-08-08 官方查證）**：官方文件載明 **$5 / $25 per Mtok，「unchanged from Claude Opus 4.8」**。此前兩種說法其實同時成立——「為 Fable 5 的一半」（$5 vs $10）與 MarkTechPost「維持原 Opus 定價」（與 4.8 相同）是同一組數字的兩個對照對象。Fast mode 另計 **$10 / $50**（可用通路與研究預覽狀態見「通路與乘數」乘數細節）（來源：[What's new in Claude Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5)）。能力細節見 [[entities/opus-5]]、[[topics/model-comparison]]。

**本表數字之官方查證（2026-08-20）**：Fable 5 $10/$50、Opus 5 與 Opus 4.8 $5/$25、Sonnet 5 $2/$10、Sonnet 4.6 $3/$15、Haiku 4.5 $1/$5，均與官方模型總覽頁一致（[Models overview](https://platform.claude.com/docs/en/about-claude/models/overview)，2026-08-20 查證）。**（2026-08-28 更正）** 此註原寫「8/31 之後的 $3/$15 走向待定」——該說法在寫下時就已過期：官方早於 **2026-08-10** 宣布 $2/$10 永久化、9/1 漲價取消。已無到期日可等。

**Fable 5.1／Mythos 5.1 快取費率新增（2026-09-02）**：官方定價文件載明兩版本的快取讀取／刷新費率為**標準輸入價的 0.025 倍**（標準快取命中乘數為 0.1 倍，見下方「通路與乘數」），長對話快取成本較前代最多省 75%。**（2026-09-03 更正）** 官方[定價頁](https://platform.claude.com/docs/en/about-claude/pricing)已載兩版本基礎定價 **$10 / $50 per Mtok**（與 Fable 5／Mythos 5 相同；Batch $5 / $25），上表已補列；長脈絡仍不加價、tokenizer 仍為 Claude 4.7 起導入的版本（尚無新世代 tokenizer 公告）。版本能力見 [[entities/fable-5]]。

**Fable 5.2／Mythos 5.2 發布，牌價降兩成（2026-11-09）**：官方公告 Fable 5.2、Mythos 5.2，牌價 $8/$40 per Mtok（前代 Fable 5.1／Mythos 5.1 為 $10/$50）；同日官方 [API 定價文件](https://platform.claude.com/docs/en/about-claude/pricing) diff 確認快取讀取費率沿用 ×0.025（Fable 5.1／5.2、Mythos 5.1／5.2 四版本皆適用），較其餘模型 ×0.1 更低。模型能力面見 [[entities/fable-5]]；本表已更新。

**Sonnet 4.5 官方退役日 2026-11-30（2026-10-05，已查證）**：dev.to 報導 Sonnet 5.5 於 Terminal-Bench 4.0 拿下 70.6% 分、牌價為 Opus 5.5 一半（$2/$10 per Mtok，與本表既有 Sonnet 5.5 牌價一致），同篇稱 Sonnet 4.5 將於 **2026-11-30** 退役——**經官方[模型棄用頁](https://platform.claude.com/docs/en/about-claude/model-deprecations)查證，此日期正確**：`claude-sonnet-4-5-20250929` 於 09-30 公告棄用、11-30 退役，建議遷移至 `claude-sonnet-5-5`；此日期適用 Claude API、AWS 上的 Claude Platform、Microsoft Foundry，Bedrock、Google Cloud 等夥伴平台另訂自己的生命週期時程，退役日可能不同。

> 模型能力與**同一份工作的實付換算**見 [[topics/model-comparison]]；此表只列牌價。
> **tokenizer 換代讓成本比較變難的具體數字**（約 +30% token）見 [[topics/model-comparison#同一份工作，換設定差多少]]，本頁不重複列。

---

## 還沒確定的計費變動

**下列各項尚無官方一手文件可寫進「當前生效的計費規則」；查證屬實就移出、寫進它的家，經過見 [[entities/pricing-history]]。**

| 項目 | 現況 | 下一個時點 |
|------|------|-----------|
| Claude Code Code Mode（原稱「隱藏實驗模式」）延長用量上限 | 官方文件只載開法與開關，未寫節省幅度；實測數字僅 XDA 單一作者，見 [[feature-radar]] | 官方節省幅度，或第二來源實測 |
| 是否新增訂閱留存優惠應對競品追近 | 單一來源（Startup Fortune，2026-10-15）稱官方「現在付費留住訂閱者」，具體機制、金額與適用方案均未見，僅標題可用 | 官方公告或第二來源佐證 |
| 拒答計費的類別清單 | 官方已載現行三類，但稱可能隨誤判率調整 | 下次官方文件改版 |
| Claude Code Code Review GA 附帶 $50,000 美元點數方案 | 媒體稱 Code Review 2026-10-15 轉 GA 附帶 $50,000 點數方案；2026-10-16 查證官方 code-review／code-review-costs 頁僅載計費機制，均未提及此點數方案 | 官方點數方案細節公告 |
| IPO 相關成本是否會以非調漲牌價的方式轉嫁到帳單 | 🔎 **查無官方**（標 2026-12-16｜查 TheStreet、Claude bill｜複 2027-02-02）｜官方未提此事 | 官方公告牌價以外的計費變動 |

**IPO 與帳單**：[TheStreet](https://www.thestreet.com/investing/anthropics-ipo-could-raise-your-claude-bill-without-a-price-hike) 稱每 token 單價下降時總帳單未必同步下降，長任務與 token 計法是來源（媒體評論，僅見搜尋摘要）；2027-01-02 搜尋官方域未見相關說法。

**Code Review 實際怎麼計費**：官方費用頁只給估算與封頂方法、沒有單次價格，整理見 [[topics/enterprise-cost-management#LLM code review 一次多少錢：官方給的是估法，不是單價]]。

---

## 當前生效的計費規則

計費事故與爭議見下方「事故現在還在發生嗎」。

%% 維運備忘：一條一規則，附來源日期；失效規則移除 %%

### 訂閱額度與上限

- **Enterprise 的 Auto 模型路由（beta）官方不主打省錢**：官方稱整體費用約打平、因組織而異；原本預設小模型的組織略增（[發布文](https://claude.com/resources/articles/auto-model-router)，2027-01-02 查證）
  - **選型與範圍**：在 Opus、Sonnet、Haiku 間挑、一律用各家族最新版、清單不可設定；不含 Claude Code；零資料保留、HIPAA 設定、自管金鑰組織不提供（同下方說明中心，2027-01-02 查證）
  - **計費與讀取範圍**：按所選模型標準價、路由不另收費；最多讀首則訊息 2,000 字元加附件類型（[說明中心](https://support.claude.com/en/articles/18415222-model-router-in-unified-claude-beta)，2027-01-02 查證）
- **✅ 2026-12-23 官方文件 diff｜部分 Team 方案新增團隊共用的每日／每週總量上限**：團隊總量用完，開著 usage credits 的團隊改扣額度，否則要等額度重置——即使成員個人額度還有剩；哪些 Team 方案適用未載（[How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)，diff，2026-12-23）
- **✅ 2026-12-22 官方文件 diff｜「Holiday 2026 usage promotion」正式寫入說明中心**：兩份官方文件同日新增同名段落，確認 2x 用量＋一次免費配額重置促銷已生效、非謠傳；完整規則見 [[entities/pricing-history#定價與促銷（模型定價、方案設計）]]（diff，2026-12-22）
  - ❓ **待查證**（標 2026-12-22｜查 Holiday 2026 usage promotion、促銷但書）｜**促銷但書內容**：僅見段落標題，Notebookcheck 標題稱「有但書」，具體條件未見
- **2026-12-20 官方說明中心 diff 偵測｜新增「What is the Ultra plan?」段落、移除 Fable 5.2 上市優惠段落**：查證確認新段落僅連結既有 Ultra 說明頁，非新規則（詳見上方 callout）（[說明中心](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)，diff，2026-12-20）
- **✅ 2026-12-19 官方說明中心 diff 偵測｜撞上限後選項更新**：升級方案新上限立即生效；開 usage credits 可不中斷繼續用；撞週限時 Claude Duet 晨間簡報與 check-in 暫停（恢復條件未完整載明）（[說明中心](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)，diff，2026-12-19）
- **Whiteboards／Sheets（beta）算進你原有的方案用量，沒有獨立配額**（官方說明中心 [Artifacts admin guide](https://support.claude.com/en/articles/16994751-artifacts-admin-guide-for-team-and-enterprise-plans)、[Whiteboards](https://support.claude.com/en/articles/18324319-get-started-with-claude-whiteboards)，2026-11-14 查證）：
  - **吃哪份額度**：artifacts 走使用者既有上限，與 Claude 其他功能及 Claude Code 共用，無另計費
  - **Team／席次制 Enterprise**：由席次額度扣，管理員可加購 usage credits；用量制 Enterprise 按標準 API 費率計，受支出上限約束
  - **分享不另收**：分享 artifact 對寄件者免費，用量算在各接收者自己的方案上
  - **唯一例外**：Claude Meetings 通話中建立的 artifact 至 **2027-02-10** 前免費（[官方說明](https://claude.com/resources/articles/claude-meetings)）
  - **方案範圍**：Pro／Max／Ultra／Team／Enterprise 的 beta；Team 預設開啟，Enterprise 需管理員開啟
- **✅ 2026-09-14 已生效（官方文件確認）｜標準週配額永久調高 25%，但取消 +50% 加成 → 相較「加成期間」水位實際減少約 17%**：官方公告（Bluesky @anthropicbot，2026-08-29）自 2026-09-14 起將 Claude Code 標準週配額**永久**調高 **25%**，適用 **Pro、Max、Team 與座位制 Enterprise**；上方 +50% 促銷 09-13 屆滿後由本規則接手，不留缺口。換算 `1.25 ÷ 1.50 ≈ 0.833`——09-14 起實際可用週配額約為加成期間的 83%，**減少約 17%**（BleepingComputer〈Anthropic is cutting Claude Code's current weekly limits by 17 percent〉即以此為框架）。**你該做的事**：工作流若貼近週配額上限，09-14 起應預期可用量下降，評估調整用量節奏或方案層級（來源：[Bluesky @anthropicbot](https://bsky.app/profile/anthropicbot.bsky.social/post/3muaaxs5nx424)、[BleepingComputer](https://www.bleepingcomputer.com/news/artificial-intelligence/anthropic-is-cutting-claude-codes-current-weekly-limits-by-17-percent/)，2026-08-29）
- **✅ 2026-07-20 生效｜旗艦模型的訂閱分界（官方文件已確認）**：Max 方案、Team premium seats、舊制席位制 Enterprise premium seats — Fable 5 為標配，可用至多**每週用量上限的 50%**，不額外收費；Pro 方案、Team standard seats、Enterprise standard seats — Fable 5 **不計入方案用量**，需以 usage credits 按 API 費率（$10/$50 per Mtok）付費。合格 Pro 與 Team standard seats 另有**一次性過渡 credit $100**（Team 每 standard seat $100、每組織上限 $2,500），領取窗已於 2026-08-02 關閉、已領 credits 於 2026-09-17 到期，且可用於任何模型（[官方促銷條目](https://support.claude.com/en/articles/15862783)，2026-08-22 查證）。先前將 Fable 5 納入方案週用量的促銷結束於 2026-07-19 23:59:59 PT（來源：[Claude Fable 5 on your plan](https://support.claude.com/en/articles/15424964-claude-fable-5-on-your-plan)，2026-08-08 查證）
- **✅ 五小時 session 額度用盡時的「收尾」寬限（官方文件逐字查證，2026-10-22）**：回應進行中碰到上限會短暫繼續做完這一步、不停在半途，介面顯示「wrapping up」；寬限**小且有上限**，只蓋進行中的回應，上限後才送的新訊息不適用，功能仍逐步推出中（來源：[Pro/Max 方案用 Claude Code](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan)，2026-10-22 查證）
- **✅ 用量上限重置（官方，2026-11-14 查證）**：[Opus 5.5 發布稿](https://www.anthropic.com/news/claude-opus-5-5)（2026-09-22）稱提高 Pro／Max／Team／seat-based Enterprise 的五小時上限，並給訂閱用戶一次可存著用的限額重置。
  - 用法見 [What is a limit reset?](https://support.claude.com/en/articles/17007452-what-is-a-limit-reset)：`Settings > Usage` 按 Reset for free；到期日列在該筆優惠上；Claude Code 終端機／IDE 內無此按鈕。
  - **降級或取消**（12-27 查證）：生效後未用的重置在 Free 或較低方案不能用；到期前回到原方案或更高方案，也不保證拿回。用掉後不能復原。
  - **假期券期限**（12-27 查證）：12-24 23:59 PT 前要用掉，改用較小方案即不能用，進出 Team 或方案中斷後重買可能失去（[假期促銷說明](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)）。
  - **未用就消失的回報**：見 [[entities/pricing-incidents#還在發生的事故]]。
- **訂閱配額制維持**：原定 2026-06-15 生效的 Agent SDK／`claude -p` 計費切割已於 2026-06-16 暫停，重新推行時間未定；Agent SDK、`claude -p`、第三方 Agent SDK app 用量持續計入訂閱配額，無需額外信用池（來源：2026-06-16、2026-06-18 DevOps.com）
- **Max 用量上限爭議進入司法程序**：2026-06-16 集體訴訟指控 Max 5x／Max 20x 實際限制遠低於廣告宣稱（Max 20x 實測僅 Pro 的 6–8 倍），訴訟結果將影響方案信任度與可能的退款／調整義務（來源：2026-06-16 CNET、Decrypt）

### 超額付費與退款

- **✅ 2026-12-23 官方文件 diff｜改用方案額度後，用量用盡不再跳「改用 API credits」提示**：原開著備援 usage credits 的 Pro／Max 用戶額度用完不再被問要不要切 API 計費，原本就開著者不受影響；只想用方案額度者到 `Settings > Usage` 自行關閉（[Pro/Max 方案用 Claude Code](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan)，diff，2026-12-23）
- **✅ 2026-12-23 官方文件 diff｜直接購買的 usage credits 三情境可退款，更正 2026-11-11「一律不可退款」**：升級 Team、Bring what you can 併入組織、或 Start fresh 結清帳號可退款；一般取消訂閱或刪除帳戶仍不退費、刪除帳戶沒收剩餘額度不變（[Manage usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans)，diff，2026-12-23）
- **✅ 2026-11-11 官方 usage credits 說明頁｜購買一律不可退款**：新增「Refunds」節，載明 usage credits 購買不可退款，含取消訂閱或刪除帳戶；剩餘額度在刪除帳戶時作廢。細節見 [[entities/pricing-history]]（來源：[Manage usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans)，diff 偵測，2026-11-11）
  - **後續（2026-12-23）**：直接購買的 credits 在升級 Team／併入組織／Start fresh 時例外可退款，見上方 2026-12-23 條
- **✅ 2026-11-07 官方 usage credits 說明頁改版｜刪除帳戶即沒收剩餘額度**：新增帳戶刪除不退 usage credits 規則；auto-reload 改寫為「餘額低於門檻自動加購」。細節見 [[entities/pricing-history]]（來源：[Manage usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans)，2026-11-07）
- **usage credits 到期規則（官方說明中心 [Manage usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans)，2026-11-14 查證）**：**2026-12-07 之前買的不會到期**；該日起買的在購買日後 **12 個月**到期，到期未用的從餘額移除
  - **地區例外（2026-12-12 查證）**：[Consumer Credit Terms §B.2](https://www.anthropic.com/legal/consumer-credit-terms) 載明**居住日本者 2026-09-10 起購買的 usage credits 於購買日後 6 個月到期**（早於全球 12 個月規則）；加拿大、台灣居民的 credits 不到期。說明中心頁面本身僅寫「部分國家到期日不同」，未點名國家
- **⚠️ usage credits 開啟後，方案用量上限不再是硬停止**：credits 為 opt-in、預設關閉，於 `Settings > Usage` 開關，可設 auto-reload（每日兌換上限 $2,000）。開啟後 Claude 會在額度用盡後繼續回答並從 credits 扣款，體感與額度內無異，但每則超額回應皆計費——靠方案硬上限控管支出者需主動確認此開關（來源：[Manage usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans)，2026-08-08 查證）
- **（2026-10-09 更新）** 官方同批改版拿掉「過渡到 API 額度計費需使用者明確同意」與「購買用量包」措辭，見 [[entities/pricing-history]] 10-09 條
- **✅ usage credits 說明頁現行版只有 9 節（官方文件，2026-10-04 查證）**：是什麼、怎麼運作、啟用、設上限、定價、管理、省錢提示、與其他功能的互動、FAQ（[Manage usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans)）
- 上條已移除：「How do I pay for my Claude API usage?」、Public Sector FAQs、usage analytics 三段；日報 09-28／10-01 偵測到的異動屬實
- **1M context window 觸發獨立 API 計費通道**：即使儀表板顯示 0% 訂閱用量，1M context window 仍會產生額外費用（實例：2026-05-11 用戶 0% 用量下遭收取 $3.37 Extra Usage）。

### 方案價格與企業管理

- **✅ 2026-12-18 Claude Changelog｜Project tags 轉為正式發布（GA）**：符合資格的 Enterprise 組織可依既有代碼標記 project、對話與 session 並依標籤看多數花費；資格門檻與涵蓋範圍未載（[Claude Changelog](https://claude.com/changelog/project-tags-is-now-generally-available)）
- **✅ 2026-12-18 Claude Changelog｜Claude for Government 新增用量與預估花費檢視（beta）**：組織擁有者可開 Breakdown 分頁依成員、產品、模型細看並下載 CSV，同樣數字也可經 Analytics API（beta）拉出；功能免費，純可視化工具（[Claude Changelog](https://claude.com/changelog/government-usage-and-spend-views)）
- **✅ 2026-12-14 Claude Changelog｜Tags 擴大至 chat、Claude Code session 與 Cowork task（beta），不再限專案**：於訊息框 + > Tags 或打 `/tags` 加成本代碼（如 CC-1042），Enterprise 管理員可依標籤查各項工作花費，延續 11-08 僅專案可標的規則（[Claude Changelog](https://claude.com/changelog/tags-on-chats-and-sessions-beta)）
- **✅ 2026-12-10 Claude Changelog｜Project tags 開放 Admin API 管理（beta）**：Enterprise 組織可用自己的系統設定 claude.ai 專案的 tag，不必人工操作，依既有成本中心或 client-matter 代碼分組用量與成本報表（[Claude Changelog](https://claude.com/changelog/project-tags-admin-api-beta)）
- **✅ 2026-11-08 Help Center release notes｜Enterprise 新增收費代碼標記＋成本代碼追蹤（beta）**：專案可標既有收費代碼（charge code）／client-matter；另可依成本代碼（cost code）追蹤花費。操作細節未見完整說明（來源：Help Center release notes，連結待補，查證 2026-11-08）
- **✅ 2026-10-30 官方定價頁新增｜Enterprise／API 可依用量與承諾支出談客製折扣**：官方 Plans & Pricing 頁新增問答，載明 Enterprise 與 API 定價可依用量與承諾支出（committed-spend）客製化、提供數量折扣；具體折扣門檻與幅度未公開，需洽業務（來源：[claude.com/pricing](https://claude.com/pricing)，diff 偵測，2026-10-30）
- **✅ 2026-10-15 生效｜Team 方案年繳新增 20 席下限**：官方「方案與定價」頁將 Team annual billing 條件新增「20 seat minimum」，此前無此門檻（來源：[claude.com/pricing](https://claude.com/pricing)，diff 偵測，2026-10-15）
- **企業支出控管功能上線（2026-07-04）**：具體控管粒度（部門／團隊層級、per-user、即時警報）尚未公開（來源：2026-07-04 Tech Times）
- **印度盧比在地化定價生效（2026-07-13）**：Pro 方案 **Rs 2,000／月**，為美國以外最大市場首次官方在地化定價；Max／Team／Enterprise 是否同步在地化未見報導（來源：2026-07-13～14 TechCrunch、NDTV、Times of India、bestmediainfo.com）

### API 與內建工具

- **✅ 2026-12-20 查證｜Claude Code 提示快取預設時長依付款方式而不同，停頓超過就要重建快取**：主對話在訂閱額度內預設 1 小時；用 API key、雲端供應商或動用 usage credits 時預設 5 分鐘（[官方 prompt-caching 文件](https://code.claude.com/docs/en/prompt-caching)，2026-12-20）
  - **怎麼延長**：API key 使用者可設 `promptCacheTtl` 為 `1h`（需 v2.1.242 以上，快取寫入費率較高），或用環境變數 `CLAUDE_CODE_PROMPT_CACHE_TTL`；子 agent 的快取時長另有設定，見 [[entities/claude-code-known-issues]]
  - **規模只有單一廠商數字**：LLM 閘道商 Requesty 稱 30 天 coding agent 流量中，停頓後重建快取占 Claude 帳單 23.1%、GPT 為 9.3%；8 分鐘停頓讓 21 萬 token 的 Opus 5.5 對話由 $0.04 讀取變 $1.05 寫入（[Requesty](https://www.requesty.ai/blog/claude-5-minute-prompt-cache)，2026-12-01，未獨立複現）
- **✅ 2026-11-17 Linked Billing 公開測試上線**：第三方 app 的客戶可用自己的 Claude organization 付該 app 的 API 用量；SDK 同步支援，Railway、Harness（Cosmos）同日宣布採用（來源：[release notes](https://platform.claude.com/docs/en/release-notes/api)、[billing connections](https://platform.claude.com/docs/en/manage-claude/oauth-apps/organization-billing-connections)，查證 2026-11-17）：
  - **流程**：客戶連結 organization 到你的 app → 你每次請求設 `billing_policy.bill_to`：`"user_profile"` 由客戶付、`"self"`／留空由你付 → 客戶在 Console 自設月度上限或解除連結
  - **限制**：客戶須直接付費 Anthropic（非雲端市集／僅訂閱制），否則 `403`；扣不到客戶款時 API 拒絕該請求、不轉嫁你；額度不足回 `402`
  - **另有限制（[官方 linked-billing 頁](https://platform.claude.com/docs/en/manage-claude/oauth-apps/linked-billing)，2026-12-05）**：僅 `/v1/messages`、`/v1/chat/completions` 可記帳給客戶；Message Batches、Managed Agents 不行
    - Max／Ultra／Team 隨附月度 API 點數與合作夥伴／VC／新創點數不能抵付；你自己的用量層級月上限仍適用；header `user-profiles-billing-2026-10-01`
  - **費用**：🔎 **查無官方**（標 2026-11-17｜查 billing_policy、Linked Billing｜複 2027-01-16）｜**額外平台費**：2026-12-05 查 linked-billing 頁與 [Beta Terms](https://www.anthropic.com/legal/linked-billing-terms)，均未載平台費或抽成；客戶用量依客戶自己的費率向客戶計費
    - 2026-12-19 再讀官方 [Linked billing 頁](https://platform.claude.com/docs/en/manage-claude/oauth-apps/linked-billing)：「at Acme's own rates」計費，仍無平台費或抽成字樣
    - **更正**先前「你的用量報表不計入客戶付的請求」：條款載 Anthropic「可能以牌價向你回報」Linked Usage，官方未保證排除，口徑實測前勿假設
- **✅ 2026-11-06 官方定價文件新增｜web search 用量計費規則補充**：每次 web search 使用只算一次，不論回傳結果數；執行過程中出錯的 web search 不計入用量。同批自頁面移除 Claude Haiku 3.5 定價列（來源：[官方定價文件](https://platform.claude.com/docs/en/about-claude/pricing)，diff 偵測，2026-11-06）
- **✅ 2026-10-16 查證｜Fast mode 不再標記「research preview」**：官方定價頁拿掉「in research preview」字樣，價格數字不變（來源：[官方定價頁](https://platform.claude.com/docs/en/about-claude/pricing)，diff 偵測）
- **✅ 2026-09-19 生效｜Auto mode 改用 server-side classifier，分類器耗用不計費**：適用 Claude API、Enterprise，以及 Bedrock／Vertex／Foundry／閘道器用戶；可設 `CLAUDE_CODE_AUTO_MODE_SERVER=0` 退回舊行為（來源：[v2.1.278](https://github.com/anthropics/claude-code/releases/tag/v2.1.278)，2026-09-19）
- **✅ 官方文件新增說明（2026-10-11）｜server-side classifier 檢查未送達時改計入用量**：常見因中間 LLM gateway／proxy 剝除請求；Pro、Max、Team 直連 API 不受影響（來源：[文件索引](https://code.claude.com/docs/llms.txt)，2026-10-11）
- **✅ 安全分類器拒答的計費（官方文件，2026-10-04 查證）**：適用 Fable 5.1／Fable 5／Opus 5.5／Opus 5／Sonnet 5.5，拒答回 `stop_reason: "refusal"`（[Refusals and fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)「How refusals are billed」）
- 上條計費範圍：輸出前的拒答**只有 `bio`、`frontier_llm`、`reasoning_extraction` 三類計費**，`cyber`、`general_harms` 不計；串流途中拒答計已送出的輸入與輸出——證實 09-27 MIXED「五類中三類收費」的標題
- 上條 fallback：觸發的拒答若屬計費類或發生在串流中也照計，Fallback credit 可補償重複的 prompt cache 成本；適用 Claude API、Bedrock、Claude Platform on AWS、Google Cloud、Microsoft Foundry
- 上條類別清單官方稱可能隨 Anthropic 量測誤判率調整，現行三類不是定案
- **`ANTHROPIC_API_KEY` 環境變數陷阱**：雲端環境（CI/CD、Docker、K8s）若設置此環境變數，所有 Claude Code 呼叫自動改走 API 計費通道而非訂閱配額（來源：2026-04-30）；2026-10-02 另有設定後被擋下的回報，見 [[entities/pricing-incidents]] 10-02 條
- **✅ 內建工具的計費（官方定價頁，2026-09-06 查證）**：程式碼執行每月 1,550 小時免費，超出後 $0.05／小時；網頁搜尋 $10／1,000 次；網頁擷取免費
- **✅ 2026-12-05 官方定價文件核對｜web search 仍 $10／1,000 次，未被移除；Managed Agents 與各通路乘數規則並存**：web search 仍「$10 USD per 1,000 searches」；Managed Agents 為 token＋session runtime（$0.08／時）（[官方定價文件](https://platform.claude.com/docs/en/about-claude/pricing)，2026-12-05）
  - Google Cloud（Google managed）與 Bedrock 指向各自雲端定價頁；區域端點加價 10%、US 限定推論 1.1 倍。與下方「通路與乘數」11-21 更正一致，該區塊無須改

### Agent 產品計費

- **✅ 2026-12-02 官方定價文件新增說明｜Bedrock 上 Managed Agents 改由 AWS 按 session 計費，本頁規則不適用**：透過 Bedrock 跑 Managed Agents 要看 AWS 帳單，非本頁 token＋session-hour 規則（[官方定價文件](https://platform.claude.com/docs/en/about-claude/pricing)，diff 偵測，12-02）
- **✅ 2026-11-23 Claude Ship 三個 PR agent 按 token 扣組織 usage credits，不含在方案用量內**：Approvals observe 模式也計費；開之前先設 PR Steward 花費上限。見 [[entities/claude-ship#收費]]（[官方](https://code.claude.com/docs/en/claude-ship)，11-29）
- **✅ 2026-09-19 生效｜Claude Code Projects：工作與計費事項可並行**：專案內處理計費相關事項不再阻擋工作進行，兩者可同時進行；具體涵蓋範圍未見官方文件細節（來源：The Register，2026-09-19）
- **✅ Managed Agents 計費＝token＋session runtime（官方定價頁，2026-09-06 查證）**：token 依模型牌價（快取乘數、web search $10／1,000 次、`inference_geo` 1.1×、fast mode 溢價皆照 API 規則）；runtime **$0.08／session-hour**，只計 `running`
- 上條來源：[Managed Agents pricing](https://platform.claude.com/docs/en/about-claude/pricing#claude-managed-agents-pricing)；`idle`／`rescheduling`／`terminated` 不計時，毫秒計量
- **自架版 Managed Agents 不公開定價（官方 API 定價頁，2026-11-12 新增）**：頁面寫請洽 Anthropic 客戶團隊；上條 $0.08／session-hour 是否適用自架版未載
- **Managed Agents 不適用 Batch 折扣**；partner 雲端自家代管定價不適用（Google Cloud／Vertex 無此產品）；runtime 取代 code execution 的 container-hour，不重複收
- **Amazon Bedrock 例外（2026-12-02 官方定價文件新增）**：Bedrock 改由 AWS 依自己的 session 制計費 Managed Agents，本頁 token＋session-hour 規則不適用
- **官方算例已換模型（2026-10-14 WebFetch 逐字查證）**：現以 Opus 5.5 為例，1 小時、50k 輸入／15k 輸出，無快取 ≈ **$0.58**、40k 輸入走快取 ≈ **$0.428**（舊版 Opus 5 同情境分別為 $0.705／$0.525，已被取代），見「一小時／一個月大概多少」表
- **Managed Agents 框架整體仍 beta**（須 `managed-agents-2026-04-01` header；[overview](https://platform.claude.com/docs/en/managed-agents/overview)，2026-09-06 查證）；選型與零件成熟度見 [[entities/managed-agents]]
- **✅ Claude Security 跑 Mythos 5＝標準 token 計費**（Enterprise 方案內，無須加購；官方 blog 2026-08-21）

> **已失效並移除的規則**：Fable 5 免費使用期（2026-07-19 到期，由上方 07-20 分界取代）；Claude Code 週用量 +50% 促銷（2026-09-13 到期，09-14 由上方永久 +25% 接手）。經過見 [[entities/pricing-history]]。

---

## 通路與乘數

上方三個區塊是**牌價**。實付金額還取決於兩件事：**走哪條通路**，以及**套了哪些乘數**——兩者都會讓帳單與牌價對不上。資料截至 **2026-12-26**（官方定價頁逐節查證）。本次只改一項——**fast mode 清單換代**：官方現列 Fable 5.2／Mythos 5.2 $16／$80、Opus 5.6／Opus 5.5 $8／$40、Opus 5 $10／$50（research preview），**Opus 4.8 已不在清單上**；Opus 5.6 的這組價目前適用於 Google Cloud（Anthropic 代管）。其餘各節（通路、快取乘數、Batch 五折、資料落地 ×1.1、長脈絡不加價、web search 每千次 $10）逐節比對後與上輪一致。

### 通路：誰定價、怎麼開票

| 通路 | 誰營運 | 誰定價 | 計費單位 | 取不到的計費手段 |
|------|--------|--------|---------|----------------|
| Claude API（第一方） | Anthropic | Anthropic | 每 Mtok | — |
| Claude Platform on AWS | Anthropic | Anthropic（標準費率） | CCU（100 CCU＝$1） | fast mode |
| Amazon Bedrock | AWS | **AWS 自訂** | AWS 服務用量 | **Batch 折扣**、beta 功能 |
| Google Cloud／Vertex AI | Google | **Google 自訂** | Google 服務用量 | 見官方平台可用性 |
| Microsoft Foundry | Anthropic | Anthropic（標準費率） | CCU | — |

**通路細節**

- **Google Cloud 兩種代管的乘數歸屬不同（2026-11-21 官方查證，原懸置題已解）**：
  - 吃 ×1.1 資料落地乘數：Claude API（第一方）、Claude Platform on AWS、Google Cloud（**Anthropic 代管**）
  - 不吃：Google Cloud（**Google 代管**）與 Amazon Bedrock——這兩條是合作方自訂的地區定價，費率查該平台自己的價目表
- **partner 通路（Bedrock、Google Cloud）的絕對數字本頁不記**——費率由該平台自訂且會各自調整，抄下來即過期。查 [Bedrock 定價](https://aws.amazon.com/bedrock/pricing/)／[Google Cloud 定價](https://cloud.google.com/vertex-ai/generative-ai/pricing#claude-models)
- **Bedrock 無 Message Batches API ⇒ 拿不到 50% 批次折扣**；亦不支援 `anthropic-beta` 標頭，compaction／context editing／task budgets 皆不可用——長脈絡的成本控制手段少一半
- **Claude Platform on AWS 組織固定於 Start 層且不自動升級**，月花費上限 $500，提額須聯繫 Anthropic 客戶代表；私有報價須在產生用量**前**接受，折扣不溯及既往
- **Claude Enterprise 經 AWS Marketplace 採購**是 claude.ai 聊天產品、不是 API 平台，於 claude.ai 管理，與上表五條通路無關
- **CCU 通路只能後付**（AWS／Foundry）：折扣不是降低單價，而是**同一筆用量換算出較少 CCU**呈現在帳單上

### 乘數：會互相疊乘

| 乘數 | 倍率 | 套用範圍 | 觸發條件 |
|------|------|---------|---------|
| 快取命中 | ×0.1（Fable 5.1／5.2、Mythos 5.1／5.2 為 **×0.025**；Opus 5.5／5.6 與 **Sonnet 5.5／5.6** 為 **×0.05**） | 讀取的 token | 命中既有快取 |
| Batch API | ×0.5 | 輸入＋輸出 | 非即時工作負載 |
| 快取寫入（5 分／1 小時） | ×1.25／×2.0 | 寫入的 token | 建立快取 |
| 資料落地 | ×1.1 | **輸入、輸出、快取讀寫全部**（Haiku 5.5 逾 10 萬 token 的高一檔價也適用） | `inference_geo:"us"`；Azure 為 US Data Zone Standard；Claude 4.6 以後 |
| 地區端點 | ×1.1 | 全部 token | Bedrock／Google Cloud 用 regional 或 multi-region 端點 |
| 長脈絡（Claude 4.6 以後） | ×1.0（**Haiku 5.5 除外**） | — | **不加價**，900k 與 9k 同費率；Haiku 5.5 不含此待遇，逾 10 萬 token 改用高一檔費率（$0.50／$2.50） |
| 長脈絡（Sonnet 4／4.5 世代） | ×2.0 輸入／×1.5 輸出 | 僅超過 200K 的請求 | 該世代 1M 為預覽功能 |
| Fast mode | Fable 5.2／Mythos 5.2 $16／$80；**Opus 5.6／Opus 5.5 $8／$40**；Opus 5 $10／$50 | 取代基準費率 | 約 2.5 倍輸出速度，**Opus 4.8 已不在官方清單**；不能與 Batch 併用；快取與資料落地乘數疊在 fast 價上；可用通路見細節區 |

**乘數細節**

- **Fast mode 擴大至 Fable 5.2（2026-11-09 官方 Plans & Pricing 頁查證）**：Fable 5.2 另計 $16／$80（2x 標準價），約 2.5 倍標準速度；此前 Fast mode 僅三款 Opus 可用，本次首度擴及非 Opus 模型。
- 同日頁面 Batch processing 示範模型同步換代（Fable 5.1→5.2、新增 Sonnet 5），屬範例更新，不代表 Batch 折扣費率（×0.5）本身變動（同 09-28 示範換代先例）。
- **會疊乘**：例如 Batch ×0.5 與資料落地 ×1.1 同時成立時兩者相乘。往下的只有快取命中與 Batch
- **Fast mode 可用在哪些通路（2026-11-21 官方查證）**：
  - Opus 5.5：第一方 API、Google Cloud（Anthropic 代管）、Azure 上的 Foundry
  - **Fable 5.2：已擴及 Google Cloud 兩種代管**（Google 代管那條由 Google 自訂價）與 Foundry 上 Anthropic 代管的部署
  - Mythos 5.2：第一方 API
  - 計價套用整個脈絡窗（含逾 20 萬 token 的請求），**不能與 Batch API 併用**
  - Opus 5 與 4.8 的 fast mode 仍是研究預覽；**Opus 4.8 的 fast mode 已於 2026-10-30 宣告淘汰、2026-11-30 移除**，之後請求會直接回錯誤、不會退回標準 Opus 4.8。
- **快取命中的特例（三檔，2026-10-10 官方查證）**：Fable 5.1／Mythos 5.1 為基準輸入價的 ×0.025（$0.25/Mtok）、**Opus 5.5 與 Sonnet 5.5** 為 ×0.05（分別 $0.20／**$0.10**/Mtok），下一條以外的其餘模型維持 ×0.1；
  - Opus 5.6、Sonnet 5.6 也是 ×0.05：由快取讀取價 $0.20／$0.10 換算，出處見 [[entities/opus-5-6]]、[[entities/sonnet-5-6]]（官方模型頁，2026-12-23 查證）
  - 快取寫入倍率（5 分 ×1.25／1 小時 ×2）三者相同（官方定價頁 Prompt caching 節）。⚠️ Sonnet 5.5 這一檔 09-26 查證時漏列，2026-10-10 依官方 models overview 與 Sonnet 5.5 模型頁補上
- **長脈絡的分界是模型世代，不是「1M」這個功能**。Claude 4.6 以後內含 1M 且不加價（官方[定價頁](https://platform.claude.com/docs/en/about-claude/pricing) Long context pricing 節）；Sonnet 4／4.5 世代的 1M 為 public preview，[AWS 公告](https://aws.amazon.com/about-aws/whats-new/2025/08/anthropic-claude-sonnet-bedrock-expanded-context-window/)明載超過 20 萬 token 的 prompt 約為兩倍輸入價、1.5 倍輸出價。**兩代混用時，兩套規則會出現在同一份帳單上**
- **診斷法**：價差只在大請求出現 → 舊世代長脈絡溢價；小請求也貴同樣比例 → 資料落地或地區端點
- 模型之間「同一份工作換個模型差多少」的換算（含 tokenizer 換代的影響）不在本頁，見 [[topics/model-comparison#同一份工作，換設定差多少]]

**Claude Managed Agents：唯一按時間計費的那一條（2026-11-21 官方定價頁查證）**

它不是單純的 token 計價，是**兩軸**：token 照上方牌價計（快取乘數照舊、session 內觸發的 web search 照樣 $10／千次、`model.speed` 設 `"fast"` 時套 fast mode 價、`model.inference_geo` 釘 `"us"` 時套 ×1.1），**另加 session runtime $0.08／session-hour**，以毫秒計、只在狀態為 `running` 時累加——`idle`（等你回話或等工具確認）、`rescheduling`、`terminated` 都不計。

- **兩個乘數在這裡不成立**：Batch 折扣不適用（session 是有狀態、互動式的，沒有批次模式）、Google 代管定價不適用（該平台無此產品）——**Amazon Bedrock 例外**：AWS 自己依 session 制計費，見「當前生效的計費規則」12-02 條
- **它取代 code execution 的容器計時**：用 Managed Agents 時不會再另外被收容器小時費
- **官方自己的試算**：Opus 5.5 跑 1 小時、5 萬輸入＋1.5 萬輸出 ＝ $0.20＋$0.30＋$0.08 ＝ **$0.58**；若 4 萬輸入是快取命中則降為 $0.428
- 自架版本（self-hosted Managed Agents）的價格官方未公開，寫明要找客戶團隊談

### 額度與通路的帳務坑

三條共同點：**帳單上的錢和你以為涵蓋它的額度不是同一個口袋**。（2026-10-11 查證）

1. **訂閱附帶的 API credits 不付 Claude Code**：claude.com/pricing 載 Max 每月 $100、Ultra（原 Max 20x）每月 $200、Team 最高 $500／月（pooled）；[官方文件](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers)（2026-10-24 查證）載 Team 每 Standard 席 $20、每 Premium 席 $100，全隊匯總池上限 $500，且明寫這些額度不能用於 Claude Code 或 Claude apps 額外用量，只能用於 API／Console。另 [Pro／Max 說明頁](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan) 10-09 改版，拿掉「改走額外計費需你明確同意」與「Buy usage bundles」段；[usage credits 說明頁](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans) 寫明須自己在 Settings > Usage 按 Enable 才開、可設每月上限、適用 Claude Code，預設值未寫。
   - **對工程師的意思**：別把「$200 額度」算進 Claude Code 的預算；Claude Code 超量要靠自己開 usage credits 並設月上限，開之前先確認上限值。

2. **經雲端市集買 Claude，帳務責任可能落在三不管**：Azure Marketplace 案（The Register 10-09）新創以為贊助額度涵蓋，收到約 $17,600 帳單，Microsoft 稱市集費用不能調、要它找 Anthropic；單一案例，細節見 [[topics/anthropic-business]]，不在此重抄。
   - **對工程師的意思**：贊助額度（如新創計畫）是否適用市集計費，用量產生**前**問清楚並書面確認；與上方「通路」表合讀——通路決定誰開票，也決定誰能調帳。

3. **Claude for Startups 的免費 Team 與 $1,000 額度已暫停**（2026-10-24 查證）：10-06 媒體稱擴大（免費一年 Team＋$1,000 額度）；[官方計畫頁](https://claude.com/programs/startups)現載「current cohort is now full」、不受理新申請，審核中的申請不再推進，頁面擷取內容未見免費 Team／$1,000 的字樣。暫停措辭與原因（低估需求、前 48 小時申請量為前五個月的 21 倍）出自 @claudeai 與 Anthropic 新創行銷主管 Sarah Wolf 的 X 貼文，本站僅見 Forbes、AI Weekly 轉述（媒體稱），未取得貼文原文；已兌換者保留，無恢復日期。官方定價頁 10-10 新增的「$100–$200/月」是 Max 每月 API credits，與暫停無關（見第 1 條）。脈絡見 [[entities/pricing-history|沿革頁]] 10-06／10-10 條。
   - **對工程師的意思**：申請或規劃以此額度為預算前，別當成既定福利；以官方計畫頁當下條款為準，查證前不要據此排預算。

### 方案可用性與帳務摩擦

**這一節彙整「拿得到方案、付得出錢」的門檻與摩擦；各項細節的家在連結處，此處只留一行結論。**

- **API 蒸餾指控爭議**：開發者稱遭 Anthropic 指控透過 API 蒸餾模型、須 24 小時內自證未訓練自有模型；自動化回歸測試呼叫模式可能觸發誤判（Hacker News，2026-11-24，匿名案例未獲證實）。
- **升級付款失敗**：Max 5x 升 20x 每次付款皆失敗、客服未回應（#56281，2026-10-24），延續 08-02 的 #55266；升級成功者的額度仍按 5x 速率消耗（#79773，10-21）。事件本文見 [[entities/pricing-incidents#事故與爭議（誤扣費、靜默計費改動、帳號安全）]]。
- **席位下限**：Team 年繳最低 20 席（2026-10-15 生效，規則本文見「當前生效的計費規則」同日條）。
- **Schwab 通路席位下限**：另有一條不同的 20 席企業採購下限，約 1.1 萬家、佔近 1.7 萬家 RIA 的小型事務所常不足 20 位顧問而被擋在門外（RIABiz，2026-10-24）；通路背景見 [[topics/anthropic-business]]。兩條下限互不相干，勿合併計算。
  - 2026-11-08 查 [InvestmentNews](https://www.investmentnews.com/transformation/schwab-offers-4800-credit-to-cover-claude-enterprise-seat-cost-for-rias/268779)：20 席是 Anthropic 企業方案的最低席位，不是 Schwab 追加；Schwab 另提供 4,800 美元額度，限新簽企業方案者、11 月 30 日止；生效時間未載。
- **轉售商封禁範圍**：API 轉售／代理商現可單獨封禁違規終端客戶，不必停用整個轉售商帳號（MIXED Reality News，2026-10-21；生效時間、適用範圍、官方公告均未見，僅標題可用）。降低通路業者因單一客戶違規被牽連的風險（推論）。

---

## 事故現在還在發生嗎

額度掉得快、帳單對不上，先分清楚懷疑的是哪一種，再往對的頁走：

| 你懷疑的是 | 去哪頁 | 那裡答什麼 |
|---|---|---|
| 計費事故：官方認了沒、現在還在不在 | [[entities/pricing-incidents#還在發生的事故]] | 一事故一列的狀態表；每件的後續在同頁 |
| 同樣的工作，token 本身變多了 | [[topics/code-quality-decline#三種解釋，目前各自站在哪]] | 退步、計量、配置三種解釋各自的證據 |
| 自己的設定在吃額度 | [[topics/community-cost#用量去向歸因]] | subagent、背景 agent 各吃掉多少、怎麼擋 |

逐條 issue 的留言數與官方回覆在 [[entities/claude-code-known-issues]] 的「💰 計費與配額」組。

### 事故與爭議（誤扣費、靜默計費改動、帳號安全）

這一段已移到 [[entities/pricing-incidents#事故與爭議（誤扣費、靜默計費改動、帳號安全）]]。

---

省錢技巧與具名企業案例見 [[topics/enterprise-cost-management]]。

---

## 相關議題

- [[topics/competitor-landscape]]（用戶因費用轉向 Codex / Gemini）
- [[topics/code-quality-decline]]（用戶因品質下滑要求退款或降級）
- [[entities/openclaw]]（第三方工具計費政策演變）
- [[topics/enterprise-cost-management]]（企業規模成本案例、省錢策略）
- [[entities/pricing-incidents]]（計費事故與額度異常：官方認了沒、還在不在）
- [[entities/pricing-history]]（價格、方案與促銷的沿革）

## 參考來源

事件出處見各條目內文連結；2026-04-25 起各日日報均有覆蓋。

- [官方說明文件](https://support.claude.com/en/articles/11940350-claude-code-model-configuration)
- [官方定價頁](https://www.anthropic.com/pricing)
