---
page: "entities/claude-workspace-suite"
kind: "entity"
type: "feature"
status: "正式發布（Whiteboards、Sheets 2026-12-17 起轉正式版；Sheets 含 Free 方案；Claude Data 全功能含認證查詢與即時分享皆已正式發布）"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-20"
last_news_update: "2026-12-20"
status_main: "正式發布"
matrix_role: "功能"
days_since_news: 13
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 13
inbound_links: 16
attribution_count: 4
attribution_last: "2026-12-20"
top_source: "anthropic-official"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude 協作三件組（Whiteboards、Sheets、Data）

Anthropic 在 Claude 內建的三項團隊協作功能：共用白板、試算表與接資料的儀表板，2026-11 推出。

**類型：** feature
**狀態：** 正式發布（Whiteboards、Sheets 2026-12-17 起轉正式版；Sheets 含 Free 方案；Claude Data 全功能含認證查詢與即時分享皆已正式發布）
**領域：** 🛠️ 工具/功能
**對照角色：** 功能（產出物；含 Whiteboards、Sheets、Data）
**別名：** Claude Whiteboards, Claude Sheets, Claude Data, Claude Dashboards
**首次出現：** 2026-11-10
**最後更新：** 2026-12-20
**最後新聞更新：** 2026-12-20

> **最新動態**（2026-12-20）
> Claude Sheets 經官方 Changelog 確認 2026-12-17 起轉為正式發布，含 Free 方案在內所有方案皆可用；Whiteboards、Claude Data（含認證查詢、即時分享）同日已轉正式版，三項協作功能現時全數脫離 beta。

---

## 現況

