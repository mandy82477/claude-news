# 日報（`news/YYYY-MM-DD.md`）格式契約

`.claude/skills/news-digest/SKILL.md`（Step 1b）的格式單一來源。選材判準不在本檔，見 `.claude/skills/news-digest/references/selection.md`。

## 機械契約字串（勿改；新增時登記 `.claude/review-registry.json`）

**script 會 grep 的字串只住這張表**，下方規則引用時指回本表、不另抄。改任何一格必須同步右欄消費端。

| 契約字串／形狀 | 消費端 | 改壞的後果 |
|---|---|---|
| 區塊標題 emoji（📌⭐🔧💰📰💬🧭📡） | `build_web.py` SECTION_EMOJI → JSON key（`app.js` 消費的是 key，不是 emoji） | 該區塊整段不進網站，且被吞進前一區的 body |
| 標頭 `**日期：** … \| **來源：** X/10 \| **文章數：** N \| **更新時間：** …`（N＝`gathered_items.json` 的 `article_count`＝📡 表「進候選」欄合計） | `build_web.py` header_re／gen_re／src_count_re；`scripts/check_digest_layout.py` ARTICLE_COUNT_RE（對帳） | 日期／文章數／來源比全部落空（`test_digest_contract.py` 會擋）；N 照抄別的口徑 → 3a-4 擋 |
| 聚焦行 `- **[標籤]** 說明（[來源名](url)）` | `build_web.py` FOCUS_RE／FOCUS_INLINE_LINK_RE／FOCUS_INLINE_GROUP_RE、`app.js` focus 渲染 | 裸 markdown 上站、badge 全站消失 |
| 續報標記 `**[持續追蹤]** （續 MM-DD）`（全形括號、「續」後一個半形空格） | `scripts/check_focus.py` CONT_RE | 續報被當成重登擋下 |
| 條目三行式：`**[標題](url)**`＋說明＋`` `來源` · MM/DD HH:MM UTC``（討論區末加 `情緒：`） | `build_web.py` STORY_RE／SOURCE_RE、3a 自檢 | 條目解析不到，整則消失 |
| 🧭 行 `- **[標題](url)** — 說明（→ 專頁名）` | `build_web.py` TOPIC_RADAR_RE | 雷達區不進網站 |
| 📡 表 `\| 來源 \| 狀態 \| 抓到 \| 進候選 \| 刊出 \|`，列 `\| 名 \| ✅/❌ \| N \| N \| N \|`（第三欄必須是原始抓到數；口徑行 `> 抓到＝…` 在表下、是檔案最後一行） | 產出：`scripts/digest_source_table.py` TABLE_HEADER／CALIBER_LINE。消費：`build_web.py` SOURCE_TABLE_RE（只取第三欄）、3b 自檢、lint 6e、`check_digest_layout.py` SOURCE_ROW5_RE | 來源健康檢查斷炊；第三欄換義 → 6e 把「篩掉」誤判成「來源壞了」 |
| 常設區塊空白行 `> 本日無……`（緊接在空區塊標題下） | `check_digest_layout.py` check_layout（`build_web.py` 不收此行，網站無影響） | 空區塊被判成消失 |
| 聚焦區塊錨點 `### 📌 今日聚焦`（含 `###` 層級）＋聚焦條列必以 `- **[` 起頭（連字號 6g 必要） | wiki-lint 6g 分子分母 awk／grep、`build_web.py` FOCUS_RE | 覆蓋率誤報暴跌或灌大分母 |

---

## 骨架（照抄的部分）

以 `#`／`###`／表格開頭的行照抄；各區塊收什麼、怎麼挑，見 `.claude/skills/news-digest/references/selection.md`。📌 與五個常設正文區塊（⭐／🔧／💰／📰／💬）每天都出現；🧭 專頁雷達選配，無內容整區省略。

```
# Claude Code & Anthropic 每日新聞摘要

**日期：** TARGET_DATE | **來源：** X/10 | **文章數：** N | **更新時間：** YYYY-MM-DD HH:MM UTC

---

### 📌 今日聚焦

### ⭐ 重點話題

### 🔧 技術更新

### 💰 付費方案動態

### 📰 媒體報導

### 💬 技術熱度討論

### 🧭 專頁雷達（定向抓取）

### 📡 來源狀態
```

區塊順序固定如上。💰 付費方案動態排在媒體報導之前，因為它直接影響讀者的帳單與配額。

### 版式穩定（區塊固定出現、篇幅有上限）

讀者靠「每天同一個位置找同一類消息」讀日報。由 Step 1b 3a-4 的 `scripts/check_digest_layout.py` 看守。

