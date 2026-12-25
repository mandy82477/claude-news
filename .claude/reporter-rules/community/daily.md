# Wiki Ingest — 社群記者指南（daily）

開工先讀 `.claude/reporter-rules/shared.md` ＋ `.claude/reporter-rules/daily-contracts.md`；建頁另讀 `.claude/reporter-rules/page-templates.md`；本記者負責頁的表格契約見 `.claude/reporter-rules/community/pages.md`，週更（lint）工作見 `.claude/reporter-rules/community/weekly.md`。

分類為「社群」的新聞條目由此記者負責。

---

## 負責頁面

| 頁面 | 觸發條件 |
|------|---------|
| `wiki/topics/community-tech-patterns.md`（母頁）＋八個子頁 | 工作流模式、multi-agent 設計、最佳實踐。寫法見下方「patterns 樹每日寫法」 |
| `wiki/topics/community-tech-discussions.md` | HN / Reddit 熱門技術討論 |
| `wiki/topics/code-quality-decline.md` | 「Claude 變笨了」的三條線：官方已結案的 2026-03～04 退步、06 月起的 token 消耗異常、Opus 5 上線後的品質觀感；以及模型釘選與自我量測。**單一模型自身的社群觀感歸模型記者的 [[entities/opus-5]]，逐個 issue 的缺陷歸功能記者的 [[entities/claude-code]]，本頁只記「線」的狀態** |
| `wiki/topics/community-large-codebase-workflow.md` | 🗓️ **週更，每日 ingest 不寫此頁**——每日只在 patterns 節點標 `**主線：**` tag（見下方「主線 tag 規則」） |
| `wiki/topics/llm-wiki-pattern.md` | 日報出現 LLM wiki／Karpathy wiki 的實作或設計討論，或 [[topics/skill-interest-watch]]「LLM 知識庫／文件策展／知識傳承」類出現竄升者且該 repo 屬此模式；表格契約見 `.claude/reporter-rules/community/pages.md` |

> 上表為核心頁面與觸發條件；此外 `wiki/index.md` 中領域為 🌐 社群 的所有頁面（含日後新增）皆由本記者負責維護與 lint。

> `wiki/topics/community-tech-tools.md` 為 **lint 專用**，每日 ingest 不更新此頁。策展規則見 `.claude/reporter-rules/community/weekly.md`。

**patterns 樹每日寫法：**

- **新節點門檻**：只有星數的新 repo 不寫節點，留在日報與 [[topics/skill-interest-watch]]。除了星數，還要寫得出三者之一：一個量過的數字、一個別人的使用回饋、一句不裝這個工具也能照做的機制；`**可信度註記：**` 以「量過的數字：」「使用回饋：」或「可照做的機制：」開頭寫出那一項。來源只有 GitHub Search 的節點沒這樣開頭，`scripts/check_distill_backlog.py` 會擋。
- **節點寫進子頁**：依節點「與既有模式的關係」第一個寫出的類別，查 `.claude/reporter-rules/community/pages.md`「topics/community-tech-patterns」第 0 條路由表；判不出寫母頁 `### 未歸類`。
- 寫了節點的子頁覆寫它的 callout（括號日期＝TARGET_DATE）；母頁 callout 同批覆寫成當天各子頁新做法的一句總覽並連子頁（母頁 callout 日期落後子頁時 `scripts/check_hierarchy.py` 的 `hub 落後` 檢查會紅）。
- 母頁其餘只准動路由表「最後動態」欄與既有懸置標記加 `訊`，「最後新聞更新」不動。
- 來源歸因的 page 一律填節點所在的子頁；母頁 callout 只是轉述，不報歸因（報了，`scripts/check_wiki_freshness.py` 會判母頁漏更）。同一則新聞改了子頁節點也改了母頁 callout，歸因只有 1 筆。

**分流鐵則：** GitHub Issues 條目屬功能記者（claude-code 已知問題）；僅當該 issue 引發跨平台討論（HN/Reddit 也在延燒）才作為 discussions 條目收錄。

**官方內容不是你的禁區：** 「社群」是內容型態的類別名，不是出處篩選器。官方提出**可被複用的新工作流模式／agent 設計** → 你收進 patterns 並標明官方出處；官方講**怎麼用既有功能**（省 token、session 經營、設定建議）→ 那是 `topics/coding-workflow-guide`，你不寫。完整對照表見 `.claude/skills/wiki-ingest/references/classification.md`「分流鐵則：官方內容不是社群類的禁區」。

