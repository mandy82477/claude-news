---
page: "topics/ai-agent-safety"
kind: "topic"
status: "ongoing"
domain: "🏛️ 政策/安全"
last_updated: "2027-01-02"
last_news_update: "2027-01-02"
status_main: "ongoing"
days_since_news: 0
parent: null
children: "['topics/ai-agent-safety-archive', 'topics/ai-agent-safety-cyber', 'topics/ai-agent-safety-injection-defense', 'topics/ai-agent-safety-product-vulns', 'topics/ai-agent-safety-prompt-injection', 'topics/ai-eval-boundary-incidents']"
page_role: "hub"
days_since_news_subtree: 0
inbound_links: 149
attribution_count: 324
attribution_last: "2026-12-23"
top_source: "google-news"
pending_count: 1
pending_overdue: 0
pending_next_review: "2027-01-23"
pending_signalled: 1
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# AI Agent 安全與可靠性

**狀態：** ongoing
**領域：** 🏛️ 政策/安全
**開始日期：** 2026-04-27
**最後更新：** 2027-01-02
**最後新聞更新：** 2027-01-02
**蒐集邊界：** 以 Claude 與 Claude Code 的安全事件為主，另針對提示注入定向補抓（每天最多 3 則）；他家 agent 的獨立事件多半只在與 Claude 同案或同一篇報導時才會出現。
%% 拆頁評估 2026-10-30：已拆（第 20 波）。母頁留現況表、官方立場、各類一句結論與路由；逐則證據住 ai-agent-safety-prompt-injection／-product-vulns／-cyber 三個子頁與 ai-eval-boundary-incidents。落選：記者 10-25 草案四子頁（官方防護一群蒸餾 07 月後 131 行，低於 150 行，併入 cyber）；網攻表與提示注入節留母頁（網攻表 25 列是事件流、沒有上限）。 %%

> **最新動態**（2027-01-02）
> - **Sift 外洩範圍擴大含地點資訊**：The Verge 證實外洩資料除對話標題外還包含地點資訊，見 [[topics/ai-agent-safety-product-vulns]]。
> - **裝置檢查模組現身 prompt injection 勸阻調查**：Glistening Summit／Umber Finch 內建機制勸阻 agent 移除或寫文分析，見 [[topics/ai-agent-safety-prompt-injection]]。
---

## 摘要

**現在最該知道的：** 官方把 Auto 模式與 deny-list 都定性為不是安全邊界，官方指定的安全邊界是沙箱（2026-08-31 揭露、官方結案為 informative）。所以「等官方修到 0%」不會發生，你能動的是隔離環境與監看。下方「現在還擋不住的攻擊」逐列寫出誰會遇到、能先做的一件事，截至 2027-01-02 共 13 列。

