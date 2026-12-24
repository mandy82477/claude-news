---
page: "entities/opus-4-8-archive"
kind: "entity"
status: "resolved（封存頁）"
domain: "🤖 模型"
last_updated: "2026-12-23"
last_news_update: "2026-08-27"
status_main: "resolved"
days_since_news: 119
parent: "entities/opus-4-8"
children: "[]"
page_role: "archive"
days_since_news_subtree: 119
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
# Claude Opus 4.8 · 原始條目

**狀態：** resolved（封存頁）
**領域：** 🤖 模型
**上層：** [[entities/opus-4-8]]
**最後更新：** 2026-12-23
**最後新聞更新：** 2026-08-27

> 本頁是原始條目的存放處，重點層見 [[entities/opus-4-8]]。

---

## 2026-05

| 日期 | 事件 |
|------|------|
| 2026-05-31 | Thinking 模式 context drain 量化：每輪最高 900K cache tokens（4.7 僅 14K–34K），引發費用可控性討論 |
| 2026-05-30 | UltraCode 嚴重 bug：1.7M tokens 消耗無輸出、無退款；Qwen distillation 爭議（主流否定）；v2.1.158 擴展至 Bedrock/Vertex/Foundry |
| 2026-05-29 | v2.1.156 修復 thinking blocks 400 錯誤；社群混合反映（行為退步投訴 + 大型任務好評）|
| 2026-05-28 | 正式發布，HN 1662 分；Dynamic Workflows Research Preview 同步推出；Fast Mode 降至前代 1/3 費用 |

## 2026-06

