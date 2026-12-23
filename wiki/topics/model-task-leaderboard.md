---
page: "topics/model-task-leaderboard"
kind: "topic"
status: "ongoing"
domain: "🤖 模型"
last_updated: "2026-12-23"
last_news_update: "2026-08-05"
update_freq: "🗓️ 週更（每週抓取一次外部榜單快照；更新日期停留數天屬正常節奏）"
status_main: "ongoing"
days_since_news: 140
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 140
inbound_links: 28
attribution_count: 0
attribution_last: null
top_source: null
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: "本頁吃外部榜單而非新聞，週更規則明文不動「最後新聞更新」，以天數判停滯對它恆為真"
signal: "🗓️ 非新聞驅動"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 任務 × 跨家模型領先者週快照

**狀態：** ongoing
**領域：** 🤖 模型
**更新頻率：** 🗓️ 週更（每週抓取一次外部榜單快照；更新日期停留數天屬正常節奏）
**新鮮度豁免：** 本頁吃外部榜單而非新聞，週更規則明文不動「最後新聞更新」，以天數判停滯對它恆為真
**開始日期：** 2026-08-05
**最後更新：** 2026-12-23
**最後新聞更新：** 2026-08-05
**蒐集邊界：** 每週抓取 12 個公開活榜單的領先者，抓不到的榜會在「本週註記」寫明；只涵蓋**模型**層排名，Codex CLI、OpenCode 這類工具（harness）不在榜上。帶跑分數字的第三方對照評測不在每週抓取範圍，只有日報收到、且查證過的才寫進「綜合指數與頭對頭」，所以那一節一定不完整。

> **本週快照重點**（2026-12-20）
> GPT-6.3 Astra 這週也拿下寫文案、聊天榜的第一名，做網頁榜的領先同時拉大；Claude Opus 5.5 與 Fable 5.2 在做網頁榜仍是第二、三名。影片榜前三名全換、音樂榜首位換成 Mureka V9.6，其餘各榜變動很小。

## 摘要

**跨家模型的「誰強」到這一頁為止；跨工具（Codex CLI、OpenCode 這類 harness）本站目前答不了，原因見下方第一點**——本頁回答「做某類任務，目前哪家模型最強？」，按任務類型列出各活榜單的本週領先者快照，涵蓋跨家模型（OpenAI、Google、開源等）與非文字生成（畫圖、影片、語音）。每列標資料日期；即時精確數字請點榜單連結（活榜單永遠最新，本頁只是每週速讀），各榜怎麼算分見下方評比方式索引。

