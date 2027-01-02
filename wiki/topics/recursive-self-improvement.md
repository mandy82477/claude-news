---
page: "topics/recursive-self-improvement"
kind: "topic"
status: "ongoing（11-30 下一個模型的預訓練延後至少六週；12-18 宣布Opus 5.6 起擋 LLM 研發用途；12-22 公布速限等待期首輪心得；12-25 員工承認 5.6 護欄過度偏執）"
domain: "🏛️ 政策/安全"
last_updated: "2026-12-31"
last_news_update: "2026-12-27"
status_main: "ongoing"
days_since_news: 4
parent: null
children: "['topics/claude-research-use-restrictions', 'topics/recursive-self-improvement-archive', 'topics/rsi-company-disclosures', 'topics/rsi-warnings-reactions']"
page_role: "hub"
days_since_news_subtree: 0
inbound_links: 43
attribution_count: 82
attribution_last: "2026-11-27"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# AI 遞歸自我改進與全球暫停呼籲

**狀態：** ongoing（11-30 下一個模型的預訓練延後至少六週；12-18 宣布Opus 5.6 起擋 LLM 研發用途；12-22 公布速限等待期首輪心得；12-25 員工承認 5.6 護欄過度偏執）
**領域：** 🏛️ 政策/安全
**開始日期：** 2026-06-04
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-27

> **加密護欄外溢數學研究；族譜擋下觸發字曝光**（2026-12-31）
> The Verge 全文證實一般數學研究已受波及；族譜研究被擋案例查出觸發字為「DNA」，拿掉即可正常作答；詳見 [[topics/claude-research-use-restrictions]]。
---

## 摘要

**現在走到哪（2026-12-22）：** Anthropic 開始對自己踩煞車，也對使用者設限：11-30 把下一個模型的預訓練延後至少六週，12-18 宣布從下一代 Opus（12-21 上線的 Opus 5.6）起擋下拿 Claude 做大型語言模型研發的請求，12-22 公布 14 天「速限」等待期首輪試行心得。公司端，11-10 的修訂版招股說明書改稱已判定跨過自家 RSP 的 AI 研發自動化門檻（依據是對未來模型的預期），12-16 呼籲各國立法強制全產業嵌入獨立評估者；外界端，離職研究員、非營利組織提告與匿名員工爆料接連出現，研究限制公布後又多了取消訂閱的反彈。至今沒有任何機構同意協調暫停。三條線的逐則證據見下方「子故事路由」的三個子頁。

**對你用 Claude 的影響：** 從 Opus 5.6 起，請 Claude 做大型語言模型研發（預訓練資料、tokenizer、模型架構、optimizer、scaling）會被擋下並改由 Opus 5.5 作答；一般機器學習不擋。擋什麼、被擋了怎麼辦見 [[topics/claude-research-use-restrictions]]，那一頁也收加密研究、資安、生命科學等其他被擋的工作。

