---
name: weekly-report
description: 產生本週週報（頭條＋記者專欄＋技術補充＋下週看什麼＋數字），輸出 weekly/YYYY-Wnn.md。週報本體，通常由 /weekly 代為呼叫。
disable-model-invocation: true
---

# Weekly Report — 週報產生

平常由 `/weekly` 帶起（`.claude/commands/weekly.md`），那時跳過步驟 7；單獨執行只用來補跑或修正某一期。`/weekly-report 2026-W30` 指定週次，不給就是今天所在的 ISO 週。

**讀者**：使用者自己，加上會被轉寄到的人——沒跟到前情也要讀得懂。**全文五分鐘讀完。**

寫稿要讀的只有這幾份，寫到那一段再讀那一份：

| 檔 | 內容 |
|---|---|
| `.claude/skills/weekly-report/references/template.md` | 整期的空白範本，照著填 |
| `.claude/skills/weekly-report/references/headline.md` | 頭條 |
| `.claude/skills/weekly-report/references/columns.md` | 官方出了什麼、討論綜述、專欄、要動的事 |
| `.claude/skills/weekly-report/references/forecast.md` | 下週看什麼、數字 |
| `.claude/skills/weekly-report/references/cold-read.md` | 讀者把關兩關 |

`.claude/skills/weekly-report/references/contracts.md` 是程式契約表，改格式或改程式的人才讀，寫稿不用。

## 步驟

1. **週次與路徑**：輸出 `weekly/YYYY-Wnn.md`。
2. **蒐集素材**：先 `git pull --rebase`。選題看近 7 日 `news/*.md`（唯讀）、`wiki/log.md` 同期紀錄、`wiki/feature-radar.md`、`wiki/reader-notes.md` 狀態 ⏳ 的 🔍 興趣主題。日報的社群來源只有 Hacker News 與 dev.to，所以每期用 WebSearch（`mode: "extended"`）補查三題：本週 Claude／Claude Code 的社群討論、官方新產品的使用者反應、別家 coding agent 或模型的大新聞，再用 `https://hn.algolia.com/api/v1/search` 核對高分串。搜到而日報沒有的列為候選；別家的消息只在會改變 Claude 使用者選擇時寫。內容要寫深時，`wiki/`、舊日報、官方文件、外部來源都能用。
3. **防重複**：看近幾期的頭條與專文標題，撞題要有這週的新東西。
4. **選頭條**：列候選，照 `.claude/skills/weekly-report/references/cold-read.md` 第一關交給讀者選。
5. **寫**：照範本填，各段寫法見上表。
6. **驗**：`python scripts/check_weekly_ledger.py` 綠了之後，照 `.claude/skills/weekly-report/references/cold-read.md` 第二關派讀者讀，結果寫進 `weekly/cold-read.jsonl`。之後這一期凍結存檔，不因後來的新聞回頭改；只有讀者看不懂的寫法、`/weekly` 收尾補掃發現的事實誤判、使用者要求換頭條這三種情形可以改，改了在 `wiki/log.md` 記一筆。
7. **收尾**（單獨執行才做）：`git add weekly/`，commit `weekly: YYYY-Wnn 週報`，其餘照 `.claude/skills/web-publish/SKILL.md` 的 `Step 4`／`Step 5`（閘是 `scripts/gate_web_build.py`），web commit 訊息 `web: rebuild YYYY-Wnn 週報上站`。

## 邊界

- 互動數（讚數、留言數、分數）標「（MM-DD 快照）」。
- `news/` 唯讀；不改 `wiki/reader-notes.md` 的狀態。
- 與 `.claude/skills/wiki-weekly-review/SKILL.md` 是兩段獨立工作，週報先、策展後。
- 沒有網路時改寫素材自足的題，檔尾註明。

沿革：`docs/rules-changelog/weekly-report.md`。
