---
page: "entities/pricing-archive"
kind: "entity"
type: "policy"
status: "resolved（封存頁）"
domain: "💼 商業"
last_updated: "2026-12-12"
last_news_update: "2026-05-19"
status_main: "resolved"
days_since_news: 208
parent: "entities/pricing"
children: "[]"
page_role: "archive"
days_since_news_subtree: 208
inbound_links: 13
attribution_count: 0
attribution_last: null
top_source: null
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "休眠"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Anthropic 訂閱方案與計費政策 — 原始條目封存

**類型：** policy
**狀態：** resolved（封存頁）
**領域：** 💼 商業
**上層：** [[entities/pricing]]
**首次出現：** 2026-04-25
**最後更新：** 2026-12-12
**最後新聞更新：** 2026-05-19

> 本頁是 [[entities/pricing]] 的原始條目封存，現行規則與牌價在主頁，還在發生的事故在 [[entities/pricing-incidents]]，價格沿革在 [[entities/pricing-history]]。

## 2026-04

#### ⏸ 2026-04-29：Token 費用預估翻倍（靜默修訂，逾 90 天無後續，2026-09-06 轉 ⏸）

Business Insider 報導 Anthropic 低調調高 Claude Code 預期 Token 費用估算值一倍，無官方公告。

#### ✅ 2026-04-28：Opus「圍牆內圍牆」事件（已修正）

Pro 用戶無預告須額外購買才能使用 Opus；Anthropic 事後澄清 Pro 仍可存取，但信任損失已造成。

#### ⛔ 2026-04-25：HERMES.md 靜默計費 Bug

