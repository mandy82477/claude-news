---
page: "entities/opus-4-8"
kind: "entity"
type: "model"
status: "active（官方已列 Legacy，退役不早於 2027-05-28；次旗艦地位先由 Opus 5 接手，現行 Opus 為 [[entities/opus-5-5|Opus 5.5]]）"
domain: "🤖 模型"
last_updated: "2026-12-05"
last_news_update: "2026-11-30"
status_main: "active"
days_since_news: 12
parent: null
children: "['entities/opus-4-8-archive']"
page_role: "hub"
days_since_news_subtree: 12
inbound_links: 10
attribution_count: 8
attribution_last: "2026-11-30"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Opus 4.8

**類型：** model
**狀態：** active（官方已列 Legacy，退役不早於 2027-05-28；次旗艦地位先由 Opus 5 接手，現行 Opus 為 [[entities/opus-5-5|Opus 5.5]]）
**領域：** 🤖 模型
**首次出現：** 2026-05-28
**最後更新：** 2026-12-05
**最後新聞更新：** 2026-11-30

> **Fast mode 移除**（2026-11-30）
> GitHub Copilot 11-30 起在所有體驗下架 Opus 4.8（fast）；官方 API 的 4.8 fast mode 同日移除，之後請求回錯誤、不退回標準 4.8。

---

## 現況

**2026-11-30**：Opus 4.8 的 fast mode 移除——GitHub Copilot 在所有體驗（Chat、行內編輯、ask 與 agent 模式、程式碼補全）下架 Opus 4.8（fast）（[GitHub Changelog](https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026)）；官方 API 側的移除日同為 11-30，見 [[entities/pricing]]。標準 Opus 4.8 不受影響。

**2026-11-24**：GitHub Issue #68780 回報 Opus 4.8、5.0 推理能力明顯退化，即使 Max effort 仍嚴重下滑，43 則留言、35 個 👍，官方尚無回應；完整記錄見 [[entities/opus-5]]「歷史記錄」（GitHub Issue #68780，2026-11-24）。

