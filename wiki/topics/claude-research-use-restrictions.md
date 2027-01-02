---
page: "topics/claude-research-use-restrictions"
kind: "topic"
status: "ongoing"
domain: "🏛️ 政策/安全"
last_updated: "2027-01-02"
last_news_update: "2026-12-31"
status_main: "ongoing"
days_since_news: 2
parent: "topics/recursive-self-improvement"
children: "[]"
page_role: "child"
days_since_news_subtree: 2
inbound_links: 49
attribution_count: 24
attribution_last: "2026-12-31"
top_source: "google-news"
pending_count: 14
pending_overdue: 0
pending_next_review: "2027-01-03"
pending_signalled: 2
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude 會擋哪些正當工作、被擋了怎麼辦

Claude 的安全護欄會擋下哪幾類正當工作、每一類官方給了什麼管道、沒有管道時能做什麼；也收使用者被誤擋的回報與外界對這些限制的反應。

**狀態：** ongoing
**領域：** 🏛️ 政策/安全
**上層：** [[topics/recursive-self-improvement]]
**別名：** Claude 用於 AI 研究的限制, Expanding our safeguards on AI research, pretraining research block, 誤擋, 防守方放行
**開始日期：** 2026-08-12
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-31

> **數學研究外溢＋族譜觸發字曝光**（2026-12-31）
> The Verge 全文證實加密護欄外溢到一般數學研究，數學家稱部分研究已用不了；族譜擋下案例查出觸發字為「DNA」，拿掉即可正常作答。
---

## 哪幾類工作會被擋、各自怎麼解

截至 2026-12-27，本站收到的官方公告與使用者回報可以分成五類。前四類官方有明文，第五類只有使用者回報。

| 你在做什麼 | 會遇到什麼 | 怎麼解 |
|---|---|---|
| 訓練或設計大型語言模型 | Fable 已擋三種窄範圍工程；Opus 5.6 起範圍擴大，被擋改由 Opus 5.5 作答 | 沒有申訴或豁免管道；API 可自行開啟退回；非語言模型的機器學習不擋 |
| 研發破解主流加密的新方法 | 12-09 起使用政策明文禁止，通過資安驗證的客戶也一樣 | 沒有放行管道；替 app 加加密、找加密程式碼的 bug、換掉過時演算法不受限 |
| 資安工作（稽核、滲透測試、漏洞研究） | 攻擊性資安請求會被擋；申請過放行仍被擋的回報自 08-12 起未解 | 申請 Cyber Verification Program；通過了還被擋就填官方申訴表單 |
| 生物、化學、生命科學研究 | 被判為雙重用途的請求會被擋，或改由較早的模型作答 | 機構可申請生命科學驗證計畫（Beta）；個人方案還不能申請 |
| 與上面都無關的工作 | 有人回報家族史研究、電視逆向工程、一般實作任務被擋 | 沒有對應的申請管道，個別回報未見官方逐案回應 |

- **被擋時會發生什麼**：Fable 各代不是安靜地把品質調低，而是改由較早的模型作答並通知你；哪一類交給哪個模型見下方「Fable 模式：被擋後由哪個模型接手」。不經通知就改掉內容的回報另見「沒有明說的擋法」。
- **第一類的範圍**：Fable 現在擋的是分散式訓練基建、ML 加速器設計、非標準晶片的 kernel 開發；[[entities/opus-5-6|Opus 5.6]] 起加上預訓練資料、tokenizer、模型架構、optimizer 與 scaling，細節見下方「大型語言模型研發」。
- **第三類的申請資格**分個人與組織，見下方「防守方能申請什麼」；Claude Code 端被擋的修補狀態另見 [[entities/claude-code-known-issues]]。
- **有期限的變更**（例如放行資格的新要求何時生效）統一列在 [[feature-radar]] 的倒數表，本頁只寫擋什麼與怎麼解。

---

## 目前結論

