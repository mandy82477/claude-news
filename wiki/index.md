# Wiki 目錄

**角色：** 地圖——讀一次就知道該去哪頁（哲學見 `wiki/CLAUDE.md`「資訊架構哲學」）
**收：** 慢變的路由事實——頁面存在、領域、狀態、一句鉤子
**不收：** 快變事實（日期／熱度／近況→頁面標頭，盤點用 Grep）；異動紀錄（→ [[log]]）；每日新聞（→ `news/`）
**讀法：** 整讀（本檔的存在意義就是便宜的一次讀）；查詢分流見 `wiki/CLAUDE.md`「搜尋策略」

**最後更新：** 2026-12-19

---

## 概覽

- [[overview]] — 當前 Claude / Anthropic 生態系整體局勢（🗓️ 週更）
- [[feature-radar]] — 新功能熱度追蹤、試用推薦與快速上手（每日更新）
- [[feature-radar-archive-2026-05]] — 2026-05 功能的完整詳細記錄

---

## 💻 開發實務入口

只放**答「怎麼做」**的頁面（接手 repo 該怎麼設定、卡住了先裝什麼、大 repo 怎麼並行、agent 該用哪種形態跑）；選什麼、出事了、要花多少的頁在各自領域的分頁下；產品動態與事件追蹤住各自的頁，整理後沉澱到這幾頁。工具的判斷（該裝哪個、證據多強）只在社群工具目錄，每週整理；各類工具現在誰大、誰在漲看「社群工具規模榜」。

