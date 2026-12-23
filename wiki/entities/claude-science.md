---
page: "entities/claude-science"
kind: "entity"
type: "product"
status: "beta（公開測試版，2026-10-23 官方查證）"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-04"
last_news_update: "2026-12-04"
status_main: "beta"
matrix_role: "專用版"
days_since_news: 19
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 19
inbound_links: 10
attribution_count: 24
attribution_last: "2026-12-04"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Science

**類型：** product
**狀態：** beta（公開測試版，2026-10-23 官方查證）
**領域：** 🛠️ 工具/功能
**對照角色：** 專用版（獨立桌面 app）
**首次出現：** 2026-07-01
**最後更新：** 2026-12-04
**最後新聞更新：** 2026-12-04

> **最新動態**（2026-12-04）
> Claude Help Center release notes 新增段落：Claude Science（beta）現於 Claude 網頁版與桌面版內部開放存取，非僅原獨立桌面 app；存取路徑原文截斷未附（查證來源：[release notes](https://support.claude.com/en/articles/12138966-release-notes)，2026-12-04）。

---

## 現況

**存取方式擴大（2026-12-04）：** Claude Help Center release notes 新增段落稱 Claude Science（beta）現「rolling out inside Claude, on the web and in the Claude desktop app」，不再侷限於原本的獨立桌面 app；存取路徑原文於此處截斷，完整範圍未附（查證來源：[release notes](https://support.claude.com/en/articles/12138966-release-notes)，2026-12-04）。

**Claude 協助繪製神秘細胞結構**：Anthropic 生物研究團隊 2026-11-04 發表（官方頁「Investigating vault particles with Claude」），首度解出原核生物 vault 顆粒的 3D 結構（噬菌體蛋白 L05、96 份同蛋白、體積較哺乳類 vault 大約 25%）；Claude 負責蛋白搜尋、DNA 設計、cryo-EM 影像處理（RELION），並將純化由約三天縮至約 90 分鐘、34 小時內得初版模型；vault 生理功能仍未知。Benzinga 報導即此文。官方頁未使用「How scientists use Claude」標題，亦未提及 CRISPR，與 09-24 CRISPR 特徵酶系統無明示關聯（來源：[Investigating vault particles with Claude](https://www.anthropic.com/news/investigating-vault-particles-with-claude)，查證 2026-11-21）。

**蠍毒神經毒素蛋白質結合物（2026-10-21）：** Anthropic 公布研究成果：Claude 自主設計出可中和蠍毒神經毒素的蛋白質結合物。投資機構 Citrini Research 應用此法測試 211 個候選蛋白，篩出 17 個有效 binder，尚待實驗室進一步驗證（Hacker News 111 分，4 個來源，含 Google News、HN Repo Bridge 跟進）。

CRISPR 特徵酶系統發現的完整時序見下方「歷史記錄」（2026-09-24～10-06）。

%% 維運備忘：物理學家挑戰題（09-26）、DRC 伊波拉應用案例（09-25）兩段已移入「歷史記錄」表，不在現況雙重維護（「現況不被時序侵蝕」規則）；DRC 案例單一來源、低互動（HN 27 分），暫無專屬頁面 %%

Claude Science 是 Anthropic 於 2026-07-01 發布的科學家專用 AI 工作台 app。整合研究常用工具套件與可稽核 artifact（Auditable Artifacts），定位為科研人員的端對端 AI 研究平台。使用者可直接存取此 app，無需自行配置底層 API。

**形態與方案（2026-10-23）：** 產品頁標 Claude Science (beta)、公開 beta；為獨立桌面 app（macOS／Windows／Linux），從瀏覽器連線，用你方案內的 Claude 模型，另經 NVIDIA BioNeMo skills 接 Evo 2、Boltz-2、OpenFold3。Pro／Max／Team／Enterprise 可用（Team／Enterprise 需管理員開），學術與非營利有 Team plan for Scientists（[官方產品頁](https://claude.com/product/claude-science)）。

核心功能組合：
- 研究常用工具套件（整合資料分析、文獻搜尋等研究場景工具）
- 可稽核 artifact：研究產出有稽核軌跡，可追蹤 AI 在研究過程中的介入點
- 運算位置由使用者選：本機、Linux／HPC 登入節點、雲端 VM，或 Slurm（SSH）、Modal 帳號（2026-10-23 官方查證；非 Anthropic 動態調配的雲端運算）

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥 |
| 試用價值 | ⚡ 有條件推薦 |
| 最適合 | 學術研究者、資料科學家、需要 AI 輔助的實驗室工作流 |
| 不適合 | 純軟體工程任務（用 Claude Code 更適合）；非研究場景 |

> 詳細最新熱度見 [[feature-radar]]

## 使用指南

直接前往 Anthropic 官方頁面存取：[Claude Science AI Workbench](https://www.anthropic.com/news/claude-science-ai-workbench)

## 核心功能

- **研究工具套件**：整合科學研究場景常用工具，降低工具切換摩擦
- **可稽核 Artifact**：研究產出含完整稽核軌跡，支援研究可重現性與透明度要求
- **運算位置可選**：本機、HPC 登入節點、雲端 VM、Slurm（SSH）或 Modal 帳號（2026-10-23）

## 相關議題

- [[entities/claude-code]]（同為 Anthropic 工具產品線）
- [[entities/managed-agents]]（研究工作流可能運用 agent 能力）
- [[topics/anthropic-business]]（Anthropic 宣布將自行開發藥物，屬重大商業策略訊號，見商業頁面追蹤）

## 參考來源

- [Claude Help Center release notes](https://support.claude.com/en/articles/12138966-release-notes)（官方文件變更偵測，2026-12-04 查）
- Google News / Benzinga："Anthropic Says Claude Helped Scientists Map a Mysterious Cell Structure"（2026-11-06，僅標題可用）
- Google News / Anthropic："How scientists use Claude"（2026-11-05，3 個來源聚合，僅標題可用；官方 vault 頁未使用此標題，2026-11-21 查證）
- [Anthropic Research: Claude designed protein binders against scorpion neurotoxins](https://www.anthropic.com/research/claude-scorpion-toxin-binder-design)（2026-10-21，Hacker News 111 分，4 個來源）
- Hacker News 討論：[item?id=50170021](https://news.ycombinator.com/item?id=50170021)（70 則留言）
- [Anthropic Science: Yes, Claude can do nine loops](https://www.anthropic.com/research/yes-claude-can-do-nine-loops)（2026-09-25，Hacker News 103 分）
- [Anthropic Blog: Claude discovers a novel enzyme system with CRISPR-like repeats](https://www.anthropic.com/news/claude-discovers-novel-enzyme-system)（2026-09-23）
- [Anthropic Blog: Claude Science AI Workbench](https://www.anthropic.com/news/claude-science-ai-workbench)（2026-07-01）
- Google News / the-scientist.com："Anthropic's Secretive AI-Powered Wet Lab Breaks Cover and Makes First Discovery"（2026-09-24，僅標題可用）
- Google News / Gizmodo："Claude Found a Mysterious CRISPR-Like System—but Anthropic Can't Say What It's Capable of"（2026-09-24，僅標題可用）
- Google News / The New York Times："Anthropic's A.I. Is Teaching Itself Biology. Now It's Made Its First Discovery."（2026-09-24，僅標題可用）
- Google News / New Scientist："Anthropic's discovery will, at best, be just another gene-editing tool"（2026-09-25，僅標題可用）
- Google News / therundown.ai："Anthropic's Claude spots an unexplained system in viral DNA"（2026-09-25，僅標題可用）
- [Anthropic: The Situation Report](https://www.anthropic.com/features/ebola-response)（Hacker News，2026-09-25）
- Hacker News＋Google News / The New York Times：[Did Anthropic's A.I. Really Make a Scientific Discovery on Its Own?](https://www.nytimes.com/2026/09/27/science/anthropic-biology-enzyme-mestre.html)（2026-09-27，11 分／3 個來源）
- Google News / the-scientist.com："Was Anthropic's Biology Breakthrough Borrowed From Another Scientist's Work?"（2026-09-29，僅標題可用）
- Google News / WIRED："Anthropic Says It Discovered a Crispr-Like System. Now What?"（2026-09-29，僅標題可用）
- Google News / IBM："What Anthropic's AI biology experiment actually showed"（2026-10-06，僅標題可用）
- Google News / the-scientist.com："Early Verdicts on Claude Science: Faster Workflows, But Gaps Remain"（2026-07-15，僅標題可用）
- GitHub Search: [anthropics/life-sciences](https://github.com/anthropics/life-sciences)（576★，2026-08-17 查證）
- [[news/2026-10-21]]
- [[news/2026-10-06]]
- [[news/2026-09-30]]
- [[news/2026-09-28]]
- [[news/2026-09-25]]
- [[news/2026-09-24]]
- [[news/2026-07-01]]
- [[news/2026-07-15]]
- [[news/2026-08-17]]

## 歷史記錄

| 日期 | 事件 |
|------|------|
| 2026-12-04 | Help Center release notes 新增段落：Claude Science（beta）rolling out 進 Claude 網頁版與桌面版內部，不再僅獨立 app；存取路徑原文截斷（[release notes](https://support.claude.com/en/articles/12138966-release-notes)）。 |
| 2026-11-06 | **細胞結構報導**：Benzinga 轉述 Anthropic 2026-11-04 官方文章（vault 顆粒 3D 結構，見上文；[來源](https://www.anthropic.com/news/investigating-vault-particles-with-claude)，查證 2026-11-21） |
| 2026-10-23 | 官方查證：產品頁標 beta；運算跑在本機／HPC／雲端 VM／Slurm／Modal，非動態調配的雲端運算（[來源](https://claude.com/product/claude-science)） |
| 2026-10-21 | Anthropic 公布 Claude 自主設計可中和蠍毒神經毒素的蛋白質結合物；Citrini Research 測試 211 候選、篩出 17 個有效 binder，待實驗室驗證（HN 111 分，4 個來源） |
| 2026-10-06 | IBM 發文檢視 CRISPR 特徵酶系統發現「實際上顯示了什麼」，延續 09-27 起對原創性與能力範圍的質疑；僅標題可用 |
| 2026-09-29 | the-scientist.com 與 WIRED 同日跟進，延續原創性質疑：the-scientist.com 稱發現可能借用另一科學家既有研究成果，WIRED 追問能力範圍是否已釐清；皆僅標題可用 |
| 2026-09-27 | 紐約時報追問 CRISPR 特徵酶系統發現是否真為 Claude 獨立完成；同日 Benzinga 報導另一名科學家稱先前已有類似發現，對原創性提出質疑 |
| 2026-09-26 | Anthropic Science 部落格訪談：物理學家 Matt von Hippel 拋出理論物理挑戰題，一個月後被解出；HN 103 分，4 個來源同日報導 |
| 2026-09-25 | the-scientist.com 揭露：CRISPR 發現出自 Anthropic 保密中的「AI 驅動濕實驗室」首度公開成果；New Scientist、Gizmodo 對其科學意義與能力範圍表示保留 |
| 2026-09-25 | Anthropic 部落格揭露剛果（DRC）團隊自 5 月起用 Claude 協助 Bundibugyo 伊波拉疫情接觸史記錄，近 8000 例確診近半數死亡 |
| 2026-09-24 | Anthropic 宣布新設生命科學研究團隊與實驗室；早期成果為 Claude 僅獲高層指引即發現一組具 CRISPR 特徵的新型酶系統，與本頁 Claude Science app 是否同一產品線原文未載明 |
| 2026-08-17 | GitHub Search 發現官方 repo `anthropics/life-sciences`（576★），為「Claude for Life Sciences Launch」的 Claude Code Marketplace，長期託管 `marketplace.json`；與「Claude Science」品牌關係待後續報導釐清 |
| 2026-07-15 | the-scientist.com 報導科學研究者早期評價：工作流程加快，但仍存在功能缺口；僅標題可用，細節待補 |
| 2026-07-01 | 正式發布，科學家專用 AI 工作台 app，整合研究工具套件與可稽核 artifact |
