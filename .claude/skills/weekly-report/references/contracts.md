# 週報機械契約字串（勿改；新增時登記 `.claude/review-registry.json`）

**改格式或改程式的人才讀本檔。寫稿照 `.claude/skills/weekly-report/references/template.md` 填即可。**

**script 會 grep 的字串只住這張表**，`.claude/skills/weekly-report/` 其餘檔案的條文引用時指回本表、不另抄一份。改任何一格必須同步右欄消費端（`check_rules.py` 依 registry 看守）。

| 契約字串 | 消費端 | 改壞的後果 |
|---|---|---|
| 頭條標題 `## 一、頭條敘事：<一句話>`（冒號後 ≤60 字；`頭條敘事` 四字不可省——`build_web.py` 以 `"頭條" in title` 認節；冒號後為標題本體） | `check_weekly_ledger.py` HEADLINE_DECK_RE／HEADLINE_DECK_MAX（硬擋，W36 起）、`build_web.py` 節切分、`app.js` `weeklyHeadlineDeck()` 渲染副標 | 缺冒號後半 → 硬擋；`頭條敘事` 被拿掉 → 整節不進 JSON |
| ~~`> **本週一句話**：`~~（**2026-09-06 退場**，併入上一列） | `build_web.py` WEEKLY_LEDE_RE 仍在（W30–W34 已凍結期數要渲染） | 新期不再寫；程式不刪，刪了舊期副標會消失 |
| 節標題 `## 一、…`／`## 四、本週數字`（編號＋字面） | `check_weekly_ledger.py` HEADLINE_DECK_RE、NUMBERS_HEADING_RE | 頭條標題與數字檢查**靜默跳過**（不報錯） |
| 討論段子標題 `### 本週官方出了什麼`（W41 起；W40 以前為 `### 本週版本`，兩者都收）／`### 討論綜述`／`### 深挖：`（契約只到冒號，冒號後自由；底下每篇 `#### 專欄名｜標題`） | `build_web.py` 討論子段切分（h3）、`check_weekly_ledger.py` check_deepdive、`check_shape()`（條數上限：官方 6／綜述 4／要動的事 4，回收結果欄 80 字；W41 起硬擋） | official／roundup／deepDive 變 None，內容被併進整段 body |
| 行動清單小標 `### 本週要動的事`（第二節第一個 h3，網站上緊接頭條渲染；選用）；無事時內文 `本週沒有需要動的事` | `build_web.py` 討論子段切分 → `discussion.actions`、`app.js` `.weekly-actions` | 清單不上站 |
| 新開表頭 `\| 類型 \| 預告 \| 判準 \|` | `build_web.py` WEEKLY_FORECAST_HEADER_RE、`check_weekly_ledger.py` FORECAST_HEADER_RE | 新開表整張不進 JSON，條數與查證線索檢查全部落空 |
| 新開小標 `### 下週值得關注：新開 N 條` | `check_weekly_ledger.py` 導言檢查（`build_web` 不認此小標） | 導言缺漏檢查失效（⚠️ 級） |
| 回收小標 `### 上週的線怎麼了（YYYY-Wnn）`（須逐字等於實際上一期檔名）＋表頭 `\| 上週預告 \| 判準 \| 本週結果 \|` | `build_web.py` WEEKLY_RECAP_HEADING_RE／WEEKLY_RECAP_HEADER_RE、`check_weekly_ledger.py` RECAP_HEADING_RE／RECAP_HEADER_RE、`scan_open_forecasts.py` RECAP_HEADER_RE（表頭） | 回收表消失／帳目對不上硬擋 |
| 補寫期小標 `### 本期補寫，不開預告`（取代新開與回收兩個小標；用法見 `.claude/skills/weekly-report/references/forecast.md`「補寫期」） | `check_weekly_ledger.py` BACKFILL_HEADING_RE | 補寫期被當成下一期的上一期，已凍結的那期被誤判跳期 |
| 回收結果欄狀態符號 ✅❌（結案）／⏳🟡⏰（續盯，含「續盯」二字；⏰＝到期日未到、倒數中，豁免連兩期強制結案） | `check_weekly_ledger.py` CLOSED_MARKS／OPEN_MARKS | 結案與殭屍規則判錯，未結案條目靜默漏收 |
| 判準欄尾 `<!-- 查證：關鍵字1、關鍵字2 -->`（HTML 註解，Obsidian／GitHub 讀者看不到；W41 起新立判準一律用此形）。舊形 `｜查證：關鍵字` 兩支消費端仍收——回收表逐字沿用 W40 以前的判準時必然出現，不得改寫成新形 | `scan_open_forecasts.py` PROBE_RE、`check_weekly_ledger.py` PROBE_TAIL_RE（查證線索硬擋＋探針活性）| 預告失去日報偵測，且每條新開判準被判缺線索而報錯 |
| 新開條數 3–6 | `check_weekly_ledger.py` MIN_FORECASTS／MAX_FORECASTS | 規格與程式各說一套，硬擋門檻不等於規格 |
| 檔尾 `---` 分隔線＋下一行 `**素材涵蓋窗**` 起頭、位於全檔最末 | `build_web.py` WEEKLY_FOOTER_RE | 檔尾不上站並污染「本週數字」 |
| 檔尾數字 `- **值**——說明`（全形破折號條列） | `build_web.py` WEEKLY_STAT_RE、`check_weekly_ledger.py` STAT_BULLET_RE | 數字節網站空殼 |
