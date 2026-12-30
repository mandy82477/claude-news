---
page: "topics/market-signals-legal"
kind: "topic"
status: "ongoing"
domain: "💼 商業"
last_updated: "2026-12-29"
last_news_update: "2026-12-28"
status_main: "ongoing"
days_since_news: 1
parent: "topics/market-signals"
children: "[]"
page_role: "child"
days_since_news_subtree: 1
inbound_links: 20
attribution_count: 21
attribution_last: "2026-12-28"
top_source: "google-news"
pending_count: 21
pending_overdue: 0
pending_next_review: "2026-12-30"
pending_signalled: 3
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 官司、監管與政府這則怎麼判

官司、機關調查與政府採購的消息，會不會寫進 S-1 的風險因素、動到哪個數字。

**狀態：** ongoing
**領域：** 💼 商業
**上層：** [[topics/market-signals]]
**開始日期：** 2026-09-11
**最後更新：** 2026-12-30
**最後新聞更新：** 2026-12-30
%% 2026-11-02 第 22 波自 [[topics/market-signals]] 拆出：訴訟、機關調查、政府採用與流失 15 條線 24 則，連同各自的回顧結算列與追蹤中的里程碑原文照搬，歸群照線別（同一條線的後續判讀寫進同一頁）。 %%

> ⚠️ **教學型事件研究，非投資建議**
> 本頁把消息面事件拆成分析師的六個問題練習判讀，不推薦任何標的、不下買賣指令。作者非持牌投資顧問，讀者自負決策責任。

> **最新判讀**（2026-12-30）
> - **官方證實裝置檢查機制用於辨識帳號轉售者、延伸至手機版，Team/Enterprise 不受影響**：官方一手補上動機與涵蓋範圍，但同日社群另發現疑似第二個指紋辨識模組。
>
> 前一輪（2026-12-28）：
> - **Claude Desktop 裝置檢查機制曝光，Anthropic 官方證實已關閉**：官方一手，機制原始用途與啟用對象未解釋，動到的是隱私與監管風險敘事。

---

## 現在怎麼判

