---
name: wiki-lint-rules-health
description: /wiki-lint C 段：規則檔健檢（6a–6l）——規則矛盾、引用驗證、遵守率、規則年齡、來源健康、品質指標、密度、突變測試、對抗輪、連結缺口、讀者語言，收尾記漏抓帳與規則版本戳。
disable-model-invocation: true
---

# Wiki Lint — C 段：`6. 規則檔健檢`（6a–6l）

由 `.claude/skills/wiki-lint/SKILL.md` 帶起。這一段檢查的是規則本身，不是 wiki 內容。

開工前讀取 `wiki/CLAUDE.md`、`.claude/skills/wiki-ingest/references/classification.md`、`.claude/reporter-rules/page-templates.md`、`.claude/reporter-rules/daily-contracts.md`、`.claude/reporter-rules/shared.md`、`.claude/reporter-rules/shared-when.md`，以及 `/wiki-lint` 自己的五個 skill 檔與五個 references（`.claude/skills/wiki-lint/SKILL.md`、`.claude/skills/wiki-lint-reporters/SKILL.md`、`.claude/skills/wiki-lint-sweeps/SKILL.md`、`.claude/skills/wiki-lint-reader-acceptance/SKILL.md`、本檔；`.claude/skills/wiki-lint/references/log-format.md`、`.claude/skills/wiki-lint-reporters/references/dispatch.md`、`.claude/skills/wiki-lint-sweeps/references/sweeps.md`、`.claude/skills/wiki-lint-rules-health/references/adversarial.md`、`.claude/skills/wiki-lint-reader-acceptance/references/inquiry.md`）。lint 自己的檔也在掃描範圍內，判準多住 references，不能只掃 SKILL.md。

各項回報行原樣填進步驟 8 的 lint 紀錄（模板見 `.claude/skills/wiki-lint/references/log-format.md`）。

**處置通則**：要改 `.claude/` 規則檔的項目（6a、6c、6h、6j）由主編判定，本機當輪改，理由記 lint 紀錄；雲端不改規則檔，判定與修訂文字記「本機承接」。下面各節不再重複這句。

---

## 6a. 規則矛盾偵測

逐段掃描，找出同一行為在不同章節有相反指示、同一情境觸發條件衝突、新舊規則語意重疊或互相否定。

輸出：
```
⚠️ 矛盾：[規則 A 位置] vs [規則 B 位置]
  A 說：「…」
  B 說：「…」
  建議：保留 [A/B]，理由：…
```

主編判定保留哪條、改掉另一條。修完依 `.claude/reporter-rules/shared-when.md`「事實更正必回掃」，拿該事實的關鍵字 grep 全庫，把仍在講舊說法的引用方一併改掉。

## 6b. 規則引用驗證

由 `scripts/check_rules.py` 檢查 3（錨點）看守，錨點清單住 `.claude/review-registry.json` 的 `anchors`。本步只做失敗判讀：紅燈代表該錨點消失或改名，主編判定是規則過時（改規則與 registry 錨點）還是頁面被誤改（把錨點改回），當輪修（雲端改規則檔的記「本機承接」）。新增錨點登記進 registry，不改引擎。

輸出：`📎 引用驗證：✅ check_rules 檢查 3 全部有效／⚠️ [錨點名] 失效 → 規則可能過時`

## 6c. 規則遵守率抽樣

讀取 `wiki/log.md` 最近 3 筆 Ingest 條目，對照：

| 規則 | 合格標準 |
|------|---------|
| 每次 ingest 執行呈現品質審查 | log 含 ✅/⚠️/📋 標記，3/3。標記散在各記者的表格列裡也算，不要求另寫一行總結 |
| 每次 ingest 更新 feature-radar.md | radar 有更新的日子 log 必提及；當日無新功能而未更新者，log 寫明「本日無新功能」。兩者皆算合格，3/3 |
| 決策表首選變動時同步證據欄 | 有首選更換的 lint 須在 log 提及該症狀列 |
| log.md 格式正確（來源日報、更新頁面、摘要欄位） | 3/3 |

輸出：
```
🔍 遵守率抽樣（近 3 次 ingest）：
  ✅ 呈現品質審查 — 3/3
  ⚠️ 近期工具更新 — 1/3
```

遵守率 < 2/3 的規則：說明原因，主編判定改寫條文、加機械檢查或維持。

## 6d. 規則年齡審查

```
python scripts/lint_health.py age --days 60
```

年齡取自 git blame 各規則檔 `##`／`###` 節標題的最後修改日。

