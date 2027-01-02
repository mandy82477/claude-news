---
page: "entities/claude-code"
kind: "entity"
type: "product"
status: "active"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-31"
last_news_update: "2026-12-31"
status_main: "active"
matrix_role: "產品"
days_since_news: 0
parent: null
children: "['entities/claude-code-archive', 'entities/claude-code-features', 'entities/claude-code-known-issues', 'entities/claude-code-releases', 'entities/claude-mods']"
page_role: "hub"
days_since_news_subtree: 0
inbound_links: 126
attribution_count: 882
attribution_last: "2026-12-30"
top_source: "github-issues"
pending_count: 7
pending_overdue: 0
pending_next_review: "2027-01-02"
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Code

**類型：** product
**狀態：** active
**領域：** 🛠️ 工具/功能
**對照角色：** 產品（入口：終端機、IDE、桌面、網頁；誰起手：你每句下令）
**首次出現：** 2025（正式推出）
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-31

> **最新動態**（2027-01-01）
> - **已知問題**：密碼輸入新增功能請求，要求比照其他風險操作改為權限閘門，而非全面硬性封鎖（issue #78160），見 [[entities/claude-code-known-issues|已知問題]]。
> - **已知問題**：Claude in Chrome 封鎖 reddit.com／redd.it 已逾三個月未解（issue #95326），見 [[entities/claude-code-known-issues|已知問題]]。

---

%% 拆頁評估 2026-11-01：已拆（第 21 波）。母頁留現況、結論表與路由；已知問題、版本、功能用法住 claude-code-known-issues／-releases／-features。落選：兩子頁（功能留母頁，母頁約 333 行超過 300）、功能併進 coding-workflow-guide（它答官方建議、已 688 行）。`## 版本更新`、`## hooks：…` 是同名指路殼：前者有讀者版日報 4 筆錨點、feature-radar 3 筆；後者等 coding-workflow-guide、community-guardrails 改指 features 後可刪。 %%

## 現在還沒修好的

只列現在還會發生、而且是壞掉而非還沒做的問題。**每一列都寫出誰會遇到**——多數只發生在特定產品或平台上，對不上號的就不會發生在你身上。狀態五值：🔴 未修復／✅ 已修復／⛔ 官方拒修／❓ 待查證／🔎 查無官方。上限 8 列；完整清單見 [[entities/claude-code-known-issues]]。

| 現在還沒修好的 | 誰會遇到 | 狀態 | 你能做什麼 |
|---|---|---|---|
| Windows Desktop 崩潰／孤兒程序／session 消失，紀錄可能被靜默清除（#80444 #42776 #26302 #53247 #26452 #59248） | Windows Desktop（含 Cursor 擴充套件）使用者 | 🔴 | 升級前備份重要對話；當機後登出或重開機再試；別依賴自動保留機制 |
| Cowork 的 Edit/Write 靜默截斷檔案（#53940） | Windows 上用 Cowork 的人 | 🔴 | 寫入後自行核對檔案長度；官方未給修復時程（45 則留言，可重現） |
| 進程增長至 120GB+ 遭 OOM killed（#4953 #11315） | Linux 上長時間執行的 session | 🔴 | 長工作分段、定期重開 session（98 則留言，可重現；07-19 社群回報 2.1.181／2.1.214 起安裝程式記憶體下降） |
| Cowork VM bundle 膨脹至 10GB，啟動與 UI 持續變慢（#22543） | 用桌面版 Cowork 的人 | 🔴 | 近期避免在 Cowork 處理大型檔案或大量寫入（官方標高優先） |
| 改 MCP／hooks／plugin 設定要重啟整個 session 才生效（#24057） | 用 MCP 的人 | 🔴 | 改設定前先收尾，重啟會失去現有內容 |
| MCP server 沒有 token 刷新機制（#5706） | 自建 MCP server 的人 | 🔴 | 改用長效期 token |
| MCP OAuth 在 `resource` 參數尾端多一個斜線，Entra ID 驗證失敗（#52871） | 企業 SSO 走 Microsoft Entra ID | 🔴 | 無繞法；改用非 SSO 的連線方式 |
| 排程 routine 呼叫 custom connector 的 MCP 工具一律要求核准（#61015） | 用排程 routine 的人 | 🔴 | 無繞法；改為手動觸發 |

上表 8 列已於 2026-12-18 對照 [[entities/claude-code-known-issues]] 逐條核對，皆仍為未修復。本表只收 Claude Code 自身的故障；提示注入、供應鏈與帳號被劫這類外部攻擊面的安全問題不在本表，見 [[topics/ai-agent-safety]]「現在還擋不住的攻擊」。

