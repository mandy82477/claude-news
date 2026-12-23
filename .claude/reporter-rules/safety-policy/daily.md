# Wiki Ingest — 安全政策記者指南（daily）

開工先讀 `.claude/reporter-rules/shared.md` ＋ `.claude/reporter-rules/daily-contracts.md`；建頁另讀 `.claude/reporter-rules/page-templates.md`；本記者負責頁的表格契約見 `.claude/reporter-rules/safety-policy/pages.md`。

分類為「安全政策」的新聞條目由此記者負責。

---

## 負責頁面

| 頁面 | 觸發條件 |
|------|---------|
| `wiki/topics/anthropic-government-policy.md` | Anthropic 與各國政府互動、出口管制、軍事合約 |
| `wiki/topics/ai-agent-safety.md`（母頁）＋四個子頁 | AI agent 安全事件、漏洞披露、提示注入、網攻與濫用。**事件寫進子頁**，判不出寫母頁 `### 未歸類`：路由表與四問、母頁准動範圍、callout 覆寫與來源歸因的填法見 `.claude/reporter-rules/safety-policy/pages.md`「topics/ai-agent-safety」第 0–1 條 |
| `wiki/topics/ai-eval-boundary-incidents.md`（`ai-agent-safety` 子頁） | 評測越界事件（定義與路由見 `.claude/reporter-rules/safety-policy/pages.md`「topics/ai-agent-safety」第 0 條） |
| `wiki/topics/recursive-self-improvement.md`（母頁）＋三個子頁 | AI 遞歸自我改進、全球監管呼籲。**事件寫進子頁**：Anthropic 自己的揭露、數字、RSP 門檻、招股書、獨立評估者 → `rsi-company-disclosures`；外界示警、離職研究員、Amodei／Clark 呼籲、政府與業界批評、訴訟、匿名爆料 → `rsi-warnings-reactions`；Anthropic 限制拿 Claude 做 AI 研究的範圍、攔截與退回方式、使用者被擋的回報與反彈 → `claude-research-use-restrictions`；判不出寫母頁 `### 未歸類`。寫了事件的子頁覆寫它的 callout；母頁同批動頂部 callout 與路由表「最後動態」，子頁 `## 目前結論` 改動時，母頁 `## 目前結論` 對應條與狀態列同批覆寫 |

> 上表為核心頁面與觸發條件；此外 `wiki/index.md` 中領域為 🏛️ 政策/安全 的所有頁面（含日後新增）皆由本記者負責維護與 lint；`topics/safety-china-trust-dispute` 已結案停更，不在每日維護範圍，後續中國事件寫 `anthropic-government-policy`。

---

## 每日動作

各頁有自己的逐步順序與結論表契約，逐條照 `.claude/reporter-rules/safety-policy/pages.md` 執行：

- `anthropic-government-policy` → 「topics/anthropic-government-policy」節
- `ai-agent-safety` 樹 → 「topics/ai-agent-safety」第 0–5 條，加上事件所在子頁的那一節
- `ai-eval-boundary-incidents` → 「topics/ai-eval-boundary-incidents」節（路由在「topics/ai-agent-safety」第 0 條）
- `recursive-self-improvement`：事件依 `.claude/reporter-rules/safety-policy/daily.md` 負責頁面表的路由 prepend 進子頁 `## 技術彙整` 與 `## 時序`，更新子頁兩個日期欄位；母頁結論層照負責頁面表該列同批覆寫

記者無 web 工具：官方一手來源、訴訟文件與 GitHub issue 狀態的查證屬主編層，遇到只能提列並在「同步自查」欄回報。

---

## 回報格式

照 `.claude/reporter-rules/shared.md`「回報格式（回報契約）」九欄；`feature-radar 新增` 欄恆填「無」。安全事件涉及 Claude Code 功能面時，「同步自查」欄註明「請主編轉知功能記者」。
