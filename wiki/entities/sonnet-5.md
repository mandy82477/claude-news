---
page: "entities/sonnet-5"
kind: "entity"
type: "model"
status: "active（Legacy）"
domain: "🤖 模型"
last_updated: "2026-12-26"
last_news_update: "2026-09-28"
status_main: "active"
days_since_news: 89
parent: null
children: "['entities/sonnet-5-archive']"
page_role: "hub"
days_since_news_subtree: 89
inbound_links: 11
attribution_count: 3
attribution_last: "2026-07-31"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "休眠"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Sonnet 5

**類型：** model
**狀態：** active（Legacy）
**領域：** 🤖 模型
**首次出現：** 2026-07-01
**最後更新：** 2026-12-26
**最後新聞更新：** 2026-09-28

> **已是舊代**（2026-12-23）
> Sonnet 5 官方列為 Legacy，現行 Sonnet 是 [[entities/sonnet-5-6|Sonnet 5.6]]；新專案不選，還在用的人看下方「現況」。

---

## 現況

Sonnet 5 已是舊代：官方列為 Legacy，新專案請看 [[entities/sonnet-5-6|Sonnet 5.6]]。

| 你會問 | 答案 |
|---|---|
| 還能不能用 | 可以。官方模型頁標為 Active (legacy)，退役不早於 2027-06-30（官方棄用頁，2026-12-23 複查） |
| 該換到哪 | 現行世代 [[entities/sonnet-5-6\|Sonnet 5.6]]；中間一代是 [[entities/sonnet-5-5\|Sonnet 5.5]]，三代牌價相同 |
| 換過去額度會怎樣 | 牌價相同，訂閱裡一樣吃共用的週上限；5.6 的 thinking 關不掉、以輸出 token 計費，用量可能上升 |
| 換過去行為會怎樣 | 到 5.5 見 [[entities/sonnet-5-5#你現在拿到的是什麼]]；到 5.6 是 thinking 關不掉，見 [[entities/sonnet-5-6#你現在拿到的是什麼]] |
| 沒選它也會遇到它 | 用 Sonnet 5.6 或 5.5 時，資安與 LLM 研發類請求被標記會改由它作答。見 [[topics/model-comparison#現在到底是哪個模型在跑]] |
| 模型 ID 與牌價 | `claude-sonnet-5`；輸入 $2／輸出 $10（每百萬 token），快取讀取 $0.20 |

- **規格**：可靠知識截止與訓練資料截止皆為 Jan 2026，預設 effort `high`，原生 1M context（官方 [Sonnet 5 模型頁](https://platform.claude.com/docs/en/models/sonnet-5/overview)，2026-10-10 查證）。
- **牌價沿革**：$2／$10 發布時是入門促銷價，2026-08-10 官方改為永久標準價，原訂調至 $3／$15 的計畫取消（官方模型總覽頁，2026-08-26 查證）。
- **還沒結案的事**：生成程式碼時預設加大量註解、明示停止仍持續（GitHub Issue #65961），見下方「爭議」。

Sonnet 5 於 2026-07-01 發布（官方發布日 2026-06-30），Claude Code v2.1.197 起曾是預設模型。它當現行模型時的 Terminal-Bench 成績、使用指南與核心能力，已原樣搬到 [[entities/sonnet-5-archive]]「改列 Legacy 前的頁面內容」；逐日事件仍在下方「歷史記錄」。

---

## 爭議

- ⚠️ **預設冗語註解、忽略停止指示**：GitHub Issue #65961 回報 Claude 生成程式碼預設加大量註解，即使明示停止仍持續產生；累積 248 反應、39 留言，尚無官方回應（[GitHub Issue #65961](https://github.com/anthropics/claude-code/issues/65961)，2026-09-27）。同屬既有「Claudism」冗語傾向，見 [[topics/community-tech-patterns]]
- **官方 BrowseComp 對比圖表換版（爭議已落地，2026-08-26 查證）**：Anthropic 於 **2026-06-30 以 changelog 更正**替換了 Sonnet 5 的 BrowseComp 成本效能圖——原圖未套用其標準 agentic-search 方法論，新圖改用 Sonnet 5 system card 設定（10M token 預算、compaction、programmatic tool calling），成本軸上限也從約 $10 拉到 $50。官方定調為**方法論更正**，非挑選有利數據；批評方（[vincentschmalbach.com](https://www.vincentschmalbach.com/anthropic-changed-sonnet-5-chart-after-it-made-sonnet-look-bad/)，HN score 3）認為敘事從「Sonnet 落後 Opus」變成「花得夠多就有用」。**該文未提供修改前後圖表的存檔對照**，換版事實與官方理由則有 changelog 可稽；讀者可自行判斷方法論更正是否合理，本頁不代為裁定
- ⚠️ **個性/語氣不如 Sonnet 4.6（主觀回饋）**：Reddit 多位使用者反映 Sonnet 5 智力提升但互動個性流失——Sonnet 4.6 原本較有個性、懂得對話節奏、簡短回應精準，Sonnet 5 感覺更像通用「help」助手而非有特色的對話夥伴（[Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1ulf5xc/something_important_was_lost_between_sonnet_46/)）；屬主觀體驗回饋，非量化評測，與 Fable 5「失去靈魂」討論（見 [[entities/fable-5]] 爭議區）呈現類似的世代模型「個性 vs 能力」取捨模式（推論）
- ⚠️ **回應內容重複（弱訊號，2026-07-09）**：Reddit r/ClaudeCode 使用者詢問是否也遇到 Sonnet 5 回應內容重複的情形；貼文無 score（Reddit RSS 恆 0，非跨平台佐證），暫僅列為待觀察訊號，不構成已驗證問題。同方向的世代級品質觀感（含 Sonnet 5 在內的第 5 代）整理在 [[topics/code-quality-decline]]

## 相關議題

- [[entities/sonnet-5-6]] — 現行 Sonnet（2026-12-21 發布）
- [[entities/sonnet-5-5]] — 2026-09-28 發布，取代本頁成為 Anthropic API 預設 Sonnet 的那一代
- [[entities/fable-5]] — 現任最高階公開模型；Sonnet 5 為次階平衡選項
- [[entities/opus-4-8]] — Opus 4.8 能力對比（Sonnet 5 效能接近 Opus 4.8，Opus 4.8 已於 2026-07-25 被 [[entities/opus-5|Opus 5]] 取代次旗艦地位）
- [[entities/opus-5-5]] — 前一代 Opus（2026-09-22 起取代 [[entities/opus-5|Opus 5]]），與 Sonnet 5 分屬不同定位（旗艦級 vs 主力平衡選項）
- [[entities/pricing]] — 完整定價與促銷方案細節
- [[entities/claude-code]] — Claude Code v2.1.197 更新

## 參考來源

- [Anthropic Blog：Introducing Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5)（2026-07-01）
- [[news/2026-07-01]]

## 歷史記錄

### 2026-09-28
**Sonnet 5.5 發布，取代本代成為 Anthropic API 預設 Sonnet**：Anthropic 發布 [[entities/sonnet-5-5|Claude Sonnet 5.5]]，Claude Code v2.1.284 將其設為 API 預設 Sonnet 模型；Terminal-Bench 4.0 由本代 10.3% 升至 70.6%，牌價維持 $2/$10（[官方發布文](https://www.anthropic.com/claude-sonnet-5-5)；[GitHub v2.1.284](https://github.com/anthropics/claude-code/releases/tag/v2.1.284)，2026-09-28）。是否同步為 Claude Code CLI 本身的預設、本頁是否比照 Opus 5.5 模式改列 Legacy，官方原文均未載明。

### 2026-09-27
**GitHub Issue #65961：預設冗語註解、忽略停止指示**：使用者回報 Claude 生成程式碼時預設加上大量註解，即使於 prompt 中明確指示停止仍持續產生，累積 248 個反應、39 則留言，尚無官方回應（[GitHub Issue #65961](https://github.com/anthropics/claude-code/issues/65961)，2026-09-27）。與社群既有「Claudism」冗語傾向同屬一類，見 [[topics/community-tech-patterns]]「CCN」清理工具章節；本則聚焦「指示不受控」本身，非事後清理方案。

### 2026-09-03
**錯誤率一度升高（同日解決，約 19 分鐘）**：Anthropic Status 通報 Claude Sonnet 5 錯誤率升高，官方時序為 12:37 UTC 調查中 → 12:47 UTC 監控修復結果 → 12:56 UTC 已解決，無需採取行動（[Anthropic Status](https://status.claude.com/incidents/288w7p4hk1l1)，2026-09-03）。同日另有一起**獨立**事件影響 Fable/Mythos 5.1、Fable/Mythos 5、Opus 5、Opus 4.8、Opus 4.6，13:41 UTC 已鎖定原因，同日 16:16 UTC 標記已解決（2026-09-07 查證），本頁模型不在受影響清單內，完整記錄見 [[entities/fable-5]]（[Anthropic Status](https://status.claude.com/incidents/461yvfrzpwtt)，2026-09-03）。屬穩定性事件，非能力或定價變化。

### 2026-07（總結；原始條目已移出）

- **07-01 發布**：最 agentic 的 Sonnet，效能接近 Opus 4.8；促銷價 $2/$10（08-10 永久化）；Claude Code v2.1.197 設為預設；Terminal-Bench 2.1 85.2%（09-13 查得，見 [[entities/sonnet-5-archive]]「改列 Legacy 前的頁面內容」）。
- **07-02 發布次日爭議**：官方 BrowseComp 圖表換版（HN 3 分）與個性流失回饋，結論見上方「爭議」。
- **穩定性事件三起，皆非能力或定價變化**：07-07 錯誤率升高（07:37 UTC 解決）；07-08 再度升高（06:40 UTC 解決）；07-31 效能降級（06:18–07:04 UTC，約 46 分鐘）。
- **07-09 媒體報導查證**：Mashable「正式發布」為遲到報導、非第二次發布；「API 成本減半」屬實（對 Sonnet 4.6 的 $3/$15）；tech-insider.org 的「57 分」查無官方、不採信（🔎 標記複 2027-01-23，見 [[entities/sonnet-5-archive#2026-07]]）；Reddit「回應重複」為弱訊號。
- **07-14 MarkTechPost 三模型比較**（Sonnet 5／Sonnet 4.6／Opus 4.8）：僅標題，無量化數字；選型見 [[topics/model-comparison]]。
- **07-25 dev.to 促銷「real but temporary」**：無新定價數字；同日 Opus 5 發布，不影響本代預設定位。
- 原始條目見 [[entities/sonnet-5-archive#2026-07]]

