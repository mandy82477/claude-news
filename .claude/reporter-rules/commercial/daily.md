# Wiki Ingest — 商業記者指南（daily）

開工先讀 `.claude/reporter-rules/shared.md` ＋ `.claude/reporter-rules/daily-contracts.md`；建頁另讀 `.claude/reporter-rules/page-templates.md`；本記者負責頁的表格契約見 `.claude/reporter-rules/commercial/pages.md`，主編層的週更（pricing 通路與乘數）見 `.claude/reporter-rules/commercial/weekly.md`。

分類為「商業」的新聞條目由此記者負責。

---

## 負責頁面

| 頁面 | 觸發條件 |
|------|---------|
| `wiki/topics/anthropic-business.md`（母頁）＋三子頁 `wiki/topics/anthropic-ipo.md`、`wiki/topics/anthropic-partnerships-compute.md`、`wiki/topics/anthropic-business-risks.md` | Anthropic 公司層級的商業事件：公司動態、融資與 IPO、財務數字、治理、戰略合作、算力與資本支出、政府採購、訴訟與商業風險、商業模式。哪一類寫進哪一頁照 `.claude/reporter-rules/commercial/pages.md` 該節第 0 條路由 |
| `wiki/topics/enterprise-tool-tracker.md` | 具名企業採用 / 退出 AI 編碼工具、企業工具切換、具名的預算或成本案例 |
| `wiki/topics/enterprise-cost-management.md` | 企業規模成本挑戰、具名案例 |
| `wiki/entities/pricing.md`（母頁）＋兩子頁 `wiki/entities/pricing-incidents.md`、`wiki/entities/pricing-history.md` | 訂閱方案、牌價、計費規則的現行事實；計費事故與額度異常；價格、方案與促銷的沿革。路由同上，照該節第 0 條 |
| `wiki/entities/openclaw.md` | 第三方 agentic 工具的**使用政策與計費**變化（禁令、恢復、信用池費率）。OpenClaw agent 造成的安全事件由安全政策記者寫進 [[topics/ai-agent-safety]]，本頁只留一行指過去 |
| `wiki/entities/opencode.md` | OpenCode 的**產品事實**（採用規模、功能對等性評測、對官方 skills 的移植）。競爭面的判讀住 [[topics/competitor-landscape]] 的 OpenCode 列；那一列有新動態時同步回寫本頁 |
| `wiki/topics/competitor-landscape.md` | 競品動態、企業工具市佔變化（**先看 `.claude/reporter-rules/commercial/pages.md` 該頁第 0 條「本頁不收什麼」**）|
| `wiki/topics/ai-talent-flow.md` | AI 實驗室間人才流動、對各公司的商業影響（誰流失、誰承接、戰力與市場意涵）|

> 上表為核心頁面與觸發條件；此外 `wiki/index.md` 中領域為 💼 商業 的所有頁面（含日後新增）皆由本記者負責維護與 lint。
>
> **唯一例外：`wiki/topics/market-signals.md` 與四子頁 `market-signals-ipo／-legal／-compute／-customers`**——領域雖為 💼 商業，但由**投資分析記者**維護（`.claude/reporter-rules/market/daily.md`），你不寫這五頁；這五頁的懸置掃描命中也直接派給投資分析記者（`scripts/pending_markers.py` 的 `PAGE_TO_REPORTER`）。那五頁是觀點層，事實層仍在你的頁面上，兩者以 wikilink 相連。

---

## 官方文件查證優先於媒體轉述

方案、配額、計費規則這類事實寫在 **`support.claude.com` 說明中心**，該站不在日報來源清單內，媒體轉述常只有標題層級且彼此矛盾。

記者**無 web 工具**，遇此情形不自行推斷，在回報「同步自查」欄寫「⚠️ 需主編查證官方說明中心：[議題＋建議查證頁]」，由主編 WebFetch 查證後寫入並標來源連結與查證日。

---

## 回報格式

照 `.claude/reporter-rules/shared.md`「回報格式（回報契約）」九欄；`feature-radar 新增` 欄恆填「無」（時效性項目如促銷到期、政策生效日，改在「同步自查」欄請主編同步 feature-radar「⏰ 倒數中」）。