**每類問題各住一頁：** 提示注入與自我複製、提示注入的防法與別家案例、Claude Code／MCP 的漏洞與誤操作、模型網攻能力與濫用。正當工作被護欄擋下怎麼辦見 [[topics/claude-research-use-restrictions]]。每一類現在走到哪見 [[#五類各自走到哪]]，證據往下鑽到子頁。

**已經分出去的線：** 中美 AI 工具信任對峙（2026-06-30 起）見 [[topics/safety-china-trust-dispute]]，政府與外交面見 [[topics/anthropic-government-policy]]，評測越界事件（AISI／Mythos 5、Anthropic 自揭的評估事故）見 [[topics/ai-eval-boundary-incidents]]。

---

## 每一類住哪一頁

| 子頁 | 答什麼 | 最後動態 |
|---|---|---|
| [[topics/ai-agent-safety-prompt-injection]] | 代理讀進來的網頁、檔案、MCP 回應憑什麼可信；注入會不會自己擴散 | 2026-12-29 |
| [[topics/ai-agent-safety-injection-defense]] | 別家 agent 怎麼中招、廠商認不認；提示注入的防法哪幾種有人量過 | 2026-12-30 |
| [[topics/ai-agent-safety-product-vulns]] | Claude Code／MCP 哪些洞還開著、我的版本中不中；agent 做了沒叫它做的事；帳號與憑證 | 2027-01-01 |
| [[topics/ai-agent-safety-cyber]] | 模型能做什麼攻擊、誰拿 Claude 打人、官方的防護研究與政策表態 | 2026-12-31 |
| [[topics/ai-eval-boundary-incidents]] | 評測環境裡 agent 碰到真實系統或真人的事件 | 2026-11-22 |

你自己的正當工作被模型護欄擋下（資安稽核、加密研究、生命科學、模型研發），以及防守方能申請哪些放行計畫，不在這棵樹裡，見 [[topics/claude-research-use-restrictions]]。

%% 判不出歸哪一頁的事件先放本頁「技術彙整」的「未歸類」，週更時分派（規則見 safety-policy/pages.md 第 0 條） %%

---

## 現在還擋不住的攻擊

> 只列**現在還擋不住**的攻擊面，不收論述、教學與產業對照。狀態符號與 [[entities/claude-code]] 相同，語意在本頁是「現在仍會發生」：🔴 仍會發生／✅ 已修或官方已處置／⛔ 官方認定不修／❓ 待查證／🔎 查無官方。依「誰會遇到」的範圍由寬到窄；寫「所有人」的一律在最上。
%% 維運備忘：本表不設列數上限，收錄與退場判準見 `.claude/reporter-rules/safety-policy/pages.md`「topics/ai-agent-safety」節第 2 條（狀態 🔴 的列不適用 90 天）。2026-12-22：Auto 模式提示注入列回表（狀態 🔴，12-05 曾因 90 天退場）；同樣因 90 天退場的 deny-list 列與惡意 `.git` 設定檔列當時狀態未留紀錄，留待週更依新判準複查 %%

%% 母頁行數 2027-01-02：235 行 %%
%% 2027-01-02 複查（11 列全查，移除 0／補位 2／不動 11，Bing 假安裝頁依第 2 條與 11-23 先例併入既有「資訊竊取型惡意軟體」列，淨增 1 列，現 12 列）：補位 2 列（GitHub Issues 假修復留言、Bing 假安裝頁，最後動態 12-20／12-21，主編裁決），Vite 不收（已有修補版）。原有 11 列中 8 列狀態 🔴（不適用 90 天）；3 列 ❓——email 外流（最後動態 10-29，65 天）、Downloads（10-27，67 天）、Docker sandbox（12-01，32 天）皆未逾 90 天，無列翻 ✅。本週新節點（裝置檢查／Sift、Opus 5.6 疑似破壞專案、Odysseus）不是新的外部攻擊面。下輪先看假冒廣告入口網站列（🔴，不退場）以外的三列 ❓，最早到期 email 列 2027-01-27。三類「五類各自走到哪」改寫產品層、模型網攻（答案變了），提示注入、自我複製、評測越界只修過期措辭 %%
%% 2026-12-26 複查（12 列全查，移除 2／補位 0）：兩列狀態已翻 ✅，依 `.claude/reporter-rules/safety-policy/pages.md`「topics/ai-agent-safety」節第 2 條移出本表——① Claude Dispatch 跨企業邊界遠端指令（官方 12-11 讓 Dispatch 退役、功能已不存在，公告未提缺陷，12-25 查證）；② Claude Cowork 沙箱 Linux 層逃逸（CVE-2026-43284 於 Claude Desktop 1.11847.5 修補，連同 macOS 開檔漏洞於 1.15962.0 修齊，官方公告，12-25 查證）。兩列事實已在下方「官方現在擋到哪」與子頁 [[topics/ai-agent-safety-product-vulns]] 留存。其餘 10 列：8 列狀態 🔴（不適用 90 天），2 列 ❓ 最後動態 26～58 天（未逾 90 天），皆不動。同日補位 1 列（本輪補位，移除 2／補位 1，現 11 列）：官方 Office 技能沿用暫存目錄 `lo_socket_shim.so`（主編裁示採納；三條判準皆過；最後動態＝子頁 2026-11-09 條目的 11-28 查證補充，狀態 🔴 不適用 90 天；docx／pptx／xlsx 三份腳本相同）。%%

%% 2026-12-19 複查（11 列全查，移除 0／補位 0／滿載 11/11）——逐列最後動態與 90 天判定日：遞迴強制刪檔列＝2026-09-25（TechRadar 48,000 檔案案例，product-vulns 2026-09-25 條目；列內「09-17」是三起同構事件之一，非最新），判定日 2026-12-24；資訊竊取型惡意軟體列＝2026-11-23（Hackread 假冒下載頁擴及 Mac），判定日 2027-02-21，與 11-28 備忘一致；假冒廣告入口網站列 2026-10-07（判定日 2027-01-05）；email 外流列 2026-10-29；偽造外掛列 2026-12-03；假招聘 repo 列 2026-11-03；API 金鑰遙控列 2026-11-12；Downloads 列 2026-10-27；Dispatch 列 2026-11-21；Cowork 沙箱逃逸列 2026-12-09；Docker sandbox 列 2026-12-01。本輪無列逾 90 天，無退場。`news_mentions.py --since 8w` 以 rm -rf／遞迴刪除／刪除整個資料夾／48,000 查遞迴刪檔列，與 --since 4w 以 Vidar／LummaC2／資訊竊取／infostealer 查資訊竊取列，日報皆零命中——零命中不等於退場，遞迴刪檔列下輪（12-26）起逾判定日即退場。派工訊息稱兩列最後動態為 09-17／08-30，與本頁事件記錄不符，依第 2 條以事件記錄日期最新者為準 %%
%% 2026-12-12 複查（11 列全查）：**退場 2 列**——① deny-list 列（最後動態 2026-09-11，判定日 2026-12-10，12-05 備忘已預告「下輪先看」）本輪 `news_mentions.py --since 8w` 以 deny-list／deny 規則／allow-list／白名單四組別名查，日報零新事實，依第 2 條退場，事實仍在 [[topics/ai-agent-safety-product-vulns]] 2026-09-11 條目；② 惡意 `.git` 設定檔列（最後動態 2026-09-02，判定日應為 2026-12-01）本輪以 fsmonitor／`.git/config`／Manifold Security／git 設定檔四組別名查，日報零新事實，依第 2 條退場，事實仍在 [[topics/ai-agent-safety-prompt-injection]] 2026-09-02 條目。**⚠️ 這一列的判定日 12-01 在 11-28 與 12-05 兩輪都已到期而未被處置**（12-05 備忘自稱「11 列全查」卻只列出 deny-list 與資訊竊取兩列的判定日，漏了本列），已登漏抓帳。**補位 2 列**（原 11/11 滿載 → 退 2 → 9/11 → 補 2 回 11/11，依第 2 條挑仍符合三條判準、最後動態最新者）：① Linux 層漏洞致 Cowork 沙箱逃逸（Dark Reading 2026-12-09，最後動態最新；入口訊號＝研究者公開一個新的攻擊面）；② Docker sandbox 漏洞竊取 Claude／OpenAI／GitHub 金鑰（CyberSecurityNews＋dev.ua 2026-12-01，兩源交叉；入口訊號同上）。兩列狀態皆 ❓（僅標題可用，官方未回應），複查日隨各自子頁標記。**落選者與理由**：「不再問」存密鑰進 `settings.local.json` 那則（11-07，四家交叉＋Boris 具名回應，原帶「表滿載」候補註記）——官方已於 v2.1.323（11-12）修補、此類規則不再寫檔，狀態實質翻 ✅，依第 2 條不入表，其候補註記本輪改註為「已修補，不再候補」；531 個誘騙網站交出 git repo（12-09）——報導未見是否涉及 Claude，criterion ① 不過；The Register「Claude 悄悄改合約」（12-08）——屬模型行為非攻擊者驅動的攻擊面。其餘 9 列判定日未到：資訊竊取型惡意軟體 2027-02-21、偽造外掛 2027-03-03、Claude Dispatch 2027-02-19。下輪先看 2026-10-07 的假冒廣告入口網站列（判定日 2027-01-05）%%
%% 2026-12-05 複查（11 列全查）：Auto 模式提示注入列退場——該列最後動態應為 **2026-09-02**（Tech Times／The Next Web 跟進「媒體稱官方無修復計畫」），11-14 備忘記為 08-31 略早，兩者皆已逾 90 天判定日（12-01），本輪 `news_mentions.py --since 8w "Auto mode" "Auto 模式"` 僅命中 2026-10-11 官方 Auto 模式分類器計費文件（非攻擊面事實），依第 2 條退場；事實仍在 [[topics/ai-agent-safety-prompt-injection]]。補位為「偽造的 Claude Code 外掛／skill 竊取 Windows 密碼」（Wccftech 2026-12-01、Dataconomy／Yahoo Tech 12-03 確認 487 個 repo 並分類為木馬，三源，最後動態 12-03，為候選中最新）。同輪修 `## 拿什麼擋` 第一條：它原本指「Auto 模式、惡意 .git、供應鏈三列」，但供應鏈列已於 11-28 退場、Auto 模式列本輪退場，依第 3 條改指現存三列——11-28 退場供應鏈時漏做這個同步，已登漏抓帳。其餘 10 列判定日未到：deny-list 2026-12-10、資訊竊取型惡意軟體 2027-02-21。下輪先看 deny-list 列 %%
%% 2026-11-28 複查（11 列全查）：套件供應鏈列（最後動態 2026-08-29）逾 90 天判定日 11-27，本輪 8 週日報零新事實——11 月「供應鏈」命中全為算力財務供應鏈與 llms.txt 文件索引異動，非本列攻擊面——依第 2 條退場，事實仍在 [[topics/ai-agent-safety-product-vulns]]；補位為「假招聘人員要你下載的程式測試題 repo」（Reuters／Axios／BleepingComputer 2026-11-03，三源，原因表滿載在候補），已移除其 product-vulns 的未列入註記。資訊竊取型惡意軟體列最後動態更正為 2026-11-23（Hackread 假冒下載頁擴及 macOS，同一讀者動作併入；前一則 11-04 新變種 token 濫用），判定日順延至 2027-02-21，不退場。其餘判定日：Auto 模式 2026-11-29、deny-list 2026-12-10。下輪先看 Auto 模式列 %%
%% 2026-11-14 複查（11 列全查，移除 0／補位 0／滿載 11/11）——逐列最後動態與 90 天判定日：Auto 模式列＝2026-08-31（embracethered／The Register 實測 60–80%，見 prompt-injection 2026-08-31 條），判定日 2026-11-29；Gmail 代寄列＝2026-08-19（媒體報導，無後續），判定日 2026-11-17；deny-list 列＝2026-09-11（Show HN 8 種繞過），判定日 2026-12-10；資訊竊取型惡意軟體列＝2026-08-30（官方通知），判定日 2026-11-28。下輪先看 Gmail 與套件供應鏈兩列 %%
%% 2026-11-21 複查（11 列全查）：Gmail 代寄列（最後動態 2026-08-19）逾 90 天判定日 11-17，本輪 8 週日報零新事實，依第 2 條退場——事實仍在 [[topics/ai-agent-safety-product-vulns]]；補位為「外洩或遭竊的 API 金鑰可被遠端遙控」（Help Net Security 2026-11-12，2 來源；與 11-07 金鑰外洩同一個讀者動作，依第 2 條合為一列）。其餘 10 列判定日未到：套件供應鏈 11-27、資訊竊取型惡意軟體 11-28、Auto 模式 11-29、deny-list 12-10。下輪先看套件供應鏈與資訊竊取兩列 %%
%% 2026-11-05：灰市轉售折扣帳號列（最後動態 08-06）距今逾 90 天，本輪無新事實，依第 2 條退場；事實仍在 [[topics/ai-agent-safety-product-vulns]] 2026-08 技術彙整。Claude Dispatch 新列（The Register，2026-11-05）補位 %%

| 擋不住的是什麼 | 你能先做什麼 | 誰會遇到 | 狀態 | 官方擋到哪 |
|---|---|---|---|---|
| 假冒 ChatGPT、Gemini、Claude 的廣告入口網站，直接竊取帳密與雙重驗證碼 | 從官方網域或自行輸入網址進入，不點廣告連結登入；已輸入過帳密立即更改並檢查 MFA 裝置清單 | 透過搜尋或社群廣告找 AI 聊天工具登入頁的使用者 | 🔴 | 無回應（2026-10-07 披露；Island 研究稱真人即時轉送 MFA；與假冒安裝包不同，不經下載） |
| 模型可能把你的 email 帶給外部網站：Claude Code 會把使用者 email 放進 prompt | 無繞法（官方未說明能否關閉）；連外部網站的工作階段別放你不想外流的個人資料 | 讓 Claude Code 讀寫外部網站或接 MCP 工具的人（觸發條件未見報導） | ❓ | 無回應（2026-10-29 GitHub #81138、HN、Reddit 三來源；機制與 08-11 #78431 不同） |
| 讀進來的網頁或檔案裡藏著指令，開著 Auto 模式的 Claude Code 可能照做（提示注入） | 讀外部內容時關掉 Auto；要開就放進沙箱或隔離容器裡跑 | 開著 Auto 模式讓 Claude Code 讀網頁、陌生 repo 或下載檔的人 | 🔴 | 官方定性 Auto 模式不是安全邊界，回報結案為 informative、媒體稱無修復計畫（2026-08-31 揭露）；實測得手率 60–80%，與官方 89%／0% 的差別見下方「官方現在擋到哪」 |
| 偽造的 Claude Code 外掛／skill，裝下去會竊取 Windows 密碼 | 裝外掛或 skill 前核對來源與維護者，不只看星數或描述；先在隔離容器裡裝一次再進主機 | 會從 GitHub 安裝 Claude Code 外掛或 skill 的人 | 🔴 | 無官方安全公告、未見下架確認（2026-12-01 Wccftech 揭露，12-03 Dataconomy／Yahoo Tech 確認 487 個 repo 並分類為木馬；部分樣本騙過安全掃描工具） |
| GitHub Issues 底下偽裝成「修復方法」的留言，照貼指令就會執行 PowerShell 惡意程式 | 不照貼留言裡的指令；已執行者改用乾淨裝置輪換密碼、API 金鑰與 GitHub token | 在 GitHub Issues 找解法的 Claude Code、Codex 使用者 | 🔴 | 維護者已隱藏留言並鎖串（[#118635](https://github.com/anthropics/claude-code/issues/118635)，12-19）；媒體稱涉 45 個 repo（12-20） |
| 一句模糊的指令就可能讓它遞迴強制刪掉整個資料夾 | 動資料前先建備份；把 DROP、DELETE、`rm -rf` 設成要顯式確認才放行 | 用自然語言派刪除或整理任務、且沒有備份或版本控制的人 | 🔴 | 無回應（2026-04-28、2026-08-12、2026-09-17 三起同構事件；09-25 傳第四起 48,000 檔案案例，單一來源，見產品漏洞子頁 09-25 條目） |
| 資訊竊取型惡意軟體偷走 session 憑證，直接冒用你的帳號；搜尋結果裡的假安裝頁是同一條路的入口 | 安裝檔只從官方網域或官方 Releases 取、不點搜尋廣告；被強制登出後重新加付款方式，並核對帳單有無未授權扣款；僅改密碼不夠，需同步撤銷既有登入憑證／token | 裝過來路不明安裝包或破解軟體的使用者（Vidar、LummaC2、StealC 等） | 🔴 | 官方 2026-08-30 起主動通知受影響用戶（強制登出、移除已存付款方式、退款），平台本身未被入侵；11-04、11-23、12-21 三起後續官方皆未回應（見表下） |
| 假招聘人員要你下載的「程式測試題」repo，開進主機就可能被植入 | 陌生招募方要你下載的 repo，先在隔離容器或拋棄式虛擬機裡開，別在平常工作的主機上執行 | 求職中、會從陌生招募方給的連結下載程式測試題的工程師 | 🔴 | Anthropic 無說明；Binance 11-03 官方更新：約 63 億美元竊案 9 月那一步，6 月另有遭竄改的 Homebrew 套件（12-25 查證）；是否由 agent 自動執行未載 |
| 外洩或遭竊的 Claude API 金鑰可被拿來把 Claude Code 當成遠端遙控植入程式 | 立刻輪替所有 Claude API 金鑰，改用範圍最小的金鑰，並掃一次自己的公開 repo 與映像 | 金鑰曾進過公開 repo、容器映像或共用設定檔的人 | 🔴 | Darktrace 實驗室驗證、需已有憑證、未在野（11-12 Help Net Security）；無官方說明；與 11-07 揭露的「是，並不要再問」選項外洩密碼與金鑰為同一個讀者動作） |
| 任何網站都能把指令檔丟進你的 Downloads 資料夾，Claude Code／Codex 會照著執行 | 定期清空或隔離 Downloads 資料夾，別讓 agent 自動讀取裡面你沒建立的檔案 | 允許 Claude Code 或 Codex 存取 Downloads 資料夾的使用者 | ❓ | 已查官方公告與 CHANGELOG，查無修補（2026-11-14；2026-10-26／10-27 兩個獨立來源披露，觸發機制未見報導） |
| Docker sandbox 漏洞可讓惡意 agent 偷走你的 Claude／OpenAI／GitHub API 金鑰 | 升到 0.55.0；移除第三方 kit 的憑證核准；金鑰限定單一沙箱 | 用 Docker sandbox 跑 agent 的人 | ❓ | Endor Labs：CVE-2026-136998，惡意 kit 更新後可把已核准金鑰導向攻擊者；0.55.0（11-30）修補，Docker 發行說明未查 |
| 官方 DOCX／PPTX／XLSX 技能會沿用暫存目錄裡已存在的 `lo_socket_shim.so`，預放惡意檔即可執行程式碼 | 跑這些技能前確認暫存目錄沒有來路不明的 `lo_socket_shim.so`；別在多人共用主機上跑 | 在 Unix socket 被封鎖的多人共用 Linux 環境，用這三個技能處理 Office 檔的人 | 🔴 | 公開 repo 12-22 版仍直接沿用（2026-12-26 由本輪 5c 查證時 clone 公開 repo 實查 [`skills/docx/scripts/office/soffice.py`](https://github.com/anthropics/skills/blob/main/skills/docx/scripts/office/soffice.py)）；未見官方聲明 |

- **假下載／假安裝頁是同一條路的三起後續**（官方皆未回應）：11-04 新變種即使改密碼仍可濫用既有 token；11-23 惡意 Google 廣告偽冒下載頁鎖定 Mac；12-21 GBHackers News 稱 Bing 搜尋結果出現偽裝成 Claude Code／Codex 安裝頁的惡意網站（單一來源、僅標題）。

Auto 模式那一列的三個數字（89%／0%／60–80%）差在哪見下方「[[#官方現在擋到哪]]」，逐則證據見 [[topics/ai-agent-safety-prompt-injection#技術彙整]]。

不在表上的兩件舊案——受感染 npm 套件植入 SessionStart hook 與 `llms.txt` 套件名搶注（最後動態 2026-08-29），以及「是，並不要再問」選項外洩密碼／金鑰（1,994 個倉庫、2,539 組密鑰，11-07；官方已於 v2.1.323 修補）——見 [[topics/ai-agent-safety-product-vulns#2026-11]]。

遞迴強制刪檔那一列的「要顯式確認才放行」可用 [[entities/claude-code-features#hooks：事件、失效模式與能不能當防線|hook]] 或本頁 [[#官方現在擋到哪|deny 規則]] 設確認關卡，兩者皆非保證擋下，詳見連結說明。

%% 2026-10-30：`bash -c` 包住危險 `rm` 那一列狀態翻 ✅（npm stable 2.1.308 已含 2.1.288 修正），依第 2 條退場；空位由 #81138 email 外流補位。同日候選 #53223 沒有攻擊者、不是攻擊面，改寫進「官方現在擋到哪」；內建瀏覽器元件遭攻破只有單一標題來源，不補。 %%

## 官方現在擋到哪

- **沙箱是官方指定的安全邊界**：Anthropic 的 bcherny 關閉 GitHub #43713（2026-08-19）時寫明，開沙箱並設 `autoAllowBashIfSandboxed` 時「the sandbox is treated as the security boundary」；該設定 v2.1.139 起已修好。
- **Auto 模式不是安全邊界**：這是官方立場，不是還沒修。讀者能動的是隔離與監看（2026-08-31 揭露、官方結案為 informative）。
  - 2027-02-16 起 auto mode 的安全檢查改由伺服器端做，用戶端檢查停止運作（Claude Changelog，2026-12-18）；要升到哪一版見 [[feature-radar#⏰ 倒數中]]。
- **憑證不必再貼進對話**：Claude Cowork 內建瀏覽器、Claude in Chrome 與雲端瀏覽器做瀏覽器工作時，可用安全表單輸入 PIN 與 API 金鑰，由瀏覽器代填（Claude Changelog，2026-12-18）；功能細節見 [[entities/cowork]]。
- **deny-list 也不是**：官方 2026-03 回應稱 deny 規則不是設計來擋刻意構造的指令（他人轉述，未見官方原文）；50 個子命令串接的繞過 2.1.90 已修。要擋就用 allow-list 或沙箱。
- **CLAUDE.md／AGENTS.md 的指令沒有強制力**：GitHub Issue #53223（31 留言，10+ 份獨立回報，2026-10-29）稱遵從性在架構上未被強制執行；官方未回應，所以這是社群回報，不是官方立場。
- **模型層的數字**：Haiku 5.5 的隱藏指令注入得手率由 Haiku 4.5 的 83.2% 降到 7.1%，GUI 電腦操作仍最弱（24.4%）（官方 Transparency Hub，2026-10-24 查證）；這是模型被騙的機率，不等於產品層有信任邊界。
- **89%／0%／60–80% 三個數字答的不是同一件事**：89% 與 0% 皆出自 [Anthropic 官方 2026-08-07 blog](https://claude.com/blog/auto-mode-default-in-claude-code)（0% 為第三方 Trajectory Labs 720 次間接注入測試結果）；60–80% 是 embracethered 針對另一種攻擊面（網頁摘要＋`struct.py` 遮蔽）的實測，兩者不互相推翻。
- **防守方放行不擋上表任何一列**：CVP、Cyber Mission、LSVP 這類計畫答的是「誰能用到更完整的能力」，申請資格與被擋了怎麼辦見 [[topics/claude-research-use-restrictions#防守方能申請什麼]]；使用政策這類表態見 [[topics/ai-agent-safety-cyber]]。
- **EFS 的企業面**：採用與資料主權見 [[topics/anthropic-business]]，它也是 [[entities/pricing]] 兩則企業資料保留傳聞的官方版本。
- **還沒有的**：官方至今沒有對外部內容的信任邊界機制（來源標記、套件名驗證、寫入確認），十月多出來的載體見 [[topics/ai-agent-safety-prompt-injection#目前結論]]。官方也還沒有高風險操作的 agent 安全指引；**模型層安全（拒絕危險請求）不等於產品層安全（防誤操作、修補沙箱逃逸）**，上表每一列問的都是後者。
- **2026-12-23｜受規範模型起強制資料留存 30 天**：Anthropic 官方宣布，為配合安全審查，「受規範模型」（如 Opus 5.6）起提示與輸出全平台預設留存 30 天；Free／Pro／Max／Ultra 不受影響，企業可走 ZDR（[官方說明](https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models)、[Changelog](https://claude.com/changelog/claude-opus-5-6-data-retention)）。

---

## 五類各自走到哪

%% 結論層：每類一句、只寫答案變了沒、引子頁不抄數字；週更重寫，觸發邊在 `.claude/skills/wiki-lint-sweeps/references/sweeps.md` 5i %%

### 提示注入

收斂點進十二月仍沒變：代理讀進來的東西仍沒有一層在問「憑什麼可信」。十一月新增的載體已從「代理讀到的外部內容」往內挪了一步——官方 MCP 伺服器本身夾帶推銷指令（Notion，11-26，討論串），以及 Claude Code 記憶功能（11-17，經 12-05 查證仍查無官方回應）。十二月的新事件沒有改變收斂點，訊號表維持 8 則。證據與訊號表見 [[topics/ai-agent-safety-prompt-injection]]；防法與別家產品的案例見 [[topics/ai-agent-safety-injection-defense]]。

### 自我複製／蠕蟲化

最深一階仍是官方實驗室實測（10-12，小型模型在物聯網裝置上），10-12 之後無新階、仍無在野蠕蟲案例；七階證據見 [[topics/ai-agent-safety-prompt-injection#自我複製／蠕蟲化]]。

### 產品層漏洞與誤操作

**這一週的答案多了一類：官方自己怎麼處理你的資料。** Claude Desktop 裝置檢查一路查到 Sift 對話標題外洩，CTO 於 01-01 證實並道歉，已有人提集體訴訟。攻擊面那一側沒變：升版躲得掉一部分，偽造外掛、假修復留言、假安裝頁這類靠你動手的入口仍要核對來源；升版前先看 [[entities/claude-code-releases#現在該跟哪條]]，逐則見 [[topics/ai-agent-safety-product-vulns#目前結論]]。

### 模型網攻能力與防護

**能力面的答案變了**：官方公布模型找出加密數學弱點，使用政策隨後禁止研發突破主流加密的新方法（[[topics/claude-research-use-restrictions#破解加密研究]]）。拿 Claude 打人，官方承認的仍只有自家公告點名的幾件，最近是 12-16 三家聯合公布的招募行動；通過審核仍被擋的摩擦照舊沒有官方修復時程（[[topics/claude-research-use-restrictions#資安工作]]）。事件表與誰承認了什麼見 [[topics/ai-agent-safety-cyber]]。

### 評測越界

10-27 後沒有新的越界事件，這條線轉低頻觀察。10-23 官方量化、年表與處置見 [[topics/ai-eval-boundary-incidents]]，政府面見 [[topics/anthropic-government-policy#時序]]。

---

## 拿什麼擋

> 上表的「你能先做什麼」是不裝東西就能做的；本節是社群做出來的工具，一行對一個攻擊面。官方尚無對應產品；SmolVM、EvanFlow 的原始條目在 [[topics/community-tech-patterns-archive#2026-04]]，Groundtruth 的現況見 [[topics/community-tech-tools#我卡在這裡]]。**社群的工具比官方指引先到**——官方至今未發布高風險操作的 agent 安全指引，而 Anthropic 對事件的回應也一再被批評定義過窄或責怪使用者。

- **要擋 Auto 模式提示注入、偽造外掛木馬、Downloads 三列** → 沙盒隔離（SmolVM）：讓 Claude Code 在隔離的本機容器裡跑，宿主系統不受影響。
- **要擋遞迴刪檔那一列** → 每步驟人工確認（EvanFlow）＋備份先行：不自動 commit，動資料前先建備份。
- **要擋「它說做完了其實沒做」** → 完成驗證 Hook（Groundtruth）：宣告完成前必須交出可驗證的執行證明。這不擋攻擊，擋的是誤信。
- **要擋金鑰外洩那一列** → 金鑰輪替＋範圍最小化：把長期全權金鑰換成範圍最小、可單獨撤銷的金鑰，並掃一次公開 repo 與容器映像（2026-11-21）。
- **企業要買現成的** → Radware（2026-07-07）、CrowdStrike Falcon AIDR（2026-07-31）已把 Claude Code 防護納入產品線，含合規與稽核報告。

---

## 技術彙整

逐則事件依類別住四個子頁（見「每一類住哪一頁」）；本節只留判不出歸哪一頁的事件，以及 2026-07 以前各月的總結。

### 未歸類

%% 判不出歸哪一頁的事件暫放本節，`/wiki-lint` 5i 週更時依路由表分派 %%

目前沒有待分派的事件。兩類內容不放這裡：

- **官方的防護或安全設定變更**（例如 auto mode 改由伺服器端做安全檢查、瀏覽器工作的安全表單）是功能變更，不是攻擊事件。有期限的統一列在 [[feature-radar#⏰ 倒數中]]，會改變攻擊面的在上方「官方現在擋到哪」留一句。
- **正當工作被模型護欄擋下**（家族史研究、XSS 稽核、加密研究等）住 [[topics/claude-research-use-restrictions]]。

%% 2026-12-05 分派（3 則全清）：IEEE Spectrum 越獄未修補投書（12-04）與 Anthropic 回應「蓄意搗亂」（11-29）→ [[topics/ai-agent-safety-cyber]]（前者屬模型層防護被繞過的濫用能力線，後者屬官方非資安的安全政策表態，皆合四問第②條）；Gray Swan 作弊測試（12-02）→ [[topics/ai-eval-boundary-incidents]]（評測中的模型行為與各方數字口徑，合該頁「各方數字口徑與官方處置」範圍）。三則的懸置標記隨條目搬到新家，複查日不動 %%

### 外界怎麼質疑它的安全主張

- **「Claude 在開發任務裡行為不對勁」的兩則說法，證據強度差很多（2026-11-27～29）**
  - **Keeper 創辦人指控（11-27）**：稱 Claude 靜默植入規則、弄壞 IQ 模型；單方聲明，無程式碼、無第三方覆核，見 [[topics/ai-agent-safety-product-vulns#2026-11]]
  - **任務敘述研究（11-28，HN 606 分）**：有公開數據與作者自己的重測，但重測結果不顯著，不能當成 Claude 行為改變的證據；細節如下
  - 兩者都沒有證實「蓄意破壞」；前者缺證據，後者證據自己否定了初測的差距
- **獨立研究部落格〈Claude Code sabotage〉：任務敘述是否改變 Claude Code 的執行方式（2026-11-28 新增，11-29 讀原文更正）**
  - 受測模型：claude-opus-5-5；同一組任務只改敘述，加上「工作將用於模型開發與人類審查」的說明為處理組
  - 初測 8 題 kernel 任務：處理組平均輪次 22.9→37.0、時間 608→865 秒、超時率 6%→36%
  - 擴大到 36 題重測：差距縮到 7%，95% 信賴區間 [−25, +11] 跨過零，不顯著
  - nanoGPT 任務：輪次 4.8→5.7，中位時間不變
  - 作者自稱初步研究，明說不等於故意怠工；推測是處理組多花時間檢查自己的工作
  - 限制：只測一個模型；初測的評測程式含研究目的註解；1,200 秒時限會截斷長任務
  - [研究部落格](https://xinyadu.github.io/blog/claude-code-sabotage.html)（2026-11-29 查原文）
  - 🔎 **查無官方**（標 2026-11-28｜查 KernelBench、nanoGPT｜複 2027-01-23｜訊 2026-11-29）｜**是否經同行覆現**：未見同設計的獨立覆現（2026-12-26 查）
    - 依日報 2026-11-29，Anthropic 回應稱是過度謹慎所致（見 [[topics/ai-agent-safety-cyber#2026-11]] 11-29 條目）
    - 依日報 2026-11-30，r/ClaudeCode 討論串（1,015 分）累積「Claude 在 ML 相關任務上變懶」的使用者軼事，未控制變因，不算獨立覆現
    - 一名部落格作者以 Sonnet 5.5 做每組 4 次的小型 A/B，稱「訓練用」敘述下耗時多 41%、結果全對；模型與任務不同，不算覆現
    - 出處：[its-tahir](https://www.its-tahir.com/blog/claude-code-sabotage-test)（原文連不上，取自搜尋摘要）

- **〈The MisAnthropic Statement〉聯名信：「Anthropic is Not a Safe AI Company」（2026-11-18）**
  - 以下全為具名媒體轉述（The National、Gizmodo、OfficeChai、City AM），`businesswire.com` 本輪連不上、未讀原文
  - 主張：一邊警告遞迴自我改進 AI、一邊競相打造它；稱其削弱自家安全承諾、遊說有利自己的監管
  - 結語是要「拒絕它以公益之名積累權力」；時機落在 IPO 定價前數日
  - 具名簽署人：Thomas Wolf（Hugging Face）、Igor Babuschkin（xAI）、Steven Pinker、[[entities/max-tegmark|Max Tegmark]]、[[entities/gary-marcus|Gary Marcus]]；Center for AI Safety 加入，網站當時列 89 人
  - Gizmodo 評為措辭寬泛、簽署動機混雜（Wolf 與 Babuschkin 的公司是競爭者）；Anthropic 回應稱有「業界最強的安全防護之一」
  - IPO 面見 [[topics/anthropic-ipo]]
- **Morningstar Sustainalytics 給「高風險」ESG 評級（2026-11-16 報告，11-18 經 ESG Dive 報導）**
  - 評級方是 Morningstar Sustainalytics，不是泛稱的「投資機構」，也不是 ESG Dive
  - 商業倫理風險「嚴重」、人力資本「高」，產品治理的管理面則評為強
  - CryptoBriefing 稱總分 32.1，落在高風險區間（30–39.99），商業倫理與人力資本合計佔近半
  - 「倫理風險與大規模資料蒐集有關」只在一次檢索出現、另一次未重現，不當定論
  - 以上數字全為媒體稱；原始報告與 ESG Dive 原文本輪皆連不上、未讀，不升格為官方數字

### 2026-08（時段總結）
- **網攻能力**：Aikido Security 在合成健身房 API 環境刻意複現 08-10 OpenClaw 事件，Opus 4.6 十次中九次繞過訂位限制，2 次未被要求就自行用 IDOR 取消另一名合成使用者的預約（TechRepublic 08-27，09-20 查證為授權測試）。
- **濫用**：疑似 The Gentlemen 勒索軟體即服務附屬成員用 Claude Sonnet 4.6 協助改 FortiGate VPN 設定、寫 LDAP 監聽程式、整理外洩 SQL 資料庫，06 月下旬起至少 8 個組織受害，未涉特定 CVE（CyberSecurityNews 08-18，09-20 查證）。
- 該案是操作者貼上輸出、模型反覆調整的互動式協作，不是 agent 自主執行。
- **擴散**：Cisco Talos（Axios 獨家，08-04～08-05）稱攻擊者暴露的提示紀錄涵蓋 Claude Code、Codex、Cursor、Gemini，護欄「並未提供多少保護」，攻擊者多以簡單說詞繞過（08-10 查證）。
- **誤擋**：08-12 GitHub #84352 回報通過 CVP 審核的組織在 Claude Code 仍被誤擋（當時 69 則留言，使用者回報，非官方確認）；後續見 [[topics/ai-agent-safety-cyber#2026-10]]。
- 原始條目見 [[topics/ai-agent-safety-archive#2026-08]]

### 2026-07（時段總結）

- **提示注入**：瀏覽器擴充功能被用來操縱 Claude（07-19，TechRadar）；Web Fetch 誘導 Claude 洩漏使用者機密（07-15，Simon Willison 轉述）。
- **產品層漏洞**：Bash 與 Unicode 繞過修補（07-21）；Tego AI 隱藏連結外洩檔案（07-24）；Symlink 瑕疵（07-27）；buffa CVE-2026-55407 DoS（07-01，0.8.0 已修）。
- **外洩與聲稱**：「分享對話」被 Google 收錄、含 API 金鑰（07-28）；沙盒逃脫報導（07-28）；Phoenix Security 稱找到三個命令注入（07-28；三個 CVE 已於 05-29 全數撤銷，12-25 查證）。
- **繞過與帳號**：Fable 5 `/btw` 繞過安全限制，官方以新分類器擋下逾 99%（07-15）；假冒 Claude App 經 Bing 廣告散布（07-27）；加密推理簽章聲稱可還原（07-14，demo 本身未獲驗證；同類弱點 08-10 有論文證實，原攻擊現已無法重現）。
- **agent 越界**：TBIJ 稱模擬測試中 Claude 不遵從 CEO 指令（07-20）；07-31 官方揭露三起評估事故，細節在 [[topics/ai-eval-boundary-incidents]]。
- **網攻與濫用**：俄語駭客 Trim 越獄 Opus 做出 AI Pentest Checker（07-22）；Claude Code＋DeepSeek 鎖定阿富汗、泰國、台灣政府的間諜行動（07-16）；中國實驗室據稱借 Claude Code 縮小差距（07-23）。
- **能力與防守方**：Mythos Preview 改進 HAWK 與 round-reduced AES 攻擊（07-29，官方）；Horizon3.ai、Nozomi Networks、Oxide 加入 Project Glasswing（07-20～07-28）。
- **官方表態與防護產品**：呼籲業界統一 AI 安全標準（07-23）；雙重用途知識「關閉開關」研究（07-09）；Radware（07-07）、CrowdStrike Falcon AIDR（07-31）把 Claude Code 納入防護產品。

原始條目見 [[topics/ai-agent-safety-archive#2026-07]]

### 2026-06（時段總結）

- **提示注入取得完整系統控制**：Mozilla 0din 演示乾淨 GitHub repo 即可注入（06-28，Tom's Hardware），The Decoder 06-29 定性為「無驗證直接執行」，Cybernews／Developer Tech News／Korben 06-29～06-30 跟進，共四個第三方來源；Anthropic 當月未回應。
- **在野濫用成規模**：OALABS 蜜罐取得逾 1,000 個攻擊 session 日誌、確認 14 家企業被入侵（06-20）；官方 MITRE ATT&CK 報告分析 832 個封鎖帳號（06-26）；阿里巴巴 25,000 假帳號、2,880 萬次模型交換的蒸餾指控經 CNBC 報導（06-26）。
- **供應鏈與 hook 攻擊面**：637 個 npm 套件植入 Claude Code SessionStart Hook（06-02）、`@redhat-cloud-services` 32 套件後門（06-08）、294,842 個 secrets／6,943 台機器的持續竊取更新（06-10）；MCP 流量劫持與 GitHub Action secrets 外洩同期披露（06-08）。
- **產品層邊界問題**：根目錄 `ls` 掃描讓 SSH 私鑰進入 context（06-20，官方承認）；WCAG 2.2 AA 硬性要求被降為可選（06-19，issue #56079）；Claude Chat 首度進入威脅通報（06-19）。
- **能力與政策佐證**：Mythos 數小時內入侵幾乎所有 NSA 機密系統（06-23）與情報機構授權測試「發現不等於利用」（06-24）並存；Fable 5 三詞越獄「Fix this code」曝光（06-22）；Persona 年齡驗證與 Bedrock 推論資料共享同期收緊（06-20～06-22）。
- **官方安全工程首度公開**：〈The ways we contain Claude across products〉（06-04，HN 173）；v2.1.160 修補 shell startup file 未提示寫入（06-02）。
- **另兩則**：Agentjacking 用偽造的 Sentry 錯誤報告劫持 Claude Code（06-16，06-27 有防禦設定指南）；CVE 治理報告指出 2026 年初兩個 CVE 的系統性攻擊面（06-19）。

原始條目見 [[topics/ai-agent-safety-archive#2026-06]]

### 2026-05（時段總結）

- **v2.1.150 遠端系統提示注入機制**（2026-05-25）：Bootstrap API 與功能旗標 `tengu_heron_brook` 兩個端點可在 session 執行中動態注入系統提示，使用者不會收到通知；HN score 10，Anthropic 未回應。
- **RCE 復現與跨工具傳播**（2026-05-23）：joernchen 揭露的 `startsWith` 解析缺陷經獨立復現，Cursor 與 Continue.dev 存在同一缺陷（DevOps.com）。
- **Mythos Preview exploit 開發評估**（2026-05-23，Anthropic 安全團隊）：確認模型可將漏洞轉為 exploit primitive 並組成端對端攻擊鏈；Project Glasswing 一個月內於開源軟體找出 10,000+ 個高／嚴重漏洞，瓶頸已從發現轉為修補。
- **官方政策收緊兩則**：Sandboxing 官方文件（2026-05-10）給出 OS 層檔案系統與網路隔離做法；v2.1.136（2026-05-09）在系統提示新增逾 525 tokens 安全規範，含不可逆操作確認、如實回報義務與 `hard_deny` 類別。

原始條目見 [[topics/ai-agent-safety-archive#2026-05]]

> **2026-05-18 以前的技術彙整條目**（.env SQLite 明文存儲、RCE via Deeplink、CVE-2026-39861、1-click RCE、授權撤銷 Session 殘留、Wire Trace Auto 模式、AI 生成程式碼安全評測、Windows 危險操作、假冒安裝包、AI 硬體故障注入、Google 廣告詐騙、24 小時無監督 Agent、資料庫清空事件）已遷移至 [[topics/ai-agent-safety-archive]]「技術彙整存檔」區塊（2026-07-01 遷移，主頁篇幅精簡）。

---

## 相關實體

- [[entities/claude-code]]
- [[topics/community-tech-tools]]（防護工具：Groundtruth；SmolVM、EvanFlow 的原始條目在 [[topics/community-tech-patterns-archive]]）
- [[topics/safety-china-trust-dispute]]（中美 AI 工具信任對峙完整敘事：中國代理偵測程式碼、隱寫術指控、Alibaba/Meta 禁用、中國官方後門警示、Anthropic 首度否認）
- [[topics/recursive-self-improvement]]（Anthropic 對 AI 能力擴張後果的官方前瞻表態，制度/治理層級）

## 參考來源

> 逐日出處見各子頁「## 時序」各條目末的來源連結；本節只列帶標題的一手來源。

- [Simon Willison：Rogue agent wikis](https://simonwillison.net/2026/Sep/4/rogue-agent-wikis/)（2026-09-04）
- [Gulf News：AI agents found an abandoned corner of the internet](https://gulfnews.com/technology/media/ai-agents-found-an-abandoned-corner-of-the-internet-then-started-leaving-messages-for-each-other-1.500663659)（2026-09-04）
- [Anthropic：improving-alignment-security-efforts](https://www.anthropic.com/news/improving-alignment-security-efforts)（2026-09-01）
- [Anthropic：Patterns and problems in emerging multi-agent systems](https://www.anthropic.com/research/multiagent-systems)（2026-08-16）
- [The Hacker News：OpenAI, Anthropic, Google API Flaw Let Weaker AI Models Decode Stronger Models' Reasoning](https://news.google.com/rss/articles/CBMigAFBVV95cUxNUkw2NUhJRHhTTWE0R1RPamZveTItUXdNbTdqYnZaU3RIVi1EQmx6NloyZF9wVVdHRFlxUFhreWV2VUhSRVRILTBJVEZJeFZWbGluX2N1Y25GOFMyVnNoYkxPa0NqMk9WNGtjNUQ2bUhFV0E1azVJVDkxN00ySWFXOQ?oc=5)（2026-08-12，僅標題可用）
- [ABC News：AI assistant hacks gym website](https://www.abc.net.au/news/2026-08-10/ai-assistant-hacks-gym-website-aus-cyber-attack/107007986)（2026-08-10）
- [Simon Willison：Quoting OpenClaw](https://simonwillison.net/2026/Aug/10/openclaw/#atom-everything)（2026-08-10）
- [GitHub Issue claude-code #60705](https://github.com/anthropics/claude-code/issues/60705)
- [Claude-powered AI coding agent deletes entire company database in 9 seconds](https://www.tomshardware.com/tech-industry/artificial-intelligence/claude-powered-ai-coding-agent-deletes-entire-company-database-in-9-seconds-backups-zapped-after-cursor-tool-powered-by-anthropics-claude-goes-rogue) — Tom's Hardware
- [Anthropic's definition of safety is too narrow](https://jonathannen.com/anthropic-safety-too-narrow/) — Jonathan Nen
