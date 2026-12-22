# 第 (1) 段：頭條

頭條講目標讀者這週最該知道的那一件事。讀者是誰見 `.claude/rules/collection-scope.md`「目標讀者」，動筆前重讀一次。

- **選題**：主編列候選，讀者選。至少三個候選，`wiki/reader-notes.md` 狀態 ⏳ 的 🔍 興趣主題與「社群熱度補掃」最熱的一題必須在列；官方自己說只影響極少數人的不列。每個候選一行：發生了什麼、讀者要不要做什麼、期限。然後照 `.claude/skills/weekly-report/references/cold-read.md` 第一關交給讀者選。
- **標題**：一句只講一件具體的事，沒讀過本刊的人能照著覆述；寫事實或答案，不寫讀者做不出來的指示。頭條與每篇專文的標題由 Opus 定稿：主 session 不是 Opus 就派 `model: "opus"` 的 agent 回兩三個候選，主編從中選。
- **正文**：先講這週出了什麼，再講為什麼重要。延續上週的線，第一句交代前情。收尾一句告訴讀者要不要做什麼。與專文同題時，怎麼做留給專文，用一句話指過去。數字第一次出現附來源連結，本刊自己的推論標「（本刊推論）」。

格式與字數見 `.claude/skills/weekly-report/references/contracts.md`，由 `scripts/check_weekly_ledger.py` 看守。
