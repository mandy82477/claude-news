---
page: "entities/claude-skills"
kind: "entity"
type: "feature"
status: "active"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-19"
last_news_update: "2026-12-19"
status_main: "active"
matrix_role: "功能"
days_since_news: 14
parent: null
children: "['entities/claude-skills-archive']"
page_role: "hub"
days_since_news_subtree: 14
inbound_links: 12
attribution_count: 22
attribution_last: "2026-12-18"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Skills

**類型：** feature
**狀態：** active
**領域：** 🛠️ 工具/功能
**對照角色：** 功能（Capabilities；含 Plugins）
**首次出現：** 2026-04-27
**最後更新：** 2026-12-19
**最後新聞更新：** 2026-12-19

> **最新動態**（2026-12-19）
> MCP 伺服器技能隨 Claude Code v2.1.353 轉正式發布，脫離 beta（`/` 選單 `server:skill`）。

---

## 現況

**2026-10-22：** Anthropic 將 Agent Skills 開放標準捐贈給 Linux 基金會旗下新成立的 Agentic AI Foundation（AAIF）（官方頁標 10-22，本站 10-23 收錄；2026-10-25 查），治理權由官方單方轉移至該基金會；官方稱逾 70 個平台已整合此標準。已在用 Skills 格式的團隊可留意治理權轉移後的版本相容性是否受影響。

Anthropic 目前把 Skills 定位為官方六大「控制層」之一：把常用工作流程（如程式碼審查、安全審計、前端設計）封裝成描述文件，Claude 依語意自動判斷何時載入執行，使用者不需手動下指令；**但 2026-07-19（v2.1.215）起 `/verify` 與 `/code-review` 兩項技能改為例外**，不再自動觸發，須使用者手動呼叫指令才會執行（詳見下方「官方 Skills 生態一覽」）。2026-06-21 官方部落格《七種指令傳遞方法》正式將其納入決策框架，釐清 Skills 與 CLAUDE.md、rules、subagents、hooks、output styles、system prompt append 之間的定位差異。

官方近期最大手筆是 2026-05-24 發布的「31 個小企業 Skills」技能包，首日下載達 38.2 萬次，顯示 Skills 生態已從工程師專屬工具擴張至一般商業使用者；2026-06-05 官方部落格《Lessons from building Claude Code: How we use skills》進一步公開內部數百個 Skills 的實戰心得（什麼值得做成 skill、如何結構化、何時分享），是目前最權威的官方 Skills 設計指南。**官方已有正式市集**（`claude-plugins-official`／`claude-plugins-community`，2026-08-08 查證官方文件更正，詳見下方「官方 Skills 生態一覽」）；現有的技能發現與安裝介面（如 Claudinho）仍是第三方工具，創作者變現機制也仍缺，自製 skill 只能免費開源分享（見下方第三方生態動態）。

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥🔥🔥🔥 |
| 試用價值 | ✅ 廣泛採用 |
| 最適合 | 想把重複工作流程封裝成可重用單元的 Claude Code 重度使用者、需要跨專案共用架構護欄／審查規範的團隊 |
| 不適合 | 只需簡單問答、不需要重複工作流程的輕量使用者（skill 即使不觸發也會佔用額外 token，見「注意事項」） |

> 詳細最新熱度見 [[feature-radar]]

## 使用指南

最小可用範例：在專案內建立 `.claude/skills/<skill-name>/SKILL.md`，用 frontmatter 描述 skill 用途，Claude 會依描述語意判斷何時自動載入。

```markdown
---
name: code-review-checklist
description: 在 PR 或 diff review 前，依團隊規範檢查命名、測試覆蓋率與安全疑慮
---

# Code Review Checklist

1. 檢查函式命名是否符合專案慣例
2. 確認新增邏輯有對應測試
3. 掃描是否引入明文密鑰或不安全的字串拼接
```

