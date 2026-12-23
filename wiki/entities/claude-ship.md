---
page: "entities/claude-ship"
kind: "entity"
type: "feature"
status: "beta（Code Review 正式版；PR Steward 與 Claude Approvals 公開測試版）"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-12"
last_news_update: "2026-12-12"
status_main: "beta"
matrix_role: "功能"
days_since_news: 11
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 11
inbound_links: 4
attribution_count: 1
attribution_last: "2026-12-12"
top_source: "official-docs"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Ship

Anthropic 的 GitHub PR 代理組合：Code Review 找問題、PR Steward 推修正、Claude Approvals 依規則報核准，2026-11-23 發布。

**類型：** feature
**狀態：** beta（Code Review 正式版；PR Steward 與 Claude Approvals 公開測試版）
**領域：** 🛠️ 工具/功能
**對照角色：** 功能（Claude Code 專屬）
**首次出現：** 2026-11-23
**最後更新：** 2026-12-23
**最後新聞更新：** 2026-12-23

> **最新動態**（2026-12-23）
> 官方 Changelog 補上 `/eval-builder` 具體操作：在 repo 根目錄執行，會顯示過去哪些 bug `/code-review` 原本抓不到，據此建立測試集調整 `REVIEW.md` 規則。

## 現況

Claude Ship 只開放 Team 與 Enterprise 組織，由 Owner 在 Organization settings > Claude Ship 開啟；ZDR、HIPAA、CMEK 組織不可用。三個 agent 各自計費，按 token 從組織 usage credits 扣，不含在方案用量內。

會不會沒人看就合併：官方文件說，是否合併由你的設定與 GitHub 分支規則決定。PR Steward 設計上不核准也不合併；Claude Approvals 的檢查只有設為 required check 才擋合併，詳見下方「沒人看就合併的路徑」。

## 誰能用、怎麼開

