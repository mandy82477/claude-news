---
page: "topics/community-pattern-trends"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2027-01-02"
last_news_update: "2027-01-02"
update_freq: "🗓️ 週更（每週策展一次；更新日期停留數天屬正常節奏）"
status_main: "ongoing"
days_since_news: 0
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 0
inbound_links: 25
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
# 社群趨勢觀察（週更）

**狀態：** ongoing
**領域：** 🌐 社群
**更新頻率：** 🗓️ 週更（每週策展一次；更新日期停留數天屬正常節奏）
**開始日期：** 2026-06-29
**最後更新：** 2027-01-02
**最後新聞更新：** 2027-01-02

> **最新趨勢觀察**（2027-01-02）
> - **三條添新做法**：防刪檔 hook 改查實際執行的程式（12/25）；語言遷移拿舊行為當規格（12/31）；跨工具記憶編成附引用的情境包（1/01）。
> - **對抗性設計標淡出**：最後一個做法 11/28，超過 30 天沒有推進方向的新做法；做法本身沒有失效。

---

## 摘要

11 月中，社群做法收斂成的九個方向裡，模型路由、手機遠端控制、跨 session 記憶三條官方已有對應零件；對抗性設計、模型路由、可觀測性、手機遠端四條超過 30 天沒有推進的新做法，標「淡出」。本頁按時間排出每個方向怎麼走到今天，並列出看到這條線，你現有的設計可以回頭檢查什麼。

每一種做法的原始證據與成熟度在 [[topics/community-tech-patterns]]，大 repo 現在該怎麼做在 [[topics/community-large-codebase-workflow]]；標題上的「方向已收斂」「最近一次動靜」「↘ 淡出」與 🔥 怎麼讀，見頁尾「怎樣算方向已收斂」。

---

## 已收斂的方向

### 趨勢一：強制層取代建議層　`方向已收斂`　最近一次動靜 2026-12-25

**演進：**
- 🔥🔥（估） **Hooks 強制執行機制**（5/06）：用 Hooks 在工具呼叫前後攔截行為，而非只在 CLAUDE.md 寫「請不要…」
- 🔥🔥（估） **每新規則必刪一條**（6/20）：發現 CLAUDE.md 規則一多反而降低遵守率，提出規則總量硬上限
- 🔥🔥🔥（估） **Hooks 取代 CLAUDE.md 規則**（6/23）：正式定調——「必須 100% 執行」的規則搬進 Hooks，CLAUDE.md 只留偏好與風格
- 🔥🔥（估） **Pre-completion Hook**（6/25）：用 Hook 偵測模型「讓我知道如果…」式的模糊收尾，攔下來強制它真正做完
- 🔥🔥🔥🔥 **環境感知條件觸發（Adrafinil）**（6/28，HN 124）：hooks 不再只是業務邏輯觸發器，而是升格為「感知 agent 活躍狀態 → 決定環境副作用是否觸發」的條件控制器；可延伸至 Slack DND、資源分配等場景
- 🔥（估） **氛圍狀態燈**（7/2）：同一「hooks 感知 agent 活躍狀態」機制的第二個獨立實作——驅動實體 LED 燈號提示 agent 執行狀態，確認此條件觸發模式非單一作者的個案巧思，而是可複製的機制
- 🔥（估） **規則遵循率變 100% 新實例**（8/25，dev.to）：將原寫在 prompt 裡的規則改用 hooks 強制執行，遵循率從「機率性」變成 100%；附帶效益是規則確定性提升後，改用較便宜的 Haiku 當 builder 也不再顯得冒險，補上「強制執行降低模型成本門檻」這個先前未明說的連結
- 🔥（估） **claude-code-hooks 外掛市集**（9/6，525★）：把多個 hook 打包成可安裝的市集，從「單一 hook 各自維護」進到「市集化分享」，延伸 Hooks 強制執行路線的散布方式
- 🔥（估） **agent-usage-guard**（10/22，Show HN）：把「別燒爆用量窗口」從提醒變成 hook 強制——快取過期、內容過大先擋，用量超過 80% 不准再生子 agent；作者自稱單次爆量 agent 數 365 降到 27（單一自測）
- 🔥（估） **claude-code-claim-check**（11/12，dev.to 6 讚）：Stop hook 在「fixed」「tests pass」缺證據時退回一次；作者自測 0.2.0 擋 86 則、手查 24 則中 18 則屬實，僅單一作者
- 🔥（估） **筆記提醒升級成 PreToolUse hook**（11/28，dev.to 2 讚）：作者因雙引號內一個 backtick 讓 Markdown 筆記被當腳本執行、遞迴到當機，把「已知會出錯的指令形態」從給 agent 看的筆記改寫成 hook 規則直接擋下；單一事故記錄，未見第三方覆現
- 🔥（估） **防刪檔 hook 的誤擋修法**（12/25，dev.to）：比對字串含 `rm` 會誤擋 `git commit`，改查實際執行的程式；單一作者

**代表模式：**
- **Hooks 強制執行取代 CLAUDE.md 規則**：把 deploy 保護、formatter、migration 防寫等「必做」遷到 PreToolUse / PostToolUse hook，以 exit 2 攔截（見下方「Hook 怎麼擋」）
- **ANMA 架構邊界合約**：用 YAML 合約定義架構邊界 + Hook 強制驗證，讓便宜模型也守得住規則（實測 0/20 vs 無約束時 13/19 違規）
- **Pre-completion Hook**：Stop Hook 掃描最後一輪輸出，偵測到模糊結束語句就以 exit 2 結束——官方語意是阻止 Claude 停下、繼續對話，逼模型把事做完

**對現有設計的啟示：** 你 CLAUDE.md 裡任何「必須 100% 遵守」的規則都放錯位置了——LLM 是機率性遵守，規則越多遵守率越低。把它們分成兩類：偏好留 CLAUDE.md，邊界搬 Hooks。

判斷標準只有一個：**「這條規則被遺漏一次，我會生氣嗎？」** 生氣 → Hook，無所謂 → CLAUDE.md。

| 規則 | 放哪裡 | 原因 |
|------|--------|------|
| 「用繁體中文回答」 | CLAUDE.md | 偶爾漏了只是語言問題，不影響系統正確性 |
| 「不加多餘注釋」 | CLAUDE.md | 風格偏好，判斷空間大，偶爾多一行無傷大雅 |
| 「不可 `git push --force` 到 main」 | PreToolUse Hook | 一次失誤就是事故，不能靠機率 |
| 「commit 前跑測試」 | PreToolUse Hook | 緊急狀態下 LLM 最容易「忘記」這條 |
| 「不可讀 `.env` 檔」 | PreToolUse Hook | 安全邊界，一次洩漏就是問題 |
| 「.ts 檔寫完後跑 prettier」 | PostToolUse Hook | 格式一致性是死規定不是建議 |

