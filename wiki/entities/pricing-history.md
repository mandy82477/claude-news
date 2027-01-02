---
page: "entities/pricing-history"
kind: "entity"
type: "policy"
status: "active（持續調整中）"
domain: "💼 商業"
last_updated: "2026-12-23"
last_news_update: "2026-12-23"
status_main: "active"
days_since_news: 10
parent: "entities/pricing"
children: "[]"
page_role: "child"
days_since_news_subtree: 10
inbound_links: 10
attribution_count: 19
attribution_last: "2026-12-22"
top_source: "official-docs"
pending_count: 1
pending_overdue: 0
pending_next_review: "2027-01-16"
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Anthropic 計費沿革：價格、方案與促銷怎麼變過來

Claude 的價格、方案與促銷是什麼時候、怎麼變的，以及最近三個月哪幾件改到你的帳單——現在生效的規則與牌價在 [[entities/pricing]]。

**類型：** policy
**狀態：** active（持續調整中）
**領域：** 💼 商業
**上層：** [[entities/pricing]]
**首次出現：** 2026-04-25
**最後更新：** 2026-12-23
**最後新聞更新：** 2026-12-23

> **最新動態**（2026-12-23）
> - **三份官方文件同日異動**：Pro／Max 額度用盡不再跳 API credits 提示、部分 Team 新增團隊總量上限、直接購買的 credits 多了退款例外

---

## 最近三個月變了什麼

官方已確認、會改到帳單的，新的在上；每條的現行規則住母頁，這裡只記什麼時候變。⚠️＝不必你操作就會改到帳單。

