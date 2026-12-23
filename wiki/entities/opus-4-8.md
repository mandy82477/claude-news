---
page: "entities/opus-4-8"
kind: "entity"
type: "model"
status: "active（Legacy）"
domain: "🤖 模型"
last_updated: "2026-12-23"
last_news_update: "2026-11-30"
status_main: "active"
days_since_news: 23
parent: null
children: "['entities/opus-4-8-archive']"
page_role: "hub"
days_since_news_subtree: 23
inbound_links: 10
attribution_count: 8
attribution_last: "2026-11-30"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "休眠"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Opus 4.8

**類型：** model
**狀態：** active（Legacy）
**領域：** 🤖 模型
**首次出現：** 2026-05-28
**最後更新：** 2026-12-23
**最後新聞更新：** 2026-11-30

> **Fast mode 移除**（2026-11-30）
> GitHub Copilot 11-30 起在所有體驗下架 Opus 4.8（fast）；官方 API 的 4.8 fast mode 同日移除，之後請求回錯誤、不退回標準 4.8。

---

## 現況

Opus 4.8 已是舊代：官方列為 Legacy、建議遷移，新專案請看 [[entities/opus-5-6|Opus 5.6]]。

| 你會問 | 答案 |
|---|---|
| 還能不能用 | 標準版可以，退役不早於 2027-05-28（官方棄用頁，2026-12-23 複查）。**fast mode 已於 2026-11-30 移除**，之後的請求回錯誤、不會退回標準版 |
| 該換到哪 | 現行世代 [[entities/opus-5-6\|Opus 5.6]]；中間各代見 [[entities/opus-5-6#這一族的前幾代]] |
| 換過去額度會怎樣 | 牌價由 $5／$25 降為 $4／$20；tokenizer 相同，同一段文字的 token 數不變。訂閱裡 Opus 5.6 是預設，不加價 |
| 換過去行為會怎樣 | 每一代各有會出錯的變更，逐代見 [[entities/opus-5-5#你現在拿到的是什麼]] 與 [[entities/opus-5-6#你現在拿到的是什麼]] |
| 沒選它也會遇到它 | 用 Fable 或 Opus 5 以後各代時，攻擊性資安類請求被標記會改由它作答。見 [[topics/model-comparison#現在到底是哪個模型在跑]] |
| 模型 ID 與牌價 | `claude-opus-4-8`；輸入 $5／輸出 $25（每百萬 token） |

- **fast mode 移除（2026-11-30）**：GitHub Copilot 在所有體驗（Chat、行內編輯、ask 與 agent 模式、程式碼補全）下架 Opus 4.8（fast）（[GitHub Changelog](https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026)）；官方 API 側的移除日同為 11-30，見 [[entities/pricing]]。
- **推理退化回報（2026-11-24）**：GitHub Issue #68780 稱 Opus 4.8、5.0 即使 Max effort 推理仍明顯退化，43 則留言、35 個 👍，官方尚無回應；完整記錄見 [[entities/opus-5]]「歷史記錄」。

Opus 4.8 於 2026-05-28 發布，2026-07-25 由 Opus 5 取代。它當現行模型時的核心指標、Dynamic Workflows 與 Fast Mode 說明、社群評價與前代比較，已原樣搬到 [[entities/opus-4-8-archive]]「改列 Legacy 前的頁面內容」；逐日事件仍在下方「歷史記錄」。

---

## 相關議題
- [[entities/opus-5]]（2026-07-25 發布，取代 Opus 4.8 成為次旗艦，官方稱相同成本下效能大幅提升）
- [[entities/opus-5-5]]（2026-09-22 發布）、[[entities/opus-5-6]]（2026-12-21 發布，現行 Opus）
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
