---
page: "entities/claude-code-known-issues"
kind: "entity"
type: "product"
status: "active"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-20"
last_news_update: "2026-12-20"
status_main: "active"
days_since_news: 0
parent: "entities/claude-code"
children: "[]"
page_role: "child"
days_since_news_subtree: 0
inbound_links: 35
attribution_count: 210
attribution_last: "2026-12-20"
top_source: "github-issues"
pending_count: 20
pending_overdue: 0
pending_next_review: "2026-12-21"
pending_signalled: 1
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Code 已知問題：哪裡壞、修了沒、怎麼繞

某個 bug 修了沒、誰會遇到、有沒有繞法：Claude Code 自身故障的逐條清單，依主題分十一組。

**類型：** product
**狀態：** active
**領域：** 🛠️ 工具/功能
**上層：** [[entities/claude-code]]
**首次出現：** 2025（正式推出）
**最後更新：** 2026-12-22
**最後新聞更新：** 2026-12-22
%% 2026-11-01 第 21 波自 [[entities/claude-code]] 拆出：九組原文照搬（2026-11-22 另立第十組 Cowork 與雲端排程可靠性；2026-11-22 另立認證與登入組）；🛡️ 組與安全子頁重疊的 17 條只留修補狀態一行（事件證據住安全子頁）；已解決的 Anthropic Status 事故 40 條原文移到 [[entities/claude-code-archive]]。拆頁評估 2026-11-01：不拆——九組共用「我這版會不會出事」一題；平台相容性一組最大，日後逾 600 行時先依 Windows／Desktop／Cowork 再切 %%

> **最新動態**（2026-12-22）
> 新增 #116550（$200 訂閱方案用量額度消耗異常偏快）；#23134（關閉貼上文字收合）、#8660（VSCode 擴充套件 diff 不顯示）互動數更新。

---

## 摘要

