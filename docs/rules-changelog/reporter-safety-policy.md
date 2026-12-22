# .claude/reporter-rules/safety-policy/ 沿革（教訓存檔）

本檔是安全政策記者兩份規則檔（`daily.md`／`pages.md`）的歷史敘事，不是待執行規則。考古鏈：`[加入: 日期]` → 本檔 → `wiki/log.md` 同日 Query 條目。

（2026-09-13 由 `wiki-ingest-safety-policy.md` 條文旁的敘事搬入；條文一字未改。）

**2026-09-06**（兩頁同批改版）：`ai-agent-safety` 的舊條文指名 `## 事件記錄` 這一節，但該頁從來沒有這一節——條文因此改寫為「事件 prepend 進 `## 技術彙整`」並明寫本頁沒有那一節。同日另修 `anthropic-government-policy` 的一處：archive 頁反過來指著主頁 `## 攻防紀錄` 的條目，蒸餾時會斷鏈，因此加上「蒸餾前先確認 archive 沒有反指」這一句。

## 2026-10-04（攻擊表「最後動態」定義）

10-03 lint：「現在還擋不住的攻擊」表的「套件供應鏈」列沒有日期，5i 的 90 天退場判準算不出。表本身不設日期欄，補定義：最後動態＝該列在本頁事件記錄中日期最新那一則；列內看不出日期者，在表下 `%% … %%` 維運備忘逐列記下最後動態與對應事件。

## 2026-10-25（評測越界事件升格為子頁 topics/ai-eval-boundary-incidents）

W43 週度延伸回顧，安全政策記者提案、使用者「前面的你就全做吧」確認：UK AISI／Mythos 5／Anthropic 自揭評測事故整線從 `ai-agent-safety`（1,936 行、散在七處）搬到子頁 `topics/ai-eval-boundary-incidents`。理由：10-23 官方量化（43 次中 9 次越界）後同線三則跟進，且 AISI 122／10／19 與 Anthropic 43／9 兩套數字口徑需要一個固定的家。`daily.md` 負責頁面表加子頁列與每日動作一行；`pages.md` ai-agent-safety 節加「子頁路由」。

## 2026-12-12（提示注入頁拆出 topics/ai-agent-safety-injection-defense）

`topics/ai-agent-safety-prompt-injection` 正文 865 行、事件流 92%，11-14 已評估「該拆」。71 則技術彙整中 45 則的主角是非 Claude 產品或防法教學，蓋過「什麼載體打得到我」這條主線。切成姊妹頁（都掛 `topics/ai-agent-safety`），不做母子頁：母頁契約要求事件流全部下沉且 300 行以內，剩下的 Claude 系事件又得再開一頁。`pages.md` 第 0 條第 ③ 問因此多一層主角判斷，新頁兩張表各給上限與入口——防法表的入口刻意擋掉「又一篇同類教學」，因為定向補抓每天最多 3 則，多數就是這一類。sweeps 5i 同步。

## 2026-12-20（研究用途限制升格為子頁 topics/claude-research-use-restrictions）

W51 週度延伸回顧，安全政策記者提案、主編判定做：Anthropic 12-18 公告從下一代 Opus 起擋 LLM 預訓練研究，一週內 Hacker News 有四串高分討論、八家以上媒體報導，內容卻散在兩個 RSI 子頁、社群爭論頁、商業風險頁與資安頁共五處。新開子頁掛在 `topics/recursive-self-improvement` 底下，`.claude/reporter-rules/safety-policy/daily.md` 的 RSI 路由列同步加上第三個子頁的收件範圍。

## 2026-12-22（規則瘦身）

`.claude/reporter-rules/safety-policy/pages.md` 的兩張結論表（`## 現在有哪幾條線在動`、`## 現在還擋不住的攻擊`）原本各是一段五六百字的長句，判準、排序、退場、滿載、補位、入口、狀態全擠在一起；改成逐項清單，條文內容未刪，字數幾乎不變（1.79 萬 → 1.78 萬字）。本組沒有程式在擋的表格契約佔絕大部分，沒有可砍的敘事。`.claude/reporter-rules/safety-policy/daily.md` 與 `.claude/agents/wiki-reporter-safety-policy.md` 未動。

搬出的一句理由：讓位註記寫進 `%% %%` 而不進正文，是因為讓位理由對讀者沒有價值（「表滿載」另是 `scripts/check_reader_language.py` 的禁詞，條文保留這半句）。