| 日期 | 事件 |
|------|------|
| 2026-06-24 | 第三方評測：Gemini 3.5 Flash 35.4 vs Opus 4.8 34.8 略勝，指令遵循失誤所致（詳見上方「社群評價」） |
| 2026-06-24 | 跨平台高錯誤率事件：API、Claude Code、Console 三平台皆受影響，範圍較 6/22 更廣（詳見上方「社群評價」） |
| 2026-06-22 | 529 Overloaded 事件：全球約 90 分鐘中斷，Max Plan 用戶錯誤激增（詳見上方「社群評價」） |
| 2026-06-22 | Quake 瀏覽器版程序生成關卡：GitHub Copilot + Opus 4.8 編譯 WebAssembly 版本（[leereilly.net](https://leereilly.net/quakelike/)）|

---

## 改列 Legacy 前的頁面內容

> 下面是 [[entities/opus-4-8]] 縮成短頁（2026-12-23）前的原文，原樣搬來、未改寫；裡面的「現行」「目前」指的是當時。

### 現況（改版前原文）

**2026-11-30**：Opus 4.8 的 fast mode 移除——GitHub Copilot 在所有體驗（Chat、行內編輯、ask 與 agent 模式、程式碼補全）下架 Opus 4.8（fast）（[GitHub Changelog](https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026)）；官方 API 側的移除日同為 11-30，見 [[entities/pricing]]。標準 Opus 4.8 不受影響。

**2026-11-24**：GitHub Issue #68780 回報 Opus 4.8、5.0 推理能力明顯退化，即使 Max effort 仍嚴重下滑，43 則留言、35 個 👍，官方尚無回應；完整記錄見 [[entities/opus-5]]「歷史記錄」（GitHub Issue #68780，2026-11-24）。

**定位**：官方已列 Legacy，退役不早於 2027-05-28。2026-07-25 [[entities/opus-5|Opus 5]] 發布並取代 Opus 4.8 成為次旗艦（詳見 [[entities/opus-5#你現在拿到的是什麼]]），其後 2026-09-23 [[entities/opus-5-5|Opus 5.5]] 再成為現行 Opus。近兩週的「Opus 5」傳聞（HackerNoon 07-24、TestingCatalog 07-23 等，見下方「下一代模型觀察」歷史記錄）就此獲得官方證實。Opus 4.8 本身能力與規格未變，仍是 Fable 5 護欄觸發時的 fallback 模型，但已不再是次高階公開模型的首選。官方模型總覽頁已將它標為 Legacy、載明退役不早於 **2027-05-28**，建議遷移至 [[entities/opus-5|Opus 5]]（2026-09-07 查證）

Claude Opus 4.8 於 2026-05-28 正式發布，同步推出 Dynamic Workflows（Research Preview）與 Fast Mode 降價，是 2026 年以來 Anthropic 發布規模最大的旗艦更新。**2026-06-09 Claude Fable 5 發布後，Opus 4.8 不再是最高階公開模型**，現作為 Fable 5 安全分類器觸發時的 fallback 模型（< 5% session 觸發）——出口管制期間（2026-06-13 停用至 06-30 解除、07-01 全球恢復）Opus 4.8 曾是 Fable 5 全面下線時的唯一替代選項，管制已於 2026-07-01 解除，現行 fallback 角色改由 Fable 5「Defense in Depth」分類器觸發（詳見 [[entities/fable-5]]）。核心指標：SWE-bench Pro 69.2%（1M context window）；Fast Mode 速度為標準的 2.5 倍、費率降至前代的 1/3。

### 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥 |
| 試用價值 | ⚡ 有條件推薦（2026-09-07 判定）|
| 最適合 | 大型 agentic 任務、multi-step 工作流、需要 1M context 的長文件處理 |
| 不適合 | 追求穩定性的生產環境（初期社群反映有行為退步）|

> 詳細最新熱度見 [[feature-radar]]

### 核心指標

| 項目 | 數值 |
|------|------|
| SWE-bench Pro | 69.2% |
| Context Window | 1M tokens |
| 定價 | $5 / $25（與 Opus 5 同價）|
| Fast Mode 速度 | 2.5× 標準速度 |
| Fast Mode 費用 | 前代的 1/3 |
| Dynamic Workflows 子代理上限 | 1,000 個平行子代理 |

### 新功能

#### Dynamic Workflows（Research Preview）

允許 Claude Code CLI、Desktop 及 VS Code 擴充在單一 session 內動態撰寫 orchestration scripts，最多啟動 **1,000 個平行子代理**，處理超大規模工作：

- 跨 service 的 bug hunt
- 觸及數百個檔案的大型 migration
- 多角度壓力測試

**目前限制：** Research Preview，限 Max 方案用戶。見 [[feature-radar]]。

```bash
# Dynamic Workflows 在 Claude Code CLI 中自動啟用（Max 方案）
claude code "Migrate all legacy API endpoints in this monorepo"
```

#### Fast Mode

Opus 4.8 的 Fast Mode（2.5× 速度）費用降至前代的 **1/3**，顯著降低高速推論的成本門檻。

**已於 2026-11-30 移除**：官方 2026-10-30 宣告淘汰、11-30 移除（[[entities/pricing]]），Copilot 同日下架（[GitHub Changelog](https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026)）；仍要 fast mode 者改用 [[entities/opus-5-5|Opus 5.5]]。

#### 使用者可控任務努力程度

claude.ai 用戶現可調節 Claude 在任務上投入的努力程度，不再完全由模型自行決定。

### 社群評價

#### 正面
- HN score 1662（發布後 24 小時最高討論量）
- Dynamic Workflows 被視為 Claude Code 工作流的重大突破
- Fast Mode 降價受到廣泛歡迎

#### 負面（待觀察）
- ⚠️ **第三方對比評測失利（2026-06-24）**：RuntimeWire 對 Opus 4.8 與 Gemini 3.5 Flash 進行評測，最終分數 35.4 對 34.8 由 Gemini 略勝；Gemini 在四項任務贏三項。Claude 的失分主因是 messy-orders-to-json 任務中輸出含 Markdown code fence，違反 JSON-only 指令；分析師指出此為指令遵循失誤，非能力差距，HN score 3（低討論量，參考價值有限）
- ⚠️ **跨平台高錯誤率事件（2026-06-24）**：Claude Opus 4.8 出現跨 API、Claude Code 與 Console 的高錯誤率，Anthropic 正在調查中（[dev.to](https://dev.to/damogallagher/claude-opus-48-is-seeing-elevated-errors-across-api-claude-code-and-console-1g9a)）；影響範圍較 6/22 更廣
- ⚠️ **529 Overloaded 大規模事件（2026-06-21~22）**：Anthropic 官方確認 Opus 4.8（及 4.7、4.6、Sonnet 4.6）出現 elevated error rates；另有全球約 90 分鐘中斷；Max Plan 用戶反映自 06/21 起錯誤持續激增，coding tasks 與 Claude Code 受影響尤重（[cybersecuritynews.com](https://cybersecuritynews.com/anthropic-claude-ai-outage/)）
- ⚠️ Reddit 部分用戶反映 4.8 引入奇怪的 "pecl scripts" 行為，強制使用自訂工具做簡單文件修改
- ✅ "thinking blocks cannot be modified" 400 錯誤：v2.1.156 已修復（[[entities/claude-code]]）
- ⚠️ MarginLab SWE-bench-Pro 追蹤發現：Opus 4.7 在 4.8 發布前一週有統計顯著下降，發布後立即恢復（見 [[topics/code-quality-decline]]）
- ⚠️ **UltraCode 嚴重 bug（2026-05-30）**：Dynamic Workflows 用戶回報 1.7M tokens 消耗後零輸出；8 個子代理陷入退化迴圈（結果未快取、多次重新部署）；Anthropic 無退款機制；建議生產環境設定嚴格 token 上限
- ⚠️ **Thinking 模式 context window 超快耗盡（2026-05-31）**：用戶實測 Opus 4.8 + Thinking 每輪最高寫入 **900,000 cache tokens**，Opus 4.7 僅 14,000–34,000（40–60 倍差距）；重度工作流需全面重新評估 session 設計
- ⚠️ **ultracode 模式 70 agent 實測（2026-05-31）**：用戶請求「deep search」後系統自動生成約 70 個 agent 跑四階段 pipeline；展示 Dynamic Workflows 規模上限，但引發 context 耗盡與費用可控性的實際討論
- ⚠️ **德語品質退步（2026-05-29–30）**：德語用戶反映文法異常、Max Thinking 模式過慢；整體感覺不及 Opus 4.6 穩定（Reddit）
- ⚠️ **Qwen distillation 爭議（2026-05-29–30）**：社群截圖流傳 Opus 4.8 自稱 Alibaba Qwen；主流判斷為 proxy 詐騙服務而非真實 distillation（HN score 20）

### 與前代比較

| 指標 | Opus 4.7 | Opus 4.8 |
|------|---------|---------|
| SWE-bench Pro | — | 69.2% |
| Context Window | 200K | 1M tokens |
| Dynamic Workflows | ❌ | ✅ Research Preview |
| Fast Mode 費用 | 基準 | 1/3 |
| 定價 | 基準 | 同價 |