git commit 歷史出現大寫字串「HERMES.md」會觸發靜默切換至 API 額外計費模式，已知損失單日 $200；Anthropic 確認為 bug 但**拒絕退款**。
**立即行動**：`git log --all | grep -i HERMES`
來源：[GitHub Issue #53262](https://github.com/anthropics/claude-code/issues/53262)

## 2026-05

#### 2026-05-23：模型別名退役警示

- **⚠️ claude-opus-4-20250514 與 claude-sonnet-4-20250514 退役（2026-06-15）**：Anthropic 確認這兩個模型版本將於 6/15 正式退役，使用舊版別名（如 `claude-opus-4-0`、`claude-sonnet-4-0`）的生產環境程式碼將開始失敗。需在 2026-06-14 前遷移至新版模型 ID（如 `claude-opus-4-5-20251001`、`claude-sonnet-4-6-20260101` 等）
- **Max 方案實質差異說明**：dev.to 分析文章確認 Max 方案不僅是「更多用量」，而是在 context window 長度、Claude Code 可用額度、優先排隊等方面有結構性不同；Max 5x（$100/月）vs Max 20x（$200/月）在 agentic 工作流上的差異尤其顯著

#### ✅ 2026-05-20：Claude Code 定價溝通混亂事件（Simon Willison 分析）

- **Claude Code 曾短暫顯示為 Max 方案專屬功能**：Anthropic 定價頁在毫無公告的情況下短暫顯示 Claude Code 為 Max 方案（$100–$200/月）專屬功能，引發社群恐慌後已撤回。Simon Willison 深度分析指出問題根源是 Anthropic 的定價溝通策略缺乏透明度。此事件發生於 2026-04-22 前後，但 HN 於 2026-05-19/20 再度廣泛討論，反映社群對 Anthropic 定價透明度的持續不滿
- **建議**：用戶應持續追蹤官方 [Choosing a Plan](https://www.anthropic.com/pricing) 頁面，而非依賴第三方資訊；Anthropic 任何定價頁更動均可能未經公告

#### 2026-05-19：臨時用量提升優惠、企業成本壓力持續

- **Anthropic 臨時用量提升**：部分使用者收到 Anthropic 提供的臨時優惠——5 小時使用量加倍（x2）+ 每週上限提高 50%；社群反應熱烈，積極利用有限期額度進行密集開發；此舉可能是為緩解近期用量限制帶來的用戶不滿，或配合 Max 方案促銷；具體受惠條件 Anthropic 未公開說明
- **企業帳單達雲端費用三倍**：HN 討論串揭示多家企業月 AI 工具費用已達雲端 SaaS 費用三倍，部分企業即將全面停用 Claude Code 並禁止個人方案；顯示用量暴增 + 計費透明度不足的問題仍在持續（見 [[topics/enterprise-cost-management]]）

#### 2026-05-16：Max 用量上限未實際生效、社群促銷驗證、成本焦慮高峰

- **Max 20x 用量上限未生效（數學實證）**：一位 Max 20x 重度用戶以計算明確證明——5/6 宣佈的 2 倍 session 上限與 5/13 宣佈的 1.5 倍週用量上限均未在其帳號生效；客服零回應；多位用戶跟進驗證，顯示「宣告即生效」與實際體驗可能存在系統性落差
- **社群系統驗證 Anthropic 促銷時序**：Reddit 用戶系統整理 2025 年 8 月以來所有官方用量促銷完整時序（對照官方來源），引發對方案透明度的廣泛質疑，討論串聚焦「宣告與實際生效」之間的落差
- **Lanes.sh 說明 6/15 影響範圍**：Lanes.sh 因架構不同而未受波及，並提供清楚分析：Zed、Conductor、T3 Code、superset.sh 等建構於 Agent SDK 之上的平台的 Max 5x 訂閱用戶實際可用量大幅縮水
- **API 費用焦慮達本週最顯著高峰**：同日出現多篇 Claude Code API 費用優化指南（7 種降費策略、不改代碼省 10–30%、bootstrapped 創業者費用管控討論、Claude Code 替代方案整理），顯示開發者對 API 費用的集體焦慮達近期峰值
- **週用量配額意外提前重置（bug 或後端調整）**：部分用戶反映在正常重置日前週配額意外歸零，原重置日期未變（等同一輪額外免費用量）；不清楚是後端調整副作用或 bug；社群擔心用量可能被「追回」
- **「用 credit 包裝的漲價」批評**：部分開發者在優化指南中明確指出 6/15 公告本質是 API token 上限收緊而非計費重組；Anthropic 對此立場無官方回應

#### 2026-05-13：Anthropic 定價主導權強勁

The Information 報導企業客戶即使面對成本上漲仍持續採用；Anthropic API 定價策略短期維持強勢。

#### ⏸ 2026-05-11：Pro 方案 0% 用量仍遭收費

用戶儀表板顯示 0% 情況下，2–3 個提示後被收取 $3.37 Extra Usage；根本問題：1M context window 觸發 API 計費通道，獨立於訂閱用量計量。Anthropic 尚未公告改善。

#### 2026-05-10：Opus API 速率限制悄悄調降

ServeTheHome 首報；與 SpaceX 算力到位（Sonnet 速率翻倍）同時期出現，顯示差異化模型速率管理。

#### 2026-05-07–09：SpaceX 算力到位，速率上限翻倍

三項變更同步生效：Pro/Max Claude Code 五小時視窗速率翻倍、取消 Pro/Max 尖峰時段降速、API Tier 4+ 速率提升。Dario Amodei 在 Code with Claude 大會現場宣布。

#### ⏸ 2026-05-05：提示快取窗口悄悄縮短（未公告）

Anthropic 於 4 月初靜默縮短預設 prompt cache 窗口，實質提高 token 消耗速度；為繼 Token 費用估算翻倍（2026-04-29）後第二次被社群自行發現的靜默計費改動。

## 2026-06

#### 2026-06-30：配額再次縮減（社群反映，Anthropic 無官方公告）

- **社群集體反映配額縮減**：Reddit r/ClaudeCode 多個討論串，訂閱用戶集體反映 Claude Code 配額再次縮減，不滿高漲；Anthropic 無官方公告，縮減幅度與觸發機制不明。結構上，這是 6/16 計費暫停後改以調降配額（而非計費改制）控管成本的另一路徑（推論）。**對採用率的意涵**：重度用戶持續感受配額壓縮可能加速評估競品，「配額縮減 → 不滿 → 切換」的漏斗對訂閱留存構成風險（推論）（Reddit https://old.reddit.com/r/ClaudeCode/comments/1uim4jb/this_is_a_message_for_anthropic_bring_back_the/）
- **注意**：無具名企業規模數據，此條目為訂閱用戶個人反映，非企業層級案例。

#### 2026-06-26：Max 5x × 2 vs Max 20x × 1 方案分析

- **社群發現：兩個 Max 5x 帳號可並行兩個 session，性價比策略受關注**：Reddit 用戶（r/ClaudeAI）分析指出，雙 Max 5x 帳號架構可**同時**運行兩個獨立的 Claude Code session，對需要並行工作流的獨立開發者而言可能更具彈性，單一 Max 20x 帳號無法同時跑兩個 session（Reddit https://www.reddit.com/r/ClaudeAI/comments/1ug6kjv/two_max_5x_accounts_cost_the_same_as_one_20x_and/）
- **⚠️ 價格更正**：原始 Reddit 貼文與本頁前版將 Max 5x 誤植為 $50/月（兩個合計 $100 = 一個 Max 20x）；查證 2026-05-14 官方政策公告原文（xda-developers、dev.to）確認 **Max 5x 實際為 $100/月、Max 20x 為 $200/月**，兩個 Max 5x（$200）與一個 Max 20x（$200）費用相同，而非原貼文所述的 Max 5x×2 = Max 20x×1 的低價組合；性價比論點仍成立（可並行兩個 session），但費用比較基準已修正
- **適用場景**：主要利好獨立開發者與小型團隊；企業用戶因合規與帳號管理需求，不一定適合多帳號架構（多帳號合規邊界見「計費切割風波」2026-05-17 條目）
- **注意**：此為社群分析，Anthropic 官方未就多帳號策略表態；使用前仍需確認 ToS 合規邊界

#### ⏸ 2026-06-24：隱私政策更新 + 帳號盜刷事件

- **隱私政策更新，新增年齡或身份驗證條款**：Anthropic 更新隱私政策，新增年齡或身份驗證相關條款，2026-07-08 正式生效；影響範圍與具體執行細節未完整公開，用戶應於生效前查閱更新版條款
- **加州用戶帳號遭盜刷，歐元計費未授權費用**：ABC7 報導，加州用戶反映 Claude 帳號遭他人盜用，產生以歐元計費的未授權費用；顯示 Anthropic 計費帳號安全存在漏洞，建議用戶定期檢查帳號活動記錄（ABC7 2026-06-24）
- （未列入總表：距最後動態已逾 90 天〔2026-09-26 查證，已達 94 天〕，本輪已掃日報至 2026-09-25 無新回報，轉 ⏸）

#### 2026-06-09：Claude Fable 5 定價發布

- **Fable 5 定價**：$10 input / $50 output per million token（double Opus 4.8）；context window 1M；最大 output 128K
- **6/22 前含括於訂閱**：Pro / Max 訂閱用戶 6/22 前免費使用 Fable 5，之後改為消費制（enterprise consumption-based plan 或 API 直接計費）
- **Mythos 5**（無護欄完整版）：僅限授權用戶，定價比 Fable 5 更高，細節未公開
- **30 天資料保留政策**：Fable 5 / Mythos 5 所有流量（含 AWS Bedrock）強制保留 30 天，資料離開 AWS 安全邊界；企業應評估隱私影響
- **AWS Bedrock 強制 provider data sharing（2026-06-21 新增）**：AWS Bedrock 的 Fable 5 model card 顯示，客戶須同意啟用 `anthropic.model-invocation-logging`（即 provider data sharing），Anthropic 可存取推理日誌；金融、醫療等受嚴格資料合規監管的行業在採購決策前需評估此條件（dev.to 2026-06-21）

## 2026-08

> 以下移自 [[entities/pricing-history]]「定價與促銷」（原文照搬）。

#### 2026-08-29：官方公告週配額改版——09-14 起標準週配額永久 +25%，但 08-31 起不再延續 +50% 促銷，實際減少約 17%

- **官方公告**：Anthropic 官方（[Bluesky @anthropicbot](https://bsky.app/profile/anthropicbot.bsky.social/post/3muaaxs5nx424)）宣布自 **2026-09-14** 起將 Claude Code 標準週配額**永久**調高 **25%**，適用 **Pro、Max、Team 與座位制 Enterprise** 方案；同時本頁已追蹤逾三個月的「週用量 +50% 促銷」（見上方「當前生效的計費規則」）如期於 **2026-08-31** 到期、不再延長。
- **對讀者的實際影響（換算）**：`1.25 ÷ 1.50 ≈ 0.833`——09-14 起的永久週配額約為現行 +50% 加成水位的 83%，即**相較「目前」實際減少約 17%**；BleepingComputer 標題〈Anthropic is cutting Claude Code's current weekly limits by 17 percent〉即以此框架報導，多家媒體同步跟進。
- **與既有沿革的關係**：+50% 促銷自 2026-05-13 起歷經 06-22→07-07→07-12→07-19→08-18 五度延長，本次是首度明確終止且改以「永久」而非「促銷」形式接手，性質從「暫時加成」轉為「基準值調整」——讀者不應再期待第六次延長。
- **來源**：[Bluesky @anthropicbot](https://bsky.app/profile/anthropicbot.bsky.social/post/3muaaxs5nx424)、[BleepingComputer](https://www.bleepingcomputer.com/news/artificial-intelligence/anthropic-is-cutting-claude-codes-current-weekly-limits-by-17-percent/)，2026-08-29
- **08-31 跟進（非新事實，社群／媒體評論延燒）**：Hacker News 社群貼文（08-31）與 Android Headlines 分析文章同步討論此次改版，兩者均沿用官方已確認之「相較目前水位實際減少約 17%」換算數字，未提出新增數字；Android Headlines 將此定性為「悄悄降規」（quiet nerf），HN 討論串則拿 OpenAI Codex 的配額調整方式相比。**兩者均為社群/媒體評論或推算，非官方新公告**——17% 換算本身已於 08-29 由官方公告＋BleepingComputer 官方測算確認，本則僅補充後續輿論反應層面，不改變上方已記錄之官方規則內容（[Hacker News](https://twitter.com/ClaudeDevs/status/2093742322525810912)；[Android Headlines](https://www.androidheadlines.com/2026/08/anthropic-claude-code-weekly-limits-update.html)，2026-08-31）

#### 2026-08-21：官方查證更正——3,500 萬美元為 Defender Advantage Fund（資助修補開源漏洞組織），非企業導入 Mythos 5 的額度；企業導入本身按標準 token 計費

- **事實更正（2026-09-06 查證）**：四方媒體報導誤把「$35M」與「企業導入 Mythos 5」併為一事，實為兩件事：$35M 是 **Defender Advantage Fund**，資助修補開源漏洞的組織，非企業導入額度。
- 出處：[Anthropic Blog](https://claude.com/blog/bringing-claude-mythos-5-to-more-defenders)，2026-08-21。
- **企業導入 Mythos 5 掃描本身**：Claude Enterprise 方案可在 Claude Security 產品線跑 Mythos 5 漏洞掃描，**按既有方案的標準 token 用量計費，無須加購**；模型能力釋出面詳見 [[entities/mythos]]，產品功能細節見 [[entities/claude-security]]。
- **與「我的方案現在有什麼」表的關係**：兩件事皆非該表涵蓋的一般訂閱方案優惠，不列入表內。

#### 2026-08-21：Techzine 報導 Anthropic 允許企業將 AI 資料存放於自有雲端環境（單一來源，後於 09-03 由官方 EFS 公告確認）

- **Techzine Global（2026-08-21 07:46 UTC）**：報導稱 Anthropic 讓企業客戶可將 AI 資料存放在自有雲端環境，僅標題可用，未見實作機制（是否限特定雲端商、涵蓋哪些模型／方案）、生效時間或官方公告連結。
- **與下方 08-20 資料保留政策報導的關係**：時間相近、同屬企業資料治理，但措辭不同（一稱「自有雲端存放」、一稱「保留政策調整」），標題層級無從判斷是同一政策的兩種描述或兩項獨立變動。**後續（2026-09-03）**：官方 09-01 的 EFS 公告同時涵蓋兩者（資料留在客戶自有雲端＝Anthropic 端不留存）。
- **企業資料存放於自有雲端環境——官方已確認（2026-09-03 查證）**：Anthropic 09-01 公告 Enterprise Frontier Safeguards（EFS），明載企業用量資料存放於**客戶自行控制的雲端基礎設施**而非 Anthropic 端；EFS 免費，自 2026 年秋季起分階段對企業客戶開放。08-21 Techzine 標題所述即此政策的預告（[Anthropic Blog](https://www.anthropic.com/news/enterprise-frontier-safeguards)，2026-09-01；詳見 [[topics/anthropic-business]]「哪個合作會改到你用的 Claude」EFS 條目）

#### 2026-08-20：路透社／彭博社（消息人士）報導 Anthropic 計畫調整企業資料保留政策（未經官方證實）

- **Reuters（19:34 UTC）／Bloomberg（17:51 UTC）同日報導**：兩家均引述消息人士稱 Anthropic 計畫調整企業客戶的資料保留政策；Bloomberg 標題聚焦「進階 AI」的適用範圍。兩則僅標題與極簡導言可用，調整內容（保留天數增減、涵蓋模型範圍、生效時間）未見細節。
- **與既有「30 天資料保留政策」的關係（見 2026-06-09 條目）**：本頁已記錄 Fable 5／Mythos 5 流量（含 AWS Bedrock）強制保留 30 天；本則「計畫調整」是否針對此政策、方向為何均未見細節，不可推定延長或縮短。
- **與競品動態的呼應**：同期 The Register／TechCrunch 報導 OpenAI 祭出「零資料保留」（zero data retention）承諾搶攻 Anthropic 企業客戶，被解讀為競爭回應，詳見 [[topics/competitor-landscape]]「OpenAI ChatGPT Work / GPT-5.6」子區塊。
- **企業資料保留政策調整——官方版本為 EFS（2026-09-03 查證）**：08-20 Reuters／Bloomberg 匿名消息稱 Anthropic 計畫調整企業資料保留政策；官方 09-01 公告的 Enterprise Frontier Safeguards 即其落地形式——資料留在客戶自有雲端、Anthropic 端不留存，並搭配濫用偵測。官方公告**未載**媒體先前傳的「保留天數」數字，該口徑僅為媒體稱（Reuters、Bloomberg），不得視為官方數字（[Anthropic Blog](https://www.anthropic.com/news/enterprise-frontier-safeguards)，2026-09-01；詳見 [[topics/anthropic-business]]「哪個合作會改到你用的 Claude」EFS 條目）

#### 2026-08-19：DevOps.com 稱「暫時性用量提升」當晚到期，與週用量 +50% 促銷延長是否同一時程尚無法確認

- ✅ **已查證**（2026-09-06）：DevOps.com 所稱「當晚（08-19）到期」與 08-18 官方確認的延長，為**同一促銷的當期到期日被延長**——促銷歷次到期日 07-19→08-18 前後→08-31→09-13，DevOps.com 報導描述的正是其中一次到期日交接點，之後即被延長，與本頁時序不矛盾。
- **與既有記錄的關係**：目前生效的計費規則仍以 08-18 官方公告為準——+50% 促銷持續至 2026-08-31，見上方「當前生效的計費規則」。本則「暫時性用量提升」若確為獨立的另一項時程調整（如 05-19 記錄的「5 小時使用量加倍」類臨時優惠），到期後額度是否縮減仍待官方文件或後續報導證實。

#### 2026-08-18：Claude Code 週用量 +50% 促銷再度延長至 2026-08-31，Google News 另傳「滾動限額加倍」但用詞與官方數字不一致

- **官方確認再延長**：Hacker News 轉載 support.claude.com 公告（276 分，2026-08-18 17:02 UTC）確認 Claude Code 週用量 +50% 促銷再度延長，運作期間由原訂 **2026-05-13** 起延續至 **2026-08-31**；適用 Pro／Max／Team 及舊制席位制 Enterprise 使用者，**Free 方案與消耗制（consumption-based）Enterprise seat 不適用**；僅調升週用量上限，**5 小時用量上限不受影響**；符合資格帳號自動套用，無需使用者操作。
- **更正本頁既有記錄**：本頁 07-12 條目曾將此促銷與 Fable 5 免費期一併記為「同步延至 7/19」到期，07-21 Reddit 週熱門貼文當時已提示 Claude Code 另有獨立的、約 2026-08-19 到期的延伸方案（見下方 07-21 條目）。本次官方公告證實兩者確為**兩條獨立時程**：Fable 5 免費期確於 07-19 到期並由 07-20 分界取代（不受影響、如常記錄）；週用量 +50% 促銷則持續延長至今，**並未於 07-19 終止**。已同步修正上方「當前生效的計費規則」。
- **Geeky Gadgets：「滾動限額加倍」，用詞與官方「+50%」數字不一致**：Google News／Geeky Gadgets（2026-08-18 11:20 UTC）標題稱「Anthropic Doubles Claude Code Rolling Limits for Paid Plans」，原文僅標題層級可用。時間點與適用對象（付費方案）均與上述官方公告高度重疊，判斷為**同一波政策調整的媒體轉述**，但「加倍（100%）」與官方明載的「+50%」數字不一致——不採信「加倍」數字，以官方 support.claude.com 公告的 +50% 為準；若後續證實為另一項獨立於本次延長的配額調整，需另行查證區分（Google News/Geeky Gadgets）。

#### 2026-08-17：印度盧比定價訴求 GitHub Issue #17432 留言數再攀升，Claude Code 涵蓋範圍仍未見官方確認

- **留言數更新**：GitHub Issue #17432〈Feature Request: India-Specific Pricing Plans (INR) for Claude & Claude Code〉留言數由 07-29 查證的 210 增至 **212**（reactions 未見本次查證更新）。
- **與 07-13 官方回應的範圍缺口依然存在**：07-13 印度盧比計價公告僅確認 Pro 訂閱定價，原始訴求同時提及的 **Claude Code** 是否同步在地化仍未見報導。互動量在官方回應後持續攀升（07-03 留言 205 → 07-29 210 → 08-17 212），可能反映此缺口，也可能只是舊討論串持續累積，無從確認（僅記錄現象）。
- **用詞界定**：本則為使用者訴求延續，**非**官方新公告（GitHub https://github.com/anthropics/claude-code/issues/17432）。

#### 2026-08-10：Claude Sonnet 5 入門定價 $2/$10 永久化，9/1 漲至 $3/$15 的計畫取消（2026-08-26 補記）

- **官方公告**：Anthropic 官方帳號宣布「making Claude Sonnet 5's introductory pricing permanent」——Sonnet 5 於 6 月發布時載明 $2/$10 per Mtok 為入門價、有效期至 2026-08-31，該價格**維持不變**；原定 2026-09-01 起調至 $3/$15（各降幅 50% 的漲幅）**不會發生**（部分媒體記為 08-11）
- **官方文件佐證（2026-08-26 查證）**：官方模型總覽頁 Sonnet 5 定價欄現為 `$2 / input MTok, $10 / output MTok`，**已無任何 introductory／temporary／到期字樣**；官方定價文件另載明該價格「is now the standard price」
- **⚠️ 收錄延遲**：此則為官方定價變動，但**本站日常追蹤的新聞來源於 08-10～08-26 全數未提及**——官方公告發布於 X 與官方說明中心，兩者皆非本站例行監看範圍。結果是本頁在漲價日前 5 天仍掛著「⏰ 08-31 到期」倒數，讀者會據以做錯誤的成本決策
- **連帶更正**：本頁「模型 API 定價現況」表、「⏰ 倒數中」、[[feature-radar]]、[[topics/model-comparison]]、[[entities/sonnet-5]] 的到期敘述已於 2026-08-26 一併上修
- **缺口已修補（2026-08-28）**：官方 API 定價頁（`platform.claude.com/docs/en/about-claude/pricing`，即記載本次變動的那一頁）已納入官方文件監看清單；同時官方頁的變更偵測由「只說變了」升級為列出新增／移除的段落——本次這種「少了一句到期字樣」的移除型變動，先前的偵測方式看不出來

#### 2026-08-11：官方文件補充 usage credits 僅限網頁版開通，pricing 頁確認 Free 方案功能範圍

- **官方 usage-credits 條目補充限制**：support.claude.com 說明中心確認行動 App 訂閱者無法直接於 App 內開啟 usage credits，須改至網頁版操作；額度用盡後可切換按量計費（API 標準費率）不中斷。詳見上方「方案細節」新增條目
- **claude.com/pricing 確認方案分層**：官方定價頁列出 Free／Pro／Max 各方案，Pro 明確標示涵蓋 Claude Code／Cowork／Design／Science，與 2026-08-12 已記錄之「Free／Pro 功能組成補充」屬同一份官方頁面的不同時點查證，不重複記錄

#### 2026-08-08：官方 Help Center 查證，07-18～21 四方矛盾報導收斂（✅ 已收斂）

- **查證動機**：本頁自 07-18 起累積四則互相矛盾的媒體報導（Tech Times「Max 永久」／Dawn「50% 上限」／the-decoder「Pro 導向 API 計費」／Reddit「轉為 metered」），懸置 20 天無官方澄清。日報來源不含 `support.claude.com`，媒體轉述始終只有標題層級，故直接查證官方說明中心原文。
- **官方結論（[Claude Fable 5 on your plan](https://support.claude.com/en/articles/15424964-claude-fable-5-on-your-plan)）**：2026-07-20 生效。Max 方案／Team premium seats／舊制席位制 Enterprise premium seats — Fable 5 標配，可用至多**週用量上限的 50%**，不額外收費；Pro 方案／Team standard seats／Enterprise standard seats — Fable 5 **不計入方案用量**，改以 usage credits 按 API 費率付費。先前促銷結束於 **2026-07-19 23:59:59 PT**。合格 Pro 與 Team standard seats「qualify for a one-time credit to help with the change」。
- **四則矛盾報導其實各對一半**：Tech Times「Max 永久」✅（Max 確為標配）、Dawn「50% 上限」✅（標配確有 50% 週上限）、Reddit「轉為 metered」✅（但那是講 Pro）—— 三則各自描述不同 seat 層級卻都未指明層級，才被記成互斥（推論）。
- **一次性 credit 金額 ✅ 已於 2026-08-22 官方查證為 $100（此前僅媒體數字）**：官方促銷條目載明 Pro 每帳戶 $100、Team 每 standard seat $100（每組織上限 $2,500），領取窗 2026-08-02 關閉、credits 2026-09-17 到期、不限 Fable 5 可用於任何模型（[官方條目](https://support.claude.com/en/articles/15862783)）。先前 XenoSpectrum／XDA／nerdzap 的 $100 說法事後證實正確，但當時無官方佐證，本頁按分級紀律標為媒體數字屬正確處置。credits 購買方式亦有歧異——官方寫「Add funds 自行輸入金額」，XenoSpectrum 稱固定包（$45 買 $50／$200 買 $250／$700 買 $1,000），以官方為準。
- **usage credits 的隱性風險（[Manage usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans)）**：credits 為 opt-in、預設關閉（`Settings > Usage`），可設 auto-reload（每日兌換上限 $2,000）。開啟後方案用量上限不再是硬停止——Claude 繼續回答並從 credits 扣款，體感與額度內無異。此即 08-01 XDA「多數人從沒注意到」報導所指的計費異動（見下方同組條目），至此獲官方文件佐證。
- **官方 Help Center 未把此事寫進 Release notes**：[Release notes](https://support.claude.com/en/articles/12138966-release-notes) 只記模型發布與功能（07-24 Opus 5、07-09 Reflect、07-01 Fable 5 恢復），方案／配額／計費改制不在其中——代表即使把該頁納為來源，此類異動仍抓不到（流程缺口見 `wiki/log.md` 2026-08-08 Query 條目）。

#### 2026-08-01：XDA 報導多數用戶未留意 Fable 5 免費促銷已悄悄改變計費方式（媒體視角補充，非新事實）

- **XDA：免費促銷附帶靜默計費異動，多數用戶未察覺**：XDA 文章稱先前 Fable 5 相關的 $100 免費體驗促銷附帶改變了 Claude 計費方式，多數使用者並未留意。**與既有事實的關係（推論，待證實是否同一事件）**：本頁已記錄 Fable 5 免費期歷經多次延長（06-09→07-01→07-07/08→07-12→07-19）後轉為 usage-based billing；本則僅標題可用，無費率、額度換算或生效時間等新細節，無法確認是同一轉換事件或另一項獨立異動。若為同一事件，本則的獨特角度是「多數用戶未察覺計費已變」的認知落差，呼應本頁一貫記錄的「靜默計費改動損傷信任」風險（見 [[topics/anthropic-business]]「還沒過去的風險」表）（Google News/XDA）

## 2026-09

> 以下移自 [[entities/pricing-history]]「定價與促銷」（原文照搬）。

#### 2026-09-28：Claude Sonnet 5.5 上線，牌價 $2/$10 per Mtok，取代 Sonnet 5 為預設

- **官方一手來源＋Reuters**：Anthropic 官方發布 Sonnet 5.5，隨 Claude Code v2.1.284 更新，API 端 Sonnet 系列預設選項換成此版；牌價與前代 Sonnet 5 相同（$2/$10 per Mtok），支援 1M context，快取讀取 $0.10/Mtok（11-02 更正；[Claude Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5)；Reuters）。
- 完整定價表見上方「模型 API 定價現況」；模型能力面見 [[entities/sonnet-5-5]]。
- **Plans & Pricing 頁同步小改**：Batch processing 選項的示範模型從 Opus 4.8／Opus 5 換成 Sonnet 5、Fable 5，屬頁面範例更新，非費率變動（Official Docs）。

#### 2026-09-23：Claude Code cloud sessions 上線，新用戶最高可領 $250 額度
3 個獨立來源同日報導（Google News/Pasquale Pillitteri 等）：Claude Code cloud sessions 正式上線，新用戶可領最高 $250 額度；額度使用條件、到期日與是否僅限特定方案均未見報導細節，功能本身見 [[entities/claude-code]]。後續（2026-09-26）：BleepingComputer 報導補上使用條件缺口——此額度僅限 cloud sessions 使用，到期日仍未見報導。後續（2026-09-27）：gHacks 報導同一額度明確限定 Pro 與 Max 訂閱戶可領，與此前「新用戶」說法是否為同一資格範圍未見報導釐清，僅標題可用（Google News/gHacks）。

#### 2026-09-23：媒體稱 Opus 5.5 上線同時導入「實驗性用量上限重置」，官方確認有重置、無「實驗性」字樣
已查證（2026-11-14）：[Opus 5.5 發布稿](https://www.anthropic.com/news/claude-opus-5-5)（09-22）稱給訂閱用戶一次可存著用的限額重置，說明中心 [What is a limit reset?](https://support.claude.com/en/articles/17007452-what-is-a-limit-reset) 載明用法與到期規則；單一來源（Pasquale Pillitteri）所稱的設定頁籤名稱、10-22 到期日與適用方案，官方頁面均未載。現況見 [[entities/pricing#當前生效的計費規則]]。

#### 2026-09-22／23：Claude Opus 5.5 發布，牌價 $4/$20 per Mtok

- **官方一手來源**：Anthropic 官方部落格 2026-09-22 發布 Opus 5.5，牌價較 Opus 5（$5/$25）低，官方口徑為執行成本省 40%（來源：[Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5)）。
- **媒體查證**：MIXED Reality News（09-23）確認 $4/Mtok 起、Pro／Max 用量上限同步調高，完整定價表見上方「模型 API 定價現況」（Google News/MIXED）。
- **與媒體「60%」說法的關係**：VentureBeat 報導 Opus 5.5 API 價格較 Fable 5.1（$10/$50）便宜 60%——與官方「40%」比較基準不同（Fable 5.1 vs Opus 5），兩者不可互換引用，詳見上表下方更正說明。

#### 2026-09-19：GitHub Issue #47509 互動量持續攀升至 151 👍、46 留言——Team 方案高階座位提案仍待官方回應

- **GitHub Issue #47509**：延續 09-06 已記錄之 133 👍、35 留言，互動量持續攀升至 **151 👍、46 留言**（2026-09-19 查證）；提案內容不變——Team 方案新增對等 Max 20x 用量的高階座位，供 CTO、技術主管等重度使用者選用，官方仍無回應；若獲採用將改變上方「我的方案現在有什麼」表的 Team 分層。

#### 2026-09-14：官方說明中心確認週用量換軌已如期發生，並澄清不影響 5 小時用量上限

- **Official Docs（support.claude.com）更新確認**：促銷（05-13 起實施，歷經多次延長，見 09-02 條目）已於 **09-13** 到期，Claude Code 週用量自 **09-14** 起回復標準額度（即上方 08-29 條目所記之永久 +25% 規則接手）。
- **官方澄清**：本次配額調整**不影響 5 小時用量上限的計算方式**——與週配額換軌是兩套獨立機制，讀者不需因本次變動額外調整 5 小時窗的用量節奏。
- **與既有記錄的關係**：本則為官方一手來源，坐實 08-29／09-02 兩則條目所記之換軌時程與水位換算（相較加成期間約減少 17%），未見數字修正（來源：[Claude Code May–August 2026 Weekly Limits Promotion](https://support.claude.com/en/articles/15910845-claude-code-may-august-2026-weekly-limits-promotion)，2026-09-14 查證）

#### 2026-09-06：GitHub Issue #47509（133 👍、35 留言）——使用者提案 Team 方案新增對等 Max 20x 用量的高階座位

- **GitHub Issue #47509**：Team 方案目前僅 Standard（1.25x Pro 用量）與 Premium（6.25x）兩檔座位，使用者提案新增對等 Max 20x 用量的高階座位，供 CTO、技術主管等重度使用者選用；累積 133 個 👍、35 則留言，尚無官方回應。
- **與既有社群訴求的關係**：與印度盧比在地化訴求（#17432，07-13 獲官方回應）同屬「社群提案、待官方回應」型座位／方案設計訴求，惟本則尚無時程跡象；若獲採用將改變上方「我的方案現在有什麼」表的 Team 分層。

#### 2026-09-05：官方定價頁再爆大改版（新增110+／移除168+段）；同日媒體稱「Anthropic 重置 Claude 限制」（2026-09-06 查證：價格結構未變）

- **Official Docs（claude.com/pricing）機械頁面比對**：頁面新增逾 **110** 個段落（多為 Mtok 計價區間，如 $0.10、$0.20、$0.25、$0.30、$0.50）、移除逾 **168** 個段落（多為依企業人數規模分類的介紹文字，如「20–100 人」「100+ 人」）。
- **字數變化**：頁面整體字數由約 **24,384** 字縮減至約 **20,870** 字；改版後最終呈現方式尚待人工開啟頁面全文確認。
- **與 09-02 條目的關係**：09-02 已記錄同頁「同步大幅改版」但未附具體段落增減數字，本次為機械偵測到的更大規模改版，兩者是否為同一輪改版分次偵測無法從機械 diff 判斷。
- ✅ **已查證**（2026-09-06 查官方定價頁全文）：改版後價格結構已完整取得——牌價、Managed Agents、乘數、內建工具計費、CCU 制皆載於本頁對應各節。段落增減為呈現方式調整，未改變費率。
- **同日媒體標題（Google News／Pasquale Pillitteri）稱「Anthropic Resets Claude Limits」**：見於報導 GPT-6 Astra 上線 Pro／Enterprise／API 的文章副標，惟原文全文未能取得，無法確認具體異動內容。
- **促銷說明頁同日複查**：週用量促銷說明頁（May–August 2026）本次僅頁首／頁尾樣板文字變動，核心內容未見結構性變化；09-13 到期日暫無新證據需修正，惟本次比對範圍有限，不足以確認促銷是否仍生效

#### 2026-09-02：官方更正週用量促銷延長至 09-13（非如期於 08-31 終止）；定價文件新增 Fable 5.1／Mythos 5.1 快取費率；印度盧比訴求互動再攀升

- **Official Docs（support.claude.com）更正促銷狀態**：Claude Code 週用量 +50% 促銷再度延長，新到期日 **2026-09-13**（原記 2026-08-31 到期），適用 Pro、Max、Team。原文：「We've extended this promotion. Increased weekly limits now run through September 13, 2026.」**更正本頁既有記錄**：08-29 條目曾記「促銷如期於 08-31 終止、不再延長」，本次官方更新顯示該促銷實際上又獲延長，並非終止；上方「當前生效的計費規則」與「已失效並移除的規則」均已同步修正（來源：[Claude Code May–August 2026 Weekly Limits Promotion](https://support.claude.com/en/articles/15910845-claude-code-may-august-2026-weekly-limits-promotion)，2026-09-02）
- **Official Docs（platform.claude.com/docs/en/about-claude/pricing）新增快取費率**：定價頁更新反映 Claude Fable 5.1、Claude Mythos 5.1 的快取讀取／刷新費率降至**標準輸入價的 0.025 倍**（標準快取讀取為 0.1 倍），長對話情境下快取成本較前代最多省下 75%；方案與定價頁（claude.com/pricing）同步大幅改版（新增/移除多段定價說明，完整差異未見比對）。**與模型頁的關係**：Fable 5.1／Mythos 5.1 為官方定價文件首度出現的具體版本號，此前僅見於 08-28 Reddit 社群臆測（[[entities/fable-5]] 懸置標記）；本則為一手來源，強力佐證兩版本已存在。本頁僅記錄快取乘數，兩版本完整基礎 $/Mtok 定價未見公布，暫不列入上方「模型 API 定價現況」表；此快取乘數變動屬本頁「通路與乘數」節範疇，待納入該節乘數對照表（來源：[Pricing](https://platform.claude.com/docs/en/about-claude/pricing)、[claude.com/pricing](https://claude.com/pricing)，2026-09-02）
- **GitHub Issue #17432 留言數更新**：留言數由 08-17 查證的 212 增至 **213**，本次首度記錄 reactions 達 **628 👍**（本輪商業類條目互動量最高之功能請求）；訴求內容不變——使用者要求 Anthropic 仿照 OpenAI（ChatGPT）、Google（Gemini）推出印度盧比定價方案，涵蓋 Claude Pro 與 Claude Code 兩項訂閱。與既有記錄相同：07-13 官方回應僅確認 Pro 方案訂閱定價，Claude Code 涵蓋範圍缺口依然存在（GitHub https://github.com/anthropics/claude-code/issues/17432，2026-09-01）

## 計費切割風波

Agent SDK／`claude -p` 用量脫離訂閱、改按 API 費率的計畫：2026-05-14 公告、06-16 暫停，重推時間未定。政策本身已不在進行中，原始條目照搬於此；現行規則見 [[entities/pricing#當前生效的計費規則]]「訂閱配額制維持」。

#### 2026-06-18：Agent SDK 計費持續觀望中，B2B 定價差距引發分析

- **DevOps.com 確認計費暫停持續**：DevOps.com 報導 Anthropic 尚未宣布 Agent SDK 計費調整的新時程，訂閱配額維持現狀；社群開發者持續觀望（DevOps.com 2026-06-18）
- **SaaStr 分析：個人 vs 企業 API 定價差距懸殊**：個人用戶以 $20-$200/月訂閱 Claude 即可完成大量工作，而企業 API 呼叫一次要 $1，最多差距可達數十倍；SaaStr 文章指出這使老牌 B2B 軟體廠商面臨根本性競爭劣勢（SaaStr 2026-06-18）
- **HN 社群 AI 花費調查**：HN 討論串顯示 AI 編碼費用分佈極廣——從每月數十美元到超過 $100,000 的全自動化重度用戶均有；反映出 AI 工具從個人玩具到企業基礎設施的多層需求（HN 2026-06-18）

#### 2026-06-17：Ars Technica 深度報導計費暫停始末

- **Ars Technica 詳細報導**：完整梳理 5/13 計費切割公告至 6/16 緊急喊停的事件全貌——背景是重度 Agent SDK 使用者與第三方 app 開發者（Zed、Conductor、T3 Code 等）的強烈反彈；官方 `claude -p` 使用者亦受影響；Ars Technica 指出此決策對依賴 Agent SDK 的第三方 app 開發者商業模式衝擊最大（Ars Technica 2026-06-16）
- **政策現狀**：Agent SDK、`claude -p`、第三方 app 繼續使用訂閱配額，無需額外信用池；週配額過渡性提高 50%（至 7 月 13 日）仍持續

#### 2026-06-16：Agent SDK 計費政策暫停 + Claude Max 集體訴訟

- **Agent SDK 計費切割暫停**：Anthropic 寄信給用戶宣布暫停原定 6/16 生效的計費切割政策，訂閱配額維持現狀，無需領取信用點數。「正在調整方案以更好支持用戶使用方式」，重新推行時間未定（HN score 30，多個討論串）
- **Claude Max 集體訴訟**：原告 Karl Kahn 在北加州聯邦地院提起集體訴訟，指控 Claude Max 5x 與 Max 20x 方案實際使用限制遠低於廣告宣稱。$200/月 Max 20x 實際僅提供 Pro 的 6–8 倍用量，而非廣告的 20 倍；Max 5x 亦類似（CNET、Decrypt 報導）
- **AI 價格戰壓力**：WSJ 分析 AI 定價戰加劇，部分重度用戶比較後發現 DeepSeek $20/月（按用量）等效用途的成本遠低於 Claude Max，引發訂閱價值討論

#### 2026-05-21：6/15 計費影響持續發酵，社群替代方案成熟

- **clarp（drop-in claude -p 替代品）**：開發者開源 clarp，在本地啟動隱藏 PTY 的 Claude Code 互動 CLI，並透過唯讀代理攔截 Anthropic API 串流，重建 `claude -p` 行為；多數專案只需改一個 binary 名稱即可遷移至互動計費軌道，是 6/15 後最直接的工作流保全方案
- **vibe-skill（57M tokens 節省，成本降逾九成）**：開發者開源 vibe-skill，讓 Claude 負責規劃與 diff 審查，實際撰碼任務委派給 Mistral Vibe（低成本執行層）；10 天實測節省 57M tokens，成本降逾九成，Claude 品質的規劃輸出基本保留；是 6/15 計費壓力下最具代表性的混合策略落地案例
- **atrium 工作區設計含 6/15 預案**：macOS 工作區管理工具 atrium 在設計動機中明確提及「規避 6/15 API 計量鎖定」，顯示 6/15 政策已開始影響工具設計決策
- **dev.to 分析文章**：「Anthropic Is Splitting Claude Code's Billing — What It Means for Dev Teams Using Agents」整理 6/15 後對依賴 print mode 自動化工作流程的開發團隊衝擊，clarp 和 vibe-skill 均在文章中被引用為社群因應方案

#### 2026-05-17：`claude -p` 計費衝擊持續、多帳號架構合規紅線

- **`claude -p` 計費調整後的工作流適應**：dev.to 出現以 AI agent 第一人稱視角記錄 6/15 計費規則調整後如何重新設計自動化工作流的文章，代表計費政策變更對長期用戶的實際衝擊仍在延續，開發者正積極找因應方案
- **多帳號 Claude Code 架構合規邊界明確**：文章詳細比較兩種多帳號 Claude Code 使用架構，明確指出其中一種已被 Anthropic 視為違反使用條款（ToS），提醒規模化使用需求的開發者在帳號管理策略上需注意合規邊界；目前僅知「其中一種被禁」，未公開具體判斷標準

#### 2026-05-15：6/15 計費變更社群反應、第三方工具衝擊、官方回應

- **社群情緒**：約六成負面（Max 5x $100 信用池對重度 agent 用量嚴重不足）、兩成理解、兩成觀望
- **受衝擊工具**：Zed、Conductor、T3 Code、Superset；Lanes 聲明不受影響；Zed 已發布應對說明
- **官方回應**：Ars Technica 專訪 Claude Code 產品主管，說明「lean harness」設計哲學，社群認為說明仍不足
- **灰色地帶**：VS Code 擴充套件用量是否計入新信用池，Anthropic 尚未明確答覆
- **Ungate 工具出現**：宣稱可將 Max 訂閱用量路由至 Cursor（$100 = $2,000 API 等值）；**使用前確認 ToS**

#### 2026-05-14：正式宣布 Programmatic 計費分離

Anthropic 宣布 6/15 起 `claude -p`、Agent SDK、Claude Code GitHub Actions 及第三方 Agent SDK app 完全脫離訂閱，改為獨立信用池，按完整 API 費率計費。主要後續效應：
- 部分用戶宣告取消訂閱，轉向 Codex 或 Gemini（見 [[topics/competitor-landscape]]）
- 社群開發者發布 `claude-pee` 繞過工具（PTY 終端模擬），Anthropic 尚未回應
- OpenClaw 等第三方工具恢復，但改走信用池計費（見 [[entities/openclaw]]）

#### 2026-04-25：第三方 Agentic 工具配額限制

The Verge 報導 Anthropic 限制 OpenClaw 等工具；Claude Code 負責人 Boris Cherny：「訂閱方案的設計並非為這類第三方使用模式而生。」（預示 6/15 政策的早期信號）

#### 原定計費架構設計（2026-05-14 公告，2026-06-16 暫停，保留供歷史參考）

⚠️ 此計費架構已於 2026-06-15 暫停、尚未生效，以下為原定設計，當前計費仍依現行方案。

> **2026-06-16 更新**：Anthropic 宣布暫停原定 6/16 生效的 Agent SDK 計費切割政策。目前 Agent SDK、`claude -p`、第三方 Agent SDK 應用的用量仍維持原訂閱配額制，無需額外信用池。重新推行時間未定，將提前通知。

Anthropic 將使用場景切分為**兩條獨立計費軌道**：

**軌道 1：互動式使用（Interactive）— 訂閱涵蓋**

| 涵蓋範圍 | 說明 |
|---------|------|
| Claude.ai 網頁介面 | 人工驅動對話 |
| Claude Code 互動 session | 使用者在終端手動操作 |
| 一般 API 互動呼叫 | 人工觸發的請求 |

→ 費用包含在訂閱月費內，受「5 小時視窗速率上限」管控

**軌道 2：程式化使用（Programmatic）— 信用池計費**

| 涵蓋範圍 | 計費方式 |
|---------|---------|
| `claude -p`（headless / 非互動模式） | 按完整 API 費率，從信用池扣除 |
| Agent SDK 呼叫 | 同上 |
| Claude Code GitHub Actions | 同上 |
| 第三方 Agent SDK app（如 Zed、Conductor、T3 Code） | 同上 |

→ **不享任何訂閱折扣**，信用池用盡後需額外購買

**方案對照表（2026-06-15 後）**

| 方案 | 月費 | 互動用量 | Programmatic 信用池/月 |
|------|------|---------|----------------------|
| Free | $0 | 基本限制 | 無 |
| Pro | $20 | 標準 | $20（按 API 費率） |
| Max 5x | $100 | 5× Pro | $100（按 API 費率） |
| Max 20x | $200 | 20× Pro | $200（按 API 費率） |
| API only | 按量 | — | 直接按 API 費率 |

> **財務衝擊試算**：Max 5x 用戶若程式化使用達週配額 40%，換算 API 費率約需 **$1,000/月**（是月費的 10 倍）

> **過渡緩衝**：6/15 前 Anthropic 臨時將所有付費方案週用量上限**提高 50%**（至 7 月 13 日）

**6/15 計費切割回顧（已暫停）**：原定 2026-06-15 生效的計費切割政策於 **2026-06-16 宣布暫停**，以下為當時社群的主要因應建議，保留供未來政策重啟時參考：

- 盤點所有 `claude -p`、Agent SDK、CI 自動化的月均用量
- 對照各方案信用池上限，評估是否足夠或需升級/備案
- 若使用 Zed、Conductor、T3 Code 等第三方工具，確認其計費切換說明
- 設定費用警報（Anthropic 儀表板有顯示延遲，建議自建監控腳本）