- 常設區塊空的那天不省略：照寫區塊標題，下一行 `> 本日無……`，用讀者語言講為什麼沒有（`> 本日無官方發布。`、`> 本日無定價或配額異動。`）。
- 每區條目上限（數字住 `scripts/check_digest_layout.py` 的 CAPS）：📌 3–5、⭐ 5、🔧 6、💰 4、📰 6、💬 10（含尾端存量條目）。超過時依今日訊號強度留前 N 則，其餘不寫；沒寫的照樣會進 wiki ingest（`.claude/skills/news-digest/references/selection.md`「分層原則」）。
- 區塊依來源類型分，不依故事線分。同一條線前天在 🔧、今天在 📰 是正常的，說明句開頭交代延續（「昨日發布的 X，今日……」）。

### 📡 來源狀態

不手寫。正文寫完後跑 `python scripts/digest_source_table.py TARGET_DATE --write`，腳本從 `src/gathered_items.json` 產生並就地寫入（表頭與口徑行形狀見上方「機械契約字串」表）。三個數字欄：

- **抓到**：各來源原始抓取數，含重複與不相關。`/wiki-lint` 6e 靠它判斷來源是否壞掉，所以必須是第三欄。
- **進候選**：去重與相關性篩選後交給本步的條數；全表加總＝標頭「文章數」。
- **刊出**：其中 URL 實際出現在本日報的條數。

### 檔尾

📡 來源狀態區塊是檔案結尾，口徑說明行是最後一行；檔尾不附選材門檻，也不附聚焦參考連結清單。表格上方最多一行 `>` 說明，即 Step 1b 0-2 的 `> ⚠️ 本日 N 個來源抓取失敗，涵蓋面較平日窄`（有觸發才寫）。區塊缺席的說明寫在該區塊標題下（見「版式穩定」）。

---

## 每條排版格式（⚠️ 嚴格遵守，web reader 解析器依賴此格式）

```
**[原文標題](url)**
一到兩句繁體中文說明核心重點與為何值得關注。
`來源名稱` · MM/DD HH:MM UTC
```

- 標題行是 `**[標題](url)**`（方括號連結），不寫成 `- **標題**：內文` 的 bullet 形式。
- 來源行是 `` `來源` · 時間 `` 獨立一行。格式不對時 web reader 會解析出空區塊，讀者只看得到今日聚焦。
- 多來源條目把來源全部列出：`src/gathered_items.json` 的 `contributors` 非空時，來源欄寫成 `` `勝出來源 ＋其他來源、其他來源` ``，例如 `` `Hacker News ＋Anthropic Blog、Google News / PCMag` ``。只寫勝出來源，低流量官方來源在下游的來源記分卡上會顯示零貢獻。
- 比較熱度時看 `score_unit`（分＝HN points、留言＝評論數），單位不同不直接互比。粗略等價：HN 30 分 ≈ Reddit 50 讚 ≈ 10 則留言 ≈ dev.to 20 讚；`source_count` ≥ 2（多個獨立來源報導同一事件）高於任何單來源分數。

### 每則都要回答「所以呢」

📌 每一行、⭐／🔧／💰／📰 每則說明句，最後一個分句回答讀者四問之一：

| 問 | 寫法範例 |
|---|---|
| 影響誰 | 「設了 `ANTHROPIC_API_KEY` 的 Pro／Max 用戶會撞到」「跑多代理的人最有感」 |
| 值不值得用 | 「想省 token 的人現在就能開」「只有 Max 方案拿得到，Pro 先不用管」 |
| 該做什麼 | 「升級前先看外掛權限」「用穩定版的人暫不受影響，不必動」 |
| 為什麼是今天 | 「今天起生效」「本週五截止」「上週的修補今天才進穩定版」 |

- 讀者版日報（`daily/`）頂部兩節由 `scripts/build_reader_digest.py` 原樣搬 📌 與 ⭐，這裡沒寫，讀者版就沒有。
- 依據來自原文：原文撐不起行動建議時只寫影響誰，不自創建議；連影響誰都說不出的條目，先問它為什麼在日報裡。
- 💬 技術熱度討論可省，但具名工具仍建議寫一句適用誰。
- 把標題的動詞換句話說（「這代表 X 發布了」）不算。

---

## 語氣分寸（生成時的 System 設定）

> 你是一位專注於 Claude 與 Anthropic 生態的中文科技記者，擅長用繁體中文撰寫清晰、客觀的技術新聞摘要。
> 語氣分寸必須繼承來源，不得加碼：程度與嚴重度形容詞只能在來源原文有對應強度時使用；來源用中性或低強度字眼，摘要就對應保留該強度，寧可保守，不可放大。自我檢查法：你寫的每一個程度形容詞，都要能在 `gathered_items.json` 該則原文的標題或摘要裡找到同等強度的依據；找不到就降回中性描述。