- 逾 60 天的節：確認描述的行為是否仍與現狀吻合。吻合不動；不吻合直接修訂成現狀。
- 「少了這節，執行者會不會做錯」每輪只對最舊的 10 節問，不會做錯就直接刪。
- 腳本最後一行抄進 log；60 天內的記「在閾值內」。

## 6e. 來源健康檢查

lint 中不改管線程式：下列 ⚠️ 寫進 lint 紀錄並登 `docs/workaround-register.md`（owner 主編、複查日），由下次本機開發 session 依 `.claude/rules/dev-done.md` 修。

**每日抓取數**：讀近 7 天 `web_reader/data/digest/*.json` 的 `sourceStatus` 陣列（每來源 `{ok, count}`），輸出各來源 7 天貢獻統計表。

- 任一來源 `ok=false` → ⚠️。先查該來源官方有沒有改政策或停用端點，再當成限流處理。
- 社群／媒體來源（HN、Google News、GitHub、GitHub Issues、dev.to、Blogroll）連續 3 天 count=0 → ⚠️。
- 清冊／官方型來源（Official Skills、Official Docs、Claude API Release Notes、Anthropic Blog、Anthropic Status、Topic Watch、Build Flags）`ok=true` 且 count=0 屬正常，不發連續 0 告警；它們的異常是 `ok=false`，或 `data/source_funnel.jsonl` 當日缺列（`daily-gather` 失敗）。

**發現窗產消對帳**：讀 `data/discovery_queue_history.csv`（schema `date,window,queued,emitted,note`），逐 window 判讀。

- note 為 `retired`／`rejected` 是刻意撤下，不判為窗死；一個 window 從 CSV 上整個消失才是異常。
- 某 window 積壓（queued−emitted）連兩週上升、或排空預估 > 30 天 → ⚠️，主編三擇一並附理由：提高該窗配額／一次清倉／不動（排空預估 < 30 天且漲幅在單週一列以內）。
- 某 window 連 3 天完全缺列 → ⚠️「該窗未執行或靜默死亡，查 daily gather」。queued=0 的列是「今天沒有候選」，不是缺列。
- 檔案缺失或最新日期距今 > 3 天 → ⚠️「對帳未寫入，查 daily gather 是否失敗」。掃描失敗不當成 0。
- `data/repo_star_history.csv` 的行數與最新日期連兩週不增長 → ⚠️「星史檔未被保存（雲端 commit 清單？）」。

**來源記分卡**：跑 `python scripts/source_scorecard.py`，輸出表格附入本節回報（指標定義見 `docs/source-scoring-optimization.md`）。

- 標 ⚠️ 樣本不足的來源只讀趨勢，不據以建議汰換。
- 樣本充足（✅）且 Wilson 下界與 Presence 雙低 → 列入「觀察名單」，主編判定留／降 probation／汰換並寫理由。改來源設定檔的本機當輪改並跑測試，雲端記「本機承接」；要改管線程式的同本節第一句。
- 出現「⚠️ 未註冊 slug」→ 檢查 `data/source_registry.json` 與記者回報的 slug 用字，判定錯在哪側並當輪修（雲端記「本機承接」）。
- Google News 低信譽桶（pc1 < 0.4）> 0 筆 → 主編逐筆覆核（留或剔除＋一句理由），結果寫進回報。

## 6f. 跨檔案語意矛盾掃描

讀取 `.claude/review-registry.json` 的 `sync_pairs` 列出的所有配對，逐組做語意比對：兩側對同一行為的指示是否實質衝突。`check_rules.py` 檢查 4 只驗兩側 pattern 各自命中，不讀語意，本步補這一半。

輸出：
```
⚠️ 語意矛盾：[配對名稱]
  A 位置：[檔案:行號] 說：「…」
  B 位置：[檔案:行號] 說：「…」
  建議：保留 [A/B]，理由：…
```
無矛盾寫「✅ 全部配對語意一致」。

哪側對看機械證據（hook 原始碼、腳本行為、本輪實跑紀錄），直接把另一側改成一致並在沿革檔記一行；兩側都拿不出機械證據時由主編判定，理由寫進沿革檔那一行。

## 6g. 品質指標

**指標一：ref 覆蓋率（每週）**

- 日報有三種歸因格式，必須同時計：`（ref: url）` 行內式、`[N]` 註腳＋檔尾清單、`（[來源名](url)）` 行內連結（現行，定義見 `.claude/skills/news-digest/references/selection.md`「📌 今日聚焦」）。改日報格式時要回頭同步本節。
- 必須先限縮到「今日聚焦」區塊再數，否則舊日報檔尾的同形狀條列會灌大分母。

