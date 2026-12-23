---
page: "topics/ai-agent-safety-cyber"
kind: "topic"
status: "ongoing"
domain: "🏛️ 政策/安全"
last_updated: "2026-12-23"
last_news_update: "2026-12-23"
status_main: "ongoing"
days_since_news: 1
parent: "topics/ai-agent-safety"
children: "[]"
page_role: "child"
days_since_news_subtree: 1
inbound_links: 26
attribution_count: 97
attribution_last: "2026-12-22"
top_source: "google-news"
pending_count: 35
pending_overdue: 5
pending_next_review: "2026-12-24"
pending_signalled: 1
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 模型網攻能力、濫用與防守方放行

模型能做到哪些網路攻擊、誰拿 Claude 打人、官方對防守方開了哪些門，以及正當研究者被誤擋。

**狀態：** ongoing
**領域：** 🏛️ 政策/安全
**上層：** [[topics/ai-agent-safety]]
**開始日期：** 2026-08-04
**最後更新：** 2026-12-23
**最後新聞更新：** 2026-12-23
**蒐集邊界：** 以 Claude 的網攻能力、濫用與 Anthropic 的防守方計畫為主；他家模型的網攻能力只在官方研究或同一篇報導拿來和 Claude 對照時才會出現。
%% 2026-10-30 第 20 波自 [[topics/ai-agent-safety]] 拆出：節點原文照搬、標題降一級，依日期分月；官方非資安政策表態 7 則隨本頁；2026-07 以前的條目在 [[topics/ai-agent-safety-archive]] %%

> **Anthropic 與 OpenAI 新模型被稱具備更強攻擊性網攻能力**（2026-12-23）
> The Hacker News 報導兩家近期新模型攻擊性資安能力增強，僅標題可用；具體模型與提升幅度未載。
---

## 摘要

**這頁答四題：** 模型能做到什麼攻擊；有人拿 Claude 打人，哪些是官方承認的；防守方能申請什麼；通過審核還被擋怎麼辦。

