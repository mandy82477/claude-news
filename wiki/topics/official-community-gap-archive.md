---
page: "topics/official-community-gap-archive"
kind: "topic"
status: "resolved（封存頁）"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-12"
last_news_update: "2026-06-30"
status_main: "resolved"
days_since_news: 177
parent: "topics/official-community-gap"
children: "[]"
page_role: "archive"
days_since_news_subtree: 177
inbound_links: 0
attribution_count: 0
attribution_last: null
top_source: null
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "休眠"
generated_by: "scripts/gen_wiki_frontmatter.py"
---

# 官方功能 vs 社群痛點缺口分析——原始條目封存

**狀態：** resolved（封存頁）
**領域：** 🛠️ 工具/功能
**上層：** [[topics/official-community-gap]]
**開始日期：** 2026-05-17
**最後更新：** 2026-12-12
**最後新聞更新：** 2026-06-30

> 本頁保存 [[topics/official-community-gap]] 被搬離主頁的原始 `## 時序` 條目。條目一字不刪，只是搬離主頁讓主頁讀得動；重點層見主頁。

---

## 2026-09

> 以下移自 [[topics/official-community-gap]]「時序」（原文照搬）。

### 2026-09-24
- **新增一列：Linear 整合觸發雲端 agent**：GitHub issue #12925 累積 152 讚（本日反應數最高功能請求），僅 GitHub Issues 支援指派觸發雲端工作流，Linear 官方尚無對應；社群已有 Linear 官方 MCP＋本地 Lanes MCP 的橋接做法。表由 16 列增為 17 列。

### 2026-09-23
- **`## 對照矩陣`併入『官方補了沒』表（使用者裁決）**：CLAUDE.md 規則失效、AI 輔助開發副作用兩個 ❌ 與平台可及性 1 個 🧪，從獨立矩陣改插進主表，表由 13 列增為 16 列；獨立節移除，平台可及性的細節仍留在下方「技術彙整」一節。
- **⟨G-13⟩ 模型路由列補上 `CLAUDE_CODE_SUBAGENT_MODEL`**：官方文件確認可統一指定 subagent 預設模型，與既有 `opusplan` 同屬「固定指定」。
  - 文件同時明載並無 automatic difficulty-based model routing，「依成本或任務動態選模型」缺口判定不變，僅核對日與說明更新。

### 2026-09-19
- **「Agent 間直接通訊協定」列查證更新（使用者提問）**：⟨Q-01⟩ 結案——跨機器已涵蓋、原生 Windows 自 v2.1.234 起支援；v2.1.224 release notes 本就載明此功能（08-08、08-09 條目稱「changelog 未見」為漏看）。#28300 的共享頻道式 A2A 仍缺，維持 🧪。
- **AGENTS.md 原生支援還沒涵蓋的一塊**：`.agents/skills` 資料夾不在內（HN 討論指出，社群回報，官方文件未提）。

### 2026-09-16
- **多模型路由/鎖定防禦再添佐證**：Dealroom（2 個來源同日報導）稱開發者傾向讓 Claude Code 接到非 Anthropic 模型後端執行，與 09-15 The Information 報導方向一致；矩陣狀態維持 ⚡ 部分對應，未見具體規模數字，不升級。

### 2026-09-12
- **orca**（stablyai/orca，多 agent ADE，用既有訂閱跑任意 coding agent，7 天 +4,966★）併入既有 ⟨G-11⟩ 跨 harness 統一操作層代表工具清單，非新模式。
- **spec-kit**（github/spec-kit，Spec-Driven Development 入門工具包，7 天 +2,311★）與官方 Outcomes 規格驗證＋`/goal` 概念重疊，不新增矩陣列。
- **comet**（rpamis/comet，把想法轉成可評測工作流程的 agent skill harness，3,023★，今日首次收錄）僅一行摘要、缺動能數據，證據不足暫不處置，待更多案例佐證再評估。

### 2026-09-11
- 評估 09-10 社群新增 9 筆 agent 工作模式條目：avibe、ccteam 併入 ⟨G-11⟩；OtoDock 屬既有工具細節；Nightshift 記於 [[entities/claude-code]]（09-26 查無官方一手來源）；其餘五筆密度不足以新增缺口列。

