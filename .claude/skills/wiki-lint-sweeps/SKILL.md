---
name: wiki-lint-sweeps
description: /wiki-lint B 段：主編親做／親查的十五個週更掃描（5a–5o），涵蓋熱度降溫、逾期待查證清算、結論表退場與投資訊號結算。
disable-model-invocation: true
---

# Wiki Lint — B 段：主編掃描（5a–5o）

由 `.claude/skills/wiki-lint/SKILL.md` 在 A 段（記者收報）之後帶起。這十五步只在這裡被觸發。

每步的判準與回報格式住 `.claude/skills/wiki-lint-sweeps/references/sweeps.md`，執行該步之前讀對應節。回報行原樣填進步驟 8 的 lint 紀錄。

## 十五步

| 步驟 | 做什麼 | 執行方式 |
|---|---|---|
| 5a | feature-radar 熱度降溫 ＋ ⏳ 逾期處置 | 主編親做 |
| 5b | 跨家任務榜單週更（`topics/model-task-leaderboard`） | 主編派 `general-purpose` ＋ `model: "haiku"` |
| 5c | 逾期待查證清算（Lane A／Lane B、結案回掃） | 主編按頁面所有權派六記者並行（明寫 `model`，prompt 帶 `【5c 查證授權】`） |
| 5d | 歸因忠實度抽查（多頁來源對原文 3 筆＋隨機對日報 2 筆） | 主編親做 |
| 5e | pricing「通路與乘數」複查 | 主編親查 |
| 5f | devpractice 週彙整 | 主編派 devpractice 記者（明寫 `model`） |
| 5g | 高引用但停滯（frontmatter signal 消費端） | 主編親做，逐頁二選一時派對應記者 |
| 5h | 投資訊號回顧環（催化劑＋兩週方向結算） | 主編親查 |
| 5i | 安全與政策四表結論退場複查 | 主編親做 |
| 5j | 商業健康度五表退場複查 | 主編親做 |
| 5k | 社群三張結論表＋討論兩表退場複查 | 主編派社群記者 |
| 5l | 模型頁世代表複查（fable-5／opus-5） | 主編親做 |
| 5m | code-quality-decline 三條線 issue 狀態複查 | 主編親做 |
| 5n | official-community-gap「官方補了沒」表對官方一手 | 主編親做 |
| 5o | 厚頁清單（正文逾 600 行、逾 60 天未交代切法） | 主編親做 |

## 順序與相依

- 5f 排在六記者收報之後，開發實務記者才讀得到社群記者本週更新完的頁。
- 5e 先於 5j：5j 核對合作表快照日時以 5e 更新後的 pricing「資料截至」為準。
- 其餘各步互不相依，單步失敗只影響該步，其餘照跑。
- 雲端執行 5b／5c／5e／5m／5n 前先跑 egress 探測，不得未探測就跳過；5h 不需探測。判斷表與 repo 未授權的寫法見 `.claude/skills/wiki-lint-sweeps/references/sweeps.md`「雲端 egress 探測」節。

## 邊界

- 由主編（本機主 session 或雲端頂層 session）執行；派工帶明確 `model`，記者派工照 `.claude/skills/wiki-ingest/SKILL.md` 步驟 3（等完成通知收齊才進下一步），記者不可再呼叫 Agent tool 委派。
- `news/` 唯讀、`log.md` 只能 append、繁體中文為主：見 `wiki/CLAUDE.md`「🚫 絕對限制」；wiki 檔案只能建立或修改在 `wiki/`（repo 根下）路徑內。
- 本段沒有要使用者決定的事：5g 連續 2 輪照該節改宣告單頁豁免、不動全域門檻；5k 滿載讓位照 `.claude/reporter-rules/community/pages.md` 的讓位序直接做（含移出列的細節條目一併處理）；5o 厚頁照 `.claude/reporter-rules/page-lifecycle.md`「升格／併回 verify 流程」直接拆，拆錯一週內併回。
- 驗證閘：十五行回報全部有值（跳過者寫明跳過理由）才算完。

> **沿革檔：** `docs/rules-changelog/wiki-lint.md`——條文中「沿革檔 YYYY-MM-DD」皆指該檔對應段（歷史敘事不進 agent 讀取範圍）
