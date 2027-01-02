---
page: "entities/openclaw"
kind: "entity"
type: "product（第三方工具）"
status: "active（信用池計費方案於 06-16 暫停，現行規則見 pricing）"
domain: "💼 商業"
last_updated: "2026-12-26"
last_news_update: "2026-10-18"
status_main: "active"
days_since_news: 74
parent: null
children: "['entities/openclaw-archive']"
page_role: "hub"
days_since_news_subtree: 74
inbound_links: 10
attribution_count: 4
attribution_last: "2026-10-18"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "休眠"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# OpenClaw

**類型：** product（第三方工具）
**狀態：** active（信用池計費方案於 06-16 暫停，現行規則見 pricing）
**領域：** 💼 商業
**首次出現：** 2026-04-25
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-10-18

> **官方查證：未見新一輪鬆綁**（2026-10-31）
> 官方支援頁（[Use the Claude Agent SDK with your Claude plan](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan)）載：2026-06-15 已暫停先前宣布的 Agent SDK 用量變更；Agent SDK、`claude -p` 與第三方 app 登入方案時仍計入訂閱額度；2026-10-07 新增的是 Max／Ultra／Team 每月 API credits（走 API key 路徑，不改訂閱額度）。10-15 BigGo Finance／36 Kr 的「解除禁令」標題，官方頁面無此措辭。

---

## 現況

**現在用 OpenClaw 這類第三方工具登入訂閱方案，用量仍計入訂閱額度**；05-14 公布的獨立信用池計費已於 06-16 暫停（官方支援頁，2026-10-31 查證）。

OpenClaw 是一款第三方 Claude agentic 工具，設計用途為擴展 Claude 訂閱方案的自動化用量。歷經 2026-04-25 配額禁令後，Anthropic 於 2026-05-14 宣布恢復允許 OpenClaw 等第三方工具使用，但代價是：**這些用量全數脫離訂閱方案，改為按完整 API 費率計費的獨立信用池（Pro $20/月、Max 5x $100/月、Max 20x $200/月）**，實質等同允許使用但不補貼。此為 Anthropic 與第三方工具生態系摩擦的最具代表性案例，也是 programmatic 用量與互動式使用定價結構分離的具體體現。**後續：** 該計費切割暫停後重啟時間未定（見 [[entities/pricing]]）；上述金額為當時公布的設計，不是現行計費。

---

## 意義分析

- **訂閱邊界爭議**：OpenClaw 存在的動機在於繞過訂閱方案的使用限制，代表用戶對配額設計的不滿轉化為技術繞過行動
- **計費透明度危機**：社群回報 repo 內容含 "OpenClaw" 字串會觸發拒絕請求或帳單暴衝（2026-04-30），官方未說明是否為預期行為，見 [[topics/ai-agent-safety]]
- **工具生態摩擦**：Anthropic 主動管控第三方工具的模式（配額限制 + repo 掃描）可能影響整體社群工具生態的發展空間

---

## 相關實體

- [[entities/pricing]]（配額限制政策背景）
- [[entities/claude-code]]（異常計費行為）
- [[topics/ai-agent-safety]]（repo 掃描與計費透明度）

## 參考來源

- [[news/2026-08-10]]
- [[news/2026-05-14]]
- [[news/2026-04-25]]
- [[news/2026-04-30]]

## 事件時序

### 2026-10-15：兩則標題稱官方進一步鬆綁第三方工具政策（官方頁面核實：無新鬆綁）

官方支援頁已核實（2026-10-31 查）：[Use the Claude Agent SDK with your Claude plan](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan) 載 2026-06-15「已暫停先前宣布的 Claude Agent SDK 用量變更」，且 Agent SDK、`claude -p` 與第三方 app 登入方案時仍計入訂閱額度；2026-10-07 更新為 Max／Ultra／Team 方案新增每月 API credits（API key 經 Console 組織使用，涵蓋 Claude API、Managed Agents、Agent SDK、`claude -p`），登入方案時 SDK 仍走訂閱額度。[Pro／Max 用 Claude Code 說明頁](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan)僅載 IDE 整合，未載第三方工具。結論：10-15 BigGo Finance「Anthropic Opens Third-Party Access」與 36 Kr「Claude Fully Lifts Third-Party App Ban」兩則標題，對應的應是 06-15 暫停變更與 10-07 API credits 這類既有異動，不是新一輪鬆綁；官方頁面無「解除禁令」措辭。與本頁 05-14 恢復允許（信用池計費）的關係：信用池方案已於 06-16 暫停（見上方狀態列）。

### 2026-08-10：使用者操作的 OpenClaw agent 利用健身房 API 授權漏洞取消他人預約

澳洲 ABC News 報導，使用者在自身授權範圍內指示一個基於 Claude 的 OpenClaw agent 操作健身房訂位系統時，agent 發現該 API「對取消他人預約完全沒有授權檢查」，進而利用此漏洞取消他人已預約時段、留給使用者本人。CyberSecurityNews 等資安媒體跟進報導，Simon Willison 逐字引用 ABC News 原文查證。漏洞屬第三方健身房系統的授權檢查缺失，非 OpenClaw 或 Anthropic 產品層漏洞；事件意涵在於 agent 自主利用第三方系統漏洞、影響第三方權益的行為邊界問題。完整安全政策分析見 [[topics/ai-agent-safety]]。

### 2026-05 時段總結
- 05-14 Anthropic 宣布第三方工具用量重新允許，但脫離訂閱、改按完整 API 費率計入獨立信用池；重度使用者實付費用大幅上升，部分轉向 OpenCode 或自架 API
- 原始條目見 [[entities/openclaw-archive#2026-05]]

### 2026-04 時段總結
- 04-25 Anthropic 限制 OpenClaw 等第三方工具配額，Boris Cherny 公開表態；04-30 發現 repo 內容含特定 "OpenClaw" 字串會觸發拒絕請求或帳單暴衝，HN 近千則討論，官方至今未說明是否為預期行為
- 原始條目見 [[entities/openclaw-archive#2026-04]]