**接下來看什麼**：這幾條翻 ✅ 的那一天會寫在 [[entities/claude-code-known-issues]] 對應分組；升版判斷見 [[feature-radar#⚠️ 升級前要知道的預設值與破壞性變更]]；官方建議的做法見 [[topics/coding-workflow-guide]]。

---

## 往下鑽

| 你想知道 | 去哪頁 | 最後動態 |
|---|---|---|
| 某個 bug 修了沒、誰會遇到、有沒有繞法（十一組逐條） | [[entities/claude-code-known-issues]] | 2027-01-01 |
| 現在到哪一版、stable 還是 latest、哪一版加了什麼 | [[entities/claude-code-releases]] | 2026-12-23 |
| hook 能不能當防線、subagent 派哪種、桌面版能做什麼 | [[entities/claude-code-features]] | 2026-12-28 |
| Claude Mods 是什麼、權限怎麼管 | [[entities/claude-mods]] | 2026-11-15 |

## 現況

**版本：**

- npm `stable`＝**2.1.352**、`latest`＝**2.1.358**（dist-tags，查證 2027-01-02），差 6 個版號。**兩條通道連兩輪都沒前進**（12-26 與 01-02 同值；stable 仍是 12-17 那版）。再前一輪一次跳 20 個版號是本站記錄以來最大一次。
- **該不該升**：**這一輪升 stable 不再是無痛的**——2.1.333～352 之間有多項破壞性變更，升之前逐條確認下列四項會不會打到你
  - `CLAUDE_CONFIG_DIR` 有設時，`~/.claude` 的指令檔**不再載入**（2.1.347）；要保留就在該目錄的 `CLAUDE.md` 加一行 `@~/.claude/CLAUDE.md`
  - `Bash(rm *)`、`Bash(sed *)` 這類允許規則**不再涵蓋經 `xargs` 執行的同一指令**（2.1.347），會改問或直接拒絕
  - TLS 改拒絕未標記為憑證頒發機構、或限定他用的根／中繼憑證（2.1.347），自簽內網憑證要重簽
  - 自動記憶的 `MEMORY.md` **不再以「必須逐字遵守的指令」呈現給 Claude**（2.1.348），嚴格規則要搬回 `CLAUDE.md`
  - 用 self-hosted runner 的團隊另有一串破壞性變更（2.1.340 雲端帳單、2.1.347–352 的 `EnterWorktree`、git 讀取與告警日誌字樣），逐版見 [[entities/claude-code-releases]]
  - latest 多出 2.1.353–358（2026-12-27 逐版核對）：**2.1.354 把預設 Opus／Sonnet 換成 5.6**、2.1.353 改了自訂 gateway 的 `x-api-key` 行為；2.1.355–357 只有 bug 修復。升級注意見 [[entities/claude-code-releases#現在該跟哪條]]

**近期平台與文件異動：**

- 桌面版文件異動依主題歸群在 [[entities/claude-code-features#桌面版功能地圖]]，逐條時序在同頁。
- 官方文件與平台功能的逐條異動（Projects、Inference Hooks、Cowork 記憶、文件索引變動等）住 [[entities/claude-code-features#開發者須知]]。
- **Help Center release notes（12-15～12-16）**：PowerPoint 新增平行產生投影片、Word 把修訂紀錄集中列出，來源 [release notes](https://support.claude.com/en/articles/12138966-release-notes)。
- 同批公告：Design、Slides 在 Claude Desktop 第三方整合全面開放使用（12-15），見 [[entities/claude-design]]、[[entities/claude-slides]]。
- **年齡驗證政策升級（Yoti 第三方驗證，2026-09-11）**：Claude 消費版宣布不再開放未滿 18 歲使用者使用，改由第三方平台 Yoti 進行年齡驗證，偵測到疑似未成年使用跡象即停用帳號並要求驗證年齡才能恢復；共用帳號給青少年的家庭／教育場景會被擋。見[官方說明](https://support.claude.com/en/articles/15171100-age-assurance-on-claude)
- **年齡驗證政策（Persona Identity Verification，2026-06-22）**：Anthropic 在特定使用情境下導入 Persona 第三方身分驗證，以落實年齡管控、使用政策與法規遵循。此政策屬平台使用條款異動，不影響 CLI 操作（09-11 起由 Yoti 年齡驗證接續，見上條）
- **Messages API 推出 async tools（官方 release notes，2026-12-09）**：慢工具先回 `status: "running"`，Claude 繼續做事，結果好了再送；Managed Agents 另有 beta 版
  - 媒體稱 GA，官方該條未標 GA 或 beta 字樣（[來源](https://platform.claude.com/docs/en/release-notes/overview)，2026-12-12 查證）
- **Claude Code 執行檔改預先編譯（v2.1.339 CHANGELOG，2026-12-12 查證）**：各平台二進位檔改 ahead-of-time 編譯，忽略 `BUN_INSPECT` 與多數 `BUN_OPTIONS`，Linux／macOS 堆疊上限須 ≥ 540 KB
  - **加速幅度**：Bun 官方稱 Claude Code 記憶體與 CPU 各少約 40%、啟動快 20%、執行檔小 22%（與 v2.1.337 比，[Bun v1.5](https://bun.com/blog/bun-v1.5)，2026-12-25 查證）；底層見 [[entities/claude-code-releases]]
- **Claude Enterprise「Auto」自動選模型（beta，2026-12-14）**：依新對話第一則訊息在 Opus、Sonnet、Haiku 間挑模型與推理強度（[官方公告](https://claude.com/changelog/auto-model-router-beta)，2026-12-25 查證）
  - 一律用各自最新版，清單不可設定；不含 Claude Code，零資料保留、HIPAA、自管金鑰組織不提供（[說明中心](https://support.claude.com/en/articles/18415222-model-router-in-unified-claude-beta)，2027-01-02 查證）。
  - 僅符合資格的 Enterprise 組織，管理員在 Organization settings > Models 開啟；按選中模型的標準費率計費，成員可改選。見 [[entities/cowork]]。
- **雲端環境與 API 金鑰的官方作法**（[官方雲端環境文件](https://code.claude.com/docs/en/cloud-environments)，2026-12-25 查證）：
  - Pro／Max／Ultra 首次在網頁開通時自動取得 Default 環境，不必手動建立。
  - Claude 需要金鑰時，在 claude.ai/code 顯示的表單輸入，存成 network secret；不要貼進訊息。
  - 2026-11-07 兩篇轉述稱「自動配置 repo 與金鑰」，文件載的是環境自動建立與表單存金鑰，未載自動配置 repo。
  - 現行機制為 Default 環境（無預設 setup script）、環境變數／setup script 與需手動加入的 network secrets
  - Team／Enterprise 的 Quick setup 僅簡化 GitHub 連接與首個環境建立（[Cloud environments](https://code.claude.com/docs/en/cloud-environments)、[Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)）
- **Opus 5.6／Sonnet 5.6 的 Structured Outputs 不再保證符合 schema（破壞性，[官方公告](https://claude.com/changelog/structured-outputs-v2)，2026-12-27 查證）**：JSON 輸出與 strict tool use 都適用。
  - 對不上時回 `stop_reason: "schema_enforcement_failed"`（內容可能截斷或缺漏），**照樣計費**，SDK 不自動重試；Bedrock 暫時回 400（[疑難排解](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting#schema-enforcement-failed)）。
  - 換模型前先改程式：解析前檢查 `stop_reason`，失敗就丟棄該回應（不執行它的工具呼叫）再重送。
- **內建「學習模式」（Learning 輸出樣式）**：Claude 做例行實作，遇到有設計取捨的幾行留 `TODO(human)` 給你寫，寫完給一段講評（[官方文件](https://code.claude.com/docs/en/output-styles)，2026-12-27 查證）
  - 開法：`/output-style learning`（需 v2.1.269 以上），或在設定檔寫 `"outputStyle": "Learning"`。

**縮 context／省 token（官方動向，2026-12-12 查證）：**

- **auto-compact 約 400K 就壓縮**（2.1.334）：多數 1M 模型的 `auto` 窗口改為約 400K（約 367K 觸發），`-p` 與 SDK 也適用，為降低長 session 成本；預設開、分批推出
  - 改回：`/autocompact 1M`（約 967K 才壓縮）；組織改 managed settings 的 `modelSettings`；腳本與雲端環境設 `CLAUDE_CODE_AUTO_COMPACT_WINDOW`（[文件](https://code.claude.com/docs/en/model-config.md)、[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）
- **系統提示詞砍掉逾 80%**（官方工程文章，2026-07-24）：Opus 5、Fable 5 世代，官方稱編碼評測無可測損失；隨模型生效、無開關。想讓自己的 skills 與 CLAUDE.md 跟著瘦身，跑 `/doctor`（[原文](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)；12-08 The New Stack 為重報，細節見 [[entities/claude-code-releases]]）。
- **Code Mode 讓工具呼叫變一段 JS**（實驗性）：預設關；開法 `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`（shell 或使用者設定的 `env`），不設即關（[文件](https://code.claude.com/docs/en/code-mode.md)）
  - XDA 稱用量撐約 1.4 倍，單一媒體實測；數字見 [[feature-radar#Code Mode]]，旗標階級見 [[topics/claude-code-experimental]]

**近期報導（尚待官方佐證）：**

- 🔎 **查無官方**（標 2026-12-13｜查 統一介面、TestingCatalog｜複 2027-01-10）｜**TestingCatalog 報導 Anthropic 準備把 Claude Chat 與 Claude Code 合併進同一介面**（2026-12-13，僅標題）：官方未公告此合併。
  - 2026-12-27 查：桌面版仍把 Claude Code 放在獨立的 Code 分頁（[桌面版文件](https://code.claude.com/docs/en/desktop)）；[claude.com/changelog](https://claude.com/changelog) 近期條目未見合併公告。
- 🔎 **查無官方**（標 2026-09-08｜查 iOS App、設定區塊｜複 2027-01-16）｜**iOS App 新增用量按鈕、Claude Code 設定區塊**（Pasquale Pillitteri，09-08，僅標題）
  - 2026-12-19 再查 claude.com/changelog，仍無此項
  - `support.claude.com`／`code.claude.com` 週更與 changelog 均未見此項，僅媒體轉述；查證 2026-09-26，2026-12-05 再查仍無
  - 官方僅見 Desktop 的「Your usage limits」卡與 Claude Code 設定頁，為不同介面（[Cowork changelog](https://claude.com/docs/cowork/changelog)）
  - 2026-10-31 複查 Help Center release notes（9 月條目 09-01／10／15／16／22／25／28，無此項）、`code.claude.com/docs/en/mobile.md` 與 changelog 仍無，結論不變。
  - 2027-01-02 查 [claude.com/changelog](https://claude.com/changelog) 首屏（12-18～12-22）與 mobile 文件，仍無此項。
- 🔎 **查無官方**（標 2026-12-04｜查 sidebar、TestingCatalog｜複 2027-01-16）｜**TestingCatalog、Crypto Briefing 同日報導 Anthropic 對 Claude 網頁版推出新側邊欄／介面設計**（2026-12-04，皆僅標題）：具體改動內容未附；官方文件與 changelog 尚未見對應項目。
  - 2026-12-19 查 claude.com/changelog，無對應條目
  - 2027-01-02 查 claude.com/changelog 首屏（12-18～12-22），仍無對應條目。
- **Vercel MCP 可讓 Claude Code、Codex 呼叫 AI Gateway 模型，不需 API key**：這是 Vercel 的功能，費用扣團隊的 AI Gateway 額度（[Vercel changelog](https://vercel.com/changelog/vercel-mcp-can-now-run-ai-gateway-models)，2027-01-02 查，僅搜尋摘要）。
  - 涵蓋生成文字與圖片、型別化判斷、欄位擷取；The New Stack 2026-12-04 報導即此事。
- **`/security-review` 沒有下架**：[指令文件](https://code.claude.com/docs/en/commands)仍列出，CHANGELOG v2.1.323、v2.1.325 仍在改它（2027-01-02 查證）。
  - 12-04 的 Help Center release notes 改版只是頁面內容變動；該網址現已轉往 [claude.com/changelog](https://claude.com/changelog)。
- 🔎 **查無官方**（標 2026-11-26｜查 Google Drive、file browser｜複 2027-01-09）｜**TestingCatalog 報導 Claude 將推出 Google Drive 檔案瀏覽功能**（2026-11-26，僅標題）：官方說明中心現只有挑檔器，獨立的檔案瀏覽介面官方未載。
- 挑檔器用法：聊天按「+」選「Add from Google Drive」、可選最近檔案或貼連結；專案 Files 區可加 Drive（僅私人專案）（[來源](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)，2026-12-12 查證）。
  - 2026-12-26 再查同頁仍只有挑檔器；[claude.com/changelog](https://claude.com/changelog) 首屏（12-18 至 12-22）無此項
- **財經媒體（The Motley Fool，2026-11-17）稱 Anthropic 推出「Claude Sheets」屬實**：官方說明中心已有 [Get started with Claude Sheets](https://support.claude.com/en/articles/18324300)（beta，2026-11-10 起，2026-12-05 查證）；非 Claude Code 功能，細節見 [[entities/claude-workspace-suite]]。
- **Anthropic 使用政策更新：新增禁止對模型持續且無謂的辱虐行為**：官方公告（2026-10-08 發布、**2026-11-12 生效**）新增「sustained and needless abusive or cruel behavior toward our models」禁令，僅針對無明顯目的的極端情況
  - 一般挫折、反駁、黑暗創作題材與模型測試／研究不在範圍，主要執行手段仍是 Claude 結束對話。Forbes 2026-11-06 報導的「別對 Claude 太差」即此條（來源：[2026 usage policy update](https://anthropic.com/news/2026-usage-policy-update)，查證 2026-11-21）
- **漏洞修補負向對照（訊號待驗）**：SiliconANGLE 報導 Cogent Security 的 VR-1.1 模型在漏洞修補測試分數超越 Claude Code 與 Codex（2026-11-03）
  - 媒體稱（Unite.AI，11-21 查）LiveCVEBench 190 題 VR-1.1 修復 57.9%、Claude Code 與 Codex 各 45.3%，為 Cogent 自家執行、推論預算不同、無獨立重現，證據仍弱
- **社群工具聲稱可讓 Max $20 方案用量「擴大 50 倍」**（實測見 [[topics/community-cost]]）（[muaaz9329/cheap-ag](https://github.com/muaaz9329/cheap-ag)，186★，2026-11-01）：單一 GitHub repo 宣稱「50x your Claude usage」，未附測試方法或與官方用量上限的對照數據，證據薄弱；計費規則另見 [[entities/pricing]]。
- **社群工具聲稱效能優於 Claude Code（Show HN「Synaps」，2 分，2026-11-05）**：作者稱自家 Rust 改寫版 agent 工具 7ms 可 attach 到運行中的 daemon、40ms 啟動 daemon、cache 命中率 99%+，未附測試方法或與官方數據的對照，單一貼文、低互動，證據薄弱；[GitHub](https://github.com/HaseebKhalid1507/SynapsCLI)。
  - 同貼文稱 Anthropic 已為 Claude Code 新增規則禁止使用者自製遊戲且無選項關閉；此說法為作者轉述其在 Reddit 看到的二手訊息、非一手，且與已查證的遊戲複製限制範圍（僅擋「重現他人特定遊戲」，原創仍可做，見 [[entities/claude-code-known-issues]]「🧠 行為與品質」組）不一致，不採信、不另立條目。
- **Pro／Max 方案接續閒置對話前，若會吃掉相當比例的 5 小時用量額度會先警告**（v2.1.304 起，可選擇仍要接續，或開新對話讓 Claude 在你提到時查前一段；[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)，查證日 2026-11-08）。2026-10-21 媒體報導（MIXED Reality News）所指即此功能。
- **Amazon Bedrock 支援結構化輸出（schema-enforced outputs），涵蓋 Converse 與 InvokeModel 兩種 API 介面**（官方 structured outputs 文件的支援平台表列 Amazon Bedrock 與 Amazon Bedrock (InvokeModel) 皆為 stable）。
  - 來源：[官方文件](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)，查證日 2026-11-08；OpenTools 2026-10-20 報導。
- 🔎 **查無官方**（標 2026-10-15｜查 nested sessions｜複 2027-01-16）｜**Claude Code 桌面版推出「巢狀對話」**（Pasquale Pillitteri＋36Kr，2026-10-15，僅標題）
  - 2026-12-19 再查桌面版文件前 10 萬字：無「nested」一詞，僅載從某 session 啟動的新 session 會顯示在該 session 底下的側欄
  - 2 家媒體稱可讓單人同時指揮多個並行 agent；2026-12-05 查 [Desktop 文件](https://code.claude.com/docs/en/desktop)與 CHANGELOG 無此功能名稱
  - 官方僅載並行 session 與可巢狀的 subagent（`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`，見 [sub-agents](https://code.claude.com/docs/en/sub-agents)）
  - 2026-10-31 查 [桌面版文件](https://code.claude.com/docs/en/desktop.md)、`llms.txt` 索引與 changelog（2.1.316）均無「nested sessions」一詞，官方只有並行 session、side chat（`/btw`，不寫回主對話）與 session 互傳訊息，未見等同功能。
  - 2027-01-02 查 desktop 文件與 CHANGELOG（至 v2.1.358），仍無「巢狀對話」這個功能名稱。
    - 同報導的「已儲存環境設定」**已查實**：桌面版文件載有 saved environment（環境選擇器記錄 Claude 執行位置與資料夾，可建立、編輯、移除；查證日 2026-10-31，來源：[Desktop 文件](https://code.claude.com/docs/en/desktop.md#create-a-saved-environment)）。
- ✅ **SneakPeek（桌面版預覽窗格漏洞，CVSS 8.7）已於 2026-08-17 修補**（[Noma Labs 原文](https://noma.security/noma-labs/sneakpeek-how-the-preview-pane-in-claude-code-desktop-can-exfiltrate-your-data)，查證 2026-10-18）：於 Claude Desktop 1.30096.1 修完並經自動更新推送；CSO Online 的「256KB 預覽窗格洩密」是同一個漏洞。
  - **你該做的**：確認桌面版不低於 1.30096.1；CVE 與 GitHub 安全公告待發，時間線見 [[topics/ai-agent-safety]]。
- **claude.dev 是官方連結的開發者部落格，非新設「開發者中心」**（[Claude Code 產品頁](https://claude.com/product/claude-code)導覽列與頁尾「Developer blog」皆連此站，查證 2026-12-19）：Pasquale Pillitteri 2026-10-01 的稱呼僅標題。
  - 2026-10-17 第三方稱其 2026-09-30 上線、由 @ClaudeDevs 宣布；後續日報 10-04 見 claude.dev 刊出 Opus 5.5 使用教學文（HN 單日 224 分）。
- ✅ **Personal Finance 已於 2026-11-05 推出 beta（官方確認）**（[Anthropic 公告](https://claude.com/resources/articles/introducing-personal-finance-in-claude)、[說明中心](https://support.claude.com/en/articles/18185620-use-personal-finance-in-claude)，查證 2026-11-14）：美國 Pro／Max／Ultra 方案，唯讀連結銀行與信用卡帳戶，不能轉帳或投資。
  - 前身：2026-09-17 BleepingComputer 等據報在 iOS App 發現「Claude Money」Money 分頁；官方頁面未用該名稱，詳見 [[entities/claude-personal-finance]]。
- **官方頁未見 Claude for Excel／Word／PowerPoint／Outlook 下架**（查證 2026-10-03）：[Claude for Microsoft 365](https://claude.com/claude-for-microsoft-365) 頁載明 Excel、PowerPoint、Word 在所有付費方案正式可用，Outlook 在所有付費方案 beta，無下架聲明。
- support.claude.com 仍有獨立文章（[Excel](https://support.claude.com/en/articles/12650343-use-claude-for-excel)、[Word](https://support.claude.com/en/articles/14465370-use-claude-for-word)）。09-15 五份文件移除相關段落的原因官方未說明，僅確認產品仍在架。
- 同批新增 Salesforce in Claude（beta），09-16 Help Center release notes 另載 M365 connector 新增寫入工具（[release notes](https://support.claude.com/en/articles/12138966-release-notes)）。
- **M365 連結器寫入工具逐步預設開啟**（查證日 2026-12-09，來源：官方 changelog）：僅適用 2026-11-09 前已建立連結的組織，原為選用功能現改自動套用。
  - 同日異動文件：Help Center release notes、Pro/Max plan 說明、usage limits、usage credits、Fable 5 on your plan 五份文件同步異動。
- **Claude in Chrome 的 session 可由企業合規團隊經 Compliance API 調閱**（查證日 2026-10-17，來源：[Compliance API 官方文件](https://platform.claude.com/docs/en/manage-claude/compliance-api)）：Enterprise 組織以 Compliance Access Key 讀取 session 逐字稿。
  - 同一介面涵蓋 Cowork、Claude Code 等產品與 Activity Feed。**beta 之說已過時**（查證日 2026-10-31，來源：[Anthropic 部落格更新註記](https://claude.com/blog/compliance-api-cowork-and-claude-code)）：
    - 2026-08-11 原文稱「beta」，2026-08-26 更新註記改為 Cowork（桌面／網頁／行動）與 Claude Code（CLI／桌面）涵蓋已 GA，僅 Microsoft 365 add-ins 與 Claude Science 仍 beta；
      - [Compliance API 官方文件](https://platform.claude.com/docs/en/manage-claude/compliance-api)對 Activity Feed 與 session 端點未標 beta，MIXED Reality News 的「beta」沿用部落格原文。與 [[entities/claude-security]] 同源。
- **Claude Code 新增 Compliance API 與企業安全功能**（查證日 2026-09-20，來源：[Claude Help Center](https://support.claude.com/en/articles/13015708-access-the-compliance-api)、[platform.claude.com](https://platform.claude.com/docs/en/manage-claude/compliance-api)）：Compliance API 提供 Enterprise／Claude Console 客戶以程式化方式讀取組織 Activity Feed（含 chat、files、projects、sessions、users），供合規、稽核與治理使用；本機 Cowork／Claude Code session 端點於 2026-08-11 上線、2026-08-26 脫離 beta（遠端 Cowork session 端點則於 08-03 先上線）。與 Claude Enterprise／Claude Code Analytics API（回傳聚合用量與成本）不同，Compliance API 回傳逐事件紀錄。
  - Futurism（2026-11-03）以「監視」用詞報導此功能，報導未附存取範圍或啟用方式細節；功能本體即上述已查證的 Compliance API，非新功能。隱私爭議面見 [[topics/ai-agent-safety]]。
- **MCP Python SDK 的 OAuth 憑證外洩漏洞已修補（GHSA-qx49-fqc8-xw99，High、CVSS 7.5，2026-09-28 公開）**（查證日 2026-10-17，來源：[官方 advisory](https://github.com/modelcontextprotocol/python-sdk/security/advisories/GHSA-qx49-fqc8-xw99)）：安全面見 [[topics/ai-agent-safety]]。
  - 成因：OAuth 用戶端未在所有探索路徑驗證授權伺服器 issuer，惡意 MCP server 可誘使 client 把 client_secret、授權碼、PKCE verifier 送往攻擊者的 token endpoint。
  - 影響 1.9.1 至 1.30.0 前、2.0.0a1 至 2.2.0 前；1.30.0 與 2.2.0 已修補。stdio client、伺服器端與自帶 token 的 client 不受影響。
  - 升級後：ClientCredentials／PrivateKeyJWT provider 須另傳 `issuer=`，清除已存 client 註冊，疑似外洩的密鑰須輪替。
  - advisory 無 CVE，官方措辭為憑證外洩；Cycode 稱的 account takeover 是其後果推論。
- **Anthropic 為 Claude Desktop 開發的「類 Slack」功能已確認為 Claude Code Projects**（查證日 2026-09-20）：TestingCatalog（2026-08-16）原始報導所稱「built-in Slack」，經比對官方文件（[Projects](https://code.claude.com/docs/en/claude-projects.md)，2026-09-18 進入 Beta）確認為同一功能——一個對話統籌多個雲端 session（thread），可平行執行並跨裝置查看，形式類似頻道／討論串而非傳統聊天室；惟目前為 Pro／Max 方案的個人帳號功能（逐步開放中），並非 Team／Enterprise 的多人協作聊天室，TestingCatalog 原文強調的「多人協作」定位官方文件尚未載明。

其餘六則傳聞已於 2026-09-06 查證，結果見 [[entities/claude-code-releases#歷史記錄]]（五則結案、一則改列「已下架，原因未載」）。

近期新增已知問題與互動數更新見 [[entities/claude-code-known-issues]] 各組。

**產品定位：** Claude Code 是 Anthropic 的 AI 編碼 CLI 工具，已從程式碼助理擴展為完整 agent 開發平台——全桌面自動化、多代理管理（Managed Agents）、MCP Server 整合、Hooks 機制、AI 安全審查，以及可串接 1Password 憑證庫安全登入網站（密碼不外流至 Claude／Anthropic，技術細節見 [[entities/claude-code-features#核心功能]]）；GitHub Stars 達 **131,000+**。桌面版（Claude Code Desktop）官方文件（2026-08-26 查證）列出的功能：各自獨立 Git 隔離的並行 session、可拖曳的分割面板版面、整合終端機與檔案編輯器、側邊聊天（side chats），以及可從手機端啟動 session。該頁為靜態說明頁，本次重新抓取無法判斷是否含新增能力。

**官方使用研究：** Anthropic 發表基於 2025/10–2026/04 約 40 萬個 session 的分析研究，發現人類主導規劃決策、Claude 主導執行決策，且使用者領域專業越高，Claude 每條指令完成的工作量越大。

**市場與競爭：** Microsoft 正陸續取消內部授權轉推 GitHub Copilot CLI（見 [[topics/competitor-landscape]]）；Ramp AI Index 顯示 Anthropic 企業採用率持續領先 OpenAI（43.5% vs 39.7%，2026-08-12 發布，詳表見 [[topics/anthropic-business]]）；AWS 於 2026-07-15 推出「Claude Apps Gateway」，定位為 Claude Code 與 Claude Desktop 可自架部署（self-hosted）的控制平面，集中身分／政策／遙測／路由／支出上限，路由到 Bedrock 或 Claude Platform on AWS；**Claude Code CLI 官方內建支援**（`claude-apps-gateway` 專頁，2026-09-06 查證，[AWS 官方 blog](https://aws.amazon.com/blogs/) 07-08）。The GitHub Blog（2026-07-24，經 Google News 轉載）報導 Claude Opus 5 已在 GitHub Copilot 上線，屬 Anthropic 模型透過微軟生態系分發的延續；模型陣容細節見 [[topics/model-comparison]]。Unity 於 2026-09-10 推出官方 Claude Code 外掛，內建 29 項遊戲引擎相關技能，讓開發者可在 Unity 專案中直接透過 Claude Code 呼叫引擎層級操作（Pocket Gamer.biz、Inven Global 兩家遊戲媒體獨立報導）；此為 Unity 自家發行的第三方外掛，非 Anthropic 官方產物，故不進 [[feature-radar]]。The Information（09-15，僅標題）報導部分開發者正找方法在 Claude Code 中繞過官方模型、改接其他供應商，呼應既有「多模型路由/鎖定防禦」缺口，見 [[topics/official-community-gap]]；Dealroom（09-16，2 個來源同日報導）同向補充：開發者傾向把 Claude Code 接到非 Anthropic 模型後端執行，Anthropic 因此收不到對應 token 費用。TradingView（09-17，官方公告，僅標題可用）推出自家 MCP Server 讓 Claude 串接 TradingView 資料與操作，付費方案 public beta；與 Unity 外掛同屬第三方自行發行的 MCP／外掛整合，非 Anthropic 官方產物，故不進 [[feature-radar]]。

### 未歸類

%% 判不出該歸哪個子頁的條目先寫這裡，週更時分派（.claude/reporter-rules/features/pages.md 母頁路由表） %%
- **Google Workspace 公布 API 分層配額模型，限制 AI agent 存取 Gmail 等服務的額度**（[官方文件](https://developers.google.com/workspace/guides/quota-usage-tiers)，查證 2026-12-30）：依呼叫量把 AI agent 與開發者工具（含 Claude Code、Codex）分級管理，官方估計少於 1% 活躍開發者需升級方案。標題稱全面禁用，官方文件內容為分層配額，非禁止存取。

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥🔥🔥🔥🔥 |
| 試用價值 | ✅ 強烈推薦 |
| 最適合 | 需要 agentic 工作流、multi-agent 協作、或整合 MCP 工具的工程師與 SaaS 開發者 |
| 不適合 | 高度依賴 AWS Bedrock 接入（功能落差常態存在）；或對 CLAUDE.md 指令執行率有嚴格要求的場景 |

> 詳細最新熱度見 [[feature-radar]]

**反向對照**（替代方案宣稱比 Claude Code 好，證據等級寫在條內）：

- **社群工具 token-savior 自測宣稱優於 Claude Code 原生編碼表現（2026-10-07，Mibayy/token-savior GitHub repo 自述）**：作者自測稱 Claude Code 原生（plain）基準正確率 78.3%，低於其工具版本；證據等級僅作者自測，未附第三方覆核方法論或測試環境細節，僅供參考。
- **ZDNET 一篇文章稱實測改用免費本地 AI 工具組取代 Claude Code（2026-11-06，僅標題可用）**：報導僅標題層級資訊，未附測試方法、任務類型或結論方向，證據等級薄弱，不確定結果孰優孰劣。
- **microsoft/FreeHand 自稱在多項前沿模型測試中打敗 Claude Code 等同類 agent harness（GitHub Search，2026-12-06）**：證據等級僅摘要可讀，評測方法與題目集未全載，未見第三方覆核。
- **HN 347 分 Ask HN 討論串稱 guardrails 近期轉嚴後，使用者不再信任模型寫出程式碼的安全性而轉移平台（原文日期未附）**：單一討論串、無測試方法佐證，證據等級薄弱，僅供參考。


---

## 版本更新

逐版明細、stable／latest 通道與歷史記錄見 [[entities/claude-code-releases]]；升版前要知道的破壞性變更見 [[feature-radar#⚠️ 升級前要知道的預設值與破壞性變更]]。

## 相關議題

- [[topics/code-quality-decline]]
- [[topics/competitor-landscape]]（含 Google 未命名工具、Cursor、Windsurf、GitHub Copilot 等競品動態）
- [[topics/ai-agent-safety]]
- [[topics/official-community-gap]]（官方功能路線 vs 社群痛點缺口分析）
- [[topics/community-tech-tools]]（社群工具完整目錄、活躍度與採用狀態，每週策展）
- [[entities/claude-design]]（AI 設計工具，與 Claude Code 整合尚不完善）
- [[entities/openclaw]]（第三方 agentic 工具，Anthropic 主動管控中）
- [[entities/claude-tag]]（Slack-native AI 協作工具，定位為 Claude Code 向團隊協作方向的延伸）
- [[entities/boris-cherny]]（Claude Code 創始人）
- [[entities/cat-wu]]（前 Claude Code 產品負責人，AI 主動性論述；2026-11-04 卸任，下一站確認為 OpenAI）
- [[entities/claude-for-teachers]]（同為 Anthropic 產品線，面向 K-12 教師的免費進階存取方案）

## 參考來源（最近 10 則）

- [[news/2026-11-01]]
- [[news/2026-10-31]]
- [[news/2026-10-30]]
- [[news/2026-10-29]]
- [[news/2026-10-28]]
- [[news/2026-10-27]]
- [[news/2026-10-26]]
- [[news/2026-10-25]]
- [[news/2026-10-24]]
- [[news/2026-10-23]]
