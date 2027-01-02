---
page: "entities/claude-code-features"
kind: "entity"
type: "product"
status: "active"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-28"
last_news_update: "2026-12-28"
status_main: "active"
days_since_news: 5
parent: "entities/claude-code"
children: "[]"
page_role: "child"
days_since_news_subtree: 5
inbound_links: 16
attribution_count: 79
attribution_last: "2026-12-28"
top_source: "official-docs"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Code 功能怎麼用：hooks、subagent、桌面版

功能怎麼用：hook 能不能當防線、subagent 派哪種、桌面版能做什麼。

**類型：** product
**狀態：** active
**領域：** 🛠️ 工具/功能
**上層：** [[entities/claude-code]]
**首次出現：** 2025（正式推出）
**最後更新：** 2026-12-28
**最後新聞更新：** 2026-12-28
%% 2026-11-01 第 21 波自 [[entities/claude-code]] 拆出：核心功能、桌面版功能地圖、hooks、subagent 原文照搬；母頁現況的 23 條桌面版文件異動與「開發者須知」中屬用法的 8 條一併搬來；hooks 結論句依官方權限文件改寫、subagent 補平行分派一句（查證 2026-11-01） %%

> **最新動態**（2026-12-28）
> 指令總表新增 `/fast [on|off]` 切換 fast mode；桌面版文件新增 `API_TIMEOUT_MS`，本機 session 預設逾時 15 分鐘。

---

## 摘要

