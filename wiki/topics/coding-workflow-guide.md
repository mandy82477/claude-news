---
page: "topics/coding-workflow-guide"
kind: "topic"
status: "ongoing"
domain: "💻 開發實務"
last_updated: "2027-01-02"
last_news_update: "2026-12-11"
update_freq: "🗓️ 週更（隨官方文件與社群策展更新；日期停留數天屬正常節奏）"
status_main: "ongoing"
days_since_news: 22
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 22
inbound_links: 63
attribution_count: 11
attribution_last: "2026-12-11"
top_source: "official-docs"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: "本頁是手冊，不是議題追蹤頁——流程段落每週依社群做法與官方使用指南改寫，這類改寫不動「最後新聞更新」（該欄只記事件流新聞）。所以「很久沒更新」的訊號是量測口徑造成，不是該寫沒寫。"
signal: "🗓️ 非新聞驅動"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 程式開發實戰手冊

用 Claude Code 寫程式時，從接手 repo 到交件，每一段官方怎麼做、社群補了什麼。

**狀態：** ongoing
**開始日期：** 2026-08-08
**領域：** 💻 開發實務
**更新頻率：** 🗓️ 週更（隨官方文件與社群策展更新；日期停留數天屬正常節奏）
**最後更新：** 2027-01-02
**最後新聞更新：** 2026-12-11

**新鮮度豁免：** 本頁是手冊，不是議題追蹤頁——流程段落每週依社群做法與官方使用指南改寫，這類改寫不動「最後新聞更新」（該欄只記事件流新聞）。所以「很久沒更新」的訊號是量測口徑造成，不是該寫沒寫。

> **本頁在回答什麼**
> 用 Claude Code 寫程式時，每個流程階段官方怎麼做、社群補了什麼、哪裡還沒有答案——照階段查，不照工具查。
> 只讀這頁就拿得到每一段可照做的答案與關鍵數字；細節與原始證據在各段指向的頁。官方做法在前（可查證、會更新），社群做法只在官方留白處補位，並標明證據強度。

> **官方新增：桌面版 SSH 遠端建 PR 前要裝 git／gh**（2026-12-11）
> 桌面版文件新增提醒：SSH 連線遠端機器時，按「Create PR」前要先在那台機器裝好 `git` 與 `gh`。見第 6 段。

## 本週 coding 亮點

