---
page: "entities/claude-code-releases"
kind: "entity"
type: "product"
status: "active"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-27"
last_news_update: "2026-12-24"
status_main: "active"
days_since_news: 7
parent: "entities/claude-code"
children: "[]"
page_role: "child"
days_since_news_subtree: 7
inbound_links: 36
attribution_count: 73
attribution_last: "2026-12-24"
top_source: "github"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Code 版本與發布通道：現在到哪一版、該跟哪條

現在到哪一版、我在 stable 還是 latest、哪一版加了什麼。

**類型：** product
**狀態：** active
**領域：** 🛠️ 工具/功能
**上層：** [[entities/claude-code]]
**首次出現：** 2025（正式推出）
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-24
%% 2026-11-01 第 21 波自 [[entities/claude-code]] 拆出：發布通道、版本表、歷史記錄原文照搬；發布超過 90 天的 82 列與 2026-08 歷史 24 列移到 [[entities/claude-code-archive]]；母頁現況的逐版副本刪除，只在那裡的 v2.1.289、v2.1.269 補成表列 %%

> **最新動態**（2026-12-24）
> v2.1.358：Windows 版 auto mode 改進 Git Bash `rm` 判斷，刪除目標未明寫出的指令（如 `cd out && rm -rf *`）不再跳出詢問卡住流程。

---

## 現在該跟哪條

- **stable＝2.1.352、latest＝2.1.358**（npm dist-tags，查證 2027-01-02），差 6 個版號；**stable 連兩輪沒有前進**（仍是 12-17 那版，12-26 與 01-02 兩次查證同值），latest 也停在 2.1.358 未動。
- latest 多出的 2.1.353–358 已逐版對過官方 changelog（2026-12-27）：**2.1.353、2.1.354 有會改到行為的項目**，見下方；2.1.355–357 只寫 bug 修復與穩定性改進。
- **⚠️ 從 2.1.332 以前升上來不是無痛的**：2.1.333～352 之間新增了四項會打到一般使用者的破壞性變更（已在現行 stable 裡，升上來一次吃下）
  - **`CLAUDE_CONFIG_DIR` 有設時 `~/.claude` 指令檔不再載入**（2.1.347）：要保留就在該目錄的 `CLAUDE.md` 加一行 `@~/.claude/CLAUDE.md`，否則你的全域指令會靜默消失
  - **`Bash(rm *)`／`Bash(sed *)` 這類允許規則不再涵蓋經 `xargs` 執行的同一指令**（2.1.347）：改問或在 `claude -p` 直接拒絕，無人值守腳本會卡住
  - **TLS 改拒絕未標記為憑證頒發機構、或限定他用的根／中繼憑證**（2.1.347）：自簽內網憑證要重簽
  - **自動記憶的 `MEMORY.md` 不再以「必須逐字遵守的指令」呈現給 Claude**（2.1.348）：嚴格規則要搬回 `CLAUDE.md`
