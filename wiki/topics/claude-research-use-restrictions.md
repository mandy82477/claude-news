---
page: "topics/claude-research-use-restrictions"
kind: "topic"
status: "ongoing"
domain: "🏛️ 政策/安全"
last_updated: "2026-12-23"
last_news_update: "2026-12-23"
status_main: "ongoing"
days_since_news: 0
parent: "topics/recursive-self-improvement"
children: "[]"
page_role: "child"
days_since_news_subtree: 0
inbound_links: 16
attribution_count: 16
attribution_last: "2026-12-23"
top_source: "google-news"
pending_count: 5
pending_overdue: 0
pending_next_review: "2027-01-02"
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude 用於 AI 研究的限制

Anthropic 限制拿 Claude 做大型語言模型研發的政策：擋什麼、誰被波及、外界怎麼反應。

**狀態：** ongoing
**領域：** 🏛️ 政策/安全
**上層：** [[topics/recursive-self-improvement]]
**別名：** Expanding our safeguards on AI research, pretraining research block
**開始日期：** 2026-12-18
**最後更新：** 2026-12-23
**最後新聞更新：** 2026-12-23

> **「Declaude」反彈延燒至第三方部落格分析**（2026-12-23）
> Bryan Zhou 部落格拆解 12-18 原文用詞，稱官方實際上是在保留自己對外界的研發優勢；Opus 5.6／Sonnet 5.6「偷偷降級」爭議仍待官方回應。
---

## 目前結論

截至 2026-12-22，依官方原文與反應：

- **擋什麼**：從下一代 Opus 起，LLM 的預訓練資料、tokenizer、模型架構、optimizer 與 scaling 工作一律擋，不分模型大小、所有使用者預設適用；非 LLM 的機器學習不擋。
- **兩層機制**：請求層的攔截看得到，被擋會退回較早模型；模型層的訓練調整自 Fable 5.2 起已在，限制模型學到什麼，不由特定請求觸發。
- **已看到的影響**：最具體的一則是生醫博士後回報 Opus 5.5 拒寫生物相關程式碼，但它與本政策是否同一套機制未確認；12-22 Tom's Guide 另稱官方「偷偷降級」到舊模型，與既有退回機制是否同一事未見報導。
- **還沒答案**：下一代 Opus 何時上線、被誤擋的人有沒有申訴或豁免管道，官方原文都沒寫。

---

## 官方範圍：擋什麼、不擋什麼