- **hook 能不能當防線**：hook 一觸發就是硬擋，但不保證會觸發；要保證一定擋，用沙箱；deny 規則與 hook 都當第二層（見 [[#hooks：事件、失效模式與能不能當防線]]）。
- **平行分派派哪種 subagent**：什麼都不設就在背景跑、同時最多 20 個；要共用主對話的 context 與 cache 選 fork（見 [[#Subagent 型別差異對照]]）。
- **桌面版能做什麼**：依主題歸群在 [[#桌面版功能地圖]]，每條日期對到同頁「桌面版文件時序」。
- 官方建議的做法見 [[topics/coding-workflow-guide]]；還沒公告、只出現在出貨 build 裡的旗標見 [[topics/claude-code-experimental]]；Mods 見 [[entities/claude-mods]]；文中「已知問題頁」指 [[entities/claude-code-known-issues]]。

## 核心功能

- **`/big-bets [area or idea]`**（官方指令總表新增，2026-12-22 查證，[指令總表](https://code.claude.com/docs/en/commands.md)）：開一個雲端 session 找「最能賺錢或省錢的工作」；逐步開放中，`/` 選單是否列出視帳號而定，需 Claude Code v2.1.354 以上。
- **`/desktop`**（官方指令總表新增，2026-12-22 查證，[指令總表](https://code.claude.com/docs/en/commands.md)）：把目前 session 接續到 Claude Desktop（原文截斷，細節未載）。
- **`/fast [on|off]`**（官方指令總表新增，2026-12-28 查證，[指令總表](https://code.claude.com/docs/en/commands.md)）：可在 Claude 工作時即時切換 fast mode；非互動模式（`-p`）下的可用性受限，fast mode 本身的效果未載，細節見 [fast-mode 文件](https://code.claude.com/docs/en/fast-mode.md)。
- **CLAUDE.md** — 專案級別的 AI 指令設定
- **Hooks** — 在特定事件前後注入自定義邏輯（如：修改代碼後強制跑測試）
- **Skills** — 可複用的任務封裝單元，Claude 透過描述自動觸發；官方產品線與生態詳見 [[entities/claude-skills]]
- **MCP 伺服器技能（v2.1.332 beta → v2.1.353 正式發布）** — 從 MCP 伺服器讀取技能，`/` 選單顯示為 `server:skill`，其他技能名稱不受影響（[v2.1.332 Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.332)、[v2.1.353 Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.353)）
- **MCP 工具結果支援圖片**（Help Center release notes 12-17 公告、SDK sdk-v1.23.0／v2.23.0 同步，2026-12-19 查證）：Claude 可直接讀懂 MCP connector 回傳的圖片，不必先轉成文字描述才能處理。
- **`/skill-doctor`**（v2.1.252+，查證日 2026-09-25，[官方 skills 文件](https://code.claude.com/docs/en/skills)）— 列出每個 skill 的 context 成本與叫用次數、標出從未叫用的並說在哪關；報告在 `/plugin` Stats 頁。只算用量，不評內容
  - 不含 bundled／enterprise skills；Remote Control 連線與跳過 feature-flag 抓取的 session 不可用
- **Agent Teams** — 多 agent 協作，目前僅支援 Claude 實例（社群已有 workaround）
- **MCP Servers** — 外部工具整合（注意：多個 MCP 可能導致每次訊息消耗 20k+ tokens）
  - **MCP Tasks（public beta）與 Elicitations 已有官方說明**：MCP tasks 由 server 執行長任務，需 Claude Code CLI v2.1.304+，v2.1.319 起無需 feature-flag 抓取即可使用，`CLAUDE_CODE_DISABLE_MCP_TASKS=1` 可關閉。
    - Elicitation 對話框可在任務執行中向使用者要輸入（[MCP 文件](https://code.claude.com/docs/en/mcp.md)、[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)，查證日 2026-11-08）。
    - 2026-10-25 Forkast News 的「限量發布」措辭官方未用。
- **Memories** — 跨 session 的持久記憶（Managed Agents Beta）
- **Claude Artifacts 負向對照（訊號待驗）**：Show HN「r3, A local alternative to Claude Artifacts」（2026-09-26）主張本地替代方案優於官方 Artifacts；僅單一 HN 貼文、2 分，未附測試方法或具體指標，證據不足
- **Claude／Codex 安全防護負向對照（訊號待驗）**：HN「Attack yourself using DeepSeek API」（2026-12-26）作者自述 Claude／Codex 拒絕執行自我滲透測試任務，改用 DeepSeek＋API 金鑰找出一個高風險漏洞；僅單一 HN 貼文、28 分，未附第三方驗證方法，證據不足
- **1Password 整合已確認**（查證日 2026-09-20，[Claude Help Center](https://support.claude.com/en/articles/15936181-get-started-with-1password-for-claude)）：「1Password for Claude」為 beta 功能，適用 Pro／Max／Team／Enterprise 付費方案，僅支援 macOS 版 Claude Desktop；於 Desktop「設定 > Connectors」連結 1Password 後，Claude 遇到登入頁面時向 1Password 請求憑證，1Password 顯示欲使用的項目並經生物辨識確認，憑證由 1Password 直接填入頁面，密碼與一次性驗證碼皆不進入模型的 context、記憶體或 Anthropic 系統；Team／Enterprise 組織預設關閉，須由 Owner 於組織設定手動開啟。
- **Claude Platform 基礎設施同週多項轉正式發布（12-15～12-16，Claude Changelog）**：Rust SDK 公開測試（`cargo add anthropic`）；OpenTelemetry 追蹤全面 GA（含 AWS／Google Cloud 代管版）。
  - 同批：MCP tunnels GA（Claude Enterprise，免開防火牆連接埠）；SSH sessions GA（桌面版 Code 分頁，跑遠端機器上的 Claude Code）。
- **Claude Desktop 新增「廣播模式」遮蔽畫面分享時的 API 金鑰與 email（訊號待驗）**：finance.biggo.com（經 Google News，2026-12-16）報導 Anthropic 為 Claude Desktop 新增螢幕分享時自動遮蔽畫面機密資訊的功能；僅單一來源、標題層級，觸發條件與涵蓋範圍未附。
- **Quick Write 口述打字新增（beta，2026-12-17 公告）**：Claude Desktop 於 macOS／Windows／Linux X11 新增口述輸入，說的話轉文字打在其他 App 游標處；開放 Free／Pro／Max／Ultra 方案（[Changelog](https://claude.com/changelog/dictate-with-quick-write)）。
  - 開啟路徑 Settings > Desktop app > Quick write > Dictate anywhere；macOS 需另外核准 Accessibility 與麥克風權限。
  - 裝置政策（Claude device policy）管控的電腦預設關閉，開啟條件原文截斷。
- **官方文件索引移除「Claude Code in Slack」頁**（[文件索引](https://code.claude.com/docs/llms.txt)，2026-12-02）：獨立說明頁下架，功能是否仍可用未載（僅標題變動）。
- **官方文件新增頁：Claude Code 接 Google Cloud（Anthropic managed）模型**（[文件索引](https://code.claude.com/docs/llms.txt) 新增 [claude-models-on-google-cloud-anthropic-managed.md](https://code.claude.com/docs/en/claude-models-on-google-cloud-anthropic-managed.md)，2026-11-14）：具體設定步驟與可用範圍未載（僅標題可用）。
- **Claude Desktop 新增 release channel 版本頻道設定**（[Help Center Release Notes](https://support.claude.com/en/articles/12138966-release-notes)，2026-11-17）：可選擇更新時走哪個版本頻道，Stable 頻道維持現狀；同一批文件移除「Organize your tasks with projects in Claude Cowork」一段。
- **官方文件索引新增 3 頁：VS Code 擴充套件**（[文件索引](https://code.claude.com/docs/llms.txt) 新增 [Use the VS Code extension](https://code.claude.com/docs/en/vs-code-guide.md)、[VS Code extension settings and shortcuts](https://code.claude.com/docs/en/vs-code-settings.md)、[Troubleshoot the VS Code extension](https://code.claude.com/docs/en/vs-code-troubleshooting.md)，2026-12-10）：具體內容未載（僅標題可用）。
- **個人 Pro／Max／Ultra 登入指令統一為 `claude auth login`／`claude auth logout`**（[Use Claude Code with your Pro or Max plan](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan)，2026-12-10）：舊版文件寫法為 `claude login`／`claude logout`。
  - 與既有 Enterprise Admin Console 組織登入指令（見 [[entities/claude-code-releases#最新版本|v2.1.330]]）同一組指令，非新增功能。
- **官方文件索引新增 4 頁：Bash sandboxing**（[文件索引](https://code.claude.com/docs/llms.txt) 新增 [Require](https://code.claude.com/docs/en/sandbox-admin-config.md)／[Reference](https://code.claude.com/docs/en/sandbox-reference.md)／[Setup](https://code.claude.com/docs/en/sandbox-setup.md)／[Troubleshoot](https://code.claude.com/docs/en/sandbox-troubleshooting.md)，2026-12-11）：新增管理員可組織強制啟用的 Bash 沙箱設定，步驟與規格未載。
- **Help Center release notes 新增「Claude Code IDE Engineering」頁**（[原文](https://support.claude.com/en/articles/12138966-release-notes)，2026-12-14）：具體內容未載（僅標題可用）。
- **模型設定段落再變**（來源：[Claude Code model configuration](https://code.claude.com/docs/en/model-config)，查證 2026-11-21）
  - 官方 model-config 頁的相關段落自 2026-11-09 起多次增刪（見下兩條沿革）
  - 現行頁面含「Available models／Adjust effort level／Extended thinking」等段
  - 切換說明改指 `opus`→Opus 5.5、`sonnet`→Sonnet 5.5、`haiku`→Haiku 5.5，並新增 `fable` 別名（Fable 5.2，v2.1.321+）
  - 屬文件搬移與別名更新，不是新增指令
  - 11-10 該段與切換說明再被移除，內容仍未載。
  - 11-15 再新增「Claude Code model configuration」與「為何對話中換成 Opus 5／5.5」兩段，同時移除「切換模型、effort 與 thinking 設定」與「訓練資料多新」兩段；段落在新增／移除間反覆第三次，具體設定內容仍未載。

### Claude Ship：自動審查、修復與核准 PR

**2026-11-23 官方發布**：Claude 自動審查 pull request、修好問題，並依團隊設定的規則核准變更；把三個 GitHub PR agent 收在一處（[官方文件](https://code.claude.com/docs/en/claude-ship)）。

完整說明（三個 agent 分工、誰能用、怎麼開、會不會沒人看就合併、收費）住 [[entities/claude-ship]]；本節只留與 Claude Code 本體的接點。

**指令**：Claude Code 裡對自己的 PR 下 `/ship`；另有 `/steward`。

官方文件索引同日新增 16 頁設定與疑難排解文件，含 [Approvals classifiers](https://code.claude.com/docs/en/approvals-classifiers.md)、[GitHub rules](https://code.claude.com/docs/en/approvals-github-rules.md)、[policy file reference](https://code.claude.com/docs/en/approvals-policy.md)、[在 PR 上使用 Approvals](https://code.claude.com/docs/en/approvals-pull-requests.md)、Set up／Troubleshoot Claude Approvals、Set up／What can access／Troubleshoot PR Steward。

桌面版文件同日新增對應能力：「Walk through in changes」可逐筆走過 diff 裡的每個發現；Auto-verify 預設開啟，可在 `.claude/launch.json` 加 `"autoVerify": false` 關閉（見 [[#桌面版文件時序]]）。

Build Flags 同日新增 `CLAUDE_CODE_DISABLE_SHIP`、`CLAUDE_CODE_DISABLE_DESKTOP_SHIP` 兩個候選旗標，名稱與本功能吻合，疑為對應的關閉開關（見 [[topics/claude-code-experimental]]）。

Reuters（含 Investing.com 等 3 個來源同日報導）、The Verge 等至少 10 家獨立媒體同日跟進報導。已回報 [[feature-radar]]。

**11-24 增補**：Superpower Daily 標題稱 Claude 的政策檢查（policy check）不能取代人工 code owner 核准（僅標題）；Help Net Security、SiliconANGLE 等另有媒體同日跟進報導。熱度更新已回報 [[feature-radar]]。

### 桌面版功能地圖

> 把下方「桌面版文件時序」的桌面版文件（`desktop.md`）異動依主題歸群；每條只收時序條目已記的事實，日期指向時序原條。官方文件 [desktop.md](https://code.claude.com/docs/en/desktop.md)，彙整日 2026-10-25。

**Claude Ship／Auto-verify（桌面版）**
- 12-09：Auto-verify 補充說明驗證方式，細節見時序。
- 11-23：「Walk through in changes」逐筆走查 diff 裡的每個發現；Auto-verify 預設開啟，`.claude/launch.json` 設 `"autoVerify": false` 可關閉；本機安裝的 plugin 不帶入 cloud session；側邊聊天視窗提問不寫入主對話紀錄。

**語音通話**
- 12-15：新增用語音通話跟 Claude 對話的功能（Talk to Claude in a voice call），介面新增對應圖示，細節見時序。
- 觸發與範圍（2026-12-20 查證）：桌面版提示框點 **Talk to Claude** 開始通話，claude.ai/code 雲端 session 有同一按鈕也能用；權限提示與計畫核准仍在畫面操作，**End call** 掛斷；Pro／Max／Ultra／Team 公開 beta（[desktop.md](https://code.claude.com/docs/en/desktop.md)、[官方公告](https://claude.com/changelog/voice-conversations-in-claude-code)）。
- 另：Claude 一般語音模式 12-11 起可交辦文件、簡報、試算表，邊講邊做（beta，Pro／Max／Ultra／Team，[官方公告](https://claude.com/changelog/request-work-in-voice-mode)）。
- 另有口述打字功能 Quick Write（beta，12-17 公告，轉文字打進其他 App）：見[[#核心功能|核心功能]]。

**下載與安裝**
- 12-11：新增三平台檢查更新方式——Linux 用 `apt`、Windows 按 Alt 開選單「Help > Check for Updates」、macOS 選單列「Claude > Check for Updates」。
- 11-24：新增 Download for Windows、Download for macOS 兩個下載卡片；Windows ARM64 另提供獨立安裝版下載連結。
- 12-03：ARM64 Windows 需 Claude Code v2.1.334 以上版本。

**驗證與網站授權**
- 12-03：用 API key 驗證，或在 Amazon Bedrock／Google 驗證方式下，部分指令不可使用（原文未列出具體指令，截斷）。
- 12-03：瀏覽器網站授權分三級——「本次 session」核准最長 24 小時（提早關閉 App 則提前失效）、「僅本次」只核准當次頁面、「永久允許」（原文另有段落未列）。

**SSH 遠端與離線續跑**
- 12-15：SSH session 相關說明自 desktop.md 搬出，另立 3 頁（組織管理、疑難排解、SSH session），desktop.md 同時大幅減少篇幅（推論，見時序）。
- 12-11：在 SSH session 按「Create PR」前，須先在遠端機器設好 `git` 與 `gh`。
- 12-02：新增 SSH host 上對 MCP 伺服器完成登入的說明、請 Claude 開另一個 session、終端機完成 `mcp-remote` 登入、SSH session 限制 hooks 執行（另有 49 段未列）。
- 11-29：新增 SSH session 卡住或連不上時的排查指南，列出錯誤卡片對照怎麼處理、何時該選「在雲端繼續」或改用本機編輯器開資料夾。
- 11-28：新增「SSH host allowlist 的套用範圍」小節（細節未載，原文截斷）。
- 11-20：主機顯示按鈕或清單時皆可新增 SSH connection（清單方式在最下方選取）；連線名稱可選填，留空用 SSH host 值；SSH／WSL 檔案在 Browser pane 開啟時預覽不執行腳本，腳本繪製的圖表／表格會是空的。
- 11-10：SSH session 讀取遠端主機上的 managed settings 檔（後半句截斷）；Linux／macOS 遠端在 Desktop 斷線時，worktree 內的編輯仍可繼續。
- 11-09：新增 session 內預覽 HTML 檔案——session 內直接預覽不執行腳本，匯出後在本機瀏覽器開啟才會執行；組織可關閉此預覽的腳本執行。
- 10-08：可從連結開啟 SSH session，分「已有連線」「新連線」。
- 10-14：SSH 遠端工作流程擴充——連線需求、macOS／Linux 沿用既有 SSH 設定、支援 Windows 遠端機器；Desktop 離線時任務在背景續跑，連回後處理期間送達的請求。
- 10-15：新增 SSH／TLS 代理疑難排解（`HTTPS_PROXY`、`NODE_EXTRA_CA_CERTS` 等）。
- 10-11：SSH session 在連線設定 Worktree folder（遠端路徑，如 `~/worktrees`）。
- 10-17：結束 App 後任務是否續跑依平台分流——macOS／Linux 帳號登入可接回；Windows 或第三方 provider 接不回。
- 09-25：本機與 SSH session 自動載入帳號已啟用的 skills／plugins。

**dev box 與受管裝置**
- 12-15：HIPAA 組織下 Cloud sessions 與 Remote Control 同樣預設關閉，與既有 Desktop 總開關一致（見「開發者須知」）。
- 12-09：新增 `desktopMcpServersListScope` 設定，套用範圍見時序。
- 12-06：`browserExternalPageTools`、`disableBrowserExternalNavigation` 同時適用於 Cowork 與一般對話，不只內建瀏覽器本身。
- 11-28：新增「伺服器端管理設定與電腦 managed settings 分別套用哪些設定項」說明章節；新增「為新 session 設定起始模型」小節；使用者切換至另一組織或個人帳號、或 Desktop 尚未抓到伺服器設定前，電腦上該留存哪些清單的規則（細節未載，原文截斷）。
- 11-25：新增「為所有使用者部署技能」管理功能；Desktop session 預設不開啟實驗性 Code Mode；本機 session 設定依各使用者電腦、SSH session 依各遠端主機分別載入；伺服器管理設定載入前，設定項目全部顯示灰色。
- 11-18：桌面版內建 Claude Code 版本比組織設定上限還新時，顯示提示訊息。
- 11-12：管理員提醒——`forceLoginOrgUUID` 不宜單獨搭配 Console 組織 ID。
  - `browserExternalPageTools`、`disableMobileSimulatorTools`、`disableBrowserExternalNavigation` 三設定需新版 Claude Desktop（`disableMobileSimulatorTools` 首見 09-14）。
  - 預覽不執行腳本，腳本繪製的圖表／表格會空白（同 11-09）。
- 10-24：新增內容集中於 dev box 設定範例（`acme-dev create`、`devbox` id／name）。
- 10-24：「Local sessions on managed devices」一節與 Notification／PermissionRequest hook 範例經 2026-11-08 查證仍在現行文件（hook 範例移到遠端 session 權限提示段），並非移除。
- 10-12：組織設定 `disableDesktopLocalSessions`、`sshHost`／`sshHostAllowlist`（見「開發者須知」）。
- 10-05：HIPAA 組織「Desktop」「雲端 session」兩個管理開關，Desktop 預設關閉（見「開發者須知」）。

**Dispatch 與 Claude 建議的任務**
- **12-11：Dispatch 功能正式下線**（[Help Center release notes](https://support.claude.com/en/articles/12138966-release-notes) 確認退役；所有使用者都不能再用，[官方 changelog](https://claude.com/changelog/dispatch-is-now-retired)）：已知問題頁 #40283、#45937 兩則回報隨功能撤除不再適用。
- Dispatch：10-22 桌面文件增 Dispatch 說明（細節未載，見 [[entities/claude-code-releases#歷史記錄]]）；相關未修問題見已知問題頁 #40283、#45937。
- 11-21：Dispatch 不開放給新使用者；未出現於 Claude app 時另有替代做法（連結文字截斷，見上方時序）。
- Claude 建議的任務：本頁尚無對應的時序條目。

**Auto mode availability**
- 12-19：安全分類器（safety classifiers）審查 auto mode 下 Claude 在外部頁面的寫入動作（如打字），各權限模式皆審查；Claude Code v2.1.345+ 可在 Bypass permissions 模式跳過審查，細節見時序。
- 10-21：桌面版文件新增 Auto mode availability 小節。
- 09-02：Auto mode 開放所有 Anthropic API 使用者，需 Opus 4.6／Sonnet 4.6 以上（見「開發者須知」）。

**session 資料夾與環境**
- 12-22：新增「在 session 中新增或移除資料夾」「把 CLI session 搬進 Desktop」「檢視／編輯 instructions 與 memory」三項說明；新增環境時若對話框詢問執行位置，選 Cloud，細節見時序。
- 10-20：文件新增 171 段、移除 65 段，聚焦 session 資料夾管理與已儲存環境；新版對應寫法未見列出。
- 10-11：本機 session 於設定 > Claude Code 設 Worktree location。
- 10-09：本機 session 顯示獨立版本號；「+ New session」或 `Cmd+N`／`Ctrl+N` 開新 session。
- 10-04：「Continue in」拆成個別選項，可選 Cloud 或直接以編輯器／檔案管理器開 session 資料夾。
- 09-14：雲端 session 可掛載多個 repository。
- 09-12：Git 需求改為「用獨立 worktree 的 session 才需要」。

**Agent teams**
- 本頁沒有桌面版文件對應條目；機制見「Subagent 型別差異對照」軸線 4。

**其他**
- 12-28：新增 `API_TIMEOUT_MS` 環境變數說明——本機 session 預設逾時 15 分鐘，需更長逾時須改裝 CLI 並自行在 shell 設定，細節見時序。
- 12-18：新增「Move a chat to Claude Code」——把一般聊天搬進 Claude Code session，Add the chat（保留原聊天）或 Move the chat（移走）兩種方式；本機存一份聊天副本，資料保留與刪除方式另有說明；整合終端機說明改寫。
- 12-17：新增多個 MCP 工具類別說明（瀏覽器操作、電腦操作、Chrome 外掛、iOS 模擬器、MCP registry 等）；新增「從置中的提示框開始一個 session」操作說明。
- 12-10：Session 列表新增文件說明——hover 標題列顯示「Group and sort」icon 可點擊；新增登入所需的 captcha 網域白名單（`challenges.cloudflare.com`、`hcaptcha.com` 等，封鎖會擋到登入流程）；面板切換（Terminal／Changes／Browser／Files）點按鈕即可，細節見時序。
- 12-09：Artifacts 新增可從第三方來源載入字型與 JavaScript 函式庫，細節見時序。
- 12-06：Team／Enterprise 須搭配指定版本以上的桌面版並具 Owner 權限，才能設定 Code 分頁的 computer use。
- 11-30：新增 hooks 設定範例片段（`PreToolUse`、`matcher: "Bash"`、`denyInsteadOfPrompting`、`parentSettingsBehavior`），片段語意原文未載（另有 134 段未列）。
- 11-21：Code tab 的 Computer use 需 Pro／Max／Ultra 方案（macOS／Windows）；使用前須在設定開啟（另見 09-15 背景行為、10-04 設定路徑搬動）。
- 11-17：側邊欄整合 Connectors 與 Plugins 進單一 Plugins 目錄入口。
- 11-05：文件增字（216,003→217,701），段落超過自動比對上限，改了哪些主題未知，需自行開原文比對。
- 11-04：文件增字（211,650→216,003），段落超過自動比對上限，改了哪些主題未知，需自行開原文比對。
- 11-03：文件增字（209,756→211,650），段落超過自動比對上限，改了哪些主題未知，需自行開原文比對。
- 11-02：文件增字（207,065→209,756），段落超過自動比對上限，改了哪些主題未知，需自行開原文比對。
- 10-21：session details panel 用量顯示方式、憑證來源設定步驟。
- 10-01：`claude --desktop` 直接開桌面版。
- 09-30、09-15：`/resume` 接續終端機／CLI session。
- 09-19：Transcript 新增 Thinking／Verbose 檢視。
- 09-14：`disableMobileSimulatorTools` 可封鎖 iOS 模擬器工具。

### 桌面版文件時序

- **官方文件更新**（2026-12-28）：桌面版文件字數由 158,561 增至 158,606，新增 6 段。
  - **新增內容（原文列出的部分）**：新增 `API_TIMEOUT_MS` 環境變數說明——本機 session 預設逾時為 `900000`（15 分鐘），需要更長逾時須改裝 Claude Code CLI、自行在 shell 設定該變數後於終端機執行 `claude`；另提及 `OTEL_RESOURCE_ATTRIBUTES`（原文截斷，另有未列，[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-12-22）：桌面版文件字數由 154,120 增至 157,690，新增 58 段。
  - **新增內容（原文列出的部分）**：新增「Add or remove folders in a session」「Move a CLI session into Desktop」「View or edit instructions and memory」三個章節標題；新增環境設定說明——加新環境時若對話框詢問執行位置，選 Cloud（另有約 55 段未列，[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-12-19）：桌面版文件字數由 154,043 增至 154,120，新增 2 段。
  - **新增內容**：auto mode 可用時，安全分類器會審查 Claude 在外部頁面上的寫入動作（如打字），各權限模式皆審查；Claude Code v2.1.345 以上可在 Bypass permissions 模式跳過此審查（原文截斷，[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-12-18）：桌面版文件字數由 152,582 增至 154,043，新增 7 段、移除 1 段。
  - **新增內容**：新增「Move a chat to Claude Code」一節——把聊天搬進 Claude Code session，分 Add the chat（保留原聊天）、Move the chat（移走）兩種方式；Claude Code 會在本機存一份聊天副本，說明資料保留與刪除方式；整合終端機說明改寫（[原文](https://code.claude.com/docs/en/desktop.md)）。
  - 移除段落為舊版整合終端機說明文字，已改寫為新版本（非功能移除）。
- **官方文件更新**（2026-12-17）：桌面版文件字數由 145,721 增至 152,582，新增 96 段、移除 53 段。
  - **新增內容（原文列出的部分）**：新增多個 MCP 工具類別說明（`mcp__Claude_Browser`、`mcp__computer-use`、`mcp__claude-in-chrome`、`mcp__mcp-registry` 等 9 類）；新增「從置中的提示框開始一個 session」等 2 個章節標題（另有 91 段未列）。
  - 移除段落含「新增環境」操作步驟（原文截斷，另有未列，[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-12-16）：桌面版文件字數由 272,300 驟降至 145,721（減少約 126,579 字），同日文件索引新增 3 頁 SSH 相關頁面（組織管理、疑難排解、SSH session），疑為原 SSH 段落搬遷至獨立頁面所致（推論）。
  - **新增內容（原文列出的）**：新增用語音通話跟 Claude 對話的說明（「Talk to Claude in a voice call」，含圖示）；其餘新增內容多為既有 SSH 說明的零星殘留（另有約 27 段未列）。
- **官方文件更新**（2026-12-15）：桌面版文件字數由 272,098 增至 272,300，新增 2 段、移除 1 段（移除段落僅存雜湊，無法列出原文）。
  - **新增內容（原文列出的）**：在啟用 HIPAA 的 Enterprise 組織裡，Cloud sessions 與 Remote Control 預設關閉；Desktop 總開關本身也預設關閉，須由 Owner 另外開啟（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-12-11）：桌面版文件改版，新增三平台各自的檢查更新方式（Linux 用 `apt`；Windows 按 Alt 開選單「Help > Check for Updates」；macOS 選單列「Claude > Check for Updates」）。
- 同次改版另載：SSH session 內按「Create PR」前須先在遠端機器設好 `git` 與 `gh`（字數與段數未載）。
- **官方文件更新**（2026-12-10）：桌面版文件字數由 273,923 增至 274,260，新增 23 段、移除 21 段（原料各僅列前 5／移除段落僅存雜湊無法列出）。
  - **新增內容（原文列出的部分）**：Session 列表 hover 標題列會顯示「Group and sort」icon，可點擊（細節待查，見下方已知問題）。
  - worktree 有未提交變更時，本機 session 關閉後仍留在磁碟上；分頁切換（Terminal、Changes 的 diff 檢視、Browser、Files）點按鈕即可。
  - 登入流程需放行 `challenges.cloudflare.com`（Cloudflare 驗證）與 `hcaptcha.com`／`*.hcaptcha.com`（hCaptcha 驗證）兩個網域，封鎖會擋到登入（另有 18 段未列）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-12-09）：桌面版文件字數由 274,361 減至 273,923，新增 3 段（原文列出，移除段落未列出）。
  - **新增內容（原文列出的）**：Claude 會自動截圖、檢查 DOM、點擊元素、填表單並修正問題以驗證自己的改動；Artifacts 現在也能從第三方來源載入字型與 JavaScript 函式庫；新增 `desktopMcpServersListScope` 設定，可選擇管理的 `allowedMcpServers`／`deniedMcpServers` 清單套用範圍（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-12-06）：桌面版文件字數由 271,649 增至 274,026，新增 18 段（移除段落未列出）。
  - **新增內容（原文列出的）**：`browserExternalPageTools`、`disableBrowserExternalNavigation` 同時適用於 Cowork 與一般對話；Code 分頁 computer use 在 macOS／Windows 需 Pro／Max／Ultra 方案，Team／Enterprise 須指定版本桌面版並具 Owner 權限（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-12-03）：桌面版文件字數由 269,467 增至 271,649，新增 44 段（移除段落未列出）。
  - **新增內容（原文列出的）**：用 API key 驗證，或在 Amazon Bedrock／Google 驗證方式下部分指令不可用；ARM64 Windows 需 Claude Code v2.1.334 以上版本；瀏覽器網站授權分三級——「本次 session」核准最長 24 小時（提早關閉 App 則提前失效）、「僅本次」、「永久允許」（另有段落未列）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-12-02）：桌面版文件字數由 262,384 增至 269,467，新增 54 段、移除 9 段（移除段落僅存雜湊，無法列出原文）。
  - **新增內容（原文列出的）**：新增「Sign in to an MCP server on an SSH host」節；可請 Claude 開另一個 session；終端機完成 `mcp-remote` 登入；SSH session 限制 hooks 執行（另有 49 段未列）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-30）：桌面版文件字數由 240,260 增至 262,384，新增 139 段、移除 25 段（移除段落僅存雜湊，無法列出原文）。
  - **新增內容（原文列出的）**：新增 hooks 設定範例片段，含 `PreToolUse`、`matcher: "Bash"`、`denyInsteadOfPrompting: true`、`parentSettingsBehavior: "merge"`，片段語意原文未載（另有 134 段未列）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-29）：新增 SSH session 卡住或連不上時的排查指南，列出錯誤卡片對照怎麼處理、何時該選「在雲端繼續」或改用本機編輯器開資料夾（[原文](https://code.claude.com/docs/en/desktop.md)）。
%% H-c81069 部分解消：11-29 內容已由日報摘要（非逐段原文）補列，無字數欄；11-30 條由補跑日報補上（240,260→262,384）；12-01 無 desktop.md 條目，字數推定持平（12-02 條起點同為 262,384），不回溯更動 %%
- **官方文件更新**（2026-11-28）：桌面版文件字數由 229,480 增至 236,620，新增 43 段（移除段落未列出）。
  - **新增內容（原文列出的）**：新增「哪些設定分別由伺服器端管理設定與電腦上的 managed settings 決定」「為新 session 設定起始模型」兩個管理章節；新增「SSH host allowlist 的套用範圍」小節；使用者切換至另一組織或個人帳號、或 Desktop 尚未抓到伺服器設定前，電腦上該留存哪些清單的規則（原文截斷）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-25）：桌面版文件字數由 228,099 增至 229,480，新增 13 段（移除段落未列出）。
  - **新增內容（原文列出的）**：新增「為所有使用者部署技能」管理員章節；Desktop session 預設不開啟實驗性 [[#核心功能|Code Mode]]；本機 session 的設定依使用者各自的電腦載入、SSH session 依各遠端主機載入；伺服器管理設定尚未載入完成前，所有設定項目顯示灰色（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-24）：桌面版文件字數持平（228,099→228,099），新增 3 段（移除段落未列出，淨增減互相抵銷）。
  - **新增內容（原文列出的）**：新增 **Download for Windows**、**Download for macOS** 兩個下載卡片；Windows ARM64 另提供獨立安裝版下載連結（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-23）：桌面版文件字數由 227,979 增至 228,099，新增 12 段（移除段落未列出）。
  - **新增內容（原文列出的）**：「Walk through in changes」開啟 diff 畫面逐筆走過每個發現，為 Claude Ship 自動審查機制在桌面版的入口，見 [[#Claude Ship：自動審查、修復與核准 PR]]；本機安裝的 plugin 不會帶進 cloud session（[原文](https://code.claude.com/docs/en/desktop.md)）。
  - 新增側邊聊天視窗可針對目前 session 提問，答案不寫入主對話紀錄；Auto-verify 預設開啟，可在 `.claude/launch.json` 加 `"autoVerify": false` 關閉（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-21）：桌面版文件字數由 227,349 增至 227,979，新增 5 段（移除段落未列出）。
  - **新增內容（原文列出的）**：Code tab 的 Computer use 需 Pro／Max／Ultra 方案，macOS／Windows 可用（其餘平台未列，原文截斷）；Dispatch 現在不開放給新使用者，未出現時另有替代做法（連結文字截斷）；使用前先在設定確認 Computer use 已開啟（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-20）：桌面版文件字數由 227,103 增至 227,349，新增 26 段、移除 21 段（移除段落僅存雜湊，無法列出原文）。
  - **新增內容（原文列出的）**：主機顯示為按鈕時選 **Add SSH connection…**；顯示為清單時打開清單、在最下方選 **Add SSH connection…**；連線名稱可選填，留空則用 SSH host 值（[原文](https://code.claude.com/docs/en/desktop.md)）。
    - SSH／WSL 檔案在 Browser pane 開啟時，預覽不執行腳本，腳本繪製的圖表／表格會是空的；側邊面板可顯示或隱藏，可從面板清單選分頁（原文另有 21 段未列）。
- **官方文件更新**（2026-11-18）：桌面版文件字數由 226,602 增至 227,103，新增內建 Claude Code 版本比組織設定的上限還新時顯示的提示訊息說明（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-17）：桌面版文件字數由 226,194 增至 226,602，新增 12 段、移除 6 段（移除段落未載）。
  - **新增內容**：側邊欄的 Plugins 入口現同時列出 connectors 與 plugins，選 **Plugins** 見 **Browse plugins**（或 **Manage plugins**），選 **Connectors** 見 **Browse connectors**（原文另列 7 段未附）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-14）：桌面版文件字數由 226,189 增至 226,194，新增 3 段、移除 4 段（移除段落未載）。
  - **新增內容**：使用者自建第三方推論設定時的相關提醒；部署前建議檢查三種情境（內文未列出具體情境）；補完 Terminal、Browser、iOS Simulator 或側邊聊天視窗保留工作進度的條件（11-10 原文截斷處）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-12）：桌面版文件字數由 223,476 增至 226,189，新增 16 段、移除 5 段（移除的五段未載）。
  - **新增內容（原文列出的）**：Claude Console 組織不宜單獨部署 `forceLoginOrgUUID`（帶 Console 組織 ID）。
    - 以 Enterprise Admin Console 派送 Desktop 設定的管理員，需先把電腦更新到新版 Claude Desktop，`browserExternalPageTools`、`disableMobileSimulatorTools`、`disableBrowserExternalNavigation` 三個設定才生效。
    - 預覽不執行腳本，所以由腳本繪製的圖表與表格會是空的。
    - 另有「檢查電腦上仍在跑的腳本」一小節（內文未載）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-10）：桌面版文件字數由 223,150 增至 223,476，新增三段、移除三段（移除的三段未載）。
  - **新增內容**：SSH session 讀取遠端主機的 managed settings 檔；Linux／macOS 遠端在 Desktop 斷線時 worktree 內編輯可繼續；另一段列出 Terminal、Browser、iOS Simulator（原文截斷）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-09）：桌面版文件新增「在 SSH／WSL session 中預覽 HTML 檔案」一節（219,230→223,150 字）——匯出的檔案在使用者自己瀏覽器開啟會執行內含腳本；但 session 內直接預覽的檔案不執行腳本，腳本繪製的圖表／表格會顯示空白。同批新增組織層級「關閉 SSH／WSL 預覽腳本執行」開關，管理面細節見安全政策角度（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-07）：桌面版文件字數由 217,701 增至 219,230，但本頁段落數（1332）超過自動比對上限（1200），無法產生逐段差異，具體改動需自行開原文比對（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-05）：桌面版文件字數由 216,003 增至 217,701，但本頁段落數（1329）超過自動比對上限（1200），無法產生逐段差異，具體改動需自行開原文比對（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-04）：桌面版文件字數由 211,650 增至 216,003，但本頁段落數（1322）超過自動比對上限（1200），無法產生逐段差異，具體改動需自行開原文比對（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-03）：桌面版文件字數由 209,756 增至 211,650，但本頁段落數（1293）超過自動比對上限（1200），無法產生逐段差異，具體改動需自行開原文比對（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-11-02）：桌面版文件字數由 207,065 增至 209,756，但本頁段落數（1284）超過自動比對上限（1200），無法產生逐段差異，具體改動需自行開原文比對（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-30）：桌面版文件字數由 202,046 增至 203,154，但本頁段落數（1236）超過自動比對上限（1200），無法產生逐段差異，具體改動需自行開原文比對（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-26）：桌面版文件字數由 189,365 增至 201,162，但本頁段落數（1222）超過自動比對上限，無法產生逐段差異，具體改動需自行開原文比對（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-24）：桌面版文件新增約 251 段、移除約 149 段（168,290→189,391 字）；新增內容集中於 dev box 相關設定範例（`acme-dev create`、`devbox` id／name 等）（[原文](https://code.claude.com/docs/en/desktop.md)）。
  已查證（查證日 2026-11-08）：現行[桌面版文件](https://code.claude.com/docs/en/desktop.md)仍有「Local sessions on managed devices」一節（說明管理員可停用本機 session），Notification／PermissionRequest hook 範例也仍在，已移到遠端 session 權限提示段（在遠端機器的 `~/.claude/settings.json` 設定）；先前以為「被移除」其實是搬移。
- **官方文件更新**（2026-10-21）：桌面版文件新增 95 段、移除 52 段（160,296→162,725 字），新增 Auto mode availability 小節、session details panel 用量顯示方式、新增憑證來源設定步驟；移除內容未見列出（原文截斷）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-20）：桌面版文件新增 171 段、移除 65 段（148,190→160,296 字，近期最大單日異動），聚焦 session 資料夾管理與已儲存環境；移除段落多為舊版操作說明，新版對應寫法未見列出（原文截斷）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-17）：桌面版文件重寫「結束 App 後任務是否還在跑」規則，依平台分流——macOS／Linux 以 Claude 帳號登入時結束 App，重開 session 可接續正在跑的任務；Windows 版或接第三方 provider 時結束 App，進度無法接回，須保持 App 開著直到任務完成（文件字數 148,156→148,190）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-15）：桌面版文件新增 SSH／TLS 代理疑難排解章節，涵蓋 `HTTPS_PROXY`、`NODE_EXTRA_CA_CERTS` 等設定，延續 10-14 的 SSH 遠端工作流程擴充（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-14）：桌面版文件大幅擴充（99,435→122,477 字，新增 122 段、移除 6 段），集中於 SSH 遠端工作流程——連線遠端機器的需求、macOS／Linux 沿用既有 SSH 設定、Windows 遠端機器支援，以及 Desktop 離線時任務在背景持續執行、連回後處理期間送達的請求（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-11）：桌面版文件新增說明——本機 session 在**設定 > Claude Code**設 Worktree location；SSH session 則在連線設定 Worktree folder（遠端路徑，如 `~/worktrees`）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-09）：桌面版文件新增說明——Code 分頁的本機 session 現顯示獨立版本號；側邊欄「+ New session」或 macOS `Cmd+N`／Windows `Ctrl+N` 可開新 session，同時處理多項工作（文件字數 93,648→94,202）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-08）：桌面版文件新增 SSH session 連線管理說明，可從連結開啟 SSH session，分「已有連線」與「新連線」；另新增跨裝置控制 session 可見度的設定（新增 60 段、移除 13 段）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-06）：桌面版文件重新命名既有設定項，非新功能——Auto-fix／Auto-merge 補充說明文字、SSH 欄位由大寫改小寫，邏輯未變（文件字數 84,136→84,975）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-04）：桌面版文件改版——電腦使用（Computer use）開關從「設定 > 一般」搬到「設定 > 本機電腦 > 系統」；舊版「Continue in」單一選單拆成個別選項，可選「Cloud」把本機 session 接續到雲端，或選已安裝的編輯器／檔案管理器直接開啟該 session 資料夾（文件字數 83,588→83,682）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-10-01）：桌面版文件新增說明——終端機執行 `claude --desktop` 可直接開啟桌面版，不先啟動終端機 session；本機與雲端 session 皆載入 claude.ai 帳號已啟用的 skills；plugins 可依使用者帳號、特定專案或僅本機範圍設定（文件字數 82,443→83,575）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-09-30）：桌面版文件補充 `/resume` 流程——終端機關閉 session 後，桌面版 `/resume` 選取該 session 即可接續同一對話（非複本），`claude --resume` 在終端機仍找得到（文件字數 81,064→82,443）（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-09-25）：本機與 SSH session 現在自動載入帳號已啟用的 skills／plugins；桌面版 plugin 瀏覽器雲端 session 不可用，桌面裝的 plugin 不同步雲端（[原文](https://code.claude.com/docs/en/desktop.md)）。詳見 [[entities/claude-skills]]。
- **官方文件更新**（2026-09-19）：Claude Code 桌面版新增 Thinking／Verbose 兩種 Transcript 檢視模式——Thinking 讓推理過程展開、工具呼叫仍維持摺疊；Verbose 用於除錯，顯示更多細節（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-09-17）：終端機 session 載入 claude.ai 帳號 skills/plugins——本機讀個人 `~/.claude/skills/`，雲端改讀帳號設定，SSH 讀本機路徑（[原文](https://code.claude.com/docs/en/desktop.md)）。
  - 與同日 [[entities/cowork|Cowork／Chat 合併]] 同屬帳號統一方向；同批移除 1 段舊版說明。
- **官方文件更新**（2026-09-16）：桌面版新增雲端 session 接手本地工作、桌面推送分支、「Code in the web」組織開關等能力，為 09-14 已收錄功能的擴充，細節見 [[feature-radar]]（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-09-15）：桌面版新增 `/resume` 接續既有 CLI session；macOS 背景執行 computer use 時，Claude 只在已核准的 App 內作業，不再連帶隱藏其他視窗（行為變更）（[原文](https://code.claude.com/docs/en/desktop.md)）。
  - diff／終端機等面板可拉出成獨立視窗；同時移除 3 段舊版說明，含舊版 hide-windows 行為描述與 `--resume`／`--continue` 對照表列。
- **官方文件更新**（2026-09-14）：桌面版文件新增雲端 session 可同時掛載多個 repository（選擇雲端環境後點擊「+」新增），以及 `disableMobileSimulatorTools` 設定旗標，可封鎖 Claude 控制與擷取 iOS 模擬器裝置的工具（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-09-12）：桌面版文件將 Git 需求措辭從「僅 Windows 需要」改為「用獨立 worktree 執行的 session 才需要 Git」；session 定義同時拿掉「各自獨立的程式碼變更」字樣，僅保留獨立聊天紀錄與專案資料夾（[原文](https://code.claude.com/docs/en/desktop.md)）。
- **官方文件更新**（2026-08-29）：桌面版文件新增 3 段、移除 2 段——① 採用 adaptive reasoning 的模型上，`MAX_THINKING_TOKENS` 設為非預設值時的行為；② Claude 跨 session 傳訊時，該處顯示標註傳送方的卡片；③ **extended thinking 現為預設啟用**，用以提升複雜任務表現（既有功能的預設狀態澄清，非新指令／旗標）。

### hooks：事件、失效模式與能不能當防線

> 本節只彙整與導覽，細節留在原處：版本頁（`onFailure`、`PreModelSwitch`）、已知問題頁各組、本頁「開發者須知」。官方 hooks 文件 2026-10-11 查證，權限優先序 2026-11-01 查證。

**一、事件與近期新增**

| 事件／能力 | 狀態 | 去哪看 |
|---|---|---|
| `PreToolUse`／`PostToolUse` | 既有；觸發可靠性見下節 | 已知問題 #6305 |
| `Stop`／`SubagentStop` | 既有；v2.1.294 改善 `prompt` hook 行為 | 版本表 v2.1.294 |
| `PreCompact`／`PostCompact`／`SessionStart`／`SessionEnd` | 官方確認四個都有（#47023 已關閉，2026-08-17） | 已知問題 #47023 |
| `PreModelSwitch`／`PostModelSwitch` | v2.1.251 新增，可攔截、確認或標註模型切換 | 版本表 v2.1.251 |
| `PreSkillShellCommand` | v2.1.332 新增，可在技能執行 shell 指令前擋下 | 版本表 v2.1.332 |
| Claude Mods（原 Function Hooks） | v2.1.287 出貨，取代 function hooks | 已知問題 #91870、[[entities/claude-mods]] |
| 使用者中斷時觸發的 hook | 尚無，功能請求未獲回應 | 已知問題 #9516 |
| `UserPromptSubmit`（新增 `attachments` 欄位） | v2.1.348 新增，把提示詞夾帶的圖片與文件連同檔案路徑送進 hook | 版本表 v2.1.348 |

**二、失效模式**

| 失效模式 | 狀態 | 修於 |
|---|---|---|
| Pre／PostToolUse 未觸發（#6305） | 🔴 open；官方協作者稱改 Settings JSON 後須 `/hooks` 確認或開新 session | 未修 |
| Stop hooks 被忽略（2026-04-24 回報） | 🔴 | 未修 |
| 改 hooks／MCP／plugin 設定要重啟 session（#24057） | 🔴 | 未修 |
| 中斷時無 hook 可用（#9516） | 🔴 | 未修 |
| 無法為不同情境隔離 hook 與設定（#7075 profile） | 🔴 | 未修 |
| `prompt`／`agent` hook 以自然語言寫「封鎖 X」實際擋不住 | ✅ | v2.1.294 |
| hook 起不來、逾時或退出碼異常時動作被放行 | ✅ 可選擇改為阻擋 | v2.1.295 起 `onFailure: "block"`（預設 `continue`） |
| PowerShell hook 指令以型別轉換、`param`、`using` 或屬性開頭時，exit 2 擋不住 | ✅ | v2.1.316 |

**三、能不能當安全控制**

- **官方立場**（2026-10-11 查證）：`if` 過濾器是盡力比對（best-effort），要硬性允許或拒絕請用權限系統而不是 hook。官方文件沒有「不要只依賴 hook 做安全防護」這句，MIXED Reality News 的轉述不準（見「開發者須知」該條）。
- **社群實測**：上表三個 🔴（#6305 未觸發、Stop hooks 被忽略、#24057 改設定要重啟）是 hook 靜默不作用的路徑；#9516、#7075 是功能請求（沒有中斷 hook、不能分情境隔離）。v2.1.294 修的那條是「寫了封鎖卻沒擋住」。
- **結論：hook 一觸發就是硬擋，但不保證會觸發。** 要保證一定擋，用沙箱（官方指定的安全邊界）；deny 規則比對的是指令文字，換個寫法就可能漏掉，見 [[topics/ai-agent-safety]]「deny-list 也不是」。hook 與 deny 規則都當第二層。
  - 擋得硬：官方 [permissions 文件](https://code.claude.com/docs/en/permissions)寫明 `PreToolUse` hook 擋下的呼叫不會被任何 allow 規則放行，exit 2 在權限規則之前就攔下（查證 2026-11-01）。
  - 不一定觸發：`if` 比對是盡力而為，也有沒觸發（#6305）、設定沒生效（#24057）的回報；`onFailure: "block"` 只補 hook 自己壞掉那一種缺口。
  - 反過來不成立：hook 回 allow 蓋不過 deny 規則。例外：沒有 managed settings、也不是 Team／Enterprise 登入時，mod 的 `tool.check` 可放行 hook 擋下的呼叫（見 [[entities/claude-mods]]）。

### Subagent 型別差異對照

**平行分派選哪種**：什麼都不設，Claude 從主對話派出的 subagent 就在背景跑，同時最多 20 個（`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` 可調）；要共用主對話的 context 與 prompt cache（較便宜）用 fork，要乾淨的隔離 context 用非 fork；要在分割窗格各自協作、互派任務才用 teammate（只能前景）。（[官方 sub-agents 文件](https://code.claude.com/docs/en/sub-agents)，查證 2026-11-01）

派 subagent 前先看四條獨立軸線，可疊加（例：一個 background 的 fork）。來源：官方 `code.claude.com/docs/en/sub-agents`，2026-08-22 查證；欄位表 2026-10-22 補欄。

**軸線 1：內建 / 自訂 / plugin**

| 型別 | CLAUDE.md／git status | 模型 | 自動註冊 |
|---|---|---|---|
| Explore | 跳過（保持研究輕快省成本） | 繼承主對話，Claude API 上限為 Opus | ✅ |
| Plan | 跳過 | 繼承主對話 | ✅ |
| general-purpose | 讀取 | 繼承主對話 | ❌ 需顯式指定 |
| 其他內建 | 讀取 | 依定義 | ✅ |
| 自訂（`.claude/agents/`） | 讀取 | 依 frontmatter | 依設定 |
| plugin agent | 讀取 | 依 frontmatter | 依設定 |

- 自訂 agent 支援的 frontmatter 全集（19 欄，2026-10-22 核對）：`name`, `description`, `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `autoCompactWindow`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `omitClaudeMd`, `effort`, `isolation`, `color`, `initialPrompt`, `experimental`
- 自訂 agent 可定義於 `.claude/agents/`、`~/.claude/agents/`、`--agents` CLI 旗標或 managed settings
- 2026-08-22 版缺的三個欄位（查證 2026-10-22，[官方 sub-agents 文件](https://code.claude.com/docs/en/sub-agents)）：

| 欄位 | 作用 | 版本門檻 |
|---|---|---|
| `autoCompactWindow` | 把該 subagent 的 auto-compact 視窗降到 100000–1000000 token；寫純整數 | v2.1.296+ |
| `omitClaudeMd` | `true` 時不載入 user／project／local CLAUDE.md（managed policy 仍載入） | v2.1.271+ |
| `experimental` | 實驗選項 map；目前 `cacheTtl` 設 `5m` 或 `1h` 選 prompt cache 壽命 | v2.1.248+ |

- **plugin agent 基於安全理由不支援 `hooks`／`mcpServers`／`permissionMode`**，其餘欄位支援；識別碼帶 scope（如 `my-plugin:review:security`）

**軸線 2：fork / 非 fork**

| 面向 | fork | 非 fork |
|---|---|---|
| Context 起點 | 繼承完整對話歷史、system prompt、工具、模型 | 全新隔離 context：僅 system prompt、任務訊息、CLAUDE.md／git status（Explore/Plan 除外）、預載 skills、sibling roster |
| 深度上限時 `Agent` 工具 | 保留在工具清單，但呼叫回傳錯誤，且不能再派 fork | 移除（僅 fork 保留） |
| 成本 | 首次請求複用 parent 的 prompt cache，較派新 subagent 便宜 | 全新 cache |
| 對主對話可見性 | 自身工具呼叫不進主對話，只有最終結果回傳 | 同左 |

**軸線 3：background / foreground**

兩者共同的第一層過濾會先移除：深度上限時的 `Agent`、`AskUserQuestion`、`EndConversation`、`EnterPlanMode`、`ExitPlanMode`（除非 `permissionMode: plan`）、`ScheduleWakeup`、`TaskOutput`、`WaitForMcpServers`、`Workflow`。

| 面向 | background | foreground |
|---|---|---|
| 內建工具 | 僅保留白名單（見下）| 全保留 |
| MCP 工具 | 全保留 | 全保留 |
| 權限提示 | 主 session 浮出、指名是哪個 subagent，結果以完成通知回來 | 即時 passthrough 給你 |

- background 白名單：`Read`, `Grep`, `Glob`, `Bash`, `PowerShell`, `Edit`, `Write`, `NotebookEdit`, `WebFetch`, `WebSearch`, `TodoWrite`, `Skill`, `ToolSearch`, `EnterWorktree`, `ExitWorktree`, `Monitor`, `TaskStop`, `SendMessage`, `Artifact`
- 前景還是背景，依序看第一個成立的：
  1. teammate 派出的 → 前景（teammate 設 `background: true` 會被拒）
  2. 設了 `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` → 前景
  3. fork 模式開著 → 背景
  4. fork 關、沒寫 `background: true` → 背景；但主對話需要結果才能繼續時是前景
  5. fork 關、寫了 `background: true` → 背景

**軸線 4：teammate / 非 teammate**

| 面向 | teammate | 非 teammate |
|---|---|---|
| 觸發條件 | interactive session 開 agent teams，主對話派出且帶 `name`（非 fork／`isolation`）| 其餘情況 |
| 額外工具 | `TaskCreate`, `TaskGet`, `TaskList`, `TaskUpdate`, `CronCreate`, `CronDelete`, `CronList` | 無 |
| background | 不可（foreground-only） | 依軸線 3 規則 |
| context 隔離 | out-of-process teammate（split pane）各自獨立 context window | — |

#### 角色檔設計陷阱

> 只收官方 sub-agents 文件（查證 2026-10-22）寫得出的事實。

- **必填只有 `name` 與 `description`**；欄位名須與表格完全相符（`maxTurns`、`disallowedTools` 為駝峰），不認得的欄位靜默忽略、不報錯。
- **抓拼錯欄位**：v2.1.296+ 用 `claude --debug`，在 `~/.claude/debug/<session-id>.txt` 搜 `does not recognize or apply`，最多列出 5 個欄位並提示可能的正確名稱。
- **整檔被靜默略過的情形**：沒有 `name`（當成文件）、開頭 `---` 不在第一行、`name` 以 `-` 開頭或含 `:` 或超過 256 字元、有 `name` 無 `description`、YAML 解析失敗。
- **`tools` 省略＝繼承全部可用工具**；`tools` 與 `disallowedTools` 並用時先套 `disallowedTools`，兩邊都列的工具被移除。`tools` 內沒有任何項目能解析時通常拒絕啟動並指名錯誤項目。
- **`memory` 欄會自動開啟 Read、Write、Edit**，讓 subagent 管理自己的記憶檔（文件原文）；做唯讀角色時留意此欄。`autoMemoryEnabled` 關閉時 `memory` 欄無效。
- **觸發寫法**：description 寫「use proactively」之類字句鼓勵主動委派；官方範例用生命週期時點（「Use immediately after writing or modifying code」）。所有 subagent description 合計逾 15,000 token 會有啟動警告，仍全數載入。
- **自訂 subagent 的 system prompt 整個取代預設 Claude Code system prompt**；CLAUDE.md 與專案記憶仍照常載入，除非設 `omitClaudeMd`。
- 社群說法「用 general-purpose 代理再要它讀角色檔，`tools` 白名單不生效」：官方原文未直接記載；general-purpose 的工具是「所有可用於 subagent 的工具」，不列為已證實。

> 相關：社群 subagent 使用模式見 [[topics/community-tech-patterns]]；本表列的機制對得上學術哪些缺口（已補／未補／倒退）見 [[topics/community-tech-patterns]]「學術對照」節的缺口追蹤層；官方 vs 社群缺口對照見 [[topics/official-community-gap]]；官方建議的使用做法見 [[topics/coding-workflow-guide]]

> 本表依官方文件 2026-08-22 查證、2026-10-22 補欄、2026-11-01 補平行分派一句；逾 90 天未回訪時在此標明。

## 開發者須知

- **Claude Changelog 彙整上週（12-14～12-18）零散更新（2026-12-20 公告）**：全螢幕模式新增鍵盤操作——在空白提示框按 `Shift+Left` 進入可選取文字、開啟連結的游標模式；VS Code 擴充功能可叫回較舊的訊息；管理員可透過自家 LLM gateway 設定公司層級登入（[Changelog](https://claude.com/changelog/also-shipped-december-14-2026)）。
- **⚠️ `/advisor` 自 2027-01-05 起預設關閉**（[Changelog](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)，2026-12-22）：CLI／Desktop／VS Code 透過 Anthropic 自家 API 使用時同步切換，設 `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` 可續用（見 [[topics/claude-code-experimental]]）。
- **Console API key 只能查看與測試 telemetry destination（[Changelog](https://claude.com/changelog/api-keys-view-telemetry-destinations)，2026-12-22）**：新增、修改或刪除改走 Console、`ant` CLI 管理員登入或服務帳戶管理 token；用 API key 自動化管理的團隊這條路被收緊。
- **Projects 進入 beta 跨 project 互傳訊息（[Changelog](https://claude.com/changelog/projects-can-message-each-other)，2026-12-22）**：Pro／Max／Ultra 方案，同時維運多個下方「Claude Code Projects」的人現可讓一個 project 呼叫另一個，第一次被呼叫時跳出授權提示（「僅此次」或「永遠允許」），可在 project 設定關閉。
- **The self-hosted Agent Proxy for Claude Code 進入 beta**（2026-12-18 Claude Changelog）：跑在自架 runner 與你呼叫的內部服務之間的 Linux 程式，核可請求並代為注入憑證，session 不需取得真實憑證；見[官方公告](https://claude.com/changelog/proxy-for-self-hosted-claude-code)。
  - 文件索引同日新增 8 頁：憑證設定、送往 Anthropic 的資料範圍、正式部署、request hooks／redaction 等。
- **官方文件更新**（2026-12-06）：Help Center release notes 新增「為組織控管行動版 app 存取權」（12-02）與「用 Terraform 管理 Claude Platform」（12-03）兩頁管理功能說明（僅標題可用，操作細節未載）。
- **官方文件更新**（2026-11-11）：文件索引（[llms.txt](https://code.claude.com/docs/llms.txt)）移除 25 頁每週頁面，起點為 Week 13（2026-03-23～27），其餘頁名日報未列全。本站引用的 whats-new 週報連結（如 W33、W34）是否仍可開啟未驗證。
- **官方文件更新**（2026-10-16）：文件索引新增 6 頁 Code Review 細項文件（用量費用、自訂設定、本機 `/code-review`、PR 讀取與請求審查、設定教學、疑難排解），呼應 Code Review 功能同日轉為正式發布（GA），詳見 [[feature-radar]]（[索引](https://code.claude.com/docs/llms.txt)）。
- **Claude Code Projects 進入 Beta**（[官方文件](https://code.claude.com/docs/en/claude-projects.md)，查證 2026-10-03）：Pro、Max 公開 beta、逐步開放，先從用過雲端 session 且在 claude.ai chat／Cowork 沒有既有 projects 的帳號開始，Team／Enterprise 2026-11-30 起也可試用新版 Projects（Help Center）。
- Projects 運作：一個專案是一段持續對話，Claude 當協調者、每個任務開一條 thread（多為雲端 session，必要時可經 Remote Control 改派到自己的電腦）；用量計入與其他 Claude Code session 相同的方案額度且耗得更快，每天最多 200 個新 thread。
- 六家科技媒體 2026-09-17 同日報導；09-30 r/ClaudeCode 貼文稱已對「擁有既有 projects 的 Max 用戶」開放，與官方文件的開放順序（先從沒有既有 projects 的帳號）不一致，以官方為準、單一貼文未獨立證實。
- 與 [[topics/anthropic-agent-stack]] 積木的關係官方文件未專文論述。
- **官方文件更新**（2026-09-17）：「Use Claude Code with your Pro or Max plan」頁內容變動（23117→23163 字），移除「Choose a Claude plan」段；與同日方案與定價文件大改版（見 [[entities/claude-code#現況]]市場與競爭、[[entities/pricing]]）同批發生，具體異動內容未完整取得。
- **官方文件更新**（2026-09-16）：llms.txt 新增 Agent SDK「[Configure your agent](https://code.claude.com/docs/en/agent-sdk/configuration.md)」頁——依官方索引描述，說明如何組合 options 物件、設定 model、環境與上限，並指向各功能選項頁（查證 2026-10-03）；SDK 全貌見 [[topics/anthropic-agent-stack]]。
- **[[entities/cowork|Cowork]] 與網頁／App 共用記憶**（Help Center release notes，2026-08-25）：記住的項目集中列在設定 > Memory 的 Topics，可個別編輯或刪除；健康、信仰等敏感主題預設不納入，須手動開啟「Include sensitive topics in memory」才會記錄。
  - 原文於「記憶預設對部分方案開啟」處截斷，適用範圍未完整取得；八家媒體同步報導（TechCrunch、Silicon ANGLE、CNET、Engadget、SD Times、The Register、Techzine、ZDNET）。
- **Skill／外掛安全掃描（beta）**（Help Center release notes，2026-08-06 標註日期）：Enterprise 方案的第三方 Skill 或外掛在上傳、編輯時自動檢查是否含惡意內容，屬背景自動掃描，無使用者端可執行操作。
- **Inference Hooks**（Claude API Release Notes，2026-08-05）：進入 Enterprise 組織 beta，可將 claude.ai、Cowork、Claude Code 的受管治 prompt 導向企業自身安全伺服器。2026-12-02 起新增 File checks（beta），可拒絕受管治檔案上傳（判斷依據未載）。
- **雲端 session 底層架構**（Hacker News，58 分，2026-09-08）：技術部落格指出 Claude Code 雲端 session 各自跑在獨立 Firecracker microVM，開機直接進入 Rust 撰寫的自訂 init（`process_api` 為 PID 1，非 systemd）（[原文](https://rohanadwankar.github.io/posts/platforms.html)）。
- **Claude Desktop 跑在第三方雲端的管理員新增依 Cowork project tag 看用量（beta，2026-12-10 Official Docs）**：[Release Notes](https://support.claude.com/en/articles/12138966-release-notes) 載明管理員可依 project tag（如客戶名稱）分拆查看用量。
  - 同批確認 `lockedEffortLevel` 管理員鎖定組織 effort level 已於 [[entities/claude-code-releases#最新版本|v2.1.340]] 收錄。
- **Claude Misuse Beta（企業安全主控台新功能，2026-11-25 TechRepublic 報導）**：讓企業安全團隊檢視哪些使用行為被標記為濫用；標記準則、開放範圍與查證狀態見 [[topics/ai-agent-safety-cyber#2026-11]]。
- **Help Center 新增「Preserved thinking」等三段（2026-11-10，Official Docs）**：標題稱 Messages API 調整處理 thinking blocks 的方式以防範蒸餾（僅標題）；另兩段為 Claude 如何標記 AI 生成內容、訓練資料更新程度。多輪帶 thinking blocks 的 API 使用者須開[原文](https://support.claude.com/en/articles/12138966-release-notes)確認行為。
- **Security Center 正式發布（GA，查證日 2026-12-09，官方 changelog）**：Enterprise Owner 可檢視 chat／Cowork／Claude Code 安全設定；11-05 僅標題列出，今日確認為獨立功能，與既有 Inference Hooks 關係未載。
- **桌面版官方文件新增關閉本機 session、改走指定 SSH host 的組織設定（2026-10-12 查證，Official Docs）**：新增 `disableDesktopLocalSessions` 與 `sshHost`／`sshHostAllowlist`，供組織關閉本機 session、集中走指定 SSH host；雲端 session 不受影響。見[官方文件](https://code.claude.com/docs/en/desktop.md)。
- **hook `onFailure: "block"` 與官方安全建議有落差（2026-10-09，MIXED Reality News）**：媒體轉述的「不要只依賴 hook 做安全防護」不見於官方 hooks 文件（2026-10-11 查證）；官方原意見「hooks：事件、失效模式與能不能當防線」。
- **HIPAA 合規部署路徑擴大（2026-10-05，Official Docs；12-15 補充）**：桌面版文件新增「Desktop」「雲端 session」兩個組織管理開關，HIPAA 組織「Desktop」預設關閉須 Owner 開啟，12-15 起 Cloud sessions、Remote Control 亦同；文件索引同步新增 [local mode HIPAA 設定指南](https://code.claude.com/docs/en/hipaa-setup.md)。
- **官方文件索引異動（2026-12-15，llms.txt）**：[文件索引](https://code.claude.com/docs/llms.txt)移除「Communications kit」頁，移除原因未載。
- **桌面版官方文件：Auto Mode 模型門檻與 Extended Thinking 預設開啟（2026-09-02 查證，Official Docs）**：官方 Claude Code 桌面版文件新增／異動段落載明，Auto mode 現開放給所有 Anthropic API 使用者，但需 **Claude Opus 4.6 以上或 Sonnet 4.6 以上**版本方可使用；文件同時說明 adaptive reasoning 模式下 `MAX_THINKING_TOKENS` 的行為，並明確標註 **Extended thinking 現為預設開啟**。屬既有功能的門檻／預設行為澄清（文件未附具體生效版本號或日期），非新指令旗標；見 [官方文件](https://code.claude.com/docs/en/desktop.md)。
- **任務之間執行 `/clear` 提升 token 效益（2026-08-14 官方部落格，HN 268 分，今日互動最高）**：Anthropic 官方部落格談如何讓每個 token 發揮最大價值，具體建議包含在不相關任務之間執行 `/clear`——可避免先前無關的 context 被送回模型、佔用預算與拉低訊噪比；屬使用建議而非新功能或新指令。
- **Extended Thinking 輸出為加密摘要，非原始推理（2026-06-22）**：session log 中的 thinking blocks 文字是推理的摘要版本，真實推理過程被 Anthropic 加密後存在 600 字元 signature 中，用戶端無法解密。需做審計追蹤或對推理過程有完整性要求的工程師，應避免以 thinking blocks 內容作為事實依據（見已知問題）
- **CLI 權限客製化避免手動確認（2026-06-22）**：長工作流中可透過 `settings.json` 的 `allowedTools` 與 Permission Rules 設定白名單，減少 Claude Code 在 agentic 模式下不斷彈出手動確認。`Tool(param:value)` 語法（v2.1.178）支援比對工具輸入參數，搭配 `--dangerously-skip-permissions` 旗標可完全自動化非互動批次流程（見 [教學](https://dev.to/kapoormanish/stop-clicking-approve-how-to-customize-claude-code-cli-permissions-pnh)）
- **四種儲存格式各有用途（2026-06-22 整理）**：Claude Code 儲存層包含 CLAUDE.md（專案指令）、session storage（當次對話上下文）、project state（持久狀態）、Memories（跨 session 記憶）；建議將專案持久狀態存於 repo，確保重開 session 後一致性（見 [說明](https://dev.to/arthurpro/anthropics-storage-layer-quartet-and-what-each-format-is-actually-for-4nd7)）