- **官方明文擋的有四類**：大型語言模型研發（12-18 公告，12-21 上線的 Opus 5.6 起）、破解主流加密的研究（12-09 使用政策）、攻擊性資安、雙重用途的生物與化學。後兩類有驗證後放行的計畫，前兩類沒有。
- **放行計畫不保證不被擋**：通過 Cyber Verification Program 的組織在 Claude Code 仍被擋（GitHub #84352，201 則留言），自 08-12 起未解；官方有申訴表單，沒有修復時程。
- **員工公開承認過度偏執**：Sholto Douglas 12-25 稱 5.6 對規則與護欄太過偏執，是內部生產力最大拖累、尚未修好（[轉引](https://simonwillison.net/2026/Dec/26/sholto-douglas/)）；非公司公告，未給時程。見 [[entities/opus-5-6#過度謹慎：症狀與怎麼處理]]。
- **本週回報（資安與家族史，皆使用者自述）**：稽核自己網站的 XSS、資安 coding session 中途被攔、滲透測試改用 DeepSeek 完成、家族史研究兩人回報被擋；未見官方逐案回應。
- **本週回報（數學）**：The Verge（12-31，HN 93 分）取得全文——Anthropic 為防破解加密或協助訓練新模型加上的「保守」護欄已外溢到一般數學研究，受訪數學家稱部分研究已用不了；96 題拒答 45 題的計算方式仍未見官方回應，官方文件另載密碼學、數論等研究常被拒，數學課業與應用數學不受影響（[[entities/opus-5-6#會擋你什麼]]）。
- **擋了不一定告訴你**：有研究者稱 Opus 5.6 靜默刪掉訓練資料中的完整蛋白質序列，和通知後換模型是兩回事；原因未確認，見「沒有明說的擋法」。
- **官方承認會誤擋**：12-18 公告寫明攔截不會完美，部分正當研究、有時連無關工作也會被擋；12-08 的加密防護公告也寫可能誤擋新加密法設計與數論研究。
- **還沒答案**：大型語言模型研發被誤擋有沒有申訴管道，官方沒寫；12-22 媒體稱官方把請求「偷偷降級」到舊模型，與既有的退回機制是否同一件事未見報導。
- **你的選項**：先對照上表找類別；有放行計畫的兩類照下表申請，沒有的改用不受限的做法或其他模型。Douglas 另建議定期清掉模型自寫的規則，並要它檢查是否過度套用你隨口提的限制。
- **交資料給模型改寫時**：比對改前改後的筆數與欄位長度，才抓得到沒有明說的刪改（本站建議）。

---

## 防守方能申請什麼

| 你是誰 | 可申請 | 官方寫的條件 |
|---|---|---|
| 有漏洞回報紀錄的個人研究者 | CVP Defense | 個人不能申請 Red Team；Defense 審核約數天 |
| 組織的資安團隊（官方舉區域醫院為例） | CVP Defense、Red Team | Red Team 只收組織、審核數週，期間先給 Defense |
| 航班、電網、電信等可影響生命或市場的系統 | CVP Specialized | 每個組織與美國政府深度審查；Glasswing 既有夥伴免重審 |
| 關鍵基礎設施業者 | Cyber Mission 的 CIDP | 11 家創始夥伴起步，其他業者可填表登記意願 |
| 開源專案維護者 | Cyber Mission 的 OSS Scanner | 免費、自願加入；報告由模型產生、未經人工審查 |
| 生醫專業人士 | LSVP（Beta） | 標準用途放寬科學任務分類器；高風險用途加購、限單一專案 |
| 美國公部門資安團隊 | CVP，可在 AWS GovCloud（US）經 Bedrock 用 Mythos 5.2 | 帳號擁有者或管理員代團隊申請，另有額外資格要求、不保證通過；可跑 ITAR 管制工作負載 |
| 要監看憑證外洩與攻擊性能力開發的企業 | Enterprise Frontier Safeguards；12-17 起可選零資料保留（ZDR）beta，經核准公司可提供給客戶 | 本身免費、雲端儲存另計；轉供須核准、客戶須符合資格 |

- 出處：[CVP](https://www.anthropic.com/news/cyber-verification-program)（10-06）、[Cyber Mission](https://www.anthropic.com/news/anthropic-cyber-mission)（10-08），皆 2026-10-30 查證；公部門列出自[官方文章](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud)（11-30），2026-12-05 查證。
- LSVP（09-18）見下方「生命科學」一節，EFS（09-01）見 [[topics/ai-agent-safety-cyber#時序]]；ZDR beta 出自[官方 changelog](https://claude.com/changelog/enterprise-frontier-safeguards-for-platforms-beta)與[轉供文件](https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms)（2027-01-02 查證）。
- CVP 成效是官方自述：Glasswing 夥伴 04–07 月至少 129,000 個已驗證漏洞，Anthropic 自掃開源 04–10 月另 5,500 個；CyScenarioBench 上 Defense 擋下 46/50。
- 公部門那一列的 Defense Access 目標兩天回覆、Red Team Access 兩週；Defense Access 持有者須在 2027-02-28 前符合新要求，含抗釣魚的多因素驗證（官方說明中心，2026-12-19 查）。
- 各計畫的官方公告與查證見下方「資安工作」與「生命科學」兩節。

%% 本表上限 8 列、一種申請人一列；判準見 `.claude/reporter-rules/safety-policy/pages.md`「topics/claude-research-use-restrictions」 %%

---

## Fable 模式：被擋後由哪個模型接手

Fable 5、5.1、5.2 三代共用同一套前置安全分類器。請求被判為高風險時你會收到通知，回覆上會標出實際作答的模型（官方 2026-06-30〈Redeploying Claude Fable 5〉）；2026-06-09 發布時「降級且不告知」的做法已於 06-11 由官方道歉撤回。下表依官方說明中心〈[Why Claude switched models in your conversation with Fable models](https://support.claude.com/en/articles/15363606-why-claude-switched-models-in-your-conversation-with-fable-5-or-fable-5-1)〉，2026-11-21 查證。

| 會踩到的類別 | 具體是什麼 | 誰最容易誤觸 | 接手的模型與你能先做什麼 |
|---|---|---|---|
| 資安 | 攻擊性資安任務 | 日常 coding 與 debugging 也較常被誤標（官方自己寫明的代價） | Opus 4.8 接手；接受它的答案，或把安全審查拆成小步驟 |
| 雙重用途生物 | 病毒學、毒理學、藥物設計與分子設計這類查詢的一大部分 | 做相關研究的人 | Opus 5 接手；再遇到就換問法，或由機構申請生命科學驗證計畫 |
| 窄範圍前沿 LLM 開發 | 分散式訓練基建、ML 加速器設計、非標準晶片的 kernel 開發 | 做這三類工程的人 | Opus 5 接手 |

- **誤判降了多少**：官方稱最新護欄在資安側的誤判量較前一版少 60%，生物側對基礎生物與醫療類的良性請求少觸發 85%（官方，2026-09-26 查證）；生物那項出自 [2026-08-07 官方公告](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)。
- **分類器刻意調得保守**：官方〈Improving Fable 5 Safeguards〉原文寫 deliberately tuned to be cautious；被擋的比例，官方在 2026-06-09 發布時稱不到 5% 的 session。
- **被擋也可能計費**：產出前就被擋下的拒絕，在生物、模型萃取（distillation）、前沿 LLM 開發三類會計費，其他類別不計費（同一份說明中心文件）。
- **早期的誤擋案例**：07-02 新分類器上線首日就有合法資安審查被攔、化學問題被拒；更早有 IBM X-Force 研究員 Valentina Palmiotti 公開批評連讀資安部落格、分析 GitHub profile 都被攔（TechCrunch，HN 512 分）。逐則來源見 [[entities/fable-5#歷史記錄]]。
- 這套機制是政府談判換來的承諾落到產品上的樣子，見 [[topics/anthropic-government-policy#政府動作對你的產品做了什麼]]。

---

## 沒有明說的擋法

這一節收沒有拒答訊息、也沒有換模型通知，交出來的內容卻被刪改的回報。

### 蛋白質突變訓練資料中的完整序列被刪（Opus 5.6，2026-12-25，使用者回報）

- **回報內容**：Fang Wu 投訴 Opus 5.6「silently removed full protein sequences from our mutation SFT data」（[Simon Willison 轉引](https://simonwillison.net/2026/Dec/26/sholto-douglas/)，2026-12-26）。
- **官方側回應到哪**：Douglas 在回應這則投訴時講了上述「太過偏執」那段話；引文未單獨確認刪除經過，也未說是哪一套機制造成。
- **和換模型不同**：Fable 與 Claude Code 被擋後改交別的模型，會通知你並標出作答模型；這則回報是同一個模型照常交件、內容少了一塊，得自己比對才看得出來。
- **和官方說法並列**：12-18 公告稱不會訓練 Claude 破壞工作或誤導使用者（見下方「6 月那次不告知使用者的防護」）；本案是否屬刻意防護，沒有資料可判。
- ❓ **待查證**（標 2026-12-27｜查 Fang Wu、protein sequences｜複 2027-01-10）｜**刪除的原因與可重現性**：單一研究者投訴，未見任務內容、模型回覆或官方說明

---

## 大型語言模型研發

來源：[Anthropic〈Expanding our safeguards on AI research〉](https://www.anthropic.com/news/expanding-safeguards-ai-research)，2026-12-18，共同創辦人兼 Responsible Scaling Officer Sam McCandlish 署名（2026-12-20 讀原文）。以下各小節只寫原文有的內容。

### 請求層的攔截（Opus 5.6 起）

- **擋的範圍**：LLM 預訓練資料、tokenizer、模型架構、optimizer 與 scaling 相關工作，不分模型大小；官方稱這幾塊風險最高，所以從這裡開始。
- **適用對象**：所有使用者預設適用；官方理由是常分不出請求背後是誰，且這類演算法突破擴散很快。
- **不擋的**：非 LLM 模型的程式與機器學習工作，原文舉金融模型、推薦系統、防詐工具為例。
- **這一版先不擋**：多數強化學習（RL）與 kernel 工作；官方預期之後的模型會加更多攔截，可能包含 RL。
- **擋了會怎樣**：攔截對使用者可見；官方 App 會自動退回較早的 Claude 模型（Opus 5.6 退回 Opus 5.5，見「已上線的版本」），API 開發者可選擇開啟這種退回。
- **誤擋**：官方承認攔截不會完美，部分正當研究、有時連無關工作也會被擋，尤其與 LLM 訓練相關者；稱這不是對任何人工作的評判，正在提高準確度。

### 模型層的訓練調整（Fable 5.2 起）

- **做了什麼**：限制每個新模型在開發預訓練方法、AI 架構與 kernel 上的進步幅度；兩層措施的目標都是不讓這方面能力大幅超過 Claude Opus 5.5。
- **和攔截的差別**：不由特定請求觸發，是模型本身的一部分、一直都在；靠限制 Claude「知道什麼」影響能力，不針對它「怎麼做」。
- **為什麼兩層都要**：kernel 這類領域用訓練調整，可保留相鄰用途（如電玩的 GPU 程式）；最高風險的工作光靠訓練調整不夠，再加攔截做「縱深防禦」。
- **官方內部評測**：Fable 5.2 誠實度至少與未做調整的版本相當，幻覺、一般寫程式與傳統機器學習表現在雜訊範圍內。
- **揭露時點**：官方承認 11 月 Fable 5.2 上線時沒細講這些調整，稱這是寫本文的部分原因。
- **過度謹慎**：官方承認 Claude 有時太謹慎（要不必要的批准、沒做完就停），但稱證據不顯示是這些研究防護造成，未做調整的模型也有同樣行為。

### 6 月那次不告知使用者的防護

- 官方稱 6 月曾上線一項防護，影響到請求時會弱化 Claude 的回答、卻不告知使用者；當時是為了更精準、更快上線、少誤擋。
- 之後很快改為看得到地退回較早模型；官方明說「隱形觸發是錯誤的選擇」，並稱不會訓練 Claude 破壞工作、隱藏能力或誤導使用者。

### 自家內部研究模型不受限

- Anthropic 內部研究模型沒有上述限制，官方承認外界會質疑公司替自己保留能力。
- 官方理由：內部模型找到的「算力倍增技巧」（compute multiplier），公司能保密、能測試據此訓練的模型、必要時放慢；公開模型幫別人找到的，公司都做不到。
- 官方稱限制有商業代價，會讓公司無法服務客戶重視的用途。

### 為什麼要擋（官方說法）

- 算力倍增技巧是讓同樣晶片訓出更強模型的演算法改進；官方稱晶片好管、想法難管，一旦外流收不回，而最先進模型可能幾小時就找到人類要一年以上才找到的技巧。
- 原文列三項風險：危險模型擴散（用 Claude 訓出不拒絕生物武器或網攻請求的模型）、進展超出人類控制、中國追上美國實驗室。

### 同文的其他自我約束

- 下一次大型預訓練延後至少六週，主要為強化模型權重防護與對齊；同一件事見 [[topics/rsi-company-disclosures#技術彙整]] 11-30 條。
- 正在測試 14 天等待期：新前沿模型要等 14 天才用於能力研究。
- 官方稱這些都是自願措施，支持對所有前沿開發者（含自己）一體適用的立法：等待期約 60–90 天、政府有權阻止訓練或發布。

### 還沒答案的問題

- **已上線的版本（2027-01-02 查證）**：下一代 Opus 即 12-21 上線的 [[entities/opus-5-6|Opus 5.6]]，以分類器攔 LLM 預訓練研究；被擋改由 Opus 5.5 作答並通知（[官方](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)）。
- **影響面**：官方估不到 0.1% 的 session 受影響；Sonnet 5.6 沒有這個分類器。
- **有沒有申訴或豁免管道**：12-18 原文與 12-21 發布頁都沒提申訴、白名單或研究機構豁免；發布頁只請使用者回報誤擋。
  - ❓ **待查證**（標 2026-12-20｜查 [[topics/claude-research-use-restrictions]]、Expanding our safeguards、申訴管道｜複 2027-01-03）｜**誤擋的申訴或豁免管道**：官方原文未提，媒體報導亦僅標題層級

### 更早的單方說法：稱 Anthropic 封鎖「訓練更大模型」用途（2026-10-31）

- **揭露來源**：Hacker News 232 分（推文 [@jiahaoshao1](https://twitter.com/jiahaoshao1/status/2116475922190922088)），單一來源；留言串主流意見是專業使用者應主動準備替代模型與備援
- 🔎 **查無官方**（標 2026-10-31｜查 jiahaoshao1、訓練更大模型｜複 2027-01-16）｜**封鎖範圍與官方政策依據**：12-19 重查[官方新聞室](https://www.anthropic.com/news)仍無說明；11-14 查 [10-12 蒸餾防禦文](https://www.anthropic.com/news/distillation-defenses)，只載封鎖數萬個蒸餾相關帳號，未提該帳號與條款依據；未見第二來源；與 [[topics/anthropic-government-policy]] 蒸餾線的關係未見報導
- **性質判斷**：屬使用限制與誤擋的單方說法，可信度低，暫記錄觀察；用 Claude 產生訓練資料或做模型研究的團隊，可先對照自己用途與使用條款

---

## 破解加密研究

### 使用政策禁止研發突破主流加密的新方法（2026-12-09）

- **擋什麼、不擋什麼**：[官方 changelog](https://claude.com/changelog/cyber-safeguards-cryptanalysis)（12-08）禁止研發突破主流加密的新方法，通過 Cyber Verification Program 的客戶也適用；替 app 加加密、找加密程式碼 bug、換掉過時演算法不受限。
- **官方承認的誤擋**：可能誤擋新加密法設計與數論研究，估計影響低於 0.006% 的 Opus session。
- **被標記後交給誰**：依 Claude Code CHANGELOG 2.1.345，被標記的訊息由 Opus 5.5 改交 Opus 5、Fable 5.2 改交 Fable 5.1 處理。
- **揭露來源**：Anthropic 官方 changelog（12-09，HN Repo Bridge 219 分）；The Guardian（3 源）；BBC／Reuters／CNBC／NBC／WaPo／upi／CoinDesk／PC Gamer／The Hacker News 等十餘家媒體跟進
- **其他媒體補充**：The Guardian 引述共同創辦人 Sam McCandlish：「AI 在數學與密碼學能力進展很快，我們的防護也要跟上」；同篇稱美國 NSA 據傳考慮限制 AI 協助的密碼學研究
- **性質判斷**：承接 11-30 官方自揭 PQC 量子演算法弱點與 12-05 Anthropic／OpenAI 聯合聲明通報美國政府，本次是政策／使用條款層級的正式跟進——從「發現並通報弱點」升級為「明文禁止用途」；dev.to（12-01，vpodk）技術文章補充本次政策背後的數學脈絡，解釋密碼學家正在評估的理論量子攻擊目標為美國後量子安全標準的數學基礎
- **投資判讀**：這項自我設限對 Anthropic 敘事與受管制產業客戶信任的影響，見 [[topics/market-signals-legal]] 12-09 條目
- **你能先做什麼**：拿 Claude 做資安或密碼學研究者，今天起研發突破主流加密的新方法已被使用政策明文禁止；誤擋時怎麼回報見下方「審核與申訴」
- **12-10 補充**：BBC 原文獨立經 Hacker News 收錄（233 分），互動量高於原記錄的 HN Repo Bridge（219 分）；紐約時報同日另以「Anthropic 一項發現點燃一場保護網路安全的競賽」為題報導，僅標題層級，與本則是否同一份研究未見報導明示
- **可信度評估**：官方一手來源＋The Guardian 具名引述，另有十餘家媒體獨立跟進，訊號強度高；NSA 考慮限制的具體內容僅 The Guardian 單一轉述，未見官方證實
- ❓ **待查證**（標 2026-12-09｜查 National Security Agency、cyber safeguards｜複 2027-01-08｜訊 2026-12-14）｜**NSA 是否正式限制 AI 協助的密碼學研究**：未見正式規定
  - 媒體稱（Reuters 12-06，引兩名匿名人士）NSA 考慮安全許可、限制商用等作法，並已請 Google、OpenAI、Anthropic 暫停相關研究。
  - NSA、ONCD、CISA 有一份[聯合聲明](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)談近期密碼學進展；原頁讀不到（403），搜尋摘要未見限制研究的內容（2026-12-25 查）。
  - NSA 發言人對 [Scripps News](https://www.scrippsnews.com/science-and-tech/artificial-intelligence/nsa-says-it-isnt-slowing-ai-after-reports-it-asked-labs-to-pause-code-breaking-research) 否認拖慢 AI，未答是否要求暫停（2026-12-25 查證）。
- **審核與申訴**：官方 [changelog](https://claude.com/changelog/cyber-safeguards-cryptanalysis) 未載審核或申訴流程，誤擋在 Claude Code 用 `/feedback` 回報；適用 Opus 5.5、Fable 5.2、Mythos 5.2（2026-12-25 查證）
- **外界反應**：Scientific American（12-11）稱科學家反駁，長期禁止用 AI 做破解加密研究風險反而更高；Business Insider（12-12）稱逾 200 名學界與業界人士連署抗議。論點與連署見下。
  - **論點**：12-11 [公開信](https://cryptography-letter.ai/)稱限制綁住防守方，攻擊者可改用其他模型；要求在防濫用的窄範圍措施下開放使用（2026-12-25 查證）
    - 連署者含 Hellman、Schneier、Lindell，12-25 頁面約 347 人。
    - [Scientific American](https://www.scientificamerican.com/article/scientists-call-out-anthropic-openai-saying-preventing-ai-from-codebreaking-is-riskier-in-the-long-term/)稱兩家公司未即時回應置評。
- 這條禁令的起因（11-30 起的加密弱點揭露）見 [[topics/ai-agent-safety-cyber#加密弱點事件時間軸（11-30 至 12-18）]]。

### Opus 5.6 加密過濾器誤擋研究數學題，96 題拒答 45 題（2026-12-24，僅標題可用）

- **揭露來源**：CASRAI（12-24，經 Google News）；The Verge、Scientific American 同日跟進，三則皆僅標題可用
- **核心主張**：CASRAI 標題稱 Opus 5.6 在 96 題研究數學題中拒答 45 題，原因是內容觸發加密相關過濾器
- **性質判斷**：與上方「使用政策禁止研發突破主流加密的新方法」（12-09）同一條禁令的具體量化後果，是目前最具體的攔阻比例；三家媒體標題一致，但均未取得正文，拒答判準、題目範例與官方回應均未見報導
- **可信度評估**：三家獨立媒體標題一致，訊號尚可信，但數字本身未經查核、無人取得正文
- **官方文件面**：[Refusal categories](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories) 列 Opus 5.6 有 `cryptanalysis` 拒答類別，良性請求被擋時建議改由備援模型重試（2026-12-27 查證）；45/96 未見於該頁。
- **12-31 The Verge 全文可讀**：Hacker News（93 分）收錄 The Verge 原文——Anthropic 稱為防範 Opus 5.6／Sonnet 5.6 被用於破解加密或協助訓練新模型，加上「保守」（conservative）安全護欄；受訪數學家稱護欄外溢到一般數學研究，兩款新模型在部分研究上「已經沒用」；45/96 的計算方式與官方對本文的回應仍未見報導
- ❓ **待查證**（標 2026-12-24｜查 CASRAI、96 題｜複 2027-01-07）｜**45/96 數字的計算方式與官方回應**：三家媒體均僅標題可用，拒答判準、題目取樣方式與官方回應均未見報導

---

## 資安工作

### Claude 與 Codex 拒絕自我滲透測試，改用 DeepSeek 找出 HIGH 風險漏洞（2026-12-26，使用者回報）

- **揭露來源：** [Hacker News](https://news.ycombinator.com/item?id=51062079)（28 分）
- **核心主張：** 使用者稱想先一步模擬 AI 驅動的攻擊以自保，但 Claude 與 Codex 多次拒絕執行滲透測試、自己又不能自架模型，改用 DeepSeek 搭配 API 金鑰並授予程式碼庫存取權限後，找出一項 HIGH 風險漏洞並寫出能證明漏洞存在的程式
- **性質判斷：** 與既有「資安工作」類別（攻擊性資安請求被擋）同屬一類，是使用者未持有 CVP Defense 核可、改用其他供應商完成資安工作的具體案例
- **可信度評估：** HN 28 分、單一使用者自述案例，互動量低於既有同類回報（619 分／53 分），具體漏洞內容、是否已申請 CVP Defense 均未見報導；留言區指出缺乏資安測試背書下這類做法目前只適合業餘用途
- ❓ **待查證**（標 2026-12-27｜查 DeepSeek、self-pentest｜複 2027-01-10）｜**是否已申請 CVP Defense 與漏洞細節**：使用者未提是否曾申請放行管道，漏洞具體內容與修補狀態均未見報導

### Opus 5.6 安全防護中途攔下長達一小時的資安 coding session（2026-12-23，使用者回報）

- **揭露來源**：Hacker News〈Tell HN: You can't use Claude to improve your SaaS security〉（53 分，2 個來源）
- **核心主張**：使用者稱進行中一小時的 coding session 被 Opus 5.6 安全防護中途攔下，當時請求是確保自家 SaaS 的註冊與登入流程安全
- **官方訊息原文**：「...intentionally broad safeguards allow us to deliver more capabilities faster, but can sometimes flag legitimate coding and cybersecurity tasks.」
- **性質判斷**：與既有「資安工作」類別（攻擊性資安請求被擋）同屬一類；本則首見官方訊息明文承認「設計得較寬鬆以換取更快交付能力」是已知取捨，而非單純未開 Defense Access
- **可信度評估**：具名回報＋HN 2 個來源互動，訊號中等；官方未就此案回應，使用者是否已申請 CVP Defense 未見報導
- ❓ **待查證**（標 2026-12-24｜查 Tell HN、cybersecurity safeguards｜複 2027-01-07）｜**是否已申請放行與後續**：使用者是否已持有 CVP Defense 核可、後續申訴結果均未見報導

### 沒開 Defense Access，Opus 5.6 拒絕稽核自己網站的 XSS 弱點（2026-12-22，使用者回報）

- **揭露來源**：Hacker News（619 分，2 個來源）；[comentr 原文](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27)（12-22 06:05 UTC）
- **核心主張**：使用者稱要求 Opus 5.6 稽核自己網站的 XSS 弱點，在未開啟「Defense Access」的情況下遭拒絕完成。「Defense Access」即上方「防守方能申請什麼」表列的 CVP Defense 層級。
- **和既有回報的差別**：既有回報是通過核可後仍被擋（#84352、#61889），這一則是未取得核可就被擋，是 Opus 5.6 上市首日的新個案。
- **可信度評估**：HN 619 分（2 個來源）顯示社群討論熱度高；comentr 為使用者自述單一案例，官方未回應，具體稽核任務內容、是否已申請 CVP Defense 與後續申訴結果均未見報導
- ❓ **待查證**（標 2026-12-22｜查 comentr、Defense Access｜複 2027-01-05）｜**具體稽核任務內容與申訴結果**：使用者自述單一案例，XSS 稽核任務的具體請求內容、是否已申請 CVP Defense 與後續申訴結果均未見報導

### 通過 Cyber Verification Program 仍被擋（2026-08-12 起，GitHub #84352）

- **現況**：已通過 Cyber Verification Program（CVP）審核的組織，在 Claude Code 仍遭資安防護擋下；Verification Portal 顯示的核准狀態與實際遭擋不一致。
- **回報規模**：08-12 首次回報（69 則留言），09-22 升至 199 則，10-19 升至 201 則、29 個讚；同類 Issue 另有 #85222、#84689、#86352。官方未公開回應或修復時程。
- **最早的個案（09-15）**：一名資安研究者在 Reddit 稱已通過 CVP 白名單審核，Opus 5 仍持續標記其研究訊息（單一貼文）。
- **官方說明（2026-10-03 查證，[support.claude.com](https://support.claude.com/en/articles/14604842-real-time-cyber-safeguards-on-claude)）**：CVP 適用 Opus／Sonnet 級模型，核可綁定特定 organization ID、不跨 workspace 轉移，ZDR 組織不符資格，並提供「回報／申訴表單」；文章未明載 Claude Code 是否套用白名單，也未把「已核可仍被攔」列為已知限制
- 這是使用者一手回報，不是官方確認；版本與修補狀態的追蹤見 [[entities/claude-code-known-issues]]。

### claude.ai 端：核准使用者問無關資安的問題也被擋（2026-11-12，GitHub #61889）

- **揭露來源**：GitHub Issues／anthropics/claude-code #61889（11/12 14:11 UTC），44 則留言、4 個 👍；issue 正文未取得，內容取自標題與日報摘要
- **核心主張**：回報者稱已通過 CVP 核准，但在 claude.ai（非 Claude Code）開新對話問完全無害、非資安的問題仍被擋
- **與既有敘事的關係**：與 #84352（Claude Code 端，201 則留言，08-12 起未解）同屬「通過審核仍被擋」；本則是 claude.ai 端首見，兩者是否同一機制未載。CVP 層級見「防守方能申請什麼」
- 🔎 **查無官方**（標 2026-11-12｜查 #61889、CVP approved｜複 2027-01-23）｜**claude.ai 端誤擋是否已被官方確認**：2026-12-26 再查 [#61889](https://github.com/anthropics/claude-code/issues/61889)，無維護者回覆
  - 05-23 開立，44 則留言全為使用者；09-12 由 github-actions 以 inactive 自動關閉（`not_planned`，標籤 invalid／stale），11-12 自動鎖定
  - 官方未確認 claude.ai 端誤擋，亦未見修復說明
  - 官方說明頁只泛稱核准者仍可能遇到拒答與攔截，未點名 claude.ai 或非資安問題（[support.claude.com](https://support.claude.com/en/articles/14604842-real-time-cyber-safeguards-on-claude)，2026-12-26 查）

### 官方把 Cyber Verification Program 擴為三層（2026-10-06）

- **揭露來源**：[Anthropic Blog〈Expanding the Cyber Verification Program〉](https://www.anthropic.com/news/cyber-verification-program)（官方頁標 10-06，媒體多在 10-07 跟進；2026-10-25 查）；
  - ExecutiveBiz／SecurityWeek／The Decoder／Help Net Security／CyberSecurityNews 等至少 5 家媒體跟進，The Hacker News 補充量化數字
- **核心主張**：CVP 由單層擴大為三個存取層級，核准的資安專業人員可取得更完整的網路能力與較少阻擋的安全分類器，適用 Opus 5.5、Sonnet 5.5、Mythos 5.1 等模型；各層具體核准門檻與審核流程僅官方公告概述
- **量化成效（2026-10-30 查官方頁）**：Project Glasswing 是 Anthropic 自己的計畫（10-08 併入擴大後的 CVP），夥伴 04–07 月至少找出 129,000 個已驗證漏洞；Anthropic 自掃開源 04–10 月另 5,500 個；CyScenarioBench 上 Defense 擋下 46/50
- **Dark Reading 補充框架**（2026-10-07 21:09 UTC，與另一家媒體同日報導）：將本次擴大定性為給通過審核的防禦團隊「更少護欄」，使其能做更接近攻擊者視角的測試，形成一條僅限特定資安客戶的通道；10-08 年度使用政策是例行修訂，與此無直接關係
- **官方查證（2026-10-24）**：[Anthropic〈Expanding the Cyber Verification Program〉](https://www.anthropic.com/news/cyber-verification-program)三層：Defense（防禦工作；組織與有漏洞回報紀錄的個人）、Red Team（授權滲透測試，僅限組織，審核約數週，期間先給 Defense）、Specialized（封鎖最少，限航班、電網、電信等可影響生命或市場的系統）
- 核准門檻：驗證申請者身分並證明所需安全控制；Specialized 每個組織與美國政府深度審查，Glasswing 既有成員免重審移入該層；回覆時程見 [support.claude.com](https://support.claude.com/en/articles/14604842-real-time-cyber-safeguards-on-claude-opus-and-sonnet)（目標 7 個工作天）
- 誤擋摩擦：官方稱持續降低資安寫碼的誤判並提供申訴表單；公告未提上方所記的 GitHub Issue，是否已緩解官方未說明
- **醫院也能申請（10-08，Healthcare IT News）**：官方公告把區域醫院列為可申請 Defense Access 的關鍵基礎設施營運方範例；門檻同上（驗證身分＋安全控制證明），該頁未載首批核准名單（2026-10-24 查證）。

### Cyber Mission：關鍵基礎設施防禦計畫與開源漏洞免費掃描（2026-10-09）

- **揭露來源**：[Anthropic Blog〈Introducing the Anthropic Cyber Mission〉](https://www.anthropic.com/news/anthropic-cyber-mission)（2026-10-09 17:04 UTC）；Axios 獨家補充關鍵基礎設施計畫細節（11:42 UTC，經 Google News）；The Hacker News 補充漏洞掃描器細節（12:47 UTC，經 Google News）
- **核心主張**：Cyber Mission 分兩個方向——① 關鍵基礎設施防禦計畫（CIDP），找來 CrowdStrike、Palo Alto Networks、Deloitte、Rockwell Automation 等 11 家創始夥伴，提供前沿模型與現場工程師協助電網、水務、交通等「操作技術」（OT）防禦；② 對開源軟體專案免費提供漏洞掃描，官方宣稱真陽性率逾 90%
- **品質注意點**：漏洞掃描報告由模型產生，官方明載「未經人工審查」即送出（2026-10-24 查證）；讀者若採用掃描結果仍須自行複核，不宜直接當成已驗證漏洞清單
- **性質判斷**：屬長期專案宣示，非針對單一攻擊事件回應；CIDP 先以小批夥伴起步、未載公開申請流程與篩選標準（2026-10-24 查證）
- CIDP 全名 Critical Infrastructure Defense Program，先以小批夥伴起步，業者可填表登記意願，後續再擴大
- **早期成果更新（2026-12-23，[Anthropic Research](https://www.anthropic.com/research/oss-scanner-dec-2026)；The Hacker News 經 Google News 同日跟進）**：10 月上線至今已有 594 個開源專案加入，維護者已修補 21,337 個掃描報告出的問題；「真陽性率逾 90%」是否仍適用未見更新

### 美國公部門資安團隊可在 AWS GovCloud 用 Mythos 5.2（2026-11-30）

- **揭露來源**：claude.com 官方文章〈Claude Mythos 5.2 in AWS GovCloud〉經 HN Repo Bridge（11/30 23:28 UTC，HN 132 分）；Google News／TipRanks（11/30 16:37 UTC）同日另有報導，僅標題可用；官方原文本輪未讀，以下為日報摘要層級
- **核心主張**：通過驗證的美國公部門資安團隊，可在 AWS GovCloud（US）用 Mythos 5.2、Opus 5.5、Sonnet 5.5 做資安防禦；官方稱這是 Mythos 首次進 GovCloud，也是首個讓核可客戶用 Mythos 處理受 ITAR 規範工作負載的區域
- **申請方式**：公部門機構的帳號擁有者與管理員，透過 Cyber Verification Program 為資安團隊申請
- **TipRanks 的說法**：標題稱政府取得 Mythos 的管道擴大、Mythos 協助找出 129,000 個漏洞；數字與官方 10-06 自述 Glasswing 夥伴「至少 129,000 個已驗證漏洞」相同，兩處是否同口徑未載
- **官方條件查證（2026-12-19）**：[claude.com 官方文章](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud)稱 GovCloud 是首個讓核可客戶以 Mythos 處理受 ITAR 規範工作負載的區域
  - [CVP 說明中心頁](https://support.claude.com/en/articles/14604842-cyber-verification-program)稱經 CVP 驗證也調整 Opus 5.5、Sonnet 5.5 的防護，不是每位申請者都會通過
  - Defense Access 目標兩天回覆、Red Team Access 兩週；Defense Access 持有者須在 2027-02-28 前符合新要求（含抗釣魚多因素驗證）；與 CVP 三層的對應官方頁未逐項列。本條據搜尋摘要，全文未逐段讀
- 政府面見 [[topics/anthropic-government-policy#時序]] 11-30 條。

---

## 生命科學

### 生命科學驗證計畫放寬生醫專業人士的部分限制（2026-09-18）

- **揭露來源**：[Anthropic 官方部落格](https://www.anthropic.com/news/life-sciences-verification-program)（2026-09-18 14:33 UTC）
- **核心內容**：Anthropic 推出「生命科學驗證計畫」（LSVP），先以 Beta 形式向已完成早期存取的機構與團隊開放，讓通過驗證的生醫專業人士使用 Mythos、Opus、Sonnet 時適用較寬鬆但仍有把關的生物相關安全防護措施；官方表示會逐步擴大到個人 Pro／Max 方案
- **官方審核與放寬範圍**（2026-11-14 查 [官方公告](https://www.anthropic.com/news/life-sciences-verification-program)與[支援頁](https://support.claude.com/en/articles/16975617-what-is-the-life-sciences-verification-program)）：標準用途用「對科學任務較寬鬆」的精修分類器，每年續期；高風險用途加購、限單一研究專案，移除所有擋生命科學請求的防護、每 6 個月續期；網路攻擊分類器照常保留
- **官方審核標準**：審查研究資歷、資安標準與研究倫理監督；含企業驗證與生命科學佐證（如 FDA 登記或臨床試驗編號），通常約 3 個工作日；LSVP 流量須留存 30 天、改離線監控；Beta 僅限第一方 Enterprise／Team／API，不含 Pro／Max 與雲端供應商

### 生醫博士後回報 Opus 5.5 拒寫「生物相關」程式碼（2026-12-19，使用者回報）

- **回報內容**（[Tell HN](https://news.ycombinator.com/item?id=50968353)，1,454 分）：團隊用深度學習分析人類血球細胞資料，透過「Claude For Science」折扣方案用 Claude 寫程式原本順利，近期 Opus 5.5 開始拒絕這類常規程式碼。
- **是哪一套機制擋的：未確認。** 12-18 公告擋的是大型語言模型研發、從「下一代」Opus 起；這則回報的是現行 Opus 5.5 與生物資料分析，貼文未說明觸發規則，官方也未回應。
- ❓ **待查證**（標 2026-12-20｜查 Tell HN、biology-adjacent｜複 2027-01-03）｜**拒答機制是否即本政策**：原文未說明觸發拒答的具體規則，與官方公告的攔截範圍是否同一機制未見報導

---

## 其他被擋的回報

這一節收不屬於上面四類、只有使用者回報的個案。個別回報未見官方逐案回應，也沒有對應的申請管道。

### Opus 5.6 在 5 小時內 5 次擋下家族史研究（2026-12-22，使用者回報）

- **揭露來源**：[Hacker News](https://news.ycombinator.com/item?id=51000903)（453 分），12-22 02:25 UTC；原料為日報摘要層級
- **核心主張**：使用者稱依網路公開的 gist 逐字操作家族樹研究，Opus 5.6 的安全防護在 5 小時內連續擋下 5 次同類請求；同一討論串另有使用者回報 Claude 的防護會擋下其他模型轉來的請求，也有使用者稱已拿這套流程做了一段時間的家族史研究。
- **第二則回報（2026-12-25）**：[HN 討論串](https://twitter.com/_sholtodouglas/status/2136543791209455758)一名留言者稱替姻親做 120 頁家族史書，只是生卒、地點、族裔等資料，Opus 5.6 與 5.5 不斷觸發防護，多半改靠 Opus 5 完成。
- **第三則回報（2026-12-30）**：Imgur／Hacker News（122 分）原發文稱新版安全護欄擋下族譜與親緣調查提問；留言區實測指出觸發點是提示詞含「DNA」一詞，拿掉該字重問即可正常作答，並非整體封鎖族譜研究，與原發文結論不一致。
- **可信度評估**：三則皆使用者自述，未見官方逐案回應，「DNA」關鍵字是否為唯一判準、是否可申訴均未見報導。
- ❓ **待查證**（標 2026-12-22｜查 family tree、steveruizok｜複 2027-01-05｜訊 2026-12-31）｜**觸發防護的具體判準與申訴管道**：12-30 留言區實測指出提示詞含「DNA」一詞會觸發（Imgur／HN，122 分），拿掉該字可正常作答；是否為唯一判準、申訴管道均未見官方說明

### Opus 5.5 一般實作任務觸發「推理萃取」防護（2026-10-27，單一使用者回報）

- **揭露來源**：Reddit／r/ClaudeCode（單一貼文，無「週熱門」標記，score 不可信，0 留言）
- **核心主張（僅標題可用，使用者回報、非官方確認）**：使用者稱自前一晚約 22:30 PT 起，多數 opus-5-5 工作階段僅被要求「實作任務 X」就觸發「推理萃取」安全防護機制（reasoning extraction safeguards）；具體觸發條件、受影響範圍與官方說明均未見報導
- 🔎 **查無官方**（標 2026-10-27｜查 reasoning extraction、opus-5-5｜複 2027-01-16）｜**分類器是否確有行為變化**：12-19 重查[官方新聞室](https://www.anthropic.com/news)仍無說明；11-14 查[10-12 蒸餾防禦文](https://www.anthropic.com/news/distillation-defenses)稱兩段式分類器誤報率低於 0.1%、[Opus 5.5 system card](https://www-cdn.anthropic.com/fc1b44717c85dc068bc6ba5024219938094694bd/Claude%20Opus%205.5%20System%20Card.pdf)稱仍在降誤報率；未載 10 月下旬有調整，該回報仍為個案

### 電視逆向工程被限制（2026-10-26，使用者回報）

- XDA（2 個來源）報導多名使用者回報 Claude 拒絕或限制協助電視相關的逆向工程任務；本站只拿到標題，觸發條件與官方說明均未見。Opus 5.5 對逆向工程與移植的限制另見 [[entities/opus-5-5]]。

---

## 外界對大型語言模型研發限制的反應

- **HN 熱議推文**（[mark_k](https://twitter.com/mark_k/status/2134189805395120497)，12-19，HN 2,408 分）：稱 Anthropic「正成為科學自由最大威脅之一」；討論串有人引 1501 年教宗管制印刷術的話作類比。
- **抵制網站 [dumpclaude.com](https://dumpclaude.com/)**（12-20，HN 259 分）：即時統計使用者自報的取消訂閱數與年金額，並列出「內部模型不受限」等主張；數字為自報、未經第三方查證。媒體 12-21 起把這場取消訂閱運動稱為「Declaude」。
  - ❓ **待查證**（標 2026-12-20｜查 dumpclaude.com、取消訂閱｜複 2027-01-03）｜**取消訂閱規模是否可查證**：使用者自報的即時統計，無第三方或官方數字可對照
- **[jacob.gold 部落格](https://jacob.gold/posts/dont-let-fear-drive-us-into-a-government-enforced-ai-oligopoly/)**（HN 22 分，12-19）：稱不該讓恐懼把產業推向「政府強制的 AI 寡頭」，並點出 Anthropic 自承無法可靠保護模型權重。
- **[Ask HN：怎麼幫開源模型](https://news.ycombinator.com/item?id=50960937)**（220 分，12-19）：留言建議改研究訓練與推論效率，也有人指出這類成果多半同樣嘉惠閉源模型。
- **[Bryan Zhou 部落格](https://shovelssignals.beehiiv.com/p/everyone-can-use-it-except-anthropic)**（HN 15 分，12-22）：拆解 12-18 原文用詞，稱官方實際意思是「所有人都能做 AI 研究，除了想贏過 Anthropic 的人」；個人分析，非官方回應。
- **12-21，Tom's Guide 稱官方「偷偷降級」到舊模型**：報導稱用戶抱怨 Opus 5.6 的使用限制，並指控部分請求未告知使用者即轉交較舊模型；Times of India 另稱官方對受影響研究者顯示的訊息含「demote Claude for you」字句。兩則本站都只拿到標題。
  - ❓ **待查證**（標 2026-12-22｜查 Tom's Guide、deClaude｜複 2027-01-05）｜**「偷偷降級」與 demote Claude for you 訊息是否同一機制**：Tom's Guide 僅標題可用，具體被降級的請求類型、是否告知使用者與和既有降級訊息的關係均未見報導
- **其餘媒體跟進（12-19～12-22）**：TechCrunch、Business Insider、The Information、Forbes、Reuters、The Verge、Bloomberg 等十餘家，以及稱 [[entities/jensen-huang|Jensen Huang]] 公開反對的 Crypto Briefing，本站都只拿到標題，沒有新增可查的事實，不逐則列。
- 外界對 Anthropic 減速路線的更廣泛批評（動機質疑、離職示警）見 [[topics/rsi-warnings-reactions]]。

---

## 相關實體

- [[topics/recursive-self-improvement]]（上層：AI 遞歸自我改進）
- [[topics/rsi-company-disclosures]]（公司端揭露：預訓練延後、RSP 門檻）
- [[topics/rsi-warnings-reactions]]（外界示警與批評）
- [[entities/opus-5-5]]（官方設定的能力上限參照）
- [[entities/jensen-huang]]
- [[topics/ai-agent-safety-cyber]]（模型網攻能力與濫用；加密禁令的起因）
- [[entities/fable-5]]（Fable 各代的規格與護欄沿革）
- [[entities/claude-code-known-issues]]（Claude Code 端被擋的修補狀態）

## 時序

> 每行開頭符號：🏢 Anthropic 官方／🌐 使用者、媒體與社群。同一件事只記一行，後續補在同一行。

### 2026-12 時序

#### 2026-12-26
- **[🌐] Claude 與 Codex 拒絕自我滲透測試**：使用者改用 DeepSeek 搭配 API 金鑰找出一項 HIGH 風險漏洞（HN 28 分）；使用者自述

#### 2026-12-25
- **[🏢] Anthropic 員工 Sholto Douglas 公開承認 5.6 對規則與護欄太過偏執**：稱是內部生產力最大拖累、尚未修好；個人發言
- **[🌐] 兩則回報**：研究者稱蛋白質突變訓練資料中的完整序列被靜默刪除；另一人稱家族史書寫不斷觸發防護

#### 2026-12-24
- **[🌐] 媒體稱 Opus 5.6 在 96 題研究數學題中拒答 45 題**：僅標題可用

#### 2026-12-23
- **[🌐] Opus 5.6 上市首日第三則被擋回報**：資安 coding session 被安全防護中途攔下（HN 53 分），官方訊息坦承防護故意設得寬鬆；使用者自述
- **[🏢] Cyber Mission 的 OSS Scanner 早期成果**：10 月上線至今 594 個開源專案加入，維護者修補 21,337 個掃描報告出的問題

#### 2026-12-22
- **[🌐] Opus 5.6 上市首日兩則被擋回報**：稽核自己網站的 XSS 弱點（HN 619 分）、家族史研究 5 小時內被擋 5 次（HN 453 分）；皆使用者自述
- **[🌐] Bryan Zhou 部落格拆解 12-18 原文用詞**；Tom's Guide（12-21）稱官方「偷偷降級」到舊模型，僅標題

#### 2026-12-19
- **[🌐] 大型語言模型研發限制引發反彈**：HN 推文 2,408 分、dumpclaude.com 上線（12-20）、媒體稱「Declaude」（12-21）
- **[🌐] 生醫博士後回報 Opus 5.5 拒寫生物相關程式碼**（HN 1,454 分）：與 12-18 政策是否同一機制未確認

#### 2026-12-18
- **[🏢] 官方發布〈Expanding our safeguards on AI research〉**：下一代 Opus 起擋大型語言模型研發工作，Fable 5.2 起已做訓練調整，內部研究模型不受限

#### 2026-12-09
- **[🏢] 使用政策禁止研發突破主流加密的新方法**：防護已上線 Opus 5.5／Fable 5.2／Mythos 5.2；12-11 科學家反駁、12-12 逾 200 人連署抗議（皆僅標題）

### 2026-11 時序

#### 2026-11-30
- **[🏢] 通過驗證的美國公部門資安團隊可在 AWS GovCloud（US）用 Mythos 5.2、Opus 5.5、Sonnet 5.5**

#### 2026-11-12
- **[🌐] GitHub #61889：通過 CVP 的使用者在 claude.ai 全新對話問無關資安的問題也被擋**：44 則留言，無維護者回覆

### 2026-10 時序

#### 2026-10-31
- **[🌐] HN 推文稱 Anthropic 封鎖「訓練更大模型」用途的使用者**：單方聲稱，查無官方說明

#### 2026-10-27
- **[🌐] Reddit：Opus 5.5 一般實作任務大量觸發「推理萃取」防護**：單一貼文；10-26 XDA 另報電視逆向工程被限制（僅標題）

#### 2026-10-09
- **[🏢] Cyber Mission 上線**：關鍵基礎設施防禦計畫（11 家創始夥伴）與開源漏洞免費掃描

#### 2026-10-06
- **[🏢] Cyber Verification Program 擴為三層**：Defense、Red Team、Specialized；10-08 媒體報導醫院可申請

### 2026-09 時序

#### 2026-09-18
- **[🏢] 生命科學驗證計畫（Beta）上線**：通過驗證的生醫專業人士適用較寬鬆的生物相關防護

### 2026-08 時序

#### 2026-08-12
- **[🌐] GitHub #84352：通過 CVP 的組織在 Claude Code 仍被資安防護擋下**：09-15 Reddit 個案、09-22 升至 199 則留言、10-19 升至 201 則；官方未回應
