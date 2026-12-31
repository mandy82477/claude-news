---
page: "entities/claude-design"
kind: "entity"
type: "feature"
status: "active（初期，體驗粗糙）"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-21"
last_news_update: "2026-12-21"
status_main: "active"
matrix_role: "功能"
days_since_news: 10
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 10
inbound_links: 21
attribution_count: 10
attribution_last: "2026-12-21"
top_source: "official-docs"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Design

**類型：** feature
**狀態：** active（初期，體驗粗糙）
**領域：** 🛠️ 工具/功能
**對照角色：** 功能（產出物；含 Dashboards、Motion）
**首次出現：** 2026-04-27
**最後更新：** 2026-12-21
**最後新聞更新：** 2026-12-21

> **最新工具動態**（2026-12-21）
> 官方 Changelog 正式稿確認 Claude Motion GA 範圍為 Team／Enterprise 方案，與既有 beta 範圍一致；先前「官方未附範圍細節」待補已解除。

---

## 現況

- **12-17 官方 Changelog 確認 GA 範圍**：[Changelog](https://claude.com/changelog/claude-motion-is-now-generally-available) 稱 Claude Motion 脫離 beta、正式發布（GA），範圍為 Team／Enterprise 方案；[Help Center](https://support.claude.com/en/articles/12138966-release-notes) 同日 release notes 僅標題，未附範圍，本條以 Changelog 為準。
- **12-15 新增一條官方 release notes**：[Help Center](https://support.claude.com/en/articles/12138966-release-notes) 稱 Design、Slides 在 Claude Desktop 第三方整合全面開放使用（GA）；涵蓋範圍未附，待補。
- 11-11～12-14 間無新動態（2026-12-12 查核），獨立設計介面 12-14 關閉已是 09-17 公告的既定事項。

**09-17 起整合進對話介面：** 官方部落格宣布（隨 [[entities/cowork|Cowork 與 Chat 合併]]同批），Claude Design 現整合進 claude.ai 對話中，可直接編輯、展示簡報，並下載為 PowerPoint／PDF；獨立設計介面保留到 2026-12-14 後關閉，見下方「Docs、Slides、Design 脫離 beta」。

Claude Design 是 Anthropic 推出的 AI 設計工具功能，旨在讓 Claude 具備輔助 UI／視覺設計的能力。目前處於初期階段，社群評價以負面為主——幻覺嚴重、工具錯誤頻繁，且輸出設計風格過度貼近 Anthropic 自家品牌，忽略用戶提供的設計素材。初期問題是否已改善未見官方說明，但產品本身持續迭代（見下段官方同步能力）。

**與程式碼庫雙向同步已官方化：** 官方說明中心載明，在 Claude Code 下 `/design-sync` 可從 GitHub repo、設計檔、上傳檔或**本機程式碼庫**匯入一套或多套 design system，並在 Claude Design 與 Claude Code 之間往返保持同步（[官方說明中心](https://support.claude.com/en/articles/14604416-get-started-with-claude-design)，該文件 2026-08-06 更新，2026-09-06 查證）。

**Claude Code `/design` 指令已官方確認，與本頁 Claude Design 同源：** `/design` skill 將 Claude Design 的 artboard 工作流程帶入 CLI 與 Claude Code Desktop，以 artifacts 為基礎，下指令後 Claude 發佈一組可編輯的 UI artboard 供挑選、調整並實作；v2.1.234（2026-08-17）起提供，當時為 research preview（[官方 Week 34 週報](https://code.claude.com/docs/en/whats-new/2026-w34)）。**2026-10-23 官方查證：**Claude Code 文件現寫 Slides／Design／Docs 範本為 beta、不再是 research preview；Pro／Max／Team 預設開，Enterprise 由 Owner 逐項開，需 v2.1.265+（[官方文件](https://code.claude.com/docs/en/artifacts)）。

---

## Claude Dashboards 與 Claude Motion（beta，2026-10-08 發布）

官方公告與說明中心 2026-10-11 查證（[公告](https://claude.com/resources/articles/dashboards-and-motion)、[Dashboards 說明](https://support.claude.com/en/articles/17454700-get-started-with-claude-dashboards)）：

- **Claude Dashboards（beta）**：Pro／Max／Team／Enterprise 可用；2026-11-11 轉正式版、更名 Claude Data，見 [[entities/claude-workspace-suite]]。用白話提問，Claude 為每張圖寫 SQL、對資料來源執行，做成會更新的儀表板。
- **資料來源**：Amazon Redshift、BigQuery、ClickHouse、Databricks、Snowflake，以及已連上 Claude 的其他應用（如 Salesforce）。
- **可稽核**：每張圖顯示背後的查詢與上次更新時間；點數字看查詢，也可請 Claude 解釋。
- **用量**：算進方案用量上限。定位是快速探索型問題，深入分析官方建議送到別的工具。
- **交接對象**：Amplitude、Grafana、Hex、Mixpanel、Omni、PostHog、Sigma 等；Looker、monday.com、Tableau 標「即將推出」。
- **Claude Motion（2026-12-17 起正式發布，原 beta）**：Team／Enterprise 可用，訊息框輸入 `/motion`。Claude 寫程式碼把文字、圖表、圖形做成短動畫，可下載 MP4。
- **Motion 不是影片生成**：官方明說不使用影片生成模型，沒有生成畫面或 AI 人物；字、數字、時間點都可改。
- **管理員開關**：Enterprise 預設關閉，擁有者到 Organization settings > Artifacts 開，可用自訂角色限定群組。
- **未載**：資料量或圖表數上限、分享後對方的權限，說明中心都沒寫。

### Dashboards 轉正式版、Whiteboards 與 Sheets 上線（2026-11-11）

Dashboards 轉正式版並更名 Claude Data，另新增 Whiteboards、Sheets 兩項 beta。這批產品吃原有方案額度、沒有獨立配額（計價沿革見 [[entities/pricing-history]]），上線時機落在 IPO 定價前一週（公司面見 [[topics/anthropic-business]]）；功能、方案與 Enterprise 預設開關見 [[entities/claude-workspace-suite]]。

### Docs、Slides、Design 脫離 beta（同日）

- 三者所有方案含免費版皆可用；組織帳號 2026-10-15 起預設開啟，管理員可提前開。
- **獨立站關閉**：claude.ai/design 保留到 **2026-12-14**。關站後站內的聊天、專案留言與公開連結失效。
- **搬遷**：團隊 design system 從 Artifacts 頁的「Migrate team design systems」搬，原件在關站前不變（[搬遷指南](https://support.claude.com/en/articles/17440474)）。
- 企業面：artifact 支援 CMEK，管理員可選組織使用的 artifact 範本；簡報可匯出 PowerPoint／PDF 或送到 Google Slides。

---

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥 |
| 試用價值 | ❌ 不推薦 |
| 最適合 | 尚無明確推薦場景 |
| 不適合 | 正式設計工作流、需忠實呈現用戶品牌風格的場景 |

> 基於初期反饋，後續改善情況待更新。詳細最新熱度見 [[feature-radar]]

---

## 已知問題（初期社群評價）

- **幻覺嚴重**：設計輸出中出現不存在的元素或錯誤的尺寸設定（初期，截至 2026-04-27，後續未確認）
- **工具錯誤頻繁**：與 Claude Code 的回合制工作流不協調，工具呼叫常失敗（初期，截至 2026-04-27，後續未確認）
- **品牌風格偏移**：輸出設計過度貼近 Anthropic 自家品牌風格，忽略用戶上傳的設計素材和風格指引（初期，截至 2026-04-27，後續未確認）
- **Claude Code 整合差**：與 Claude Code 的協作工作流尚不順暢（初期，截至 2026-04-27，後續未確認）

---

## 系統提示詞洩露

2026-04-27，有開發者透過讓 Claude Design 洩漏部分指引，成功反向工程其系統提示詞，並以近似版本公開分享。此事件顯示 Claude Design 的提示工程邏輯可被複製至其他 LLM 或 Claude Code 環境，降低了其差異化壁壘。

---

## 歷史記錄

- 2026-12-17：Claude Motion 正式轉 GA，範圍 Team／Enterprise 方案（[官方 Changelog](https://claude.com/changelog/claude-motion-is-now-generally-available)，2026-12-21 查證補範圍）
- 2026-11-11：Dashboards 轉正式版更名 Claude Data，新增 Whiteboards、Sheets（beta）；後續追蹤移至 [[entities/claude-workspace-suite]]
- 2026-10-23：官方查證 Claude Code 端 `/design` 等範本現為 beta（非 research preview），需 v2.1.265+，Enterprise 由 Owner 逐項開（[來源](https://code.claude.com/docs/en/artifacts)）
- 2026-10-08：官方發布 Claude Dashboards 與 Claude Motion（beta）；Design、Docs、Slides 脫離 beta；獨立站訂 2026-12-14 關閉（2026-10-11 查證）
- 2026-10-09：官方「方案與定價」頁新增「Claude Dashboards (beta)」段落；Reuters、XDA 同日報導
- 2026-09-17：官方部落格宣布（隨 [[entities/cowork|Cowork／Chat 合併]]同批）Claude Design 整合進對話，可直接編輯、簡報並下載為 PowerPoint／PDF
- 2026-08-17（v2.1.234）：`/design` skill 上線（當時 research preview；現況見上），將 Claude Design 的 artboard 工作流程帶入 Claude Code CLI 與 Desktop，確認與本頁 Claude Design 同源（查證日 2026-09-20，[官方 Week 34 週報](https://code.claude.com/docs/en/whats-new/2026-w34)）
- 2026-09-06：官方說明中心確認 `/design-sync` 可自本機程式碼庫匯入 design system，並支援 Claude Design ↔ Claude Code 雙向同步（[官方說明中心](https://support.claude.com/en/articles/14604416-get-started-with-claude-design)，文件 2026-08-06 更新）——2026-07-16 dev.to 教學文章提及的同步能力至此獲官方佐證
- 2026-04-27：有開發者透過讓 Claude Design 洩漏部分指引，成功反向工程其系統提示詞，並以近似版本公開分享，顯示提示工程邏輯可被複製至其他 LLM 或 Claude Code 環境，降低了其差異化壁壘

---

## 相關實體

- 同日整合的產品：[[entities/cowork]]（Cowork／Chat 合併）、[[entities/claude-docs]]、[[entities/claude-slides]]
- Claude Code + Figma MCP 搭配使用：Creative Bloq 評測為另一種 AI 輔助設計路徑，與 Claude Design 定位有重疊
- [[entities/claude-code]]
- [[entities/claude-workspace-suite]]：Data、Whiteboards、Sheets

---

## 參考來源

- [官方 Changelog：Claude Motion is now generally available](https://claude.com/changelog/claude-motion-is-now-generally-available)（2026-12-17，2026-12-21 取得）
- [官方公告：Build live dashboards and animate explainers with Claude](https://claude.com/resources/articles/dashboards-and-motion)（2026-10-08，2026-10-11 取得）
- [官方說明中心：Get started with Claude Dashboards](https://support.claude.com/en/articles/17454700-get-started-with-claude-dashboards)（2026-10-11 取得）
- [官方方案與定價頁](https://claude.com/pricing)（2026-10-09，Claude Dashboards／Claude Design 段落新增）
- [官方文章：Claude Whiteboards, Claude Sheets, and Claude Data](https://claude.com/resources/articles/sheets-whiteboards-data)（2026-11-11，細節見 [[entities/claude-workspace-suite]]）
- [[news/2026-11-11]]
- [[news/2026-10-09]]
- [官方部落格：Claude Cowork and chat are now one Claude](https://claude.com/blog/cowork-is-now-claude)（2026-09-17，Claude Design 整合進對話段落）
- [[news/2026-09-17]]
- [[news/2026-08-18]]
- [[news/2026-04-27]]
- [dev.to：Artifacts in Claude Code: The Operator's Guide](https://dev.to/max_quimby/artifacts-in-claude-code-the-operators-guide-4fb0)（非官方來源，可信度評估見上方「現況」段落）
