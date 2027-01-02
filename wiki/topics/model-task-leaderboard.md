---
page: "topics/model-task-leaderboard"
kind: "topic"
status: "ongoing"
domain: "🤖 模型"
last_updated: "2026-12-27"
last_news_update: "2026-12-26"
update_freq: "🗓️ 週更（每週抓取一次外部榜單快照；更新日期停留數天屬正常節奏）"
status_main: "ongoing"
days_since_news: 5
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 5
inbound_links: 30
attribution_count: 1
attribution_last: "2026-12-26"
top_source: "hacker-news"
pending_count: 1
pending_overdue: 0
pending_next_review: "2027-01-07"
pending_signalled: 0
staleness_exempt: "本頁吃外部榜單而非新聞，週更規則明文不動「最後新聞更新」，以天數判停滯對它恆為真"
signal: "🗓️ 非新聞驅動"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 每個工作，現在哪個模型最強（跨家排行榜）

**狀態：** ongoing
**領域：** 🤖 模型
**更新頻率：** 🗓️ 週更（每週抓取一次外部榜單快照；更新日期停留數天屬正常節奏）
**新鮮度豁免：** 本頁吃外部榜單而非新聞，週更規則明文不動「最後新聞更新」，以天數判停滯對它恆為真
**開始日期：** 2026-08-05
**最後更新：** 2027-01-02
**最後新聞更新：** 2027-01-01
**蒐集邊界：** 每週抓一次 12 個公開榜單與一個綜合指數的前三名，不是即時數字；抓不到的榜會在該工作的小節寫明。只排**模型**，Codex CLI、OpenCode 這類工具不在榜上。別人做的頭對頭評測只有日報收到、且查證過的才寫進「綜合指數與頭對頭」，所以那一節一定不完整。

> **今日更新**（2027-01-01）
> pathguided.com 報告稱三款低成本模型外掛輕量 runtime 邏輯後，在 28 項編程任務通過率超越 Opus 5.5 約 20 個百分點、單次執行成本壓到一美元以下；報告未具名指出是哪三款模型。

## 本週快照

**本週快照重點（2026-12-27）：** Opus 5.6 上了做網頁榜就排第二（1853），與第一名 GPT-6.3 Astra 的差距縮到 85 分；寫作聊天榜 Claude 最好排第 6。語音轉文字第一名換成 Seed ASR 2.5。綜合指數仍是 Opus 5.6 第一、Fable 5.2 第二。

每個工作現在誰第一、Claude 排第幾。多數榜是 2026-12-24 抓的；做網頁前端、寫作聊天兩榜這次抓不到，仍是 12-18 的資料，讀文件不胡說一榜是 11-30。每週更新一次。點工作名稱看前三名、分數與這個榜可不可信。