- **方案**：Team、Enterprise。Enterprise 可領促銷 credits，資格見[官方條款](https://support.claude.com/en/articles/17603594-free-code-review-promotional-credits-for-claude-enterprise)。
- **不可用**：開了 Zero Data Retention、套用 HIPAA 設定、或用客戶自管加密金鑰（CMEK）的組織；Approvals 另在 FERPA 或 Access Transparency 設定下無法啟動。
- **平台**：GitHub；PR Steward 也支援連接的 GitHub Enterprise Server（port 443）。
- **開啟權限**：Claude Ship 設定需 Owner；Claude Approvals 則是任何能把 policy file 合進預設分支的人都能啟動，Owner 可整組織關閉。
- **建議順序**：一次一個 agent、先在一個 repo 試——Code Review，再 PR Steward（先設 Manual `@claude steward`），最後 Approvals（先用 observe 模式）。
- **關閉順序**：先關 Approvals，再 PR Steward，最後 Code Review；因為 policy 在 Code Review 關閉時仍可能觸發計費的審查。

## 三個 agent

| agent | 做什麼 | 狀態 |
|---|---|---|
| Code Review | 讀變更與周邊程式碼，以行內評論回報問題，依嚴重度排序 | 正式版 |
| PR Steward | 處理失敗檢查、合併衝突、審查意見並推 commit | 公開測試版 |
| Claude Approvals | 依 policy file 回報還需幾人核准，可視情況送核准審查 | 公開測試版 |

- **Code Review**：官方說明可能漏掉 bug 與資安問題；`/eval-builder`（beta）在 repo 根目錄執行，顯示過去哪些 bug `/code-review` 原本抓不到，用來建立測試集、調整 `REVIEW.md` 規則（[Changelog](https://claude.com/changelog/eval-builder-for-code-review-beta)，2026-12-21）。
- **PR Steward**：在雲端 session 以 Claude GitHub App 身分工作，PR 上掛 `claude-pr-steward-watching` 標籤；移除標籤或留言 `@claude stop` 即停。略過草稿、fork、bot 或無 repo 寫入權的人開的 PR（Owner 可改設定納入草稿或改手動觸發）。小而明確的審查意見會改，大的或涉及設計的只回覆不推。
- **Claude Approvals**：PR 上出現名為 **Claude Approvals** 的檢查與一則理由留言；標題帶「(observe mode)」代表該次未強制執行。政策條件可讀 PR 的事實（改動行數、作者、目標分支）與分類器判斷，但讀不到 CI 結果，CI 要另設 required check。
- **互動**：`.claude/approvals.yml` 進預設分支後，自動 Code Review 通常只在有規則點名 `claude/code_review` 分類器時才繼續；原本用 Code Review 的團隊要把它加進規則的 `advisory`。
- **指令**：Claude Code 內對自己的 PR 下 `/ship`、`/steward`；兩者以你個人身分跑、算你自己的用量，與 PR Steward（組織計費）不同。關掉 agent 後這兩個指令仍可用，需另行關閉。

## 沒人看就合併的路徑

官方文件列出下列情形可能在沒有任何人核准下合併：

- **檢查是選用的**：Claude Approvals 檢查要設為 GitHub required check 並啟用強制，才會擋合併。
- **`seats` 設 1 或 0**：`seats: 1` 作者自己即可滿足；`seats: 0` 連人類審查都不需要。
- **GitHub 把 Claude 的核准算數**：分支規則只要求 1 個核准時，Claude 的核准審查可以就是那一個。防法是在強制執行的根 policy 加一條對所有路徑的 `claude: comments` 規則。
- **規則設 `claude: approves`**：Claude 可核准未經人看過的變更；官方建議改成只在 Code Review 通過時才核准。
- **GitHub auto-merge 或 merge queue** 搭配不要求人核准的 policy。

## 收費

- 三個 agent 都按 token 從組織 [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans) 扣，不含在方案用量內。
- Claude Approvals 計費對象是 classifier 執行與 policy 觸發的 Code Review；**observe 模式也計費**。
- PR Steward 在 Owner 設定上限前沒有自己的花費上限。
- 在 Organization settings > Usage 關掉 usage credits，已開啟的 agent 仍會繼續執行並向組織計費；要停止收費得依關閉順序關掉 agent。
- 計費總覽見 [[entities/pricing]]；11-23 當日記錄見 [[entities/pricing-history]]。

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥🔥🔥🔥🔥 |
| 試用價值 | ⏳ |
| 最適合 | 常手動審 PR、想讓 Claude 代勞初審與修補的 Team／Enterprise 團隊 |
| 不適合 | 啟用 ZDR／HIPAA／CMEK 的組織；分支規則只要求 1 個核准的 repo（先補防線） |

> 詳細最新熱度見 [[feature-radar]]。目前沒有獨立的社群實測報告，試用價值依官方文件判斷。

## 使用指南

最小起手（官方建議流程，查證日 2026-12-12）：

1. Owner 到 Organization settings > Claude Ship 開啟 Code Review，再開 PR Steward 並先選 Manual。
2. 在 repo 預設分支加 `.claude/approvals.yml`，先用 observe 模式：

```yaml
# .claude/approvals.yml
version: 1
mode: observe
rules:
  - purpose: "A change takes two people, and Claude doesn't approve."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    advisory: [claude/code_review]
```

3. 觀察 **Claude Approvals** 檢查幾天，確認 policy 判斷合預期，再決定是否設為 GitHub required check。
4. 本機試用：在 Claude Code 對自己的 PR 下 `/ship`。

## 相關議題

- 功能機制與桌面版對應能力：[[entities/claude-code-features#Claude Ship：自動審查、修復與核准 PR]]
- 對 Claude Code 旗標的對應：`CLAUDE_CODE_DISABLE_SHIP`、`CLAUDE_CODE_DISABLE_DESKTOP_SHIP`，見 [[topics/claude-code-experimental]]
- policy check 不能取代人工 code owner：見 [[topics/ai-agent-safety-cyber]]
- 熱度追蹤：[[feature-radar]]

## 參考來源

- [Tune code review with /eval-builder](https://claude.com/changelog/eval-builder-for-code-review-beta)（查證 2026-12-23）
- [Claude Ship](https://code.claude.com/docs/en/claude-ship)（查證 2026-12-12）
- [Claude Approvals](https://code.claude.com/docs/en/approvals)（查證 2026-12-12）
- [PR Steward](https://code.claude.com/docs/en/pr-steward)（查證 2026-12-12）
- [[news/2026-11-23]]

## 歷史記錄

| 日期 | 事件 |
|------|------|
| 2026-12-23 | 官方 Changelog 公開 `/eval-builder` beta 具體操作（repo 根目錄執行、以過去 PR 建測試集調整規則），補上 2026-12-12 僅標題可用的缺項 |
| 2026-12-12 | 官方文件索引新增 `/eval-builder`（測試與調校 Code Review）一頁，僅標題可用；重讀三份官方文件建頁；新增「沒人看就合併的路徑」與關閉順序 |
| 2026-11-29 | 官方文件查證：Code Review 正式版；PR Steward 與 Approvals 公開測試版；限 Team／Enterprise |
| 2026-11-24 | 熱度升至 🔥🔥🔥🔥🔥（兩日 10+ 家媒體跟進）；Superpower Daily 標題稱 policy check 不能取代人工 code owner 核准（僅標題） |
| 2026-11-23 | **官方發布 Claude Ship**：Code Review、PR Steward、Claude Approvals 三個 PR agent；官方文件索引同日新增 16 頁設定與疑難排解文件 |
