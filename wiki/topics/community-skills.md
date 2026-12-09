---
page: "topics/community-skills"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-08"
last_news_update: "2026-12-08"
status_main: "ongoing"
days_since_news: 1
parent: "topics/community-tech-patterns"
children: "[]"
page_role: "child"
days_since_news_subtree: 1
inbound_links: 19
attribution_count: 45
attribution_last: "2026-12-08"
top_source: "github"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 社群做法：Skills 怎麼寫

社群寫 Claude Code skill 的做法：怎麼寫才會被觸發、有哪些慣例和地雷、品質怎麼量。

**狀態：** ongoing
**領域：** 🌐 社群
**上層：** [[topics/community-tech-patterns]]
**開始日期：** 2026-07-12
**最後更新：** 2026-12-08
**最後新聞更新：** 2026-12-08

> **可靠性測試添第三方開源基準測試收錄新模型對照：Code Review Bench**（2026-12-08）
> Kodus 維護的開源程式碼審查基準測試把 Amazon Ergo 1.0 加入測試對象，與 Claude Opus 5.5／Sonnet 跑同一套任務對照，HN 32 分。
---

%% 拆頁評估 2026-11-28：不拆，每群太薄（<150 行）。事件流依類別欄只分得出三群：Skills 設計約 430 行（本頁主體，無第二條軸可再分）、可靠性測試 8 則約 72 行、課程與資源盤點／垂直領域合集 14 則約 125 行；後兩群各低於 150 行，三題答不齊併回鄰群，剩一群即本頁。2026-08 時段已滿 3 個月，蒸餾後（約少 65 行）再重算行數；雲端本輪不開拆頁波。 %%

## 摘要