### 2026-09-03
- **新增矩陣列「Agent 間商業/支付基礎設施」**：internet-court-skill（2026-08-18 首見，5,317★）提出 agent-to-agent 經濟往來信任層方案（自然語言協議＋ERC-7710＋x402 支付＋爭議仲裁），官方無任何對應，新增 ❌ 無官方對應列；工具星數缺乏 forks/issues 佐證，證據強度標注保留。
- **評估 dev.to「7 of My 8 Claude Code Agents Had Zero Calls」不新增矩陣列**：作者盤點自訂 subagent 使用紀錄、建立殭屍 agent 自動偵測機制，屬單一使用者第一手實測而非工具/repo，證據密度不足以獨立成列；與 ⟨G-09⟩ 多平行 agent 即時可觀測性談的「執行中誰卡住」不同層（本則談的是「哪些配置的 agent 從未被呼叫」），暫不歸入任何既有列，待更多獨立案例佐證同類「agent 使用率/生命週期監控」需求再評估。

## 2026-08

### 2026-08-25
- **「跨 session 記憶持久化」新增兩個代表社群工具**：ambient-context（Show HN，score 51，Accessibility API 讀螢幕文字寫成 Markdown 日誌）與 mindmuxai/brain.md（GitHub Search，504★，零依賴檔案式跨 session「專案大腦」）；兩者取徑不同於既有 OKF／OzBrain，但均未觸及官方 Dreaming 尚未涵蓋的缺口，矩陣狀態維持 🧪 部分產品化。另評估同日新增的 rsmdt/the-startup（commands／skills／agents 打包套件）與 l3a0/claude-plugins 的 Kindle highlights OCR skill：前者屬既有「打包驗證過配置」取向的另一實例，非新工作模式，不對應任何矩陣列；後者為特定消費服務（Kindle）的個人化 OCR 應用，非可與官方 agent 工作模式路線圖比較的一般性痛點，兩者均不新增矩陣列。

### 2026-08-23
- **「跨 session 記憶持久化」代表社群工具新增 OzBrain**：2026-08-21 Show HN 發布，鎖定跨 agent／團隊共享知識庫（而非單一使用者跨 session 記憶），主張取代傳統筆記/任務管理工具；矩陣狀態維持 🧪 部分產品化（Dreaming 未觸及團隊共享面向）
- **「Subagent 派工/編排」新增子項缺口回報**：GitHub issue #24316 反映自訂 `.claude/agents/` 定義無法加入 agent team 作為隊友；矩陣狀態維持 ✅ 已產品化，缺口分析欄補記此子項

### 2026-08-13
- **v2.1.232：Subagent forking 預設開啟**：帶 `subagent_type: "fork"` 的 subagent 現在預設繼承完整對話與 prompt cache；「Subagent 派工/編排」的官方對應再進一步降低手動設定門檻，矩陣狀態維持 ✅ 已產品化

### 2026-08-09
- **「Agent 間直接通訊協定」列官方文件確認（取代媒體報導階段）**：官方文件（code.claude.com/docs/en/cross-session-messaging）正式確認 Claude Code 跨 session 訊息互通功能，需 v2.1.224 以上版本、限 macOS／Linux，工具為 `ListAgents`＋`SendMessage`；已知問題 #24798 狀態由懸置轉為 ✅ 已修復 v2.1.224，矩陣狀態維持 🧪 部分產品化（同機通訊已確認，跨機器 A2A 需求 #28300 涵蓋範圍未載明）
- **「跨 session 記憶」缺口新增獨立訴求範例**：GitHub issue #14227（跨 session 持久記憶，34 則留言）與既有 #34556（跨 compaction 記憶，62 則留言）合計 96 則留言，凸顯此缺口官方仍無直接對應；矩陣狀態維持 ⏳ 正在做但不夠

### 2026-08-08
- **「Agent 間直接通訊協定」列首度出現官方對應線索（未經 changelog 證實）**：MacRumors、The Mac Observer、biggo.com、Inshorts、9to5Mac 五家媒體同步報導 Claude Code 新增跨 session 訊息互通功能（macOS/Linux），直接呼應 issue #24798、#28300 的長期訴求；GitHub release 資料查無對應 changelog 條目，暫無法確認具體版本號，矩陣狀態從 ❌ 升為 🧪 部分產品化（媒體報導，未經官方 changelog 證實）

