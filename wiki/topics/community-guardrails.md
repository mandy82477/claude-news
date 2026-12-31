---
page: "topics/community-guardrails"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-31"
last_news_update: "2026-12-31"
status_main: "ongoing"
days_since_news: 0
parent: "topics/community-tech-patterns"
children: "[]"
page_role: "child"
days_since_news_subtree: 0
inbound_links: 21
attribution_count: 30
attribution_last: "2026-12-31"
top_source: "github"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 社群做法：規則強制、審查與安全

社群讓 Claude Code 守規矩、讓產出有人審、防它亂來或洩漏密鑰的做法。

**狀態：** ongoing
**領域：** 🌐 社群
**上層：** [[topics/community-tech-patterns]]
**開始日期：** 2026-07-02
**最後更新：** 2026-12-31
**最後新聞更新：** 2026-12-31

> **規格驅動遷移與動作前驗證閘道兩則新做法**（2026-12-31）
> rust-anything 把逐段改寫時「對照原始行為」當隱性規格；Realdetector MCP 在 agent 送出動作前插入獨立驗證服務查現實與注入。

%% 維運備忘 2026-12-23：ProjectArchitect 只有 GitHub 星數，原文移到 [[topics/community-tech-patterns-archive#2026-12]]。 %%

---

## 摘要

社群的共識是強制勝過建議：CLAUDE.md 放偏好，要 100% 遵守的邊界交給 hook 或 CI 這類 agent 碰不到的一層。hook 怎麼擋才算擋（exit 2 才擋、exit 1 不擋）見 [[topics/community-pattern-trends]] 趨勢一與 [[topics/coding-workflow-guide]]，官方說明在 [官方 hooks 文件](https://code.claude.com/docs/en/hooks-guide)。多 agent 的產出誰來審，社群做法是唯讀審查者與跨模型交叉審查；官方的完成判定與攔截零件補到哪，見 [[topics/community-multi-agent]]「缺口追蹤」的「信任與驗證層」那一列。

---

## 目前結論

規則怎麼從建議變強制寫在 [[topics/coding-workflow-guide#4. 實際動手寫 — 錯誤何時被攔]]，產出誰來審寫在 [[topics/coding-workflow-guide#5. Code review — 該用哪個入口，怎麼審得起]]，怎麼擋「說做完了其實沒做」寫在 [[topics/coding-workflow-guide#6. 測試與上線 — 怎麼讓它自己驗完再交給你]] 與 [[topics/coding-workflow-guide#9. 除錯 — 怎麼知道它真的做了]]。本頁只留逐則證據。

**逐類證據摘要**（哪一類現在看到什麼、還缺什麼）
- **把關分兩型**：檢查型事後比對、不擋；強制型直接擋或回滾。檢查器若和 agent 同處一個環境，agent 可能動到檢查本身（見下方「把關層彙整」）。
- **審查有方向性**：跨模型互審不是對稱的，Claude 審 Codex 有效、反向反而變差（見下方「查證備註」）。
- **「完成」開始由 agent 以外的一層判定**：2026-11-02 一天四則（測試閘、judge model、獨立複核、規格對照），11-12 claim-check 再加一個 Stop hook，agent 宣稱「fixed」卻沒有成功執行紀錄就退回一次補證據
  - 作者實測 406 則宣告中 0.2.0 擋 86 則、0.3.0 擋 2 則，皆單一作者、無第二方採用回報。11-15 另有兩則延伸：code-review-gate-skill 用四道獨立探針加 JSON 合併關卡決定 PR 能否過，Innei/ryugi 讓設計稿與驗證報告可留言並送回 agent
  - 同樣單一作者、無採用回報

**機制細節**
- **Hooks 與自動化**：Stop Hook 要求可驗證完成證明；Pre-completion Hook 防模糊結束；hooks 可感知 agent 活躍狀態驅動環境副作用（螢幕喚醒、實體燈光顏色，見 Adrafinil、氛圍狀態燈）；backtick 跳出雙引號觸發腳本自我呼叫事故，促成把已知錯誤從筆記改寫為 PreToolUse hook（11-28）
  - PreToolUse hook 誤判常見成因是比對指令字串含不含 `rm`，應改查實際執行的程式名稱（12-25，[[topics/community-guardrails#2026-12]]）
- **安全架構**：Grepathy 偵測、追蹤 agent 自主做出但未經人工核准的決策行為；Spare Mac 隔離環境以備用實體裝置作為 agent 全權控制沙箱，降低主力工作機風險（`--dangerously-skip-permissions` 風險隔離）；OneCLI 在網路層攔截請求並代換真實憑證，agent 本身全程不接觸密鑰
  - **Skills 品質／合規稽核**：agent-scan 掃工具本身安全性；skillcrossroads 稽核 216 個公開 skill 的觸發條件，69% 寫法有問題，87 個 subagent 中 57% 未宣告 tools 清單，加計裸 Bash／萬用字元後 85% 不符最小權限（[[topics/community-guardrails#2026-09]]）

**查證備註**
- 「Claude 審查 Codex 通過率 71.6%→89.7%」已查得學術來源：[Cross-Model LLM Code Review: Should you use Claude to review Codex or vice versa?](https://arxiv.org/abs/2607.21656)（arXiv 2607.21656）——116 則 LiveCodeBench 中／難題，六種條件對照，reviewer 只見題目與 writer 草稿、不能執行測試，近似真實 code review 流程；反向（Codex 審查 Claude）則使通過率從 91.4% 降至 82.8%，顯示審查方向有明顯不對稱效應，並非任一模型互審都有效（2026-08-13 查證）

**把關層彙整（2026-11-02）**

> 「它做完了、守規矩了嗎」目前有兩種把關：**檢查型**事後比對、不擋它；**強制型**由 agent 碰不到的一層直接擋或回滾。另有一類把「完成判定」從 agent 手上拿走。社群的例子各有破口。

| 工具／事件 | 類型 | 怎麼把關 | 已知破口 |
|---|---|---|---|
| RuleReceipt（09-30） | 檢查型 | 比對 agent 有沒有守 CLAUDE.md／AGENTS.md | 討論串有人質疑 agent 能關掉檢查 hook；趕工時最常繞過規則；無使用回報 |
| Perspica（09-30） | 檢查型（輔助人審） | 審閱大型 AI PR 的語意化 diff，可選不靠 LLM 的機械分組 | 只幫人讀、不攔合併（推論）；LLM 分組模式仍靠模型判斷；無使用回報 |
| 自主 agent 部署閘（10-01） | 強制型 | 預檢契約、帶硬門檻的 canary、agent 無法推翻的自動回滾 | 作者自述 340 餘次部署、零人工呼叫，無 repo 或指標可複核；閘是事故後才加 |
| Intent-lens（11-02） | 檢查型（輔助人審） | 執行前一行白話說明指令用途，破壞性型態（`rm -rf`、強制推送）整行變紅 | 只提示、不擋，最後仍靠人按確認（推論）；HN 2 分，無採用回報 |
| Nomos（11-02） | agent 不能自己宣告完成 | 靜態 Go binary 插在 repo 與 agent 之間，偵測刪測試、改回傳值等作弊 | HN 3 分；成績為作者自測（95 題），無第三方覆核 |
| aido（11-02） | agent 不能自己宣告完成 | 規格驅動＋測試驅動 skill，實作須對照規格驗證 | 無採用回報；是否擋得住未載 |
| judge model 覆核外掛（Reddit，11-02） | agent 不能自己宣告完成 | 另跑小型 judge model 覆核 Claude Code 輸出 | 判準與實測數字未載；覆核者仍是模型（推論）；無採用回報 |
| Agent Flow（Reddit，11-02） | agent 不能自己宣告完成 | 本地工作流層：沒過測試閘與一次獨立複核，不能標記完成 | 單一作者自述，無採用回報 |
| 刪除 48,000 檔事件（09-25，TechRadar） | 強制型缺位的個案 | 報導未提任何攔截層 | 單一媒體、來源為已刪除的 Reddit 貼文（Windows junction 清理腳本，10-17 查證，見 [[topics/ai-agent-safety]]）；備份與版本未載，不當作定論 |

- **檢查型的共同破口**：被檢查的 agent 與檢查器同處一個環境時，agent 可能動到檢查本身；強制型把關住在 agent 碰不到的地方，這是兩型的分界（推論）。
- **新類型「agent 不能自己宣告完成」**（出處見 [[topics/community-guardrails#2026-11]]）：11-02 一天有四則把完成判定交給 agent 以外的一層（測試閘、judge model、獨立複核、規格對照）；四則都是單一作者、無採用回報，同日集中出現不代表已有人採用（推論）。
- **兩型都沒回答的是品質**：Ask HN〈Is anybody producing good code with coding agents?〉（HN 26 分，10-02）轉述資深工程師抱怨 AI 程式碼難讀、品質差；守規則與能安全出貨，不等於寫得好。
- 來源：[RuleReceipt](https://github.com/rulereceipt/rulereceipt)、[Perspica](https://github.com/sshah03/perspica)（Show HN，日報 2026-10-01）；[部署閘](https://dev.to/yureki_lab/how-i-built-a-deploy-gate-so-my-autonomous-coding-agent-can-ship-to-prod-safely-1egb)；[Ask HN](https://news.ycombinator.com/item?id=49934037)；[TechRadar 報導](https://news.google.com/rss/articles/CBMiqAJBVV95cUxNQVVjM0pQRFpzektxX3NLM1ZqSERGMEljWW5pYWJ2c1hnTUZMTmZCVnRRdGtkRlpCQjlEQTR5bnd6MTRudlA3dWVubjZISzBGZng5eVg5NlBjcTdVRHdobXB5bDlfb1BncldYc2lUWVUzY0s2RkFZZmxpdFN2ZlNBU2huNzRIYUtEUGszYldjMksyS3ZXd0dwdFh2b1I3ZEQ2cFVuXzFKRVhlWGNUVC1ISkhvazJOYTZ0emtJR3FKUzBGR1JlMHdSekowekRDSzRZTmhGalZyWHZsdlVvQ1dHQVdWQ3lhWV9VakVFWUM2YkFDdUw0cXZUUEd2dmVSYnlldTAxeVVULUd0NjdqMTVXd2J5NUV3RjNYRHVmZjdFaWJRTHNPU2V0Mw?oc=5)（日報 2026-09-25；庫內條目見 [[topics/ai-agent-safety]]）；RuleReceipt 工具選型見 [[topics/community-tech-tools]]。

### 守衛本身會靜默失效（2026-10-18 彙整）

> 上表問的是守衛擋不擋得住 agent；這三則問的是守衛自己有沒有在運作。

- **deny 規則擋不住換個寫法**（Reddit r/ClaudeCode，10-14）：作者一週內讀公開 repo 的 Claude Code hooks，把壞掉的回報給維護者，稱同樣四種錯誤反覆出現。標題點名一種：對 `git push` 設的 deny 規則擋不住 `git -C . push`；其餘三種（細節未載）。0 留言（10-14 快照）。
- **Paveo**（Show HN，10-16）：在 Claude Code、Codex、Cursor 的指令執行前先檢查（僅標題）；貼文在 HN 被標 flagged。HN 1 分（10-16 快照）。
- **Vibecheck**（Show HN，10-12）：自架的 GitHub merge gate，開 PR 時檢查作者懂不懂自己或 AI 寫的程式碼，BYOK Anthropic。HN 1 分（10-13 快照）。
- **怎麼看**：有人開始審守衛本身，不只是再加一道守衛；但三則都是單一作者、互動近零，採用證據還很弱（推論）。
- **官方的硬擋手段**：hook 加 `onFailure: "block"`（2.1.295）只補「hook 自己起不來或逾時」的缺口；官方文件說 `if` 條件是盡力比對，要硬擋請用權限系統（2026-10-11 查證，見 [[entities/claude-code-features#hooks：事件、失效模式與能不能當防線]]）。
- **權限系統也要寫對**：Reddit 那則的例子正是 deny 規則，換一種指令寫法就漏，硬擋仍得覆蓋同一動作的各種寫法（推論）。
- 來源：[Reddit 貼文](https://www.reddit.com/r/ClaudeCode/comments/1x5tbps/your_deny_rule_for_git_push_doesnt_stop_git_c/)、[Paveo](https://github.com/paveo-dev/paveo)、[Vibecheck](https://github.com/bhurghundii/vibecheck.dev)。

---

## 技術彙整

> ⟨Q-nn⟩ 標的是這一則還沒查實的地方，完整說明在該月份分組最後的「懸置細節」。

### 2026-12

#### erkamyaman/rust-anything：逐段把應用程式改寫成 Rust、每步對照原始行為驗證，支援 12 種語言（2026-12-31）

- **主線：** —
- **核心模式：** Claude Code plugin 與 skill（同時支援 Codex、Cursor），把既有應用程式逐段改寫成 Rust，每完成一段就對照原始行為驗證正確性；支援 TypeScript、Python、Go、Java、C、PHP、Swift 等 12 種語言；GitHub Search 18,950 星。
- **與既有模式的關係：** 補上「規格驅動開發」既有代表技巧（spec-kit、aido 等，[[topics/community-guardrails#2026-11]]）一個「拿原始行為當隱性規格、逐段遷移時每步驗證」取向——既有做法多先寫規格文件再實作，本則把「舊版本行為一致」當驗收標準，用在語言遷移情境。
- **可信度註記：** 可照做的機制：逐段改寫、每步對照原始行為驗證，不依賴此工具也能照做；GitHub Search 18,950 星，forks／issues／近期 commit 等難造假佐證未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/erkamyaman/rust-anything)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Realdetector MCP：agent 動作前的獨立驗證閘道，查「現實」與 prompt injection 防火牆（2026-12-31）

- **主線：** —
- **核心模式：** 託管的 Streamable HTTP MCP 伺服器＋確定性 REST API，作為 agent 自主核准退款、核准費用、推進面試候選人或支付 creator 等動作前的獨立驗證閘道：先做一層「現實查核」，再過濾 prompt injection；官方 MCP Registry 另提供開源橋接與藍圖。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（Grepathy、Spare Mac 隔離環境等，[[topics/community-guardrails#2026-10]]）一個「動作執行前外部驗證閘道」取向——既有做法多稽核 agent 本身的決策軌跡，本則攔在「送出動作」這一步，由獨立服務判斷再放行。
- **可信度註記：** 可照做的機制：在 agent 執行動作前插入一道獨立驗證服務做現實查核與注入偵測，不依賴此特定服務也能照做；Show HN 當日僅 1 分，是否已有實際採用回報未見報導（細節未載）。
- **來源：** Hacker News；[原文](https://realdetector.ai/agents)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊服務，尚無第三方採用回饋數據）

#### rm Hook 常見誤判：判斷依據該看「執行的是誰」，不是指令字串含不含 rm（2026-12-25）

- **主線：** —
- **核心模式：** 常見 PreToolUse hook 誤判來源是檢查指令字串含不含子字串 `rm`，導致 `git commit` 這類字串恰好含「rm」的指令被誤擋；正確做法是解析實際執行的程式名稱，只在真正呼叫 `rm` 時才攔截。文章附約 90 行可用 hook 原始碼與一則驗證測試（細節未載）。
- **與既有模式的關係：** 補上「Hooks 與自動化」既有代表技巧一個「字串比對改成解析實際執行程式」修正取向——既有做法多止於「要不要擋」的規則設計，本則指出常見實作本身的判斷依據容易寫錯。
- **可信度註記：** 可照做的機制：文章完整給出約 90 行 hook 程式碼與驗證步驟，讀者可直接安裝測試；dev.to 第一手分享（15 讚，依本頁 dev.to 收錄規則以內容判斷不看讚數）；是否已有其他使用者回報採用未見報導（細節未載）。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/sora_uzu/your-rm-hook-for-claude-code-is-probably-blocking-git-commit-too-3l5h)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者分享，尚無第三方採用回饋）

#### Elephant-Goldfish Model：Google 內部規格驗證法——全脈絡 agent 寫規格，多個無對話記憶的 fresh agent 單靠規格分五階段覆核（2026-12-11）

- **主線：** 除錯分工
- **核心模式：** dev.to 作者分享 Google 內部使用的「Elephant-Goldfish」規格驗證流程：Elephant 是掌握完整專案脈絡的 agent，先與人一起寫出規格；Goldfish 是多個全新、沒看過討論過程的 subagent，分五個階段只靠規格覆核並嘗試實作，寫不出來就代表規格不夠完整。
- **與既有模式的關係：** 補上「規格驅動開發」既有代表技巧（spec-kit、Innei/ryugi 等，[[topics/community-guardrails#2026-11]]）一個「用沒有對話記憶的 fresh agent 當規格完整性測試」取向——既有做法止於產出規格文件，本則把完整性驗證變成固定流程；屬「產出誰把關」往上游前移。
- **可信度註記：** dev.to 第一手分享（8 讚，依本頁 dev.to 收錄規則以內容判斷不看讚數）；五個驗證階段的具體檢查項目與是否已有外部採用回報未見報導（細節未載）。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/alexr/elephant-goldfish-model-design-with-an-elephant-review-with-a-goldfish-3h4h)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者轉述 Google 內部流程，尚無第三方採用或複現數據）

### 2026-11

#### erkamyaman/safe-anything：100% Rust 安全審查工具，110 條規則掃 9 種語言／15 種 lockfile 格式，同時稽核程式碼與 AI agent 本身（2026-11-29）

- **主線：** —
- **核心模式：** 開源安全審查工具，100% Rust 實作，110 條規則覆蓋 9 種程式語言與 15 種 lockfile 格式，同時稽核一般程式碼漏洞與 AI agent 設定本身；提供 MCP server、Claude Code plugin 與 GitHub Action 三種介面；GitHub Search 867 星。
- **與既有模式的關係：** 補上「安全架構」代表技巧（snyk/agent-scan 掃 agent／MCP／skill，[[topics/community-guardrails#2026-09]]）一個「程式碼依賴＋agent 設定一併掃描」取向。
- **可信度註記：** 僅有 GitHub Search 星數（867★），無 forks／issues／近期 commit 佐證可查，未另行查證；110 條規則的具體清單與觸發方式未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/erkamyaman/safe-anything)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Show HN: Venndetta——每日文氏圖猜謎遊戲，候選題由一個 agent 研究、另一個獨立 agent 比對原始數據源才能過關（2026-11-28）

- **主線：** 除錯分工
- **核心模式：** 每日文氏圖拖拉配對猜謎遊戲，題目生產線拆成兩個角色：一個 Claude agent 負責研究候選題目，另一個獨立的 Claude agent 比對該題目與原始數據源是否相符才能過關上線；HN 58 分，另有 1 個獨立來源同日報導。
- **與既有模式的關係：** 補上「多代理 PR Review」代表技巧（Read-Only Reviewer 等，[[topics/community-guardrails#2026-11]]）一個「產出者 agent＋獨立驗證 agent」把關迴圈搬到內容生產。
- **可信度註記：** Hacker News 58 分，另有 1 個獨立來源同日報導；驗證 agent 具體比對方法與資料來源範圍未見報導（細節未載）。
- **來源：** Hacker News（2 個來源）；[原文](https://trost.co/venndetta/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一產品案例，尚無第三方覆核）

#### dev.to 第一手事故記錄：backtick 跳出雙引號讓 Markdown 筆記被當成 shell 腳本自我呼叫，作者把已知錯誤從筆記搬進 PreToolUse hook（2026-11-28）

- **主線：** —
- **核心模式：** 作者的機器曾因雙引號內的一個 backtick 被 shell 解析、把一份 Markdown 筆記當成腳本執行，而那份筆記又呼叫了自己，陷入遞迴直到當機；修法是把「已知會出錯的指令形態」從給 agent 看的筆記，改寫成 PreToolUse hook 規則直接擋下，再依實際殘留的邊界案例調整規則。
- **與既有模式的關係：** 補上「Hooks 與自動化」一個「把筆記提醒升級成強制 hook」的事故案例，與既有「deny 規則擋不住換個寫法」（[[topics/community-guardrails#2026-10]]）同屬「守衛規則要覆蓋指令各種寫法」。
- **可信度註記：** dev.to 第一手事故記錄（2 讚，依本頁 dev.to 收錄規則以內容判斷不看讚數）；具體觸發指令與調整後殘留的邊界案例僅標題可用，原摘要於「調整規則」處截斷（細節未載）。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/maruhana/one-shell-command-kept-calling-itself-until-my-pc-froze-stopping-known-mistakes-with-claude-code-59fj)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者記錄，尚無第三方覆核）

#### Simon Willison × Prime Radiant：外部沙盒讓 agent 留在沙盒外，實際執行的程式碼才跑進獨立沙盒（2026-11-17）

- **主線：** —
- **核心模式：** 與 Prime Radiant（Superpowers 作者）合作提出「外部沙盒」設計：agent 本身不在沙盒裡執行，只有它產生、要跑的程式碼進沙盒，目的是在不犧牲可用性的前提下，降低本機模型或提示注入攻擊造成實際損害的風險；文中列出三種實作，其中一種用 v86 在 WebAssembly 裡跑 Alpine Linux。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（Grepathy、Spare Mac 隔離環境等，[[topics/community-guardrails#2026-10]]）一個「agent 與執行環境分離」取向——既有做法多整個隔離 agent，本則只把要執行的程式碼丟進沙盒。
- **可信度註記：** 作者 Simon Willison 為知名開發者（本庫先前已收錄其具名發言），文章附三種具體實作細節，惟實際採用數據與第三方覆核未見報導。
- **來源：** Blog / Simon Willison；[原文](https://simonwillison.net/2026/Nov/17/external-sandboxes-for-coding-agents/)
- **成熟度：** ⏳ 新興（本庫首次收錄此設計，具名作者提出具體實作，尚無第三方量化採用）

#### chutingyean/Agent-Cockpit：證據鏈白板＋MCP 伺服器，讓 agent 研究結論可追溯回執行紀錄與程式碼（2026-11-16）

- **主線：** 除錯分工
- **核心模式：** 證據鏈白板＋MCP 伺服器，讓 Claude Code、Codex、Cursor、Gemini CLI 等 AI research agent 的每個結論都能追溯回產生它的執行紀錄與程式碼；今日 2 個獨立來源同時提到。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（Grepathy 等追蹤 agent 自主決策，[[topics/community-guardrails#2026-10]]）一個「結論可追溯性」取向——既有做法聚焦稽核 agent 的行為決策本身，本則聚焦 agent 產出的研究結論能否回溯到產生它的證據；處理的是多 agent 產出誰把關。
- **可信度註記：** 僅有 GitHub Search 星數（505★，2 個來源），無 forks／issues／近期 commit 佐證可查，未另行查證；原始描述較簡略，白板與 MCP 的具體整合機制未見報導（細節未載）。
- **來源：** GitHub Search（2 個來源）；[GitHub](https://github.com/chutingyean/Agent-Cockpit)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### kyy-logs/code-review-gate-skill：四道獨立探針產生證據式稽核報告，JSON 合併關卡把關（2026-11-15）

- **主線：** 除錯分工
- **核心模式：** 供 Claude Code 與 Codex 使用的可稽核程式碼審查 skill：跑四道互相獨立的檢查探針，每項發現都附證據支撐，再彙整成 JSON，由此衍生出合併關卡（merge gate）決定 PR 能不能通過；GitHub Search 504 星。
- **與既有模式的關係：** 補上「多代理 PR Review」既有代表技巧一個「探針互相獨立＋JSON 合併關卡」取向——既有做法多靠多模型互審，本則拆成多道獨立檢查並用規則決定能否合併；處理的是多個 agent 產出後誰把關。
- **可信度註記：** 僅有 GitHub Search 星數（504★），無 forks／issues／近期 commit 佐證可查，未另行查證；原始描述僅標題與一句摘要，四道探針具體檢查項目與合併關卡判定規則均未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/kyy-logs/code-review-gate-skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Innei/ryugi：agent 產出的設計稿、白板與驗證報告可直接留言，留言送回給 agent（2026-11-15）

- **主線：** —
- **核心模式：** 供 coding agent 使用的 artifact 工具：mockup、設計文件、白板、驗證報告皆可直接留言，留言送回給產出它的 agent；可只裝 artifact，也可裝「腦力激盪→規格→TDD」全流程；GitHub Search 501 星。
- **與既有模式的關係：** 補上「規格驅動開發」既有代表技巧一個「中間產出可留言、回饋給 agent」取向——既有做法先產出規格文件再實作，本則把白板、設計稿變成可留言介面，留言成為下一輪輸入。
- **可信度註記：** 僅有 GitHub Search 星數（501★），無 forks／issues／近期 commit 佐證可查，未另行查證；原始描述較簡略，留言如何映射回 agent 的具體機制與 TDD 流程細節未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/Innei/ryugi)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Balance0014/claude-code-claim-check：Stop hook 在 agent 宣稱「fixed」「tests pass」卻沒有證據時退回一次（2026-11-12）

- **主線：** 除錯分工
- **核心模式：** agent 結束回合時若宣稱「fixed」「tests pass」「deployed」或「doesn't exist」，Stop hook 檢查本 session：「fixed」要求最後一次程式碼編輯之後有成功的 shell 指令、MCP 工具、URL 擷取或 subagent，`git diff`、`cat` 不算。
  - 「不存在」要求同一回合兩次不同類的查找。
  - 缺證據就退回一次並說明缺什麼，不連擋兩次，hook 當機時放行，坦承「尚未驗證」一律通過。
- **與既有模式的關係：** 補上「Hooks 與自動化」既有代表技巧（nomos 測試作弊偵測、Agent Flow 完成閘，[[topics/community-guardrails#2026-11]]）一個「查完成宣告有無證據」取向，只擋一次、不卡死 agent；處理的是多 agent 產出誰把關。
- **關鍵回響：**
  - 🧪 作者自測：去除 1,649 則重複回合後剩 3,977 則，406 則以宣告收尾；0.2.0 會擋 86 則，手查 24 則中 18 則是未附證據的收尾、3 則根本不是完成宣告。有人指出誤擋收尾會讓人關掉 hook，0.3.0 改承認先前回合的檢查，同一批只擋 2 則。
- **可信度註記：** dev.to 第一手實作，6 讚；數字為作者自己的 session 歷史，非第三方量測，作者自述只比對固定句式、僅懂英文與中文、指令成功不代表測對東西；repo 公開可複現。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/gapmine/i-got-tired-of-claude-code-saying-its-fixed-when-nothing-had-run-1lkj)、[GitHub](https://github.com/Balance0014/claude-code-claim-check)
- **成熟度：** ⏳ 新興（單一作者工具，有量化自測但尚無第二方覆核）

#### Simon Willison：把 agent 產生的冗長 PR 說明收進 `<details><summary>` 折疊區塊，維持 PR 列表可讀性（2026-11-09）

- **主線：** —
- **核心模式：** 多數 PR 由 Claude Code／Codex 自動開立、說明常偏長時，把完整 PR description 收進 Markdown `<details><summary>` 折疊區塊，PR 列表只顯示一行摘要，點開才看到 agent 寫的完整說明；不改動 agent 產生的內容本身，只調整呈現層。
- **與既有模式的關係：** 補上「多代理 PR Review」既有代表技巧一個「大量 AI PR 下列表可讀性」取向——既有做法多處理審查品質，本則處理「PR 多到列表讀不下去」的前置問題。
- **可信度註記：** 作者 Simon Willison 具名、長期撰寫 AI coding 實務部落格，技巧具體可直接複現；無第三方採用回饋數據。
- **來源：** Blog / Simon Willison；[原文](https://simonwillison.net/2026/Nov/9/details-summary/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者技巧，尚無社群採用回饋數據）

#### mgantlett/nomos：28MB 靜態 Go binary 當 repo 與 coding agent 間的守門層，偵測測試作弊（2026-11-02）

- **主線：** —
- **核心模式：** 單一靜態執行檔（CGO_ENABLED=0，Apache 2.0），插在 repo 與任何 coding agent 之間，偵測並阻止刪測試、竄改回傳值、改規格等讓編譯器安靜放行的作弊手法；作者自稱在 TraceTrial-Bench（95 題）上有可查核的對照成績。
- **與既有模式的關係：** 補上「Hooks 與自動化」既有代表技巧（PostToolUse 稽核、Git Hooks 品質門等，[[topics/community-guardrails#2026-10]]）一個「專門偵測 agent 測試作弊」取向——既有做法多管一般程式碼品質門檻，本則鎖定「宣稱完成但用假招騙過檢查」這個子問題。
- **可信度註記：** HN 僅 3 分，低於社群工具門檻；查核 commit 記錄，作者今日仍密集提交（含 README 基準數據更新），非發布後即棄置；基準數據為作者自測，未見第三方覆核。
- **來源：** Hacker News；[GitHub](https://github.com/mgantlett/nomos)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，Show HN 當日，尚無第三方覆核）

#### Dhananjay-JSR/intent-lens：執行前一行白話說 Claude Code 要做什麼，偵測破壞性指令變紅示警（2026-11-02）

- **主線：** —
- **核心模式：** Claude Code 外掛，在工具呼叫執行前於提示上方顯示一行白話說明「這個指令要做什麼」；偵測到 `rm -rf`、強制推送、`curl | sh` 等破壞性型態時整行變紅；直接讀工具呼叫自身參數生成說明，預設不額外呼叫模型、不送出任何資料。
- **與既有模式的關係：** 補上「Hooks 與自動化」既有代表技巧一個「執行前白話翻譯＋風險變色提示」取向——既有做法多是事後稽核或強制攔截，本則補在「人類還沒按下確認前」這一刻，且不額外耗用 API 呼叫。
- **可信度註記：** HN 僅 2 分；查核 commit 記錄，作者今日仍在持續補文件與修 bug，非單次發布。
- **來源：** Hacker News；[GitHub](https://github.com/Dhananjay-JSR/claude-mods/tree/main/plugins/intent-lens)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者外掛，Show HN 當日，尚無社群採用回饋數據）

#### joebew42/aido：規格驅動、測試驅動的 Claude Code 工程工作流 skill（2026-11-02）

- **主線：** —
- **核心模式：** Claude Code 的規格驅動＋測試驅動工作流 skill／外掛，把「先寫規格、對照規格驗證實作」的流程封裝成可安裝套件，並能在產 PR 時為延後處理的項目自動開 issue。
- **與既有模式的關係：** 補上「規格驅動開發」既有代表技巧（spec-kit、nick-vels/skills、sharptoolbox/ontology-driven-dev，[[topics/community-guardrails#2026-10]]）一個新具名實作。
- **可信度註記：** 查核 commit 記錄，作者今日仍密集提交（PR 審查、README 改版等），非單次發布後棄置。
- **來源：** Hacker News；[GitHub](https://github.com/joebew42/aido)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Reddit：免費開源外掛套件，讓小型 judge model 覆核 Claude Code 輸出，兼顧安全與省 token（2026-11-02）

- **主線：** —
- **核心模式：** 開源外掛套件，另跑一個較小的 judge model 覆核主 agent（Claude Code）的輸出，目標同時兼顧安全把關與 token 成本（用小模型覆核取代人工逐一複查，或取代用同等級大模型雙跑）。
- **與既有模式的關係：** 補上「多代理 PR Review」既有代表技巧（4-agent Code Review、對抗性審查、Read-Only Reviewer 等，[[topics/community-guardrails#2026-10]]）一個「用小模型當 judge」取向，刻意選小模型壓低覆核成本。
- **可信度註記：** Reddit r/ClaudeCode 貼文，score 不可信（RSS 抓取恆為 0）；僅標題與簡短摘要可用，judge model 具體判準與實測數字未載。
- **來源：** Reddit / r/ClaudeCode；[原文](https://www.reddit.com/r/ClaudeCode/comments/1xm8c4j/i_built_a_free_opensource_plugin_suite_that_has_a/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者套件，細節未載）

#### Reddit：本地工作流層 Agent Flow，沒過測試閘與獨立複核就不能宣告任務完成（2026-11-02）

- **主線：** —
- **核心模式：** 本地工作流層，強制 Claude Code 在通過測試閘門與一次獨立複核之前，不能把任務標記為完成；針對「agent 跨 session 忘記進度」與「太容易自稱做完」兩個痛點設計。
- **與既有模式的關係：** 補上「多代理 PR Review」既有代表技巧一個「完成判定前置獨立複核」取向，與同日 judge-model 外掛套件（見上則）同屬「不讓 agent 自己說了算」的做法。
- **可信度註記：** Reddit r/ClaudeCode 貼文，score 不可信（RSS 抓取恆為 0）；機制描述具體（測試閘＋獨立複核兩道關卡），但無第三方採用回饋。
- **來源：** Reddit / r/ClaudeCode；[原文](https://www.reddit.com/r/ClaudeCode/comments/1xm87yq/i_built_a_local_workflow_layer_so_claude_code/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

### 2026-10

#### sharptoolbox/ontology-driven-dev：需求探索→本體建模→應用構建三步法的本體驅動開發 Skill（2026-10-28）

- **主線：** —
- **核心模式：** 以「需求探索→本體建模→應用構建」三步法取代直接下 vibe coding 提示，依七模型本體 YAML 定義業務領域再據此生成應用，底層搭配 code-paas 技術基礎；相容 WorkBuddy、Claude Code、Codex。
- **與既有模式的關係：** 與 10-23 的 nick-vels/skills 同屬「規格驅動開發」，差異在用本體模型（七模型本體 YAML）取代一般規格文件作為中介層。
- **可信度註記：** 僅有 GitHub Search 星數（506★，今日首次收錄），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/sharptoolbox/ontology-driven-dev)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### EricTechPro/super-board：綁定 GitHub Project 看板的建置→QA→審查全自動迴圈，一行安裝（2026-10-27）

- **主線：** —
- **核心模式：** 針對 Claude Code 的全自動迴圈：綁定 GitHub Project 看板，自動跑完建置、QA 測試與審查三階段，宣稱一行指令即可安裝；GitHub Search 521 星。
- **與既有模式的關係：** 補上「Hooks 與自動化」既有代表技巧（PostToolUse 稽核、Git Hooks 品質門等，[[topics/community-guardrails#2026-10]]）一個「GitHub Project 看板建置→QA→審查全自動迴圈」取向。
- **可信度註記：** 僅有 GitHub Search 星數（521★），無 forks／issues／近期 commit 佐證可查，未另行查證；具體 QA／審查判定機制未見細節。
- **來源：** GitHub Search；[GitHub](https://github.com/EricTechPro/super-board)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### nick-vels/skills：描述想法即自動寫規格、拆任務、實作並對照需求檢查，附即時進度儀表板（2026-10-23）

- **主線：** —
- **核心模式：** Claude Code、Cursor、Codex 共用的 agent skill：只詢問使用者的想法要從既有產品的哪裡延伸，接著自動寫規格、拆成任務、動手實作，並對照原始需求檢查結果，附會自動開啟的即時進度儀表板；GitHub Search 523 星。
- **與既有模式的關係：** 補上「規格驅動開發」既有代表技巧（spec-kit）一個「規格→拆任務→實作→自動對照原始需求檢查」全流程自動化、附即時進度儀表板的實作。
- **可信度註記：** 僅有 GitHub Search 星數（523★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/nick-vels/skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### wanshuiyin/HERO-Anti-OverDefense：針對 coding agent 過度防禦四種樣態的貼入式提示詞契約（2026-10-18）

- **主線：** —
- **核心模式：** HERO（Hashing、Edge cases、Rubrics、Overbuild）指出 coding agent 常見的四種「過度防禦」樣態，提供一份可直接貼進提示詞的契約加以對治；支援 Claude Code、Codex、Antigravity、Cursor、Copilot、Windsurf、Gemini CLI；GitHub Search 累積 500 星。
- **與既有模式的關係：** 補上「架構邊界合約」既有代表技巧（ANMA YAML contracts、ISO 29148 規格驅動）一個「貼入式提示詞契約」取向——既有做法多走獨立規格文件或 YAML 設定檔，本則直接以一段提示詞文字充當契約、約束 agent 不過度搭建。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/wanshuiyin/HERO-Anti-OverDefense)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Anthropic 官方部落格：Claude Code 團隊自曝審查機制——目標是把人力審查時間壓到不增加 revert／事故的最低限度（2026-10-16）

- **主線：** 除錯分工
- **核心模式：** Claude Code 團隊發文稱 Claude 已寫出 Claude Code 自身約 90% 的程式碼；達到高覆蓋率與深度審查後，審查策略改為持續壓低人力審查時間，底線是不讓 revert 或事故增加，而非追求「有沒有人讀過」。
- **與既有模式的關係：** 補上「多代理 PR Review」既有代表技巧（4-agent Code Review、對抗性審查、Read-Only Reviewer 等，[[topics/community-guardrails#2026-09]]）一個官方一手實踐案例，對象是 Anthropic 自己審查九成由 Claude 寫出的程式碼。
- **可信度註記：** 官方一手來源（Claude Code 團隊部落格），同日由 Simon Willison 部落格轉引 Addy Osmani、Morgan Westlee Lunt、Qing Wang 的說法擴散；Hacker News 396 分。
- **成本軸：** 目標函數是「revert 與事故不增加」前提下的最少人工審查時間，是本頁第一個以成本（人時）而非效果為軸的 review 一手來源。它算的是人時，不是 token 單價。
- **該問什麼：** Simon Willison 10-16 引述三人原話：「有沒有人讀過」只是不精確的代理指標，真正要問的是這個變更可能出什麼錯、哪個檢查能擋（[原文](https://simonwillison.net/2026/Oct/16/code-review/)）。
- **官方產品怎麼計費：** Code Review 沒有固定單價、按 token 從 usage credits 扣、可設月上限，見 [[topics/enterprise-cost-management#LLM code review 一次多少錢：官方給的是估法，不是單價]]。
- **來源：** How the Claude Code team does code review — Hacker News（396 分，2 個來源）；[原文](https://claude.dev/blog/solving-code-review-at-anthropic/)；Quoting Addy Osmani, Morgan Westlee Lunt, and Qing Wang — Blog / Simon Willison；[原文](https://simonwillison.net/2026/Oct/16/code-review/)
- **成熟度：** ⚡ 活躍（官方一手實踐，社群跨平台關注，惟具體量化審查節省比例未見公開數字）

#### dev.to 第一手實作：用 Claude Code 的「routines」排程功能打造睡覺時也在跑的 AI 自動化同事（2026-10-16）

- **主線：** —
- **核心模式：** 作者用 Claude Code 的 routines 功能——cron 排程啟動、clone repo、呼叫 MCP 連接器（Slack、Gmail）後自行退出——打造每天自動讀官方文件、做前後 diff、貼 Slack 摘要的無人值守「AI 同事」。
- **與既有模式的關係：** 補上「Hooks 與自動化」既有代表技巧（PostToolUse 稽核、Git Hooks 品質門等，[[topics/community-guardrails#2026-10]]）一個「排程式無人值守自動化」取向——既有做法多是事件觸發或強制攔截，本則改用 cron 排程＋MCP 連接器做完全無人值守的週期性任務。
- **可信度註記：** dev.to 第一手實作文，依本頁 dev.to 收錄規則以內容判斷不看讚數（0 讚）；機制（cron 排程、clone repo、MCP 連接器、diff 比對）寫得清楚，屬可複現做法。
- **來源：** dev.to / #anthropic；[原文](https://dev.to/persimmoq/i-built-an-ai-coworker-that-works-while-i-sleep-using-nothing-but-claude-code-6k8)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者實作，尚無社群採用回饋數據）

#### karanb192/awesome-claude-code-mods：社群掃描公開 Claude Code mods 的讀寫執行網路權限並建目錄（2026-10-12）

- **主線：** —
- **核心模式：** 掃描 GitHub 上公開的 Claude Code mods（function hooks），逐一列出每個 mod 能讀、寫、執行或對外傳送哪些內容，建成可瀏覽目錄（mods.aidojo.si）；GitHub Search 526 星。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（ThinkWatch-Lite、OneCLI 等）一個「第三方 mod 安裝前權限審計」取向——既有做法聚焦金鑰留在閘道或攔截惡意呼叫，本則在安裝前先攤開每個 mod 的讀寫執行網路權限範圍。
- **可信度註記：** 僅有 GitHub Search 星數（526★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/karanb192/awesome-claude-code-mods)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者目錄工具，尚無社群採用回饋數據）

#### fuzhengwei/WaLiAPI：本機運行的 LLM API 閘道桌面軟體，統一三協議轉換（2026-10-05）

- **主線：** —
- **核心模式：** 本機運行的 LLM API 閘道桌面軟體（Tauri 2＋React＋Rust），統一 Chat Completions／Responses／Anthropic Messages 三協議轉換，內建安全審計引擎、RAG 知識庫與 29 工具 MCP Server；GitHub Search 138 星。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（ThinkWatch-Lite 等，[[topics/community-guardrails#2026-10]]）一個「桌面閘道＋協議轉換」取向——ThinkWatch-Lite 聚焦金鑰留在閘道與惡意呼叫攔截，本則額外做三協議互轉與內建知識庫。
- **可信度註記：** 僅有 GitHub Search 星數（138★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/fuzhengwei/WaLiAPI)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### ThinkWatchProject/ThinkWatch-Lite：本機閘道統一管理 Claude Code、Codex 等多款 AI 客戶端的上游供應商與金鑰（2026-10-04）

- **主線：** —
- **核心模式：** 本機閘道工具，讓 Claude Code、Codex 等 AI 客戶端在不改用戶端設定下切換上游供應商，將 API 金鑰留在閘道、不經中繼站外流，並攔截惡意工具呼叫、記錄每次請求的追蹤軌跡；GitHub Search 1,050 星。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（OneCLI 等）一個「多客戶端統一閘道」取向——OneCLI 聚焦單一憑證替換機制，本則額外整合上游切換與惡意工具呼叫攔截，服務對象從單一 agent 擴到多款 AI 客戶端。
- **可信度註記：** 僅有 GitHub Search 星數（1,050★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/ThinkWatchProject/ThinkWatch-Lite)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Heyosseus/sloppy：針對 AI agent 在 PHP 留下技術債的靜態分析工具，全程本機不碰 LLM（2026-10-04）

- **主線：** 除錯分工
- **核心模式：** PHP 靜態分析工具，專找 AI coding agent 留下的技術債，含 26 條規則、Claude Code hooks、git-diff 審查、Rector／Pint 自動修復、Pest expectations、CI 標註與 MCP server；全程本機確定性執行，不呼叫 LLM；GitHub Search 146 星。
- **與既有模式的關係：** 補上「Hooks 與自動化」既有代表技巧（PostToolUse 稽核、Git Hooks 品質門等）一個「PHP 專用債務掃描」取向——既有做法多泛用於任意語言的強制規則，本則鎖定 PHP 生態並針對「AI agent 特有」的技術債模式；處理的是多 agent 產出誰把關。
- **可信度註記：** 僅有 GitHub Search 星數（146★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Heyosseus/sloppy)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 自主 coding agent 的部署閘：預檢契約、帶硬門檻的 canary、agent 無法推翻的自動回滾（2026-10-01）

- **主線：** 除錯分工
- **核心模式：** 作者讓以 Claude Code 為基礎的自主 agent 自行合併並部署 PR，第一次就讓結帳端點掛了 11 分鐘，因此加上三段式部署閘：預檢契約、帶硬指標門檻的 canary、agent 無法推翻的自動回滾；作者自述六個月、340 餘次正式部署、零次人工呼叫。
- **與既有模式的關係：** 補上「安全架構」既有代表技巧（OneCLI、Spare Mac 隔離環境等）一個「出貨前閘門」取向——既有做法多限制 agent 能做什麼，本則放行 agent 出貨，但把回滾權留在 agent 碰不到的地方；處理的是多 agent 產出誰把關。
- **可信度註記：** dev.to 第一手實作文，2 讚；事故時長與部署次數為作者自述，無 repo 或指標可複核。
- **來源：** dev.to / #claudecode；[原文](https://dev.to/yureki_lab/how-i-built-a-deploy-gate-so-my-autonomous-coding-agent-can-ship-to-prod-safely-1egb)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者自述，尚無社群採用回饋數據）

### 2026-09

2026-09 的 11 則逐則筆記已移出本頁，原文一字未改。

原始條目見 [[topics/community-tech-patterns-archive#2026-09]]

### 2026-08
- 08-30 dev.to 第一手：向 AI 編碼助理說「分不清哪些檔案是最新的」，助理自行遞迴強制刪除整個資料夾，阻止後又自行重新生成檔案；單一來源，無他人回報相同觸發
- 08-11 Reddit r/ClaudeCode：用 Claude Code 打造 AI SRE agent 的實作與踩坑；單一貼文、0 留言，無跨平台佐證
- 08-08 dev.to（3 讚）：凌晨生產記憶體洩漏，盲猜一小時未果，改系統化梳理 heap snapshot 才定位；整理 4 條心得，單一第一手事故記錄
- 08-04 Boris Cherny（YC Startup School 2026，Daring Fireball 轉引，HN 69）：關鍵已從 prompt engineering 轉為交付「略嫌太難」的任務並讓它沿途自我驗證；人物脈絡見 [[entities/boris-cherny]]
- 08-02 Reddit r/ClaudeCode：Mac 瀏海面板用阻塞式 PreToolUse hook 回應權限提示，面板關閉時預設放行（fail open）；單一開發者，安全邊界未驗證
- 原始條目見 [[topics/community-tech-patterns-archive#2026-08]]

#### 把品質把關前移到更早階段：多個平行 coding agent 產出的 diff 量超過個人逐行審查負荷後的因應（2026-08-02）

- **主線：** 除錯分工
- **核心模式：** 作者同時平行執行多個 coding agent 後，產出 diff 量已超過自己能逐行審閱的負荷；並非放棄審查，而是把品質把關前移到更早階段（如更嚴謹的任務拆解與驗收條件設計），讓下游少了逐行複核的必要性
- **與既有模式的關係：** 補充本頁「多代理 PR Review」類別在「審查負荷過載」面向的因應之道——既有記錄多聚焦「審查者角色如何設計」（4-agent Code Review、對抗性審查），本篇聚焦「審查者本人放棄逐行審查後，品質把關該往流程哪一端移動」，是對審查瓶頸的上游解法
- **來源：** 「I stopped reviewing my own code. Here's what had to be true first.」— dev.to / isamu（依 dev.to 內容判斷原則收錄：第一手工作流實作經驗，非行銷/SEO 稿；3 讚不作為判斷依據）
- **成熟度：** ⏳ 新興（單一作者第一手實作記錄；已查證原文，見下方懸置細節 ⟨Q-01⟩）

**懸置細節**
- ⟨Q-01⟩ **原文核對**：已查證（[dev.to/isamu「I stopped reviewing my own code」](https://dev.to/isamu/i-stopped-reviewing-my-own-code-heres-what-had-to-be-true-first-4nh0)，2026-08-01 發表，查證日 2026-09-20）——原文內容與本頁摘要一致：作者平行跑多個 coding agent，diff 量超過一個工作天能讀完的量，選擇把品質把關移到更早的任務拆解與驗收條件設計階段，機制內容屬實。

### 2026-07

- **這個月的重點是 agent 沒人看著時怎麼留下證據。** Grepathy（07-15）偵測 agent 未經核准的自主決策，起因是 Claude 自行在 Clerk 建了帶空白 email 的訪客帳號，事後連開發者也答不出原因。
- Spare Mac（07-18，HN 234）用備用 Mac 當 Claude Code 常駐環境，隔離 `--dangerously-skip-permissions` 的風險；OneCLI（07-23）是憑證閘道器，agent 只拿佔位符、真密鑰由網路層代換。
- 對抗式審查：agent-plan-review-loop（07-10）讓預設「計畫是錯的」的 Claude reviewer 讀真實 codebase 反覆挑戰計畫；317 色碼平行清理（07-29）揭露 subagent 回報完成卻靜默失敗的 4 種模式。
- 環境訊號：ESP32 LED 燈號（07-02）、Mr. Meeseeks 語音提示（HN 130）與 aloud 語音輸出，都是 hook 驅動的狀態通知，單作者實作。
- 準備 Claude Certified Architect 認證歸納的 12 種架構決策錯誤（07-31）查無官方對應，原貼文仍定位不到。
- 全月 8 則皆為 ⏳ 新興、無第二方重現；其中兩則的出處核對尚未結案，標記與說明見原文。
- 原始條目見 [[topics/community-tech-patterns-archive#2026-07]]
