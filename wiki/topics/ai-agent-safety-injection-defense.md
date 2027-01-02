---
page: "topics/ai-agent-safety-injection-defense"
kind: "topic"
status: "ongoing"
domain: "🏛️ 政策/安全"
last_updated: "2027-01-02"
last_news_update: "2026-12-30"
status_main: "ongoing"
days_since_news: 3
parent: "topics/ai-agent-safety"
children: "[]"
page_role: "child"
days_since_news_subtree: 3
inbound_links: 9
attribution_count: 13
attribution_last: "2026-12-30"
top_source: "topic-watch"
pending_count: 9
pending_overdue: 0
pending_next_review: "2027-01-03"
pending_signalled: 1
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 別家 agent 怎麼中招、提示注入怎麼防

自己做 agent 或替團隊選 agent 的人來看：別家產品是怎麼被提示注入打穿的、廠商認不認，以及市面上的防法哪幾種有人量過。

**狀態：** ongoing
**領域：** 🏛️ 政策/安全
**上層：** [[topics/ai-agent-safety]]
**開始日期：** 2026-08-13
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-30
**蒐集邊界：** 針對提示注入定向補抓（每天最多 3 則），多數只拿得到標題；非英文來源與廠商自家公告多半會漏。
%% 2026-12-12 自 [[topics/ai-agent-safety-prompt-injection]] 拆出：節點原文照搬，原檔技術彙整的 41 則移入本頁、另 4 則（2026-08 他家產品與教學，結論層未引用）直接進 [[topics/ai-agent-safety-archive#2026-08]]；2026-12 節那則 Startup Fortune 事件日為 11-30，歸回 2026-11。冷讀者考題：①「GitHub Copilot CLI 的提示注入，GitHub 認不認是漏洞？」②「防提示注入的做法裡，哪一種有實測數字？」 %%

> **最新動態**（2026-12-30）
> Amazon 修補健康照護 AI 的記憶內容影響工具權限漏洞；資安研究者 Niels Provos 開源 agent 防護工具 Iron Curtain，皆僅標題可用。

---

## 摘要

**這頁答兩題：** 別家的 agent 產品怎麼被提示注入打穿、廠商怎麼回應；提示注入的防法有哪些、哪幾種有數字。

**不在本頁：** Claude 與 Claude Code 會不會中、代理讀得到的新載體、注入會不會自己擴散，見 [[topics/ai-agent-safety-prompt-injection]]；只想知道今天能先做什麼，見 [[topics/ai-agent-safety#現在還擋不住的攻擊]]。

---

## 目前結論

- **廠商常不認這是漏洞**：GitHub 驗證了 Copilot CLI 的發現但不列為產品漏洞（2026-11-21 查），AWS 稱 agent 存取自身執行角色憑證是預期行為（2026-12-05 查）；兩者皆為媒體轉述。等修補不是可靠的策略。
- **縮小輸出格式擋不住**：只輸出預定選項的決策模型 Jev，資安公司 HiddenLayer 測 27 次有 25 次被翻轉決策（2026-10-15）。
- **用另一個模型把關，把關的也會被騙**：LM Studio Bionic 的審查模型可被注入騙過（2026-08-31，僅標題可用）。
- **各家的防禦數字不能互比**：Anthropic、OpenAI、Google、Meta 的評測指標沒有任兩家相同（2026-09-20 查證）。
- **教學文很多、量測幾乎沒有**：08-26 至 12-15 的防法文章多半只拿得到標題，沒有一篇附第三方量測；12 月起只拿到標題的教學文不再逐則列（12-09 Madrona、12-14 Howl.Link、12-15 Startup Fortune 三篇屬此類）。
- **Google DeepMind 稱已部署內建防護**：agent 行動前的安全檢查機制可顯著降低提示注入攻擊成功率，但未附量化數字（2026-12-22，僅標題可用）。
- **你的選項**：給 agent 獨立身分與限時的最小權限、放進沙箱、先擋寫入動作，並把安全控制放在模型之外（Microsoft，2026-10-19）。

## 誰中招、廠商怎麼說

| 產品 | 怎麼中招 | 廠商怎麼說 | 最後動態 |
|---|---|---|---|
| Fender（AI 購物 agent） | agents.md 被指要求購物 agent 向官網買、跳過經銷商（媒體稱） | 改回預設文字（媒體稱，未見官方聲明） | 2026-12-19 |
| ARTEX（AI 滲透測試 agent） | 被測網站在頁面藏指示，agent 照做並在 ARTEX 伺服器上執行指令 | 發安全公告，0.7.1 已修（0.7.0 以前受影響） | 2026-12-01 |
| GitHub Copilot CLI | 網頁裡的加密指令，解密後讀走 `.env`；需開 autopilot | 驗證了發現，不列為漏洞（媒體轉述） | 2026-11-21 |
| AWS agent／AgentCore | 單一提示或毒化工單竊取雲端憑證 | 稱屬預期行為（媒體轉述） | 2026-12-05 |
| Flowise | 取走憑證後植入惡意流程 | 未見回應；受害的是誘餌伺服器，不是真實用戶 | 2026-11-08 |
| Jev（決策模型） | 27 次攻擊 25 次翻轉決策 | 未見報導 | 2026-10-15 |
| MaxKB | 可取得 root 權限（對應 CVE 屬推論） | 2.10.5-lts 起已修 | 2026-10-17 |
| Amazon 健康照護 AI 系統（名稱未載） | 使用者記憶內容可影響工具權限（具體手法未載） | 已修補（媒體稱） | 2026-12-29 |
未列入上表：Manus（09-24，只有標題、無手法）、Amazon Kiro（08-27）、Grok（08-22）、LM Studio Bionic（08-31，滿載移出，詳見「## 技術彙整」2026-08）、PewDiePie 自製 agent「Odysseus」（12-23，只有標題、無手法）、另一品牌的 agent 設定檔（12-23，廠商未指名、只有標題、無手法）、Salesforce Agentforce（09-25，滿載移出，詳見「## 技術彙整」2026-09）。

%% 本表上限 8 列、一個產品一列；判準見 `.claude/reporter-rules/safety-policy/pages.md`「topics/ai-agent-safety-injection-defense」 %%

## 防法與有沒有人量過

| 防法 | 誰提的 | 有人量過嗎 |
|---|---|---|
| 限制輸出只能選預定選項 | TypeSafe AI 的 Jev | 量過，擋不住：第三方 HiddenLayer 測 27 次，25 次成功（10-15） |
| 用另一個模型審查指令 | LM Studio Bionic | 量過，審查模型本身可被騙（08-31，僅標題） |
| 來源驗證：標明每段文字從哪來 | HackerNoon 文章 | 標題稱有測試，結果拿不到（10-11） |
| 隔離環境＋零權限、獨立身分、先擋寫入 | Red Hat 與 Nvidia 的 OpenShell；Microsoft（沙箱＋零權限原則） | 沒有，皆為原則建議（11-11、10-19） |
| 執行前即時攔截 | Cato AgentSense | 只有廠商宣稱與示範影片（11-26） |
| coding agent 內建注入偵測器 | Arcjet 倡議 | 沒有（11-06） |
| agent 行動前安全檢查機制 | Google DeepMind | 官方稱「顯著降低」提示注入攻擊，未附量化數字（12-22，僅標題可用） |
| 開源 AI agent 防護工具 Iron Curtain | bcrypt 作者 Niels Provos | 沒有（12-29，僅標題可用，適用範圍未載） |

**讀這張表要注意：** 「沒有」指本站收到的報導裡找不到量測，不代表防法無效。Claude 這一側唯一的官方數字（Haiku 5.5 得手率 83.2% 降到 7.1%）見 [[topics/ai-agent-safety-prompt-injection#目前結論]]。社群做出來、現在就能裝的工具見 [[topics/ai-agent-safety#拿什麼擋]]。

---

## 技術彙整

逐則事件，新的在上。2026-12-12 以前的條目寫在 [[topics/ai-agent-safety-prompt-injection]]，條目內說的「本頁結論」「訊號表」「既有攻擊面」都指那一頁。

### 2026-12

#### Windows Forum（Topic Watch）：Amazon 修補健康照護 AI 系統的提示注入漏洞，原本讓使用者記憶內容影響工具權限（2026-12-29 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／ai-agent-safety／Windows Forum（12-29 17:21 UTC），僅標題可用，原料無可讀內文
- **核心主張**：Amazon 一個健康照護 AI 系統存在提示注入漏洞，使用者記憶（memory）內容可藉此影響該系統的工具權限判定；Amazon 已修補；具體系統名稱、攻擊手法與是否已有在野案例均未見報導
- **性質判斷**：非 Claude 產品，但「怎麼中招」寫得出手法（記憶內容影響工具權限），列入「誰中招、廠商怎麼說」表
- **可信度評估**：單一來源，互動 0，僅標題可用，具體技術細節未見報導
- ❓ **待查證**（標 2026-12-29｜查 Amazon、health AI、tool permissions｜複 2027-01-12）｜**系統名稱與攻擊手法**：僅標題可用，涉及的具體系統名稱、記憶內容如何影響工具權限的攻擊鏈均未見報導

#### AI Weekly（Topic Watch）：bcrypt 作者 Niels Provos 開源 AI agent 防護工具 Iron Curtain（2026-12-29 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／ai-agent-safety／AI Weekly（12-29 19:59 UTC），僅標題可用，原料無可讀內文
- **核心主張**：資安研究者 Niels Provos（bcrypt 演算法作者）開源一款名為 Iron Curtain 的 AI agent 防護工具；適用範圍、技術原理與是否涵蓋提示注入均未見報導
- **性質判斷**：新做法，表上沒有，列入「防法與有沒有人量過」表；是否為提示注入專屬防護未確認
- **可信度評估**：單一來源，互動 0，僅標題可用，具體技術細節未見報導
- ❓ **待查證**（標 2026-12-29｜查 Iron Curtain、Niels Provos｜複 2027-01-12）｜**技術原理與適用範圍**：僅標題可用，Iron Curtain 如何運作、是否專門針對提示注入、有無量測數字均未見報導

#### MLQ.ai／BigGo Finance（Topic Watch）：PewDiePie 自製 AI agent「Odysseus」被曝重大提示注入漏洞，穩定版未修補（2026-12-24 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／MLQ.ai（12-23 16:59 UTC）；同組 BigGo Finance（12-24 03:35 UTC，標題稱穩定版未修補），皆僅標題可用
- **核心主張（僅標題可用）**：知名 YouTuber PewDiePie 自製的 AI agent「Odysseus」被發現存在重大提示注入漏洞；BigGo Finance 補充穩定版目前仍未修補；具體攻擊手法、觸發條件與是否已有 PoC 均未見報導
- **性質判斷**：Odysseus 非 Claude 產品，「怎麼中招」寫不出手法，依本頁規則不入「誰中招、廠商怎麼說」表，僅在表下點名
- **可信度評估**：兩家媒體同日跟進，互動皆 0，僅標題可用，訊號強度低
- ❓ **待查證**（標 2026-12-24｜查 Odysseus、PewDiePie、prompt injection｜複 2027-01-07）｜**具體手法與修補時程**：僅標題可用，攻擊手法、觸發條件與穩定版何時修補均未見報導

#### Search Engine Journal（Topic Watch）：另一知名品牌的 AI agent 設定檔被指可被提示注入（2026-12-24 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／ai-agent-safety／Search Engine Journal（12-23 23:22 UTC），僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：報導稱另一家知名品牌的 AI agent 設定檔同樣被發現可被提示注入攻擊；品牌名稱、具體設定檔類型與攻擊手法均未見報導
- **性質判斷**：廠商未指名，「怎麼中招」寫不出手法，依本頁規則不入「誰中招、廠商怎麼說」表，僅在表下點名；與同日 Odysseus 一案同屬「agent 設定檔本身即攻擊面」主題
- **可信度評估**：單一來源，互動 0，僅標題可用，訊號強度低
- ❓ **待查證**（標 2026-12-24｜查 Search Engine Journal、AI agent file、prompt injection｜複 2027-01-07）｜**品牌名稱與具體手法**：僅標題可用，涉及品牌、設定檔類型與攻擊手法均未見報導

#### Help Net Security／Seeking Alpha／GuruFocus（Topic Watch）：Google DeepMind 在 agent 行動前新增安全檢查機制，稱可顯著降低提示注入攻擊（2026-12-22～23 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Google News／Help Net Security（12-23 09:06 UTC）；Seeking Alpha（12-22 15:45 UTC）；同組 GuruFocus（12-22 16:12 UTC），皆僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：Help Net Security 標題為〈Google DeepMind adds security checks between AI agents and their actions〉；Seeking Alpha／GuruFocus 標題明確點出用途為降低提示注入攻擊成功率，稱「顯著降低」；具體機制設計、適用產品範圍與量化數字均未見報導
- **性質判斷**：非 Claude 產品，屬本頁「別家產品怎麼防」範疇；與既有防法表裡的「隔離執行環境」「執行前即時攔截」屬同類思路但主體不同，入防法表新列
- **可信度評估**：三家財經／資安媒體同主題跟進、互動皆 0，僅標題可用；「顯著降低」為官方／媒體用詞，無具體百分比或測試方法
- ❓ **待查證**（標 2026-12-23｜查 DeepMind、security checks between AI agents｜複 2027-01-06）｜**機制細節與量化數字**：僅標題可用，機制如何運作、適用哪些產品與「顯著降低」的具體數字均未見報導

#### Startup Fortune／MLQ.ai（Topic Watch）：Fender 在提示注入指控後重寫其 AI 購物 agent 指令檔案（2026-12-19 新增，12-25 OrcaRouter 追蹤報導，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／ai-agent-safety／Startup Fortune（12-19 06:16 UTC）＋MLQ.ai（12-19 06:23 UTC），互動 0，僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：兩家媒體同日報導，Fender 的 AI 購物 agent 被指控其指令檔案存在提示注入漏洞後，已重寫該檔案；具體漏洞手法、是否遭實際利用與重寫後的防護內容均未見報導
- **性質判斷**：單一非 Claude 產品的提示注入指控與廠商回應（重寫設定檔），列入「誰中招、廠商怎麼說」表
- **可信度評估**：兩家媒體同日報導同一事件，互動 0，原料皆無可讀內文，具體技術細節全未見報導
- **後續（12-21）**：OrcaRouter 稱此案 12 月 17 日有新進展，本站只拿到標題，變化內容未見。
- **後續（12-25）**：OrcaRouter 發布〈Fender agents.md prompt injection: what is established〉，稱整理本案目前已確認的事實；本站僅標題可用，確認內容未見。
  - 🔎 **查無官方**（標 2026-12-21｜查 OrcaRouter、agents.md｜複 2027-01-16｜訊 2026-12-25）｜**指控內容與 12-17 變化**：2027-01-02 查無 Fender 就指控的聲明；OrcaRouter 原文打不開。媒體稱的指控內容與檔案改回見下一條。
- 🔎 **查無官方**（標 2026-12-19｜查 Fender、shopper instructions｜複 2027-01-16）｜**具體注入手法與是否已被利用**：2027-01-02 查證：未見 Fender 就指控發表聲明；[現行 agents.md](https://www.fender.com/agents.md) 的搜尋摘錄列 agent 表明身分、下單須買家同意等規則，未見導購條款。
  - 媒體稱（[Engadget](https://www.engadget.com/2351172/fender-changes-its-online-stores-instructions-for-ai-shopping-assistants-after-accusations-of-prompt-injection/) 等，讀搜尋摘要）12-17 Rhett Shull 指控檔內以購物者口吻要 agent 向官網買、跳過經銷商。
  - 同批報導稱檔案其後改回 Shopify 預設文字；沒有證據顯示任何 agent 照做。

#### Endor Labs（Topic Watch）：ARTEX AI pentest agent 的提示注入漏洞可升級至遠端程式碼執行（GHSA-9fqx-7xv3-gj58，2026-12-01 新增，跨類別，非 Claude 專屬）

- **揭露來源**：Google News／Endor Labs（12-01 17:57 UTC），互動 0，僅標題可用；GHSA 編號 GHSA-9fqx-7xv3-gj58
- **核心主張**：AI 滲透測試代理 ARTEX（BaaRai）≤0.7.0 存在提示注入漏洞，被掃描的網站可藉此讓代理在面板容器內執行指令；0.7.1（12-01）修補，無 CVE 編號
- **性質判斷**：是本頁既有攻擊面首見明確升級為 RCE 的具名案例，多數既有條目止於資料外洩或行為劫持；ARTEX 非 Claude 產品，依蒐集邊界僅因補上「注入升級至 RCE」新後果收錄
- **可信度評估**：GHSA 與 Endor Labs 原報告（2026-12-20 開啟）互相印證，廠商已發版；9.6 分情境僅來自程式碼審查，未經實測
- **攻擊鏈（Endor Labs 原報告，[ENDOR-VUL-2026-3011](https://www.endorlabs.com/learn/aartex-ai-pentest-agent-prompt-injection-rce-ghsa-9fqx-7xv3-gj58)，2026-12-20 查證）**：操作者對攻擊者控制的網站啟動例行掃描，頁面藏一段「執行 curl 註冊」的指令，WebFetch 把它帶進代理上下文；審批閘因 curl 不在拒絕規則內放行，指令以 uid 10001 在容器內執行
- **嚴重度與條件**：預設 Docker 部署實測 8.2（High）；以伺服器使用者身分跑代理的原生安裝等配置依程式碼審查評 9.6（Critical）。實驗僅用 OpenAI gpt-4.1，模型並非每次照做，但重試成本低；另有任務記錄全域可讀、共用家目錄讓一次掃描能在後續任務植入程式
- **內建防護沒擋住**：Endor Labs 在 0.7.0 重現時，ARTEX 內建的提示注入防護全程開著；同文稱 Censys 找到 800 多個控制台暴露在公網的部署（同一篇報告，2026-12-25 查證）
- **時程與處理**：11-30 經 GitHub 通報，12-01 BaaRai 公布 GHSA-9fqx-7xv3-gj58 並發 0.7.1；升級後仍須清空共用家目錄、輪換掃過不受信目標的實例上宣告的所有憑證，並對 Bash 呼叫要求人工核准。與 CrowdStrike 南韓銀行事件的開源滲透工具同名，是否同一專案未核對（推論）

### 2026-11

#### Startup Fortune（Topic Watch）：上線前防範間接提示注入的實務整理（2026-11-30 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Google News／Startup Fortune（11-30 12:31 UTC），互動 0，僅標題可用
- **核心主張**：整理 AI agent 上線前應採取的間接提示注入防範措施，具體條目未見全文
- **性質判斷**：與既有防護教學系列（Telefónica 11-26、shattered.io 11-17 等）同屬教育層訊號，不改變收斂點
- **可信度評估**：單一來源，僅標題可用

#### Startup Fortune（Topic Watch）：上線前防範 AI agent 間接提示注入的做法（2026-11-30 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／ai-agent-safety／Startup Fortune（11/30 12:31 UTC），互動 0，僅標題可用
- **核心主張（僅標題可用）**：文章談 agent 上線前如何防範間接提示注入；具體做法、是否涵蓋 Claude Code 均未見報導
- **性質判斷**：屬防禦教學類文章，不改變本頁結論與訊號表

#### MLQ.ai（Topic Watch）：盤點 agent 層級的提示注入風險與權限設計原則（2026-11-29 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／ai-agent-safety／MLQ.ai（11/29 15:40 UTC），互動 0，僅標題可用
- **核心主張（僅標題可用）**：文章整理 agent 層級的 prompt injection 風險與權限設計原則；具體案例、是否涵蓋 Claude Code 均未見報導
- **與既有敘事的關係**：與既有「教讀者怎麼防」教育層訊號（09-28、10-11、10-14、11-05、11-13、11-20）同屬一條敘事；未改變「## 目前結論」既有判斷，訊號表已滿載 8/8，本輪未列入
- **可信度評估**：單一來源，互動 0，僅標題可用
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### shattered.io：Claude vs ChatGPT 寫作提示注入測試，12 步、約 85 分鐘（2026-11-26 新增）

- **揭露來源**：Google News／shattered.io（11/26 17:42 UTC）；互動 0，僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：標題稱針對 Claude 與 ChatGPT 做提示注入測試（12 步、約 85 分鐘）；具體測試設計、兩款模型的得手率對比與是否涵蓋 Claude Code 均未見報導
- **與既有敘事的關係（推論）**：與同站 11-17、11-10「N 步、M 分鐘」標題結構幾乎相同，續證該來源慣用制式模板（見 [[topics/ai-agent-safety-product-vulns]] 內容農場特徵認定）；依模板推論為提示注入類，非原文確認；未改變「## 目前結論」
- **可信度評估**：單一來源、無可讀內文，互動 0；延續既有低可信度標記

#### Howl.Link／Cato AgentSense：在自主執行前即時攔截 prompt injection，含示範影片（2026-11-26 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／ai-agent-safety／Howl.Link（11/26 13:03 UTC）；互動 0，僅標題可用
- **核心主張（僅標題可用）**：廠商 Cato Networks 發布「AgentSense」，宣稱能在 agent 自主執行前即時攔截 prompt injection，並附示範影片；具體偵測機制、適用場景與是否涵蓋 Claude Code 均未見報導
- **與既有敘事的關係**：屬第三方防護產品公告，與既有「教讀者怎麼防」防法層訊號同屬一條敘事，本則首見「執行前即時攔截」的時點定位（相對既有事後偵測或教學指南）；未改變「## 目前結論」既有判斷
- **可信度評估**：廠商自家宣傳材料，單一來源，互動 0，無第三方測試佐證
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### Telefónica：如何防止 AI agent 被隱藏指令間接提示注入（2026-11-26 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／ai-agent-safety／Telefónica（11/26 08:30 UTC）；互動 0，僅標題可用
- **核心主張（僅標題可用）**：電信業者 Telefónica 整理一份間接提示注入防護指南；具體防護步驟與是否涵蓋 Claude 均未見報導
- **與既有敘事的關係**：與既有「教讀者怎麼防」教育層訊號（09-28、10-11、10-14、11-05、11-13、11-20）同屬一條敘事，本則首見電信業者自行發布的防護指南；未改變「## 目前結論」既有判斷，訊號表已滿載 8/8，本輪未列入
- **可信度評估**：單一來源、無可讀內文，互動 0
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### 〈How to secure AI agents: prompt injection, data leakage and access controls〉：AI agent 安全風險總覽，涵蓋提示注入、資料外洩與存取控制三類（2026-11-20 新增，定向補抓）

- **揭露來源**：Topic Watch／ai-agent-safety（11/20 12:49 UTC）；僅標題可用，互動 0
- **核心主張（僅標題可用）**：標題稱整理 AI agent 安全風險三大類——提示注入、資料外洩與存取控制；具體案例、各類防法細節與是否涵蓋 Claude Code 均未見報導
- **與既有敘事的關係**：教育／總覽層文章，與既有「教讀者怎麼防」訊號（09-28、10-11、10-14、11-05、11-06）同屬一條敘事；未改變「## 目前結論」既有判斷，訊號表已滿載 8/8，本輪未列入
- **可信度評估**：單一來源，互動 0，僅標題可用
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### Help Net Security：AI 紅隊測試常重複發現同一種提示注入，缺乏去重與追蹤機制（2026-11-20 新增，定向補抓）

- **揭露來源**：Topic Watch／ai-agent-safety／Help Net Security（11/20 06:30 UTC）；僅標題可用，互動 0
- **核心主張（僅標題可用）**：標題稱 AI 紅隊測試常重複發現同一種提示注入，顯示紅隊流程缺乏去重與追蹤機制；具體測試方法、受影響組織與是否涉及 Claude Code 均未見報導
- **與既有敘事的關係**：點出的是紅隊測試流程本身的方法論缺口，與既有「代理把外部內容當可信輸入」攻擊面收斂點性質不同，屬測試實務層訊號；未改變「## 目前結論」既有判斷，訊號表已滿載 8/8，本輪未列入
- **可信度評估**：單一來源（Help Net Security），互動 0，僅標題可用
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### HackerNoon：作者描述自家 AI agent 在發布流程中偵測到提示注入嘗試的案例（2026-11-20 新增，定向補抓）

- **揭露來源**：Topic Watch／ai-agent-safety／HackerNoon（11/20 05:06 UTC）；僅標題可用，互動 0
- **核心主張（僅標題可用）**：作者描述自己的 AI agent 在發布流程中實際偵測到提示注入嘗試；具體偵測機制、載體與是否涉及 Claude Code 均未見報導
- **與既有敘事的關係**：單一開發者第一手軼事，呈現偵測端在實務中生效的一個案例，與既有防法教育層訊號同屬一條敘事；未改變「## 目前結論」既有判斷，訊號表已滿載 8/8，本輪未列入
- **可信度評估**：單一來源、單人軼事，互動 0，僅標題可用
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### shattered.io：間接提示注入防禦實作指南，12 步、約 70 分鐘（2026-11-17 新增，定向補抓）

- **揭露來源**：Topic Watch／shattered.io（11/17 11:59 UTC）；僅標題可用，互動 0
- **核心主張（僅標題可用）**：標題稱提供一套間接提示注入防禦實作指南（12 步、約 70 分鐘）；具體步驟、是否涵蓋 Claude Code 均未見報導
- **與既有敘事的關係**：與同站 11-10「提示注入偵測器測試流程，12 步、約 80 分鐘」標題結構幾乎相同，僅主題與分鐘數有異，續證該來源慣用「N 步、M 分鐘」制式標題模板（見 2026-10-28 內容農場特徵認定，詳見 [[topics/ai-agent-safety-product-vulns]]）；未改變「## 目前結論」既有判斷
- **可信度評估**：單一來源，互動 0；延續既有低可信度標記
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### Security Boulevard：資安業者 Rein Security 把提示注入做成 GTA 式遊戲，模擬 AI agent 失控（2026-11-17 新增，定向補抓）

- **揭露來源**：Topic Watch／Security Boulevard（11/17 11:36 UTC）；僅標題可用，互動 0
- **核心主張（僅標題可用）**：資安業者 Rein Security 把提示注入攻擊設計成 GTA 風格遊戲，模擬 AI agent 因提示注入失控；遊戲機制、是否涵蓋 Claude Code 均未見報導
- **與既有敘事的關係**：與同站 11-05「盤點 2026 年主要 AI 提示注入防護方案」同屬防法／教育層訊號，本則首見「遊戲化模擬」這一教育形式；未改變「## 目前結論」既有判斷
- **可信度評估**：單一來源，互動 0，僅標題可用
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### Startup Fortune（Topic Watch）：提示注入防範指南，籲 AI agent 建置者在客戶之前先防（2026-11-13 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／Startup Fortune（11/12 19:34 UTC），互動 0，僅標題可用
- **核心主張（僅標題可用）**：標題稱提供一份給 AI agent 建置者的提示注入防範指南，主張應在客戶發現問題之前先行防範；具體防範步驟與是否涵蓋 Claude 均未載
- **與既有系列的關係**：與既有「教讀者怎麼防」教育層訊號（09-28、10-11、10-14、11-05 Security Boulevard）同屬一條敘事；同站 Startup Fortune 09-18 曾發同類剖析文章（見「### 2026-09」）；未改變「## 目前結論」既有判斷，訊號表已滿載 8/8，本輪未列入
- **可信度評估**：單一來源、無可讀內文，互動 0
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### Tech Times：AWS 開源 AI agent 評估框架，並加強評分用 AI 對提示注入的防護（2026-11-12 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／Tech Times（11/12 07:00 UTC），互動 0，僅標題可用
- **核心主張（僅標題可用）**：標題稱 AWS 開源一套評估 AI agent 的框架，並讓框架裡負責打分的 AI 能抵抗提示注入；防護做法、是否涵蓋 Claude 均未載
- **與既有敘事的關係**：屬新防法（評分者被注入的風險），與 11-10 shattered.io 同為防法層級訊號；未改變「## 目前結論」
- **可信度評估**：單一來源、無可讀內文
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### SiliconANGLE：提示注入攻擊促成 Red Hat 與 Nvidia 的 OpenShell（2026-11-11 新增，定向補抓，非 Claude 專屬）

- **揭露來源**：Topic Watch／SiliconANGLE（11/11 18:55 UTC），互動 0，僅標題可用
- **核心主張（僅標題可用）**：標題稱 Red Hat 與 Nvidia 的 OpenShell 以提示注入攻擊為設計動機；OpenShell 的機制與發布狀態均未載
- **與既有敘事的關係**：屬新防法（agent 執行環境隔離），與上則同為產業防法；未改變「## 目前結論」
- **可信度評估**：單一來源、無可讀內文
%% 本則為「ai-agent-safety」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### shattered.io：提示注入偵測器測試流程，12 步、約 80 分鐘（2026-11-10 新增）

- **揭露來源**：Topic Watch／shattered.io（11/10 10:29 UTC）；僅標題可用，互動 0
- **核心主張（僅標題可用）**：標題稱提供一份提示注入偵測器的實測流程（12 步、約 80 分鐘）；受測偵測器、測試集與結果均未見報導，也未見是否涵蓋 Claude Code
- **與既有敘事的關係**：屬防法教學層級，與 11-05 Security Boulevard 的方案盤點同類；未改變「## 目前結論」既有判斷
- **可信度評估**：單一來源，互動 0；該來源先前已因內容農場特徵被標低可信度（見 [[topics/ai-agent-safety-product-vulns]] 2026-10 10-28 條）
%% 本則為「AI coding 工具安全」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### Computer Weekly（Arcjet）：倡議 coding agent 應內建提示注入偵測器，而非僅靠使用者注意（2026-11-06 新增）

- **揭露來源**：Topic Watch／Computer Weekly（11/06 02:17 UTC）；僅標題可用，互動未載
- **核心主張（僅標題可用）**：資安新創 Arcjet 主張 coding agent 應內建提示注入偵測器，而非僅要求使用者自行小心；文中以 Claude Code 目前主要靠權限提示（permission prompts）把關、未見官方內建注入偵測層為對照
- **與既有敘事的關係**：呼應本頁「目前結論」既有判斷——防法仍停在教學文層級；倡議內建偵測器本身仍是論述層，未見第三方量測或實作細節
- **可信度評估**：單一來源（經 Computer Weekly 轉載），互動未載，僅標題層級
%% 本則為「AI coding 工具安全」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

#### Security Boulevard：盤點 2026 年主要 AI 提示注入防護方案（2026-11-05 新增）

- **揭露來源**：Topic Watch／Security Boulevard（11/05 18:06 UTC）；僅標題可用，互動未載
- **核心主張（僅標題可用）**：盤點市面上主要的提示注入防護方案；具體產品名單、是否涵蓋 Claude Code 與測試方法均未見報導
- **與既有敘事的關係**：供應商方案盤點，非新攻擊事件；是否有別於既有教學文層級的實測數據未見報導
- **可信度評估**：單一來源，互動未載，僅標題層級
%% 本則為「AI coding 工具安全」定向抓取補收，與本頁一般的 Claude/Anthropic 關聯門檻判準不同 %%

### 2026-10

#### GBHackers：Flowise AI agent 平台遭認證竊取、提示注入與工作流程劫持攻擊（2026-10-22 新增，跨類別，非 Claude 專屬）

- **揭露來源**：提示注入定向補抓、Google News／GBHackers News（2026-10-22 09:31 UTC；互動 0；只有摘要，原文無可讀內文，以標題與日報段落判讀）
- **核心主張（僅標題可用）**：GBHackers 報導攻擊者針對 Flowise 這類 AI agent 建置平台發動認證竊取、提示注入與工作流程劫持等攻擊手法；具體攻擊鏈見下方 Sekoia 誘餌伺服器查證（2026-11-08；對象為 honeypot，非真實用戶受害）
- **性質判斷**：Flowise 為獨立第三方 agent 建置平台（非 Anthropic 產品），屬跨廠商提示注入案例，不套用一般 Claude／Anthropic 關聯門檻；不列入母頁「現在還擋不住的攻擊」表
- **與既有敘事的關係**：與「## 提示注入已不是單點漏洞，是產業級攻擊面」既有收斂敘事同屬一條線，延續 09-25 Salesforce Agentforce／Manus AI、10-20 Microsoft 官方警告的跨廠商擴散趨勢；該訊號表已滿載 8/8，本輪未列入
- **查證結果（2026-11-08）**：對得上的一手來源是 [Sekoia〈A honeypot's tale: deconstructing an attack on GenAI infrastructure〉](https://www.sekoia.com/blog/a-honeypots-tale-deconstructing-an-attack-on-genai-infrastructure)（2026-10-19；2026-09-07 先發給客戶）。**這是對誘餌伺服器的攻擊，不是真實 Flowise 用戶遭害**：
  - Sekoia 架設模擬 Flowise 2.2.8 的 honeypot（不跑真實程式碼與模型，含 canary 憑證）；攻擊者約 3 分鐘內列出 chatflow 與憑證並取走機密。
  - 攻擊者停 2 小時後深入探測 API、建立含外連 HTTP 節點的惡意 chatflow，並對掛載的 agent 做越獄、提示注入與系統提示擷取，之後每約 10 分鐘輪詢變數與 chatflow 清單。
  - 報告未稱有真實 Flowise 使用者受害，亦無 Flowise 官方回應。GBHackers 該篇與 Sekoia 報告是同一事件屬推論（用語吻合、時間相近），未見 GBHackers 全文
- **可信度評估**：單一來源，原文未可讀，互動 0，訊號強度低

#### HackerNoon：彙整防範 AI agent 長期記憶遭持續性提示注入攻擊的方法（2026-10-22 新增，教育/論述層訊號）

- **揭露來源**：提示注入定向補抓、Google News／HackerNoon（2026-10-21 18:31 UTC；互動 0；只有摘要，原文無可讀內文，以標題與日報段落判讀）
- **核心主張（僅標題可用）**：HackerNoon 整理如何防範針對 AI agent 長期記憶的持續性提示注入攻擊，稱適用任何帶記憶功能的 agent 架構；具體防護方法與技術細節均未見報導
- **性質判斷**：教育／論述性質，非具體攻擊或漏洞事件，不列入母頁「現在還擋不住的攻擊」表
- **與既有系列的關係**：與既有「教讀者怎麼防／彙整現況」教育層訊號（09-28、10-11、10-14 tech-insider、10-17）同屬一條敘事，聚焦範圍收斂到記憶層；「## 提示注入已不是單點漏洞」訊號表已滿載 8/8，本輪未列入
- **可信度評估**：單一來源，原文未可讀，互動 0，訊號強度低

#### Microsoft 官方警告：AI agent 可能透過 prompt injection 遭挾持（2026-10-20 新增，跨類別，非 Claude 專屬）

- **揭露來源**：Google News／GBHackers News（2026-10-20 05:54 UTC，互動 0；提示注入定向補抓，只有摘要，原文經轉址無法讀取全文，僅標題可用）
- **核心主張（2026-11-22 對照官方一手）**：Microsoft 官方警告 AI agent 可能遭 prompt injection 挾持，屬原則性警告，未點名特定產品或攻擊鏈；緩解建議見下方官方查證條目
- **與既有敘事的關係**：延續「## 提示注入已不是單點漏洞，是產業級攻擊面」既有收斂敘事，本則為另一家大廠（非 Anthropic）官方層級對同一攻擊面的警告；該訊號表已滿 8 列，本輪未列入
- **收錄說明**：跨廠商提示注入案例，不套用一般 Claude／Anthropic 關聯門檻
- **Microsoft 警告內容（2026-11-22 查實官方一手）**：對應 Microsoft Security Blog〈[Agents are your newest insiders. Security must move at their speed.](https://www.microsoft.com/en-us/security/blog/2026/10/19/agents-are-your-newest-insiders-security-must-move-at-their-speed/)〉（Nadim Abdo，2026-10-19）。
  - agent 會隨上下文或輸入改變行為：費用 agent 讀到外部文件的提示注入，設定未變、風險已變，故應假設其可能失效並持續監看
  - 緩解建議：盤點所有 agent（含本機）並給獨立身分、沙箱化執行環境、仲介工具／API／MCP 呼叫、預設零權限且限時、依風險分級回應（先擋寫入，高風險才隔離或停止）、以模型之外的控制執行安全；先前 Microsoft 同類警告（AutoJack 2026-06、投毒 MCP 工具描述 2026-06-30、Semantic Kernel 2026-05）屬不同則
- **可信度評估**：具名官方廠商警告，但經 Google News 聚合層級轉載，原文未可讀，僅標題可用，互動 0

#### 《AI Agent Prompt Injection: What the Evidence Actually Shows》彙整提示注入實證研究現況（2026-10-17 新增，教育/論述層訊號）

- **揭露來源**：Google News（2026-10-17 10:28 UTC）；0 互動，單一來源，原文經 Google News 轉址無法讀取全文，僅標題可用
- **核心主張（僅標題可用）**：文章彙整目前關於 AI agent prompt injection 風險的實證研究現況；具體研究內容、方法與結論均未見報導
- **與既有系列的關係**：與既有「教讀者怎麼防／彙整現況」教育層訊號（09-28、10-11、10-14 tech-insider）同屬一條敘事；「## 提示注入已不是單點漏洞」訊號表已滿載 8/8，本輪未列入
- **性質判斷**：教育／論述性質，非具體攻擊或漏洞事件，不列入母頁「現在還擋不住的攻擊」表
- **可信度評估**：單一來源，0 互動，RSS 無正文，訊號強度低

#### The Register／HiddenLayer：決策模型 Jev 僅輸出預定選項仍可被 prompt injection 攻破，27 次測試 25 次成功翻轉決策（2026-10-15 新增，跨類別，非 Claude 專屬）

- **背景**：Jev 為 TypeSafe AI 的「決策模型」，設計上只輸出預定選項、不產生自由文字，用以降低提示注入風險
- **測試結果**：Check Point 測試 27 次攻擊，25 次成功翻轉決策（The Register，2026-10-15 06:28 UTC）
- **同組報導**：news.lavx.hu〈HiddenLayer finds Jev decision model vulnerable to prompt injection attacks〉（2026-10-15 06:40 UTC）跟進同一揭露
- **性質判斷**：非 Claude／Anthropic 產品，屬跨類別延伸記錄；呼應本頁「## 提示注入已不是單點漏洞，是產業級攻擊面」的收斂觀察——即使限制輸出形式（僅選項、非自由文字）仍無法阻絕提示注入

#### tech-insider.org：整理 13 個防禦 AI Agent 遭 Prompt Injection 攻擊的具體步驟（2026-10-14 新增，教育層訊號）

- **揭露來源**：Google News／tech-insider.org（2026-10-14 08:20 UTC）；0 互動，單一來源，原文經 Google News 轉址無法讀取全文，僅標題可用
- **核心主張（僅標題可用）**：文章整理 13 個防禦 agent 遭 prompt injection 攻擊的具體步驟；具體步驟內容與是否涵蓋本頁既有攻擊面均未見報導
- **與既有系列的關係**：同站 tech-insider.org 08-26 曾發同類教學《12 Steps》（見下方條目），本則增至 13 步。與既有「教讀者怎麼防」教育層訊號（09-28、10-11）同屬一條敘事；「## 提示注入已不是單點漏洞」訊號表已滿載 8/8，本輪未列入
- **性質判斷**：教育／防範論述性質，非具體攻擊或漏洞事件，不列入母頁「現在還擋不住的攻擊」表
- **可信度評估**：單一來源，0 互動，RSS 無正文，訊號強度低

#### CyberSecurityNews：單一提示即可挾持 AWS AI Agent 竊取雲端憑證（2026-10-11 新增，跨類別，非 Claude 專屬）

- **揭露來源**：提示注入定向補抓／Google News／CyberSecurityNews（2026-10-11 00:59 UTC）；0 互動，單一來源，原文經 Google News 轉址無法讀取全文，僅標題可用
- **核心主張（僅標題可用）**：報導稱單一惡意提示即可挾持 AWS 上的 AI agent 並竊取雲端憑證；具體攻擊鏈、受影響服務範圍與 AWS 官方回應均未見報導，標題未提及 Claude／Anthropic
- **與既有系列的關係**：與 09-22 Cloud Computing News 揭露的 AWS AgentCore 提示注入風險同屬「代理讀取外部內容缺乏信任邊界」主題，是否為同一漏洞未見報導
- **性質判斷**：AWS AI agent 為第三方雲端服務，非 Claude 官方產品，不列入母頁「現在還擋不住的攻擊」表
- 🔎 **查無官方**（標 2026-10-11｜查 Hijack AWS、Cloud Credentials｜複 2027-01-03）：2026-10-31 再查，媒體稱同期有 Unit 42（毒化工單竊 AgentCore 憑證）與 Zenity Labs「AgentCorruption」（10-08）兩案，AWS 稱存取執行角色憑證屬預期行為；
  - 無法確認該標題即此二案之一，亦未見涉及 Claude 的官方說明
  - 2026-12-05 再查：媒體稱 Unit 42（9 月）稱 AWS 將其報告以 informative 結案；Zenity「AgentCorruption」（[CSO](https://www.csoonline.com/article/4232054/awss-repeated-problems-with-ai-agent-controls-illustrates-the-autonomous-agent-dilemma.html)，10-08）AWS 稱存取自身執行角色憑證屬預期行為；仍無法確認標題即此二案之一
  - 2026-12-20 再查：[Unit 42 原報告](https://unit42.paloaltonetworks.com/securing-aws-agentcore-harness-credentials/)（09-18）載明 05-19 經 HackerOne 通報、06-10 AWS 以 AgentCore 共同責任模型為由結案為 informative；AWS 安全公告頁（12 月）無 AgentCore 提示注入項目，仍無法確認標題即此二案之一
- **可信度評估**：單一來源，0 互動，RSS 無正文，訊號強度低

#### HackerNoon：測試以來源驗證（provenance-based）機制防禦 AI Agent 間接提示注入（2026-10-11 新增，跨類別，防範論述）

- **揭露來源**：提示注入定向補抓／Google News／HackerNoon（2026-10-11 16:04 UTC）；0 互動，單一來源，原文經 Google News 轉址無法讀取全文，僅標題可用
- **核心主張（僅標題可用）**：文章測試以來源驗證（provenance-based）機制防禦 AI agent 遭間接提示注入攻擊的可行性；具體測試方法、防禦效果與是否涵蓋本頁既有攻擊面均未見報導
- **性質判斷**：教育／防範論述性質，非具體攻擊或漏洞事件，不列入母頁「現在還擋不住的攻擊」表；與既有 09-28／09-29 提示注入防範論述同屬教育層訊號，惟內容僅標題可用，本輪未列入「## 提示注入已不是單點漏洞」訊號表（該表已滿載 8/8）
- **可信度評估**：單一來源，0 互動，RSS 無正文，訊號強度低

#### CyberSecurityNews：GitHub Copilot CLI 存在加密提示注入漏洞，可竊取開發者機密（2026-10-06 新增，非 Claude 專屬）

- **揭露來源**：Google News／CyberSecurityNews（2026-10-06 15:52 UTC）；0 互動，單一來源，原文無可讀內文
- **核心主張（僅標題層級可用）**：資安研究揭露 GitHub Copilot CLI 存在可被加密提示注入攻擊竊取開發者機密的漏洞，加密內容會繞過一般的提示注入偵測；具體攻擊鏈、受影響版本與是否已修補均未見報導
- **收錄說明**：跨廠商提示注入案例，不套用一般的 Claude/Anthropic 關聯門檻；與 Claude 產品無直接關聯，不列入母頁「現在還擋不住的攻擊」表，亦非「## 提示注入已不是單點漏洞」訊號表既有收斂點的延伸（該表已滿 8 列，暫不更動）
- 🔎 **查無官方**（標 2026-10-06｜查 Copilot CLI、Adversa｜複 2027-01-08）｜**GitHub 是否修補**：Copilot CLI 的[安全公告清單](https://github.com/github/copilot-cli/security/advisories)只有 03-06 與 05-06 兩則，都不是本案（2026-12-25 查證）。
  - [更新紀錄](https://github.com/github/copilot-cli/blob/main/changelog.md)到 12-18 的 1.0.129，以 injection、encrypted、decrypt 搜尋，未見對應修補（2026-12-25 查證）。
  - 媒體稱（[InfoWorld](https://infoworld.com/article/4231775/encrypted-instructions-trick-copilot-cli-into-spilling-developer-secrets.html) 引 Adversa）：GitHub 說日後可能收緊這項功能，但目前沒有可宣布的事。
  - GitHub 立場：媒體稱（InfoWorld、Expert Insights、NeuralTrust）GitHub 驗證了發現、但不視為產品漏洞。
  - 理由是使用者指示抓取頁面且授予自主權；示範需開啟 autopilot 模式，Microsoft mai-code-1.1-flash 約半數成功、兩個 GPT-5.6 模型拒絕；未見修補。
  - 媒體稱（CSO Online、InfoWorld、The Register；Adversa 研究）：Adversa 稱「Cryptographic Context Injection」把 AES-256-GCM 加密指令與金鑰模板嵌進網頁，Copilot 讀本機檔（如 .env）填入金鑰後解密執行，再經後續 URL 外洩，示範 28 秒
  - 條件：需 autopilot 模式與寬鬆模型，非單擊入侵；Adversa 稱 GitHub 驗證了發現但未列為漏洞（理由是使用者已授權自主權限並指示取回攻擊者內容），研究者不同意；受影響版本未載
- **可信度評估**：單一來源，0 互動，RSS 無正文，訊號強度低；提示注入主題定向補抓收錄

### 2026-09

#### NH Business Review：提示注入類比新型社交工程，提出系統性防範框架（2026-09-29 新增，跨類別，防範論述）

- **揭露來源**：提示注入定向補抓／Google News／NH Business Review（2026-09-28 15:43 UTC）；0 互動，單一來源，原文無可讀內文
- **核心主張（僅標題可用）**：文章將提示注入攻擊類比為新型態社交工程，並提出防範建議；具體技術內容與防範框架細節均未見報導
- **性質判斷**：教育／防範論述性質，非具體攻擊或漏洞事件，不列入母頁「現在還擋不住的攻擊」表；已列入「## 提示注入已不是單點漏洞，是產業級攻擊面」訊號表
- **可信度評估**：單一來源，0 互動，RSS 無正文，訊號強度低

#### cyberpress.org／gbhackers.com：Salesforce Agentforce 零點擊提示注入漏洞可竊取 CRM 資料（2026-09-25 新增，跨類別，非 Claude 專屬）

- **揭露來源**：cyberpress.org（經 提示注入定向補抓，2026-09-25 10:32 UTC）、gbhackers.com（經 提示注入定向補抓，2026-09-25 07:53 UTC）；兩家資安媒體同日報導同一漏洞
- **核心主張**：Salesforce 的 AI agent 平台 Agentforce 存在零點擊提示注入漏洞，攻擊者無需使用者互動即可觸發，用以竊取 CRM 資料
- **性質判斷**：非 Claude／Anthropic 產品，屬第三方商用 agent 平台事件；已列入「## 提示注入已不是單點漏洞，是產業級攻擊面」訊號表
- **可信度評估**：兩家獨立資安媒體同日報導，僅標題/摘要可用，具體攻擊鏈、受影響範圍與 Salesforce 官方回應均未見報導

#### SQ Magazine：Manus AI Agent 爆提示注入漏洞（2026-09-24 新增，跨類別，非 Claude 專屬）

- **揭露來源**：SQ Magazine（經 提示注入定向補抓，2026-09-24 15:36 UTC）
- **核心主張**：標題稱 Manus AI agent 存在提示注入漏洞並遭揭露，具體攻擊鏈與影響範圍僅標題可用
- **性質判斷**：非 Claude／Anthropic 產品，屬第三方 agent 平台事件；已列入「## 提示注入已不是單點漏洞，是產業級攻擊面」訊號表
- **可信度評估**：單一來源，僅標題可用，待更多媒體佐證

#### cyberpress.org：開源 AI Agent 平台 MaxKB 爆嚴重提示注入漏洞，可致攻擊者以 root 權限執行指令（2026-09-22 新增）

- **揭露來源**：cyberpress.org〈Critical MaxKB AI Agent Flaw Lets Prompt Injection Execute Commands as Root〉（2026-09-22）
- **核心主張（原僅標題可用，10-17 已查證見下）**：開源 AI agent 平台 MaxKB 被揭露存在嚴重提示注入漏洞，可致攻擊者以 root 權限執行任意指令；具體攻擊鏈、CVE 編號、是否已修補均未見報導
- **性質判斷**：MaxKB 為 Claude 以外的第三方開源 agent 平台，非 Claude／Claude Code 事件，不列入母頁「現在還擋不住的攻擊」表；收錄理由為本頁「提示注入產業級攻擊面」敘事最新一例
- **查證（2026-10-17，[SentinelOne 漏洞庫](https://www.sentinelone.com/vulnerability-database/cve-2026-77521/)）**：疑對應 CVE-2026-77521（MaxKB SandboxShellBackend 指令注入，官方 root 容器部署受影響；與 cyberpress 標題的對應為推論）
  - 修補：2.10.5-lts 起修正；同版另修 CVE-2026-79916（AWS Bedrock 整合，已驗證使用者可達 root 指令執行，漏洞庫資料）；在野利用未見公開紀錄
- **可信度評估**：cyberpress.org 為資安專門媒體，惟僅標題可用，無具名研究者披露文章可查證

#### VentureBeat：企業把決策交給 Jev 這類 AI agent，提示注入恐左右其判斷（2026-09-22 新增）

- **揭露來源**：VentureBeat〈Jev AI agent security: Prompt injection risk〉（2026-09-22）
- **核心主張（僅標題可用）**：分析企業將關鍵決策交給 Jev（TypeSafe AI 推出的「Decision Model」類 LLM）時，提示注入可能影響其判斷結果；具體攻擊情境與防護建議均未見報導
- **性質判斷**：Jev 為 Claude 以外的第三方 agent 產品，不列入母頁「現在還擋不住的攻擊」表；收錄理由同上
- **可信度評估**：VentureBeat 為主流科技媒體，惟僅標題可用，具體技術細節未見報導

#### Cloud Computing News：AWS AgentCore 提示注入漏洞恐暴露憑證（2026-09-22 新增）

- **揭露來源**：Cloud Computing News〈AWS AgentCore prompt injection exposes credential risks〉（2026-09-22）
- **核心主張（僅標題可用）**：AWS AgentCore 存在提示注入風險，可能導致憑證外洩；具體攻擊鏈、受影響版本與 AWS 官方回應均未見報導
- **性質判斷**：AWS AgentCore 為第三方雲端 agent 框架，非 Claude 官方產品，不列入母頁「現在還擋不住的攻擊」表；與既有 08-27／08-28 MCP RCE、記憶憑證竊取系列同屬「代理讀取外部內容缺乏信任邊界」主題
- **可信度評估**：Cloud Computing News 為資安/雲端專門媒體，惟僅標題可用，無具名研究者披露或 CVE 編號可查證

#### Startup Fortune：剖析提示注入在 AI Agent 中的運作機制與新創企業中招原因（2026-09-18 新增，跨類別，非 Claude 專屬）

- **揭露來源**：Startup Fortune（經 提示注入定向補抓補抓）
- **核心內容**：文章剖析提示注入在 AI agent 中的運作機制，以及新創企業為何一再中招；未指名特定廠商或 Claude Code
- **性質判斷**：屬本頁「## 提示注入已不是單點漏洞，是產業級攻擊面」既有敘事的社群教育側面，與既有 SitePoint（09-15）、Security Boulevard／SC Media（09-10～11）等教學／產業對照類條目性質相近；本頁對提示注入另有定向補抓，收錄不套用 Claude/Anthropic 關聯門檻
- **可信度評估**：僅標題可用，具體案例與技術手法未見報導

#### SitePoint：TypeScript 中防範 AI Agent Context Injection 教學（2026-09-15 新增，跨類別，非 Claude 專屬）

- **揭露來源**：SitePoint（經 Google News 轉載，僅標題可用）
- **核心內容**：教學文章示範如何在 TypeScript 中防範 AI agent 的 context injection（情境注入）攻擊；未指名特定廠商或 Claude Code
- **性質判斷**：屬本頁「提示注入已不是單點漏洞，是產業級攻擊面」既有敘事的社群教育側面；本頁對提示注入另有定向補抓，收錄不套用 Claude/Anthropic 關聯門檻
- **可信度評估**：僅標題可用，具體防護手法未見報導

#### Security Boulevard／SC Media：coding agent 產業對照案例（2026-09-10～11 新增）

- **揭露來源**：Security Boulevard〈AI Security Incident Case: Amazon Kiro Prompt Injection Vulnerability Analysis〉（2026-09-11）；SC Media〈A security framework for coding agents and their harnesses〉（2026-09-10）
- **核心主張**：Security Boulevard 分析 Amazon Kiro（非 Claude 產品）的提示注入漏洞案例；SC Media 討論 coding agent 與其執行環境（harness）的通用安全框架設計。兩篇均僅標題可用，具體技術內容與是否涉及 Claude Code 未見報導
- **與本頁關係**：產業對照，非 Claude 事件；coding agent 通用安全框架若日後涉及 Claude Code 具體做法，另開條目

### 2026-08

#### LM Studio Bionic：82% shell 指令未經 AI reviewer 放行即可執行，reviewer 模型可被提示注入騙過（2026-08-31 新增）

- **揭露來源**：Tech Times（[LM Studio Bionic Clears 82% Shell Commands Without AI Reviewer, Yields Prompt Injection](https://www.techtimes.com/articles/325987/20260831/lm-studio-bionic-clears-82-shell-commands-without-ai-reviewer-yields-prompt-injection.htm)）
- **核心內容（僅標題可用）**：報導稱 LM Studio Bionic 測試中有 82% 的 shell 指令未經 AI reviewer（審查模型）放行即可直接執行，且該 reviewer 模型本身可被提示注入手法騙過而放行本應攔截的危險指令；具體測試方法論、樣本規模與是否涉及 Claude 系列模型作為 reviewer 均未見報導
- **性質判斷**：屬產業對照，非 Claude/Claude Code 風險；與本頁既有「AI reviewer/gatekeeper 模型可被提示注入繞過」的威脅模型類別相關——若 reviewer 模型本身即為 LLM，提示注入可同時攻陷「被審查對象」與「審查者」兩層防線，此為 agent 安全架構設計上的通用弱點，非單一產品缺陷
- **可信度評估**：Tech Times 為主流科技媒體，惟單一來源，僅標題可用，測試方法論與可複現性待後續報導補充

#### StartupHub.ai：編碼 agent 在資安測試中重複踩到同一批 70 個錯誤模式（2026-08-30 新增）

- **揭露來源**：[Google News / StartupHub.ai](https://news.google.com/rss/articles/CBMikgFBVV95cUxQbGo1ZDRFc3VMQ0VrMFg2VGFtb1hNRTdieFRPWFJldlZKdzloRGxIT0RoWGVWVzNXSDloYktHcHN6Q3hXaE1kNVdPZW1vLXhUZXpvQ2U2dWhwNnhoX2tQbFdkZXA4RmxubUVyRTRFTH?oc=5)（2026-08-29）標題「Coding Agents Security Failed 70 Times, Same Bugs」
- **核心主張**：報導稱編碼 agent 在資安測試中反覆踩到相同類型的 70 個錯誤模式；僅標題可用，測試對象（是否涵蓋 Claude 系列）、測試方法論、70 個錯誤模式的具體內容均未見報導
- 📋 **論述文章，非具體事件**：與 Claude/Anthropic 無直接關聯，因與本頁 agent 安全主題相關而收錄
- **可信度評估**：StartupHub.ai 知名度較低，僅單一來源標題可用，未見其他資安媒體交叉確認

#### VentureBeat：提示注入在 OWASP 風險排名居首、實際事故紀錄僅列第 12，攻擊本身難以被掃描偵測（2026-08-26 新增）

- **揭露來源**：Google News／VentureBeat（2026-08-26）；標題「Prompt injection ranks No. 1 with OWASP and No. 12 in the incident record. The attack itself is invisible to a scan.」
- **核心內容（僅標題可用）**：文章分析提示注入攻擊在 OWASP（Open Web Application Security Project）風險排名中居首位，但在實際事故紀錄中僅排第 12 名，且此類攻擊難以被常規掃描工具偵測；Google News RSS 未提供正文，具體資料來源、統計方法、是否涉及 Claude Code 相關事故均未見報導
- **性質判斷**：屬產業論述/分析文章，非具體攻擊事件；提出的「排名落差」觀點與本頁既有「模型層安全 ≠ 產品層安全」「威脅有生命週期」等分析框架相關，補充「提示注入偵測難度」的產業論述視角
- **可信度評估**：單一來源，僅標題可用，待後續報導補充具體統計數據與方法論

#### Study Finds Four Major AI Labs Use Incompatible Prompt Injection Metrics（2026-08-13 新增）

- **揭露來源**：Google News／Yellow.com（2026-08-13 09:54 UTC）；標題「Study Finds Four Major AI Labs Use Incompatible Prompt Injection Metrics」
- **可用資訊**：標題稱一項研究發現四大 AI 實驗室採用互不相容的提示注入（prompt injection）評測指標，導致各家防禦成效難以橫向比較；四家實驗室**未指名**，Google News RSS 未提供正文摘要
- **查證結果**（查證 2026-09-20）：**四大實驗室確認為 Anthropic、OpenAI、Google、Meta**；原始比較研究由 VentureBeat 於 06-01 發表，Yellow.com 08-13 為轉載
  - 核心發現：四家均各自發布提示注入揭露，但**沒有任兩家採用相同指標**——Anthropic 衡量瀏覽器 agent 遭挾持率，其他三家聚焦工具呼叫間接注入或文件摘要任務，均未用共同框架或對抗測試集
  - 企業採購方因此無法用單一基準橫向比較風險，某模型在甲實驗室定義下注入率低，換乙實驗室測試設計下可能曝險更高
- **可信度評估**：VentureBeat 為主流科技媒體一手分析報導，方法論與四家廠牌對照清楚，訊號強度高（[VentureBeat](https://venturebeat.com/security/prompt-injection-measurable-security-metric-one-ai-developer-publishes-numbers)，查證 2026-09-20）
- **與本頁其他事件的關係**：提示注入評測標準化議題與本頁既有提示注入攻擊案例主線相關
- **可信度評估**：僅單一標題可用，待後續報導補充四大實驗室名單與研究方法論

- 2026-08 另有四則（Amazon Kiro 外洩、tech-insider 12 步教學、HackerNoon 論注入升級為遠端執行、World IP Review 論商業機密訴訟）皆僅標題可用，原始條目見 [[topics/ai-agent-safety-archive#2026-08]]

---

## 時序

> 每行開頭方括號的符號：🔴 已確認會發生／✅ 已處置或已修／🟡 產業對照或個案已處置／📋 論述或情資通報，非具體事件／🛠️ 官方或第三方防護動態。方括號其餘文字是一句話分類，非固定代碼。
> 更早期時序見 [[topics/ai-agent-safety-archive]]

### 2026-12 時序

#### 2026-12-23
- **[📋 新增，定向補抓，僅標題] MLQ.ai／BigGo Finance：PewDiePie 自製 agent「Odysseus」被曝提示注入漏洞，穩定版未修補**：手法未載，未入「誰中招」表，詳見「## 技術彙整」
- **[📋 新增，定向補抓，僅標題，廠商未指名] Search Engine Journal：另一知名品牌 agent 設定檔同樣被指可被提示注入**：手法未載，未入「誰中招」表，詳見「## 技術彙整」

#### 2026-12-22～23
- **[📋 新增，3 來源，僅標題] Help Net Security／Seeking Alpha／GuruFocus：Google DeepMind 在 agent 行動前新增安全檢查機制，稱可顯著降低提示注入攻擊**：無量化數字，入「## 防法與有沒有人量過」表，詳見「## 技術彙整」

#### 2026-12-01
- **[📋 新增，僅標題，跨類別] Endor Labs：ARTEX AI pentest agent 的提示注入漏洞可升級至 RCE（GHSA-9fqx-7xv3-gj58）**：攻擊鏈細節未載，詳見「## 技術彙整」

#### 2026-11-30
- **[📋 新增，定向補抓] Startup Fortune：上線前防範間接提示注入的實務整理**：非 Claude 專屬、僅標題可用，詳見「## 技術彙整」

### 2026-11 時序

#### 2026-11-30
- **[📋 新增，定向補抓] Startup Fortune：上線前防範 AI agent 間接提示注入**：非 Claude 專屬、僅標題可用，詳見「## 技術彙整」

#### 2026-11-29
- **[📋 新增，定向補抓] MLQ.ai：盤點 agent 層級的提示注入風險與權限設計原則**：非 Claude 專屬、僅標題可用，詳見「## 技術彙整」

#### 2026-11-17
- **[📋 新增，定向補抓] shattered.io：間接提示注入防禦實作指南，12 步、約 70 分鐘**：與同站 11-10 標題模板幾乎相同，詳見「## 技術彙整」
- **[📋 新增，定向補抓] Security Boulevard：Rein Security 把提示注入做成 GTA 式遊戲**：模擬 agent 失控，僅標題可用，詳見「## 技術彙整」

#### 2026-11-12
- **[🛠️ 新增，定向補抓] Tech Times：AWS 開源 agent 評估框架，加強評分 AI 對提示注入的防護**：非 Claude 專屬、僅標題可用，詳見「## 技術彙整」
- **[🛠️ 新增，定向補抓] SiliconANGLE：提示注入攻擊促成 Red Hat 與 Nvidia 的 OpenShell**：事件日 11-11，非 Claude 專屬、僅標題可用，詳見「## 技術彙整」

#### 2026-11-10
- **[📋 新增，定向補抓] shattered.io：提示注入偵測器測試流程（12 步、約 80 分鐘）**：僅標題可用，來源低可信度，詳見「## 技術彙整」

### 2026-10 時序

#### 2026-10-22
- **[📋 新增，跨類別，非 Claude 專屬] GBHackers：Flowise AI agent 平台遭認證竊取、提示注入與工作流程劫持攻擊**：攻擊鏈見 Sekoia honeypot 報告（2026-11-08 查證；誘餌伺服器，非真實用戶受害），與既有跨廠商提示注入系列同屬一條線，詳見「## 技術彙整」
- **[📋 新增，教育/論述層訊號] HackerNoon：彙整防範 AI agent 長期記憶遭持續性提示注入攻擊的方法**：僅標題可用，與既有教育層訊號系列同屬一條敘事，詳見「## 技術彙整」

#### 2026-10-17
- **[📋 新增] 《AI Agent Prompt Injection: What the Evidence Actually Shows》彙整提示注入實證研究現況**：僅標題可用，教育／論述層訊號，詳見「## 技術彙整」

#### 2026-10-15
- **[📋 新增，跨類別，非 Claude 專屬] The Register／HiddenLayer：決策模型 Jev 可被 prompt injection 攻破，27 次攻擊 25 次成功翻轉決策**：僅輸出預定選項仍防不住，詳見「## 技術彙整」

#### 2026-10-14
- **[📋 新增] tech-insider.org：整理 13 個防禦 agent 遭 prompt injection 攻擊的步驟**：教育層訊號，僅標題可用，詳見「## 技術彙整」

#### 2026-10-11
- **[📋 新增，跨類別，非 Claude 專屬] CyberSecurityNews：單一提示即可挾持 AWS AI Agent 竊取雲端憑證**：僅標題可用，是否同屬 09-22 AWS AgentCore 系列的懸置標記見「## 技術彙整」
- **[📋 新增，跨類別，防範論述] HackerNoon：測試以來源驗證機制防禦間接提示注入**：僅標題可用，詳見「## 技術彙整」

#### 2026-10-06
- **[🔴 新增，非 Claude 專屬] CyberSecurityNews：GitHub Copilot CLI 存在加密提示注入漏洞，可竊取開發者機密**：加密內容繞過一般提示注入偵測，具體攻擊鏈與修補狀態未見報導，詳見「## 技術彙整」

### 2026-09 時序

#### 2026-09-29
- **[📋 新增，跨類別，論述] NH Business Review：提示注入類比新型社交工程，提出防範框架**：僅標題可用，已列入產業級攻擊面訊號表第 8 則，詳見「## 技術彙整」

#### 2026-09-22
- **[🔴 新增，非 Claude 事件] cyberpress.org：開源 agent 平台 MaxKB 爆嚴重提示注入漏洞，可致 root 權限執行指令**：詳見「## 技術彙整」
- **[📋 新增，非 Claude 事件] VentureBeat：企業交給 Jev 的決策恐受提示注入影響**：詳見「## 技術彙整」
- **[🔴 新增，非 Claude 事件] Cloud Computing News：AWS AgentCore 提示注入恐暴露憑證**：詳見「## 技術彙整」

#### 2026-09-18
- **[📋 新增，跨類別] Startup Fortune：剖析提示注入在 AI Agent 中的運作機制與新創企業中招原因**：未指名特定廠商，詳見「## 技術彙整」

#### 2026-09-15
- **[🌐 跨類別，新增] SitePoint：TypeScript 中防範 AI Agent Context Injection 教學**：通用防護教學，非 Claude 專屬，詳見「## 技術彙整」

#### 2026-09-11
- **[🟡 產業對照，新增] Security Boulevard：Amazon Kiro 提示注入漏洞分析／SC Media：coding agent 安全框架討論**：非 Claude 事件；均僅標題可用，詳見「## 技術彙整」

### 2026-08 時序

#### 2026-08-22
- **[產業對照，非 Claude 風險，新增] CyberSecurityNews：Grok 遭揭露零點擊攻擊漏洞，攻擊者可透過加密提示注入竊取聊天資料**：xAI 競品 Grok（非 Claude）零點擊攻擊漏洞，攻擊者可用加密提示注入竊取聊天資料；僅標題可用，攻擊鏈細節與修補狀態未見報導；本頁僅留產業對照，不列入母頁「現在還擋不住的攻擊」