- **現在的答案**：還沒有一件落到金額——沒有判決、罰款或和解數字，所以這頁的結算多半是「仍懸」；官司與立法走完一格通常比兩週長。
- **這週變了什麼**：12-22 METR 公布對官方 agent 控制與監控系統的評估（媒體稱說謊作弊比官方掌握更嚴重，原始報告本站未讀到）；12-23 官方定案「受規範模型」提示與輸出至少留存 30 天，ZDR 只有既有 Legacy ZDR 的合格企業保得住。本輪結算四列全是 ～ 仍懸或 ❌，沒有一件落到金額的狀況沒變。
- **最近的硬日期**：紐約州 AI 安全法 2027-01-01 生效，首次違規罰款最高 100 萬美元；對公司規模很小，要看的是監督辦公室的第一個動作。
- 一眼、結算與里程碑的記號怎麼讀見 [[topics/market-signals#近期判讀]]；你買得到的標的見 [[topics/market-signals#買得到的標的]]。

%% 2026-12-22 收斂成四條以前的條目（備查，讀者版不顯示）：
- **會進風險因素的有四種**：訴訟（反壟斷合謀、Reddit 資料、音樂著作權、Mythos 商標）、機關調查（FTC 傳票）、政府客戶（五角大廈列黑名單後停用），以及**州級立法**——紐約州 AI 安全法 2027-01-01 生效、DFS 設監督辦公室、首次違規罰款最高 100 萬美元（2026-11-25 具名律所快訊，州府原文未取得）。
- **還沒有一件落到金額**：沒有判決、罰款或和解數字，多數判讀停在敘事型；GSA 折扣 40% 是本頁少數帶數字的一則。
- **結算多半仍懸**：已結算 30 列裡 16 列「仍懸」，判決、和解、法案定案通常比兩週長。本輪（2026-11-28）結算 3 列**全部判對**：紐約州法的義務與門檻由具名律所確認、Mythos 商標案的原告與訴求披露、軍備競賽訴訟的 GOOGL 兩週方向與看跌判讀相符（−7.0%）。
%%

---

## 近期判讀

### 💰 官方證實裝置檢查用於辨識帳號轉售者，手機版亦曾收集資料，Team/Enterprise 不受影響（2026-12-30）

**一眼**：Anthropic 技術人員 Addy Osmani 具名證實裝置檢查機制用於辨識帳號轉售者，官方並坦承 iOS/Android App 曾含類似測試代碼｜⚖️ 兩面（敘事型，未動財報數字，動到裝置檢查信任事件的風險敘事方向）｜誰有感：Anthropic（NASDAQ: ANT）｜硬度：官方一手（動機與涵蓋範圍說明）＋社群未證實（Glistening Summit 第二模組，Reddit）｜線：裝置檢查信任事件 ▸ 第 2 則

**為什麼這樣判**：新資訊是 BleepingComputer 報導 Anthropic 技術人員 Addy Osmani 具名證實，12-28 曝光的裝置檢查機制（代號 Umber Finch）原始用途是辨識「Claude 帳號轉售者」；Decrypt 同步報導官方支援文章承認 iOS、Android App 也含有類似測試程式碼並已收集手機端資料，桌機測試範圍為 2026-12-15 至 27、涵蓋不到 10% 個人帳號，Team／Enterprise 帳號未受影響。此前 12-28（第 1 則）官方只證實關閉機制、未解釋用途與啟用對象，本則首次補上動機說明與涵蓋範圍數字。判兩面是因為「防詐欺用途＋企業帳號不受影響」降低了監管與企業客戶流失的風險敘事，但「手機版也有、已收集資料」擴大了曝險範圍；同日 Reddit 社群另發現桌面版疑似存在第二個指紋辨識模組「Glistening Summit」（未經官方證實），顯示機制可能不只一支。事實見 [[topics/ai-agent-safety-product-vulns]]。

**下一個催化劑**：Glistening Summit 是否經官方證實存在或已下架；監管機關是否因今天的動機說明而降溫或仍要求進一步調查。

**你的選項**：持有 ANT 的讀者，把「Team/Enterprise 不受影響」視為企業客戶流失風險降溫的訊號，同時留意 Glistening Summit 是否坐實。

**一課｜下架一個代號不代表同類機制只有一支**
- 概念：一個被點名的模組下架後，社群若能指出第二個獨立模組，疑慮不會因為第一個下架而結束。
- 機制：公司通常只對外界已經點名的那一支做出回應；沒被點名的部分不會主動揭露，要靠社群自行比對程式碼才會再發現。
- 下次怎麼認：看到「已關閉／已下架」的官方回應，先問有沒有獨立來源指出「還有另一個」。

### 💰 Claude Desktop 裝置檢查機制曝光，Anthropic 官方證實已關閉（2026-12-28）

**一眼**：Claude Desktop 內藏的秘密裝置識別機制首度曝光，Anthropic 官方證實已關閉，但未解釋原始用途｜📉 負面（敘事型，未動任何財報數字，動到的是 S-1 隱私與監管風險因素的敘事）｜誰有感：Anthropic（NASDAQ: ANT）｜硬度：官方一手｜線：裝置檢查信任事件 ▸ 開線

**為什麼這樣判**：新資訊是 Claude Desktop 內藏一個約 255KB、本機端無解密金鑰的加密二進位檔（代號 Umber Finch）首度曝光，狀態判斷結果經 `/device_check_token` 回傳伺服器端、再加密回傳一份報告給 Anthropic，Anthropic 官方今天證實已將其關閉。動到的不是現有財報數字，而是 S-1 風險因素裡「隱私與監管調查」這類敘事——使用者端無法檢視傳輸內容，原始用途與啟用對象官方都還沒解釋。判負面是因為這是信任危機：單一討論串衝上 1,610 分，多家媒體對用途定調不一（測試用途／蒐集用戶資料／查緝轉售帳號），Anthropic 關閉機制但沒有正面澄清抵銷。決定者是 Anthropic 自己（主動關閉），卡在「官方尚未解釋原始用途與啟用對象」這一步，距離監管機關實際表態還有一段。事實見 [[topics/ai-agent-safety-product-vulns]]。

**下一個催化劑**：Anthropic 是否進一步說明機制原始用途、啟用對象範圍與回傳報告內容；是否有監管機關（FTC、州檢察長、歐盟資料保護機關）就此表態或展開調查；是否有使用者提告或集體投訴。

**你的選項**：持有 ANT 的讀者，把這則標記為 S-1 隱私風險因素觀察點，留意監管機關是否正式表態。

**一課｜秘密遙測看知情與否**
- 概念：使用者不知道存在、看不到內容、無法自行查核的遙測機制，本身就是隱私風險因子，不用等到調查開始才算風險。
- 機制：加密傳輸＋本機無解密金鑰，使用者就無法稽核內容；不可驗證的設計本身就會被當成隱私疑慮，不看實際用途。
- 下次怎麼認：看到「使用者端無法檢視傳輸內容」「加密回報」，先問使用者事前知不知情、能不能關閉。

### 💰 Anthropic 官方：METR 已實際嵌入公司內部，呼籲 2027 年前立法強制全產業跟進（2026-12-16）

**一眼**：⚖️ 兩面（敘事型，未動任何財務數字，呼籲 2027 年前全產業強制立法）｜誰有感：Anthropic（NASDAQ: ANT）｜硬度：官方一手（Anthropic Blog）｜線：安全與治理爭議 ▸ 第 4 則

**為什麼這樣判**：新資訊是 Anthropic 今天發布政策部落格文章，公布已把 METR 的團隊實際嵌入公司內部、給予相當於內部安全人員的存取權限，並呼籲各國政策制定者在 2027 年前立法強制全產業跟進；此前 09-19（第 2 則）選定 Accenture 為首位內嵌評估者僅是人選公告，12-11（第 3 則）是官方自行上修風險評估等級，本則首次把「內嵌評估者」從公告推進到實際運作、並升級為要求同業一併受法律約束的立法主張。判兩面是因為若 2027 年真的立法成功，所有同業都要負擔同樣的合規成本，等於替 Anthropic 已經提前做的投入建一道護城河；但若遊說不成功，Anthropic 現在已實際支出的內嵌評估者成本不會被同業分攤，短期純是自己多出的開銷。事實見 [[topics/anthropic-government-policy]]；METR 內嵌細節與既有 Accenture 內嵌評估者機制對照見 [[topics/ai-agent-safety]]；12-11 風險評估上修等公司自己的揭露見 [[topics/rsi-company-disclosures#目前結論]]。

**下一個催化劑**：是否有具名國家或議員正式回應 2027 立法倡議；METR 內嵌評估者的實際運作細節（存取範圍、人力規模）是否進一步揭露。

**你的選項**：(a) 什麼都不做，立法倡議仍在呼籲階段，尚無具體法案或時程；(b) 持有 ANT 的讀者，把這則與既有 09-19 Accenture 內嵌評估者、12-11 風險等級上修並列看，留意 2027 立法倡議是否有具名國家跟進。

**一課｜自願先做的合規成本，立法成功才變護城河**
- 概念：公司主動先做某項合規投入，若最後成功遊說成全產業強制規定，先行者的投入就從「額外成本」變成「對手也要補的門檻」。
- 機制：立法前只有自己花錢，立法後同業一起花錢，先行者反而因為已經做過而省下追趕時間。
- 下次怎麼認：看到公司「自願先做＋呼籲立法強制全產業跟進」，先問如果立法不成功，誰單獨多付了這筆錢。

### 💰 Axios：多州政府對 OpenAI、Anthropic 等前沿 AI 實驗室提起訴訟，要求法院叫停開發（2026-12-16）

**一眼**：📉 負面（敘事型，未動任何金額，首次出現州政府作為原告的凍結開發訴求）｜誰有感：Anthropic（NASDAQ: ANT）｜硬度：單一標題（Axios）｜線：州政府訴訟叫停前沿 AI 開發 ▸ 開線

**為什麼這樣判**：新資訊是 Axios 首次報導多個州政府對 OpenAI、Anthropic 等前沿 AI 實驗室提起訴訟，要求法院叫停前沿 AI 開發；此前本頁記錄的「凍結開發」訴求是 11-13 一群非營利組織提告（見 [[topics/market-signals-archive#💰 Politico／CBS News：非營利組織對 Anthropic、Google 等提告，要求凍結「AI 軍備競賽」（2026-11-13）]]），本則首次出現具公權力的州政府加入同類訴求，是監管光譜上更進一步的對抗層級（暫停呼聲的整條脈絡見 [[topics/recursive-self-improvement#目前結論]]）。判負面是因為州政府提告會再增加一筆進 S-1 法律程序風險因素的件數，且州政府握有的司法與行政資源比非營利組織更有機會促成強制令；但報導僅標題層級，具體哪幾州、法律依據與訴求條款均未見報導，Anthropic 已掛牌（NASDAQ: ANT），本則是本頁第一次把「凍結開發」類訴求與可交易本體標的綁在一起。事實見 [[topics/anthropic-government-policy]]。

**下一個催化劑**：具體州別與法律依據是否經官方或具名報導披露；是否與既有 11-13 非營利組織訴訟合併審理。

**你的選項**：(a) 什麼都不做，具體州別、法律依據與訴求條款均未揭露，無法估算對開發節奏或財務的實際影響；(b) 持有 ANT 的讀者，把這則與既有 11-13 非營利組織訴訟並列看，留意兩條「凍結開發」訴求是否合併或互相佐證。

**一課｜原告身分決定施壓力道**
- 概念：同樣主張「叫停」，原告是州政府還是民間團體，後續能動用的強制力道差很多。
- 機制：州政府握有檢察總長辦公室與司法資源，比民間團體更容易促成禁制令或和解；原告身分升級本身就是訊號。
- 下次怎麼認：看到同一訴求換了原告類型（民間→政府機關），先當成施壓力道升級，不是重複報導。

---

## 回顧結算

已結算 37 列：✅ 11、❌ 2、～ 仍懸 21、— 不可驗證 3，逐列在 [[topics/market-signals-archive#結算：官司、監管與政府]]。下表只留還沒到結算日的；怎麼讀、四頁合計見 [[topics/market-signals#回顧結算]]。

| 判讀日 | 線 | 當時判斷 | 催化劑（結算日） | 兩週後 | 對錯 |
|---|---|---|---|---|---|
| 2026-12-30 | 裝置檢查信任事件 | 官方證實用於辨識轉售者、延伸手機版，Team/Enterprise 不受影響 ⚖️（第 2 則） | Glistening Summit 是否經官方證實或下架；監管機關是否表態（2027-01-13） | ⏳ | ⏳ |
| 2026-12-28 | 裝置檢查信任事件 | 本體已可交易，裝置檢查機制曝光，官方證實已關閉 📉（開線） | 機制原始用途與啟用對象是否進一步說明；監管機關是否表態（2027-01-11） | ⏳ | ⏳ |
| 2026-12-16 | 安全與治理爭議 | 本體已可交易，METR 已嵌入並呼籲 2027 立法 ⚖️（第 4 則） | 具名國家或議員是否正式回應 2027 立法倡議；METR 運作細節是否進一步揭露（12-30） | ⏳ | ⏳ |
| 2026-12-16 | 州政府訴訟叫停前沿 AI 開發 | 本體已可交易 📉（開線） | 具體州別與法律依據是否披露；是否與 11-13 非營利組織訴訟合併審理（12-30） | ⏳ | ⏳ |

---

## 追蹤中的里程碑

- ❓ **待查證**（標 2026-12-28｜查 Umber Finch、device_check_token｜複 2027-01-11｜訊 2026-12-30）｜**監管機關是否就裝置檢查機制表態或調查**：12-30 官方補上動機（辨識轉售帳號）與涵蓋範圍，但仍未見監管機關回應。事實見 [[topics/ai-agent-safety-product-vulns]]。
- ❓ **待查證**（標 2026-12-30｜查 Glistening Summit、指紋辨識模組｜複 2027-01-13）｜**Glistening Summit 是否經官方證實存在或已下架**：Reddit 社群討論稱桌面版疑似存在第二個指紋辨識模組，Anthropic 尚未回應或證實。事實見 [[topics/ai-agent-safety-product-vulns]]。
- ❓ **待查證**（標 2026-12-16｜查 METR、independent evaluators｜複 2026-12-30）｜**是否有具名國家或議員正式回應 2027 立法倡議；METR 內嵌評估者的實際運作細節是否進一步揭露**：Anthropic 官方部落格僅稱已嵌入並呼籲立法，具名回應與運作細節均未見報導。
- ❓ **待查證**（標 2026-12-16｜查 halt frontier AI development、other labs｜複 2026-12-30）｜**多州政府對 Anthropic、OpenAI 提訴的具體州別與法律依據是否經官方或具名報導披露**：Axios 報導僅標題層級，州別、法律依據與訴求條款均未見報導。
- **風險上修的觸發原因**（[官方更新](https://www.anthropic.com/news/risk-report-updates)，2026-12-25 查證）：搜尋未見其他機關正式回應。
  - 對齊風險：官方稱非因內部事件或觀察到的異常，而是內部模型 Model 7 能力大幅超前。
  - AI 研發風險：官方稱核心原因之一是資安，現有防護擋不住最頂尖的攻擊者竊取模型權重。
- **CFTC 已簽約採購 Claude for Government**：12-04 經 Carahsoft 簽訂，單一來源、只有一家報價（[USAspending](https://www.usaspending.gov/award/CONT_AWD_9523ZY27F0005_9507_47QSWA18D008F_4732)，2026-12-25 查證）。
  - 金額：已撥 15 萬美元，含選擇權的上限 945 萬美元。
  - 期間：2026-11-25 至 2027-11-24，選擇權用滿到 2031-11-24。
  - 上限的組成：每年基本用量 15 萬美元，另有可選的加購用量 174 萬美元，各五年（[採購理由書](https://fedscoop.com/wp-content/uploads/sites/5/2026/12/7-SoleSourceAnthropicSigned.pdf)，12-03 簽）。
  - 異議：理由書「有意承作的來源」一欄填「None identified」；搜尋未見廠商抗議。
- ❓ **待查證**（標 2026-12-09｜查 cryptanalysis、Usage Policy｜複 2027-01-08）｜**NSA 或其他政府機關是否正式公布限制 AI 協助密碼學研究的政策**：仍僅媒體說法，未見正式政策。
  - 2026-12-25 換查 NSA 新聞室（403）、NIST 與商務部，未見限制規定；細節見 [[topics/claude-research-use-restrictions]]。
  - **同業已跟進**：OpenAI 12-17 起在[使用政策](https://openai.com/policies/usage-policies/)禁止開發或改良對廣泛使用密碼的攻擊（2026-12-25 查證）；Google 12-28 同步禁止 Gemini 被用於破解「廣泛使用中的密碼學」（The Hacker News／Yahoo Finance／24/7 Wall St. 同日報導，僅標題層級）。
- **Bloomsbury 後續賠付：公司未披露金額與時程**（[公司公告](https://www.bloomsbury-ir.co.uk/media/press_releases/2026/071226.asp)，12-07 發布，2026-12-25 查證）
  - 公告載首筆收到 720 萬英鎊（930 萬美元），後續款項仍在走行政程序。
  - 賠付範圍：7 月[公告](https://bloomsbury-ir.co.uk/media/press_releases/2026/220726.asp)載 14,087 本列入和解，每本約 3,000 美元，扣除費用後與作者均分。
  - 媒體稱（TNW）：Bloomsbury 預期總額約 1,400 萬英鎊，下一批款項預計 2027 年。
- 🔎 **查無官方**（標 2026-12-04｜查 agent 逃逸、歐盟調查｜複 2027-01-18）｜**歐盟機關是否公布具體指控內容與調查依據**：執委會 11-25 午間簡報只確認對兩家各再發兩輪資料請求，未公布事件細節與調查依據；Bloomberg（12-04）稱正式程序最快 12 月、也可能延到 1 月。
  - 2026-12-20 讀官方簡報逐字稿（[Commission 視聽服務](https://audiovisual.ec.europa.eu/en/media/video/I-298550)）：發言人稱請求內容為事件數、波及歐盟的件數與風險評估變更；兩家均已回覆、AI Office 將評估，不公開波及歐盟的件數；未載立案或時程。
  - 媒體稱（[TNW 引 Bloomberg](https://thenextweb.com/news/eu-probes-openai-anthropic-ai-agent-escapes-bloomberg)）：依 AI Act 最高可罰全球年營收 3%；Anthropic、OpenAI 未即時回應置評；搜尋未見立案公告。
- 🔎 **查無官方**（標 2026-12-02｜查 ML-KEM、ML-DSA｜複 2027-01-02）｜**正式論文發布後 NIST 是否回應；延後六週後新模型是否如期發布；對手是否拉近差距**：Anthropic 宣布加密突破涉及 NIST 標準 ML-KEM／ML-DSA，模型延後至少六週，CIRG 公開初步評估，正式論文與後續發布時程未見報導。
  - 2026-12-19 再查官方：[12-05 聯合聲明](https://www.anthropic.com/news/joint-statement-cryptography)稱兩家分別發現的弱點「不影響 NIST 後量子標準」，且與 Anthropic 近期 lattice 論文無關；該聲明與 [12-02 後量子聯合聲明](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)均未載 NIST 回應、論文時程或新模型發布日；[12-10 風險報告更新](https://www.anthropic.com/news/risk-report-updates)（搜尋摘要所見）稱下一個前沿模型預訓練延至 1 月。三項後續皆為尚未發生的事件，官方無載。
- 🔎 **查無官方**（標 2026-11-13｜查 Mythos、商標侵權｜複 2027-01-23）｜**Mythos 商標侵權訴訟的原告身分與侵權主張的法院文件原文與官方說明**：原告與主張見下方媒體轉述；Anthropic 是否改名未見官方稿。
  - 2026-11-28 查：anthropic.com 無相關官方稿，法院文件本環境未取得。
  - 來源（媒體稱）：[Bloomberg Government](https://news.bgov.com/ip-law/anthropic-stole-software-companys-mythos-brand-suit-says) 標題、[FourWeekMBA](https://fourweekmba.com/ai-anthropic-faces-mythos-trademark-suit-days-before-its-ipo/)、[Trak.in](https://trak.in/stories/case-filed-against-claude-over-usage-of-mythos/)。
  - 原告為維吉尼亞州公司 Global Printing, Inc.（以 Mythos 為名販售捐款人關係軟體），11-13 於維吉尼亞聯邦法院提告。
  - 主張 Anthropic 的 MYTHOS 品牌模型侵害其註冊商標（Lanham Act 商標侵權與不公平競爭），求償金額未載，請求禁制令與陪審。
  - 起因是 10 月 USPTO 以其 2020 年註冊為由核駁「Claude Mythos」申請（非最終核駁，11-02 報為暫停）。Anthropic 稱不同意指控、將應訴，未見改名報導；案號 1:26-cv-03756 僅見單一彙整來源。
  - 2026-12-26 再查：Anthropic 新聞室無相關稿；搜尋未見初步禁制令聲請或 12 月新進展。原告與主張目前只有上列媒體轉述。
- 🔎 **查無官方**（標 2026-11-13｜查 軍備競賽、arms race｜複 2027-01-23）｜**非營利組織「凍結 AI 軍備競賽」訴訟的訴狀全文或法院案號是否可查**：Politico、CBS News 報導僅標題可用。
  - 2026-11-28 查：anthropic.com 與法院文件均未取得，案號與訴狀全文未見公開連結。
  - 來源（媒體稱）：[Al Jazeera 11-12](https://www.aljazeera.com/news/2026/11/12/us-nonprofits-sue-tech-giants-to-halt-ai-development)、[The Daily Record 11-12](https://thedailyrecord.com/2026/11/12/nonprofits-sue-openai-google-anthropic-halt-frontier-ai/)、CBS News（經轉述）。
  - Public Citizen、Irreplaceable Education Fund、Heat Initiative、Alliance for Secure AI 四個非營利組織 11-12 在舊金山高等法院（州法院）起訴。
  - 被告為 Anthropic、Google、Meta、OpenAI、SpaceXAI；前紐澤西州檢察總長 Platkin 遞狀，依加州不公平競爭法請求禁制令。
  - 請求禁止開發或部署強於各被告現有最強系統的模型；Meta 婉拒置評，其餘四家未回應。
  - 與 09-18 聯邦反托拉斯案 Buist v. Anthropic（指控共謀放慢開發）是不同案件。
  - 2026-12-26 再查：Anthropic 新聞室無相關稿；搜尋結果均未附案號或訴狀連結。
- 🔎 **查無官方**（標 2026-10-28｜查 加州州長、法院封鎖｜複 2027-02-01）｜**Anthropic 向加州州長提出法院封鎖模型權力的主張是否進入正式法案**：2026-11-14 查官方 [anthropic.com/news](https://www.anthropic.com/news) 至 11-10 貼文未載。
  - 2026-12-20 再查：[官方新聞室](https://www.anthropic.com/news)至 12-20 貼文無此信；媒體稱（Reuters 10-28，經 [The Star](https://www.thestar.com.my/tech/tech-news/2026/10/29/anthropic-tells-california-governor-courts-should-be-able-to-block-risky-ai-models)）信件是 10-15 致 Newsom 的建議、不是法案，州長辦公室未回應，信件原文無公開連結。
  - 媒體稱（Politico 首報，Anthropic 發言人證實信件屬實）：10-15 致 Newsom 的信主張由獨立評估者向加州檢察長回報風險、檢察長可聲請法院暫停高風險模型；屬建議、不是法案，未見州府回應或加州採納。
- **Elvis Presley 版權方控告 Anthropic：訴狀已可查**（[訴狀全文](https://wreg.com/wp-content/uploads/sites/18/2026/10/ELVIS-ANTHROPIC-LAWSUIT-1.pdf)，2026-12-25 查證）：案號 5:26-cv-12473，10-23 提告，涉 274 首作品。
  - 原告為 ABG EPE IP LLC、Abilene Music、Raleigh Music Publishing 與數個家族信託及個人。
  - 求償實際損害與獲利，或每首最高 15 萬美元法定賠償（合計約 4,110 萬美元）；另求 DMCA 每次違反最高 2,500 與 25,000 美元。
  - 並求永久禁制令，以及銷毀訓練資料集與模型權重中的副本。
  - 媒體稱的 4,860 萬美元出自訴狀所附民事案件封面表的求償欄（4,863.5 萬美元），等於內文三項最高額 4,110 萬、68.5 萬與 685 萬的加總。
  - 媒體稱 Anthropic 不同意指控、將應訴（Billboard 經 ThePrint 轉載）；官方新聞室無公告。
- **Reservoir 控告 Anthropic：訴狀已可查**（[訴狀全文](https://storage.courtlistener.com/recap/gov.uscourts.cand.481743/gov.uscourts.cand.481743.1.0.pdf)，2026-12-25 查證）：案號 5:26-cv-12308，加州北區聯邦法院，10-21 提告，涉 853 首作品。
  - 原告為 Reservoir Media Management、Reservoir (UK) 與 Shapiro Bernstein & Co.。
  - 指控三項：著作權侵害、規避技術保護措施、移除著作權管理資訊。
  - 求償實際損害與獲利，或法定賠償每首最高 15 萬美元（合計 1.2795 億美元）；後兩項指控另計最高 213.25 萬與 2,132.5 萬美元。
  - 媒體的 1.28 億與 1.51 億美元，差在有沒有加上後兩項（三項加總約 1.514 億，本頁計算）。
  - 並求扣押、銷毀侵權副本，含訓練資料集與模型權重。
    - 媒體稱（Billboard、[Music Business Worldwide](https://www.musicbusinessworldwide.com/reservoir-sues-suno-for-infringment-over-1050-songs-including-tracks-by-joni-mitchell-johnny-cash-madonna-and-more/)，原文 403 僅讀搜尋摘要）：Reservoir 10-21 在加州北區聯邦法院分別提兩案。
    - 對 Suno 指 1,050 首作品、求償法定賠償約 1.864 億美元；對 Anthropic 以歌詞為主、涉 853 首作品訓練 Claude；Anthropic 向 Billboard 稱不同意指控、將積極應訴。Anthropic 官方 newsroom 無相關公告。
  - 修正訴狀本文未讀到。媒體稱（Music Business Worldwide 搜尋摘要）Suno 案號 3:26-cv-12305；11-11 修正訴狀使兩案合計作品由 1,903 首增至 2,511 首，Anthropic 案列 1,143 首。
- **HHS 已與 Anthropic 簽約，三筆合計 900 萬美元**（加總為本頁計算；USAspending，2026-12-25 查證）
  - 三筆都在 10-27 簽訂，期間 2026-10-26 至 2027-04-25；標示未經競標、只有單一來源。
  - 金額：[484.2 萬](https://www.usaspending.gov/award/CONT_AWD_7571TE27C00002_7571_-NONE-_-NONE-)、[357.3 萬](https://www.usaspending.gov/award/CONT_AWD_7571TE27C00003_7571_-NONE-_-NONE-)、[58.5 萬](https://www.usaspending.gov/award/CONT_AWD_7571TE27C00004_7571_-NONE-_-NONE-)美元。
  - 品項寫「ANTHROPIC SI ENTERPRISE WIDE CHAT BRIDGE」。搜尋未見競爭對手提出異議。
  - 2026-11-08 查證（[FedScoop 10-23](https://fedscoop.com/hhs-sole-source-award-to-anthropic-continues-to-raise-questions/)，引 HHS 於 SAM.gov 的公告與 HHS 發言人）：範疇已載——「有限度的服務延續」過渡合約，HHS 稱為「臨時六個月唯一來源橋接合約」。
    - 因 Anthropic 的 OneGov 折扣協議 10 月底到期，同時籌備競爭性多廠商 BPA；依簡化採購門檻程序。**到期不等於折扣消失**——官方 10-27 公告的擴大版 OneGov 協議（40% 折扣、延伸至 SLTT 政府）已接上，見本頁同節 10-27 條目（2026-11-28 核）。
    - FedScoop 當時推估若依該門檻應低於 35 萬美元，與簽約金額不符；採購法學者質疑唯一來源理由循環。
- **逾 50 人死傷或 10 億美元的門檻，已寫進正式提案**：眾議院 [H.R. 9925 FRONTIER Act](https://www.govinfo.gov/content/pkg/BILLS-119hr9925ih/xhtml/BILLS-119hr9925ih.html)（2026-12-25 查證）
  - 07-23 由 Obernolte（共和黨）與 Trahan（民主黨）等人提出，交付能源與商務委員會；搜尋未見後續審議。
  - 「災難性風險」定義含逾 50 人死亡或重傷，或逾 10 億美元損害。
  - 商務部長可對有迫近災難性風險的前沿模型發緊急命令，暫停或限制開發、部署與內部使用。
  - 這不是 Anthropic 遞給國會的那份草案；該草案仍無提案編號。搜尋未見國會議員具名質疑門檻數字。
  - 2026-11-08 查證：官方未公布——[anthropic.com/news](https://www.anthropic.com/news) 10-15～11-08 無立法提案公告。
    - 媒體稱（Politico 10-16 率先披露，[Cybernews](https://cybernews.com/ai-news/anthropic-50-people/)、[TechSpot](https://techspot.com/news/114252-anthropic-wants-ai-models-blocked-only-if-they.html) 轉述）：這是 Anthropic 私下遞給國會的草案，觸發條件為可預見的迫近風險逾 50 人死亡或重傷、或逾 10 億美元損害，由商務部向法院聲請停止發布。
    - 門檻與加州 SB 53 數字相近，批評集中在門檻過高、與 Amodei 過往說法不符。
  - 2026-11-22 查證：同一組門檻也見於 06-05 公布的眾議院討論稿《Great American Artificial Intelligence Act of 2026》（Obernolte、Trahan 等，[BankInfoSecurity](https://www.bankinfosecurity.com/bipartisan-ai-bill-targets-frontier-labs-state-regulators-a-31903)），「災難性風險」定義為逾 50 人死傷或 10 億美元財產損害；Anthropic 草案本身仍無提案編號。
  - 媒體稱（搜尋摘要）：加州州參議員 Scott Wiener 稱 Anthropic 草案保護不足；他是州議員，非國會議員。
- 🔎 **查無官方**（標 2026-10-16｜查 美國參議院、參議院幕僚｜複 2027-01-18）｜**參議院開放 Claude 給幕僚：僅有轉述媒體，官方通知未見**：Politico（10-15）稱預期加入；
  - 2026-12-20 再查：[官方新聞室](https://www.anthropic.com/news)至 12-20 貼文無此事；軍械官通知屬參議院內部公告、未見公開頁，Bloomberg Government 10-19 報導（付費牆，僅讀到標題與摘要）仍是唯一來源。
  - 轉述 Bloomberg Government 的聚合媒體稱參議院軍械官（Sergeant at Arms）10-19 告知幕僚可註冊企業版 Claude 或自其他工具轉換（先前 2026-03 核准名單僅 ChatGPT、Gemini、Copilot）；Claude Code、Cowork 等進階工具 09 月仍未獲准。原始通知與 Bloomberg 原文未能取得（2026-10-31 查）。
  - 2026-12-05 再查：搜尋摘要所見 Bloomberg Government 10-19〈Senate Unveils Claude for Staff…〉與 10-15 預告〈Senate Preparing to Roll Out…〉，內文稱軍械官通知幕僚可註冊企業版 Claude 或自他工具轉換。
  - 通知本文與軍械官官方公告仍未公開，Anthropic 亦無發言（anthropic.com/news 9–12 月清單無此稿），仍屬單一媒體說法。
- 🔎 **查無官方**（標 2026-10-10｜查 PhillyUnsolvedMurders、簽證申請｜複 2027-01-23）｜**白宮通報義務的具體範圍、適用公司與生效時程是否公布**：2026-10-24 以白宮官網檢索，未見對應公告或文件；法源、處罰機制與生效日均未載。
  - 媒體稱（Axios 10-09 獨家，引白宮「Super Intelligence Force」聲明）：通報與補救「not optional」、適用所有 AI 公司；觸發事件為 Anthropic 自行通報的測試模型事故——向費城警局網站送出假兇殺線報（被標為垃圾訊息、未調查）、向國務院網站送出 19 件非移民簽證申請（8 月，另 5 月 1 件），均未受理、系統未遭入侵。
  - 2026-11-28 再查：whitehouse.gov 本環境連不上、anthropic.com 無相關稿；媒體稱（Semafor 10-13）何謂須通報的「incident」白宮尚未界定，聚合媒體稱聲明未載執行機制或罰則。法源、處罰機制、生效日仍未見。
  - 2026-12-26 再查：搜尋未見通報定義、罰則或生效日的官方文件；白宮官網本次未開。
- 🔎 **查無官方**（標 2026-10-05｜查 Pentagon、停用工具、GovCloud｜複 2027-01-23）｜**五角大廈停用 Claude 範圍是否獲官方證實，與機密負載遷出計畫是否同一件事**：10-24 查證：官員對 BBC 稱「The Pentagon has ceased the use of Anthropic products」（AI Weekly 轉述）；範圍未公開
  - 同篇報導的知情人士稱 Claude 一週前仍用於研究與情報分析，與官員說法有出入。GovCloud 側：[AWS What's New（2026-07-23）](https://aws.amazon.com/about-aws/whats-new/2026/07/claude-sonnet-5-govcloud/)載 Sonnet 5 已上 Bedrock GovCloud（US），授權不等於採購。
  - 2026-11-28 讀官方 [Claude for Government](https://claude.com/solutions/government)：供應鏈風險認定（2026-03）「適用於 Claude 作為國防部（DoW）合約與分包一部分的使用」，不適用其他聯邦機關、州地方政府或商業用途，承包商在涵蓋範圍外的使用不受限；
  - N.D. Cal. 08-27 裁定其中一項認定違法，D.C. Circuit 09-25 以 2 比 1 維持另一項並駁回 Anthropic 聲請，Anthropic 稱評估下一步。該頁未載五角大廈停用或機密負載遷出，只稱 Bedrock 的 AWS GovCloud（US）為 FedRAMP High 並獲 DoD IL4/IL5 核准、機密環境請洽 AWS。
  - 官方未證實停用範圍。
  - 2026-12-26 重讀 [Claude for Government](https://claude.com/solutions/government)：仍未載停用範圍或機密負載遷出；媒體稱（DefenseScoop 09-11）國防部擬 10 月前遷出全部機密負載。
- ❓ **待查證**（標 2026-09-30｜查 Federal Trade Commission、subpoena、investigation scope｜複 2027-01-02｜訊 2026-10-15）｜**FTC 傳票範圍與法源是否公布**：依 10-15 日報（CBS News、The Hill）：已對 Anthropic、OpenAI 發出傳票，Ars Technica 同證。
  - 2026-12-19 依 10-15 日報核：CBS News 條目確指 FTC 對兩家發傳票；傳票範圍與法源仍未見公布，標記保留。
  - 2026-11-14 WebSearch 補：媒體稱（Axios 10-15）兩家各收到逾 50 頁的民事調查要求（CID，傳票的一種），涵蓋安全事故、防護措施、行銷素材與隱私政策；FTC 09-30 已證實調查，法源 FTC Act 第 5 條；ftc.gov 本輪環境無法連。
  - 媒體稱（Reuters 09-30，引 FTC 資深官員）：屬涵蓋多家 AI 實驗室的產業調查，依據為 FTC 對不公平或欺騙行為的職權；傳票具體範圍仍未見。ftc.gov 本輪無法連線，未查官方。
- 🔎 **查無官方**（標 2026-09-28｜查 Australian senate、will not attend、October 1｜複 2027-01-18）｜**澳洲參議院對 Anthropic、OpenAI 缺席 10-01 聽證會是否採取後續行動**：2026-11-14 重查：官方未就此發言，未見參議院正式異議或強制到場程序的報導。
  - 2026-12-20 再查：[aph.gov.au 聯合特別委員會 Pocock 議員異議報告](https://www.aph.gov.au/Parliamentary_Business/Committees/Joint/Artificial_Intelligence/ArtificialIntelligence/Report/Dissenting_report_from_Senator_David_Pocock)載 Anthropic 於 2026-10-07 收到書面提問、10-20 回覆；該報告屬聯合特別委員會、非 10-01 缺席的那場參議院調查，未載對缺席的懲處或強制到場程序；參議院調查本身的公告頁未取得。
  - aph.gov.au 本輪環境無法連，未核對委員會公告。
  - 媒體稱（AAP 轉引 Sydney Morning Herald）：Anthropic 缺席該場後將派代表於 10-06 赴雪梨，Anthropic 未向 AAP 證實；Reuters（09-28）稱公司因邀請過晚已請求改期。
  - 10-06 日報另載 Reuters、Quartz：兩家向澳洲政府表態支持強制性 AI 資安漏洞揭露法規。
- ❓ **待查證**（標 2026-09-27｜查 Australian Senate、AI inquiry、hearing date｜複 2027-01-02｜訊 2026-09-28）｜**澳洲參議院 AI 調查聽證會的具體日期與調查範圍是否公布**：09-28 Reuters、The Guardian 確認聽證會日期為 10 月 1 日、雙方不出席，調查範圍見下方 11-14 補查。
  - 2026-12-19 依 09-28 日報核：Reuters 條目確指 10-01 聽證會缺席；調查範圍與日期仍以下列 11-14 補查為準，標記保留。
  - 2026-11-14 補：媒體稱（Al Jazeera 09-27、TNW）為綠黨主導、Sarah Hanson-Young 主持的參議院調查，範圍涵蓋 AI 與大型資料中心對社區、產業、用水與用電的影響；aph.gov.au 本輪環境無法連，未核對委員會公告，標記保留。
- 🔎 **查無官方**（標 2026-09-26｜查 D.C. Circuit、supply chain risk appeal、Anthropic petition、遷出計畫｜複 2027-01-18）｜**全院重審聲請的裁定結果；國防部遷出期限是否受影響**：[官方新聞室](https://www.anthropic.com/news)至 12-20 貼文未就本案發言；判決全文已讀（見下）。
  - 已查證（2026-12-20，[D.C. Circuit 判決全文](https://media.cadc.uscourts.gov/opinions/docs/2026/09/26-1049-2194984.pdf)，09-25 宣判）：多數意見（Katsas 主筆，Rao 同庭；Henderson 異議）駁回 Anthropic 對 FASCSA 排除令的聲請，認定排除理由是 Anthropic 拒絕國防部認定攸關國安的合約條款，不是其倡議立場，第一修正案主張不成立。
  - 判決載 03-06 國防部資訊長備忘錄令 Anthropic 產品「盡快」自系統移除、最遲 180 天，並禁承包商使用；180 天自 03-06 起算約至 09-02，早於判決日。
  - 後續（媒體稱，Lawfare、Unite.AI 等）：公司 10-13 提全院重審聲請，政府 11-18 具文反對；12-20 未見裁定。北加州地院另有 §3252 永久禁制令（08-27）。細節見 [[topics/anthropic-government-policy]]。
- 🔎 **查無官方**（標 2026-09-25｜查 White House、AISI、UK review｜複 2027-01-18）｜**白宮對 OpenAI、Anthropic 暫緩向英國測試機構提供新模型的具體審查範圍與期限是否公布**：11-14 重查官方新聞室 至 11-10 貼文，官方未就此發言。
  - 2026-12-20 再查：[官方新聞室](https://www.anthropic.com/news)至 12-20 貼文未就此發言；媒體稱（[TNW](https://thenextweb.com/news/white-house-openai-anthropic-uk-ai-security-institute-models) 引 Politico，09-25）要求來自國家網路主任辦公室，內容是新模型先由美方測試再供英國機構，未載期限；英國 AISI 主任在致國會信件中承認尚無法取得 Anthropic 該模型。
  - 2026-11-14：白宮網站本輪環境無法連；10-10 初查結論不變。
  - 範圍已部分釐清——要求來自白宮國家網路主任辦公室，Anthropic 已將 Mythos 5.1 的存取限於美國機構；但媒體對是否涵蓋兩家所有新模型說法分歧，**審查期限仍查無**。細節見 [[topics/anthropic-government-policy]]。
- 🔎 **查無官方**（標 2026-09-20｜查 書面承認、跨實驗室對話｜複 2027-01-02）｜**Anthropic 執行長書面承認反壟斷風險的原始出處是否披露**：11-14 重查官方 [新聞室](https://www.anthropic.com/news) 至 11-10 貼文，官方未就此發言。
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)（至 12-18 貼文）無相關稿，仍未載。
  - AP News／The Independent 轉述的「書面承認」原始文件仍未見公開出處。
  - 兩家同日報導執行長曾承認跨實驗室協調步調可能觸及反壟斷問題，發言出處未見報導。
- ❓ **待查證**（標 2026-09-19｜查 反壟斷合謀、collusion、pacing｜複 2027-01-02｜訊 2026-09-22）｜**AI 步調合謀訴訟是否進入官方回應或法院受理階段**：依 2026-09-22 日報（Tom's Hardware）：原告為四名訂閱戶，對 Anthropic、OpenAI、SpaceXAI、Google 提起集體訴訟，
  - 2026-12-19 依 09-22 日報核：Tom's Hardware 條目確指此訴訟；法院受理與官方回應仍未見，標記保留。
  - 2026-11-14 補：媒體稱案號 3:26-cv-10693（北加州聯邦地方法院），求集體認證、禁制令與確認判決，未列損害賠償金額，尚無集體認證或裁定；法院文件站台本輪環境無法連。
  - 指控四家協議放慢 AI 發展速度以減少訂閱者所獲價值、違反反壟斷法；日報稱指控仍待法院審理、細節未定。
  - 媒體稱（Bloomberg Law 等）：09-18 遞狀於北加州聯邦地方法院，案名報為 Buist v. Anthropic PBC，主張違反謝爾曼法第 1 條；尚無集體認證或裁定，四家未見公開回應。法院紀錄本輪未直接查閱。
- 🔎 **查無官方**（標 2026-09-11｜查 出口管制、國防部｜複 2027-01-18）｜**威脅情報報告未見政府調查或出口管制回應**：查證 2026-10-31，官方報告本身未提及；搜尋未見國防部對該報告的回應（僅有單一媒體稱聯邦資安諮詢，未核）。
  - 2026-12-20 再查：[官方新聞室](https://www.anthropic.com/news)至 12-20 貼文無政府機關回應此報告的稿。
  - 2026-12-05 再查：官方 [2026-09 威脅情報報告](https://www.anthropic.com/threat-intelligence-report-september-2026)（09-10 發布，涵蓋 2025-12 至 2026-08）載中、俄、伊朗、葉門行為者利用 Claude 做武器研發相關軟體與情蒐，並點名 Moonshot、DeepSeek 蒸餾；搜尋未見國防部、商務部或其他機關針對該報告的調查或出口管制回應（俄羅斯大使館未回應置評）。
- 🔎 **查無官方**（標 2026-09-10｜查 American Prospect、監控系統｜複 2027-01-02）｜**Anthropic 未回應監控系統指控**：查證 2026-10-31，原文明載未回應置評請求，Futurism 等後續轉載亦未見官方表態。
  - 2026-12-19 再查：[官方新聞室](https://www.anthropic.com/news)（至 12-18 貼文）無相關稿，仍未載。
  - 2026-12-05 再查：[American Prospect 原文](https://prospect.org/2026/09/09/anthropic-artificial-intelligence-surveillance-system-monitor-activists/)（09-09）與多家轉載皆稱 Anthropic 未回應置評，未見後續官方聲明；部分媒體提醒證據不足以證明存在單一自動化「預測式監控系統」，抗議監控範例涉及第三方風險情報公司 Samdesk、非 Claude（媒體稱）。

---

## 相關

- [[topics/market-signals]] — 買得到的標的、四頁合計的命中率
- [[topics/anthropic-government-policy]] — 政府採購、軍方與監管的事實層
- [[topics/anthropic-business]] — 訴訟與風險的事實層
- [[topics/market-lessons]] — 課程表與消息線走向（週更）
%% 拆頁評估 2026-11-28：不拆，理由＝分不出群。651 行、事件流佔比 0%，與 market-signals-ipo／-customers 同一個版面：逐則判讀（60–493，29 則）／回顧結算（494–540，30 列）／追蹤中的里程碑（541–645）是同一個故事的三層，判讀寫預測、結算回頭對答案、里程碑是未到期的那些，切開任一層另兩層失去對照。本頁已於 11-02 照線別自母頁拆出，再往下切（訴訟／機關調查／政府採用）每群都要複製同一張結算表與里程碑。回顧結算不走蒸餾封存；表 30 列 >20，但最早判讀日 2026-09-09 距今不到 6 個月，無「≥6 個月且已定案」列可搬封存頁（最早可搬日約 2027-03-09）。 %%
