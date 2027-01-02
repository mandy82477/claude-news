---
page: "entities/claude-docs"
kind: "entity"
type: "feature"
status: "active（2026-10-08 起脫離 beta，所有方案含 Free 可用；2026-10-23 官方查證）"
domain: "🛠️ 工具/功能"
last_updated: "2027-01-02"
last_news_update: "2026-12-18"
status_main: "active"
matrix_role: "功能"
days_since_news: 15
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 15
inbound_links: 6
attribution_count: 5
attribution_last: "2026-12-18"
top_source: "claude-changelog"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Docs

**類型：** feature
**狀態：** active（2026-10-08 起脫離 beta，所有方案含 Free 可用；2026-10-23 官方查證）
**領域：** 🛠️ 工具/功能
**對照角色：** 功能（產出物）
**首次出現：** 2026-09-17
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-18

> **最新動態**（2026-12-18）
> 官方近期兩項分享異動：多數新建 Claude Docs 的「Anyone with the link」連結現在不需要帳號也能開（12-16）；收到分享的任何權限層級的人現在都能匯出 doc（Word／PDF／Markdown／HTML／純文字／Google Docs，12-10）。

---

## 現況

Claude Docs 是 Anthropic 於 2026-09-17 隨 [[entities/cowork|Claude Cowork 與 Chat 合併]]同步推出的官方文件工具（2026-10-08 起已脫離 beta，見 [[entities/claude-design]]），讓使用者可直接在 Claude 對話中建立、編輯文件，不需切換到外部應用程式。首波僅 Pro、Max 方案可用（2026-10-17 查官方說明頁已改載所有方案、預設開啟，見下方）；與既有 Artifacts 的功能邊界見下方 2026-10-17 查證段。

**09-25 操作路徑部分確認：** Help Center release notes 新增段落，稱可在任何對話中直接向 Claude 要求文件，**含 Claude Code 與 Artifact 介面**；輸出格式與 Artifacts 邊界已由 2026-10-17 查證補齊，見下段。

**官方說明頁確認操作路徑、匯出與 Artifacts 邊界（2026-10-17 查證）：** 依 [Help Center〈What are artifacts〉](https://support.claude.com/en/articles/17153992-what-are-artifacts)，Docs 是「與 Claude 及團隊即時共同撰寫的 living documents」。建立：在任何對話要求、於訊息框選 Output 後挑 Docs 範本，或從 Artifacts 分頁開始。編輯：直接打字，或選取文字按「Edit with Claude」，Claude 只改標記段落。匯出：Word、PDF、Markdown、Google Docs。與 Artifacts 的邊界：Docs／Slides／Design 是現行的「範本型」artifact；2026-09-16 前在對話建立的屬 legacy artifact，仍可發佈分享但不能再新建。方案：所有方案、預設開啟（Enterprise 自 2026-10-15 預設開啟，owner 可提早啟用）。

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥 |
| 試用價值 | ⏳ 觀望 |
| 最適合 | 待社群實測後補齊 |
| 不適合 | 待社群實測後補齊 |

> 自 2026-09-17 發布至今未見社群操作心得，熱度與試用價值仍待實測（2027-01-02 核）；期間官方仍在改分享與匯出行為，最近一次見下方 12-16 條。詳細熱度見 [[feature-radar]]

## 使用指南

所有方案（含 Free）使用者於 claude.ai 對話中直接請 Claude 建立或編輯文件，即可觸發 Claude Docs（2026-10-08 起脫離 beta，2026-10-23 官方查證，[來源](https://claude.com/resources/articles/dashboards-and-motion)）；具體選單路徑官方未附截圖，待補。

## 核心功能

- **對話內建立與編輯文件**：不需離開 Claude 對話介面。
- **連結無帳號也能開（2026-12-16）**：多數新建的 Claude Docs 以「Anyone with the link」分享時，沒有 Claude 帳號的人也能開啟閱讀，組織外的人不必先建帳號。
- **任何權限層級皆可匯出（2026-12-10）**：被分享 doc 的人（viewer、commenter、editor，含組織外受邀者）現在都能點 Export，存成 Word、PDF、Markdown、HTML、純文字或 Google Docs。
  - **與 Claude Sheets 不同，不是矛盾**：`[[entities/claude-workspace-suite]]` 記 Sheets 的「Anyone with the link」**僅已登入者可檢視**。兩者是各自的官方設定，不是其中一條過期——**Docs 放寬到免帳號、Sheets 沒有**。
  - ⚠️ **治理缺口**：官方未說明「多數」的例外是哪些、舊 doc 是否同步放寬、Team／Enterprise 管理員能否關閉（2027-01-02 查，說明中心與 Changelog 皆未載）。
- 其餘功能細節（版本歷史、協作）官方摘要未載明，待補。

## 相關議題

- 同批推出：[[entities/cowork]]（Cowork／Chat 合併）、[[entities/claude-slides]]、[[entities/claude-design]]（整合進對話，可輸出 PowerPoint／PDF）
- 哪些產品裡用得到 Claude Docs（Claude app／Code／Tag／Duet 逐格對照）：[[topics/anthropic-product-matrix]]
- 分享與協作權限的對照組（Sheets 的「Anyone with the link」僅已登入者可檢視）：[[entities/claude-workspace-suite]]
- [[entities/claude-code]]（2026-09-17 同日，桌面版終端機 session 也改讀帳號層的 skills／plugins 設定，與本頁同屬「設定收攏到帳號」那一波）

## 參考來源

- [Claude Help Center release notes](https://support.claude.com/en/articles/12138966-release-notes)（官方文件變更偵測，2026-09-25 查，非新聞報導）
- [官方部落格：Claude Cowork and chat are now one Claude](https://claude.com/blog/cowork-is-now-claude)（2026-09-17；HN 討論 226 分；Simon Willison 部落格轉引）
- Google News／Reuters、TechCrunch、Axios、Fortune、VentureBeat、Computerworld（2026-09-17，同事件媒體報導，僅標題／框架可用）
- [[news/2026-09-17]]、[[news/2026-09-25]]

## 歷史記錄

| 日期 | 事件 |
|------|------|
| 2026-12-16 | 多數新建 Claude Docs 的「Anyone with the link」連結，沒有 Claude 帳號的人也能開啟（[Claude Changelog](https://claude.com/changelog/claude-docs-links-open-without-an-account)） |
| 2026-12-10 | 被分享 doc 的任何權限層級（含組織外受邀者）皆可匯出 Word／PDF／Markdown／HTML／純文字／Google Docs（[Claude Changelog](https://claude.com/changelog/docs-export-any-access)） |
| 2026-10-23 | 官方查證：2026-10-08 起脫離 beta，所有方案含 Free 可用，頁頭狀態同步更正（[來源](https://claude.com/resources/articles/dashboards-and-motion)） |
| 2026-09-25 | Help Center release notes 新增段落：可在任何對話（含 Claude Code、Artifact 介面）直接要求文件；輸出格式與跟 Artifacts 邊界仍未載明 |
| 2026-09-17 | 建頁。官方隨 Cowork／Chat 合併同步推出 Claude Docs（beta），先開放 Pro、Max 方案 |
