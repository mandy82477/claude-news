# Wiki Ingest — 功能記者指南（daily）

開工先讀 `.claude/reporter-rules/shared.md` ＋ `.claude/reporter-rules/daily-contracts.md`；建頁另讀 `.claude/reporter-rules/page-templates.md`；本記者負責頁的表格契約見 `.claude/reporter-rules/features/pages.md`；批次修改的觸發條件見角色檔「開始前必讀」第 5 項。

分類為「功能」的新聞條目由此記者負責。

---

## 負責頁面

> **不是你的頁：`wiki/topics/coding-workflow-guide.md`**——領域已改為 💻 開發實務，由**開發實務記者**維護（`.claude/reporter-rules/devpractice/pages.md`），你不寫該頁。官方使用指南（無新指令旗標）在分類層直接派給他；他需要你同步 `entities/claude-skills` 或 `official-community-gap` 時，會經轉知帳本來。

| 頁面 | 觸發條件 |
|------|---------|
| `wiki/entities/claude-code.md` | 母頁：callout、路由表「最後動態」、`## 現況`（帳號／年齡政策、尚待官方佐證的傳聞、定位與市場、版本兩條）、`## 現在還沒修好的`；寫條目前先查 `.claude/reporter-rules/features/pages.md` 第 0 條路由表 |
| `wiki/entities/claude-code-known-issues.md` | GitHub Issues 高互動 bug／功能請求、互動數更新、Anthropic Status 事故 |
| `wiki/entities/claude-code-releases.md` | Claude Code 與 SDK 版本更新、新指令／旗標、Breaking change；歷史記錄每日一列 |
| `wiki/entities/claude-code-features.md` | 官方文件的功能用法異動（桌面版文件、hooks、subagent） |
| `wiki/entities/bugcrawl.md` | BugCrawl 漏洞偵測工具動態 |
| `wiki/topics/anthropic-agent-stack.md` | 官方 agent 積木總覽（母頁）：八張積木卡（為什麼出／多給了什麼／還做不到什麼）、「怎麼疊」、決策樹與兩份附錄。agent 架構相關功能經「多標三件事」寫入本頁（見 `.claude/reporter-rules/features/pages.md`）；官方查證欄位由主編維護 |
| `wiki/entities/managed-agents.md` | Managed Agents 框架更新（[[topics/anthropic-agent-stack]] 的子頁，收代管平台產品事實：現況、計費、零件成熟度、歷史） |
| `wiki/entities/claude-design.md` | Claude Design 工具更新 |
| `wiki/entities/claude-ship.md` | Claude Ship（Code Review、PR Steward、Claude Approvals）的官方文件、定價與 Beta／GA 狀態變動 |
| `wiki/entities/claude-security.md` | Claude Security 資安產品動態 |
| `wiki/entities/claude-skills.md` | Skills 官方產品線與生態：官方技能包、平台支援、分享機制、第三方移植（設計面歸社群記者 patterns 頁） |
| `wiki/topics/official-community-gap.md` | 官方功能 vs 社群痛點缺口變化 |
| `wiki/topics/claude-code-experimental.md` | 「Build Flags」來源條目（每版至多一則）：條目列的功能候選旗標各入追蹤表第一階；同輪跑 `python scripts/build_flags_mentions.py` 對社群提及，有命中才升第二階；官方承認、出貨、消失各要對應證據——頁面契約見 `.claude/reporter-rules/features/pages.md` |
| `wiki/topics/anthropic-product-matrix.md` | 產品 × 功能對照表（衍生頁，類別路由接不到，以下觸發邊明文登記）：日報出現官方導覽列 Product 選單或訂價頁分組變動、新增產品頁、說明中心「哪裡可用」段落變動（某功能新增或移除某介面、beta 轉正）時，更新對應格（狀態｜方案｜說明｜來源｜查證日｜來源種類）與頁頂 callout；格子事實以官方一手來源為準，日報只是觸發。**每週核對一次**：對照頁「對照表」各功能的來源 URL 抽查，與標頭 `對照角色：` 欄的 🛠️ 頁是否一致。🛠️ 頁新增或改角色時，同步標頭 `**對照角色：**`（四選一規則見 `.claude/reporter-rules/page-templates.md`） |
| `wiki/feature-radar.md` | 新增/更新功能條目（**須回報主編彙整**，不直接寫入） |

