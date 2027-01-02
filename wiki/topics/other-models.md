---
page: "topics/other-models"
kind: "topic"
status: "ongoing"
domain: "🤖 模型"
last_updated: "2027-01-02"
last_news_update: "2026-12-22"
status_main: "ongoing"
days_since_news: 11
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 11
inbound_links: 4
attribution_count: 0
attribution_last: null
top_source: null
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 別家模型：用不用得到、怎麼跟 Claude 並用

已經在用 Claude 的人看別家模型的入口：各家現役型號在哪裡選得到、怎麼並用或切過去。

**狀態：** ongoing
**領域：** 🤖 模型
**開始日期：** 2026-12-23
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-22
**蒐集邊界：** 本站以 Claude 為主，別家模型只收得到「與 Claude 一起被提到」的發布、定價與上架消息，另針對競品發布與定價補抓（每日至多 2 則）。各家的容量吃緊、地區限制與雲端平台上架情形多半收不到，查不到的地方一律寫「本站未查到」，不代表沒有。

> **被拒時換到別家**（2026-12-22）
> Claude Code 內建備援只換到 Claude 自家模型；要自動轉到別家，目前只有單一作者的社群外掛 unrefuse，導入前先自行評估。

---

## 摘要

**想知道「這個工作誰最強」，請看 [[topics/model-task-leaderboard]]；本頁不比強弱、不放分數與名次。** 本頁只回答排行榜答不了的兩件事：這款別家模型我用不用得到，以及怎麼跟 Claude 並用、Claude 被擋或掛掉時怎麼切過去。

