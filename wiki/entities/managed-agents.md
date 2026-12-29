---
page: "entities/managed-agents"
kind: "entity"
type: "feature"
status: "beta（所有 API 帳號預設可用，須帶 beta header）"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-25"
last_news_update: "2026-12-18"
status_main: "beta"
matrix_role: "功能"
days_since_news: 11
parent: "topics/anthropic-agent-stack"
children: "['entities/managed-agents-archive']"
page_role: "hub+child"
days_since_news_subtree: 11
inbound_links: 42
attribution_count: 18
attribution_last: "2026-12-18"
top_source: "github"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Managed Agents

**類型：** feature
**狀態：** beta（所有 API 帳號預設可用，須帶 beta header）
**領域：** 🛠️ 工具/功能
**對照角色：** 功能（Claude Platform 專屬）
**別名：** Anthropic Managed Agents, 受管代理
**上層：** [[topics/anthropic-agent-stack]]
**首次出現：** 2026-04-28
**最後更新：** 2026-12-25
**最後新聞更新：** 2026-12-18

> **最新動態**（2026-12-18）
> **MCP Tasks 進入 beta**：官方 Claude Changelog 12-14 公告，MCP 伺服器可把長呼叫當 MCP Task 執行最長 24 小時、agent 同時繼續工作並回覆訊息；建立 session 時設 `async_tools` 為 `{"type": "enabled"}` 即可啟用。

---

## 現況