```
# 分母：今日聚焦條列數
awk '/^### 📌 今日聚焦/{f=1;next} /^### /{f=0} f' news/YYYY-MM-DD.md | grep -cE '^- \*\*\['
# 分子：帶歸因的條列數（兩種格式擇一即算）
awk '/^### 📌 今日聚焦/{f=1;next} /^### /{f=0} f' news/YYYY-MM-DD.md | grep -E '^- \*\*\[' | grep -cE '（ref:|\[[0-9]+\]|\]\(http'
```

對近 7 天每一天分別執行，覆蓋率 = 7 天分子總和 / 7 天分母總和。< 80% → ⚠️ 並列出哪幾天缺歸因；≥ 80% → ✅。某天分母為 0 時該天不計，回報註明是哪一天。

**指標二：採用驗證率（每月第一次 lint）**

月度判斷見 `.claude/skills/wiki-lint/SKILL.md`「月度判斷法」；非首次輸出「非本月首次 lint，跳過採用驗證率」。統計 `wiki/feature-radar.md` 全覽表與 `wiki/topics/community-tech-tools.md` 工具目錄中，14 天前標 ⏳ 的條目有多少比例在 14 天內升為 ⚡ 或 ✅。只回報趨勢，不觸發修改。

**指標三：外部死鏈（每週，雲端本機皆可）**

不自己連網，讀 `data/link_health.json`（由 `.github/workflows/weekly-linkcheck.yml` 產出並 commit 回 repo，讀法見 `data/README.md`）：

```
python -c "import json;d=json.load(open('data/link_health.json',encoding='utf-8'));print(d['checked_at'],len(d['dead']),'死鏈 /',len(d['anti_bot']),'疑似反爬')"
```

- `checked_at` 距今 > 8 天視為報告過期，本輪不據以標註，回報「⚠️ link_health.json 過期（checked_at=…），請查 weekly-linkcheck workflow 是否連續失敗」。
- 只有 `dead[]` 驅動頁面標註：照 `dead[].pages` 派對應類別記者標「（原文已失效）」，保留原 URL 不刪。
- `anti_bot[]` 與 `unverified[]` 不派工、不標註，只在指標區列數字。

輸出：
```
📊 品質指標（近 7 天 / 14 天窗口）：
  ref 覆蓋率：XX%（閾值 80%）→ ✅ / ⚠️（缺 ref 日期：…）
  採用驗證率：⏳→⚡/✅ 共 N 條中 M 條達成（XX%，僅供判讀）／非本月首次 lint，跳過
  外部死鏈：共 N 條疑似死鏈，已標註 M 條（每週執行；報告過期時寫「⚠️ link_health.json 過期，本輪不據以標註」）
```

**趨勢表 append**：在 `wiki/metrics.md` 表格 append 一列（不改舊列；月度指標非首次 lint 時該欄填「跳過」），再讀最近 3 列輸出一句趨勢判讀（持平／惡化中／已回升）。惡化中即使未破警戒線也標 ⚠️。

## 6h. 規則密度審查

```
python scripts/lint_health.py density
```

- 門檻住腳本常數（檔 >300 行、或教訓行 >5%）；腳本只量 agent 實際讀的檔，沿革檔不入量測。
- 超門檻者為蒸餾候選，以 `| 檔 | 段落 | 現況行數 | 擬處置 | 省多少行 |` 提案。處置三選一：下沉到該檔的沿革檔（`docs/rules-changelog/`）或 `wiki/log.md`／併入判準一句／已被機械檢查接住者改為一句＋指向檢查器。
- 每次 lint 至多處理 2 檔，主編判定蒸餾哪些段後當輪執行；無候選回報「無密度候選」。

## 6i. 檢查器的檢查：突變測試

```
python scripts/lint_health.py mutate          # registry 每組配對：抹掉命中後斷言仍綠＝假看守
python scripts/lint_health.py hits report     # 各步驟連續零命中輪數（≥8 輪 ⚠️）
```

- `mutate` 每輪跑：回報的假看守當場改 pattern。
- `hits report` 標 ⚠️ 的步驟：故意弄壞一個該步該抓的東西，重跑該步看會不會紅。不會紅 → 檢查失效，修；會紅 → 排入 6h 評估降頻或合併。
- 每月首次 lint 另抽 3 個非 registry 檢查（`check_*.py`）做人工突變，用 `random.seed('YYYY-Wnn')` 擲骰選。