**定位**：2026-07-25 [[entities/opus-5|Opus 5]] 發布並取代 Opus 4.8 成為次旗艦（詳見 [[entities/opus-5#你現在拿到的是什麼]]），其後 2026-09-23 [[entities/opus-5-5|Opus 5.5]] 再成為現行 Opus。近兩週的「Opus 5」傳聞（HackerNoon 07-24、TestingCatalog 07-23 等，見下方「下一代模型觀察」歷史記錄）就此獲得官方證實。Opus 4.8 本身能力與規格未變，仍是 Fable 5 護欄觸發時的 fallback 模型，但已不再是次高階公開模型的首選。官方模型總覽頁已將它標為 Legacy、載明退役不早於 **2027-05-28**，建議遷移至 [[entities/opus-5|Opus 5]]（2026-09-07 查證）

Claude Opus 4.8 於 2026-05-28 正式發布，同步推出 Dynamic Workflows（Research Preview）與 Fast Mode 降價，是 2026 年以來 Anthropic 發布規模最大的旗艦更新。**2026-06-09 Claude Fable 5 發布後，Opus 4.8 不再是最高階公開模型**，現作為 Fable 5 安全分類器觸發時的 fallback 模型（< 5% session 觸發）——出口管制期間（2026-06-13 停用至 06-30 解除、07-01 全球恢復）Opus 4.8 曾是 Fable 5 全面下線時的唯一替代選項，管制已於 2026-07-01 解除，現行 fallback 角色改由 Fable 5「Defense in Depth」分類器觸發（詳見 [[entities/fable-5]]）。核心指標：SWE-bench Pro 69.2%（1M context window）；Fast Mode 速度為標準的 2.5 倍、費率降至前代的 1/3。

---

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥 |
| 試用價值 | ⚡ 有條件推薦（2026-09-07 判定）|
| 最適合 | 大型 agentic 任務、multi-step 工作流、需要 1M context 的長文件處理 |
| 不適合 | 追求穩定性的生產環境（初期社群反映有行為退步）|

> 詳細最新熱度見 [[feature-radar]]

---

## 核心指標

| 項目 | 數值 |
|------|------|
| SWE-bench Pro | 69.2% |
| Context Window | 1M tokens |
| 定價 | $5 / $25（與 Opus 5 同價）|
| Fast Mode 速度 | 2.5× 標準速度 |
| Fast Mode 費用 | 前代的 1/3 |
| Dynamic Workflows 子代理上限 | 1,000 個平行子代理 |

---

## 新功能

### Dynamic Workflows（Research Preview）

允許 Claude Code CLI、Desktop 及 VS Code 擴充在單一 session 內動態撰寫 orchestration scripts，最多啟動 **1,000 個平行子代理**，處理超大規模工作：

- 跨 service 的 bug hunt
- 觸及數百個檔案的大型 migration
- 多角度壓力測試

**目前限制：** Research Preview，限 Max 方案用戶。見 [[feature-radar]]。

```bash
# Dynamic Workflows 在 Claude Code CLI 中自動啟用（Max 方案）
claude code "Migrate all legacy API endpoints in this monorepo"
```

### Fast Mode

Opus 4.8 的 Fast Mode（2.5× 速度）費用降至前代的 **1/3**，顯著降低高速推論的成本門檻。

**已於 2026-11-30 移除**：官方 2026-10-30 宣告淘汰、11-30 移除（[[entities/pricing]]），Copilot 同日下架（[GitHub Changelog](https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026)）；仍要 fast mode 者改用 [[entities/opus-5-5|Opus 5.5]]。

### 使用者可控任務努力程度

claude.ai 用戶現可調節 Claude 在任務上投入的努力程度，不再完全由模型自行決定。

---

## 社群評價

### 正面
- HN score 1662（發布後 24 小時最高討論量）
- Dynamic Workflows 被視為 Claude Code 工作流的重大突破
- Fast Mode 降價受到廣泛歡迎

### 負面（待觀察）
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

---

## 與前代比較

| 指標 | Opus 4.7 | Opus 4.8 |
|------|---------|---------|
| SWE-bench Pro | — | 69.2% |
| Context Window | 200K | 1M tokens |
| Dynamic Workflows | ❌ | ✅ Research Preview |
| Fast Mode 費用 | 基準 | 1/3 |
| 定價 | 基準 | 同價 |

---

## 相關議題
- [[entities/opus-5]]（2026-07-25 發布，取代 Opus 4.8 成為次旗艦，官方稱相同成本下效能大幅提升）
- [[entities/opus-5-5]]（2026-09-22 發布，現行 Opus）
- [[entities/fable-5]]（現任最高階公開模型；Opus 4.8 為其護欄觸發時的 fallback）
- [[entities/sonnet-5]]（2026-07-01 發布，效能接近 Opus 4.8 但成本低約 60%）
- [[topics/code-quality-decline]]（升版前效能下降事件）
- [[entities/opus-4-7]]（前代模型）
- [[topics/anthropic-business]]（同步融資公告背景）
- [[entities/claude-code]]（Dynamic Workflows 整合）
- [[feature-radar]]（功能熱度追蹤）

## 參考來源
- [GitHub Changelog：Claude Opus 4.8 (fast) deprecated on November 30, 2026](https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026)（2026-11-30）
- [[news/2026-11-30]]
- [GitHub Issue #68780：Opus 4.8/5.0 reasoning degradation, speed and performance regression](https://github.com/anthropics/claude-code/issues/68780)（2026-11-24）
- [[news/2026-11-24]]
- [[news/2026-05-29]]
- [Claude Opus 4.8 官方公告](https://www.anthropic.com/news/claude-opus-4-8)
- [Dynamic Workflows in Claude Code](https://claude.com/blog/introducing-dynamic-workflows-in-claude-code)
- Opus 5 傳聞階段（2026-07，已由 07-25 官方發布解答）：[dev.to 四訊號分析 07-13](https://dev.to/tokenmixai/i-traced-4-claude-opus-5-signals-the-release-date-still-isnt-real-yet-2f2j)、[Proactive 交易者押注 07-20](https://news.google.com/rss/articles/CBMi0gFBVV95cUxQUmt3Y0UyM1FRN3RYVkFvV1VrNXlpRW9BR0t4bkh3bGZ4VTdRVTF4M3RvdkQ2LTduSjlDRW5mSV9ZVHM5SW1qNkFDZkpLYUJjMmp1R0tWNUhzLWtHd3h6cW9TcWpmNjh2ZHVNcWJuRHZhNXU5c0cwd0hkMWpyRVZNRW5CQ2o3Z2dmNVhRUFlyLWVtRENnU3dEUmtCeUl6em5OdWVHdlZXSUpERjV0b3llZVRaVTVubUxXdlJwR3hBWUE4bGZaN2NnY3d3eXdjaUoyT0E?oc=5)、[TestingCatalog 07-23](https://news.google.com/rss/articles/CBMikAFBVV95cUxQRWYtODJYNVFKWk5UUXlaN0UtdTl6c2tRMlBrR0IwQ0Y1Y1htUWowSWJ6N0o0d2k4aEdqdzRQM1dzZXZwT3FhNjQ5bDhxNHV4LVVpZVJyLWd0TjFtZFpkS3RCbzlHMVdjOUc4LTQzSkFSZENpd25JQTBfWmZBMk0yZFkwaW1HNEpHT3RaLTV0RDg?oc=5)、[HackerNoon 截圖測試 07-24](https://news.google.com/rss/articles/CBMioAFBVV95cUxQRF9EUHUybk1zS3N5T0lNdUYyVHJ1ZVl3bktrUjZZSWVQUUU3c0t0Tzh1UFdXYTdITHpRYUJJVmJ2SVhrNko1eHdUdDNHNzRtRk1xdUd0Qk81ZkRiQUNpeVVVUHhnTDZXelFhcnNOYzhsVUxGWFUwYjZJUnk3cXRpUEExalhmVi01X0w4LTVTRmZHUmMtRkJzc0ZOelJnVkVk?oc=5)

## 歷史記錄

**2026-11**

| 日期 | 事件 |
|------|------|
| 2026-11-30 | Opus 4.8 fast mode 移除：GitHub Copilot 全體驗下架（[GitHub Changelog](https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026)）；官方 API 移除日同為 11-30 |
| 2026-11-24 | GitHub Issue #68780（URGENT）：Opus 4.8、5.0 推理能力退化回報，43 則留言、35 個 👍，官方無回應；完整記錄見 [[entities/opus-5]] |

**2026-08**

| 日期 | 事件 |
|------|------|
| 2026-08-27 | GitHub Issue #77136：跨模型代際重複修辭套路問題；完整記錄見 [[entities/opus-5]] |

**2026-07**

| 日期 | 事件 |
|------|------|
| 2026-07-25 | **✅ 官方證實：Claude Opus 5 正式發布**，取代 Opus 4.8 成為次旗艦、Claude Max 新預設模型、Claude Pro 最強模型；終結近兩週傳聞（詳見 [[entities/opus-5]]） |
| 2026-07-24 | **Opus 5 傳聞通過截圖測試，未通過 API 合約測試**：指出流傳截圖看似可信，但缺乏可程式化驗證的 API 層級證據——已由隔日官方發布證實 |
| 2026-07-23 | **Anthropic 正為潛在 Opus 5 推出做準備**：未提供具體時間或型號細節——已由 07-25 官方發布證實 |
| 2026-07-21 | 舊「Qwen distillation」爭議經媒體重提，冠以「蒸餾雙標」框架，詳見下方懸置細節 ⟨Q-01⟩ |
| 2026-07-20 | 市場傳聞 Anthropic 數日內將推出新 Claude Opus 型號——已由 07-25 官方發布證實 |
| 2026-07-13 | dev.to 比對型錄、定價文件與發布節奏：Opus 5 存在可信，但流傳的確切日期與跑分均無佐證——已由 07-25 官方發布解答 |
| 2026-07-09 | 錯誤率一度升高（同日解決）：03:50 UTC 確認已解決；同期 Reddit 反映近期體驗轉佳（弱訊號） |
### 2026-06（總結；原始條目已移出）

- **第三方評測（06-24）**：RuntimeWire 測得 Gemini 3.5 Flash 35.4 分小勝 Opus 4.8 34.8 分，失分主因為指令遵循失誤（JSON-only 任務誤出 Markdown code fence），非能力差距，HN score 3 參考價值有限。
- **跨平台高錯誤率（06-24）**：API、Claude Code、Console 三平台同時出現高錯誤率，範圍較 06-22 更廣，Anthropic 調查中。
- **529 Overloaded 大規模事件（06-21～22）**：官方確認 Opus 4.8 及 4.7/4.6/Sonnet 4.6 出現 elevated error rates，全球約 90 分鐘中斷，Max Plan 用戶錯誤持續激增。
- Quake 瀏覽器版程序生成關卡：GitHub Copilot + Opus 4.8 編譯 WebAssembly 版本（06-22，[leereilly.net](https://leereilly.net/quakelike/)）。
- 原始條目見 [[entities/opus-4-8-archive#2026-06]]

### 2026-05（總結；原始條目已移出）

- **2026-05-28 正式發布**：同步推出 Dynamic Workflows（Research Preview）與 Fast Mode 降價，HN score 1662，是 2026 年以來 Anthropic 發布規模最大的旗艦更新（詳見上方「現況」）。
- v2.1.156 修復 thinking blocks 400 錯誤（05-29）；社群同時反映行為退步（德語文法異常、"pecl scripts" 怪異行為）與大型任務好評並陳。
- **UltraCode 嚴重 bug（05-30）**：1.7M tokens 消耗後零輸出、無退款機制；同日 Qwen distillation 爭議首度浮現，主流判斷為 proxy 詐騙服務假冒 Claude，而非真實蒸餾；v2.1.158 同步擴展至 Bedrock/Vertex/Foundry。
- **Thinking 模式 context drain 量化（05-31）**：每輪最高寫入 900,000 cache tokens，Opus 4.7 僅 14,000–34,000（40–60 倍差距）；ultracode 模式實測單一請求生成約 70 個 agent。
- 原始條目見 [[entities/opus-4-8-archive#2026-05]]

**懸置細節**
- ⟨Q-01⟩ **2026-08-10 官方／第三方媒體查證**：查得 TipRanks 全文（非僅標題），確認非單純舊事重炒。核心事實：Anthropic 於 2026-06-10 致函美國參議院銀行委員會，指控與 Alibaba Qwen Lab 有關的操作者對 Claude 發動迄今最大規模蒸餾攻擊（約 25,000 個詐騙帳號、28.8M 次交流，2026-04-22 至 06-05 間）
  - 隨後開發者發現 Claude Opus 4.8 在部分語言測試中會自稱是 Qwen，媒體以此建構「Anthropic 對外指控蒸餾、自身卻疑似蒸餾對手」的雙標敘事
  - 多方技術分析（含 [blog.kilo.ai](https://blog.kilo.ai/p/did-claude-opus-48-distill-alibabas)）認為較可能的解釋並非真實蒸餾，而是訓練資料汙染／提示脆弱性／proxy 路由造成的中文語系身份錯亂 bug——與 [[entities/opus-4-8-archive#2026-05|2026-05-30 條目]]「proxy 詐騙服務假冒 Claude」判斷方向一致，屬同一根因的延伸報導而非獨立新事件（[TipRanks](https://www.tipranks.com/news/anthropic-faces-distillation-hypocrisy-backlash-as-claude-claims-to-be-alibabas-qwen-ai)，2026-07-21）
