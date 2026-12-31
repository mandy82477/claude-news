---
page: "entities/opus-5-5-archive"
kind: "entity"
type: "model"
status: "resolved（封存頁）"
domain: "🤖 模型"
last_updated: "2026-12-27"
last_news_update: "2026-11-13"
status_main: "resolved"
days_since_news: 48
parent: "entities/opus-5-5"
children: "[]"
page_role: "archive"
days_since_news_subtree: 48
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
# Claude Opus 5.5 — 改列 Legacy 前內容封存

**類型：** model
**狀態：** resolved（封存頁）
**領域：** 🤖 模型
**上層：** [[entities/opus-5-5]]
**首次出現：** 2026-09-23
**最後更新：** 2026-12-27
**最後新聞更新：** 2026-11-13

> 本頁是 [[entities/opus-5-5]] 的封存；還能不能用、該換到哪、價格與停用日看主頁。

---

## 改列 Legacy 前的頁面內容

> 下面是 [[entities/opus-5-5]] 縮成短頁（2026-12-27）前的原文；裡面的「現行」「目前」指的是當時。

### 這些數字是誰量的

> 資料截至 2026-09-25。**更正（2026-09-25，使用者提問查證）**：本節 09-23 版寫「官方未見具名基準與分數」是錯的——官方發布文有整張基準表，同時列 Fable 5.1、Opus 5、GPT-6 Astra、GPT-5.6 Sol 對照；當日僅讀到媒體轉述，未核對官方原文。

| 基準 | Opus 5.5 | Fable 5.1 | Opus 5 |
|---|---|---|---|
| Terminal-Bench 4.0 | 66.4% | 55.8% | 52.3% |
| FrontierCode v1.1（Main） | 54.4% | 50.3% | 48.0% |
| CursorBench 4.0 | 57.8% | 51.8% | 46.6% |
| GDPval-AA v2.1（Elo） | 1846 | 1735 | 1708 |
| AutomationBench | 40.0% | 31.4% | 26.9% |
| Humanity's Last Exam（tools） | 67.7% | 65.6% | 63.6% |
| Terminal-Bench-Science 0.1 | 58.7% | 52.6% | 29.0% |
| OSWorld 2.0（partial） | 81.8% | 80.7% | 74.0% |
| Chartography（tools） | 89.0% | 88.4% | 83.4% |