## 6j. 對抗輪（月度）

每月首次 lint（判斷法見 `.claude/skills/wiki-lint/SKILL.md`「月度判斷法」）依 `.claude/skills/wiki-lint-rules-health/references/adversarial.md` 派三個對抗 agent，處置照該檔「收報後」（雲端的規則檔缺陷須附修訂文字原文）。非月度首次寫「非本月首次 lint，跳過」。

## 6k. 連結缺口偵測（每輪）

```
python scripts/wiki_graph.py gaps --top 10 --with-news
```

一支指令印兩張表，處置相同；門檻住腳本。

| 表 | 說的是 | 證據 |
|---|---|---|
| 缺口偵測（第一張） | 兩頁被同一批頁引用卻互不相連 | 結構推論 |
| 同一則新聞落地兩頁（第二張） | 同一則新聞被寫進兩頁，兩頁之間卻無任何邊 | `data/source_attribution.jsonl` 的記者歸因，優先處理 |

- 每對三選一，派給該對頁面所屬類別的記者（跨類別時派頁 A 的記者並登轉知帳）：**補 wikilink**（加在語意相關的句子，不塞進相關實體欄）／**併頁或蒸餾候選**（進 3f 或月度蒸餾提案）／**登記 `data/graph_gap_ignore.json`**（已審、無需連結，附一句理由；兩張表共用）。不留未處置的對，否則每週重現。
- 回報：`連結缺口（6k）：相似候選 N 對（補連結 a／併頁候選 b／登記無需連結 c）；同新聞候選 M 對（補連結 d／併頁候選 e／登記 f）`。連續 2 輪全是 c → 閾值太鬆，調腳本 `min_score`。

## 6l. 讀者語言存量清理（每輪）

`scripts/check_reader_language.py` 的機械閘只擋新增的內部用語，存量靠本步每週清。禁詞清單住該腳本頂部常數，增刪改那裡。

```
python scripts/check_reader_language.py          # WARN 摘要（存量頁數／筆數／前 5 頁）
python scripts/check_reader_language.py --list   # 禁詞清單＋讀者語言替代詞（給修的人抄）
python scripts/check_reader_language.py --page <slug>   # 單頁清單
```

- 從命中最多的頁取 2 頁，派 `subagent_type: "general-purpose"` + 明寫 `model` 逐條處理，每條三選一：改寫成讀者語言（用 `--list` 的替代詞）／移進 `%% … %%` 維運備忘（見 `.claude/reporter-rules/shared.md`「維運備忘的家」）／登記 `data/reader-language-allow.json`（附理由；page 與 term 不得同時填 `*`）。
- 清完該頁後從 `data/reader-language-baseline.json` 的 `pages` 移除該頁整筆；不得把新命中加回基線。
- 回報：`讀者語言（6l）：基線剩 N 頁，本輪清 M 頁，新增命中 K`。K > 0 時寫出是哪頁哪句。

## 漏抓帳與規則版本戳（每輪）

- **漏抓帳**：本輪由使用者質疑、對抗輪或記者回報揭露、而 lint 既有步驟本該抓到卻沒抓到的缺陷，一律 `python scripts/lint_health.py misses add --date … --issue … --should-catch <步驟> --why <考卷外|考卷內抽樣不足|檢查失效|無對應檢查> --fix …`；每季看 `misses stats` 決定投資哪一步。
- **規則版本戳**：步驟 8 記 `規則版本：` ＝ `git log -1 --format=%h -- .claude/`，跨週的命中率才能比較。

---

## 邊界

- 由主編（本機主 session 或雲端頂層 session）執行；6l 的改寫可派 agent，其餘親做。
- 規則改動的分工見檔首「處置通則」；6d、6f 依各節條文當場處置。
- 改任何 `.claude/` 下的規則檔依 `.claude/rules/claude-md-edit.md` 流程，完成後 `python scripts/check_rules.py` 必須零 ❌。
- `news/` 唯讀、`log.md` 只能 append、繁體中文為主：見 `wiki/CLAUDE.md`「🚫 絕對限制」。
- 驗證閘：十三行回報（6a–6l ＋漏抓帳／規則版本戳）全部有值，且本段若動過規則檔則 `check_rules.py` 綠，才算完。

> **沿革檔：** `docs/rules-changelog/wiki-lint.md`——條文中「沿革檔 YYYY-MM-DD」皆指該檔對應段（歷史敘事不進 agent 讀取範圍）