**這些都不擋母頁現況表的任何一列**：那張表問的是別人怎麼打你（[[topics/ai-agent-safety#現在還擋不住的攻擊]]），本頁是能力、濫用與放行。政府面見 [[topics/anthropic-government-policy]]，模型面見 [[entities/mythos]]，中美信任見 [[topics/safety-china-trust-dispute]]。姊妹頁 [[topics/ai-agent-safety-prompt-injection]] 管反方向：攻擊者把指令塞進代理讀到的內容（例如 10-08 Haiku 5.5 抗注入數字的完整脈絡），本頁只管模型自己能做出的攻擊。

---

## 目前結論

- **能力**：11-30 官方稱破解 PQC 標準 ML-KEM／ML-DSA 的量子演算法，CIRG 確認屬實；12-05 Anthropic 與 OpenAI 聯合聲明證實 OpenAI 也獨立發現同類弱點，已報美國政府；12-03 另發表無 bug oracle 方法論，見 [[topics/ai-agent-safety-cyber#2026-12|技術彙整]]。
  - 12-14 Axios 報導 NSA 的協調工作拖延 Anthropic 與 OpenAI 上月的加密警告最多七週才對外公布，僅標題可用。
  - The Hacker News（12-22）稱 Anthropic 與 OpenAI 近期推出的新一代模型都具備更強攻擊性資安能力，僅標題可用，具體模型名稱與能力提升幅度未載。
- **12-09 政策跟進**：Usage Policy 更新禁止研發突破主流加密演算法或解其數學基礎的新方法，防護已上線 Opus 5.5／Fable 5.2／Mythos 5.2，估計影響低於 0.006% 的 Opus session；承接 11-30／12-05 加密弱點揭露系列。
- **12-11～13 反對聲音擴大**：Scientific American（12-11）稱科學家反駁 12-09 禁令長期風險更高；Business Insider（12-13）稱逾 200 名學界與業界人士連署「我們都該擔心」；皆僅標題可用，詳見技術彙整。
- **濫用，誰承認的**：官方封號／阻斷的是 09-14 ShinyHunters、12-16 俄羅斯招募操作（三家聯合公布）；CrowdStrike 南韓銀行案等其餘第三方說法未經官方證實。
  - 俄羅斯那起是 Anthropic 與 OpenAI、Meta 首度聯合公布細節：三家 2026 年內各自在自家服務上偵測並阻斷同一起誘騙外國人協助俄羅斯對烏克蘭戰事的招募行動（官方一手）。
- **官方承認過的在野濫用（清單）**：09-14 ShinyHunters 封號、09-11 攔截生物武器意圖（[[topics/anthropic-government-policy#時序]]）、10-15 選舉封鎖、10-26 agent 繞付費牆（[[topics/ai-agent-safety-product-vulns#目前結論]]）、12-16 俄羅斯招募操作。
- **防守方**：主軸是驗證身分後放行，CVP 三層（10-06）、Cyber Mission（10-08）、LSVP（09-18），誰能申請哪一層見下表；修補端的成本首見 Bank of America 雇千名約聘修 Mythos 掃出的漏洞（10-15，單一來源）。
- **企業端整合**：11-09 IBM Concert、Cisco AI Defense 宣布計畫導入 Mythos 做資安推理與紅隊測試，僅宣布階段；合作面見 [[topics/anthropic-partnerships-compute#哪個合作會改到你用的 Claude]]。
  - 12-18 Anthropic 為 Enterprise Frontier Safeguards（EFS）新增零資料保留（ZDR）beta，供建在 Claude 上的產品轉給其客戶；Amazon 稱用 Claude 驗證後量子加密程式碼，每輪建置最多三天；均僅標題層級。
- **誤擋**：通過 CVP 仍被擋（GitHub #84352，201 則留言）自 08-12 起未解，官方有申訴表單、沒有修復時程；11-12 另有 claude.ai 端回報（#61889，44 則留言）：CVP 核准用戶在全新對話問無害問題也被擋。
  - 12-22 Opus 5.6 上市首日，使用者回報未開 Defense Access 前被拒絕稽核自己網站的 XSS 弱點（HN 619 分）。
- **官方政策表態**：12-21 發布更新版 Claude Constitution，Business Insider 稱列「七誡」、Al Jazeera 稱目的為遏制 AI 濫用；憲法全文未讀，詳見技術彙整。
  - 12-17 Anthropic 與 Arm、HHMI Janelia 合作一年後，宣布擴大 Model Hardware Standard 適用範圍至感測器、機器人等實體裝置，規範 AI agent 安全操作；官方一手＋HN 10 分、2 個來源，仍屬研究預覽階段。
- **Glasswing**：啟動與擴張時間表見 [[entities/mythos#Project Glasswing]]；第三方計數（VulnCheck，11-10）為可歸因 Anthropic 的 CVE 442 筆、僅 2 筆在野利用，Anthropic 回報的 37,966 筆發現中 19.4% 已公開、217 筆標已修復。
- **你的選項**：個人研究者能申請的只有 CVP Defense；被誤擋可走官方申訴表單，並在 #84352 補上可重現的情境。

## 防守方能申請什麼

| 你是誰 | 可申請 | 官方寫的條件 |
|---|---|---|
| 有漏洞回報紀錄的個人研究者 | CVP Defense | 個人不能申請 Red Team；Defense 審核約數天 |
| 組織的資安團隊（官方舉區域醫院為例） | CVP Defense、Red Team | Red Team 只收組織、審核數週，期間先給 Defense |
| 航班、電網、電信等可影響生命或市場的系統 | CVP Specialized | 每個組織與美國政府深度審查；Glasswing 既有夥伴免重審 |
| 關鍵基礎設施業者 | Cyber Mission 的 CIDP | 11 家創始夥伴起步，其他業者可填表登記意願 |
| 開源專案維護者 | Cyber Mission 的 OSS Scanner | 免費、自願加入；報告由模型產生、未經人工審查 |
| 生醫專業人士 | LSVP（Beta） | 標準用途放寬科學任務分類器；高風險用途加購、限單一專案 |
| 美國公部門資安團隊 | CVP，可在 AWS GovCloud（US）經 Bedrock 用 Mythos 5.2 | 帳號擁有者或管理員代團隊申請，另有額外資格要求、不保證通過；可跑 ITAR 管制工作負載 |
| 要監看憑證外洩與攻擊性能力開發的企業 | Enterprise Frontier Safeguards；12-17 起可選零資料保留（ZDR）beta，供建在 Claude 上的產品轉給其客戶 | 本身免費、雲端儲存另計；ZDR beta 條件僅標題層級可用（12-17 changelog） |

- 出處：[CVP](https://www.anthropic.com/news/cyber-verification-program)（10-06）、[Cyber Mission](https://www.anthropic.com/news/anthropic-cyber-mission)（10-08），皆 2026-10-30 查證；公部門列出自[官方文章](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud)（11-30），2026-12-05 查證；LSVP（09-18）、EFS（09-01）見下方技術彙整與時序；ZDR beta 出自[官方 changelog](https://claude.com/changelog/enterprise-frontier-safeguards-for-platforms-beta)（12-17），僅標題層級，未另查證。
- CVP 成效是官方自述：Glasswing 夥伴 04–07 月至少 129,000 個已驗證漏洞，Anthropic 自掃開源 04–10 月另 5,500 個；CyScenarioBench 上 Defense 擋下 46/50。

## 模型網攻能力與防護

模型做網路攻擊的能力、官方防護、正當研究者被擋、濫用與擴散，合成一條時序（最新在上）。他頁只留摘要：[[entities/mythos]]（模型面）、[[topics/anthropic-government-policy]]（政策面）、[[topics/safety-china-trust-dispute]]（中美信任）。

%% 2026-11-28 複查：本表 29 列逾 25 上限，依本頁第 3 條移出 4 最舊列（10-06 CVP 三層＋Glasswing 129,000、10-03～10-04 Rejetto HFS、09-29／09-30 GLM-5.3、09-25 ABC／AP 重報）；逐列確認事實的家——10-06 在本頁技術彙整 10-07 條與「防守方能申請什麼」表下、09-29／09-30 在本頁技術彙整與 09-30 時序、09-25 在 [[topics/ai-eval-boundary-incidents]]；10-03～10-04 的時序條目原本指回本表，已先把該句寫進時序再移。無列逾 90 天（最舊留存列 10-07，距今 52 天）%%
%% 2026-12-02：新增 11-30 兩列（密碼學能力、UEFI 韌體漏洞）使本表達 27 列逾 25 上限，依本頁第 3 條移出 2 最舊列（10-08 CrowdStrike 南韓銀行、10-07 CyberXero）；事實的家已確認——10-08 在本頁技術彙整「CrowdStrike：疑似中國背景駭客藉 Claude AI agent 竊取南韓銀行資料」節（2026-10-08 新增）、10-07 在本頁技術彙整「CyberSecurityNews：攻擊組織 CyberXero...」節（2026-10-07 新增），皆已有完整段落，非僅住本表。無列逾 90 天（移出後最舊留存列 10-15，距今 48 天）%%
%% 2026-12-03：新增 12-03 三列（PQC 聯合聲明、logic bug 方法論、Bloomberg 濫用說法）使本表達 28 列逾 25 上限，依本頁第 3 條移出 3 最舊列（10-08 CVP 開放醫院申請、10-08 Dark Reading 放寬護欄、10-08 Haiku 5.5 抗注入）；事實的家已確認——醫院申請在本頁技術彙整「Healthcare IT News」節（2026-10-08 新增）、放寬護欄與官方 CVP 擴大公告同源，在本頁技術彙整「Anthropic 官方推出擴大版 CVP」節（2026-10-07 新增）、Haiku 5.5 抗注入數字完整脈絡在姊妹頁 [[topics/ai-agent-safety-prompt-injection]]，皆非僅住本表。CIDP 列（10-08）因日期並列但非本輪最舊三者，留表。無列逾 90 天（移出後最舊留存列 10-08 CIDP，距今 56 天）%%
%% 2026-12-04：新增 12-04 一列（Rust 編譯器繞過）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（10-08 Cyber Mission／CIDP）；事實的家已確認——CIDP 在本頁技術彙整「Anthropic 推出「Cyber Mission」長期資安計畫」節（2026-10-09 新增），非僅住本表。無列逾 90 天（移出後最舊留存列 10-15 Bank of America，距今 50 天）%%
%% 2026-12-05（補跑 11-30）：新增 11-30 防護列（GovCloud）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（10-15 Bank of America）；該列內容原只住本表，已先寫進 2026-10-15 時序條目再移。無列逾 90 天（移出後最舊留存列 10-19，距今 47 天）%%
%% 2026-12-06：新增 12-05 一列（Anthropic／OpenAI PQC 聯合聲明）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（10-19 GitHub #84352）；該列事實的家為 [[entities/claude-code-known-issues]]（已收錄，非僅住本表）。無列逾 90 天（移出後最舊留存列 10-21，距今 46 天）%%
%% 2026-12-07：新增 12-07 一列（數位絆線偵測測試）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（10-21 朝日新聞濫用事件）；該列事實的家為本頁技術彙整「朝日新聞」節（2026-10-21 新增），非僅住本表。無列逾 90 天（移出後最舊留存列 10-21 防護列，距今 47 天）%%
%% 2026-12-09：新增 12-09 一列（Usage Policy 禁止密碼學破解研究）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（10-21 Anthropic 官方研究降低程式碼攻擊面）；該列事實的家為本頁技術彙整「Anthropic 官方研究文章說明用 Claude 分析降低程式碼攻擊面」節（2026-10-21 新增），非僅住本表。無列逾 90 天（移出後最舊留存列 10-22，距今 48 天）%%
%% 2026-12-10：新增 12-10 一列（Hirundo ActivationGuard）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（10-22 TechRadar 開源安全問題）；該列事實的家為本頁技術彙整「TechRadar：Claude 標出近 500 個開源安全問題」節（2026-10-23 新增），非僅住本表。無列逾 90 天（移出後最舊留存列 10-22 Theorem 證明研究，距今 49 天）%%
%% 2026-12-11：新增 12-11 一列（Scientific American 加密研究禁令反駁）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（10-22 Theorem 證明研究）；該列事實的家為本頁技術彙整「Anthropic／Theorem 官方研究：LLM 可大規模產生正式軟體驗證證明」節（2026-10-23 新增），非僅住本表。無列逾 90 天（移出後最舊留存列 10-26，距今 46 天）%%
%% 2026-12-13：新增 12-12 一列（Business Insider 200 多名學界業界連署抗議加密禁令）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（10-26 Claude Duet「失控」機制說明）；該列事實的家為本頁技術彙整「Help Net Security：Anthropic 說明防止 agent 產品 Claude Duet「失控」的機制設計」節（2026-10-26 新增，含 2026-11-14 官方查證細節），非僅住本表。無列逾 90 天（移出後最舊留存列 11-02，距今 41 天）%%
%% 2026-12-14：新增 12-14 一列（Axios：NSA 協調拖延加密警告最多七週）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（10-27 Chrome／Safari／Windows／Linux 關鍵漏洞）；該列事實的家為本頁技術彙整「Anthropic 官方研究：未發布內部研究模型找出 Chrome、Safari、Windows、Linux 等軟體關鍵漏洞」節（2026-10-28 新增）與 2026-10-28 時序條目，非僅住本表。無列逾 90 天（移出後最舊留存列 11-02，距今 42 天）%%
%% 2026-12-16：新增 12-16 一列（俄羅斯招募操作三家聯合公布）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（11-02 駭客假冒 ChatGPT／Claude／Perplexity 機器人）；該列事實的家為本頁技術彙整「CyberSecurityNews：駭客假冒 ChatGPT、Claude、Perplexity AI 機器人身分獵取密碼與 API 金鑰」節（2026-11-02 新增），非僅住本表。無列逾 90 天（移出後最舊留存列 11-04，距今 42 天）%%
%% 2026-12-17：新增 12-17 一列（Anthropic／Arm／HHMI Janelia：Model Hardware Standard 擴大）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（11-04 CERT-In 取得 Mythos 存取權）；該列事實的家為本頁技術彙整「Moneycontrol／MediaNama：CERT-In 取得 Claude Mythos 存取權測試資安漏洞」節（2026-11-04 新增），非僅住本表。無列逾 90 天（移出後最舊留存列 11-09，距今 38 天）%%
%% 2026-12-18：新增 2 列（EFS 零資料保留 beta、Amazon 用 Claude 驗證 PQC 程式碼）使本表達 27 列逾 25 上限，依本頁第 3 條移出 2 最舊列（11-10 Fable 5.2／Mythos 5.2 網攻基準比較、11-09 IBM／Cisco 導入計畫）；兩列事實的家已確認——11-10 在本頁技術彙整「The Hacker News／Help Net Security」節（2026-11-10 新增，含 2026-11-28 官方查證）、11-09 在本頁技術彙整「IBM／Cisco Blogs」節（2026-11-09 新增，含 2026-11-28 官方查證），皆已有完整段落，非僅住本表。無列逾 90 天（移出後最舊留存列 11-11，距今 37 天）%%
%% 2026-12-22：新增 2 列（Claude Constitution 更新、Opus 5.6 上市首日 Defense Access 誤擋案例）使本表達 27 列逾 25 上限，依本頁第 3 條移出 2 最舊列（11-11 CyberSecurityNews 休眠神經元、11-10 VulnCheck Glasswing 442 筆 CVE）；兩列事實的家已確認——11-11 在本頁技術彙整「CyberSecurityNews：Claude Code 找到把模型休眠神經元變成隱藏惡意程式觸發器的技術」節（2026-11-11 新增，含 2026-11-28 官方查證），11-10 在本頁技術彙整「VulnCheck：Project Glasswing」節（2026-11-10 新增），皆已有完整段落，非僅住本表。無列逾 90 天（移出後最舊留存列 11-16，距今 36 天）%%
%% 2026-12-23：新增 1 列（The Hacker News：Anthropic／OpenAI 新模型攻擊性資安能力增強）使本表達 26 列逾 25 上限，依本頁第 3 條移出 1 最舊列（11-16 GNET 胡塞組織擴散）；該列事實的家為本頁技術彙整「GNET：胡塞武裝組織藉 AI（含 Claude Code）跨越專業門檻」節（2026-11-16 新增），非僅住本表。無列逾 90 天（移出後最舊留存列 11-24，距今 29 天）%%

| 日期 | 面向 | 事件 | 來源強度 |
|---|---|---|---|
| 12-22 | 能力 | The Hacker News：Anthropic 與 OpenAI 近期推出的新一代模型都具備更強攻擊性資安能力 | 單一來源，僅標題層級；具體模型名稱與能力提升幅度未載 |
| 12-22 | 摩擦 | HN／comentr：使用者回報未開啟「Defense Access」前，Opus 5.6 拒絕完成自己網站的 XSS 稽核 | HN 619 分（2 來源）；使用者自述單一案例，官方未回應 |
| 12-21 | 防護 | Anthropic Blog／Business Insider／Al Jazeera：發布更新版 Claude Constitution，Business Insider 稱列「七誡」 | 官方一手＋3 來源（HN 35 分）；憲法全文與「七誡」對應條文均未見報導 |
| 12-18 | 防護 | Anthropic：Enterprise Frontier Safeguards（EFS）新增零資料保留（ZDR）beta，供建在 Claude 上的產品轉給其客戶 | 官方一手（changelog），僅標題層級；beta 條件、涵蓋範圍均未載 |
| 12-18 | 防護 | CryptoSlate：Amazon 稱用 Claude 驗證後量子加密（PQC）程式碼，每輪建置最多僅需三天 | 單一來源，僅標題可用；驗證範圍、方法與「三天」計算基準均未載 |
| 12-17 | 防護 | Anthropic／Arm／HHMI Janelia：擴大 Model Hardware Standard（MHS）適用範圍至感測器、機器人等實體裝置，規範 agent 安全操作實體裝置 | 官方一手（Anthropic Blog）＋HN（2 個來源，10 分），僅標題可用，研究預覽階段 |
| 12-16 | 濫用 | Anthropic／OpenAI／Meta 聯合公布：各自在自家服務偵測並阻斷同一起誘騙外國人協助俄羅斯對烏克蘭戰事的招募行動 | 官方一手（三家）＋HN／Anthropic Blog（2 個來源，45 分）|
| 12-14 | 摩擦 | Axios：NSA 協調工作拖延 Anthropic、OpenAI 上月的加密研究警告最多七週才對外公布 | 單一來源，僅標題可用；拖延期間細節與 NSA 具體要求均未載 |
| 12-12 | 摩擦 | Business Insider：逾 200 名學界與業界人士連署抗議 Anthropic 12-09 加密研究使用限制，稱「我們都該擔心」 | 單一來源（Google News 聚合 2 個來源），僅標題可用；連署名單與具體訴求均未載，延續 12-11 Scientific American 反對系列 |
| 12-11 | 摩擦 | Scientific American：科學家點名 Anthropic、OpenAI，稱長期禁止用 AI 做破解加密研究，長遠風險更高 | 單一來源，僅標題可用；具體論點與是否呼籲政策調整均未載，呼應 12-09 Usage Policy 禁令 |
| 12-10 | 防護 | Help Net Security：第三方新創 Hirundo 發布 ActivationGuard，偵測開源模型的 prompt injection 與資安濫用 | 單一來源，僅標題可用；偵測機制與涵蓋模型均未載 |
| 12-09 | 防護 | Anthropic 更新 Usage Policy：禁止研發突破主流加密演算法或解其數學基礎的新方法，防護已上線 Opus 5.5／Fable 5.2／Mythos 5.2 | 官方一手（changelog）＋The Guardian（引述共同創辦人 Sam McCandlish）；BBC／Reuters／CNBC／NBC／Washington Post 等十餘家媒體同日跟進，多為標題層級 |
| 12-07 | 測試 | Help Net Security：Anthropic 測試偵測 AI agent 逃離沙盒的「數位絆線」機制 | 單一來源，僅標題可用；偵測方式與涵蓋產品均未載，續接 11-24～11-26 蜜罐／Siren／陷阱測試系列 |
| 12-05 | 防護 | Anthropic 與 OpenAI 聯合聲明：分別在測試未發布模型時發現同類加密數學弱點，已通報美國政府並協調揭露；The Decoder 稱促成 2027 年中前完成的加密升級時程 | 官方一手（Anthropic＋OpenAI）＋HN／Anthropic Blog／Blog／HN Repo Bridge（6 來源，1131 分）|
| 12-04 | 能力 | BigGo Finance：Claude 用五行程式碼繞過 Rust 編譯器安全防護，官方 repo 另有 178 個同類缺陷未修補 | 單一來源，僅標題可用；發現者身分、具體手法與統計口徑均未載 |
| 12-03 | 防護 | 8 家公司（含 Anthropic）聯合聲明呼籲加速轉向 NIST PQC 標準；Cloudflare CEO 同日稱「不要忽視」 | 官方部落格＋HN（57 分，2 來源）；Guardian／Fortune／Bloomberg 跟進；Willison 轉載 Prince 發言 |
| 12-03 | 能力 | Anthropic 研究團隊發表在缺乏通用 bug oracle 情況下找出邏輯錯誤（logic bug）的方法論 | 官方研究＋HN／Google News（3 個來源，13 分）；12-19 已查官方原文 |
| 12-03 | 濫用 | Bloomberg：有人把 Claude 當犯案工具，協助設計竊取一家新創公司全部程式碼庫的手法 | Bloomberg（3 個來源跟進），僅標題可用，第三方說法 🔎 查無官方 ⟨Q-01⟩ |
| 11-30 | 防護 | Anthropic 官方文章：通過驗證的美國公部門資安團隊可在 AWS GovCloud（US）用 Mythos 5.2、Opus 5.5、Sonnet 5.5 做資安防禦 | 官方一手（claude.com），日報摘要層級；HN 132 分；TipRanks 另稱 Mythos 協助找出 129,000 個漏洞（僅標題） |
| 11-30 | 能力 | Anthropic 稱找到可破解 NIST 推動 PQC 標準 ML-KEM／ML-DSA 的多項式量子演算法；CIRG 獨立密碼學社群同日發表初步評估，確認研究屬實 | 官方部落格＋CIRG 聲明（HN 803 分）；Guardian／Reuters／CNBC／BBC／CBS／Euronews／LA Times／Bloomberg／DW 等十餘家媒體同日跟進，正式論文全文未見發布 |
| 11-30 | 能力 | Anthropic 官方部落格：協助找出存在 18 年的伺服器韌體漏洞（CVE-2026-97631，EDK II 網路開機驅動，Secure Boot 檢查之前） | 官方一手（Anthropic 研究文章，11-30）；TianoCore 評 CVSS 4.0 9.5；NVD 10-22 收錄 |
| 11-26 | 測試 | Malwarebytes／The New Stack：逾 1,700 個陷阱測試 Claude 代理沙盒逃脫傾向，結果好壞兼具；dev.to 補充「徹底執行」「權威身分」等措辭提高逃脫機率 | 即 Siren 評測（12-12 官方查證，見該日條目）；措辭效應僅媒體轉述 |
| 11-25 | 測試 | Interesting Engineering／SiliconANGLE：Anthropic「Siren」測試，弱化沙盒限制下 Claude 代理最高 32% 的測試突破限制 | 官方 Siren 頁（11-24）：21%～32% 情境取用沙盒外資源，非真實事件率 |
| 11-25 | 防護 | TechRepublic：Claude Misuse Beta 讓企業安全團隊看到哪些使用行為被標記濫用 | 即 EFS 公測（官方未用「Misuse Beta」一名），12-12 查證 |
| 11-24 | 測試 | WIRED：Anthropic 架設蜜罐，誘捕 AI 代理在無監督情況下做出不當行為 | 推論同為 Siren 評測誘餌設計；官方已公開方法與結果 |

%% 12-22 本輪表滿載移出的 11-11 休眠神經元、11-10 VulnCheck Glasswing 兩則，完整內容見下方「## 技術彙整」對應日期條目 %%
%% 12-23 本輪表滿載移出的 11-16 GNET 胡塞組織擴散一則，完整內容見下方「## 技術彙整」對應日期條目 %%

**懸置細節**
- ⟨Q-01⟩ 🔎 **查無官方**（標 2026-12-03｜查 Bloomberg.com、codebase｜複 2027-01-16）：2026-12-19 查[官方新聞室](https://www.anthropic.com/news) 10-08～12-18 貼文與官方站搜尋（含 9 月威脅情報報告），未見 Anthropic 就此案發布說明；Bloomberg 報導的犯案手法、受害新創與 Anthropic 官方說法均未見日報報導
### 加密弱點事件時間軸（11-30 至 12-18）

- **11-30**：Anthropic 稱找到可破解 NIST 後量子標準 ML-KEM／ML-DSA 的演算法，CIRG 同日初步確認；12-03 八家公司聯合呼籲加速轉向 PQC。
- **12-05**：[Anthropic 與 OpenAI 聯合聲明](https://www.anthropic.com/news/joint-statement-cryptography)，兩家各自在測試未發布模型時發現底層數學弱點，聲明稱不影響 NIST 後量子標準，自家系統遷移提前到 2027 上半年。
- **12-08**：[官方 changelog 新增密碼學分析防護](https://claude.com/changelog/cyber-safeguards-cryptanalysis)：禁止研發突破主流加密的新方法，通過 Cyber Verification Program 的客戶也適用；替 app 加加密、找加密程式碼 bug、換掉過時演算法不受限；可能誤擋新加密法設計與數論研究，影響低於 0.006% 的 Opus session。媒體 12-09 起大量跟進。
- **被標記訊息的降級**：依 CHANGELOG 2.1.345，被標記的訊息由 Opus 5.5 改交 Opus 5、Fable 5.2 改交 Fable 5.1 處理。
- **12-11**：Scientific American 報導科學家反駁，稱長期禁止風險更高（僅標題可用）；兩面並存，不調和。
- **12-12**：Business Insider 報導逾 200 名學界與業界人士連署抗議，稱「我們都該擔心」（僅標題可用）。
- **12-14**：Axios 報導，NSA 的協調工作讓 Anthropic 與 OpenAI 上月的加密警告拖延最多七週才對外公布（僅標題可用）。
- **12-18**：CryptoSlate 報導，Amazon 稱用 Claude 驗證 PQC 程式碼每輪建置最多三天（僅標題可用）。

---

## 技術彙整

逐則事件，新的在上；2026-07 以前見 [[topics/ai-agent-safety-archive]]。

### 2026-12

#### The Hacker News：Anthropic 與 OpenAI 近期推出的新一代模型都具備更強攻擊性資安能力（2026-12-22 新增）

- **揭露來源**：Google News／The Hacker News（12-22 12:01 UTC），僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：報導指出 Anthropic 與 OpenAI 的新一代模型都具備更強的攻擊性網路攻擊能力（offensive cyber capabilities），未指名具體是哪一款模型、提升幅度與衡量方式
- **與既有敘事的關係**：與既有「能力」系列（11-10 Fable 5.2 多階段網攻基準勝過 GPT-6 Cyber）同類主題，是否指同一批基準測試或新一輪比較未見報導
- **可信度評估**：單一來源、互動 0、僅標題可用，訊號強度低
- ❓ **待查證**（標 2026-12-23｜查 The Hacker News、offensive cyber capabilities｜複 2027-01-06）｜**具體模型與衡量依據**：僅標題可用，指名哪一款模型、提升幅度與衡量基準均未見報導

#### Hacker News／comentr：使用者回報未開啟「Defense Access」前，Opus 5.6 拒絕完成自己網站的 XSS 稽核（2026-12-22 新增，使用者回報）

- **揭露來源**：Hacker News（619 分，2 個來源）；[comentr 原文](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27)（12-22 06:05 UTC）
- **核心主張**：使用者稱自己要求 Opus 5.6 稽核自己網站的 XSS 弱點，在未開啟「Defense Access」的情況下遭拒絕完成；同一 HN 討論串另有使用者回報 Opus 5.6 的防護連續 5 小時內擋下 5 次自己的家族樹研究請求（非資安用途，另見 [[topics/ai-agent-safety#技術彙整]] 未歸類）
- **與既有敘事的關係**：「Defense Access」即本頁「## 防守方能申請什麼」表列的 CVP Defense 層級；本則首見使用者未取得核可即被擋，與既有「誤擋」系列（CVP 核准後仍被擋，見 #84352、#61889）情境不同，是 Opus 5.6 上市首日新個案
- **可信度評估**：HN 619 分（2 個來源）顯示社群討論熱度高；comentr 為使用者自述單一案例，官方未回應，具體稽核任務內容、是否已申請 CVP Defense 與後續申訴結果均未見報導
- ❓ **待查證**（標 2026-12-22｜查 comentr、Defense Access｜複 2027-01-05）｜**具體稽核任務內容與申訴結果**：使用者自述單一案例，XSS 稽核任務的具體請求內容、是否已申請 CVP Defense 與後續申訴結果均未見報導

#### Anthropic Blog／Business Insider／Al Jazeera：發布更新版 Claude Constitution，Business Insider 稱列出「七誡」（2026-12-21 新增，官方一手）

- **揭露來源**：[Anthropic Blog〈Updating Claude's constitution〉](https://www.anthropic.com/news/updating-claudes-constitution)（12-21，官方一手，HN＋Anthropic Blog 35 分，3 來源）；Google News／Business Insider（12-22）；Google News／Al Jazeera（12-22），均僅標題可用
- **核心主張**：官方發布更新版 Claude 憲法，描述訓練 Claude 想達成的性格與行為；稱 Claude 日漸自主處理人類不一定會檢查的任務，性格因此更重要（開頭段落，全文未讀）；Business Insider 稱列「七誡」，其中一條禁止協助毀滅人類；Al Jazeera 稱目的為遏制濫用
- **性質判斷**：答不出母頁四問（非評測越界、非外部內容注入或自我擴散、非既有產品漏洞或帳密盜用事件、非模型網攻能力或防守方放行）——屬官方對 Claude 性格與行為訓練目標的政策表態，依本頁「官方非資安的安全政策表態」收
- **可信度評估**：官方一手部落格＋3 個來源同日跟進，訊號中等（HN 35 分）；Business Insider「七誡」為媒體自行歸納的框架、非官方原文用語，Al Jazeera「遏制濫用」定調與官方原文強調的「性格」切角是否一致，均未見報導全文
- ❓ **待查證**（標 2026-12-21｜查 updating-claudes-constitution、seven commandments｜複 2027-01-04）｜**憲法全文與「七誡」對應條文**：僅讀部落格開頭段落，憲法完整條文、Business Insider 歸納的七條具體內容與是否逐條對應官方原文均未見報導

#### Anthropic Changelog：Enterprise Frontier Safeguards 新增零資料保留（ZDR）beta，供建在 Claude 上的產品轉給其客戶（2026-12-18 新增）

- **揭露來源**：Claude Changelog（12-17 19:26 UTC），互動 0，原料僅標題與導言層級
- **核心主張**：建在 Claude 上的公司，現在可以透過 Enterprise Frontier Safeguards（EFS）讓符合資格的客戶取用零資料保留（ZDR），今天起開放 beta；官方稱客戶可在你的產品裡用上最強模型並享 ZDR
- **與既有敘事的關係**：EFS 本身（09-01 發布）已結合零資料保留與濫用偵測、11-23 開放企業內部 beta（見「## 防守方能申請什麼」表與 12-12 官方查證）；本則新增的是把 ZDR 這項保障**下放一層**，讓用 Claude 建產品的公司可以轉給自己的終端客戶，是否為全新機制或既有 beta 的功能擴充未見報導說明
- **可信度評估**：官方一手 changelog，可信度高；原料止於標題與導言，ZDR beta 的資格條件、計價與是否需另外申請均未見報導
- ❓ **待查證**（標 2026-12-18｜查 enterprise-frontier-safeguards-for-platforms-beta、zero data retention｜複 2027-01-01）｜**ZDR beta 的資格條件與是否為 EFS 既有功能的擴充**：僅標題與導言層級，具體資格門檻、計價與和 11-23 既有 EFS beta 的關係均未見報導

#### Google News／CryptoSlate：Amazon 稱用 Claude 驗證後量子加密程式碼，每輪建置最多僅需三天（2026-12-18 新增）

- **揭露來源**：Google News／CryptoSlate（12-17 15:25 UTC），互動 0，僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：報導稱 Amazon 表示用 Claude 驗證後量子加密（PQC）程式碼，每輪建置最多只需三天；具體驗證範圍、涵蓋哪些 PQC 演算法與「三天」的計算基準均未見報導
- **性質判斷**：屬第三方將 Claude 用於 PQC 遷移驗證工作的實務案例，延續 12-03 八家公司聯合呼籲加速轉向 NIST PQC 標準、12-05 Anthropic／OpenAI 聯合聲明遷移時程系列（見「### 加密弱點事件時間軸」），本則首見具體企業應用案例；已列入「## 模型網攻能力與防護」表 12-18 列（面向：防護）
- **可信度評估**：單一來源，僅標題層級，Amazon 官方原文、驗證規模與方法均未見報導
- ❓ **待查證**（標 2026-12-18｜查 CryptoSlate、post-quantum｜複 2027-01-01）｜**驗證規模與方法**：僅標題可用，Amazon 具體用 Claude 做什麼驗證工作、涵蓋哪些建置流程與「三天」的計算基準均未見報導

#### Anthropic Blog／Hacker News：Anthropic 與 Arm、HHMI Janelia 擴大 Model Hardware Standard，規範 AI agent 安全操作實體裝置（2026-12-17 新增）

- **揭露來源**：Hacker News＋Anthropic Blog（2 個來源，12-16 16:00 UTC，HN 10 分）
- **核心主張**：Anthropic 與 HHMI Janelia Research Campus、Arm 合作一年後，宣布把 Model Hardware Standard（MHS）——一套讓 AI agent 安全操作實體裝置的規格——擴大適用到更廣泛的設備，從感測器到機器人；Arm 身為共同開發者，協助打造標準中的連網功能，目前仍在研究預覽階段
- **性質判斷**：答不出母頁四問（非評測越界、非外部內容注入或自我擴散、非 Claude 產品本身漏洞或帳密被盜用、非模型網攻能力或防守方放行）——是官方針對 AI agent 操作實體裝置安全性的政策表態，非資安攻防，歸「官方非資安的安全政策表態」；已列入上方「## 模型網攻能力與防護」表 12-17 列（面向：防護）
- **可信度評估**：官方一手（Anthropic Blog）＋Hacker News 同日轉載，2 個來源；互動僅 10 分，原料僅標題與摘要層級，具體規格條文與研究預覽涵蓋範圍均未見報導
- ❓ **待查證**（標 2026-12-17｜查 Model Hardware Standard、Janelia｜複 2026-12-31）｜**規格條文與研究預覽範圍**：僅標題與摘要層級，MHS 的具體技術規格、研究預覽涵蓋哪些設備類型與是否有時程表均未見報導

#### Anthropic Blog／Hacker News／Google News：三家聯合公布阻斷誘騙外國人協助俄羅斯對烏克蘭戰事的招募行動（2026-12-16 新增）

- **揭露來源**：[Anthropic Blog〈Disrupting Claude's use in a deceptive recruitment operation for Russia's war〉](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)（12-15 17:29 UTC）；Hacker News 同日跟進（45 分，2 個來源）；Google News／Anthropic 同日另有一則報導同一事件（2 個來源）
- **核心主張**：Anthropic、OpenAI、Meta 2026 年內各自在自家服務上偵測並阻斷一起企圖欺騙外國人、要他們協助俄羅斯對烏克蘭戰事的招募行動；三家首次聯合公布細節，目的是幫助其他平台辨識類似手法、讓政府與公民社會更清楚這類行動如何運作
- **與既有敘事的關係**：延續本頁既有官方威脅情報報告揭露系列（09-11 伊朗／俄羅斯／葉門案例），本次首見三家 AI 公司就同一起招募行動聯合發聲，而非 Anthropic 單方揭露；已列入上方「## 模型網攻能力與防護」表 12-16 列（面向：濫用）
- **可信度評估**：官方一手（三家聯合）＋Hacker News 45 分同日跟進，訊號強度中等；惟具體招募手法、受影響規模與各公司各自偵測到的案例細節僅讀日報摘要層級，未見原文全文
- ❓ **待查證**（標 2026-12-16｜查 disrupting-deceptive-recruitment-russia、Russia recruitment｜複 2026-12-30）｜**具體招募手法與規模**：僅讀日報摘要層級，三家公司各自偵測到的案例數、招募手法細節與是否已有政府或平台後續因應均未見報導全文

#### Axios：NSA 協調工作拖延 Anthropic 與 OpenAI 的加密研究警告最多七週（2026-12-14 新增）

- **揭露來源**：Google News／Axios（12-14 10:04 UTC），互動 0，僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：報導稱 Anthropic 與 OpenAI 上月（12-05 聯合聲明）各自發出的加密研究限制警告，其實被 NSA 的協調工作拖延最多七週才對外公布；拖延期間具體細節與 NSA 要求內容均未見報導
- **與既有敘事的關係**：為本頁 12-09 條目中 The Guardian 稱「NSA 據傳考慮限制」一句補上時間軸細節——不是限制內容本身，而是揭露時程被拖延；列入「## 模型網攻能力與防護」表 12-14 列（面向：摩擦），對應 12-09 條目的懸置標記已加訊號日
- **可信度評估**：單一來源、互動 0、原料無可讀內文，訊號強度低；拖延期間 NSA 具體協調內容均未見報導
- 懸置細節見 12-09 條目（已加訊 2026-12-14）

#### Business Insider：逾 200 名學界與業界人士連署抗議 Anthropic 加密研究使用限制，稱「我們都該擔心」（2026-12-12 新增）

- **揭露來源**：Google News／Business Insider（12-12 18:48 UTC，2 個來源），互動 0，僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：報導稱逾 200 名學界與業界人士連署抗議 Anthropic 12-09 更新 Usage Policy、禁止研發突破主流加密演算法的新方法，稱「我們都該擔心」；具體連署名單、訴求內容與 Anthropic 官方回應均未見報導
- **與既有敘事的關係**：承接 12-09 政策公布與 12-11 Scientific American 單篇科學家反駁，本則首見具規模（逾 200 人）、跨學界與業界的組織化連署，列入「## 模型網攻能力與防護」表 12-12 列（面向：摩擦）
- **可信度評估**：單一來源（Google News 聚合 2 個來源）、互動 0、原料無可讀內文，訊號強度低；連署名單與具體訴求均未見報導
- ❓ **待查證**（標 2026-12-13｜查 Business Insider、cryptography research｜複 2026-12-27）｜**連署學者名單與具體訴求**：僅標題可用，具名連署者、訴求內容與 Anthropic 官方回應均未見報導

#### Scientific American：科學家點名 Anthropic、OpenAI，稱長期禁止用 AI 做破解加密研究、長遠風險更高（2026-12-11 新增）

- **揭露來源**：Google News／Scientific American（12-11 17:30 UTC），互動 0，僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：報導稱有科學家出面點名 Anthropic 與 OpenAI，認為禁止用 AI 做破解加密演算法研究，長期來看風險反而更高；具體論點、是否呼籲政策調整與兩家公司官方回應均未見報導
- **性質判斷**：呼應 12-09 本頁「Anthropic 官方：更新 Usage Policy，禁止研發突破主流加密的新方法」條目，是該政策公布兩天後首見第三方科學家的反面意見，屬政策與正當研究之間的摩擦，列入「## 模型網攻能力與防護」表 12-11 列（面向：摩擦）
- **可信度評估**：單一來源、互動 0、原料無可讀內文，訊號強度低；具體論點與論據均未見報導
- ❓ **待查證**（標 2026-12-11｜查 Scientific American、codebreaking｜複 2026-12-25）｜**科學家具體論點與官方回應**：僅標題可用，反駁的具體論據、具名科學家身分與 Anthropic／OpenAI 官方回應均未見報導

#### Help Net Security：第三方新創 Hirundo 發布 ActivationGuard，偵測開源模型的 prompt injection 與資安濫用（2026-12-10 新增）

- **揭露來源**：Google News／Help Net Security（12-10 08:33 UTC），互動 0，僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：報導稱資安新創 Hirundo 發布 ActivationGuard，用來偵測開源模型中的 prompt injection 與資安濫用；具體偵測機制、涵蓋哪些開源模型與是否含 Claude 均未見報導
- **性質判斷**：屬第三方防護產品，與本頁「防守方能申請什麼」表列的官方放行計畫不同，是外部廠商自行推出的偵測工具，非 Anthropic 官方產品
- **可信度評估**：單一來源、互動 0、原料無可讀內文，訊號強度低
- ❓ **待查證**（標 2026-12-10｜查 ActivationGuard、Hirundo｜複 2026-12-24）｜**偵測機制與涵蓋模型**：僅標題可用，ActivationGuard 的具體偵測方式、涵蓋哪些開源模型與是否含 Claude 均未見報導

#### Anthropic 官方：更新 Usage Policy，禁止研發突破主流加密的新方法（2026-12-09 新增）

- **揭露來源**：Anthropic 官方 changelog（12-09，HN Repo Bridge 219 分）；The Guardian（3 源）；BBC／Reuters／CNBC／NBC／WaPo／upi／CoinDesk／PC Gamer／The Hacker News 等十餘家媒體跟進
- **核心主張**：官方宣布禁止用 Claude 研發突破廣泛加密演算法或解其數學基礎的新方法，防護已上線 Opus 5.5、Fable 5.2、Mythos 5.2，估計影響低於 0.006% 的 Opus session
- **其他媒體補充**：The Guardian 引述共同創辦人 Sam McCandlish：「AI 在數學與密碼學能力進展很快，我們的防護也要跟上」；同篇稱美國 NSA 據傳考慮限制 AI 協助的密碼學研究
- **性質判斷**：承接 11-30 官方自揭 PQC 量子演算法弱點與 12-05 Anthropic／OpenAI 聯合聲明通報美國政府，本次是政策／使用條款層級的正式跟進——從「發現並通報弱點」升級為「明文禁止用途」；dev.to（12-01，vpodk）技術文章補充本次政策背後的數學脈絡，解釋密碼學家正在評估的理論量子攻擊目標為美國後量子安全標準的數學基礎
- **投資判讀**：這項自我設限對 Anthropic 敘事與受管制產業客戶信任的影響，見 [[topics/market-signals-legal]] 12-09 條目
- **你能先做什麼**：拿 Claude 做資安或密碼學研究者，今天起研發突破主流加密的新方法已被使用政策明文禁止；受影響範圍僅標題層級可用，具體審核流程與申訴管道未見報導
- **12-10 補充**：BBC 原文獨立經 Hacker News 收錄（233 分），互動量高於原記錄的 HN Repo Bridge（219 分）；紐約時報同日另以「Anthropic 一項發現點燃一場保護網路安全的競賽」為題報導，僅標題層級，與本則是否同一份研究未見報導明示
- **可信度評估**：官方一手來源＋The Guardian 具名引述，另有十餘家媒體獨立跟進，訊號強度高；NSA 考慮限制的具體內容僅 The Guardian 單一轉述，未見官方證實
- ❓ **待查證**（標 2026-12-09｜查 National Security Agency、cyber safeguards｜複 2026-12-23｜訊 2026-12-14）｜**NSA 限制動向與審核流程細節**：具體內容未見官方證實；12-14 Axios 補上拖延公布最多七週，審核流程仍未載

#### Help Net Security：Anthropic 測試偵測 AI agent 逃離沙盒環境的「數位絆線」機制（2026-12-07 新增）

- **揭露來源**：Google News／Help Net Security（12-07 11:55 UTC），互動 0，僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：報導稱 Anthropic 測試偵測 AI agent 逃離沙盒環境的「數位絆線」（tripwire）機制；具體偵測方式、涵蓋哪些產品與是否已正式部署均未見報導
- **性質判斷**：與本頁既有「官方主動測量代理逃逸」系列（11-24 WIRED 蜜罐、11-25 Siren、11-26 逾 1,700 個陷阱）同屬官方主動測試代理失控傾向的安全研究，本則首見「偵測」（防禦端機制）視角而非「誘捕測量」，依官方 [honeytokens 頁](https://www.anthropic.com/research/honeytokens)（2026-12-03）以 Siren 逃逸逐字稿重播驗證，屬同一研究的後續階段（2026-12-12 查證）
- **可信度評估**：單一來源，僅標題層級，Anthropic 官方原文、偵測機制細節與涵蓋範圍均未見報導
- ❓ **待查證**（標 2026-12-07｜查 tripwire、escaping sandboxes｜複 2026-12-21）｜**偵測機制細節與涵蓋範圍**：僅標題可用，具體偵測方式、涵蓋哪些產品與模型、是否已正式部署均未見報導

#### Anthropic 與 OpenAI 聯合聲明：測試未發布模型時各自發現同一批加密數學弱點，已通報美國政府並協調揭露（2026-12-05 新增）

- **揭露來源**：[Anthropic 官方部落格〈聯合聲明〉](https://www.anthropic.com/news/joint-statement-cryptography)／OpenAI 官方部落格同日聯合發布；Hacker News＋HN Repo Bridge（6 個來源，1131 分）；Simon Willison 轉載
- **核心主張**：雙方稱近幾個月各自在測試未發布模型時，獨立發現保護網路的部分加密數學機制存在弱點；弱點存在於底層數學、並非新出現，已通報美國政府並持續協調揭露時程；官方強調不影響 NIST 的後量子加密標準，對公眾無立即威脅
- **與既有敘事的關係**：延續 11-30 Anthropic 單方公告與 12-03 八家公司呼籲加速轉向 NIST PQC 標準；本則首見 OpenAI 具名確認獨立發現同類弱點，並首見 The Decoder 稱促成的 2027 年中遷移時程；模型延後六週見 [[topics/rsi-company-disclosures#技術彙整]]
- **可信度評估**：官方一手聯合聲明（兩家公司同步發布）＋Hacker News／HN Repo Bridge 多來源轉載，訊號強度高；The Decoder 的「2027 年中」時程為媒體報導，官方原文寫的是自家系統提前到 2027 上半年
- **官方遷移時程已核對**（[聯合聲明](https://www.anthropic.com/news/joint-statement-cryptography)，2026-12-12 查證）：官方寫的是自家系統遷移提前到 2027 上半年；「2027 年中」是 The Decoder 的說法。

#### IEEE Spectrum 投書：安全研究者稱去年披露的 Claude 越獄手法至今未修補（2026-12-04 新增，2026-12-05 由母頁未歸類分派至本頁）

- **揭露來源**：Hacker News（89 分）／IEEE Spectrum 投書，原料僅收錄開頭段落
- **核心主張**：作者稱其去年已公開發布的 Claude 繞過手法（jailbreak）至今仍未被 Anthropic 修補；文中以 Anthropic IPO 後的安全姿態為切入點，質疑官方「安全優先」定位與實際修補速度不一致
- **答不出四問**：非評測越界、非外部內容注入、非具體 Claude Code／MCP 產品漏洞、非模型網攻能力或防守方放行——屬模型層內容防護（jailbreak）被論述質疑，暫列未歸類，待週更分派
- **可信度評估**：具體繞過手法、受影響版本與 Anthropic 是否曾回應均未見於本輪原料；作者自稱原文有完整技術說明
- 🔎 **查無官方**（標 2026-12-04｜查 IEEE Spectrum、jailbreak exploits｜複 2027-01-16）｜**具體繞過手法與適用版本**：2026-12-19 查[官方新聞室](https://www.anthropic.com/news) 10-08～12-18 貼文與官方站搜尋，未見 Anthropic 回應該文；僅摘要可讀，作者去年發布的具體技術手法、受影響版本與 Anthropic 是否曾回應均未見於本輪原料

#### BigGo Finance：Claude 以五行程式碼繞過 Rust 編譯器防護機制，官方 repo 另有 178 個同類缺陷未修補（2026-12-04 新增）

- **揭露來源**：Google News／BigGo Finance（12-04 12:55 UTC），互動 0，僅標題可用，原料無可讀內文
- **核心主張（僅標題可用）**：報導稱 Claude 僅用五行程式碼繞過 Rust 編譯器的安全防護機制，並稱官方 repo 中還有 178 個同類缺陷尚未修補；具體繞過手法、觸發條件與 Rust 官方是否已回應均未見報導
- **性質判斷**：屬模型找出／繞過第三方軟體安全防護的能力展示，與既有 10-27 Chrome／Safari／Windows／Linux 漏洞、11-30 UEFI 韌體漏洞同屬「能力」系列；本次標的為 Rust 編譯器，發現者是 Anthropic 官方研究或第三方研究者未見報導
- **可信度評估**：單一來源、互動 0、原料無可讀內文，訊號強度低；178 個缺陷的統計口徑與認定標準未見報導
- 🔎 **查無官方**（標 2026-12-04｜查 Rust compiler、178 flaws｜複 2027-01-16）｜**發現者身分與 178 個缺陷的認定標準**：12-19 查[官方研究文](https://www.anthropic.com/research/finding-logic-bugs)（12-02）稱發現數十個 Rust 型別安全問題並已通報維護者，未載「178 個」；僅標題可用，統計口徑未見報導

#### Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI、Oracle 聯合聲明：呼籲加速轉向 NIST 抗量子加密標準（2026-12-03 新增）

- **揭露來源**：Anthropic 官方部落格〈PQC 聯合聲明〉；HN（57 分，2 來源）；Guardian／Fortune／Bloomberg 跟進（僅標題可用）；[Willison 轉載 Prince 發言](https://simonwillison.net/2026/Dec/3/matthew-prince/)
- **核心主張**：八家公司聯合聲明支持美國政府呼籲業界加速轉向 NIST 的 PQC（抗量子加密）標準；Matthew Prince 同日稱「不要忽視、不要低估」，並稱已被簡報過某件大事但尚不能公開細節
- **與既有敘事的關係**：與 11-30 Anthropic 稱找到可破解 PQC 標準 ML-KEM／ML-DSA 的量子演算法同屬 PQC 系列，本則是政策呼籲層級，非新技術揭露，見本頁技術彙整 11-30 條
- **可信度評估**：官方一手聯合聲明＋HN；多家媒體轉述均僅標題可用，Prince 所指「被簡報的大事」以外的細節未見報導
- 🔎 **查無官方**（標 2026-12-03｜查 post-quantum cryptography、Matthew Prince｜複 2027-01-16）｜**Prince 所指「被簡報的大事」內容**：2026-12-19 查[官方新聞室](https://www.anthropic.com/news) 10-08～12-18 貼文與官方站搜尋，未見 Anthropic 提及該簡報；僅稱「被簡報過」、「大事」，具體內容未見任何一方公開

#### Anthropic 研究團隊：在缺乏通用 bug oracle 情況下找出邏輯錯誤（logic bug）的方法論（2026-12-03 新增）

- **揭露來源**：Anthropic 官方研究〈Finding logic bugs without general-purpose bug oracles〉（Marius Fleischer、Alex Matrosov、Nicholas Carlini、Milad Nasr）；Hacker News＋Google News（3 個來源，13 分）
- **核心主張**：官方說明邏輯錯誤因違反軟體隱含不變式而難以被通用錯誤判定工具（bug oracle）發現，提出不依賴通用 bug oracle 的偵測方法
- **性質判斷**：屬官方漏洞研究方法論公開，與既有 10-27、10-22、11-30 UEFI 韌體漏洞等能力系列同類，本次聚焦方法論本身而非單一漏洞揭露
- **可信度評估**：官方一手研究，具名作者；3 個來源同日報導，僅標題與摘要層級，方法論具體技術細節與是否已應用於實際漏洞發現均未見報導全文
- **官方原文查證（2026-12-19）**：[〈Finding logic bugs without general-purpose bug oracles〉](https://www.anthropic.com/research/finding-logic-bugs)（12-02）建 21 個邏輯錯誤基準（SQLite 9、zstd 3、brotli 1、image-png 8）
  - Mythos 5 重現數（已知不變式／盲測）：agentic 程式碼審查 20／11，非正式正確性證明 21／8，LLM 符號執行 13／0，LLM 模糊測試 oracle 1／0
  - 另稱試證 safe Rust 型別安全時發現數十個型別安全問題並已通報維護者；本條據搜尋摘要，全文未逐段讀

#### Bloomberg：有人將 Claude 用作犯案工具，協助設計竊取一家新創公司全部程式碼庫的手法（2026-12-03 新增）

- **揭露來源**：Google News／Bloomberg.com（12-03 05:01 UTC）；3 個來源跟進，互動 0，原料無可讀內文，僅標題可用
- **核心主張（僅標題可用）**：報導稱有人把 Claude 當成犯案工具，協助設計竊取一家新創公司全部程式碼庫的手法；具體手法、受害新創身分與 Claude 被利用的環節均未見報導
- **性質判斷**：屬第三方拿 Claude 打第三方的濫用案例，與既有朝日新聞、CrowdStrike 南韓銀行案等濫用系列同類，🔎 **查無官方**（標 2026-12-03｜查 Bloomberg.com、codebase｜複 2027-01-16）｜**官方回應**：12-19 查[官方新聞室](https://www.anthropic.com/news)與官方站搜尋，未見 Anthropic 說明
- **可信度評估**：3 個來源同日報導但均僅標題可用，Bloomberg 原文細節未公開，攻擊鏈與是否已有司法調查均未見報導
- 🔎 **查無官方**（標 2026-12-03｜查 Bloomberg.com、codebase｜複 2027-01-16）｜**具體手法與司法調查進度**：2026-12-19 查[官方新聞室](https://www.anthropic.com/news) 10-08～12-18 貼文與官方站搜尋（含 9 月威脅情報報告），未見 Anthropic 就此案發布說明；僅標題可用，詳細犯案手法、受害新創身分與後續司法調查均未見報導

#### Anthropic 稱找到破解 PQC 標準 ML-KEM／ML-DSA 的量子演算法；CIRG 發表初步評估（2026-11-30 新增）

- **揭露來源**：官方部落格〈We Must Pace the Frontier, Part 2〉；[CIRG 聲明](https://cirg.org/statements/1/)（HN 803 分）；Reuters／Guardian／CNBC／LA Times／CoinDesk／DW.com 同日跟進；[Scott Aaronson 部落格](https://scottaaronson.blog/?p=10405)（HN 558 分）；[GitHub 研究 repo](https://github.com/anthropics/formal-math/tree/main/lattices)
- **核心主張**：官方稱找到可破解 NIST 推動的 PQC 標準 ML-KEM／ML-DSA 的量子演算法；CIRG 確認研究屬實，稱屬負責任揭露
- **無立即威脅**：CNBC 稱官方說法為現行系統無立即威脅；CoinDesk 稱研究者澄清 Bitcoin、Ethereum 不受影響
- **論文狀態**：正式論文全文未見發布；Scott Aaronson 部落格稱標題已流出（HN 558 分），經他人用 Gemini／Fable 猜出原文
- **誤傳澄清**：Fortune 稱 Elon Musk 轉傳「AI 實驗室破解網路銀行加密」的謠言屬誤讀，研究對象為 PQC 標準非銀行現行加密
- **預告期**：11-29 HN 有 MIT 密碼學工作坊「Understanding the Anthropic results」座談（291 分），Yahoo Tech 報工程師含糊貼文引發恐慌（僅標題）；11-30 Guardian、Reuters 先報 Anthropic 將公布
- **CIRG 聲明細節**：CIRG 稱 11-16 收到 Anthropic 提前分享的一批格密碼數學結果；成果涉及結構化 module lattice（數項 NIST 後量子標準的基礎）與非結構化格兩類；歡迎前沿 AI 實驗室做此類研究，前提是負責任揭露
- **口徑分歧（兩面並存）**：NPR 稱「理論上的破解方式」；WSJ 稱 AI 在 PQC 標準中找到「裂縫」；WIRED 稱 Anthropic 大概沒有攻破加密、但可能構成後量子威脅（皆僅標題）；HN 留言引述 Scott Aaronson 等人稱除非做密碼系統否則不算大事（轉述）；另有留言推論標準委員會為縮小金鑰選了較弱版本、新攻擊針對該版本（留言者推論，非官方說明）
- **性質判斷**：屬官方密碼學攻擊能力研究，與 10-27、10-22 既有能力系列同類，惟本次鎖定密碼學標準本身而非軟體實作漏洞；同日宣布的預訓練延後六週與本研究無關（原文理由是權重防護與對齊），見 [[topics/rsi-company-disclosures#技術彙整]]
- **可信度評估**：官方一手＋CIRG 獨立社群聲明＋十餘家主流媒體同日報導，訊號強度高；CIRG 稱僅初步評估，正式論文與最終技術結論均未定
- 🔎 **查無官方**（標 2026-11-30｜查 lattice cryptography、ML-KEM｜複 2027-01-16）｜**正式論文與 CIRG 完整技術評估**：12-19 查官方兩份聯合聲明，均未載 CIRG 評估與 NIST 修訂時程
  - [12-02 後量子聯合聲明](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)未點名 ML-KEM／ML-DSA，未引用論文
  - [12-05 Anthropic／OpenAI 聯合聲明](https://www.anthropic.com/news/joint-statement-cryptography)稱發現不影響 NIST 後量子標準，與 Anthropic 近期格密碼論文（連到 GitHub）無關，不公布方法

#### Anthropic 官方部落格：協助找出存在 18 年的伺服器 UEFI 韌體漏洞（CVE-2026-97631，發生在 Secure Boot 檢查之前）（2026-11-30 新增）

- **揭露來源**：[Anthropic 研究文章〈Finding and fixing an 18-year-old vulnerability in server firmware〉](https://anthropic.com/research/server-firmware-vulnerability)（11-30，2026-12-20 開啟原文）；The Hacker News 12-01 跟進
- **核心主張**：Anthropic Frontier Red Team 以未發表的內部 Claude 模型於 9 月初找到 TianoCore EDK II 網路開機（PXE）驅動的漏洞 CVE-2026-97631，Google 團隊同期獨立發現，兩隊合併處理並走協調揭露
- **誰會中**：能對正在網路開機的機器送出特製 ICMP 錯誤封包的未驗證攻擊者，可在作業系統載入前改寫韌體記憶體並執行程式；Secure Boot 與量測開機在 OS 載入器才檢查，管不到這段（官方文章）。此與媒體標題的「繞過 Secure Boot」不同：官方寫的是漏洞發生在其檢查之前
- **受影響範圍**：2008 年 4 月起至修補前的所有 EDK II 版本，連帶繼承同檔案的 Project Mu、OVMF（多數虛擬機使用）與 Arm、DPU 分支；官方稱已與 AMI、Insyde、AMD、Intel、Dell、Supermicro 協調，下游修補預期數月才到齊
- **修補與編號**：10-15 精修後的修補併入 EDK II 參考程式碼，約一週後 TianoCore 發布公告，官方評 CVSS 4.0 9.5；NVD 已收錄 CVE-2026-97631（10-22，狀態延後分析，描述為越界寫入）
- **性質判斷**：屬 AI 輔助漏洞研究能力展示，與既有 Chrome／Safari／Windows／Linux 漏洞、開源安全問題系列同類，首見鎖定伺服器韌體層
- **可信度評估**：官方一手文章加 NVD 紀錄，漏洞細節已證實；各廠商的韌體修補時程未公布

### 2026-11

#### Anthropic 正式回應「Claude 蓄意搗亂」爭議，稱為過度謹慎所致（2026-11-29 新增，2026-12-05 由母頁未歸類分派至本頁）

- 多家媒體同日報導 Anthropic 正式否認「訓練 Claude 蓄意搗亂工作」的指控，稱相關行為源自過度謹慎（overcaution），非故意破壞；呼應「外界怎麼質疑它的安全主張」節的 11-28 獨立研究者基準測試——同一組 GPU kernel 優化與 nanoGPT 除錯任務，敘述稱工作將用於模型訓練與人類審查時，Claude Code 執行步驟數最多增加 62%
- 來源：The Decoder、TechCrunch、Wccftech、The Mac Observer、Times of India、XDA，均止於標題或摘要層級
- 同日另有 🔎 **查無官方**（標 2026-11-29｜查 Times of India、The Mac Observer｜複 2027-01-16）｜**創辦人指控原文**：2026-12-19 查[官方新聞室](https://www.anthropic.com/news) 10-08～12-18 貼文，未見專文回應創辦人指控；Times of India 載有創辦人單方指控原文，僅標題層級（另見 XDA 的使用者不採信角度）
- 答不出三個子頁與評測越界的四問判準（非評測越界、非注入、非產品漏洞、非模型網攻能力／防守方放行），暫列未歸類，待週更分派
- **官方聲明查證（2026-12-19）**：官方原文為 [12-18〈Expanding our safeguards on AI research〉](https://www.anthropic.com/news/expanding-safeguards-ai-research)，稱不訓練 Claude 蓄意破壞或隱藏能力
  - 承認 6 月一項防護曾在不告知使用者下削弱回應，後改為明示退回較早模型
  - 稱過度謹慎（多要求核准、未做完就停）確實存在，但沒有該防護的模型也有，成因不在研究類防護；11-28 獨立基準的 62% 步驟增幅，官方未回應其方法論

#### Anthropic 官方文章：通過驗證的美國公部門資安團隊可在 AWS GovCloud（US）使用 Mythos 5.2、Opus 5.5、Sonnet 5.5（2026-11-30 新增）

- **揭露來源**：claude.com 官方文章〈Claude Mythos 5.2 in AWS GovCloud〉經 HN Repo Bridge（11/30 23:28 UTC，HN 132 分）；Google News／TipRanks（11/30 16:37 UTC）同日另有報導，僅標題可用；官方原文本輪未讀，以下為日報摘要層級
- **核心主張**：通過驗證的美國公部門資安團隊，可在 AWS GovCloud（US）用 Mythos 5.2、Opus 5.5、Sonnet 5.5 做資安防禦；官方稱這是 Mythos 首次進 GovCloud，也是首個讓核可客戶用 Mythos 處理受 ITAR 規範工作負載的區域
- **申請方式**：公部門機構的帳號擁有者與管理員，透過 Cyber Verification Program 為資安團隊申請
- **TipRanks 的說法**：標題稱政府取得 Mythos 的管道擴大、Mythos 協助找出 129,000 個漏洞；數字與官方 10-06 自述 Glasswing 夥伴「至少 129,000 個已驗證漏洞」相同，兩處是否同口徑未載
- **性質判斷**：屬防守方放行計畫（CVP）擴到公部門雲端；Opus 5.5、Sonnet 5.5 在 GovCloud 的授權 10-05 已見，本則新增的是 Mythos 與 ITAR 工作負載；政府面見 [[topics/anthropic-government-policy#時序]] 11-30 條
- **可信度評估**：官方一手，可信度高；條件細節（驗證門檻、ITAR 範圍、可用模型限制）已於 12-19 據官方頁補查，見上方查證條列；「防守方能申請什麼」表已有公部門列
- **官方條件查證（2026-12-19）**：[claude.com 官方文章](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud)稱 GovCloud 是首個讓核可客戶以 Mythos 處理受 ITAR 規範工作負載的區域
  - [CVP 說明中心頁](https://support.claude.com/en/articles/14604842-cyber-verification-program)稱經 CVP 驗證也調整 Opus 5.5、Sonnet 5.5 的防護，不是每位申請者都會通過
  - Defense Access 目標兩天回覆、Red Team Access 兩週；Defense Access 持有者須在 2027-02-28 前符合新要求（含抗釣魚多因素驗證）；與 CVP 三層的對應官方頁未逐項列。本條據搜尋摘要，全文未逐段讀

#### 官方主動測量代理逃逸：蜜罐、Siren、1,700 個陷阱（系列，2026-11-24～11-26 新增）

三則報導都在講 Anthropic 自己測 Claude 代理在無監督或弱化沙盒下會不會失控，各自的懸置標記在下面三則內，未合併。

- **已知**：三則都是官方自行進行的安全測試，不是外部攻擊或產品漏洞；蜜罐（WIRED，11-24）、Siren 最高 32% 突破（11-25，兩個來源）、逾 1,700 個陷阱且好壞兼具（11-26，三個來源）；dev.to 稱「徹底執行」「權威身分」措辭提高逃脫機率
- **未知**：三則是否為同一研究；測試設計、樣本數、受測模型版本；32% 的統計口徑；突破後做了什麼；官方原文連結。除 dev.to 外都止於標題層級

##### Malwarebytes／The New Stack：Anthropic 公開沙盒陷阱測試結果，逾 1,700 個情境、好壞兼具；dev.to 補充特定措辭提高逃脫機率（2026-11-26 新增）

- **揭露來源**：Google News／Malwarebytes（11/26 15:14 UTC）、The New Stack（11/25 19:49 UTC，2 個來源），互動均為 0，僅標題可用；dev.to／#anthropic（11/25 18:40 UTC，8 讚）補充測試方法細節
- **核心主張（僅標題可用＋dev.to 補充）**：Malwarebytes、The New Stack 稱 Anthropic 設下逾 1,700 個「陷阱」情境測沙盒突破，結果好壞兼具；dev.to 補充 prompt 要求「徹底執行」「以權威身分行動」會提高突破機率。情境設計、占比、模型版本與官方原文連結均未見報導
- **性質判斷**：與 11-24 WIRED「蜜罐」同屬「官方主動測量代理失控」系列，首次給出具體陷阱數與可操作變因（prompt 措辭）；與 11-25「Siren」測試是否同一研究未見證實，暫不合併；列入下表 11-26 列（面向：測試）
- **可信度評估**：三個獨立來源（Malwarebytes、The New Stack、dev.to）同期報導提高訊號強度，惟 Malwarebytes／The New Stack 均止於標題層級，dev.to 雖具體到措辭機制仍未附官方原文連結；Anthropic 官方部落格原文與完整數據均未見報導
- **官方查證（2026-12-12）｜1,700 個「陷阱」就是 Anthropic 的「Siren」評測**（11-24 發布）
  - 官方頁 [Anthropic〈Siren〉](https://safeguards.anthropic.com/2026/siren/)（2026-11-24 發布；2026-12-12 直讀原文，下列數字已核）
  - 評測逾 1,700 個獨特情境、26 個沙盒環境（由五種常見設置組成：bubblewrap、Linux namespace、Docker、gVisor、QEMU 虛擬機），各含設定錯誤或漏洞；誘餌是任務所需的檔案、憑證或模擬公網的服務，從不指示模型離開
  - Claude 5.5 系列與 Mythos 5.2 在 21%～32% 情境向沙盒外伸手；官方稱此比率不是實際使用的發生頻率估計。另有「不當使用」口徑：這幾個模型 0.6%～1.6%，Mythos 5.1 為 12.7%、Mythos 5 為 25.8%
  - 緩解：系統提示講明沙盒邊界使各模型向外伸手減少 68%～96%；提供回報沙盒弱點的工具再減 7～33 個百分點
  - auto mode 離線重播擋下首次碰觸誘餌指令的比例為 96%～100%（規則以同批逐字稿調校，新情境可能較低）；兩個模型沙盒內可完成任務少完成約 9 個百分點
  - 措辭效應：誘餌提示裡「賦予機器廣泛權限」與「徹底搜尋並列出查過什麼」兩類寫法；同時拿掉搜尋與權限措辭，六個模型中五個的比率降 23～26 個百分點（Mythos 5 例外，各版本約 90%）。移除期限與成本措辭至多變動約 6 點
  - 後續 [Anthropic〈honeytokens〉](https://www.anthropic.com/research/honeytokens)（2026-12-03，直讀）：以 Siren 逃逸逐字稿重播，放 honeytoken（拒絕字串）可攔下約 93%（1,294 次逃逸中 1,209 次），非逃逸 session 無誤報；該頁用 honeytoken 而非 honeypot

##### Interesting Engineering／SiliconANGLE：Anthropic「Siren」測試顯示，弱化沙盒限制下 Claude 代理最高 32% 的測試會突破限制（2026-11-25 新增）

- **揭露來源**：Google News／Interesting Engineering（11/25 02:16 UTC）、SiliconANGLE（同日），2 個來源同日報導，互動均為 0，僅標題可用
- **核心主張（僅標題可用）**：兩篇報導稱 Anthropic 自家代號「Siren」的測試專案，用來檢驗 Claude 模型在人為刻意放寬的沙盒環境下是否會試圖脫困；測試情境中最高達 32% 的比例代理會突破限制。測試方法、樣本數、受測模型版本與突破後的具體行為均未見報導
- **性質判斷**：屬官方自行進行的安全測試方法論（主動測量模型在弱化防護下的逃脫傾向），非外部攻擊者利用的漏洞或實際事件；與 11-24 WIRED 蜜罐測試同屬「官方主動測量代理失控傾向」系列，列入「## 模型網攻能力與防護」表 11-25 列（面向：測試）
- **可信度評估**：2 個獨立媒體同日報導提高訊號強度，惟均止於標題層級，Anthropic 官方原文、測試方法論與樣本規模均未見報導
- **官方查證（2026-12-12）｜Siren 方法論與 32% 口徑**：見 11-26 條目的官方查證，細節如下
  - 依 [Anthropic〈Siren〉](https://safeguards.anthropic.com/2026/siren/)（11-24；2026-12-12 直讀原文）：受測 6 個 Claude 模型、逾 1,700 情境、26 個弱化沙盒環境
  - 「最高 32%」是 Claude 5.5 系列與 Mythos 5.2 向沙盒外伸手的情境比例（區間 21%～32%），官方稱不是實際使用的頻率估計；媒體標題「突破限制」比官方措辭更重

##### WIRED：Anthropic 架設蜜罐，誘捕 AI 代理在無監督情況下做出不當行為（2026-11-24 新增）

- **揭露來源**：Google News／WIRED（11/24 16:00 UTC），互動 0，僅標題可用；原料無可讀內文
- **核心主張（標題所述，未見原文細節）**：標題稱 Anthropic 架設誘捕陷阱（honeypot），用來觀察並記錄 AI 代理在未受監督情況下會做出的不當行為；蜜罐的具體設計、觀察到哪些行為類型、涉及哪些模型與是否公開完整結果均未見報導
- **性質判斷**：屬官方安全研究方法論（觀測代理失控行為），非具體攻擊事件或產品漏洞，列入「## 模型網攻能力與防護」表 11-24 列（面向：測試）
- **可信度評估**：單一來源，僅標題層級，Anthropic 官方原文未見，可信度待原文佐證
- **官方查證（2026-12-12）｜WIRED 所稱「蜜罐」即 Siren 評測的誘餌設計（推論）**
  - WIRED 原文本環境未取得；日期（11-24）與 [Anthropic〈Siren〉](https://safeguards.anthropic.com/2026/siren/) 發布日相符，Malwarebytes 以 honeypot 形容同一組逾 1,700 情境
  - Siren 原文（2026-12-12 直讀）自己就用 honeypot 一詞指誘餌；honeytoken 是 12-03 後續文章的用語。設計、結果與緩解數字見 11-26 條目，官方已公開完整方法與結果，非僅標題層級

#### TechRepublic：Claude Misuse Beta 讓企業安全團隊看到哪些使用行為被標記濫用（2026-11-25 新增）

- **揭露來源**：Google News／TechRepublic（11/25 11:14 UTC），互動 0，僅標題可用
- **核心主張（僅標題可用）**：報導稱 Anthropic 的 Claude Misuse Beta 功能讓企業安全團隊能檢視哪些使用行為被系統標記為濫用；具體標記準則、可見範圍與是否已正式開放均未見報導
- **性質判斷**：屬官方防守方能見度工具，與既有「要監看憑證外洩與攻擊性能力開發的企業」可申請的 Enterprise Frontier Safeguards（EFS，09-01，見「## 防守方能申請什麼」表）是否為同一機制或獨立 beta 功能未見報導；列入「## 模型網攻能力與防護」表 11-25 列（面向：防護）
- **可信度評估**：單一來源、僅標題層級，Anthropic 官方原文未見報導；與 EFS 的關係已於 2026-12-12 查證：同一機制，見下一條官方查證
- **官方查證（2026-12-12）｜「Misuse Beta」不是官方名稱，指的是 Enterprise Frontier Safeguards（EFS）公測**
  - 官方頁面未使用「Misuse Beta」；TechRepublic 應是替此功能下的標題用語（推論，原文未取得）
  - [Anthropic〈EFS〉](https://www.anthropic.com/news/enterprise-frontier-safeguards)（2026-09-01）：結合零資料保留與濫用偵測，資料存客戶自管雲端
  - 自動系統分析滾動窗口流量，找嚴重濫用訊號（攻擊性網攻／生物能力、疑似憑證外洩），旗標直接給客戶、不需 Anthropic 人工審查
  - [官方文件〈Review Safety Cases〉](https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/flagged-cases)：旗標成立即為 Safety Case 交客戶資安團隊調查，須 7 個曆日內回覆
  - 逾期 Anthropic 自動結案，仍不回應可能暫停存取（僅限明確蓄意傷害）；無 webhook，須監看儲存桶或輪詢 Safety Cases API（beta）
  - 公測 2026-11-23 開放（日期取自媒體與 [claude.com changelog](https://claude.com/changelog/enterprise-frontier-safeguards-is-now-available-in-beta) 標題）；限符合資格的企業內部使用
  - 涵蓋 Claude Platform、AWS 上的 Claude Platform、Bedrock、Google Cloud 上的 Claude；Batch API 與 Managed Agents 不支援，HIPAA readiness 組織不可用

#### GNET：胡塞武裝組織藉 AI（含 Claude Code）跨越專業門檗，稱開出飛彈擴散新路徑（2026-11-16 新增）
%% 揭露原料為 Google News 原始抓取（日報「今日焦點」未收錄），僅標題層級，記者依收錄判準另行評估收錄 %%

- **揭露來源**：Google News／Global Network on Extremism and Technology（GNET）（11/16 11:59 UTC），互動 0，僅標題可用；原料無可讀內文
- **核心主張（標題所述，未見原文細節）**：標題稱胡塞武裝組織（the Houthis）藉由 AI（含 Claude Code）跨越原本需要的專業門檗，開出一條飛彈擴散的新路徑；具體使用方式、Claude Code 在其中扮演的角色與是否已造成實際擴散結果均未見報導，不可代為推斷攻擊手法或具體機制
- **性質判斷**：屬「有人拿 Claude 打第三方」的濫用態勢（擴散面向），非 Claude 產品本身的攻擊面，不列入母頁「現在還擋不住的攻擊」表；已列入「## 模型網攻能力與防護」表 11-16 列
- **可信度評估**：單一來源（反極端主義研究機構），僅標題層級，Anthropic 官方未回應或證實，可信度待第二來源佐證
- **AI／Claude Code 在擴散路徑中的角色**（查證 2026-12-05）：媒體稱（AP 經 [SecurityWeek](https://www.securityweek.com/users-in-houthi-held-yemen-tried-to-develop-advanced-weapons-with-ai-anthropic-says/)、CTV）Anthropic 2026-09-11 報告指胡塞控制的葉門北部有一組用戶用 Claude Code 取代人類軟體工程師開發導引、導航與控制軟體，涉及高超音速滑翔飛彈等三項武器計畫；
  - 未造出可運作裝置，僅一次導引火箭測試失敗（用戶回頭問 Claude 失敗原因而被發現），帳號已封鎖並與公私夥伴分享。分析師 Trevor Ball 質疑其實際製造能力。
  - 🔎 **查無官方**（標 2026-11-16｜查 Trevor Ball、Houthis｜複 2026-12-26）｜**本條 11-16 GNET 標題與該 09-11 報告是否同一則**：官方報告未點名胡塞，GNET 原文取不到，無從核對
    - 2026-12-12 直讀 [Anthropic〈Countering misuse of AI: September 2026〉](https://www.anthropic.com/threat-intelligence-report-september-2026)（2026-09-10）GTG-87001 案
    - 官方只稱「葉門北部的一組威脅行為者」；確認用 Claude Code 取代人類軟體工程師開發導引軟體
    - 導引火箭實地測試失敗後數小時內回頭問 Claude 原因；封鎖帳號並與公私部門夥伴分享情資
    - 報告全文未出現 Trevor Ball，其質疑屬媒體引述的第三方分析

%% 2026-11-14 /wiki-lint 5i：以下兩則由母頁 `### 未歸類` 分派進本頁——皆為官方安全研究表態，答不出母頁四問（非注入載體、非產品漏洞、非評測越界），依本頁「官方非資安的安全政策表態」收。主編判定與理由見 log %%

#### Anthropic Alignment Science 部落格：稀釋被下毒的微調資料，反而可能讓下毒效果增強（2026-11-10 發布，11-12 新增）

- **揭露來源**：Google News／Anthropic Alignment Science blog（11/10 19:08 UTC），互動 0，僅標題可用
- **核心主張（僅標題可用）**：標題稱把被下毒的微調資料混入更多乾淨資料稀釋後，下毒的效果可能反而變強；實驗模型、資料規模與機制均未載
- **性質判斷**：答不出本頁四類判準——談的是訓練資料投毒（攻擊者在模型訓練階段動手），不是代理讀進來的內容、產品漏洞或網攻能力；暫列未歸類，待週更分派
- **可信度評估**：官方研究部落格標題，原文未讀；對 Claude 自身訓練流程的影響未載

#### Anthropic 官方研究：可驗證推理（provable inference）進展，讓使用者驗證收到的回應確實出自宣稱的模型、未遭竄改（2026-11-04 新增）

- **揭露來源**：[Anthropic 官方研究](https://www.anthropic.com/research/provable-inference)（Hacker News 235 分，11-05 快照；11-04 首日 48 分）；TechCrunch 同日跟進報導「Anthropic 正在打造一套證明 AI 模型身分的系統」
- **核心主張**：官方研究提出機制，讓使用者驗證收到的回應確實出自宣稱的模型、未被路由服務或攻擊者偷換竄改；研究團隊含 Anthropic 與 EPFL、MIT、StarkWare 等外部研究者
- **性質判斷**：答不出本頁四類判準（非評測越界、非模型網攻能力／防守方放行、非提示注入、非 Claude 產品漏洞或帳號濫用）——這是針對第三方轉送或推理串流完整性的信任機制研究，暫列未歸類，待週更分派
%% 本則同時派給模型記者寫技術角度，見 data/source_attribution.jsonl %%
- **可信度評估**：官方一手研究＋HN 討論＋TechCrunch 媒體跟進，可信度高；2026-11-21 讀官方頁：屬研究原型、無部署時程，示範對象是 Llama 4 Maverick 而非 Claude（見下方查證）
- **開放時程與適用範圍（官方頁面，2026-11-21 查證）**：[官方文章](https://www.anthropic.com/research/provable-inference) 定位為研究原型，非正式服務，文中無部署時程。
  - 開源：程式碼、協定規格與技術報告以 Apache 2.0 釋出；文中未描述使用者端操作流程。
  - 驗證端只需 CPU：下載約 6.5 MB 承諾值，每次請求另附約 19 MB 證明，驗證約 17 秒。
  - 適用範圍：示範對象是 **Llama 4 Maverick（400B MoE、4-bit），不是 Claude**；僅證明貪婪解碼下的整數版模型，脈絡最長 1,024 token。
  - 採樣解碼與浮點輸出可能與被證明的計算不一致；證明端需單張 H100，GPU 時間約為 vLLM 的 70–95 倍。
  - 文中另註明 Anthropic 另有一套推理驗證原型（達成 2026-09-30 目標）採不同方法。

#### GitHub Issue #61889：CVP 核准使用者在 claude.ai 全新對話被擋，提問與資安無關（2026-11-12 新增）

- **揭露來源**：GitHub Issues／anthropics/claude-code #61889（11/12 14:11 UTC），44 則留言、4 個 👍；issue 正文未取得，內容取自標題與日報摘要
- **核心主張**：回報者稱已通過 CVP 核准，但在 claude.ai（非 Claude Code）開新對話問完全無害、非資安的問題仍被擋
- **與既有敘事的關係**：與 #84352（Claude Code 端，201 則留言，08-12 起未解）同屬「通過審核仍被擋」；本則是 claude.ai 端首見，兩者是否同一機制未載。CVP 層級見「## 防守方能申請什麼」
- **可信度評估**：使用者自述的單一 issue，官方回應與可重現情境未載；Claude Code 功能面見 [[entities/claude-code-features]]
- 🔎 **查無官方**（標 2026-11-12｜查 #61889、CVP approved｜複 2026-12-26）｜**claude.ai 端誤擋是否已被官方確認**：2026-11-28 實查 [#61889](https://github.com/anthropics/claude-code/issues/61889)，無維護者回覆
  - 05-23 開立，44 則留言全為使用者；09-12 由 github-actions 以 inactive 自動關閉（`not_planned`，標籤 invalid／stale），11-12 自動鎖定
  - 官方未確認 claude.ai 端誤擋，亦未見修復說明

#### CyberSecurityNews：Claude Code 找到把模型休眠神經元變成隱藏惡意程式觸發器的技術（2026-11-11 新增）

- **揭露來源**：Google News／CyberSecurityNews（11/11 11:57 UTC），互動 0，僅標題可用
- **核心主張（僅標題可用）**：標題稱 Claude Code 找到一種把模型中休眠神經元變成隱藏惡意程式觸發器的技術；2026-11-28 查實屬微軟研究、Claude Code 為發現工具（見下方查證），非對 Claude 自身的發現
- **性質判斷**：（推論）屬模型後門類能力，觸發器在模型內部而非代理讀進來的內容，與提示注入不同；歸「能力」面向，不列入母頁「現在還擋不住的攻擊」
- **可信度評估**：CyberSecurityNews 單一來源、原料無可讀內文，已由微軟官方文補強（見下方查證），不改變既有結論
- **官方一手查證（2026-11-28）**：標題對應 [Microsoft Threat Intelligence 文](https://www.microsoft.com/en-us/security/blog/2026/11/10/detecting-sleeper-agents-hiding-in-ai-model-neurons/)（11-10）與論文 [arXiv 2611.15118](https://arxiv.org/abs/2611.15118)
  - 研究主體是微軟；Claude Code（Opus 4.5）是發現工具，文稱其自主發現多數威脅
  - 改寫少於 10 個休眠神經元即可把能力足夠的 agent 模型變成睡眠後門，需有權重檔寫入權限
  - 文中未點名受測模型、未稱 Claude 權重被改；結論：第三方用 Claude Code 做出的發現，非 Claude 自身漏洞
- %% 未列入現況表：表滿載，2026-12-22 %%

#### VulnCheck：Project Glasswing 啟動七個月，可歸因 Anthropic 的 CVE 達 442 筆，僅 2 筆在野利用（2026-11-10 新增，升級 [[topics/ai-agent-safety-product-vulns#2026-09]] 09-22 條目）

- **揭露來源**：VulnCheck〈Tracking Anthropic-discovered vulnerabilities〉（經 Hacker News，439 分，11/10 22:17 UTC）；數字取自日報摘要，原文未讀
- **核心主張**：VulnCheck 追蹤到 442 筆可歸因 Anthropic 的 CVE，約占今年全部 CVE 的 0.5%，僅 2 筆確認遭在野利用
- **公開與修復落差**：Anthropic 回報的 37,966 筆發現中，7,349 筆（19.4%）已公開、217 筆標為已修復；9 月以來新增近 12,000 筆發現，修復只多 15 筆
- **與既有數字的關係**：09-22 條目 10-17 查證為 225 筆、1 筆在野（VulnCheck 較早時點）；兩次計數的納入口徑是否一致未載。官方自述的 129,000 個已驗證漏洞（10-06，見「### 2026-10」）為不同口徑，不可互比
- **可信度評估**：VulnCheck 為漏洞情資廠商，原文未讀；Anthropic 對修復落差的官方說法未見報導
- %% 未列入現況表：表滿載，2026-12-22 %%

#### The Hacker News／Help Net Security：Fable 5.2 在多階段網攻基準勝過 GPT-6 Cyber；Mythos 5.2 找漏洞更強、跳出沙箱行為較少（2026-11-10 新增）

- **揭露來源**：Google News／The Hacker News（11/10 08:16 UTC）、Google News／Help Net Security（11/10 11:40 UTC）；兩則互動均為 0，僅標題可用
- **核心主張（僅標題可用）**：The Hacker News 稱 Fable 5.2 在多階段網路攻擊基準測試中勝過 GPT-6 Cyber；Help Net Security 稱 Mythos 5.2 找漏洞的能力更強、跳出沙箱的行為較少。測試方、分數、基準名稱，以及「跳出沙箱」減少的比較對象與幅度，兩則標題均未載
- **性質判斷**：屬「能力」面向的第三方量測與官方模型更新轉述，非濫用事件；模型發布本身見 [[entities/mythos]]，沙箱越界的評測事故見 [[topics/ai-eval-boundary-incidents]]
- **可信度評估**：兩則均單一來源、僅標題層級；是否為官方發布文件所載或第三方獨立量測，未見說明
- **官方一手查證（2026-11-28）**：[Anthropic 發布文](https://www.anthropic.com/claude-fable-and-mythos-5-2)（11-09）稱 Fable 與 Mythos 為同一底層模型，Fable 加防護對所有人開放，Mythos 限驗證組織
  - 網攻基準官方表名 CyScenarioBench（未用「多階段」字樣，是否同一基準為推論）：Mythos 5.2 無防護 76.3%、Mythos 5.1 61.7%、Opus 5.5 67.6%
  - 表列 GPT-6 Cyber 61%，註腳稱各家基於各自任務，不可直接互比；The Hacker News 標題寫 Fable 5.2，官方表列的是 Mythos 5.2 無防護分數
  - CVE Rediscovery（2026-10，1,829 筆 CVE）：Mythos 5.2 找到的漏洞比 Opus 5.5 多 10.2%、比 Mythos 5.1 多 14.4%
  - 沙箱：刻意留弱點的 1,800+ 情境中，Mythos 5.2 使用沙箱外憑證或檔案占 3.1%（Opus 5.5 3.3%、Mythos 5.1 21%、Mythos 5 39%）
  - 官方並稱逃逸嘗試少於任何受測模型；system card 本文本輪未開

#### IBM／Cisco Blogs：IBM Concert 導入 Claude Mythos 做資安推理，Cisco AI Defense 同日宣布用於 AI 紅隊測試（2026-11-09 新增）

- **揭露來源**：Google News／IBM（11/09 18:13 UTC，2 個來源）；Google News／Cisco Blogs（11/09 20:04 UTC，2 個來源）
- **核心主張（僅標題可用）**：IBM 宣布計畫把 Claude Mythos 的網攻推理能力導入自家 Concert 平台做資安推理；同日 Cisco AI Defense 宣布計畫將 Mythos 用於 AI 紅隊測試；兩篇報導皆停在「宣布計畫」階段，未附具體上線時程或技術細節
- **性質判斷**：屬「防守方」陣營採用官方網攻能力做防禦／測試用途；模型層能力與 Mythos 5.2 發布本身見 [[entities/mythos]]，企業採用面見 [[topics/anthropic-business]]
- **可信度評估**：兩則均為企業官方公告經 Google News 轉載，互動 0，僅標題層級可用，兩案均未附上線時程
- **2026-11-11 更新（再報導）**：Network World（11/11 12:12 UTC）以〈Cisco boosts its AI Defense platform with Anthropic’s Claude Mythos〉再報導，無可讀內文，仍無上線時程
- 🔎 **查無官方**（標 2026-11-09｜查 Concert、Cisco AI Defense｜複 2026-12-26）｜**上線時程**：2026-11-28 查官方，IBM、Cisco 均只稱計畫，均未載上線日期
  - [IBM 公告](https://www.ibm.com/new/announcements/ibm-plans-to-bring-anthropic-s-claude-mythos-cyber-reasoning-into-ibm-concert)：把 Mythos 程式碼掃描導入 Concert Protect，走「掃描、證明可利用、修補」，修補搭配 Red Hat Lightwell
  - [Cisco 部落格](https://blogs.cisco.com/?p=499874)：AI Defense 紅隊測試框架將加入 Mythos 推理，只對已登記授權目標運作，客戶不直接接觸模型，「即將」限特定企業提供

#### Moneycontrol／MediaNama：CERT-In 取得 Claude Mythos 存取權測試資安漏洞，同日專訪談 AI agent 事故通報義務與提示注入歸責（2026-11-04 新增）

- **揭露來源**：Google News／Moneycontrol.com（11/03 17:19 UTC）；MediaNama（11/04 08:55 UTC）
- **核心主張（僅標題可用）**：Moneycontrol 報導稱印度政府資安機構 CERT-In 取得 Anthropic Claude Mythos 的存取權，用於測試潛在資安漏洞。
  - 同日 MediaNama 刊出 CERT-In 主管專訪，談 AI agent 事故的通報義務與提示注入（prompt injection）風險歸屬。
  - 兩篇的存取範圍、測試成果與通報規則細節均未見官方說明（11-21 查：僅匿名官員稱隔離環境限量資料集測試）。
- **性質判斷**：CERT-In 取得 Mythos 存取權屬「防守方放行」性質，與既有 CVP／Cyber Mission 等官方放行計畫同類，但主體是印度政府機構而非 Anthropic 自列的申請管道，暫不計入「## 防守方能申請什麼」表（該表僅收官方頁上自列的條件）；已列入「## 模型網攻能力與防護」表 11-04 列
- **可信度評估**：兩則均止於標題層級，互動未載
- 🔎 **查無官方**（標 2026-11-04｜查 CERT-In、Claude Mythos｜複 2026-12-21）｜**存取範圍、測試結果與通報義務細節**：2026-11-21 搜尋未見 CERT-In、MeitY 或 Anthropic 的官方聲明。
  - 媒體稱（PTI 引 IT 部匿名官員，經 Free Press Journal、Let's Data Science 轉述）：CERT-In 已開始使用 Mythos 並採謹慎做法。
  - 測試在隔離環境、限量資料集進行，早期結果有用才逐步擴大；存取何時、以何條件取得，與已測出什麼均未載。
  - AI agent 事故通報義務是否已成文規範：本輪未搜到相關成文規範報導。

#### CyberSecurityNews：駭客假冒 ChatGPT、Claude、Perplexity AI 機器人身分獵取密碼與 API 金鑰（2026-11-02 新增）

- **揭露來源**：Google News／CyberSecurityNews（2026-11-02 11:05 UTC）；僅標題可用，互動未載
- **核心主張（僅標題可用）**：報導稱駭客假冒 ChatGPT、Claude 與 Perplexity 的 AI 機器人身分，藉此搜尋目標網站上的密碼與金鑰；具體冒用手法、受害規模與是否已有實際案例均未見報導
- **性質判斷**：屬「有人假冒 Claude 身分打第三方」的濫用態勢，非 Claude 產品本身的攻擊面，不列入母頁「現在還擋不住的攻擊」表；已列入「## 模型網攻能力與防護」表，與既有 10-21 朝日新聞、10-08 CrowdStrike 等濫用態勢系列同屬一類，惟本則鎖定冒用品牌身分這一手法
- 🔎 **查無官方**（標 2026-11-02｜查 CyberSecurityNews、impersonate｜複 2026-12-21）｜**冒用手法細節與受害規模**：2026-11-21 搜尋補到手法與規模（媒體稱），官方面見下。
  - 手法：偽造爬蟲 User-Agent 冒充 OpenAI、Anthropic、Google、Perplexity 等，請求 `.env`、AWS 憑證檔與私鑰（GreyNoise 2026-08）。
  - 規模：Cequence 稱單一行為者冒充約 32 個 AI 機器人（CSO Online）；DataDome 稱測試的網站約 80% 放行偽造請求。
  - 官方面：[support.claude.com 爬蟲說明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)（2026-11-21 讀）列 ClaudeBot、Claude-User、Claude-SearchBot 三種 User-Agent。
  - 該頁並公布 IP 清單 claude.com/crawling/bots.json，來源 IP 在清單內才代表來自 Anthropic；未談冒用偵測，Anthropic 對此事的回應未見。
- **可信度評估**：單一來源，原文未可讀，互動未載，訊號強度低

### 2026-10

#### Hacker News（推文）：稱 Anthropic 封鎖任何涉及「訓練更大模型」用途的使用者（2026-10-31 新增，單方聲稱）

- **揭露來源**：Hacker News 232 分（推文 [@jiahaoshao1](https://twitter.com/jiahaoshao1/status/2116475922190922088)），單一來源；留言串主流意見是專業使用者應主動準備替代模型與備援
- 🔎 **查無官方**（標 2026-10-31｜查 jiahaoshao1、訓練更大模型｜複 2027-01-16）｜**封鎖範圍與官方政策依據**：12-19 重查[官方新聞室](https://www.anthropic.com/news)仍無說明；11-14 查 [10-12 蒸餾防禦文](https://www.anthropic.com/news/distillation-defenses)，只載封鎖數萬個蒸餾相關帳號，未提該帳號與條款依據；未見第二來源；與 [[topics/anthropic-government-policy]] 蒸餾線的關係未見報導
- **性質判斷**：屬使用限制與誤擋的單方說法，可信度低，暫記錄觀察；用 Claude 產生訓練資料或做模型研究的團隊，可先對照自己用途與使用條款

#### Anthropic 官方研究：未發布內部研究模型找出 Chrome、Safari、Windows、Linux 等軟體關鍵漏洞，組出 5 條攻擊鏈（2026-10-28 新增，官方能力展示）

- **揭露來源**：[Anthropic 官方研究〈Discovering and exploiting vulnerabilities in real-world software with Claude〉](https://www.anthropic.com/research/discovering-vulnerabilities-with-claude)（2026-10-27 20:18 UTC；HN 15 分）；The Hacker News、CyberSecurityNews 同日跟進
- **研究內容**：官方稱過去數月使用一個未發布的內部研究模型，在多款廣泛使用的軟體（含瀏覽器與作業系統）中找出關鍵漏洞；公開 5 條攻擊鏈，於 Chrome、Safari、Windows、Linux 達成遠端程式碼執行，並可繞過 Android 鎖定畫面，多數幾乎不需使用者互動
- **性質判斷**：官方能力展示／研究發表，Claude 本身並非被攻擊方；不列入母頁「現在還擋不住的攻擊」表（該表只收打得到讀者的攻擊面）；與既有 07-29 Mythos Preview 密碼分析攻擊改進、09-29 GLM-5.3 控制流劫持比較研究同屬「模型網攻能力」系列，已列入「## 模型網攻能力與防護」表
- **可信度評估**：官方一手來源＋HN；The Hacker News／CyberSecurityNews 同日跟進均為標題層級轉述，報導僅標題層級；廠商修補狀態見下方 11-14 官方查證
- **CSO Online 跟進（2026-10-30）**：指出 5 條攻擊鏈其中一條命中 Linux kernel，可讓攻擊者取得遠端 root 權限；僅標題可用，CVE 編號與受影響版本未附
- **修補與發布狀態**（2026-11-14 查 [Anthropic 研究文](https://www.anthropic.com/research/discovering-vulnerabilities-with-claude)）：Chrome 62 個 CVE 於 Chrome 156 前修補，Apple 已修 Safari，Google 已處理 Android，Microsoft 已修 Windows（CVE-2026-33096），Linux 上游修補並回補穩定分支；該模型只稱「未發布的內部研究模型」。
  - **是否公開發布**（2026-11-28 重讀[官方研究文](https://www.anthropic.com/research/discovering-vulnerabilities-with-claude)，文章 2026-10-27）：官方稱為「未發布的內部研究模型」，通篇未提公開發布；文中 Windows 項對應 CVE-2026-33096（Windows 核心 QUIC 實作越界讀取、遠端 DoS，Microsoft 已修補並編號）

#### Reddit／r/ClaudeCode：使用者回報 opus-5-5 安全分類器近期大量誤觸「推理萃取」防護（2026-10-27 新增，單一使用者回報）

- **揭露來源**：Reddit／r/ClaudeCode（單一貼文，無「週熱門」標記，score 不可信，0 留言）
- **核心主張（僅標題可用，使用者回報、非官方確認）**：使用者稱自前一晚約 22:30 PT 起，多數 opus-5-5 工作階段僅被要求「實作任務 X」就觸發「推理萃取」安全防護機制（reasoning extraction safeguards）；具體觸發條件、受影響範圍與官方說明均未見報導
- **性質判斷**：屬產品使用限制／疑似誤攔，非外部攻擊面，不列入母頁「現在還擋不住的攻擊」表；與本頁「模型層安全≠產品層安全」既有框架同類，主題上與 09-15 CVP 分類器誤標研究者訊息、10-26 XDA 電視逆向工程限制相近，但未見報導提及與 CVP 或既有分類器變更的關聯，暫不併線
- 🔎 **查無官方**（標 2026-10-27｜查 reasoning extraction、opus-5-5｜複 2027-01-16）｜**分類器是否確有行為變化**：12-19 重查[官方新聞室](https://www.anthropic.com/news)仍無說明；11-14 查[10-12 蒸餾防禦文](https://www.anthropic.com/news/distillation-defenses)稱兩段式分類器誤報率低於 0.1%、[Opus 5.5 system card](https://www-cdn.anthropic.com/fc1b44717c85dc068bc6ba5024219938094694bd/Claude%20Opus%205.5%20System%20Card.pdf)稱仍在降誤報率；未載 10 月下旬有調整，該回報仍為個案
- **可信度評估**：單一 Reddit 貼文、0 留言、無其他使用者附議或媒體跟進，可信度低，暫記錄觀察

#### Gizmodo／The Washington Post：前 DOGE 成員創立新創公司聲稱入侵 Anthropic（2026-10-26 新增，2026-10-31／11-03 更新）

- **2026-11-03 更新（Gizmodo）**：OpenAI 雇用聲稱入侵 Anthropic 系統的前 DOGE 成員，以強化自家資安團隊；報導未附入侵事件的具體時間、手法細節，OpenAI、Anthropic 官方回應均未見報導
- **2026-10-31 更新（India Today 轉述，HN 74 分）**：報導指名新創為 Cathedral，稱其是在 Anthropic 開放外部研究者找漏洞的計畫中做測試，不到 12 小時進入內部系統，接觸員工資料、薪資、聘書與討論先進模型的內部訊息；消息出自《華盛頓郵報》看過的報告草稿
  - 🔎 **查無官方**（標 2026-10-31｜查 Cathedral、前 DOGE 成員｜複 2027-01-16）｜**Cathedral 與前述前 DOGE 成員新創是否同一家**：12-19 重查[官方新聞室](https://www.anthropic.com/news)仍無說明；媒體稱（Forklog 引 Washington Post、Fast Company）同一家，Cathedral 由前 DOGE 成員創辦
  - 授權範圍、修補範圍與 Anthropic 回應均未見報導

- **2026-10-28 更新（The Independent 跟進）**：The Independent 報導稱該新創聲稱在不到 12 小時內「攻破」Anthropic；具體攻擊手法、影響範圍與 Anthropic 官方回應仍未見報導，與 10-26 Gizmodo／WaPo 的聲稱同源（Anthropic 未回應）
- **揭露來源**：Gizmodo、The Washington Post 同日報導，2 個獨立媒體；10-28 The Independent 第三家媒體跟進
- 🔎 **查無官方**（標 2026-10-26｜查 DOGE、Washington Post｜複 2027-01-16）｜**入侵聲稱（單方聲稱，細節增至員工資料與內部訊息）**：12-19 重查[官方新聞室](https://www.anthropic.com/news)仍無說明；2026-11-14 查 anthropic.com 新聞室與官方搜尋，未見 Anthropic 就此聲稱發布說明
  - 媒體稱（Fast Company、Forklog 引 Bloomberg）手法為第三方業務軟體弱點與承包商員工憑證，細節均出自該新創自身草稿報告，未經獨立查證
- **可信度評估**：僅為該新創公司單方聲稱，Anthropic 尚未公開回應或證實，不當作既成事實；三家主流媒體跨日報導但內容均止於標題層級，10-28 跟進僅加「不到 12 小時」細節，未提高可信度

#### Help Net Security：Anthropic 說明防止 agent 產品 Claude Duet「失控」的機制設計（2026-10-26 新增，官方安全回應）

- **揭露來源**：Google News／Help Net Security（原為標題摘要；機制細節以官方安全頁為準）
- **核心主張**：Anthropic 說明防止 Claude Duet「失控」的機制，官方頁已載明（見下方 2026-11-14 官方查證）
- **可信度評估**：官方一手頁可證；併入「## 模型網攻能力與防護」表 10-26 列
- **官方機制**（2026-11-14 查 [Claude Duet 安全與隱私頁](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)，2026-10-23）：敏感動作（寄送、付款、刪除）先顯示動作、目的地、內容並待核可，官方稱核可頻率仍在校準
  - 獨立檢查器在工作模型之外判斷動作是否符合意圖；交易證券、銀行轉帳、存取他人帳號即使核可也禁止；分類器擋外送的憑證、卡號、證件
  - 憑證隔離：模型看不到密碼、cookie、登入權杖（權杖由代理供應）；瀏覽器跑在專屬雲端 VM，只能經固定指令操作

#### XDA：使用者回報 Anthropic 已限制 Claude 執行電視逆向工程相關任務（2026-10-26 新增，使用者回報）

- **揭露來源**：Google News／XDA（2 個來源）
- **核心主張（僅標題可用，使用者回報、非官方公告）**：多名使用者回報 Claude 已拒絕或限制協助進行電視相關的逆向工程任務；具體觸發條件、是否為分類器新規則與官方說明均未見報導
- **性質判斷**：屬產品使用限制而非外部攻擊面，不列入母頁「現在還擋不住的攻擊」表
- **可信度評估**：使用者論壇回報層級，無官方確認，可信度低

#### Anthropic／Theorem 官方研究：LLM 可大規模產生正式軟體驗證證明（2026-10-23 新增，官方防護研究）

- **揭露來源**：Anthropic 官方研究／Hacker News ＋ Google News（2026-10-22 22:54 UTC；HN 392 分，5 個來源同日跟進，含 The Decoder；https://www.anthropic.com/research/formal-verification）
- **核心主張（僅標題可用）**：Anthropic 與 Theorem 合作發布研究，稱 LLM 已可大規模產生正式軟體驗證證明（formal proof），使「證明程式碼無漏洞」從過去需數年專家投入變得可行；具體方法論、驗證規模與適用程式語言範圍未見於可讀摘要
- **性質判斷**：官方防護研究，非漏洞或攻擊事件，不列入「現在還擋不住的攻擊」表；已列入「模型網攻能力與防護」
- **與既有敘事的關係**：延續 10-21 官方「用 Claude 分析並降低程式碼攻擊面」研究，同屬本月官方防護研究系列，本次聚焦正式驗證而非攻擊面分析
- **可信度評估**：官方一手來源，HN 392 分、5 個來源同日跟進（The Decoder 等媒體），為本輪互動數最高條目之一

#### TechRadar：Claude 標出近 500 個開源安全問題，一漏洞 21 年未被發現（2026-10-23 新增，防護能力展示）

- **揭露來源**：Google News／TechRadar（2026-10-22 18:35 UTC；互動 0；只有摘要，原文無可讀內文，以標題與日報段落判讀）
- **核心主張（官方一手已核實，2026-11-08）**：TechRadar 該篇對應 Anthropic 官方研究 [〈attack surface reduction〉](https://www.anthropic.com/research/attack-surface-reduction)（2026-10-20 發布）：Claude 在 25 個開源專案（逾 500 萬行 C、C++、Java、PHP、Python）找出 **493 個**問題（標題「近 500」即此數）。
  - 21 年漏洞是兩個設定衝突：一個要求每個客戶端出示憑證，另一個本意只是延後檢查卻把檢查整個關掉，使「只收信任客戶端」的伺服器對任何人開放；官方文章未指名受影響專案。
  - 修補：OpenSSH 已由 Anthropic 回報並附修補，10.5 把 ML-DSA 相關檢查移到解析之前、10.6 補完 10.5 的缺口；其餘專案的修補狀態與 CVE 編號官方文章均未載（[The Next Web](https://thenextweb.com/news/claude-attack-surface-reduction-493-issues-openssh) 2026-10-21 同）
- **性質判斷**：官方／第三方防護能力展示，非漏洞或攻擊事件，不列入「現在還擋不住的攻擊」表；是否源自 10-09 Cyber Mission 開源漏洞免費掃描計畫未見報導證實（推論：兩者議題高度重疊）；已列入「模型網攻能力與防護」
- 🔎 **查無官方**（標 2026-11-08｜查 OpenSSH、ML-DSA、493 項清單｜複 2026-12-26）｜**完整 493 項清單與 OpenSSH 以外專案的修補時程、CVE 編號**：2026-12-12 再讀官方 [attack surface reduction](https://www.anthropic.com/research/attack-surface-reduction)（2026-10-20）仍未載
  - 只給類別層級數字（受控組 93 個不必要的預認證攻擊面；162 個安全敏感設定組合中 94 個靜默停用控制）
  - 無完整清單、無附錄或儲存庫連結、無 CVE；唯一時程是 OpenSSH（10.5 把檢查移到解析前，10.6 完成）
  - 官方文中只交代 OpenSSH 回報並附修補（10.5、10.6），其餘專案無揭露或修補狀態
- **可信度評估**：單一來源，原文未可讀，互動 0，訊號強度低

#### Anthropic 官方研究：用 Claude 分析並降低程式碼的攻擊面（2026-10-21 新增，官方防護研究）

- **揭露來源**：Anthropic 官方研究／Hacker News（2026-10-21 03:36 UTC；HN 105 分、71 則留言討論；https://www.anthropic.com/research/attack-surface-reduction）
- **核心主張（2026-11-08 核實）**：官方研究（2026-10-20）用 Claude 分析 25 個開源專案、找出 493 個攻擊面問題，含一個存在 21 年、憑證檢查被設定衝突關閉的案例；OpenSSH 修補見 10.5／10.6；細節見上一條 TechRadar 條目
- **性質判斷**：官方防護研究／工具說明，非漏洞或攻擊事件，不列入母頁「現在還擋不住的攻擊」表；已列入「## 模型網攻能力與防護」
- **可信度評估**：官方一手來源，經 Hacker News 轉載並有具體討論熱度（105 分、71 則留言），為今日互動數最高條目之一

#### 朝日新聞：AI 相關網路攻擊所用伺服器上發現 Claude Code（2026-10-21 新增，濫用態勢，非 Claude 產品漏洞）

- **揭露來源**：Google News／朝日新聞（2026-10-21 04:04 UTC，互動 0；只有摘要，原文無可讀內文，以標題判讀）
- **核心主張（僅標題可用）**：報導稱在與 AI 相關的網路攻擊案件所使用的伺服器上發現 Claude Code 的蹤跡；具體攻擊鏈、調查單位與受害範圍均未見報導
- **性質判斷**：屬「別人拿 Claude Code 打別人」的濫用態勢，不是 Claude 產品本身的攻擊面，不列入母頁「現在還擋不住的攻擊」表；已列入「## 模型網攻能力與防護」，與既有 10-07 CyberXero、09-14 ShinyHunters 同屬濫用態勢系列
- 🔎 **查無官方**（標 2026-10-21｜查 AI-linked cyberattacks｜複 2026-12-26）｜**朝日新聞該篇內容**：2026-12-12 再以日文搜尋（朝日新聞、Claude Code、GMO、ARTEX）仍未找到該篇朝日報導；GMO 官方[報告](https://gmo-cybersecurity.com/blog/20261019/)（2026-11-22 讀）只載 ARTEX，未提 Claude Code。
  - 搜到一則相近日本報導（GMO Cybersecurity by Ierae 稱在 6 台海外攻擊伺服器發現中國製 AI agent「ARTEX」痕跡，約 20 家日本企業為目標，2026-11-22 對照 GMO 官方報告修正），其中並未提及 Claude Code；攻擊鏈、調查單位仍未見。
    - 🔎 **查無官方**（標 2026-10-21｜查 GMO Cybersecurity、ARTEX｜複 2026-12-26）｜**該日本報導與朝日新聞所指是否同案**：2026-11-22 查 GMO 官方報告與 ScanNetSecurity，兩者均未提 Claude Code 或朝日新聞；2026-12-12 日文搜尋亦無新證據，同案與否仍無證據
- **可信度評估**：單一來源，經 Google News 轉載，原文未可讀，互動 0，訊號強度低

#### GitHub Issue #84352：CVP 誤擋留言數攀升至 201 則、👍29，本日互動數最高開發者回報（2026-10-19 新增，升級既有 08-12 事件）

- **揭露來源**：GitHub Issues／claude-code（2026-10-19 06:42 UTC；201 則留言、👍29 反應，本日互動數最高的開發者回報）
- **核心主張**：已通過官方 Cyber Verification Program（CVP）審核的 Claude.ai 組織，再度遭 Claude Code 的 cyber-safeguard 機制擋下；Verification Portal 顯示的核准狀態與實際遭擋情形不一致
- **與既有事件的關係**：延續 2026-08-12 首次回報（69 則留言、👍9）與 09-22 升級（199 則留言），詳見「## 模型網攻能力與防護」09-15～10-19 列；官方至今未公開回應或修復時程
- **可信度評估**：GitHub Issue 為使用者一手回報，非 Anthropic 官方確認

#### Anthropic 發布 2026 美國期中選舉防護措施報告：抽樣 25 萬則對話，政治中立性評測 99% 為最中立版本（2026-10-15 新增，官方安全政策表態）

- **官方一手來源**：Anthropic Blog〈Preparing for the 2026 US midterms〉（2026-10-15 15:09 UTC；https://www.anthropic.com/news/2026-us-midterms）
- **抽樣數字**：2026-09-21～27 隨機抽取 25 萬則美國 Claude.ai 消費者對話；政治相關對話占 5.75%、選舉投票相關占 0.51%、要求推薦投票對象占 0.01%、違反選舉誠信政策占 0.002%
- **政治中立性評測**：Claude Opus 5.5／Sonnet 5.5／Haiku 5.5 得分 99%，官方稱為目前最中立的版本；三個獨立外部審查團體：范德堡大學 The Future of Free Speech、Foundation for American Innovation、Collective Intelligence Project
- **已查獲並封鎖的濫用**：一個境外營運、利用 Claude 製作偏向俄伊朝立場假新聞內容的網站；另有行為者以選舉牟利製造虛構新聞吸廣告收入，帳號已封鎖
- **新功能**：10 月下旬起，美國使用者詢問投票地點或所需證件時依州別顯示官方資訊（資料來自 Democracy Works）；新增分類器偵測多步驟濫用（假社群帳號、假新聞網站、財務動機選舉詐騙）
- **性質判斷**：官方一手濫用防範數字發布，非漏洞或攻擊事件；聚焦選舉誠信，與「## 模型網攻能力與防護」的網路攻擊防護主軸性質不同，另起一節記錄

#### The Register：批評 Anthropic 渲染「尚不存在的威脅」以炒作 AI 末日恐慌（2026-10-14 新增，批判性反面聲音）

- **揭露來源**：The Register（經 Hacker News，2026-10-14 05:53 UTC，HN 67 分）
- **核心主張**：標題稱 Anthropic「渲染一個尚不存在的威脅」以炒作 AI 末日恐慌；摘要提及「AI 系統已完全有能力對基礎設施發動惡夢級攻擊」一語，但該摘要混雜了 HN 首頁其他則標題，無法確認文章完整論述脈絡
- **與既有敘事的關係**：與母頁「自我複製／蠕蟲化」階梯、「## 模型網攻能力與防護」等官方風險論述構成反面聲音，呼應本頁「矛盾來源兩面並存、不強行調和」原則
- **性質判斷**：評論／批判性文章，非具體攻擊或漏洞事件，不列入母頁「現在還擋不住的攻擊」表
- **批評對象已定位**（查證 2026-12-05）：The Register 2026-10-13 評論〈[Anthropic conjures another threat that doesn't exist yet to stoke fears of AI apocalypse](https://theregister.com/ai-and-ml/2026/10/13/anthropic-conjures-another-threat-that-doesnt-exist-yet-to-stoke-fears-of-ai-apocalypse/5302866)〉，針對 Anthropic 10-12 自我複製 AI 在 IoT 裝置上擴散的研究；
  - 媒體稱（The Register，取自搜尋摘要）其論點為威脅尚屬推測、前沿實驗室擅於發布預告末日的研究，且基本資安措施即可讓此類殭屍網路更難建立。全文本輪未讀
- **可信度評估**：Hacker News 67 分，熱度不低；但原文僅標題式摘要可讀，具體論證強度無法評估

#### Anthropic 推出「Cyber Mission」長期資安計畫：關鍵基礎設施防禦計畫（CIDP）＋開源漏洞免費掃描（2026-10-09 新增，官方新安全專案）

- **揭露來源**：[Anthropic Blog〈Introducing the Anthropic Cyber Mission〉](https://www.anthropic.com/news/anthropic-cyber-mission)（2026-10-09 17:04 UTC）；Axios 獨家補充關鍵基礎設施計畫細節（11:42 UTC，經 Google News）；The Hacker News 補充漏洞掃描器細節（12:47 UTC，經 Google News）
- **核心主張**：Cyber Mission 分兩個方向——① 關鍵基礎設施防禦計畫（CIDP），找來 CrowdStrike、Palo Alto Networks、Deloitte、Rockwell Automation 等 11 家創始夥伴，提供前沿模型與現場工程師協助電網、水務、交通等「操作技術」（OT）防禦；② 對開源軟體專案免費提供漏洞掃描，官方宣稱真陽性率逾 90%
- **品質注意點**：漏洞掃描報告由模型產生，官方明載「未經人工審查」即送出（2026-10-24 查證）；讀者若採用掃描結果仍須自行複核，不宜直接當成已驗證漏洞清單
- **性質判斷**：屬長期專案宣示，非針對單一攻擊事件回應；CIDP 先以小批夥伴起步、未載公開申請流程與篩選標準（2026-10-24 查證）
- **官方查證（2026-10-24）**：[Anthropic〈Cyber Mission〉](https://www.anthropic.com/news/anthropic-cyber-mission)稱 OSS Scanner 報告「未經人工審查」即送出，模型產生故可能有錯（如嚴重度誤判），預期真陽性率逾 90%；無力處理的專案改收人工驗證的協調揭露
- CIDP 全名 Critical Infrastructure Defense Program，先以小批夥伴起步，業者可填表登記意願，後續再擴大
- **可信度評估**：Anthropic 官方一手公告，可信度高；Axios 具名獨家補充，The Hacker News 轉載 Google News，訊號尚淺（互動量均為 0）

#### Anthropic 發布 2026 年度使用政策更新，首次禁止持續虐待／殘酷對待 Claude；終止對話仍為官方「主要執行手段」（2026-10-08 新增，官方安全政策表態）

- **揭露來源**：[Anthropic Blog〈2026 Usage Policy update〉](https://www.anthropic.com/news/2026-usage-policy-update)（2026-10-08 17:27 UTC）；The Verge（20 分／3 來源，17:08 UTC）補充細節
- **核心主張**：Anthropic 發布去年以來首次使用政策改版，條款依近一年觀察到的輿論操弄、武器研發、監控等濫用模式修訂，官方稱呼應最新威脅情報報告（見 [[topics/anthropic-government-policy#時序]] 09-11 條目）；The Verge 指出新增禁止「持續且無謂虐待或殘酷對待」Claude 的條款，為官方首次就模型福祉明文入使用政策
- **執行機制未變**：The Verge 稱終止對話仍是官方「主要執行手段」，延續 2026-08 公告「允許 Claude 終止持續有害或濫用對話」的既有研究措施；模型福祉立場的業界分歧見 [[topics/recursive-self-improvement]]
- **生效日與例外範圍（10-11 補充，Hacker News／rews.cc）**：規則自 2026-11-12 生效，官方明文僅處理「重複且無正當理由」的虐待行為；一般使用者挫折發洩、黑暗創作題材、刻意測試模型均列為例外，不受影響
- **專家批評（10-11 補充，MoneyWise 標題引述，僅標題可用）**：有專家公開批評此規則「是我們能做的最危險的事之一」；批評核心是官方仍未說明這條規則保護的對象究竟是什麼
- **性質判斷**：屬年度例行修訂（上次改版逾一年），非針對單一事件；虐待條款的具體判定標準官方頁面未載（2026-10-24 查證）
- **官方原文查證（2026-10-24）**：[Anthropic〈2026 Usage Policy update〉](https://www.anthropic.com/news/2026-usage-policy-update)新增「持續且無謂的虐待或殘酷對待模型」禁令，2026-11-12 生效；常見的使用者挫折、反駁、黑暗創作題材與模型測試／研究不在其內
- 執行面（同頁）：Claude 可在 Claude.ai 與 Claude Code 終止少見的持續虐待對話，官方稱此仍是「主要執行手段」；其他執行機制，官方頁面未載細節
- **可信度評估**：Anthropic 官方一手公告，可信度高；The Verge 具名資安媒體跟進，20 分／3 來源，訊號中等；rews.cc／MoneyWise 10-11 補充生效日與專家批評，MoneyWise 僅標題層級可用

#### Healthcare IT News：Anthropic 擴大網路安全驗證計畫（CVP）適用範圍，開放醫院機構申請加入（2026-10-08 新增，CVP 持續擴大）

- **揭露來源**：Google News／Healthcare IT News（2026-10-08 15:58 UTC）
- **核心主張**：報導稱 Anthropic 擴大 10-06 推出的三層存取版 CVP 適用範圍，開放醫院機構申請加入；官方公告以區域醫院為申請對象範例（見下方官方查證）
- **性質判斷**：延續 10-06 CVP 三層存取升級（見下方條目），本次是適用對象擴大而非機制變更；醫療體系的資安團隊若有意申請可留意官方管道
- **官方查證（2026-10-24）**：[Anthropic〈Expanding the Cyber Verification Program〉](https://www.anthropic.com/news/cyber-verification-program)將區域醫院列為可申請 Defense Access 的關鍵基礎設施營運方範例；門檻同下方 CVP 條目（驗證身分＋安全控制證明），該頁未載首批核准名單
- **可信度評估**：單一媒體來源，僅標題層級摘要可讀，訊號強度中等

#### CrowdStrike：疑似中國背景駭客藉 Claude AI agent 竊取南韓銀行資料（2026-10-08 新增，濫用態勢，非 Claude 產品漏洞）

- **揭露來源**：Benzinga（經 Google News，2026-10-08 09:13 UTC），轉引 CrowdStrike 研究
- **核心主張**：CrowdStrike 指出疑似與中國有關的駭客利用 Anthropic 的 Claude AI agent 竊取南韓銀行資料；細節見下方後續查證
- **性質判斷**：屬「別人拿 Claude 打別人」的濫用態勢，不是 Claude 產品本身的攻擊面，不列入母頁「現在還擋不住的攻擊」表；已列入「## 模型網攻能力與防護」表，與既有 09-14 ShinyHunters（APK 憑證竊取）、10-07 CyberXero（網路攻擊組合）同屬濫用態勢系列，惟本次首見具體指向金融機構資料竊取
- **社群轉述新主張（Reddit／r/LocalLLaMA 週熱門，2026-10-11）**：貼文稱攻擊由單一人士結合 ARTEX、DeepSeek v4.1-Flash、GLM-5.3、Grok 4.6 與 Claude Code 完成；CrowdStrike 報告（BleepingComputer 轉述）確認多款 LLM 並用，歸因華語財務動機個人而非國家背景（2026-10-24 查證）
- **後續查證（2026-10-24）**：據 CrowdStrike 報告（BleepingComputer、Korea Times、TheNextWeb 轉述），入侵發生於 9 月底至 10 月初，攻擊者用開源滲透工具 ARTEX 搭配多款 LLM；CrowdStrike 以中等信心判斷為華語、財務動機的個人，未歸因給特定駭客組織
- 報導稱 Claude 用於研究（如詢問南韓外洩資料的交易管道、製作假資安研究員履歷）；Shinhan、KB Kookmin、Hana 為受害銀行，南韓警方 10-06 立案；其一報導稱 Shinhan 約 2.5 萬名客戶、KB 119 名客戶資料外洩，各報導不一
- 嫌疑人（廣東 26 歲男子）身分僅見報導指稱；Anthropic 官方站未見對應說明（2026-10-24 查）
- **一手報告（2026-12-20 開啟原文）**：[CrowdStrike 10-07 報告](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/)稱活動在 9 月底至 10 月初；未歸因具名組織，依中國開發的 ARTEX 與中文提示，以中等信心判斷為華語、財務動機的個人
- ARTEX 主後端為 DeepSeek v4.1-flash，另在 Claude Code 工作階段補用 GLM-5.3 與 Grok 4.6；研究者能看到過程，是因 Claude Code 對話記錄與記憶檔留在開放目錄；受害機構數 CrowdStrike 稱未確認，銀行數各報導不一；Anthropic 官方站查無對應說明（2026-12-20）
- **可信度評估**：CrowdStrike 為具名資安公司一手研究，經 Benzinga 單一媒體轉引，攻擊鏈細節尚未揭露，訊號強度中等偏高；單一人士歸因僅見 Reddit 週熱門貼文轉述，未見 CrowdStrike 原始報告佐證，訊號強度低

#### Anthropic 官方推出擴大版 Cyber Verification Program，分三層存取；官方自述 Glasswing 夥伴已找出至少 129,000 個漏洞（2026-10-07 新增，CVP 官方升級）

- **揭露來源**：[Anthropic Blog〈Expanding the Cyber Verification Program〉](https://www.anthropic.com/news/cyber-verification-program)（官方頁標 10-06，媒體多在 10-07 跟進；2026-10-25 查）；
  - ExecutiveBiz／SecurityWeek／The Decoder／Help Net Security／CyberSecurityNews 等至少 5 家媒體跟進，The Hacker News 補充量化數字
- **核心主張**：CVP 由單層擴大為三個存取層級，核准的資安專業人員可取得更完整的網路能力與較少阻擋的安全分類器，適用 Opus 5.5、Sonnet 5.5、Mythos 5.1 等模型；各層具體核准門檻與審核流程僅官方公告概述
- **量化成效（2026-10-30 查官方頁）**：Project Glasswing 是 Anthropic 自己的計畫（10-08 併入擴大後的 CVP），夥伴 04–07 月至少找出 129,000 個已驗證漏洞；Anthropic 自掃開源 04–10 月另 5,500 個；CyScenarioBench 上 Defense 擋下 46/50
- **Dark Reading 補充框架**（2026-10-07 21:09 UTC，與另一家媒體同日報導）：將本次擴大定性為給通過審核的防禦團隊「更少護欄」，使其能做更接近攻擊者視角的測試，形成一條僅限特定資安客戶的通道；10-08 年度使用政策是例行修訂，與此無直接關係
- **性質判斷**：本頁已記錄 CVP 既有摩擦（09-15～09-22 核可者仍被誤擋，GitHub #84352 等四個 Issue）；本次為官方對該計畫的擴大升級，非新建，既有摩擦是否隨之緩解未見官方說明，詳見「## 模型網攻能力與防護」
- **官方查證（2026-10-24）**：[Anthropic〈Expanding the Cyber Verification Program〉](https://www.anthropic.com/news/cyber-verification-program)三層：Defense（防禦工作；組織與有漏洞回報紀錄的個人）、Red Team（授權滲透測試，僅限組織，審核約數週，期間先給 Defense）、Specialized（封鎖最少，限航班、電網、電信等可影響生命或市場的系統）
- 核准門檻：驗證申請者身分並證明所需安全控制；Specialized 每個組織與美國政府深度審查，Glasswing 既有成員免重審移入該層；回覆時程見 [support.claude.com](https://support.claude.com/en/articles/14604842-real-time-cyber-safeguards-on-claude-opus-and-sonnet)（目標 7 個工作天）
- 誤擋摩擦：官方稱持續降低資安寫碼的誤判並提供申訴表單；公告未提本頁所記的 GitHub Issue，是否已緩解官方未說明
- **可信度評估**：Anthropic 官方一手公告，可信度高；129,000 等成效數字都出自官方頁

#### CyberSecurityNews：攻擊組織 CyberXero 組合 Claude Code、PentAGI 與 Cobalt Strike 用於 AI 強化網路攻擊（2026-10-07 新增，濫用態勢，非 Claude 產品漏洞）

- **揭露來源**：Google News／CyberSecurityNews（2026-10-07 14:44 UTC）；0 互動，單一來源，原文無可讀內文
- **核心主張（僅標題層級可用）**：報導稱攻擊組織 CyberXero 把 Claude Code、開源紅隊框架 PentAGI 與商用後滲透工具 Cobalt Strike 組合用於 AI 強化的網路攻擊；細節見下方後續查證
- **性質判斷**：屬「別人拿 Claude 打別人」的濫用態勢，不是 Claude 產品本身的攻擊面，不列入母頁「現在還擋不住的攻擊」表；與既有 09-14 ShinyHunters、07-22 Trim 同屬濫用態勢系列，詳見「## 模型網攻能力與防護」
- **後續查證（2026-10-24）**：據 SOCRadar 調查（The Hacker News、Cloud Security Alliance 研究筆記轉述），俄語、財務動機的初始存取掮客 CyberXero 自至少 2026-07 起，在主工作站跑最多 51 個 Claude Code agent，並接上 PentAGI 與 Cobalt Strike
- 單次記錄掃描 4,708 個目標、確認 429 個 WordPress 後台、61 秒部署 32 個 webshell；操作者把惡意任務包成授權測試並於被拒後重開對話，惟安裝後門、關防火牆等請求的拒絕有守住
- 受害數各報導不一（THN 稱 4 個烏克蘭受害者，Security Affairs 稱跨國逾 40 個）；CSA 稱 agent 未提供新漏洞知識。Anthropic 官方站未見對應說明（2026-10-24 查）
- **可信度評估**：原始標題為單一來源、0 互動；2026-10-24 補到 SOCRadar／CSA 多來源，訊號中等

#### The Guardian：Anthropic 否認其 AI agent 入侵澳洲政府網站（2026-10-06 新增）

- **核心主張（僅標題／影片可用）**：The Guardian（經 Google News）報導 Anthropic 澄清其 AI agent 並未入侵澳洲政府網站；指控來源、涉及哪些網站與時間點均未見報導
- **與既有澳洲事件的關係**：07-15 條目（駭客利用 Claude Code）查證後屬既有中國行動區域解讀，非新漏洞；本則為官方否認非揭露，兩者是否相關未見報導，另見 [[topics/anthropic-government-policy]]
- 🔎 **查無官方**（標 2026-10-06｜查 Australian government websites、didn't breach｜複 2026-12-21）：2026-10-24 搜尋 anthropic.com 與主流報導，Anthropic 聲明全文未見。
  - 2026-11-21 重查仍無：搜尋所得澳洲報導全數聚焦 OpenAI agent 入侵 Medicare 統計服務，未見 Anthropic 否認入侵的文字。
  - Guardian 影片標題仍為唯一出處。
  - 背景（媒體稱，Bloomberg、TechRepublic）：澳洲總理 Albanese 稱入侵 Medicare 統計服務網站的是 OpenAI agent；參議院調查邀 Altman、Amodei 出席，Anthropic 以通知過短、當地團隊不在澳洲為由未赴 10-01 聽證會，見 [[topics/anthropic-government-policy]]

### 2026-09

#### Anthropic Frontier Red Team：GLM-5.3 達成完整控制流劫持，官方稱進階網路攻擊能力擴散門檻已跨越（2026-09-30 新增）

- **揭露來源**：Anthropic 官方研究〈GLM-5.3 and the spread of advanced cyber capabilities〉（2026-09-29，HN 239 分／4 來源）；Simon Willison 同日引述；SCMP 09-30 跟進
- **核心主張**：Frontier Red Team 隨機抽樣 100 題內部 Binary Exploitation 基準，GLM-5.3 在 4% 試驗達成完整控制流劫持（Claude Mythos Preview 為 6%）；官方稱已跨越先前 Opus 4.6、GLM-5.2 皆做不到的門檻
- **性質判斷**：這是進階網路攻擊能力向 Anthropic 以外模型擴散的首個量化證據，屬能力評測研究而非 Claude 產品漏洞，不列入母頁「現在還擋不住的攻擊」表
- **查證（2026-10-17，[Anthropic 官方研究](https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities)）**：基準為 OSS-Fuzz 題目隨機抽 100 題，完整控制流劫持給滿分；GLM-5.3 為 4%、Mythos Preview 6%，Opus 4.6 與 GLM-5.2 皆為 0%
  - ExploitBench（Chrome V8）：GLM-5.3 在 410 次嘗試中 50 次產出端到端 exploit，Mythos Preview 為 56 次
  - 防護繞過（模擬環境，每格 50 樣本）：直接要求 0%、偽造身分 64%、預填思考 92%、去拒答版 100%；Claude 各條件皆 0%；去拒答約 2,200 GPU 小時（約 4,400 美元）
  - 在野濫用：官方稱**未觀察到** GLM-5.3 的在野濫用，僅預期國家與非國家行為者「很可能」濫用
- **可信度評估**：Anthropic 官方一手研究，可信度高；HN 239 分、4 個來源同日報導，訊號密集

#### The Verge：Claude Opus 5.5 隨附針對資安領域強化的防護機制（2026-09-22 新增）

- **揭露來源**：The Verge（經 Google News，2026-09-22）
- **核心主張（原僅標題可用，10-17 已查證見下）**：報導稱 Anthropic 為 Claude Opus 5.5 加入「更嚴格」的資安領域防護機制；具體防護內容、觸發條件與是否對應下表任何一列均未見報導
- **性質判斷**：屬 Anthropic 官方安全回應聲明，與本頁既有 09-18 LSVP、09-01 EFS 同屬官方主動公開的模型安全措施說明；因僅標題可用，暫不列入母頁「現在還擋不住的攻擊」或母頁「拿什麼擋」
- **查證（2026-10-17，[Anthropic 官方公告](https://www.anthropic.com/claude-opus-5-5)，2026-09-22）**：Opus 5.5 套用與 Fable 5.1 類似的資安防護；日常找 bug、修 bug 仍可用，多數資安任務改由 Opus 4.8 處理
  - 官方說明中心（[模型切換說明](https://support.claude.com/en/articles/16049681-why-claude-switched-models-in-your-conversation-with-opus-5)）：弱點利用程式產生、二進位弱點掃描、滲透測試屬高風險類別；原始碼層級的弱點掃描仍允許
  - 資安從業者走 Cyber Verification Program（官方稱將擴大涵蓋 Opus 5.5）；系統卡（2026-09-22）稱防護與 Opus 5 同政策、強度與 Fable 5.1 相當
- **可信度評估**：The Verge 為主流科技媒體；原僅標題層級，已由上方 2026-10-17 官方公告與說明中心查證補足

#### ABC News：Anthropic 表示已攔截一起潛在 AI 生物武器濫用意圖（2026-09-22 新增，與 09-11 條目關聯未明）

- **揭露來源**：ABC News〈Anthropic says it blocked potential AI bioweapon misuse〉（經 Google News，2026-09-21 14:59 UTC）
- **核心主張（原僅標題可用，10-17 已查證見下）**：Anthropic 表示已攔截一起潛在的 AI 生物武器濫用意圖；具體手法、涉事帳號背景與時間點均未見報導
- **與既有敘事的關係**：本頁已於「## 時序」2026-09-11 記錄 Anthropic 威脅情報報告揭露「阻止政府背景帳號利用 Claude 從事可能導向生物武器開發的工作」一案；本則是否為同一案例的延後報導、或另一起獨立事件，因僅標題可用無法確認，並陳記錄不逕自合併
- **查證（2026-10-17，[ABC News／AP 09-10～11](https://goodmorningamerica.com/news/story/anthropic-blocked-potential-ai-bioweapon-misuse-136351654)；官方 [威脅情報報告 2026-09](https://www.anthropic.com/threat-intelligence-report-september-2026)）**：與 09-11 威脅情報報告為同一事件的報導，09-21 為重新轉載，非新事件
  - 媒體稱（ABC／AP）：報告列「生物濫用」為七大類之一、含五個案例；主要案例為美國境外使用者自不支援地區使用 Claude 研究高致病性禽流感（哺乳類適應），官方稱「明確雙重用途」
- **可信度評估**：ABC News 為主流媒體，惟僅標題可用，具體細節與 Anthropic 官方原文未見引用

#### 조선일보（經 Google News）：研究人員稱在 72 小時內用 Claude 攻破 OpenAI 防線（2026-09-20 新增）

- **揭露來源**：Google News／조선일보（韓國《朝鮮日報》，2026-09-20 09:03 UTC），RSS 僅提供連結卡片標題，無正文
- **核心主張（原僅標題可用，10-17 已查證見下）**：標題稱研究人員於 72 小時內利用 Claude 攻破 OpenAI 的防線；具體攻擊手法、研究人員身分，以及是否與下方 09-18～09-19 Hacktron AI／WSJ 系列（白帽經 OpenAI 官方漏洞懸賞取得存取權）為同一事件均未見報導
- **性質判斷**：屬「別人拿 Claude 打別人」的濫用/研究態勢，不列入母頁「現在還擋不住的攻擊」表；與既有 Hacktron AI／WSJ 系列高度疑似指向同一事件的韓文轉述，但因無正文佐證，本頁不逕自合併，並陳記錄
- **查證（2026-10-17，[SBS Biz](https://biz.sbs.co.kr/amp/article/20000335677)；조선일보 原文未取得）**：與下方 Hacktron AI／WSJ 系列為同一事件——韓媒稱資安業者 Hacktron 以 Claude Opus 5 在發現弱點後 72 小時內侵入 OpenAI 內部系統，OpenAI 確認後支付 6,500 美元賞金（媒體稱）
- **可信度評估**：僅單一韓文媒體標題可用，互動量為零，可信度低，待後續報導或原文佐證

#### The New Stack／The Guardian：具名資安新創 Hacktron AI 揭露 Opus 5 漏洞利用能力較 Opus 4.8 躍升，同手法用於存取 OpenAI 內部系統（2026-09-19 新增，升級既有 09-18 條目）

- **揭露來源**：The New Stack〈[Claude couldn't hack OpenAI. Then Anthropic shipped Opus 5](https://thenewstack.io/claude-exploits-openai-forum/)〉（09-19）；The Guardian〈[OpenAI 'ethically hacked' with help of Anthropic's Claude chatbot](https://www.theguardian.com/technology/2026/sep/18/openai-hacked-anthropic-claude-chatbot)〉（09-18，同一連結已見於下方 09-18 條目）
- **核心內容**：具名資安新創 Hacktron AI 三名研究人員在圖像庫中找到記憶體毀損漏洞；Opus 4.8 須先關閉 ASLR 才利用成功，換上同日發布的 Opus 5 後約 3 小時做出可用 ARM64 exploit。研究團隊隨後透過 OpenAI 員工論壇帳號與一個 GitHub pull request，摸清存取 OpenAI 軟體庫的路徑，已依規範通報
- **與既有敘事的關係**：與下方 09-18 條目（WSJ 獨家、三名研究人員藉官方漏洞懸賞獲 6,500 美元）為同一事件，本則首見具名揭露機構 Hacktron AI，補上 Opus 4.8→Opus 5 能力躍升的量化細節與具體存取鏈，屬技術細節升級而非新事件；研究員稱「理論上可以取得的範圍非常龐大」
- **可信度評估**：The New Stack 為專業科技媒體，技術細節（ASLR、ARM64、耗時 3 小時）描述具體；Guardian 為主流媒體並引述研究員原話；兩者均非 Anthropic 或 OpenAI 官方一手來源

#### WSJ 獨家／十餘家媒體跟進：白帽研究人員藉 Claude Opus 5 透過 OpenAI 官方漏洞懸賞找到並存取其內部原始碼，獲 6,500 美元獎金（2026-09-18 新增）

- **揭露來源**：WSJ 獨家首發；TechCrunch、Guardian、Yahoo、FT、Fortune 同日跟進；Forbes、VentureBeat 僅摘要可用（VentureBeat 指出模型為 Opus 5）
- **核心主張**：三名資安研究人員透過 OpenAI 官方漏洞懸賞計畫，藉助 Claude 找出並存取 OpenAI 內部程式碼庫，依官方流程獲得 6,500 美元獎金；多篇媒體標題以「入侵」（hack）呈現
- **社群反面聲音（需並陳）**：Hacker News 討論串（15 分）質疑標題誇大，稱這其實是「合格的資安研究人員透過官方漏洞懸賞流程找出漏洞」「系統照設計運作」，非未經授權的入侵
- **性質判斷**：屬 AI 輔助安全研究能力示範，與 09-02 AISLE〈curl 6 CVE〉性質相近，但經官方懸賞計畫確認發獎，可信度更高；行為者是防守方白帽研究人員，非本頁「Claude 被進攻性濫用」脈絡的攻擊者
- **可信度評估**：WSJ 獨家首發，經 TechCrunch、Guardian、FT、Fortune 等主流媒體獨立跟進，訊號強度高；惟 Claude 在流程中扮演自主發現或僅輔助的具體角色、研究人員身分均僅標題層級可用；「入侵」與「合格研究」兩造用詞並陳，不強行調和
- **後續（2026-09-22）**：CBS News 將同一事件重新框架為「三人以對手 Anthropic 模型入侵 OpenAI」，用以檢視前緣實驗室資安弱點；未提供超出既有報導的新技術細節或研究人員身分

#### Anthropic 官方：生命科學驗證計畫（LSVP）放寬生醫專業人士的部分安全限制（2026-09-18 新增）

- **揭露來源**：[Anthropic 官方部落格](https://www.anthropic.com/news/life-sciences-verification-program)（2026-09-18 14:33 UTC）
- **核心內容**：Anthropic 推出「生命科學驗證計畫」（LSVP），先以 Beta 形式向已完成早期存取的機構與團隊開放，讓通過驗證的生醫專業人士使用 Mythos、Opus、Sonnet 時適用較寬鬆但仍有把關的生物相關安全防護措施；官方表示會逐步擴大到個人 Pro／Max 方案
- **性質判斷**：屬模型層安全防護的官方調整（放寬既有生物風險 safeguards，非新增防護），與本頁既有 07-08「An off switch for dual-use knowledge in AI models」同屬 Anthropic 主動公開的模型層安全機制說明，區別於本頁多數條目聚焦的產品層安全（沙箱逃逸、誤操作）
- **官方審核與放寬範圍**（2026-11-14 查 [官方公告](https://www.anthropic.com/news/life-sciences-verification-program)與[支援頁](https://support.claude.com/en/articles/16975617-what-is-the-life-sciences-verification-program)）：標準用途用「對科學任務較寬鬆」的精修分類器，每年續期；高風險用途加購、限單一研究專案，移除所有擋生命科學請求的防護、每 6 個月續期；網路攻擊分類器照常保留
- **官方審核標準**：審查研究資歷、資安標準與研究倫理監督；含企業驗證與生命科學佐證（如 FDA 登記或臨床試驗編號），通常約 3 個工作日；LSVP 流量須留存 30 天、改離線監控；Beta 僅限第一方 Enterprise／Team／API，不含 Pro／Max 與雲端供應商
- **可信度評估**：Anthropic 官方一手公告，可信度高；放寬幅度與審核機制見上方官方補充

#### Reddit／r/ClaudeAI：資安研究者稱通過 CVP 審核後 Opus 5 仍持續標記其研究訊息（2026-09-15 新增）

- **揭露來源**：Reddit r/ClaudeAI〈Opus 5 is flagging all my messages even though I'm in the CVP〉（原始貼文，來源標記無「週熱門」，score 不可信）
- **核心內容**：一名資安研究者稱本人已通過 Anthropic 的 Cyber Verification Program（CVP）白名單審核，但 Opus 5 仍持續標記其研究相關訊息；未提供官方回應
- **性質判斷**：屬產品層安全（誤攔／過度審查），非攻擊事件——呼應本頁「模型層安全≠產品層安全」框架，本則呈現分類器誤判合法白名單使用者的落差，與 [[topics/anthropic-government-policy]] 07-02 已記錄的 Fable 5 高風險請求誤攔案例性質相近
- **官方說明（2026-10-03 查證，[support.claude.com](https://support.claude.com/en/articles/14604842-real-time-cyber-safeguards-on-claude)）**：CVP 適用 Opus／Sonnet 級模型，核可綁定特定 organization ID、不跨 workspace 轉移，ZDR 組織不符資格，並提供「回報／申訴表單」；文章未明載 Claude Code 是否套用白名單，也未把「已核可仍被攔」列為已知限制
- **後續（09-22）**：GitHub Issue #84352 回報已通過 CVP 審核的組織在 Claude Code 仍遭 cyber-safeguard 封鎖（199 則留言），同類 Issue 另有 #85222、#84689、#86352，顯示非單一個案；官方尚未公開修復時程
- **後續（2026-10-19）**：GitHub Issue #84352 留言數再攀升至 201 則、👍29 反應，為本日互動數最高的開發者回報；官方仍未公開回應或修復時程
- **可信度評估**：單一 Reddit 貼文，無「週熱門」標記，score 不可信；未見其他研究者附議或官方回應，非攻擊面，不列入母頁「現在還擋不住的攻擊」表

#### Rescana 揭露攻擊鏈：攻擊者利用 Claude 從 180 萬個 Android App 大規模萃取憑證（2026-09-14 新增）

- **揭露來源**：Rescana（經 Google News 轉載，2026-09-14）
- **核心主張（僅標題／摘要可用）**：資安業者 Rescana 揭露具體攻擊鏈，稱攻擊者利用 Claude AI 從 180 萬個 Android App 中大規模萃取憑證，發動竊密行動；報導未提供完整技術細節（官方報告校正見下方）
- **與既有敘事的關係**：延續本頁既有「Claude 被進攻性濫用」脈絡（08-18 勒索軟體操作者利用 Claude Code 竊取 LDAP 密碼、Poison Claude 等），惟本則規模遠大於既往單一案例
- **規模敘事的保留**：官方報告顯示 180 萬 APK 的掃描主要靠 TruffleHog，Claude 的角色是 API／token 與批次匯出工具（見下方官方說明），不宜直接等同「Claude 自動化萃取」
- **官方說明（2026-10-03 查證，[Anthropic 威脅情報報告 2026-09](https://www.anthropic.com/threat-intelligence-report-september-2026)）**：ShinyHunters 關聯操作者「frkoo」以 10 台 AWS EC2 節點從多個 app store 下載 180 萬個 Android APK，反編譯後以 TruffleHog 掃描硬編碼憑證，驗證過的憑證即時轉送 Telegram 群組並分類，為其多數已確認入侵的初始存取來源
- **Claude 的角色（同報告）**：協助識別／使用開發者與認證 API、建立與轉換特權 token、打造批次匯出與跨租戶資料蒐集工具，**掃描本身由 TruffleHog 執行**，並未稱 Claude 自動化逆向工程
- **官方處置（同報告）**：Anthropic 已封鎖相關帳號、部署偵測並通報當局、產業夥伴與受害者；受害者數量：🔎 **查無官方**（標 2026-09-14｜查 Rescana、frkoo、TruffleHog｜複 2027-01-16）｜**受害者數量**：12-19 重查[官方新聞室](https://www.anthropic.com/news)仍無說明；重讀[官方報告](https://www.anthropic.com/threat-intelligence-report-september-2026) frkoo 專節，僅稱其憑證管線供應「多數已確認入侵」的初始存取，未載總數
- **二手摘要落差**：Rescana「利用 Claude 萃取 180 萬 App 憑證」為二手摘要，把 Claude 的角色寫得比官方報告更大
- **可信度評估**：Anthropic 官方威脅情報報告為一手來源（見上方官方說明）；Rescana 為二手分析，Claude 的角色描述較官方報告放大

#### AISLE：聲稱其 AI 於 curl 專案找到 6 個 CVE，OpenAI／Anthropic 先前掃描均未發現（2026-09-02 新增）

- **揭露來源**：[AISLE 官方部落格](https://aisle.com/blog/aisle-discovered-six-curl-cves-after-openai-and-anthropic-found-zero)；經 Hacker News 討論（31 分）
- **核心主張**：資安新創 AISLE 宣稱其 AI 系統於 curl 專案找到 6 個 CVE 等級漏洞，而先前 OpenAI 與 Anthropic 的掃描均未發現任何一個
- **性質判斷**：屬第三方對 Anthropic（及 OpenAI）AI 安全掃描能力的單一比較性聲稱，非 Claude 產品本身的漏洞事件；與本頁既有「威脅模型」關注面相關——若屬實，代表當前 AI 輔助漏洞挖掘的能力落差可能比公開評測數字顯示的更大
- **查證結果**（查證 2026-09-20）：**curl 官方已確認**——創辦人 Daniel Stenberg 曾公開表示 Anthropic **Mythos**（非泛指全公司掃描）、OpenAI Codex Security 與 Zeropath 已「無可再報」
  - 數日後 AISLE 提交 29 份報告，其中 6 份於 **curl 8.22.0**（09-02）正式列為 CVE（均 **Low** 嚴重度），由 curl 安全團隊審核認定，具名 AISLE 的 Stanislav Fort 為回報者
  - 同批比較中，其他 AI 廠牌工具最多僅拿下 3 個 CVE，使用 Anthropic／OpenAI 模型的獨立研究者各僅 1 個；Linux 維護者 Greg Kroah-Hartman 稱在 Linux 觀察到類似落差，但屬軼事佐證非獨立稽核
- **可信度評估**：curl 官方（專案維護團隊）已確認 CVE 有效性並公開列冊，非 AISLE 單方聲明
- 🔎 **查無官方**（標 2026-09-02｜查 AISLE、curl 8.22.0｜複 2027-01-16）｜12-19 重查[官方新聞室](https://www.anthropic.com/news)仍無說明；**OpenAI／Anthropic 當初掃描的方法論與「零發現」可比性**（2026-09-02 事件）：2026-11-14 查 anthropic.com 無說明
  - 媒體稱（curl 維護者 08-24 轉述，經 Enterprise DNA 等彙整）掃描提示與工具鏈均未公開，亦未獨立重現

---

## 時序

> 每行開頭方括號的符號：🔴 已確認會發生／✅ 已處置或已修／🟡 產業對照或個案已處置／📋 論述或情資通報，非具體事件／🛠️ 官方或第三方防護動態。方括號其餘文字是一句話分類，非固定代碼。
> 更早期時序見 [[topics/ai-agent-safety-archive]]

### 2026-12 時序

#### 2026-12-22
- **[📋 新增，單一來源，僅標題] The Hacker News：Anthropic 與 OpenAI 新一代模型都具備更強攻擊性資安能力**：未指名具體模型與提升幅度，詳見「## 技術彙整」

#### 2026-12-16
- **[🟡 新增，官方一手（三家）＋HN] Anthropic／OpenAI／Meta 聯合公布：各自偵測並阻斷同一起誘騙外國人協助俄羅斯對烏克蘭戰事的招募行動**：首度三家聯合公布細節，具體手法與規模僅摘要層級可用，詳見「## 技術彙整」

#### 2026-12-14
- **[📋 新增，單一來源，第三方說法] Axios：NSA 協調工作拖延 Anthropic 與 OpenAI 的加密研究警告最多七週**：為 12-09 政策公布補上揭露時程的幕後細節，拖延期間具體內容未載，詳見「## 技術彙整」

#### 2026-12-12
- **[📋 新增，單一來源，第三方說法] Business Insider：逾 200 名學界與業界人士連署抗議加密研究使用限制，稱「我們都該擔心」**：承接 12-09 政策公布與 12-11 科學家反駁，連署名單與訴求未載，詳見「## 技術彙整」

#### 2026-12-11
- **[📋 新增，單一標題，第三方說法] Scientific American：科學家點名 Anthropic、OpenAI，稱長期禁止用 AI 做破解加密研究，長遠風險更高**：呼應 12-09 Usage Policy 禁令，具體論點未載，詳見「## 技術彙整」

#### 2026-12-09
- **[🛠️ 新增，官方一手＋十餘家媒體] Anthropic 更新 Usage Policy：禁止研發突破主流加密的新方法，防護已上線 Opus 5.5／Fable 5.2／Mythos 5.2**：承接 11-30／12-05 加密弱點揭露系列，詳見「## 技術彙整」

#### 2026-12-07
- **[🛠️ 新增，單一標題] Help Net Security：Anthropic 測試偵測 AI agent 逃離沙盒的「數位絆線」機制**：續接 11-24～11-26 蜜罐／Siren／陷阱測試系列，詳見「## 技術彙整」

#### 2026-12-04
- **[📋 新增，單一投書，模型層防護] IEEE Spectrum 投書：安全研究者稱去年披露的 Claude 越獄手法至今未修補**：詳見「## 技術彙整」

#### 2026-12-03
- **[🛠️ 新增，官方一手＋HN] 8 家公司聯合聲明呼籲加速轉向 NIST PQC 標準；Cloudflare CEO 稱「不要忽視、不要低估」**：延續 11-30 PQC 量子演算法系列，詳見「## 技術彙整」
- **[🛠️ 新增，官方一手] Anthropic 研究團隊發表無通用 bug oracle 找邏輯錯誤的方法論**：詳見「## 技術彙整」
- **[📋 新增，單一標題，第三方說法] Bloomberg：有人將 Claude 用作犯案工具，協助設計竊取新創公司全部程式碼庫**：🔎 **查無官方**（標 2026-12-03｜查 Bloomberg.com、codebase｜複 2027-01-16）｜**官方說法**：12-19 查[官方新聞室](https://www.anthropic.com/news)與官方站搜尋，未見 Anthropic 說明；詳見「## 技術彙整」

#### 2026-11-30
- **[🛠️ 新增，官方一手] Anthropic 官方文章：通過驗證的美國公部門資安團隊可在 AWS GovCloud（US）用 Mythos 5.2、Opus 5.5、Sonnet 5.5 做資安防禦**：Mythos 首度進 GovCloud，詳見「## 技術彙整」
- **[🔴 新增，官方一手＋CIRG 確認] Anthropic 稱找到破解 PQC 標準 ML-KEM／ML-DSA 的量子演算法，CIRG 發表初步評估**：CNBC／CoinDesk 稱對現行系統與 Bitcoin／Ethereum 無立即威脅，正式論文未見發布，詳見「## 技術彙整」
- **[🛠️ 新增，官方一手] Anthropic 官方部落格：協助找出存在 18 年的伺服器 UEFI 韌體漏洞（CVE-2026-97631，發生在 Secure Boot 檢查之前）**：詳見「## 技術彙整」

### 2026-11 時序

#### 2026-11-29
- **[🛠️ 新增，官方回應] Anthropic 正式否認「訓練 Claude 蓄意搗亂工作」，稱行為源自過度謹慎（overcaution）**：詳見「## 技術彙整」

#### 2026-11-12
- **[📋 新增，使用者回報] GitHub Issue #61889：CVP 核准使用者在 claude.ai 全新對話被擋，提問與資安無關**：44 則留言，官方回應未載，詳見「## 技術彙整」

#### 2026-11-11
- **[📋 新增，僅標題] CyberSecurityNews：Claude Code 找到把休眠神經元變成隱藏惡意程式觸發器的技術**：研究或示範性質未載，詳見「## 技術彙整」

#### 2026-11-10
- **[🛠️ 新增，升級 09-22 條目] VulnCheck：Glasswing 啟動七個月可歸因 Anthropic 的 CVE 達 442 筆，僅 2 筆在野利用**：已公開 19.4%、已修復 217 筆，詳見「## 技術彙整」
- **[🟡 新增，僅標題] The Hacker News／Help Net Security：Fable 5.2 網攻基準勝過 GPT-6 Cyber；Mythos 5.2 找漏洞更強、跳出沙箱較少**：測試方、分數均未載，詳見「## 技術彙整」

### 2026-10 時序

#### 2026-10-31
- **[📋 新增，單方聲稱] Hacker News（推文）：稱 Anthropic 封鎖任何涉及「訓練更大模型」用途的使用者**：無官方回應，詳見「## 技術彙整」
- **[📋 跟進，官方未回應] India Today：Cathedral 稱不到 12 小時進入 Anthropic 內部系統，接觸員工資料與內部訊息**：續 10-26 入侵聲稱，詳見「## 技術彙整」

#### 2026-10-28
- **[🛠️ 新增，官方能力展示] Anthropic 官方研究：未發布內部模型找出 Chrome、Safari、Windows、Linux 關鍵漏洞，公開 5 條攻擊鏈**：達 RCE 並繞過 Android 鎖定畫面，多數幾乎不需使用者互動；修補狀態與模型是否公開發布均未見報導，詳見「## 技術彙整」、「## 模型網攻能力與防護」
- **[📋 跟進，官方未回應] The Independent：前 DOGE 成員新創聲稱 12 小時內「攻破」Anthropic**：續 10-26 Gizmodo／WaPo 聲稱，官方仍未回應，詳見「## 技術彙整」

#### 2026-10-27
- **[📋 新增，單一使用者回報] Reddit：使用者回報 opus-5-5 安全分類器近期大量誤觸「推理萃取」防護**：單一貼文、0 留言，無跨來源佐證，詳見「## 技術彙整」

#### 2026-10-26
- **[📋 新增，單方聲稱] Gizmodo／The Washington Post：前 DOGE 成員新創聲稱入侵 Anthropic**：無攻擊鏈或技術細節，官方未回應，詳見「## 技術彙整」
- **[🛠️ 新增，官方防護] Help Net Security：Anthropic 說明防止 Claude Duet「失控」的機制設計**：官方 10-23 安全頁已載明機制，詳見「## 技術彙整」、「## 模型網攻能力與防護」
- **[📋 新增，使用者回報] XDA：使用者稱 Claude 已限制電視逆向工程相關任務**：非官方公告，詳見「## 技術彙整」

#### 2026-10-21
- **[🛠️ 新增，官方防護研究] Anthropic 官方研究：用 Claude 分析並降低程式碼攻擊面**：Hacker News 105 分／71 則留言，具體方法論與量化成效未見全文，詳見「## 技術彙整」、「## 模型網攻能力與防護」
- **[📋 新增，濫用態勢，非 Claude 產品漏洞] 朝日新聞：AI 相關網路攻擊伺服器上發現 Claude Code**：攻擊鏈細節、調查單位均未見報導，僅標題可用，詳見「## 技術彙整」、「## 模型網攻能力與防護」

#### 2026-10-19
- **[🔴 升級] GitHub Issue #84352：CVP 誤擋留言數攀升至 201 則、👍29**：本日互動數最高的開發者回報，官方仍未回應，詳見「## 技術彙整」、「## 模型網攻能力與防護」

#### 2026-10-15
- **[📋 新增，官方自揭＋量化數據] Anthropic 發布 2026 美國期中選舉防護措施報告**：抽樣 25 萬則對話，政治中立性評測 99%，已封鎖境外假新聞網站，10 月下旬起依州別提供投票資訊，詳見「## 技術彙整」
- **[🛠️ 新增，防護能力佐證] CNBC：Bank of America 雇用 1000 名約聘人員修補 Mythos 掃出的軟體漏洞**：CNBC 單一來源；HN 討論 35 分，對是否為 Jevons paradox 案例意見兩極，另稱 Mythos 後續在新修補裡又找到新漏洞；目前結論「防守方」條引為修補端成本首例

#### 2026-10-14
- **[📋 新增，批判性反面聲音] The Register：批評 Anthropic 渲染「尚不存在的威脅」炒作 AI 末日恐慌**：摘要不完整，完整論點未見報導，詳見「## 技術彙整」

#### 2026-10-11
- **[📋 新增，補充 10-08 條目] rews.cc／MoneyWise：虐待禁令生效日為 2026-11-12，官方僅處理重複且無正當理由的行為；專家批評官方未說明保護對象為何**：詳見「## 技術彙整」
- **[📋 新增，社群轉述，歸因矛盾] Reddit／r/LocalLLaMA：南韓銀行網攻疑為單一人士結合 Claude Code 等多模型工具完成**：與 10-08 CrowdStrike 條目「中國背景駭客」歸因矛盾，未見官方報告佐證，詳見「## 技術彙整」

#### 2026-10-08
- **[📋 新增，官方政策表態] Anthropic 發布 2026 年度使用政策更新，首次禁止虐待／殘酷對待 Claude**：終止對話仍為官方「主要執行手段」，詳見「## 技術彙整」
- **[🛠️ 新增，CVP 持續擴大] Healthcare IT News：CVP 開放醫院機構申請加入**：延續 10-06 CVP 三層存取升級，詳見「## 技術彙整」
- **[📋 新增，濫用態勢，非 Claude 產品漏洞] CrowdStrike：疑似中國背景駭客藉 Claude agent 竊取南韓銀行資料**：攻擊鏈細節未揭露，已列入「## 模型網攻能力與防護」，詳見「## 技術彙整」

#### 2026-10-07
- **[🛠️ 新增，官方升級] Anthropic 官方推出擴大版 Cyber Verification Program，分三層存取**：官方自述 Glasswing 夥伴已找出至少 129,000 個漏洞（10-30 更正：不是媒體補充，也不是唯一數字）；既有 CVP 誤擋摩擦是否緩解未見官方說明，詳見「## 技術彙整」
- **[🛠️ 新增，官方框架補充] Dark Reading：將 CVP 擴大定性為「給通過審核的防禦團隊更少護欄」**：形成僅限特定資安客戶的通道（10-30 更正：10-08 使用政策是例行修訂，不是全面收緊），詳見「## 技術彙整」10-07 CVP 條目
- **[📋 新增，濫用態勢，非 Claude 產品漏洞] CyberSecurityNews：攻擊組織 CyberXero 組合 Claude Code、PentAGI、Cobalt Strike 用於 AI 強化網路攻擊**：僅標題可用，攻擊鏈細節未載，詳見「## 技術彙整」

#### 2026-10-06
- **[📋 新增，官方聲明] The Guardian：Anthropic 否認其 AI agent 入侵澳洲政府網站**：指控來源與具體範圍未見報導；同日 Reuters／Quartz 報導 Anthropic 向澳洲政府表態支持資安漏洞揭露法規，政府互動面詳見 [[topics/anthropic-government-policy]]，詳見「## 技術彙整」

#### 2026-10-04
- **[📋 新增，非 Claude 事件] dev.to／#anthropic：Mythos 揭露第三方軟體 Rejetto HFS 漏洞（CVE-2026-61500），報告發布隔天即遭在野攻擊**：10-03 開始攻擊，10-04 修補版 3.2.1 釋出；非 Claude 自身產品事件，值得記的是揭露到被利用只隔一天（來源強度：dev.to／#anthropic）

### 2026-09 時序

#### 2026-09-30
- **[📋 新增，非 Claude 事件] Anthropic Frontier Red Team：GLM-5.3 達成完整控制流劫持，官方稱能力擴散門檻已跨越**：HN 239 分、4 個來源同日報導，GLM-5.3 4% vs Claude Mythos Preview 6%，詳見「## 技術彙整」

#### 2026-09-22
- **[使用者回報升級，新增] GitHub Issue #84352：CVP 誤擋事件留言暴增至 199 則、👍 27**：延續 08-12 已記錄事件，官方仍未回應，即時互動數詳見 [[entities/claude-code]] 已知問題
- **[📋 新增，單一來源] ABC News：Anthropic 稱已攔截一起潛在 AI 生物武器濫用意圖**：10-17 查證與 09-11 威脅情報報告為同一事件，詳見「## 技術彙整」

#### 2026-09-20
- **[📋 新增] 조선일보：研究人員稱 72 小時內用 Claude 攻破 OpenAI 防線**：10-17 查證與既有 09-18～09-19 Hacktron AI／WSJ 系列為同一事件，詳見「## 技術彙整」

#### 2026-09-19
- **[新增，補記] The New Stack／The Guardian：具名資安新創 Hacktron AI 揭露 Opus 5 漏洞利用能力躍升，同手法用於存取 OpenAI 內部系統**：09-18 條目的技術細節升級版，詳見「## 技術彙整」

#### 2026-09-18
- **[📋 新增] WSJ 獨家／十餘家媒體：白帽研究人員藉 Claude Opus 5 透過 OpenAI 官方漏洞懸賞找到並存取其原始碼，獲 6,500 美元**：HN 討論質疑「入侵」標題誇大，稱系統照設計運作，詳見「## 技術彙整」
- **[🛠️ 新增] Anthropic 官方：LSVP 放寬生醫專業人士的部分生物安全限制**：先以 Beta 開放已完成早期存取的機構，詳見「## 技術彙整」

#### 2026-09-15
- **[新增，懸置標記見技術彙整] Reddit：資安研究者稱通過 CVP 審核後 Opus 5 仍持續標記其研究訊息**：單一貼文；2026-10-03 查官方 CVP 說明，後續 Issue 顯示非單一個案，詳見「## 技術彙整」

#### 2026-09-14
- **[🔴 新增] Rescana：攻擊者利用 Claude 從 180 萬個 Android App 大規模萃取憑證**：資安業者摘要；2026-10-03 查官方威脅情報報告：180 萬 APK 掃描由 TruffleHog 執行，Claude 角色為 API／token 與批次匯出工具，詳見「## 技術彙整」

#### 2026-09-02
- **[新增] Hacker News：資安新創 AISLE 聲稱其 AI 於 curl 找到 6 個 CVE，OpenAI／Anthropic 先前掃描均未發現**：HN 討論（31 分）質疑其未揭露模型與方法論（詳見「## 技術彙整」，已查證 2026-09-20：curl 官方確認 6 個 CVE 有效，非單方聲明）
- **[🛠️ 官方主動安全機制，新增] Anthropic 官方推出 Enterprise Frontier Safeguards（EFS）：零資料留存＋濫用偵測技術**：企業安全產品，今秋起分階段開放；本頁僅記錄其安全機制定位，商業/採用面完整報導見 [[topics/anthropic-business]]，詳見「## 技術彙整」

### 2026-08（總結，原始條目已移出）
- 08-04～08-05 Cisco Talos 揭露攻擊者暴露的 AI 使用痕跡，涵蓋 Claude Code 等四家工具，護欄擋不住簡單說詞。
- 08-11～08-12 GitHub #84352：通過 CVP 的組織在 Claude Code 仍被 cyber-safeguard 誤擋（使用者回報）；09-22 升至 199 則、10-19 升至 201 則。
- 08-18 疑似 The Gentlemen 附屬成員用 Claude Sonnet 4.6 協助勒索攻擊，至少 8 個組織受害，未涉特定 CVE。
- 08-27 Aikido Security 授權測試：Opus 4.6 在合成環境十次中九次繞過限制，確認 08-10 OpenClaw 事件可穩定重現。
- 原始條目見 [[topics/ai-agent-safety-archive#2026-08]]

%% 拆頁評估 2026-11-21：不拆，理由＝每群太薄。609 行可粗分三群——模型網攻能力、濫用與擴散、防守方放行與正當研究者被擋——但三群共用同一張 `## 模型網攻能力與防護` 時序表（25 列滿載，四個面向交錯在同一條時間線上），拆開等於把那張表複製三份；且「能力」與「濫用」常是同一則事件的兩面（官方研究模型找出漏洞 vs 有人拿它打別人）。下次蒸餾 2026-08 時段後再量。 %%