- **官方自己的但書**：「leads in agentic coding, computer use, and knowledge work」，但明寫實際使用上與 Fable 5.1 的差距比分數看起來小；另稱輸出比 Opus 5 快 30% 以上（[官方發布文](https://www.anthropic.com/claude-opus-5-5)，2026-09-25 查證）。
- **VentureBeat 稱「勝過 Fable 5.1、API 價格便宜 60%」**：「勝過」對得上官方表；「60%」是對 Fable 5.1 牌價（$10/$50）的比較，與官方「典型工作負載比 Opus 5 少花 40%」不是同一對照，並陳不選邊。
- **快取讀取 $0.20 是降 60%**（Opus 5 為 $0.50），與牌價降 20% 分開看。
- **HN 討論**（1,674 分，7 個來源同日交叉報導，2026-09-22）：屬互動量訊號，非能力數字。
- **社群反應正向但屬弱訊號**：[週熱門貼文](https://www.reddit.com/r/ClaudeAI/comments/1wqcara/aight_i_get_it_opus_55_is_actually_peak/)稱程式碼品質與可控性優於前代；另兩則（[複現實測](https://www.reddit.com/r/ClaudeAI/comments/1wovwao/jaw_literally_dropped_i_ran_the_prompt_from_the/)、[原展示貼文](https://www.reddit.com/r/ClaudeAI/comments/1wogab3/made_entirely_with_opus_55_321_of_openrouter_api/)）以約 $3–4 API 花費重現 Opus 5.5 專案。三則皆單則貼文、0 留言、無測試方法或量化指標，不構成獨立複測。
- **與上則相反：「降智」觀感回報，同屬弱訊號**：[週熱門貼文](https://www.reddit.com/r/ClaudeAI/comments/1wuw9bc/opus_55_nerfing_how_to_measure_how_to_spot_how_to/)稱 Opus 5.5 上線前 5–6 天在其複雜工作（自製 C++ 3D 引擎、軟體物理求解器、Blender MCP）表現穩定，近日起在原本能處理的任務上失手；未附測試方法或量化指標、0 留言，屬主觀觀感，不構成已驗證的能力下降；同類主張累計見 [[topics/code-quality-decline]]。
- **livenerf 追蹤第 29 天，仍稱「看不出被降規」**：[Day 29 貼文](https://www.reddit.com/r/ClaudeAI/comments/1xcraz9/did_they_nerf_opus_55_doesnt_look_like_it/)延續 10-03 建立的第 0 天基準線（[dev.to](https://dev.to/axrisi/is-claude-opus-55-nerfed-a-30-day-benchmark-started-the-clock-151d)，2026-09-30）與 10-14 [Day 20 更新](https://www.reddit.com/r/ClaudeAI/comments/1x606aj/are_they_nerfing_opus_55_livenerf_day_20_update/)，三則均未附具體數字或測試方法；30 天結論預計近日（約 10-24）公布，不能拿來支持或反駁上則觀感回報。
- **500 個自製時鐘創意展示**：Hacker News 讀者分享作者連續多個 Claude 對話工作階段，以 Opus 5.5 生成 500 個各具巧思的自製時鐘網頁（單一 6.3 MB HTML 檔案），作者稱為個人版「鵜鶘騎自行車」創意測試基準；屬單一創意展示，非量化基準或複測（[Show HN](https://tkgally.github.io/500-clocks/)，54 分、2 個來源，2026-10-18）。
- **跨版本重複修辭套路回報範圍擴至 Opus 5.5**（GitHub #77136，11-02 查證，累計 140 留言、578 反應）：原涵蓋 4.7、4.8、5.0 與 Fable，今日起 Opus 5.5 亦列入；issue 10-03 關閉、11-02 由發文者重開（11-08 查證），完整數字與沿革見 [[entities/opus-5]]「這些數字是誰量的」。
- **跨家分數不進本頁**：GPT-6 Astra／GPT-5.6 Sol 欄位不抄進來；跨家「誰強」見 [[topics/model-task-leaderboard]] 與 [[topics/competitor-landscape]]。
- **VentureBeat：em-dash 用量降 99%，但仍測得 2,548 處「AI 寫作特徵」**：報導稱 Opus 5.5 回覆中 em-dash（—）出現頻率較前代大幅降低、讀來更像真人，但同一批測試仍抓到 2,548 處其他「AI 寫作痕跡」；原文僅標題可讀，測試方法、樣本數與痕跡定義均未見完整記載，不採信推算（[VentureBeat](https://news.google.com/rss/articles/CBMi0wFBVV95cUxPNGpWZl9FaU93X1NjTFdHWHhmdmZlX3pLd3FDT2NxX0FZY2JKM1NZb1dZSUM5d1NsRUhUSjdOb3BFWGxNZmlBV2VpbTRXOHF3TWVMLWc0WmVxZnVKZkFDdGtzaDdnN0xGeGZGcl9yYTRoLXRtaUhBU1FranZGVUVVVS1jLWVrdVJ6NGhCMy1CRC1ndUlOenFwUFc0QjExdzVTOFBkT1FueFUyNlMwNVhWYTJ5eE51ZE5YNEZyM0JnVERqazNpbTFsMnhwd2VvU2RLV3FV?oc=5)，2026-09-30）

**所以呢**：官方有具名基準表且全項領先前代；要看的是社群獨立複測，目前還沒有。


### LiveNerf／降智觀感

社群對「Opus 5.5 是否被悄悄降規」的說法兩邊都有，全是主觀貼文、互動近 0；**到 2026-10-24 為止沒有前後對照數據，30 天期滿也沒有公布結論。**

- **LiveNerf 是什麼**：社群的即時基準測試，目標是追蹤 Opus 5.5 表現是否隨時間變化；dev.to 2026-09-30 貼文稱已建立第 0 天基準線、連測 30 天（[dev.to](https://dev.to/axrisi/is-claude-opus-55-nerfed-a-30-day-benchmark-started-the-clock-151d)，3 讚）。起算日由 10-22 的「第 29 天」反推約為 09-23 至 09-24（推論）。
- **看不出降規**：r/ClaudeAI 週熱門貼文 10-22「第 29 天」更新稱 Doesn't look like it；0 留言，未附數字或題組（[Reddit](https://www.reddit.com/r/ClaudeAI/comments/1xcraz9/did_they_nerf_opus_55_doesnt_look_like_it/)）。
- **推理品質驟降**：r/ClaudeCode 10-18 貼文問是否有人遇到 Opus 5.5 推理品質突然下滑，作者自承 LLM 有變異；0 留言，僅見標題與開頭兩句（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1x93vw9/anyone_else_experiencing_a_sudden_drop_in_opus/)）。
- **期滿結論**：原預計 10-24 前後公布；截至 10-24 日報與原料包沒有結論貼文，題組與評分方法也從未公開，兩邊都無法驗證。
- **風格變了，像另一款模型**（11-02）：r/ClaudeCode 單一貼文稱 Opus 5.5 說話像 ChatGPT 4o；0 留言、sort=new 分數不可信，方向與同日 GitHub #77136 跨版本修辭套路回報接近，但各自單一訊號，不構成同一驗證（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1xm7ksq/is_opus_55_suddenly_dumb_again/)）。
- **相反的正向回饋**（10-28）：r/ClaudeCode 週熱門貼文稱 Opus 在兩個複雜專案的設計、規劃、實作到部署都近乎完美；無具體案例或分數（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1xi0b7c/has_anyone_else_noticed_that_opus_has_become/)，週熱門）。
- **尖峰時段降級說**（11-13）：r/ClaudeCode 單一貼文稱寧要不會變的弱模型，也不要尖峰時段被降級的強模型；0 留言，未附量測（[Reddit](https://www.reddit.com/r/ClaudeCode/comments/1xve1u7/id_rather_have_a_weaker_model_that_never_changes/)）。同週 Fable 5.2 的同類回報見 [[topics/code-quality-decline#Fable 5.2 額度與 context 體感（2026-11-09 起）]]。

兩則方向相反的貼文不能互相抵銷，也不構成能力變化的證據。同類主張的累計與自行量測方法見 [[topics/code-quality-decline]]。

- **HN 彙整貼文「A flood of reports」**（11-08）：列出四則 Reddit 貼文稱近兩週「降規」回報增多，HN 23 分、2 個來源；彙整者未附測試方法或官方說明，不構成獨立複測，連結見下方「參考來源」（[Hacker News](https://news.ycombinator.com/item?id=50419019)，2026-11-08）。

### 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥🔥（HN 1,674 分，發布日；2026-12-05 降溫，近 4 週日報零提及）|
| 試用價值 | 已是前代：新專案選 [[entities/opus-5-6\|Opus 5.6]]，還沒跑完 5.6 回歸的既有流程可續用 |
| 最適合 | 官方定位同 Opus 5（數小時無人盯著的編碼任務、跨數十檔 refactor）|
| 不適合 | 見 [[topics/model-comparison#快速選型表]] 下的選型細節 |

> 本表跟著 [[feature-radar]] 全覽表走；最新熱度以 [[feature-radar]] 為準。


### 核心功能

- **1M context、128K 最大輸出**（官方 models overview，2026-09-23 查證）
- **SDK 支援**：`anthropic-sdk-python` v1.8.0 新增 `claude-opus-5-5` 支援（2026-09-22 上架）
- **Claude Code 整合**：v2.1.280 新增 Opus 5.5 並設為預設 Opus；同批版本亦為全螢幕模式更多清單加入滑鼠支援（與模型本身無關，見 [[entities/claude-code]]）