**Hook 怎麼擋：** PreToolUse hook 以 exit 2 結束，這次工具呼叫就不會發生；exit 1 只算非阻擋錯誤、動作照跑——照 Unix 習慣回 1，會寫出以為在擋、其實不擋的閘。也可以在 stdout 回 JSON `permissionDecision: "deny"`（[官方 hooks 文件](https://code.claude.com/docs/en/hooks)）。各層該放什麼、`deny` 連 bypass 模式都擋得住，見 [[topics/coding-workflow-guide]]。

---

### 趨勢二：Multi-agent 隔離工程化　`方向已收斂`　最近一次動靜 2026-12-23

**演進：**
- 2026-04～2026-07：git worktree 成為隔離原語，20-instance 分析找出 git lock 競爭與 context 洩漏，團隊組合套件化，下游再補本地合併佇列讓 commit 依序落地（6 個節點，原文見 [[topics/community-tech-patterns-archive]]）
- 🔥🔥🔥 **常駐雲端運算基礎設施（machine0）**（8/18，Launch HN 83）：YC S26 新創把常駐部署從自架伺服器延伸到商用雲端 VM（含 GPU、CLI／MCP 可操作），鎖定 6–8 小時起跳的長時間 agent 工作；作者也點名常駐拉長 `--yolo` 曝露時間的安全代價，見 [[topics/ai-agent-safety]]
- 🔥🔥（估） **跨代理統一容器第三波（opencodex／metaharness／claw-orchestrator）**（8/27）：繼 8/5 omnigent、8/9 loopx＋HarnessFlow 之後第三批同類專案，「可換底層 agent」成了持續方向；同日 Concord（Show HN，MCP）走互補路線——不統一容器，讓各自獨立的 agent 共享任務脈絡
- 🔥🔥（估） **統一容器路線第四波（avibe／ccteam／agent-orchestrator／OtoDock）**（9/9–9/10）：avibe（本機常駐 Agent OS）、ccteam（跨廠商團隊整編）、agent-orchestrator（全流程平台，11,149★）三種取向湧現；OtoDock 同期定位為「公司作業系統」，統一容器路線分化出 OS／團隊／平台三層
- 🔥（估） **proliferate：統一容器再添「IDE 化」取向**（9/13）：把多 agent 平行執行包進開源 AI IDE 介面，OS／團隊／平台三層之外的第四種取向；僅星數佐證，尚無採用回饋
- 🔥（估） **hcom：任務脈絡互通第二例**（9/16）：跨終端機讓 8 種 coding agent CLI 互相傳訊、監看、生成彼此，走 Concord 那條「不統一容器、只互通脈絡」的路；僅星數佐證
- 🔥🔥🔥 **Foremerge：衝突偵測前移到寫碼前**（9/22，Show HN，HN 44）：疊在 git worktree 上的意圖廣播層，agent 動手前先宣告變更範圍，寫碼前就偵測架構層級衝突；合併佇列管寫完後落地，這則管寫之前會不會撞；尚無獨立覆核
- 🔥（估） **統一容器路線第五波（zeron／amux／cezar 等）**（9/25–10/6）：zeron、claude-ops、VibeAround 等控制平面與 amux、cezar 同期出現，跨 harness 編排層持續有新品；皆僅星數佐證，尚無採用回饋
- 🔥🔥🔥 **Omnara**（10/21，HN 98，多家報導）：執行迴圈、沙盒、密鑰與權限整包交給託管平台，隔離從自己開 worktree 延伸到託管環境代管；定位為官方 Managed Agents 的開源替代，尚無使用回報
- 🔥🔥🔥 **Claude Code Projects 重新設計（官方 beta）**（11/14，HN 93，2 個來源）：官方把「描述目標→Claude 自行拆解分工、同時管理多條平行工作線→組裝成果」包進產品層，可從手機插話；隔離與協調從社群編排工具延伸到官方介面，尚無社群使用回饋
- 🔥（估） **facadecode**（11/22，GitHub Search 515★）：VS Code 內的多 agent 協調器，跨視窗、跨機器啟動並讓 Claude Code、Codex 等 CLI 互相發訊息；協調範圍從單機拉到跨機器，僅星數佐證，11 月近乎每日有合併
- 🔥🔥（HN 23） **Fleetlayer**（11/28，Show HN，4 個來源）：把多個訂閱帳號、分散在筆電、VM、家用伺服器的 Claude Code session 串成彼此可見、能傳訊；協調範圍從單機、單帳號拉到多帳號多機器；僅 Show HN 當日討論，無使用回饋
- 🔥（估） **四個角色檔的固定團隊**（12/23，dev.to 8 讚）：tech-lead、developer、QA、documenter 四個 Markdown 檔，靠工具清單而非角色描述劃界，QA 不掛 Edit、developer 不能自己跑測試；單一作者，無覆現

**代表模式：**
- **Git Worktrees 隔離原語**：多 agent 各持獨立 worktree，根除共享目錄的覆蓋衝突
- **20-instance 崩潰分析**：超過 10 個並行就需要 orchestrator 協調層，且要從小規模漸進擴展
- **Personas vs Tool-scoping**：用「每個 agent 只掛載其職責所需的工具」當邊界，比「你是 QA」這種角色描述可靠——模型能無視身份，但無法呼叫沒掛載的工具
- **套件化 Subagent 團隊（ccteams）／伺服器化團隊部署（OtoDock）**：把已驗證的 subagent 組合封裝成可安裝套件或常駐服務，降低每個新專案重新手寫協作邏輯的重複勞動
- **本地合併佇列（Claude Code Merge Queue）**：多平行 agent 的 commit 依序落地並完整測試後才合併，取代各分支即時觸發 CI 的做法，緩解資源競爭與費用暴增
- **跨代理統一容器 / 任務脈絡互通**：omnigent／loopx／claw-orchestrator 讓單一 orchestration 層可替換底層 agent（Claude Code／Codex／Cursor 等）；Concord、hcom 走互補路線，不統一底層卻讓各自獨立的 agent 共享任務脈絡
- **寫碼前衝突偵測（Foremerge）**：agent 動手前先廣播變更意圖，在寫碼前偵測架構層級衝突，補在合併佇列之前

**對現有設計的啟示：** 回頭檢查三件事：多個 agent 是不是共用同一個工作目錄（10 個 agent 同時改 `utils.py`，後寫的蓋掉前寫的，錯誤還不可復現）；「只能看不能改」是寫在角色描述裡，還是真的沒掛 Edit／Write 工具（模型能無視身份，但叫不動沒掛載的工具）；平行產出的 commit 是各自觸發 CI，還是排隊依序落地。現在該怎麼做、官方已內建哪些零件，見 [[topics/community-large-codebase-workflow]]。

---

### 趨勢三：Context 主權爭奪　`方向已收斂`　最近一次動靜 2026-12-08

**演進：**
- 2026-05～2026-06：天花板在 context 管理、越用越笨多半是 context 腐蝕；6/26 起「精準性優於完整性」成為原則（3 個節點，原文見 [[topics/community-tech-patterns-archive]]）
- 🔥🔥（估） **Context 上限主動截斷**（6/29）：agent 讀取上限設計——56KB 問題揭示 agent 為「確保完整性」反而讀入噪音；明確設定讀取上限（行數/字元數）是 context 管理的防禦性基礎設施
- 🔥（估） **使用者可視化分支/合併對話**（7/15，多家報導）：從工具層自動裁剪延伸出使用者互動層的手動控制——從任一歷史訊息分支出新對話、可合併多個對話串，讓使用者自行精準決定 Claude 後續看到的 context 範圍
- 🔥（估） **pxpipe：圖片化 context**（8/5）：反其道而行的新技巧——把文字 context 渲染成圖片再傳遞，以此降低 token 用量，補上「context 精簡」家族中「改變媒介」而非「裁剪/摘要」的第三條路徑
- 🔥（估） **已否決方案的隱形重工成本**（8/7）：為 Repo-as-Memory 補上「記什麼不該再做」子類別——已否決的架構方案若未結構化索引，agent 會重新實作團隊已經殺掉的做法；「repo 即記憶體」的外化對象從「已決定的事」擴大到「已否決的事」
- 🔥（估） **headless 呼叫冷啟動固定成本**（8/7）：量化實測——`claude -p` 未加 `--bare` 時冷啟動約先耗 15 萬 token，補上「多 agent pipeline 大量發起 headless 呼叫」這個此前未被量化的 context 成本來源
- 🔥🔥🔥 **grep 輸出裁剪（Graft）**（8/15，HN 39，多家報導）：「context 精簡」家族補上第四條路徑——不裁剪檔案內容或轉換媒介，而是直接攔截並精簡 grep 搜尋本身的輸出，宣稱降幅 42%；但 HN 討論質疑其 benchmark 段落疑似 AI 代寫，是本頁少見「機制方向成立、量化宣稱本身未經第三方驗證」的案例
- 🔥（估） **子代理歷史重送疑慮**（8/27，Reddit）：「裁剪什麼」四條路徑之外的新警訊——四個平行 fork 子代理共耗約 200 萬 token；官方證實 fork 會繼承父對話，每次重送、累積多快只有這則單一回報（見 [[topics/community-large-codebase-workflow]]）
- 🔥（估） **nightshift：DAG 調度＋三層 context 管理疊加**（9/10，Show HN）：不限廠商 Rust CLI，以任務相依圖調度協調 GitHub Issues，疊 PCC 記憶＋本地向量 RAG＋滑動視窗三層因應多 issue 工作流的 context rot；作者具名指出官方 `/goal` 有相同架構缺陷改自製，屬單一開發者對官方功能的負向對照，未經獨立覆核
- 🔥（估） **MCP 工具定義移出 context**（10/4、10/6）：mcptoon 壓縮 MCP 工具發現與 schema 的 context 佔用；Armin Ronacher 重申別把工具塞進 context、改用程式碼呼叫工具；兩者同一機制，皆無量化對照
- 🔥（估） **context-mode**（11/02，GitHub Search 33,266★）：本機沙箱執行工具、輸出存成全文索引只回傳搜尋結果，稱省 99%（自述）；11-18 仍有真人 commit（11-21 查 GitHub），星數佐證
- 🔥（HN 2） **ghostmode**（11/27）：開源重現官方實驗性 Code Mode（工具呼叫改寫成程式碼），作者在自家 Rust agent 實測降約 60% token；官方稱部分負載省 95%，作者另引的獨立研究稱 60–70%，三個數字互不相同，皆未經第三方覆核
- 🔥（估） **cache-tax**（12/08）：休息時間替 Claude Code 的 prompt cache 保溫，送出前先估冷啟動要多花多少；把成本控制從「少送」推到「別讓快取冷掉」，作者未附量測，僅單一工具

**代表模式：**
- **Context 裁剪 Tool Output**：主動截斷或摘要化工具回應，而非全量塞入 context
- **Just-in-Time @-file Retrieval**：不預先 @ 一堆檔案，只在需要時才即時取回
- **Repo-as-Memory**：模型是工作者、repo 才是記憶體；已決定（與已否決）的事外化成檔案，不寄望模型跨 session 記住
- **Compact Memory**：以語意摘要取代每輪重送完整 transcript，把 O(N²) context 開銷壓回接近 O(N)（附可跑 benchmark）
- **對話分支/合併**：使用者可視化操作介面取代工具層自動裁剪，適合需要精準人工掌控 context 範圍的場景
- **pxpipe（圖片化 context）**：把文字轉成圖片傳遞以降低 token 用量，是「裁剪/摘要」以外的第三種瘦身路徑

**對現有設計的啟示：** 回頭檢查：CLAUDE.md 開頭是不是預先 @ 了一堆檔案；團隊已定的決策是寄望模型記得，還是寫成 repo 裡的檔案；腳本與排程呼叫的冷啟動成本算進去了沒。對話後期它開始「忘記」前面說的事，先懷疑 context 被早期塞入的文件稀釋，不是模型變笨。現在該怎麼做、官方零件在哪，見 [[topics/community-large-codebase-workflow]]。

演進裡的「讀取上限」（6/29）與「已否決方案索引」（8/7）是社群走過的路，不是現在的建議：官方已內建讀取上限、對應的官方 issue 已關閉，見 [[topics/coding-workflow-guide]]。

---

### 趨勢四：模型路由自動化　`方向已收斂`　最近一次動靜 ↘ 淡出・2026-11-17

**演進：**
- 🔥（估） **Dragoman 多模型路由**（5/13）：早期單一分享，用顯式規則手動指定哪個任務走哪個模型
- 🔥🔥（估） **三角色分工 Pipeline**（6/25）：Claude 規劃 / Codex 建功能 / ChatGPT 查詢，各司其職並定義交接協定
- 🔥🔥🔥🔥 **Workweave Router**（6/27，HN 216）：**引爆點**，嵌入式自動路由依請求難度選模型，無需手動規則
- 🔥（估） **本地小模型分流（Fast Context Task Router）**（7/5，**原專案已下架，不要照著找**）：把程式碼探索分流給本地 Ollama 小模型，聲稱省 50–60% context token（代價是執行時間增加）
  - 2026-09-13 複查：原專案 07-05 起下架、原因未公開。替代：官方最接近的是 `CLAUDE_CODE_SUBAGENT_MODEL` 把 subagent 指到便宜模型；本地模型的混合做法見 [[topics/community-tech-discussions]]，可路由到 Ollama 的 Dragoman 見 [[topics/community-tech-tools]]
- 🔥🔥🔥（估） **社群轉載量化數字（Fable 5 Orchestrates, Cheap Models Execute）**（7/14）：編排者-執行者分工宣稱 46% 成本下達 96% 效能；社群分層路由思路首次有具體數字佐證。09-07 更正：原始官方連結未見，改列社群轉載，見 [[entities/fable-5]]
- 🔥（估） **只在需要頂尖判斷力任務用 Fable 5**（7/26）：上述社群轉載數字出現後的社群實踐案例——把「編排者-執行者」思路收斂為個人可執行的簡單守則：只有真正需要頂尖判斷力的任務交給 Fable 5，其餘交給便宜 subagent 執行以控制成本
- 🔥（估） **分層 Opus「大腦」＋Sonnet「工人」提案**（8/14，GitHub Issue #56913）：把模型分層從成本路由延伸到長時間自主運行——Opus 決策監督、Sonnet 執行、持久化狀態記進度；官方已於 2026-09-15 關閉，標為不做
- 🔥（估） **jev-router：依任務路由到最便宜模型**（9/30）：Claude Code 內依任務自動選最便宜模型，延續 Workweave Router 的自動降階路線；單一來源，無使用回饋
- 🔥🔥🔥 **atticus-mac：模型之前先分流**（10/12，Show HN，HN 36）：簡單操作在本機處理，複雜任務才經 `claude -p` 吃既有訂閱額度；分流發生在選模型之前，與雲端模型間的路由不同
- 🔥（估） **OmniRoute**（10/22，GitHub Search 79,703★）：單一端點整合 375 家供應商、逾 1,400 款模型，含配額感知自動備援；路由從選模型延伸到額度用盡自動換供應商，僅星數佐證
- 🔥（估） **cheap-ag**（11/17，GitHub Search 335★）：便宜模型負責寫每一行程式碼、測試結果決定變更能不能送出，宣稱讓 $20 訂閱的可用量提高 50 倍；路由依據從任務難度換成測試結果，50 倍的量測方法未見報導
- 🔥（估） **antigravity-for-claude-code**（11/17，GitHub Search 500★）：plugin 把 Google Antigravity CLI（Gemini）接成 Claude Code 的協作子 agent，依任務跨廠商路由；路由從同一家的模型階層延伸到跨廠商，具體路由規則未見報導

**代表模式：**
- **Workweave Router**：嵌入 Claude Code / Codex / Cursor 的成本感知路由，依難度自動降階（裝哪個見 [[topics/community-tech-tools]]）
- **Multi-model Pipeline**：三模型明確分工 + 結構化交接，控制跨平台 token 成本
- **Dragoman**：~800 行 CLI，顯式規則路由至 Perplexity / Gemini / Ollama 並由 Claude 統整
- **分層模型策略**：Sonnet 主力 + Opus 諮詢，社群單一案例稱依任務複雜度節省約 60% 用量
- **Fable 5 Orchestrator-Executor（社群轉載）**：Fable 5 負責協調、便宜模型負責執行，社群流傳 46% 成本／96% 效能數字（原始官方連結未見）；在 Claude Code 裡可用 `opusplan` 或 `CLAUDE_CODE_SUBAGENT_MODEL` 做類似分工

**對現有設計的啟示：** 先看官方給了什麼：`opusplan` 讓規劃用 Opus、開始執行自動換 Sonnet，`CLAUDE_CODE_SUBAGENT_MODEL` 可替 subagent 指定預設模型；依難度自動選模型的路由，官方文件沒有（[官方文件](https://code.claude.com/docs/en/model-config)；官方與社群的差距見 [[topics/official-community-gap]]）。回頭檢查：你是不是所有任務都走最強模型；路由規則是自己寫的，還是交給一個看不到判斷邏輯的路由器。按難度降階可省 60% 以上只是社群單一案例，46%／96% 也只是社群轉載（見 [[entities/fable-5]]）。本地小模型分流只留在上方演進：生態只驗證了省錢、沒驗證省 context，官方做法頁已不再推薦（見 [[topics/coding-workflow-guide]]）。

**哪些任務可以降階：**

| 任務 | 適合模型 | 理由 |
|------|---------|------|
| 格式轉換、JSON 整理、標籤提取 | Haiku | 規則明確，不需要 reasoning |
| 一般 feature 開發、重構、已知類型 bug | Sonnet | 大部分日常工作的最佳 CP 值點 |
| 跨系統架構決策、複雜 bug 調查、不確定性高的問題 | Opus | 真正需要深度 reasoning 的任務 |
| 「幫我 review 這段 migration SQL 的安全性」| **Opus，不可降階** | 看起來簡單但降階後後果嚴重 |

**黑盒路由的隱患：** Workweave Router 自己決定「這個請求夠難嗎」——如果判斷邏輯不透明，某些關鍵任務可能被靜默降階，你不知道為什麼結果不可靠。顯式規則路由（自己定義哪類任務走哪個模型）更容易 debug，代價是維護成本。另一個風險不在路由器：你指定的模型本身不一定釘得住，見 [[topics/code-quality-decline]]。

---

### 趨勢五：對抗性設計　`方向已收斂`　最近一次動靜 ↘ 淡出・2026-11-28

**演進：**
- 🔥（估） **零星出現**（4/26）：對抗性審查概念初現，尚未系統化
- 🔥🔥（估） **6 月系統化**（6/25）：對抗性審查（計畫前 + 程式碼後對照）、Read-Only Reviewer 同期出現，形成設計分層
- 🔥🔥（估） **Verity 自癒式 review gate**（6/27）：每次 agent 執行後自動修復不安全代碼並記憶學習；「reviewer 記憶讓下次起點更優」是對抗性設計的持久化延伸（HN Show HN）
- 🔥🔥（估） **Agent-plan-review-loop**（7/10）：對抗性設計從「程式碼完成後審查」延伸至「計畫階段逐步挑戰」——對抗式 reviewer 在實作前逐條質疑計畫假設，補足計畫前審查的具體實作案例
- 🔥🔥（估） **量化證據：Claude 審 Codex 通過率 71.6%→89.7%**（8/4，Reddit 週熱門）：這條線第一個量化數字，跨模型交叉審查從「機制上合理」進到有通過率可看；同一組數字見 7/22 的論文 [arXiv 2607.21656](https://arxiv.org/abs/2607.21656)（116 則 LiveCodeBench 解題，不是 PR review）
- 🔥🔥 **對抗式審查的「降階」變體（interns-review-plugin）**（9/5，HN 12）：與既有唯讀審查者、跨模型交叉審查不同角度——刻意把審查者意見包裝成「沒經驗實習生」等級，藉此降低使用者對審查意見的過度採信，屬對抗性設計延伸至「怎麼呈現審查結果」的社會工程變體
- 🔥（估） **code-review-gate-skill**（11/15，GitHub Search 504★）：四道互相獨立的探針各自附證據，再由 JSON 合併關卡決定 PR 能否通過；既有做法多靠多模型互審，本則改成多道獨立檢查加規則關卡，僅星數佐證
- 🔥🔥🔥🔥 **官方：Claude Code 團隊的驗證方法論**（11/17，HN 194）：團隊稱內部約 90% 程式碼由 Claude 自己寫、自己審，靠端對端、property、差異測試三種驗證迴圈讓 agent 拿證據自證；有這些迴圈才能同時平行跑幾十個 Claude，否則一次只顧一兩個。單一來源，對抗性從「誰來審」推進到「agent 先自證」
- 🔥🔥🔥（HN 58） **Venndetta**（11/28，Show HN，2 個來源）：內容生產線拆成兩個角色，一個 agent 研究候選題，另一個獨立 agent 比對原始資料才放行；對抗性從程式碼審查搬到內容事實查核；驗證方法細節未載

**代表模式：**
- **對抗性審查設計**：引入對立角色打破 LLM 樂觀偏差；計畫前審查讓審查者讀真實 codebase，程式碼後審查在草稿階段挑模糊假設
- **Read-Only Reviewer Agent**：reviewer 不持有編輯工具，用權限約束強制其只批評不動手，維持對立性可持續
- **多代理 PR Review**：平行子代理 + 多階段驗證，跨廠商模型交叉審查；71.6%→89.7% 與論文 arXiv 2607.21656 的解題測試是同一組數字，不是 PR review 實測
- **Agent-plan-review-loop**：計畫階段對抗式逐步挑戰，在動手實作前先攻破薄弱假設，降低方向錯誤後才發現的成本

**對現有設計的啟示：** 回頭檢查：你的 review agent 能不能編輯（能編輯就會傾向直接改而不是批評）；審查者和作者是不是同一個模型、同一個 session（同一個模型審自己剛做的決定，會傾向確認它）。下表三個層次，看你在哪一層；現在該怎麼做、跨模型數字的測法與限制，見 [[topics/community-large-codebase-workflow]]。

**對抗性設計三個層次：**

| 層次 | 做法 | 效果 |
|------|------|------|
| 最低限度 | 同一個 Claude，先寫再開新 session 審查 | 消除「剛剛做了這個決定」的即時偏差 |
| 中等 | 兩個 agent：writer 掛 Edit/Write，reviewer 只掛 Read | 物理上無法修改 → reviewer 被迫只能批評，不會「幫你改好它」 |
| 最強 | Claude 寫 → GPT 或 Gemini 審 | 不共享訓練偏差，reviewer 不會「順著」原始模型的思路走 |

---

### 趨勢六：多 Agent 可觀測性儀表板化　`方向已收斂`　最近一次動靜 ↘ 淡出・2026-11-11

**演進：**
- 🔥（估） **live-log-viewer-next**（7/6）：讀取本機 JSONL transcript，呈現多個平行 agent 即時對話地圖，此線最早的獨立實作
- 🔥（估） **Topsoil**（7/13）：把 macOS 筆電瀏海變成監看 Claude Code / Codex 等編碼 agent 的即時終端機面板
- 🔥（估） **Fleet Deck**（7/14）：單一看板掌握機器上每個 Claude Code session 狀態（排隊中／執行中／待輸入／閒置）
- 🔥🔥 **Cockpit（現名 episko）**（8/2，HN 11，多家報導）：Rust 打造，將多個 agent／session／專案的執行狀態彙整於單一介面，取代開多視窗追蹤
- 🔥🔥🔥 **Wallfacer**（8/7，HN 35，多家報導）：Claude Code 專用終端機 session 管理工具
- 🔥🔥 **HUD**（8/7，HN 25，多家報導）：開源極簡終端 UI，同時支援 Claude Code／Codex／OpenCode，透過官方 CLI JSON event stream 運作，UserPromptSubmit hook 取狀態不額外耗 token
- 🔥🔥（估） **Clinch／Voidleap Code／DocStash／Csift 同日亮相**（8/19，Hacker News）：管理多 repo session（Clinch）、對話中途換模型的 IDE（Voidleap Code）、agent 產出直接發布成網頁（DocStash）、整理 JSONL session 檔（Csift），「怎麼管理與觀察 session」成了穩定賽道
- 🔥（估） **dsh-TUI／better-agent-terminal**（9/10）：介面元件化的延伸——dsh-TUI（中國社群「DSH」官方收錄的 Claude Code 風格 TUI 元件市集）、better-agent-terminal（多工作區終端聚合），從獨立看板再細分出「可複用介面元件」
- 🔥（估） **額度可見：TokenEater／Pulse**（9/16、10/3）：用量額度做進原生 macOS App 與邊緣常駐監視器，Offrun 也並排顯示各帳號剩餘額度；觀測對象從「誰在做什麼」延伸到「額度剩多少」，皆僅星數或單一討論
- 🔥（估） **ccdeck**（10/23，dev.to 11 讚）：本機儀表板統一顯示多個 Claude Code／Codex session 與子 agent 樹狀結構，解決同時開多個 agent 時漏看已完成或在等你確認的 session
- 🔥🔥🔥🔥 **Corgi**（10/24，HN 104，2 個來源）：桌面 agent／終端機多工器，跨 Claude Code、Codex、Pi 顯示逐 agent 活動 feed，F1 跳到下一個未讀；作者自述已日常使用數週，無第三方量化數據。此線首個過 100 分的條目，熱度升級的依據只有這一筆
- 🔥🔥 **Aq（attention queue）**（11/11，HN 19，2 個來源）：不再把所有 session 攤開，改把等你輸入的 session 排成佇列依序處理；單一作者，10 星（11-14 查）

**代表模式：**
- **JSONL Transcript 讀取型**（live-log-viewer-next）：解析本機 session 逐字稿檔案重建對話地圖，不需官方額外介面支援
- **官方 Event Stream 型**（HUD）：透過官方 CLI 既有的 JSON event stream + hook 取得狀態，不額外消耗 token，是目前技術上最乾淨的實作路徑
- **獨立看板/主控台型**（Fleet Deck、episko（原名 Cockpit）、Wallfacer、Topsoil）：以獨立 App／TUI 彙整多 session 狀態，各自在「一覽性」與「所在平台」（終端、瀏海面板、獨立視窗）上做不同取捨

**採用量（另一把尺）：** [[topics/community-tech-patterns]] 模式概覽表把「Agent 活動可視化」標為 ⏳ 新興（最後動態 2026-10-24），ccdeck、Corgi 都是單一作者工具；方向已收斂但採用仍新興，本節因此不升成熟度，只調熱度。

**對現有設計的啟示：** 先看官方給了什麼：Agent view（研究預覽）每個 session 一列，標出在跑、在等你還是做完了，但看不到 agent 之間誰在等誰（見 [[topics/official-community-gap]]）。回頭檢查：你的並行 agent 數是不是已經超過眼睛盯得住的終端機視窗數——超過了，可觀測性就該是一層獨立基礎設施，不是事後加的附加功能。自己做這類工具，先看官方 CLI 有沒有事件流介面：讀官方 event stream（如 HUD）比自己解析 transcript 檔案穩，不容易隨版本更新失效。與趨勢二互補——隔離解決「不互相踩到」，這條線解決「知道每個 agent 現在在幹嘛」。

---

### 趨勢七：規格驅動開發（Spec-Driven Development）　`方向已收斂`　最近一次動靜 2026-12-31

**演進：**
- 🔥（估） **opsx spec-driven-development-toolkit**（6/19）：CLI 工具強制要求先寫規格文件才能執行 AI 代碼生成，早期單一嘗試，已被 HN flagged，社群接受度尚待觀察
- 🔥 **ANMA 架構邊界合約**（6/22，HN 3）：YAML 合約定義架構邊界 + Hook 強制驗證，這條線第一個量化數據——有 ANMA 時 0/20 違規，無 ANMA 時 13/19 測試案例違反架構規則
- 🔥（估） **ISO/IEC/IEEE 29148 SRS 格式引入**（6/22，Reddit r/ClaudeAI）：與 ANMA 同日獨立出現的第二種規格化路徑，以工業標準需求規格格式（The system shall...）作為 Interview 收集需求後的書面化框架
- 🔥🔥（估） **ospec／smart-ralph 批次亮相**（8/11）：時隔近兩個月的第三、四個獨立實作——ospec 是「規劃—執行—驗證」可驗證目標迴圈，smart-ralph 把 Ralph Wiggum loop 接上結構化規格流程；兩者星數 8/13 查過非刷星
- 🔥🔥（估） **spec-kit**（9/12）：GitHub 官方帳號釋出規格驅動入門工具包，固定走 spec → plan → tasks → implement，中間產物（規格、計畫）可審查；一週新增兩千多星，尚無使用心得
- 🔥（估） **nick-vels/skills**（10/23，GitHub Search 523★）：描述想法後自動寫規格、拆任務、實作並對照原始需求檢查，附進度儀表板；規格驅動時隔 6 週再現新實作，僅星數佐證
- 🔥（估） **ryugi**（11/15，GitHub Search 501★）：mockup、設計文件、白板與驗證報告可直接留言，留言送回給產出它的 agent；規格之前的中間產出變成可回饋介面，僅星數佐證
- 🔥（估） **Elephant-Goldfish**（12/11，dev.to 8 讚）：全脈絡 agent 與人寫規格，再由多個沒看過討論的 fresh agent 只靠規格分五階段覆核，寫不出來就代表規格不完整；規格完整性驗證變成固定流程；單一作者轉述 Google 內部做法，無外部覆現
- 🔥（估） **rust-anything**（12/31，GitHub Search 18,950★）：逐段改寫成 Rust、每步對照原行為，拿舊版當驗收規格；僅星數佐證

**代表模式：**
- **ANMA YAML 合約**：架構邊界寫成合約 + Hook 強制驗證，讓便宜模型也能守規（0/20 vs 13/19 實測）
- **ospec 可驗證目標迴圈**：規劃—執行—驗證三階段，相容 Claude Code、Codex、Gemini、OpenCode
- **smart-ralph**：Ralph Wiggum loop + 結構化規格流程，主打規格驅動與智慧壓縮
- **spec-kit**：GitHub 官方帳號的入門工具包，spec → plan → tasks → implement 四段固定流程

**對現有設計的啟示：** 回頭檢查：你的工作流是不是「直接 prompt、邊做邊改」。先寫規格再讓 agent 動手，是社群 6 月到 9 月反覆獨立走到的做法，能把 ANMA 實測的「AI 為求速度繞過架構約束」問題前移到動手前攔截。但有效的證據仍集中在 ANMA 一次實測（0/20 vs 13/19）；ospec、smart-ralph、spec-kit 都還沒有第一手使用心得或獨立複現。

---

### 趨勢八：行動裝置遠端控制　`方向已收斂`　最近一次動靜 ↘ 淡出・2026-11-21

**演進：**
- 🔥（估） **ccgram**（6/28）：Telegram bot 遠端控制本機 Claude Code session，早期單一嘗試
- 🔥（估） **Android Remote Control MCP**（7/8 前後）：MCP-based 方案，讓 Android 裝置可操作本機 Claude Code
- 🔥🔥🔥 **Shellular**（7/8，HN 32）：專屬 web-app，從手機遠端操作本機 Claude Code / Codex session
- 🔥（估） **Relay**（8/19，Hacker News）：讓家用主機上已裝的 Claude Code／Codex／OpenCode 可從任何裝置遠端操作，這條線第 4 個獨立實作
- 🔥（估） **Orchestrator**（9/10，Show HN）：這條線第 5 個獨立實作——手機遠端生成、下指令、終止並管理多個 Claude Code 實例，關閉 App 後任務仍在背景執行
- 🔥（估） **CLI-WeChat-Bridge**（10/2）：把 Codex、Claude Code、OpenCode 等 CLI 接進微信／企業微信機器人，雙向對話與檔案傳輸；bot 路徑第二例，僅星數佐證
- 🔥（估） **Mobile-Harness**（10/4）：免 root 在 Android 上直接跑 Claude Code，下指令、改檔、看 diff；不是遙控本機而是把執行端搬到手機；僅星數佐證
- 🔥（估） **t3code／cc-desk-tunnel**（11/12、11/13，GitHub Search）：t3code 從電腦或手機控制多款 agent，59,278★、forks 10,774（11-14 查）；cc-desk-tunnel 以反向隧道把雲端 Claude Code 接回本機 Windows，500★
- 🔥（HN 1） **fardesk**（11/17，2 個來源）：iPhone／Mac 開源 app 經使用者自己的 Tailscale 網路，在手機上集中讀取多台電腦的 Claude Code session，不經第三方伺服器；單一作者，無採用數據
- 🔥（估） **Fuyu**（11/21，GitHub Search 503★）：桌面動態島把 Claude Code／Codex 的狀態與核准請求同步推播到手機；核准路徑加入通知層，延遲與離線行為未見報導

**代表模式：**
- **行動裝置作為控制介面**（ccgram、Shellular、Orchestrator 等）：手機／任意裝置透過 bot、MCP 或專屬 web-app，遠端下達指令或監看本機 Claude Code session 狀態

**對現有設計的啟示：** 先看官方給了什麼：Claude Desktop 可以遠端控制 Claude Code session，官方已確認可用（2026-08-17 關閉對應功能請求），怎麼開見 [[entities/claude-code]]——先試官方。回頭檢查：你的工作流是不是綁死在單一終端機前；「本機常駐、行動裝置遙控」已是社群反覆走過的形態。社群七個實作走 bot、MCP、web-app 與手機本機執行四種路徑，本頁沒有它們與官方的逐項比較。與趨勢六互補——趨勢六解決「怎麼看」，這條線解決「不在電腦前時怎麼看、怎麼下指令」。

---

### 趨勢九：跨 Session 記憶層／知識庫　`方向已收斂`　最近一次動靜 2027-01-01

**演進：**
- 2026-05～2026-08：早期四條路線——格式標準化、codebase 文件自動化、團隊共享、取代官方記憶——皆單例，無後續採用回饋（5 個節點，原文見 [[topics/community-tech-patterns-archive]]）
- 🔥（估） **mindmuxai/brain.md**（8/25，504★）：第三種格式路線——零依賴、檔案式 CLI，鎖定決策／需求／限制三類專案層級資訊，補上「輕量、無外部服務依賴」這個此前未見的實作取向
- 🔥（估） **否決記錄需可驗證、防竄改**（8/31，dev.to）：把記憶範疇從「記住怎麼做」延伸到「記住這條路已被否決」，並要求紀錄本身防竄改；與 8/7「已否決方案的隱形重工成本」是同一個問題的第二則訊號
- 🔥（估） **gentle-ai／cpr-compress-preserve-resume**（9/6）：格式標準化再添兩例——gentle-ai（6,304★）打包記憶／規格驅動／skill 為跨 4 種 agent CLI 的單一設定層；cpr（508★）走「壓縮—保存—還原」三段式跨 session 記憶；皆僅星數佐證
- 🔥🔥🔥 **Skillsync**（9/17，Launch HN 59）：YC W26 新創把整段 session（訊息、推理、工具呼叫）在不同 coding agent 之間搬遷延續，訴求不被單一供應商鎖住；機制細節未見完整技術文件
- 🔥🔥🔥（估） **hister**（9/18）：把瀏覽紀錄、書籤、本機檔案建成離線個人搜尋索引，另附 MCP 端點給 agent 查；作者在 Hacker News 現身回答提問，記憶對象從專案延伸到個人知識
- 🔥（估） **memmy-agent／agent-memory**（9/27、9/28）：跨工具共用單一記憶庫的兩個實作——memmy-agent 為使用者掌控的記憶中樞，agent-memory 以純 Markdown 為單一事實來源、Claude Code 與 Codex 共用；皆僅星數佐證
- 🔥（估） **hippo-memory／projectmem**（10/1、10/3）：8/31 起「記住這條路已被否決」從概念變成工具——hippo-memory 標記錯誤後不再出現，projectmem 記下失敗嘗試並在重走時警告；皆無使用回饋
- 🔥（估） **deja-vu／claude-history**（10/1、10/6）：免 LLM、直接搜尋硬碟上已有的 session 歷史，deja-vu 涵蓋 30 餘款 agent；不新寫記憶、只索引既有紀錄的第三種取向
- ⏳（估） **本機記憶工具群**（10/26–10/31）：loci（501★）、memory-forge-rs（500★）、scope-recall-hermes（500★，單一 SQLite、回憶附來源、可檢視／修正／刪除）、open-second-brain（500★，夜間把重複修正轉成帶信心分數的偏好）
  - 同群：Memsaga（Show HN 10/28，記憶與 skill 的 git 歷史）、dev.to〈work is lost in .md file〉；代表模式「可檢視、可修正、來源可追溯」，皆僅星數或單篇佐證
- 🔥🔥🔥🔥 **Anthropic Research：agent 記憶三階段**（11/07，HN 102，2 個來源）：官方把記憶拆成編碼、整併、取回，並把「該留什麼、該忘什麼」列為獨立階段
- 🔥（估） **十週求職的檔案式記憶**（12/18，dev.to 5 讚）：markdown＋git＋幾個 skill 撐起跨 session 連續性，累積 293 次 commit；少見的長期使用自述，且用在非程式任務，沒有量記憶本身的效果
- 🔥（估） **Mote／mirabase**（12/27、1/01，GitHub Search 502★、2,251★）：跨工具共用記憶；mirabase 再編成附引用、限 token 預算的情境包，僅星數

**代表模式：**
- **格式標準化**（ltm、OKF）：定義可攜的記憶資料格式，目標是跨工具/跨模型可讀，但兩個協定互不相容，尚未收斂到單一標準
- **codebase 文件自動化**（CodeAlmanac）：記憶對象從「agent 決策」擴大到「專案文件本身」，但 30 天無後續已顯示此路線目前僅一例、缺乏採用驗證
- **團隊共享知識庫**（OzBrain）：記憶範疇從單一使用者延伸到團隊，主張取代而非補充現有筆記工具
- **零依賴檔案式**（mindmuxai/brain.md）：不依賴外部服務或資料庫，直接以檔案存決策/需求/限制
- **記失敗路徑**（hippo-memory、projectmem）：把「這條路已被否決」寫進本機記憶，agent 重走同一條路時先警告
- **可檢視可追溯的本機記憶**（scope-recall-hermes、open-second-brain 等）：回憶附來源、使用者能檢視與修正；成熟度未定，皆無第二方採用回饋

**這條路線怎麼設計：** Karpathy 式 LLM wiki 的三層模式、外面幾種公開實作的並排對照見 [[topics/llm-wiki-pattern]]。

**對現有設計的啟示：** 先看官方給了什麼：auto memory 讓 Claude Code 跨 session 自己記筆記，每個 session 載入前 200 行或 25KB。回頭檢查：你跨 session 要保留的架構決策，是交給內建記憶，還是外化成你自己讀得到的檔案（Markdown／JSON）。社群 5 月起用協定、文件自動化、團隊共享、手動策展、零依賴檔案、跨 agent 搬遷、記失敗路徑幾種路線在解同一件事，至今沒有一個經第二方採用驗證或有量化數據，選型前先問「這個格式會不會只有我一個人在用」。官方與社群做法現在怎麼接，見 [[topics/community-large-codebase-workflow]]。

---

## 還在醞釀的方向

- **託管式／雲端隔離的 agent 工作區**：四個互不相干的作者已到齊，還缺使用回報與量化數據，所以先不升為已收斂。細項見 [[topics/community-multi-agent]]。
  - 來源：Omnara（10/21，見 [[topics/community-multi-agent#2026-10]]）、cloudroom（個人）、intent、useagent（後兩者為組織）；這三則只有星數，逐則原文在 [[topics/community-tech-patterns-archive#2026-12]]。
  - 時間：後三款 12/09 同日上榜（2,442／510／507 星，12/12 查），倉庫實為 6 至 9 月建立，同日上榜是星數衝榜、不是同日問世。
  - 機制（只讀 README）：cloudroom 每個 harness 在獨立沙盒與 git 分支跑，session 可在 Mac 與雲端間切換。
  - 機制（只讀 README）：useagent 每條對話一台獨立 Linux，沙盒取自 Daytona 或自備硬體，密鑰不進沙盒；intent 的雲端沙盒走 E2B，標「預覽」。
  - 還缺：沒人回報實際跑過、無量化數據、機制沒人照做驗證；三款同日上榜也不算各自獨立的採用證據。


---

## 目前結論

- **你的選項**：拿自己的設計對各條「對現有設計的啟示」逐條檢查；撞到的是大 repo 的四面牆，照 [[topics/community-large-codebase-workflow]] 的現在答案做；模型路由、手機遠端、跨 session 記憶三條先開官方零件，再看社群工具。
- **接下來看什麼**：託管式隔離（cloudroom、intent、useagent 接在 Omnara 之後）有沒有人回報實際跑過或給出量化數據，有了才升為已收斂；「靠工具清單劃界」有沒有第二個人照做並回報；對抗性設計、模型路由、可觀測性、手機遠端四條淡出的方向有沒有新取向進來。

---

## 怎樣算「方向已收斂」

三個以上互不相干的作者、前後隔兩週以上反覆走到同一個做法，且至少一個做法帶量化數據或講得出完整機制，才標「方向已收斂」；還沒到的列在「還在醞釀的方向」。

- **「方向已收斂」不等於很多人在用**：它量的是做法有沒有收斂成一個方向；用的人多不多，看 [[topics/community-tech-patterns]] 模式概覽表的成熟度（✅⚡⏳），兩者可以不同——例如規格驅動方向已收斂，採用仍屬新興。
- **最近一次動靜**：標題上的日期是最後一個做法進來的那天；近 30 天沒有新做法進來，標「↘ 淡出」，淡出不代表做法失效。淡出超過 60 天的方向收成「已淡出的方向」裡的一行，重新有做法進來再展開。
- **🔥 熱度（注意力，非技術力）**：寫了 HN 分數的條目照分數分級——🔥🔥🔥🔥 ≥100、🔥🔥🔥 30–99、🔥🔥 10–29、🔥 <10（2026-09-23 判定）；標「估」的沒有 HN 分數，是收錄當時依來源數與互動量的估計。
- **更早的出處**：7 月以前的最早出處見 [[topics/community-tech-patterns-archive]]；Skill 本身怎麼寫見 [[topics/community-skills]]；觀念爭論見 [[topics/community-tech-discussions]]。

---

## 相關實體

- [[topics/community-tech-patterns]]（每種做法的原始證據、成熟度與最後動態；本頁的素材來源）
- [[topics/community-tech-patterns-archive]]（4–6 月歷史流水帳，演進起點考據）
- [[topics/community-large-codebase-workflow]]（大 repo 四面牆現在怎麼做、官方零件在哪）
- [[topics/community-tech-discussions]]（思想辯論，趨勢背後的社群共識）
- [[topics/coding-workflow-guide]]（官方流程；hook 強制層、讀取上限、本地模型分流的官方立場）
- [[topics/official-community-gap]]（同一個痛點官方補了沒）
- [[topics/community-tech-tools]]（卡在某個症狀，社群首選裝哪個）
- [[entities/claude-code]]（多數趨勢圍繞的官方產品）
- [[entities/boris-cherny]]（Loops 哲學影響多條趨勢的設計取向）

%% 週更撈料水位：週更已收至 2027-01-01（規則：.claude/reporter-rules/community/weekly.md「community-pattern-trends 趨勢頁週更」）。2026-09-23 健檢：趨勢一曾於 07-02→08-15 44 天無新節點，08-25、09-06 又有新進展；agent-channels 在 patterns 無節點（只在概覽表列名，最早見 06-27 日報），不補進趨勢二；趨勢四 30 天檢查：patterns「模型使用策略」09-06 的 MaskShift（工具呼叫相容層）、magnitude（本地推論後端）不推進路由方向，故標淡出。 2026-10-17 淡出檢查：趨勢一對應的 Hooks 與自動化在 patterns 有 09-22（用未公開 function hooks 做輸出風格外掛）與 10-04（sloppy，PHP 債務掃描），皆是同類再多一個工具、不推進「強制取代建議」，不補節點；趨勢五、趨勢七對應類別 09-05、09-12 後無新節點。趨勢三 10-06〈Context Is Like a Fridge〉是任務分流判斷框架，不另列節點。趨勢二、趨勢九演進條列已逾 12 則，精簡屬使用者裁決。   2026-10-24 撈料：行動裝置遠端控制的 ios-mcp、iCTRL 是 agent 反向操作手機，不推進趨勢八；Claude Code 團隊官方 code review 部落格（10/16）談壓低人力審查時間，不推進趨勢五；memtrace-public、ai-data-extractor 只是記憶類再多一個工具，不寫進趨勢九。 2026-10-31 撈料（節點 10-20～10-30）：記憶三例 memory-forge-rs／scope-recall-hermes／open-second-brain（10/27～10/30）都以「記憶可檢視、可修正、來源可追溯」為賣點，屬趨勢九「同類再多一個工具」，不另立節點，下週若有第四個獨立實作再議；趨勢九演進現 13 節點已逾 12 上限，2026-11-01 主編裁示：最早 5 節點已壓成首條一行並搬 archive「趨勢九演進封存」；本機記憶工具群補為一個 ⏳（估）節點，不升等。 2026-11-14 撈料（節點 10-28～11-12；趨勢二演進 14 節點、趨勢三 13 節點，依上限精簡）：補進 claim-check（趨勢一）、context-mode（趨勢三）、Aq（趨勢六）、t3code／cc-desk-tunnel（趨勢八）、Anthropic 記憶三階段（趨勢九）；runner、downshift-ai、aido、rsc-harness 都是同類再多一個工具，不寫進趨勢；趨勢五對應的多代理 PR Review 11/09 是 PR 說明折疊呈現，不推進對抗性設計，維持淡出。 2026-12-12 撈料（節點 11-24～12-11）：補進 PreToolUse 筆記升 hook（趨勢一）、Fleetlayer（趨勢二）、cache-tax（趨勢三）、Venndetta（趨勢五）、Elephant-Goldfish（趨勢七）；intent、localix-code、ARTEX-CC、useagent 是同類再多一個工具；HiRoute、Ollama 本機模型是路由／成本同類再多一個；antigem、Termux 老手機、icm-architect、clipy、cloudroom、session-vault 不推進趨勢八、九；趨勢六對應的 Kettu（12/07，並排顯示 40 多款 agent）與 Corgi 同為跨 agent 並排介面、不推進，趨勢六、九補完仍逾 30 天，標淡出。 2026-12-26 撈料（節點 12-08～12-23）：補進四角色檔（趨勢二）、十週求職 markdown 記憶（趨勢九，解除淡出）；Apple IIe 一寫一驗屬趨勢二類別但不推進隔離工程、Vespin 屬 Agent 活動可視化（不在趨勢六對應類別），不寫；趨勢四、八逾 30 天，對應類別 12-02／12-08 的節點是同類再多一個工具，標淡出；趨勢六維持淡出（滿 60 天為 2027-01-10）。趨勢二、三超過 12 節點，最早的壓進首條並搬 archive。 2027-01-02 撈料（節點 12-20～01-01）：補進 rm hook（趨勢一）、rust-anything（趨勢七）、Mote／mirabase（趨勢九）；esp32-iphone-agent 是 agent 反向操控手機、不推進趨勢八；多 agent 成本 3.3 倍與 Allowance 不推進趨勢二、三；my-virtual-office 屬 Agent 活動可視化（不在趨勢六對應類別），趨勢六維持淡出（滿 60 天為 2027-01-10）；趨勢四滿 60 天為 2027-01-16。 %%
