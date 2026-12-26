---
page: "entities/opus-4-7"
kind: "entity"
type: "model"
status: "active（Legacy）"
domain: "🤖 模型"
last_updated: "2026-12-26"
last_news_update: "2026-08-27"
status_main: "active"
days_since_news: 121
parent: null
children: "['entities/opus-4-7-archive']"
page_role: "hub"
days_since_news_subtree: 121
inbound_links: 11
attribution_count: 5
attribution_last: "2026-08-27"
top_source: "google-news"
pending_count: 1
pending_overdue: 0
pending_next_review: "2027-03-25"
pending_signalled: 0
staleness_exempt: null
signal: "休眠"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Opus 4.7

**類型：** model
**狀態：** active（Legacy）
**領域：** 🤖 模型
**首次出現：** 2026-04-24
**最後更新：** 2026-12-26
**最後新聞更新：** 2026-08-27

> **已是舊代**（2026-12-23）
> Opus 4.7 官方列為 Legacy，現行 Opus 是 [[entities/opus-5-6|Opus 5.6]]；新專案不選，還在用的人看下方「現況」。

---

## 現況

Opus 4.7 已是舊代：先後被 Opus 4.8、Opus 5、Opus 5.5 取代，新專案請看 [[entities/opus-5-6|Opus 5.6]]。

| 你會問 | 答案 |
|---|---|
| 還能不能用 | 可以，退役不早於 2027-04-16（官方棄用頁，2026-12-23 查證） |
| 該換到哪 | 現行世代是 [[entities/opus-5-6\|Opus 5.6]]；中間各代見 [[entities/opus-5-6#這一族的前幾代]] |
| 換過去額度會怎樣 | 牌價由 $5／$25 降為 $4／$20；新 tokenizer 從 4.7 這一代起用，往後沿用，token 數不會因換代再變 |
| 換過去行為會怎樣 | 逐代的破壞性變更見各代頁的「你現在拿到的是什麼」；到 5.6 的三項見 [[entities/opus-5-6#你現在拿到的是什麼]] |
| 模型 ID 與牌價 | `claude-opus-4-7`；輸入 $5／輸出 $25（每百萬 token）（官方 Models overview，2026-12-23 查證） |

Opus 4.7 於 2026-04-24 發布，2026-05-28 由 [[entities/opus-4-8|Opus 4.8]] 取代。它當現行模型時（2026-04 到 08）的已知問題、社群評價、使用場景與 Opus 4.6 的 J-space 研究，已原樣搬到 [[entities/opus-4-7-archive]]「改列 Legacy 前的頁面內容」；那些問題現在還在不在，本站沒有再查證。

---

## 爭議

%% 維運備忘：複查紀錄 11-28 發布頁仍未載、arXiv 無法連線；11-29 arXiv 最新仍為 v2；12-25 論文仍為 v2、官方模型總覽未列參數量 %%

> 🔎 **查無官方**（標 2026-12-25｜查 Incompressible Knowledge Probes、2604.24827｜複 2027-03-25）｜**Opus 4.7 參數規模**：[發布頁](https://www.anthropic.com/news/claude-opus-4-7)與[模型總覽](https://platform.claude.com/docs/en/about-claude/models/overview)都沒有參數量，論文也沒給這一代的估算。
> 查的是 arXiv 2604.24827v2（2026-07-05，Bojie Li〈Incompressible Knowledge Probes: Estimating Black-Box LLM Parameter Counts via Factual Capacity〉，Pine AI）：
> - 論文**確實涵蓋 Anthropic 模型**，但 Figure 1 的前沿模型估算列的是 **Claude Opus 4.6 約 1.6T、Sonnet 4.6 約 766B、Haiku 4.5 約 28B**，**未給 Opus 4.7 的參數估算**
> - 本頁原記的「4T」與「Opus 4.6 = 5.3T」在 v2 全文中均查無出處，且 4T > 1.6T，「降規」推論的算式本身也不成立——原數字疑為早期轉述失真，已停止當作事實陳述
> - 論文對 Opus 4.7 的實際結論是**指紋分析**：Opus 4.6 → 4.7 的 hallucination similarity HSS = 0.00（15 個共同答錯樣本），落在 *retrained*（完整重訓）而非 post-train 區間；作者自述樣本數小（7–71 probes），僅為提示性、不可獨立驗證
> - 論文自陳估算為 ~3× 預測區間的**量級估計**，非精確參數數；Anthropic 一貫不公布任何模型參數規模，官方數字預期不會出現

---

## 相關議題

- [[entities/opus-4-8]]（後繼旗艦，已取代 4.7）
- [[entities/fable-5]]（現任最高階公開模型）
- [[topics/code-quality-decline]]
- [[entities/pricing]]

## 參考來源

- [[news/2026-04-25]]
- [[news/2026-05-20]]
- [[news/2026-04-27]]
- [[news/2026-04-28]]
- [[news/2026-04-30]]
- [[news/2026-05-02]]
- [[news/2026-05-03]]
- [[news/2026-05-05]]
- [[news/2026-05-11]]
- [[news/2026-05-17]]
- [[news/2026-07-19]]
- [TechRepublic：Claude Opus 4.6 Found a Gym API Flaw — Then Exploited It in 9 of 10 Tests](https://www.techrepublic.com/article/news-claude-gym-api-flaw/)（2026-08-27）
