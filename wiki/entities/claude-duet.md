---
page: "entities/claude-duet"
kind: "entity"
type: "product"
status: "active（脫離研究預覽、免候補名單，逾 150 國；Pro／Max／Ultra／Team 已內建，Enterprise 為 private beta；EEA／英國／瑞士暫不開放）"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-25"
last_news_update: "2026-12-22"
status_main: "active"
matrix_role: "產品"
days_since_news: 11
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 11
inbound_links: 7
attribution_count: 14
attribution_last: "2026-12-22"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Duet

**類型：** product
**狀態：** active（脫離研究預覽、免候補名單，逾 150 國；Pro／Max／Ultra／Team 已內建，Enterprise 為 private beta；EEA／英國／瑞士暫不開放）
**領域：** 🛠️ 工具/功能
**對照角色：** 產品（入口：獨立 app，iOS／Android／Mac 與網頁；誰起手：它自己判斷）
**別名：** Duet
**首次出現：** 2026-10-21
**最後更新：** 2026-12-25
**最後新聞更新：** 2026-12-22

由 [[entities/opus-5-5|Opus 5.5]] 驅動的主動式 agent，是一個獨立 app（官方 12-10 列 iOS、Android、Mac 與網頁）：攔截使用者未開口的待辦事項、在背景持續工作，只在需要使用者拍板時才打斷；2026-10-21 以研究預覽開放、美國 Pro／Max 候補名單制，2026-12-10 官方公告脫離研究預覽、結束候補名單（媒體報導開放逾 150 國；EEA、英國、瑞士除外）。