官方的寫法規範在 [官方 skills 文件](https://code.claude.com/docs/en/skills)，什麼時候該把流程做成 skill、skill 和 hook 各管什麼，見 [[topics/coding-workflow-guide]]。本頁收社群實際寫出來的 skill 與踩到的坑；該裝哪些現成 skill 見 [[topics/community-tech-tools]]「Skills 速查」，官方 Skills 產品線見 [[entities/claude-skills]]。

## 慣例與地雷

**慣例（社群目前的寫法）**
- **description 就是觸發器**：session 啟動時只把 name 和 description 建成索引，SKILL.md 本體要等描述對上提示才載入——描述寫得籠統，skill 就永遠不會被叫起來。出處：〈Skill 不觸發的根因：session 啟動只索引 name+description，本體不預先載入〉（2026-08-04，見下方 2026-08）。
- **一個 skill 只做一件事**：單一職責的寫法自 2026-05 起沒有人再反對，見 [[topics/community-tech-discussions]]「現在吵到哪」表下。

**地雷（會靜默失效的地方）**
- **描述字數有預算**：單一 skill 的 description 加 when_to_use 上限 1,536 字元，整份清單的預算約為 context 的 1%；skill 裝多了，舊的會被悄悄擠出清單、不報錯。出處：〈Claude Code Skills 清單字元預算機制：description 超額會讓既有 skill 悄悄失效〉（2026-07-28，見下方 2026-07）。
- **公開 skill 多數觸發寫法不可靠**：一份對 216 個公開 skill 的靜態檢查，判 69% 的觸發條件寫法不可靠。出處：〈Show HN：Linting 216 個公開 Claude Code skills——69% 觸發條件寫法不可靠〉（2026-09-17，單一作者工具，見 [[topics/community-guardrails#2026-09]]）。
- **品質量得出來，但只有個案**：用 linter 掃一個高星 repo 的 24 個 skill 得 84/100，歸納出邊界不明、指令模糊等共通問題。出處：〈Skill Linter 對 52k-Star Repo 的 84/100 診斷案例：Skill 品質共通模式〉（2026-07-12，見下方 2026-07）。

證據強度：三條地雷各只有一位作者的第一手拆解或工具，沒有第二方重現；慣例兩條也都是單一作者的說明或「沒人反對」，不是量測。

---

## 目前結論

- **Skills 正從「指令封裝」變成「知識框架載體」**：單一職責的寫法自 2026-05 起沒有人再反對，但也還沒有第二方量測（[[topics/community-skills#2026-09]]）。
  - **接下來看什麼：** 第三方 skill 的品質量測（可靠性測試那一類）有了第一個來源：2026-11-19 NVIDIA SkillEvaluator 在安裝前篩品質、安全與語意重疊，仍是單一團隊發布、無採用回報。
- **來源從個人 repo 擴到業者與策展站**：2026-11-12 Jane Street 公開自家 agent skills 集合（描述僅「Agent skills」、內容細節未載），11-13 出現每 8 小時更新、附安全評級的 skills 目錄站；兩者都只有星數與站方自述，沒有使用回饋。
  - 11-26 aiskillstore 市集與微軟 skills-for-copilot-studio 同時點衝上搜尋榜，疑似批次快照效應，不當採用證據。
- **測試的對象從 skill 本身延伸到 agent 的行為**：11-21 對照實驗顯示沒被叫用的 Skill 仍蓋過 CLAUDE.md；11-22 fast-anything 啟用前先重放真實呼叫；11-27 Together AI 發布測試工具 Hurdle。
  - 皆單一來源；Hurdle 有 2 家媒體同日報導、測試方法未載，fast-anything 加速數字為作者自測。
- **做法會隨模型版本靜默失效**：2026-11-03 一位作者靠強迫呼叫不存在工具取得結構化輸出，Opus 5.5 不再配合；10-26 另有一套把「需求沒做到」與「測試寫得太綁死」分開判讀的方法。兩者都是單一作者案例。
- **你的選項：** 寫新 skill 前先把 description 寫成「什麼時候該叫我」的具體條件；skill 一多就檢查清單有沒有被擠掉；要硬擋的規則改用 hook；換模型版本後重跑一次依賴特定輸出格式的 skill。

---

## 給 coding agent 的 Skill 與角色檔：數量、寫法與採用證據

十月本頁收錄的 skill 條目明顯變多，但多數只有 GitHub 星數，沒有採用數據；角色檔（subagent 定義）的寫法則有一份 11 個 repo 的逐檔實測可對照。

**逐月新條目數**
- 7 月 6 則、8 月 9 則、9 月 22 則、10 月 15 則（截至 10-23）。數的是本庫收錄條目（本頁〈技術彙整〉各月子頁標題），不是全網總數；其中含少量課程、樣板與合集，不全是單一 skill。
- 十月的 15 則涵蓋 SEO、UI 設計、學術審稿、資安、創業等垂直領域，多數同時標明相容 Claude Code、Codex、Cursor；成熟度全是 ⏳ 新興。見〈技術彙整〉[[topics/community-skills#2026-10]]。

**角色檔寫法對照**（2026-10-20 對 11 個 repo 與官方文件的實測，單一研究者，未經第二方複現）
- **觸發語互相打架**：[VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) 163 檔與 [wshobson/agents](https://github.com/wshobson/agents) 202 檔，合計 365 檔沒有一檔寫 "MUST BE USED"；wshobson 有 158 檔、[lst97/claude-code-sub-agents](https://github.com/lst97/claude-code-sub-agents) 有 24 檔都寫 "Use PROACTIVELY"，人人都喊就彼此搶觸發。
- **較好的觸發寫法**：以生命週期時點當觸發，如官方 code-reviewer 範例的「寫完或改完程式碼後立即使用」，見[官方 sub-agents 文件](https://code.claude.com/docs/en/sub-agents)。
- **tools 白名單多半沒寫**：wshobson 202 檔中 187 檔沒寫 tools，等於繼承全部工具。社群稽核的類似數字見 [[topics/community-guardrails#2026-09]]（skillcrossroads，87 個 subagent 有 57% 未宣告）。
- **預寫的虛構完工數字**：VoltAgent 舊模板預寫帶數字的完工訊息，[issue #300](https://github.com/VoltAgent/awesome-claude-code-subagents/issues/300) 已證實並關閉；維護者只改了 meta-orchestration 的 9 檔，其餘約 150 檔仍是舊模板。
- **值得抄的契約格式**：wshobson 的 agent-teams（一個檔案一個 owner、固定的發現回報格式）與 VoltAgent meta 新版的三段（Scope and honesty rules、Required inputs、Report back）。
- **官方必填只有兩欄**：name 與 description；寫錯的欄位靜默忽略（官方 sub-agents 文件，同上連結）。

**反向證據**
- r/ClaudeCode 10-22〈[13 個創辦人用 skills，作者自家評測說單用 Opus 已做掉大半](https://www.reddit.com/r/ClaudeCode/comments/1xcl0zp/13_claude_code_skills_for_the_founder_side_of_a/)〉：評測結果是作者自報，無 repo 連結可複現；它說的是「裝了未必更好」，與十月條目數成長並列看。

**官方端**
- Anthropic 宣布把 Agent Skills 開放標準捐贈給 Linux 基金會旗下新成立的 Agentic AI Foundation（AAIF），稱逾 70 個平台已整合（[官方公告](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)，2026-10-22；2026-10-25 查）；公告未說既有 SKILL.md 需要修改。官方 Skills 動態見 [[entities/claude-skills]]。
- 工具規模榜見 [[topics/skill-interest-watch]]；多 agent 角色分工見 [[topics/community-multi-agent]]。

---

## 技術彙整

### 2026-12

#### Kodus／Code Review Bench：開源程式碼審查基準測試把 Amazon Ergo 1.0 加入對象，與 Claude Opus 5.5／Sonnet 對照（2026-12-07）

- **主線：** —
- **核心模式：** Kodus 維護的開源程式碼審查基準測試 Code Review Bench，把 Amazon 剛發布、主打低每 token 價格的開放權重模型 Ergo 1.0 加入測試對象，與 Claude Opus 5.5、Claude Sonnet 5 跑同一套程式碼審查任務對照；Hacker News 32 分。
- **與既有模式的關係：** 補上「可靠性測試」（canary 失敗證據鏈、Caliper pass@k 等，[[topics/community-skills#2026-11]]）之外的「開源基準測試收錄新模型跨廠商對照」取向——既有技巧多測單一 agent／skill 正確性，本則是第三方公開框架；具體分數屬模型對照面，不在本頁覆述，主線填 —。
- **可信度註記：** Hacker News 32 分，作者具名發文、附可查核的開源基準測試專案；每 token 成本與具體審查準確度分數的完整比較表未見報導（細節未載）。
- **來源：** Hacker News；[原文](https://kodus.io/en/amazon-ergo-vs-claude/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊維護的開源基準測試，尚無第三方覆核）

#### EricJujianZou/rederive：反問式 Claude Code skill，逼你重新推導 AI 寫的程式碼背後的設計決策（2026-12-07）

- **主線：** —
- **核心模式：** Claude Code skill，透過反問「這段程式碼你會怎麼設計」逼使用者自己重新推導 AI 寫的程式碼背後的決策，用途是面試或工作中要解釋 AI 寫的程式碼時練習，也能用在想學習的開源 repo；GitHub Search 2,314 星。
- **與既有模式的關係：** 補上「Skills 設計」一個「理解／複述 AI 產出」取向——既有垂直合集多教 agent 怎麼寫（[[topics/community-skills#2026-12]]），本工具反過來逼使用者說得出為什麼；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（2,314★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/EricJujianZou/rederive)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### morganlinton/BeautifulRust：Agent Skills 套件教 coding agent 寫、審查、搬移 idiomatic Rust 程式碼，附測試過的 clippy 設定（2026-12-04）

- **主線：** —
- **核心模式：** 一套 Agent Skills，教 coding agent（相容 Claude Code、Codex、Copilot、Cursor、Gemini CLI）寫出、審查並搬移 idiomatic Rust 程式碼，附一份測試過的 clippy 設定；GitHub Search 2,220 星。
- **與既有模式的關係：** 補上「Skills 設計」既有垂直領域 skill 合集（tradermonty/claude-trading-skills 交易、elementalsouls/Claude-BugHunter 抓漏等，[[topics/community-skills#2026-11]]）一個「特定語言慣用寫法／審查／搬移」專項取向；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（2,220★），遠高於星數「高」門檻（≥1,000★）；forks／issues／近期 commit 佐證本次無 API 權限，未查。
- **來源：** GitHub Search；[GitHub](https://github.com/morganlinton/BeautifulRust)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者合輯，尚無社群採用回饋數據）

#### chrisblattman/claudeblattman：給不寫程式的專業人士用的 Claude Code 入門合輯，含 Skills、agents 與設定指南（2026-12-04）

- **主線：** —
- **核心模式：** 一套針對「不寫程式的專業人士」設計的 Claude Code 入門合輯，含 Skills、agent 定義與環境設定指南；GitHub Search 502 星。
- **與既有模式的關係：** 補上「Skills 設計」既有垂直領域 skill 合集一個「非技術專業人士」讀者取向（既有合集多面向開發者本身，如行銷／內容的 boraoztunc/skills，[[topics/community-skills#2026-12]]）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（502★），無 forks／issues／近期 commit 佐證可查，未另行查證；合輯涵蓋的 Skills／agent 具體數量與個別品質未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/chrisblattman/claudeblattman)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者合輯，尚無社群採用回饋數據）

#### m98/fluent：給 Claude Code 等 coding agent 用的 AI 語言學習工具包（2026-12-04）

- **主線：** —
- **核心模式：** 一套語言學習用的 Skills／工具包，供 Claude Code 與其他 coding agent 使用；GitHub Search 500 星。
- **與既有模式的關係：** 補上「Skills 設計」既有垂直領域 skill 合集一個「語言學習」專項取向（既有垂直取向含交易、資安、創業等，[[topics/community-skills#2026-11]]）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；套件內 Skills 的具體數量與語言學習機制未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/m98/fluent)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具包，尚無社群採用回饋數據）

#### boraoztunc/skills：涵蓋文案、SEO、設計等用途的 Claude Code skills 合輯（2026-12-02）

- **主線：** —
- **核心模式：** Claude Code skills 合輯，涵蓋文案寫作、SEO、設計等多個用途；GitHub Search 500 星。
- **與既有模式的關係：** 補上「Skills 設計」既有垂直領域 skill 合集代表技巧（tradermonty/claude-trading-skills 交易、elementalsouls/Claude-BugHunter 抓漏等，[[topics/community-skills#2026-11]]）一個「行銷／內容創作」垂直取向；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證；合輯內各 skill 的具體數量與個別品質未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/boraoztunc/skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者合輯，尚無社群採用回饋數據）

### 2026-11

#### Together AI／Hurdle：開源工具，專門測試 Claude Code、Codex 等 coding agent 的表現（2026-11-27）

- **主線：** —
- **核心模式：** Together AI 發布開源工具 Hurdle，用於測試 Claude Code、Codex 等 coding agent 的表現，供開發者評估或 benchmark 自己的 agent 工作流穩定性。
- **與既有模式的關係：** 補上「可靠性測試」一個「具名業者發布通用 agent 測試工具」取向——既有代表技巧多是個人作者單點量測，本則為已知 AI 業者發布的通用測試工具；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 原始互動數為 0，惟 eWeek 等至少 2 個獨立來源同日報導，非單一轉載；工具具體測試方法與涵蓋範圍未見報導（細節未載）。
- **來源：** Google News／eWeek；[報導連結](https://news.google.com/rss/articles/CBMiiAFBVV95cUxNQUJZcXotbDFFTGtSWFZOMzFVcGRqNElqaER6cHVvSWR4blpBNmduSlV5UXUwd2VXY0tLUUVfbjF3MWVNVUhlNjVTZldTYVRSeXdMaE5WWlNjRjRvTC1YQURaYU5mclZzWWFMZ0dNZXVGQm9NYmpYR3owd2pabmhkZTI1RlBYeGd3?oc=5)
- **成熟度：** ⏳ 新興（本庫首次收錄，業者剛發布，尚無採用回饋數據）

#### 同日 3 款 Claude Code 周邊工具／skill 市集同步衝上 GitHub 搜尋榜：cc-thingz、aiskillstore、skills-for-copilot-studio（2026-11-26）

- **主線：** —
- **核心模式：**
  - umputun/cc-thingz：Claude Code 雜項小工具集合（500★）
  - aiskillstore/marketplace：主打「安全審核過」的 Claude／Codex／Claude Code skill 市集，一鍵安裝（500★）
  - microsoft/skills-for-copilot-studio：微軟官方釋出，用 YAML 建構 Copilot Studio agent 的 skill，含結構驗證與範本，相容 Claude Code 等多款工具（500★）
  - 同日另有一份教人用商業虛擬信用卡修復 Claude 3.7 被拒的教學文件衝到 113 星，使用前應先確認是否牴觸服務條款，未單獨收錄為節點
- **與既有模式的關係：** 補上「Skills 設計」一個「skill 市集／目錄站同日批量湧現」訊號——三個 500★ 倉庫同一時間點同步達標，疑似批次快照效應，非單一工具採用熱度；主線填 —。
- **可信度註記：** 四者僅有 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證；三個 500★ 倉庫同一時間點（19:43 UTC）同步達標，疑似批次快照效應，真實熱度未能進一步驗證。
- **來源：** GitHub Search；[cc-thingz](https://github.com/umputun/cc-thingz)（500★）、[aiskillstore/marketplace](https://github.com/aiskillstore/marketplace)（500★）、[skills-for-copilot-studio](https://github.com/microsoft/skills-for-copilot-studio)（500★）
- **成熟度：** ⏳ 新興（本庫首次收錄，三者皆為市集／目錄型 skill 收藏而非單一可複用技巧，尚無第三方採用回饋數據）

#### EL4CTEO/fast-anything：驗證式把程式碼效能熱點搬成 Rust，agent 動手寫、工具重放真實呼叫證明結果一致才啟用（2026-11-22）

- **主線：** —
- **核心模式：** `fast-anything go --agent claude -- <跑程式>` 一條指令跑完迴圈：側寫找出耗時函式，讓 agent 把它搬成 Rust crate，重放最多 500 筆真實呼叫＋生成邊界案例，數值與錯誤對得上才啟用該版本。
- **與既有模式的關係：** 補上「可靠性測試」一個「啟用前先重放真實呼叫＋生成邊界案例證明行為一致」取向——既有代表技巧測的是測試本身的失敗原因，本則測的是 agent 改寫的程式碼是否真的行為等價，也呼應「規格驅動開發」（先產出一份 TASK.md 規格再讓 agent 實作）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Hacker News 136 分＋GitHub Search，共 2 來源，非單憑星數；`git clone` 查核 CHANGELOG 列 0.6.1–0.7.0 多版演進、多位具名外部貢獻者與對應 issue，非單日灌水；14×–116× 加速數字為作者自測，非本站複現。
- **來源：** Hacker News ＋HN Repo Bridge；[GitHub](https://github.com/EL4CTEO/fast-anything)
- **成熟度：** ⚡ 活躍（多版本演進、有外部貢獻者與對應 issue，惟加速數字僅作者單方量測）

#### enjoy_kumawat：用真實 `claude -p` 跑對照實驗，證明一個沒被叫到的 Skill 仍蓋過 CLAUDE.md 與 AGENTS.md 的指示（2026-11-21）

- **主線：** —
- **核心模式：** 作者在獨立於真實專案的拋棄式 fixture 裡，同時放 AGENTS.md、CLAUDE.md 與一個 Skill 三份互相衝突的指示，用真實 headless `claude -p` 跑一系列對照實驗；結果顯示即使沒有明確叫用該 Skill，它仍蓋過 CLAUDE.md 與 AGENTS.md 的指示——不是憑印象猜測，是跑出來的對照結果。
- **與既有模式的關係：** 補上「可靠性測試」一個「規則優先序實測」取向——既有代表技巧（canary 證據鏈、requirement failure／test coupling 判讀框架）測的是程式碼或測試本身對不對，本則測的是 agent 到底聽哪一份指示，也呼應「CLAUDE.md 管理」；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** dev.to 僅 4 讚，依本類別「內容判斷、不看讚數」規則收錄——內容為可複現的第一手對照實驗（拋棄式 fixture＋真實 `claude -p` 呼叫），非 SEO 彙整文；具體觸發路徑與 Skill 內容細節未見完整引述（細節未載）。
- **來源：** dev.to／#claudecode；[原文](https://dev.to/enjoy_kumawat/a-skill-i-never-invoked-overruled-my-claudemd-anyway-144c)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者實驗，未見第三方複現）

#### elementalsouls/Claude-BugHunter：抓漏與紅隊用 Claude Code skill 合集，82 個 skill、15 個斜線指令，含 681 個已揭露報告範式（2026-11-21）

- **主線：** —
- **核心模式：** 聚焦抓漏（bug hunting）與外部紅隊工作的 Claude Code skill 合集，含 82 個 skill、15 個斜線指令，整理跨 24 類核心漏洞的 681 個已揭露報告範式，另含企業身分與基礎設施攻擊矩陣。
- **與既有模式的關係：** 補上「Skills 設計」一個「攻擊性安全研究垂直領域 skill 庫」取向——既有做法多是生產力或創作領域封裝，本則延伸到紅隊／抓漏場景；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 星速偵測收錄（近 2 天 +3,372 星，約 1,686 星/日），累積 15,587 星，無 forks／issues／近期 commit 佐證可查，未另行查證；82 個 skill 與 681 個報告範式的具體清單未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/elementalsouls/Claude-BugHunter)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，星速異常偏高，尚無第三方採用或複現數據）

#### threerocks/article2media：文章或影片逐字稿一鍵轉小紅書圖文、長圖、公眾號排版與 AI 配音短影音的自驗收 Skill（2026-11-21）

- **主線：** —
- **核心模式：** 把一篇文章或一支影片（抖音、B 站、YouTube 先轉逐字稿）一鍵轉成小紅書圖文、雜誌長圖、公眾號排版與 AI 配音口播短影音，21 套主題可選，產出前自動驗收，零 npm 依賴。
- **與既有模式的關係：** 補上「Skills 設計」一個「內容再製＋自動驗收」取向——既有地雷多指出品質量測仍靠人工或第三方工具（SkillEvaluator 等，[[topics/community-skills#2026-11]]），本則把「產出前自動驗收」做進 skill 本體；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（517★），無 forks／issues／近期 commit 佐證可查，未另行查證；21 套主題清單與「自動驗收」具體判準未見報導（細節未載）。
- **來源：** GitHub Search；[GitHub](https://github.com/threerocks/article2media)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### NVIDIA/SkillEvaluator：多層級框架評估 AI agent skills／plugins 品質，含安全掃描與語意重疊偵測（2026-11-19）

- **主線：** —
- **核心模式：** NVIDIA 發布的多層級框架，評估 AI agent skills 與 plugins 品質：品質門檻、安全掃描、harness 相容性檢查、語意重疊偵測、合成評測資料集生成，以及量測 skill 對 agent 實際行為影響的 live agent evaluation；附可重用 CI 範本；GitHub Search 4,067 星。
- **與既有模式的關係：** 補上「可靠性測試」既有代表技巧（0xnyn/canary 的失敗證據鏈等，[[topics/community-skills#2026-11]]）一個「skill 本身品質怎麼評」的上游取向——既有做法多驗證單次執行結果，本則在 skill 安裝前就篩掉低品質或重疊的 skill；大廠具名發布，非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 星速偵測收錄（近 2 天 +774 星，約 387 星/日），無 forks／issues／近期 commit 佐證可查，未另行查證；來源方為 NVIDIA 官方帳號。
- **來源：** GitHub Search；[GitHub](https://github.com/NVIDIA/SkillEvaluator)
- **成熟度：** ⏳ 新興（本庫首次收錄，星速偏高，尚無第三方採用或複現數據）

#### 同日兩款 Code-rendered 影片 Skill：AbubakrChan/product-launch-motion（商品發佈動畫）、win4r/video-director（HTML/Canvas → MP4 把關流程）（2026-11-19）

- **主線：** —
- **核心模式：**
  - AbubakrChan/product-launch-motion：Claude Code skill，從程式碼產出 Dribbble 等級商品發佈影片——單一形狀不剪接、彈簧動畫、游標驅動每個變化、節拍同步音效、60fps 動態模糊；v2 建議搭配 Claude Opus 5.5；505 星。
  - win4r/video-director：Claude skill，專責指導、建置與驗證「程式碼渲染影片」（HTML/Canvas → MP4）：原則、關卡式流程（gated workflow）、QA script 與 evals；503 星。
- **與既有模式的關係：** 補上「Skills 設計」既有 code-rendered 影片做法（[[topics/community-skills#2026-10]]）兩個新取向：product-launch-motion 把產出規格寫死進 skill；video-director 把驗證步驟獨立成技能本體；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 兩者皆僅有 GitHub Search 星數（505★／503★），無 forks／issues／近期 commit 佐證可查，未另行查證；具體 QA script／evals 內容未見報導（細節未載）。
- **來源：** GitHub Search；[product-launch-motion](https://github.com/AbubakrChan/product-launch-motion)（505★）、[video-director](https://github.com/win4r/video-director)（503★）
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 0xnyn/canary：QA harness 搭配螢幕錄影、console log、network HAR 與 Playwright trace 的完整證據鏈（2026-11-18）

- **主線：** —
- **核心模式：** 專為 Claude Code 寫的端對端測試打造的 QA harness，測試失敗時附上螢幕錄影、console log、network HAR 與 Playwright trace 的完整證據鏈；GitHub Search 500 星。
- **與既有模式的關係：** 補上「可靠性測試」既有代表技巧（Caliper pass@k 量測、Skill Linter 等，[[topics/community-skills#2026-11]]）一個「失敗證據鏈」取向——既有做法多判斷失敗原因或量化分數，本則補齊失敗當下可重現的完整證據；主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/0xnyn/canary)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### tradermonty/claude-trading-skills：股票與交易專用 Claude Code skills 合集，8 天內暴增 1,647 星（2026-11-15）

- **主線：** —
- **核心模式：** 針對股票／交易投資者的 Claude Code skills 合集：市場分析、技術圖表、經濟日曆、篩股器與交易策略開發；近 8 天新增約 1,647 星（約 206 星/日），GitHub Search 5,324 星。
- **與既有模式的關係：** 屬垂直領域 Skills 合集，與資安、SEO 等職能 skills 合集同屬「整套流程包成 skill」做法，換成交易領域；垂直合集不進模式概覽表，主線填 —。
- **可信度註記：** 星速異常（8 天 +1,647 星）；`git clone` 查核 commit 記錄，11-14／11-15 有 tradermonty、narutomanchester、Saim Shafique 等多位不同帳號提交並合併 PR，非單一帳號灌水；forks／issues 無 API 權限，未查。
- **來源：** GitHub Search；[GitHub](https://github.com/tradermonty/claude-trading-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，多名貢獻者持續開發，尚無第三方量化採用數據）

#### aa1143/NamiAgent：零基礎 AI Agent 教程，同時是可在本機跑的 agent（2026-11-13）

- **主線：** —
- **核心模式：** 零基礎入門 AI Agent 教程，同時是一個能在本機執行的 agent：讀寫檔案、執行指令、MCP、長期記憶，附網頁端顯示每一步；從 100 行最小循環開始逐課疊加能力，最後拆解 Claude Code、Codex 等主流 agent 的實作方式；GitHub Search 517 星。
- **與既有模式的關係：** 屬課程／教材類資源盤點，與 09-30 decodingai-magazine/building-a-coding-agent-from-scratch-course、09-24 Callous-0923/agent-study 同屬「從零打造 agent」教學課程，差異是本則附可執行的最小 agent 本體；課程型資源不進模式概覽表，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（517★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/aa1143/NamiAgent)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者教材與工具，尚無社群採用回饋數據）

#### zhuyansen/agent-skills-hub：安全評級、每 8 小時更新的開源 Claude skills／MCP／agent 工具目錄站（2026-11-13）

- **主線：** —
- **核心模式：** AgentSkillsHub（agentskillshub.top）彙整開源 Claude skills、MCP 伺服器與 AI agent 工具，依安全等級分類，每 8 小時刷新；GitHub Search 502 星。
- **與既有模式的關係：** 屬策展型資源清單，與同作者 10-10 已收錄的 zhuyansen/awesome-claude-video-skills（[[topics/community-skills#2026-10]]）同屬「安全評級＋分類目錄」做法，擴大到全品類 skills／MCP／工具；清單彙整不進模式概覽表，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（502★），無 forks／issues／近期 commit 佐證可查，未另行查證；安全評級由該站自評，未經本庫查證。
- **來源：** GitHub Search；[GitHub](https://github.com/zhuyansen/agent-skills-hub)
- **成熟度：** ⏳ 新興（本庫首次收錄，策展型資源站，尚無社群採用回饋數據）

#### janestreet/agent_skills：Jane Street 公開的 agent skills 集合，近 2 天新增 4,049 星（2026-11-12）

- **主線：** —
- **核心模式：** Jane Street 公開的 agent skills 集合；GitHub 描述僅「Agent skills」（細節未載）。
- **與既有模式的關係：** 補上「Skills 設計」一個「具名金融業者公開自家 skills」的案例，與既有收藏型條目（obsidian-skills 等，[[topics/community-skills#2026-11]]）並列；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 星速偵測：近 2 天 +4,049 星（約 2,024 星/日）；GitHub 查證日 2026-11-14：8,143 星、526 forks、9 個 open issues、2026-11-03 建立並 push 後無更新；skill 內容未讀，採用回饋未見。
- **來源：** GitHub Search；[GitHub](https://github.com/janestreet/agent_skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，星數成長快但尚無採用回饋）

#### 同日兩個 Skills 收藏：obsidianmd/obsidian-skills（Obsidian 格式）、phuryn/product-engineering（產品開發全流程 44 skill）（2026-11-11）

- **主線：** —
- **核心模式：**
  - obsidianmd/obsidian-skills：教 agent 使用 Obsidian CLI 與 Markdown、Bases、JSON Canvas 等開放格式（51,669★，2026-01 出生，本庫首次收錄）
  - phuryn/product-engineering：44 個 skill，作者自述取自三個上線產品，流程為決定做什麼、用 Claude Code 或 Codex 實作、由第二個模型審查、發布（523★）
- **與既有模式的關係：** 補上「Skills 設計」兩種收藏形態：obsidian-skills 是單一工具格式的 skill 包，product-engineering 是把產品開發各階段串成一組 skill，並把「第二個模型審查」寫進流程；主線填 —。
- **可信度註記：** 查證日 2026-11-14（GitHub API）：obsidian-skills 52,238 星、3,713 forks、2 個 open issues、最近 push 2026-11-11。
  - product-engineering 568 星、75 forks、0 個 open issues、最近 push 2026-11-11、建立於 2026-10-29。
  - 兩者 forks 皆達星數約 1/10，但 product-engineering 無 issue 往來；「取自三個上線產品」為作者自述，未驗證。
- **來源：** GitHub Search；[obsidian-skills](https://github.com/obsidianmd/obsidian-skills)（51,669★）、[product-engineering](https://github.com/phuryn/product-engineering)（523★）
- **成熟度：** ⏳ 新興（product-engineering 建立不滿三週；obsidian-skills 星數高但尚無採用回饋內容）

#### 同日三款 Skills 設計新實作：teardown（機器拆解 3D 模擬器）、code-animation-prompts（程式碼動畫提示詞庫）、mobile-app-ui-design（行動應用 UI／UX 設計）（2026-11-04）

- **主線：** —
- **核心模式：**
  - elvarofficial/teardown：Claude Code skill 把任何機器轉成可拆解檢視的 3D 模擬器（1,869★）
  - XiaoyeCodes/code-animation-prompts：封裝 341 種程式碼動畫風格提示詞、196 張參考靜態畫面與離線挑選器，做成可一鍵匯入的 Claude Code／Codex skill，支援 HTML 影片渲染（517★）
  - ceorkm/mobile-app-ui-design：專為 Claude Code 設計的行動應用 UI／UX 設計 skill（501★）
- **與既有模式的關係：** 補上「Skills 設計」三個新垂直：teardown 補教學／產品拆解展示一類 3D 視覺化技能；code-animation-prompts 補技術內容／教學影片的程式碼動畫提示詞庫；mobile-app-ui-design 補行動應用介面設計稿產出；主線填 —。
- **可信度註記：** 三者僅有 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[teardown](https://github.com/elvarofficial/teardown)（1,869★）、[code-animation-prompts](https://github.com/XiaoyeCodes/code-animation-prompts)（517★）、[mobile-app-ui-design](https://github.com/ceorkm/mobile-app-ui-design)（501★）
- **成熟度：** ⏳ 新興（三者皆本庫首次收錄，單一作者或小團隊工具，尚無社群採用回饋數據）

#### 「The model that wouldn't be forced」：強迫呼叫不存在工具取得結構化輸出的技巧，在 Opus 5.5 上失效（2026-11-03）

- **主線：** —
- **核心模式：** 作者原本靠強迫 Claude 呼叫一個不存在的工具來取得結構化輸出，Opus 5.5 不再配合這招，修法是放棄這個技巧，改用別的方式取得結構化輸出。
- **與既有模式的關係：** 補上「可靠性測試」一個反例：舊的 structured-output 變通技巧隨模型版本升級靜默失效，與既有「公開 skill 觸發寫法不可靠」「skill 品質量得出來但只有個案」同屬「做法會隨版本或環境悄悄失效」一類；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** dev.to 單一作者第一手實作，按讚數為 0（dev.to 讚數不可信，依內容判讀收錄），未見其他來源覆核。
- **來源：** dev.to；[原文](https://dev.to/phpboyscout/the-model-that-wouldnt-be-forced-16nc)
- **成熟度：** ⏳ 新興（單一作者案例，尚無第三方驗證此失效普遍性）

#### aaitor/skill-video-studio：串接瀏覽器與終端，自動產出附配音與多語字幕的產品示範影片 Skill（2026-11-02）

- **主線：** —
- **核心模式：** Claude Code skill，串接瀏覽器與終端自動化產出產品示範影片，附專業配音與多語字幕；作者自述開發新產品時常把精力全放在打造功能本身，行銷、教學文件與示範影片這類推廣素材反而長期被忽略，此 skill 補上這塊。
- **與既有模式的關係：** 補上「Skills 設計」一個「產品推廣／示範影片生成」取向——既有做法多聚焦程式碼、UI 或文件類技能，本則首次把 skill 用在產品發布後的行銷素材產出；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Hacker News ＋ HN Repo Bridge 兩個來源合計 113 分，互動量達中等實測水準；具體配音與字幕品質未見第三方驗證。
- **來源：** Hacker News ＋ HN Repo Bridge；[GitHub](https://github.com/aaitor/skill-video-studio)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### 同日三款 Skills 設計新實作：pixelfx（像素特效生成）、ai-shortfilm-prompts（電影分鏡提示詞）、dotnet-skills（.NET 技能目錄）（2026-11-01）

- **主線：** —
- **核心模式：**
  - patch-gg/pixelfx：244 種像素藝術特效各自為一小段程式碼，並附 Claude Code skill，讓使用者依現有特效的程式慣例自製新特效（2,351★）
  - jnMetaCode/ai-shortfilm-prompts：Claude Code Skill 把任意想法轉成 Sora／Kling／Veo／Seedance 可直接使用的電影化分鏡提示詞，21 種類型模板、五階段結構，並附 eval 測試（506★）
  - managedcode/dotnet-skills：目前最大型的 .NET 專屬技能收藏之一，提供目錄、CLI 與編排 agent，同時相容 Codex、Claude Code、GitHub Copilot、Gemini、Junie（500★）
- **與既有模式的關係：** 補上「Skills 設計」三個新取向：pixelfx 為像素藝術生成＋依慣例自製新效果；ai-shortfilm-prompts 補影片／動態設計垂直，走 eval 測試過的結構化分鏡提示詞；dotnet-skills 補單一垂直領域技能合集一個「目錄＋CLI＋跨工具編排」規模；主線填 —。
- **可信度註記：** 三者僅有 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[pixelfx](https://github.com/patch-gg/pixelfx)（2,351★）、[ai-shortfilm-prompts](https://github.com/jnMetaCode/ai-shortfilm-prompts)（506★）、[dotnet-skills](https://github.com/managedcode/dotnet-skills)（500★）
- **成熟度：** ⏳ 新興（三者皆本庫首次收錄，單一作者或小團隊工具，尚無社群採用回饋數據）

### 2026-10

#### Oldcircle/geo-sleuth：多來源證據交叉比對判斷照片拍攝地點並展示推理過程的 agent skill（2026-10-28）

- **主線：** —
- **核心模式：** Claude Code skill：綜合 OpenStreetMap 地理幾何、海拔天際線比對、衛星影像與街景等多種證據來源判斷一張照片的拍攝地點，並展示完整推理過程；相容 Claude Code、Codex、Cursor、Gemini CLI、OpenCode、GitHub Copilot 六款工具。
- **與既有模式的關係：** 「Skills 設計」類別首次出現「多來源證據交叉比對＋展示推理過程」取向的代表技巧，與既有視覺品味校正類（tastemaker、taste-skill）用途與方法皆不同，不合併；主線填 —。
- **可信度註記：** 持續追蹤一個月的星數軌跡（502★→4408★，2026-09-28～2026-10-28），非單日暴增；仍無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Oldcircle/geo-sleuth)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### codeswithroh/tastemaker：用參考圖與開發者個人品味校正 AI 生成介面（2026-10-26）

- **主線：** —
- **核心模式：** Claude Code skill，讓 AI 產出的 UI 設計依據真實參考圖片與一份持久保存的「每位開發者個人品味檔案」校正，取代泛用的 AI 風格預設樣板。
- **與既有模式的關係：** 與 10-14 的 Leonxlnx/taste-skill、oil-oil/oil-ui 同屬「Skills 設計」的「視覺品味／防 AI 樣板感」取向，差異在依據「參考圖＋per-developer 持久品味檔案」校正，方法不同暫不合併；主線填 —。
- **可信度註記：** GitHub Search 500 星，無 forks／issues／近期 commit 佐證可查；星數未見異常增長，暫依現有數字收錄。
- **來源：** GitHub Search；[GitHub](https://github.com/codeswithroh/tastemaker)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Reddit：把「需求沒做到」與「測試寫得太綁死」兩種失敗原因分開判讀的方法（2026-10-26）

- **主線：** —
- **核心模式：** 作者用 Claude Code（Opus 5.5）依 FastAPI 官方 OpenTelemetry 功能文件、範例與公開介面規格重建該功能，提出一套判讀方法：agent 測試失敗時，先區分是「需求本身沒做到」（requirement failure）還是「測試寫得太綁死實作細節」（test coupling），避免被測試失敗訊息誤導排查方向。
- **與既有模式的關係：** 本頁「可靠性測試」類別自 07-12（Caliper pass@k 指標測試、Skill Linter）之後首次出現新代表技巧，聚焦先前未覆蓋的子問題——「測試失敗時怎麼判斷真失敗」；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文，惟屬具體第一手測試方法論與可複用的判讀框架，依內容判斷收錄）。
- **來源：** 「How I separated requirement failures from test coupling in a Claude Code run」— Reddit r/ClaudeCode；[原文](https://www.reddit.com/r/ClaudeCode/comments/1xg24ji/how_i_separated_requirement_failures_from_test/)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者方法論，尚無第二方重現）

#### Masriyan/Claude-Code-CyberSecurity-Skill：22 個資安專用 Claude Code Skills 合集，涵蓋攻防、情報與合規（2026-10-23）

- **主線：** —
- **核心模式：** 22 個生產等級 Claude Code Skills 合集，供資安專業人員使用，涵蓋攻擊性安全、防禦操作、逆向工程、威脅狩獵與情報、紫隊演練、CSOC 自動化、AI/LLM 安全、行動裝置、OT/ICS、GRC 與軟體供應鏈安全；GitHub Search 503 星。
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧（drawio-skill、geo-score 等多為單一用途 skill）一個「單一垂直領域（資安）22 個 skill 整批合集」的規模取向；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（503★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Masriyan/Claude-Code-CyberSecurity-Skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### wataru-maeda/react-native-boilerplate：React Native 樣板內建 AGENTS.md 規則與 skills，一次相容 3 款 AI coding agent（2026-10-21）

- **主線：** —
- **核心模式：** Production-ready React Native 樣板（Expo SDK 58、React 19.3、Expo Router、Redux Toolkit、TypeScript、Maestro E2E），內建 AGENTS.md 規則與 skills，同時相容 Claude Code、Codex、Cursor；GitHub Search 520 星。
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧（mxyhi/ok-skills、kharmanskyi/open-steps 等多工具相容範本集）一個「專案樣板內建 agent 規則」取向——既有做法多是獨立發布的 skill／範本合輯，本則改把 AGENTS.md 規則與 skills 直接內嵌進可直接起案的 app 樣板；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（520★），無 forks／issues／近期 commit 佐證可查，未另行查證；具體規則內容未見細節，僅標題與簡短描述可用。
- **來源：** GitHub Search；[GitHub](https://github.com/wataru-maeda/react-native-boilerplate)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### oil-oil/draw-ui：UI 設計 skill 反向走「截圖重建回頁面」，與同作者 oil-ui 互補（2026-10-20）

- **主線：** —
- **核心模式：** Claude Code／Codex 用的 UI 設計與重建 skill：輸入截圖，由 skill 出設計稿並還原成可用頁面程式碼（screenshot to code）；GitHub Search 506 星。
- **與既有模式的關係：** 補上「Skills 設計」既有 UI／前端視覺取向（oil-oil/oil-ui、taste-skill）第三個方向，從截圖直接重建頁面；同作者稍早已有 oil-ui（2026-10-14），機制不同暫不合併；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（506★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/oil-oil/draw-ui)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### mxyhi/ok-skills：給 Codex、Claude Code、Cursor、OpenClaw 等相容工具共用的技能與 AGENTS.md 範本集（2026-10-19）

- **主線：** —
- **核心模式：** 整理給 Codex、Claude Code、Cursor、OpenClaw 等相容 SKILL.md 格式工具共用的編碼代理技能與 AGENTS.md 範本集；GitHub Search 累積 500 星。
- **與既有模式的關係：** 補上「Skills 設計」一個「跨工具共用技能與 AGENTS.md 範本」取向——既有代表技巧多鎖定單一垂直領域（SEO、圖表、學術審稿等），本則走通用範本集、強調跨 Codex／Cursor／OpenClaw 相容；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/mxyhi/ok-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Illyism/seo-skills：給 Claude Code、Cursor、Codex 的 SEO 全流程 skill 組（2026-10-16）

- **主線：** —
- **核心模式：** 一組 SEO 相關 agent skills，涵蓋 SEO 自動巡檢、標題標籤優化、部落格內容更新、backlink、顧客旅程分析、影片逐字稿與文案撰寫；GitHub Search 506 星。
- **與既有模式的關係：** 補上「Skills 設計」一個「SEO 垂直領域全流程」取向——與既有 open-steps（平實語言報告）、headcount（組織化 skill 目錄）不同領域，本則把 SEO 工作流拆成多個可組合 skill；SEO 工作與 codebase 規模無關，暫填 —。
- **可信度註記：** 僅取得 GitHub Search 星數（506★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Illyism/seo-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Aryanutkarsh/SeeCode：給 Claude 與其他 coding agent 的動態可互動圖表，由簡短 JSON 規格產生（2026-10-16）

- **主線：** —
- **核心模式：** 從一份簡短 JSON 規格產生動畫、可互動探索的圖表，供 Claude 與其他 coding agent 使用；GitHub Search 515 星。
- **與既有模式的關係：** 補上「Skills 設計」的「圖表規格語言」取向，與 reladraw、drawio-skill 同屬圖表類，但走「JSON 規格＋動畫可互動探索」而非靜態 draw.io；原始描述簡略，分類暫依最接近者歸入，週更時可再判；與 codebase 規模無關，主線暫填 —。
- **可信度註記：** 原始描述僅一句話可用，依日報段落判讀；僅取得 GitHub Search 星數（515★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Aryanutkarsh/SeeCode)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### Leonxlnx/taste-skill：給 coding agent 加上「品味」的 agent skill——藝術指導、參考圖片比對與瀏覽器自檢，取代泛用 AI 風格頁面（2026-10-14）

- **主線：** —
- **核心模式：** Agent skill 讓 coding agent 產出網頁前先建立藝術指導（art direction）、比對參考圖片，再用瀏覽器實際檢視渲染結果，取代直接生成「一看就是 AI 做的」泛用頁面樣式；GitHub Search 96,073 星（存量盤點，2026-02-19 建倉，本庫首次收錄）。
- **與既有模式的關係：** 為「Skills 設計」補上「視覺品味／防 AI 樣板感」取向，與同日 oil-oil/oil-ui（見下）同鎖定 UI／前端視覺，差異在本則走「藝術指導＋參考圖比對＋瀏覽器自檢」，oil-ui 走「多方案並排比較＋截圖細修」，方法不同暫不合併；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 經查 forks 6,535（約星數 6.8%，接近 1/10 健康區間），倉庫今日仍有 push 活動，非純刷星空殼；open issues 為 0，無法排除低活躍度。
- **來源：** GitHub Search；[GitHub](https://github.com/Leonxlnx/taste-skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### oil-oil/oil-ui：給 AI Agent 用的 UI 設計 skill——探索多個設計方向、並排比較、依真實截圖細修（2026-10-14）

- **主線：** —
- **核心模式：** UI 設計 skill，給 Claude Code、Codex 等 coding agent 用：先產生多個風格迥異的設計方向，再並排比較，最後依實際截圖反覆細修；GitHub Search 1,466 星。
- **與既有模式的關係：** 與上則 Leonxlnx/taste-skill 同屬「Skills 設計」補上的 UI／前端視覺取向，差異見上；兩套機制不同，暫不合併為一列（推論：此垂直細分可能持續出現多個競品）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** forks 僅 79（約星數 5.4%，低於 1/10 健康區間），但 2026-09-30 建倉、10-14 已破千星成長快速，倉庫今日仍有 push 活動；單一訊號不足判定造假，列為需留意的星數成長速度。
- **來源：** GitHub Search；[GitHub](https://github.com/oil-oil/oil-ui)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### claesbackman/AI-research-feedback：給學術研究審查用的 Claude Code Skills 合集（2026-10-14）

- **主線：** —
- **核心模式：** 一組 Claude Code skills，供學術研究論文審查流程使用，由作者 Claes Bäckman 開發；GitHub Search 500 星。
- **與既有模式的關係：** 為「Skills 設計」再補一個垂直領域——學術研究審查，與既有創業商業（emotixco/claude-skills-founder）、金融分析（RKiding/Awesome-finance-skills）等領域垂直合集同類，服務對象換成學術審稿；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 經查 forks 93（約星數 18.6%，高於 1/10 健康區間），倉庫今日仍有 push 活動。
- **來源：** GitHub Search；[GitHub](https://github.com/claesbackman/AI-research-feedback)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### proffesor-for-testing/agentic-qe：Agentic QE Fleet，給 Coding Agent 用的開源 AI QA／QE 測試平台（2026-10-14）

- **主線：** —
- **核心模式：** 開源 AI 驅動 QA／QE 平台，設計給 coding agent 使用（與 Claude Code 搭配最佳），內建一組專職 agent 與 skill，支援產品 SDLC 各階段的測試活動；基於作者先前的 Agentic QE Framework；GitHub Search 500 星、100 forks、74 個開放 issue。
- **與既有模式的關係：** 為「可靠性測試」補上「多 agent 測試艦隊」取向——既有該類別做法多是單一 linter／pass@k 量測工具（Caliper、Skill Linter），本則把測試活動拆給多個專職 agent 執行；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** forks/星數比約 20%（100/500），74 個開放 issue 顯示有真實使用者互動，非純刷星空殼。
- **來源：** GitHub Search；[GitHub](https://github.com/proffesor-for-testing/agentic-qe)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，有真實 issue 互動但尚無社群採用回饋數據）

#### nateherkai/scroll-craft：打造高質感 scroll-driven 網站的 agent skill，相容 Claude Code、Codex，另有 plugin 版（2026-10-10）

- **主線：** —
- **核心模式：** Agent skill，用來產生高質感、滾動視差（scroll-driven）的沉浸式網站，相容 Claude Code、Codex 等 coding agent，同時提供 Claude Code plugin 版本；GitHub Search 3,027 星，24 小時內衝上榜，為本輪社群條目星數成長最快者。
- **與既有模式的關係：** 為「Skills 設計」補上「網站視覺設計」這個垂直領域——既有做法多鎖定知識框架化、創業商業產出或程式碼品質，本則把 skill 的服務對象換成前端視覺／動效設計；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（3,027★），24 小時內暴衝，無 forks／issues／近期 commit 佐證可查，未另行查證，列為需留意的星數異常訊號。
- **來源：** GitHub Search；[GitHub](https://github.com/nateherkai/scroll-craft)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### GTKottman/mortiflix-oss：本機跑的動態設計工作室，Claude 逐階段產出影片、每階段待人核准（2026-10-10）

- **主線：** —
- **核心模式：** 在使用者自己機器上跑的 motion design studio，由 Claude 逐步驟產出影片，每個階段都需使用者核准才進入下一步；需自備 Claude Code 或 API key；GitHub Search 516 星。
- **與既有模式的關係：** 為「Skills 設計」補上「影片／動態設計」垂直領域，並帶一個新機制——逐階段人工核准（而非一次性生成）；既有做法（知識框架化、商業產出、程式碼品質等）多是一次性或連續執行，本則把人類核准點嵌進多階段生成流程；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（516★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/GTKottman/mortiflix-oss)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### zhuyansen/awesome-claude-video-skills：180 個「讓 coding agent 做影片」skill／工具倉庫的分類清單，各附安全評級（2026-10-10）

- **主線：** —
- **核心模式：** 彙整讓 Claude Code、Codex 等 coding agent 製作影片的開源 skills／工具包，依類型分類收錄 180 個 repo，每個附安全評級，提供中英雙語；GitHub Search 525 星。
- **與既有模式的關係：** 屬策展型資源清單，與既有「課程／教材類資源盤點」同類，但聚焦「影片生成」skill 生態而非教學課程；本則為清單彙整、非單一工具，不進模式概覽表；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（525★），無 forks／issues／近期 commit 佐證可查，未另行查證；清單安全評級由該 repo 作者自評，未經本庫查證。
- **來源：** GitHub Search；[GitHub](https://github.com/zhuyansen/awesome-claude-video-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，策展型資源清單，尚無社群採用回饋數據）

#### emotixco/claude-skills-founder：給創業者的 Claude Code Skills，從終端機產出產品簡報、競品分析、定價策略、募資 deck 與 GTM 計畫（2026-10-07）

- **主線：** —
- **核心模式：** 一套 Claude Code skills，鎖定創業者族群，從終端機直接產出產品簡報、競品分析、定價策略、募資 pitch deck 與 go-to-market 計畫；GitHub Search 507 星。
- **與既有模式的關係：** 為「Skills 設計」補上「創業商業面」這個垂直領域——既有 rsmdt/the-startup 訴求工程面「生產級」技能集合，本則改鎖定非工程的商業產出（簡報、定價、GTM），兩者取向不同、不合併；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（507★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/emotixco/claude-skills-founder)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一作者工具，尚無社群採用回饋數據）

#### kharmanskyi/open-steps：給 Claude Code、Codex、Cursor、Gemini CLI 的平實語言 agent skills（2026-10-02）

- **主線：** —
- **核心模式：** 跨 Claude Code、Codex、Cursor、Gemini CLI 的平實語言 agent skills，產出誠實的 session 報告與直白結論、可依循的步驟；MIT 授權；GitHub Search 1,078 星。
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧（知識框架化、drawio-skill、personal-os-skills、reladraw、geo-sleuth、geo-score 等）一個「誠實回報」取向——既有做法多聚焦知識封裝或流程自動化，本則鎖定「不浮誇、說真話」的 session 報告風格；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,078★），無 forks／issues／近期 commit 佐證可查，未另行查證；近 3 天星數穩定成長（1,071→1,077→1,078），非短時間異常暴衝。
- **來源：** GitHub Search；[GitHub](https://github.com/kharmanskyi/open-steps)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

### 2026-09

#### Anionex/agent-vision-toolkit：為純文字模型補視覺能力的工具箱與 skill（2026-09-30）

- **主線：** —
- **核心模式：** 為純文字模型「看圖」設計的視覺工具箱與 skill，支援多圖理解、圖片問答、長截圖 OCR、前端 UI 還原、GUI 自動化，可選接入 Codex、Claude Code、Pi、Oh My Pi、OpenCode，並可直接識別貼上的圖片；GitHub Search 1,219 星。
- **與既有模式的關係：** 本表既有類別皆未鎖定「替純文字模型補視覺感知能力」這個應用面，與「Skills 設計」相近但服務對象不同——本則補的是模型本身缺的感知能力，不是知識／流程的封裝，暫不併入既有列，留待第二個同類實作出現再判斷是否需要新類別（推論）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,219★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Anionex/agent-vision-toolkit)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### decodingai-magazine/building-a-coding-agent-from-scratch-course：從零打造 Claude Code 風格 agent 教學課程（2026-09-30）

- **主線：** —
- **核心模式：** 用 Python 從零打造 Claude Code 風格編碼 agent 的教學課程，含 8 篇文章、4 支影片與完整程式碼；GitHub Search 501 星。
- **與既有模式的關係：** 屬課程／教材類資源盤點，非新做法或工具，與 2026-09-24 Callous-0923/agent-study 同屬彙整型教學參考資料，不進模式概覽表；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（501★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/decodingai-magazine/building-a-coding-agent-from-scratch-course)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊教材，尚無社群採用回饋數據）

#### Serokell：把內部工程規範轉為 Claude Code skills（2026-09-29）

- **主線：** —
- **核心模式：** 工程顧問公司 Serokell 分享把內部工程規範轉成 Claude Code skills 的做法，動機是 coding agent 熟悉語法但不熟悉團隊內部慣例；同一篇同步登上 r/ClaudeCode 與 r/ClaudeAI（2 個來源同日出現）。
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧「知識框架化」一個具名真實企業案例——把公司工程規範（而非公開書籍／流程）封裝成 skill；具體轉換機制原文遭截斷未載，暫不確認是否構成新取向；團隊規範轉 skill 屬通用做法，原文未涉大型 codebase，主線填 —。
- **可信度註記：** Reddit 貼文，0 留言，但 r/ClaudeCode＋r/ClaudeAI 兩個來源同日出現，符合跨來源門檻；內容細節僅摘要可讀，原文被截斷。
- **來源：** Reddit / r/ClaudeCode ＋ Reddit / r/ClaudeAI；[原文](https://www.reddit.com/r/ClaudeCode/comments/1wteorc/how_we_use_claude_code_at_serokell/)
- **成熟度：** ⏳ 新興（本庫首次收錄，具名企業案例，尚無社群回饋數據）

#### jianruntech/geo-score：GEO（生成式引擎優化）評分與跨模型引用追蹤 MCP 伺服器（2026-09-29）

- **主線：** —
- **核心模式：** 用自帶 API 金鑰對 OpenAI、Perplexity、Gemini、Claude 做引用追蹤，依開放 GEO 準則提供免費 0–100 就緒度評分；零依賴，MCP 伺服器；GitHub Search 616 星。
- **與既有模式的關係：** 補上「Skills 設計」既有 SEO／GEO 代表技巧（fire-your-seo-agency、open-seo-mcp-skills）一個「跨模型引用追蹤」取向，既有兩例聚焦稽核／優化排名，本則鎖定「AI 引擎有沒有真的引用你的網站」這個量測面；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（616★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/jianruntech/geo-score)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### 同日三款 Skills 設計新實作：headcount（公司化 agent 組織）、personal-os-skills（Obsidian）、reladraw（可控版面圖表語言＋agent skill）（2026-09-27）

- **主線：** —
- **核心模式：**
  - headcount：把 agent 組織成一間公司，15＋部門、125＋個各自可獨立安裝的 skill，每個 skill 附上其依據的標準或監管機構出處；可跑在 Claude Code 與 ChatGPT（1,684★）
  - personal-os-skills：一套給 Obsidian 用的 Claude Code skills（537★）
  - reladraw：可自訂版面配置的圖表描述語言，附 npm 套件與可搭配 Claude 等 agent 使用的 skill，作者不滿 Mermaid／Graphviz 自動排版與 Draw.io 太耗時；Hacker News 351 分
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧三個新取向——組織化 skill 目錄（headcount）、Obsidian 整合（personal-os-skills）、圖表描述語言（reladraw，與既有 drawio-skill 同屬圖表類但走描述語言而非工具整合）；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** headcount／personal-os-skills 僅有 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證；reladraw 來自 Hacker News，351 分遠高於當日其他討論，惟未見留言數或跨平台佐證。
- **來源：** GitHub Search；[headcount](https://github.com/cbrock84/headcount)（1,684★）**（原文已失效）**、[personal-os-skills](https://github.com/ArtemXTech/personal-os-skills)（537★）；Hacker News；[reladraw](https://github.com/reladraw/reladraw)（351 分）
- **成熟度：** ⏳ 新興（三者皆本庫首次收錄，尚無社群採用回饋數據）

#### 同日四款專項 Skills 合集：nature-skills、emilkowalski/skills、drama-skills、asd-ste100-skill（2026-09-26）

- **主線：** —
- **核心模式：**
  - nature-skills：符合 Nature 論文學術表達與科研繪圖規範的 skill（44,559★，2026-04 出生，本庫今日首次收錄，forks 2,338）
  - emilkowalski/skills：給設計師與工程師使用的通用 skills 集合（41,183★，2026-03 出生，本庫今日首次收錄，forks 2,340）
  - drama-skills：開源 AI 短劇／漫劇創作 skill 合集，涵蓋劇本、角色資產、分鏡、圖片／影片提示詞、審查，適配 Claude Code 與 Codex，MIT（2,272★，forks 497）
  - asd-ste100-skill：把 ASD-STE100 簡化技術英文規則轉為 Claude Code skill，用於改寫模糊的 agent 對話英文（2,241★，forks 125）
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧四個新取向的具名實作——學術寫作、設計/工程通用、創作全流程、語言精簡；前兩款星數異常高卻本庫今日首次收錄，推測受限於 GitHub Search 抓取覆蓋（推論）；非大型 codebase 特有痛點，主線填 —；四款題材型 skill 合集，與 codebase 規模無關，主線填 —。
- **可信度註記：** 四者 forks 占星數約 5%–22%，皆在 GitHub Search 抓取當日或前兩日內仍有 commit 或 issue 往來，非「異常高星數無佐證」情況。
- **來源：** GitHub Search；[nature-skills](https://github.com/Yuan1z0825/nature-skills)（44,559★）、[emilkowalski/skills](https://github.com/emilkowalski/skills)（41,183★）、[drama-skills](https://github.com/zenstory-ai/drama-skills)（2,272★）、[asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill)（2,241★）
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Ryze-AI-Adgent/open-seo-mcp-skills：免費 SEO MCP 伺服器＋開源 SEO／GEO Claude skills，串真實 GSC／GA4／廣告數據（2026-09-24）

- **主線：** —
- **核心模式：** 免費 SEO MCP 伺服器與開源 SEO／GEO Claude skills，可用真實 Google Search Console／GA4／廣告數據做關鍵字研究、排名追蹤、稽核與反向連結分析；GitHub Search 1,449 星。
- **與既有模式的關係：** 補上「Skills 設計」既有代表技巧 fire-your-seo-agency（2026-09-21）同屬 SEO／GEO 領域的另一實作，差異在本則直接串接 MCP 伺服器讀真實數據源，而非僅稽核既有排名；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（1,449★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Ryze-AI-Adgent/open-seo-mcp-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊工具，尚無社群採用回饋數據）

#### Callous-0923/agent-study：36 章 AI Agent 全端課程，涵蓋 ReAct、Claude Code 逆向、MCP／A2A、RAG、DSPy（2026-09-24）

- **主線：** —
- **核心模式：** 36 章 AI Agent 全端課程，涵蓋 ReAct 迴圈、Claude Code 逆向工程、MCP／A2A 協議、RAG、DSPy 與生產可觀測性，全部附可執行 Python 檔；GitHub Search 500 星。
- **與既有模式的關係：** 屬課程／教材類資源盤點，非新做法或工具，與 2026-08-29 x1xhlol/system-prompts-and-models-of-ai-tools、2026-08-30 Shubhamsaboo/awesome-llm-apps 同屬彙整型參考資料，不進模式概覽表；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（500★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Callous-0923/agent-study)
- **成熟度：** ⏳ 新興（本庫首次收錄，單一團隊教材，尚無社群採用回饋數據）

#### leopard627/fire-your-seo-agency：Claude Code skill 自動稽核並優化 SEO／AEO／GEO／LLMO／NEO 排名（2026-09-21）

- **主線：** —
- **核心模式：** Claude Code skill，自動稽核並優化網站在 SEO／AEO／GEO／LLMO 與 Naver（NEO）排名，作者訴求取代每月數十萬韓元的代操服務；GitHub Search 504 星。
- **與既有模式的關係：** 補上「Skills 設計」類別一個「垂直領域稽核流程 skill 化」的代表技巧，與既有金融分析 skill 合輯（RKiding/Awesome-finance-skills，09-16 收錄）同屬把特定領域專業知識封裝成可複用 skill 的取向，本則鎖定 SEO／在地搜尋（Naver）稽核；非大型 codebase 特有痛點，主線填 —。
- **可信度註記：** 僅有 GitHub Search 星數（504★），無 forks／issues／近期 commit 佐證可查，未另行查證；作者自述訴求取代付費代操服務，屬產品行銷框架，機制本身（自動稽核＋優化）有 repo 佐證。
- **來源：** GitHub Search；[GitHub](https://github.com/leopard627/fire-your-seo-agency)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Claude Code journal plugin：個人 `/journal` skill 包裝成公開 plugin，session 摘要自動整理進 Notion（2026-09-02）

- **主線：** —
- **核心模式：** 作者把個人使用的 `/journal` skill 包裝成公開 plugin，把每次 Claude Code session 的摘要依主題與星期自動整理進 Notion，一次 run 觸發三次 Notion API 呼叫
- **與既有模式的關係：** 補上「Skills 設計」類別「流程 skill 化」既有取向的一個具體案例——把個人日常記錄流程封裝成可安裝 skill 並公開分享，機制具體（三次 Notion API 呼叫、依主題/星期分類）；個人 session 摘要記錄與 codebase 規模無關，暫填 —。
- **可信度註記：** dev.to 條目依內容判斷（非讚數）：第一手描述具體機制與呼叫次數，非行銷稿或新聞轉述；13 讚
- **來源：** 「[Claude Code journal plugin: Notion session summaries at a glance](https://dev.to/cseeman/claude-code-journal-plugin-notion-session-summaries-at-a-glance-940)」— dev.to / #claudecode
- **成熟度：** ⏳ 新興（本庫首次收錄，個人專案公開化，尚無社群採用回饋數據）

#### Nanako0129/sepia：去 AI 化寫作風格修正 skill，相容 77 種以上 Agent Skills 相容 agent（2026-09-16）

- **主線：** —
- **核心模式：** 修正 AI 寫作風格使其較不像 AI 生成的 skill，宣稱相容 77 種以上支援 Agent Skills 標準的 agent，含 Claude Code、Codex、Grok Build、Antigravity 原生外掛。
- **與既有模式的關係：** 與既有「I-have-ADHD」（鎖定「Claudism」冗語，2026-09-08）同屬「消除 AI 產出的痕跡特徵」skill 化做法，本則聚焦寫作風格而非任務收尾語；非大型 codebase 特有痛點。
- **可信度註記：** 僅有 GitHub Search 星數（2,640★），無 forks／issues／近期 commit 佐證可查，未另行查證。
- **來源：** GitHub Search；[GitHub](https://github.com/Nanako0129/sepia)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### RKiding/Awesome-finance-skills：金融分析 Agent Skills 開源合輯（2026-09-16）

- **主線：** —
- **核心模式：** 彙整金融分析領域 Agent Skills 的開源合輯，屬策展型參考資源。
- **與既有模式的關係：** 與既有「Shubhamsaboo/awesome-llm-apps」「x1xhlol/system-prompts-and-models-of-ai-tools」同屬「靜態彙整供橫向參考」類別，本則範圍限定金融分析垂直領域；非大型 codebase 特有痛點。
- **可信度註記：** 僅有 GitHub Search 星數（3,011★），無 forks／issues／近期 commit 佐證可查，未另行查證；repo 2026-01-31 出生（存量盤點，本庫今日首次收錄）。
- **來源：** GitHub Search（存量盤點｜2026-01-31 出生、本庫今日首次收錄）；[GitHub](https://github.com/RKiding/Awesome-finance-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### rpamis/comet：把想法轉成可評測工作流程的 agent skill harness，本庫存量盤點今日首次收錄（2026-05-14 出生、3,023 星）（2026-09-12）

- **主線：** —
- **核心模式：** Agent skill harness，把想法轉成可評測（evaluated）的工作流程
- **與既有模式的關係：** 補上「Skills 設計」類別一種「skill 產出即附評測」取向的做法——既有代表技巧（知識框架化、流程 skill 化、免 git 雲端硬碟分享、hordev、drawio-skill）多聚焦封裝與分享，本則鎖定把評測綁進 skill 產出流程本身；通用 skill harness 與 codebase 規模無關，暫填 —。
- **可信度註記：** 本庫存量盤點通道首次收錄（已成名但本庫未報導過的 repo，2026-05-14 出生），未見 forks／issues／近期 commit 佐證，功能敘述為廠商自述
- **來源：** GitHub Search（存量盤點）；[GitHub](https://github.com/rpamis/comet)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### Agents365-ai/drawio-skill：把自然語言、程式碼、Terraform/K8s、SQL 與 OpenAPI 來源轉成可編輯、通過測試的 draw.io 架構圖（2026-09-11）

- **主線：** —
- **核心模式：** Agent Skill，將自然語言描述、程式碼、Terraform/K8s、SQL schema 與 OpenAPI 規格轉換為可編輯、經測試的 draw.io 架構圖；具備增量同步、多視角投影、drift diff（圖與程式碼歧異偵測）、CI 架構測試、手繪白板去光柵化、互動式 HTML/PPTX/Mermaid 匯出
- **與既有模式的關係：** 補上「Skills 設計」類別一種「架構圖生成與同步」取向的做法——既有代表技巧（知識框架化、流程 skill 化、免 git 雲端硬碟分享、hordev）聚焦知識與流程封裝，本則鎖定把多種程式碼／規格來源轉成會隨程式碼變動同步更新、且可通過 CI 測試的視覺化文件；架構圖生成對任何規模專案皆適用，非大型 codebase 特有痛點，暫填 —。
- **可信度註記：** 本庫存量盤點通道首次收錄（已成名但本庫未報導過的 repo），未見 forks／issues／近期 commit 佐證，功能清單為廠商自述
- **來源：** GitHub Search（存量盤點）；[GitHub](https://github.com/Agents365-ai/drawio-skill)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### heffrey/hordev：Claude Code skills 集合，設計理念是遇到不確定情境時直接動手嘗試建構、而非停下反覆詢問使用者（2026-09-09）

- **主線：** —
- **核心模式：** 一套 Claude Code skills 集合，設計理念是遇到不確定情境時優先直接動手嘗試建構，而非停下反覆向使用者確認
- **與既有模式的關係：** 補上「Skills 設計」類別一種「互動姿態」取向的做法——既有代表技巧多聚焦知識框架化與流程 skill 化，本則鎖定 skill 在不確定情境下的行為傾向（動手試 vs 反覆詢問）
- **可信度註記：** Hacker News（討論串連結存在，本則摘要未提供分數）；未見 forks／issues／近期 commit 佐證
- **來源：** 「Show HN: Hordev – Claude Code skills that build instead of asking questions」— Hacker News（[討論串](https://news.ycombinator.com/item?id=49630355)）；[GitHub](https://github.com/heffrey/hordev)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無社群採用回饋數據）

#### borski/travel-hacking-toolkit：旅遊比價 Skill 與 MCP server，跨 Claude／Codex／OpenCode（2026-09-09）

- **主線：** —
- **核心模式：** 提供可掛載的 skill 與 MCP server，協助搜尋現金、點數、里程與獎勵機票的省錢旅遊方案；相容 Claude、Codex、OpenCode；GitHub Search 累積 657 星
- **與既有模式的關係：** 延續本頁「Skill 生態多元化」既有趨勢（coding agent 透過 Skill／MCP 跨足非程式碼垂直領域），與影片、簡報、SSH 等既有領域案例同屬一取向，本則鎖定旅遊比價這個此前未見的垂直領域；旅遊比價與 codebase 規模無關，主線填 —。
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（657★）；[GitHub](https://github.com/borski/travel-hacking-toolkit)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### zenstory-ai/video-recap-skills：Claude Code Skill 把任意影片剪成中文口述影評，支援剪映匯出（2026-09-08）

- **主線：** —
- **核心模式：** Claude Code skill，將任意影片自動剪輯成中文口述影評（narration recap），並支援匯出至剪映格式；GitHub Search 累積 500 星
- **與既有模式的關係：** 補上「Skills 設計」類別一個「影片內容自動化生產」的具體案例，與 aqm857886159/Nomi（開源 AI 影片工作台，MCP 驅動）同屬「coding agent 跨足非程式碼影片生產」取向，差異在本則鎖定單一垂直任務（剪輯成口述影評並匯出剪映格式）而非通用影片工作台
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search（500★）；[GitHub](https://github.com/zenstory-ai/video-recap-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### plannotator/effective-html：Agent Skills 技能包，產出可用 HTML artifact、線框稿、互動原型、計畫與圖表（2026-09-07）

- **主線：** —
- **核心模式：** 一套 Agent Skills 技能包，協助生成可直接使用的 HTML artifact、線框稿、互動原型、計畫文件與圖表；GitHub Search 累積 3,023 星
- **與既有模式的關係：** 補上「Skills 設計」類別一種「產出物格式」導向的技能包——既有代表技巧多聚焦流程 skill 化與知識框架化，本則鎖定輸出格式本身（HTML artifact／線框稿／原型）
- **可信度註記：** 僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證；存量盤點（2026-06-09 建立、本庫今日首次收錄）
- **來源：** GitHub Search（存量盤點，3,023★）；[GitHub](https://github.com/plannotator/effective-html)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### GitHub Search 同日湧現五款 Claude Code／Codex 週邊 Skill：影片分鏡、短劇製作、簡報生成、API 相容伺服器、SSH 工作流（2026-09-05）

- **主線：** —
- **核心模式：** 五款新 Skill／工具同日出現，涵蓋影片分鏡、短劇製作、簡報生成、API 相容伺服器、SSH 工作流五個不同用途，星數 500～7,524★ 不等，詳見下方「來源」逐一連結
- **五款簡介：** video-shotcraft（分鏡卡＋運鏡預覽影片模板）、shuohao-skills（短劇製作 skill 集合）、slides_maker（論文/文件轉可編輯 PPTX）、anti-api（多 agent 介面轉 API 相容伺服器）、ssh-skill（跨平台 SSH 工作流）
- **與既有模式的關係：** 延續本頁持續記錄的「Skill 生態多元化」趨勢（產出格式類：slides_maker、shuohao-skills；領域串接類：ssh-skill、anti-api）；非大型 codebase 特有痛點，暫不歸入 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** anti-api 與 ssh-skill 星數恰好同為 500，落在同一狹窄區間、缺乏佐證（同 08-12「GitHub 熱門清單」先例的星數叢集現象）；五款皆僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證
- **來源：** GitHub Search；[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)（原文已失效）、[shuohao-skills](https://github.com/eternityspring/shuohao-skills)、[slides_maker](https://github.com/addsumtech/slides_maker)、[anti-api](https://github.com/silasxbt/anti-api)、[ssh-skill](https://github.com/badseal/ssh-skill)
- **成熟度：** ⏳ 新興（同日批次亮相，尚無社群採用回饋數據）

#### addyosmani/agent-skills：AI coding agent 生產級工程技能集合（2026-09-02）

- **主線：** —
- **核心模式：** AI coding agent 的生產級工程技能（skills）集合，作者為 Addy Osmani（Google Chrome DevRel 資深工程師）；GitHub Search 累積 9.2 萬星
- **與既有模式的關係：** 補上本頁「Skills 設計」類別一位具名資深工程師的策展案例——與既有 rsmdt/the-startup（套件化 subagent／commands 集合）、baoyu-design（官方工具 Skill 化移植）不同取向，本則訴求「生產級」（production-grade）品質標準的工程技能集合，非單一功能封裝；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** 星數（9.2 萬），無 forks／issues／近期 commit 佐證；repo 2026-02-15 出生（收錄時約 6.5 個月），累積速度偏快，惟作者具名（Addy Osmani，Google 資深工程師）且內容具體，依內容判斷收錄，星數速度不作為獨立驗證訊號
- **來源：** GitHub Search（9.2 萬★，存量盤點｜2026-02-15 出生、本庫今日首次收錄）；[GitHub](https://github.com/addyosmani/agent-skills)
- **成熟度：** ⏳ 新興（本庫首次收錄，尚無星數以外的社群採用回饋數據）

#### wanghuan9/skilldock：AI skill 管理桌面應用，安裝、整理、編輯、同步、更新 Skills／MCP servers／plugins（2026-09-02）

- **主線：** —
- **核心模式：** AI skill 管理桌面應用，支援 Claude Code、Cursor、Codex、Windsurf、Gemini CLI 等多種 AI coding 工具，可安裝、整理、編輯、同步、更新 Skills、MCP servers、plugins；GitHub Search 累積 503 星
- **與既有模式的關係：** 直接回應 [[topics/community-tech-discussions]]「🌊 持續關注中的長期議題」中「工具生態發現性問題」（🌙靜候，「Skills/MCP 散落各處，缺乏集中發現機制」）——本則是針對此痛點的具體桌面應用解法，把跨工具（5 種 AI coding 工具）的 Skills／MCP／plugins 管理集中到單一介面；[[topics/community-tech-discussions]] 該議題的狀態是否因此類工具出現而調整，留待後續追蹤
- **可信度註記：** 星數（503），惟資料僅含 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證，依內容具體程度（功能清單明確、跨工具支援清楚）判斷收錄
- **來源：** GitHub Search（503★）；[GitHub](https://github.com/wanghuan9/skilldock)**（原文已失效）**
- **成熟度：** ⏳ 新興（今日首見，尚無社群採用回饋或量化效果數據）

#### dev.to：把 markdown 一鍵轉為多平台發布版本的 Claude Code Skill——dev.to／AWS Builder Center／Medium／LinkedIn（2026-09-02）

- **主線：** —
- **核心模式：** 一個 Claude Code skill，將一份 markdown 檔轉換為 dev.to、AWS Builder Center、Medium、LinkedIn 等多平台適配版本，發布前附檢查機制，並可透過各平台 API 自動發布
- **與既有模式的關係：** 為本頁「Skills 設計」類別補上「內容多平台發布」這個此前未見的具體應用領域——與既有 rsmdt/the-startup（開發流程指令集合）、baoyu-design（UI 原型產出）不同垂直領域，本則鎖定技術寫作者將單一文稿改寫並發布至多個內容平台的流程自動化
- **可信度註記：** 具體工具，附發布前檢查與 API 自動發布機制；單一來源，無跨平台佐證
- **來源：** 「Streamline Publishing with a Claude Code Skill」— dev.to `#claudecode`（9 讚）；[原文](https://dev.to/gde/streamline-publishing-with-a-claude-code-skill-1bdn)
- **成熟度：** ⏳ 新興（今日首見，單一工具，尚無社群採用回饋數據）

### 2026-08

#### Shubhamsaboo/awesome-llm-apps：彙整百餘款 AI Agent、Agent Skills 與 RAG 開源應用清單（2026-08-30）

- **主線：** —
- **核心模式：** 彙整 100 多款 AI Agent、Agent Skills 與 RAG 應用的開源清單，屬策展型參考資源；GitHub Search 累積 13.5 萬星
- **與既有模式的關係：** 與本頁既有「system prompt 版本追蹤」「system prompt 彙整檔案庫」（x1xhlol，2026-08-29）同屬「靜態彙整供橫向參考」類別，本則範圍更廣（涵蓋 Agent、Skills、RAG 三種應用型態），非單一格式的彙整
- **可信度註記：** 星數（13.5 萬），僅取得 GitHub Search 星數，無 forks／issues／近期 commit 佐證可查，未另行查證；repo 已存在逾 2 年（2024-04 出生），星數累積時間跨度合理，依內容具體程度（涵蓋範圍明確可查證）判斷收錄
- **來源：** GitHub Search（13.5 萬★，存量盤點｜2024-04-29 出生、本庫今日首次收錄）；[GitHub](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **成熟度：** ✅ 廣泛採用（13.5 萬星且已存在逾 2 年，屬長期累積型參考資源）

#### JimLiu/baoyu-design：本機以 Agent Skill 執行 Claude Design，供 Cursor／Claude Code 產出自足式 HTML UI 原型（2026-08-29）

- **主線：** —
- **核心模式：** baoyu-design 讓使用者在本機以 Agent Skill 形式執行 Claude Design，供 Cursor、Claude Code 等工具產出自足式（self-contained）HTML 的 UI 原型、簡報與線框稿；官方建議搭配 Opus 4.8 使用；GitHub Search 累積 3,637 星
- **與既有模式的關係：** 為本頁「Skills 設計」類別補上「官方產品線的第三方 Skill 化封裝」這一取向——不同於既有的套件化 subagent／commands 集合（如 rsmdt/the-startup、ccteams），本則是把官方 [[entities/claude-design]] 工具的能力，以 Agent Skill 形式移植到官方介面以外的 Cursor、Claude Code 中執行，屬「官方功能→社群 Skill 化再散布」的具體案例；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** 星數（3,637），惟資料僅含 GitHub Search 星數，無 forks／issues／commit 佐證可查，未另行查證；依內容具體程度（功能明確、官方推薦模型清楚）判斷收錄
- **來源：** GitHub Search（3,637★，新發現）；[GitHub](https://github.com/JimLiu/baoyu-design)
- **成熟度：** ⏳ 新興（今日首見，尚無社群採用回饋或量化效果數據）

#### rsmdt/the-startup：「The Agentic Startup」風格 Claude Code 指令／Skills／Agent 集合（2026-08-25）

- **主線：** —
- **核心模式：** rsmdt/the-startup 是一套「The Agentic Startup」風格的 Claude Code commands、skills 與 agents 集合，GitHub Search 累積 507 顆星
- **與既有模式的關係：** 呼應本頁「Skills 設計」「Multi-agent 架構」類別既有套件化打包做法（如 ccteams 套件化 subagent 團隊配置），本則將 commands／skills／agents 三者一起打包為單一「新創風格」工具集，屬同一「把驗證過的配置打包成可安裝套件」取向的另一實例；非大型 codebase 特有痛點（通用型工具套件），暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **可信度註記：** 星數（507），惟資料僅含星數，無 forks／issues／commit 佐證可查，依內容具體程度判斷收錄
- **來源：** 「The Agentic Startup - A collection of Claude Code commands, skills, and agents.」— GitHub Search（507★）；[GitHub](https://github.com/rsmdt/the-startup)
- **成熟度：** ⏳ 新興（今日首見，單一開源專案，尚無社群採用回饋）

#### l3a0/claude-plugins：Claude Code Skill 用 OCR 從 Kindle Cloud Reader 復原被限制匯出的畫線筆記（2026-08-24）

- **主線：** —
- **核心模式：** 開發者分享用 Claude 打造的瀏覽器擴充功能／Claude Code skill，透過 OCR 從 Kindle Cloud Reader 擷取官方限制匯出的畫線筆記內容，繞過 Kindle 原生匯出功能的限制
- **與既有模式的關係：** 屬本頁既有「利用 OCR／視覺辨識繞過官方限制或擷取非結構化資料」取向的新實例，性質上與「pxpipe 把文字 context 圖片化」方向相反（此則是把畫面文字經 OCR 還原為可用文字）；HN 留言區有使用者分享自己也做過類似萃取工具（聚焦語言學習情境，擷取畫線詞彙的上下文），顯示此類需求有一定普遍性但均為個別實作，尚無共通工具；非大型 codebase 特有痛點，暫不歸入主線 [[topics/community-large-codebase-workflow]] 四條主線
- **來源：** 「A Claude Code skill that recovers export-blocked Kindle highlights」— Hacker News（score 45）；[GitHub](https://github.com/l3a0/claude-plugins)
- **成熟度：** ⏳ 新興（單一開發者分享，留言區有相似獨立實作經驗佐證共鳴，惟均為第一手心得，尚無工具化／套件化的公開複用版本）

#### GitHub 熱門清單同日聚集六款工具，五款星數集中於狹窄區間、缺乏佐證（2026-08-12）

- **主線：** —
- **核心模式：** GitHub Search 熱門清單今日同批帶出六款鎖定 Claude Code／Codex 等 coding agent 生態的工具：Waishnav/devspace（宣稱可把 ChatGPT 網頁介面變成類 Codex／把 Claude Web 變成 Claude Code 的體驗）、tzachbon/smart-ralph（結合 Ralph Wiggum loop 與結構化規格流程的 Claude Code plugin，主打規格驅動開發與智慧壓縮 compaction）、gglucass/headroom-desktop（macOS 桌面工具 Headroom，宣稱可將 Claude Code 與 Codex 的 token 成本削減約 50%）、aisa-group/PostTrainBench（評測 CLI agent 能否在單張 H100 GPU 上於 10 小時內完成基礎模型後訓練的基準）、ZeroPointRepo/youtube-skills（供 AI agent 使用的 YouTube 字幕擷取 skill，相容 OpenClaw、Hermes-Agent、Claude Code、Cursor、Windsurf）、clawplays/ospec（規格驅動 agentic 工作流框架，「規劃—執行—驗證」可驗證目標迴圈，相容 Claude Code、Codex、Gemini、OpenCode）
- **與既有模式的關係：** smart-ralph、ospec 呼應「Skills 設計」／「架構邊界合約」既有 spec-driven 取向；headroom-desktop 補「Token / 成本優化」Mac 工具實作；devspace／PostTrainBench／youtube-skills 無直接對應，暫記觀察；六款皆非大型 codebase 特有痛點，暫不歸入主線
- **主線：** —
- **星數真實性（2026-08-13 查證，GitHub API）：** devspace 3,675 星／forks 399（10.9%）／open issues 55／最後 push 08-13——佐證充分；smart-ralph 510 星／forks 46（9.0%）／issues 11／push 07-23；headroom-desktop 508 星／forks 52（10.2%）／issues 3／push 08-12；PostTrainBench 511 星／forks 58（11.3%）／issues 21／push 08-05；youtube-skills 506 星／forks 54（10.7%）／issues 2／push 08-12——五者 forks 比例與 issue 往來皆達防刷佐證基準，判斷非刷星；ospec 502 星／forks 30（6.0%，略低於基準）／issues 0／push 07-29，僅近期有實質 commit 一項佐證，刷星可能性無法完全排除，成熟度維持 ⏳
- **來源：** GitHub Search（今日日報「⭐ 重點話題」已收錄）
- **成熟度：** ⚡ 活躍（devspace／smart-ralph／headroom-desktop／PostTrainBench／youtube-skills 星數已查證非刷星；ospec 佐證較弱，實際採用情形仍待觀察）

#### spec-driven 工作流工具批次亮相：ospec／smart-ralph／devspace／headroom-desktop 同日湧現（2026-08-11）

- **主線：** —
- **核心模式：** GitHub Search 今日同批出現四款鎖定 spec-driven／agentic 工作流的工具：clawplays/ospec（503 星，「規劃—執行—驗證」可驗證目標迴圈，相容 Claude Code、Codex、Gemini、OpenCode）、tzachbon/smart-ralph（505 星，結合 Ralph Wiggum loop 與結構化規格流程的 Claude Code plugin）、Waishnav/devspace（3,645 星，宣稱可把 ChatGPT 網頁介面／Claude Web 轉換成類 CLI agent 的體驗）、gglucass/headroom-desktop（502 星，macOS 桌面工具，宣稱可將 Claude Code／Codex 的 token 成本削減約 50%，機制未見說明）
- **與既有模式的關係：** ospec、smart-ralph 呼應「Skills 設計」／「架構邊界合約」既有 spec-driven 取向；headroom-desktop 補「Token / 成本優化」既有做法；四款隔日（08-12）以更高星數再現，持續發酵；非大型 codebase 特有痛點，暫不歸入主線
- **星數與聲稱真實性（2026-08-13 查證）：** 四款工具星數已於次日節點（見上方 2026-08-12 節點）查得 forks／issues／近期 commit 數據，devspace／smart-ralph／headroom-desktop 佐證充分，ospec 佐證較弱；headroom-desktop 削減機制已查證：本機執行的壓縮 pipeline，攔截 prompt 後移除 tool output／log／樣板文字等雜訊再送出，JSON／log 類項目可壓縮約 50%，但純文字使用者訊息不壓縮，實測整體 session 平均省約 15–25% token（非全面 50%）——[GitHub](https://github.com/gglucass/headroom-desktop)、[extraheadroom.com FAQ](https://extraheadroom.com/faq)（2026-08-13 查證）
- **來源：** GitHub Search（今日日報「⭐ 重點話題」已收錄）
- **成熟度：** ⚡ 活躍（星數佐證與 headroom 削減機制已查證屬實，惟整體省幅低於宣傳的 50%）

#### 把 Claude Code 工作區依情境資料夾組織：任務與交付物分離、重複工作沉澱為 skills（2026-08-11）

- **主線：** —
- **核心模式：** 文章分享一套將 Claude Code 工作區整理成情境資料夾（context folders）的實務做法，把任務本身與交付物（deliverables）分離存放，並把重複出現的工作流程沉澱為可複用的 skills，聚焦「產品工作（product work）」情境（非純程式碼開發）下如何組織 Claude Code 的日常使用方式
- **與既有模式的關係：** 呼應本頁「Skills 設計」類別既有「流程 skill 化」共識——既有節點多聚焦工程／程式碼場景，本篇補上「情境資料夾」「任務與交付物分離」這類尚未見於既有節點的組織技巧，並將適用範圍延伸至非純工程的產品工作場景；屬個人工作區整理習慣，非大型 codebase 多 agent 協作痛點，暫不歸入主線
- **來源：** 「How to organize Claude Code for product work」— Hacker News（score 35）
- **成熟度：** ⏳ 新興（今日首見，單一作者實務分享，尚無其他來源複現或延伸應用）

#### 把維基百科「Signs of AI writing」頁改寫成 Claude 自訂指示，宣稱可通過人工判讀（2026-08-11）

- **主線：** —
- **核心模式：** 使用者將維基百科「AI 寫作特徵」（Signs of AI writing）頁面內容改寫成 Claude Code 自訂指示（如 CLAUDE.md／system prompt 片段），宣稱經實測可讓輸出通過人工判讀、不易被辨識為 AI 生成
- **與既有模式的關係：** 與本頁 2026-07-01「Claude Code 隱寫術：同形字符隱寫元資料的信任危機」（見 [[topics/community-tech-discussions]]）及當日社群對隱形浮水印政策的反彈（見同頁 2026-08-11 節點）同屬「AI 輸出可辨識性」這個議題軸線的對立面實作——前者關注 Claude 輸出被動加註可辨識標記，本篇則是使用者主動要求 Claude 主動規避人類/工具辨識 AI 寫作的痕跡；工具與作者身分已查證：即開源 Claude 外掛「Humanizer」，由 Siqi Chen 開發，直接取用 Wikipedia WikiProject AI Cleanup 志工彙整的 24 條 AI 寫作特徵清單餵給 Claude 作為規避依據——[Nieman Journalism Lab](https://www.niemanlab.org/reading/a-new-plugin-uses-wikipedias-ai-spotting-guide-to-make-ai-writing-sound-more-human/)、[Slashdot](https://news.slashdot.org/story/26/01/22/015250/wikipedias-guide-to-spotting-ai-is-now-being-used-to-hide-ai) 等多方媒體已獨立報導此現象（2026-08-13 查證）；惟「經實測可通過人工判讀」一句仍為作者自陳，各報導均未見具體測試方法與樣本數第三方驗證
- **來源：** Reddit r/ClaudeCode（0 留言，無「週熱門」標記，score 不可信；單一貼文，具體技術操作但成效聲稱未經驗證，依內容判斷收錄；屬輸出可辨識性議題，非大型 codebase 協作痛點，暫不歸入主線）
- **成熟度：** ⏳ 新興（今日首見，單一使用者聲稱，成效未經第三方驗證）

#### Skill 不觸發的根因：session 啟動只索引 name+description，本體不預先載入（2026-08-04）

- **主線：** —
- **核心模式：** 作者說明 Claude Code 在 session 啟動時只掃描 skill 目錄，把每個 skill 的 name 與 YAML frontmatter 的 description 建成索引並注入 system prompt；SKILL.md 完整內容並不會預先載入，只有在 Claude 判斷 description 與使用者提示夠接近時才會載入——因此 description 才是實際的「觸發器」而非文件說明，寫得太籠統（如「helps with code quality」）永遠不會被真實提示語句匹配到
- **與既有模式的關係：** 補充本頁「Skills 設計」類別既有「description 自動觸發」機制的根因層說明——既有記錄多聚焦如何封裝內容為 skill，本篇解釋觸發失效的具體機制與如何寫出可被匹配的 description
- **來源：** 「Claude Code Skill Not Triggering? Here Are the 5 Actual Causes」— dev.to / dev_encyclopedia（依 dev.to 內容判斷原則收錄：具體揭露 skill 索引/觸發機制的第一手技術說明；0 讚不作為排除理由；屬單一工具機制說明，非大型 codebase 協作痛點，暫不歸入主線）
- **成熟度：** ⚡ 活躍（補充既有 Skills 設計最佳實踐的觸發機制細節）

### 2026-07

- **字元預算機制（07-28，⚡ 活躍）：** 單一 skill 的 description 加 when_to_use 合計上限 1,536 字元，整份 skills 清單的預算約為 context window 的 1%；skill 一多，既有 skill 會被悄悄排出清單、不再觸發，且沒有任何錯誤訊息。
- Sx 2.0（07-14，HN）：透過 Dropbox、Google Drive、iCloud 免 git 分享 skill vault，新增三平台原生 app 與 Skill Evals，vault 可直接當 Claude 或 Codex plugin；採用規模不明。
- Skill Linter（07-12）：對 52k star repo 的 24 個 skill 檢測得 84/100，歸納出邊界不明、指令模糊等共通可修正模式（單一作者）。
- 領域 skill 三款：nb2lite-skill-claude（07-22，Gemini 有狀態圖片編輯）、tpu-management（07-22，Cloud TPU 佈建 Gemma 4 並自動拆除）、Reddit／LinkedIn 找潛在客戶（07-12，調整為排除同業競品）；皆單一開發者、無第二方重現。
- 原始條目見 [[topics/community-tech-patterns-archive#2026-07]]