- **仍在 stable 裡的舊項**（前幾輪已核過，升上來一併吃下）：
  - 危險 `rm` 兩道修正（2.1.287／288）、bypass 改直接拒絕（2.1.309）、寫入邊界設定（2.1.314）
  - auto mode 在 LLM gateway 下不再退回舊分類（2.1.319）、Fable 5.2 成為預設 Fable（2.1.321）、預設關閉的實驗性 Code Mode（2.1.323）
  - 還停在 2.1.318 之前的人，升之前逐列看 [[feature-radar#⚠️ 升級前要知道的預設值與破壞性變更]]
- **用 self-hosted runner 的另有一串**：
  - 2.1.340 改依 `managed-settings.json` 走自己的雲端帳單
  - 2.1.347–352 另改了 `--nested-model-access`、無 workspace trust 下的 git 讀取條件、`EnterWorktree` 拒絕 submodule 與非起始 repo
  - 告警日誌字樣也換了：`may be severed`／`NOT reaching the child` 已移除，改找 `WARNING` 行
  - 升級前先更新告警規則與 `git` wrapper 允許的子指令
- **⚠️ 跟 latest 升過 2.1.354 會改到的行為**（[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)，2026-12-27 查）：
  - 預設 Opus／Sonnet 改為 5.6（多數方案與供應商）；帳號存過的 5.5 選擇會搬到 5.6，settings 裡寫的模型 ID 不動；要回去用 `/model claude-opus-5-5`
  - 5.6 的 effort 從 medium 起跳，為 5.5 存的推理強度與 auto-compact 窗口不沿用：用 `/effort`、`/autocompact` 重設
  - 預設 Opus 改成需要資料留存的版本（已確認零資料留存的組織除外）；要留在 5.5 設 `ANTHROPIC_DEFAULT_OPUS_MODEL`
  - Vertex、多數 Bedrock 區域改指 5.6，沒配額時請求失敗或卡住：設 `ANTHROPIC_DEFAULT_OPUS_MODEL` 與 `ANTHROPIC_DEFAULT_SONNET_MODEL`
  - Foundry 預設改 Sonnet 5.6：先部署 `claude-sonnet-5-6`，或把 `ANTHROPIC_DEFAULT_SONNET_MODEL` 指到已部署的模型
  - Bedrock 上移到 Sonnet 5.6 的終端機／VS Code session，沒設權限模式者改從 auto 起跑；不要就把 `disableAutoMode` 設 `"disable"`
  - `CLAUDE_CODE_EXTRA_BODY` 把 thinking 設為 `disabled` 或 `between_tools` 時 Sonnet 5.6 會報錯：拿掉設定，或釘在 Sonnet 5.5（收 `between_tools`）
  - `mcp_tool` hook 在伺服器重啟或斷線時改為重試，可能執行兩次；要改回擋下就設 `"onFailure": "block"`
  - 管理端：npm 來源外掛需 npm 7 以上；`forceLoginOrgUUID` 搭 `forceRemoteSettingsRefresh` 時，別組織的登入可能無法啟動，需登出再登入
  - self-hosted runner 預設 Opus／Sonnet 也換了，沒權限或配額會失敗、卡住或切模型；另需顧到點名 `claude-opus-5-6` 的 session
- **⚠️ 升過 2.1.353 會改到的行為**（[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)，2026-12-27 查）：
  - 用 `ANTHROPIC_AUTH_TOKEN` 加自訂 `ANTHROPIC_BASE_URL` 時不再帶 `x-api-key`；proxy 回 401 就設 `ANTHROPIC_API_KEY`、`apiKeyHelper` 或自訂 header
  - `mcp_tool` hook 在伺服器連線或 session 遺失時，部分情況改為擋下該動作；要放行設 `"onFailure": "continue"`
  - self-hosted runner（破壞性）：無 workspace trust 下，split index 的 git 讀取失敗（`git update-index --no-split-index` 可解），且拒絕搜尋 submodule
  - 雲端 session 連到只支援 DSA 或原版 Diffie-Hellman 的伺服器，2027-01-04 起可能中斷，期限前更新伺服器
- **2.1.353 其他**：MCP 伺服器技能轉正式發布、`claude -p --output-format json` 新增 `earlier_results`、`ctrl+x d` 拒絕被擋的站台或指令。
- **本輪新進 stable 的**（2.1.333～352）：
  - 2.1.333 起 `/code-review` 可讀 repo 內的 `REVIEW.md`。
  - 2.1.335 新增 `claude mcp add --web`（終端機新增遠端 MCP 連接器，僅付費方案）。
  - 2.1.336 把 Enterprise Admin Console 管理的組織設定擴及組織端 hooks 與一個 status line。
  - 2.1.337 為 Mods 開發介面小幅更新（面板捲動、按鍵組合、Progress 動畫、Markdown 路徑可點擊），非破壞性變更。
  - 2.1.339 把 Haiku 5.5 加入 Bedrock／Vertex／Foundry 的 `/model` 選單；新增跨帳號／組織接續對話前的終端機確認提示，非破壞性變更。
  - 2.1.341 新增 `customHeadersHelper`（gateway 用指令為模型請求加自訂 HTTP header，供短期權杖使用）；修復 auto mode 下 session 啟動的一個問題，非破壞性變更。
  - 2.1.345 新增可在 `/workflows` 按 `p` 恢復失敗或已停止的工作流程（已完成的 agent 不重跑）；全螢幕模式新增 Shift-click 選取文字，非破壞性變更。
  - 2.1.346 新增 macOS 設定 `sandbox.allowNewRepositories`，開啟後沙盒化指令可在專案裡 clone 或新建 git repository；同版為 `claude plugin uninstall` 加了一則警告提示，非破壞性變更。
  - 2.1.347 新增 `/eval-builder`（beta，限付費方案），可直接用過去的 PR 測試 `/code-review` 規則調整有沒有用；同版新增一則允許特定動作的提示（原文截斷），非破壞性變更。
  - 2.1.348 新增 `UserPromptSubmit` hook 的 `attachments` 欄位，把提示詞夾帶的圖片與文件連同檔案路徑送進 hook；同版新增數個快捷鍵（原文截斷），非破壞性變更。
- **已經進 stable 的**：agent teams 可與 Code Mode 同開（2.1.326）、auto mode 跨平台擴及 Opus 4.6／Sonnet 4.6（2.1.328）。
  - Code Mode 擴及 Bedrock／Google Cloud Agent Platform／Foundry／Claude Platform on AWS 終端機 session（2.1.331）、MCP 伺服器技能 beta 與 `PreSkillShellCommand` hook（2.1.332）。
- **升版會改到既有行為的**：破壞性變更與預設值改變見 [[feature-radar#⚠️ 升級前要知道的預設值與破壞性變更]]。

## 發布通道（stable／latest）

官方安裝文件（[setup](https://code.claude.com/docs/en/setup)，2026-10-04 查證）：Claude Code 有 latest 與 stable 兩條通道，stable 約晚一週；現在該跟哪條見上方。

- **誰會落在 stable**：自己把 `autoUpdatesChannel` 設成 `"stable"`；用 Homebrew 的 `claude-code` cask（`claude-code@latest` 才是 latest）；照官方文件用 apt、dnf、apk 安裝。原生安裝的 `autoUpdatesChannel` 預設是 latest。
- **套件管理器安裝不會自己更新**：Homebrew、apt、dnf、apk 都要手動升級，落在 stable 又沒升級的人版本會比預期更舊。
- **升版前先查**：`claude --version` 看現在跑哪一版，設定檔裡的 `autoUpdatesChannel` 看跟哪條通道。
- **`minimumVersion` 的限制**：只讓自動更新不裝比它舊的版本；官方文件沒說它會把 stable 拉高，不能拿來補 stable 的落差。

## 最新版本

> 本表只收本站報導過的版本。**v2.1.242–244 與 v2.1.253–257 未見報導，不代表未發布。** 發布超過 90 天的版本見 [[entities/claude-code-archive]]；破壞性變更與預設值改變見 [[feature-radar#⚠️ 升級前要知道的預設值與破壞性變更]]。

> 版本表沒有 2.1.313：官方 CLI changelog 在 2.1.312 之後是 2.1.314（2026-11-01 查）；「2.1.312／2.1.313」是 Cursor 市集遭竄改的 VS Code 延伸套件版號，事件見 [[topics/ai-agent-safety-product-vulns#2026-10]]。

| 版本 | 發布日 | 重點 |
|------|------|------|
| **v2.1.358** | 2026-12-24 | Windows 版 auto mode 改進 Git Bash `rm` 指令判斷：刪除目標未明寫出的指令（如 `cd out && rm -rf *`）不再跳出詢問（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.358)）|
| **v2.1.357** | 2026-12-23 | Bug fixes and reliability improvements；官方 release notes 未附具體細節（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.357)）|
| **v2.1.356** | 2026-12-22 | Bug fixes and reliability improvements；官方 release notes 未附具體細節（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.356)）|
| **anthropic-sdk-python v2.25.0** | 2026-12-22 | 共 16 項：stop_details 新增 `schema_enforcement_failed`；新增 Resumable Messages beta（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.25.0)）|
| **anthropic-sdk-typescript vertex-sdk-v1.2.3** | 2026-12-22 | 共 3 項：避免 raw request URL 重複版本號（vertex／internal）；文件範例改用 Claude Sonnet 5.6（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v1.2.3)）|
| **v2.1.355** | 2026-12-22 | Bug fixes and reliability improvements；官方 release notes 未附具體細節（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.355)）|
| **anthropic-sdk-typescript sdk-v1.24.0** | 2026-12-21 | 共 9 項：新增模型常數與 `schema_enforcement_failed` stop reason；⚠️ 棄用項見 [[feature-radar]]（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.24.0)）|
| **anthropic-sdk-python v2.24.0** | 2026-12-21 | 共 10 項，同步 TypeScript SDK（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.24.0)）|
| **v2.1.354** | 2026-12-21 | ⚠️ 預設 Opus／Sonnet 改 5.6；新增連接器收送本機檔案、`sandbox.filesystem.ask`、Shift+↑↓ 調 effort；升級注意見上方「現在該跟哪條」（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)）|
| **v2.1.353** | 2026-12-18 | 共 137 項：Skills from MCP servers 轉正式發布、`-p --output-format json` 新增 `earlier_results`（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.353)）|
| **anthropic-sdk-typescript sdk-v1.23.0** | 2026-12-18 | 共 24 項：用量費用報表新增 Claude Science 篩選；connector 檔案上傳／下載次數納入分析；MCP 工具結果支援圖片（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.23.0)）|
| **anthropic-sdk-python v2.23.0** | 2026-12-18 | 共 29 項，同步 TypeScript SDK（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.23.0)）|
| **v2.1.352** | 2026-12-17 | 共 112 項：新增 `/code-review --stack`、MCP 單參數 deny/ask 規則、`pluginRedirects`；修復多項既有問題（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.352)，細節見下）|
| **v2.1.351** | 2026-12-16 | Bug fixes and reliability improvements；官方 release notes 未附具體細節（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.351)）|
| **anthropic-sdk-python v2.22.0** | 2026-12-16 | Features：Bedrock 新增 IAM／root caller types；plugin analytics 新增 plugin ID；telemetry destinations 擴大（原文截斷）（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.22.0)）|
| **v2.1.348** | 2026-12-15 | `UserPromptSubmit` hook 的輸入新增 `attachments` 欄位，把提示詞夾帶的圖片與文件連同檔案路徑送進 hook；同版新增數個快捷鍵（原文截斷，細節未附）（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.348)）|
| **v2.1.347** | 2026-12-14 | 新增 `/eval-builder`（beta，限付費方案），可直接用過去的 PR 測試 `/code-review` 規則調整有沒有用；同版新增一則允許特定動作的提示（原文截斷）（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.347)）|
| **anthropic-sdk-typescript vertex-sdk-v1.2.1** | 2026-12-14 | Bug fix：避免 Google 憑證載入失敗時產生未處理的 rejection，改以 `APIConnectionError` 回報至第一個請求（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v1.2.1)）|
| **anthropic-sdk-python v2.21.0** | 2026-12-14 | Features：⚠️ 刪除回應新增 `skill_id`／`message_batch_id` 並棄用 `id`；Project tag keys 新增 `allow_on_chats_and_sessions`（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.21.0)）|
| **v2.1.346** | 2026-12-11 | 新增 macOS 設定 `sandbox.allowNewRepositories`，沙盒化指令可 clone／新建 git repo；`claude plugin uninstall` 新增警告提示（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.346)）|
| **v2.1.345** | 2026-12-10 | 新增可在 `/workflows` 按 `p` 恢復失敗或已停止的工作流程，已完成的 agent 不重跑；全螢幕模式新增 Shift-click 選取文字（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.345)）|
| **anthropic-sdk-typescript sdk-v1.20.0** | 2026-12-10 | Features：使用量與費用報表新增依 claude.ai Project 篩選與分組；beta 版遙測目的地新增 `delivery_health.traces`；新增 Project 標籤篩選（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.20.0)）|
| **anthropic-sdk-python v2.20.0** | 2026-12-10 | 同步 TypeScript SDK：使用量與費用報表新增依 claude.ai Project 篩選與分組、beta 遙測新增 `delivery_health.traces`、新增 Project 標籤篩選（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.20.0)）|
| **v2.1.341** | 2026-12-09 | 新增 `customHeadersHelper`，可用指令為模型請求加自訂 HTTP header（供需短期權杖的 gateway 使用）；修復 auto mode 下 session 啟動的一個問題（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.341)）|
| **v2.1.340** | 2026-12-08 | ⚠️ self-hosted runner 帳單走破壞性變更；`mv` 需補 allow 規則，見 [[feature-radar]]（[Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.340)）|
| **v2.1.339** | 2026-12-07 | 新增 Haiku 5.5 至 Bedrock、Vertex、Foundry 的 `/model` 選單；對話若要在不同帳號或組織下繼續，終端機新增確認提示（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.339)）|
| **anthropic-sdk-typescript sdk-v1.18.0** | 2026-12-07 | Features：組織技能分析新增 `plugin_id` 欄位；beta 版使用者資料新增政策確認與資格清單，該資源不再送出（原文截斷）（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.18.0)）|
| **anthropic-sdk-python v2.18.0** | 2026-12-07 | 同步 TypeScript SDK：組織技能分析新增 `plugin_id`、beta 使用者資料新增政策確認與資格清單（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.18.0)）|
| **v2.1.337** | 2026-12-04 | mod 面板捲動、`ui.key` 按鍵組合、`Progress` 轉圈動畫、Markdown 路徑可點擊；另調整 `/plugin install` 行為（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.337)）|
| **v2.1.336** | 2026-12-03 | 新增套用從 Enterprise Admin Console 管理的組織設定的 hooks 與一個 status line，含組織端已存的 hooks（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.336)）|
| **anthropic-sdk-python v2.17.0** | 2026-12-03 | Features：新增 beta 版專案分析清單 API、`organization_url_fetch_disabled` 錯誤碼；Bug fix：修正用戶端特定情境下的重試邏輯（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.17.0)）|
| **anthropic-sdk-typescript vertex-sdk-v1.1.5** | 2026-12-03 | Chores：新增測試確認 API 錯誤訊息附上 Vertex client 實際請求的 URL，無使用者端功能異動（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v1.1.5)）|
| **v2.1.335** | 2026-12-03 | 新增 `claude mcp add --web`，從終端機把遠端 MCP 伺服器加為 claude.ai 連接器（僅付費方案）；`/model`、`/effort`、`/mcp` 新增 Tab 自動完成（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.335)）|
| **v2.1.334** | 2026-12-01 | `/model` 新增搜尋框（清單逾 25 個模型時出現），可比對名稱與 model ID，按 ↓ 鍵或輸入字母/數字篩選；另有異動但原文截斷（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.334)）|
| **anthropic-sdk-typescript sdk-v1.16.0** | 2026-12-01 | Managed Agents 新增 Amazon Bedrock 支援；新增 `storage_not_ready` 錯誤碼與 `maxConcurrentCalls`（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.16.0)）|
| **anthropic-sdk-python v2.16.0** | 2026-12-01 | 同步 TS SDK：Managed Agents 新增 Amazon Bedrock 支援、`storage_not_ready` 錯誤碼、`max_concurrent_calls`（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.16.0)）|
| **v2.1.333** | 2026-11-30 | `/code-review` 新增 REVIEW.md 支援：本機審查依倉庫預設分支根目錄的 REVIEW.md 進行；新增讓 Claude 停止單一執行中 agent 的能力（官方原文截斷）（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.333)）|
| **anthropic-sdk-python v2.15.0** | 2026-11-30 | Features：Admin API 新增 `api_key_requester_unconfirmed`、`user_profile_cleared` 與成本報表大小限制相關錯誤碼（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.15.0)）|
| **anthropic-sdk-typescript vertex-sdk-v1.1.4** | 2026-11-30 | Bug fix：`AnthropicVertex['beta']` 型別移除 `organization`，讀取會丟 `AnthropicError`，明確拒絕在 Vertex 上用 Admin API（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v1.1.4)）|
| **v2.1.332** | 2026-11-25 | 新增從 MCP 伺服器讀取技能（beta），`/` 選單顯示為 `server:skill`；新增 `PreSkillShellCommand` hook 事件，可擋下技能內的 shell 指令（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.332)）|
| **anthropic-sdk-typescript sdk-v1.14.0** | 2026-11-24 | Features：新增 Google Cloud 專案與使用者檔案的 Google 受管資料控管；新增合規審查案例（compliance review cases）支援（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.14.0)）|
| **anthropic-sdk-python v2.14.0** | 2026-11-24 | 同步 TypeScript SDK：Google Cloud 專案與使用者檔案的 Google 受管資料控管、合規審查案例支援（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.14.0)）|
| **v2.1.331** | 2026-11-23 | Code Mode 擴及 Bedrock／GCP／Foundry／AWS Claude Platform；SSO 增 `oidc.groups_jsonpath`（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.331)）|
| **anthropic-sdk-typescript sdk-v1.13.0** | 2026-11-23 | Features：Message Batches 建立新增錯誤碼；Admin API 新增 beta 版 External Storage；新增外部儲存失敗與復原 webhook 事件（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.13.0)）|
| **anthropic-sdk-python v2.13.0** | 2026-11-23 | 同步 TypeScript SDK：Message Batches 新增錯誤碼、Admin API beta 版 External Storage、外部儲存失敗與復原 webhook 事件（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.13.0)）|
| **v2.1.330** | 2026-11-20 | 新增登入 Enterprise Admin Console 管理的組織支援：執行 `claude auth login` 後套用該組織設定並使用其雲端供應商（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.330)）|
| **anthropic-sdk-typescript sdk-v1.12.0** | 2026-11-20 | Features：新增 `image_dimensions_too_large` 錯誤碼；Bug fix：修正 `ANTHROPIC_CUSTOM_HEADERS` 合併 bug（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.12.0)）|
| **anthropic-sdk-python v2.12.0** | 2026-11-20 | Features：同步新增 `image_dimensions_too_large` 錯誤碼；Bug fix：修正 Amazon Bedrock 情境下 `user_profile_id` 未正確送入請求內文（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.12.0)）|
| **v2.1.329** | 2026-11-19 | 新增信任對話框警示，告知資料夾 hooks 宣告位置；Claude Desktop 等非互動環境於對話中新增 hooks 警告；另修復一批既有 bug（官方原文截斷）（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.329)）|
| **v2.1.328** | 2026-11-19 | Auto mode 新增支援 Opus 4.6、Sonnet 4.6 於 Bedrock、GCP Agent Platform、Microsoft Foundry、apps gateway，互動階段免許可提示（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.328)）|
| **v2.1.327** | 2026-11-17 | 新增確認提示：變更前先詢問 `/install-github-app`；新增 `claude mcp add-json <name> -` 從 stdin 讀入 MCP JSON，token 不留命令列歷史（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.327)）|
| **anthropic-sdk-python v2.10.0** | 2026-11-17 | Features：新增 beta 支援的 `billing_policy` 請求參數、`contract_spend_limit_reached` 錯誤碼，以及連結計費退款相關新錯誤碼（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.10.0)）|
| **anthropic-sdk-typescript sdk-v1.10.0** | 2026-11-17 | 同步 Python SDK：`billing_policy` beta 參數、`contract_spend_limit_reached` 與連結計費退款錯誤碼（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.10.0)）|
| **v2.1.326** | 2026-11-16 | 新增在啟用 agent teams 時可同時開啟 Code Mode 的支援，已開啟 teams 的 session 現在直接以 Code Mode 啟動；新增一則啟動警告（觸發條件原文未完整列出）（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.326)）|
| **anthropic-sdk-python v2.9.0** | 2026-11-16 | Features：RBAC Role 讀取端點新增 source 與 error codes 欄位；新增 Update Bundle，可設定並讀回 Claude Tag Bundle 的指示內容（官方原文截斷）（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.9.0)）|
| **anthropic-sdk-typescript sdk-v1.9.0** | 2026-11-16 | 同步 Python SDK：RBAC Role 讀取端點新增 source／error codes；新增 Update Bundle 設定 Claude Tag Bundle 指示內容（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.9.0)）|
| **v2.1.325** | 2026-11-13 | 修補 zstd 壓縮回應解碼的安全性問題；VS Code 等整合終端機新增重跑 notebook cell 一次性提示（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.325)）|
| **v2.1.323** | 2026-11-12 | 新增 Code Mode（實驗性選項，預設關閉，讓 Claude 改寫 JavaScript 呼叫自己的工具）；金鑰外洩修復見 [[entities/claude-code-known-issues]]（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.323)）|
| **v2.1.322** | 2026-11-10 | 新增 Vertex 上 fast mode（global、us、eu 區域），Vertex 拒絕時退回標準速度（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.322)）|
| **anthropic-sdk-python v2.8.0** | 2026-11-10 | Features：Claude Tag 分析彙總與使用者報表新增指標；Claude Tag Slack 頻道設定新增 `reply_mode`；另有 Bedrock 傳送「;」的修正（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.8.0)）|
| **anthropic-sdk-typescript vertex-sdk-v1.1.3** | 2026-11-10 | Bug fix：模型名稱中的「;」改以 `%3B` 傳送；專案 ID、區域或模型含 `;x` 類字串時拋 `AnthropicError`（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v1.1.3)）|
| **anthropic-sdk-typescript google-cloud-sdk-v1.1.4** | 2026-11-10 | Bug fix：專案、地點、workspace ID 含 `;x` 類字串時拋 `AnthropicError`（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/google-cloud-sdk-v1.1.4)）|
| **v2.1.321** | 2026-11-09 | 新增 `--settings <file>` 供 `claude remote-co…` 指令帶設定檔連線（原文截斷）；Fable 5.2 成新預設 Fable 模型（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.321)）|
| **anthropic-sdk-typescript sdk-v1.7.0** | 2026-11-09 | Features：webhook 新增 `user_profile.program_status_updated`；新增 parent org filtering、模型識別碼 2 項（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.7.0)）|
| **anthropic-sdk-python v2.7.0** | 2026-11-09 | 同步 TS SDK：webhook、parent org filtering、模型識別碼新增（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.7.0)）|
| **v2.1.319** | 2026-11-06 | ⚠️ auto mode 在遙測或功能旗標關閉時（含透過 LLM gateway）：伺服器無法檢查的呼叫一律詢問使用者或直接拒絕，不再退回內建傳統分類方式；無遷移期（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.319)）|
| **anthropic-sdk-typescript sdk-v1.6.0** | 2026-11-05 | Features：新增 ramp limit 錯誤代碼、External Key 驗證失敗錯誤代碼，支援強制組織成員全裝置登出（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.6.0)）|
| **anthropic-sdk-python v2.6.0** | 2026-11-05 | Features：同步新增 ramp limit 錯誤代碼、External Key 驗證失敗錯誤代碼，支援強制組織成員全裝置登出（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.6.0)）|
| **v2.1.318** | 2026-11-04 | 新增 mods 回答記錄、gateway `mantle` `assume_role` 設定；⚠️ 恢復對話不再保留 thinking、新建 managed agent 預設 auto 權限（細節見下表格細節）（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.318)）|
| **v2.1.317** | 2026-11-03 | `/schedule` 新增警告：雲端排程任務取得非使用者要求的 connector 時提示並附移除方式；新增工具呼叫前確認檢查；另有異動但原文截斷（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.317)）|
| **anthropic-sdk-python v2.4.0** | 2026-11-02 | Features：新增 analytics、spend limits 與 RBAC 的 GA 方法；新增 unified metrics、RBAC 刪除回應的具名 beta 型別（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.4.0)）|
| **anthropic-sdk-typescript vertex-sdk-v1.1.1** | 2026-11-02 | Chores：為每個子套件的已發布型別宣告加上型別檢查，無使用者端功能異動（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v1.1.1)）|
| **anthropic-sdk-typescript google-cloud-sdk-v1.1.2** | 2026-11-02 | Chores：同批型別檢查；Docs：範例程式改用現行模型 ID（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/google-cloud-sdk-v1.1.2)）|
| **v2.1.316** | 2026-10-31 | 新增 `CLAUDE_CODE_DISABLE_ULTRATHINK`；⚠️ Opus 4.8 fast mode 11-30 移除；修 PowerShell hook exit 2 沒擋（[Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.316)）|
| **v2.1.314** | 2026-10-30 | 新增 `permissions.blockWritesOutsideWorkingDirectories`：Write、Edit、NotebookEdit 在任何權限模式下拒絕寫入工作目錄外路徑；另有異動但原文截斷（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.314)）|
| **v2.1.312** | 2026-10-27 | 新增 `oidc.user_id_claim` 設定，gateway 可用 `sub` 以外 id_token claim（如 Entra ID `oid`）識別使用者；另有異動但原文截斷（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.312)）|
| **v2.1.311** | 2026-10-26 | `self-hosted-runner` 新增 idle session 保留旗標；⚠️ `DISABLE_COMPACT` 改單向（細節見下表格細節）（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.311)）|
| **v2.1.310** | 2026-10-23 | 新增 Monitor tool，含 Bedrock／Vertex／Foundry 的 plugin 監控；停用 telemetry 或非必要流量時攔阻長時間 foreground sleep（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.310)）|
| **anthropic-sdk-python v2.3.0** | 2026-10-23 | Features：新增 Claude Tag（Claude Enterprise 組織）API endpoint；Bug fix：Google Cloud 路由下使用者個人資料請求改送往組織端點（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.3.0)）|
| **anthropic-sdk-typescript google-cloud-sdk-v1.1.1** | 2026-10-23 | Bug fix：Google Cloud 路由下使用者個人資料請求改送往組織端點；測試不再預期 beta query 參數（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/google-cloud-sdk-v1.1.1)）|
| **v2.1.305** | 2026-10-20 | allowedMcpServers 不再過濾只在 env 用 `${VAR}` 的 stdio 伺服器，原被排除者升級後會載入；改用 `deniedMcpServers` 才能繼續停用（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.305)）|
| **anthropic-sdk-python v2.2.0** | 2026-10-23 | 新增 message threads 支援與依維度拆分用量費用報表；client 不再建議 `max_tokens` 用 `math.inf`（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.2.0)）|
| **anthropic-sdk-typescript vertex-sdk-v1.1.0** | 2026-10-23 | 新增 message threads 支援，與同日 Python SDK 呼應（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v1.1.0)）|
| **v2.1.309** | 2026-10-22 | 修正 sandboxed Bash／macOS `denyWrite` 檢查不完全；bypass 模式危險 `rm`／`rmdir` 改直接拒絕；⚠️ `ultrareview` 改需工作區信任（細節見下表格細節）（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.309)）|
| **v2.1.308** | 2026-10-22 | Bug fixes and reliability improvements，官方 changelog 未列具體項目，純可靠性修正，無使用者端功能異動（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.308)）|
| **anthropic-sdk-typescript vertex-sdk-v1.0.0** | 2026-10-21 | 正式滿 1.0；⚠️ Breaking：改支援新版 API，API 版本 `2026-10-21` 移除 `temperature`、`top_p`、`top_k` 請求參數，送出任一者在所有模型回 400（[Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v1.0.0)）|
| **anthropic-sdk-python v2.1.0** | 2026-10-21 | Features：User Profiles API 新增 enforcement status、actions 與 filter 參數（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.1.0)）|
| **v2.1.307** | 2026-10-21～22 | ⚠️ 預設值：自架 runner checkout hook 預設 30 分鐘停止；axScreenReader 不再讀 env 區塊（細節見下表格細節）|
| **v2.1.306** | 2026-10-21 | Bug fixes：修正雲端 session 未帶環境變數執行 `claude -p` 誤報「Not logged in」；修正原被「prompt too long」蓋掉的 API 錯誤；純 bug 修復（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.306)）|
| **anthropic-sdk-python v1.17.0** | 2026-10-20 | Features：新增組織層級 webhook 端點與使用者個人資料強制設定事件；Admin API 新增 RBAC 群組擁有者權限錯誤碼；補 `unsupported_charset` 說明（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.17.0)）|
| **anthropic-sdk-typescript vertex-sdk-v0.22.0** | 2026-10-20 | ⚠️ 行為變更：讀取 `AnthropicVertex` 的 `userProfiles`／`beta.userProfiles` 改拋出 `AnthropicError`（Vertex 不提供此端點）（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v0.22.0)）|
| **v2.1.304** | 2026-10-19 | 新增 `/auto-mode-setup`、`/claude-api managed-agents-secure`、Code Review 審查等級；⚠️ tool search 預設開（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.304)）|
| **v2.1.303** | 2026-10-18 | Bug fixes and reliability improvements，官方 changelog 未列具體異動項目，無使用者端功能異動（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.303)）|
| **v2.1.302** | 2026-10-16 | 新增 `CLAUDE_CODE_AUTO_MODE_MODEL`、`/config` Idle compaction 開關；⚠️ `-p` 預設權限模式與 fork subagent 預設改變（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.302)）|
| **anthropic-sdk-python v1.15.0** | 2026-10-15 | thinking 類型新增 `between_tools`；Messages 新增 `speed` 參數與對應 `usage.speed`；可讀取 Console 組織用量等級（usage-tier）（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.15.0)）|
| **anthropic-sdk-typescript sdk-v0.135.0** | 2026-10-15 | 同步 Python v1.15.0：thinking 新增 `between_tools`、Messages 新增 `speed`／`usage.speed`、Console 組織用量等級（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v0.135.0)）|
| **v2.1.301** | 2026-10-15 | 新增 `CLAUDE_CODE_RETRY_WATCHDOG_MAX_USAGE_LIMIT_WAIT_MS`：無人值守重試模式於額度重置過久時主動結束請求（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.301)）|
| **v2.1.300** | 2026-10-14 | mods 新 hook、`virtualText`；OTel 新屬性；`/advisor`；⚠️ gzip、hook `updatedInput` 驗證（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.300)）|
| **anthropic-sdk-typescript vertex-sdk-v0.21.0** | 2026-10-14 | 新增 `execution_identity`；client 原生支援 OpenTelemetry tracing（已註冊 tracer provider 時自動匯出 span）（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v0.21.0)）|
| **anthropic-sdk-python v1.14.0** | 2026-10-14 | 同步新增 `execution_identity`；另新增花費上限錯誤類型 `organization_type_not_supported`、telemetry destination 測試端點（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.14.0)）|
| **v2.1.299** | 2026-10-14 | 新增 `CLAUDE_CODE_DISABLE_FILE_MENTIONS`：`@` 檔案提及只傳路徑不灌入內容；同版修復 gateway API key 外洩與排程夏令時間重複觸發（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.299)）|
| **v2.1.296** | 2026-10-09 | Claude apps gateway `managed.policies[]` 新增 `code` 鍵：套用與 `cli` 相同設定，獨立套用到 Claude Desktop 的「Code」分頁（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.296)）|
| **v2.1.295** | 2026-10-08 | 新增 hook `onFailure: "block"`；Bedrock/Vertex/Foundry token 計數改用 CountTokens API；MCP 工具描述上限 2,048→16,384 字元（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.295)）|
| **anthropic-sdk-typescript sdk-v0.133.0** | 2026-10-09 | 新增 Chat/Cowork 分析指標型別；新增 Managed Agents workflows、多代理設定與 thread 過濾（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v0.133.0)）|
| **anthropic-sdk-python v1.13.0** | 2026-10-09 | 同步新增 Chat/Cowork 分析指標型別；新增 Managed Agents workflows、多代理設定與 thread 過濾，細節見 [[entities/managed-agents]]（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.13.0)）|
| **v2.1.294** | 2026-10-08 | 修正 `prompt`／`agent` hook 寫成自然語言指示時擋不住該指令的問題；改善 `Stop`／`SubagentStop` 上 `prompt` hook 行為；純 bug 修復（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.294)）|
| **anthropic-sdk-python v1.12.1** | 2026-10-08 | Chores：CI 新增檢查 PR 是否更新 changelog、補充 Claude Console 查詢支出限額仍屬 early access、內部對齊 uv.lock 版本號，無使用者端功能異動（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.12.1)）|
| **anthropic-sdk-typescript google-cloud-sdk-v0.0.19** | 2026-10-08 | Chores：例行維護，官方 changelog 未列具體異動項目，無使用者端功能異動（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/google-cloud-sdk-v0.0.19)）|
| **anthropic-sdk-typescript vertex-sdk-v0.20.4** | 2026-10-08 | Chores：例行維護，官方 changelog 未列具體異動項目，無使用者端功能異動（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v0.20.4)）|
| **v2.1.292** | 2026-10-06 | 新增 `claude plugin install --marketplace <source>`，裝外掛時一併加入所需市集來源，沿用 `claude plugin marketplace add` 政策檢查（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.292)）|
| **v2.1.291** | 2026-10-06 | 修正兩項回歸：雲端 session 遺失權限提示答案（源自 v2.1.290）、對話尾端訊息遺失（源自 v2.1.288）；純 bug 修復（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.291)）|
| **v2.1.289** | 2026-10-03 | 修正巢狀 shell 複合指令中 deny／ask 規則對使用者安裝的 mod 核准不生效；修正短指令造成終端機凍結；純 bug 修復（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.289)）|
| **v2.1.288** | 2026-10-02 | 新增 `--max-findings`、`claude purge`；修正 `bash -c` 內危險 `rm` 繞過檢查（#96300）；發布當時 stable 為 2.1.285（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.288)）|
| **v2.1.287** | 2026-10-01 | **新增「Claude Mods」**（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.287)），細節見 [[entities/claude-mods]] |
| **v2.1.286** | 2026-09-30 | 權限提示堆疊多筆請求時新增「2 of 5」計數顯示；全螢幕模式清單「N more」列新增滑鼠點擊展開支援（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.286)）|
| **anthropic-sdk-python v1.11.0** | 2026-09-30 | Features：新增 list spend limits endpoint，可透過 API 查詢支出限額設定（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.11.0)）|
| **anthropic-sdk-typescript google-cloud-sdk v0.0.17** | 2026-09-30 | 例行維護性版本更新，官方 changelog 未列出具體項目（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/google-cloud-sdk-v0.0.17)）|
| **anthropic-sdk-typescript vertex-sdk v0.20.2** | 2026-09-30 | Chores：例行維護，官方 changelog 未列具體異動項目，無使用者端功能異動（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v0.20.2)）|
| **v2.1.285** | 2026-09-29 | 新增 `CLAUDE_CODE_DISABLE_WEB_FETCH` 關閉 WebFetch；新增 `claude --desktop` 開啟桌面版；企業可限制 API 供應商（原文截斷，見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.285)）|
| **v2.1.284** | 2026-09-28 | Claude Sonnet 5.5（`claude-sonnet-5-5`）成 API 預設 Sonnet 模型，見 [[entities/sonnet-5-5]]；新增「Yes, but ask」功能，行為未知（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.284)）|
| **anthropic-sdk-python v1.9.0** | 2026-09-28 | Features：新增 `between_tools` thinking type 的 API 支援（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.9.0)）|
| **anthropic-sdk-typescript vertex-sdk v0.20.0** | 2026-09-28 | Features：官方 changelog 於「### Feature」處截斷，具體項目未知（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v0.20.0)）|
| **anthropic-sdk-typescript google-cloud-sdk v0.0.15** | 2026-09-28 | 例行維護性版本更新，官方 changelog 未列出具體項目（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/google-cloud-sdk-v0.0.15)）|
| **v2.1.283** | 2026-09-25 | 新增 `x-claude-code-prompt-id` 閘道提示標頭，供 LLM gateway 歸組同一提示的多筆請求；需設 `CLAUDE_CODE_GATEWAY_HINT_HEADERS=1` 選擇加入（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.283)）|
| **v2.1.282** | 2026-09-24 | 新增 `maxProseWidth` 設定，限制寬終端機下散文輸出寬度（表格／程式碼區塊全寬）；新增啟動通知，`/status` 亦有異動（原文截斷，細節未載，見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.282)）|
| **v2.1.281** | 2026-09-23 | 新增 desktop policy 設定：`blockReadsOutsideWorkingDirectories`、`disableBypassPermissionsMode`（gateway，見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.281)）|
| **v2.1.280** | 2026-09-22 | **Opus 5.5 成新預設模型**（Foundry 仍 Sonnet 4.5，2026-09-23 查證），$4／$20 每 Mtok；全螢幕更多清單支援滑鼠（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.280)）|
| **v2.1.278** | 2026-09-19 | Auto mode 預設免計費改用 server-side classifier（API／Enterprise／Bedrock／Vertex／Foundry／閘道器）；`/status` 新增顯示列（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.278)）|
| **v2.1.277** | 2026-09-18 | 新增 AGENTS.md 支援：無 CLAUDE.md 時改讀 AGENTS.md，可於 `/config` 調整；尚未支援 Bedrock、Vertex、Foundry（見 [Changelog](https://code.claude.com/docs/en/changelog)）|
| **anthropic-sdk-python v1.7.0** | 2026-09-18 | Features：新增 rate limit 群組可帶 `display_name` 欄位（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.7.0)）|
| **anthropic-sdk-typescript vertex-sdk v0.19.10** | 2026-09-18 | Chores：例行維護，官方 changelog 未列具體異動項目，無使用者端功能異動（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v0.19.10)）|
| **anthropic-sdk-typescript google-cloud-sdk v0.0.13** | 2026-09-18 | 例行維護性版本更新，官方 changelog 未列出具體項目（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/google-cloud-sdk-v0.0.13)）|
| **v2.1.276** | 2026-09-18 | Bug fix：修復 2.1.275 迴歸——proxy/gateway 下 `advisor_20260301` 標籤觸發 400 全數失敗；純修復無新旗標（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.276)）|
| **v2.1.274** | 2026-09-17 | 新增記憶體用量過高時的可見警示（附釋放記憶體或安全重啟步驟）；新增 `CLAUDE_CODE_MCP_STARTUP_WAIT_MS` 旗標，限制首次非互動啟動的等待時間；官方原文於此處截斷，其餘變更項目未知（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.274)）|
| **v2.1.273** | 2026-09-15 | 新增 5 個內部遙測用途請求標頭，無使用者端功能異動（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.273)）|
| **anthropic-sdk-python v1.6.0** | 2026-09-15 | Features：新增 Managed Agents 相關 auto mode 工具權限功能，官方原文截斷、完整範圍未知，細節見 [[entities/managed-agents]]（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.6.0)）|
| **anthropic-sdk-typescript vertex-sdk v0.19.9** | 2026-09-15 | Chores：例行維護，官方 changelog 未列具體異動項目，無使用者端功能異動（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v0.19.9)）|
| **anthropic-sdk-typescript google-cloud-sdk v0.0.12** | 2026-09-15 | 例行維護性版本更新，官方 changelog 未列出具體項目（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/google-cloud-sdk-v0.0.12)）|
| **v2.1.272** | 2026-09-15 | Bug fixes and reliability improvements，官方 changelog 未列具體項目，純可靠性修正，無使用者端功能異動（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.272)）|
| **v2.1.270** | 2026-09-12 | Bug fix：修復 2.1.269 一項迴歸——長時間執行的 session 中，唯讀 git 指令會意外要求使用者授權；純 bug 修復，無新指令/旗標（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.270)）|
| **v2.1.269** | 2026-09-11 | 新增 `claude plugin eval`：對外掛跑 eval 套件，產出可重現的 JSON＋HTML 評分（含不裝外掛的對照組）；同版新增 `/output-style`（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.269)）|
| **v2.1.268** | 2026-09-10 | gateway.yaml 新增 `pricing:` 設定，登入客戶端經 managed settings 取得一致費率，`/cost`／telemetry 對得上；見 [[entities/pricing]]（[Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.268)）|
| **v2.1.267** | 2026-09-09 | 新增 `maxEffortLevel` 設定，統一設定 Bedrock／Vertex／Foundry 等供應商的推理努力上限，仍可在上限內自選較低等級（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.267)）|
| **v2.1.266** | 2026-09-08 | Bug fix：修復 2.1.265 一項迴歸，影響 LLM-gateway／proxy 的 `CLAUDE_CODE_USE_GATEWAY` 環境變數（原文截斷，細節未知）；純 bug 修復（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.266)）|
| **v2.1.263** | 2026-09-06 | Bug fixes and reliability improvements，官方 changelog 未列具體項目，純可靠性修正，無使用者端功能異動（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.263)）|
| **v2.1.261** | 2026-09-04 | `/status` 與 `claude doctor` 新增「Organization policy」欄位，說明組織政策載入失敗的原因（例如代理伺服器未正確轉發 endpoint）（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.261)）|
| **anthropic-sdk-python v1.4.0** | 2026-09-04 | Features：新增 Claude Tag 分類與使用者用量分項的 API 支援（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.4.0)）|
| **anthropic-sdk-typescript vertex-sdk v0.19.7** | 2026-09-04 | Chores：例行維護，官方 changelog 未列具體異動項目，無使用者端功能異動（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/vertex-sdk-v0.19.7)）|
| **v2.1.260** | 2026-09-02～04 | ⚠️ 預設值：subagent 背景指令的 1 小時上限移除（細節見下表格細節）|
| **v2.1.259** | 2026-09-02 | 新增 `managedMcpServers` 管理設定，組織可統一為所有使用者佈署 HTTP/SSE MCP 伺服器，設定格式比照 `.mcp.json`；非 breaking change（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.259)）|
| **v2.1.258** | 2026-09-01 | Bug fix：修復 macOS 12 啟動失敗（v2.1.255 回歸）與 remote／排程 session 空訊息失敗；純 bug 修復（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.258)）|
| **anthropic-sdk-typescript sdk-v0.123.0** | 2026-09-01 | Features：新增 beta 版使用者個人資料（user profiles）API 支援，含 `external_user_onboarding` 等欄位（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v0.123.0)）|
| **anthropic-sdk-python v1.3.0** | 2026-09-01 | Features：同步新增 beta 版使用者個人資料（user profiles）API 支援，含 `external_user_onboarding` 等欄位（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.3.0)）|
| **v2.1.252** | 2026-08-31 | Bug fix：修復部分 Mac 上 Bash 指令失敗與「always allow」設定無法儲存；純 bug 修復（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.252)）|
| **v2.1.251** | 2026-08-28 | 新增 `PreModelSwitch`／`PostModelSwitch` hook 事件（攔截、確認或標註模型切換）；`SessionStart` resume hook 回傳 session 新鮮度（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.251)）|
| **v2.1.250** | 2026-08-28 | Bug fixes and reliability improvements，官方 changelog 未列具體項目，純可靠性修正，無使用者端功能異動（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.250)）|
| **anthropic-sdk-typescript sdk-v0.122.0** | 2026-08-27 | beta 版 files／skills 命名空間改用正式版（GA）介面形狀（見 [Release](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v0.122.0)）|
| **anthropic-sdk-python v1.2.0** | 2026-08-27 | 同步將 beta 版 files／skills 命名空間改用正式版（GA）介面形狀（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.2.0)）|
| **v2.1.247** | 2026-08-27 | 新增 `SendFeedback` 工具：session 中出錯時，Claude 可草擬一份回報供使用者於 `/feedback` 檢視後送出，可用 `feedbackDisabled` 設定關閉此功能（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.247)）|
| **v2.1.246** | 2026-08-26 | 新增啟動警告：Bash 允許規則在子指令前用萬用字元（如 `Bash(git * main)`）的風險；changelog 原文截斷（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.246)）|
| **v2.1.245** | 2026-08-25 | Bug fix：修復搭載 glibc 2.44 的 Linux 發行版（例如 Arch Linux、CachyOS、Fedora Rawhide）上啟動時發生的當機問題；純 bug 修復，無新指令/旗標（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.245)）|
| **v2.1.241** | 2026-08-23 | Bug fixes and reliability improvements，官方 changelog 未列具體項目，純可靠性修正，無使用者端功能異動（見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.241)）|