| 工作 | 第一名 · 誰量的 | Claude 排第幾 |
|---|---|---|
| [解 issue（寫程式）](#rank-swebench) | Claude Fable 5 · 自報 | 第 1 |
| [做網頁前端](#rank-webdev) | GPT-6.3 Astra Max · 投票 | 第 2 |
| [終端機操作](#rank-terminal) | GPT-5.6 Sol（Max）· 實測 | 與第二名同分 |
| [綜合指數](#rank-index) | Claude Opus 5.6 · 實測 | 第 1 |
| [文件解析](#rank-docparse) | MiniMax M3 · 自報 | 榜上沒有 Claude |
| [讀文件不胡說](#rank-vectara) | finix_s1_32b · 實測 | 約第 63 |
| [寫作、聊天、翻譯](#rank-lmarena) | GPT-6.3 Astra Max · 投票 | 第 6 |
| [畫圖](#rank-image) | GPT Image 2.6 Sunburst max · 投票 | 榜上沒有 Claude |
| [改圖](#rank-imageedit) | MAI-Image-2.7 · 投票 | 榜上沒有 Claude |
| [生成影片](#rank-video) | Kling 4.5 Preview · 投票 | 榜上沒有 Claude |
| [語音合成](#rank-tts) | Qwen-Audio-3.1-TTS-Plus · 投票 | 榜上沒有 Claude |
| [語音轉文字](#rank-stt) | Seed ASR 2.5 · 實測 | 榜上沒有 Claude |
| [音樂生成](#rank-music) | Mureka V9.6 · 投票 | 榜上沒有 Claude |

**第一名後面的標記是「這個名次誰量的」，三種的可信程度不一樣：**

- **實測**：榜單站自己拿同一組題目把各家模型跑一遍。三種裡最硬，但只代表那一組題目。
- **投票**：真人看兩個匿名模型的產出，選比較好的那個。量的是「多數人比較喜歡」，不是「比較正確」。
- **自報**：分數由模型廠商自己提交，榜單站沒有重跑。名次只能當參考，不能和實測的名次等同看待。
- **「不在前三，名次未查到」**：前三名沒有 Claude，這次也沒能讀到完整名單，查不到它實際排第幾。
- **「榜上沒有 Claude」**：本站 2026-12-24 讀了整張榜的名單，裡面沒有任何一款 Claude 家的模型。

### 近期第一名換手

只記本頁每週快照比對得出來的換手，以及日報查證過的綜合指數變動；日期是本站抓到的那一週，不是榜單實際變動的那一天。

- **2026-12-27｜語音轉文字**：Fun-Realtime-ASR-preview 換成 Seed ASR 2.5（字錯率 1.59% 對 1.67%）。
- **2026-12-24｜生成影片**：Muse Video 2 720p 換成 Kling 4.5 Preview；兩者只差 7 分、信賴區間重疊。
- **2026-12-21｜綜合指數**：Claude Opus 5.6 上線當天登上第一名（65 分）；在它之前同站最高分是 Claude Fable 5.2。
- **2026-12-20｜寫作、聊天、翻譯**：Gemini 4 Carbon 換成 GPT-6.3 Astra Max。
- **2026-12-20｜音樂生成**：ACE Music v1 換成 Mureka V9.6。
- **2026-12-20｜生成影片**：Agnes Video 3.0 Preview 換成 Muse Video 2 720p，前三名全換。
- **2026-12-12｜做網頁前端**：Claude Fable 5.2 換成 GPT-6.3 Astra Max；在這之前前三名全是 Claude。
- **2026-12-12｜生成影片**：Wan 3.0 換成 Agnes Video 3.0 Preview。
- **2026-11-29｜語音合成**：Qwen-Audio-3.1-TTS-Plus 居首；榜頁同一週改版，和之前的名次不宜直接比。
- **2026-11-22｜改圖**：MAI-Image-2.7 登上第一；前兩名的信賴區間重疊，統計上還分不出高下。
- **2026-11-01｜終端機操作**：榜頁點名的前三名變成全是 GPT-5.6 系列（第一名沒換）；Claude Fable 5 其實仍與第二名同分，見該小節。

## 摘要

**沒有一個模型每項工作都第一。** 以 2026-12-27 的快照看：寫程式類裡，Claude 在解 issue 榜（廠商自報）與綜合指數（獨立實測）排第一，做網頁前端排第二，終端機操作與第二名同分；文件與文字類的第一名都不是 Claude；圖、影片、語音、音樂各榜上都沒有 Claude 家的模型。

這一頁回答「做某件工作，現在哪家的模型最強」，是本站跨家模型比較的入口。它每週更新一次、不是即時數字，要最新名次請點各小節的榜單連結。已經決定用 Claude、要在 Claude 家裡選一款，看 [[topics/model-comparison]]；這些名次對帳單與競爭代表什麼，看 [[topics/competitor-landscape#硬答案]]。

## 各工作的前三名與可信度

每個工作固定寫五件事：前三名與分數、Claude 排第幾、誰量的與資料日期、這個榜可不可信、想在 Claude 家選一款看哪裡。分數只能在同一個榜裡比，不同榜的分數不能互比。

### 寫程式

<a id="rank-swebench"></a>

#### 解 issue（agent 修真實專案的 bug）

- **前三名**：Claude Fable 5（95.0%）、Claude Mythos Preview（93.9%）、Ember-1（92.2%）。這是 Verified 子集，和 12-20 同序同分。
- **Claude 排第幾**：第 1（Fable 5），第二名也是 Claude 家；第四到第六名是 Opus 4.8（88.6%）、Opus 4.7（87.6%）、Sonnet 5（85.2%）。
- **榜上沒有的 Claude**：2026-12-24 讀全榜 127 款，沒有 Fable 5.2、Opus 5.5、Opus 5.6 這幾款較新的模型。
- **誰量的、哪天的資料**：廠商自報，由 [llm-stats](https://llm-stats.com/benchmarks/swe-bench-verified) 彙整；榜頁寫 2026 年 12 月更新，本站 12-27 抓取，同序同分。
- **可不可信**：只能當參考。全榜 127 筆分數都是廠商自己交的，頁面全標為未驗證；前幾名都在九成上下、題目接近做完，差距已經很難分高下。
- **為什麼不看官方榜**：SWE-bench 官方頁連續 4 週讀不到，2026-10-25 起改看 llm-stats。
- **另一個子集 Pro**：10-25 前三名是 Claude Opus 5.5（89.9%）、Sonnet 5.5（81.3%）、Fable 5（80.0%），遠高於這個子集已知的兩三成水準，只能看排序。
- **在 Claude 家選一款**：見 [[topics/model-comparison]]。題目與算分方式見[評比方式](#eval-swebench)。

<a id="rank-webdev"></a>

#### 做網頁前端

- **前三名**：GPT-6.3 Astra Max（1938）、Claude Opus 5.6 High（1853）、Claude Opus 5.5 Max（1820）。第一名沒換；Opus 5.6 上榜就排第二，把差距從一百多分縮到 85 分。
- **Claude 排第幾**：第 2（Opus 5.6 High），第三、四名也是 Claude 家（Opus 5.5 Max、Fable 5.2 xHigh 1815）。
- **誰量的、哪天的資料**：真人投票，[WebDev Arena](https://arena.ai/leaderboard/code/webdev)；榜頁自標 12-23，本站 12-27 抓取。
- **可不可信**：名次可參考，分數先別當準。
- ❓ **待查證**（標 2026-12-24｜查 WebDev Arena、1942）｜**第一名分數跳升**：一週由 1829 升到 1942，後兩名幾乎沒動；榜頁有人機驗證，只取得頁面摘要，未逐字核對原表
- **在 Claude 家選一款**：見 [[topics/model-comparison]]。題目與算分方式見[評比方式](#eval-webdev)。

<a id="rank-terminal"></a>

#### 終端機操作（agent 自己下指令把事做完）

- **前三名**：GPT-5.6 Sol（Max，65.9%）、GPT-5.6 Sol（Medium，62.9%）與 GPT-5.6 Terra（Xhigh，62.9%）並列。和 12-20 同序同分。
- **Claude 排第幾**：與第二名同分。榜頁文字只點名上面三款，但頁面附的資料裡 Claude Fable 5（Max）也是 62.9%，其次 Opus 4.8（Max）58.3%。
- **這個名次的限制**：頁面附的資料只有 27 款、不是完整名單，裡面沒有 Fable 5.2、Opus 5.6 等較新的 Claude，也沒有 GPT-6.3 Astra。
- **和之前的說法對照**：本頁 11-01 起寫「Claude 掉出前三」，依據是榜頁只點名三款；12-24 讀到資料後確認 Fable 5 的 62.9% 沒變，是同分沒被點名。
- **誰量的、哪天的資料**：獨立實測，[Artificial Analysis 的 Terminal-Bench Hard](https://artificialanalysis.ai/evaluations/terminalbench-hard)；榜頁沒標日期，本站 12-24 抓取。
- **可不可信**：是獨立站自己跑的，比自報硬；但榜頁沒有資料日期，前幾名多是已被新款取代的模型，各家最新一代在這個榜上還看不到。
- **為什麼不看官方榜**：Terminal-Bench 官方頁連續 3 週只有表頭，2026-10-25 起改看這一榜。
- **在 Claude 家選一款**：見 [[topics/model-comparison]]。題目與算分方式見[評比方式](#eval-terminal)。

<a id="rank-index"></a>

#### 綜合指數（把多項測試合成一個分數）

- **前三名**：Claude Opus 5.6（65 分）、Claude Fable 5.2（62 分）、GPT-6.3 Astra（61 分），都是各自最高設定的分數；Gemini 4 Neon 59 分排第四。
- **Claude 排第幾**：第 1（Opus 5.6），第二名也是 Claude 家；Sonnet 5.6 最高設定 59 分，Haiku 5.5 最高設定 34 分。
- **誰量的、哪天的資料**：獨立實測，[Artificial Analysis Intelligence Index](https://artificialanalysis.ai/leaderboards/models) v5.1；榜頁沒標日期，本站 12-27 抓取（前五名與 12-24 相同），共 98 個模型設定。
- **可不可信**：是獨立站自己跑的。但同一款模型換一個設定就差好幾分（Opus 5.6 從最高到最低設定是 65 到 59），分數相近的模型每任務花費又可以差到四倍。
- **在 Claude 家選一款**：見 [[topics/model-comparison]]。數字、出處與每任務花費見下方「綜合指數與頭對頭」。

### 文件與文字

<a id="rank-docparse"></a>

#### 文件解析（PDF 轉成結構化文字）

- **前三名**：MiniMax M3（0.916）、Qwen3.7-Plus（0.914）、Qwen3.6 Plus（0.912）。和 12-20 同值。
- **Claude 排第幾**：榜上沒有 Claude。2026-12-24 讀全榜 20 款，沒有任何一款 Claude 家的模型。
- **誰量的、哪天的資料**：廠商自報，由 [llm-stats 的 OmniDocBench 頁](https://llm-stats.com/benchmarks/omnidocbench-1.5)彙整；榜頁寫 2026 年 12 月更新，本站 12-27 抓取，同值。
- **可不可信**：只能當參考。頁面把全部分數標為未驗證；說明寫「越低越好」，排序卻是高分在前，本頁照頁面的排序呈現。
- **日期也對不上**：11-01 那次，頁尾自標的日期與常見問題裡寫的 10 月不一致。
- **在 Claude 家選一款**：見 [[topics/model-comparison]]。題目與算分方式見[評比方式](#eval-docparse)。

<a id="rank-vectara"></a>

#### 讀文件不胡說（照原文摘要，不自己加料）

- **前三名**：finix_s1_32b（1.8%）、gpt-5.4-nano（3.1%）、gemini-2.5-flash-lite（3.3%）。數字是幻覺率，越低越好；和 12-12 同值。
- **Claude 排第幾**：約第 63。Claude 家最低的是 Haiku 4.5 的 9.8%，其次 Opus 5.5 的 9.9%；名次是本站 2026-12-23 依榜頁列序數的，同分並列時可能差一兩名。
- **榜上沒有的 Claude**：2026-12-23 讀榜時，沒看到 Fable 5.2、Opus 5.6 這幾款較新的模型。
- **誰量的、哪天的資料**：獨立實測，[Vectara 幻覺榜](https://github.com/vectara/hallucination-leaderboard)用自家的偵測模型逐篇判定；榜頁自標 11-30，本站 2026-12-23 重讀確認沒變。
- **可不可信**：方法公開、同一套題目跑所有模型，算硬。但它只量「摘要有沒有加原文沒寫的東西」，前幾名多是小模型，不代表整體能力。
- **在 Claude 家選一款**：見 [[topics/model-comparison]]。題目與算分方式見[評比方式](#eval-vectara)。

<a id="rank-lmarena"></a>

#### 寫作、聊天、翻譯

- **前三名**：GPT-6.3 Astra Max（1552）、Gemini 4 Carbon（1529）、Gemini 4 Argon（1523）。和 12-20 同序。
- **Claude 排第幾**：第 6（Fable 5.2 Max，1505），落後第一名 47 分；第四、五名是 Gemini 4 Neon（1518）與 Muse Wonder（1515）。
- **誰量的、哪天的資料**：真人投票，[Text Arena](https://arena.ai/leaderboard/text)；榜頁自標 12-24，本站 12-27 抓取。
- **可不可信**：票數是所有榜裡最多的，名次穩；但它量的是「讀起來比較討喜」，長而排版漂亮的回答容易贏，不等於內容正確。
- **在 Claude 家選一款**：見 [[topics/model-comparison]]。題目與算分方式見[評比方式](#eval-lmarena)。

### 圖、影片、語音、音樂

這六個榜上都沒有 Claude 家的模型（2026-12-24 逐榜讀過完整名單）。六榜都來自 Artificial Analysis，榜頁只寫模型發布月份、沒有資料日期，下面一律標本站抓取的日子。

<a id="rank-image"></a>

#### 畫圖（文字生成圖片）

- **前三名**：GPT Image 2.6 Sunburst max（1265）、GPT Image 2.6 Flare max（1229）、GPT Image 2.5 Sunburst max（1229）。和 12-24 同序；第二、三名同分。
- **Claude 排第幾**：榜上沒有 Claude。2026-12-24 讀全榜 87 款，沒有任何一款 Claude 家的模型。
- **誰量的、哪天的資料**：真人投票，[Artificial Analysis 圖像榜](https://artificialanalysis.ai/image/leaderboard/text-to-image)；榜頁沒標日期，本站 12-27 抓取。
- **可不可信**：第一名領先近 40 分，算穩；第二、三名只差 1 分，等於並列。量的是大眾審美，不一定合你要的風格。
- **在 Claude 家選一款**：[[topics/model-comparison]] 只談文字模型。題目與算分方式見[評比方式](#eval-image)。

<a id="rank-imageedit"></a>

#### 改圖（照指令修改既有圖片）

- **前三名**：MAI-Image-2.7（1220）、GPT Image 2.6 Sunburst max（1213）、GPT Image 2.6 Flare max（1207）。和 12-24 同序同分（12-27 抓取）。
- **Claude 排第幾**：榜上沒有 Claude。2026-12-24 讀全榜 62 款，沒有任何一款 Claude 家的模型。
- **誰量的、哪天的資料**：真人投票，[Artificial Analysis 編輯榜](https://artificialanalysis.ai/image/leaderboard/editing)；榜頁沒標日期，本站 12-27 抓取。
- **可不可信**：第一名不穩。12-24 第一名的 95% 信賴區間是 1207–1233，和第二名的 1213 重疊；11-22 起的「登頂」統計上一直未定。
- **在 Claude 家選一款**：[[topics/model-comparison]] 只談文字模型。題目與算分方式見[評比方式](#eval-imageedit)。

<a id="rank-video"></a>

#### 生成影片

- **前三名**：Kling 4.5 Preview（1269）、Muse Video 2 720p（1262）、Dreamina Seedance 2.6（1238）。第一名和 12-24 相同；第三名換成新上榜的 Seedance 2.6（12-27 抓取）。
- **Claude 排第幾**：榜上沒有 Claude。2026-12-24 讀全榜 45 款，沒有任何一款 Claude 家的模型。
- **誰量的、哪天的資料**：真人投票，[Artificial Analysis 影片榜](https://artificialanalysis.ai/video/leaderboard/text-to-video)；榜頁沒標日期，本站 12-27 抓取。
- **可不可信**：這個榜換得很快，四週內第一名換了三次。這次前兩名只差 7 分、信賴區間重疊（1254–1284 對 1249–1275），等於並列。
- **抓的是哪一榜**：本站每週抓的都是「文字生成影片」頁面預設顯示的那一榜，前後可比。
- **在 Claude 家選一款**：[[topics/model-comparison]] 只談文字模型。題目與算分方式見[評比方式](#eval-video)。

<a id="rank-tts"></a>

#### 語音合成（文字轉語音）

- **前三名**：Qwen-Audio-3.1-TTS-Plus（1360）、Mistral Voxtral 3.1 TTS（1348）、Fish Audio S3 Pro（1344）。第一名沒換；Eleven v4 Turbo 同為 1344 退到第四，第二到第五名只差 6 分（12-27 抓取）。
- **Claude 排第幾**：榜上沒有 Claude。2026-12-24 讀全榜 113 款，沒有任何一款 Claude 家的模型。
- **誰量的、哪天的資料**：真人盲聽投票，[Artificial Analysis 語音合成榜](https://artificialanalysis.ai/text-to-speech/leaderboard)；榜頁沒標日期，本站 12-27 抓取。
- **可不可信**：11-29 以來名次沒變。但那一週榜頁改名為 Provider Voice Arena、前三名大換，計分方式和之前的描述不一致，疑似換了版本，11-29 前後不宜直接比。
- **在 Claude 家選一款**：[[topics/model-comparison]] 只談文字模型。題目與算分方式見[評比方式](#eval-tts)。

<a id="rank-stt"></a>

#### 語音轉文字（逐字稿）

- **前三名**：Seed ASR 2.5（1.59%）、Fun-Realtime-ASR-preview（1.67%）、Scribe v3（1.87%）。數字是字錯率，越低越好；第一名換人（12-27 抓取）。
- **Claude 排第幾**：榜上沒有 Claude。2026-12-24 讀全榜 68 款，沒有任何一款 Claude 家的模型。
- **誰量的、哪天的資料**：獨立實測，[Artificial Analysis 語音轉文字榜](https://artificialanalysis.ai/speech-to-text)；榜頁沒標日期，本站 12-27 抓取。
- **可不可信**：有客觀對錯，算硬。第二、三名只差 0.01 個百分點，等於並列；題目只有三類英語錄音，中文會議這類場景不在裡面。
- **在 Claude 家選一款**：[[topics/model-comparison]] 只談文字模型。題目與算分方式見[評比方式](#eval-stt)。

<a id="rank-music"></a>

#### 音樂生成

- **前三名**：Mureka V9.6（1166）、ACE Music v1（1155）、Suno v6（1148）。和 12-20 同序同分。
- **Claude 排第幾**：榜上沒有 Claude。2026-12-24 讀全榜 16 款，沒有任何一款 Claude 家的模型。
- **誰量的、哪天的資料**：真人盲聽投票，[Artificial Analysis 音樂榜](https://artificialanalysis.ai/music/leaderboard/vocals)（含人聲那一榜）；榜頁沒標日期，本站 12-27 抓取。
- **可不可信**：前三名只差 18 分，第一、二名的信賴區間重疊（1148–1184 對 1139–1171），還不穩。投票會受聽的人偏好哪種曲風影響。
- **在 Claude 家選一款**：[[topics/model-comparison]] 只談文字模型。題目與算分方式見[評比方式](#eval-music)。

## 綜合指數與頭對頭

這一節只放兩種東西：把多項測試合成一個分數的綜合指數，以及有人把 Claude 和別家放在同一組任務上量出來的數字（含每任務花費）。有新消息就更新，同一題只留最新的數字。

兩處抓取日不同：下表「GPT-6.3 Astra 對 Fable 5.2」是 2026-12-20 查到的數字，上方[綜合指數](#rank-index)小節是 2026-12-27 抓取，兩組不是同一批。

| 比什麼 | 現在的數字 | 來源（查證日）|
|---|---|---|
| 綜合指數誰第一 | Claude Opus 5.6 上線即登上 Artificial Analysis Intelligence Index 第一名（65 分）| [Artificial Analysis](https://artificialanalysis.ai/models/claude-opus-5-6)（2026-12-21 報導，[[news/2026-12-22]]）|
| Opus 5.6 對 Fable 5.2（成本）| 指數 65 對 62（+3 分，比自家前代 Opus 5.5 高 10 分）；每任務成本不到 Fable 5.2 的一半；Terminal-Bench 4.1 73%（新高）| [Artificial Analysis](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6)（2026-12-21 發表，HN 2026-12-26 再起討論）|
| GPT-6.3 Astra 對 Fable 5.2 | 指數 64 對 65；每任務 $6.13 對 $26.54；幻覺率 64% 對 59% | [Artificial Analysis](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)（2026-12-20 查證）|
| Copilot Fusion Max 對 Claude Code＋Opus 5.5 Max | 編碼 agent 指數 60 對 62；每任務約 $5.59 對 $11.42 | [Artificial Analysis](https://artificialanalysis.ai/articles/github-copilot-fusion-orchestrates-anthropic-and-openai-models-to-balance-performance-and-cost)（2026-12-20 查證）|
| 低成本模型＋runtime 層 對 Opus 5.5（28 項編程任務）| 三款低成本模型加裝輕量 runtime 邏輯後通過率超越 Opus 5.5，約 +20 個百分點，單次執行 <$1 | [pathguided.com](https://pathguided.com/reports/workhorses)（2027-01-01 查證，HN 63 分｜2 個來源）|

**表下細節**

- **綜合指數誰第一**：同一測試量到 Opus 5.6 每個任務平均輸出 19.9 萬 token，是該站中位數（5.95 萬）的 3 倍多，分數高、也比較耗 token。
- **Opus 5.6 對 Fable 5.2（成本）**：同一篇文章稱 Opus 5.6 每任務成本不到 Fable 5.2 的一半，Terminal-Bench 4.1 拿下 73% 的新高分；該文 2026-12-21 發表，2026-12-26 在 Hacker News 重新引起 86 分討論（[Artificial Analysis](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6)）。
- **12-24 的榜頁（v5.1）**：Opus 5.6 是 65 分、Fable 5.2 是 62 分、GPT-6.3 Astra 是 61 分，和表中 12-20 查到的 65 對 64 不同；表中數字出自較早的文章，本站未查證是否為舊版指數。
- **兩個 65 分**：Fable 5.2 在 2026-11-09 發布時也是 65 分、當時為該站最高；該站註明 2026-12-18 有新版指數（v5.1），兩個 65 分是否出自同一版，本站未查證。
- **GPT-6.3 Astra 對 Fable 5.2**：兩者牌價同為 $8／$40，每任務花費的差距來自用量而非單價（推論）；OpenAI 自報「成本十分之一」測的是不同測試。同一評測中 Gemini 4 Neon 為 62 分。
- **Copilot Fusion Max 對 Claude Code＋Opus 5.5 Max**：這是工具加模型的組合，不是單一模型；評測由 GitHub 委託並出資，「一半」是 API 每任務成本、不是訂閱價。
- **低成本模型＋runtime 層 對 Opus 5.5**：報告未具名指出是哪三款模型，方法是在開源 coding agent「Pi」外加一層輕量 runtime 邏輯，不是裸模型對照，也未訓練權重或呼叫更大模型；單一來源首發，尚無第三方複測（[pathguided.com](https://pathguided.com/reports/workhorses)，2027-01-01 查證）。
- **這些數字對成本與競爭的意義**不在本頁，見 [[topics/competitor-landscape]]；本節只記量到什麼。

## 這一頁答不了的：工具對工具

讀者常問「Claude Code 和 Codex CLI 哪個強」。這一頁答不了：上面每一個榜量的都是模型，不是工具；同一個模型換一個工具來跑，分數就會變。

- **沒有新的工具對工具實測**：最近一則是 2026-11-26 查證的價差說法，方法沒有公開、只有單一來源，見 [[topics/competitor-landscape#硬答案]]。
- **最接近的一筆**：上一節 Copilot Fusion Max 對 Claude Code＋Opus 5.5 Max 的數字，量的是「工具加模型」的組合。
- **Codex CLI 跑什麼模型**：預設依登入方式而異。ChatGPT 登入是 `gpt-5.2-codex`；API key 登入在 macOS／Linux 是 `gpt-5-codex`、Windows 是 `gpt-5`。
- **Codex CLI 的新預設**：2026-09-03 起官方把 `GPT-6-Astra` 列為新的建議預設，各帳號進度不一（[OpenAI 文件](https://developers.openai.com/codex/models)，查證 2026-09-20）。
- **OpenCode 跑什麼模型**：官方沒有內建預設模型，要自己在 `opencode.json` 設定 `model`／`small_model`（[OpenCode 文件](https://opencode.ai/docs/models/)，查證 2026-09-20）。

## 目前沒有榜可看的工作，與移出的榜

下面這些工作本站原本有榜可看，後來榜停更或讀不到，已經不在上面的排行榜裡；題目與算分方式仍留在頁尾供對照。

- **聊天陪伴、情商**：EQ-Bench 連續 4 輪同一組數字、停在 07-20，頁面也抓不下來，2026-09-27 移出。這類工作目前沒有其他榜接手。
- **寫程式（演算法練習題）**：Aider Polyglot 連續 7 週停更，2026-09-13 移出，寫程式改由解 issue 一榜承接。
- **查資料、文字向量、實際用量、自主執行時長**：Search Arena、MTEB、OpenRouter 用量、METR 四榜於 2026-10-25 移出。
- **METR 不可當排名**：它沒有完整名次表，已知最高值超過官方自己說「16 小時以上量不準」的門檻，只能拿來感受尺度。

## 連續抓不到的榜：換不換

本週沒有待決定的榜。寫作聊天、做網頁兩榜在 11-01 恢復取得。以下是之前找替代來源時查到的事，替代來源於 2026-10-18 實際連上確認、2026-10-25 重抓。

- **llm-stats 兩榜全為自報**：Pro 子集 10-25 以 Claude Opus 5.5 89.9% 居首，與 Pro 頂級約兩三成的已知水位不符，採用前要逐列核對（[llm-stats](https://llm-stats.com/benchmarks/swe-bench-pro)，2026-10-25）。
- **METR 子頁的範圍**：10-18 讀到 23 個模型、最新一筆 2026-04-07（Claude Mythos Preview）；10-25 重抓只見「最後更新 09-08」，官方仍註明逾 16 小時的量測不可信（[METR](https://metr.org/time-horizons/)）。
- **OpenRouter 用量列表**：只有 10-18 那次讀到（首列 DeepSeek V4.1 Flash，週 35.9T tokens），10-25 又讀不到（[OpenRouter](https://openrouter.ai/rankings)）。
- **已確認不適用的替代**：llm-stats WebDev 榜只收 1 個模型；Vals 的 SWE-bench 頁已停更、Terminal-Bench 2.0 停在 06-04；Scale 的 Pro 榜停在 Opus 4.6 世代。

某個榜連續兩週抓不到，就會列在這裡；換不換由本站編輯決定。

## 評比方式索引（每榜比什麼、分數怎麼來）

看完排行榜知道「誰贏」後，這裡回答「贏在什麼題目上」。各榜按計分機制分四組。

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
  - **盲點**：已停更（見上方「目前沒有榜可看的工作，與移出的榜」）；題型偏演算法練習，離真實專案開發有距離。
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

- Claude 家內選型與實付：[[topics/model-comparison]] — 決定「我這份工作該用哪個 Claude 模型、實付差多少」；本頁只給跨家排名與算分方式。
- 各模型深度資訊：[[entities/fable-5]] · [[entities/opus-5]] · [[entities/sonnet-5]]
- 競品動態：[[topics/competitor-landscape]]