- **Claude Sheets 2026-12-17 起轉正式發布**（[Changelog](https://claude.com/changelog/claude-sheets-is-generally-available)，2026-12-20 查證；三件組吃的是原有方案額度、無獨立配額，規則見 [[entities/pricing]]）：含 Free 方案在內所有方案都能請 Claude 建立試算表、預算表或財務模型並與團隊一起編輯；此前僅見 Whiteboards／Data 轉正公告，Sheets 本身今日補上。
- **12-17 另有兩條官方 release notes**：Claude Whiteboards 轉正式版（GA）；Claude Data 的認證查詢與即時分享亦轉正式版——此前這兩項是 Claude Data 本體轉正式版（11-11）後仍留在 beta 的部分，現已補齊；官方未附範圍細節，待補。

官方文章（[Claude Whiteboards, Claude Sheets, and Claude Data](https://claude.com/resources/articles/sheets-whiteboards-data)）把三項功能一起介紹：Whiteboards 與 Sheets 以 beta 推出，原 Claude Dashboards 轉正式版並更名 Claude Data。三項所有付費方案都能用，網頁、桌面、手機都有（2026-11-14 查證）。

管理員在 Organization settings > Artifacts 開關三項。Enterprise 的 Claude Data 已於 11-20 起預設開啟（已生效，不再列於 [[feature-radar]] 倒數表）。

### 三項功能對照

| 功能 | 狀態 | 做什麼 | Team／Enterprise 預設 |
|------|------|--------|------|
| Claude Whiteboards | 正式版（12-17 起） | 團隊與 Claude 共用的腦力激盪白板 | 開／關 |
| Claude Sheets | 正式版（12-17 起，含 Free 方案） | Claude 陪你建、改的試算表 | 開／關 |
| Claude Data | 正式版（認證查詢、即時分享 12-17 起亦轉正式版） | 問公司資料，做認證指標與共用儀表板 | 開／11-20 起開 |

- **Claude Data 前置條件**：先接資料 connector（資料倉儲或 CRM）；Dashboards 時期支援的來源清單見 [[entities/claude-design#Claude Dashboards 與 Claude Motion（beta，2026-10-08 發布）]]。
- **Dashboards 沿革**：2026-10-08 以 beta 發布，2026-11-11 轉正式版並更名；查詢可稽核、用量算進方案上限的規則是否沿用，官方文章未再說。
- **Sheets 與 Whiteboards 細節**：匯入匯出、共編、用量與容量規則見下方「尚未取得的細節」節首條（已查證官方說明中心）。

## 與 Claude Meetings 的關係

Claude Meetings 是另一條產品線，不列為三件組（Whiteboards／Sheets／Data）成員；與 Sheets 同日（2026-11-10）見報，事實與計費交集都在 [[entities/claude-meetings]]。

## 時間線

- 2026-12-17：Claude Sheets 轉正式發布，含 Free 方案（[Changelog](https://claude.com/changelog/claude-sheets-is-generally-available)，2026-12-20 補查）；同日 Help Center release notes 另記兩條：Claude Whiteboards 轉正式版（GA）；Claude Data 認證查詢與即時分享轉正式版（官方未附範圍細節）
- 2026-11-15：ZDNET 實測稱 Claude Sheets 在四方面比用 Google Sheets 連接器更好用，具體四項與測試方法未載（僅標題可用）。
- 2026-11-15：確認 Enterprise 預設值：Claude Data 11-20 起預設開，Whiteboards、Sheets 預設關（取自官方文章，非 11-19）
- 2026-11-11：官方文章發布，HN 273 分；Dashboards 轉正式版更名 Claude Data
- 2026-11-10：Sheets 見報（Meetings 同日，見 [[entities/claude-meetings]]）；官方定價頁同步出現 Claude Sheets（beta）段落，異動見 [[entities/pricing-history]]
- 2026-10-08：Claude Dashboards（beta）與 Claude Motion 發布，見 [[entities/claude-design]]

## 尚未取得的細節

- **Sheets 與 Whiteboards 功能細節（官方說明中心，2026-12-05 查證）**：用量（含 Claude 的修改）算進方案上限，兩者皆是
  - [Sheets](https://support.claude.com/en/articles/18324300)：匯入 CSV、Google Sheets、Excel（含貼上）；匯出 .xlsx／CSV（PDF 尚無）；「Send to」轉其他工具
  - Sheets 協作：Can edit 者與 Claude 同時編輯同一批儲存格；外部人員不能留言；「Anyone with the link」僅已登入者可檢視；單表逾 50 萬儲存格
  - [Whiteboards](https://support.claude.com/en/articles/18324319-get-started-with-claude-whiteboards)：不能從檔案匯入（可加圖片、影片）；匯出 PNG，「Send to」Lucid／Miro／Zoho Vani
  - Whiteboards 協作：成員即時編輯、可跟隨他人視角；邀請組織外人員須開「Email invitations outside your organization」（Organization settings > Artifacts）
- **Whiteboards 板面上限**：單板最多約 3,000 個物件（含箭頭）、約 3.5 MB 內容（[說明中心](https://support.claude.com/en/articles/18324319-get-started-with-claude-whiteboards)「Current limitations」，查證 2026-12-19）；所有方案可用，Free 方案的板僅限私人。
- Claude Data 即時分享的對象權限與資料量上限：Dashboards 時期說明中心即未載，轉正式版後未見更新

## 相關實體

- [[entities/claude-design]]：Dashboards、Motion 的原居頁，Docs、Slides、Design 脫離 beta 也記在那裡
- [[topics/anthropic-product-matrix]]：產品 × 功能對照，三項尚未入表
- [[entities/cowork]]、[[entities/pricing-history]]

## 參考來源

- [Claude Changelog：Claude Sheets is now generally available](https://claude.com/changelog/claude-sheets-is-generally-available)（2026-12-17，2026-12-20 查證）
- [官方文章：Claude Whiteboards, Claude Sheets, and Claude Data](https://claude.com/resources/articles/sheets-whiteboards-data)（2026-11-11，2026-11-14 查證）
- [官方說明中心：Get started with Claude Dashboards](https://support.claude.com/en/articles/17454700-get-started-with-claude-dashboards)（2026-10-11 取得）
- [[news/2026-11-10]]
- [[news/2026-11-11]]
- [[news/2026-11-13]]

## 歷史記錄

- 2026-12-17：Claude Sheets 轉正式發布，含 Free 方案（[Changelog](https://claude.com/changelog/claude-sheets-is-generally-available)）；Claude Whiteboards 轉正式版；Claude Data 認證查詢與即時分享轉正式版（[Help Center release notes](https://support.claude.com/en/articles/12138966-release-notes)）
- 2026-11-15：自 [[entities/claude-design]] 分出獨立頁；補 Enterprise 預設開關與 11-20 倒數