| 你的情況 | 先知道這件事 | 往下看 |
|---|---|---|
| Claude 被擋或掛掉，先換誰 | Claude Code 內建的備援只會換到另一款 Claude，不會換到別家；要換別家得自己接 | [[#被擋或掛掉時怎麼切]] |
| 想同時接兩家 | 有四種接法，最省事的是用本來就能選多家模型的工具 | [[#怎麼同時接兩家]] |
| 想省錢，或要 Claude 沒有的能力 | 這是在比強弱與花費，看排行榜 | [[topics/model-task-leaderboard]] |

各家的價格變動與對 Claude 使用者的衝擊判讀，在 [[topics/competitor-landscape]]；本頁引用的別家事實多數出自那一頁，並標明查證日。

## OpenAI

**現在出到哪**
- 旗艦是 GPT-6.3 Astra，2026-12-11 發布，取代 11-17 的 GPT-6.2 Astra（OpenAI 官方，見 [[topics/competitor-landscape#雷達細節]]）。
- 牌價每百萬 token 輸入 $8／輸出 $40；單次輸入超過 27.2 萬 token 改收 $16／$60（Artificial Analysis 評測頁，2026-12-20 查證）。
- 較便宜的 Sol 線：GPT-6.2 Sol 於 11-17 發布，牌價本站未查到；再前一款 GPT-6.1 Sol 是 $2／$10（2026-10-17 查，以搜尋摘要讀取）。

**哪裡用得到**
- OpenAI API，以及自家的 ChatGPT 與 Codex。2026-12-14 起 ChatGPT 與 Codex 在 Plus、Pro、Business 方案共用一份用量（官方更新紀錄，2026-12-20 查證）。
- GitHub Copilot：GPT-6.3 Astra 於 12-11 同步正式開放（GitHub 官方更新紀錄）。
- 地區限制查得到一例：電腦操作功能 Skydive 首發不含歐洲經濟區、英國、瑞士（官方，2026-12-20 查證）。
- 本站未查到：Cursor、Bedrock／Vertex／Foundry、OpenRouter 是否已上 GPT-6.3；目前容量是否吃緊；有沒有可自架的開放權重。

**對用 Claude 的人意味著什麼**
- 牌價與 Fable 5.2 相同，但長輸入會跳到較高的那一級；把長 context 的工作切過去之前先算過。
- Claude Code 自 v2.1.277 起會讀 Codex 等工具採用的 `AGENTS.md`，兩邊可以共用一份專案指示；已有 `CLAUDE.md` 時預設只讀它，要兩份並讀需在 `/config` 調整（見 [[topics/official-community-gap]]，2026-12-19 查）。

## Google

**現在出到哪**
- 最新是 Gemini Helium，2026-12-18 發布：每百萬 token 輸入 $1.50／輸出 $7.50，context 100 萬 token（Google 官方，2026-12-20 查證）。
- 同一代還有 Neon（11 月中發布，$3／$15）、Hydrogen（11-12，$1 起）、Carbon（11-10 開放）；這三個價格出自 Simon Willison 轉述，官方牌價頁未查證。
- Carbon 上線價 $2／$10，12-01 起翻倍為 $4／$20（單一來源）；Argon 於 10-13 開放，官方牌價 $2／$10。細節見 [[topics/competitor-landscape#競品定價對照]]。

**哪裡用得到**
- Helium：Gemini API、AI Studio、Antigravity、Gemini app（Google 官方）；GitHub Copilot 於 12-18 正式開放（GitHub 官方更新紀錄，2026-12-19 日報）。
- Neon、Argon 也已在 GitHub Copilot 上架；OpenRouter 上有 Google 模型（2026-12-02 日報，OpenRouter 官方帳號公布的用量）。
- Gemini CLI 自 2026-06-18 起對免費／Pro／Ultra 帳號停用並併入 Antigravity CLI，個人開發者要改用付費 API key（2026-08-13 查，此後未回訪）。
- 企業版 Antigravity 走 Google Cloud 用多少付多少，不支援自帶 API key（2026-09-20 查證）。
- 本站未查到：Cursor 選單、容量與地區限制、有沒有可自架的開放權重。

**對用 Claude 的人意味著什麼**
- 型號多、價格動得快（Carbon 一個月內翻倍），切過去前查當天牌價，不要沿用舊數字。
- 想在 Claude Code 裡叫它當副手，社群有把 Antigravity CLI 接成子 agent 的外掛，路由規則未公開（見 [[topics/community-cost#2026-11]]，2026-11-17）。

## xAI

**現在出到哪**
- 本站最後記到的是 Grok 4.7，2026-09-21 出現在 GitHub Copilot（GitHub 官方更新紀錄）。之後有無新型號，本站未查到。
- 牌價：媒體稱每百萬 token 輸入 $2／輸出 $6、context 50 萬 token；xAI 官方頁 2026-11-14 連不上，未查證。

**哪裡用得到**
- GitHub Copilot（官方一手）。
- 本站未查到：自家 API 的開通條件、Cursor、雲端平台、OpenRouter、能否自架、容量與地區限制。

**對用 Claude 的人意味著什麼**
- 已經有 Copilot 的人不必另外申請就能在選單裡選到。若你的工作靠很長的 context，切過去前先確認它的實際上限。

## DeepSeek

**現在出到哪**
- 現役兩款：V4-Pro（2026-08-14 開放 API）與低價的 V4 Flash。2026-11-01 另發布自主寫程式的 agent，功能與開放範圍未見細節。
- 官方牌價（2026-09-20 查證，離峰、每百萬 token）：V4-Pro 輸入 $0.66／輸出 $1.98；V4 Flash $0.15／$0.60。出處見 [[topics/competitor-landscape#競品定價對照]]。

**哪裡用得到**
- 自家 API；OpenRouter（V4 Pro 於 2026-08-13 上線）。
- Cline 的選配月費包 ClinePass（$9.99／月）內含 DeepSeek 等 14 個開放權重模型（Cline 官方頁，2026-12-12 直讀）。
- 限制：尖峰時段價格加倍（週一至五 UTC 01:00–04:00、06:00–10:00，官方定價頁）。
- 本站未查到：哪幾款可下載自架與授權條款、Copilot 與 Cursor、雲端平台、地區限制。

**對用 Claude 的人意味著什麼**
- 社群最常拿它接例行工作：有工具讓 Claude Code 把任務交給本機的 DeepSeek 再把結果帶回（見 [[topics/community-cost#把雜活派給便宜／本地模型]]）。
- 它的開源工具 Harness 有一層相容 Claude Code 擴充的實驗功能（2026-10-04，Pandaily），是否進正式版未見報導。

## Alibaba（Qwen）

**現在出到哪**
- Qwen3.8-Max：2026-08-03 發布，權重免費開放，context 100 萬 token（2026-09-20 查證）。
- Qwen 4：2026-12 的日報已出現這個型號名，發布日、規格與牌價本站未查到。

**哪裡用得到**
- 自架：Qwen3.8-Max 的權重可從 Hugging Face、ModelScope 下載。
- ClinePass 內含 Qwen（Cline 官方頁，2026-12-12 直讀）。
- 本站未查到：官方 API 牌價、Copilot、Cursor、雲端平台、OpenRouter、地區限制。

**對用 Claude 的人意味著什麼**
- 它是「自己架」這條路的主要選項，但接進 Claude Code 不保證順：一篇實測用同一顆本機 Qwen 模型，別的工具 12 題全過，Claude Code 只過 7 題（2026-10-16，單篇，見 [[topics/community-tech-discussions]]）。

## Moonshot（Kimi）

**現在出到哪**
- Kimi K3.1 Pro：2026-10-23 上線 Kimi API，權重未開放。
- Kimi K3：2026-07-27 開放權重，官方規格 context 100 萬 token、能看圖。

**哪裡用得到**
- K3.1 Pro 只能走 Kimi API；K3 可下載自架；ClinePass 內含 Moonshot 的模型。
- 本站未查到：API 牌價、Copilot、Cursor、雲端平台、OpenRouter、容量與地區限制、K3 的授權條款。

**對用 Claude 的人意味著什麼**
- 有媒體整理過在 Claude Code 與 Codex 裡切換 K3.1 Pro 的設定與踩坑，但本站只讀到標題，內容未查證。
- 第三方實測稱 K3 速度慢約 4 倍；趕時間的工作不適合拿它當備援（見 [[topics/competitor-landscape#雷達細節]]）。

## Zhipu（GLM）

**現在出到哪**
- GLM-5.3，2026-08 起見於報導，主打資安與除錯。近 30 天本站沒有收到新消息。

**哪裡用得到**
- Cursor：官方文件把 GLM 5.3 列為可自行加入的開放權重模型，用量算在第三方額度（以搜尋摘要讀取，出處見 [[topics/competitor-landscape#對手雷達]] 表下說明）。
- 自家有免費的寫程式工具 ZCode（2026-07-06）；ClinePass 內含 Z.ai 的模型。
- 本站未查到：API 牌價、Copilot、雲端平台、OpenRouter、容量與地區限制。

**對用 Claude 的人意味著什麼**
- 用 Cursor 的人可以在同一個工具裡加選它，不必換工具。

## Meta（Muse）

**現在出到哪**
- Muse Wonder／Muse Wonder Full：2026-10-12 發布，主打法律、金融、健康類的 agent 任務。
- Muse Glimmer：2026-08-11 開放權重。寫程式的產品是 Muse Code，2026-09-01 結束測試期。

**哪裡用得到**
- Muse Code 用多少付多少：標準層每百萬 token $1.25／$4.25；另有 $0.10／$0.20 的便宜層，條件是資料可能被拿去訓練 Meta 的模型（媒體整理，2026-08-13 查證）。
- Muse Glimmer 可下載自架。
- 本站未查到：Copilot、Cursor、雲端平台、OpenRouter、容量與地區限制；Muse Wonder 的 API 牌價。

**對用 Claude 的人意味著什麼**
- 便宜層是拿資料換價格，公司的程式碼切過去之前先看清楚這一條。

## 還沒有足夠資料開一節的

- **Microsoft MAI Code 2**（2026-11-17）：只有廠商說法與媒體轉述，沒有官方牌價，哪裡選得到本站未查到。
- **Amazon Ergo 1.0**（2026-12-01）：開放權重的寫程式模型，主打低價；價格數字與上架通路本站未查到。
- 兩者的後續記在 [[topics/competitor-landscape#對手雷達]]。

## 怎麼同時接兩家

| 接法 | 怎麼做 | 本站看到的例子 |
|---|---|---|
| 用本來就多家的工具 | 在同一個選單裡換模型，不必自己接線 | GitHub Copilot（可選 Claude、GPT、Gemini、Grok）、Cursor、Cline、OpenCode |
| 兩個工具各開各的 | Claude Code 與別家的工具並排開，共用一份 `AGENTS.md` | 並排管理工具見 [[topics/community-interfaces#並行 session 管理工具]] |
| 讓 Claude 把工作交出去 | 在 Claude Code 裡裝外掛，把指定工作轉給別家模型再收回結果 | 見 [[topics/community-cost#把雜活派給便宜／本地模型]] |
| 把 Claude Code 指到別的端點 | 改連線位址，讓它連到轉接服務或本機模型 | Ollama、各種轉接服務，見 [[topics/community-cost#2026-12]] |

第四種要先知道官方的立場與會壞什麼（以下出自 Claude Code 官方文件，2026-12-23 讀）：

- **官方不支援。** 文件明寫 Anthropic 不支援透過任何轉接服務把 Claude Code 導向非 Claude 模型（[官方文件](https://code.claude.com/docs/en/llm-gateway)）。能跑不代表出問題有人管。
- **額度不再走訂閱。** 一旦設了轉接服務的憑證，請求就不算在 Pro／Max 的額度裡，改成按 token 向憑證的持有者計費。
- **Context 長度要自己報。** 遇到不認得的模型名稱，Claude Code 自 v2.1.323 起一律當作有 100 萬 token；別家模型比這小時要自己宣告真實大小，否則會送出超長的請求。
- **工具呼叫格式會對不上。** Claude Code 送的是 Anthropic 自家格式，並帶著新功能專用的欄位；上游格式不同時會直接回 400 錯誤（[相容性指南](https://code.claude.com/docs/en/llm-gateway-protocol)）。
- **可以關掉新功能換相容。** 設 `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1` 後不再送那些欄位，代價是 MCP 工具改成一開始全部載入，佔掉更多 context。
- **auto mode 會變保守。** 走轉接服務時，官方伺服器檢查不到的操作一律改成詢問或拒絕（v2.1.319 起，見 [[feature-radar]]）。

Ollama 自 v0.14 起相容 Anthropic 的格式，是目前接本機模型最直接的一條路，教學見 [[topics/community-cost#2026-11]]（2026-11-28，單篇教學，品質落差未量化）。

## 被擋或掛掉時怎麼切

- **內建備援只在 Claude 家內。** 模型過載或無法使用時，Claude Code 可依你設的備援清單（最多三款）改用另一款 Claude，只管當下這一回合（[官方文件](https://code.claude.com/docs/en/model-config)，2026-12-23 讀）。
- **被安全檢查擋下時也一樣。** 官方的做法是改用較舊的 Claude 重跑，例如 Opus 5.6 被判為資安內容時退到 Opus 4.8；不想自動換可在 `/config` 改成每次先問。細節見 [[topics/model-comparison]]。
- **要自動換到別家，目前只有社群工具。** 2026-12-22 出現的外掛 unrefuse 偵測到拒絕後讓你選別的模型重跑，也可設成自動；單一作者（見 [[topics/community-integrations#2026-12]]）。
  - 在 Claude Code 要等官方備援也被拒才跳提示，只能用 `/elsewhere` 把請求送給外部供應商，對方不帶工具回答（[README](https://github.com/day50-dev/unrefuse)，2026-12-27 查證）。
- **最穩的備援是事先裝好第二個工具。** 上表前兩種接法不碰 Claude Code 的連線設定，Claude 整個掛掉時仍然能用。
- **別家現在容量滿不滿，本站查不到。** 切過去前請直接看對方的狀態頁。

## 相關實體

- [[topics/model-task-leaderboard]] — 每類工作目前哪家模型最強，以及量出來的分數與每任務花費。
- [[topics/competitor-landscape]] — 別家的發布與價格變動、對用 Claude 的人衝擊多大。
- [[topics/model-comparison]] — Claude 自家幾款模型怎麼選。
- [[topics/community-cost]]、[[topics/community-integrations]]、[[topics/community-interfaces]] — 社群自製的轉接、分工與並排工具。
- [[entities/opencode]] — 可自選模型供應商的開源寫程式工具。

## 時序

- **2026-12-23**：建立本頁，把「別家模型用不用得到、怎麼並用」從競品頁與社群頁彙整到一處。