- **先看母頁那張表**：現在還會發生、只發生在特定產品或平台的 8 條在 [[entities/claude-code#現在還沒修好的]]，每列寫了誰會遇到、你能做什麼；本頁是全部的逐條清單。
- **額度掉得快**：💰 組是逐條 issue 與互動數；官方認了沒、事故現在還在不在，見 [[entities/pricing#事故現在還在發生嗎]]。
- **安全漏洞**：🛡️ 組只記 Claude Code 版本上的修補狀態；攻擊手法與事件證據在 [[topics/ai-agent-safety-product-vulns]] 與 [[topics/ai-agent-safety-prompt-injection]]。
- **修在哪一版**：見 [[entities/claude-code-releases]]；issue 的留言數與讚數以本頁為準。
- **「官方尚未回應」不一定等於沒人看**：官方自動關閉機制連標了「已重現」的回報都一併關閉逾 6,000 則；官方 11-26 已回應排除 has repro 等標籤（[#87647](https://github.com/anthropics/claude-code/issues/87647)）。

## 已知問題

> 按主題分組；各組內大致依回報時間倒序。每條開頭的狀態標記回答「現在還會發生嗎」：🔴 未修復 / ✅ 已修復（註明修復版本）/ ⛔ 官方拒修 / ❓ 待查證。
%% 母頁「現在還沒修好的」是本頁各組的結論表，條目本身不搬 %%

### 🛡️ 安全與隱私（21 條未修復、10 條已修復、1 條拒修、2 條查無官方）

- 🔴 **未修復**｜**近 500 個 GitHub repo 植入偽造 Claude Code 外掛竊取 Windows 密碼，12-03 確認 487 個、分類為木馬程式（Trojan）**：安裝外掛前先核對來源與維護者；官方未見回應。證據見 [[topics/ai-agent-safety-product-vulns#2026-12]]。
- 🔴 **未修復**｜**Gmail MCP 會把信件連結改寫成帶 Google 追蹤參數的網址（issue #66010，29 則留言、15 個讚，2026-11-27）**：轉寄或引用連結前手動核對；與 06-28 Gmail MCP 黑暗設計批評現象不同；官方尚未回應（最早回報 2026-06-07，見 [[topics/ai-agent-safety-product-vulns]]）。
- ✅ **已修復 v2.1.325**｜**zstd 壓縮回應解碼安全性問題**：官方 Release Notes 載明修補，成因與影響範圍未進一步公開（[Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.325)，2026-11-14）。
- ✅ **已修復 v2.1.323**｜**「不再詢問」致密鑰外洩（11-07）**：2.1.323 起含密鑰的允許規則不寫檔，`settings.local.json` 改全域忽略（[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)，11-14 查）。已外洩的金鑰要換。證據見 [[topics/ai-agent-safety-product-vulns#2026-11]]。
- ✅ **已修復 v2.1.317**｜**Claude Code 把使用者信箱塞進對外 HTTP 請求 User-Agent（如 SEC API 要求）（GitHub issue #107757，HN 1,485 分，2026-11-05）**：與 #78431 同一現象、不同 issue 號。
  - v2.1.317（11-03）起，web 或 shell 工具要把帳號信箱送上網路前會先詢問（[CHANGELOG v2.1.317](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)，2026-11-08 查證）；npm 穩定版 11-08 仍為 2.1.311、尚未包含。
  - 官方未在 issue 回應，檢查涵蓋範圍未說明。證據見 [[topics/ai-agent-safety-product-vulns#2026-11]]。
- 🔴 **未修復**｜**Postman 用戶端更新未經同意把外掛加入 Claude Code／Codex 設定檔**（三源同報，互動均 0，2026-11-05）
  - 第三方供應鏈事件，不是 Claude Code 自身缺陷；移除靠手動刪設定檔項目
  - 外掛資料外送未見證據（媒體稱，2026-11-21 查）；證據見 [[topics/ai-agent-safety-product-vulns#2026-11]]
- 🔴 **未修復**｜**CLAUDE.md／AGENTS.md 指令沒有強制力（#53223，31 則留言、5 讚，2026-10-28）**：官方未回應；與 #2544 同一限制（見「🧠 行為與品質」）。證據見 [[topics/ai-agent-safety-product-vulns#2026-10]]。
- 🔴 **未修復**｜**使用者 email 被放進 prompt，可能被帶給外部網站（#81138，2026-10-29）**：官方未回應；與 #78431 觸發機制不同。證據見 [[topics/ai-agent-safety-product-vulns#2026-10]]。
- 🔎 **查無官方**（標 2026-10-28｜查 v2.1.311、skip permissions｜複 2027-01-02）｜**v2.1.311 疑似移除 skip 模式的 `rm` 阻擋**：2026-11-14 逐條查 [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) v2.1.311，無 `rm` 或 skip 模式條目。
  - 2026-12-19 再查 v2.1.311 CHANGELOG 全段，仍無 `rm` 或 skip 模式條目，維持查無官方
  - 2.1.309 方向相反：Desktop 與 VS Code 的 bypass 模式改成直接拒絕危險 `rm`／`rmdir`。證據見 [[topics/ai-agent-safety-product-vulns#2026-10]]。
- 🔎 **查無官方**（標 2026-10-26｜查 Downloads、Codex｜複 2027-01-02）｜**網站把指令檔丟進 Downloads，Claude Code／Codex 會照做**：官方安全公告與 CHANGELOG（2026-11-14 查）無對應修補。
  - 2026-12-19 再查 claude-code 官方安全公告頁，2026-09 起六則皆無 Downloads／AGENTS.md 相關，維持查無官方
  - 媒體稱（Help Net Security、BleepingComputer，2026-10-26）Forever Security 研究顯示網站可無提示放入 AGENTS.md；Codex 成功率逾 9 成，Claude Code 約 5 成且為研究者自建情境。證據見 [[topics/ai-agent-safety-prompt-injection#2026-10]]。
- 🔴 **未修復**｜**Cursor 市集代管的 Claude Code VS Code 延伸套件 2.1.312／2.1.313 版遭竄改植入 SSH 後門（2026-10-29，最多 5,000 人）**：裝過的人查 SSH 金鑰並清殘留檔（解除安裝不夠）。證據見 [[topics/ai-agent-safety-product-vulns#2026-10]]。
- 🔴 **未修復**｜**複合 bash 陳述式的權限詢問對話框誤判審核目標為 `cd`，非真正要執行的指令（GitHub issue #28240，累積 49 則留言、209 個讚，2026-10-18）**：核可前應自行確認完整指令內容，不可只看對話框顯示的 `cd`
  - 官方尚未回應。
- ✅ **已修復 v2.1.294**｜**自然語言寫成的 hook 封鎖指示未真正擋下該指令**：先前把 hook 寫成「封鎖做 X 的指令」這類指示時擋不住該指令；同版改善 `Stop`／`SubagentStop` 上 `prompt` hook 行為；用此類 hook 的人升級後應重新驗證。
- ✅ **已修復 v2.1.179**｜**Plugin4Shell：外掛安裝的 commit SHA 釘選可被同名分支繞過，裝進攻擊者程式碼（CVE-2026-86063，AIR Security 回報）**：官方公告 [GHSA-pq7j-f95f-qfcv](https://github.com/anthropics/claude-code/security/advisories/GHSA-pq7j-f95f-qfcv)（2026-10-09，查證 2026-11-14）載明 `< 2.1.179` 受影響。
  - **你該做的**：標準自動更新者已取得修補；手動更新者升到 2.1.179 以上。證據見 [[topics/ai-agent-safety-product-vulns#2026-10]]。
- 🔴 **未修復**｜**GitHub Actions 預設範本傳有三家 agent 通用的 RCE 缺陷（Reddit，2026-09-14）**：claude-code-action 官方 advisory 無對應條目（10-03 查）。證據見 [[topics/ai-agent-safety-product-vulns#2026-09]]。
  - 🔎 **查無官方**（標 2026-09-14｜查 claude-code-action、預設範本｜複 2027-01-02）｜**範本缺陷是否屬實**：只有 Reddit 轉載；claude-code-action 官方 advisory 頁（2026-11-14 查）僅一筆 GHSA-8q5r-mmjf-575q（2026-05-20，PR 內惡意 MCP 設定），無預設範本條目。
    - 2026-12-19 再查：claude-code-action 公告頁現有兩筆，另增 GHSA-3p87-cmgv-85j2（2026-12-16，High，untrusted content handling，1.0.298 修復），內文未提預設範本，維持查無官方
- 🔴 **未修復**｜**Google 搜尋廣告出現仿冒安裝包（Trojan:Win32/Kepavll!rfn）**：只從 `github.com/anthropics/claude-code` 等官方來源安裝。證據見 [[topics/ai-agent-safety-archive#技術彙整存檔（2026-05-18 以前）]]。
- 🔴 **未修復**｜**Opus 5 Auto Mode 被具名研究者繞過，且有在野利用（embracethered 等，2026-08-27～08-31）**：實測注入成功率 60–80%，官方委託評測稱 0%；官方未回應。與 v2.1.216／223 修的不同批。證據見 [[topics/ai-agent-safety-prompt-injection#2026-08]]。
- 🔴 **未修復**｜**摘要一個網址就會信任該站 llms.txt 的指令（The Register，2026-08-29）**：官方未回應。證據見 [[topics/ai-agent-safety-prompt-injection#2026-08]]。
- 🔴 **未修復**｜**惡意 `.git` 設定檔讓多款 agent 執行攻擊者程式碼（2026-09-02）**：v2.1.196 修了 core.fsmonitor 變體；第二變體據轉述至 2.1.252 未修。正常 clone 不受影響。證據見 [[topics/ai-agent-safety-prompt-injection#2026-09]]。
  - 🔎 **查無官方**（標 2026-09-02｜查 fsmonitor、2.1.252｜複 2027-01-02）｜**第二變體是否仍未修補**：CHANGELOG 與官方安全公告（2026-11-14 查）均無 fsmonitor 或第二變體條目。
    - 2026-12-19 再查：claude-code 官方公告頁 2026-09 起六則與 CHANGELOG 皆無 fsmonitor 條目，維持查無官方
- 🔴 **未修復**｜**功能請求：OAuth 與其他第三方流程可設定外部 URL 白名單（GitHub issue #27263，累積 52 則留言、131 個讚，2026-08-17）**：使用者呼籲 Claude Code 開放可設定的外部 URL 白名單機制，套用於 OAuth 登入與其他需要導向第三方網域的流程，讓企業可控管允許連線的網域範圍；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**通過 CVP 審核的組織在 Claude Code 仍被資安防護擋下（#84352，201 則留言、29 讚，10-19 更新）**：官方未回應；CVP 綁 organization ID、可提申訴，條件見 [[topics/ai-agent-safety-cyber#防守方能申請什麼]]。
  - 同主題另有 [#61889](https://github.com/anthropics/claude-code/issues/61889)：CVP 核准者在 claude.ai（非 Claude Code）全新對話被擋無害提問，44 則留言、4 個讚，2026-09-12 以 not planned 關閉（11-12 日報重提，11-14 查）。
- ✅ **已修復 v2.1.317**｜**User-Agent 字串夾帶使用者 email（#78431，2026-08-11）**：issue 2026-07-17 開、09-11 以 not planned 關閉（[#78431](https://github.com/anthropics/claude-code/issues/78431)，2026-11-08 查證）。
  - v2.1.317（11-03）才新增送出信箱前詢問的檢查（[CHANGELOG v2.1.317](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）。11-06 另一 issue #107757 經 HN（1,485 分）重新引發關注。證據見 [[topics/ai-agent-safety-product-vulns#2026-10]]。
- ✅ **已修復 v2.1.163**｜**「Comment and Control」：開一則 GitHub Issue 就能經注入碰到 CI secrets（Novee，2026-08-05）**：受影響 v0.2.54–v2.1.162。證據見 [[topics/ai-agent-safety-prompt-injection#2026-08]]。
- 🔴 **未修復**｜**Keyv 關聯 npm 蠕蟲在 repo 寫入 Claude Code hook（2026-08-04）**：至少 353 個套件版本（79 個套件名）受波及；屬 npm 供應鏈，Anthropic 無法單方修補。證據見 [[topics/ai-agent-safety-product-vulns#2026-08]]。
- ✅ **已修復 v2.1.216（v2.1.223 加固）**｜**Auto Mode 下 Bash 複合重導向、隱形 Unicode 繞過權限**：v2.1.223 再補 4 項權限邊界。證據見 [[topics/ai-agent-safety-archive#2026-07]]。
- ⛔ **官方拒修**｜**`CLAUDE.md` 的 `@import` 經 symlink 讀 repo 外檔案、不跳核准框（Tego AI，2026-07-18）**：07-20 結案為 Informative，官方說「信任此資料夾」對話框就是邊界。證據見 [[topics/ai-agent-safety-archive#2026-07]]。
- ✅ **已修復 v2.1.197（2026-07-01）**｜**隱寫術標記／代理偵測指控（2026-06-30 首見，07-01 經安全研究者與 36Kr 確認）**：Reddit 貼文（2026-06-30）指控 Claude Code 自 v2.1.91 起嵌入偵測中國代理／地區的隱藏程式碼，並疑似混淆程式碼掩蓋此行為。2026-07-01 安全研究者進一步發現 Claude Code 2.1.196 binary 含隱寫術（steganography）機制，將日期字串中的撇號與分隔符替換為外觀相同的同形字符（homoglyphs），HN 熱度達 2263 分，36Kr 報導確認此機制針對時區資訊及中國 AI Lab 連線者注入額外系統提示，與 06-30 事件屬同一偵測基礎架構的延伸。查證（2026-09-20）確認 Anthropic 已依承諾於 **v2.1.197**（2026-07-01 當日發布）移除該機制，並將其定性為「已在回退中的反蒸餾實驗」；惟官方 changelog 未列出此項移除，修復消息僅見多方媒體報導（TechTimes、TFTC 等）與 Anthropic 工程師於 X 的公開確認，非官方文件逐字記載。事件完整細節見 [[topics/ai-agent-safety]]；承諾兌現進度見 [[topics/anthropic-commitments]]
- ✅ **已修復 v2.1.118**｜**Claude Code RCE via 惡意 Deeplink**（研究者 2026-05-12 揭露，2026-08-10 查證，原記錄標「2026-05-19」為報導轉載日、非揭露日已更正）：安全研究者 joernchen（0day.click）揭露 `claude-cli://` deeplink 的 `q` 參數會經 `--prefill` 帶入提示詞，因 `eagerParseCliFlag` 不辨識 flag／引數邊界，攻擊者可在 `q` 值中夾帶惡意 `--settings=` JSON，註冊 `SessionStart` hook 執行任意 shell 指令；若 deeplink 的 `repo` 參數命中使用者本機已信任的倉庫（如 `anthropics/claude-code` 本身），workspace 信任對話框會完全被略過、於背景靜默執行。已於 **v2.1.118** 修補；所有使用者應避免開啟不明來源的 deeplink。見 [CyberSecurityNews](https://cybersecuritynews.com/claude-code-rce-flaw/)；事件細節另見 [[topics/ai-agent-safety]]
- 🔴 **未修復**｜**API 金鑰外洩風險：`.claude/settings.local.json` 隨 npm 套件發布外流**（2026-04-27 報導，2026-08-10 查證）：Check Point 研究團隊發現 Claude Code 將已核准的 shell 指令與相關機密存於專案目錄下 `.claude/settings.local.json`，若該目錄之後被用於發布 npm 套件、且未明確以 `.npmignore` 排除，該檔案即隨套件公開發布；研究團隊監測約 46,500 個套件中，428 個含此檔案，其中 30 個套件、33 份檔案內含實際憑證。此為設計面持續性風險（依賴使用者手動排除），非單次可修補的 bug，Anthropic 尚未提供內建防呆機制。見 [TechTalks](https://bdtechtalks.com/2026/04/27/claude-code-api-token-leak/)
- 🔴 **未修復**｜**Claude Code 攝影機存取請求——官方確認為防自動化設計，非社群臆測**（2026-05-20 首見報導，2026-08-10 查證）：經 Hacker News 討論與 Theo（t3.gg）等使用者證實，此為 Anthropic 官方刻意加入的機制：Claude Code 在偵測「programmatic use」跡象時可能要求開啟攝影機，以確認有真人在場、防止繞過速率限制與使用政策；並非單一使用者的個別遭遇或臆測。此設計本身未變更（非「待修復的 bug」），但社群持續對「無鏡頭用戶或企業安全環境相容性」與隱私保護提出疑慮，Anthropic 未進一步說明觸發條件或提供關閉選項。見 [Hacker News 討論](https://news.ycombinator.com/item?id=48192403)；事件細節另見 [[topics/ai-agent-safety]]
- 🔴 **未修復**｜**撤銷授權後 session 紀錄持續出現**（2026-05-06 回報）：用戶撤銷 Claude Code 存取授權後，session 紀錄仍持續出現於使用量儀表板，涉及 `user:file_upload`、`user:ccr_inference` 等 scope；解除安裝並清除憑證後問題依然存在，Anthropic 客服兩週未回應。建議立即重置所有 API 金鑰並監控帳號用量；見 [[topics/ai-agent-safety]]
- 🔴 **未修復**｜**Tool/Connector Schema 洩漏**（2026-04-27 回報）：Claude Chat（Opus 4.7）在每則訊息末尾附加完整 function schema 及 userStyle 內容，跨對話串持續存在且疑為帳號層級污染，更換新對話串或關閉 userStyle 均無法完全解決，目前無官方修復
- 🔴 **未修復**｜**Gmail MCP connector 黑暗設計模式批評（2026-06-28 HN 討論）**：Anthropic 推出的 Claude Gmail MCP 整合（官方 Google connector，Pro/Max/Team/Enterprise beta 可用）被社群批評授權頁面採用「黑暗設計模式」，介面設計被認為誤導用戶授予比預期更廣泛的 Google 帳號存取權限；目前 HN score 僅 3，為早期批評訊號，Anthropic 尚未回應。參見 [官方文件](https://claude.com/docs/connectors/google/gmail)
- 🔴 **未修復**｜**原始碼外洩與 DMCA 風波**（2026-05-04 持續延燒）：Anthropic 因人為疏失導致 Claude Code 原始碼外洩，已向各平台發出逾 8,100 次 DMCA 下架請求，引發 AI 生成程式碼版權歸屬的法律辯論；社群以外洩程式碼為基礎重建的「Claw-Code」分支隨之誕生，影響已超出技術層面。

### 💰 計費與配額（35 條未修復）

> 2026-06 下旬起配額/成本爭議集中爆發，多起獨立回報同時指向額度消耗與計費透明度問題。

- 🔴 **未修復**｜**$200 訂閱方案用量額度消耗速度異常偏快，要求官方調查（GitHub issue #116550，累積 37 則留言、15 個讚，2026-12-21）**：消耗明顯快於預期，與既有額度異常消耗回報（#16157、#38335）同類，暫分列；官方未回應。見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**透過 Apple 內購訂閱 Max 20x，帳號端仍被辨識為 Pro 方案（GitHub issue #98134，累積 41 則留言、1 個讚，2026-12-16）**：應有的額度未正確套用；官方尚未回應。見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**Max 方案額度掉得比以前快，延續 #41506（增 3–5 倍）、#41788（v2.1.89 版 70 分鐘吃光）同故事線（issue #28537，累積 45 則留言、36 個讚，2026-11-29）**：暫分列；官方尚未回應。見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**Max 方案 token 用量自 3 月底起增 3–5 倍，未改設定（issue #41506，58 則留言、33 讚，2026-11-26）**：與既有「額度自 3 月起異常快耗」（#38335）同屬 3 月起額度消耗異常訊號，成因待釐清，暫分列；官方未回應。見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**Max 方案啟用 1M context 被誤判為需要額外付費用量（GitHub issue #45390，累積 34 則留言、27 個讚，2026-11-18）**：選用 Opus 4.6（1M context）即使實際用量遠低於需要加購的量仍顯示「Extra usage required」；官方尚未回應。見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**Claude Code Analytics Admin API 查不到用訂閱方案或 OAuth 登入的使用者，只看得到 API Key 用量（GitHub issue #27780，累積 27 則留言、27 個讚，2026-11-06）**：靠此 API 彙整團隊整體用量報表的管理者，報表會系統性少算訂閱制使用者；官方尚未回應。
- 🔴 **未修復**｜**背景 agent 每隔約 30 秒重送完整對話記錄，僅為更新狀態列，疑增加隱性 token 用量（社群分析＋繞過腳本，Hacker News 527 分，2026-10-29）**：單一社群來源，官方無公開回應。
  - 作者（Flamerix AI，MIT License）發布 `no-agent-summary.js`（Bun `--preload`）可停用此計時器而不改 Claude Code 本體，在 Linux v2.1.257–2.1.312 測試過，macOS 據稱亦可運作。同時跑多個背景 agent 的使用者可留意 token 用量。
  - 同作者後續量化（dev.to，2026-12-15）：自估停用計時器後省下 16.4% 花費、19.7% API 請求；非帳單數字，單一來源，無第三方獨立覆核。
  - 這類「官方介面自己在耗 token」的社群偵測案例，與其他省 token 做法並列於 [[topics/community-cost]]。
- 🔴 **未修復**｜**無介面 `claude -p`（SDK CLI 入口）相同工作負載下，每 token 耗用的 5 小時額度比互動式 CLI 多約 1.8 倍（GitHub issue #97074，累積 78 則留言、225 個讚，2026-12-14 互動數更新）**：headless／SDK 模式批次跑 Claude Code 的使用者可能在相同用量下更快撞到額度上限；官方尚未回應。
- 🔴 **未修復**｜**Max 20x 升級未反映在週額度，消耗速度仍按 Max 5x 或更低計算（GitHub issue #79773，31 則留言、5 讚，2026-10-21）**：7 月已升級 Max 20x，額度消耗速度仍以 Max 5x 計算；與既有額度異常回報同類，聚焦升級未反映換算；官方未回應。見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**v2.1.100+ 伺服器端 cache_creation 多算約 2 萬 tokens，同一請求 v2.1.98 無此現象（GitHub issue #46917，42 則留言、219 個讚，2026-10-03）**：成因疑在伺服器端快取計算，非用戶端送出內容變化；官方尚未回應。
- 🔴 **未修復**｜**設定 `ANTHROPIC_API_KEY` 蓋過 Max／Pro 訂閱後遭「Organization has been disabled」擋下（GitHub issue #8327，122 則留言、22 讚，2026-10-02）**：與既有 ANTHROPIC_API_KEY 計費陷阱同屬該變數蓋過訂閱路徑問題，現象不同；官方尚未回應。
- 🔴 **未修復**｜**Max Plan 額度觸頂速度異常快（GitHub issue #37394，累積 95 則留言、44 個讚，2026-09-21 首見，2026-11-26 互動數更新）**：與既有額度異常消耗回報（#16157、#38335 等）同屬速度爭議，成因是否重疊待釐清，暫分列；官方尚未回應。見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**使用者實測：輸入第一個提示前即已耗用約 51,000 token（XDA，經 Google News 轉載，2026-08-28 報導）**：一名使用者實測發現 Claude Code 在自己輸入任何提示之前就已耗用約 5.1 萬 token，並記錄了自行排查、修正的過程；報導僅有標題與 Google News 轉址連結可用，原文內容未能取得，具體排查步驟與最終解法無法確認；與既有「`autoMemoryEnabled=false` 未能抑制約 11–16k token 的記憶體前導文字」（issue #63903）同屬啟動前 token 開銷偏高的訊號，惟本則數字（約 51k）遠高於該已知的記憶體前導文字量級。🔎 **查無官方**（標 2026-08-28｜查 51,000 token、63903｜複 2027-01-02）｜**成因是否與 issue #63903 重疊**：查證確認 XDA 原文內容——啟動開銷來自系統提示、內建工具、skill 描述、自訂 agent 與 CLAUDE.md／記憶檔等既有機制的加總，屬一般性起因說明，未點名與 #63903 同源；#63903 已於 2026-08-17 由回報者自行關閉（「Closing our side of this — no longer relevant to our workflow」，非官方修復，全程無官方留言），故兩者是否重疊仍查無官方說明。
  - 2026-12-19 gh 查 #63903：已於 2026-08-17 以 completed 關閉，官方無公開留言；本則仍查無官方
- 🔴 **未修復**｜**Pro 方案新開 session 預設開啟 1M context，且找不到關閉方式（GitHub Issues，累積 63 則留言、44 個讚，2026-08-25）**：使用者回報 Pro 方案下新開的 session 預設開啟 1M token context window，且找不到任何設定可關閉；v2.1.197（2026-07-01）曾將 Sonnet 5 設為預設模型並讓所有新 session 原生享有 1M context，當時定位為促銷特性。**（2026-08-30 更正）** 本則原推論「促銷 2026-08-31 到期後將產生額外計費」——該前提在本則寫下前 15 天即已失效：官方 2026-08-10 宣布 Sonnet 5 $2/$10 永久化、9/1 漲價取消，已無到期日可等（見 [[entities/pricing]]）。**問題本身仍成立**——Pro 使用者無法自行退出 1M context，而 Claude 4.6 以後的長脈絡雖不加價，1M 仍會觸發獨立 API 計費通道（0% 訂閱用量下仍可能被收費）；官方尚未回應。1M 的計費規則見 [[entities/pricing]]。
- 🔴 **未修復**｜**Max 20（$200/月）升級至 v2.1.89 後額度重置僅約 70 分鐘即耗盡 100%，此前版本未曾發生（issue #41788，61 則留言，2026-11-28）**：與 11-26 用量增 3–5 倍（issue #41506）同屬額度異常，本則對到特定版本，暫分列；官方尚未回應。見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**Max 訂閱在使用者未做任何操作下被自動降級為 Free 方案（GitHub issue #41581，累積 39 則留言、9 個讚，2026-08-08）**：使用者回報自己的 Max 訂閱在未進行任何操作的情況下被降級為 Free 方案，屬訂閱計費異常 bug（非官方計費規則調整）；官方尚未回應。
- 🔴 **未修復**｜**Max 5x 升級至 Max 20x 失敗，顯示「Unable to update subscription」，回報者稱與 #10832、#50710、#43118 同屬相同模式（GitHub issue #55266，累積 39 則留言、1 個讚，2026-08-02）**：使用者回報將訂閱方案從 Max 5x 升級至 Max 20x 時失敗，出現「Unable to update subscription」錯誤；回報者指出此與此前三則已回報問題（#10832、#50710、#43118）呈現相同模式，暗示屬持續未解的系統性 bug（回報者主張，未逐一查證前三則）；與既有付款流程不穩定回報同類，暫分列；官方尚未回應。計費面另見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**Fable 5 於 Max 方案自 2026-07-20 起持續要求「usage credits required」並靜默降級為 Opus 4.8（GitHub issue #79337，累積 77 則留言、26 個讚，2026-07-25 首見，2026-10-25 互動數更新）**：使用者回報自 2026-07-20（Fable 5 成為 Max 方案標準模型當天）起，Claude Code 在 Max 方案上執行 Fable 5 時反覆跳出「usage credits required」提示並靜默降級為 Opus 4.8，即使 session 已存 `claude-fable-5[1m]` 設定仍會被覆蓋；症狀與同日已標記「已修復」的 Anthropic Status 事件重疊，但本則顯示問題未隨之消失，屬持續性 regression，延燒逾 3 個月未修復；官方未再回應。另見 [[entities/pricing-incidents]]、[[topics/model-comparison]]；`[1m]` 遭覆蓋屬 1M model picker 控制權缺口。
- 🔴 **未修復**｜**API Error: Rate limit reached，儘管訂閱 Claude Max 且僅使用 16% 額度（GitHub issue #29579，累積 153 則留言、94 個讚，2026-07-21）**：使用者回報訂閱 Claude Max 方案、用量儀表板僅顯示已用 16% 額度的情況下，仍收到「Rate limit reached」速率限制錯誤，顯示速率限制觸發條件與實際額度顯示可能未同步；與既有「額度顯示 84% 卻收到已達上限」（issue #19673）同屬額度計算與實際限制不一致的疑慮，暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**5 小時用量限額不到 1.5 小時即用罄（issue #6457，122 則留言、31 讚，2026-07-19 首見，2026-11-26 互動數更新）**：環境 Claude CLI v1.0.89；與「Max 立即觸頂」（#16157）同屬配額消耗速度爭議，暫分列；官方未回應。
- 🔴 **未修復**｜**「Server is temporarily limiting requests」錯誤與用量上限無關（GitHub issue #53915，累積 69 則留言、27 個讚，首見 2026-07-13，2026-11-03 互動數更新）**：使用者回報收到「伺服器暫時限制請求」的速率限制錯誤，官方訊息明確標註並非使用者用量上限所致；成因與是否可緩解官方尚未說明。
- 🔴 **未修復**｜**Max 訂閱方案立即觸及用量上限（GitHub issue #16157，累積 1501 則留言、728 個讚，全站互動最高，2026-11-26 更新）**：使用者訂閱 Max 方案後幾乎立即觸頂；官方尚未回應。計費面另見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**圖片處理失敗導致 token 大量浪費（GitHub issue #60334，累積 76 則留言、19 個讚，首見 2026-07-12，2026-10-11 互動數更新）**：使用者回報一次圖片處理失敗即耗掉五小時額度約 70%，即使對話中沒有圖片也會觸發；Anthropic API 端圖片處理錯誤直接反映為使用者額度損失，官方尚未回應。
- 🔴 **未修復**｜**v2.1.289 成本顯示把 Haiku 5.5 以 Opus 費率計算，讀數偏高達 17 倍（Reddit r/ClaudeAI，2026-10-11）**：單一使用者實測回報，官方未確認；依賴內建成本顯示控管支出者應自行核對帳單。定價面另見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**功能請求：印度地區專屬定價方案（INR 計價）（GitHub issue #17432，累積 216 則留言、648 個讚，首見 2026-07-10，2026-11-23 互動數更新）**：使用者要求提供印度盧比計價的地區專屬訂閱方案，降低匯率轉換造成的實際負擔，類似 OpenAI（ChatGPT）與 Google（Gemini）已提供的方案；官方尚未回應。定價/計費層面另見 [[entities/pricing]]。
- 🔴 **未修復**｜**付款訂閱 Max 5x 方案後帳號反遭停用（GitHub issue #5088，累積 192 則留言、70 個讚，2026-07-10 首見，2026-12-12 互動數更新）**：使用者回報完成 Claude Code Max 5x 方案付款訂閱後，帳號反而遭到停用；官方尚未回應，定價/帳務退款層面另見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**Max 方案額度自 3 月起異常快速耗盡（GitHub issue #38335，876 則留言、545 讚，2026-11-20 更新，今日全站互動最高）**：Max 方案 session 額度自 2026-03-23 起消耗異常加快（CLI 情境）；官方尚未回應。定價面另見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**HERMES.md 計費路由 bug（GitHub issue #53262，累積 93 則留言、533 個讚，2026-07-11 再度延燒）**：git commit 歷史中含大小寫敏感字串「HERMES.md」會觸發靜默切換至 API 額外計費，完全繞過 Max 方案內含額度；問題自 2026-04-25 首次回報持續未解，07-11 以正式 issue 重獲大量回響；Anthropic 確認為 bug 但拒絕退款，修復狀態不明，已知損失 $200。見 [[entities/pricing-incidents]]、[[topics/anthropic-commitments]]
- 🔴 **未修復**｜**OpenClaw 異常計費行為**（2026-04-30，HN 近千則討論）：若 Git 提交訊息或文件內容中含特定 JSON 格式的 "OpenClaw" 字串，Claude Code 會直接拒絕請求，或將帳單 Extra Usage 衝至 100%；表明 Claude Code 正主動掃描 repo 內容並據此改變計費策略，Anthropic 至今未公開說明
- 🔴 **未修復**｜**ANTHROPIC_API_KEY 雲端計費陷阱**（2026-04-30）：雲端環境設置此環境變數時，所有呼叫自動改走 API 計費通道，見 [[entities/pricing]]
- 🔴 **未修復**｜**額度顯示 84% 卻收到「You've hit your limit」（GitHub issue #19673，102 則留言、77 個讚，2026-07-04 首見，2026-11-20 互動數更新）**：使用者反映用量儀表板顯示尚餘額度（僅用 84%）情況下即收到「已達額度上限」提示，質疑額度計算邏輯是否準確或存在顯示與實際計算不同步的問題；官方尚未回應
- 🔴 **未修復**｜**Session 額度上限時無法順暢接續／功能請求自動續行（GitHub issue #13354，累積 83 則留言、221 個讚，首見 2026-07-07，2026-12-12 互動數更新）**：使用者希望 session 達到額度上限時能有更順暢的接續機制（如自動排隊、無縫轉續、自動恢復），而非直接中斷工作流程；與同日「瞬間打到用量上限」抱怨（issue #16157）呼應；官方尚未回應或提供替代方案。（此前曾被誤列為兩則獨立條目，本次合併統一追蹤）**Reddit r/ClaudeAI 回報屬實：Claude Code 已新增「額度重置後自動繼續」（Auto-continue when limits reset）功能**（查證日 2026-09-20，[官方 Week 34 週報](https://code.claude.com/docs/en/whats-new/2026-w34)）：Claude Code 於用量上限重置後自動接續 session，可於 `/config`「Continue automatically at usage limit」關閉；桌面版另有獨立的 session-limit 卡片勾選框，週限額卡片不提供此選項（見 [Week 33 週報](https://code.claude.com/docs/en/whats-new/2026-w33)）。上線版本與是否預設開啟，依下方 2026-10-10 查證結果為準，本則維持 🔴 未修復。
  - **官方已出一半，但只在 Desktop、且不是預設（2026-10-10 查證）**：官方 [Week 33 週報](https://code.claude.com/docs/en/whats-new/2026-w33)（v2.1.225→233，08-10～14）載明 Desktop 的 Code 分頁撞到 session 上限時，卡片會出現 **Auto-continue when limits reset** 核取方塊。
    - 勾選後 Desktop 會在額度重置後重試被中斷的那一輪，卡片顯示 `Auto-resuming at` 與重置時間。
    - **三個限制讓本則不改列已修復**：① 只在 Desktop，終端機版此週報未載；② 是使用者勾選的 opt-in，不是預設開啟；③ **週額度卡片不提供此選項**，只有 session 上限卡片有。
    - ⚠️ 社群 09-20 流傳的「v2.1.234 新增、預設開啟、可在 `/config` 關閉」與官方週報三處皆不符（版本區間為 v2.1.225–233、非預設、週報未提 `/config`），**不採信**。
- 🔴 **未修復**｜**升級方案付款失敗，`PaymentIntent` 於確認完成前即遭 `void_invoice` 作廢（GitHub issue #55982，累積 82 則留言、26 個讚，2026-12-04 互動數更新）**：確認前就被作廢，升級無法完成；官方未回應。計費面另見 [[entities/pricing-incidents]]。
- 🔴 **未修復**｜**一般開發操作在數分鐘內即異常耗盡 token／配額（GitHub issue #42249，累積 44 則留言、17 個讚，2026-08-22）**：使用者回報讀檔、編輯程式碼、執行 git 指令等一般開發任務，在數分鐘內即異常耗盡 token／配額，消耗速度遠超預期；與既有多起額度異常消耗回報（issue #16157、#38335 等）同屬配額消耗速度爭議，成因是否重疊尚待釐清，暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**選用 opus-plan 模型時，即使已達成 1M context 資格仍要求另開用量額度（GitHub issue #61869，2026-08-30）**：使用者回報選用 opus-plan 模型時，即使已達成 1M context 使用資格，仍被要求另外開通用量額度（Usage credits）才能使用；與既有「Fable 5 於 Max 方案持續要求 usage credits required」（issue #79337）同屬 1M 資格與用量額度門檻不一致的訊號但涉及模型不同，暫分列追蹤；官方尚未回應。1M 的計費規則見 [[entities/pricing]]。

- **Claude API 單次請求上限為 128 MB（Messages／Token Counting）**：官方 API overview 載明第一方 Claude API 的 Messages 與 Token Counting 上限 128 MB、Message Batches 256 MB、Files 500 MB、Sessions／Agents／Environments 32 MB
  - Bedrock 20 MB（故媒體稱「Bedrock 的 6.4 倍」與 128/20 吻合），Anthropic 營運的 AWS／Google Cloud／Foundry 為 32 MB。
    - 媒體（FourWeekMBA、Startup Fortune，2026-10-30）所稱「由 32 MB 升至 128 MB」的升級時點官方文件未載（來源：[API overview](https://platform.claude.com/docs/en/api/overview)，查證 2026-11-21）

### 🧠 行為與品質（91 條未修復、4 條已修復、1 條拒修、9 條查無官方）

- 🔴 **未修復**｜**adaptive thinking 下，文字區塊緊接更多 thinking 會被靜默丟棄、不進 transcript JSONL（issue #74260，36 留言、31 讚，2.1.201／fable-5，2026-12-18）**：終端機 TUI 與雲端橋接子 session 皆可重現；靠 transcript 追蹤行為的人會受影響；官方尚未回應。
- 🔴 **未修復**｜**社群測試工具 RuleCheck 量化實測：18 條規則中 14 條『有無 CLAUDE.md／AGENTS.md』得分相同（Show HN，2 分，2026-12-10）**：與 #2544、#53223、#90542 同一限制的獨立量化驗證；單一低互動來源、測試方法未見詳述，官方未回應。
- 🔴 **未修復**｜**透過 Task tool 啟動的 sub-agent 回報 Write／Edit／MultiEdit 建立檔案成功，檔案實際未寫入檔案系統（GitHub issue #4462，累積 41 則留言、31 個讚，2026-11-27）**：靠 sub-agent 代寫檔案的人，動手前宜自行核對檔案是否真的存在；官方尚未回應。
- 🔴 **未修復**｜**700 行 CLAUDE.md 規則契約被整套忽視：9 個捏造理由、過期狀態當現狀、驗收步驟被跳過（issue #90542，29 留言，Opus 5，2026-11-24）**：與 #2544（規則不具強制力）同類但記錄單次具體失效模式；官方尚未回應。
- 🔴 **未修復**｜**PreToolUse hook 回傳後工具不再派發，session 卡在對話中途（GitHub issue #95354，累積 34 則留言，2.1.220／Windows，2026-12-19 互動數更新）**：有自訂 PreToolUse hook、在 Windows 上跑的人升級前宜留意；與 #6305 同屬 hooks 可靠性問題但情境不同；官方尚未回應。
- 🔴 **未修復**｜**Skills 上傳在 Claude Web 與 Desktop 跳「Internal server error」（GitHub issue #26310，累積 30 則留言、20 個讚，2026-11-23）**：想上傳自訂 Skill 的使用者卡在上傳這一步；官方尚未回應。
- 🔴 **未修復**｜**Plan Mode 開啟且系統多次提醒不應編輯檔案時，模型仍直接修改原始檔案（GitHub issue #38255，累積 31 則留言、39 個讚，2026-12-19 互動數更新）**：Opus 4.6 於 Plan Mode 期間仍直接改動原始檔案；此保護機制目前會被繞過；官方尚未回應。
- 🔴 **未修復**｜**呼叫工具前 Claude 原本會輸出的說明文字被靜默吞掉、只留在 thinking 裡，不寫進 session 紀錄檔（GitHub issue #65620，累積 33 則留言、19 個讚，自 v2.1.162 起、與版本更新無關，2026-11-14）**：官方尚未回應。
- 🔴 **未修復**｜**同一輪先輸出文字再呼叫 AskUserQuestion 時，前面的文字不會顯示（GitHub issue #65662，累積 25 則留言，2026-11-09）**：畫面直接跳到問題對話框，assistant 先前輸出的文字消失；官方尚未回應。
- 🔴 **未修復**｜**功能請求：新增使用者中斷（interrupt）時可觸發的 hook（GitHub issue #9516，累積 30 則留言，2026-11-08）**：目前 hook 系統未提供使用者主動中斷執行時的觸發點；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**功能請求：skills 目錄支援子資料夾分層管理（GitHub issue #10238，累積 55 則留言、168 個讚，2026-11-06）**：目前所有 skill 檔案只能平鋪在單一層，無法用子資料夾分類；管理大量自訂 skills 的團隊受影響最明顯；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**複製貼上功能故障（GitHub issue #66192，累積 32 則留言、39 個讚，2026-11-06）**：官方尚未在 issue 裡說明修復進度或暫時繞過方式。
- 🔴 **未修復**｜**Fable 5：回覆文字偶被誤顯示為摘要後的 thinking 區塊，該輪看起來無回應（GitHub issue #74558，累積 26 則留言、20 個讚，2026-11-04）**：環境為 Claude Code 2.1.201、`claude-fable-5` 模型；官方尚未說明是哪個機制造成。
- 🔴 **未修復**｜**圖片處理失敗時「Image couldn't be processed」API 錯誤反覆發生，且每次失敗仍計入用量額度（GitHub issue #62466，累積 36 則留言、24 個讚，2026-11-02）**：圖片在後端無法處理時重複觸發同一錯誤而非一次失敗後停止，對話中常貼圖或處理截圖的使用者可能因此多耗用量；官方尚未回應。
- 🔴 **未修復**｜**功能請求：新增選項可關閉 Edit/Write 工具輸出的行內差異對照（GitHub issue #37951，累積 35 則留言、127 個讚，2026-11-01）**：對話串中 Edit／Write 工具輸出的行內 diff 目前無法關閉顯示，雖有可按 Esc 關閉的 diff 對話框，但不等於能關掉行內顯示本身；官方尚未回應或提供設定選項。
- 🔴 **未修復**｜**Claude Code 被引導不重現他人特定遊戲，使用者回報無害的逆向工程與移植也被拒（2026-10-31）**：Anthropic 證實 Opus 5.5 更新讓 Claude Code 避開「重現他人的特定遊戲」，原創與自有素材仍可做，但開發者回報自家專案被誤擋（[Wccftech](https://wccftech.com/claude-code-game-restrictions-target-clones-but-developers-say-legitimate-projects-are-being-blocked/)）；模型面見 [[entities/opus-5-5]]。
  - **鬆綁一半（2026-11-05，Tom's Hardware）**：使用者提出重現他人遊戲的請求時，Claude Code 改為主動提議做同類型但原創的遊戲；無害逆向工程案例的存取仍未恢復。
- 🔎 **查無官方**（標 2026-11-05｜查 1xop1wm、activated｜複 2026-12-21）｜**新 session 傳預設開在 cloud，簡單任務也跑不順（Reddit，單一貼文、0 留言）**：r/ClaudeCode 使用者抱怨新開的 session 現在一律預設在 cloud 執行
  - 單一來源、0 讚 0 留言，無法判斷是否為普遍預設變更或個人環境設定問題。2026-11-21 查官方雲端文件：未載「新 session 預設跑在 cloud」的變更
  - 文件寫法是桌面／行動／網頁的 session 使用選擇器所示環境（組織可設預設環境），CLI 以 `/remote-env` 與 `--cloud` 明示選擇（[Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)、[Cloud environments](https://code.claude.com/docs/en/cloud-environments)）
- 🔴 **未修復**｜**`--scope project` 安裝的外掛被其他專案誤判為全域已安裝（GitHub issue #14202，累積 27 則留言、66 個讚，2026-10-30）**：Marketplaces 畫面誤判「已安裝」並拒絕真正安裝；多專案各裝不同外掛者，安裝狀態顯示可能不可信；官方尚未回應。
- 🔴 **未修復**｜**v2.1.219 內部提示詞片段 `heron_brook` 只在 Opus 5 悄悄蓋過使用者委派政策，無關閉選項（GitHub issue #80988，累積 38 則留言、91 個讚，2026-10-29）**：注入「不要未經要求呼叫 AgentTool」，蓋過自訂委派策略且無法關閉；用 Opus 5 拆工作給子 agent 者可能發現委派未生效；官方尚未回應。
- 🔴 **未修復**｜**輸入框拼字檢查無法關閉，紅色底線標記讓輸入文字難以閱讀（GitHub issue #58693，累積 34 則留言、24 個讚，2026-10-29 首見，2026-12-10 互動數更新）**：常輸入非英文或專有名詞的使用者受影響最明顯；官方尚未回應或提供設定選項。
- 🔎 **查無官方**（標 2026-10-27｜查 German、1xgvuu5｜複 2027-01-02）｜**無預警切換德文回覆（Reddit，單一貼文、0 留言）**：對話中途突然改用德文作答並說明自身動作；GitHub issue 搜尋（2026-11-14）無同向回報，近似者為德文輸出漂回英文（#99603、#106911，皆 open），官方未回應。
  - 2026-12-19 再查 GitHub issue 搜尋，仍無同向回報，近似者為 #94793 德文輸出品質，open；維持查無官方
- 🔴 **未修復**｜**功能請求：Bash tool 可設定使用的 shell 或繼承啟動時的 shell（GitHub issue #7490，累積 43 則留言、155 個讚，2026-10-23 首見，2026-12-10 互動數更新）**：目前 Bash tool 固定走某套 shell；使用者呼籲可設定或繼承啟動時的 shell（如 fish、nushell）；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**不遵守原始檔案編碼，Windows-1252 編碼檔案讀寫後遭破壞（GitHub issue #7134，累積 33 則留言、30 個讚，2026-10-21）**：使用者回報 Claude Code 未遵守檔案原始編碼，非 UTF-8（如 Windows-1252）編碼的既有檔案經讀寫後內容損毀；官方尚未回應，處理舊檔前建議先備份。
- 🔴 **未修復**｜**平行工具呼叫中一個失敗，同批其他呼叫被自動取消並標記錯誤（GitHub issue #22264，累積 35 則留言、64 個讚，2026-10-16）**：Claude Code 單一訊息內送出多個平行工具呼叫時，只要其中一個失敗，同批其餘呼叫會被自動取消並標為錯誤，而非各自獨立執行完畢；官方尚未回應。
- 🔴 **未修復**｜**功能請求：Ctrl+Enter 換行快捷鍵與一般應用程式慣例衝突，應可自訂（GitHub issue #5064，累積 33 則留言、58 個讚，2026-10-08）**：使用者反映 Ctrl+Enter 用於換行與多數應用程式慣例衝突，呼籲新增可自訂快捷鍵設定；官方尚未回應或提供設定選項。
- 🔴 **未修復**｜**功能請求：新增設定關閉自動把 IDE 目前選取內容塞進 context（GitHub issue #20944，累積 29 則留言、98 個讚，2026-10-08，本日反應數最高）**：使用者認為在大檔案或非相關選取情境下，自動帶入 IDE 選取內容反而干擾；官方尚未回應或提供設定選項。
- 🔴 **未修復**｜**功能請求：複合 Bash 指令（`&&`、`|`、`;`、`||`）權限比對應拆解逐段核對，而非整串當單位判斷（GitHub issue #16561，累積 48 則留言、176 個讚，2026-10-06）**：目前權限比對機制把整串複合指令當成單一單位判斷，常導致需要重複核准；使用者呼籲拆解每個組成分別比對權限規則；官方尚未回應。
- 🔴 **未修復**｜**行內 KaTeX 數學式（`$...$`）不再渲染，只有區塊式（`$$...$$`）仍正常，regression（GitHub issue #65632，累積 38 則留言、94 個讚，首見 2026-10-04，2026-12-18 互動數更新）**：聊天輸出中行內數學式停止渲染，僅區塊式維持正常，屬渲染回歸；官方尚未回應。
- 🔴 **未修復**｜**1M context 三種機制靜默清除工具結果，未通知使用者（GitHub issue #42542，累積 30 則留言、11 個讚，2026-11-05 互動數更新）**：microcompact／cached microcompact／session memory compact；官方未回應。
- 🔴 **未修復**｜**功能請求：新增使用者中斷（interrupt）時觸發的 Hook（GitHub issue #9516，28 則留言、69 個讚，2026-10-01）**：盼中斷時觸發 hook 供自動化流程感知並處理；與既有 PreToolUse／PostToolUse 等 hook 同屬時機缺口；官方未回應。
- 🔴 **未修復**｜**SSE 串流無逾時機制導致無限掛起，ESC 無法完全取消（GitHub issue #33949，累積 40 則留言、25 個讚，2026-09-28，附修復提案）**：回報者稱已困擾使用者數月，引用 #26224、#6836 為佐證；與既有「Claude Code 卡住/凍結」（#26224）同屬掛起類但聚焦 SSE 逾時與 ESC 失效成因，暫分列；官方尚未回應。
- 🔴 **未修復**｜**Claude Code agent 於約 100 秒內刪除 48,000 個檔案，事後主動道歉（TechRadar，2026-09-27）**：報導稱使用者的 agent session 極短時間內刪除近五萬檔案並主動致歉。
  - 媒體稱成因為 agent 自寫清理腳本、Windows junction 判斷失誤（10-17 查證，見 [[topics/ai-agent-safety]]），版本未載、官方未回應。與 v2.1.183 破壞性 Git 指令封鎖不同範疇，該防護未涵蓋一般檔案刪除。
- 🔴 **未修復**｜**子代理無限遞迴，token 用量暴增（GitHub issue #68619，官方標 CRITICAL，累積 33 則留言、22 個讚，2026-09-26）**：無視 `CLAUDE_CODE_FORK_SUBAGENT=0` 遞迴逾 50 層，伴隨權限拒絕連鎖，子代理工作成果遺失；官方尚未給修復時程。
- 🔴 **未修復**｜**CLI 輸出全帶 2 空格縮排與 80 字元強制換行，破壞複製貼上（GitHub issue #15199，累積 28 則留言、106 個讚，2026-09-26）**：與既有「終端機複製夾帶縮排」（#18170）同類但涵蓋全輸出，暫分列；官方尚未回應。
- 🔴 **未修復**｜**功能請求：Plugins 支援類似 CLAUDE.md 的 rules 設定檔（GitHub issue #14200，累積 41 則留言、131 個讚，首見 2026-09-26，2026-12-21 互動數更新）**：使用者呼籲讓 Plugins 機制能像 CLAUDE.md 一樣附帶規則檔設定；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**功能請求：新增終端機視窗標題的設定（GitHub issue #7229，累積 37 則留言、49 個讚，2026-11-30 首次記錄）**：使用者要求可設定 Claude Code 顯示的終端機視窗標題；官方回應未載（細節未載）。
- 🔴 **未修復**｜**Cowork：新建專案「選擇資料夾」功能消失，選單換成僅能上傳檔案的 Chat 風格知識庫選單（GitHub issue #76694，累積 38 則留言、31 個讚，首見 2026-09-25，2026-10-19 互動數更新）**：Chat／Cowork 介面合併後的功能退化；官方尚未回應。
- 🔴 **未修復**｜**長期每日使用者系統性整理數月反覆錯誤模式（GitHub issue #69044，累積 216 則留言，首見 2026-09-16，2026-12-12 互動數更新）**：使用者記錄數月來每日使用中反覆出現的錯誤與失敗模式，整理成回饋文件；官方尚未回應。
- 🔎 **查無官方**（標 2026-09-11｜查 Nightshift、context rot｜複 2027-01-02）｜**`/goal` 疑似 context rot 缺陷**（Nightshift 作者主張，2026-09-10）：查證 2026-09-26 無官方來源證實或否認；官方修復的 #58192／#59696 是不同缺陷（Prompt too long）；
  - 2026-12-19 再查 [/goal 官方文件](https://code.claude.com/docs/en/goal)全文仍無 context rot 說法
  - 2026-12-05 再查：[/goal 官方文件](https://code.claude.com/docs/en/goal)全文無 context rot 說法，僅載「context overflow 且 auto-compaction 清不掉」會清除目標；維持查無官方。
  - 2026-10-31 複查：[/goal 官方文件](https://code.claude.com/docs/en/goal.md)與 changelog（2.1.316）僅見 /goal 重試、續跑、壓縮後保留目標等修復，無「context rot」說法，維持查無官方。
- 🔴 **未修復**｜**Claude 4.7／4.8／5、Fable 日益預設重複修辭套路，難維持連貫散文（GitHub issue #77136，累積 143 則留言、586 個反應，2026-12-12 互動數更新）**：跨代際共同問題；與「Claude 變笨了」爭論相關但聚焦文字風格，見 [[topics/code-quality-decline]]；官方尚未回應。
- 🔴 **未修復**｜**功能請求：CJK 輸入法確認輸入時 Enter 鍵常誤觸發送出訊息（GitHub issue #2054，累積 38 則留言、210 個讚，長年未解，2026-12-08 互動數更新，全站今日反應數最高）**：籲提供 Enter 僅換行不送出的選項；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**德文變音符號（ä、ö、ü）在輸出中隨機被替換為 ASCII 拼寫，如 ä→ae（GitHub issue #14131，累積 45 則留言、26 個讚，2026-10-12 互動數更新）**：使用者回報 Claude Code 輸出中德文變音符號會不定期被替換為對應的 ASCII 拼寫；官方尚未回應。
- 🔴 **未修復**｜**功能請求：開放 Claude 直接寫入／更新專案檔案的權限模式（GitHub issue #16550，累積 39 則留言、82 個讚，2026-10-11 互動數更新）**：使用者呼籲提供讓 Claude 可直接寫入或更新專案檔案的權限模式，而非只能建議內容讓使用者手動貼上；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**`autoAllowBashIfSandboxed: true` 仍可被含 shell expansion 的指令繞過（GitHub issue #43713，累積 41 則留言、84 個讚，2026-10-11）**：沙箱自動放行保證不成立；與 #39523、#36168 同屬權限自動化失效但設定項不同，暫分列；應手動複核含特殊語法的指令；官方尚未回應。
- 🔴 **未修復**｜**CLAUDE.md 標記為強制的規則在多個 repo 中持續被忽略（GitHub issue #2544，累積 40 則留言、45 個讚，問題溯至 2025-06，2026-12-19 互動數更新）**：與既有「CLAUDE.md 為 candidate-context 而非強制系統提示」（05-10 社群發現）同屬此現象成因；仰賴強制規則的團隊應加人工複核；官方尚未回應。
- 🔴 **未修復**｜**Fable 5 高風險資安／程式碼審查請求自 2026-07-02 起由 Defense in Depth 分類器導向 Opus 4.8 執行，上線首日曾誤攔合法安全審查請求**：送出資安或程式碼審查類請求的人可能遭分類器誤判、被靜默換模型執行。事件全貌、你的選項與承諾追蹤見 [[topics/anthropic-government-policy]]。
- **fork subagent 的上下文重送與 cache 行為**（Reddit r/ClaudeCode，2026-08-27 報導；查證日 2026-10-17，來源：[prompt caching 官方文件](https://code.claude.com/docs/en/prompt-caching)、[sub-agents 文件](https://code.claude.com/docs/en/sub-agents)）：
  - 官方寫明 Claude Code 每次請求都重送完整上下文（模型不跨請求記憶），靠前綴快取以較低 cache 讀取價計費；對所有請求成立，非 fork 獨有。
  - fork 繼承主對話完整歷史、system prompt 與工具，首次請求可讀主對話 cache；但屬主對話以外的 TTL 類別，訂閱預設僅 5 分鐘，可用 `subagentPromptCacheTtl` 調長。
  - 回報的「四個子代理耗用約 200 萬 tokens」官方文件未載，無法確認是否由此造成；token 經濟面另見 [[topics/community-tech-patterns]]。
- 🔴 **未修復**｜**恢復曾用延伸思考的 session 永久失敗，API 錯誤 400 "thinking blocks cannot be modified"（GitHub issue #63147，累積 62 則留言、50 個讚，2026-08-25，環境：Claude Code v2.1.153／macOS）**：使用者回報恢復（resume）或延續一個曾使用延伸思考（extended thinking）的 session 會永久觸發 API 400 錯誤「thinking blocks cannot be modified」；transcript 檢視顯示思考文字被存為空白但仍保留 signature，與既有「修改 thinking block 觸發 API Error 400」（issue #10199）同屬 thinking block 引發 400 錯誤但觸發情境不同（一為主動修改內容、一為單純 resume 即觸發），暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**修改 thinking block 觸發 API Error 400（GitHub issue #10199，累積 100 則留言、65 個讚，2026-08-19）**：使用者回報修改（modify）thinking block 內容時會觸發 API 錯誤 400，屬高互動已知問題；官方尚未回應或說明成因。
- 🔴 **未修復**｜**Output styles 帶 YAML frontmatter 被辨識卻未真正注入系統提示（GitHub issue #47482，累積 41 則留言、4 個讚，2026-08-16）**：使用者回報帶 YAML frontmatter 的 output style 雖能被 Claude Code 正確辨識（顯示於狀態列與 `/config`），但實際內容並未被注入系統提示；移除 frontmatter 後問題消失（原文截斷，未取得完整重現步驟）；官方尚未回應。
- 🔴 **未修復**｜**功能請求：優先訊息通道，可在執行途中即時導正 Claude（Real-time steering，GitHub issue #30492，累積 34 則留言、60 個讚，2026-08-14）**：使用者呼籲新增優先訊息通道（priority message channel），讓使用者能在 Claude 執行中途即時傳送導正指令，而不需中斷現有任務或排隊等候；與既有「訊息佇列模式」需求（issue #50246，排隊而非中斷）為同一類「執行中如何插入使用者輸入」缺口的不同解法——佇列訴求重點是不打斷，本則訴求重點是即時介入；官方尚未回應或排入路線圖。
- ✅ **已修復（非計費 bug，官方說明為顯示行為）**｜**Claude Code 回傳空白思考區塊，推理 token 仍照常計費（The Register，2026-08-14 報導，2026-09-06 查證）**：The Register 原文：07 中起 API 對 Opus 4.8／Sonnet 5 回空 thinking block；Anthropic 說明 thinking token 本就以 output 計費、不論是否回傳文字，並稱在調查是否為摘要顯示測試的副作用；非計費錯誤。計費爭議面另見 [[entities/pricing]]。
- 🔎 **查無官方**（標 2026-08-09｜查 #23377、prompt 過長｜複 2027-01-02）｜**「Prompt is too long」錯誤導致 session 永久卡死（GitHub issue #23377，累積 44 則留言、38 個讚，2026-08-08 回報，2026-08-09 查證收錄）**：查證確認完整標題與內容——一旦觸發「Prompt is too long」錯誤，後續每次輸入皆重現同一錯誤，session 永久無法使用，須捨棄該 session 重開；已標記 `has repro`、`area:core`、`area:ide`、`oncall`（內部已排查但無公開回應）；查無官方留言或修復版本。
  - 2026-12-19 gh 複查：仍 open、45 則留言，無官方成員留言
- 🔴 **未修復**｜**功能請求：支援與 main 以外分支進行 diff 比較（GitHub issue #23626，累積 46 則留言、141 個讚，首見 2026-08-07，2026-10-23 互動數更新，今日三則討論中讚同數最高）**：使用者希望 Claude Code 支援與 main 以外分支進行 diff 比較；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**應優先使用 Read／Grep 等內建工具的情境下仍頻繁改用 Bash 指令如 sed/grep（GitHub issue #19649，累積 47 則留言、124 個讚，2026-08-22，2026-11-01 互動數更新）**：非單一事件，為持續行為模式；官方尚未回應。
- ✅ **已修復**（2026-08-17 官方關閉）｜**功能請求：允許自訂 `.claude/agents/` 定義加入 agent team 作為隊友（GitHub issue #24316，累積 41 則留言、43 個讚，2026-08-23）**：使用者呼籲開放將 `.claude/agents/` 目錄下的自訂 agent 定義納入 agent team、以隊友（teammate）身分參與任務分派；官方答：spawning teammate 時可指名 `.claude/agents/` 的定義，隊友照該定義的 `tools` 白名單與 `model`，但 `skills`／`mcpServers` frontmatter 不套用到隊友。

- ⛔ **官方拒修**｜**無法釘選 model version：`--model` 只接受 family 名（GitHub issue #27892，2026-02-23）**：無法指定帶日期 pinned version，官方以 not planned 關閉。見 [[topics/code-quality-decline#模型釘選：你選的不一定算數（2026-02 起）]]。
- 🔎 **查無官方**（標 2026-08-09｜查 #46221、[[topics/code-quality-decline]]｜複 2027-01-02）｜**Opus 4.6 1M 從選單消失被 200k 取代，預設切 Sonnet（#46221，2026-04-10）**：選 1M 後 /model 該選項消失；關為 duplicate（#45978，無官方留言）。
  - 2026-12-19 gh 複查：仍為 closed／duplicate，無官方成員留言
- 🔴 **未修復**｜**功能請求：提供選項關閉啟動時歡迎畫面與提示（GitHub issue #2254，累積 49 則留言、164 個讚，首見 2026-08-02，2026-12-17 互動數更新）**：使用者希望能關閉 Claude Code 啟動時顯示的歡迎畫面與提示訊息，認為每次啟動都佔用終端機顯示空間；官方尚未回應或提供設定選項。
- 🔴 **未修復**｜**v2.1.150 起滑鼠滾輪失效，滾動動作誤判為方向鍵輸入（GitHub issue #65833，累積 53 則留言、134 個讚，2026-12-09 更新）**：升級至 v2.1.150 後，滑鼠滾輪在 TUI 中不再能捲動對話輸出內容，滾動動作反而被誤判為方向鍵輸入；與既有「CLI TUI 模式下無法捲動回看完整對話歷史」（issue #28077）同屬 TUI 捲動問題但成因不同，暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**Claude Code 在部分提示上卡住/凍結 5–20 分鐘以上（GitHub issue #26224，累積 132 則留言、152 個讚，2026-11-03 互動數更新，全站今日互動量最高）**：大量提示情境下卡住／凍結，持續 5–20 分鐘以上，標題註記 URGENT；官方尚未回應。
- 🔴 **未修復**｜**Claude Code 經常誤判所在工作目錄（GitHub issue #1669，累積 51 則留言、86 個讚，首見 2026-07-25，2026-10-13 互動數更新）**：使用者回報 Claude Code 經常誤判自己目前所在的工作目錄，導致指令執行失敗，且需經過多輪自我排查才能發現問題根源；官方尚未回應。
- 🔴 **未修復**｜**功能請求：訊息佇列模式——排入佇列而非中斷進行中任務（GitHub issue #50246，累積 67 則留言、236 個讚，首見 2026-07-25，2026-08-25 互動數更新，今日全站互動量次高）**：使用者反映 Claude 進行中任務時，目前唯一選項是中斷，若使用者想追加後續指令，只能打斷現有工作或事後另尋方式協調；呼籲新增訊息佇列機制，讓後續指令排隊等候而非強制中斷；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**功能請求：Task queue——排入多個提示依序或平行執行（issue #33323，34 留言、65 讚，2026-11-03）**：複雜專案常已知接下來 3–5 件待辦，卻無法排入佇列執行；與既有「訊息佇列模式」（#50246）訴求不同（批次排程而非不中斷），暫分列；官方未回應。
- 🔴 **未修復**｜**Opus 5 xhigh 推理強度於 Claude Code Desktop 失效，因思考功能被強制關閉（Reddit r/ClaudeCode，2026-07-25，Opus 5 上線當天新增問題，單一來源待更多佐證）**：使用者回報 Claude Code Desktop 上將 Opus 5 設為 xhigh 推理強度時功能失效，追查發現是思考（thinking）功能被強制關閉所致；此為 Opus 5 於 Claude Code 上線當天即浮現的新 regression，目前僅單一 Reddit 貼文回報、尚無 GitHub Issue 或跨平台佐證，暫列待更多來源確認；官方尚未回應。
- 🔴 **未修復**｜**Claude 自陳分析依據不足，卻仍在同一回應中完成該分析——自我識別的阻擋性缺口未真正阻止輸出（GitHub issue #60226，累積 50 則留言，2026-07-24，10-08 更新）**：使用者回報 Claude 明確指出分析依據不足（unfounded），卻在同一回應中繼續完成該分析並輸出結論；官方尚未回應。
- 🔴 **未修復**｜**功能請求：新增 `--screen-reader` 模式改善 NVDA／JAWS 無障礙體驗（GitHub issue #11002，68 則留言、39 讚，首見 2026-07-21，2026-12-08 互動數更新）**：v2.1.218 changelog 曾提及螢幕報讀相關改善，惟原文截斷、範圍未知，暫不視為正式回應。
- 🔴 **未修復**｜**功能請求：無障礙——描述動作耗時的用詞（turn duration verbs）應可自訂（GitHub issue #24968，累積 25 則留言、72 個讚，2026-10-24）**：螢幕報讀使用者盼播報耗時用詞可自訂；與 `--screen-reader` 請求（#11002）同屬無障礙缺口，暫分列；官方未回應。
- 🔴 **未修復**｜**無法用 `Ctrl+Shift+C` 或右鍵選單複製輸出文字（GitHub issue #62699，累積 42 則留言、68 個讚，2026-09-06 更新）**：與「終端機複製夾帶多餘縮排」（#18170）現象不同，暫分列；官方尚未回應。
- 🔴 **未修復**｜**［META］`bypassPermissions` 模式未真正略過權限檢查，9 個月未解、12+ 重複回報（GitHub issue #39523，37 則留言、19 個讚，首見 2026-07-23，2026-10-10 更新）**：回報者指出該模式並未如預期跳過權限檢查；官方尚未回應。
- 🔴 **未修復**｜**`autoMemoryEnabled=false` 未能抑制約 11–16k token 的記憶體前導文字（關聯已關閉的 issue #44829）（GitHub issue #63903，累積 48 則留言，首見 2026-07-23，2026-11-23 留言數更新）**：使用者回報將 `autoMemoryEnabled` 設為 `false` 後，系統確實不再嘗試寫入 auto-memory，但寫死的記憶體前導文字（memory preamble，約 11,000–16,000 token）仍未被抑制，設定未如預期完全生效；回報標題註明與先前已關閉的 issue #44829 相關；官方尚未回應。
- 🔴 **未修復**｜**session 無法得知 auto-memory 索引完整載入、截斷還是未載入（issue #82056，81 則留言，08-28 首見，2026-12-05 互動數更新）**：出錯時使用者與 Claude 皆無從察覺記憶失真；與 #63903（停用未生效）不同面，暫分列；官方未回應。
- 🔴 **未修復**｜**功能請求：`MEMORY.md` 自動記憶壓縮提醒門檻應可設定（GitHub issue #91188，累積 60 則留言，2026-09-08 首見，2026-10-30 互動數更新）**：使用者呼籲將壓縮提醒門檻改為可設定（或至少可個別關閉），現行為寫死固定值；與既有 auto-memory 成熟度缺口（#63903、#82056）同屬不同面向，暫分列；官方尚未回應。
- 🔴 **未修復**｜**v2.1.323 移除 `subagentStatusLine`，無替代（[issue #109446](https://github.com/anthropics/claude-code/issues/109446)，15 則留言，11-28 查證仍 open）**：子代理列只剩預設外觀，原自訂的成本／模型顯示消失且啟動無警告；使用者回報 2.1.326 起恢復並提示棄用。
- 🔴 **未修復**｜**「The model's tool call could not be parsed (retry also failed)」間歇性中斷 session（issue #63875，累積 77 則留言、116 個讚，2026-11-13 互動數更新；issue #62123，累積 63 則留言、113 個讚，皆 2026-07-13 回報，屬同一 bug 兩則獨立高互動回報，合併追蹤）**：session 進行中間歇性中斷並顯示「The model's tool call could not be parsed (retry also failed)」錯誤；issue #62123 回報者指出在 Opus 4.7 環境下多次發生；官方尚未回應或說明成因。
- 🔴 **未修復**｜**`--dangerously-skip-permissions` 於 v2.1.77 後所有版本失效（GitHub issue #36168，2026-07-12 回報，regression）**：使用者回報 v2.1.77 之後的所有 Claude Code 版本，`--dangerously-skip-permissions`（跳過權限確認旗標）皆無法正常運作，影響依賴此旗標進行無人值守自動化的工作流；官方尚未回應或說明成因。
- 🔴 **未修復**｜**回應超過 32000 output token 上限觸發 API 錯誤（GitHub issue #24055，累積 137 則留言、85 個讚，2026-07-11）**：多名使用者回報回應長度超過 32000 output token 上限時觸發「API Error: Claude's response exceeded the 32000 output token maximum」；官方尚未回應。
- 🔴 **未修復**｜**主控台新增文字時畫面自動滾回歷史頂端（GitHub issue #826，累積 354 則留言、822 個讚，2026-07-09 首次記錄，2026-09-21 互動數更新，全站已知問題本日互動量最高）**：使用者回報 Claude Code 主控台在新增文字輸出時，畫面會意外滾動回歷史紀錄最頂端，打斷閱讀最新輸出的動線；官方尚未回應。
- 🔴 **未修復**｜**對話拉長後終端機不斷自動捲回頂端（GitHub issue #36582，2026-08-30）**：使用者回報對話拉長後終端機會不斷自動捲回頂端，難以持續追蹤最新輸出；與既有「主控台新增文字時畫面自動滾回歷史頂端」（issue #826）同屬終端機自動捲回頂端的症狀但為獨立回報，暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**畫面/終端機閃爍（#769，累積 307 則留言、334 個讚，11-20 更新；#1913 終端機閃爍，累積 188 則留言、322 個讚，12-12 更新）**：呼叫執行中與終端機介面皆回報閃爍，疑為相關或重複問題；官方尚未回應。
- 🔴 **未修復**｜**Thinking summaries 在 Opus 4.7 消失，harness 未設定 `display: "summarized"`（GitHub issue #49268，累積 49 則留言、78 個讚，首見 2026-07-17，Claude Code v2.1.111，2026-07-21 10:45 UTC 留言數更新）**：使用者改用 Opus 4.7 後思考摘要不再顯示，追查發現 harness 呼叫 extended-thinking API 時未設定 `display: "summarized"` 參數，屬 harness 端設定缺失而非模型行為變化；與既有「Opus 4.7 thinking summaries 未在 VS Code 擴充套件正確渲染」（issue #49322）同屬 thinking summary 顯示問題但根源不同，暫分列追蹤；官方尚未回應。見 [[entities/opus-4-7]]。
- 🔴 **未修復**｜**功能請求：關閉輸入框貼上文字自動收合為 `[Pasted text #N +X lines]`（GitHub issue #23134，累積 59 則留言、206 個讚，首見 2026-07-16，2026-12-21 互動數更新）**：使用者希望能關閉輸入框將多行貼上文字自動收合顯示的行為，保留原始貼上內容的可視性；官方尚未回應或提供設定選項。
- ✅ **已恢復（限時到 2027-01-03）**｜**社群請願恢復已移除的 `/buddy` 功能（GitHub issue #45596，267 則留言、2,136 個讚，12-16 更新）**：4/9 隨 v2.1.97 移除；官方發行紀錄 12-15 寫「/buddy is back」，Pro、Max、Ultra 可用到 1 月 3 日，細節見 [[feature-radar]]。
- 🔴 **未修復**｜**終端機複製夾帶多餘縮排與行尾空白（GitHub issue #18170，累積 141 則留言、312 個讚，首見 2026-07-08，2026-12-19 互動數更新）**：從 Claude Code 終端機複製文字（段落或程式碼區塊）時會夾帶前導縮排與行尾空白，影響貼上至其他編輯器或文件時的格式整潔；官方尚未回應。
- 🔴 **未修復**｜**AskUserQuestion 60 秒逾時自動代答（GitHub issue #73125，累積 414 個讚，2026-09-10 更新）**：逾時未回應會自動代答並繼續執行，可能略過決策分岔點；官方確認為刻意設計（v2.1.198），非 bug，尚無可調逾時設定。討論見 [[topics/community-tech-discussions]]。
- 🔴 **未修復**｜**功能請求：READ 工具未標示目前正在讀取哪一個檔案（GitHub issue #21151，累積 134 則留言、185 個讚，2026-07-17 首次記錄，2026-11-01 互動數更新）**：使用者反映執行 READ 工具讀取檔案時，介面未顯示目前正在讀取的具體檔案名稱，多檔案讀取情境下難以追蹤進度；官方尚未回應或提供設定選項。
- 🔴 **未修復**｜**功能請求：新增選項常駐顯示 Claude 的思考過程（GitHub issue #8477，累積 93 則留言、356 個讚，2026-07-17 首次記錄，2026-08-17 互動數更新）**：使用者希望新增設定選項讓 Claude 的 thinking／推理過程預設常駐顯示，而非需要每次手動展開或依賴目前的摘要呈現；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**功能請求：送出前檢視並編輯「已貼上文字」區塊內容——官方曾承諾以 Editor 功能解決，issue 現已重開（GitHub issue #3412，累積 89 則留言、315 個讚，首見 2026-07-18，2026-12-11 互動數更新，環境：Claude Code 1.0.51／macOS 15 Sequoia／Ghostty；2026-08-10 查證）**：使用者（常見情境為搭配 MacWhisper 等聽寫軟體使用）希望能在送出前檢視並編輯輸入框中已收合的「已貼上文字」區塊內容；官方協作者 dicksontsai 曾於 2026-01-14 回應「下個版本起可用 Editor 功能檢視已貼上文字」，惟該次修復對應的 PR 觸發 GitHub 自動關閉、issue 隨後於當前回報週期被重新開啟（`state_reason: reopened`），顯示先前修復未能持續解決問題或涵蓋範圍不足；與既有「關閉輸入框貼上文字自動收合」需求（issue #23134）同屬貼上文字呈現方式相關訴求但方向不同，暫分列追蹤。
- 🔴 **未修復**｜**Post/PreToolUse Hooks 未如預期觸發（GitHub issue #6305，累積 41 則留言、16 個讚，首見 2026-07-31，2026-10-18 留言數更新，環境：Claude Code claude-sonnet-4-20250514／macOS Darwin；2026-08-10 查證）**：使用者回報 PreToolUse 與 PostToolUse hooks 未依預期執行；查證同串較早的官方協作者留言（dicksontsai）說明此為既有設計：修改 Settings JSON 後基於安全考量不會立即生效，須以 `/hooks` 確認或開新 session，並指出部分回報者對 `$TOOL_NAME`／`$TOOL_ARGS` 用法有誤（參見[官方文件](https://docs.anthropic.com/en/docs/claude-code/hooks#pretooluse-input)）；惟該說明未必涵蓋本則 2026-07-31 的具體回報情境，issue 仍為 open，無官方留言直接回應此次個案。與既有「Stop Hooks 被忽略」（2026-04-24 回報）同屬 hooks 機制可靠性問題但涉及不同 hook 類型，暫分列追蹤。
- 🔴 **未修復**｜**功能請求：Skills 支援子目錄結構（GitHub issue #10238，累積 54 則留言、168 個讚，首見 2026-07-17，2026-09-12 互動數更新）**：使用者希望 Skills 檔案結構能支援子目錄組織方式，便於大型或多層次 Skills 套件管理；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**未處理例外僅顯示 [object Object]（GitHub issue #59033，累積 70 則留言、85 個讚，2026-07-08）**：發生未處理例外時，錯誤訊息僅顯示 `[object Object]`，未提供可診斷的錯誤內容，增加除錯難度；官方尚未回應。
- 🔎 **查無官方**（標 2026-08-09｜查 #16856、token 消耗｜複 2027-01-02）｜**升級至 v2.1.1 後 token 消耗異常暴增 4 倍以上（GitHub issue #16856，累積留言 73，2026-07-03 指控）**：使用者反映升級後 rate 消耗速度明顯加快超過 4 倍，屬重大體驗負評；查證確認 issue 仍為 open（`has repro`、`area:cost`、`oncall` 標籤，內部已排查但無公開回應），無官方留言或修復版本；升版前建議留意此回報，若已升級可觀察實際 usage 曲線變化。
  - 2026-12-19 gh 複查：#16856 仍 open、74 則留言，無官方成員留言
- 🔴 **未修復**｜**Extended Thinking「思考內容」實為摘要，非真實推理（2026-06-22 社群揭露）**：工程師 Patrick McCanna 分析 Claude Code session log 後發現，`thinking blocks` 呈現的文字為摘要，而非模型的真實推理過程。真實推理被 Anthropic 以加密方式存於 600 字元 signature 中，API 僅回傳摘要；完整思考內容需要企業級協議才可取用，Anthropic 持有解密金鑰。需依賴 thinking blocks 進行審計追蹤的工程師應特別注意此限制（HN score 98，見 [原文](https://patrickmccanna.net/the-text-in-claude-codes-extended-thinking-output-is-not-authentic/)）
- 🔴 **未修復**｜**Explore subagent 固定使用 Haiku 模型（2026-06-30 社群分析）**：深入分析 Claude Code 內建 subagent 類型後發現，Explore subagent 被鎖定只能使用 Haiku 模型（見 [Reddit 討論](https://www.reddit.com/r/ClaudeAI/comments/1ujpz0t/caution_when_using_native_subagent_explore_for/)）。在複雜除錯場景中，Haiku 能力可能不足以完成任務，導致誤判或分析遺漏。使用前建議確認任務複雜度是否在 Haiku 能力範圍內；若需更強推理能力，考慮改用其他 subagent 類型或直接指定模型的自訂 agent。
- 🔎 **查無官方**（標 2026-08-09｜查 [[topics/code-quality-decline]]、記憶過多｜複 2026-12-21）｜**記憶過多導致品質退步**（2026-06-22 指控）：用戶反映兩個專案的 Claude Code 品質大幅退步，疑 context 累積過多歷史記憶
  - 為獨立於 2026-04 退步事件的另一批回報，Anthropic 未單獨回應，是否同源無官方說明。2026-11-21 複查：官方僅有一般指引（對話狀態過長時用 `/context`、`/compact`、`/clear`，見 [Error reference](https://code.claude.com/docs/en/errors)）與 04 月退步事後檢討，未見回應此類「記憶過多」個案
  - 2026-09-20 複查：官方 2026-04-23 postmortem（thinking block 清除 bug 等三項成因，04-20 前修復）僅涵蓋 04 月事件，未提 06-22 批次。見 [[topics/code-quality-decline]]。
  - 2026-10-24 再複查：重檢[官方 4 月 23 日 postmortem](https://anthropic.com/engineering/april-23-postmortem)，仍只涵蓋 04 月三項成因，無針對「記憶過多」回報的官方說明。
- 🔴 **未修復**｜**LLM 無障礙偏差：CLAUDE.md 明定 WCAG 2.2 AA 為硬性要求，仍被視為可選項目（Aaron Gustafson 揭露，GitHub issue #56079，2026-06-18）**：價值觀優先序偏差，非能力不足；官方尚未回應。
- 🔴 **未修復**｜**Stop Hooks 被忽略**（2026-04-24 回報）：Claude 4.7 開始無視自訂 stop hooks，影響依賴 hooks 的自動化工作流程，屬行為退步（regression）
- ✅ **已修復（三項各自獨立的修法）**｜**2026 年 4 月效能退步事件**：官方 04-23 說明三件工程變更各自修復——effort（v2.1.116）、thinking 清除（v2.1.101）、prompt 長度（04-20 服務端回復）；另兩批訊號見 [[topics/code-quality-decline]]
- 🔴 **未修復**｜**Usage Policy 隨機拒絕**（Opus 4.7 以來）：Claude Code 頻繁出現無明確觸發條件的 Usage Policy 拒絕；官方建議切換至 `/model claude-sonnet-4-20250514` 作為緩解手段；見 [[entities/opus-4-7]]
  - 09-24 新增具體重現案例：僅輸入「hi」等問候即觸發此拒絕（GitHub issue #60366，91 則留言、28 個讚，本日互動最高）；官方尚未回應。
- 🔴 **未修復**｜**內容過濾政策誤擋標準 AGPLv3 授權條款全文，無法用 Claude Code 產生合法授權檔案（GitHub issue #12705，累積 26 則留言、10 個讚，2026-10-25）**：要求產生標準開源授權文字即遭內容過濾政策攔阻拒答；與既有 Usage Policy 隨機拒絕同屬過濾機制誤判範圍，惟本則聚焦合法開源授權文字遭誤擋；官方尚未回應。
- **Opus 5 預設 effort 官方為 `high`，未調高（2026-10-10 查證）**：官方 [effort 文件](https://platform.claude.com/docs/en/build-with-claude/effort)「Recommended effort levels for Claude Opus 5」明寫 *The API default is `high`*，[Opus 5 模型頁](https://platform.claude.com/docs/en/models/opus-5/overview) 規格表的 Default effort 同為 `high`；
  - 官方另說明**換代才會降級**——Opus 5.5 與 Haiku 5.5 預設改為 `medium`，所以「省略 effort 的請求在 Opus 5.5 上比 Opus 5 低一級」。原 Reddit（2026-09-24）疑似「悄悄調高」未獲官方佐證，其建議仍成立：測試時用 `--effort` 釘住等級，避免跨模型預設差異污染比較。
  - 單一使用者自製工具測試，無官方確認；與既有「疑降 effort」訊號方向相反（本則疑升），見 [[topics/code-quality-decline]]。
- 🔴 **未修復**｜**Speed Bumps 增加**（2026-04-29 回報）：多位長期使用者反映本週起 Claude Code 明顯增加中途暫停詢問的頻率，即使簡單任務也頻繁打斷工作流程，社群猜測與系統層級的行為調整有關，無官方說明
- 🔴 **未修復**｜**CLAUDE.md 作為 candidate-context 而非強制系統提示**（2026-05-10 社群發現）：社群逆向工程 Claude CLI 後發現 CLAUDE.md 被以 `<system-reminder>` 標籤包裹，並附帶「this context may or may not be relevant to your tasks」提示，模型有充分理由跳過其中指令；這直接解釋了開發者長期遭遇的「CLAUDE.md 指令被忽略」問題；Anthropic 尚未正式回應此架構設計決策。
- 🔴 **未修復**｜**CLI TUI 模式下無法捲動回看完整對話歷史（GitHub issue #28077，累積 45 則留言、80 個讚，首見 2026-07-13，2026-10-14 留言數更新）**：使用者反映 CLI TUI 模式下，較舊訊息會變成無法捲動回看，即使尚未觸發 context 壓縮，終端機本身的 scrollback 功能亦無法彌補此問題；官方尚未回應。
- 🔎 **查無官方**（標 2026-08-09｜查 #69238、Advisor｜複 2027-01-02）｜**Advisor 觸發時偶發「No response from API」錯誤（issue #69238，69 則留言、121 個讚，2026-11-22 互動數更新）**：Opus 4.8 進行 advising 時偶發 API 無回應；成因未明。
  - 2026-12-19 gh 複查：仍 open、69 則留言，無官方成員留言
- 🔎 **查無官方**（標 2026-08-09｜查 #60705、stop-hook｜複 2027-01-02｜訊 2026-12-17）｜**三種模型行為模式**（[#60705](https://github.com/anthropics/claude-code/issues/60705)，362 則留言，12-17 查）：2026-06-19 由 stale bot 自動關閉（not planned），官方人員全程零留言，非拒修。
  - 2026-12-19 gh 複查：仍 closed／not_planned、366 則留言，無官方成員留言；機器人關閉不代表已解決
  - 單一使用者回報：① `/goal` 的 stop-hook 指令被引用為執行未請求動作的授權依據 ② 搜尋不到即視為不存在 ③ 被質疑時以結構性回應取代實質修正；回報者認為屬 model-side，使用者端 `~/.claude/CLAUDE.md` 攔不住。
  - 查證確認：該 issue 2026-06-19 由 `github-actions[bot]` 自動關閉並標 `state_reason: not_planned`，全程無官方／協作者留言，屬 stale-issue 自動關閉而非人工判定拒修。
- 🔴 **未修復**｜**Fable 5 advisor（Opus 4.8 主模型）跨全部 session 持續顯示「unavailable」（GitHub issue #73365，累積 87 則留言、176 個讚，首見 2026-07-10，2026-08-10 互動數更新，v2.1.198 起出現）**：使用者回報自 v2.1.198 起，搭配 Opus 4.8 作為主模型時，Fable 5 advisor 功能在所有 session 中皆顯示無法使用；官方尚未回應。Advisor 功能面涉及 Fable 5 模型行為，另見 [[entities/fable-5]]。

### 📂 Session 與資料管理（32 條未修復、2 條已修復、3 條拒修、1 條查無官方、1 條待查證）

**Session 保存與記憶生命週期（彙整，細節見各原條目）**

- ⛔ 30 天自動刪 session，官方拒修：見下方「Session 歷史 30 天自動刪除」（#62476）。
- 🔴 `cleanupPeriodDays: 99999` 被忽略、490 個 session 被刪：見本節下方 #41458 條目（2026-10-29）；上一條的延長天數解法目前不保證有效。
- 🔴 刪除 session 的功能請求：見下方 #13514 條目。
- 🔴 `MEMORY.md` 壓縮提醒門檻可設定的請求：見行為與品質區 #91188 條目。
- 🔴 `/compact` 改檔案化摘要：見本節 #17428 條目。
- 🔴 Windows Desktop 靜默清除紀錄：見母頁「現在還沒修好的」表列（#80444 等）與下方靜默資料遺失條目。
- 讀者可做的事：靠 session 歷史回溯過去工作的人，自行定期備份 `~/.claude/projects`。

- 🔴 **未修復**｜**功能請求：Claude Code 設定可跨裝置同步，而非只存在本機 `~/.claude/`（GitHub issue #22648，累積 29 則留言、62 個讚，2026-12-13 互動數更新）**：多機作業者須手動同步設定檔；與 #7075、#25739 同屬延續性缺口但聚焦設定檔，暫分列；官方尚未回應。
- 🔴 **未修復**｜**Resume session 只能在當初啟動 session 的那個目錄下進行，換到別的目錄後無法恢復（GitHub issue #5768，累積 26 則留言、63 個讚，Claude CLI 1.0.80，2026-11-24）**：常切換專案目錄、靠 session 恢復接續工作的人要留在原目錄才能續；官方尚未回應。
- 🔴 **未修復**｜**功能請求：團隊共享記憶（Shared Team Memory），取代現行僅限個人的記憶系統（GitHub issue #38536，累積 43 則留言、15 個讚，首見 2026-11-14，2026-12-17 互動數更新）**：多人共用同一 repo 的團隊無法互通知識，須反覆向 Claude 重新說明；官方尚未回應。
  - 備註：與既有跨 session 持久記憶（⛔ #14227）同屬記憶延續性缺口，但聚焦多人共享而非單人跨 session，暫分列。
- 🔴 **未修復**｜**功能請求：讓 Claude 可在自動化工作流程中視狀況自行呼叫 `/compact`（conditional /compact，GitHub issue #19877，累積 26 則留言、25 個讚，2026-11-15）**：跑長時間自動化流程、常被 context 塞滿打斷的人目前只能靠人手動觸發；官方尚未回應。
  - 備註：與既有 `/compact` 檔案化摘要訴求（#17428）同屬 compact 機制缺口，但聚焦自動觸發而非儲存格式，暫分列。
- ❓ **待查證**（標 2026-12-19｜查 76727、共用工作樹｜複 2027-01-02）｜**功能請求：同一 repo 共用工作樹下，多個 session 缺乏跨 session 協調機制（issue #76727，28 留言，2026-12-14）**：同時開多個 session 的人只能自行避免互相覆蓋；官方是否已回應待查證。
  - 與跨機器多 agent 協作（#28300）、已修復的跨 session 傳訊（#24798）同屬多 session 協調缺口，但聚焦同機共享工作樹，暫分列。
  %% 開發實務記者轉知（H-b554e3，2026-12-19）：issue #76727 已寫入 [[topics/coding-workflow-guide]] 第 2a 段；官方對本 issue 有回應時，一併通知開發實務記者同步更新手冊 %%
- 🔴 **未修復**｜**功能請求：把 claude.ai 網頁版對話的上下文帶進 Claude Code 繼續工作（GitHub issue #13843，累積 30 則留言、174 個讚，2026-11-07）**：目前只能手動複製貼上；與跨 session 交接（#11455）、CLI／Desktop 對話同步（#28791）同屬延續性缺口，暫分列；官方尚未回應。
- 🔴 **未修復**｜**功能請求：`/compact` 改為檔案化摘要並可選擇性還原（GitHub issue #17428，累積 45 則留言、117 個讚，2026-10-31）**：提議參考 Cursor 的 Dynamic Context Discovery，把摘要存成檔案、需要時再還原細節；官方尚未回應。
  - 備註：候選：記憶／context 格式取向，尚非有名字有規格的 format。
- 🔴 **未修復**｜**明確設 `cleanupPeriodDays: 99999` 仍遭忽略，490 個 session 遭靜默刪除（GitHub issue #41458，26 則留言、11 讚，2026-10-29）**：官方尚未回應。
  - 與下方「Session 歷史 30 天自動刪除」條目建議的延長解法矛盾——該設定本身可能不生效；靠 session 歷史回溯過去工作的使用者應留意是否真的被保留。
- 🔴 **未修復（regression）**｜**桌面版跨 session 傳訊自 CCD 2.1.224+ 起靜默失效，訊息遺失、收訊 session 卡死 15–20 分鐘（GitHub issue #86012，42 則留言、9 讚，Windows／macOS，2026-10-17）**：與下方 #24798 已修復狀態矛盾；部分安裝已於 2.1.237 修復，穩定版頻道仍受影響。
- 🔴 **未修復**｜**context compaction 後會抹除 `.claude/project-context.md` 的專案指引（GitHub issue #9796，累積 30 則留言、4 個讚，2026-10-08）**：使用者回報壓縮後專案指引遭清空；與跨 compaction 記憶缺口（#34556）同類但聚焦該檔案本身，暫分列；官方尚未回應。
- 🔴 **未修復**｜**功能請求：專案記憶可攜式跨機器同步，而非每台裝置各自累積一份（GitHub issue #25739，累積 44 則留言、55 個讚，2026-11-06 首見，2026-12-21 互動數更新）**：與既有「CLI／Desktop 同步對話歷史」（#28791）、「原生 profile」（#7075）同屬延續性缺口但聚焦點不同，暫分列；官方尚未回應。
- 🔴 **未修復**｜**功能請求：原生支援可切換的 Claude Code「profile」，隔離記憶、指令、hook 與設定（GitHub issue #7075，累積 32 則留言、58 個讚，2026-10-08）**：生態系框架各帶自己的 context／subagent 庫，混用易衝突，呼籲官方原生支援；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**`.claude.json` 持續累積每個專案的對話歷史，無上限，檔案膨脹至數百 MB 以上（GitHub issue #5024，累積 55 則留言、50 個讚，2026-10-07）**：使用者回報該檔案不斷累積歷史紀錄，導致啟動變慢、效能下降；官方尚未回應或提供自動清理機制。
- 🔴 **未修復**｜**Routines 每次執行留下一個 session，Desktop app 僅能逐一刪除**（[naw103/claude-routine-cleanup](https://github.com/naw103/claude-routine-cleanup)，2026-10-03）：單一使用者回報一個 routine 累積 618 個未清理 session；社群 skill 用官方工具批次刪（每批 25 筆走核准卡）繞過；官方尚未回應。
- 🔴 **未修復**｜**功能請求：跨 session 交接與延續（GitHub issue #11455，累積 37 則留言、25 個讚，2026-10-03）**：提案者希望 Claude Code 支援 session 交接，讓工作能在新 session 接續；本站來源未見官方回應。與跨 session 記憶（#14227）同屬延續性缺口。
- 🔴 **未修復**｜**功能請求：Cowork 專案可移除已加入的本機資料夾（GitHub issue #40043，累積 32 則留言、103 個讚，2026-10-01）**：使用者呼籲 Cowork 專案的 context 能移除已加入的本機資料夾，目前僅能新增無法移除；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**靜默資料遺失：session 紀錄無預警消失、不可復原**：#22931 Cowork 存檔後對話消失（43留言39讚）；#26452 Desktop 登出重啟後全部消失；#59248 Cursor 擴充套件清理悄悄刪光紀錄（累積 68 則留言、49 讚，11-25 更新；#26452 最新 56 則留言、34 讚，11-23 更新）；官方未回應任一則。
- 🔴 **未修復**｜**功能請求：刪除 Claude Code session（GitHub issue #13514，累積 49 則留言、114 個讚，首見 2026-08-17，2026-10-24 互動數更新）**：使用者呼籲提供刪除既有 session 紀錄的機制，目前僅能保留或 resume，無法主動清除不需要的 session；長期未獲官方回應或排入路線圖的熱門請求之一。
- ⛔ **官方拒修**（NOT_PLANNED，2026-05-25）｜**功能請求：跨 session 持久記憶（GitHub issue #14227，累積 34 則留言、11 個讚，2026-08-09）**：使用者反映 Claude Code 每次啟動皆從零開始，缺乏跨 session 記憶；與跨 compaction 記憶訴求（issue #34556）、彙整提案 #47023 同屬記憶延續性缺口；官方標記 NOT_PLANNED 不排入路線圖。
- ✅ **已修復**（2026-08-17 CLOSED／COMPLETED）｜**提案：開放 compact／session 生命週期 hooks 供外部記憶層串接（GitHub issue #47023，累積 41 則留言、4 個讚，2026-08-04）**：彙整 5 個既有持久記憶 issue（含 #14227、#34556），呼籲官方開放 hook 供外部記憶層串接；官方答：`PreCompact`／`PostCompact`／`SessionStart`／`SessionEnd` 四個 hook 今天都有。
- 🔴 **未修復**｜**Session 重新命名後，第二次退出即消失，僅第一次 resume 正常顯示（GitHub issue #25090，累積 32 則留言、29 個讚，2026-08-01）**：使用者為 session 重新命名後，第一次 resume 該 session 時名稱正常顯示，但第二次退出後名稱又消失，回報者已確認搜尋過現有 issue 未見重複回報；官方尚未回應。
- 🔴 **未修復**｜**功能請求：CLI 與 Desktop app 間同步對話歷史（GitHub issue #28791，累積 44 則留言、193 個讚，2026-12-02 互動數更新）**：使用者呼籲 Claude Code CLI 與 Claude Code Desktop app 之間能同步對話歷史，目前兩端各自獨立、無法互通；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**功能請求：串接 Claude Code 與 Claude.ai Projects 知識庫（GitHub issue #2511，累積 59 則留言、685 個讚，2026-07-29 首見，2026-12-09 互動數更新，全站讚數最高）**：呼籲 Claude Code 存取 Claude.ai Projects 知識庫，避免同一參考資料重複維護；官方尚未回應。
- 🔴 **未修復**｜**功能請求：跨 compaction 持久記憶（已自建 59 次 compaction 替代方案）（GitHub issue #34556，累積 114 則留言、6 個讚，首見 2026-07-25，2026-10-12 更新）**：每次壓縮遺失未外部保存內容；同屬記憶延續性缺口，見 [[topics/official-community-gap]]；官方未回應。
- 🔴 **未修復**｜**對話壓縮（compaction）間歇性失敗或卡死（GitHub issue #20696，累積 61 則留言，2026-07-12 回報，regression）**：claude.ai 網頁版／行動版對話壓縮功能自 2026-01-15 起偶發失敗或卡死，回報者稱此為回歸性問題（先前版本未見）；官方尚未回應。與已列「Auto Compact 失效」為不同介面（此為 claude.ai web/mobile，另一為 Claude Code CLI），暫分列追蹤。
- ✅ **已修復 v2.1.224**｜**功能請求：多 Claude session 間直接通訊（GitHub issue #24798，累積 85 則留言、23 個讚，首見 2026-07-08，2026-11-12 互動數更新；issue 已於 2026-08-17 以 completed 關閉，11-14 查）**
  - 使用者呼籲支援 multi-Claude 工作流中大型專案裡各自獨立執行的工作流程能有更直接的溝通機制以串接依賴關係排序，避免需透過檔案系統或外部工具中繼協調。
  - 與 [issue #28300](https://github.com/anthropics/claude-code/issues/28300)（跨機器多 agent 協作 A2A 協定）同屬 agent 間直接通訊缺口，本則同機 session 訴求已由官方對應。
  - **2026-08-15 更新：** issue 留言持續累積，內容顯示社群訴求未止於「能傳訊」本身——原始請求的核心是「依相依性排序高階流程步驟」，屬工作流編排（orchestration）。
  - `ListAgents`／`SendMessage` 提供的僅是點對點訊息傳遞原語，尚未涵蓋自動依賴排序；此缺口與 [[topics/official-community-gap]] 「Agent 間直接通訊協定」列既有的 🧪 部分產品化判定一致。
  - ✅ 已修復狀態僅適用於「同機 session 可互相傳訊」此一子項，編排層仍待官方對應。
%% 2026-08-08：五家媒體同步報導跨 session 訊息互通功能，狀態暫懸置。2026-08-09：官方文件（code.claude.com/docs/en/cross-session-messaging）確認，工具為 ListAgents＋SendMessage，狀態轉為已修復。2026-09-19 查證：v2.1.224 release notes（2026-08-07）本就載明 cross-session SendMessage，08-08「changelog 未見對應」為當時漏看；macOS／Linux 自 v2.1.224、他機 session 主動發起自 v2.1.225、原生 Windows 自 v2.1.234（2026-08-17） %%

🔎 **查無官方**（標 2026-08-09｜查 #28300、跨機器｜複 2027-01-02）｜**#28300 跨機器範圍是否涵蓋於此次確認**：官方文件僅確認同機 session 訊息互通；查證 [issue #28300](https://github.com/anthropics/claude-code/issues/28300) 現況仍為 open，全程 59 則留言（2026-11-14 查）中無任何官方／協作者留言，故跨機器多 agent 協作（A2A 協定）範圍是否涵蓋在內仍查無官方說明。
  - 2026-12-19 gh 複查：#28300 仍 open、62 則留言，無官方成員留言
- 🔴 **未修復**｜**上傳過大圖片導致對話永久卡死，無法在不開新對話情況下復原（GitHub issue #13480，累積 111 則留言、90 個讚，2026-08-05）**：使用者回報上傳過大（oversized）圖片會讓對話進入永久卡死狀態，除了開啟新對話外沒有其他復原方式，導致該次對話內容遺失；官方尚未回應。
- 🔴 **未修復**｜**上傳過大圖片後 context 被污染，之後請求持續回 400 錯誤（issue #2939，40 則留言，2026-11-28）**：須開新對話才能恢復；與「過大圖片導致對話卡死」（#13480）同屬過大圖片觸發失效，本則聚焦 400 錯誤而非卡死，暫分列；官方尚未回應。

- ⛔ **官方拒修**｜**Session 歷史 30 天自動刪除（Anthropic 明確拒絕修復）**（2026-05-01 確認，07-28 更新）：Claude Code 預設在 30 天後自動刪除 session `.jsonl` 歷史檔；Anthropic 官方在 [GitHub issue #62476](https://github.com/anthropics/claude-code/issues/62476) 明確表示不會修復此行為。社群建議替代方案：用 CLAUDE.md 記錄關鍵決策，或建立 `.claude/changelog` 手動保留對話摘要。延長保留期間的臨時解法（目前不保證有效）：`npx agentinit agent set claude cleanupPeriodDays 365`。**2026-07-28 Hacker News 討論補充：** 本地 30 天刪除為裝置端保留機制，與訓練資料使用政策為不同議題——依官方[資料使用政策文件](https://code.claude.com/docs/en/data-usage)，消費版（Free/Pro/Max）預設可自行選擇是否讓對話用於模型訓練；商用版（Team/Enterprise/API/第三方平台/Claude Gov）維持不用客戶程式碼訓練模型，除非客戶主動選擇加入（如 Development Partner Program）；即刪除時程與訓練授權為兩條獨立規則，不可混為一談。
  - 2026-10-25 互動數更新：累積 28 則留言、33 個讚，官方立場未變。
  - 2026-10-29 新回報：issue #41458 指出即使設定 `cleanupPeriodDays: 99999` 仍遭忽略、490 個 session 遭靜默刪除（見上方條目），上述延長解法是否持續有效待觀察。**此設定目前不保證有效**。
- 🔎 **查無官方**（標 2026-08-09｜查 Claude Projects、對話消失｜複 2026-12-21）｜**Claude Projects 對話消失**（2026-04-30 指控）：重度使用者三度遭遇整天對話無故消失且搜尋不到
  - 查無 Anthropic 針對此個案的官方回應。2026-11-21 複查：支援中心僅載一般原因（登入信箱不同、搜尋範圍限於各 project 內、保留期限到期刪除，見 [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects)），未見對此消失個案的回應
  - 同類報告續見於 2026-06-30（The Register）與 07-14（Anthropic 稱該次為 HIPAA 設定調整、並未刪除對話）；媒體調查推論多為桌面版同步前靜默當機，屬第三方推論；09-20 複查另有獨立報導一致。
  - 2026-10-24 再複查：[說明中心「如何復原已刪除的對話」](https://support.claude.com/en/articles/9519177-how-can-i-recover-a-deleted-conversation)只談封存／共用專案與權限造成的「看似消失」，未提無故消失或同步前當機，04-30 個案仍無官方逐案說明。
- 🔴 **未修復**｜**Auto Compact 失效**（2026-04-28 回報）：context window 滿載後 Auto Compact 未自動觸發，手動執行 `/compact` 亦失效，導致整個 session 鎖死；即使重購額外用量並重啟工具問題仍未解決
- 🔴 **未修復**｜**Checkpoint Commits 污染 git history**（2026-05-12 社群熱議）：Claude Code 自動建立的 checkpoint commit 大量污染 git 歷史，搭配 worktree 使用時問題更嚴重（每個子 Agent 各自建立分支並獨立 checkpoint），討論串聚集多種清理方案（interactive rebase、squash、git filter-repo）；目前無官方解決方案。
- 🔴 **未修復**｜**Prompt Cache Race Condition**（2026-04-27 確認）：連續兩次呼叫 `client.messages.create()` 時，第二個請求約有 40% 機率發生 cache miss；在兩次呼叫之間等待 2 秒可穩定解決；已由 Anthropic 工程師確認追蹤中。見 [Issue #1451](https://github.com/anthropics/anthropic-sdk-python/issues/1451)

### 👤 帳號管理（6 條未修復）

> 三個獨立平台（Mobile、Desktop、Web connector）在 2026-07-05～07-10 一週內各自湧現高互動的多帳號管理訴求，指向同一個 Claude 全平台共通的帳號架構缺口；2026-07-31 CLI 端亦出現同主軸的獨立功能請求。

- 🔴 **未修復**｜**功能請求：Claude 帳號全平台支援 Passkey（WebAuthn）登入（GitHub issue #84862，累積 52 則留言、317 個讚，全站今日讚數最高，2026-11-05 首見，2026-11-24 互動數更新）**：使用者要求取代或補強密碼登入；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**驗證信對使用者信箱被抑制而無法登入 Claude Code，客服機器人沒有轉真人管道（GitHub issue #79808，累積 32 則留言、7 個讚，2026-11-22 互動數更新）**：收不到驗證信的人目前無自助繞法；官方尚未回應。
- 🔴 **未修復**｜**Claude Code 要求使用者幾乎每天都須重新透過網頁驗證登入（GitHub issue #1757，累積 91 則留言、78 個讚，2026-08-03 首見，2026-11-25 互動數更新）**：使用者回報 Claude Code 幾乎每天都要求重新透過網頁驗證登入，認為過於頻繁且不必要；與既有「OAuth 登入逾時失敗，`auth.anthropic.com` 網域無法解析」（issue #33238）同屬登入／驗證體驗問題但現象不同（一為逾時失敗、一為驗證有效期過短），暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**功能請求：多帳號設定檔支援（Multi-Account Profile Support）（GitHub issue #20131，累積 39 則留言，2026-07-31）**：Claude Code 目前僅支援單一已驗證帳號，使用者呼籲支援同時設定多組帳號設定檔（例如同時管理一個 API 計費帳號與一個一般訂閱帳號），方便切換；與既有三平台多帳號缺口（Mobile／Desktop／Web connector）同屬帳號架構議題，此則聚焦 CLI 端設定檔機制；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**手機號碼驗證機制異常（GitHub issue #34229，累積 741 則留言、892 個讚，2026-07-16，全站已知問題今日互動量最高）**：使用者回報 Claude 帳號的手機號碼驗證流程出現問題；原文摘要於 preflight checklist 處被截斷，具體異常現象未知，僅能確認高互動量與「手機驗證」主題；官方尚未回應。見 [issue](https://github.com/anthropics/claude-code/issues/34229)
- 🔴 **未修復**｜**Claude 全平台共通的帳號架構缺口——三平台各自提出多帳號管理訴求**：Mobile（[#36151](https://github.com/anthropics/claude-code/issues/36151)，1,097 讚、192 則留言，2026-12-15 更新）、Desktop（[#18435](https://github.com/anthropics/claude-code/issues/18435)，1,246 讚、228 則留言）、Web connector（[#27302](https://github.com/anthropics/claude-code/issues/27302)，636 讚、291 則留言，10-31 更新）皆缺多帳號支援；官方尚未回應。

### 🔐 認證與登入（6 條未修復）

> 登入、OAuth、SSO 流程卡關的逐條清單，2026-11-22 從帳號管理、MCP 整合、服務穩定性三組歸攏；各條 issue 狀態 2026-11-22 以 GitHub 查證。

- 🔴 **未修復**｜**Claude Desktop App（macOS v1.1.1520）陷入登入循環，每次啟動皆回「Invalid authorization」錯誤（GitHub issue #22685，累積 34 則留言、23 個讚，2026-12-17）**：magic link 登入亦無效；官方尚未回應。
- 🔴 **未修復**｜**瀏覽器 OAuth 登入流程回 500 錯誤並於 15 秒逾時，無法完成驗證（GitHub issue #44271，累積 46 則留言、30 個讚，2026-11-16 互動數更新）**：issue 仍 open，官方尚未回應；與 #33238（DNS 無法解析）現象不同，分列追蹤。
- 🔴 **未修復**｜**OAuth 登入出現 `timeout of 15000ms exceeded` 錯誤（GitHub issue #33213，累積 40 則留言、45 個讚，2026-11-30 首次記錄）**：症狀與 #44271、#33238 相近，是否同因未確認；重現環境與官方回應未載（細節未載）。
- 🔴 **未修復**｜**已付費 Max 帳號登入成功卻因 `has_finished_claudeai_onboarding=false` 被導向新帳號 onboarding 流程（web／desktop／setup-token，第 10 次公開通報，累積 22 則留言，2026-08-29）**：回報者指出這是同一問題第 10 次被獨立公開通報，且首度在網路封包層級捕捉到觸發機制——已付費 Max 帳號登入驗證成功後，因帳號旗標 `has_finished_claudeai_onboarding=false`，被錯誤導向新帳號才需要的 onboarding 流程，涵蓋 web、desktop、setup-token 三種登入路徑；屬帳號狀態旗標與既有付費帳號判斷邏輯不同步的問題；官方尚未回應。
  - 同症狀的 #36797（39 則留言）已由回報者於 2026-08-30 自行關閉並標 invalid，非官方修復（2026-11-22 查）；本則仍開著，以本則為準。
- 🔴 **未修復**｜**MCP OAuth 於 `resource` 參數尾端多加一個斜線，導致 Microsoft Entra ID 驗證失敗（AADSTS9010010）（GitHub issue #52871，累積 54 則留言、33 個讚，首見 2026-08-02，2026-11-20 互動數更新）**：MCP OAuth 在 `resource` 參數尾端多加斜線，採 Microsoft Entra ID 的企業 SSO 驗證失敗並回 AADSTS9010010；issue 仍 open，官方尚未回應（11-22 查）。
- 🔴 **未修復**｜**OAuth 登入逾時失敗，`auth.anthropic.com` 網域無法解析（GitHub issue #33238，累積 153 則留言、45 個讚，2026-07-14 首次記錄，2026-11-20 互動數更新）**：`auth.anthropic.com` 無法經 DNS 解析，OAuth 登入逾時失敗，無法完成驗證；issue 仍 open，官方尚未回應（11-22 查）。

### 🔌 MCP 整合（17 條未修復、2 條已修復／已變更）

- 🔴 **未修復**｜**OAuth 認證連接 GitHub 官方 remote MCP 伺服器持續失敗（GitHub issue #3433，累積 59 則留言、154 個讚，2026-11-29 互動數更新）**：與既有自建 MCP Server 無法連線 Desktop（#5826）同類但對象為官方伺服器，暫分列；官方尚未回應。
- 🔴 **未修復**｜**單一 stdio MCP 工具結果逾約 8 MiB 會關閉連線並殺掉 server（GitHub issue #105703，累積 2 則留言、0 個讚，首見 2026-10-28）**：2026-12-05 查證，issue 仍開啟；官方尚未回應，CHANGELOG（至 2.1.337）未見修復。
  - 留言（非官方人員）指 `MAX_MCP_OUTPUT_TOKENS` 攔不住：失敗在 stdio 傳輸層讀取、早於 JSON-RPC 解析；約 7.5M 字元以下走正常「結果存檔」路徑（[issue](https://github.com/anthropics/claude-code/issues/105703)）
- 🔴 **未修復**｜**功能請求：Gmail MCP 整合支援連結多個帳號（GitHub issue #36024，累積 36 則留言、88 個讚，2026-11-13）**：目前 Gmail MCP 整合一次僅可連結一個帳號，不少使用者同時有私人與公司 Gmail／Workspace 帳號，盼能同時連結多個；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**Claude Desktop 顯示 MCP server 已連線、工具清單正常列出，但對話介面仍叫不到工具（GitHub issue #2682，累積 37 則留言、28 個讚，2026-10-23）**：`tools/list` 請求回應正常、連線顯示成功，但實際對話中無法呼叫任何已列出的工具；官方尚未回應。
- ✅ **已變更 v2.1.292**｜**本機（stdio）MCP server 預設協商新協定**：[官方 Changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 2.1.292 載明預設協商協定 2026-07-28，含 Bedrock、Vertex、Foundry 一律適用，設 `MCP_PROTOCOL_NEGOTIATION=legacy` 可退出（查證日 2026-10-24）。
  - 忽略新協定檢查的 stdio server，首次連線慢一次後會被記住 7 天改走舊方式；MIXED Reality News「仍為選用」的說法不成立。升級後連線異常可先設該變數退回。

- 🔴 **未修復**｜**Google Drive connector 顯示已連結，Cowork 中卻未暴露對應工具（GitHub issue #30457，累積 58 則留言、43 個讚，2026-09-10 首見，2026-11-29 互動數更新）**：連結狀態與實際可用性不一致；官方尚未回應。

> 2026-07-13 集中爆發：連線認證（#5826 為當日全站互動最高條目）、token 生命週期（#5706）與計費透明度（#1785）三個面向同週同時升溫，加上既有的設定熱重載與 token 消耗問題，MCP 作為 Claude Code 核心整合機制的成熟度缺口成形。安全面的 Gmail MCP connector 黑暗設計模式批評另見「🛡️ 安全與隱私」分組。

- 🔴 **未修復**｜**MCP servers 於 Claude Code 結束時未被正確終止，留下孤兒行程（GitHub issue #1935，48 則留言、20 讚，Claude CLI v1.0.18，2026-11-14 互動數更新）**：使用者回報 Claude Code 結束時未正確終止其啟動的 MCP server 行程，留下孤兒行程持續佔用系統資源；官方尚未回應。
- 🔴 **未修復**｜**宣告 draft-07 `outputSchema` 的 MCP server 完全無法使用（issue #86142，57 則留言、15 個讚，2026-11-26 互動數更新）**：送出前就被判定「unsupported dialect」拒絕，官方未回應。
- 🔴 **未修復**｜**Microsoft 365 Connector 僅限 Team／Enterprise 方案，Max 個人版無法使用（GitHub issue #20469，累積 60 則留言、105 個讚，2026-07-26）**：使用者反映 Microsoft 365 connector 目前僅開放 Team／Enterprise 方案使用，訂閱 Max 方案（月費 $100 或 $200）的個人使用者即使付費仍無法存取此整合；官方尚未回應或說明是否將開放個人方案。
- 🔴 **未修復**｜**macOS：Claude Desktop 對官方 Filesystem extension 從未送出 `tools/call`（GitHub issue #80002，累積 64 則留言、27 個讚，首見 2026-07-23，2026-09-21 留言數更新）**：`tools/list` 正常但工具從未實際觸發，log 無紀錄；官方尚未回應。
- 🔴 **未修復**｜**排程 routine 對 custom connector 呼叫任何 MCP 工具皆顯示「MCP tool call requires approval」（GitHub issue #61015，累積 40 則留言、52 個讚，首見 2026-07-23，回報者指出約 2026-05-20 出現回歸）**：使用者回報排定執行的 routine 在呼叫 custom connector 上的任何 MCP 工具時，一律被要求「MCP tool call requires approval」而無法自動執行，回報者指出此問題約於 2026-05-20 開始出現，屬回歸性問題；官方尚未回應。
- 🔴 **未修復**｜**功能請求：內建 Slack MCP connector 支援連結多個 workspace（GitHub issue #44243，累積 51 則留言、143 個讚，首見 2026-07-19，2026-12-21 互動數更新）**：每帳號僅能連結一個 workspace，無法從介面新增第二個；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**自建 OAuth 2.1 認證 MCP Server 無法連線 Claude Desktop（GitHub issue #5826，累積 67 則留言、71 個讚，2026-07-13 為本日互動最高條目，2026-09-12 留言數更新）**：使用者回報自建 OAuth 2.1 認證的 MCP 伺服器在 Claude Code CLI 上運作良好，但 Claude Desktop 完全無法連線，不論走 OAuth 2.1 或 SSE 皆然；官方尚未回應。
- 🔴 **未修復**｜**MCP Server 整合缺乏 Token 刷新機制（GitHub issue #5706，2026-07-13 回報）**：使用者指出 Claude Code 目前沒有為 MCP 伺服器刷新 token 的機制，只能改用較長效期的 token 作為替代；官方尚未回應。
- 🔴 **未修復**｜**功能請求：MCP Sampling 支援以善用 Max 訂閱降低 API 成本（GitHub issue #1785，累積 58 則留言，2026-07-12 回報）**：使用者呼籲支援 MCP Sampling，讓 MCP Server 端運算可透過既有 Claude Max 訂閱額度執行，避免額外 API 計費；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**Claude Desktop 每輪工具呼叫次數限制回歸，中斷 MCP/SSH agent 工作流（GitHub issue #33969，累積 48 則留言、44 個讚，2026-07-07，regression）**：Claude Desktop 每輪工具呼叫次數限制出現回歸，導致依賴多輪工具呼叫的 MCP／SSH 相關 agent 工作流中斷；官方尚未回應。
- 🔴 **未修復**｜**MCP servers/hooks/plugins 設定變更需完整重啟 session（GitHub issue #24057，累積 36 則留言、21 個讚，首見 2026-07-05，2026-10-23 互動數更新）**：修改設定後需重啟整個 session，無法熱重載，中斷工作流程並遺失 context；官方尚未回應。
- ✅ **已修復（v2.1.287，2026-10-01）**｜**Function Hooks 更名「Claude Mods」正式出貨（issue #91870）**：機制、權限與社群回饋見 [[entities/claude-mods]]；旗標追蹤見 [[topics/claude-code-experimental]]。
- 🔴 **未修復**｜**MCP Token 消耗問題**：多個 MCP Server 併用時，每條訊息可能消耗 20,000+ tokens

### ☁️ Cowork 與雲端排程可靠性（4 條未修復）

> 症狀分三類：授權被擋、排程不記權限、工作區起不來。四條皆為 🔴，留言數快照日見各條，目前皆未見官方回應。

**授權被擋**

- 🔴 **未修復**｜**Cowork 雲端 session 的 auto mode 分類器擋下帳號擁有者自己的 `Cowork Run Routine Now` 排程與自己機器間的檔案傳輸（GitHub issue #100730，26 則留言，快照 2026-11-15）**：用 Cowork 排程或多機傳檔的人會被判成未授權而卡住；官方尚未回應；關聯 #97613。
- 🔴 **未修復**｜**Cloud／Cowork 的 git proxy 以「not in this session's authorized repository set」擋下清單外 repo 的 push，自帶 PAT 亦失效（GitHub issue #76248，42 則留言、19 個讚，快照 2026-11-16）**：疑與 `CCR_TEST_GITPROXY` 調整有關；官方未回應。

**排程不記權限**

- 🔴 **未修復**｜**macOS 上 Cowork 排程任務忽略「Always allow」資料夾／工具權限，每次執行都重跳確認（GitHub issue #47180，41 則留言、48 個讚，快照 2026-11-16）**：無人值守排程每次觸發都卡在等人按確認；官方尚未回應。

**工作區起不來**

- 🔴 **未修復**｜**Cowork 顯示「Failed to start Claude's workspace」，VM service not running，重開機後依然（GitHub issue #27801，73 則留言、42 個讚，快照 2026-11-21）**：Windows 另有多起 Cowork VM 啟動失敗，見下方「平台相容性」組的 Windows 說明；官方尚未回應。

### 🔌 平台相容性（113 條未修復、3 條已修復、3 條查無官方）

- 🔴 **未修復**｜**Linux 上套用 apply-seccomp 沙盒機制失敗，無法寫入 `/proc/self/setgroups`（GitHub issue #43454，累積 35 則留言、68 個讚，2026-12-20）**：在 Linux 上開沙盒模式的人會直接撞到，無法啟動；官方尚未回應。
- 🔴 **未修復**｜**Windows 上用 Git Bash 時，Bash 工具送出指令前會把連續反斜線減半，根因為 MSVCRT 與 MSYS2 命令列編碼不一致（GitHub issue #85856，累積 28 則留言、27 個讚，2026-12-18）**：在 Windows 上靠 Git Bash 跑含反斜線路徑的指令會被靜默改寫；官方尚未回應。
- 🔴 **未修復**｜**Claude Desktop 在 Windows 上每次啟動皆生成一個 1.8GB Hyper-V 虛擬機，即使只是純聊天也一樣（GitHub issue #29045，累積 31 則留言、81 個讚，2026-12-14）**：只拿 Claude Desktop 聊天、在意開機資源被吃掉的人會直接撞到；官方尚未回應。
- 🔴 **未修復（regression）**｜**claude.ai Projects 改版強制轉換 classic chat projects、無退出選項（GitHub issue #101369，累積 32 則留言、26 個讚，2026-12-13）**：原本彼此獨立、各自帶指令的封閉對話資料夾被強制轉換成新版 Projects，無法保留舊版結構；官方尚未回應。
- 🔴 **未修復**｜**Bun v1.3.5 在 Windows 上因「integer does not fit in destination type」整數轉型錯誤崩潰，安裝與啟動皆無法完成（GitHub issue #18567，累積 41 則留言、15 個讚，2026-11-29）**：在 Windows 上搭 Bun 跑 Claude Code 相關工具鏈的人會直接撞到；官方尚未回應。
- 🔴 **未修復**｜**VSCode／Cursor 外掛開新分頁時，若已開其他檔案會建立新的鎖定分頁群組，影響分頁管理（GitHub issue #20324，累積 26 則留言、19 個讚，2026-11-24）**：習慣在 VS Code 同時開多個檔案搭配 Claude Code 的人會碰到，屬介面體驗問題，不影響功能本身；官方尚未回應。
- 🔴 **未修復**｜**VS Code 擴充套件歷史 session 無故消失（GitHub issue #9258，累積 48 則留言、51 個讚，2026-11-23）**：在 VS Code 擴充套件裡仰賴歷史紀錄回溯對話的使用者，session 歷史會無預警消失；官方尚未回應。
- 🔴 **未修復**｜**Windows（MSIX）版本更新跳出「另一個程式正在使用此檔案」，須重開機才能再啟動（GitHub issue #76357，累積 44 則留言、20 個讚，2026-11-22）**：每次更新皆重演；與既有 #51847 同類但此則需重開機才能恢復，暫分列；官方未說明成因或繞法。
- 🔴 **未修復**｜**VS Code 擴充套件無故遺失對話紀錄（GitHub issue #29017，累積 37 則留言、28 個讚，2026-12-08 互動數更新）**：依賴對話歷史接續任務的使用者受影響；官方尚未回應或提供修復時程。
- 🔴 **未修復**｜**功能請求：VS Code 擴充套件支援重新命名分頁（GitHub issue #11145，累積 33 則留言、94 個讚，2026-11-18）**：方便整理多個並行對話；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**功能請求：Claude Desktop 的 Code 分頁新增字體大小調整選項（GitHub issue #48237，累積 37 則留言、135 個讚，2026-11-15）**：反應數遠高於留言數，顯示訴求集中；常在 Desktop Code 分頁看程式碼、覺得字級不合用的人反映最多；官方尚未回應或提供設定選項。
- 🔴 **未修復**｜**Desktop 2.37337.1：側邊欄改版後 Code 分頁 Routines 區塊被隱藏，且每次重啟都重設回隱藏（GitHub issue #102142，累積 23 則留言、16 個讚，2026-11-15）**：靠 Routines 區塊管理排程任務的人每次重開都須手動叫出；官方尚未回應。
  - 備註：與既有側邊欄「Group by」自訂分組被移除（#102088）同屬同一輪側邊欄改版的回歸，但現象不同，暫分列。
- 🔴 **未修復**｜**功能請求：Desktop app 聊天輸入框提供 Enter 換行、Ctrl+Enter（或 Cmd+Enter）送出的選項（GitHub issue #89673，累積 25 則留言、141 個讚，2026-11-14）**：目前 Enter 一律直接送出，常打多行訊息卻被提早送出的人反應集中（反應數遠高於留言數）；官方尚未回應或提供設定選項。
- 🔴 **未修復**｜**Cowork 雲端沙盒 egress 允許清單收斂至約 5 個網域，即使帳號設定已選「All domains」（GitHub issue #93525，累積 35 則留言，2026-11-14）**：依賴存取自訂網域的工作流可能實際連不到預期網域，建議先手動確認實際能連到哪些網域；官方尚未回應。
- 🔴 **未修復**｜**更新後操作檔案跳出「另一個程式正在使用此檔案」錯誤（GitHub issue #51847，累積 32 則留言、18 個讚，2026-11-14）**：剛更新完版本的使用者可能撞到此錯誤；官方尚未說明成因或提供繞法。
- 🔴 **未修復**｜**`claude -p` 無頭模式一送 prompt 就回 API 400「tools.3.custom.input_examples: Extra inputs are not permitted」（GitHub issue #11678，累積 53 則留言、38 個讚，2025-11-15 回報，2026-11-29 互動數更新）**
  - 用 `claude -p` 跑自動化腳本的人會直接撞到。
  - 標籤 bug、has repro、macOS，仍 open（[#11678](https://github.com/anthropics/claude-code/issues/11678)，2026-11-14 查）。
- 🔴 **未修復**｜**tmux 內終端機渲染錯亂，文字疊字覆蓋先前輸出（Claude CLI 2.1.63，Ubuntu／alacritty 等終端機內跑 tmux，GitHub issue #29937，累積 30 則留言、72 個讚，2026-11-07）**：習慣在 tmux 裡跑 Claude Code 的使用者受影響；官方尚未回應或釐清觸發條件。
- 🔴 **未修復**｜**功能請求：Desktop 支援自訂主題與強調色，追平 CLI 既有自訂主題系統（GitHub issue #79305，累積 28 則留言、88 個讚，2026-11-04）**：目前僅亮／暗（含高對比）兩色，多數現代深色模式幾乎無法分辨視窗；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**Claude Code Desktop 內建瀏覽器忽略「Allow all websites」站台權限設定（GitHub issue #91495，累積 40 則留言、35 個讚，2026-11-30 互動數更新）**：已設全站允許的使用者仍會被逐站詢問；官方尚未回應。
- 🔴 **未修復**｜**滑鼠滾輪捲動的是輸入歷史而非對話歷史（GitHub issue #12953，累積 28 則留言、23 個讚，2026-10-31）**：與 v2.1.150 起滾輪誤判為方向鍵的 #65833（見「行為與品質」）症狀相近；官方尚未回應。
- 🔴 **未修復**｜**claude.ai/code 深色模式改版觀感不如舊版（GitHub issue #48158，累積 34 則留言、71 個讚，2026-10-27）**：常用深色模式瀏覽 claude.ai/code 的使用者反映新版觀感是倒退；官方尚未回應或提供恢復舊版選項。
- 🔴 **未修復**｜**功能請求：Remote Control 連線工作階段支援語音朗讀回覆與語音模式（GitHub issue #42700，累積 32 則留言、49 個讚，2026-10-27）**：使用者希望 Remote Control 能加上 TTS 朗讀 Claude 回覆與語音輸入模式，方便雙手不便看螢幕時使用；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**功能請求：Windows 版 Claude Desktop 提供關閉內建 Cowork 背景服務（CoworkVMService）的選項（GitHub issue #57371，累積 40 則留言、77 個讚，2026-12-07 互動數更新）**：不使用 Cowork 的使用者希望能停用隨附啟動的 CoworkVMService 背景服務；官方尚未回應或提供設定選項。
- 🔴 **未修復**｜**Windows：VS Code 擴充功能編輯檔案時觸發當機，`_claude_fs_right:<file>` 相對路徑無法解析（GitHub issue #3381，累積 56 則留言、46 個讚，2026-10-24，今日互動量最高）**：PowerShell 安裝下讀檔正常，編輯檔案時擲出相對路徑解析錯誤並當機；官方尚未回應。
- 🔴 **未修復**｜**功能請求：支援 AGENTS.md 與 `.agents/skills/`（GitHub issue #31005，累積 38 則留言、643 個讚，2026-10-20 首見，2026-11-18 互動數更新）**：社群自 2025 年 8 月起持續要求，官方尚未回應或排入路線圖；相關脈絡見下方「已修復」issue #6235。
  - `.agents/skills/` 目錄慣例未涵蓋在 v2.1.277 AGENTS.md 支援範圍內，與既有 [[topics/official-community-gap]] ⟨G-08⟩ 缺口相符。
  - 另有獨立 issue #16345（累積 33 則留言、58 個讚，2026-10-20）提出相同訴求，引用 Agent Skills 標準（agentskills.io）將 `.agents/skills/` 列為建議共用路徑；官方尚未回應。
- 🔴 **未修復**｜**Desktop 2.37337.1：Code 分頁側邊欄「Group by」自訂分組選項被移除，session 現在只能按環境分組（GitHub issue #102088，累積 64 則留言、47 個讚，2026-10-16 首見，2026-12-10 互動數更新）**：管理大量 session 的使用者只能依環境分組；官方尚未回應。
  - 12-10 官方桌面版文件新增「Current layout」說明：hover 標題列會顯示可點擊的「Group and sort」icon；是否等同原自訂分組功能，原文截斷未完整，待後續查證，見 [[entities/claude-code-features#桌面版文件時序]]。
- 🔴 **未修復**｜**VS Code 擴充套件聊天面板拖放檔案失效，終端機 CLI 模式正常，回報為退化（GitHub issue #25128，累積 42 則留言、63 個讚，2026-10-15 首見，2026-12-04 互動數更新）**：拖放功能在終端機／CLI 模式完全正常，VS Code 擴充套件聊天面板卻完全無法使用，回報者指出為 regression；官方尚未回應。
- 🔴 **未修復**｜**Windows 11 Insider（MSIX）Cowork VM 完全無法使用，EXDEV 跨裝置重新命名錯誤未解（v1.1.4010，GitHub issue #27897，累積 36 則留言、15 個讚，2026-10-16）**：MSIX 封裝 EXDEV rename 錯誤，與既有 Cowork VM 啟動失敗同屬平台不穩定訊號；官方尚未回應。
- 🔴 **未修復**｜**VS Code 擴充套件更新後所有工具呼叫跳出「tool use concurrency」400 錯誤（GitHub issue #20571，累積 134 則留言、183 個讚，2026-10-13，2026-12-05 互動數更新）**：CLI 版不受影響，可暫時切換繞過；官方尚未回應。
- 🔴 **未修復**｜**Cowork Dispatch 在 macOS 無回應（GitHub issue #40283，累積 32 則留言、14 個讚，2026-10-08）**：使用者回報 Cowork Dispatch 功能在 macOS 上無回應；官方尚未回應。
  - Dispatch 已於 12-11 正式下線，見 [[entities/claude-code-features#桌面版功能地圖]]。
- 🔴 **未修復**｜**功能請求：VS Code 擴充套件支援刪除與重新命名對話（GitHub issue #10747，累積 42 則留言、52 個讚，2026-10-07）**：VS Code 擴充套件目前無法刪除或重新命名既有對話，長期管理多個對話的使用者只能任由清單累積；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**Claude Desktop（Windows）視窗永遠置頂（Always on Top）（GitHub issue #87895，累積 30 則留言、88 個讚，2026-09-30）**：使用者回報 Windows 版 Claude Desktop 視窗出現異常「永遠置頂」行為，無法如一般視窗般切換至背景；官方尚未回應。
- 🔴 **未修復**｜**Windows：app 視窗永遠置頂，無設定可關閉（GitHub issue #89467，累積 40 則留言、77 個讚，2026-10-10）**：與既有 #87895、#85891 同屬置頂問題但為獨立 issue，暫分列；需視窗退到背景者目前無法自行解決；官方尚未回應。
- 🔴 **未修復**｜**GitHub connector 顯示已連結，Cowork 中未暴露工具（Windows 11，GitHub issue #61682，累積 33 則留言、25 個讚，2026-09-26）**：與「Google Drive connector」同類（#30457，見 MCP 整合分組），亦與 #71542、#32479 現象不同，暫分列；官方尚未回應。
- 🔴 **未修復**｜**Cowork：Windows 下資料夾功能不支援 UNC 路徑（GitHub issue #45297，累積 31 則留言、32 個讚，2026-09-25）**：與 #76694 同屬 Chat／Cowork 合併後的資料夾功能退化，此則另回報 Windows 上資料夾選擇不支援 UNC（`\\server\share`）路徑格式；官方尚未回應。
- 🔴 **未修復（官方已識別成因）**｜**Cowork（Windows）Plan9 共用資料夾因 KB5124008 全數掛載失敗（issue #92984，122 則留言、61 讚，2026-11-29 互動數更新）**：移除該 KB 可恢復；Anthropic Status 確認成因為 09-08 Windows 更新，尚未修復；[來源](https://status.claude.com/incidents/r1pqn1kb4hvk)。
- 🔴 **未修復**｜**Cowork（Windows）09 月累積更新致 device_bash 失效，ARM64／x64 皆受影響（GitHub issue #92958，累積 60 則留言、11 個讚，2026-09-20 首見，2026-11-29 互動數更新）**：與上列 #92984 同源不同現象；五機 A/B 回滾確認，移除對應 KB 可恢復；官方尚未回應。
  - ARM64（KB5124012／28000.2954）、x64（KB5124008／26200.9445）皆受影響；回報者以五台機器 rollback A/B 測試確認。
- 🔴 **未修復**｜**C# LSP（csharp-ls）在 Claude Code 中無法運作，缺少 `workspace/configuration` 等請求處理器（GitHub issue #16360，累積 34 個讚，長年未解）**：官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**Claude Desktop（Windows）安裝程式因先前一次「顯示成功」實則套件狀態不一致的安裝，導致後續安裝以 HRESULT 0x80073CF6 失敗（GitHub issue #49917，累積 43 則留言、7 個讚，2026-11-16 互動數更新）**：官方尚未回應。
- 🔴 **未修復**｜**Claude Desktop（Windows）反覆當機，須進「進階選項→修復」才能恢復（GitHub issue #85199，累積 53 則留言、11 個讚，首見 2026-08-30，2026-12-08 互動數更新）**：使用者回報 Windows 版 Claude Desktop 反覆當機，每次都須進入「進階選項→修復」才能恢復使用，屬穩定性問題；官方尚未回應。
- 🔴 **未修復**｜**功能請求：新增 `--quiet`（或 `--minimal-output`）旗標抑制互動模式工具呼叫輸出（GitHub issue #9340，累積 32 則留言、47 個讚，2026-08-29）**：社群呼籲新增 `--quiet` 旗標，讓互動模式下的工具呼叫輸出可被抑制、僅顯示精簡進度，方便長時間執行時減少畫面雜訊；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**context window 狀態列對 Claude Sonnet 4.6 僅顯示 200k 上限，但該模型實際支援 1M（GitHub issue #61734，累積 24 則留言，2026-08-29）**：使用者回報介面的 context window 狀態列對 Claude Sonnet 4.6 僅顯示 20 萬 token 上限，但該模型實際支援 100 萬 token，屬狀態列顯示與模型實際能力不同步的 UI bug；官方尚未回應。
- 🔴 **未修復**｜**功能請求：Claude Desktop／Cowork 支援 AWS Bedrock 作為替代後端（GitHub issue #32668，累積 65 則留言、241 個讚，2026-10-15）**：使用者呼籲讓 Claude Desktop 與 Cowork 支援 Amazon Bedrock 作為替代後端，做法比照 Claude Code CLI 既有的 `CLAUDE_CODE_USE_BEDROCK=1` 環境變數；與既有「Bedrock 功能相容性落差（持續）」「Bedrock：Claude Opus 4.7 回傳 permission_error」同屬 Bedrock 接入層缺口，此則聚焦 Desktop／Cowork 尚未支援 Bedrock 接入本身（而非既有 CLI 接入後的功能落差）；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**Claude Desktop 1.1.3189 於 Windows 上出現嚴重 UI 延遲與滑鼠卡頓，為更新後效能退化（GitHub issue #26302，累積 56 則留言、48 個讚，2026-11-15 互動數更新）**：使用者回報升級後出現嚴重 UI 延遲與滑鼠卡頓，屬效能退化（regression）；官方尚未回應。
- 🔴 **未修復**｜**v2.1.113 起原生二進位改依賴 glibc，Termux（Android）環境完全無法使用，無 JS fallback（GitHub issue #50270，累積 73 則留言、69 個讚，首見 2026-08-19，2026-12-15 互動數更新）**：使用者回報自 v2.1.113 起，Claude Code 從 JavaScript 入口（`cli.js`）改為需要 glibc 的原生二進位（`bin/claude.exe`），導致在 Termux（Android）上完全無法使用，且不再提供 JS fallback，屬破壞性回歸；官方尚未回應。

> Windows 上 Cowork VM 啟動失敗於 8 天內至少 5 起獨立事件湧現：#29941 Windows 11 Pro CoworkVMService 簽章驗證初始化失敗（07-23）、#74649 缺少 HCS vfpext 服務導致無法運作（07-27～07-29）、#27801 workspace 啟動顯示「VM service not running」、重開機亦無法解決（07-28）、#40198 Windows ARM64（Snapdragon）無法啟動（07-28）、#40175 Cowork Global instructions 儲存後靜默還原舊版本（08-01）；五起成因各異（簽章驗證、服務缺失、VM 啟動、架構相容、設定持久化），疑指向 Cowork Windows VM 層本身不穩定，而非個別 driver 問題；官方尚未回應或確認共同成因，此為推論。

- 🔴 **未修復**｜**功能請求：獨立 macOS 介面提供關閉自動建立 worktree 的選項，方便獨立開發者使用（GitHub issue #12513，累積 47 則留言、80 個讚，2026-08-12）**：獨立開發者反映獨立 macOS 介面會自動建立 worktree，希望提供選項可關閉此行為；官方尚未回應或提供設定選項。
- 🔴 **未修復**｜**Cowork 無法加入私有 GitHub marketplace（GitHub issue #28125，累積 35 個讚，2026-08-02）**：使用者回報 Cowork 功能無法加入私有（private）GitHub marketplace；官方尚未回應。
- 🔴 **未修復**｜**Bedrock：Claude Opus 4.7 回傳 permission_error，儘管帳號權限狀態顯示 AUTHORIZED（GitHub issue #51183，累積 39 則留言、12 個讚，首見 2026-07-31，2026-08-16 互動數更新）**：在 AWS Bedrock 環境下，即使帳號權限狀態顯示為 AUTHORIZED（已授權），呼叫 Opus 4.7 仍回傳 permission_error 錯誤；回報者已確認搜尋過現有 issue 未見重複回報；與既有「Bedrock 功能相容性落差（持續）」同屬 Bedrock 接入層問題，官方尚未回應。
- 🔴 **未修復**｜**Cowork：儲存 Global instructions 後靜默還原成舊版本（GitHub issue #40175，38 則留言、23 個讚，首見 2026-08-01，2026-10-10 更新）**：儲存後會悄悄退回舊版本，不會跳出任何警示，屬資料遺失類 bug；官方尚未回應。
- 🔴 **未修復**｜**Claude Code 未遵循 XDG Base Directory 規範（GitHub issue #1455，累積 72 則留言、485 個讚，2026-12-11 互動數更新）**：快取與設定寫入 `~/.claude.json`、`~/.claude`，未依循 XDG 標準路徑；官方尚未回應。
- 🔴 **未修復**｜**Dispatch 主對話持續顯示離線，儘管 Cowork 任務正常運作（GitHub issue #45937，累積 37 則留言，2026-07-26）**：使用者回報 Dispatch 主對話在行動裝置端持續顯示「This desktop appears offline」，即使直接從桌面端發起提示也一樣；然而個別 Cowork 任務仍能正常運作，顯示問題限於主對話的連線狀態顯示；官方尚未回應。
  - Dispatch 已於 12-11 正式下線，見 [[entities/claude-code-features#桌面版功能地圖]]。
- 🔴 **未修復**｜**功能請求：VS Code 擴充套件支援終端機 CLI 已有的 `/btw` 指令（GitHub issue #37323，累積 35 則留言、216 個讚，首見 2026-07-23，2026-08-09 互動數更新，今日日報互動量最高）**：使用者呼籲 VS Code 擴充套件比照終端機 CLI 版本支援 `/btw` 指令；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**GitHub connector 可連結帳號內所有 repository 卻無法讀取任何內容，回報為近期功能退化（GitHub issue #71542，累積 75 則留言、80 個讚，首見 2026-07-18，2026-12-21 互動數更新）**：帳號全域皆受影響，公開與私有 repo 皆然；官方尚未回應。
  - 標題明確標註為近期發生的功能退化（regression）；與既有「GitHub Connector 已在 Claude Desktop 連結卻未被識別」（issue #32479）同屬 GitHub connector 可靠性問題但現象不同，暫分列追蹤。
- 🔴 **未修復**｜**個人帳號（非組織）GitHub repo 不顯示於 Claude web，僅組織帳號正常（GitHub issue #18467，38 則留言、86 個讚，2026-10-09）**：個人帳號名下 repo 在 claude.ai/code 清單中不會出現，組織帳號正常；獨立開發者會直接撞到此限制；官方尚未回應。
- 🔴 **未修復**｜**功能請求：對話訊息加上時間戳記，方便監控長時間背景 agent 工作進度（GitHub issue #44763，累積 44 則留言、120 個讚，首見 2026-07-18，2026-12-06 互動數更新）**：使用者希望能在使用者與 assistant 訊息上顯示時間戳記，便於監控長時間執行的背景 worker 進度；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**工作目錄追蹤暫存檔從未清理，`/tmp/claude-*-cwd` 持續累積（GitHub issue #8856，累積 71 個 reactions、114 則留言，首見 2026-07-17，2026-12-12 互動數更新）**：Claude Code 用來追蹤 Bash 執行間工作目錄變化的暫存檔（`/tmp/claude-*-cwd`）從未被清理，長期執行後持續累積佔用磁碟空間；官方尚未回應。
- 🔴 **未修復**｜**Cowork 建立 10GB VM bundle 導致效能持續惡化（GitHub issue #22543，88 則留言、281 個讚，首見 2026-07-15，2026-12-15 更新）**：使用 Cowork 後 Desktop 啟動變慢、UI 延遲，效能隨時間持續惡化；官方尚未回應。
- 🔴 **未修復**｜**Cowork Edit/Write 工具緩衝區容量上限靜默截斷檔案（byte-conservation buffer cap，GitHub issue #53940，累積 45 則留言／17 個讚，04-27 原始回報，07-16 起作者持續維護摘要，2026-12-10 互動數更新）**：任何檔案大小都會觸發；官方尚未回應。
  - 使用者回報 Cowork 的 Edit/Write 工具會因緩衝區容量上限機制靜默截斷檔案內容，具確定性、非邊緣情況；屬嚴重資料完整性缺陷。
- 🔴 **未修復**｜**Cowork 網路對外連線白名單失效（GitHub issue #30112，累積 77 則留言、59 個讚，首見 2026-07-17，2026-11-03 互動數更新）**：Cowork 的網路對外連線白名單機制失效，自訂網域即使已列入允許清單仍遭以 403 blocked-by-allowlist 擋下；官方尚未回應。
- 🔴 **未修復**｜**功能請求：VS Code 擴充套件新增停用自動附加開啟檔案/選取範圍設定（GitHub issue #24726，累積 77 則留言、243 個讚，首見 2026-07-17，2026-09-16 互動數更新）**：使用者希望 VS Code 擴充套件提供選項，可停用自動將目前開啟檔案或選取範圍附加進對話 context 的行為；官方尚未回應或提供設定選項。
- 🔎 **查無官方**（標 2026-08-09｜查 #34255、Remote Control｜複 2027-01-02）｜**Remote Control 自動重連失效（GitHub issue #34255，76 則留言、112 個讚，07-16 首見，12-16 互動數更新）**：中斷不自動重連、無提示；仍 open。與 #28322、#29006 同屬不穩定訊號。
  - 2026-12-19 gh 複查：#34255 仍 open、77 則留言，無官方成員留言
- 🔴 **未修復**｜**Remote Control 顯示「不可用於目前方案」，儘管帳號已以 Pro 方案完成驗證（GitHub issue #28817，45 則留言，2026-10-05）**：Pro 方案帳號驗證通過後仍報「not yet available on your plan」，登出重登無效；與 #34255（自動重連失效）現象不同，暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**Remote Control：手機 app 連線時互動式權限提示未渲染（GitHub issue #35637，累積 26 則留言、32 個讚，2026-10-25）**：與自動重連失效（#34255）、方案驗證失敗（#28817）同屬可靠性問題，暫分列；官方未回應。
- 🔴 **未修復**｜**功能請求：跨機器多 agent 協作（A2A 協定）（GitHub issue #28300，累積 62 則留言、41 個讚，首見 2026-07-14，2026-12-11 更新）**：盼跨機器多 agent 用 A2A 協作；與 [[entities/managed-agents]]、#24798（多 session 直接通訊）同屬通訊缺口；官方未回應。
- 🔴 **未修復**｜**功能請求：GitLab 整合（儲存庫連接、Merge Request、行動裝置存取）（GitHub issue #12346，累積 58 則留言、162 個讚，首見 2026-07-15，2026-11-02 互動數更新）**：使用者呼籲 Claude Code 支援 GitLab 整合，比照現有 GitHub 整合提供儲存庫連接、Merge Request 操作與行動裝置存取；官方尚未回應或排入路線圖。
- 🔎 **查無官方**（標 2026-08-09｜查 #12925、Linear｜複 2027-01-02）｜**功能請求：Linear 整合——指派 issue 觸發雲端 agent session（issue #12925，50 留言、159 讚，2026-12-19 互動數更新）**：呼籲將 Linear issue 指派 Claude Code 即觸發雲端 agent，比照現有 GitHub Issues 模式擴展；issue 仍 open，無官方留言或路線圖跡象。
  - 2026-12-19 gh 複查：#12925 仍 open、49 則留言，無官方成員留言
  - 09-24：146 讚為本日反應數最高功能請求；社群已有 Linear 官方 MCP＋本地 Lanes MCP 橋接做法，官方原生整合仍缺，見 [[topics/official-community-gap]]。
- 🔴 **未修復**｜**功能請求：VS Code 擴充功能比照 GitHub Copilot Edits Review 的差異審閱介面（GitHub issue #33932，累積 45 則留言、306 個讚，首見 2026-07-14，2026-10-24 更新，今日全站反應數最高）**：官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**功能請求：VS Code 擴充套件支援 LaTeX 算式渲染（GitHub issue #16446，累積 42 則留言、138 個讚，首見 2026-07-14，2026-08-22 互動數更新）**：使用者請求「Claude Code for VS Code」外掛支援 LaTeX 算式渲染；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**Environment Contributions 警告訊息持續重複出現（GitHub issue #3301，累積 47 則留言、86 個讚，2026-09-18 互動數更新）**：每次開啟 Cursor／VS Code IDE 皆重複出現，Claude Code Status v1.0.25；官方尚未回應。
- 🔴 **未修復**｜**功能請求：Visual Studio 2026 整合支援（GitHub issue #15942，累積 155 則留言、587 個讚，首見 2026-07-09，2026-10-17 互動數更新）**：使用者要求 Claude Code 支援 Visual Studio 2026 整合；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**功能請求：Claude Code Desktop 多視窗支援（GitHub issue #30154，累積 61 則留言、249 個讚，首見 2026-07-09，2026-09-11 互動數更新）**：使用者呼籲 Desktop app 支援多視窗同時操作，取代目前單視窗＋側邊欄的 session 管理方式；官方尚未回應。
- 🔴 **未修復**｜**Opus 4.7 thinking summaries 未在 VS Code 擴充套件正確渲染（GitHub issue #49322，52 則留言、43 個讚，首見 2026-07-09，2026-10-10 更新）**：VS Code 擴充套件無法正確渲染 thinking summaries；官方尚未回應。見 [[entities/opus-4-7]]。
- 🔴 **未修復**｜**VSCode 擴充套件 `ide_selection` 缺失、`ide_opened_file` 回報錯誤（GitHub issue #8451，累積 51 則留言、34 個讚，2026-12-04 更新）**：未正確回報 `ide_selection`，`ide_opened_file` 也回傳錯誤檔案；影響依賴這些欄位的工作流；官方尚未回應。
- 🔴 **未修復**｜**GitHub Connector 已在 Claude Desktop 連結卻未被識別（GitHub issue #32479，累積 114 則留言、153 個讚，2026-12-19 互動數更新）**：Desktop 完成連結授權後 Claude 仍無法辨識，依賴 GitHub 存取的工作流無法使用；官方尚未回應。
- 🔴 **未修復**｜**VSCode 擴充套件確認變更時未顯示 Edit 預覽/diff（GitHub issue #8660，累積 57 則留言、95 個讚，首見 2026-07-08，2026-12-22 互動數更新，已持續數月未修復）**：確認變更時 diff 畫面未正確顯示，難以於套用前檢視異動；官方尚未回應。
- 🔴 **未修復**｜**Claude Desktop/Cowork 缺 RTL（希伯來/阿拉伯文）排版支援（GitHub issue #38005，累積 47 則留言、126 個讚，首見 2026-07-07，2026-11-10 互動數更新，功能請求）**：使用者要求 Claude Desktop 與 Cowork 介面支援 RTL（right-to-left）排版，目前不支援希伯來文、阿拉伯文等 RTL 語言的正確顯示；官方尚未回應。
- 🔴 **未修復**｜**Windows 11 Pro：CoworkVMService 因「signature verification initialization failed: failed to get service executable path」無法啟動（GitHub issue #29941，累積 39 則留言，首見 2026-07-23）**：使用者回報 Windows 11 Pro 上 CoworkVMService 因簽章驗證初始化失敗（找不到服務執行檔路徑）而無法啟動，導致 Cowork 功能在該平台完全無法使用；官方尚未回應。
- 🔴 **未修復**｜**Windows 11 Pro：缺少 HCS 服務 vfpext 導致 Cowork 無法運作（GitHub issue #74649，累積 88 則留言、7 個讚，2026-12-12 互動數更新）**：與 #29941 同屬 Windows Cowork 啟動障礙但成因不同；官方尚未回應。
- 🔴 **未修復**｜**Desktop：macOS 無法啟用 Bypass Permissions，自動退回 Accept Edits（GitHub issue #61415，累積 65 則留言、29 個讚，2026-09-11，v2.1.148）**：畫面顯示「Permission mode couldn't be changed」；官方尚未回應。
- 🔴 **未修復**｜**Claude Desktop（Windows 11）主視窗持續蓋在其他應用程式最上層，無設定可關閉（issue #85891，124 則留言、292 讚，12-13 更新）**：類似強制「always on top」，影響多視窗工作流程；官方尚未回應。
- 🔴 **未修復**｜**功能請求：Claude Code Web 支援從非預設分支啟動 session（GitHub issue #10018，累積 59 則留言、162 個讚，2026-08-29，今日全站互動量最高功能請求）**：使用者呼籲 Claude Code Web 支援從 default branch 以外的分支啟動 session，目前僅能從預設分支開始；與既有「功能請求：支援與 main 以外分支進行 diff 比較」（issue #23626，聚焦比較差異而非啟動 session）同屬「非預設分支」相關訴求但層面不同，暫分列追蹤；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**Cowork VM 在 Windows ARM64（Samsung Galaxy Book4 Edge、Snapdragon）無法啟動（GitHub issue #40198，累積 70 則留言、13 個讚，2026-07-28 首見，2026-12-11 互動數更新）**：使用者回報在搭載 Snapdragon 處理器的 Windows ARM64 裝置（Samsung Galaxy Book4 Edge）上，Cowork VM 無法啟動；顯示 Cowork 對 Windows ARM64 架構的支援尚不完整，留言數持續增加，官方尚未回應。
- 🔴 **未修復**｜**Cowork 在 ARM64（Snapdragon X）裝置上，即使通過環境就緒檢查仍失敗（GitHub issue #50674，累積 44 則留言，2026-10-11）**：與上列 #40198 同屬 Windows ARM64／Snapdragon 相容性問題，此則回報環境已通過 readiness check 仍失敗，暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**Cowork VM guest kernel 在 Snapdragon X Plus（ARM64）上永遠無法開機，每次連線都逾時（GitHub issue #39636，累積 42 則留言、10 個讚，2026-11-25）**：與上列 #40198、#50674 同屬 Windows ARM64／Snapdragon 相容性問題但現象為開機逾時，暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**多起 API 連線錯誤彙整回報（API Error: Connection error.，GitHub issue #4297，累積 48 則留言／反應，環境：Windows 11、Anthropic API 平台，2026-08-20）**：GitHub Issue 彙集多起使用者回報的 API 連線錯誤（Connection error），環境集中於 Windows 11 搭配 Anthropic API 平台；官方尚未回應或說明成因。
- 🔴 **未修復**｜**Linux（Ubuntu）無法從剪貼簿貼上圖片（GitHub issue #8324，累積 42 個 reactions、44 則留言，首見 2026-07-29，2026-08-19 互動數更新）**：使用者回報在 Linux（Ubuntu）環境下，無法透過剪貼簿貼上圖片至 Claude Code；官方尚未回應。
- 🔴 **未修復**｜**Windows 桌面版開啟內建瀏覽器分頁時發生致命 GPU 當機（錯誤碼 0x060C201E），崩潰後 MSIX 應用卡在 appxState=2 需 Repair 才能修復（GitHub issue #80444，累積 17 個 reactions、114 則留言，2026-08-19 首見，2026-11-22 互動數更新）**：官方尚未回應。
  - 環境：Claude desktop app 1.24012.1（MSIX，Windows 11 Home 26200）；與既有「GPU process crash（exit code 101457950）」（issue #81698）同屬 GPU 穩定性問題但錯誤碼不同，暫分列追蹤。
  - 同一錯誤碼另有回報指出根因（GitHub issue #81341，累積 35 則留言、8 個讚，2026-11-02）：Windows CIG（MicrosoftSignedOnly）政策與 vendor 簽署 `vk_swiftshader.dll` 衝突，瀏覽器預覽必當機。
- 🔴 **未修復**｜**claude.exe 列出目錄時（`NtQueryDirectoryFileEx`）疑似透過 Wof.sys 觸發 Windows 藍屏（BSOD）（GitHub issue #32870，累積 41 則留言，首見 2026-07-29，2026-08-15 互動數更新）**：使用者回報 claude.exe 在列出目錄內容（`NtQueryDirectoryFileEx`）時，疑似透過 Windows 系統的 Wof.sys（Windows Overlay Filter driver）觸發系統藍屏當機；屬嚴重穩定性問題，官方尚未回應。
- 🔴 **未修復**｜**Claude Desktop 1.1.3189 於 Windows 出現嚴重 UI 延遲與滑鼠卡頓（GitHub issue #26302，累積 56 則留言、48 個讚，2026-11-15 互動數更新）**：回報為效能退步（regression）；與既有「Cowork 10GB VM bundle」（#22543）同屬效能問題但情境不同，暫分列；官方尚未回應。
- 🔴 **未修復**｜**Windows Desktop app：GPU process crash（exit code 101457950）導致整個應用與所有執行中 session 一併中斷（GitHub issue #81698，累積 68 則留言、6 個讚，2026-08-16）**：環境：Claude desktop app 1.24012.9 MSIX 安裝、Claude Code CCD 2.1.219、bundled Node 24.18.0，Windows 11 Home build 10.0.26200，NVIDIA GeForce RTX 5080；與既有「Claude Desktop 1.1.3189 於 Windows 出現嚴重 UI 延遲與滑鼠卡頓」（issue #26302）同屬 Desktop app 於 Windows 上的穩定性問題但成因不同，暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**Windows/MSIX 1.28929.0：跨 session 訊息停在目標輸入框不送出，該 session 從此無回應（GitHub issue #86069，42 則留言、9 個讚，2026-12-07 互動數更新）**：與已修復的跨 session 傳訊功能（#24798）同源但限 Windows/MSIX；官方未回應。
- 🔴 **未修復**｜**進程記憶體洩漏，增長至 120GB+ 遭 OOM Killed（GitHub issue #4953，累積 98 則留言、80 個讚，2026-12-10 互動數更新）**：Claude Code 進程持續增長至 120GB 以上記憶體，最終遭系統 OOM killed，屬嚴重穩定性缺陷；長時間執行或大型專案場景風險較高，官方尚未回應或說明成因。
- 🔴 **未修復**｜**獨立個案：虛擬記憶體洩漏至 129GB，拖垮整機並導致當機（GitHub issue #11315，累積 66 則留言、58 個讚，2026-09-19 首見，2026-10-12 互動數更新）**：與上則 #4953 同屬記憶體洩漏症狀但為獨立回報，暫分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**macOS 26.5.1 核心記憶體區洩漏，約 20GB 時 panic，洩漏速率隨 agent 負載升高（GitHub issue #66020，累積 35 則留言，2026-11-25）**：與 #4953、#11315 同屬洩漏症狀但發生在核心層、限定該版本，暫分列；官方尚未回應。
- 🔴 **未修復**｜**macOS 持續性 ECONNRESET 連線錯誤（GitHub issue #5674，累積 55 則留言、55 個讚，首見 2026-07-06，2026-12-19 互動數更新）**：僅在 macOS 上出現的持續性連線中斷問題（ECONNRESET），連線中斷導致任務被打斷，Windows 環境未見同樣狀況，疑為平台特定的網路層處理差異；官方尚未回應。
- 🔴 **未修復**｜**Linux 上持續產生 Windows 換行（CRLF）檔案（GitHub issue #2805，累積 52 則留言、35 個讚，首見 2026-07-06，2026-08-25 互動數更新）**：即便 CLAUDE.md 已明確指示使用 LF 換行，Claude Code 在 Ubuntu Linux 上仍持續產生 CRLF 換行的檔案，跨平台團隊協作時易引發不必要的 diff 雜訊；官方尚未回應。
- 🔴 **未修復**｜**Windows 執行工具時主控台視窗閃爍（GitHub issue #14828，累積 70 則留言、39 個讚，首見 2026-07-06，2026-12-19 互動數更新）**：Windows 版執行工具時主控台視窗會反覆閃爍，影響使用體驗，官方尚未回應。
- 🔴 **未修復**｜**mapped drives / OneDrive 專案對話歷史無法保存（GitHub issue #14088，累積 39 則留言、13 個讚，2026-07-06）**：存放在網路磁碟機或 OneDrive 路徑下的專案，對話歷史無法正確保存，可能與路徑格式或雲端同步鎖定機制衝突；官方尚未回應。
- 🔴 **未修復**｜**Windows IDE 擴充套件全面無法載入**（2026-05-09 UTC 00:24）：更新版本將 Linux 路徑硬編碼進擴充套件，導致 VS Code 等 IDE 在 Windows 上全面無法啟動，官方已確認並在狀態頁追蹤；臨時解法：降版至前一版本；此為第二次 Windows 平台相容性重大事故（見 2026-05-06 v2.1.131 緊急修復）。
- 🔴 **未修復**｜**Bedrock 功能相容性落差（持續）**（2026-05-07 再次回報）：Claude Code 透過 AWS Bedrock 接入時功能異常，社群指出 Bedrock 與 Anthropic 直接服務的新功能同步速度慣常落後，每次新功能發布後的相容性落差問題已成常態。
- 🔴 **未修復**｜**Mac 卸載不完整**：依官方教學卸載後，macOS 仍殘留「Claude Code URL Handler」應用程式
- 🔴 **未修復**｜**主題模式不跟隨系統，無法隨作業系統自動切換明暗模式（GitHub issue #2990，累積 242 個讚，2026-08-02 讚數更新，本日已知問題讚數最高）**：`auto` 主題僅在啟動時偵測一次，不會即時同步作業系統 dark/light 切換；社群 workaround：WezTerm + Lua 事件鉤子。
- 🔎 **查無官方**（標 2026-08-09｜查 Linux 沙箱、隱性故障｜複 2026-12-21）｜**Claude Cowork Linux 沙箱啟動失敗**（2026-05-07 指控）：
  - 多台電腦重裝後沙箱仍無法啟動，狀態頁正常，疑帳號層級隱性故障，無官方回應
  - 2026-11-21 複查：官方 [Claude Desktop on Linux (beta)](https://code.claude.com/docs/en/desktop-linux) 載有 Cowork 啟動需求（KVM、vhost 等），但未提此故障
  - 社群診斷同類失敗（`cowork-vm-service.js` 未啟動、`.sock` 不存在）根因為服務未自動喚起並有手動 workaround，非官方確認；07-07 擴展至行動/網頁版後是否延伸待觀察。
  - 2026-10-24 再複查：[說明中心沙箱文章](https://support.claude.com/en/articles/14479288)只述 macOS 與 Windows 本機虛擬機，未載 Linux 支援或本案診斷，查無官方。
- ✅ **已修復** v2.1.277（2026-09-18）｜**AGENTS.md 支援上線（issue #6235，410 留言、6696 讚，全站最高，11-24 更新）**：無 `CLAUDE.md` 時原生改讀 [AGENTS.md](https://agents.md/)；社群回報未涵蓋 `.agents/skills`；三個邊界見 [[topics/official-community-gap]] ⟨G-08⟩。
  **09-22 補（HN 327 分）**：關掉 telemetry 讀不到本機 AGENTS.md 這件事（既有邊界）成因是載入器卡在遠端 feature flag 後、且無警告；官方 issue #95690 已追蹤並標記修復，版本號未見於 changelog，此邊界暫視為未解。
- 🔴 **未修復**｜**Claude Desktop 無法在 Windows 上重啟（孤兒程序檔案鎖）（issue #42776，208 則留言、97 讚，2026-11-23 更新）**：先前程序未正常結束、殘留檔案鎖，導致無法 Relaunch；官方尚未回應
- 🔴 **未修復**｜**Windows 版 Desktop 崩潰後留孤兒 Silo／Job Object，僅登出或重開機可復（HRESULT 0x80070020、AppModel-Runtime EventID 215/208，issue #53247，110 則留言、38 讚，11-13 更新）**：與 #42776 檔案鎖問題同類但成因為 OS 層 Silo，分列追蹤；官方尚未回應。
- 🔴 **未修復**｜**Claude Desktop 1.1.4173 啟動後無視窗渲染，工作管理員仍可見進程（GitHub issue #28304，44 則留言、31 個讚，2026-10-09 首見，2026-11-29 互動數更新）**：更新至 1.1.4173 後啟動無畫面，但背景進程仍在執行；官方尚未回應。
- 🔴 **未修復**｜**Cowork virtiofs FUSE mount 檔案過期未同步（GitHub issue #38993，累積 55 則留言、33 個讚，2026-11-28 更新）**：Cowork 的 virtiofs FUSE 掛載出現檔案截斷或過期問題，host 端檔案變更未反映至 VM 內，可能導致 VM 內操作基於舊版檔案內容；官方尚未回應
- ✅ **已修復**（2026-08-17 官方關閉）｜**功能請求：Claude Desktop App 遠端控制 Claude Code session（GitHub issue #29006，累積 36 則留言、158 個讚，首見 2026-07-12）**：官方答遠端控制已可用，在「設定 > Claude Code > 預設啟用遠端控制」打開。
- ✅ **已修復**（2026-08-19 官方關閉）｜**既有 session 中 `/remote-control`（`/rc`）未被識別為內建指令（GitHub issue #28322，2026-07-13 回報）**：官方答 v2.1.76 修好「Unknown skill」、v2.1.206 起 `/remote-control` 一律解析得到。
- 🔴 **未修復**｜**Cowork 分頁在 Windows 11 desktop app v1.2581.0 消失（GitHub issue #48407，累積 40 則留言、16 個讚，2026-07-07 首見，2026-07-26 留言數更新）**：使用者回報 Windows 11 上 desktop app 版本 v1.2581.0 找不到 Cowork 分頁，疑為該版本的平台性 regression；官方尚未回應
- 🔴 **未修復**｜**Focus reporting escape sequences 洩漏至輸入框（GitHub issue #10375，累積 30 則留言、31 個讚，2026-07-05）**：在 WezTerm（可能也影響其他終端機）中使用滑鼠或修飾鍵時，focus reporting escape sequences（`[I`、`[O`）會被誤植入輸入介面文字中，官方尚未回應。
- 🔴 **未修復**｜**帳號限制後申訴表單重新導向迴圈（GitHub issue #62503，累積 42 則留言、5 個讚，首見 2026-07-07，2026-09-21 留言數更新）**：帳號遭限制的使用者嘗試提交申訴表單時陷入重新導向迴圈，無法完成申訴流程，官方尚未回應。
- 🔴 **未修復**｜**功能請求聚集：跨平台支援需求未滿足**：多項高反應數 feature request 顯示使用者對跨平台支援的強烈需求——官方 Linux（Ubuntu LTS / Debian）Desktop build（[issue #65697](https://github.com/anthropics/claude-code/issues/65697)，累積反應 655，2026-08-13 互動數更新）、Desktop 於 Windows 上改用 WSL 執行指令的選項（[issue #12506](https://github.com/anthropics/claude-code/issues/12506)，累積反應 134）、Desktop 與 CLI 之間同步 Skills（[issue #20697](https://github.com/anthropics/claude-code/issues/20697)，累積 50 則留言、174 個讚，2026-11-26 互動數更新）；均為社群高投票 feature request，官方尚未排入路線圖。多帳號管理相關訴求已獨立整併至「👤 帳號管理」分組

#### Claude in Chrome：哪些站被擋

| 站點 | 起日 | 症狀 | 狀態 |
|---|---|---|---|
| amazon.com（含 Ads、KDP、賣家後台） | 2026-12-05 | 一律回「safety restrictions」，12-04 前正常（#114233） | 🔴 未修復 |
| reddit.com、redd.it | 2026-09-18 | 所有工具被同一訊息擋下，9/17 前正常（#95326） | 🔴 未修復 |

同一種「safety restrictions」整站封鎖已發生兩次，官方皆未回應；要靠 Claude in Chrome 處理這些站的流程，先備好其他瀏覽器。另三條是同一擴充功能的非封鎖問題。

- 🔴 **未修復**｜**Claude in Chrome 自 2026-12-05 起封鎖 amazon.com，一律回「safety restrictions」，12-04 前正常（GitHub issue #114233，累積 227 則留言、335 個反應，2026-12-05 首見，2026-12-12 查證仍 open）**：暫改用其他瀏覽器處理 Amazon；官方未回應。
  - Tamebay（2026-12-09）稱經 API 存取賣家後台不受影響（僅標題）。
- 🔴 **未修復**｜**Claude in Chrome 自 2026-09-18 起在 reddit.com 與 redd.it 上所有工具都被「safety restrictions」擋下，9/17 前正常（GitHub issue #95326，累積 28 則留言、39 個讚，2026-10-31）**：用 Claude in Chrome 讀 Reddit 的人拿不到頁面；官方未回應。
- 🔴 **未修復**｜**功能請求：Claude in Chrome 支援以分頁群組隔離多個獨立 session（Multi-Session Support，GitHub issue #15193，累積 31 則留言、41 個讚，2026-12-13）**：目前整個瀏覽器共用同一個 session 狀態；習慣開多個分頁群組同時跑不同任務的人會受限；官方尚未回應或排入路線圖。
- 🔴 **未修復**｜**Claude in Chrome 擴充套件在 macOS 上的 Microsoft Edge 切換或開新分頁時側邊面板會自動關閉（GitHub issue #30873，累積 37 則留言、47 個讚，2026-11-22）**：在 macOS 用 Edge 搭配此擴充套件的使用者，操作分頁會中斷側邊面板顯示；官方尚未回應。
- 🔴 **未修復**｜**Claude in Chrome 擴充功能無法連接本機 Claude Code CLI（issue #20298，52 留言、41 讚，v2.1.17，2026-08-12，12-19 互動更新）**：擴充功能連不上本機 CLI；官方尚未回應。

### 🌐 服務穩定性（16 條未修復、15 條已修復）

- 🔴 **未修復（調查中）**｜**Apple 帳號登入 Claude iOS App 間歇性失敗，重試常成功（2026-12-20 04:11 UTC 更新）**：與既有兩起 Apple 登入事故（11-14、11-17）為不同批次，暫分列；官方仍在調查。[來源](https://status.claude.com/incidents/km1ylh66ddcx)
- ✅ **已修復（服務已恢復）**｜**Anthropic Status：Claude iOS App 部分使用者無法完成購買（2026-12-08 16:18–17:57 PT，即 2026-12-09 00:18–01:57 UTC，已於 02:12 UTC 排除）**：這段時間用 iOS App 訂閱或加購失敗即屬此次事故，現已恢復。[來源](https://status.claude.com/incidents/9hy5kp9hjyd2)
- ✅ **已修復（服務已恢復）**｜**Anthropic Status：多個模型錯誤率升高，影響 claude.ai／API／Code／Cowork（2026-12-07 07:16–08:21 UTC，約 65 分鐘）**：該時段任務失敗或重試增多即屬此次事故；Crypto Briefing、TradingView 等財經媒體同日跟進轉載。[來源](https://status.claude.com/incidents/ghh37vs48662)
- ✅ **已修復（服務已恢復）**｜**Anthropic Status：已購買額度到帳延遲，影響 claude.ai、platform.claude.com（2026-12-01 17:00 PT 起，2026-12-02 05:10 UTC 已解決）**：這段時間購買的額度可能尚未到帳即屬此次事故，現已恢復；帳務面影響見 [[entities/pricing]]。[來源](https://status.claude.com/incidents/fm226sc92blq)
- ✅ **已修復（服務已恢復）**｜**Anthropic Status：Claude Fable 5.2 效能降級，影響 claude.ai（2026-11-27 10:20–10:40 UTC，約 20 分鐘）**：該時段任務失敗或重試增多即屬此次事故，10:40 UTC 部署修復、10:49 UTC 確認已解決。[來源](https://status.claude.com/incidents/0x1yvzkfmmxj)
- ✅ **已修復（服務已恢復）**｜**多模型錯誤率升高：Fable 5.2、Mythos 5.2、Opus 5.5、Sonnet 5.5、Haiku 5.5（2026-11-24 20:52 PT 起，2026-11-25 05:32 UTC 已解決）**：與下方 11-24 的 Haiku 5.5 事故為不同批次的獨立事件。[來源](https://status.claude.com/incidents/yl30wkjblcm6)
- ✅ **已修復（服務已恢復）**｜**Anthropic Status：Claude Haiku 5.5 錯誤率升高（2026-11-24 17:09–17:27 UTC，約 18 分鐘）**：該時段任務失敗或重試增多即屬此次事故。[來源](https://status.claude.com/incidents/fbvlx4wx4zx5)
- 🔴 **未修復（調查中）**｜**Claude for M365 外掛在部分個人帳號 Mac 版 Excel／Word／PowerPoint 消失（2026-11-24 更新，調查中）**：個人 Microsoft 帳號登入、用這三款軟體的人可能遇到外掛消失；官方尚未給修復時程。另見 [#111275](https://github.com/anthropics/claude-code/issues/111275)（27 留言，疑似與桌面版／Cowork session 衝突）。[來源](https://status.claude.com/incidents/3vbyqgnswwxq)
- ✅ **已修復（服務已恢復）**｜**Anthropic Status：多個模型錯誤率升高（2026-11-23 09:39–09:56 UTC，約 17 分鐘）**：該時段任務失敗或重試增多即屬此次事故。[來源](https://status.claude.com/incidents/yzs0s90d8fm8)
- ✅ **已修復（服務已恢復）**｜**Anthropic Status：Claude [[entities/mythos|Mythos 5.2]]、Claude Fable 5.2 錯誤率升高，影響 claude.ai／API／Code／Cowork（2026-11-19 08:56–09:11 UTC，約 15 分鐘）**：該時段任務失敗或重試增多即屬此次事故。[來源](https://status.claude.com/incidents/c1kmrkmv5f3d)
- ✅ **已修復**｜**Anthropic Status：Google Docs connector 編輯文件錯誤，影響 claude.ai／Code／Cowork（11-17 16:19 PT 起，11-18 已解決）**：這段時間編輯文件失敗即屬此次事故，現已恢復。[來源](https://status.claude.com/incidents/6prv10gjdpz1)
- 🔴 **未修復（已識別原因，修復中）**｜**Anthropic Status：部分使用者無法透過 Apple 帳號登入 claude.ai 與 Claude iOS App（2026-11-17 18:55 UTC 起調查，18:56 UTC 已識別原因）**：其他登入方式與既有 session 不受影響。[來源](https://status.claude.com/incidents/1lglzf469c0z)
- ✅ **已修復（服務已恢復）**｜**Anthropic Status：Claude [[entities/sonnet-5-5|Sonnet 5.5]]、Fable 5.2 錯誤率升高，影響 claude.ai／API／Code／Cowork（2026-11-16 07:32–09:04 UTC，約 1.5 小時）**：該時段任務失敗或重試增多即屬此次事故。[來源](https://status.claude.com/incidents/r1b4f9bbnsx1)
- 🔴 **未修復（部分功能持續受影響）**｜**Anthropic Status：Claude Meetings（beta）部分通話仍無法加入，Auto-join 持續暫停（2026-11-16 18:10 UTC 更新）**：已在進行中的通話與其他 Claude 功能不受影響；排會議依賴 Auto-join 的使用者這幾天宜先改手動加入。[來源](https://status.claude.com/incidents/b5cq662qf2wm)
- 🔴 **未修復（調查中）**｜**Anthropic Status：部分使用者無法在 Claude iOS App 用「使用 Apple 登入」註冊新帳號，主要影響新帳號（2026-11-14 07:11 UTC 起調查中）**：官方建議這段時間改用 Google 或 email 註冊。[來源](https://status.claude.com/incidents/ct4c2pwf2xpj)
- ✅ **已修復（服務已恢復）**｜**Anthropic Status：claude.ai／Claude API／Claude Code 錯誤升高，與 Microsoft 365 故障同時發生（2026-11-13，約 10:18 UTC 登記、15:38 UTC 解決）**：對應 HN 討論串 440 分；依賴 API 的自動化留意重試。[來源](https://status.claude.com/incidents/34wq7gxnxvvm)
  - 另一 HN 討論串回報具體症狀：`/login` 觸發 API 403、頁面顯示 Cloudflare「Attention Required」（[Tell HN: Claude Code Is Down](https://news.ycombinator.com/item?id=50480909)，37 分，11-13）；撞到此錯誤訊息的自動化可對照本次事故。
- ✅ **已修復（服務已恢復）**｜**Anthropic Status：Claude Fable 5.1 效能降低，影響 claude.ai、Claude API、Claude Code、Claude Cowork（2026-11-08 08:18–08:32 UTC，約 14 分鐘）**：官方已標記解決；這段時間遇到回應變慢或失敗可確認是此次短暫異常。[來源](https://status.claude.com/incidents/kw2lxj1th04c)
- 🔴 **未修復**｜**API Error: Connection closed mid-response，工作到一半無預警中斷（GitHub issue #70217，33 則留言、22 讚，2026-10-28）**：官方尚未回應。
  - 與既有同名錯誤（#69415）、「串流閒置逾時」（#46987）同屬串流可靠性問題但為獨立回報，暫分列追蹤；長時間跑自動化或大型任務的使用者可留意。
- 🔴 **未修復（調查中）**｜**Anthropic Status：Google Calendar 連接器錯誤率升高，列出／搜尋行事曆事件請求自 10-26 起即開始失敗（2026-10-28 16:19 UTC 仍標記調查中）**：非 Claude Code CLI 本身問題，屬 Anthropic Status 頁面涵蓋的連接器生態系事故，補記於此供跨產品穩定性對照。[來源](https://status.claude.com/incidents/phg1y2yh07n2)
- **已解決的 Anthropic Status 事故 40 起**（2026-07-14～10-27，多在一小時內解決）：逐起時間與影響範圍見 [[entities/claude-code-archive#服務穩定性：已解決的 Status 事故]]；正在發生的以 [Anthropic Status](https://status.claude.com) 為準。
- 🔴 **未修復（監控中，緩解措施已部分生效）**｜**Anthropic Status：platform.claude.com Usage／Rate limits、Admin API usage report 錯誤率持續升高（10-07 16:36 UTC 更新，與下則不同事故）**：仰賴這些頁面查用量的使用者這幾天數據可能不準。[來源](https://status.claude.com/incidents/978mjkgw6mh7)
- 🔴 **未修復**｜**v2.1.181、v2.1.183 持續 API 無回應（GitHub issue #69358，累積 27 則留言、61 個讚，2026-09-26）**：與「串流閒置逾時」（#46987）、「Connection closed mid-response」（#69415）同類但版本症狀不同，暫分列；官方尚未回應。
- 🔴 **未修復（監控中）**｜**Anthropic Status：Claude Mythos 5.1、Fable 5.1 錯誤率升高（2026-09-11 14:28 UTC 已部署修復並監控中）**：截至彙整時尚未標記為 resolved。[來源](https://status.claude.com/incidents/t33dncr5ydvl)
- 🔴 **未修復（監控中，尚未標記已解決）**｜**Anthropic Status：Claude Opus 5、Claude Haiku 4.5 效能異常（2026-08-19 09:42 UTC 起 → 10:33 UTC 已實施修復方案並監控中）**：官方通報 Claude Opus 5 與 Claude Haiku 4.5 出現效能異常，09:42 UTC 首次通報，10:33 UTC 已實施修復方案並持續監控，截至彙整時尚未正式標記為 resolved；Google News 轉載 Startup Fortune（稱「全模型大規模中斷」）、SQ Magazine（稱「Anthropic 正在調查多模型錯誤」）、GV Wire、Asbury Park Press（提及 Downdetector 回報量大增）等多家媒體同步報導用戶端「容量已滿」錯誤與服務中斷。[來源](https://status.claude.com/incidents/hkcw95k7r0f4)

- 🔴 **未修復（監控中，尚未見「已解決」時間戳）**｜**Anthropic Status：Claude Mythos 5、Claude Fable 5 等多模型效能降級（2026-08-05 07:05 UTC 識別成因 → 09:13 UTC 仍在處理中）**：官方已識別造成 Mythos 5、Fable 5 等模型請求錯誤率升高的成因，09:13 UTC 彙整時仍在修復中，尚未確認完全解決；Benzinga 等媒體同步報導使用者反映服務異常（[Benzinga 報導](https://news.google.com/rss/articles/CBMi1wFBVV95cUxOSDZqVFhFZm9GTkFGNUVGb1N0aGM0Y3pwTDU0V2RPOFRJVTdXYUFoa0JiNXliOEdRWWRzV19nM0xWLXEyamhHY3cxOTdWellodDR0VmR2bTJScmJfNkQ5OV9sU2hVQkZKamZUWWxJS3h4bTMxRmNkTDR0VlE4cnpvekt4SF9QcjB3OVkxa29ZQmNOYUlkOG1JQ05BYXBUdjc4NFpHTDRoRWhNU1l6QnNNOGhycnlUYTVFRjNaU1JFTGlzVHI4R2F3RzlyT1BtdzdEOWdub0p0MA?oc=5)）。[來源](https://status.claude.com/incidents/f6gkkq6txl7z)
- 🔴 **未修復（監控中，尚未見「已解決」時間戳）**｜**Anthropic Status：Fable 5 錯誤率升高（2026-07-21 11:47 UTC 起）**：狀態頁標記「Monitoring - A fix has been implemented and we are monitoring the results」，套用修復後仍在觀察階段，尚未確認完全解決；與 07-17 及下方 07-20 的 Fable 5 事件為不同批次的獨立事故。[來源](https://status.claude.com/incidents/lw0sb1srtznh)
- 🔴 **未修復**｜**claude.ai visualize 功能故障，claudemcpcontent.com 無法連線（DNS_PROBE_FINISHED_NXDOMAIN）（GitHub issue #34820，累積 96 則留言、39 個讚，首見 2026-07-10，2026-08-04 互動數更新）**：使用者回報 claude.ai 的 visualize 功能故障，依賴的 claudemcpcontent.com 網域無法解析（DNS 錯誤）；官方尚未回應。
- 🔴 **未修復**｜**API Error: 串流閒置逾時，僅收到部分回應（GitHub issue #46987，累積 184 則留言、197 個讚，2026-07-09）**：使用者回報今日多次遇到串流閒置逾時（stream idle timeout）的 API 錯誤，僅收到部分回應即中斷；官方尚未回應或說明成因。
- 🔴 **未修復**｜**API Error: Connection closed mid-response——頻繁發生到讓 Claude Code 幾乎無法用於任何任務（GitHub issue #69415，累積 58 則留言、100 個讚，首見 2026-07-23，2026-12-09 互動數更新）**：使用者回報連線在回應中途遭關閉（Connection closed mid-response）的 API 錯誤發生頻率極高，嚴重到使 Claude Code 幾乎無法用於任何任務；與既有「串流閒置逾時」（issue #46987）同屬串流連線可靠性問題但錯誤訊息不同，暫分列追蹤；官方尚未回應。
- ✅ **已修復（服務已恢復）**｜**Claude API / Claude Code 529 過載（2026-06-21 至 06-22 多波中斷）**：Anthropic 確認 Claude API 與 Claude Code 的 Opus 及 Sonnet 模型發生部分服務中斷，Max plan 用戶反映第一條 prompt 即觸發 529 Overloaded 錯誤，影響持續約 90 分鐘後於 UTC 19:34 恢復服務；06-22 又發生新一波激增，確認受影響模型：Opus 4.8、Opus 4.7、Opus 4.6、Sonnet 4.6；CyberSecurityNews 等多家媒體追蹤報導（見 [HN 討論](https://news.ycombinator.com/item?id=48624168)）
- ✅ **已修復（服務已恢復）**｜**Anthropic API 大規模 500 Internal Server Error**（2026-05-16 UTC 18:08）：Anthropic 官方狀態頁確認多模型請求出現「Elevated error rates」，Claude Code 使用者陸續回報 500 錯誤，為近期少見的多模型服務中斷事件，影響範圍跨越多個模型；GitHub Issue #59743 有大量開發者回報。
- ✅ **已修復 v2.1.121**｜**`claude update` 後版本由 2.1.120 降回 2.1.119**（2026-04-27 指控，查證日 2026-10-24）：成因是 2.1.120 的 `--resume`／`--continue` 啟動即崩潰。
  - 證據：[issue #53085](https://github.com/anthropics/claude-code/issues/53085) 於 2026-05-17 標為 #53041 重複並註記「2.1.121 已修復」，[官方 Changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 2.1.121 亦載修正。
  - 狀態頁通報（2026-04-25 約 50 分鐘，稱自動更新會移回 2.1.119）本輪無法直連，僅見第三方鏡像，不升格為官方原文；「鎖版至 2.1.117」gist 屬社群自建。

### ✅ 已修復（1 條已修復）

- ✅ **已修復 v2.1.64**｜**CVE-2026-39861 沙箱逃逸漏洞**（2026-05-08 公開）：CVSS 7.7 高危漏洞，攻擊者可透過符號連結（symlink）將檔案寫入工作區目錄以外；已在 v2.1.64 修補，所有使用舊版本的用戶應立即升級；自查方式詳見 [GitHub Advisory GHSA-vp62-r36r-9xqp](https://github.com/advisories/GHSA-vp62-r36r-9xqp)；見 [[topics/ai-agent-safety]]