- **跟 `latest` 升過 2.1.354，為 5.5 存的 effort 與 auto-compact 窗口不沿用**：預設模型改 5.6，要用 `/effort`、`/autocompact` 重設，見 [[entities/claude-code-releases#現在該跟哪條]]
- **開多 agent 前先比成本**：一則同工單實測，團隊比單一對話貴 3.3 倍、慢 5 倍（單一作者、各 3 次），見 [[topics/community-cost]]
- **三個期限**：雲端 session 2027-01-04 起停支援只用舊式金鑰交換的伺服器、`/advisor` 01-05 起關閉、auto mode 02-16 起要先升版，見 [[feature-radar#⏰ 倒數中]]

%% 亮點檢查日 2027-01-02（覆寫）。社群做法子頁 12-25 起的節點：rm hook 誤判落地第 4 段；CLAUDE.md 三組對照落地第 1 段；多 agent 成本落地第 2a 段；QA agent 假陽性落地第 6 段；mirabase、Mote、vibe-aso、rust-anything 只有星數，Realdetector、OpenDesign-MCP、esp32、虛擬辦公室不改流程階段做法，不寫。官方指南只有 12-26 桌面版 MCP 與 worktree 一則，寫入第 2a 段；12-30～01-01 分流包只有標題，不寫。竄升榜只有星數。技能清冊近 7 天無增減。 %%

---

## 我想問的是⋯⋯

| 我卡在這裡 | 去哪一段 |
|---|---|
| 從零建一個新程式庫，先做哪些設定 | [第 1 段](#1-一個沒被-claude-code-碰過的-repo要放哪些-md)＋下方「串起來的樣子」的一次性設定；社群 skill 見 [[topics/community-tech-tools]]「🧩 Skills 速查」 |
| 接手一個沒碰過的大 repo，第一步做什麼 | [第 2a 段](#接手一個沒碰過的大-repo第一步做什麼) |
| 接手沒碰過的大 repo，agent 讀不懂 | [第 2a 段](#接手一個沒碰過的大-repo第一步做什麼)的官方設定先做；要另裝索引工具見 [[topics/community-tech-tools#我卡在這裡]] 同名列 |
| `/init` 幫我做了什麼、沒做什麼 | [第 1 段](#init-做了什麼沒做什麼) |
| 第一份 CLAUDE.md 要放哪些東西、寫多長 | [第 1 段](#官方的-includeexclude-清單) |
| coding convention 要不要寫進去 | [第 1 段](#官方的-includeexclude-清單) |
| 怎麼讓探索讀得省，官方有沒有優化 | [第 2a 段](#2a-怎麼讀得省) |
| Explore subagent 在做什麼、委派時該給它什麼 | [第 2a 段](#explore-在做什麼) |
| 探索會出什麼錯、怎麼知道它探錯了 | [第 2b 段](#探錯時會看到什麼) |
| 動手前要不要先寫規格、該拆多細 | [第 3 段](#3-規劃改動-先寫規格還是直接開工) |
| CLAUDE.md 寫了它不聽 | [第 1 段「東西該放哪一層」](#東西該放哪一層)＋[第 4 段](#硬擋要靠-hook-或-ci)；答案是機制不是工具 |
| code review 用哪個入口、一次多少錢 | [第 5 段](#5-code-review-該用哪個入口怎麼審得起) |
| 測試策略要不要跟著變、上線前檢查什麼 | [第 6 段](#測什麼與怎麼自證) |
| 它說做完了，但根本沒做 | [第 6 段](#驗證階梯四級)（驗證階梯）＋[第 9 段](#要它出示證據)（要它出示證據）；要裝工具見 [[topics/community-tech-tools#我卡在這裡]] 同名列 |
| 長 session 之後，規則或 skill 好像失效了 | [第 1 段](#paths-省了-context代價是什麼)＋[第 9 段](#先看實際載入什麼) 第一步 |
| 改動之後怎麼讓 CLAUDE.md 跟上 | [第 7 段](#7-改動之後怎麼讓既有規則跟上) |
| 規則怎麼不腐爛 | [第 8 段](#8-規則怎麼不腐爛) |
| 帳單爆了，看不到錢花在哪 | [第 2a 段](#額度與花費)（逐次請求金額只在遙測裡）；要裝工具見 [[topics/community-tech-tools#我卡在這裡]] 同名列 |
| 額度快用完，想在斷線前被提醒 | [第 2a 段](#額度與花費)（額度與用量限制）；要裝工具見 [[topics/community-tech-tools#我卡在這裡]] 同名列 |
| context 一直被工具輸出撐爆 | [第 2a 段](#額度與花費)（少送、晚送）；要裝工具見 [[topics/community-tech-tools#我卡在這裡]] 同名列 |
| 每開新 session 都要重講一遍 | [第 1 段「東西該放哪一層」](#東西該放哪一層)（auto memory 與把決策寫回 repo）；要裝工具見 [[topics/community-tech-tools#我卡在這裡]] 同名列 |
| 多個 agent 在同一 repo 互相覆蓋 | [第 2a 段](#並行多個-agent)＋[第 6 段](#社群的-tdd-與-ci-做法)（合併佇列）；要裝工具見 [[topics/community-tech-tools#我卡在這裡]] 同名列 |
| 一堆 agent 在跑，看不到誰卡住 | 本頁沒有對應段落，見 [[topics/community-tech-tools#我卡在這裡]] 同名列 |
| 不想被單一供應商綁死 | 本頁沒有對應段落，見 [[topics/community-tech-tools#我卡在這裡]] 同名列 |
| 我想讓它自己跑幾小時／過夜，該用哪個 | [第 6 段](#驗證階梯四級)（`/goal`）；各選項的分界見 [[topics/anthropic-agent-stack]]「你該用哪個」 |

「CLAUDE.md 寫了它不聽」的關鍵：`CLAUDE.md` 與 skill 都只是建議層，要硬的得用 hook 或 permissions。這張表是全站的症狀主表：每一列答「這個階段怎麼做」；[[topics/community-tech-tools]]「我卡在這裡」用同樣的症狀句，只答「要不要另外裝工具、裝哪個」。想看全流程而不是單一問題，看下面這張表。

---
## 這條流程長什麼樣

| 階段 | 官方 | 缺什麼 |
| --- | --- | --- |
| [1 寫第一份 CLAUDE.md](#1-一個沒被-claude-code-碰過的-repo要放哪些-md) | ✅ include／exclude 清單 | 官方三頁說法不一；總量無通用判準，只能自己做對照 |
| [2a 探索：讀得省](#2a-怎麼讀得省) | ✅ 專屬文件頁＋Explore agent | — |
| [2b 探索：探得對](#2b-怎麼探得對) | ❌ 無驗證機制 | 探索產出無法驗證 |
| [3 規劃改動](#3-規劃改動-先寫規格還是直接開工) | ✅ Explore→Plan→Code | 「要不要規劃」有判準，「切幾塊」沒有 |
| [4 實際動手寫](#4-實際動手寫-錯誤何時被攔) | ✅ LSP、security-guidance | 新規則該留 CLAUDE.md 還是升級成 hook，無事前判準 |
| [5 Code review](#5-code-review-該用哪個入口怎麼審得起) | ✅ 四個入口，方案與計費各寫明 | 分層審查省多少，無人量測 |
| [6 測試與上線](#6-測試與上線-怎麼讓它自己驗完再交給你) | ✅ 驗證階梯四級 | 用了 Claude Code 之後測試涵蓋率／型態該不該變，社群無解 |
| [7 讓 CLAUDE.md 跟上改動](#7-改動之後怎麼讓既有規則跟上) | ⚠️ 有掛點無判準 | 什麼改動算讓規則過期，官方與社群皆無判準 |
| [8 長期維護](#8-規則怎麼不腐爛) | ⚠️ 只診斷設定 | 規則是否仍與現狀相符，無機制 |
| [9 除錯](#9-除錯-怎麼知道它真的做了) | ✅ 驗證階梯＋失敗模式命名 | 評估者不跑工具，看不到 Claude 沒說的 |

**官方欄開頭的燈號。** ✅ 有明文機制／⚠️ 有但不完整／❌ 無。燈號只評官方；官方加社群之後還拿不到的，寫在「缺什麼」欄。

**證據深度不平均。** 第 2、3、5 段做過多來源交叉查證（社群、學術、GitHub、HN，含反證與量測數字）；第 4、6、7、8、9 段的社群做法整理自本站社群頁，多為單一來源，各段末標了證據強度——第 7、8 段找到的做法都只沾到邊，核心缺口仍未解。第 1 段社群面只有 14 個熱門 repo 的一手觀察。
本站來源自 2026-04-25 起，以 HN／Reddit／dev.to／GitHub 與官方管道為主；更早的官方發布（如 2026-03-09 的 Code Review）以直接查官方文件補足，查證日記於各段。

**串起來的樣子：**

```
一次性設定：LSP 外掛 + security-guidance + permissions.deny
每個任務：  Explore（可用 subagent）→ Plan（跨多檔才需要）→ Implement
            → 驗證（要求出示證據）→ /code-review → Commit
```

**你原本的流程會變成什麼：**

- **自己讀 code 找相關檔案** —— 大幅減少，但要管住讀取量（第 2 段）。
- **自己寫** —— 仍由你定方向與驗收；型別與安全層的錯誤在寫的當下被攔掉。
- **自己 review** —— 多一層，不是少一層。
- **跑測試** —— 沒有消失，但可以自動化到不需要你盯（第 6 段的驗證階梯）。
- **上線** —— 沒有消失。

---

## 1. 一個沒被 Claude Code 碰過的 repo，要放哪些 md

**先做這幾步：**

1. 在 repo 根目錄放一份 `CLAUDE.md`，目標 200 行以內；可先用 `/init` 產生 starter，再用 `/memory` 精修。
2. 逐行自問「拿掉這行，Claude 會不會做錯」，不會就刪。
3. 每次都必須發生的事改寫成 hook 或 `permissions`，`CLAUDE.md` 只是建議層。

答案不是一個檔。官方與實務都是**一組檔案分工**，先決定放哪幾個，再決定每個放什麼。

### 要放哪幾個檔

**最小可用組合是一個 root `CLAUDE.md`**——每個 session 全文載入，放跨整個 repo 都成立的事。小專案到此為止就夠了。

**repo 一大就要分層。** 官方 `large-codebases` 的建議是 root 放跨庫規則，**每個 package 或子系統各自一份 `CLAUDE.md`**，放在該目錄裡；子目錄那份只在 Claude 讀到該目錄的檔案時才載入。這樣從 `packages/api/` 啟動時，`packages/web/` 的慣例完全不佔 context。

**規則想集中管就用 `.claude/rules/*.md`。** 與「每個目錄一份 CLAUDE.md」是兩種做法，官方明確對照過：rules 放在 repo 根的 `.claude/` 裡、可加 `paths:` glob 限定生效範圍，適合「所有慣例集中一處」或「同一條規則散落多處路徑」；per-directory CLAUDE.md 則適合「各目錄的維護者自己管、規則跟著程式碼一起版控」。

**別家 agent 也在用同一個 repo 的話，內容放 `AGENTS.md`。** 這是實務上的主流做法——14 個熱門專案裡 **9 個的 `CLAUDE.md` 只是個指標**（symlink 或 `@AGENTS.md`），真正內容在 `AGENTS.md`。**v2.1.277（2026-09-18）起，repo 內若沒有 `CLAUDE.md`，Claude Code 會原生改讀 `AGENTS.md`**（可在 `/config`「Project instructions」調整），不必再手動 import；兩者都要保留時，仍可在 `CLAUDE.md` 裡用 `@AGENTS.md` 把共用內容帶進來，底下補 Claude 專屬指示。

**只給自己看的東西放 `CLAUDE.local.md`**（沙箱網址、偏好的測試資料），記得加進 `.gitignore`。跨 worktree 的個人設定則改成從家目錄 import。

**CLI 與桌面版共用同一套引擎與設定。** 官方 Desktop 文件新增說明：桌面版跑的是跟 CLI 相同的底層引擎，只是多了圖形介面，CLAUDE.md 跨兩邊共用設定與專案記憶（[官方 Desktop 文件](https://code.claude.com/docs/en/desktop.md)，2026-12-08 查證）。兩邊都用的人不必擔心設定分裂。

**多步驟程序不要放 md，做成 skill。** 官方判準很直接：當 `CLAUDE.md` 裡的某一節「已經長成一套程序而不是一項事實」，就該搬去 skill——它只在被用到時才載入，長篇參考資料因此幾乎不花成本。

接下來的問題才是「每個檔裡放什麼」，以下全部有官方明文依據。

### 官方的 include／exclude 清單

`best-practices` 給了一張表（逐字）：

**該放**：Claude 猜不到的 bash 指令；與預設不同的 code style 規則；測試指令與偏好的 test runner；repo 慣例（branch 命名、PR 規範）；專案特有的架構決策；開發環境的怪癖（必要的環境變數）；常見陷阱與不直覺的行為。

**不該放**：逐檔案的 codebase 描述；讀 code 就能知道的事；標準語言慣例；詳細 API 文件（改放連結）；經常變動的資訊；冗長的解釋或教學；「寫乾淨的程式碼」這種不證自明的話。

⚠️ **官方三頁在這裡說法不一。** `best-practices` 把「file-by-file descriptions」列為不該放；`features-overview` 兩處明寫「Put it in CLAUDE.md… project structure」「Use CLAUDE.md for… project architecture」；`memory` 頁則說 `/doctor` 的瘦身建議會砍掉 Claude 讀 code 就推得出的內容（目錄結構、依賴清單、架構概述），留下陷阱、理由，以及和工具預設不同的慣例。
可調和的讀法（本頁歸納，官方未明說）：**分界在「讀 code 推不推得出」**——架構決策背後的理由與取捨該放；目錄樹、逐檔描述、讀 code 就看得出的架構概述不該放。

`large-codebases` 給了 root CLAUDE.md 的範例，形狀值得照抄——**是方位說明，不是目錄樹**：

```markdown
This is a monorepo with three packages under packages/:

- packages/api: Node.js REST API with Express, TypeScript, and PostgreSQL
- packages/web: React frontend with Vite, TypeScript, and TailwindCSS
- packages/shared: shared TypeScript utilities used by both api and web

Run commands from the package directory, not the monorepo root.
```

子目錄那層更具體，**把「東西在哪」跟「該遵守什麼」寫在同一句**：

```markdown
API routes are in src/routes/. Each route file exports an Express router.
Database queries use Knex in src/db/. Never write raw SQL strings in route handlers.
```

**那 coding convention 要不要放？** 要，但官方限定「與工具預設不同的」。縮排如果就是 formatter 的預設，寫進去只是課 context 稅。這點有實證支持：14 個熱門專案裡沒有任何一個寫縮排、引號、行寬這種 formatter 管得到的值（見「熱門專案實際怎麼設定」）。

### 該寫多長

- `features-overview` 與 `memory` 給硬數字：**每份 CLAUDE.md 目標 200 行以內**，「Longer files consume more context and reduce adherence」，接近 200 行時開始拆進 rules。
- `best-practices` 刻意不給數字，改給逐行提問法：**「Would removing this cause Claude to make mistakes?」** 答否就刪。並警告：「Bloated CLAUDE.md files cause Claude to ignore your actual instructions!」
- 拿不準自己那份該不該砍，就同一個任務跑三組對照：不帶 CLAUDE.md、精簡版、完整版（[dev.to](https://dev.to/burakboduroglu/how-to-test-whether-your-claudemd-is-too-long-4knh)，2026-12-26，單一作者、無複現）。

### 什麼時候該往裡面加

官方 `features-overview` 有一張「Build your setup over time」表，**這是官方唯一給出「什麼徵狀出現時往哪一層搬」的判準**：

- Claude 把某個慣例或指令**弄錯兩次** → 寫進 CLAUDE.md
- 你一直重打同一段開場 prompt → 存成 user-invocable skill
- 同一套多步驟流程**貼進聊天第三次** → 做成 skill
- 你一直從 Claude 看不到的瀏覽器分頁複製資料 → 接成 MCP server
- Claude **為了找符號定義讀一堆檔** → 裝 code intelligence 外掛
- side task 用一堆你不會再看的輸出淹沒對話 → 走 subagent
- 你要某件事**每次都發生** → 寫 hook
- 第二個 repo 需要同一套設定 → 打包成 plugin

官方補了一句很重要的：**「A repeated mistake or a recurring review comment is a CLAUDE.md edit, not a one-off correction in chat.」**

### 東西該放哪一層

| 層 | 載入時機 | 強制力 |
|---|---|---|
| `CLAUDE.md` | 每個 session 全文載入 | 建議 |
| `.claude/rules/*.md` | 無 `paths:` 開場載入；有 `paths:` 只在碰到匹配檔案 | 建議 |
| skill | 被叫用或 Claude 判斷相關時 | 建議 |
| `settings.json` 的 `permissions` | 設定層 | **強制** |
| hook | 生命週期事件 | **強制** |
| auto memory | `MEMORY.md` 前 200 行／25KB | Claude 自寫，不當指令 |

六件容易搞錯的：

- **沒被叫用的 skill 也可能蓋過 CLAUDE.md。** 一位作者在拋棄式 fixture 放三份互相衝突的指示（AGENTS.md、CLAUDE.md、一個 skill），實測沒被明確叫用的 skill 仍蓋過另兩者（dev.to，2026-11-21，單一來源、無第三方複現）；規則有衝突時別假設 CLAUDE.md 勝出，見 [[topics/community-skills]]。
- **`paths:` 不是 rules 專屬**，skill frontmatter 也有，官方明寫「Uses the same format as path-specific rules」。
- **skill 跟 CLAUDE.md 一樣是建議層。** 差別在載入時機與 token 成本，不在強制力。官方原話：一條 skill 若失效，「use hooks to enforce behavior deterministically」。
- **`MEMORY.md` 不是放嚴格規則的地方。** v2.1.348 起它不再以「必須逐字遵守的指令」呈現給 Claude（`stable` 通道已含，見 [[entities/claude-code-releases]]）。
  - 靠 auto memory 讓 Claude 照做的規則，升版後會失效：改寫進 CLAUDE.md，必須 100% 執行的再升成 hook 或 permissions。
- **設了 `CLAUDE_CONFIG_DIR`，`~/.claude` 的個人指令檔就不再載入**（v2.1.347）：要保留，在該目錄的 `CLAUDE.md` 加一行 `@~/.claude/CLAUDE.md`，否則全域個人指令靜默消失，見 [[entities/claude-code-releases]]。
- **強制層是 hooks 或 permissions 兩者。** `PreToolUse` hook 觸發即硬擋（先於 allow 規則），但比對是盡力而為、不保證一定觸發（官方 permissions／hooks 文件，2026-11-01 查）；要保證一定擋，用沙箱。

**exit code 語意**（官方 hooks 文件，2026-09-23 查）：`exit 2` 才是硬攔截——「Exit 2 means a blocking error… exit 2 blocks whether or not you print JSON」。沒印出合法 JSON 到 stdout 時，`exit 1` 只會被當成 non-blocking error，Claude 照常放行該動作。`Stop` hook 的 `exit 2` 語意不同——不是攔阻工具呼叫，而是「Prevents Claude from stopping, continues the conversation」。

另有兩層容易被忽略：`.claude/agent-memory/`（subagent 專屬記憶，**與主 session 的 auto memory 是不同東西**）、以及 skill frontmatter 內可寫 `hooks:`，scoped 到該 skill 的生命週期。

**跨 session 記憶，社群收斂到兩層**：底層用官方 auto memory，已確定的決策寫回 repo（CLAUDE.md、spec、ADR），不靠模型自己記住；要團隊共享或跨工具攜帶時才加社群記憶工具，這些工具都還沒有第二方驗證；逐字稿想留超過 30 天要自己備份。逐則證據見 [[topics/community-memory]]。

**寫 skill 的四件事**（社群踩出來的，出處見 [[topics/community-skills]]「慣例與地雷」）：description 寫成「什麼時候該叫我」的具體條件，因為 session 啟動時只索引 name 與 description；skill 一多就檢查清單有沒有被擠掉（單一 skill 的 description 加 when_to_use 上限 1,536 字元，整份清單約佔 context 的 1%，超過不報錯）；要硬擋的規則改用 hook；換模型版本後重跑一次依賴特定輸出格式的 skill。

### `paths:` 省了 context，代價是什麼

`features-overview` 推薦用 `paths:` 省 context；`context-window` 的存活表則寫：帶 `paths:` 的規則 compact 後不在 context 裡，**要等 Claude 再讀到匹配的檔案才重新載入**，並明說若某條規則必須跨 compaction 存活，就把 `paths:` 拿掉。

**代價一句話：長 session compact 之後、還沒碰到匹配檔案之前，那條規則不在。** 必須時時生效的規則別加 `paths:`。

skill 的描述清單不一樣：**v2.1.304 起 compact 後會重建並重新注入**（官方 context-window 頁，2026-10-22 查證）；更早的版本 compact 後不重載，長 session 自動觸發 skill 的能力會下降——還在舊版就先升級。

### `/init` 做了什麼、沒做什麼

它做的事比多數人以為的多：**分析 codebase**（偵測 build 系統、測試框架、程式碼模式）；**讀入其他工具的規則檔並納入**——Cursor 的 `.cursor/rules/`／`.cursorrules`、Copilot 的 `.github/copilot-instructions.md`；**偵測其他 coding agent 的設定並提議用 `/import` 整套帶過來**；已有 `CLAUDE.md` 時改為建議改進而不覆寫。

設 `CLAUDE_CODE_NEW_INIT=1` 會走互動流程：詢問要建哪些產物（CLAUDE.md、skills、hooks、personal memory files），派 subagent 探索 codebase，追問補缺，最後**提出可審閱的提案，你確認才寫檔**；並多讀 `AGENTS.md`、`.devin/rules/`、`.windsurf/rules/`、`.clinerules`。

官方建議的用法是兩步：**`/init` 產生 starter，再用 `/memory` 精修**。

**它唯一沒做的，是不規定 section 骨架或模板**——產出什麼結構、分成哪幾節，由你決定。所以「該放什麼」這件事 `/init` 幫不上忙，得回到本段前面那幾條判準。

---

## 2. 探索 codebase — 怎麼讀得省，怎麼探得對

這一段要拆成兩半，因為兩半的成熟度天差地遠：**「怎麼讀得省」官方已經很成熟；「怎麼探得對」是整個生態的驗證真空區。**

### 2a. 怎麼讀得省

**先做這幾步：**

1. 先讀 manifest 和 CI 設定（`.github/workflows/`），不要先讀原始碼。
2. 從子目錄啟動 Claude（如 `packages/api/`），再用 `permissions.deny` 的 `Read()` 規則擋掉 `dist/`、`build/`、`vendor/`。
3. 任務之間執行 `/clear`，不把前一個任務的 context 帶過去。

> **社群側**：本段是官方設定（先讀 CI、從子目錄啟動、LSP）。要另裝**索引工具讓 agent 記住 repo**（graphify 等），見 [[topics/community-tech-tools]] 決策表「接手沒碰過的大 repo，agent 讀不懂」列——兩者互補，官方設定先做、索引工具再裝。

#### 接手一個沒碰過的大 repo，第一步做什麼

**先讀 manifest 和 CI，不是先讀原始碼。** 這是社群調查裡唯一的跨來源共識，順序是 README → CLAUDE.md → `package.json`／`go.mod` → Makefile → `.github/workflows/`。理由講得最好的一句：「Start with the most honest documentation: CI configuration.」——README 會過期，跑不起來的 CI 會壞。

接著才是把環境調到「不會白讀」的狀態。官方 `large-codebases` 頁的設定，按見效順序：

1. **從子目錄啟動 Claude** —— 最省力的一招。從 `packages/api/` 啟動只載該目錄與所有祖先的 CLAUDE.md，兄弟套件完全不進 context。官方也提醒：要今天專注 A、明天專注 B，正確做法是換目錄啟動，不是去改排除清單。
2. **分層 CLAUDE.md** —— root 放跨庫規則，每個 package 或子系統一份（寫法見第 1 段）。
3. **`claudeMdExcludes`** —— glob 排除從不碰的套件：其他團隊的、legacy、vendored 子樹。
4. **`permissions.deny` 的 `Read()` 規則** —— 擋 `dist/`、`build/`、`*.generated.*`、`vendor/`。`.gitignore` 裡的東西搜尋時已自動排除，所以這條是給有進版控的產生碼與 vendored SDK。一個限制要知道：deny 規則不會把路徑從遞迴搜尋的輸出中濾掉，也管不到自己開檔的子程序。
5. **裝 code intelligence（LSP）外掛** —— 理由見 2b 的「為什麼要裝 LSP」。
6. **`worktree.sparsePaths` ＋ `symlinkDirectories`** —— worktree 只 checkout 需要的目錄，`node_modules` symlink 回主 repo 不重複佔空間；subagent worktree 隔離特別受益。用 `claude --worktree` 隔離平行 session 時，v2.1.304 以前在 detached HEAD 狀態退出會不問就刪 worktree 與分支（已修，見 [[entities/claude-code]]）；還在舊版就先升級。
7. **`--add-dir`／`additionalDirectories`** —— 跨 package 或跨 repo 存取。

團隊規模再往上，官方建議把慣例從「每個目錄一份 CLAUDE.md」搬進 plugin ＋ 內部 marketplace，並用 `SessionStart` hook 在啟動時告訴使用者這個區塊該裝哪個 plugin。若組織已有 code search 或 RAG index，官方建議用 MCP 暴露給 Claude 查詢，取代直接讀檔。

### Explore 在做什麼

**內建 Explore subagent** —— 官方定位是「A fast, read-only agent optimized for searching and analyzing codebases」。唯讀，Write 與 Edit 被拒；跳過 CLAUDE.md 與 parent session 的 git status 以保持快速便宜（全 Claude Code 只有 Explore 和 Plan 這樣做，沒有任何設定可改）；模型跟主對話相同，主對話跑 Fable 時改跑 Opus；三段 thoroughness：`quick`／`medium`／`very thorough`；one-shot，不能 resume——要來回追問得改用 `general-purpose`；subagent 裡也開不了 workflow（見 [[topics/anthropic-agent-stack]]）。

#### 它為什麼被設計成這樣（推論）

官方沒有明講設計理由，以下是從行為反推的（**推論，非官方說法**）。

探索的成本結構很特殊：價值在結論，垃圾在過程，而垃圾會反覆收費。你為了找 3 個相關檔案讀了 50 個，那 47 個沒用的內容一旦進主對話，就會在之後每一次請求都被重送一遍。所以整個設計就是一句話：**把讀檔丟到一個會被扔掉的地方。**

每個限制都在保護這件事。獨立 context window 讓那 47 個沒用的讀取隨 subagent 一起消失，只有摘要回來。唯讀讓你不必稽核它做了什麼，可以放心開寬、開平行，也杜絕「搜著搜著就順手改了」。跳過 CLAUDE.md 是因為 subagent 會發很多次工具呼叫，等於同一份規則被重複付費——而官方的補償設計是主對話讀結果時帶著完整 CLAUDE.md context，也就是**規則作用在「做決定」的地方，不是「找東西」的地方**。模型跟著主對話、遇到 Fable 改跑 Opus，意思是它不會比你貴。one-shot 則是因為一旦你需要來回追問，「把讀檔扔掉」這個前提就不成立了。

它接受的代價是：你失去了「讓它搜尋時遵守專案規則」的能力——這就是下一段要處理的。


因為它拿不到 CLAUDE.md，**委派 prompt 是唯一的傳話管道**。官方明說多數規則不必傳（主對話讀結果時有完整 CLAUDE.md context），但會影響它怎麼搜的規則必須重述，官方舉的例子就是「ignore the `vendor/` directory」。

諷刺的對比：**對 CLAUDE.md 該砍掉的東西（目錄結構、命名慣例），對 Explore 的委派 prompt 反而該寫。** 兩者經濟性相反——CLAUDE.md 每個請求都課稅，委派 prompt 只課一次、還省下它自己摸索的成本。


⚠️ 跨目錄存取的載入行為不同，很容易踩：`additionalDirectories` **從不**載入 CLAUDE.md／rules／skills；`--add-dir` 會載 skills，要載 CLAUDE.md 得設 `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1`。

社群在這半邊只補了兩塊：**session 語意搜尋**（`/resume` 只能靠第一條訊息篩選，至少 15 個獨立實作，最大 1,050★／128 forks，路線高度收斂於「掃 `~/.claude/projects/*/*.jsonl` → SQLite FTS5」）與符號級索引（Semble，5,845★、HN 445 分，宣稱「99% fewer tokens than grep+read」）。

### 官方的 session 經營建議

Anthropic 官方部落格〈[Maximizing the value of your Claude Code sessions](https://claude.com/blog/maximizing-the-value-of-your-claude-code-sessions)〉（2026-08-14）談如何讓每個 token 發揮最大價值，建議之一是**任務之間執行 `/clear`**，理由是避免前一個不相關任務累積的 context 被原樣送回模型。這與第 8 段「同一個問題糾正超過兩次就 `/clear`」是同一個工具、不同觸發時機：那條管**單一任務內失敗重試**，這條管**任務邊界之間**的 context 衛生。

**長 session 會更早被自動壓縮**：多數 1M 模型現在約 400K 就自動壓縮，脈絡更早被摘要掉；想維持舊行為，互動中下 `/autocompact 1M`，組織與腳本的設法見 [[entities/claude-code]]。

**`@` 提及預設會灌全文**：設 `CLAUDE_CODE_DISABLE_FILE_MENTIONS=1` 後 `@` 只傳路徑，內容改由 Read／Grep 工具讀取，常 `@` 長檔的流程可省 context，代價是多幾次工具呼叫。它只能設在 shell 或 user／managed settings 的 `env`，專案與 local settings 會被忽略（[官方環境變數頁](https://code.claude.com/docs/en/env-vars)）；另外 `@` 不產生工具呼叫，所以 **PreToolUse hook 不會跑**。哪一版起可用見 [[entities/claude-code-releases]]。

%% `@` 提及開關：官方環境變數頁 2026-11-14、2026-12-19 查證，需 v2.1.299 以上。官方 changelog 曾有一條稱該變數單獨設定會被忽略，與環境變數頁不一致，changelog 原文未讀到，以環境變數頁為準。 %%

**resume 綁啟動目錄**：`--resume` 只能在當初啟動該 session 的目錄下恢復，換目錄後找不回；常切專案的人續作前先 cd 回原目錄，見 [[entities/claude-code-known-issues]]。

**接續閒置對話前會先警告**：Pro／Max 若接續會吃掉相當比例的 5 小時額度，會先提示，可選仍接續或開新對話讓 Claude 查前一段，見 [[entities/claude-code]]。

### 額度與花費

**額度與用量限制**：用量（額度消耗）與長度（單一對話的 token 上限）是兩種限制，暫時關掉不用的工具或連接器可省用量（一則 dev.to 實測 20 個 MCP Actor 的 `tools/list`，單工具定義 token 中位數 3.8K、最高 32.7K，98% 是自動推論的輸出 schema，單一來源，接大量工具前可自己抽查，見 [[topics/community-cost]]）；額度怎麼算、用盡時會怎樣見 [[entities/pricing]]。

**想知道「這次請求花多少」**：逐次請求的實際金額只在 OpenTelemetry 遙測裡拿得到，`/usage` 與狀態列仍是本機估算、不含其他裝置；遙測裡同一次請求的每次重試各有一筆事件，要加總才是總額，v2.1.353 以前會把前幾次重試重複算進去，升級後再對帳，見 [[topics/official-community-gap]]。

**社群的省法分三路，先量再省**：少送（精簡輸出、工具結果轉 Markdown）、晚送（工具改用程式碼呼叫，不把定義全塞進 context）、送便宜的（純 I/O 工作路由給便宜模型——降幅數字最高，但只有 Spotify 一家具名企業的 90%）。先用額度監控工具看清是哪一類工作在燒，再挑一路。另一個有數字的動作是別讓對話停頓超過快取存活時間：Requesty 稱停頓逾 5 分鐘重建快取佔 Claude 帳單 23.1%（單一業者自述，2026-12-01）；訂閱額度內主對話快取存活 1 小時，API key 與 usage credits 預設 5 分鐘，可把 `promptCacheTtl` 設成 `1h`。逐則證據見 [[topics/community-cost]]。

**想省 token，先看 thinking 開關**：官方 usage-limits 文件新增建議——模型有 thinking 開關時，不需要加強推理就直接關掉（[原文](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)，2026-11-05 查）。同份文件同時拿掉了「怎麼搭配 Pro/Max/Ultra 方案用 Claude Code」與「什麼是 Team 方案」兩段舊說明，方案細節改查 [[entities/pricing]]。

**自動起草回報預設開啟，會耗用你自己的 token：** 工具持續失敗、Claude 判斷做不到你要的事、或你指出它的錯誤時，Claude 用 `SendFeedback` 工具自動起草一份回報，卡片顯示在輸入框上方，你可送出、編輯或捨棄，送出前不會傳到 Anthropic；此行為（俗稱「Claude-drafted feedback」）隨官方 Week 35 更新上線（[官方 Week 35 更新](https://code.claude.com/docs/en/whats-new/2026-w35.md)，2026-08-24～28；[SendFeedback 行為說明](https://code.claude.com/docs/en/tools-reference.md#sendfeedback-tool-behavior)）。功能上線三個月後才因一則 HN 推文（500 分，2026-12-06）被廣泛注意。要關閉 → `/config` 把「Claude-drafted feedback」設 off；`/feedback`（無參數）可開啟所有 session 的草稿佇列。

以下三種做法常被提起，**不建議**：「hook 層設讀取上限」（Claude Code 本來就有硬編碼上限，CLI 25,000／Desktop 10,000 tokens，社群在 issue 求的是放寬不是收緊）；「已否決方案索引」（對應官方 issue 已關閉、0 reactions）；「本地小模型分流省 50–60% context」（生態只驗證成本不驗證 context）。

### 模型與 effort

**切換模型有三種方式**：`/model` 互動選單立即切換；`--model` 旗標只影響單次 session；環境變數設永久預設值。切換後用 `/status` 確認目前跑哪個模型。組織設 `managed-settings.json` 時該設定優先於組織層級預設值，但**只套用到本機終端機／IDE session，不套用於 cloud session 或 Claude Desktop 裡的 Claude Code**（[官方說明中心 Claude Code model configuration](https://support.claude.com/en/articles/11940350-claude-code-model-configuration)，2026-11-17 查證）。

**想固定在某一代模型**：寫完整模型名稱，或設 `ANTHROPIC_DEFAULT_OPUS_MODEL`；`opus` 這類別名會隨版本改指新模型，例如 v2.1.354 起指 Opus 5.6（[模型設定文件](https://code.claude.com/docs/en/model-config)，2026-12-26 查證）。實際跑哪個模型的其他例外見 [[topics/model-comparison#現在到底是哪個模型在跑]]。

**換到 5.6 兩款先重測 effort**：官方稱 Opus 5.6 同一檔的思考量跟 5.5 不同，建議從 `medium` 起、連 `low` 一起重測（[Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)，2026-12-23 查證）。Sonnet 5.6 做得更徹底，官方在 Claude Code 預設檔位測得約貴 10%（[Prompting Claude Sonnet 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6)，2026-12-25 查證）。

**跟 `latest` 升過 2.1.354 的人要重設一次**：為 5.5 存的 effort 與 auto-compact 窗口不沿用到 5.6，用 `/effort`、`/autocompact` 重設，其他連帶變更見 [[entities/claude-code-releases#現在該跟哪條]]。

**長 session 中途調 effort 不一定打掉快取**：官方 prompt-caching 文件載明 Opus 5.5、Sonnet 5.5、Haiku 5.5、Fable 5.1 以 API key 或訂閱使用時，中途改 effort 不讓快取失效，例行工作可放心中途降檔；5.6 兩款是否相同本站尚未核對，見 [[topics/code-quality-decline]]。

**subagent 的 effort 可以固定**：`CLAUDE_CODE_SUBAGENT_EFFORT` 與 `CLAUDE_CODE_SUBAGENT_MODEL` 並列，只能固定、不能動態路由，見 [[topics/official-community-gap]]；想讓 ultrathink 關鍵字不再觸發額外思考，設 `CLAUDE_CODE_DISABLE_ULTRATHINK`，見 [[entities/claude-code-releases]]。

### 並行多個 agent

同一 repo 同時開多個 session 沒有官方協調機制（見 [[entities/claude-code-known-issues]]），平行工作前自己拆開。隔離用每個 agent 一個 git worktree，subagent 設 `isolation: worktree` 就拿到獨立的 repo 副本；一個 session 預設同時最多跑 20 個 subagent，上限用 `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` 調（官方 sub-agents 文件，2026-12-12 查證）。隔離之後誰先合併、誰驗收，官方沒有答案：自己用本地合併佇列排序（見[第 6 段](#社群的-tdd-與-ci-做法)）或維持人工把關。逐則證據見 [[topics/community-multi-agent]]。

**開團隊前先比成本**：同一張工單各跑 3 次，單一 Sonnet 對話平均 $0.25、30 秒，多 agent 團隊 $0.81、2.5 分鐘，兩者都過全部隱藏測試（[dev.to](https://dev.to/shubham399/my-agent-team-costs-33x-one-chat-here-is-what-it-bought-41n4)，2026-12-30，單一作者、小樣本），見 [[topics/community-cost]]。

**worktree 不代表 MCP 伺服器也隔離**：官方 Desktop 文件說明，開 Worktree 時 `.mcp.json`、`~/.claude.json` 與外掛的 stdio MCP 伺服器預設仍在主要簽出目錄啟動。
要它在 worktree 內啟動就用 `claude --worktree` 開 session，伺服器可讀 `CLAUDE_PROJECT_DIR` 判斷位置（[官方 Desktop 文件](https://code.claude.com/docs/en/desktop.md)，2026-12-26 查證）。

### 腳本呼叫的省法

官方 headless 文件（2026-09-23 查）記載 `--bare` 旗標——「Add `--bare` to reduce startup time by skipping auto-discovery of hooks, skills, custom commands, subagents, plugins, MCP servers, auto memory, and CLAUDE.md」；官方稱這是 script 與 SDK 呼叫的建議模式，未來會成為 `-p` 的預設值。這與上方「分層 CLAUDE.md」「`claudeMdExcludes`」等互動式 session 的省法不同層級——後者省的是載入內容的量，`--bare` 省的是連自動發現這個動作本身都跳過，只適合不需要專案客製化行為的一次性腳本呼叫。

### 2b. 怎麼探得對

**先做這幾步：**

1. 在委派 prompt 裡要求每條結論附 `檔案:行號`。
2. 收到回報後問「你搜了哪些目錄、哪些沒搜」。
3. 裝 LSP 外掛：它懂作用域，grep 分不出同名符號。

🔴 **這是本頁最該讀的一節，也是整個生態最薄的一塊。**

官方所有的驗證機制——測試、build、`/goal`、Stop hook、reviewer subagent——**全部吃 diff 或 exit code**。而探索的產出是敘述，沒有東西可以跑。逐頁查證五份官方文件後：`common-workflows` 的「理解新 codebase」整段只有正面 prompt 範例，沒有任何一句提醒這些回答可能不正確。

#### 探索的正確率有人量過嗎

**SWE Atlas Codebase QnA**（124 題、11 個 production repo、4 語言，要求 agent 自行探索並實際執行軟體）：Opus 5（Claude Code）xHigh 63.17%。榜單自述更狠：「even the most frontier models (that report >80% on SWE-Bench) score 35% on the benchmark」。

**RepoMirage**（arXiv 2605.26177）對 repo 施加語意保持的擾動——加誘餌／重複程式碼、改名符號、加死碼——測 agent 是真的在讀 repo 還是靠記憶猜測：平均表現 66.8% → 25.3%。論文給這現象命名 exploration drift：agent 確實讀了更廣的 context，卻無法轉成有效的結構資訊。

#### 探錯時會看到什麼

前四種來自一則 GitHub issue 的實測歸納（自陳 200+ sessions，**20–30% 的子 agent 回報含至少一項未經驗證的主張**；該 issue 已 closed as duplicate，無官方回應）：

- **灌水計數** —— 說「找到 15 個相關檔」，實際 3 個，另外 12 個是推測「可能存在」
- **幽靈操作** —— 宣稱「all SQL applied successfully」但沒有任何實際輸出
- **部分搜尋講成窮盡** —— 只搜了 5 個目錄中的 2 個，回報「searched all locations」
- **矛盾被靜默合併** —— 子 agent A 說 3 個呼叫點、B 說 5 個，主 agent 直接選一個，不標記矛盾

再加一種有實驗數據的：**指到同名但不同用途的東西**。在約 2,900 個 TS 檔的 repo 中，`create` 命中 1,585 處（測試 fixture、DB insert、workflow 註冊混在一起），`createStripeClient` 只有 43 處；實測中 agent 指著另一個模組的 Slack ledger 給出自信答案。同一實驗：Haiku 4.5 在命名差的版本產生 4 個錯誤答案，命名改善後 0 個。

#### 最低成本的止損動作

**內建 Explore 的 system prompt 裡完全沒有**引用行號、區分「已驗證 vs 推測」、標示信心度的指示——它只被定義成 file search specialist，要求「report your findings clearly」。證據紀律必須你自己在委派 prompt 裡加。（此為第三方蒐集的 prompt 全文，非官方發布。）

兩個動作，成本近乎零：

1. **要求每條結論附 `檔案:行號`** —— 把好聽的答案變成可查核的答案
2. **問「你搜了哪些目錄、哪些沒搜」** —— 直接戳破「部分搜尋講成窮盡」

社群另有兩種收斂做法值得參考：**寫得出來才算探完**（「Write 'What This Is' — one paragraph, no jargon. If you can't write it, read more.」）；以及信心標籤制——每條結論掛 `✅ Verified`（有 CI 設定／git history／明文文件佐證）／`⚠️ Inferred`（模式推斷）／`❓ Gap`（程式碼看不出來），而 `❓` 自動變成「要問團隊的問題」。連「找不到坑」都要明寫「None found. That's signal too.」

#### 為什麼要裝 LSP

官方給的理由是**省 context**。但從上面的同名符號實驗看，更重要的是作用域：

> Grep for `createUser` and the agent gets the definition, the calls, the comments, and **any unrelated symbol with the same name**. LSP understands scope. Grep can't know that.

#### 該讓 agent 自己找，還是你先框範圍

- **派 A：讓 agent 自己找。** 派多個 subagent 平行探（入口點／資料模型／依賴），核心是「Exploration in subagents. Synthesis in main.」
- **派 B：人先框範圍，agent 只負責讀。** HN 上多位實務者：「ask it to gather context that you know is relevant」「making it explore a lot less, because I know better, and faster, than its slow, expensive navigation」「One typo and the agent may decide they have to reimplement something」

用 Opus 5 派 subagent 時另有一個坑：內部提示詞片段 `heron_brook` 會注入「不要未經要求呼叫 AgentTool」，悄悄蓋過你自訂的委派政策且無法關閉（GitHub issue #80988，未修復）；委派沒生效時先懷疑這個，見 [[entities/claude-code]]。

**兩派都沒有拿出量化比較。** 這是「怎麼有效率探索」目前沒有標準答案的原因。


#### 老 codebase 的特別陷阱

**pattern extrapolation** —— 當 agent 抽樣到的多是舊寫法，它會忠實延續 legacy pattern（例：在已部分遷移到 ORM 的 codebase 裡繼續寫 JDBC boilerplate）。多代並存時，agent 傾向照抄它剛好讀到的那一代。

官方文件裡唯一提到「搜尋結果會不完整」的地方在 troubleshooting 的 WSL 段落：跨檔案系統時「returns fewer results than on a native filesystem」，而且**`claude doctor` 在這種情況下仍顯示 Search 為 OK**——靜默地不完整。

⚠️ **兩個誠實的查無**：「agent 誤判某函式沒被使用（動態呼叫漏掉 call site）」機制上成立但公開案例查無；「動態語言探索更容易出錯」社群共識存在、機制講得通，但沒有任何人量測過。兩者都不寫成有人回報過。

---

## 3. 規劃改動 — 先寫規格，還是直接開工

**先做這幾步：**

1. 一句話講得完的 diff 直接做；要改多個檔案、作法沒把握或不熟那段程式碼時，才進 plan mode。
2. 規格寫明涉及的檔案與介面、不做的範圍，最後一步放端對端驗證。
3. 規格寫完，換一個新 session 執行。

### 官方的四階段與「要不要規劃」判準

官方唯一明文命名的流程是 **Explore → Plan → Implement → Commit**。而要不要進 plan mode 有明確判準：

> **If you could describe the diff in one sentence, skip the plan.**

> Planning is most useful when you're uncertain about the approach, **when the change modifies multiple files**, or when you're unfamiliar with the code being modified.

反向護欄同一節就給了：typo、加一行 log、改名這種**直接叫它做，別開 plan mode**——「Plan mode is useful, but also adds overhead」。

規劃產出物可以直接改：**`Ctrl+G` 用你的編輯器打開 plan**。

**Plan Mode 不是硬防線**：issue #38255（30 則留言、38 讚，Opus 4.6）回報 Plan Mode 開著、系統多次提醒不得編輯檔案時，模型仍直接改了原始檔，官方未回應；需要規劃期絕對唯讀的人，另用 permissions 或 hook 擋寫入，見 [[entities/claude-code-known-issues]]。

官方 Claude Code Projects（beta，僅 Pro／Max，2026-11-14 重新設計）把這一步交給 Claude：你描述目標，它自己界定範圍、拆成多條平行工作線、離開電腦後仍持續跑；是否切得合你預期沒有公開判準，用前先看它拆的範圍，見 [[entities/claude-code]]。

### 官方的規格品質判準

官方有一套 interview 流程（「Let Claude interview you」），並給了規格的三條判準：

> The most useful specs are **self-contained**: they name the files and interfaces involved, state what is out of scope, and end with an end-to-end verification step that proves the feature works.

> **Time spent making the spec precise pays off more than time spent watching the implementation.**

還規定了 session 邊界：**規格寫完換一個新 session 執行**，讓實作的 context 乾淨。

社群流傳的「規格是人類信號，程式碼是 AI 輸出」這句**官方查無**，是社群措辭，本頁不當官方立場引用。

### 社群的 spec-driven 走到哪了

Boris Cherny 反對「vibe coding」推動術語向 spec-driven 靠攏，2026-05-08「coding is solved」爭議多平台延燒。但**方法層有反證，而且比正方紮實**：

- **Scott Logic**（具名機構，一手實測有對照組，2025-11-26）：用 Spec Kit 重建功能——33.5 分鐘、產出 2,577 行 markdown 對應約 700 行程式碼、review 花 3.5 小時；對照組迭代提示 8 分鐘、1,000 行、review 15+9 分。約 10 倍慢，且仍有明顯 bug。結論：「回到瀑布」。
- **三工具同任務實測**（2026-04-13）：Spec-Kit 總分 2.77/5 最低，較輕量的 OpenSpec 4.00 最高。
- **學術**（arXiv 2604.05278，128 runs）：+3.0% judge 分數、+1.7pp SWE-bench——效果量極小。
- **ANMA 的 0/20 vs 13/19 不能當 spec-driven 的證據**：受測模型是 Haiku 4.5，而該 benchmark 自己寫著 Opus 4.8 有無 ANMA 都是 0 violations。它證明的是「便宜模型需要機器可執行的邊界」。

`github/spec-kit` 生態是真的活躍（08-07 查證時 ⭐125,858、fork 11,241、321 open issues，仍在 push；即時星數見 [[topics/skill-interest-watch]]），但——

⚠️ **方法論註記（重要）**：拿「熱門專案根目錄沒有 `specs/`」當反證是無效的。n8n 的 plan 指令原始檔寫著計畫存到 `.claude/plans/<TICKET-ID>.md` 而該目錄是 gitignored。計畫檔是刻意不進版控的暫存物，任何掃 repo 的方法在結構上就看不到規劃行為。

**缺口**：「一個大任務內部該切幾塊」官方與社群都沒有判準。官方只回答了「要不要規劃」，沒回答「規劃成幾塊」。

---

## 4. 實際動手寫 — 錯誤何時被攔

**先做這幾步：**

1. 裝 LSP 外掛，並先裝好語言伺服器本體；沒裝會在 `/plugin` 的 Errors 分頁看到錯誤。
2. 必須 100% 執行的規則寫成 hook；command／HTTP hook 設 `onFailure: "block"`，起不來或逾時也會擋。
3. 開 `permissions.blockWritesOutsideWorkingDirectories`，讓 Write／Edit／NotebookEdit 寫不到工作目錄外。

### 動手前先調的環境

**這一步沒有 skill**，那是 Claude Code 本體在做的事。要調的是環境：

- **LSP 外掛** —— 每次編輯後語言伺服器回報錯誤，型別錯誤與缺 import 不必等你跑編譯器；另可跳定義、找引用、追呼叫階層。要自己先裝語言伺服器本體，沒裝會在 `/plugin` 的 Errors 分頁看到 `Executable not found in $PATH`。
- **`security-guidance` 外掛** —— 三層，深度差很多：每次 edit 是零模型呼叫的字串比對（零成本）；每個 turn 結束跑一次背景模型 review（≤30 檔、連續最多 3 次）；Claude 自己 commit/push 時跑深度 agentic review（每小時 ≤20 次）。預設用 Opus 4.7，可用 `SECURITY_REVIEW_MODEL`／`SG_AGENTIC_MODEL` 換。可加專案自訂規則（`.claude/claude-security-guidance.md` ≤8KB、`.claude/security-patterns.yaml` ≤50 條），只能加不能停用內建。
- **`.claude/rules/` + `paths:`** —— 規則只在碰到匹配檔案時載入。

### 硬擋要靠 hook 或 CI

⚠️ **security-guidance 不阻擋任何東西**：官方明寫「None of the layers block writes or commits」「not deterministic guardrails」「the review model can miss issues」。要硬性阻擋得自己配 hook 或 CI，而 hook 本身也會失靈，三件事先知道：command／HTTP hook 設 `onFailure: "block"`，hook 起不來或逾時就擋下動作、不默默放行；沙箱自動放行（`autoAllowBashIfSandboxed`）遇到含 shell expansion 的指令不保證成立，無人值守前先自測；標為強制的 CLAUDE.md 規則被忽略是長期未解的已知問題，強制性要落在 hook 而不是措辭。用 hook 當防線的人升版後先自測，hook 的失效模式與各 issue 現況見 [[entities/claude-code-features#hooks：事件、失效模式與能不能當防線]]、[[entities/claude-code-known-issues]]。改了 hooks、MCP 或 plugin 設定後要完整重啟 session 才生效、沒有熱重載，改設定前先收尾手上的工作。

**擋指令的 hook 要判斷實際執行的程式**：只比對字串含不含 `rm`，連剛好含這兩個字母的 `git commit` 都會誤擋（[dev.to](https://dev.to/sora_uzu/your-rm-hook-for-claude-code-is-probably-blocking-git-commit-too-3l5h)，2026-12-25，單一作者）。

**用 `mcp_tool` hook 又跟 `latest` 的人**：2.1.353、2.1.354 兩版改了伺服器斷線時的行為（擋下、重試，重試可能執行兩次），升版前照 [[entities/claude-code-releases#現在該跟哪條]] 設 `onFailure`。

### 寫入範圍與沙盒

想把寫入範圍鎖在工作目錄內，可開 `permissions.blockWritesOutsideWorkingDirectories`（預設關）：Write／Edit／NotebookEdit 在任何權限模式（含 bypass）都拒絕寫入工作目錄外的路徑，不必自己寫 hook；官方只列這三個工具，Bash 寫入不在其中（推論）。哪一版起有、`stable` 通道含了沒，見 [[entities/claude-code-releases]]。若依賴 sandboxed Bash 當隔離邊界，v2.1.309 之前的版本比預期鬆（指令執行前會先跑 shell 啟動檔而落在沙盒外，已修），先升級。

沙盒與 auto mode 還有三件事會改到日常步驟：auto mode 會審查 Claude 對你 `PreToolUse`／`PermissionRequest` hook 所執行腳本的編輯，不能靠改 hook 腳本繞過審查；沙盒在 macOS 與 Linux 讓 Claude Code 自身程式唯讀，專案若把 Claude Code 或 Agent SDK 裝在專案內，更新要在沙盒外跑 `npm ci`；macOS 沙盒內要 clone 或建 git repo，需另開 `sandbox.allowNewRepositories`，見 [[entities/claude-code-releases]]。管理員另有 `sandbox.allowManagedExcludedCommandsOnly`（只有管理員能把指令排除在沙盒外）與 `permissions.webFetchAllowRulesSkipAsk`（允許清單內的網站免詢問），個人開發者不用管。
%% 本段出處：官方 CHANGELOG，2026-12-12 查證。hook 腳本編輯審查與自身程式唯讀為 v2.1.346、兩個管理員設定為 v2.1.345；這四項目前只記在本頁，版本頁未載。 %%

### 憑證與第三方外掛

「不再詢問」存進 repo 的密鑰已有官方修補：含密鑰的允許規則現在只在本次 session 有效、不寫檔；曾被存進 repo 的金鑰仍須換，見 [[topics/ai-agent-safety-product-vulns]]。

裝第三方 skill 或外掛前要核對來源與維護者，只看星數或描述不夠——GitHub 上出現過近 500 個偽造的 Claude Code 外掛，見 [[topics/ai-agent-safety-product-vulns]]；想在 skill 載入時攔下它內嵌的 shell 指令，用 `PreSkillShellCommand` hook，見 [[entities/claude-code-features]]。

兩個跟憑證有關的做法：收到求職或外包方寄來的程式測試題 repo，先自己看過程式碼再執行，別直接丟給 agent 跑或裝依賴（Binance 約 63 億美元竊案的其中一步就是 9 月的假招聘 repo，更早的 6 月另有遭竄改的 Homebrew 套件；Binance 官方 2026-11-03 公布，2026-12-25 查證）。[Binance 官方說明](https://www.binance.com/en/blog/community/3229153443759566763)只寫惡意程式碼在工程師設定專案環境時執行，沒有提到由 agent 自動執行（2026-12-25 查證）；攻擊鏈見 [[topics/ai-agent-safety-product-vulns]]；設 MCP 伺服器時用 `claude mcp add-json <name> -` 從 stdin 讀 JSON，token 不留在 shell 歷史，見 [[entities/claude-code-releases]]。

### 權限規則的寫法坑

硬擋層還有幾個寫法上的坑：`permissions.deny` 要覆蓋同一動作的各種寫法——Reddit 一則回報稱對 `git push` 設的 deny 擋不住 `git -C . push`（單一來源，2026-10-14），見 [[topics/community-guardrails]]；允許規則也一樣，`Bash(rm *)`、`Bash(sed *)` 不涵蓋經 `xargs` 執行的同一指令，會改問或在 `claude -p` 直接拒絕，無人值守腳本升版前先試跑；MCP 工具的 deny／ask 規則可細到單一參數（如 `mcp__github__create_pull_request(repo:acme*)`），不必整支工具一起封；hook 回傳的 `updatedInput` 會依 schema 驗證，靠 hook 改寫 schema 以外欄位的寫法會失效。各自從哪一版起見 [[entities/claude-code-releases]]。

### Fable 5.2 的提示做法

**官方的提示做法（Fable 5.2）**：官方〈[Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)〉（2026-11-21 查證）測出提示裡加一句「這份程式碼是你的」，模型把重複程式碼收斂成共用函式的比例由不到 10% 升到約 75%，代價是輸出 token 多 70–80%，且會做沒人要求的改動；只想最小改動時別加，「禁止順手重構」這類限制句壓不住它，見 [[entities/fable-5#跟它怎麼說話]]。

### 社群的強制層與注入層

**社群做法：** 讓它「寫得合你的意」不是攔錯誤，是攔「不合意的寫法」——社群目前收斂在強制層與注入層兩條路：

- **CLAUDE.md 規則遷移到 hooks 強制執行**（06-23 首次收錄，08-25 dev.to 第一手實測追加）：判準是「LLM 偶爾遵守」的留在 CLAUDE.md、「必須 100% 執行」的遷到 hooks（PreToolUse 攔部署指令、PostToolUse 強制跑 formatter）。
- 08-25 案例作者報告規則遵循率從機率性變成 100%，副作用是遵循率提升後改用較便宜的 Haiku 當 builder 也不再顯得冒險。
- 11-28 另有第一手事故：雙引號內一個 backtick 讓 Markdown 筆記被當 shell 腳本執行並自我呼叫到當機，作者把這類已知地雷從筆記改成 PreToolUse hook 擋下（單一作者，見 [[topics/community-guardrails]]）。
- 與 [[topics/community-tech-tools]] 決策表「CLAUDE.md 寫了它不聽」列同一結論（該列標「答案是機制不是工具」）。
- **語意化規則注入取代整份塞給模型**（Writ，05-12）：每次工具呼叫前只注入與當前任務語意相關的規則子集，解的是「規則太多、全量載入既耗 token 又稀釋精準度」——是強制層之外的另一個失效點。
- **自己寫 skill／subagent 前先看錯誤率**（Show HN skillcrossroads，2026-09，單一稽核來源）：對 216 個公開 skill 做靜態稽核，69% 的 description 寫法判定不能可靠觸發；87 個 subagent 中 57% 沒宣告 tools 清單，加計裸 Bash／萬用字元後 85% 不符最小權限。
  - 做法上等於：description 寫到能觸發、subagent 一律明列 tools，見 [[topics/community-guardrails#2026-09]]。
- **開工前先訪談**（dev.to，06-25，單一經驗談）：動手寫之前先讓 Claude 反問 3–5 個關鍵問題確認方向，可視為第 3 段規格的輕量版；防的是「方向錯了才被攔」，比 hooks 更早一步。
- **Repo 慣例自動注入**（Reddit，06-25，單一經驗談）：plugin 靜態分析既有程式碼萃取 convention（愛用哪個 library、命名風格），在每次 Edit/Write 前注入，取代手動維護 CLAUDE.md 慣例段落。

把關分兩型，選的時候先分清：檢查型事後比對、不擋；強制型由 agent 改不到的一層（hook、CI、部署閘）直接擋或回滾。檢查器若和 agent 同處一個環境，agent 可能動到檢查本身（推論），所以「必須遵守」的邊界放強制型；各工具的破口逐列見 [[topics/community-guardrails]]「把關層彙整」。

訊號強度不同：hooks 遷移有兩個獨立時間點的案例（06-23 機制、08-25 量化重演），是本頁少數有重複驗證的社群結論；語意注入、開工訪談、慣例注入目前都只有單一來源，細節見 [[topics/community-tech-patterns]]。

### 新規則放哪層沒判準

**還沒解掉的那一塊（範圍已縮小）**：強制層已有收斂結論，注入層與訪談前置仍是孤例。真正無人談過的只剩**一條新規則寫下來的當下，怎麼判斷它該留 CLAUDE.md 還是該直接做成 hook**——現有案例（含上述 backtick 事故）都是事後才發現某條規則被機率性忽略，沒有人給過事前判準。

---

## 5. Code review — 該用哪個入口，怎麼審得起

**先做這幾步：**

1. 本機先跑 `/code-review`（任何方案都能用，算一般用量）；想少誤報，effort 給 `low`。
2. 要上 GitHub 的 Code Review，先設月上限，挑幾個 repo 用 Once 或 Manual 試跑。
3. 叫 reviewer 只標影響正確性或既定需求的缺口，其餘視為 optional。

**官方有四個 review 入口，誰能用、怎麼付錢各不相同；另有兩個邊寫邊掃的安全外掛。**

`/code-review` 是 Claude Code 內建指令，不是外掛；`/review` 是它的別名（v2.1.223 前 `/review` 是另一個指令）。

| 入口 | 什麼時候跑 | 誰能用、怎麼付錢 |
|---|---|---|
| `/code-review` | 本機背景 subagent，手動 | 任何方案；算一般用量 |
| `/code-review ultra`（ultrareview） | 雲端 sandbox，只有人打才跑 | Pro／Max 各 3 次免費（一次性、不重置），之後每次約 $5–25 usage credits，看變更大小 |
| **Code Review**（GitHub App） | PR 開啟／每次 push／留言 `@claude review` | 限 Team／Enterprise；按 token 從組織 usage credits 扣，沒有單價 |
| `/security-review` | 本機，手動；只審安全問題 | 一般用量 |

**一次多少錢，一句話**：本機兩個入口算你平常的用量；ultrareview 用完 3 次免費後每次約 $5–25；GitHub 上的 Code Review 沒有單價——先設月上限，挑幾個 repo 用 Once 或 Manual 試跑，看後台平均單次成本再乘每月 PR 數（新 repo 預設每次 push 都審，最貴）。對照用的整體參考值：Claude Code 每位開發者每個活躍日約 $13、每月 $150–250（官方 costs 頁的企業部署平均，2026-10-22 查）。估法四步與封頂細節見 [[topics/enterprise-cost-management#LLM code review 一次多少錢：官方給的是估法，不是單價]]。

邊寫邊掃的兩個外掛不算 review 入口：`security-guidance` 每次 edit 自動三層掃描、算一般用量（見第 4 段）；Claude Security 外掛（beta）在 Claude Code 端用你當前 session 的模型掃描，不含網頁版 Claude Security 的 Mythos 掃描，見 [[entities/claude-security]]。

**官方給的成本收斂旋鈕**：GitHub 上的 Code Review——觸發模式選 Manual 或 Once、審查等級選 Quick（Standard 為預設、Deep 最貴）、`REVIEW.md` 列出要跳過的路徑與類別、專屬月上限、看各 repo 的估算成本；本機 `/code-review`——effort 給 `low` 只報最有信心的（少誤報而非少覆蓋，`medium` 起擴大覆蓋），自 v2.1.288 起可加 `--max-findings <n>`（或 `all`、`default`）限制回報條數，見 [[entities/claude-code]]；security-guidance 可分層關閉。

**官方 Claude Ship（2026-11-23）**：Claude 自動審 PR、修問題，並依團隊規則核准變更（Claude Approvals 加 PR Steward 兩套子機制）。具體核准範圍與風險控管官方文件內文本站尚未讀到，先別拿它取代人工審核；媒體稱其 policy check 不能取代必要的 code owner 核准（Superpower Daily，僅標題），要上線先確認與既有 CODEOWNERS 規則的關係；官方文件列出幾條會讓變更無人審就合併的路徑（Claude Approvals 檢查沒設成 GitHub required check、`seats: 0`、搭配 auto-merge 或 merge queue），關閉三個 agent 要依序先 Approvals、再 PR Steward、最後 Code Review，見 [[entities/claude-ship]]；見 [[entities/claude-code-features#Claude Ship：自動審查、修復與核准 PR]]。

**堆疊 PR 與規則回測**：v2.1.352 起 `/code-review --stack` 一次複查整疊堆疊分支，加 `--comment` 可逐分支留言，用 stacked PR 的人不必逐支手動審；v2.1.347 新增 `/eval-builder`（beta，限付費方案），拿過去的 PR 回測 `REVIEW.md`／`/code-review` 規則改了有沒有變準，結果仍是自評、不是多模型對抗審查（官方 CHANGELOG，2026-12-19 查證，見 [[entities/claude-code-releases]]）。

**本機和 PR 上的校準不同**：官方明寫 Code Review 讀 `REVIEW.md`，本機 `/code-review` 不讀、只跟 `CLAUDE.md`。「本機先審再上 PR」時兩邊標準會不一樣（推論：要一致，就把關鍵規則也寫進 `CLAUDE.md`）。

### 社群的做法，以及官方自己的煞車

社群做法收斂度最高的是 **Read-Only Reviewer**（審查者不給寫入權限）。同一招可用到每個角色：靠工具清單約束，不靠角色描述，例如 QA 不給 Edit、developer 不能自己跑測試（dev.to，2026-12-23，單一作者，見 [[topics/community-multi-agent]]）。其他做法另有對抗性審查（計畫前＋程式碼後）、4-agent 分工、跨模型互審（Claude 審 Codex，通過率 71.6% → 89.7%；方法論已查得——[Cross-Model LLM Code Review（arXiv 2607.21656）](https://arxiv.org/abs/2607.21656)：116 則 LiveCodeBench 中／難題、六種條件對照，reviewer 僅見題目與 writer 草稿、不能執行測試。**方向不對稱**：反向（Codex 審 Claude）反而使通過率由 91.4% 降至 82.8%——**不是任一組合互審都有效**）、以及把品質把關前移到任務拆解與驗收條件設計。

agent 開的 PR 說明太長時，Simon Willison 的做法是把完整描述收進 `<details><summary>` 折疊區塊、PR 列表只留一行摘要（單一作者，2026-11-09），可寫進 PR 模板或指示檔，見 [[topics/community-guardrails]]。

官方也推對抗式 review，但**同一節就自己踩煞車**——這句社群幾乎沒人提：

> A reviewer prompted to find gaps will usually report some, **even when the work is sound**, because that is what it was asked to do. Chasing every finding leads to over-engineering: extra abstraction layers, defensive code, and tests for cases that can't happen.

官方的解法是叫 reviewer 只標**影響正確性或既定需求**的缺口，其餘視為 optional。

官方自己的一手案例：Claude Code 團隊稱 Claude 已寫出自身約 90% 的程式碼，審查策略改為在「revert 與事故不增加」的底線下持續壓低人力審查時間，而不是追求每個變更都有人讀過（官方部落格，2026-10-16；HN 396 分）。這是用 revert／事故率而非審查覆蓋率來校準審查強度的判準，沒有公開節省比例，見 [[topics/community-guardrails]]。

**缺口**：分層審查（機械檢查先篩，LLM 只做機械抓不到的）已是共識性建議，但沒有任何一篇留下「分層前後省了多少」的數字；多輪對抗式審查的成本效益比也是徹底空白。

---

## 6. 測試與上線 — 怎麼讓它自己驗完再交給你

**先做這幾步：**

1. 在同一個 prompt 裡就叫它跑檢查並自行迭代。
2. 要管整個 session，用 `/goal` 設可量測的完成條件（如「`npm test` exits 0」，上限 4,000 字元）。
3. 要硬擋，用 `Stop` hook 跑你的 script；連續擋 8 次後 Claude Code 會強制結束。

### 驗證階梯四級

官方 `best-practices` 把「給 Claude 一個能驗證自己工作的方法」放在**全頁第一節**，排在 Explore→Plan→Code 之前。理由：

> Claude stops when the work looks done. Without a check it can run, **"looks done" is the only signal available**, and you become the verification loop.

四級階梯，成本遞增：

1. **同一個 prompt 內** —— 叫它跑檢查並自行迭代
2. **跨整個 session** —— `/goal` 設完成條件，「completion is decided by a fresh model rather than the one doing the work」；評估者不跑工具，只看對話裡說過的話
3. **確定性閘門** —— `Stop` hook 跑你的 script，不通過就不讓這回合結束（連續擋 8 次後 Claude Code 會強制結束，要檢查 `stop_hook_active`）
4. **第二意見** —— 驗證 subagent，「so the agent doing the work isn't the one grading it」

寫 `/goal` 條件的判準：一個**可量測的結束狀態**、一條明確的檢查方式（如「`npm test` exits 0」）、以及過程中不得改變的約束。條件上限 4,000 字元；可加「or stop after 20 turns」來設界。

### 測什麼與怎麼自證

其餘：`/engineering:testing-strategy` 決定測什麼；`/engineering:deploy-checklist` 驗證 CI、依賴並要求**事先寫下 rollback 觸發條件**；官方 recipe 明說 Claude 會照著你既有測試檔的風格與框架寫。

**仍用 Sonnet 5.5（官方已標 Legacy）跑 `low` effort 的，要自己補驗證指令**：官方 prompting 指南（2026-10-03 查證）指出它在 `low` 下可能沒跑真正的檢查就回報完成；在指示裡加「改到可執行的程式就要跑測試／型別檢查／build」，官方測得略增成本、品質無可測變化，見 [[entities/sonnet-5-5]]。

**官方自己怎麼讓 agent 自證**（Anthropic 部落格，2026-11-17，HN 194 分）：Claude Code 團隊稱約 90% 程式碼由 Claude 寫也由 Claude 審，靠端對端、property、差異三種測試迴圈讓 agent 拿證據證明做對，才敢同時平行跑幾十到上百個；結論是並行規模的前提是驗證迴圈，不是多開 agent。細節見 [[topics/community-multi-agent]]。

### 從遠端機器建 PR

**桌面版用 SSH 連到遠端機器時，按「Create PR」前先裝好 `git` 與 `gh`**：官方 Desktop 文件新增此提醒（[官方 Desktop 文件](https://code.claude.com/docs/en/desktop.md)，2026-12-11 查證）；遠端機器沒裝全這兩個工具，建 PR 這步會卡住。桌面版 Code 分頁的 SSH sessions 已轉正式發布（2026-12-15～16），Enterprise 要讓遠端 MCP 伺服器連進內網，MCP tunnels 也已 GA，免開防火牆連接埠，見 [[entities/claude-code-features]]。

### 升版前檢查

**升版檢查：`claude -p` 的預設權限模式會變。** `claude -p`／Agent SDK 未指定權限模式時，在第三方供應商、關 telemetry 或全新安裝上從 `default` 起跑（先前是 auto）；CI 或無人值守腳本若依賴舊行為，要明寫 `--permission-mode auto`。同類會打到無人值守腳本的還有兩項：fork subagent 在 `-p`／SDK／桌面版／VS Code 預設開啟（不想要就設 `CLAUDE_CODE_FORK_SUBAGENT=0`）；停用 telemetry 或非必要流量時，長時間 foreground sleep 會被攔，用 sleep 輪詢的腳本改走官方 Monitor tool。各自從哪一版起見 [[entities/claude-code-releases]]。headless `claude -p` 另有「耗用額度比互動式高」與「一送 prompt 就回 API 400」兩則未修復的回報，批次排程與 CI 上線前先查 [[entities/claude-code-known-issues]]。

**升 stable 前逐項對照**：`stable` 與 `latest` 現在各到哪一版、每一版會改到既有行為的地方（執行檔編譯方式、TLS 憑證、`xargs` 允許規則、self-hosted runner 帳單、`DISABLE_COMPACT`、`ultrareview` 的工作區信任等），逐列在 [[entities/claude-code-releases#現在該跟哪條]] 與 [[feature-radar#⚠️ 升級前要知道的預設值與破壞性變更]]。CI 與無人值守腳本升版前照那兩張表對一次。跟 `latest` 的人另有一串會改到行為的項目（核對到 2.1.358，2026-12-27），列在同一節。

**有日期的變更只看一張表**：哪一天之前要改什麼（例如 `/advisor` 2027-01-05 起關閉、auto mode 2027-02-16 起只接受伺服器端安全檢查，要先升到門檻版本）逐列在 [[feature-radar#⏰ 倒數中]]；換到 Opus 5.6／Sonnet 5.6 的破壞性變更（兩款合計五項）沒有日期，改 `model` 參數那一刻生效，逐項見 [[topics/model-comparison#升級與退役風險]]。

### Fable 5.2 的成本與收手

**Fable 5.2 的成本看 effort，不看提示措辭**：牌價見 [[entities/pricing]]；官方遷移指南稱「別多想」類提示在 medium 以上擋不住思考，xhigh／max 會自開子 agent 審查，成本要看 effort 而非提示措辭，見 [[entities/fable-5]]。官方 5.2 提示指南另有兩點：effort 級名跨模型不對應同樣的思考量，照搬 5.1 調好的值要重跑 sweep；長任務「還沒做完就收手」官方給了可貼進 system prompt 的段落（把逾時、報錯當成自己排除的阻礙、只有刻意的封鎖線留給人），代價是輸出 token 約多三成、它問你的次數變少，風險性動作的確認步驟要自己留，見 [[entities/fable-5#跟它怎麼說話]]。

### 驗收規則與模型比較

**能寫成固定規則的驗收，別交給模型判**：一位作者的 QA agent 用 AI reviewer 驗收測試結果，一次 $0.133（固定規則 $0.005，貴 25 倍），10 次本該判失敗的測試有 7 次誤判通過；換成一條寫死的數值範圍規則後 10 次全對（dev.to，2026-12-20，單一作者實測、無第三方覆核），見 [[topics/community-skills]]。

**AI 判「失敗」也要覆核**：Haiku QA agent 對 7 個埋藏 bug 全數判對，但沒有 bug 的對照案例 3 次有 2 次誤判失敗（[dev.to](https://dev.to/shubham399/i-planted-7-bugs-for-my-qa-agent-did-it-say-invalid-4kd4)，2026-12-27，單一作者），見 [[topics/community-skills]]。

**測 agent 本身穩不穩**：Together AI 開源了 Hurdle，專門測 Claude Code、Codex 等 coding agent 的表現（2026-11-27，兩家媒體報導，測試方法與涵蓋範圍未載），採用前先自行查證，見 [[topics/community-skills]]。

**跨模型比較表現前先釘 effort**：各代的預設 effort 不同，省略 effort 的請求在新世代可能低一級；懷疑新模型變笨前，先用 `--effort` 把兩邊釘在同一檔，見 [[topics/model-comparison]]。

### 跨 session 與收尾把關

`/goal` 只管單一 session；要跨 session 保留狀態或 20 路並行，官方的另一格是 Managed Agents——各選項的分界見 [[topics/anthropic-agent-stack]]「你該用哪個」。

**Stop hook 收尾把關的社群實作**：claude-code-claim-check 在 agent 宣稱 fixed／tests pass 卻無最後一次編輯後的成功證據時退回一次補證據、不連擋兩次；作者自測誤擋由 86 降到 2，樣本為自己的 session 歷史，無第三方覆核，見 [[topics/community-guardrails]]。

### 社群的 TDD 與 CI 做法

**社群做法：** 官方沒回答的問題——「規則寫了 Claude 真的會照做嗎」——社群有一份量化答案，且是負面的：**即使 CLAUDE.md 明寫 `## TDD First` 六行規則，30 天提交審計顯示 60% 的情況 Claude Code 仍先寫程式碼、事後才補測試**（規則遵守率僅 40%；dev.to「I Told Claude Code to Do TDD. It Wrote the Test AFTER the Code 6 Out of 10 Times.」，2026-05-25，原始報導見 [[topics/community-tech-discussions-archive#2026-05]]）。這與第 4 段「CLAUDE.md 規則遷移到 hooks 強制執行」是同一個機率性遵守問題的測試版本。

**社群目前的結構性做法是把 TDD 從「寫在規則裡」改成「寫進流程指令裡」**：Pilot Shell 的 `/spec` 指令把完整 TDD 流程做成單一指令觸發，不依賴 Claude 自己記得規則（2026-05-04）；EvanFlow 的 TDD 驅動迴圈進一步在每個步驟設人工確認節點、不自動 commit，用人在迴圈中把關取代對規則遵守率的信任（2026-04-27）。兩者細節見 [[topics/community-tech-tools]] 工具目錄。

**規模化之後，測試瓶頸從「測不測」轉移到「CI 撐不撐得住」**：多個平行 Claude Code agent 同時觸發建置與測試，會拖垮低規格機器、推高 CI 帳單（作者實測 4–5 個平行 agent 每天推近 90 次 commit）；社群做法是本地合併佇列——commit 排隊逐一完整測試後才合併，取代各分支各自即時觸發 CI（Hacker News「A local merge queue for parallel Claude Code agents」，2026-07-30，見 [[topics/community-tech-patterns-archive#2026-07]]）。

訊號強度：TDD 審計為單一作者、單一 30 天樣本，量化但未見第三方複測；merge queue 為單一開發者工具（2026-07-30），尚無社群採用回饋；Pilot Shell／EvanFlow 為既有工具的既定設計，非針對本問題的新實測。

### 測試型態該不該變

**還沒解掉的那一塊**：三則證據答的是「規則會不會被遵守」與「測試規模化會不會拖垮 CI」，**沒有任何一則回答「用 Claude Code 之後，測試涵蓋率或測試型態本身該不該變」**——例如該不該因為它產出快而寫更多測試、或它容易漏邊界情況而該把測試重心移到邊界案例。這一題社群仍是空白。

---

## 7. 改動之後，怎麼讓既有規則跟上

**先做這幾步：**

1. 先自己定義「改到什麼程度算讓規則過期」，官方與社群都沒有現成判準。
2. 掛一個 `Stop` hook，讓腳本審視這次 session 並提議 CLAUDE.md 更新。
3. 別掛在 `SessionEnd`：所有 hook 共用 1.5 秒預算，不適合跑分析。

**官方給了掛點，但沒給判準。**

**常撞到的問題**：文件與現實脫節，但沒人知道是什麼時候脫節的。

**官方給了兩個掛點**：

- **`Stop` prompt-hook 範式** —— 回合結束時由模型判斷條件是否滿足，不滿足就把 reason 餵回去讓 Claude 繼續做。把「測試是否通過」換成「規則是否該更新」即成立。`large-codebases` 頁也直接建議過這個用法：Stop hook 收到 session transcript 路徑，腳本可以審視這個 session 並提議 CLAUDE.md 更新，趁它暴露的缺口還新鮮。
- **`InstructionsLoaded` 事件** —— 官方專門為「CLAUDE.md 或 rules 檔載入 context」開的 hook，session 開始與延遲載入時都會觸發。

> ⚠️ 想在 **session 結束**做這件事的話：`SessionEnd` 的所有 hook 共用 1.5 秒預算（可拉到 60 秒），不適合跑分析。要用 `Stop`。

**缺口 🔴**：判準無人談——「改到什麼程度才算讓既有規則過期」，官方與社群都沒有。掛點有了，觸發條件要自己定義。

**社群做法：** 本站收錄的資料裡沒有任何一個把「什麼改動算讓規則過期」說成判準的案例，只有三種沾邊做法：

- **隨對話增量改文件**：CodeAlmanac（07-22，HN 54 分，YC S26）從對話紀錄與 diff、PR 增量寫入 codebase wiki，`garden` 指令修過期、斷鏈、重複與無據主張（2026-09-12 查證，見 [[topics/llm-wiki-pattern]]）。
- CodeAlmanac 以對話為觸發，不是以程式碼改動為觸發，至今沒有後續採用回饋。
- **定期回顧**：Patina 的 retro loop 與語意層漂移 CI 測試，見第 8 段。
- **記憶工具的過期處理**：Jevmem 發布後被留言質疑，「舊記錄只標過時不刪」會讓 context 逐步混入過期資訊（HN，2026-09-26，單一留言意見）；hippo-memory 走相反設計，標記某則記憶為錯後不再出現、新事實覆蓋舊事實（GitHub 769 星，僅星數佐證）。兩者處理的是 agent 記憶，不是 CLAUDE.md 條文。

訊號強度：皆單一團隊或單一討論，無第二個獨立案例。官方的兩個掛點仍是唯一可直接用的機制，觸發條件要自己定義。

---

## 8. 規則怎麼不腐爛

**先做這幾步：**

1. 跑 `/doctor` 做設定體檢，再跑 `/skill-doctor` 找出從沒用過的 skill 關掉。
2. 在 PR 裡 review CLAUDE.md 的改動，當成一般文件變更。
3. 每次大型模型發布後回頭檢視，刪掉為繞過舊模型限制而寫、新模型已能自己處理的規則。

**官方的診斷工具只回答「設定有沒有生效」，不回答「內容還對不對」。**

官方的診斷工具都在回答「**設定有沒有生效**」或「**佔了多少**」：`/doctor`（完整體檢且能修，別名 `/checkup`）、`/skill-doctor`（v2.1.252+；每個 skill 的 context 成本與叫用次數，從沒用過的建議關掉——只算用量，不評內容，2026-09-25 查證）、`debug-your-config`（症狀對照表）、`--safe-mode`（停用所有客製化以排查）、`/context` 的 Skills 列、`/hooks` 瀏覽器。

官方也給了 CLAUDE.md 的保鮮做法：**在 PR 裡 review CLAUDE.md 的改動**（當成一般文件變更）；每次大型模型發布後回頭檢視——為繞過舊模型限制而寫的規則，新模型能自己處理之後就該刪。以及診斷語：

> 如果 Claude 一直做你不要的事，即使你有規則禁止它，**那份檔案大概太長，規則被淹沒了**。如果 Claude 問你 CLAUDE.md 裡已經回答過的問題，措辭可能有歧義。

還有兩條官方明列的失敗模式，直接對應維護：**「過度指定的 CLAUDE.md」**（修法：無情地刪；如果 Claude 沒有那條指令也做得對，就刪掉它或改成 hook）、以及同一個問題糾正超過兩次就 `/clear`（「乾淨的 session 配更好的 prompt，幾乎總是勝過累積一堆失敗嘗試的長 session」）。

社群在「CLAUDE.md 管理」提過的做法有四種：以「規則」而非「建議」語氣撰寫並用 CI 攔截違反架構的 PR、Self-improving Rules、防腐爛機制、語意層漂移的 CI 測試——本站查得到實作的都列在下面，沒有一個回答「內容還對不對」。

**社群做法：** 以下都只沾到邊。**Patina**（CLI，MIT，已上 npm）用「retro loop」定期回顧 harness 設定、移除過時規則、整合新規則，鎖定的正是官方診斷語沒接住的那塊——「規則是否仍有效缺乏持續驗證機制、規則只增不減、修復後無回歸測試確保仍適用」；但它是排程觸發的**人工**回顧流程，不會自動比對規則內容與目前 codebase 現狀是否相符（2026-05-04，見 [[topics/community-tech-patterns-archive#2026-05]]）。**語意層漂移 CI 測試**用探針任務＋統計分布比對，六秒 CI 偵測 agent **行為**隨時間偏離預期（2026-05-11，同上）——但驗的是「這次輸出還像不像平常」，不是「CLAUDE.md 寫的東西還符不符合程式碼現狀」。

訊號強度：Patina 與漂移測試皆單一作者首發，逾四個月無第二個獨立案例佐證持續使用或採用回饋；`community-tech-tools`「CLAUDE.md 寫了它不聽」決策表目前也判定「這一列沒有工具可評」，未把 Patina 列為可選首選（見 [[topics/community-tech-tools]]）。

另有兩個沾邊的新做法，皆單一來源：gauge-cli（Show HN，HN 40 分，2026-11-05）用 agent 任務的成功率回頭遞迴修正 CLAUDE.md 等文件，本機執行免帳號，見 [[topics/community-memory]]；換模型版本後 skill 會靜默失效（一位作者靠強迫呼叫不存在工具取得結構化輸出，Opus 5.5 不再配合，2026-11-03），社群建議 description 寫清楚「什麼時候該叫我」、skill 一多就清點清單有沒有被擠掉、硬規則改用 hook、換模型後重跑一次依賴特定輸出格式的 skill，見 [[topics/community-skills]]。

另有兩款常駐式設定檔 linter 同日出現：agnix 驗 CLAUDE.md／AGENTS.md／SKILL.md／hooks／MCP，skill-validator 用 61 條規則掃 4,000+ 熱門 skill，發現 100+ 個把下載內容直接 pipe 進 shell；兩者只驗格式與危險寫法、不驗內容還對不對，agnix 僅星數佐證、skill-validator 抽樣未見第三方覆核，見 [[topics/community-skills]]。

**還沒解掉的那一塊**：「規則內容是否還與程式碼現狀相符」至今沒有直接證據（gauge-cli 只從任務成功率間接回推）——Patina 管規則有沒有被定期清過，漂移測試驗 agent 輸出像不像平常，兩款 linter 只驗格式與危險寫法，沒有一個把 CLAUDE.md 條文拿去跟目前的原始碼狀態做比對。這題官方與社群都還是空白。

---

## 9. 除錯 — 怎麼知道它真的做了

**先做這幾步：**

1. 打 `/context`，看這次實際載入了哪些 CLAUDE.md、skills、rules。
2. 要它出示證據：測試輸出、跑了什麼指令與回傳結果，或結果截圖。
3. sub-agent 說做完了，用 `git diff`／`git log` 確認，不看回報文字。

### 先看實際載入什麼

**懷疑「這個 session 變笨了」，第一步不是換 prompt，是打 `/context`**——看這次實際載入了什麼：哪些 CLAUDE.md／skills／rules 在 context 裡。帶 `paths:` 的規則 compact 後要等碰到匹配檔案才回來；v2.1.304 以前的版本，skill 描述清單 compact 後也不會重載（見第 1 段）。`/context` 同時是第 8 段那組官方診斷工具之一。

### 要它出示證據

官方**幫這個問題命名了**：「The trust-then-verify gap」——Claude 產出看起來合理但沒處理邊界情況的實作。官方的修法一句話：「If you can't verify it, don't ship it.」

最直接對應「誠實回報」的官方做法：

> **Have Claude show evidence rather than asserting success**: the test output, the command it ran and what it returned, or a screenshot of the result.

**Opus 5.5 的提示建議**（官方部落格，2026-10-03）：一次把整個任務講完、點名明確的收尾狀態（如「測試全過」），再放手讓它跑；它完工會主動講清楚做了什麼，但**摘要要你自己核對**——主動報告不代表報告就是對的。

**讓它自己驗完再交給你，一句話**：同一個 prompt 叫它跑檢查 → `/goal` 設可量測的完成條件 → `Stop` hook 跑你的 script、不過不放行 → 驗證 subagent，成本遞增；四級的寫法見[第 6 段](#6-測試與上線-怎麼讓它自己驗完再交給你)。共同重點是**把裁決權從執行者手上拿走**。

### 回報與畫面會騙人

**同一批工具呼叫全標錯誤時，先找第一個真正失敗的**（推論）：單一訊息內的平行工具呼叫只要一個失敗，同批其餘會被自動取消並標為錯誤（GitHub issue #22264，2026-10-16，未修復、官方未回應）；依賴平行工具呼叫的流程不能假設批次內各自獨立，見 [[entities/claude-code]]。

**sub-agent 回報「檔案已寫入」不等於檔案存在**：GitHub issue #4462（仍 open，41 則留言）回報 Task tool 啟動的 sub-agent 稱 Write／Edit／MultiEdit 成功、檔案實際未寫入，官方未回應；靠 sub-agent 代寫檔案時，動手前自己確認檔案真的在，見 [[entities/claude-code-known-issues]]。同型的另一個案例是 orchestrator 回報「已新增一行」但分支零 commit，根因是規則要求實作委派給 subagent、沒人真的提交（dev.to，單一作者，2026-12-06）；完成與否看 `git diff`／`git log`，不看回報文字，見 [[topics/community-multi-agent]]。

**某輪看起來沒回應或問題對話框前的說明消失，先別重送**：Fable 5 的回覆偶被誤顯示成 thinking 區塊（#74558），先展開確認；先輸出文字再呼叫 AskUserQuestion 時前面的文字不顯示（#65662，未修復），把說明放進問題本身，見 [[entities/claude-code-known-issues]]。

### 翻紀錄與重現問題

**要看它當時實際看到什麼**：v2.1.300 起 transcript 每次請求多記當時的 system prompt 與 tools，可直接翻；分享 transcript 前要知道裡面現在含完整 system prompt。

除錯本身：`/engineering:debug` 提供重現 → 隔離 → 診斷 → 修復的流程；官方 recipe 建議**直接告訴 Claude 重現指令並給它 stack trace**、說明錯誤是間歇還是穩定發生。無法在本機重現的場景（硬體在迴路、生產限定），這流程第一步就會卡住。

### 社群的偵測與預防

**社群做法：** 靜默失敗的社群對策分兩路——**偵測**與**預防**。偵測面：「你的 AI Subagent 在騙你」一文從 317 色碼平行清理任務的踩坑記錄歸納出 4 種靜默失敗模式（各 subagent 回報「完成」，實際檢查卻不然；dev.to，2026-07-29）；另一獨立來源指出 MCP server 在長 session 中會無聲斷線，Claude Code 對已失效工具的呼叫因此得到靜默失敗，對應做法是心跳檢查＋自動重連。預防面：**對抗性雙 Claude 審查**是目前唯一有多專案追蹤的做法——計畫前做法讓 Agent B 實際讀真實 codebase 挑戰 Agent A 的計畫（2026-06-25）；程式碼完成後做法則是起草者／批評者角色分工，作者追蹤六個生產專案，回報執行後的靜默失敗變少（未給數字），尤其長任務與規格不完整場景（2026-05-12）。三者細節見 [[topics/community-tech-patterns]]。**與官方的關係**：`/goal`／驗證 subagent 解的是「怎麼確認完成」，這些社群做法解的是「怎麼在完成之前先防止樂觀偏差」，兩者互補。

**「說做完了但沒做」的證據導向工具**（皆單一作者、僅星數或自報數據，無第三方採用回饋，首選與判斷以 [[topics/community-tech-tools]]「我卡在這裡」決策表為準）：canary 在 E2E 測試失敗時附螢幕錄影、console log、network HAR 與 Playwright trace；nomos 擋刪測試、改回傳值這類讓編譯器放行的作弊（見 [[topics/community-guardrails]]）；Gravitas 把先查證才完工的紀律套到 Gemini。

### MCP 斷線與沒被呼叫

**MCP 連線莫名斷掉、cache 突然失效時的三個排查方向**（dev.to，2026-11-17）：多個伺服器的 schema 塞滿 context；工具回應超過 8MB 會讓 stdio 伺服器被砍、回報 `Connection closed`（對應官方 issue #105703）；工具順序變動悄悄洗掉 prompt cache。只有 8MB 一項有 issue 佐證，見 [[topics/community-integrations]]。若是「某個工具為什麼沒被呼叫」：一則 dev.to 120 次實測（2026-12-17，單一作者）顯示三個各自宣稱「先檢查我」的 MCP 伺服器，Claude Code 與 Codex 全部照辦（40/40），沒有這句指示的那個伺服器則一次都沒被查（0/20），所以描述裡的優先權指令不會互相稀釋，沒寫的反而被晾著。

### 靜默失敗仍難分辨

**還沒解掉的那一塊（範圍要縮小）**：`/goal` 的評估者不跑工具，只能判斷 Claude 已經在對話中說出來的東西——Claude 沒講的，它抓不到。要真正閉環得靠 `Stop` hook 這種跑 script 的確定性閘。工具失敗、API 錯誤、用量耗盡三種靜默失敗源頭混在一起難以分辨，仍是缺口。

---

## 熱門專案實際怎麼設定

以下是一手觀察（2026-08-08），非文獻引用。**取樣**：GitHub 星數 >3000 且 2026-06-01 後有 push 的前 300 名 → 逐一探測 root 的 `CLAUDE.md`／`AGENTS.md`（89/300 有 `CLAUDE.md`，108 有 `AGENTS.md`）→ 人工排除教學／awesome-list／skill 蒐集庫 → 取 14 個真的拿來開發產品的專案（react、n8n、transformers、next.js、excalidraw、deno、bun、playwright、home-assistant、uv、zed、grafana、ghostty、rclone）。

### 想看範例，直接讀這幾份

這些專案沒有出 PDF 或指南——**它們的檔案本身就是給 agent 讀的成品**，所以直接開 raw 連結看最準。按你想學什麼挑：

- **極簡但夠用** → [uv](https://raw.githubusercontent.com/astral-sh/uv/HEAD/AGENTS.md)（25 行）。全部 23 條都是與預設不同的專案慣例，格式是 `PREFER #[expect()] over #[allow()]`、`AVOID shortening variable names`。沒有一句在描述結構，最接近官方理想。
- **規則怎麼長出來** → [zed](https://raw.githubusercontent.com/zed-industries/zed/HEAD/.rules)（原文已失效）（188 行）的 `# Rules Hygiene` 一節，細節見下方「調查發現」。
- **踩過的坑怎麼寫** → [next.js](https://raw.githubusercontent.com/vercel/next.js/canary/AGENTS.md)（513 行）。`## Development Anti-Patterns` ＋ `### Test Gotchas` 整整 64 行，是 14 份裡坑清單最完整的；但同一份也把目錄結構寫了兩次，正反面都能看。另可對照 [deno](https://raw.githubusercontent.com/denoland/deno/HEAD/CLAUDE.md) 的 `## Troubleshooting`，分 Build／Test／Permission／Performance 四類。
- **分層與團隊治理** → [grafana](https://raw.githubusercontent.com/grafana/grafana/HEAD/AGENTS.md)（169 行）：各目錄自帶 `AGENTS.md`，另有 `## Human Review Gates`。
- **`.claude/` 結構最完整** → [bun](https://raw.githubusercontent.com/oven-sh/bun/HEAD/CLAUDE.md)（239 行）。skills、commands、docs、hooks（PreToolUse ＋ PostToolUse）全套。

⚠️ **看的時候別只開 `CLAUDE.md`**——9/14 的 `CLAUDE.md` 只是個指標，真正內容在 `AGENTS.md`。

### 調查發現

**`CLAUDE.md` 大多不是內容檔，而是指標（9/14）** —— symlink 或 `@AGENTS.md` 轉給共用檔，實際內容在 `AGENTS.md`。rclone 寫明理由：guidance 放 `AGENTS.md`，shared with all AI coding agents。

**`.claude/rules/` 零採用（0/14）** —— 官方大推的 `paths:` 路徑範圍化，這 14 個沒有一個在用。他們用三種別的方式：目錄自帶 `AGENTS.md`（grafana，根檔頂部列清單要求在那些目錄工作時去讀）、每個 crate 自己的 `.rules`（zed）、`SessionStart` hook 條件載入（react）。

**長度：10/14 符合 200 行** —— 超標的 next.js 513、deno 433、n8n 333、bun 239，而這四個同時有最多 skills（18／22／8／6），代表長度沒被分流走。最短的 uv 只有 25 行。

**目錄結構：10/14 有寫** —— 官方 `memory` 頁說 `/doctor` 的瘦身建議會砍掉目錄結構（見第 1 段），實務上大多數還是寫，next.js 甚至寫了兩次。但 zed 明文反對，理由值得抄：

> Avoid architectural descriptions of a crate. **These go stale fast and the agent can gather them by reading the code.** Rules should be traps to avoid, not maps to follow.

**zed 還把「規則怎麼長出來」寫進規則檔**（`# Rules Hygiene`）：新規則必須同時 non-obvious／repeatedly encountered／specific enough to act on；agent 不得在功能開發中直接改 `.rules`，只能在 PR description 開一個「Suggested .rules additions」段落由 reviewer 決定。

**人為關卡（4/14 明寫）** —— grafana：「"Open a PR" in a task description is intent, not permission to push without review」；playwright：「Never `git push` without an explicit instruction to push」；ghostty：「Never create an issue. Never create a PR」。

⚠️ **樣本限制（必讀）**：中位數星數約 91,000，最低 59,010——連 3k–20k 星的中段班都沒取到；14 個裡 4 個 Rust 專案有 3 個本身就是 AI／開發工具公司做的，對 agent 設定的投入大概率高於一般專案；只探了 root 檔，只在子目錄放設定的專案會被漏掉；`.claude/rules/` 的 0 命中只驗證過這 14 個。

---

## 官方文件導讀：想深入該讀哪一頁

官方文件的完整索引在 [llms.txt](https://code.claude.com/docs/llms.txt)，跟 codebase 工作相關的是這些。每頁後面標的是「它在回答什麼」：

- [prompting-claude-opus-5-6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)（2026-12-23 查證）、[prompting-claude-sonnet-5-6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6)（2026-12-25 查證）—— 5.6 相對 5.5 的行為差異與可加的提示；Opus 5.6 頁稱這些寫法給直接呼叫 API 的應用，Claude Code 不必加。重點見第 2a 段「模型與 effort」。
- [prompting-claude-opus-5-5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5)（2026-09-28 發布，HN 187 分）—— Opus 5.5 相對 Opus 5 的行為差異與因應寫法：effort calibration、無人值守／多代理任務的進度回報、安全拒答、frontend 設計、貼上文字處理等。
- [prompting-claude-fable-5-2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)（2026-11-21 查證）—— Fable 5.2 的 effort 重跑 sweep、長任務收手的 system prompt 段落、「這份程式碼是你的」的收斂與代價；重點見第 4、6 段。
- [Getting the most out of Opus 5.5 in Claude and Claude Code](https://claude.dev/blog/getting-the-most-out-of-opus-5-5/)（2026-10-03，HN 224 分）—— 在 Claude 與 Claude Code 怎麼提示它、怎麼放手讓它跑長任務、完工後怎麼核對結果；重點見第 9 段「Opus 5.5 的提示建議」。
- [large-codebases](https://code.claude.com/docs/en/large-codebases) —— **大 repo／monorepo 該怎麼設定**。全站唯一專門講這件事的一頁，含可貼上就用的 `settings.json`。
- [memory](https://code.claude.com/docs/en/memory) —— CLAUDE.md 怎麼載入、rules 的 `paths:`、auto memory、`/doctor` 的減法原則。
- [best-practices](https://code.claude.com/docs/en/best-practices) —— Explore→Plan→Code 四階段、驗證階梯、CLAUDE.md 的 include／exclude 表、五種失敗模式。
- [sub-agents](https://code.claude.com/docs/en/sub-agents) —— Explore／Plan 的規格，以及 subagent 啟動時到底載入了什麼。
- [context-window](https://code.claude.com/docs/en/context-window) —— **compact 之後什麼還在、什麼消失**。想搞懂長 session 為什麼會失憶就看這頁。
- [features-overview](https://code.claude.com/docs/en/features-overview) —— CLAUDE.md／rule／skill／hook／subagent 的選用對照，以及「什麼徵狀出現時往哪一層搬」。
- [code-review](https://code.claude.com/docs/en/code-review)、[code-review-costs](https://code.claude.com/docs/en/code-review-costs)、[ultrareview](https://code.claude.com/docs/en/ultrareview) —— 官方 review 的入口、方案限制與計費。
- [security-guidance](https://code.claude.com/docs/en/security-guidance) —— 邊寫邊審的三層機制與上限。
- [costs](https://code.claude.com/docs/en/costs)、[prompt-caching](https://code.claude.com/docs/en/prompt-caching) —— 成本基準，以及**哪些動作會讓快取失效**（切模型會；改 effort 要看模型，見第 2a 段）。
- [claude-directory](https://code.claude.com/docs/en/claude-directory) —— `.claude/` 底下每個檔案的用途。
- [skills](https://code.claude.com/docs/en/skills)、[hooks-guide](https://code.claude.com/docs/en/hooks-guide) —— skill 的載入與截短規則、hook 的生命週期事件表。
- [goal](https://code.claude.com/docs/en/goal) —— `/goal` 的條件怎麼寫才有效。

官方另有兩處會持續更新，值得定期看：[changelog](https://code.claude.com/docs/en/changelog)（逐版本，近乎每日，雜訊多）與 [whats-new](https://code.claude.com/docs/en/whats-new/index)（週報，每期挑兩個功能深講，雜訊低）。

---
## 附錄：產出物格式類 skill

按「你要生出什麼檔案」選用，來自 `anthropics/skills`：Word／Excel／簡報／PDF 是 `docx`／`xlsx`／`pptx`／`pdf`；互動網頁 artifact 是 `web-artifacts-builder`；前端視覺設計 `frontend-design`；網頁應用測試 `webapp-testing`；MCP server 是 `mcp-builder`；呼叫 Claude API 是 `claude-api`；做新 skill 是 `skill-creator`。

`engineering` 外掛（`/plugin marketplace add anthropics/knowledge-work-plugins` → `/plugin install engineering@knowledge-work-plugins`）另提供 `/engineering:architecture`、`system-design`、`testing-strategy`、`deploy-checklist`、`tech-debt`、`documentation` 等十個。**plugin skill 一律帶命名空間**，`/engineering:code-review` 與內建的 `/code-review` 是不同東西。

---

## 目前結論

- **官方比社群厚得多**，尤其在探索、規劃、驗證、review 四段。社群真正補位的有三處：session 語意搜尋、符號級索引、把「必須 100% 遵守」的 CLAUDE.md 規則升級成 hook。
- **官方文件自己有衝突**，最明顯的是 CLAUDE.md 該不該寫專案結構（`features-overview` 說寫，`best-practices` 與 `memory` 的 `/doctor` 說不寫）。分界是讀 code 推不推得出：架構決策的理由該寫，目錄樹與逐檔描述不該寫。
- **官方沒把 trade-off 講完的地方，是本頁的價值所在** ——`paths:` 省 context，但 compact 後要等碰到匹配檔案才回來，必須時時生效的規則別加；這要跨兩份官方文件才拼得出來。
- **兩個還沒有答案的地方**：分層審查到底省多少（官方給了 Code Review 的估法，分層前後的數字沒人量）、規則過期的判準（掛點有了，觸發條件無人談）。

---

## 相關實體

- [[entities/claude-code]] — 版本、已知問題、指令與旗標
- [[entities/claude-skills]] — 官方 Skills 產品線與生態動態
- [[entities/boris-cherny]] — 反 vibe coding、spec-driven 論述來源
- [[topics/community-tech-patterns]] — 社群實戰做法集，本頁社群做法的出處
- [[topics/community-large-codebase-workflow]] — 大型 codebase 的四條主線
- [[topics/model-comparison]] — 選模型與 effort
- [[topics/official-community-gap]] — 官方與社群的缺口全貌

---

## 參考來源

官方文件清單與每頁在回答什麼，見上方「[官方文件導讀](#官方文件導讀想深入該讀哪一頁)」；這裡只列導讀沒收的三頁：

- [Claude Code SDK / headless mode](https://code.claude.com/docs/en/headless) — `--bare` 旗標省啟動時間，第 2a 段
- [How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work) — 關 thinking 省 token 的建議，第 2a 段
- [Claude Code model configuration](https://support.claude.com/en/articles/11940350-claude-code-model-configuration) — 模型切換三法、`/status`、managed-settings.json 的適用範圍，第 2a 段

%% 官方文件查證日：導讀清單 2026-08-08 首查；context-window、memory、sub-agents、code-review 系列 2026-10-22 重查；headless 2026-09-23（同日 hooks-guide 補 `exit 1`／`exit 2` 語意，含 `Stop` hook 特例）；usage-limits 2026-11-05；model configuration 2026-11-17；prompting-claude-fable-5-2 2026-11-21。技能清冊 2026-11-28 查證，2026-12-19、2026-12-26、2027-01-02 複查近 7 天無增減。 %%

社群與一手觀察：

- [anthropics/skills](https://github.com/anthropics/skills) ／ [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) — 官方技能清冊
- [Putting Spec Kit through its paces](https://blog.scottlogic.com/2025/11/26/putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall.html) — spec-driven 反方實測
- [Cross-Model LLM Code Review（arXiv 2607.21656）](https://arxiv.org/abs/2607.21656) — 跨模型互審通過率方法論，[[topics/community-guardrails]]「查證備註」2026-08-13 查證
- 熱門專案設定調查 — 14 個 repo，2026-08-08 一手觀察，樣本限制見該節

%% 拆頁評估 2026-10-22：不拆，每群太薄（三群中只有「CLAUDE.md 與規則層」約 222 行過 150；切走它母頁仍約 427 行，逾母頁 300 行上限；使用者同日定本頁要讓讀者只讀這份就夠） %%

%% 拆頁評估 2026-12-26：正文 863 行，不拆，理由＝分不出群。按讀者問題可分三群：CLAUDE.md 與規則層（第 1、7、8 段＋熱門專案）、探索與成本（第 2 段）、把關與除錯（第 4～6、9 段），行數都過 150，「每群太薄」已不成立；但子故事三題第 2 題三群全答不齊（本頁沒有事件流，每段是現在的答案，子頁寫不出自己的時序）。另使用者 2026-10-22 定本頁要讀者只讀這份就夠。 %%