**現在的答案，先說清楚：** 沒有單一答案。最近一次帶數字的跨家對照是 2026-12-20 查證的 Artificial Analysis 評測：GPT-6.3 Astra 的綜合指數 64 分，Fable 5.2 是 65 分，但每任務花費約為 Fable 5.2 的四分之一；Opus 5.6 在 2026-12-21 上線時登上同一指數第一名。數字與出處見下方「綜合指數與頭對頭」，這對你的帳單代表什麼見 [[topics/competitor-landscape#硬答案]]。Claude 家內選型與換模型的實付差額見 [[topics/model-comparison]]。

- **本頁量的是模型，不是工具**：讀者常問的 Codex CLI、OpenCode 是 harness（工具），本表列不到它們；換一個工具，同一個模型的分數就會變。
- **Codex CLI 跑什麼模型**：預設依登入方式而異——ChatGPT 登入 `gpt-5.2-codex`；API key 登入 macOS／Linux `gpt-5-codex`、Windows `gpt-5`；2026-09-03 起官方將 `GPT-6-Astra` 列新建議預設（各帳號進度不一）（[OpenAI 文件](https://developers.openai.com/codex/models)，查證 2026-09-20）
- **OpenCode 跑什麼模型**：官方未內建固定預設模型，須自行在 `opencode.json` 設定 `model`／`small_model`（格式 `provider/model_id`）；官方範例僅示範用途，不代表出廠預設（[OpenCode 文件](https://opencode.ai/docs/models/)，查證 2026-09-20）

## 綜合指數與頭對頭

各榜的每週前三名在下一節。這一節只放兩種東西：把多項測試合成一個分數的綜合指數，以及有人把 Claude 和別家放在同一組任務上量出來的數字。有新消息就更新，同一題只留最新的數字。

| 比什麼 | 現在的數字 | 來源（查證日）|
|---|---|---|
| 綜合指數誰第一 | Claude Opus 5.6 上線即登上 Artificial Analysis Intelligence Index 第一名（65 分）| [Artificial Analysis](https://artificialanalysis.ai/models/claude-opus-5-6)（2026-12-21 報導，[[news/2026-12-22]]）|
| GPT-6.3 Astra 對 Fable 5.2 | 指數 64 對 65；每任務 $6.13 對 $26.54；幻覺率 64% 對 59% | [Artificial Analysis](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)（2026-12-20 查證）|
| Copilot Fusion Max 對 Claude Code＋Opus 5.5 Max | 編碼 agent 指數 60 對 62；每任務約 $5.59 對 $11.42 | [Artificial Analysis](https://artificialanalysis.ai/articles/github-copilot-fusion-orchestrates-anthropic-and-openai-models-to-balance-performance-and-cost)（2026-12-20 查證）|

**表下細節**

- **綜合指數誰第一**：同一測試量到 Opus 5.6 每個任務平均輸出 19.9 萬 token，是該站中位數（5.95 萬）的 3 倍多，分數高、也比較耗 token。Fable 5.2 在 2026-11-09 發布時也是 65 分、當時為該站最高；該站註明 2026-12-18 有新版指數（v5.1），兩個 65 分是否出自同一版，本站未查證。
- **GPT-6.3 Astra 對 Fable 5.2**：兩者牌價同為 $8／$40，每任務花費的差距來自用量而非單價（推論）；OpenAI 自報「成本十分之一」測的是不同測試。同一評測中 Gemini 4 Neon 為 62 分。
- **Copilot Fusion Max 對 Claude Code＋Opus 5.5 Max**：這是工具加模型的組合，不是單一模型；評測由 GitHub 委託並出資，「一半」是 API 每任務成本、不是訂閱價。
- **工具對工具（Claude Code 對 Codex CLI）沒有新的實測**：最近一則是 2026-11-26 查證的價差說法，方法論未載、單一來源，見 [[topics/competitor-landscape#硬答案]]。
- **這些數字對成本與競爭的意義**不在本頁，見 [[topics/competitor-landscape]]；本節只記量到什麼。

## 本週快照

| 你想做的任務 | 本週前三名 | 資料日期 | 榜單 |
|---|---|---|---|
| [寫 code（agent 解 issue）](#eval-swebench) | Claude Fable 5（95.0%）> Claude Mythos Preview（93.9%）> Ember-1（92.2%）（Verified 子集，廠商自報；與 12-12 同序同分） | 12-20（頁面自標） | [llm-stats SWE-bench](https://llm-stats.com/benchmarks/swe-bench-verified) |
| [做網頁／前端](#eval-webdev) | GPT-6.3 Astra Max（1942）> Claude Opus 5.5 Max（1819）> Claude Fable 5.2 xHigh（1818）（與 12-12 同序，首位領先拉大） | 12-18（頁面自標） | [WebDev Arena](https://arena.ai/leaderboard/code/webdev) |
| [寫文案、聊天、翻譯](#eval-lmarena) | GPT-6.3 Astra Max（1550）> Gemini 4 Carbon（1527）> Gemini 4 Argon（1523）（首位換人） | 12-18（頁面自標） | [Text Arena](https://arena.ai/leaderboard/text) |
| [畫圖（文生圖）](#eval-image) | GPT Image 2.6 Sunburst max（1266）> GPT Image 2.6 Flare max（1228）> GPT Image 2.5 Sunburst max（1227）（與 12-12 同序同分） | 榜頁未標日期（本次 12-20 抓取） | [AA 圖像榜](https://artificialanalysis.ai/image/leaderboard/text-to-image) |
| [改圖（圖像編輯）](#eval-imageedit) | MAI-Image-2.7（1218）> GPT Image 2.6 Sunburst max（1211）> GPT Image 2.6 Flare max（1207）（與 12-12 同序） | 榜頁未標日期（本次 12-20 抓取） | [AA 編輯榜](https://artificialanalysis.ai/image/leaderboard/editing) |
| [生成影片](#eval-video) | Muse Video 2 720p（1260）> PixVerse V7（1209）> HappyWan（1197）（前三名全換） | 榜頁未標日期（本次 12-20 抓取） | [AA 影片榜](https://artificialanalysis.ai/video/leaderboard/text-to-video) |
| [語音合成（TTS）](#eval-tts) | Qwen-Audio-3.1-TTS-Plus（1359）> Eleven v4 Turbo（1346）> Eleven v4（1341）（與 12-12 同序） | 榜頁未標日期（本次 12-20 抓取） | [AA TTS 榜](https://artificialanalysis.ai/text-to-speech/leaderboard) |
| [語音轉文字（逐字稿）](#eval-stt) | Fun-Realtime-ASR-preview（1.67% WER）> Scribe v3（1.87%）> MAI-Transcribe-2.5（1.88%）（第二、三名只差 0.01 個百分點） | 榜頁未標日期（本次 12-20 抓取） | [AA STT 榜](https://artificialanalysis.ai/speech-to-text) |
| [電腦操作 agent](#eval-terminal) | GPT-5.6 Sol（Max，65.9%）> GPT-5.6 Sol（Medium，62.9%）＝ GPT-5.6 Terra（Xhigh，62.9%）（與 12-12 同序同分） | 榜頁未標日期（本次 12-20 抓取） | [AA Terminal-Bench Hard](https://artificialanalysis.ai/evaluations/terminalbench-hard) |
| [文件解析／OCR](#eval-docparse) | MiniMax M3（0.916）> Qwen3.7-Plus（0.914）> Qwen3.6 Plus（0.912）（與 12-12 同值；分數皆自報） | 12-20（頁面自標） | [OmniDocBench](https://llm-stats.com/benchmarks/omnidocbench-1.5) |
| [音樂生成](#eval-music) | Mureka V9.6（1166）> ACE Music v1（1155）> Suno v6（1148）（首位換人） | 榜頁未標日期（本次 12-20 抓取） | [AA Music Arena](https://artificialanalysis.ai/music/leaderboard/vocals) |
| [讀文件不胡說（幻覺率低）](#eval-vectara) | finix_s1_32b（1.8%）> gpt-5.4-nano（3.1%）> gemini-2.5-flash-lite（3.3%）（與 12-12 同值） | 11-30（榜頁自標） | [Vectara 幻覺榜](https://github.com/vectara/hallucination-leaderboard) |

## 本週註記（僅列異常）

- **做網頁榜首位一週多 113 分（12-20）**：GPT-6.3 Astra 由 1829 升到 1942，後兩名幾乎沒動。榜頁有人機驗證，這次只拿到頁面摘要、沒能逐字核對原表，名次可參考，分數先存疑。
- **改圖榜第一名不穩（11-29）**：MAI-Image-2.7（1218）的 95% 信賴區間 1204–1232 與第二名 GPT Image 2.6 Sunburst（1211）重疊，11-22 起的「登頂」統計上未定。
- **TTS 榜頁改名、前三大換（11-29）**：榜頁現名 Provider Voice Arena，Qwen-Audio-3.1-TTS-Plus（1351）居首、StepAudio 3（1309）降第四；與上週描述的計分方式不一致，疑為換了榜版本，前後兩週不宜直接比較。
- **OmniDocBench 頁面自相矛盾（11-22）**：說明寫「越低越好」，排序卻是高分在前；本頁照頁面排序呈現。
- **影片榜子榜已確認**：本週與上週抓到的都是 Text-to-Video 含音訊總榜，前後可比。
- **電腦操作榜 Claude 掉出前三（11-01）**：10-25 第二名 Claude Fable 5（Max，62.9%）本次不在前三，前三皆為 GPT-5.6 系列；AA 頁只列前三、未標資料日期。
- **2026-10-25 換榜（寫 code）**：SWE-bench 官方頁連 4 週讀不到，改看 llm-stats。Pro 子集前三為 Claude Opus 5.5（89.9%）> Claude Sonnet 5.5（81.3%）> Claude Fable 5（80.0%），高於該子集已知水位，僅供排序參考。
- **2026-10-25 換榜（其他）**：Terminal-Bench 官方頁連 3 週只有表頭，改看 AA Terminal-Bench Hard；MTEB、METR、OpenRouter 用量、Search Arena 移出快照表，題型仍留在頁尾索引。
- **OmniDocBench 與 llm-stats 分數皆為自報**：頁面把全部分數標為未驗證；llm-stats 頁尾自標日期 11-01 與 FAQ 的 10 月不一致。
- **EQ-Bench 已移出快照表（連續 4 輪同值，停在 07-20）**：頁面為 JS 渲染、直接抓取持續失敗，轉述數字四輪不動，**已於 2026-09-27 移出快照表**；「聊天陪伴／情商」這題目前沒有其他活榜承接，題型與算分方式仍留在頁尾索引供對照。
- **Aider Polyglot 已於 2026-09-13 移出快照表（連續 7 週停更）**，「寫 code」這題由 SWE-bench 承接；題型與算分方式仍留在頁尾索引供對照。
- **METR 不可當排名**：Time Horizon 1.1 無完整名次表，已知最高值超過官方自陳「≥16 小時量測不可信」的門檻；僅供尺度感。
- **AA 系列多榜未載官方資料日期**：文生圖、圖像編輯、影片、TTS、STT、音樂六榜為直接抓取但頁面只有模型發布月、無快照日期，本頁一律以抓取日標示。

## 連續抓不到的榜：換不換

替代來源於 2026-10-18 實際連上確認、2026-10-25 重抓；確認不到就寫「暫無」。

| 任務 | 榜單 | 連續幾週拿不到 | 為什麼拿不到 | 可考慮的替代來源 | 建議 |
|---|---|---|---|---|---|
| （本週無待決定的榜） | — | — | Text、WebDev 兩榜 11-01 恢復取得，自本表移出 | — | — |

- **llm-stats 兩榜全為自報**：Pro 子集 10-25 以 Claude Opus 5.5 89.9% 居首，與 Pro 頂級約兩三成的已知水位不符，採用前要逐列核對（[llm-stats](https://llm-stats.com/benchmarks/swe-bench-pro)，2026-10-25）。
- **METR 子頁的範圍**：10-18 讀到 23 個模型、最新一筆 2026-04-07（Claude Mythos Preview）；10-25 重抓只見「最後更新 09-08」，官方仍註明逾 16 小時的量測不可信（[METR](https://metr.org/time-horizons/)）。
- **OpenRouter 用量列表**：只有 10-18 那次讀到（首列 DeepSeek V4.1 Flash，週 35.9T tokens），10-25 又讀不到（[OpenRouter](https://openrouter.ai/rankings)）。
- **已確認不適用的替代**：llm-stats WebDev 榜只收 1 個模型；Vals 的 SWE-bench 頁已停更、Terminal-Bench 2.0 停在 06-04；Scale 的 Pro 榜停在 Opus 4.6 世代。

這張表每週更新；換不換由本站編輯決定，表只列還沒決定的榜。2026-10-25 已決定的換榜與移出見上方「本週註記」。

## 評比方式索引（每榜比什麼、分數怎麼來）

查快照表看到「誰贏」後，這裡回答「贏在什麼題目上」。各榜按計分機制分四組。

### 盲測投票組——人類投票，分數是相對的

同一題丟給兩個**匿名**模型，人類看產出投票誰好。多數榜實際用 Bradley-Terry 統計模型（棋類 Elo 的嚴謹版，不會過度加權近期比賽）把幾萬場勝負摺算成分數，再換算成 Elo 風格數字呈現。分數是相對的，**只在同一個榜內可比**。

- <a id="eval-lmarena"></a>**寫文案、聊天（Text Arena，原 LMArena）**
  - **題目**：真實使用者當下輸入的任何問題——寫 email、潤稿、翻譯、解 bug、閒聊都有，不設題庫。
  - **規模**：累積 680 萬+ 盲測票、360+ 模型，全球最大人類偏好榜。
  - **算分**：兩匿名模型同題作答、投票；Bradley-Terry 摺算成 Elo 風格分數。有 style control（把「寫得長、排版漂亮」的討喜因素統計拆離）與位置／組織偏差修正。
  - **盲點**：仍偏好長回答；測「討喜」不測「正確」。07-12 重新基準化＝Fable 5 解禁後只計 07-01 之後的票。
- <a id="eval-search"></a>**查資料（Search Arena）**
  - **題目**：要上網查的真實需求——「這兩台吸塵器哪台值得買」「這則新聞是真的嗎」「某產業最新市況」這類。
  - **規模**：已公開 2.4 萬筆對話資料。
  - **算分**：盲測投票，比查得準不準、引用對不對；Bradley-Terry。
  - **盲點**：投票者偏好部落格與程式碼來源、引 Wikipedia 反而不討喜——測「使用者滿意」不等於「來源權威」。
- <a id="eval-webdev"></a>**做網頁（WebDev Arena）**
  - **題目**：自由輸入的網頁需求——「做個 landing page」「做個小遊戲」「仿一個 Spotify 介面」；分布約網站設計 15%、遊戲 12%、仿製既有網站 12%。
  - **規模**：累積 8 萬+ 票。
  - **算分**：兩模型各生出**可實際互動**的網頁，試用後投票（可投「兩個都爛」）；Bradley-Terry。
  - **盲點**：「都爛」佔 26%——前端生成整體還不成熟，榜首也只是矮子裡的將軍。
- <a id="eval-image"></a>**畫圖（AA 圖像榜）**
  - **題目**：約 900 條策劃 prompt，按「用途 × 能力」二軸設計——行銷海報、商品圖、遊戲美術、UI 畫面，分別考文字渲染、人體結構、多物件佈局、推理等能力（如「一張含指定標語的活動海報」這類題）。
  - **規模**：累積 4.5 萬+ 票；每月汰換辨別度低的題目防過擬合。
  - **算分**：同題兩張匿名圖並排盲投；Bradley-Terry → Elo。
  - **盲點**：測描述還原度＋大眾審美——榜首是「最多人覺得好」，不等於適合你的風格。
- <a id="eval-imageedit"></a>**改圖（AA 編輯榜）**
  - **題目**：原圖＋修改指令——「移除背景」「改成水彩風」「把紅衣換成藍衣」這類。
  - **規模**：票數未公開。
  - **算分**：同一張原圖同一指令，兩個編輯結果盲投；Elo。
  - **盲點**：與文生圖是獨立的榜、排名不同——「生得好」與「改得好」是兩種能力，選工具分開查。
- <a id="eval-video"></a>**生成影片（AA 影片榜）**
  - **題目**：策劃 prompt 隨機抽題；生成參數統一（1080p、24fps、10 秒、固定 seed）排除設定差異。
  - **規模**：票數未公開；榜每小時更新。另有圖生影片、影片編輯子榜（各分含音訊／無音訊）。
  - **算分**：兩段匿名影片並排盲投（動作合理性、畫面品質）；Bradley-Terry。
  - **盲點**：用預設參數測——各家在最佳化設定下的表現可能不同。
- <a id="eval-tts"></a>**語音合成（AA TTS 榜）**
  - **題目**：約 500 字元的實境情境文本——客服應答、數位助理回覆、知識講解、娛樂旁白。
  - **規模**：每日 4 次隨機時段測試；票數未公開。
  - **算分**：8 個標準聲音＋各家自有聲音分開盲聽投票（防「喜歡某個音色」污染合成品質評估）；Elo。
  - **盲點**：終究是主觀自然度；你的語言／口音場景不一定在題庫內。
- <a id="eval-music"></a>**音樂生成（AA Music Arena）**
  - **題目**：分流派的策劃 prompt——Pop、Hip-Hop、EDM、古典、爵士，另收審核後的使用者投稿題。
  - **規模**：票數未公開；分純樂器與含人聲兩榜，另有流派別排名。
  - **算分**：所有音檔先統一響度到 -16 LUFS 再盲聽投票（防「比較大聲聽起來比較好」）；Bradley-Terry。
  - **盲點**：流派偏好仍會影響投票；≥10 秒片段測不出整曲結構力。

### 任務通過率組——固定題庫，過就得分（%）

有客觀對錯，靠測試或驗收腳本判定，不靠人類感覺。要留意題庫版本——同名 benchmark 的不同子集分數不能互比。

- <a id="eval-swebench"></a>**寫 code（SWE-bench）**
  - **題目**：真實 GitHub 專案的 bug 單／需求單——像「某 API 在特定輸入下回傳錯誤結果」這種真實 issue，附整個 repo 要模型寫出修復 patch。
  - **規模**：**Verified** 500 題（工程師人工確認可解、多數單檔案可解決）；**Pro** 1,865 題、跨 41 個活躍 repo（需跨檔案修改、更長 context）。
  - **算分**：patch 跑該專案的 unit tests 全過才算解決；**Pass@1 一次定生死，無重試**。
  - **盲點**：Verified 頂級模型已 9 成以上接近飽和、Pro 頂級也僅兩三成——看到「SWE-bench XX%」先問是哪個子集。
- <a id="eval-aider"></a>**寫 code（Aider Polyglot）｜已於 2026-09-13 移出快照表，僅留算分方式供對照**
  - **題目**：Exercism 程式練習題——實作資料結構、演算法、小工具這類，特挑「連頂級模型都常錯」的難題。
  - **規模**：225 題，C++/Go/Java/JS/Python/Rust 六語言。
  - **算分**：允許兩次嘗試（第一次失敗拿到測試錯誤訊息再改）；必須用結構化編輯格式實際改檔，通過 hidden tests 算對；每題成本一併記錄（同題 o3-pro $146 vs gpt-5 $29 就是這樣量出來的）。
  - **盲點**：疑似停更（見本週註記）；題型偏演算法練習，離真實專案開發有距離。
- <a id="eval-terminal"></a>**電腦操作（Terminal-Bench）**
  - **題目**：真實終端機任務——「編譯這個專案並修好錯誤」「從 log 抽出統計數字」「架好某服務」，跨系統管理、資安、資料科學、模型訓練。
  - **規模**：89 題。
  - **算分**：agent 在沙盒自主操作到完成，驗收腳本檢查產出檔案或執行結果。
  - **盲點**：2.1 版修復 28 題評估問題（依賴失效、資源不足、題意與測試不符），2.0 與 2.1 分數不能直接比。
- <a id="eval-docparse"></a>**文件解析（OmniDocBench）**
  - **題目**：真實 PDF 頁面轉結構化文字——論文、財報、新聞、教科書、手寫筆記都有。
  - **規模**：1,651 頁，10 類文件 × 5 種版型 × 5 種語言。
  - **算分**：分項計分——文字用編輯距離、表格用 TEDS（樹結構比對）、公式用 CDM、閱讀順序用序列比對；綜合分＝（文字＋表格＋公式）三項平均，0–1。
  - **盲點**：綜合分會掩蓋分項強弱——只在乎表格擷取就直接看表格分項。
- <a id="eval-mteb"></a>**Embedding（MTEB）**
  - **題目**：embedding 的各種用法——給查詢找出對的文件（檢索）、判斷兩句話多相似、文本分類與聚類等 8 大類任務。
  - **規模**：英文版 58 個資料集；多語版 500+ 資料集、250+ 語言。
  - **算分**：各任務用各自標準指標（檢索 nDCG@10、分類 accuracy、相似度 Spearman）再彙總排名。
  - **盲點**：彙總方式不同會改變模型排序；v1 與 v2 分數不可互比。

### 錯誤率組——越低越好

- <a id="eval-stt"></a>**語音轉文字（AA STT 榜）**
  - **題目**：三種真實音檔——語音助理對話（50%）、多口音議會錄音（25%）、滿是術語的財報電話會議（25%）。
  - **規模**：共約 8 小時音檔。
  - **算分**：**WER 字錯率＝（替換＋插入＋刪除的詞數）÷ 參考逐字稿總詞數**；另量批次速度（音檔時長 ÷ 處理時間）與串流延遲（首字／定稿時間）。
  - **盲點**：只測這三類英語情境——你的場景（如中文會議逐字稿）不在題庫內。
- <a id="eval-vectara"></a>**幻覺率（Vectara）**
  - **題目**：跨領域文章（法律、醫療、金融…，取自 BBC、CNN、Wikipedia 等，50–24,000 字），要求模型「只根據原文摘要、不得外加知識」。
  - **規模**：7,700+ 篇；題庫刻意不公開（防針對性過擬合）。
  - **算分**：幻覺偵測模型 HHEM 逐篇檢查摘要有無原文沒講的內容；幻覺率＝有幻覺的摘要數 ÷ 總數。
  - **盲點**：測「忠於原文」不是知識全面正確性；小模型可能贏過主流旗艦——選「讀文件／摘要」用途時看此榜比能力榜實用。

### 特殊機制組——不是傳統分數

- <a id="eval-eqbench"></a>**情商（EQ-Bench）｜已於 2026-09-27 移出快照表，僅留算分方式供對照**
  - **題目**：120 個各有雷點的虛擬人物——有人重溫暖、有人厭惡虛偽，含刻意刁難場景與權力關係；模型要跟每個人物進行 16 輪對話、建立信任並實際幫上忙。
  - **規模**：120 人物 × 16 輪。
  - **算分**：不同家族的 LLM 分飾人物與評審（防自家互相加分），按六維度打 0–10：建立關係、真誠、感知對方、滿足需求、情緒理解、情緒管理。
  - **盲點**：LLM 評審仍可能有系統性偏好；高情商分數與「討好」難完全切割。
- <a id="eval-metr"></a>**agent 自主時長（METR）**
  - **題目**：HCAST／RE-Bench／SWAA 的真實工程任務——從幾分鐘的小修到數十小時的 ML 實驗（軟體、ML、資安）。
  - **規模**：每題先由人類專家實測耗時；模型每題跑約 8 次取成功率。
  - **算分**：把「人類耗時 vs 模型成功率」擬合成曲線，取**成功率恰好 50% 的交點時長**——單位是分鐘／小時，不是分數；這條「每 7 個月翻倍」的曲線是 AGI 進度討論的核心圖表。
  - **盲點**：量測更新慢（本輪停在 2026-01）；任務偏工程域，不代表其他領域的自主力。
- <a id="eval-openrouter"></a>**實際用量（OpenRouter）**
  - **題目**：沒有題目——這是真實 API 流量統計，不是評測。
  - **規模**：百萬級使用者經 OpenRouter 路由的全部請求。
  - **算分**：token 用量（輸入＋輸出）排名，可切日／週／月窗口；另有「趨勢」排序（近期增量 vs 過去平均）。
  - **盲點**：只計該平台流量、深受價格與延遲影響——測的是**採用**，不是品質；跟能力榜對照著看才有意思。

> 讀榜提醒：所有榜都測不到「跟你的實際工作流合不合」，最終仍以自己的任務實測為準。

## 相關實體

- Claude 家內選型與實付：[[topics/model-comparison]] — 決定「我這份工作該用哪個模型、實付差多少」；本頁只給排名與算分方式。
- 各模型深度資訊：[[entities/fable-5]] · [[entities/opus-5]] · [[entities/sonnet-5]]
- 競品動態：[[topics/competitor-landscape]]