Anthropic Managed Agents 是 Claude Platform 上的官方 agent 框架（[概覽文件](https://platform.claude.com/docs/en/managed-agents/overview)）：持久記憶（含 Dreaming 記憶整合）、20 路並行子代理、Outcomes 規格驗證、Proactive Workflows、企業自架沙箱。**狀態為 beta**（自 2026-05-11 起，所有 API 帳號預設可用，須帶 `managed-agents-2026-04-01` beta header）——各零件成熟度不一：只有 `/goal` 已達正式發布，Dreaming 與 Agent View 仍是 research preview（Dreaming 另需申請並帶 `dreaming-2026-04-21` header），Proactive Workflows 官方以 scheduled tasks（原 Routines，研究預覽；2026-10-23 官方查證改名，[文件](https://code.claude.com/docs/en/routines)）落地，Capability Curve 則是 Code w/ Claude 演講主題而非產品功能（見零件表，查證 2026-10-03）。Outcomes 讓規格文件成為執行時的強制依據（官方語「Specs become load-bearing」）。

**MCP Tasks 進入 beta（官方 Claude Changelog，2026-12-14 查證）**：MCP 伺服器現可把長呼叫當 MCP Task 執行，最長 24 小時，agent 同時繼續工作並回覆訊息；建立 session 時設 `async_tools` 為 `{"type": "enabled"}` 即可啟用（[官方公告](https://claude.com/changelog/mcp-tasks-on-claude-managed-agents)）；與出貨 build 裡的候選旗標 `CLAUDE_CODE_DISABLE_MCP_TASKS`（首見 2.1.317）名稱吻合，見 [[topics/claude-code-experimental]]。

2026-05-22 之後多筆為 SDK 版號擴充，多數官方 changelog 未列細節；到 12-14 才有下一個新零件 MCP Tasks（見上段）。2026-12-01 的 v2.16.0／sdk-v1.16.0 新增 Amazon Bedrock 支援；Claude Help Center release notes（2026-12-04 查）確認 Bedrock 客戶（支援地區）現可在 beta 中執行 Managed Agents，呼應上述 SDK 新增，具體操作介面仍未載。2026-09-11 的 anthropic-sdk-python v1.5.0 首度列出具體項目——新增 auto mode 工具權限設定；2026-09-15 的 v1.6.0 再擴充同一功能線，原文同樣截斷。2026-10-09 的 anthropic-sdk-python v1.13.0／anthropic-sdk-typescript sdk-v0.133.0 新增 workflows、多代理設定（multiagent configuration）與 thread 狀態過濾三項型別支援，官方 changelog 僅列項目名稱，具體可操作的 API 用法與對應產品介面（是否即「各零件現在到哪」表中的 Proactive Workflows）仍待官方文件補充。獨立第三方生產環境回饋至今為零——本頁引用到的兩則使用案例，一則用的是自組架構、一則來自 Claude Code 創始人。

**agent 專屬短期憑證（Workload Authorization Grant，2026-12-08）**：從 vault 核發各 agent 專屬的短期憑證連 MCP 伺服器，不必存放 API 金鑰（[官方文](https://claude.com/blog/workload-authorization-grant)，2026-12-25 查證）。Managed Agents 為 private beta，須填表申請；Claude Tag 為 public beta，由管理員開啟（[changelog](https://claude.com/changelog/workload-authorization-grant-beta)）。

---

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥 |
| 試用價值 | ⚡ 有條件推薦 |
| 最適合 | 要跑數小時以上、跨 session 保留狀態的工作流；需要資料不出境（自架沙箱） |
| 不適合 | 單次 30 分鐘內做得完、或不需保留跨 session 狀態的任務——`/goal` 就夠 |

> 跨功能的熱度對比見 [[feature-radar]]；跟其他官方 agent 形態怎麼挑、八塊積木各自為什麼出，見上層 [[topics/anthropic-agent-stack]]。

**為什麼只剩 🔥**：2026-09-26 覆核時連續四週沒有相關報導，再降一格。09-05 已先降到 🔥🔥：當時近四週（08-09～09-06）只被提到兩天，一次是 SDK 版號、一次是別人拿它當對照組，沒有任何正向採用回報。
%% 維運備忘：2026-09-05 頁面健檢一次性下修。量測：python scripts/news_mentions.py --since 4w --any "Managed Agents" "受管代理" → 命中 08-20（版號無細節）、09-03（負向對照）。現行「連續 4 週零命中 −1 格」對本頁降 0 格，故為編輯判斷；上限式判準是否成法見 docs/page-audits/ledger.md 待裁決。feature-radar L226 已同步。%%

- **社群負向對照（2026-10-21）**：Show HN Omnara（Hacker News，98 分，4 個來源同日報導）自稱是 Managed Agents 的開源替代方案；證據等級：單一自述＋互動數字，尚無第三方測試數據。

---

## 怎麼計費

- **依模型 token 牌價**（快取乘數適用；session 內 web search 另計 $10／1,000 次；`inference_geo: "us"` 1.1×）＋ session runtime **$0.08／session-hour**（只計 `running` 狀態，取代 container-hour）。
- **計費例外與算例**：不適用 Batch 折扣與 partner 雲端平台；官方算例 Opus 5 跑 1 小時、50k 輸入／15k 輸出 ≈ **$0.705**（[定價文件](https://platform.claude.com/docs/en/about-claude/pricing#claude-managed-agents-pricing)，2026-09-06 查證）。

---

## 接下來看什麼

- **等哪個訊號**：Agent View 從研究預覽升格、scheduled tasks（原 Routines）脫離研究預覽、出現第一則獨立生產環境回饋。三者任一發生，本頁的零件表與熱度就會變。
- **你的選項**：(a) 什麼都不做，先用 `/goal` 把單 session 的完成條件立起來；(b) 只在需要資料不出境時評估自架沙箱；(c) 想要跨 session 記憶又不想綁平台，先看社群自組架構——但目前唯一的成本數字未附方法。

---

## 各零件現在到哪

資料截至 2026-09-06（狀態每週複查，以 [[feature-radar]] 為準）。

| 功能 | 說明 | 狀態 |
|------|------|------|
| 持久記憶（Memory） | 跨 session 保留 agent 知識與狀態 | 公開測試 |
| Dreaming | 任務間隙自動整理記憶，類似睡眠記憶鞏固 | 研究預覽 |
| 20 路並行子代理 | 最高 20 個子代理同時執行 | 公開測試 |
| Outcomes 規格驗證 | Agent 自我驗證輸出是否符合規格文件 | 公開測試 |
| Agent View | 統一面板管理所有並行 session 即時狀態（`claude agents`） | 研究預覽 |
| `/goal` 指令 | fire-and-forget 自動化，小型快速模型驗證完成條件 | 正式發布（v2.1.139） |
| Proactive Workflows | 官方工作坊以 scheduled tasks（原 Routines）實作排程／API／GitHub 事件觸發的雲端 Claude Code（查證 2026-10-03，細節見下） | 公告｜研究預覽 |
| Capability Curve | Code w/ Claude 2026（2026-05-06）Alex Albert 演講主題，非可操作的產品功能（查證 2026-10-03，細節見下） | 演講主題 |
| MCP Tasks | MCP 伺服器把長呼叫當背景任務執行，最長 24 小時，agent 同時繼續工作（查證 2026-12-14） | 公開測試 |

- **Proactive Workflows**：官方「proactive agent workflow」工作坊（[session](https://claude.com/code-with-claude/session/tyo-proactive-agent-workflow)）以 Routines（現稱 scheduled tasks）實作：存好 prompt、repo 與 connector 的雲端 Claude Code 設定，由排程、API 呼叫或 GitHub 事件（PR、release）觸發，筆電關機也能跑。
- Proactive Workflows 可用方案與命名：Pro／Max／Team／Enterprise 可用（[scheduled tasks 文件](https://code.claude.com/docs/en/routines)，查證 2026-10-03）；官方文件未見以 Proactive Workflows 命名的獨立產品頁。
- 命名更正（2026-10-23 官方查證）：官方已改稱 scheduled tasks（原 Routines），routines 只留在網址、/routines 別名、API 路徑與組織設定開關。
- **Capability Curve**：Code w/ Claude 2026（2026-05-06 舊金山）Alex Albert 的演講主題：frontier 模型持續進步，曲線往哪走、對建構者代表什麼（[官方 session 頁](https://claude.com/code-with-claude/session/sf-the-capability-curve)，查證 2026-10-03）。
- Capability Curve 官方頁僅有演講介紹，未載評估指標或任務分類，非可操作的產品功能。
| 自架沙箱（Self-hosted Sandboxes） | 企業在自有基礎設施執行 agent 工作流，資料不出境 | 公開測試 |
| MCP 隧道（MCP Tunnels） | 私有 MCP 伺服器安全連接 Claude Code，無需暴露公網 | 公開測試 |


---

## 相關議題
- [[entities/claude-code]]（Managed Agents 整合於 Claude Code 工作流；SDK 版本流水與已知問題住該頁）
- [[topics/coding-workflow-guide]]（`/goal`、驗證階梯與內建 subagent 的實際用法）
- [[topics/official-community-gap]]（官方對應程度與社群缺口對照）
- [[topics/community-tech-patterns]]（社群工具 Dreamer 採用類似理念，早於官方功能出現）
- [[entities/pricing]]（訂閱配額與 Agent SDK 計費規則）

## 參考來源

- [[news/2026-07-17]]
- [[news/2026-04-28]]
- [[news/2026-04-30]]
- [[news/2026-05-07]]
- [[news/2026-05-11]]
- [[news/2026-05-12]]
- [[news/2026-05-13]]
- [[news/2026-05-19]]
- [[news/2026-05-16]]
- [Ars Technica 報導](https://arstechnica.com/ai/2026/05/anthropics-claude-can-now-dream-sort-of/)
- [官方總覽文件](https://platform.claude.com/docs/en/managed-agents/overview)（2026-09-06 查證）
- [官方定價文件](https://platform.claude.com/docs/en/about-claude/pricing#claude-managed-agents-pricing)（2026-09-06 查證）
- [官方 Dreaming 文件](https://platform.claude.com/docs/en/managed-agents/dreams)（2026-09-06 查證）
- [官方自架沙箱文件](https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes)（2026-09-06 查證）

## 歷史記錄

| 日期 | 事件 |
|------|------|
| 2026-12-14 | 官方公告 MCP Tasks 進入 Managed Agents beta：MCP 伺服器可把長呼叫當背景任務跑最長 24 小時，agent 同時繼續工作（細節見上方現況，[來源](https://claude.com/changelog/mcp-tasks-on-claude-managed-agents)）。 |
| 2026-12-09 | Help Net Security、Unite.AI、Superpower Daily 等三家媒體報導 Anthropic beta 測試讓每個 agent 有專屬身分憑證，僅標題可用。**後續（12-25）**：官方已載，見「現況」。 |
| 2026-12-04 | Help Center release notes 確認 Amazon Bedrock 客戶（支援地區）現可在 beta 中執行 Claude Managed Agents（[release notes](https://support.claude.com/en/articles/12138966-release-notes)）。 |
| 2026-12-01 | **SDK v2.16.0／sdk-v1.16.0** 新增 Amazon Bedrock 支援；另增 `storage_not_ready` 錯誤碼與 `maxConcurrentCalls`（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.16.0)）|
| 2026-11-12 | 官方宣布完整自架 Managed Agents（private beta）：自架範圍從先前的自架沙箱擴及 harness、憑證與 session 歷史（[官方說明](https://claude.com/resources/articles/self-hosted-claude-managed-agents)（2026-11-12 發布，2026-11-28 查證））|
| 2026-10-23 | 官方查證：Routines 已改名 scheduled tasks，狀態仍為研究預覽；routines 僅留於網址、別名、API 路徑（[來源](https://code.claude.com/docs/en/routines)） |
| 2026-10-15 | **anthropic-sdk-python v1.14.0** 新增 Managed Agents 的 `execution_identity`，用法未載（TS vertex-sdk v0.21.0 同步，見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.14.0)）|
| 2026-10-09 | **anthropic-sdk-python v1.13.0** 新增 Managed Agents 的 workflows、多代理設定與 thread 過濾型別，用法未載（TS SDK 同步，見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.13.0)）|
| 2026-09-15 | **anthropic-sdk-python v1.6.0** 再擴充 auto mode 工具權限功能，原文截斷、範圍未知（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.6.0)）|
| 2026-09-11 | **anthropic-sdk-python v1.5.0** 新增 Managed Agents auto mode 工具權限設定，changelog 首度列出具體項目（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v1.5.0)）|
| 2026-09-03 | Reddit 貼文宣稱自建開源 agent 框架以同一模型達同準度、成本低最多 75%，未附測試方法與資料集（[原文](https://www.reddit.com/r/LocalLLaMA/comments/1w65ise/we_built_an_opensource_modelneutral_agent_harness/)）|
| 2026-08-19 | **anthropic-sdk-python v0.125.0** 新增 managed agents 的 web search 設定相關功能，官方 changelog 未列出具體項目（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.125.0)）|
| 2026-07-22 | **anthropic-sdk-python v0.118.0** 新增三項 Managed Agents 支援：model effort、初始 session events、threads 增量串流（[Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.118.0)，09-13 查證）|
| 2026-07-16 | **anthropic-sdk-python v0.117.0** 新增「api: add support for dreaming」，即 Dreaming 記憶整合 API（官方 dreams 文件確認，見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.117.0)）|
| 2026-07-01 | **anthropic-sdk-python v0.115.0** 新增 Managed Agents API 支援，開發者可透過官方 SDK 直接操作（見 [Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.115.0)）|

### 2026-05 時段總結
- 「Code with Claude」大會宣布重大更新：Dreaming 記憶整合、20 路子代理並行、Outcomes 規格驗證（05-06）；SDK 雙線原生支援（05-07）；正式發布升格（05-11）；Agent View 與 `/goal` 指令上線（05-12）
- 自架沙箱與 MCP 隧道上線（05-19）；Proactive Workflows／Capability Curve 公告（05-18）；自架沙箱完整參考文件（05-22）；Boris Cherny 公開每晚數千子代理工作流（05-13）
- 原始條目見 [[entities/managed-agents-archive#2026-05]]

### 2026-04 時段總結
- 04-28 首次宣布跨會話記憶功能；04-30 公開測試版推出，定位「agentic AI 的 AWS」
- 原始條目見 [[entities/managed-agents-archive#2026-04]]

**懸置細節**