> **最新動態**（2026-12-22）
> 官方新增可在設定裡指定 Duet 用哪個模型、哪個 effort 等級，Pro／Max／Ultra／Team（視組織設定）皆可用（[官方公告](https://claude.com/changelog/choose-claude-duet-model-on-more-plans)，12-21）。

---

## 現況

官方 2026-10-21 開放 Claude Duet 研究預覽，2026-12-10 [官方公告](https://claude.com/changelog/claude-duet-out-of-research-preview)脫離研究預覽、免候補名單，EEA、英國、瑞士暫不開放（官方稱正在努力支援）；媒體報導開放超過 150 個國家（The Decoder、SiliconANGLE、TechRadar 等同日報導）；TechRadar 並提到部分使用者不滿它是獨立 app，沒有整合進既有 Claude 介面。產品頁文案主打「主動式判斷」（Built for judgment）：先攔截使用者尚未開口的待辦事項、持續在背景工作，只在需要使用者拍板時才打斷，由 Opus 5.5 驅動。

**在哪裡用、跟 Claude app 什麼關係（2026-10-23 產品頁、2026-12-10 官方公告查證）：** 10-23 產品頁寫明「Claude Duet is a standalone app for iOS and Android」；12-10 [官方公告](https://claude.com/changelog/claude-duet-out-of-research-preview)改列 iOS、Android、Mac 與網頁皆可用，未提及 Windows 桌面版。它沿用使用者既有的 Claude 帳號——Claude app 的記憶、skills 與已連接的 app 從第一則訊息就帶著，所有往來收在同一條對話串，可用文字或語音。產品頁對兩者的區分是：Claude app 等你開對話，Duet 主動來找你。官方稱可接 6,000 個以上的 connectors 與 plugins（頁面示意 Gmail、Google Calendar、Slack、Google Drive、Stripe、Shopify、QuickBooks、HubSpot、Notion、Microsoft 365）。

**現在能不能用：**

| 方案／地區 | 狀態 |
|---|---|
| Pro／Max／Ultra | **脫離研究預覽，免候補名單**（[官方公告](https://claude.com/changelog/claude-duet-out-of-research-preview)，12-10；原入口「Join the waitlist」已撤除） |
| **Team**（12-10 新增） | 已內建，用量算在同一份方案額度裡，非額外加購（[定價頁](https://claude.com/pricing)，2026-12-10）；12-17 起預設開啟，擁有者可提前開或維持關閉（[官方公告](https://claude.com/changelog/claude-duet-out-of-research-preview)） |
| Enterprise | private beta，要洽業務申請（[官方方案頁](https://claude.com/pricing)，2026-12-25 查證） |
| Free | 不含（[官方方案頁](https://claude.com/pricing)，2026-12-25 查證） |
| EEA、英國、瑞士 | 暫不開放，官方稱正在努力支援（[官方公告](https://claude.com/changelog/claude-duet-out-of-research-preview)，12-10） |
| 其他地區 | 能不能用看帳單國家（[官方方案頁](https://claude.com/pricing)，2026-12-25 查證） |

## 核心功能

- **主動攔截待辦**：官方文案稱會主動理解「什麼需要你注意」，不需使用者先下指令起手。
- **背景持續工作**：使用者離線期間任務持續執行。
- **只在需要時打斷**：每天早上主動簡報並草擬下一步，之後保持安靜，直到工作完成或需要使用者決定時才傳訊息。
- **敏感操作先問**：發送訊息、付款這類動作會先徵詢使用者（產品頁原文：「asks you before sensitive operations like sending messages or paying」）。
- **驅動模型**：Opus 5.5。
- **可自選模型與 effort 等級**（[官方公告](https://claude.com/changelog/choose-claude-duet-model-on-more-plans)，2026-12-21）：在設定裡指定 Duet 用哪個模型、哪個 effort 等級，選擇套用到該帳號的對話與任務；Pro／Max／Ultra 皆可用，Team 視組織設定開放。

> 官方產品頁（2026-10-23 查證）仍未說明：通知走推播還是其他管道，以及與 Cowork 的任務分工；查到後補充。Duet 的防護機制報導（10-26）歸在 [[topics/ai-agent-safety-cyber]] 的官方防護條目，與 Auto 模式等其他 agent 防護並看，總覽見 [[topics/ai-agent-safety]]。

- **防護設計**（[官方安全頁](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)，2026-10-23 發布，查證 2026-11-14；Help Net Security 10-26 的報導與此頁內容一致）：
  - **核可門檻**：發訊息、付款、刪除前，先列出動作、目的地與內容（含每位收件人）等使用者核可。
  - **獨立檢查器**：每個動作旁有一道「在做事的模型之外」運行的自動檢查，網頁藏的指令改不了它的判定。
  - **明列禁止**：交易證券、帳戶間轉帳等，即使使用者核可也不做。
  - **敏感資料分類器**：外送訊息逐則檢查；「絕不分享」層（憑證、完整卡號／帳號、身分證件號）即使使用者要求也不給，健康與財務等其他私人資料須明確同意；官方註明檢查可能漏判或誤判。
  - **憑證隔離**：Duet 看不到密碼、瀏覽器 cookie 與已連 app 的登入 token；瀏覽器跑在獨立雲端 VM，只能用固定指令集。
  - 官方並稱漏洞可走 HackerOne 的懸賞計畫回報。

## 相關議題

- [[entities/claude-code]]——同屬 Anthropic agent 產品線，OrcaRouter 2026-10-22 評論兩者「同一模型，對『完成』定義不同」（單一媒體觀點，未見官方比較文件）
- [[entities/cowork]]——另一條官方圖形化任務委派產品線，兩者定位差異官方未公開說明
- [[topics/anthropic-agent-stack]]——官方 agent 積木總覽

## 參考來源

- [官方產品頁](https://claude.com/product/claude-duet)（2026-10-21；2026-10-23 再查證介面、候補名單與方案）
- [官方公告：Claude Duet is out of research preview](https://claude.com/changelog/claude-duet-out-of-research-preview)（2026-12-10；2026-12-20 查證平台、不開放地區與 Team 預設開啟）
- [Reuters（經 Google News）](https://news.google.com/rss/articles/CBMikwFBVV95cUxNRFhacjJyXzZ6ZzNUdkptUDkwRHFyV2pxSXhOc2JucmxQdDJFQ09WZ05DamcxS1NvNUx1b0cyR05DM1U3SzgwdXpvQlhaajl2dHNlVTVlYml2LVhLVENGaWtDbkdMWjFNVkdPMDRTWWFubXJsYkFZQ19peDBLMUI2cXF4cU1hN2lrU2FuZi1wSTRndFU?oc=5)（2026-10-21）
- [The Decoder（經 Google News）](https://news.google.com/rss/articles/CBMisgFBVV95cUxQSFM4NXp2MEMzQUZ3c3NZSGVsYTIzN2NjODJaZkhrV19TVlRFejZhaWNENWFYWmgtTUlFcHpWTUNjXy04dU9PNmJQU25yTnVzR2h3Q2Jqa2FnZkxRRWVnOVB0eUx2UVBHcGhpZzZWeVdpdS1qZmRkdzNOSXZOX1Y0TUxHLVJ4VGtTWm1XVzBOdnhWWHBiOG9kMXZLUV84TlFyX1Z4dXIzVmdfLXNFYW9tTnpR?oc=5)（2026-12-10）
- [SiliconANGLE（經 Google News）](https://news.google.com/rss/articles/CBMiwgFBVV95cUxNRUpicm45Qkg3cnFhWmViU0lGMUg3THhhY1lQY20zUVBjRUNuc0wyTTJEX2ZtQkJraFJfU1ltZy1CU3RZZm1wMjR0X0dndWF4UEw0X0hmOHMwYWtGRVZKNmdYSmdsUmI5X3pRMmpqdXhnSEMzUk5LVFBfSjl1WjBSTzF1angySFBSMms4UER4V2xTeTZ0ZzVvU1BaUEl2cnpkS3ZweXZqQ0p3M2k3Qk5QdzJWS2tIUUdRejhZM05DS2pvZw?oc=5)（2026-12-10）
- [TechRadar（經 Google News）](https://news.google.com/rss/articles/CBMiiwJBVV95cUxQRGp2VHQ0eFlRUkYxSFpMTjBySDZvTExaanlzekFNWF9Ua2ZvaFF4UlpzOGVieThPQVMxWi1GbzIwZGU2ZDJEZDdrNDliS1dMNlBHVmJBRjZWaWJsNGJwZVR0dXNXNzd2c2JWWXV4Q3ZqVkswS2JTOFZuYS1mbC1HUEcyOFE5REs3M3lvdnlWNWxqOFRVMXdxU3ZBcTdrVHk5WnpWaGZPWGtKRXFkZzRZQm5hVURYdmpxV2s2TFp6WUF3YjNNTVlhY1RfOThHcUdnQ3ZKTGdVR3U0cUNXR3AxSURUUWJEYUtxYUYwVWNIT0tCMk9VWDdYVzJ4UTVWMVk2aWF1UEpFaHlreVk?oc=5)（2026-12-11，報導使用者不滿獨立 app）

## 歷史記錄

| 日期 | 事件 |
|---|---|
| 2026-12-21 | [官方公告](https://claude.com/changelog/choose-claude-duet-model-on-more-plans)新增可自選模型與 effort 等級，套用到該帳號的對話與任務；Pro／Max／Ultra 皆可用，Team 視組織設定開放。 |
| 2026-10-21 | 官方開放研究預覽，Opus 5.5 驅動，僅美國 Pro／Max 方案可用；Reuters、TechCrunch、VentureBeat、CNBC、The New York Times、The Verge 等多家媒體同日跟進報導。 |
| 2026-10-23 | 官方產品頁查證：獨立 app（iOS／Android，電腦走 claude.ai），取得方式為候補名單，Team／Enterprise 尚未納入。 |
| 2026-12-10 | 官方定價頁新增 Duet 區塊：Pro／Max／Ultra／Team 方案內建（新增 Team），用量算在同一份方案額度裡；Enterprise 未列入。 |
| 2026-12-10 | 官方結束候補名單，開放逾 150 個國家使用；The Decoder、SiliconANGLE、TechRadar 同日報導，TechRadar 指部分使用者不滿獨立 app 未整合既有 Claude 介面。 |
| 2026-12-10 | [官方公告](https://claude.com/changelog/claude-duet-out-of-research-preview)脫離研究預覽：免候補名單，iOS、Android、Mac 與網頁皆可用；EEA、英國、瑞士暫不開放；Team 方案 12-17 起預設開啟。 |
