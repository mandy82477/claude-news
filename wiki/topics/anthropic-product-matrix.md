---
page: "topics/anthropic-product-matrix"
kind: "topic"
status: "ongoing"
domain: "🛠️ 工具/功能"
last_updated: "2027-01-02"
last_news_update: "2026-12-11"
status_main: "ongoing"
days_since_news: 22
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 22
inbound_links: 4
attribution_count: 46
attribution_last: "2026-12-02"
top_source: "user-query"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "休眠"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Anthropic 產品 × 功能對照表

五個產品各能用哪些功能的對照表：欄是產品、列是功能，每一格附官方來源與查證日。

**狀態：** ongoing
**領域：** 🛠️ 工具/功能
**別名：** product matrix, 產品對照, product × feature
**開始日期：** 2026-10-23
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-11

> **最新動態**（2026-12-11）
> Claude Duet 結束候補名單，開放逾 150 個國家使用，**但 EEA、英國、瑞士暫不開放**（媒體報導，詳見 [[entities/claude-duet]]）；Enterprise 為 private beta、要洽業務，詳見 [[topics/anthropic-product-matrix#產品]]。

---

## 摘要

2026-10-23 依官方產品頁、說明中心與 Claude Code 文件逐格查證，建立這張對照表。官方導覽列把 Claude、Claude Code、Cowork、Duet、Tag 並列為產品，Cowork 卻已併入聊天介面，Claude Platform 又放在開發者選單，所以「哪個產品能用哪個功能」很難從官網一眼看出。這頁把它攤成一張表：欄是產品，列是功能，產品專屬功能與專用版另列。

最需要知道的三件事：Claude app 欄 15 項全部有官方寫明的狀態；Tag 與 Duet 有不少格只寫得出「用詞籠統」；Claude Platform 有一半功能官方文件完全沒提。

%% 2026-12-25：Duet 10 格方案由「美國 Pro／Max（候補名單）」改為 Pro／Max／Ultra／Team（官方方案頁），其中 6 格 preview 改 available（原本標 preview 只因候補名單）。 %%

## 官方自己的分法

claude.com 導覽列 Product 選單，2026-10-23 查證。

| 官方分組 | 成員 |
|---|---|
| Products | Claude、Claude Code、Claude Cowork、Claude Duet、Claude Tag |
| Specialized | Claude Security、Claude Science |
| Capabilities | Artifacts、Design、Connectors、Plugins、Skills |
| Extensions | Claude in Chrome、Claude for Google Workspace、Claude for Microsoft 365 |
| Models | Mythos（含 Fable）、Opus、Sonnet、Haiku |
| Developers › Build with | Claude Code、Claude Platform |

- **Claude Platform**：不在 Product 選單，放在 Developers 選單；本表仍列為一欄，因為它是另一條取得 Claude 能力的路。
- **Claude Cowork**：導覽列仍單列，但說明中心寫「Claude Cowork is now just Claude」，本表併入 Claude app 欄。
- **Docs、Slides、Dashboards、Motion**：導覽列沒有單列，說明中心把它們寫成 Artifacts 的範本；本表與 Artifacts、Design 合成「產出物」一段。

## 產品

| 產品 | 入口 | 誰起手 | 一句話 | 出處 |
|---|---|---|---|---|
| Claude app（網頁／桌面／手機／手錶） | 網頁、桌面、手機、Apple Watch（12-01 起） | 你下令；也可交出去跑完 | 對話為主；09-17 起同一個對話也能把任務交出去在雲端跑（原 Cowork） | [[entities/cowork]] |
| Claude Code | 終端機、IDE、桌面、網頁 | 你每句下令 | 互動寫程式為主；/goal 與雲端排程任務可讓它自己跑完 | [[entities/claude-code]] |
| Claude Tag | Slack 裡 @Claude | 你每句下令 | 公開 beta；在 Slack 頻道被 @ 就開工，也能設排程與監看 | [[entities/claude-tag]] |
| Claude Platform | API、SDK、Console | 你的程式呼叫 | 開發者用 API 把 Claude 接進自己的產品，另計費 | [[entities/managed-agents]] |
| Claude Duet | 獨立 app；電腦走網頁 | 它自己判斷 | 正式開放、免候補名單，逾 150 國；Pro／Max／Ultra／Team 已含（12-10 新增 Team）；主動攔待辦、每早簡報，發訊息前先問 | [[entities/claude-duet]] |

- **Claude app 的 Cowork**：官方導覽列仍單列 Cowork，但說明中心寫「Claude Cowork is now just Claude」，新介面沒有模式切換，任務在同一個對話裡交出去（[來源](https://support.claude.com/en/articles/15520349)）。
- **Claude Duet**：iOS／Android 獨立 app；原美國 Pro／Max／Ultra 候補名單制，12-10 結束候補、開放逾 150 國（The Decoder、SiliconANGLE、TechRadar 同日報導）；Team 已內建（12-10）；Enterprise 為 private beta、要洽業務，可用性依帳單國家（[官方方案頁](https://claude.com/pricing)，2026-12-25 查證）。
- **Claude app × Apple Watch**：12-01 起可直接用語音在 Apple Watch 上提問與對話，不必先拿出手機；方案與功能範圍未載（僅標題可用，[Help Center](https://support.claude.com/en/articles/12138966-release-notes)）。

## 對照表

每格依序是：狀態｜方案｜說明｜來源｜查證日｜來源種類。狀態的五種值見「怎麼讀這張表」。「方案」欄只標哪些方案拿得到這一格，**各方案的價格、額度與計費方式不在本表**，見 [[entities/pricing]]。

### Artifacts

- **分組：** 產出物
- **Claude app：** available｜Free／Pro／Max／Team／Enterprise｜網頁／桌面可建、改、分享；手機可建可看（管理指南逐列介面）｜[來源](https://support.claude.com/en/articles/16994751-artifacts-admin-guide-for-team-and-enterprise-plans)｜2026-10-23｜official
- **Claude Code：** available｜Pro／Max／Team／Enterprise｜把 session 產出發佈成 claude.ai 頁；需 /login｜[來源](https://code.claude.com/docs/en/artifacts)｜2026-10-23｜official
- **Claude Tag：** beta｜Team／Enterprise｜可在討論串貼出 claude.ai 託管頁，與 Claude Code 同款｜[來源](https://claude.com/docs/claude-tag/concepts/how-it-works)｜2026-10-23｜official
- **Claude Platform：** unknown｜—｜管理指南逐列介面未含 API；Platform 只有 Compliance API 讀 artifacts｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** unknown｜—｜管理指南逐列介面未含 Duet；Duet 說交回可編輯檔案，未稱 artifact｜[來源](https://claude.com/product/claude-duet)｜2026-10-23｜official
- **出處：** —

### Claude Design

- **分組：** 產出物
- **Claude app：** available｜Free／Pro／Max／Team／Enterprise｜10-08 脫離 beta；獨立站 12-14 關｜[來源](https://claude.com/resources/articles/dashboards-and-motion)｜2026-10-23｜official
- **Claude Code：** beta｜Pro／Max／Team／Enterprise｜/design 出 artboard；範本在 Claude Code 仍標 beta｜[來源](https://code.claude.com/docs/en/artifacts)｜2026-10-23｜official
- **Claude Tag：** vague｜Team／Enterprise｜Tag 能在討論串貼 claude.ai 託管頁（與 Claude Code 同款 artifact），官方未說能套此範本；原文：「A hosted page：A web page published on claude.ai」｜[來源](https://claude.com/docs/claude-tag/concepts/how-it-works)｜2026-10-23｜official
- **Claude Platform：** unknown｜—｜官方未提及｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** vague｜Pro／Max／Ultra／Team｜說明中心說成果以可編輯檔案交回（如簡報），未說是此範本；原文：「Bigger results come back as files you can review and edit」｜[來源](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)｜2026-10-23｜official
- **出處：** [[entities/claude-design]]

### Claude Docs

- **分組：** 產出物
- **Claude app：** available｜Free／Pro／Max／Team／Enterprise｜10-08 脫離 beta；Enterprise 10-15 起預設開｜[來源](https://claude.com/resources/articles/dashboards-and-motion)｜2026-10-23｜official
- **Claude Code：** beta｜Pro／Max／Team／Enterprise｜請 Claude 寫成 doc 即套 Docs 範本；範本 beta｜[來源](https://code.claude.com/docs/en/artifacts)｜2026-10-23｜official
- **Claude Tag：** vague｜Team／Enterprise｜Tag 能在討論串貼 claude.ai 託管頁（與 Claude Code 同款 artifact），官方未說能套此範本；原文：「A hosted page：A web page published on claude.ai」｜[來源](https://claude.com/docs/claude-tag/concepts/how-it-works)｜2026-10-23｜official
- **Claude Platform：** unknown｜—｜官方未提及｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** vague｜Pro／Max／Ultra／Team｜說明中心說成果以可編輯檔案交回（如簡報），未說是此範本；原文：「Bigger results come back as files you can review and edit」｜[來源](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)｜2026-10-23｜official
- **出處：** [[entities/claude-docs]]

### Claude Slides

- **分組：** 產出物
- **Claude app：** available｜Free／Pro／Max／Team／Enterprise｜可簡報、匯出 PPT／PDF、送 Google Slides｜[來源](https://claude.com/resources/articles/dashboards-and-motion)｜2026-10-23｜official
- **Claude Code：** beta｜Pro／Max／Team／Enterprise｜/slides 加簡述即建簡報；範本 beta｜[來源](https://code.claude.com/docs/en/artifacts)｜2026-10-23｜official
- **Claude Tag：** vague｜Team／Enterprise｜Tag 能在討論串貼 claude.ai 託管頁（與 Claude Code 同款 artifact），官方未說能套此範本；原文：「A hosted page：A web page published on claude.ai」｜[來源](https://claude.com/docs/claude-tag/concepts/how-it-works)｜2026-10-23｜official
- **Claude Platform：** unknown｜—｜官方未提及｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** vague｜Pro／Max／Ultra／Team｜說明中心說成果以可編輯檔案交回（如簡報），未說是此範本；原文：「Bigger results come back as files you can review and edit」｜[來源](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)｜2026-10-23｜official
- **出處：** [[entities/claude-slides]]

### Claude Dashboards

- **分組：** 產出物
- **Claude app：** available｜Pro／Max／Team／Enterprise｜11-11 轉正式版，更名 Claude Data；官方稱付費方案皆可用，Enterprise 11-20 起預設開（細節見 [[entities/claude-workspace-suite]]）｜[來源](https://claude.com/resources/articles/sheets-whiteboards-data)｜2026-11-11｜official
- **Claude Code：** vague｜Pro／Max／Team／Enterprise｜本站以非 Team 帳號在 Claude Code 列 artifact 範本有 Dashboard（2026-10-23 實測），官方文件未列；原文：「Ask Claude for a dashboard in any chat.」｜[來源](https://support.claude.com/en/articles/17454700-get-started-with-claude-dashboards)｜2026-10-23｜official
- **Claude Tag：** vague｜Team／Enterprise｜Tag 託管頁可做儀表板，未說是 Claude Dashboards 範本；原文：「A hosted page ... Dashboards, prototypes, reports」｜[來源](https://claude.com/docs/claude-tag/concepts/how-it-works)｜2026-10-23｜official
- **Claude Platform：** unknown｜—｜官方未提及｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** vague｜Pro／Max／Ultra／Team｜說明中心說會交回儀表板檔案，未說是 Claude Dashboards；原文：「such as a research brief, a financial model, a slide deck, or a dashboard」｜[來源](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)｜2026-10-23｜official
- **出處：** [[entities/claude-design]]

### Claude Motion

- **分組：** 產出物
- **Claude app：** beta｜Team／Enterprise｜訊息框打 /motion；Team 預設開、Enterprise 預設關｜[來源](https://support.claude.com/en/articles/17153992-what-are-artifacts)｜2026-10-23｜official
- **Claude Code：** vague｜Team／Enterprise｜管理指南列為 artifact 範本、Claude Code 文件未列，待 Team 帳號實測；原文：「Motion ... Team and Enterprise plans only」｜[來源](https://support.claude.com/en/articles/16994751-artifacts-admin-guide-for-team-and-enterprise-plans)｜2026-10-23｜official
- **Claude Tag：** vague｜Team／Enterprise｜Motion 與 Tag 都只開 Team／Enterprise；Tag 發同款 artifact，但文件未提 Motion；原文：「Motion ... Team and Enterprise plans only」｜[來源](https://support.claude.com/en/articles/16994751-artifacts-admin-guide-for-team-and-enterprise-plans)｜2026-10-23｜official
- **Claude Platform：** unknown｜—｜官方未提及｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** unknown｜—｜Motion 只開 Team／Enterprise；Duet 12-10 起含 Team，官方未說能否在 Duet 用｜[來源](https://claude.com/product/claude-duet)｜2026-10-23｜official
- **出處：** [[entities/claude-design]]

### Connectors（含 MCP）

- **分組：** Capabilities
- **Claude app：** available｜Free／Pro／Max／Team／Enterprise｜三端可用；本機 connector 只在桌面版｜[來源](https://support.claude.com/en/articles/15520349)｜2026-10-23｜official
- **Claude Code：** available｜Pro／Max／Team／Enterprise｜MCP server 與 claude.ai connectors 皆可｜[來源](https://code.claude.com/docs/en/mcp)｜2026-10-23｜official
- **Claude Tag：** beta｜Team／Enterprise｜管理員依頻道設的 Tag connectors；個人 connector 需允許｜[來源](https://claude.com/docs/claude-tag/overview)｜2026-10-23｜official
- **Claude Platform：** beta｜API（按量計費）｜Messages API 的 MCP connector 仍標 beta｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** available｜Pro／Max／Ultra／Team｜沿用 Claude app 已連的 app，稱 6,000+｜[來源](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)｜2026-10-23｜official
- **出處：** —

### Plugins

- **分組：** Capabilities
- **Claude app：** available｜Pro／Max／Team／Enterprise｜付費方案；網頁、桌面、Cowork；含本機 MCP 的只限桌面｜[來源](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)｜2026-10-23｜official
- **Claude Code：** available｜Pro／Max／Team／Enterprise｜/plugin 從 marketplace 安裝｜[來源](https://code.claude.com/docs/en/plugins)｜2026-10-23｜official
- **Claude Tag：** beta｜Team／Enterprise｜管理員依範圍設定 plugins 與 skills｜[來源](https://claude.com/docs/claude-tag/overview)｜2026-10-23｜official
- **Claude Platform：** unknown｜—｜API 側只有 Agent Skills，未提 plugins｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** available｜Pro／Max／Ultra／Team｜產品頁稱可用 6,000+ connectors 與 plugins｜[來源](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)｜2026-10-23｜official
- **出處：** [[entities/claude-skills]]

### Skills

- **分組：** Capabilities
- **Claude app：** available｜Free／Pro／Max／Team／Enterprise｜訂價頁全方案列 Skills｜[來源](https://claude.com/pricing)｜2026-10-23｜official
- **Claude Code：** available｜Pro／Max／Team／Enterprise｜自寫 skill 或內建 skill，/指令呼叫｜[來源](https://code.claude.com/docs/en/skills)｜2026-10-23｜official
- **Claude Tag：** beta｜Team／Enterprise｜頻道可用 skills 與指示調整行為｜[來源](https://claude.com/product/tag)｜2026-10-23｜official
- **Claude Platform：** beta｜API（按量計費）｜Agent Skills 需搭配 code execution 工具；說明中心標 beta｜[來源](https://support.claude.com/en/articles/12512180-use-skills-in-claude)｜2026-10-23｜official
- **Claude Duet：** available｜Pro／Max／Ultra／Team｜沿用 Claude app 的 skills｜[來源](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)｜2026-10-23｜official
- **出處：** [[entities/claude-skills]]

### Claude in Chrome

- **分組：** Extensions
- **Claude app：** available｜Pro／Max／Team／Enterprise｜從 Claude Desktop（對話、Cowork）驅動可用；Chrome 側邊欄本身仍 beta｜[來源](https://support.claude.com/en/articles/12012173-getting-started-with-claude-in-chrome)｜2026-10-23｜official
- **Claude Code：** available｜Pro／Max／Team／Enterprise｜claude --chrome；CLI 與 VS Code，需 /login｜[來源](https://code.claude.com/docs/en/chrome)｜2026-10-23｜official
- **Claude Tag：** unknown｜—｜官方未提及｜[來源](https://claude.com/docs/claude-tag/overview)｜2026-10-23｜official
- **Claude Platform：** unknown｜—｜API 有 browser use 工具，不是這個擴充｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** unknown｜—｜官方未提及｜[來源](https://claude.com/product/claude-duet)｜2026-10-23｜official
- **出處：** —

### Memory

- **分組：** 其他
- **Claude app：** available｜Free／Pro／Max／Team／Enterprise｜Free／Pro／Max 預設開；Team／Enterprise 由 Owner 決定；網頁、桌面、手機｜[來源](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)｜2026-10-23｜official
- **Claude Code：** available｜Pro／Max／Team／Enterprise｜CLAUDE.md 加 auto memory，跨 session｜[來源](https://code.claude.com/docs/en/memory)｜2026-10-23｜official
- **Claude Tag：** beta｜Team／Enterprise｜依頻道記筆記，公開頻道可存全工作區｜[來源](https://claude.com/docs/claude-tag/concepts/how-it-works)｜2026-10-23｜official
- **Claude Platform：** available｜API（按量計費）｜Memory tool，由開發者自管儲存｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** available｜Pro／Max／Ultra／Team｜沿用 Claude app 的記憶｜[來源](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)｜2026-10-23｜official
- **出處：** —

### Research

- **分組：** 其他
- **Claude app：** available｜Pro／Max／Team／Enterprise｜付費方案；網頁、桌面、手機（手機只搜網頁、不用 connectors）｜[來源](https://support.claude.com/en/articles/11088861-use-research-on-claude)｜2026-10-23｜official
- **Claude Code：** unknown｜—｜有內建 /deep-research workflow，非同一功能｜[來源](https://code.claude.com/docs/en/workflows)｜2026-10-23｜official
- **Claude Tag：** unknown｜—｜官方未提及｜[來源](https://claude.com/docs/claude-tag/overview)｜2026-10-23｜official
- **Claude Platform：** unknown｜—｜有 web search／web fetch 工具，非 Research 功能｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** unknown｜—｜官方未提及｜[來源](https://claude.com/product/claude-duet)｜2026-10-23｜official
- **出處：** —

### 語音

- **分組：** 其他
- **Claude app：** beta｜Free／Pro／Max／Team／Enterprise｜voice mode 全方案 beta，手機／桌面／網頁；訂價頁只列名稱｜[來源](https://support.claude.com/en/articles/11101966-use-voice-mode)｜2026-10-23｜official
- **Claude Code：** available｜Pro／Max／Team／Enterprise｜只有 /voice 語音輸入；說明中心明寫 voice mode 不在 Claude Code｜[來源](https://code.claude.com/docs/en/voice-dictation)｜2026-10-23｜official
- **Claude Tag：** unknown｜—｜官方未提及｜[來源](https://claude.com/docs/claude-tag/overview)｜2026-10-23｜official
- **Claude Platform：** unknown｜—｜官方未提及｜[來源](https://platform.claude.com/docs/en/build-with-claude/overview)｜2026-10-23｜official
- **Claude Duet：** available｜Pro／Max／Ultra／Team｜可用文字或語音傳訊｜[來源](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)｜2026-10-23｜official
- **出處：** —

### 背景／排程任務（含 Claude Code scheduled tasks，原 Routines）

- **分組：** 其他
- **Claude app：** available｜Pro／Max／Team／Enterprise（Team／Enterprise 雲端 beta）｜付費方案皆可；雲端跑、闔筆電照跑；Free 官方未列｜[來源](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)｜2026-10-23｜official
- **Claude Code：** preview｜Pro／Max／Team／Enterprise｜雲端排程任務研究預覽；可由排程、API、GitHub 事件觸發｜[來源](https://code.claude.com/docs/en/routines)｜2026-10-23｜official
- **Claude Tag：** beta｜Team／Enterprise｜routines：排程、監看頻道、追單一 PR｜[來源](https://claude.com/docs/claude-tag/users/proactivity)｜2026-10-23｜official
- **Claude Platform：** beta｜API（按量計費）｜Managed Agents 排程部署；/fire 端點不屬 Platform｜[來源](https://platform.claude.com/docs/en/managed-agents/overview)｜2026-10-23｜official
- **Claude Duet：** available｜Pro／Max／Ultra／Team｜你不在時持續工作，背景檢查算用量｜[來源](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)｜2026-10-23｜official
- **出處：** [[entities/managed-agents]]

### 電腦操作（computer use）

- **分組：** 其他
- **Claude app：** beta｜Pro／Max／Team／Enterprise（11-20 起 Team／Enterprise 加入 beta）｜需開著 Claude Desktop；網頁／手機經桌面版代操｜[來源](https://support.claude.com/en/articles/12138966-release-notes)｜2026-11-20｜official
- **Claude Code：** preview｜Pro／Max｜CLI 限 macOS；Desktop 支援 macOS／Windows；Team／Ent 不可｜[來源](https://code.claude.com/docs/en/computer-use)｜2026-10-23｜official
- **Claude Tag：** unknown｜—｜官方未提及｜[來源](https://claude.com/docs/claude-tag/overview)｜2026-10-23｜official
- **Claude Platform：** available｜API（按量計費）｜Claude API 正式；AWS／Bedrock／Foundry 為 beta｜[來源](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool)｜2026-10-23｜official
- **Claude Duet：** unknown｜—｜產品頁說在自己的雲端電腦上用你連的 app，未稱 computer use｜[來源](https://claude.com/product/claude-duet)｜2026-10-23｜official
- **出處：** —

## 只在一個產品裡

這些功能官方只列在一個產品裡，不佔對照表的列。

| 產品 | 功能 | 狀態 | 方案 | 出處 |
|---|---|---|---|---|
| Claude app | Claude for Google Workspace | beta | — | — |
| Claude app | Claude for Microsoft 365 | available | Pro／Max／Team／Enterprise | — |
| Claude Code | Claude Mods | available | Pro／Max／Team／Enterprise | [[entities/claude-mods]] |
| Claude Code | Code Review（GitHub App） | available | Team／Enterprise | [[entities/claude-code]] |
| Claude Code | /goal 與 dynamic workflows | available | Pro／Max／Team／Enterprise | [[topics/anthropic-agent-stack]] |
| Claude Platform | Managed Agents | beta | API（按量計費） | [[entities/managed-agents]] |

**細節**

- **Claude for Google Workspace**：Docs／Sheets／Slides 側欄外掛，不在 Claude app 視窗內｜[來源](https://claude.com/claude-for-google-workspace)｜2026-10-23｜official
- **Claude for Microsoft 365**：Excel／PPT／Word 正式，Outlook beta；在 Office 側欄｜[來源](https://claude.com/claude-for-microsoft-365)｜2026-10-23｜official
- **Claude Mods**：v2.1.287 起預設開；CLI、Desktop Code 分頁、VS Code｜[來源](https://code.claude.com/docs/en/plugins/mods/overview)｜2026-10-23｜official
- **Code Review（GitHub App）**：Owner 開啟後每個 PR 自動審；本機 /code-review 全方案｜[來源](https://code.claude.com/docs/en/code-review)｜2026-10-23｜official
- **/goal 與 dynamic workflows**：/goal 跑到條件成立；workflows 付費方案可用，Pro 需在 /config 開｜[來源](https://code.claude.com/docs/en/workflows)｜2026-10-23｜official
- **Managed Agents**：需 managed-agents-2026-04-01 beta header｜[來源](https://platform.claude.com/docs/en/managed-agents/overview)｜2026-10-23｜official

## 專用版

拿上面的產品與功能，重新包裝給特定對象。

| 專用版 | 官方分組 | 建在哪 | 模型 | 用到的功能 | 誰能用 | 出處 |
|---|---|---|---|---|---|---|
| Claude Security | Specialized | claude.ai 上的網頁 app；Claude Code 另有外掛 | 網頁 app 掃描用 Mythos（只在此）；外掛用 session 的模型 | Claude Code、Plugins、/goal 與 dynamic workflows | 網頁 app：Enterprise 公開 beta；外掛：Claude Code 使用者 beta | [[entities/claude-security]] |
| Claude Science | Specialized | 獨立桌面 app（macOS／Windows／Linux）；另在 Claude 網頁版與桌面版內開放中 | 用方案內的 Claude 模型，另接 NVIDIA BioNeMo 模型 | Skills、Connectors、Artifacts | Pro／Max／Team／Enterprise 公開 beta | [[entities/claude-science]] |
| Claude for Teachers | 官方不列為產品（Solutions 頁） | Claude app 上的免費方案 | 官方未說 | Skills、Connectors | 美國認證 K-12 教師免費 | [[entities/claude-for-teachers]] |
| Claude for Legal | 官方不列為產品（Solutions 頁） | 解決方案頁：Claude app、Claude for Microsoft 365、Claude Platform | 官方未說 | Plugins、Skills、Connectors、Claude for Microsoft 365 | 官方未說 | — |

**細節**

- **Claude Security**：外掛靠 dynamic workflows 編排多個 agent；網頁 app 另提供 API、webhook、MCP connector；訂價頁 Team 不含｜[來源](https://claude.com/product/claude-security) [外掛文件](https://code.claude.com/docs/en/claude-security)｜2026-10-23｜official
- **Claude Science**：運算跑本機、Slurm 叢集或 Modal；Team／Enterprise 需管理員開；「Artifacts」是官方的可溯源產出，未明說即 Claude Artifacts｜[來源](https://claude.com/product/claude-science)｜2026-10-23｜official
- **Claude Science 入口**：官方 release notes 稱正陸續進入 Claude 網頁版與桌面版｜[來源](https://support.claude.com/en/articles/12138966-release-notes)｜2026-12-04｜official
- **Claude for Teachers**：內建備課 skills，connector 有 Learning Commons、Coteach；2027-06-30 前註冊送一年｜[來源](https://claude.com/solutions/teachers)｜2026-10-23｜official
- **Claude for Legal**：名稱只出現在 GitHub 外掛連結與研討會標題；外掛涵蓋合約審閱、NDA 分流、合規｜[來源](https://claude.com/solutions/legal)｜2026-10-23｜official

## 怎麼讀這張表

- **出處欄只連專屬頁**：功能有自己的 wiki 頁（或頁面標頭明寫「含此功能」）才填；Artifacts、Connectors、Chrome、Memory、語音、電腦操作目前沒有專屬頁，出處為「—」，網站面板不放連結（2026-10-24 使用者裁決）。

- **available（可用）**：官方寫明正式可用。網站上是實心方塊，後接方案縮寫：全＝Free 起、付費＝Pro 起、T/E＝Team／Enterprise、P/M＝Pro／Max、P/M/U/T＝Pro／Max／Ultra／Team、API＝按量計費。
- **beta／preview（測試／研究預覽）**：官方標 beta 是實線框，研究預覽或候補名單是虛線框。
- **Duet 欄怎麼讀**：方案依[官方方案頁](https://claude.com/pricing)（2026-12-25 查證）：Pro／Max／Ultra／Team 含 Duet，Free 沒有，Enterprise 是 private beta、要洽業務；能不能用看帳單國家。各格的功能說明仍是 2026-10-23 查的。
- **no（官方明寫不支援）**：只用在官方文字明寫某產品不支援時，目前 75 格沒有任何一格。
- **vague（官方用詞籠統）**：功能的官方說明只寫「在 Claude 裡」「任何對話」，沒逐一列出介面；或產品文件只用文件、儀表板、託管頁這類泛稱，沒說是該功能。Claude app 欄照官方狀態標，其他用 Claude 帳號登入的產品（Claude Code、Tag、Duet）標這一態，說明欄抄原句。
- **unknown（官方未公開）**：官方有逐列介面而沒列這個產品，或完全沒有可判斷的文字。網站上是極淡的「·」，不等於不支援。
- **Claude Platform 為什麼不標 vague**：Platform 走 API key、另計費；說明中心寫 API key 登入時 skills 不同步，Claude Code 文件寫 API key 不能發 artifact，所以「在 Claude 裡」不延伸到 Platform。
- **欄的順序**：由左到右依「誰起手」排，是本站的解讀，不是官方分法。
- **Extensions 的讀法**：Chrome、Google Workspace、Microsoft 365 本身是入口，跑在瀏覽器或 Office、Google 應用裡，用 Claude 帳號登入；Claude app 欄代表「這個訂閱能用」，不是在 Claude app 視窗裡叫得出來。

## 未定項目

- **Claude Code × Dashboards**：本站以非 Team 帳號在 Claude Code 列 artifact 範本時看得到 Dashboard（2026-10-23 實測），官方文件只列 Slides、Design、Docs；等官方文件更新或更多帳號實測。
- **Claude Code × Motion**：管理指南列為 artifact 範本、限 Team／Enterprise，Claude Code 文件沒提；需要 Team 帳號實測。
- **Claude Duet × Motion**：Motion 只開 Team／Enterprise，Duet 12-10 起含 Team；官方沒寫 Team 帳號能不能在 Duet 用 Motion，維持未公開。
- **Claude Code × 語音**：Claude Code 有 /voice 語音輸入，說明中心另寫 voice mode（雙向對話）不在 Claude Code；本表把語音輸入算可用，兩者差別寫在格內。
- **Meetings、Sheets、Whiteboards 暫不入表**：官方文章只寫 Claude app 網頁、桌面、手機可用，未提其他產品（[來源](https://claude.com/resources/articles/sheets-whiteboards-data)，2026-11-28 查證），他產品欄無依據；見 [[entities/claude-workspace-suite]]、[[entities/claude-meetings]]
- **Claude app × 背景／排程任務的 Free 方案**：說明中心列付費方案，Free 沒寫；官方部落格曾說 Free「soon」。

## 相關實體

- [[entities/cowork]]：Claude app 與原 Cowork 的合併
- [[entities/claude-code]]、[[entities/claude-tag]]、[[entities/claude-duet]]、[[entities/managed-agents]]
- [[entities/claude-design]]（含 Dashboards、Motion）、[[entities/claude-workspace-suite]]、[[entities/claude-docs]]、[[entities/claude-slides]]
- [[entities/claude-skills]]、[[entities/claude-mods]]
- [[entities/claude-security]]、[[entities/claude-science]]、[[entities/claude-for-teachers]]
- 官方 agent 積木怎麼疊：[[topics/anthropic-agent-stack]]；功能熱度：[[feature-radar]]

## 時序

- **2026-12-01**：Claude app 新增 Apple Watch 入口，可直接用語音提問與對話；Help Center release notes 同日新增對應說明段。產品表入口欄更新。
- **2026-10-23**：建頁。逐格查證 75 格；說明中心有「哪裡可用」逐列段落的功能照段落填，只寫「在 Claude 裡」的標用詞籠統。同日更正：語音在 Claude app 為 beta（說明中心），Claude in Chrome 在 Claude app 為可用（只有 Chrome 側邊欄仍 beta），Skills 在 Platform 為 beta。
- **2026-11-11**：官方文章宣布 Dashboards 轉正式版、更名 Claude Data；Dashboards 列 Claude app 格由 beta 改 available。Whiteboards、Sheets（beta）與 Meetings（見 [[entities/claude-meetings]]）暫列下方「未定項目」節，未增列。
- **2026-11-20**：Help Center release notes 新增「Computer use (beta) for Team and Enterprise plans」段；電腦操作列 Claude app 格新增 Team／Enterprise（beta）。