**表格細節**
- **v2.1.352**：`/code-review --stack` 複查整疊堆疊分支（`--comment` 可逐分支留言）；MCP 工具新增單參數 deny/ask 規則；`pluginRedirects` 導向自管市集審核版本；同版修復 subagent 恢復失敗、`claude -p` 截斷、worktree 誤刪掛載磁碟。
- **v2.1.258**：macOS 12（Monterey）啟動失敗為 v2.1.255 引入的回歸；另修 remote／排程 session 因「使用者訊息不得為空」而失敗；無新指令/旗標。
- **v2.1.252**：Bash 指令因「task output swap refused」在部分 Mac 上失敗；專案缺 `.claude/settings.local.json` 時「always allow」設定無法儲存；無新指令/旗標。
- **v2.1.251**：`SessionStart` resume hook 現在回傳 session 新鮮度與估計流失的內容量。
- **v2.1.246**：該警告指此類規則會意外比對插入在子指令前的選項參數，提醒使用者留意；官方 changelog 原文截斷，其餘變更項目未完整取得；無新指令/旗標。
- **自升級變更表移入的預設值改變（2026-11-21，原住 [[feature-radar#⚠️ 升級前要知道的預設值與破壞性變更]]）**：以下 10 版已因表上限 12 列移出該表。
- **v2.1.318**：恢復對話（resume）不再保留先前 thinking 內容（復原 2.1.288 的修正）；新建的 managed agent 預設給 auto 權限政策，需自行確認權限模式。
- **v2.1.317**：Read 工具移除「檔案未變更」提示，重讀未變更檔案直接回傳內容；大量重讀同檔的 hook／腳本留意 token 用量。
- **v2.1.312**：Bedrock／Vertex／Foundry／Mantle 對不認識的模型名稱改用較短 system prompt；接自訂或微調模型名稱者提示內容會不同。
- **v2.1.311**：`DISABLE_COMPACT` 環境變數改為單向——只能用來關閉自動壓縮，不能再用它重新打開。
- **v2.1.309**：`claude ultrareview` 改為需要工作區信任才能執行，CI／自動化若未先建立信任會被擋下。
- **v2.1.307**：自架 runner 的 checkout hook 預設 30 分鐘後停止（`--checkout-hook-timeout-min` 可調）；axScreenReader 不再接受 settings env 區塊，改放 user／managed 設定。
- **v2.1.285**：背景 Bash／PowerShell 指令加時限（預設 30 分、最長 2 小時），到時自動停止；v2.1.288 起只套用在無人值守 session，長建置用 `timeout` 明設。
- **v2.1.261**：`keybindingFlavor` 設定失效，鍵位一律改成 Bash 式；設過 readline 模式者可刪該設定。
- **v2.1.260**：subagent 背景指令的 1 小時上限移除，長跑代理不再被自動截斷，改用自己的逾時控制。
- **2026-11-22 再移出 6 版（表核對到 v2.1.330 後新增 6 列）**：
- **v2.1.305**：`allowedMcpServers` 不再過濾 managed-mcp.json 裡只在 env 用 `${VAR}` 的 stdio 伺服器，原本被排除的會載入；要保持停用改用 `deniedMcpServers`。
- **v2.1.302**：`claude -p`／Agent SDK 未指定權限模式時，在第三方供應商、關 telemetry 或全新安裝上改從 `default` 起跑；fork subagent 在 `-p`／SDK／桌面版／VS Code 預設開。
- **v2.1.283**：沒設權限模式時，互動 session 一律從 auto 開始（2.1.284 擴及所有方案）；要每步手動確認在設定寫 `permissions.defaultMode`。
- **v2.1.280**：`default` 模型改指 Opus 5.5（Foundry 仍 Sonnet 4.5），未指定模型的 session、routines 與排程跟著換。
- **v2.1.277**：移除 TaskOutput 工具，`taskOutputMaxChars` 與 `TASK_MAX_OUTPUT_LENGTH` 失效，背景任務輸出改用 Read 讀檔。
- **v2.1.304／300／295／284**：tool search 預設開、gzip 與 hook `updatedInput` 驗證、CountTokens 需 `bedrock:CountTokens` IAM 權限、Sonnet 5.5 成 API 預設 Sonnet，各自見上方版本列。
- **vertex-sdk-v1.0.0 的 API 版本依據（查證日 2026-11-08）**：[API 版本說明](https://platform.claude.com/docs/en/api/versioning)；SDK 預設送該版本，見[發布說明](https://platform.claude.com/docs/en/release-notes/overview)。

## 開發者須知

- **Claude Desktop 自 2026-12-17 起停止接受 4 個設定項（含 `chatTabEnabled`），需改用對應新設定**（v2.1.340 release notes 警告，具體清單原文未全列，查證日 2026-12-09，見 [Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.340)）：用 managed settings 推送這些設定的組織，期限前要換成新鍵名，否則該項設定失效。
- **v2.1.321 起預設 Fable 模型換成 5.2**：換版後的牌價、與 5.1 的差異與遷移注意見 [[entities/fable-5#你現在拿到的是什麼]]。
- **anthropic-sdk-typescript 修補 ID 路徑注入漏洞（2026-11-04）**：project／location／workspace ID（Vertex 另含 model）組路徑前先百分號編碼，值為 `.` 或 `..` 改丟 `AnthropicError`，防止路徑逃逸；用 GCP／Vertex 的開發者建議升級。
- **Bun 1.5 發布，AOT 編譯器對外開放（2026-12-20，HN 27 分＋2 家媒體）**：Anthropic 收購的 Bun 發布 1.5，先前讓 Claude Code 記憶體／CPU 降 40% 的 AOT 編譯器脫離 beta、不再限內部使用；與下一條 Rust 版 Bun 同一路線（[The New Stack](https://thenewstack.io/bun-javascript-aot-compiler/)）。
- **底層 runtime 確認改用 Rust 版 Bun（2026-07-19 證實）**：Simon Willison 透過字串比對驗證 Jarred Sumner 的說法——Claude Code 自 **v2.1.181**（2026-06-17 發布）起，底層執行環境已改用 Rust 重寫版 Bun runtime。
  - Linux 平台啟動速度提升約 10%，但屬底層基礎設施更新，多數使用者對此毫無察覺（作者以 `strings ~/.local/bin/claude | grep -m1 'Bun v1'` 等指令驗證，找到 563 個 `.rs` 檔名）。

## 歷史記錄

**2026-09-06 懸置查證備忘**
- Cowork 可於 Chrome 側邊欄執行結案（官方 08-12 blog，Max／Team 即日、Pro 數週內，不支援其他 Chromium 瀏覽器與行動版）。
- `/design` 指令結案（官方 early preview，CLI 與桌面版皆可用，`claude update` 即可取得）。
- Cowork 內建瀏覽器結案（多家媒體轉述交叉確認，未取得官方原文）；Cowork 行動版結案（官方 Help Center 確認 iPhone／iPad／Android 皆可用）。
- Legacy Console Workbench 於 08-17 存取終止，未匯出 saved prompts 不可恢復；官方文件索引移除「Slash Commands in the SDK」頁，改列「已下架，原因未載」。
- 事實更正：AWS「Claude Apps Gateway」為 Claude Code CLI 官方內建支援，非第三方生態工具。
- 2026 年 4 月效能退步事件轉列已修復（官方 04-23 說明三原因並於 v2.1.116 修復）。

| 日期 | 事件 |
|------|------|
| 2026-12-24 | **v2.1.358**：Windows auto mode 改進 Git Bash `rm` 判斷，未明寫刪除目標的指令不再跳出詢問。 |
| 2026-12-21 | **v2.1.354**：⚠️ 預設 Opus／Sonnet 改 5.6；12-22 的 2.1.355、2.1.356 只有 bug 修復（12-27 回顧補列）。 |
| 2026-12-18 | **v2.1.353**：137 項，MCP skills 轉 GA；SDK 同步升版。旗標增 2（這版名單不完整），見 [[topics/claude-code-experimental]]。issues 互動更新 4 筆、新增 2 筆。 |
| 2026-12-17 | **v2.1.352**：112 項，近期最大一版，細節見上方版本表。旗標增 1，見 [[topics/claude-code-experimental]]。 |
| 2026-12-16 | **v2.1.348**：`UserPromptSubmit` hook 新增 `attachments` 欄位。互動更新 #34255／#45596。 |
| 2026-12-15 | **v2.1.347**：新增 `/eval-builder`（beta）；SDK 棄用 `id`、修 vertex rejection。互動更新 #36151／#22543／#50270。 |
| 2026-12-10 | **v2.1.341**：新增 `customHeadersHelper`（gateway 自訂 header）；修復 auto mode session 啟動問題；SDK 同步升版。 |
| 2026-12-03 | **v2.1.336**：Enterprise Admin Console 組織設定新增套用 hooks 與 status line，旗標增 12，見 [[topics/claude-code-experimental]]。 |
| 2026-12-03 | **v2.1.335**：新增 `claude mcp add --web`（終端機加 MCP 連接器，付費方案）；Tab 自動完成。旗標增3消1，見 [[topics/claude-code-experimental]]。 |
| 2026-12-01 | **v2.1.334**：`/model` 新增搜尋框。旗標增 8，見 [[topics/claude-code-experimental]]。SDK 新增 Bedrock 支援，見 [[entities/managed-agents]]。 |
| 2026-11-30 | **v2.1.333**：`/code-review` 支援 REVIEW.md；可停止單一執行中 agent；旗標增 13（[[topics/claude-code-experimental]]）。 |
| 2026-11-25 | **v2.1.332**：MCP 伺服器技能（beta）＋ `PreSkillShellCommand` hook；SDK 同步更新。旗標增 6，見 [[topics/claude-code-experimental]]。 |
| 2026-11-23 | **v2.1.331**：Code Mode 擴及 Bedrock／GCP／Foundry／AWS；SSO 增 `oidc.groups_jsonpath`，見 [[topics/claude-code-experimental]]。 |
| 2026-11-21 | **v2.1.330**：新增登入 Enterprise Admin Console 組織支援。旗標增10，見 [[topics/claude-code-experimental]]。 |
| 2026-11-20 | **v2.1.329**：新增信任對話框警示（hooks 宣告位置）。旗標增7消8，見 [[topics/claude-code-experimental]]。SDK 新增錯誤碼。互動更新 #38335／#769／#19673。 |
| 2026-11-19 | **v2.1.328**：Auto mode 擴及 Opus 4.6／Sonnet 4.6，免許可提示。旗標增8消1，見 [[topics/claude-code-experimental]]。互動更新 #31005／#25128。 |
| 2026-11-18 | **v2.1.327**：`/install-github-app` 新增確認；`claude mcp add-json -` 讀 stdin。旗標增10消2，見 [[topics/claude-code-experimental]]。 |
| 2026-11-13 | **v2.1.323**：新增 Code Mode（實驗性選項，JS 呼叫工具）。旗標增 13，見 [[topics/claude-code-experimental]]。互動更新 #53247／#63875／#14828。 |
| 2026-11-10 | **v2.1.322**：Vertex 新增 fast mode（global／us／eu）。SDK 同步更新（見下）。互動更新 #34255／#38005。 |
| 2026-11-09 | **v2.1.321**：新增 `--settings` 供 remote 指令帶設定檔；Fable 5.2 成預設模型。SDK 新增 webhook，旗標+11，見 [[topics/claude-code-experimental]]。 |
| 2026-11-06 | **v2.1.319**：⚠️ auto mode 遙測／旗標關閉改一律詢問或拒絕。旗標+13，見 [[topics/claude-code-experimental]]。SDK 新增錯誤碼＋強制登出。互動更新 6 則。 |
| 2026-11-05 | 無新版本。SDK：python v2.5.0 新增錯誤型別／ids 篩選；typescript 兩版修補路徑注入。新增已知問題 #79305／84862／74558；互動更新 #91495／42542／79808。 |
| 2026-11-04 | **v2.1.318**：mods 回答記錄；gateway 新增 `assume_role`。旗標+12/-1（見 [[topics/claude-code-experimental]]）。新增 #33323；互動更新 #12925。 |
| 2026-11-03 | **v2.1.317**：`/schedule` connector 警告＋確認檢查；旗標+12＋2代號，消失1。文件字數增。互動更新 #26224／#30112／#53915。 |
| 2026-10-24 | **v2.1.310**：Monitor tool＋plugin 監控；旗標+4。SDK 新增 Tag endpoint，修復 GCP 路由。新增已知問題 3 則；Status 事故 3 起（已解決）。 |
| 2026-10-23 | **v2.1.309**：sandboxed Bash／`denyWrite` 修復，4 旗標。SDK 同步新增 message threads。互動更新 #74649／#65833／#23626。 |
| 2026-10-22 | **v2.1.308**：純可靠性修正。Vertex SDK 滿 1.0（⚠️ Breaking Change）；Python SDK v2.1.0 擴充 enforcement 參數；桌面文件增 Dispatch 說明；旗標增6消1。 |
| 2026-10-20 | **v2.1.304**：mod 系統新增 hook 跳過具名 transcript＋`tool.check` 的 `decider: "person"`。桌面文件新增 171 段（近期最大單日異動）。build 新增 11 個候選旗標。 |
| 2026-10-19 | **v2.1.303**：純臭蟲修復，無使用者端功能異動。互動更新 6 則：#84352（201 留言，今日最高）、#81698、#85199、#76694、#14200、#65632。 |
| 2026-10-17 | **v2.1.302**：新增 AUTO_MODE_MODEL＋閒置自動壓縮（未載）。桌面文件改寫任務接續規則。新增已知問題 1 則（#22264）。互動更新 2 則（#15942、#11002）。 |
| 2026-10-16 | **v2.1.301**：新增重試逾時旗標＋SDK speed／usage-tier；文件新增 6 頁 Code Review（轉 GA）；已知問題 4 則、互動更新 3 則。 |
| 2026-10-15 | **v2.1.300**：新增 `virtualText`、OTel 快取拆分欄位；旗標增4消1，見 [[topics/claude-code-experimental]]。互動更新2則；新增2則安全揭露指標，見母頁「近期報導」。 |
| 2026-10-14 | **v2.1.299**：新增 `DISABLE_FILE_MENTIONS`；旗標增 13 消 1，見 [[topics/claude-code-experimental]]。桌面文件擴充 122 段（SSH）。 |
| 2026-10-13 | 新增已知問題 1 則（#20571 VS Code 擴充套件 400 錯誤，133 則留言，今日全站最高）。互動數更新 2 則：#2254（151 讚、47 則留言）、#1669（51 則留言、86 讚）。 |
| 2026-10-12 | 桌面版文件新增 SSH host 組態設定。新增已知問題 1 則（#50674 ARM64）。互動數更新 4 則：#92984（今日全站最高）、#34556、#11315、#14131。 |
| 2026-10-09 | **v2.1.295**：hook `onFailure: "block"` 與官方安全建議有落差。旗標增 5 消 2，見 [[topics/claude-code-experimental]]。 |
| 2026-10-08 | **v2.1.294**：hook 自然語言封鎖指示修正。旗標增 1，見 [[topics/claude-code-experimental]]。新增已知問題 6 則，互動更新 1 則。 |
| 2026-10-06 | **v2.1.291**：兩項回歸修正（權限提示答案遺失、訊息遺失）；桌面文件重命名 Auto-fix/Auto-merge。新增已知問題 1 則（#16561）。 |
| 2026-10-04 | **v2.1.289**：deny/ask 規則與終端機凍結修正；桌面文件 Computer use 設定搬遷。新增已知問題 2 則，互動更新 1 則。 |
| 2026-10-03 | **v2.1.288**：`rm` 防護缺口修正、`--max-findings`、`claude purge`。旗標增 7，見 [[topics/claude-code-experimental]]。新增已知問題 1 則。 |
| 2026-10-01 | **v2.1.287**：Claude Mods 出貨（#91870 轉✅）。旗標增 7，見 [[topics/claude-code-experimental]]。新增已知問題 1 則，互動更新 1 則。 |

- **v2.1.322 SDK**：python v2.8.0 新增 Claude Tag 指標與 `reply_mode`；TS vertex-sdk-v1.1.3、google-cloud-sdk-v1.1.4 加 ID 檢查。

### 2026-09 時段總結
- 版本主線：v2.1.252（09-01）→ v2.1.261（09-04，`/status` 新增 Organization policy 欄）→ v2.1.268（09-11，gateway pricing）→ v2.1.269（09-12，`claude plugin eval`）→ v2.1.270（09-13，修 2.1.269 迴歸）。
- 09-16 v2.1.273 新增遙測標頭；09-17 v2.1.274 記憶體警示旗標；09-18 v2.1.276 修 400 迴歸，Projects 進 Beta；09-19 v2.1.277 AGENTS.md 上線（#6235 轉✅）、v2.1.278 免計費 classifier。
- 09-23 v2.1.280 Opus 5.5 成新預設模型；09-25 v2.1.282 `maxProseWidth`；09-26 v2.1.283 `x-claude-code-prompt-id` 閘道標頭；09-28 v2.1.284 Sonnet 5.5 成 API 預設、新增「Yes, but ask」。
- 09-29 v2.1.285：`DISABLE_WEB_FETCH`、`--desktop`、企業可限 API 供應商。SDK 同期：sdk-python v1.6.0 擴充 Managed Agents 權限（09-16）。
- 桌面版文件：09-14 多 repo 掛載＋`disableMobileSimulatorTools`；09-16 雲端 session 接手／推送分支；09-17、09-25 帳號 skills/plugins 載入；09-30 `/resume` 可在桌面版接續同一對話。
- 已知問題新增：09-05 Windows Desktop 孤兒 Silo（#53247）、Function Hooks 提案（#91870）；09-27 子代理無限遞迴標 CRITICAL（#68619）；09-20 Plugin4Shell 跨 agent RCE（僅標題可用）。
- 09-04 排程抓料失敗，隔日補跑；同日 Anthropic、OpenAI、xAI 三家服務同步中斷（Wired、Mashable），三方未說明成因。
- 09-06 查證懸置 6 筆結案，結果見本節上方「2026-09-06 懸置查證備忘」。09-11 自建 benchmark「Benzi」（SWE-bench Verified 78.2%）為單一廠商榜單，未見第三方複測。
- 互動數單日最高：#36151（944 讚，09-04）、#2511（635 讚，09-11）。
- 原始條目見 [[entities/claude-code-archive#2026-09]]

### 2026-08 時段總結
- 08-01～08-05：v2.1.221 VS Code Focus view；v2.1.222 修補 worktree 隔離 session 可對主 checkout 下破壞性 git 指令；Claude API 新增 Inference Hooks（Enterprise beta）。
- 08-07～08-09：v2.1.224 新增 `claude self-hosted-runner`；跨 session 訊息互通（`ListAgents`＋`SendMessage`）經官方文件確認，#24798 轉 ✅。
- 08-10～08-14：官方宣布 08-14 起 auto 模式成為 Pro／Max／Team 新 session 預設、不再對分類器收費；v2.1.231 修 MCP OAuth 登入；v2.1.232 subagent forking 預設開啟。
- 08-17～08-22：v2.1.235 `spellcheck`；v2.1.237 修 gateway 下 prompt caching、新增 Concise 輸出風格；v2.1.238 `keybindingFlavor`；anthropic-sdk-python v1.0.0（⚠️ httpx2）；v2.1.239 成本估算計入資料常駐 1.1 倍。
- 08-23～08-27：Opus 5 簡單任務耗時異常，Claude Code 團隊回應是 effort 顯示方式調整；v2.1.245 修 glibc 2.44 當機；v2.1.247 新增 `SendFeedback` 工具。
- 08-29～08-30：v2.1.251 新增 PreModelSwitch／PostModelSwitch hook；SDK 的 files／skills 改 GA 介面；官方宣布 09-14 起週配額永久調高 25%、取消暫行 +50%。
- 本月 Anthropic Status 多起短暫事故均已解決；新增的已知問題與互動數見已知問題頁各組。
- 原始條目見 [[entities/claude-code-archive#2026-08]]

### 2026-07 時段總結
- 07-01：v2.1.197 Sonnet 5 成為預設模型（原生 1M context，促銷價後於 08-10 取消、$2/$10 永久化）；Enterprise Gateway 發布；Python SDK v0.115.0 支援 Managed Agents API（見 [[entities/managed-agents]]）。
- 07-08～07-09：Cowork 擴展到行動裝置與網頁版（Max 先行）；Reflect with Claude 測試版（Settings 使用模式儀表板）。
- 07-14～07-17：v2.1.210 工具摘要行即時計時；v2.1.212 ⚠️ `/fork` 改為複製對話至新背景 session，原同 session 子 agent 功能更名 `/subtask`，無過渡期。
- 07-20～07-23：v2.1.216 新增 `sandbox.filesystem.disabled`，並修補 Bash／Unicode 權限繞過；v2.1.217 表情符號 shortcode 自動完成（`emojiCompletionEnabled`）；Claude Security 終端機內掃描外掛 Beta（`/claude-security`）。
- 07-24～07-26：SDK 新增 stop reason `model_continue`；語音模式開放 Opus／Sonnet 選擇；官方證實 Claude 5 世代已移除逾 80% 的 Claude Code 系統提示詞。
- 07-25～07-31：v2.1.220 純可靠性版；Opus／Haiku／Fable 系列數起 Status 錯誤率事件均已解決；已知問題互動數持續更新（#826、#27302、#3412、#24798 等，現況見各已知問題節）。
- 原始條目見 [[entities/claude-code-archive#2026-07]]

### 2026-06 時段總結
- 06-21～06-22：v2.1.185 stream-stall 提示改為 20 秒觸發；官方部落格發布「七種控制層」框架；v2.1.186 新增 `claude mcp login/logout`、`--no-browser`。
- 06-22（續）：Extended Thinking 透明度問題社群揭露（HN 312 分，thinking blocks 加密簽章影響企業審計，詳見已知問題頁）。
- 06-24～06-25：v2.1.187 新增 `sandbox.credentials`（阻擋沙盒讀取憑證）與組織層級模型限制；v2.1.191 新增 `/rewind` 指令、修正 streaming 捲軸問題，SDK 同步支援 `client.system.message`。
- 06-29～06-30：v2.1.196 新增 org default model（見 [[topics/official-community-gap]]）；v2.1.197 初報 Sonnet 5（`/model` 選單先行出現，07-01 正式切換）。
- 06-29～06-30（續）：Explore subagent 固定用 Haiku 遭社群發現；Session 30 天自動刪除當時記為官方拒絕修復（issue #62476；後續 2026-12-25 查證：issue 仍 open，官方給了延長設定）；36Kr 報導背景任務升級傳聞，未經官方證實。
- 原始條目見 [[entities/claude-code-archive#2026-06]]

### 2026-05 時段總結
- 05-02～05-03：AGENTS.md 跨工具互操作缺口浮現（issue #6235，詳見已知問題頁）；GameMaker 正式啟用整合；macOS computer use 上線；社群工具 Governor、Caliber、Omar、graphify 等發布。
- 05-04～05-06：原始碼外洩 DMCA 風波擴大（詳見已知問題頁）；Cowork/Desktop 悄悄支援第三方 LLM；Claude Connectors 擴及創意軟體；Windows VS Code extension 全面故障（詳見「版本更新」）；Claude Security 進入公開 Beta（見 [[entities/claude-security]]）。
- 05-07～05-09：Managed Agents 重大更新（Dreaming、20 路子代理並行，見 [[entities/managed-agents]]）；SpaceX 算力合作提升速率上限（見 [[entities/pricing]]）；Windows IDE 擴充套件二度全面故障（詳見已知問題頁）。
- 05-10～05-12：Sandboxing 正式文件發布、CVE-2026-39861 沙箱逃逸公開並於 v2.1.64 修補（詳見已知問題頁）；CLAUDE.md candidate-context 架構遭社群發現（詳見「已知問題」）；Managed Agents 從研究預覽正式 GA。
- 05-13～05-17：Boris Cherny 揭露每晚子代理深度工作流；AI 生成應用安全掃描 90% 存在漏洞；多帳號架構合規邊界明確（見 [[entities/pricing]]）；Anthropic API 跨模型 500 錯誤中斷；「Claude Code at Scale」系列首篇（HN 203 分）。
- 05-19～05-22：Anthropic 收購 Stainless；沙箱第二個獨立繞過漏洞揭露（見 [[topics/ai-agent-safety]]）；`/simplify` 更名 `/code-review`；v2.1.148 緊急修復 Bash exit code 127（詳見「最新版本」）。
- 05-27～05-28：**Coordinator 模式**加入（多 worker 協調層）；Uber COO 確認生產力提升 25%；富士通策略合作；Cisco LLM Security Leaderboard 前十佔 8 席。
- 原始條目見 [[entities/claude-code-archive#2026-05]]

### 2026-04 時段總結
- 04-24～04-25：Anthropic 正式承認效能退步源於工程疏失（詳見已知問題頁）；Stop hooks 失效回報；CC-Canary 工具興起偵測效能漂移。
- 04-26～04-27：HERMES.md 計費 bug 曝光擴大媒體關注（詳見已知問題頁）；版本疑似靜默撤版；API 金鑰外洩經媒體報導（詳見「已知問題」）；Anthropic 測試 Bugcrawl（見 [[entities/bugcrawl]]）。
- 04-26～04-27（續）：Claude Research 架構部落格；pentest-ai-agents 釋出；社群工具 Claude Squad／mux0／agent-order。
- 04-28：v2.1.121（MCP `alwaysLoad`、`claude plugin prune`）；Runhouse 團隊股權收購；Managed Agents 加入跨會話記憶正式公告；Auto Compact 失效事件回報（詳見已知問題頁）。
- 04-29：官方發布 Champion Kit 企業推廣素材；社群工具 Cockpit／Harness／CodeThis／Claude Exporter 發布。
- 04-30：Claude Security 公開測試版推出（見 [[entities/claude-security]]）；GameMaker 整合公告；v2.1.124 系統提示更新；TypeScript SDK v0.92.0；Anthropic 定位「agentic AI 的 AWS」（Managed Agents + Persistent Memory 公測）。
- 2026-04（月）：Google 被指秘密開發競品。
- ~2026-03：效能退步開始，社群陸續察覺。
- 原始條目見 [[entities/claude-code-archive#2026-04]]

文中「已知問題頁」指 [[entities/claude-code-known-issues]]。