來源：[Anthropic〈Expanding our safeguards on AI research〉](https://www.anthropic.com/news/expanding-safeguards-ai-research)，2026-12-18，共同創辦人兼 Responsible Scaling Officer Sam McCandlish 署名（2026-12-20 讀原文）。本節只寫原文有的內容。

### 請求層的攔截（下一代 Opus 起）

- **擋的範圍**：LLM 預訓練資料、tokenizer、模型架構、optimizer 與 scaling 相關工作，不分模型大小；官方稱這幾塊風險最高，所以從這裡開始。
- **適用對象**：所有使用者預設適用；官方理由是常分不出請求背後是誰，且這類演算法突破擴散很快。
- **不擋的**：非 LLM 模型的程式與機器學習工作，原文舉金融模型、推薦系統、防詐工具為例。
- **這一版先不擋**：多數強化學習（RL）與 kernel 工作；官方預期之後的模型會加更多攔截，可能包含 RL。
- **擋了會怎樣**：攔截對使用者可見；官方 App 會自動退回較早的 Claude 模型，API 開發者可選擇開啟這種退回。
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

---

## 已看到的影響

- **生醫博士後回報 Opus 5.5 拒寫「生物相關」程式碼**（[Tell HN](https://news.ycombinator.com/item?id=50968353)，12-19，1,454 分）：團隊用深度學習分析人類血球細胞資料，透過「Claude For Science」折扣方案用 Claude 寫程式原本順利，近期 Opus 5.5 開始拒絕這類常規程式碼。
- **這和本政策是不是同一套機制：未確認。** 官方公告擋的是 LLM 研發、從「下一代」Opus 起；這則回報的是現行 Opus 5.5 與生物資料分析，貼文未說明觸發規則，官方也未回應。
- ❓ **待查證**（標 2026-12-20｜查 Tell HN、biology-adjacent｜複 2027-01-03）｜**拒答機制是否即本政策**：原文未說明觸發拒答的具體規則，與官方公告的攔截範圍是否同一機制未見報導

---

## 反彈與還沒答案的問題

### 反彈（12-19～12-22）

- **HN 熱議推文**（[mark_k](https://twitter.com/mark_k/status/2134189805395120497)，12-19，HN 2,408 分）：稱 Anthropic「正成為科學自由最大威脅之一」；討論串有人引 1501 年教宗管制印刷術的話作類比。
- **抵制網站 [dumpclaude.com](https://dumpclaude.com/)**（12-20，HN 259 分）：即時統計使用者自報的取消訂閱數與年金額，並列出「內部模型不受限」等主張；數字為自報、未經第三方查證。
  - ❓ **待查證**（標 2026-12-20｜查 dumpclaude.com、取消訂閱｜複 2027-01-03）｜**取消訂閱規模是否可查證**：使用者自報的即時統計，無第三方或官方數字可對照
- **媒體（皆僅標題，12-19）**：[TechCrunch](https://news.google.com/rss/articles/CBMisgFBVV95cUxQU25qRGVRVTF4UnVEQ3FiR1h4U2NiUmxLNkRyTkdjZ3I1SWhhb3NCTHk2UGQ4WDBSR1VUb28yc3c2VkwxUUhZWGwzTERrb3N1RmpXODhkSi1fanpMQnhPX25LeXI5czhKM3A3MkEyRHBJamNneHY4SUtvZEpGMUlOU3hFbDdOVlFsZEV3X2JycHdOeUpYTzh3a2dtZHhIa1hHb1BLNjVtaWZIaENJZlhsZjZn?oc=5) 追問限制是為安全還是為「削弱」對手；[Business Insider](https://news.google.com/rss/articles/CBMirgFBVV95cUxPNzdBSzRhRnZySV9tODROTFFYWm5BZHAzR2FfZU1wNlJoZm1uV3RRd1ZWcEw0TF9wYVBPT2hjbGl0WDJlSXo1RGpMaUFGcm1fblEyLVptWGFKUmU1Y2ppZHBjbnFnaWlzdHBUWlhrMUhVNWx4MGI3bkdnT0NWWEdLc0FEWFJFZnN4YWxDZU5ZcEZIcEVqZ0FHLUNPT0tUdkduY2ZVN25yNS1jUmdlT2c?oc=5) 稱科技圈新一波反彈；[The Information](https://news.google.com/rss/articles/CBMiqgFBVV95cUxOQVhxSV9ObDFEa3F5My1Wa0NZYmdXa3FUZHJKRWtZY3lWWFp2YlJKUHhWc3dCakJyZ0ZGaVhkT05QMG5MUjA4azYxRHF5ZC1oR0lHTGl4d0NBY2FBV0FRUzRMelJ6Qzh1LUFFVUtPQlJvcGkyQVBtbkVjUGkyZjdvY3VXeGdhMGhSUlkzUEl0TDFlMGRNQ05fTUdhVkJ0d3Z5WTRRWnVDZUZXUQ?oc=5) 稱研究者受挫；[Interconnects AI](https://news.google.com/rss/articles/CBMic0FVX3lxTE9XcDBUWkVCTjE1NXoyRjZYTjdnak44NURzUk8yNVRCMzhvbUF0YzYwRnJ2RkFyRmVpdUY4VW5yMWF0VTZ0aktGRm41YjlTN2VCb3N1NmgyX3U1RXluS3VsUG96NGgxd2FvdzVJamRqN08tSTA?oc=5) 稱此舉反而會加速提高 AI 風險。
- **[jacob.gold 部落格](https://jacob.gold/posts/dont-let-fear-drive-us-into-a-government-enforced-ai-oligopoly/)**（HN 22 分，12-19）：稱不該讓恐懼把產業推向「政府強制的 AI 寡頭」，並點出 Anthropic 自承無法可靠保護模型權重。
- **[Ask HN：怎麼幫開源模型](https://news.ycombinator.com/item?id=50960937)**（220 分，12-19）：留言建議改研究訓練與推論效率，也有人指出這類成果多半同樣嘉惠閉源模型。
- **[[entities/jensen-huang|Jensen Huang]]**（[Crypto Briefing](https://news.google.com/rss/articles/CBMif0FVX3lxTE9KbmhmZzJoZ2lCXzJjOGlkc2ZkeFE0V2d0Q2xfeXZvaENWYUdGdjJ4NUJLdy12YUU5QVAxMVhtMms2bjBGLVRreXhPMVFvRG1HQkpKTkpNS2VERkM5WTBCR0JxaGE1cHRKX2pkOVNLeVEyQm5LZHRlMnIzYTE0dWc?oc=5)，12-20，僅標題）：報導稱他公開反對限制 AI 研究；完整發言未附。
- **12-21，反彈被稱為「Declaude」**：[Forbes](https://news.google.com/rss/articles/CBMizwFBVV95cUxPUnRjUC1HNFAteHdKT3ZRcENKN1JHOHhGNG9acjh6ZDNmN184MF9Pb3pETVR6MjFVQ0tYZUJCSW56cDEwQXFoNlYxN292aE9WVFJYTUpWa1N3SHd6RkkwWlVheWNjTC1hQm5MSXRaaHhxUXlNQlBycHFUVTBrNDRieWJtM2YyZ0lvTVAxNVRjdTgxSjhkMlhvMmlEdHdGdWhJV2U3bWVlbVljOTgyU1BMR3k0Vlo2ZXlKVndzRmlld0taZU1peTNXZkdWMDlvcnM?oc=5) 與 [Cybernews](https://news.google.com/rss/articles/CBMiaEFVX3lxTE1mUnFhcDl5T0VRU2t3NGcyMW1oZTRXcldnOWVfMUNwSmZMcTRzVnRxeEgyUUdQdUU4OEJkOWZ2N0dVcmNoRWJHTHpOZlhuZzVNWVEyQkRXdkRDYWU3WFB2eDI2ODlQSVVm?oc=5) 稱取消訂閱運動已有此名；[Forbes](https://news.google.com/rss/articles/CBMivwFBVV95cUxQdXVuQTR4QjBlMmxCTHZfZVhrcWswdGVPTHZLUlhIYmJ1VUtVdjRsQXYtcWRPUVlOM19UelFweG5HV1BVemxYYmVIZHdjLUI0SjNUTm5jTzlqYkc4Sk9sTGdGczI0dTFIUk5hWXNlaWgzcHUwSjNuSzBfTW5jYVRSbUNWdFVfVnFaTnFTMUlibGdlZUNmMmxtemEyNmktNlUtcXExcUx6MEdRWFBlWFBkS1BSSkRIbnlOSnlnajFoaw?oc=5) 另稱保護範圍關乎公司 $2 兆估值（皆僅標題）。
- [Business Insider](https://news.google.com/rss/articles/CBMiuwFBVV95cUxNZWJNS3F5UUFuQTR0NkxEV3BhVllia0FuYW9yRG5UYWltZlhrMlpHNWJGa0VZOUpCOXBTcURVMkRnREE3WEVmaTBKVElYZjVpSXNseE9NYnh4QU1ZQTBuaU9zdl9vZWpjQW1qaVB6TkZOcDVBaVRRS0VZTEdBWE1TT3pZdi1aODNpN1djQVBHQVF4SDdJa3d3VFVuakl2OVRWTGdPaGNNNjAxZmNvaDVsbzEwd21fY2xUU1Zz?oc=5)（2 來源）剖析社群堅持抵制的原因；[BeInCrypto](https://news.google.com/rss/articles/CBMic0FVX3lxTE5hMXFHcGxDeDk0MXNrRjNoZERXckJJM2VpQjFDRnVSQXlCVVZFT01VYzVHN2k4MTRiNGVQdUJaRTk1MHU2WUtEa01adEphV0YyQjBZOGlUOVJzSmU1d3pjVTk0clVROXRZN1RxNmhXZDFmWVk?oc=5) 稱新規則招致「AI 偽善」指控（皆僅標題）。
- [The Neuron](https://news.google.com/rss/articles/CBMijgFBVV95cUxOaGVSUXVrQlVFQl9SeXFPcjlMblI5ODRxNk4wRU9fQXhmNlRSQWQwSG9PUl9sQ1pQaEM5cGU5U2I0Q3NWM2ltOVpKbHB2dks3NUhNY1lEcEpSQTNZS3hSWFRPUWkxelBYc2ZjS0lIUGM4c1F4bHZ5X3ZfZHZaYU9ZOHc1U2pOeFVmZ3VvanlB?oc=5) 稱限制只擋「替別人」訓練模型的協助；[Times of India](https://news.google.com/rss/articles/CBMizwJBVV95cUxORTRXeHVxZGRnWWNYNG14MmdBaWlfRlJ4WC1VckYzRDJTOXlvOWJJZDZicXJvdU14cnZFUGViamJocms5NTBDc2thUFNrSmdKQ1hsWFljdXN0N3JYRDVBdi1HY2xma2E2OWlwc243WURMdW01dDdFWGZjVlh1emp5OHRFUjU2X3pSbzRlZFBDdU5iQ2RhaHBLTERhRGEzTVgwMUJJcnZraVFmX3QwRzg0SklnaTFPTFlldHk5dkhHOWxzUHpxcTNFRU1zOGlHVUJkcXpyOVAxTzJ4NEFLRFRFVVVYNzFQazNCRlNxdEMySDdJR3Q3VHk1cnB5WHdEdkc0LWNMY2lhOEdlblo1NVY3T0dpTnAzYVE1Zk52ZTlzeGFPTmRvMGphOVVJZkJZdVc4UVVJNk9UVnltRTRvOGFnUFRieXREN2laTFJBNkgySdIB1AJBVV95cUxQWE9FeGFkX2J1ZXljRzRIMThCY3I5THpmcXE1X053U1lMa2lDMnhrMmVSQnFLRTBodHNfYUFHamM5ckxuODZ0XzRXcWFodkI2aFZvS1RUa1RVZ25BVGNBcm5aN3hGSzk0TzVNMFpIaXFQSXI2ZU5wdnNybDdfR0dheG9DakdJNTAxbWpBZTJacEp4ZFd0SEt3dHlzLW5JTkd6QmZBdzE1VnViOE5pUlk4c3gxSGpxb1Jjc0V4ZnZFdXJvUFdncGRNVGdTVk5raGJya3F0YVZodXNZeUNHVU9pUUc4ZTM0bmljZTVhZW5keW5JaEpFaHVjcnRmckp6SzlqZDRuWlpkaE0zZFRadDl4dUFmZ3lnXy1wY1B2aE42V3FSc2RZazJJcHFpaC1NcTJwalk1VnhBU1NVUFVuVUJmY3VvVW9NZ3ZNcXgwcTlDZk9XdTFD?oc=5) 稱官方對受影響研究者顯示的訊息含「demote Claude for you」字句（皆僅標題）。
- [Inven Global](https://news.google.com/rss/articles/CBMitwFBVV95cUxONGFMMjlDQjM0MFE0QktJMHZnZzNfUkJzZ2o1Ynp0N2VHX2I2bFhYeThRZXBGTVRiT3dEcDV3cGtVQUltRnJKc01NZFM1Mmo0d2s5V0dwS3pZVm9BODlpV1JLNXpxWkhZOS15VjNlUnBjVG9mUTVKSkJKNjk0MWtFTFlmX0tSODdZRU53MEluRmx2Wk52RF9CbmlCZ3FDb0FCdEstbkRRZnZwVE9senEybUNFQjMxRUU?oc=5) 追問 Anthropic 具體顧慮為何（僅標題）；上述皆無新增具體事實，均未見官方回應。
- **12-21～22，Opus 5.6／Sonnet 5.6 正式發布，多家媒體把反彈與新模型上市綁在一起**：Reuters、Mashable 稱新模型「安全防護更嚴格」；The Verge 稱發布伴隨對 AI 研究限制的爭議，Bloomberg 稱限制爭議之後才發布新模型；四則均僅標題可用，是否為同一套防護機制或另有新增限制均未見報導。
- **12-21，Tom's Guide：反彈延燒至 Opus 5.6 限制，並指控官方「偷偷降級」到舊模型**：報導稱用戶抱怨 Opus 5.6 的使用限制，並指控部分請求未告知使用者即轉交較舊模型；「降級」說法與既有官方訊息「demote Claude for you」字句（見上方 Times of India 條）是否同一機制未見報導細節，僅標題可用。
  - ❓ **待查證**（標 2026-12-22｜查 Tom's Guide、deClaude｜複 2027-01-05）｜**「偷偷降級」與 demote Claude for you 訊息是否同一機制**：Tom's Guide 僅標題可用，具體被降級的請求類型、是否告知使用者與和既有降級訊息的關係均未見報導
- **[shovelssignals.beehiiv.com（Bryan Zhou）](https://shovelssignals.beehiiv.com/p/everyone-can-use-it-except-anthropic)**（HN 15 分，12-22）：拆解 12-18 原文用詞，稱官方實際意思是「所有人都能做 AI 研究，除了想贏過 Anthropic 的人」；個人部落格分析，非官方回應，未見新增具體事實。
- 外界對 Anthropic 減速路線的更廣泛批評（動機質疑、離職示警）見 [[topics/rsi-warnings-reactions]]。

### 還沒答案的問題

- **下一代 Opus 何時上線**：原文只說「從下一代 Opus 起」，沒給日期；被擋時退回的「較早模型」是哪一版也未載。
  - ❓ **待查證**（標 2026-12-19｜查 Expanding our safeguards、pretraining research｜複 2027-01-02）｜**下一代 Opus 上線日與攔截判定細節**：12-18 原文已列範圍，但未載下一代 Opus 上線日、如何判定請求屬 LLM 研發、退回哪一版模型
- **有沒有申訴或豁免管道**：原文只說會退回較早模型、正在提高準確度，沒提申訴、白名單或研究機構豁免。
  - ❓ **待查證**（標 2026-12-20｜查 [[topics/claude-research-use-restrictions]]、Expanding our safeguards、申訴管道｜複 2027-01-03）｜**誤擋的申訴或豁免管道**：官方原文未提，媒體報導亦僅標題層級

---

## 相關實體

- [[topics/recursive-self-improvement]]（上層：AI 遞歸自我改進）
- [[topics/rsi-company-disclosures]]（公司端揭露：預訓練延後、RSP 門檻）
- [[topics/rsi-warnings-reactions]]（外界示警與批評）
- [[entities/opus-5-5]]（官方設定的能力上限參照）
- [[entities/jensen-huang]]

## 時序

### 2026-12 時序

#### 2026-12-22
- **[新增，單一來源，僅標題] Bryan Zhou 部落格：拆解 12-18 原文用詞，稱官方實際意思是保留自己對外界的研發優勢**：個人分析，非官方回應，詳見「反彈與還沒答案的問題」
- **[新增，僅標題] Tom's Guide：反彈延燒至 Opus 5.6 限制，指控官方「偷偷降級」到舊模型**：與既有「demote Claude for you」訊息是否同一機制未見報導，詳見「反彈與還沒答案的問題」
- **[新增，僅標題] Reuters／Mashable／The Verge／Bloomberg：Opus 5.6、Sonnet 5.6 正式發布，報導把安全防護與限制爭議綁在一起**：四則均僅標題可用，詳見「反彈與還沒答案的問題」

#### 2026-12-21
- **[🌐] 反彈被命名為「Declaude」**：Forbes、Cybernews 等多源跟進（皆僅標題），新增事實有限，詳見「反彈與還沒答案的問題」

#### 2026-12-20
- **[🌐] 反彈升至最大**：HN 推文 2,408 分稱 Anthropic 威脅科學自由，dumpclaude.com 上線；Crypto Briefing 稱黃仁勳反對限制 AI 研究（僅標題）
- **[🌐] 生醫博士後回報 Opus 5.5 拒寫生物相關程式碼**（HN 1,454 分）：與本政策是否同一機制未確認

#### 2026-12-19
- **[🌐] 社群與媒體首日反應**：Ask HN 討論如何改幫開源模型（220 分）；TechCrunch、Business Insider、The Information、Interconnects AI 跟進（皆僅標題）

#### 2026-12-18
- **[🏢] 官方發布〈Expanding our safeguards on AI research〉**：下一代 Opus 起擋 LLM 研發工作，Fable 5.2 起已做訓練調整，內部研究模型不受限
