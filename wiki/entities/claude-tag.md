---
page: "entities/claude-tag"
kind: "entity"
type: "product"
status: "beta（公開測試版，2026-10-23 官方查證）"
domain: "🛠️ 工具/功能"
last_updated: "2026-11-16"
last_news_update: "2026-11-16"
status_main: "beta"
matrix_role: "產品"
days_since_news: 21
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 21
inbound_links: 4
attribution_count: 4
attribution_last: "2026-11-16"
top_source: "github"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Tag

**類型：** product
**狀態：** beta（公開測試版，2026-10-23 官方查證）
**領域：** 🛠️ 工具/功能
**對照角色：** 產品（入口：Slack 裡 @Claude；誰起手：你每句下令）
**首次出現：** 2026-06-24
**最後更新：** 2026-12-08
**最後新聞更新：** 2026-12-08

> **最新動態**（2026-12-08）
> Help Center release notes 新增：Team／Enterprise 方案 Owner 現可讓 Slack 頻道裡的人向 Claude 詢問某個 GitHub repo 的問題，不必授予 Claude 完整 repo 存取權（具體設定路徑未載）。

---

## 現況

**官方文件更新（2026-12-08，Help Center release notes）：** Team／Enterprise 方案的 Owner 現可讓 Slack 頻道裡的人向 Claude 詢問某個 GitHub repo 的問題，不必授予 Claude 完整 repo 存取權；具體設定路徑未載（[原文](https://support.claude.com/en/articles/12138966-release-notes)）。

**最新動態（2026-11-16）：** anthropic-sdk-python v2.9.0 與 TypeScript sdk-v1.9.0 新增 Update Bundle，可設定並讀回 Claude Tag Bundle 的指示內容；RBAC Role 讀取端點同時新增 source 與 error codes 欄位（官方原文截斷，詳見 [[entities/claude-code-releases#最新版本]]）。

Claude Tag 是 Anthropic 於 2026-06-24 發布的 Slack-native AI 協作工具，讓 AI 以隊友身份加入 Slack 頻道，可讀取頻道上下文、記憶資訊、主動完成任務，並連接程式碼庫、工具與資料。Anthropic 內部已有 **65% 產品程式碼**由 Claude Tag 生成，定位為 Claude Code 向「更主動、更團隊協作」方向的延伸。

方案與狀態（僅 Team／Enterprise，由 Owner 在 admin-settings 配對 Slack 工作區）見 [[#使用指南]]。

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥 |
| 試用價值 | ⚡ 有條件推薦 |
| 最適合 | 已重度使用 Slack 的工程團隊；需要 AI 常駐頻道、跨工作階段記憶任務的協作場景 |
| 不適合 | 不使用 Slack 的團隊；對 AI 讀取頻道上下文有隱私顧慮的組織 |

> 詳細最新熱度見 [[feature-radar]]

## 核心功能

- **頻道上下文感知**：可讀取 Slack 頻道歷史訊息，理解對話脈絡
- **跨工作階段記憶**：記憶任務狀態與資訊，不需每次重新說明
- **主動任務完成**：可在頻道中主動執行任務，而非僅被動回覆
- **工具 / 資料連接**：可連接程式碼庫、內部工具與外部資料源

## 穩定性事件

- ✅ **已修復（服務已恢復）**｜**GitHub 操作錯誤率一度升高**（2026-07-07，同日 15:52 UTC 解決）：Anthropic Status 頁面確認 Claude Tag 的 GitHub 操作一度出現錯誤率升高，屬短暫事件，已於同日恢復正常，官方未公布根因；見 [事故頁](https://status.claude.com/incidents/d23j8s7t8rx2)

## 使用指南

僅 Team／Enterprise 可用（個人方案不可用）：由組織 Owner 在 admin-settings 配對 Slack 工作區（2026-10-23 官方查證，[官方文件](https://claude.com/docs/claude-tag/overview)）。發布公告：

```
https://www.anthropic.com/news/introducing-claude-tag
```

## 相關議題

- [[entities/claude-code]] — Claude Tag 定位為 Claude Code 的延伸，代表 Anthropic 向 Slack 生態擴張
- [[topics/official-community-gap]] — 社群長期要求 AI 工具整合進日常協作流程，Claude Tag 為官方回應

## 歷史記錄

| 日期 | 事件 |
|------|------|
| 2026-06-24 | Anthropic 發布 Claude Tag，進入今日 HN 熱門討論（情緒 😊）；Anthropic 內部 65% 產品程式碼由 Claude Tag 生成（官方公告數據） |
| 2026-07-07 | GitHub 操作錯誤率一度升高，Anthropic Status 頁面確認並展開調查 |
| 2026-10-23 | 官方查證：文件全站標 Public Beta，僅 Team／Enterprise，Owner 於 admin-settings 配對 Slack（[來源](https://claude.com/docs/claude-tag/overview)） |
| 2026-10-23 | anthropic-sdk-python v2.3.0 新增 Claude Tag endpoints，服務 Claude Enterprise 組織（[Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.3.0)） |
| 2026-11-16 | anthropic-sdk-python v2.9.0／TS sdk-v1.9.0 新增 Update Bundle；RBAC Role 讀取端點新增 source／error codes（原文截斷）（[Release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.9.0)） |
| 2026-12-08 | Help Center release notes：Team／Enterprise Owner 可讓 Slack 使用者向 Claude 詢問 GitHub repo 問題，不授予完整 repo 存取權（[原文](https://support.claude.com/en/articles/12138966-release-notes)） |