將此目錄提交進 repo（`.claude/skills/`），任何人 clone 專案後 Claude Code 會自動載入，達到架構護欄效果（社群實測案例見 2026-05-20）。也可搭配 `--safe-mode` 旗標（v2.1.169 起）在排查問題時一鍵停用所有 skills、hooks、MCP 等客製化設定。

Skills／plugins 的載入路徑依 session 類型而異：雲端 session 讀 claude.ai 帳號設定（2026-09-17 官方文件）；本機與 SSH session 原讀本機路徑，2026-09-25 官方文件新增說明兩者現在也會自動載入帳號已啟用的 skills 與 plugins。桌面版的 plugin 瀏覽器僅本機可用、雲端 session 不可用，經桌面應用安裝的 plugin 也不會同步到雲端 session（詳見 [[entities/claude-code-features]]「桌面版文件時序」）。

## 官方 Skills 生態一覽

| 面向 | 內容 | 日期 |
|------|------|------|
| 平台支援 | MCP 伺服器可提供技能（v2.1.332 beta → v2.1.353 正式發布），`/` 選單顯示 `server:skill`；機制與限制見 [[entities/claude-code-features#核心功能]] | 2026-12-18（轉正式發布） |
| 機制本身 | 可重複使用的任務封裝單元，Claude 依描述語意自動觸發，無需手動呼叫；採「漸進式揭露」三層架構（啟動只讀名稱+簡述，命中後才載入完整內容），兼顧 token 效率與觸發準確度 | 官方設計揭露 2026-05-31 |
| 官方 skills bundle | 新增 `academy-guide`（08-18 以 `claude-academy-guide` 新增、08-19 改名）、`discernment-nudge`；官方 repo 未附說明，用途待補 | 2026-08-19（改名） |
| | 官方核心 11 個 Skills（代碼審查、安全審計、前端設計等），首見於社群移植而非官方公告本身 | 2026-04-27（移植事件） |
| | 官方發布「31 個小企業 Skills」技能包，首日下載 38.2 萬次 | 2026-05-24 |
| | Claude for Teachers 教學技能庫（美國認證 K-12 教師專用），詳見 [[entities/claude-for-teachers]] | 2026-07-15 |
| 平台支援 | 本機／SSH session 起自動載入 claude.ai 帳號已啟用的 skills／plugins；桌面版 plugin 瀏覽器不含雲端 session，桌面裝的 plugin 不同步雲端 | 2026-09-25 |
| | security-guidance plugin 全面開放給所有 Claude Code 用戶（非僅 Enterprise），寫碼時即時偵測漏洞——首次將企業安全功能下放一般開發者工作流 | 2026-05-27 |
| | v2.1.169 新增 `--safe-mode` 旗標／`CLAUDE_CODE_SAFE_MODE` 環境變數，一鍵停用含 skills 在內的所有客製化設定 | 2026-06-09 |
| | v2.1.178：Skills 在巢狀子 Agent 中可正常運作（搭配新版 `Tool(param:value)` permission 語法） | 2026-06-16 |
| 官方設計指南 | 《Lessons from building Claude Code: How we use skills》——內部數百個 Skills 的實戰心得 | 2026-06-05 |
| | 《七種指令傳遞方法》——Skills 與 CLAUDE.md/rules/subagents/hooks/output styles/system prompt append 六層控制的定位框架 | 2026-06-21 |
| 分享／同步機制 | Plugins API 正式發布：Enterprise 管理員可程式化列出組織外掛、發布新外掛與版本、選擇成員取得的版本、設定使用權限 | 2026-12-14 |
| 分享／同步機制 | 可用既有 Claude 帳號登入或註冊支援的 plugins，免另建帳號（beta，僅限帳號建立與登入） | 2026-12-16 |
| 分享／同步機制 | Apple 推出官方 Xcode plugin 加入 Claude Code 外掛市集，累積達 317 款（FourWeekMBA 報導，無官方公告連結） | 2026-11-09 |
| | Agent Skills 標準捐贈給新成立的 Agentic AI Foundation（AAIF），治理權轉移；逾 70 平台已整合 | 2026-10-22 |
| | Google News 轉述 Claude Marketplace 上線，逾 2,000 個 connector／plugin，無官方公告連結；企業合作面見 [[topics/anthropic-business]] | 2026-09-27 |
| | 文件索引新增 22 頁、移除 9 頁，新增自架市集／plugin 開發文件（僅標題可用，內容未載） | 2026-09-25 |
| | Anthropic 開放 Claude Plugins 目錄自助提交入口，開發者可自行送件上架（Unite.AI 報導，僅標題可用，送審流程與審核標準未載） | 2026-09-25 |
| | ✅ **已有官方市集**（2026-08-08 查證）：`claude-plugins-official`（官方策展）與 `claude-plugins-community`（第三方送審）；**創作者變現機制仍缺** | 市集已就位；變現無官方時程 |
| | Enterprise 方案可開啟 skill／plugin 安全掃描（beta），第三方 skill／plugin 上傳或編輯時自動檢查惡意內容 | 2026-08-06 |
| 行為變更 | v2.1.215：`/verify`、`/code-review` 兩項官方技能改為須手動呼叫，不再自動觸發；詳見 [[entities/claude-code]] 版本表 | 2026-07-19 |

**表格細節**
- **官方 skills bundle**：`claude-academy-guide` 於 2026-08-19 改名為 `academy-guide`，原名同步移除。
- **官方市集**：`claude-plugins-official` 由 Anthropic 策展，首次互動啟動時自動註冊；`claude-plugins-community` 為第三方送審後上架，需自行 `/plugin marketplace add`。
- **官方市集（續）**：目錄另可於 [claude.com/plugins](https://claude.com/plugins) 瀏覽，送審有自動驗證與安全篩查。
- **行為變更**：v2.1.215 起該兩項技能須使用者顯式呼叫、無過渡期即刻生效，與「機制本身」列「依描述語意自動觸發」的通則形成例外；依賴自動驗證／審查的既有工作流需改為顯式呼叫。

## 第三方生態動態

- **OpenCode-power-pack**：2026-04-27 移植 Anthropic 官方 11 個 skills 至 OpenCode，打破官方插件僅限 Claude Code 環境的相容性限制，詳見 [[entities/opencode]]
- **Claudinho**：2026-06-03 上線的 Claude Skills 探索與安裝介面，鎖定非技術用戶「技能難以發現、難以評估價值」的痛點；為第三方工具，非官方產物
- **創作者變現缺口**：2026-05-20 社群開發者指出 Anthropic 建立了 skill runtime 卻無創作者變現機制，自製 skill 只能免費開源分享，無法商業化（推論：這是官方生態目前最明顯的結構性缺口之一）
- **第三方索引工具揭露生態規模統計（訊號待驗）**：SkillWorks（非官方）2026-08-23 揭露其重建後（08-22）索引規模：503,570 筆 listings、392,227 個 skills、80,636 個 subagents、23,442 個 plugins、7,265 個 marketplaces，另有 48,190 個 skill 無法載入
  - 來源：skillworks.kynth.studio；Hacker News 討論僅 2 分，互動偏低；數字未經官方或獨立驗證，僅供讀者對生態規模量級參考，不代表已查證事實。
- **The New Stack 報導的 20 萬 token skill 已確認並修復**（查證日 2026-09-20）
  - 該 skill 是協助開發者串接 Anthropic API 的官方 skill，載入一次耗費逾 20 萬 token。
  - 這與本頁「漸進式揭露三層架構」的設計初衷相牴觸——**屬機制未生效，不是理論缺陷**。
  - 已於 v2.1.234（2026-08-17）改為隨需載入參考文件，初始 context 成本降到約 25,000 token（降幅逾 85.7%）。

## 相關議題

- [[topics/coding-workflow-guide]] — 開發流程各階段官方怎麼做、社群補了什麼、哪裡還沒有答案（含 skill 選用的實戰對照）

- [[topics/community-skills#慣例與地雷]]（skill 設計模式、踩坑經驗與社群自製 skill 案例——如何寫 skill、何時該封裝等一手心得皆記錄於該頁，本頁不重複收錄）
- [[entities/claude-code]]（Skills 為六大控制層之一；版本更新與已知問題見該頁版本表）
- [[entities/opencode]]（OpenCode-power-pack 移植官方 skills 案例）
- [[entities/claude-for-teachers]]（教學技能庫）
- [[topics/official-community-gap]]（Skills 透明度缺口——`ask_user_input_v0` 靜默限制問題與 subagent 意外衍生行為，反映官方「自動完成優先」設計哲學與開發者「透明可控」期望的落差）

## 參考來源

- [Claude Changelog: Plugins API is now generally available](https://claude.com/changelog/plugins-api-is-generally-available)（2026-12-14）
- [Claude Changelog: Sign in to plugins with your Claude account](https://claude.com/changelog/sign-in-with-claude-is-now-available)（2026-12-16）
- [Anthropic Adds Skills Over MCP To Claude And Claude Code Beta](https://news.google.com/rss/articles/CBMilgFBVV95cUxQb0Nyejl6UC03emxVZ21EQmdVbVo5aFBRSHRtMEk2cXZBSkdDOWMyRUZZWm9ZWmU3ampwQ0VzbmFmQnlWWFFwQWZCeU1PdGJDV3RkZU1acEUzU1pKeTZ3cTBnRGVscWU1SW9HdmUtVldzOHYwSlQyZFRXb0RabkNwY1c5aS1yd1U2cVpTdG5yTk9fWlVfaHc?oc=5)（Dataconomy，2026-11-26）
- [Apple's Xcode Plugin Joins Claude Code's 317-Plugin Lineup](https://news.google.com/rss/articles/CBMijAFBVV95cUxNOFp0THNwNVNHTXNOeko5aDRjdjRWTjlFZ29odVpwNEJuR3p1dW1XeUdFd2pkeHhKbFJhbXRGT0tfUzZoUnJBWGd2UnBDSGkyaFhTQ3JHWHB2Q3FfLUthOVZUdTg5UmZvY0loZ3lYRTVUVkIweEZrc2FEeVJRMTFwTEMxUFJSSm9RT04yOQ?oc=5)（FourWeekMBA，2026-11-09，無官方公告連結）
- [Anthropic Blog: Donating Agent Skills to the Agentic AI Foundation](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)（2026-10-22）
- [Anthropic Blog: Lessons from building Claude Code: How we use skills](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills)（2026-06-05）
- [Anthropic Blog: The seven methods for delivering instructions](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more)（2026-06-21）
- [OpenCode-power-pack – Claude Code skills ported to OpenCode](https://github.com/waybarrios/opencode-power-pack)（2026-04-27）
- [Claude Code v2.1.169 Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.169)（2026-06-09）
- [Claude Code v2.1.178 Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.178)（2026-06-16）
- [Show HN: Claudinho — Find and Install Claude Skills](https://www.claudinho.xyz/)（2026-06-03）
- [[news/2026-04-27]]、[[news/2026-05-17]]、[[news/2026-05-20]]、[[news/2026-05-24]]、[[news/2026-05-27]]、[[news/2026-05-31]]
- [[news/2026-06-05]]、[[news/2026-06-09]]、[[news/2026-06-16]]、[[news/2026-06-21]]、[[news/2026-07-15]]、[[news/2026-08-18]]、[[news/2026-08-19]]
- [[news/2026-09-25]]

## 歷史記錄

| 日期 | 事件 |
|------|------|
| 2026-12-18 | MCP 伺服器技能隨 v2.1.353 轉正式發布，脫離 beta |
| 2026-12-16 | 可用既有 Claude 帳號登入或註冊支援的 plugins，免另建帳號（beta） |
| 2026-12-14 | Plugins API 正式發布：Enterprise 管理員可程式化列出、發布、選版本、設定使用權限 |
| 2026-11-25 | MCP 伺服器可提供技能（beta，v2.1.332），`/` 選單顯示 `server:skill`；TechRepublic 等至少 4 家媒體 11-25／26 跟進報導 |
| 2026-11-09 | Apple 推出官方 Xcode plugin，加入 Claude Code 外掛市集，累積達 317 款（FourWeekMBA，無官方公告連結） |
| 2026-10-22 | Agent Skills 捐贈給新成立的 Agentic AI Foundation（AAIF），治理權轉移；逾 70 個平台已整合此標準 |
| 2026-09-26 | Anthropic 開放 Claude Plugins 目錄自助提交入口，開發者可自行送件上架（Unite.AI，僅標題可用） |
| 2026-09-25 | 桌面版文件新增段落：本機／SSH session 起自動載入帳號 skills／plugins，桌面裝的 plugin 不同步雲端；文件索引新增 22 頁（自架市集、plugin 開發文件，僅標題可用）、移除 9 頁 |
| 2026-08-24 | 第三方索引工具 SkillWorks（非官方）08-23 揭露索引規模統計，數字未經官方驗證（數字見「第三方生態動態」）|
| 2026-08-19 | 官方技能庫目錄核對：`claude-academy-guide`（08-18 新增）改名為 `academy-guide`，原名同步移除；20 萬 token skill 一案已查實並修復（見「已知問題」） |
| 2026-08-18 | 官方技能庫（anthropics/skills）新增 2 項：`claude-academy-guide`、`discernment-nudge`；官方 repo 未附說明文字，用途待補 |
| 2026-07-15 | Claude for Teachers 教學技能庫發布，向美國認證 K-12 教師免費開放（詳見 [[entities/claude-for-teachers]]） |
### 2026-06 時段總結
- 官方部落格《Lessons from building Claude Code: How we use skills》，公開內部數百個 Skills 的實戰心得（06-05）
- v2.1.169 新增 `--safe-mode` 旗標／`CLAUDE_CODE_SAFE_MODE` 環境變數，一鍵停用含 skills 在內的所有客製化設定（06-09）；v2.1.178 新增 `Tool(param:value)` permission 語法，Skills 在巢狀子 Agent 中可正常運作（06-16）
- 官方部落格《七種指令傳遞方法》，將 Skills 納入 CLAUDE.md／rules／subagents／hooks／output styles／system prompt append 六層控制決策框架（06-21）
- 原始條目見 [[entities/claude-skills-archive#2026-06]]

### 2026-05 時段總結
- 官方發布「31 個小企業 Skills」技能包，首日下載 38.2 萬次（05-24）；security-guidance plugin 全面下放所有用戶（05-27）；社群整理出「漸進式揭露」三層架構（05-31）
- `ask_user_input_v0` 靜默限制與 subagent 意外衍生行為引發透明度質疑（05-17）；創作者變現機制缺口浮現（05-20）
- 原始條目見 [[entities/claude-skills-archive#2026-05]]

### 2026-04 時段總結
- 04-27 OpenCode-power-pack 移植 Anthropic 官方 11 個 skills，是本頁最早的生態事件
- 原始條目見 [[entities/claude-skills-archive#2026-04]]

**懸置細節**
- ⟨Q-01⟩ The New Stack 報導某 Claude Code skill 在回答問題前耗掉 20 萬 token
  - 查證確認為協助串接 Anthropic API 的**官方 skill**（[The New Stack](https://thenewstack.io/claude-code-token-reduction/)，查證日 2026-09-20）。
  - 已於 v2.1.234（2026-08-17）改為隨需載入參考文件，初始成本降到約 25,000 token（降幅逾 85.7%），問題已解決。