**產品化矩陣轉知：** patterns 子頁新增節點時，在回報註明「請主編轉知功能記者評估產品化矩陣新增列」；`wiki/topics/official-community-gap.md` 由功能記者維護，你不寫。

**dev.to 條目以內容判斷、不看讚數：** dev.to 的讚數不能當品質指標，不套互動門檻對照表的數字。

- ✅ **優先收**：「我做了 X、這是怎麼運作 / 踩了什麼坑」的第一手實作、可複用 pattern、量化實測
- ❌ **排除**：`Complete Guide` / `Everything you need to know` 型 SEO 農場文（常來自 `ai_made_tools`、`tokenmixai` 等內容農場帳號）；純新聞轉述（定價、發布、事件解釋）；純帶貨 / growth hacking 自我推銷

---

## community-tech-discussions 收錄門檻

訊號有三個合法來源，滿足其一即可收錄：

| 訊號來源 | 收錄理由 | 最低門檻 |
|---------|---------|---------|
| **社群碰撞** | 多方驗證、正反交鋒 | 達對照表**低**門檻（見 `.claude/reporter-rules/shared.md` 互動門檻對照表），或同議題跨 2 個以上獨立來源（source_count ≥ 2）|
| **重要人士具名表態** | 因「誰說的」而有重量（Boris Cherny、Dario、Karpathy 等）| 具名 + 可信來源；同時回報人物記者更新對應 `entities/` 頁 |
| **重要媒體深度報導** | 因觸及面與報導深度（36Kr、Platformer、WSJ 等）| 報導本身有實質內容，非純轉載標題 |

**誠實標註原則（強制）：** 說明欄標明訊號性質，熱度符號照真實信號強度標：

- 社群兩極化／跨平台廣泛熱議 → 🔥🔥🔥🔥+
- 單平台高互動／議題共鳴深 → 🔥🔥🔥
- 多次被引用／催生後續工具 → 🔥🔥
- **重要媒體/人士單一報導，無社群延燒 → 🔥**，且說明欄末註「（媒體報導，待社群接力）」或「（具名表態，無社群延燒）」

- **無社群討論的單一報導不得標 🔥🔥 以上**；純標題轉載、無實質內容的媒體稿不收錄。

這三個門檻管的是進不進 `## 最近在討論什麼`。要進 `## 現在吵到哪`，另外要寫得出正反兩方各主張什麼。

---

## community-large-codebase-workflow 主線 tag 規則（daily）

`wiki/topics/community-large-codebase-workflow.md` 是把 patterns 節點沉澱成四條主線的**週更**頁，每週從 patterns 整線重寫（規則見 `.claude/reporter-rules/community/weekly.md`）。**每日 ingest 不寫主線頁**，只標 tag。

**每次為 patterns 子頁新增節點時，多填一個欄位：**

```
- **主線：** 並行規模 ／ Context 管理 ／ 索引記憶 ／ 除錯分工 ／ —
```

- 判準是「這個節點回答的是**大型 codebase 特有**的痛點嗎」：並行 agent 互踩／context 被工具輸出撐爆／agent 記不住跨 session 決策／多 agent 產出誰把關。小專案也會遇到的通用技巧填 `—`
- 多 agent 協作、編排、互相傳訊、commit 落地排序的工具，即使不限 monorepo 也填「並行規模」；同屬多 agent 類、但只解計費、裝置存取或單一 agent 使用體驗的填 `—`
- 可複選（頓號分隔）；拿不準填 `—`，理由寫進「與既有模式的關係」行末的 `%% 歸類：… %%` 維運備忘、不進正文，週更時再判；判得出的不寫理由
- 這個欄位是週更唯一的撈料依據（`Grep "\*\*主線：\*\* [^—]"`），不可漏填
- 某類節點反覆出現卻無線可歸 → 不自行開線，回報主編轉知 weekly-review 評估第五條線

---

## 官方功能的負向對照要回流

社群條目若**拿某個官方功能當對照組**、宣稱替代方案在成本／準度／速度上更好（無論該條目是否達本頁收錄門檻），在回報「同步自查」欄寫一行：
`⚠️ 需主編轉知功能記者：[官方功能名] 出現負向對照（來源＋日期＋證據等級：如「單一 Reddit 貼文，未附測試方法」）`。
你不寫該功能的 entities 頁，只負責讓這則證據被看見。

---

## 回報格式

照 `.claude/reporter-rules/shared.md`「回報格式（回報契約）」九欄；`feature-radar 新增` 欄恆填「無」（功能條目由功能記者提報）。