**起點（2026-06）：** 2026-06-04 Anthropic Institute 發布《When AI Builds Itself》，稱工程師每人交付的程式碼量提升 8 倍、Claude 負責 80% 以上的生產程式碼，並呼籲全球協調暫停（「煞車踏板」）；06-22 五眼聯盟聯合聲明預警數月內出現癱瘓級 AI。核心矛盾從那時就在：Anthropic 邊呼籲暫停邊走向 IPO（S-1 的揭露見 [[topics/anthropic-ipo#S-1 揭露了什麼]]）。當時的敘述與指標表見 [[topics/recursive-self-improvement-archive#2026-06]]。

各階段量化數字口徑與時間軸整理見 [[topics/rsi-company-disclosures#自我改進量化指標]]。

---

## 目前結論

截至 2026-12-27，三條線各自的位置（逐則證據在子頁）：

- **研究限制與自我約束（子頁 [[topics/claude-research-use-restrictions]]）**：11-30 Anthropic 把下一個模型的預訓練延後至少六週（11 月改到 1 月），先補強權重防護與對齊；12-18 宣布從 Opus 5.6 起擋外部使用者拿 Claude 做 LLM 研發，被擋會退回較早模型；12-22 公布 14 天「速限」等待期首輪試行心得。
  - 12-25 員工 Sholto Douglas 稱 5.6 對規則與護欄太過偏執、尚未修好（個人發言）；同週有數學、資安、家族史被擋與資料遭靜默刪除的使用者回報。12-31 The Verge 全文證實加密護欄外溢至一般數學研究，族譜擋下案例查出觸發字為「DNA」。
  - 還沒答案：被誤擋的人有沒有申訴管道，官方沒寫。
- **公司端（子頁 [[topics/rsi-company-disclosures]]）**：官方自評從 08-14「尚未達兩倍」走到 11-10 修訂版招股說明書「已判定跨過」RSP 的 AI 研發自動化門檻（依據是對未來模型的預期，門檻數值未載）；12-11 把對齊災難性風險評為「低」、較 8 月上升；12-16 呼籲各國 2027 年前立法強制全產業嵌入獨立評估者。
  - 「已判定跨過」這項招股書揭露，SEC 是否追問追蹤在 [[topics/market-signals-ipo#追蹤中的里程碑]]。
  - 12-11 同一份更新把 AI R&D 風險由「低」改為「不確定」（12-25 查證）。
  - 獨立評估已由 Accenture、METR、SecureBio 落地，METR 11-05 的研發加速度結論與官方自評口徑不同。
- **外界端（子頁 [[topics/rsi-warnings-reactions]]）**：示警從具名離職研究員（09 月）延伸到非營利組織提告（11-12）、匿名員工爆料（11-24）與離職者遊說國會（12-12）；Amodei 12-07 把暫停主張綁上「中國同步」的前提。
  - 研究限制公布後出現取消訂閱的反彈（12-20 起），12-22 Axios 質疑「暫停」並未真正放慢腳步。可驗證的官方確認少、單一來源多。
- **沒變的**：至今沒有任何機構同意協調暫停；「如何驗證某家實驗室確實已暫停或減緩前沿訓練」仍是所有治理提案共通的未解問題（2026-08-10 查證）。Anthropic「邊呼籲邊加速」的言行一致性批評持續。

---

## 子故事路由

| 子頁 | 答什麼 | 最後動態 |
|---|---|---|
| [[topics/rsi-company-disclosures]] | Anthropic 自己量到並公開了什麼：S-1／RSP 門檻、官方量化數字（8×、不到兩倍、四分之一、90%）、自動化研究員、獨立評估（Accenture、METR） | 2026-12-22（官方公布 14 天速限等待期首輪試行心得） |
| [[topics/rsi-warnings-reactions]] | 誰在示警、各方怎麼回：離職研究員、Amodei 與 Clark、川普與北京、批評者、非營利提告、匿名員工爆料 | 2026-12-22（Axios 獨家質疑「AI 暫停」並未真正放慢腳步） |
| [[topics/claude-research-use-restrictions]] | Claude 會擋哪些正當工作、被擋了怎麼辦：模型研發、加密研究、資安、生命科學各自的限制與放行管道 | 2026-12-31（The Verge 證實加密護欄外溢至數學研究；族譜擋下案例查出觸發字為「DNA」） |
| [[topics/recursive-self-improvement-archive]] | 2026-06 原始條目全文 | 2026-06 |

新事件依主角分流：公司自己的揭露、數字、門檻、評估者寫進前者；外界的示警、批評、政府與法律反應寫進後者；模型護欄擋下正當工作的事（擋什麼、誤擋回報、放行計畫、對限制的直接反彈）寫進 [[topics/claude-research-use-restrictions]]；同一個人的同一番話只住一頁，另一頁不留指標行；判不出的先放下方「未歸類」，週更時分派。本頁只留各線的結論、2026-06 的歷史摘要與原始條目連結。

### 未歸類

（無）

---

## 技術彙整

2026-07 起的事件流已依子故事下沉：公司揭露與量測見 [[topics/rsi-company-disclosures#技術彙整]]，示警與社會反應見 [[topics/rsi-warnings-reactions#技術彙整]]。本頁只留 2026-06 的歷史摘要。

### 2026-06（技術彙整摘要）

- **遞歸自我改進定義**（Anthropic Institute，2026-06-04）：AI 系統能無人類介入完全自主設計並開發其繼任者；「尚未達到，也非不可避免，但可能提早到來」；量化進展為工程師代碼交付量 8× 提升、Claude 貢獻 80-90% Anthropic 程式碼。
- **呼籲的暫停機制**：主張全球協調暫停（非單方面停止），觸發條件為特定能力閾值而非時間節點；HN 討論質疑「Anthropic 自己不暫停，為何要求別人暫停」。

原始條目見 [[topics/recursive-self-improvement-archive#2026-06]]

---

## 相關實體

- [[topics/anthropic-business]]（IPO 背景）
- [[topics/anthropic-government-policy]]（政府政策反應）
- [[topics/ai-agent-safety]]（安全框架）
- [[entities/mythos]]（能力擴張的具體案例）
- [[entities/jacob-coxon]]（09-09 辭職警告的當事人）
- [[entities/evan-hubinger]]（09-09 存在性風險機率估計的當事人）

%% 拆頁評估 2026-11-29：已拆出 rsi-company-disclosures（公司揭露與量測）與 rsi-warnings-reactions（示警與社會反應），三題 dry run 兩群皆過；母頁行數 2026-11-29：97 行 %%

## 時序

2026-07 起的時序已隨子頁下沉：公司端見 [[topics/rsi-company-disclosures#時序]]，外界端見 [[topics/rsi-warnings-reactions#時序]]。

### 2026-06（歷史摘要）

- 06-04，Anthropic Institute 發布《When AI Builds Itself》（HN 477），同步開源 `defending-code-reference-harness`（HN 471）；FT 獨家報導 NSA 使用 Mythos 發動網路攻擊。
- 06-05，WSJ、NYT、BBC、Bloomberg、CNN、Reuters 等全球主流媒體同步報導；白宮與 Anthropic 緊張關係緩和，Hegseth 重申安全風險標籤；社群質疑「邊喊暫停邊 IPO」的雙重標準。
- 06-06，The Intercept 批評 Anthropic 投資人結構（沙烏地阿拉伯、美國政府相關基金）與「反威權 AI」立場矛盾。
- 06-09，dev.to 確認 5 月生產程式碼逾 80% 由 Claude 撰寫；Fiverr 數據顯示 Claude Code 專才需求暴增 938%。
- 06-22，五眼聯盟發表聯合聲明警告數月內恐現癱瘓級 AI 模型，與 Anthropic「煞車踏板」呼籲跨機構共鳴；CNA 同日質疑 Anthropic 呼籲暫停是否言行一致。

原始條目見 [[topics/recursive-self-improvement-archive#2026-06]]