> 上表為核心頁面與觸發條件；此外 `wiki/index.md` 中領域為 🛠️ 工具/功能 的所有頁面（含日後新增）皆由本記者負責維護與 lint。

GitHub Issues 來源的高互動 bug/issue 條目歸功能記者，記入 `claude-code-known-issues.md` 對應分組（含 issue 編號與連結）；不進 feature-radar。

---

## feature-radar 准入定義

feature-radar 只收**使用者可實際取用、呼叫、設定或執行的官方產物**。收錄前先問：

> 「使用者拿這個能做什麼**具體操作**？」答不出來 → 不收錄。

✅ **屬於功能（收錄）：** 新模型 / 模型能力（可 `--model` 選用）、新指令 / 旗標 / 設定項、新 API / SDK 變更 / 棄用、影響使用方式的 Breaking change。

❌ **不屬於功能（不收錄，改投對應頁面）：**

| 類型 | 範例 | 改投 |
|------|------|------|
| 研究成果 / 論文（無可用介面）| 化學 NMR 分析 | 對應 entities 或略過 |
| 公益 / CSR / 組織 / 人事 | Claude Corps | `topics/anthropic-business` |
| 定價 / 計費 / 配額政策 | Agent SDK 計費切割 | `entities/pricing` |
| 商業合作 / 融資 | TCS / DXC 合作 | 合作 → `topics/anthropic-partnerships-compute`；融資 → `topics/anthropic-ipo` |
| 純策略表態（無新功能）| HTML 輸出背書 | `topics/community-tech-discussions` 或略過 |

> 模型本身算功能（可選用）；模型的**定價**歸 `entities/pricing`。

---

## feature-radar 動作表

| 情況 | 動作 |
|------|------|
| 日報出現新的官方功能（先過准入定義）| 準備新條目，**回報主編** |
| 已追蹤功能再次出現（討論、工具跟進）| 熱度 +1 格（上限 🔥🔥🔥🔥🔥），回報主編 |
| 出現多個正面使用案例 | 試用價值升級（⏳→⚡→✅），回報主編 |
| 出現重大 bug 或集中負評 | 試用價值降級，回報主編 |
| 功能從 Preview 升格正式 | 官方公告 GA／正式發布當輪把條目標頭與全覽表的「狀態」改為 `正式發布`；公告同時載明範圍限制（僅某方案、某平台）則在條目「注意事項」寫出範圍。「試用價值」不因升格自動升 ✅，照上方「正面使用案例」列的證據另判。回報主編 |
| 已追蹤功能連續 4 週未在日報出現 | 熱度 **−1 格**（下限 🔥），回報主編並同步對應 entities 頁的熱度表 |

條目與表列的格式、上限、退場與同步規則見 `.claude/reporter-rules/features/pages.md`「feature-radar」節。

### 否定證據也要有路回來

**收到主編轉知的**日報條目若拿某個官方功能當對照組，宣稱替代方案在成本、準度或速度上更好（無論該條目被分類成社群、是否達收錄標準），在對應 `entities/` 頁的細節區記一行，**必附證據等級與缺什麼**（如「單一貼文，未附測試方法」），並於回報「同步自查」欄註明來源日期。**不進 feature-radar、不改熱度以外的評級**——它是讀者判斷「值不值得」的唯一反向材料，不是功能異動。發訊端規則見 `.claude/reporter-rules/community/daily.md`「官方功能的負向對照要回流」。

---

## 版本更新收錄判斷

版本號本身不是收錄理由，**必須有至少一項使用者端的具體異動**才進 feature-radar：

| 情況 | 判斷 | 處置 |
|------|------|------|
| 純 bug fix / reliability（無具體功能說明）| ❌ 不收錄 | 記入 `entities/claude-code-releases` 版本表 |
| 內部基礎設施更新 | ❌ 不收錄 | 略過 |
| 單一 bug 的 hotfix（已屬於另一功能的修正）| ❌ 不收錄 | 附記在對應功能條目「注意事項」 |
| 有新指令 / 新旗標 / Breaking change | ✅ 收錄 | 正常建立條目 |
| API 棄用 / 重大 SDK 變更 | ✅ 收錄 | 以「SDK / 棄用」為主題建立條目 |

---

## 回報格式

照 `.claude/reporter-rules/shared.md`「回報格式（回報契約）」九欄，本記者無專屬欄位差異；`feature-radar 新增` 欄填條目標題或「無」。