| 我想…… | 去哪 |
|---|---|
| 接手／新建一個 repo，**官方**建議先做哪些設定（CLAUDE.md、LSP、探索） | [[topics/coding-workflow-guide]] 第 1、2a 段 |
| 改動大，要先規劃／寫規格，還是直接開工 | [[topics/coding-workflow-guide]] 第 3 段 |
| 我卡住了（帳單爆、額度快用完想被提醒、context 撐爆、agent 互踩、它說做完了沒做、agent 讀不懂大 repo、CLAUDE.md 寫了它不聽、被單一供應商綁住……），**社群首選**是哪個 | [[topics/community-tech-tools]]「我卡在這裡」決策表 |
| 我關心的某類工具，現在誰最大、本週誰在竄升（七日星數差，每日快照） | [[topics/skill-interest-watch]] 各類別（按開發流程段） |
| 它說做完了，我怎麼知道是真的——**官方**做法（要證據、`/goal`、Stop hook） | [[topics/coding-workflow-guide]] 第 6 段（驗證階梯）、第 9 段（要它出示證據） |
| 我想讓 agent 自己跑幾小時／過夜，該用哪個（`/goal`、subagent、dynamic workflows、agent teams、agent view、Managed Agents、Agent SDK） | [[topics/anthropic-agent-stack]]「你該用哪個」 |
| 升版前要知道什麼、該裝 stable 還是 latest | [[entities/claude-code-releases]]「現在該跟哪條」＋[[feature-radar]]「⚠️ 升級前要知道的預設值與破壞性變更」 |
| 用 hook 或權限規則擋危險指令（`rm -rf` 之類），hook 擋不擋得住 | [[entities/claude-code-features#hooks：事件、失效模式與能不能當防線]] |
| subagent 有哪幾種型別、要讓多個 subagent 同時跑該選哪種 | [[entities/claude-code-features#Subagent 型別差異對照]] |
| 要花多少、怎麼被計費；額度掉得特別快是 bug 還是正常 | [[entities/pricing]]「事故現在還在發生嗎」 |
| code review 該用哪個入口、一次多少錢（官方各入口的方案限制與計費；本庫刻意不推薦單一社群工具） | [[topics/coding-workflow-guide]] 第 5 段 |
| 大型 codebase 的做法主線（並行／context／記憶／把關） | [[topics/community-large-codebase-workflow]] |
| 多個 agent 怎麼分工、隔離，隔離之後誰先合併、誰驗收（官方三條路對照與缺口） | [[topics/community-multi-agent]] |
| 跨 session 讓 Claude 記得專案脈絡（記憶、CLAUDE.md、context）：最常見的做法是什麼、收斂了沒 | [[topics/coding-workflow-guide]]「東西該放哪一層」（各做法的證據在 [[topics/community-memory]]） |
| 哪一層該放什麼：`CLAUDE.md`、`MEMORY.md`（auto memory）、規則檔——**官方**的分工與嚴格規則該放哪 | [[topics/coding-workflow-guide]] 第 1 段 |
| 我想寫一個 skill：description 怎麼寫才會觸發、社群踩過哪些地雷 | [[topics/community-skills]]「慣例與地雷」 |

---

## Entities（實體頁）

| 頁面 | 類型 | 領域 | 狀態 | 摘要 |
|------|------|------|------|------|
| [[entities/sonnet-5-6]] | model | 🤖 模型 | active | Claude Sonnet 5.6：2026-12-21 與 Opus 5.6 同日發布，與前代同價；v2.1.354 起為多數方案與供應商的預設 Sonnet；**thinking 關不掉** |
| [[entities/sonnet-5-5]] | model | 🤖 模型 | active（Legacy）| Claude Sonnet 5.5：2026-09-28 發布，牌價 $2/$10；官方已標 Legacy，預設已由 [[entities/sonnet-5-6]] 接手，該換到哪見頁首　↳ 子故事：[[entities/sonnet-5-5-archive]] |
| [[entities/sonnet-5]] | model | 🤖 模型 | active（Legacy） | Claude Sonnet 5：曾為預設 Sonnet（v2.1.197 起），1M context，$2/$10；09-28 起由 [[entities/sonnet-5-5]] 接手預設地位　↳ 子故事：[[entities/sonnet-5-archive]] |
| [[entities/haiku-5-5]] | model | 🤖 模型 | active | Claude Haiku 5.5：2026-10-07 發布，取代 Haiku 4.5，官方稱最便宜最快最具能力的小型模型，成本降約 75%；牌價 From $0.10/$0.50、1M context（已查實） |
| [[entities/claude-science]] | product | 🛠️ 工具/功能 | beta | Claude Science：科學家專用桌面 app（公開 beta），可稽核 artifact、本機／HPC／雲端 VM 皆可跑；Anthropic 宣布自行開發藥物 |
| [[entities/claude-explore]] | product | 🛠️ 工具/功能 | beta | Claude Explore：團隊與公開的 Claude artifacts 分享頁（beta，Web／Desktop），Enterprise 預設關閉、公開頁不含歐盟與英國 |
| [[entities/claude-code]] | product | 🛠️ 工具/功能 | active | Claude Code 母頁：現在什麼沒修好、該跟哪版；已知問題、版本、功能用法各一子頁　↳ 子故事：[[entities/claude-code-archive]]、[[entities/claude-code-features]]、[[entities/claude-code-known-issues]]、[[entities/claude-code-releases]]、[[entities/claude-mods]] |
| [[entities/opus-5-6]] | model | 🤖 模型 | active | Claude Opus 5.6：2026-12-21 發布，與 5.5 同價；v2.1.354 起為多數方案的預設 Opus；**擋區更大、預設要求 30 天資料留存** |
| [[entities/opus-5-5]] | model | 🤖 模型 | active（Legacy）| Claude Opus 5.5：2026-09-22 發布，$4/$20；官方已標 Legacy，預設已由 [[entities/opus-5-6]] 接手（Enterprise 除外），該換到哪見頁首　↳ 子故事：[[entities/opus-5-5-archive]] |
| [[entities/opus-5]] | model | 🤖 模型 | active（Legacy） | Claude Opus 5：2026-09-22 起官方改列 Legacy 仍可用，$5/$25；預設 Opus 已由 [[entities/opus-5-5]] 接手　↳ 子故事：[[entities/opus-5-archive]] |
| [[entities/opus-4-8]] | model | 🤖 模型 | active（Legacy） | Opus 4.8：SWE-bench Pro 69.2%、1M context；官方已列 Legacy、退役不早於 2027-05-28；現行遷移目標是 [[entities/opus-5-6]]　↳ 子故事：[[entities/opus-4-8-archive]] |
| [[entities/opus-4-7]] | model | 🤖 模型 | active（Legacy）| Opus 4.7 發布細節、思考深度爭議、cache 問題　↳ 子故事：[[entities/opus-4-7-archive]] |
| [[entities/pricing]] | policy | 💼 商業 | active | 訂閱方案（含月度 API 額度）、牌價與乘數、計費規則現況；額度掉得快先看分流　↳ 子故事：[[entities/pricing-archive]]、[[entities/pricing-history]]、[[entities/pricing-incidents]] |
| [[entities/mythos]] | model | 🤖 模型 | active（已解禁） | 高能力安全模型；Anthropic 研究稱中國 GLM-5.3 網攻能力已逼近 Mythos Preview（4% vs 6% 控制流劫持），跨越先前模型做不到的門檻　↳ 子故事：[[entities/mythos-archive]] |
| [[entities/bugcrawl]] | feature | 🛠️ 工具/功能 | beta | Anthropic 測試中的 Claude Code 漏洞偵測工具 |
| [[entities/claude-design]] | feature | 🛠️ 工具/功能 | active | Anthropic AI 設計工具（10-08 脫離 beta、獨立站 12-14 關）；同頁收 Motion（12-17 轉正式發布），Dashboards 已轉為 Claude Data |
| [[entities/claude-workspace-suite]] | feature | 🛠️ 工具/功能 | 正式發布 | Claude 內建的團隊協作三件組：Whiteboards、Sheets（12-17 轉正式發布，含 Free 方案）與 Claude Data（原 Dashboards，認證查詢與即時分享 12-17 轉正式發布） |
| [[entities/claude-meetings]] | feature | 🛠️ 工具/功能 | beta | Claude 以可見參與者身分加入 Google Meet、邊開會邊整理紀錄與待辦的 beta（Team／Enterprise，Auto-join 暫停中） |
| [[entities/claude-ship]] | product | 🛠️ 工具/功能 | beta | Claude Ship：Code Review、PR Steward、Claude Approvals 三個 GitHub PR agent；限 Team／Enterprise，按 token 另計費 |
| [[entities/claude-security]] | product | 🛠️ 工具/功能 | beta | Claude Security 資安產品，情境化安全評估，整合於 Claude Code 開發環境　↳ 子故事：[[entities/claude-security-archive]] |
| [[entities/openclaw]] | product | 💼 商業 | active | 第三方 agentic 工具，歷經禁令後恢復允許；信用池計費方案已於 06-16 暫停，用量仍計入訂閱額度　↳ 子故事：[[entities/openclaw-archive]] |
| [[entities/google-investment]] | event | 💼 商業 | resolved | Google 投資 400 億美元歷史記錄，含循環算力交易結構　↳ 子故事：[[entities/google-investment-archive]] |
| [[entities/bernanke]] | person | 👤 人物 | active | 前聯準會主席，2026-07-09 加入 Anthropic 長期利益信託（Long-Term Benefit Trust）董事會 |
| [[entities/boris-cherny]] | person | 👤 人物 | active | Claude Code 打造者與負責人，「Loops 是未來」設計哲學；07-17 稱同時執行數千個 Claude Code agent（出處已查實）　↳ 子故事：[[entities/boris-cherny-archive]] |
| [[entities/john-jumper]] | person | 👤 人物 | active | 諾貝爾化學獎得主（AlphaFold），2026-06-19 離開 Google DeepMind 加入 Anthropic（Reuters 確認）　↳ 子故事：[[entities/john-jumper-archive]] |
| [[entities/cat-wu]] | person | 👤 人物 | active | 2026-11-04 卸任 Claude Code 產品負責人；「AI 下一步是主動性（proactivity）」論述 |
| [[entities/andrej-karpathy]] | person | 👤 人物 | active | 近期加入 Anthropic，CLAUDE.md 四條規則、「最小必要 context」費用控管原則 |
| [[entities/fiona-fung]] | person | 👤 人物 | active | Anthropic 工程副總裁；「Claude Code 讓工程師更孤獨；coding 不再是瓶頸」論述（2026-06-22） |
| [[entities/michael-graczyk]] | person | 👤 人物 | active | Anthropic 工程師；2026-12-28 公開主張「特定情境下應允許 Claude 致命」，貼文隨後遭本人刪除　↳ 詳見 [[topics/ai-agent-safety-cyber]] |
| [[entities/chris-olah]] | person | 👤 人物 | active（單一來源）| Anthropic 共同創辦人、AI 可解釋性研究先驅；2026-05-26 梵蒂岡封論揭幕演講；10-09 WSJ 稱「另一位共同創辦人」修補形象，未具名、不指向本人（詳見頁內標記） |
| [[entities/chris-ciauri]] | person | 👤 人物 | active | Anthropic 國際業務總監；首爾記者會稱出口管制「數日內」解禁（2026-06-18，07-01 解除） |
| [[entities/dario-amodei]] | person | 👤 人物 | active | Anthropic CEO：AI 風險論述與政府監管立場；九、十月六位公開批評者（黃仁勳、LeCun、Lonsdale 等）對照見頁內　↳ 子故事：[[entities/dario-amodei-archive]] |
| [[entities/daniela-amodei]] | person | 👤 人物 | active | Anthropic 共同創辦人兼總裁；與兄長 Dario 共同經營公司，2026-11-25 IPO 期間合計出售 5.61 億美元股票 |
| [[entities/teresa-carlson]] | person | 👤 人物 | active（單一來源）| 前 Microsoft、AWS 高管；2026-07-07 加入 Anthropic 主導公部門（public sector）業務；職稱已查證，到任日期官方仍未公開（FedScoop）|
| [[entities/kevin-buzzard]] | person | 👤 人物 | active | Imperial College London 數學教授、Xena Project 主持人，主持 EPSRC 資助的 FLT Lean 形式化計畫；2026-09-04 公開回應 Anthropic 搶先完成形式化（「Anthropic has beaten me to it」）|
| [[entities/levent-alpoge]] | person | 👤 人物 | active（單一來源）| Anthropic 數學家；2026-12-16 部落格連署呼籲譴責其 Lean 證明專案的做法（指控刻意混淆程式碼 ❓）；12-19 公開道歉，稱一半是自己、一半是 Claude 打斷整理流程|
| [[entities/opencode]] | product | 💼 商業 | active（快速成長）| Claude Code 主要開源替代品，157K 開發者分流，OpenCode-power-pack 移植官方 11 個 skills　↳ 子故事：[[entities/opencode-archive]] |
| [[entities/claude-tag]] | feature | 🛠️ 工具/功能 | beta | Claude Tag：Slack-native AI 協作工具，可讀取頻道上下文、跨 session 記憶、主動完成任務；Anthropic 內部 65% 程式碼由其生成 |
| [[entities/claude-skills]] | feature | 🛠️ 工具/功能 | active | Claude Skills：官方 Skills 產品線與生態單一入口——六大控制層之一，官方小企業/教師技能包、平台支援、第三方移植動態；怎麼寫、慣例與地雷歸 [[topics/community-skills]]　↳ 子故事：[[entities/claude-skills-archive]] |
| [[entities/cowork]] | product | 🛠️ 工具/功能 | active（09-17 起與聊天介面合併） | 與聊天介面合併為單一 Claude；同步推出 [[entities/claude-docs]]、[[entities/claude-slides]]（beta），先於 Pro／Max 開放　↳ 子故事：[[entities/cowork-archive]] |
| [[entities/claude-docs]] | feature | 🛠️ 工具/功能 | active | 官方文件工具，2026-09-17 隨 Cowork／Chat 合併同步推出，可直接在 Claude 對話中建立、編輯文件；所有方案含 Free 可用（10-08 起） |
| [[entities/claude-slides]] | feature | 🛠️ 工具/功能 | active | 官方簡報工具，2026-09-17 隨 Cowork／Chat 合併同步推出，可直接展示或下載為 PowerPoint／PDF；所有方案含 Free 可用（10-08 起） |
| [[entities/fable-5]] | model | 🤖 模型 | active | Fable 5、5.1 與 5.2 三代：該不該用、多少錢、模型 ID、升級會壞什麼的速答在頁首；5 已轉 Legacy，退役不早於 2027-06-09；護欄會擋什麼見「Claude 會擋哪些正當工作」　↳ 子故事：[[entities/fable-5-archive]] |
| [[entities/tom-brown]] | person | 👤 人物 | active（單一來源）| Anthropic 共同創辦人（GPT-3 共同作者）、算力負責人；2026-06-25 接管與白宮的出口管制談判，促成 Mythos 5 解封；10-09 WSJ 稱「另一位共同創辦人」修補形象，未具名、不指向本人（詳見頁內標記） |
| [[entities/tom-blomfield]] | person | 👤 人物 | active| 前 Monzo 共同創辦人，2026-07-13 加入 Anthropic（2026-09-20 查證確認到任與職稱）|
| [[entities/claude-for-teachers]] | product | 🛠️ 工具/功能 | active | Anthropic 面向美國通過認證 K-12 教師的免費方案，開放進階 Claude 功能與教學技能庫，對接全美 50 州學術標準 |
| [[entities/tino-cuellar]] | person | 👤 人物 | active | Anthropic 首任 Chief Global Affairs Officer（2026-08-05 到任），前 Carnegie Endowment for International Peace 總裁、加州最高法院大法官 |
| [[entities/robert-mahari]] | person | 👤 人物 | active（單一來源）| Anthropic「Claude for Legal」負責人（2026-08-07 任命；哈佛／MIT JD-PhD、史丹佛 CodeX 副主任、Akiva AI 創辦人，職掌為法律垂直的 GTM，2026-09-13 查證）|
| [[entities/jensen-huang]] | person | 👤 人物 | active | Nvidia 執行長；2026-08-26 財報電話會議說對投資 OpenAI／Anthropic「唯一的後悔是投得不夠多、不夠早」（已查實）|
| [[entities/amir-salek]] | person | 👤 人物 | active | Google TPU 專案創辦人（2013–2022，經手前七代）；2026-08 加入 Anthropic compute 團隊，向 James Bradbury 匯報（Bloomberg 查證 2026-09-06）|
| [[entities/evan-hubinger]] | person | 👤 人物 | active | Anthropic 安全研究員；2026-09-09 公開估計 AI 十年內導致人類全滅機率逾 10%（BBC 具名報導） |
| [[entities/jack-clark]] | person | 👤 人物 | active | Anthropic 共同創辦人、政策主管；12-16 稱 AI 奇點今夏已啟動，12-17 稱 2027 年 AI「比今年難十倍」（先前兩篇未具名報導已確認是他）；頁內彙整 AI 時程預測 |
| [[entities/david-sacks]] | person | 👤 人物 | active（單一來源）| 川普政府 AI 與密碼貨幣事務負責人；2026-12-15 向 Fox News 稱 Anthropic 的「AI 偽善需要被點名」（政策論辯另一方） |
| [[entities/jacob-coxon]] | person | 👤 人物 | active（單一來源）| 前 OpenAI／Anthropic pretraining 研究員；2026-09-09 指控兩家公司衝向自我改進超級智能，2026-10-10 稱九成把握中國間諜已滲透美國 AI 公司 |
| [[entities/arthur-mensch]] | person | 👤 人物 | active（單一來源）| Mistral 執行長；2026-12-21 在 X 公開批評 Anthropic 限制 LLM 研究一事「不是報答你從別人那裡學到的東西的好方法」，完整脈絡未附 |
| [[entities/joe-benton]] | person | 👤 人物 | active | 前 Anthropic 安全研究團隊負責人；2026-09-10 接受 NBC News 首次專訪，警告先進 AI 研究進展恐失控 |
| [[entities/josh-engels]] | person | 👤 人物 | active | 前 Google DeepMind AI 安全研究員；2026-09-10 接受 NBC News 首次專訪，稱「這裡面沒有大人在把關」|
| [[entities/simon-willison]] | person | 👤 人物 | active | 獨立開發者／部落客，全站引用最多的第一手觀點來源（114 次／15 頁）；多筆 Boris Cherny、Dario Amodei 聲明的原文轉引管道　↳ 子故事：[[entities/simon-willison-archive]] |
| [[entities/mustafa-suleyman]] | person | 👤 人物 | active | Microsoft AI 執行長；2026-09-16 批評 Anthropic 對 Claude「類人化」論述有「災難性影響」風險，並抨擊其 AI 意識說法（Bloomberg／BBC／Axios）|
| [[entities/michael-burry]] | person | 👤 人物 | active | 知名放空交易員（《大賣空》原型人物）；2026-09-17 在 X 批評 OpenAI、Anthropic 等公司高層呼籲放慢 AI 發展是「自利」之詞 |
| [[entities/sridhar-vembu]] | person | 👤 人物 | active（單一來源） | Zoho 共同創辦人；2026-09-23 稱 Anthropic 等「可以自己放慢」，批的是要別人停、自己照投（Economic Times 轉載） |
| [[entities/joe-lonsdale]] | person | 👤 人物 | active（單一來源） | Anthropic 投資人；2026-09-25 稱 OpenAI 與 Anthropic 渲染風險是為了影響政策，同時說以投資 Anthropic 為榮（Reuters） |
| [[entities/thariq-shihipar]] | person | 👤 人物 | active | 原 Anthropic Claude Code 團隊成員，媒體稱 2026-11-25 前後宣布加入 OpenAI；此前具名證實 Opus 5／Fable 5 系統提示詞精簡、澄清中國偵測機制爭議 |
| [[entities/yann-lecun]] | person | 👤 人物 | active | AI「教父」、Meta 前首席 AI 科學家；2026-10-01 公開批評 [[entities/dario-amodei]] 看待 AI 風險的方式「deluded」「crazy」且不懂資安（Fortune 專訪） |
| [[entities/fei-fei-li]] | person | 👤 人物 | active | World Labs 創辦人；2026-09-29 隨 AMD 以約 82 億美元收購 World Labs 出任 AMD 首席科學家　↳ 詳見 [[topics/ai-talent-flow#對各公司的影響]] |
| [[entities/jamie-dimon]] | person | 👤 人物 | active | 摩根大通執行長；2026-10-06 警告 Anthropic 的 Mythos AI 讓網路風險提高 10 倍，彙整 07-16／08-10／10-06 三次公開表態 |
| [[entities/linus-torvalds]] | person | 👤 人物 | active（單一來源） | Linux 創造者；2026-10-12 被發現用 Claude Code 開發新 kernel 分支 `noref-filemap-read-with-llm`（Phoronix） |
| [[entities/eric-schmidt]] | person | 👤 人物 | active | 前 Google 執行長；持有 Anthropic 約 1% 股權一事於 IPO 前曝光（Bloomberg／Quartz／Reuters，2026-10-20） |
| [[entities/christopher-stubbs]] | person | 👤 人物 | active | 哈佛大學前科學院長、實驗物理學家；2026-10-21 加入 Anthropic 長期利益信託（Long-Term Benefit Trust） |
| [[entities/krishna-rao]] | person | 👤 人物 | active | Anthropic 財務長（CFO）；2026-08-14 主導早期 IPO 投資人會議（CNBC），2026-10-27 隨 S-1 提交迎來上任以來最關鍵考驗（Fortune） |
| [[entities/claude-duet]] | product | 🛠️ 工具/功能 | active | Opus 5.5 驅動的主動式 agent，獨立 app（iOS／Android，電腦走 claude.ai）；2026-10-21 研究預覽，2026-12-10 正式發布、開放逾 150 國免候補名單（Enterprise 洽業務） |
| [[entities/addy-osmani]] | person | 👤 人物 | active | 前 Google Cloud AI 總監；2026-11-03 查證確認已轉職加入 Anthropic，任 Member of Technical Staff 負責 Claude Code |
| [[entities/jasjeet-sekhon]] | person | 👤 人物 | active（單一來源） | Google DeepMind 前策略長；2026-11-16 The Information 報導離職加入 Anthropic，新職位名稱與到職時間未見報導 |
| [[entities/claude-personal-finance]] | feature | 🛠️ 工具/功能 | beta | Claude Personal Finance：2026-11-05 推出，連結銀行/信用卡/貸款/投資帳戶供 Claude 分析消費狀況；方案範圍、資料邊界與安全機制官方尚未載明 |
| [[entities/gary-marcus]] | person | 👤 人物 | active | AI 評論家；多次公開批評 Anthropic（估值敘事、IPO 流通股比例），2026-11-19 建頁彙整其歷次具名表態 |
| [[entities/vas-narasimhan]] | person | 👤 人物 | active（單一來源） | Anthropic 董事會成員、Novartis 執行長；2026-11-20 公開表示看好用 AI 解決藥物研發「生物學延遲」問題 |
| [[entities/satya-nadella]] | person | 👤 人物 | active（單一來源） | Microsoft 執行長；2026-11-22 公開承認 VS Code 稱霸十年後六個月內被 Claude Code 搶走存在感（Windows Latest，未附具名或數量佐證） |
| [[entities/max-tegmark]] | person | 👤 人物 | active（單一來源） | MIT 物理學教授、Future of Life Institute 創辦人；2026-11-24 稱 Anthropic 員工私下談論「奪取世界」（Novara Media，未附具體對話紀錄或第二方證實） |
| [[entities/neel-nanda]] | person | 👤 人物 | active | Google DeepMind 可解釋性團隊負責人；2026-12-19 辭職並警告 AI 風險堪比「核災」，多家媒體具名確認　↳ 詳見 [[topics/ai-talent-flow]] |
| [[entities/sholto-douglas]] | person | 👤 人物 | active | Anthropic 員工；2026-12-26 公開承認 Opus 5.6 對規則與護欄過於偏執，稱是內部生產力單一最大拖累　↳ 詳見 [[topics/claude-research-use-restrictions]] |
---

## Topics（進行中議題）

> Topics 頁面本身無「類型」欄位，故表格僅三欄（領域 / 狀態 / 摘要），為刻意設計差異（Entities 四欄含類型）。

| 頁面 | 領域 | 狀態 | 摘要 |
|------|------|------|------|
| [[topics/claude-code-experimental]] | 🛠️ 工具/功能 | ongoing | Claude Code 實驗功能追蹤：出貨 build 裡先出現、還沒公告的旗標，四階狀態機（出現→有人談→官方承認→出貨/移除），每階要證據；09-15 建頁，基線 2.1.272 |
| [[topics/claude-research-results]] | 🤖 模型 | ongoing | Claude 參與的科研與數學聲稱兌現了幾次、哪些被獨立驗證過（黎曼猜想草稿、黑洞兩題、橢圓曲線紀錄等） |
| [[topics/model-comparison]] | 🤖 模型 | ongoing | 模型選型對照：這個工作用哪款、會怎麼吃額度、現在到底是哪個模型在跑與怎麼換回來；跨家排名指向排行榜 |
| [[topics/model-task-leaderboard]] | 🤖 模型 | ongoing | 🗓️ 週更 每個工作現在哪個模型最強：13 種工作的第一名、Claude 排第幾、數字是誰量的；跨家比較的主入口，Claude 家內選型見模型選型對照 |
| [[topics/other-models]] | 🤖 模型 | ongoing | 別家模型用不用得到、怎麼跟 Claude 並用或在被擋時切過去；誰最強看排行榜 |
| [[topics/anthropic-commitments]] | 🏛️ 政策/安全 | monitoring | 承諾兌現追蹤：「Anthropic 說過要做的事做了嗎」——官方承諾/拒絕建檔，狀態變化時每日更新 |
| [[topics/code-quality-decline]] | 🌐 社群 | ongoing | 「變笨了」三條線：04 月那次官方已結案，06 月起 token 異常官方沒說法且追它的 issue 已被機器人自動關掉、Opus 5 品質觀感官方只說轉給模型調校；先知道你釘不住你選的模型　↳ 子故事：[[topics/code-quality-decline-archive]] |
| [[topics/competitor-landscape]] | 💼 商業 | ongoing | 對手雷達（誰最該重新比價）：Google 以 Gemini Helium 低價與 Neon 居首；Meta 三層訂閱打價格戰 + 中國陣營「免費夠用」+ 開源旗艦權重釋出，戰場從「誰更強」移到「誰更便宜」　↳ 子故事：[[topics/competitor-landscape-archive]] |
| [[topics/community-tech-tools]] | 🌐 社群 | ongoing | 🗓️ 週更：先查「我卡在這裡」症狀決策表拿首選，再看有人實際在用的 30 個工具 |
| [[topics/skill-interest-watch]] | 🌐 社群 | ongoing | 🗓️ 每日快照 社群工具規模榜：各類工具在 GitHub 上現在誰最大、本週誰在漲；該裝哪個每類附一行連到社群工具目錄症狀列；機器產出，星數是規模不是品質 |
| [[topics/community-tech-patterns]] | 🌐 社群 | ongoing | 社群做法總覽：21 類依讀者會問的問題分成 8 個子頁，每頁有目前結論與逐則證據；已收斂的方向看 [[topics/community-pattern-trends]]　↳ 子故事：[[topics/community-cost]]、[[topics/community-creative-tools]]、[[topics/community-guardrails]]、[[topics/community-integrations]]、[[topics/community-interfaces]]、[[topics/community-memory]]、[[topics/community-multi-agent]]、[[topics/community-skills]] |
| [[topics/community-large-codebase-workflow]] | 🌐 社群 | ongoing | 🗓️ 週更 大型 codebase 規模化開發主線——每條線先給「現在的答案」，再列子問題表；每個做法的證據見 [[topics/community-tech-patterns]] |
| [[topics/community-pattern-trends]] | 🌐 社群 | ongoing | 🗓️ 週更 社群做法收斂成的九個方向：各自怎麼走到今天、你現有設計可以回頭檢查什麼；每種做法的原始證據與成熟度見 [[topics/community-tech-patterns]] |
| [[topics/community-tech-discussions]] | 🌐 社群 | ongoing | 社群觀念爭論盤點 9 場：4 場還在吵、5 場僵住、暫無已吵出共識；最新一則落在「會不會依任務用途暗中放水」，每場標最後一則證據的日期與官方說法　↳ 子故事：[[topics/community-tech-discussions-archive]] |
| [[topics/llm-wiki-pattern]] | 🌐 社群 | monitoring | Karpathy 式 LLM wiki 模式：三層＋三動作怎麼設計、外面九種公開實作各自最有辨識度的一招，以及本庫對照下來有什麼、缺什麼 |
| [[topics/safety-china-trust-dispute]] | 🏛️ 政策/安全 | resolved | 中美 AI 工具信任對峙：代理偵測指控 → 企業禁用 → 官方後門警示 vs 07-10 否認。記到 07-11，之後見 [[topics/anthropic-government-policy]]　↳ 子故事：[[topics/safety-china-trust-dispute-archive]] |
| [[topics/ai-agent-safety]] | 🏛️ 政策/安全 | ongoing | AI agent 安全入口：現在什麼打得到你、官方擋到哪（沙箱才是安全邊界，Auto 與 deny-list 都不是）；提示注入、注入防法與別家 agent 中招、產品漏洞與誤操作、網攻與防守方放行各一個子頁　↳ 子故事：[[topics/ai-agent-safety-archive]]、[[topics/ai-agent-safety-cyber]]、[[topics/ai-agent-safety-injection-defense]]、[[topics/ai-agent-safety-product-vulns]]、[[topics/ai-agent-safety-prompt-injection]]、[[topics/ai-eval-boundary-incidents]] |
| [[topics/anthropic-government-policy]] | 🏛️ 政策/安全 | ongoing | 出口管制已解除；現有九條線在動——五角大廈供應鏈風險黑名單上訴法院維持（09-25）、FTC 產品風險調查已發傳票（10-15），另三條已改到你的 Claude　↳ 子故事：[[topics/anthropic-government-policy-archive]] |
| [[topics/official-community-gap]] | 🛠️ 工具/功能 | ongoing | 社群喊的痛，官方補了哪幾個、哪幾個還沒補、為什麼沒補　↳ 子故事：[[topics/official-community-gap-archive]] |
| [[topics/anthropic-agent-stack]] | 🛠️ 工具/功能 | monitoring | 官方 agent 積木總覽：九塊積木各自為什麼出、讓你多做出什麼、怎麼疊；選型表與六層架構收附錄　↳ 子故事：[[entities/managed-agents]]、[[entities/managed-agents-archive]] |
| [[topics/anthropic-product-matrix]] | 🛠️ 工具/功能 | ongoing | 產品 × 功能對照表：Claude app、Claude Code、Tag、Platform、Duet 五欄 × 15 項功能，每格附官方來源；產品專屬功能與專用版另列 |
| [[topics/coding-workflow-guide]] | 💻 開發實務 | ongoing | 🗓️ 週更（官方指南每日） 程式開發實戰手冊：用 Claude Code 寫程式時，每個流程階段官方怎麼做、社群補了什麼、哪裡還沒有答案——照階段查，不照工具查 |
| [[topics/enterprise-cost-management]] | 💼 商業 | monitoring | 企業規模採用 Claude 的成本結構挑戰：Uber/Microsoft 案例、缺失工具、因應策略；11-23 新增即時成本控管功能報導　↳ 子故事：[[topics/enterprise-cost-management-archive]] |
| [[topics/enterprise-tool-tracker]] | 💼 商業 | monitoring | 大型企業現在用哪套 AI 編碼工具、換過什麼；Alibaba 已禁用 Claude Code　↳ 子故事：[[topics/enterprise-tool-tracker-archive]] |
| [[topics/anthropic-business]] | 💼 商業 | ongoing | Anthropic 的錢現在怎樣：指標表與 IPO 一句；往下鑽合作與算力（含跟 Google／Amazon／Microsoft 的關係）、風險與商業模式、上市與財報（含掛牌後股價離發行價多遠）　↳ 子故事：[[topics/anthropic-business-archive]]、[[topics/anthropic-business-risks]]、[[topics/anthropic-ipo]]、[[topics/anthropic-partnerships-compute]] |
| [[topics/market-signals]] | 💼 商業 | ongoing | 投資訊號判讀（每日，判讀分四條子線）：先列買得到的標的，再照分析師六問逐則判，兩週後結算（教學型事件研究，非投資建議；事實在商業各頁）　↳ 子故事：[[topics/market-signals-archive]]、[[topics/market-signals-compute]]、[[topics/market-signals-customers]]、[[topics/market-signals-ipo]]、[[topics/market-signals-legal]] |
| [[topics/market-lessons]] | 💼 商業 | ongoing | 投資判讀教材（週更）：判讀沉澱出的課程表（一課一列、押對了嗎）、未上市消息線各走到哪、S-1 先看五處 |
| [[topics/recursive-self-improvement]] | 🏛️ 政策/安全 | ongoing | AI 遞歸自我改進：**官方 11-30 把下一個模型的預訓練延後至少六週，先補強權重防護與對齊**；官方量化自評與 RSP 門檻判定在子頁　↳ 子故事：[[topics/claude-research-use-restrictions]]、[[topics/recursive-self-improvement-archive]]、[[topics/rsi-company-disclosures]]、[[topics/rsi-warnings-reactions]] |
| [[topics/ai-talent-flow]] | 💼 商業 | ongoing | AI 實驗室人才流動與對各公司影響：Neel Nanda 12-19 辭職示警、Discovery Loop 募得 12 億美元；DeepMind 淨流出、Anthropic 主要承接；AMD 以約 82 億美元收購 World Labs　↳ 子故事：[[topics/ai-talent-flow-archive]] |