- **12-23｜官方文件新增：改用方案額度後不再跳「改用 API credits」提示**：Pro／Max 額度用完不再詢問是否切換 API 計費，已開 usage credits 者不受影響。見 [[entities/pricing#當前生效的計費規則]]
- **12-23｜官方文件新增：部分 Team 方案新增團隊共用日／週總量上限** ⚠️：團隊總量用完，未開 usage credits 的團隊要等重置，即使成員個人額度有剩。見 [[entities/pricing#當前生效的計費規則]]
- **12-23｜官方文件新增：直接購買的 usage credits 多了退款例外，更正 11-11「一律不可退款」**：升級 Team、併入組織或 Start fresh 結清時可退。見 [[entities/pricing#當前生效的計費規則]]
- **12-22｜兩份官方文件同日新增「Holiday 2026 usage promotion」段落**：確認假期促銷（2x 用量＋配額重置）已正式生效，但書內容未載。見 [[entities/pricing#當前生效的計費規則]]
- **12-18｜Plans & Pricing 頁 Whiteboards／Motion 不再標示「(beta)」，Claude Sheets 首度獨立列名**：對應官方同日公告兩者轉為正式發布，計費規則是否因此改動未載。見 [[entities/pricing-history#定價與促銷（模型定價、方案設計）]]
- **12-16｜Plans & Pricing 頁新增「Claude Partner Network」（企業經銷商）與「Startup program」段落**：CRN 同日報導 reseller 方案亞洲首波上線，資格門檻、佣金與 reseller 地區清單均未載。見 [[entities/pricing-history#定價與促銷（模型定價、方案設計）]]
- **12-10｜Plans & Pricing 頁新增「Claude Duet」（private beta，邀請制）**：無獨立計費，用量算進既有方案上限——Pro、Max、Ultra、Team 名下使用都吃同一份既有額度，非額外配額。見 [[entities/pricing#我的方案現在有什麼]]
- **11-23｜Claude Ship 的 Code Review、PR Steward、Approvals 按 token 從組織 usage credits 扣** ⚠️：不含在 Team／Enterprise 方案用量內，Approvals observe 模式也計費，PR Steward 未設上限前無自己的花費上限。見 [[entities/pricing#當前生效的計費規則]]
- **11-11｜usage credits 說明頁再改版：購買一律不可退款**；字數 10,373→10,786，移除「Monthly API credits for Max, Ultra, Team」段。**12-23 更正**：直接購買的 credits 升級 Team／併入組織／Start fresh 時例外可退。見 [[entities/pricing#當前生效的計費規則]]
- **11-10｜Plans & Pricing 頁新增 Claude Data／Sheets／Whiteboards（beta）段落、移除 Dashboards（beta）段落**：官方頁字數 23,768→23,984；歸屬方案與是否另計費未載，見 [[entities/pricing#我的方案現在有什麼]]
- **11-09｜Fable 5.2 發布，牌價 $8/$40（降兩成），Fast mode 擴及 Fable 5.2，Batch 示範模型換代**：見 [[entities/pricing#模型 API 定價現況]]
- **11-07｜usage credits 說明頁大改版**：帳戶刪除不退額度、auto-reload 措辭改寫；移除日本等地區 6 個月到期條款原文。**新版規則已於 2026-11-14 查證**：12-07 前購買的不到期、該日起 12 個月到期，各國到期日可能不同。見 [[entities/pricing#當前生效的計費規則]]
- 11-07 大改版補查：日本 6 個月規則 12-12 於 Consumer Credit Terms 查得（說明中心頁未點名）。見 [[entities/pricing#當前生效的計費規則]]
- **11-02 查證｜方案改名與附帶 API credits**：$200 一檔現名 Ultra（每週 Pro 的 10 倍用量、驗證帳號無 5 小時上限）；Max／Ultra／Team 每月附 $100／$200／最多 $500 API credits，不付 Claude Code。見 [[entities/pricing#我的方案現在有什麼]]
- **10-30｜Opus 4.8 fast mode 宣告淘汰，11-30 移除** ⚠️：之後請求直接回錯誤、不退回標準 Opus 4.8；同批 Opus 5.5 fast mode 不再限第一方 API。見 [[entities/pricing#乘數：會互相疊乘]]
- **10-30｜Enterprise／API 可依承諾支出談客製折扣**（門檻未公開）。見 [[entities/pricing#當前生效的計費規則]]
- **10-15｜Team 年繳 20 席下限**。見 [[entities/pricing#方案可用性與帳務摩擦]]
- **10-11｜經 gateway／proxy 時，server-side classifier 檢查未送達就改計入用量** ⚠️。見 [[entities/pricing#當前生效的計費規則]]
- **10-09～11｜Haiku 5.5 依 prompt 長度分兩檔計價** ⚠️：逾 10 萬 token 改用 $0.50／$2.50，長脈絡不加價的待遇不適用。見 [[entities/pricing#模型 API 定價現況]]
- **10-09｜說明頁拿掉「改走額外計費需你明確同意」** ⚠️：開了 usage credits，額度用完就直接扣款；同日 Dashboards（beta）算進方案用量。條目見下方 10-09
- **10-06→10-24｜Claude for Startups 的免費 Team＋$1,000 額度暫停**，不受理新申請。見 [[entities/pricing#額度與通路的帳務坑]]
- **10-05 查證｜Sonnet 4.5 11-30 退役**（Claude API；夥伴平台另訂時程）。見 [[entities/pricing#模型 API 定價現況]]
- **09-22／09-28｜Opus 5.5 $4／$20、Sonnet 5.5 $2／$10 上線並成為預設**。見 [[entities/pricing#模型 API 定價現況]]
- **09-19｜Auto mode 改用 server-side classifier，分類器耗用不計費**（API、Enterprise、雲端通路）。見 [[entities/pricing#當前生效的計費規則]]
- **09-14｜週配額換軌** ⚠️：+50% 加成到期、永久 +25% 接手，水位約為加成期間的 83%。見 [[entities/pricing#現況]]
- **08-10｜Sonnet 5 維持 $2／$10**，原訂 9/1 漲到 $3／$15 的計畫取消。見 [[entities/pricing#模型 API 定價現況]]
- **09-22｜Opus 5.5 發布附帶限額重置**：官方稱提高五小時上限並給訂閱用戶一次可存著用的重置（2026-11-14 查證）。見 [[entities/pricing#當前生效的計費規則]]

---

## 定價與促銷（模型定價、方案設計）

#### 2026-12-22：「Holiday 2026 usage promotion」同日寫入兩份官方文件，確認假期促銷已正式生效

- **Official Docs 異動（diff 偵測）**：《[How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)》字數 8768→8775，新增「Holiday 2026 usage promotion」段、移除「What is the Max plan?」段。
- **同日另一份文件同步**：《[Claude Code May–August 2026 weekly limits promotion](https://support.claude.com/en/articles/15910845-claude-code-may-august-2026-weekly-limits-promotion)》字數 2895→2897，同步新增同名段落。
- **對照既有紀錄**：此前僅見 Simon Willison 實測確認假期訂閱戶獲 2 倍用量與一次免費配額重置（見 [[entities/opus-5-6]] 12-21 條）；今日官方文件同步收錄，代表促銷已正式生效、非單一開發者實測或謠傳。
- **同日媒體**：Notebookcheck 標題稱促銷「有但書」，但原文未附具體但書內容（Google News/Notebookcheck，2026-12-21）。
- **未載**：促銷適用方案範圍、截止日、但書具體條件；段落完整文字未被抓取到。查證屬實後移入 [[entities/pricing#當前生效的計費規則]]，現已先行記一筆，經過留在本頁。

#### 2026-12-18：Plans & Pricing 頁正式收錄 Claude Sheets、Claude Motion，Whiteboards／Motion 不再標示「(beta)」

- **Official Docs 異動（diff 偵測）**：[claude.com/pricing](https://claude.com/pricing) 字數 24,803→24,620，新增 7 段（Claude Motion／Claude Sheets 各自補「More information」段），移除 11 段（過渡期的「(beta)」組合敘述）。
- **對照既有紀錄**：11-10 條目曾記錄 Claude Data／Sheets／Whiteboards 以（beta）形式新增；本次「(beta)」字樣自頁面消失，Claude Motion 首度被獨立列名。
- **未載**：各項是否因此另計費或產生新用量規則；官方未發布對應的獨立計費公告，現行「算進既有方案用量、無獨立配額」規則（見 [[entities/pricing#當前生效的計費規則]]）是否沿用未經逐字確認。

#### 2026-12-16：Plans & Pricing 頁新增「Claude Partner Network」（企業經銷商）與「Startup program」段落

- **Official Docs 異動（diff 偵測）**：[claude.com/pricing](https://claude.com/pricing) 字數 24,743→24,803，新增 2 段：「More for enterprises」下的 Claude Partner Network（企業經銷商／reseller 方案）；Startup program。
- **同日來源**：CRN 報導 Anthropic 推出 Claude 經銷商（reseller）方案、首波先在亞洲上線（Google News/CRN，2026-12-15，僅標題可用）；與官方頁面異動時間點相符，推測為同一發布的官方頁面與媒體報導兩種呈現（推論）。
- **未載**：Partner Network／Startup program 的具體資格門檻、佣金或折扣結構、reseller 地區清單；CRN 報導除標題外無其他細節。
- 現行事實若查證屬實，將移入 [[entities/pricing#我的方案現在有什麼]] 或當前生效的計費規則。

#### 2026-12-10：Plans & Pricing 頁新增「Claude Duet」段落——private beta，邀請制，無獨立計費

- **Official Docs 異動（diff 偵測）**：[claude.com/pricing](https://claude.com/pricing) 字數 24,208→24,764，新增 9 段：Claude Duet private beta 說明、用量限制段、FAQ 等，細節見下「確認事實」。
- **確認事實**：Claude Duet 內含於 Pro、Max、Ultra、Team 方案，與既有 Claude 用量共用同一份方案上限，無獨立配額或額外計費；開放方式為私測邀請制（on request），非公開自助申請。
- **未載**：Claude Duet 本身是什麼功能（產品面見 [[entities/claude-duet]]）、邀請標準、private beta 期限。
- 完整規則見 [[entities/pricing#方案細節]]。

#### 2026-11-30：Plans & Pricing 頁新增 Google Workspace（beta）段落、Enterprise 座位說明改寫；API 定價頁新增 11 段

- **Official Docs 異動（diff 偵測）**：[claude.com/pricing](https://claude.com/pricing) 字數 24,064→24,174，新增 3 段（Claude for Google Workspace（beta）、Enterprise 座位價格說明改寫、年繳 20 席起說明）、移除 2 段；日報摘要稱數字仍為每席每月 $20 加稅、年繳、至少 20 席，與本頁 11-02 查證值一致。
- **API 定價頁**：[platform.claude.com 定價](https://platform.claude.com/docs/en/about-claude/pricing) 字數 30,587→30,840，新增 11 段，抓取片段含 Mythos 5.2 fast mode 可用平台說明、Billing 頁購買 credits 的最低購買額；其餘片段（Opus 5 $10／$50、Sonnet 4.5 列）為 diff 片段，是否改價未載。
- **現行牌價未因此改動**；逐字內容與是否改價待官方頁面查證。

#### 2026-11-12：API 定價頁新增自架版 Managed Agents 定價說明——不公開，洽客戶團隊

- **Official Docs 異動（diff 偵測）**：[API 模型定價](https://platform.claude.com/docs/en/about-claude/pricing) 字數 30,550→30,638，新增 1 段：自架版 Claude Managed Agents 的定價請洽 Anthropic 客戶團隊。
- **背景**：同日官方宣布客戶可自架 Managed Agents（private beta，經客戶團隊申請，[官方說明](https://claude.com/resources/articles/self-hosted-claude-managed-agents)，2026-11-28 查證）；自架版沒有公開牌價；既有 $0.08／session-hour 是否適用未載（見 [[entities/pricing#當前生效的計費規則]]）。

#### 2026-11-11：usage credits 說明頁再改版——新增「Refunds」節，購買一律不可退款；「Monthly API credits」段落被移除

- **Official Docs 異動（diff 偵測）**：[Manage usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans) 字數 10,373→10,786；新增 2 段、移除 3 段。
- **新增內容**：「Refunds」節載明 usage credits 購買不可退款，含取消訂閱或刪除帳戶的情況；帳戶刪除時剩餘額度作廢、不退款的句子同批重現（與 11-07 版本同義，位置有調整）。
- **移除內容**：「Monthly API credits for Max, Ultra, and Team plans」段落。訂閱附帶 API credits 的現行規則見 [[entities/pricing#我的方案現在有什麼]]，該段移除是搬家還是規則改變，抓取內容未載（已知範圍：Max／Ultra／Team 每月附 API credits，見 11-02 查證）。
- **同日官方介紹文**：[Claude Whiteboards、Sheets、Claude Data](https://claude.com/resources/articles/sheets-whiteboards-data)（HN 273 分）稱 Whiteboards 與 Sheets 以 beta 推出、Dashboards 轉正式更名 Claude Data；三者付費方案皆可用。
  - 介紹文未載用量；說明中心（[Sheets](https://support.claude.com/en/articles/18324300)、[Whiteboards](https://support.claude.com/en/articles/18324319-get-started-with-claude-whiteboards)，2026-12-05 查證）載明兩者算進方案上限，承接下方 11-10 條目

#### 2026-11-10：Plans & Pricing 頁新增 Claude Data／Sheets／Whiteboards（beta）段落，移除 Dashboards（beta）
- 官方定價頁字數 23,768→23,984，新增 7 段（Claude Data，以及 Data 搭配 Motion、Sheets、Whiteboards 的組合），移除 3 段（Claude Dashboards、Claude Motion and Dashboards）（Official Docs 變更偵測）
- 各組合歸哪個方案、是否另計費，抓取內容未列；同日 TechCrunch、Reuters、The Verge、Bloomberg 報導 Anthropic 推出 Sheets 等辦公產品與 Claude Meetings（見 [[entities/claude-meetings]]）
- 10-09 Dashboards（beta）曾載明算進方案用量；本次移除後該規則是否沿用至新產品未載

#### 2026-11-09：Claude Fable 5.2／Mythos 5.2 發布，牌價降兩成；Plans & Pricing 頁同步擴大 Fast mode、換代 Batch 示範模型

- **官方一手來源**：Anthropic 發布 [Fable 5.2 與 Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)，牌價 **$8/$40 per Mtok**，較前代（$10/$50）降兩成；1M context，快取讀取沿用 ×0.025。
- Claude Code v2.1.321 已將 Fable 5.2 設為預設模型（多家外媒同日報導，含 Reuters、Bloomberg）。
- **Official Docs 同日異動**：[API 定價文件](https://platform.claude.com/docs/en/about-claude/pricing)（新增 21 段）確認四版本皆為 ×0.025 快取倍率；[Plans & Pricing 頁](https://claude.com/pricing) Batch 示範模型換成 Fable 5.2、Sonnet 5（屬範例更新，非費率變動）。
- Fast mode 加速方案適用範圍由僅三款 Opus 擴大至 Fable 5.2（2x 標準定價、約 2.5 倍速度）。
- **完整定價表與推算見** [[entities/pricing#模型 API 定價現況]]、[[entities/pricing#一小時／一個月大概多少]]；模型能力面見 [[entities/fable-5]]。

#### 2026-11-07：官方 usage credits 說明頁大改版——新增帳戶刪除不退額度、auto-reload 措辭改寫，移除日本等地區 6 個月到期條款原文

- **Official Docs 異動（diff 偵測）**：[Manage usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans) 字數由 8,715 增至 10,355 字；新增 21 段、移除 11 段。
- **新增內容**：帳戶刪除後剩餘 usage credits 不予退還、不予退款；auto-reload 措辭改寫為「餘額低於門檻時自動購買額度」；新增「能否退款」問答、「購買用量包」段落（另有 16 段未列細節）。
- **移除內容**：舊版「餘額低於門檻自動加值」措辭、「部分地區（如日本）額度 6 個月到期」條款原文；**2026-11-14 查證新版**只寫「部分國家到期日可能不同」、未點名日本也未載 6 個月，數字細節指向 Consumer Credit Terms。
- **2026-12-12 查證該條款 §B.2**：居住日本者 2026-09-10 起購買的 credits 6 個月到期，加拿大／台灣不到期，見 [[entities/pricing#當前生效的計費規則]]。
- **與既有記錄的關係**：本頁與母頁多次引用此同一頁作為 usage credits 規則的單一來源（如 08-08、09-24、10-04、10-09 條目），本次為該頁最大規模改版之一。

#### 2026-12-09：GitHub Issue #47509 升至 212 👍、79 留言——Team 方案高階座位提案仍無官方回應

- **GitHub Issue #47509**：延續 10-31 的 195 👍、70 留言，累積至 **212 👍、79 則留言**（GitHub Issues，2026-12-09）；提案不變——Team 方案新增對等 Max 20x 的席位，現有最高為 Premium（官方只寫是 Standard 的 5 倍）。官方回應與時程未見。

#### 2026-10-31：GitHub Issue #47509 升至 195 👍、70 留言——Team 方案高階座位提案仍無官方回應

- **GitHub Issue #47509**：延續 09-19 的 151 👍、46 留言，累積至 **195 👍、70 則留言**（GitHub Issues，2026-10-31）；提案不變——Team 方案新增對等 Max 20x 的席位，現有最高為 Premium（官方只寫是 Standard 的 5 倍）。官方回應與時程未見。

#### 2026-10-16：官方 API 定價頁格式改版，Fast mode 拿掉「research preview」標籤

- **Official Docs 異動（diff 偵測）**：platform.claude.com/docs/en/about-claude/pricing 新增 3 段、移除 4 段；Opus 5／4.8／5.5 的 Fast mode 價格數字不變（$10/$50、$8/$40），新增段落僅格式補上「USD」單位標示。
- **非純格式的部分**：移除段落原文帶「in research preview」，新增段落已不再出現此字樣——Fast mode 的「研究預覽」標籤已從官方頁拿掉；同時移除「Fast mode 不適用於 Opus 4.7／4.6」的舊限制語句，兩款模型已非現行陣容，屬清理舊版文字，非新增限制。
%% 維運備忘：下方「模型 API 定價現況」Opus 5 細節原載「Fast mode（research preview，僅 Claude API）」（來源日 2026-08-08），已同批依本次官方文字更正 %%

#### 2026-10-14：官方 API 定價頁 Managed Agents 範例模型從 Opus 5 換成 Opus 5.5

- **Official Docs 異動（diff 偵測）**：platform.claude.com/docs/en/about-claude/pricing 新增 6 段、移除 7 段，範例標題由「...using Claude Opus 5」改為「...using Claude Opus 5.5」；新增段落含快取讀取、輸入、輸出三行計算與總額 **$0.428**。
- **確認事實**：40k／50k 輸入走快取情境下，總成本由 Opus 5 時代的 $0.525 降至 Opus 5.5 的 $0.428，對應上方「一小時／一個月大概多少」表與上方 Managed Agents 計費規則同步更新。
- **無快取情境已補查證（2026-10-14 當日 WebFetch 官方定價頁逐字核對）**：無快取總成本同步由 Opus 5 時代的 $0.705 降至 Opus 5.5 的 **$0.58**（input $0.20＋output $0.30＋session-hour $0.08），官方頁面兩套算例（無快取／快取）皆保留，diff 偵測當時未列全只是摘要截斷，非官方拿掉無快取版本。

#### 2026-10-10：官方 Plans & Pricing 頁新增「$100–$200/月 API 額度」段落，同日傳出免費 Team 試用與額度優惠暫停

- **Official Docs 異動**：claude.com/pricing 頁字數增至 22,083 字（+273），新增「$100 to $200/month in API credits」等片段（diff 偵測，非完整原文）；同時移除「Industries: Financial services」段。
- **Google News／Pasquale Pillitteri**：稱 Anthropic 今日暫停先前上線的免費 Claude Team 試用與每月 $1,000 API 額度優惠；此來源過往曾被查出以同網域發多語言重複報導（見 [[entities/pricing-archive#2026-09]] 09-23 條），單一來源，不採信為定案。
- **2026-10-24 查證**：「$100–$200/月」字樣即 [claude.com/pricing](https://claude.com/pricing) Max 卡片的「$100 to $200/month in API credits」，比較表列 Max 5x $100、Max 20x $200、Team 最高 $500／月（pooled）。
- **2026-10-24 查證（Team 席位）**：[官方文件](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers)載 Team 每 Standard 席 $20、Premium 席 $100、池上限 $500，不涵蓋 Claude Code 與 Claude apps。這是月度 API credits 福利的定價頁呈現，不是 Startups 暫停的官方版本；媒體 $200／$500 分屬 Max 與 Team，不矛盾。

#### 2026-10-09：官方說明中心三頁同步改版——usage credits 機制拿掉「需明確同意」與「購買用量包」措辭

- **Official Docs 同日三頁同步變動**：[Use Claude Code with your Pro or Max plan](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan)、[How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)、[Manage usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans)，字數均增長（各頁 +100～1,100 字）。
- **改版內容**：三頁均移除「過渡到 API 額度計費需使用者明確同意」的敘述，也拿掉「Buy usage bundles（購買用量包）」選項，改寫為「啟用 usage credits 後，額度用盡仍可繼續使用」。
- **對讀者的意涵**：既有「usage credits 是用量上限失效開關」規則不變，拿掉「需同意」措辭後，Max／Pro 用戶應重新至 `Settings > Usage` 確認開關現況，避免額度用盡後被動改走計費而不自知。
- **Manage usage credits 頁新增 15 段 FAQ**：含「能否在觸及週用量上限後繼續使用」，重申 session／weekly 兩種限制並存，與既有規則一致，未見新數字。

#### 2026-10-06：Anthropic 擴大 Claude Startups 計畫，媒體稱合格新創可領一年免費 Team＋$1,000 額度

- **媒體稱**：TechCrunch、CNBC、Quartz、Unite.AI 等至少 4 家同日報導 Anthropic 擴大 Claude Startups 計畫，合格早期新創可獲一年免費 Claude Team 方案＋$1,000 額度；官方計畫頁、資格門檻（公司階段、募資輪次上限）與適用席位層級（standard／premium）均未見本站查證，不得視為官方數字。
- **後續（2026-10-07）**：Android Headlines、Tech Edition（＋TechCrunch）、Dataconomy、Techish Kenya、Konsulteer 等至少 6 家媒體同步跟進報導同一方案，數字（一年免費 Team＋$1,000 額度）一致，資格門檻與席位層級細節仍未見官方頁面補齊。
- **2026-10-24 查證：Claude Startups 免費 Team／$1,000 額度已暫停**：[官方計畫頁](https://claude.com/programs/startups)載「current cohort is now full」、不受理新申請，審核中的申請未推進，無恢復日期。
- **暫停原因（媒體稱）**：Forbes（含 Australia 版）、AI Weekly 轉述 Sarah Wolf 的 X 貼文：資格條件未妥善調校致非新創也取得資格，前 48 小時申請量為前五個月的 21 倍；已兌換者保留、其餘重新審核。Startup Stack 夥伴折扣與 Applied AI office hours 續辦。
- **2026-10-11 查證**：官方方案頁 10-10 改版，但未寫暫停與生效時間；Startups 計畫頁仍無一手來源，暫停與否已於 2026-10-24 查證（見上條與「額度與通路的帳務坑」第 3 條）。
- **訊 2026-10-10 追蹤**：Google News／Pasquale Pillitteri（單一來源）稱已暫停免費 Team 試用與每月 $1,000 額度優惠，與同日官方 Plans & Pricing 頁新增 API 額度段落方向相符，但官方頁未明寫暫停與生效時間（2026-10-24 補：官方計畫頁已載申請額滿，Forbes 亦報導同事）。
%% 維運備忘：Team 分層官方資格與席位細節未經查證，暫不列入「我的方案現在有什麼」表，待官方說明中心或公告確認後補列 %%

#### 2026-10-05：Sonnet 4.5 退役日 2026-11-30 經官方查證屬實

- dev.to 報導 Sonnet 5.5 在 Terminal-Bench 4.0 拿下 70.6% 分、牌價為 Opus 5.5 一半（$2/$10 per Mtok，與本頁既有 Sonnet 5.5 牌價一致），同篇稱 Sonnet 4.5 將於 2026-11-30 退役。
- 經[模型棄用頁](https://platform.claude.com/docs/en/about-claude/model-deprecations)查證屬實：09-30 公告棄用、11-30 退役，建議遷移至 `claude-sonnet-5-5`；Bedrock、Google Cloud 另訂時程。

#### 2026-09（總結，原始條目已移出）
- 09-28 Claude Sonnet 5.5 上線，牌價 $2/$10 per Mtok（同 Sonnet 5）並取代其為預設；隨 Claude Code v2.1.284，支援 1M context，快取讀取 $0.10/Mtok（11-02 更正）。
- 同日 Plans & Pricing 頁 Batch 示範模型換成 Sonnet 5、Fable 5，屬範例更新，非費率變動。
- 09-22／23 Opus 5.5 $4/$20（Opus 5 為 $5/$25），官方稱執行成本省 40%；VentureBeat 的「便宜 60%」比的是 Fable 5.1（$10/$50），基準不同、不可互換。
- 09-23 官方確認隨 Opus 5.5 給訂閱用戶一次可存著用的限額重置、無「實驗性」字樣（11-14 查證）；單一來源稱的頁籤名稱與 10-22 到期日，官方頁面未載。
- 09-23 Claude Code cloud sessions 上線，新用戶最高 $250 額度；09-26 BleepingComputer 稱僅限 cloud sessions，09-27 gHacks 稱限 Pro 與 Max；到期日未見報導。
- 09-14 官方確認週用量換軌：+50% 促銷 09-13 到期，09-14 起標準週配額永久 +25%（約為加成期間水位的 83%），5 小時上限計算不受影響。
- 09-02 官方更正：週用量促銷延長至 09-13，並非 08-31 終止；Fable 5.1／Mythos 5.1 快取讀取降至標準輸入價 ×0.025（長對話最多省 75%）。
- 09-02 印度盧比訴求 Issue #17432 累積 213 留言、628 👍，Claude Code 涵蓋範圍仍無官方回應。
- 09-05 官方定價頁大改版（新增 110+／移除 168+ 段，字數約 24,384→20,870）；09-06 查證價格結構未變；同日媒體稱「重置 Claude 限制」，原文未取得。
- 09-06／09-19 Issue #47509（Team 方案增設對等 Max 20x 的高階座位）133 👍、35 留言增至 151 👍、46 留言，官方無回應。
- 原始條目見 [[entities/pricing-archive#2026-09]]

#### 2026-08（總結，原始條目已移出）
- 08-29 官方公告：09-14 起標準週配額永久 +25%（Pro、Max、Team、座位制 Enterprise），+50% 促銷原訂 08-31 到期，換算約減少 17%；09-02 官方又更正促銷延至 09-13。
- 08-18 官方確認 +50% 促銷延長至 08-31（HN 276 分）；Free 與 consumption-based Enterprise seat 不適用、5 小時上限不變；Geeky Gadgets 的「加倍」與官方數字不一致，不採信。
- 08-19 DevOps.com 的「當晚到期」查證為同一促銷的到期日交接點，並非另一項優惠。
- 08-10 Sonnet 5 $2/$10 永久化，取消 09-01 漲至 $3/$15；08-26 官方模型頁佐證；本站當時漏收，08-28 起把官方 API 定價頁納入監看。
- 08-08 官方 Help Center 查證 Fable 5：07-20 起 Max、Team premium、舊制 premium 座位標配至多週用量上限 50%；Pro 與 standard 座位改走 usage credits；四則矛盾報導收斂。
- 同批查證：一次性 credit 每帳戶 $100（Team 每 standard seat $100、每組織上限 $2,500），領取窗 08-02 關閉、09-17 到期；usage credits 預設關閉，auto-reload 每日兌換上限 $2,000。
- 08-11 usage credits 僅能在網頁版開通（行動 App 不行）；claude.com/pricing 列 Free／Pro／Max 分層。
- 08-21 查證更正：$35M 是 Defender Advantage Fund（資助修補開源漏洞組織），非企業導入 Mythos 5 的額度；Enterprise 跑 Mythos 5 掃描按標準 token 計費。
- 08-20／21 Reuters、Bloomberg（匿名消息）與 Techzine（單一來源）傳企業資料保留與自有雲端存放調整，09-01 官方 EFS 公告確認：資料留客戶自有雲端、免費；🔎 **查無官方**（標 2026-08-21｜查 Frontier Safeguards、資料保留｜複 2027-01-16）｜**EFS 監控資料保留天數**：官方未載。
  - 2026-12-19 查[官方公告](https://www.anthropic.com/news/enterprise-frontier-safeguards)（09-01）：只載「Fable 5 起導入 30 天資料保留」的一般政策，未說 EFS 客戶端監控資料是否同為 30 天。
- 08-17 印度盧比 Issue #17432 留言 210→212；07-13 官方只確認 Pro，Claude Code 涵蓋範圍仍未見確認。
- 08-01 XDA 稱多數人未留意 Fable 5 免費促銷改變了計費方式，僅標題、無新數字，是否同一事件待證實（推論）。
- 原始條目見 [[entities/pricing-archive#2026-08]]

#### 2026-07-29：印度盧比定價訴求 GitHub Issue #17432 互動持續攀升，距官方 07-13 回應已 16 天

- **互動量新高**：GitHub Issue #17432〈Feature Request: India-Specific Pricing Plans (INR) for Claude & Claude Code〉留言數由 07-09 查證的 205 增至 **210**、reactions 由 **598** 增至 **613**，遠超「高」門檻（GitHub Issue ≥50 留言）。
- **與已回應事實的張力（非官方政策異動）**：Anthropic 於 07-13 推出印度盧比計價（Pro 方案 Rs 2,000/月，見下方條目），當時視為對此訴求的官方首度回應。惟 issue 原始訴求同時提及 **Claude 與 Claude Code**，07-13 公告僅確認 Pro 訂閱定價，Max/Team/Enterprise 與 Claude Code 是否同步在地化未見報導；互動量在官方回應後仍攀升，可能反映此範圍缺口，也可能只是舊討論串持續累積，兩者均無從確認（僅記錄現象）。
- **用詞界定**：本則為使用者訴求延續，**非**「Anthropic 將推出新方案」——尚無官方聲明承諾進一步異動（GitHub https://github.com/anthropics/claude-code/issues/17432）。

#### 2026-07-24：Claude Opus 5 發布，官方稱定價為 Fable 5 的一半，與此前 MarkTechPost「維持原定價」說法方向不一致

- **官方公告**：Anthropic 發布 Claude Opus 5（[官方公告](https://www.anthropic.com/news/claude-opus-5)，2026-07-24 16:57 UTC，Hacker News 1587 分），稱定價為 Fable 5 的一半，相同成本下效能較 Opus 4.8 大幅提升；現為 Max 方案新預設模型、Pro 方案最強可用模型，取代 Opus 4.8 次旗艦地位。**與既有訊號的落差**：MarkTechPost（2026-07-14，見 [[topics/model-comparison]] 延伸閱讀）此前稱 Opus 5 將「維持原 Opus 定價」，與「砍半」方向不同；官方公告未給 $/Mtok 數字，以 Fable 5 $10/$50 推算半價約 $5/$25，屬讀者端推算而非官方確認。**後續（2026-08-08 查證、2026-08-20 複查一致）**：官方文件載明 **$5 / $25**，「unchanged from Claude Opus 4.8」——推算獲證實，兩則報導的方向差異隨之解消（同一組數字的兩個對照對象）。見上方「模型 API 定價現況」；能力面見 [[entities/opus-5]]。

#### 2026-07-21：Reddit 週熱門回顧 Fable 5 免費期延長史，社群觀察指向 Max／Team Standard 轉為計量存取

- **延期歷史彙整 + Max/Team Premium 稱轉為計量存取**：r/artificial 週熱門貼文（2026-07-20 07:56 UTC）整理 Fable 5 免費存取期限延後歷程（6/22→7/7→7/12→7/19），並指出 7/20 起 Max 與 Team Premium 方案轉為**計量存取（metered）**。**與既有矛盾訊號的關係**：本則社群來源方向與既有 07-19 Tech Times「Max 永久」說法相反，較接近 Dawn「用量上限 50%」與 07-18 Startup Fortune／the-decoder.com「收緊 Max/Team Premium 配額」的方向；惟本則僅為 Reddit 週熱門貼文，非官方公告，與既有官方層級矛盾報導並列記錄，不可視為官方定案（推論）。
- **Claude Code 額外延伸方案提醒**：同則貼文提醒讀者 Claude Code 另有 **2026-08-19** 到期的延伸方案值得關注，暗示 Claude Code 訂閱層與 Fable 5 免費期為兩條獨立的計費時程；具體延伸方案內容未見報導細節，待後續補充。
- **07-17 早期信號（回溯記錄）**：r/artificial 週熱門貼文（2026-07-17 18:48 UTC，標題帶問號，非確認事實）反映部分月付 $200 的 Claude.ai Max 用戶回報 Fable 5 存取遭停用；早於 07-18 官方訊號分歧報導兩天出現，可視為社群端最早察覺存取異動的訊號，但當時未經證實（推論：與 07-18/07-19/07-20 後續報導方向一致，顯示社群端偵測先於媒體確認）（Reddit r/artificial）

#### 2026-07-19：免費期到期日當天，Fable 5 存取政策再添兩則標題層級報導，仍未消解矛盾

- **Tech Times：「Max 永久、Pro Credits-only」（2026-08-10 官方查證確認屬實）**：標題稱 Claude Fable 5 訂閱限制調整為「Max 方案轉為永久提供、Pro 方案改為 Credits-only」。經 2026-08-08 官方 Help Center 查證（見上方「官方 Help Center 查證」段），此標題所述**方向正確**：Max 方案／Team premium seats 確為標配（不脫離、"permanent" 意指不下架），Pro 方案／Team standard seats 確改為 usage credits 按 API 費率計費——與 07-18 Startup Fortune／the-decoder.com「Pro 導向 API 計費」方向一致，兩則報導確實是同一政策的「方案別拆解」，非互斥（[Tech Times](https://www.techtimes.com/articles/320905/20260718/claude-fable-5-ends-subscription-limbo-permanent-max-credits-only-pro.htm)，2026-07-18）
- **Dawn：「併入 Max、Team Premium，用量上限 50%」**：標題稱 Anthropic 將把 Fable 5 模型以「50% 用量上限」的方式併入 Max、Team Premium 方案。**與 Tech Times 報導的落差**：若 Max 方案是「永久提供」（Tech Times），與本則「50% 用量上限」的描述無法完全對照——「永久」可能指存取權限本身不下架，「50% 上限」則可能指配額分配比例，兩者未必互斥，但缺乏官方公告確認具體機制（Google News/Dawn，07-18 12:50 UTC）
- **⚠️ 不擇一呈現**：本頁採「如實記錄矛盾」原則，兩則新報導均為標題層級資訊，與 07-18 已記錄的矛盾訊號一併保留，待官方於免費期到期後進一步公告釐清。

#### 2026-07-18：Fable 5 存取政策訊號分歧——「收緊限制」vs「設為永久」同日並存

- **收緊限制方向**：Startup Fortune（「Anthropic Limits Claude Fable 5 Access as It Runs Out of Compute」）與 the-decoder.com（另有媒體同步報導，「Anthropic slashes Claude Fable 5 limits in Max and Team Premium and pushes Pro users toward API pricing」）同日報導，Anthropic 因運算資源吃緊，大幅縮減 Max 與 Team Premium 方案的 Fable 5 使用配額，並將 Pro 方案用戶導向改用 API 計費。**與 Meta 運算力租賃洽談的呼應（推論）**：同日 [[topics/anthropic-business]] 記錄 Meta 據報洽談以 100 億美元規模租賃運算力予 Anthropic，兩則報導共同指向「Anthropic 運算需求已超出現有供給」的同一根因——對外租算力、對內收緊高階模型配額，是同一資源缺口下的一體兩面（推論）。
- **設為永久方向（矛盾訊號）**：Simon Willison 部落格同日（06:00 UTC，早於上述兩則收緊限制報導）引述官方 `@claudeai` Twitter 帳號發布內容，標題為「Claude make Fable 5 permanent」（將 Fable 5 設為永久）；原文於標題引述後即截斷，無更多細節可查證。
- **⚠️ 如實記錄矛盾，不擇一呈現**：兩則方向相反的報導同日出現，可能反映（a）官方公告本身存在時間差或表述模糊、（b）「設為永久」specifically 指某項功能/免費層級的一部分而非整體 Fable 5 免費存取、或（c）媒體對同一份公告有不同解讀。目前生效的免費期到期日仍為 **2026-07-19**（見上方「當前生效的計費規則」），實際政策走向待 7/19 前後官方進一步公告釐清。

#### 2026-07-17：交易員押注 Fable 5 免費期將第四度延長（市場猜測，非官方，07-18 獨立來源佐證）

- **市場押注，非官方公告**：Proactive financial news 報導交易員押注 Anthropic 將第四度延長 Claude Fable 5 免費使用期限。**注意**：此為財經媒體對交易員市場行為的報導，非 Anthropic 官方公告，目前生效的到期日仍為 **2026-07-19**（見上方「當前生效的計費規則」），未見變動。
- **07-18 獨立來源佐證**：Yahoo Finance UK（另有媒體同步報導）獨立報導同一押注方向，強化此市場預期訊號的傳播度，非新增事實。
- **對既有延長序列的意涵（推論）**：Fable 5 免費期已延長三次（06-09 原訂 6/22 → 07-01 明確 7/7 → 07-07/08 延至 7/12 → 07-12 再延至 7/19），交易員押注第四度延長顯示市場預期 Anthropic 對 usage-based billing 轉換將持續採取謹慎策略，與既有「Anthropic 對 Fable 5 計費轉換態度謹慎」的判斷（見 07-12 條目）方向一致；惟押注本身不構成事實依據，7/19 後實際走向仍待官方公告確認（Google News/Proactive financial news）

#### 2026-07-13/14：印度盧比在地化定價正式推出，回應長期社群訴求（重大）

- **官方推出印度盧比計價，Pro 方案 Rs 2,000/月**：TechCrunch、NDTV、Times of India、bestmediainfo.com 同步報導，Anthropic 為美國以外最大市場印度啟動盧比計價，Pro 方案訂為每月 **Rs 2,000**。**對採用率的意涵**：是官方首度正式回應下方 07-03 條目記錄的 GitHub Issue #17432（reactions 598、留言 205，長期無官方回應）印度在地化定價訴求，若能提升印度市場訂閱轉換率，將直接驗證此前「未回應在地化定價將影響全球最大開發者社群之一的轉換率」的推論；具體匯率換算基準、是否同步適用 Max/Team/Enterprise 方案未見報導細節，待後續補充（NDTV「Anthropic Starts India Pricing For Claude AI, Pro Plan At Rs 2,000」；TechCrunch「Anthropic starts localizing Claude pricing for India, its biggest market after the US」）
- **API 定價跨供應商比較難度浮上檯面（The Register）**：Google News/The Register（多家媒體同步報導）分析指出 Anthropic tokenizer 設計較複雜，使 API 定價與跨供應商成本估算更難以直接比較；僅標題式報導，無具體量化細節，惟此議題與印度盧比在地化定價同日出現，共同凸顯 Anthropic 全球定價透明度議題（推論：一為訂閱端在地化，一為 API 端可比性，兩者性質不同，不宜混為一談）
- **社群對 Fable 5 訂閱去留持續揣測（非官方，無新事實）**：Reddit r/ClaudeCode（2026-07-14，無週熱門標記）用戶詢問 Fable 5 是否會退出訂閱方案改為純點數（credit-based）付費，反映月付 $100 訂閱用戶對加購點數的不滿；同時 Reddit r/ClaudeAI · 週熱門（2026-07-10）另一貼文推論，隨 OpenAI Sol 上市成為同級競品，現階段將 Fable 5 移出訂閱方案的可能性不高，如同 Opus 4.5 上市後未被移出訂閱方案的先例。**注意**：兩則均為社群揣測，非官方公告，與上方「Fable 5 免費使用期限延長至 7/19 後是否轉 usage-based billing」的既有未決問題方向一致，可視為市場對該懸而未決政策的持續關注訊號（推論）（Reddit r/ClaudeCode；Reddit r/ClaudeAI）

#### 2026-07-12：週用量 +50% 促銷再延長至 7/19，Fable 5 免費期同步順延

- **官方公告**：Anthropic 官方公告（Hacker News 轉載，support.claude.com，2026-07-12 18:01 UTC）將原訂 5–7 月週用量 +50% 促銷再延長，效期由 7/13 延至 **2026-07-19**；適用範圍限定 **Pro／Max／Team 及舊制（席位制）Enterprise 方案**，**Free 方案與用量制 Enterprise 席位不適用**，5 小時額度不受影響。
- **Fable 5 免費期同步順延**：Fable 5 原訂 7/12 到期的免費使用期限（Pro/Max/Team 每週配額含 50% 用量）隨此公告同步延至 **7/19**，為繼 06-09（原訂 6/22）、07-01（明確 7/7）、07-07/08（延至 7/12）之後第三度延後轉為 usage-based billing 的時程。
- **競爭角度（推論）**：Google News/The Economic Times、Simon Willison（2026-07-12）分析指出，此次延長與 GPT-5.6 Sol 被業界認為屬同級模型有關，Anthropic 可能藉延後轉付費時程維持促銷期間對用戶的競爭吸引力；模型能力面比較詳見 [[entities/fable-5]]、[[topics/model-comparison]]。
- **注意**：連續三次延後同一到期日顯示 Anthropic 對 Fable 5 計費轉換採取謹慎策略（呼應既有 07-07/08 條目判斷），本次是首次明確與競品能力對標掛鉤的延後理由。

#### 2026-07-10：Wired 報導聚焦「Anthropic 要消費者為 Fable 5 付費」

- **媒體視角補充，非新政策**：Wired 報導「Anthropic Wants You to Pay Up for Claude Fable 5」，聚焦 Anthropic 要求消費者為使用 Fable 5 額外付費的趨勢。**注意**：此報導呼應既有 07-01（7/7 起 usage-based billing 生效）與 07-07/08（免費期限延長至 7/12）已記錄的政策時程，未見新的定價數字或時程異動，屬媒體對既有政策走向的解讀補充（Wired，2026-07-09 18:30 UTC）

#### 2026-07-07～08：Fable 5 免費使用期限再延長 5 天至 7 月 12 日

- **官方延長免費期**：Times of India、Forbes 報導 Anthropic 將 Claude Fable 5 免費使用期限再延長 5 天，由原定 2026-07-07 延至 **2026-07-12**；Pro/Max/Team 每週配額含 50% Fable 5 用量的過渡期同步順延。**注意**：這是繼 06-09（原定 6/22 轉消費制）、07-01（明確 7/7 為 usage-based billing 生效日）之後第二次延後轉換時程，顯示 Anthropic 對 Fable 5 計費模式轉換採取謹慎、分批延後的策略，可能反映對用戶留存或計費系統就緒度的顧慮（推論）（Times of India https://timesofindia.indiatimes.com/technology/tech-news/anthropic-extends-claude-fable-5-free-offer-till-july-12-eligibility-and-other-details-explained/articleshow/132255396.cms；Forbes https://www.forbes.com/sites/sandycarter/2026/07/07/claude-fable-5-extends-by-five-more-days-10-moves-to-make-now/）

#### 2026-07-04：企業版 Claude 支出控管（spend controls）功能上線

- **官方推出企業支出控管功能**：Tech Times 報導（07-04），企業導入 agentic AI 後帳單頻繁超出預算成為普遍痛點，Anthropic 針對企業客戶推出 Claude 支出控管功能協助管理成本。**注意**：報導僅描述功能定位，未揭露具體控管粒度（部門/團隊層級預算上限、per-user 報表、即時警報等 [[topics/enterprise-cost-management]] 長期呼籲的功能是否齊備）；是官方首次針對企業成本失控問題推出產品化解法，而非僅靠配額縮減或計費政策調整（推論：對正面臨 Uber 式成本失控的企業客戶構成留存誘因）。詳見 [[topics/anthropic-business]]、[[topics/enterprise-cost-management]]（Tech Times https://www.techtimes.com/articles/319687/20260704/claude-enterprise-spend-controls-arrive-agentic-ai-bills-blow-past-budgets.htm）

#### 2026-07-03：印度盧比定價需求（✅ 已於 2026-07-13 獲官方回應，見上方 07-13/14 條目）

- **GitHub Issue 要求 INR 在地化定價方案（持續發酵，互動量攀升）**：印度用戶在 `anthropic/claude-code` Issue #17432 要求 Anthropic 推出盧比計價方案，比照 OpenAI（ChatGPT）、Google（Gemini）已有的在地化定價。互動量持續攀升：留言數維持 **205**、reactions 由 👍594 增至 **598**（2026-07-09 查證），為近期社群需求類 issue 中互動量顯著較高者之一。**注意**：純社群 feature request，Anthropic 至今（07-09）仍無官方回應或時程承諾；若 Anthropic 未來跟進在地化定價，將直接影響印度市場（全球最大 AI 開發者社群之一）的訂閱轉換率（推論）（GitHub https://github.com/anthropics/claude-code/issues/17432）
- **✅ 已解決（2026-07-13 更新）**：Anthropic 於 07-13 正式推出印度盧比計價（Pro 方案 Rs 2,000/月），為此需求首次獲得官方正式回應，長期無回應狀態結束；詳見上方「2026-07-13/14：印度盧比在地化定價正式推出」條目

#### 2026-07-02：第三方實測確認 Sonnet 5 促銷定價，籲設為預設路由模型

- **dev.to 第一手定價實測**：作者計算確認 Anthropic 已將 Sonnet 5 以 $2/$10（每百萬 token）廣泛開放，優惠將持續至 **2026-08-31**，與官方 07-01 公告數字一致；文章建議開發者應將 Sonnet 5 設為**預設路由模型**而非僅作為用量上限的備援，以最大化促銷期內的成本節省（dev.to https://dev.to/tokenmixai/i-did-the-math-on-claude-sonnet-5-the-60-opus-discount-is-real-but-temporary-31pf）
- **注意**：優惠當時明確為「temporary」，8/31 後走向未見公告 —— **後續（2026-08-10）：Anthropic 宣布此定價永久化，取消 9/1 漲價，本則的到期風險已解除**（見 [[entities/pricing-archive#2026-08]] 08-10 條目）

#### 2026-07-01：Claude Sonnet 5 促銷定價 + Fable 5 計費架構調整

- **Claude Sonnet 5 促銷定價**：$2/Mtok（輸入）、$10/Mtok（輸出），發布時載明有效期至 2026-08-31（**該到期日後於 2026-08-10 取消，定價永久化**）；Claude Code 用戶以此定價使用新預設模型，相較 Opus 4.8 估計省 60% 成本。**對採用率的意涵**：若 Claude Code 預設路由切換至 Sonnet 5，重度使用者的月均 API 費用可能顯著降低，有助於緩解近期配額縮減導致的訂閱留存壓力（推論）。
- **Fable 5 計費架構調整**：Pro/Max/Team 方案 2026-07-07（7/7）前每週配額含 50% Fable 5；2026-07-07 後改為 usage-based billing（依用量計費）；Enterprise 方案需聯繫帳戶主管確認條件；定價細節另行公告。**注意**：此架構意味 7/7 後 Pro/Max 訂閱用戶使用 Fable 5 將不再包含在訂閱配額內，須另計費用；對重度使用 Fable 5 的用戶構成成本衝擊風險（推論）。**與 06-09 舊公告銜接說明**：06-09 條目記錄 Fable 5「6/22 前含括於訂閱、之後改為消費制」，本次公告明確 6/22–7/7 為過渡期（每週配額仍含 50% Fable 5），7/7 才是 usage-based billing 正式生效日；兩則公告方向一致、非互相矛盾，但 Anthropic 並未使用「過渡期」字眼，此銜接判斷為由兩則公告推得（推論）。此調整與同日公布的 Sonnet 5 促銷定價同屬毛利率相關政策，對公司財務面的意涵詳見 [[topics/anthropic-business]]。

**2026-06 定價與促銷**：Fable 5 定價發布（06-09）——$10/$50 per Mtok、context window 1M，6/22 前訂閱內含、之後改按用量計費；Mythos 5 定價更高、細節未公開；30 天資料保留政策涵蓋 AWS Bedrock；06-21 新增 AWS Bedrock 強制 provider data sharing 條款。社群一度誤植 Max 5x 為 $50/月（06-26），已依 05-14 官方公告更正為 Max 5x $100／Max 20x $200，雙 Max 5x 帳號可並行兩個 session 的性價比論點仍成立。原始條目見 [[entities/pricing-archive#2026-06]]。

**2026-05 定價與促銷**：模型別名退役警示＋Max 方案實質差異說明（05-23）、Anthropic 定價主導權強勁（05-13）。完整記錄見 [[entities/pricing-archive#2026-05]]。

## 成本案例與優化

- **訂閱制對 API 計費的價差已由三個獨立方法論量化在 40–44 倍區間**：Quesma（40 倍，2026-08-11）、modelplane.ai（44 倍，2026-07-23）、cookbook-meter 使用量換算（2026-08-14）互相佐證。
- 具名企業案例、省錢策略與完整時序見 [[topics/enterprise-cost-management]]，本頁不重複列。
- 個人層級費用失控事件（$6,000 徹夜運行、30 天 $514 成本分析等）已併入該頁時序。

---

## 相關

- [[entities/pricing]]：母頁，現在生效的規則、牌價與方案表
- [[entities/pricing-incidents]]：計費事故與額度異常
- [[topics/model-comparison]]：同一份工作換模型差多少
- [[topics/enterprise-cost-management]]：具名成本案例與省錢方法
- [[entities/pricing-archive]]：2026-04～06 的原始條目