### 2026-08-04
- **v2.1.222：worktree session 隔離漏洞修復**：修復 worktree-isolated session 與其 subagent 可對主 checkout 執行破壞性 git 指令的問題，隔離範圍擴大至每個 session 的檔案編輯與 Bash 執行；「安全隔離」對照矩陣列的官方對應清單新增此修復，矩陣狀態維持 ✅ 高度對應

## 2026-07

### 2026-07-22
- **v2.1.218：`/code-review` 改為背景 subagent 執行**：「多代理 PR/程式碼審查」的官方對應再進一步——審查工作不再佔用對話內容，且維持 stacked slash commands 作為審查對象；矩陣狀態維持 🧪 部分產品化，社群「adversarial 多模型審查」說法的對照數據仍缺

### 2026-07-17
- **v2.1.212：`/fork` 改為背景 session 化，`/subtask` 承接同 session 子 agent 語意**：「Subagent 派工/編排」的指令介面更明確拆分為「多開背景 session」與「同 session 委派」；「多平行 agent 即時可觀測性」缺口的列表管理面再進一步，但仍非即時依賴關係 live map，矩陣狀態維持 ❌ 無官方對應

### 2026-07-15
- **v2.1.211 新增 `--forward-subagent-text` 旗標，為「多平行 agent 即時可觀測性」缺口提供官方資料來源**：`stream-json` 輸出可包含 subagent 文字與思考內容，讓社群建構觀測/監控工具時不必自行拼湊資料來源；但官方仍未推出 live map 類產品，矩陣狀態維持 ❌ 無官方對應

### 2026-07-08
- **Claude Cowork 正式擴展至行動裝置與網頁版**：首波開放 Max 訂閱用戶，任務可雲端持續執行、涵蓋政府機構客戶；「平台可及性」缺口的輸入操作面首度正式填補（先前僅 Artifacts 覆蓋輸出面），矩陣狀態維持 ⚡ 部分對應（官方稱完整體驗仍限桌面版）

## 2026-06

### 2026-06-30
- **org default model（v2.1.196）部分填補「多模型路由」缺口**：企業管理員可統一設定 org 預設模型，矩陣狀態從 ❌ 升為 ⚡；個人用戶動態路由需求仍無官方對應

### 2026-06-26
- **Claude Cowork 行動版測試中**：Anthropic 測試桌機版 Claude Cowork 的行動端（mobile client），若正式推出可部分填補「平台可及性」缺口的輸入操作面；矩陣狀態維持 ⚡，待正式發布後評估
- **官方研究：40 萬場 session 顯示領域專業度是 Claude 效能倍增器**：使用者領域專業越高，Claude 每條指令完成的工作量越大，各職業成功率幾乎與軟體工程師相同——說明「AI 輔助開發副作用」缺口（技能退化擔憂）的討論更需由非工程師用戶視角補充

### 2026-06-18
- **Claude Code Artifacts 部分填補「平台可及性」缺口**：工作階段進度可輸出為可共享互動網頁，解決輸出共享問題，但輸入操作（行動/瀏覽器指派任務）仍無解；矩陣狀態從 ❌ 升為 ⚡

## 2026-05

### 2026-05-17（同日更新）
- **Skills 透明度缺口新證據**：Claude Skills `ask_user_input_v0` 靜默限制問題（最多 3 問題 / 4 選項）與 Skills 觸發子 agent 派生問題，是「CLAUDE.md 規則失效」缺口的延伸——官方的「自動完成優先」設計哲學與開發者的「透明可控」期望存在根本落差
- **CLAUDE.md 失效缺口持續驗證**：HN 廣泛討論 CLAUDE.md / AGENTS.md 維護效益，社群普遍反映指令仍常被忽略，佐證此缺口持續存在

### 2026-05-17（初版建立）
初版建立：從社群工具分析與官方功能路線比對，建立缺口矩陣。識別 5 個官方未對應的核心缺口，並分析結構性原因。
