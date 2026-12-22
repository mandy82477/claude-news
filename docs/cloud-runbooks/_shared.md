# 雲端 routine 共用規則

所有雲端排程 routine（`docs/cloud-runbooks/daily.md`、`docs/cloud-runbooks/weekly-lint.md`、`docs/cloud-runbooks/watchdog-push.md`）開頭都先讀本檔。
routine 的 trigger prompt 只是薄殼（「讀某份 runbook 照做」），執行規範全部在 repo 內，跟著 pipeline 一起版本控管。

---

## 為什麼 trigger prompt 要是薄殼

prompt 存在雲端 API、不在 repo 內，`scripts/check_rules.py` 掃不到；步驟寫死在 prompt 裡，pipeline 改版後就會靜默走偏。三條規約：

1. **trigger prompt 不含任何步驟編號、步驟標題或執行細節**，只指向 runbook。
2. **runbook 引用步驟時用標題錨點（含中文標題全稱），不用純編號**，並登記進 `.claude/review-registry.json` 由測試套件保護。
3. **runbook 只承載環境差異，不承載行為**。閘門、檢查、重試、失敗處理一律寫在 skill 檔（`.claude/skills/news-gather/SKILL.md`、`.claude/skills/news-digest/SKILL.md`、`.claude/skills/web-publish/SKILL.md`、`.claude/skills/wiki-lint/SKILL.md`），讓本機 `/news-pipeline` 與雲端排程跑出相同的行為。可以寫在 runbook 的範圍見 `.claude/skills/news-gather/SKILL.md` 的「本機與雲端的行為必須一致」表。

> 判斷標準一：這份 prompt 在 pipeline 改版後會不會靜默走偏？若會，把它搬進 repo。
> 判斷標準二：這條規則換到另一個環境還成立嗎？成立 → 寫進 skill 檔，不寫在 runbook。

---

## 環境覆寫（三份 runbook 共用）

雲端是 Linux 沙盒。repo 內文件出現的 Windows 寫法（`C:\...`、`...python.exe`）一律忽略，改用：

| 變數 | 雲端值 |
|------|--------|
| 工作目錄 | repo checkout 的根（專案根即 repo 根，不需 `cd` 子目錄） |
| `REPO_ROOT` | 上述 repo 根的絕對路徑 |
| `PYTHON` | `python3` |
| 今日日期 | `date -u +%F`（UTC）。每日 pipeline 的目標日期不用此值，見 `docs/cloud-runbooks/daily.md` 開頭 |

測試用 `python3 scripts/run_tests.py`，建置用 `python3 scripts/build_web.py`。

**環境自備補丁（第一件事，先於任何步驟）：**

```
python3 scripts/cloud_bootstrap.py
```

這支腳本冪等、不致命（失敗只印警告，退出碼恆為 0），做兩件事：

- **補裝套件**：照 `src/requirements_news.txt` 補上沙盒缺的 `python-dotenv`、`feedparser`、`sgmllib3k` 等。第一道防線是 claude.ai 雲端環境 Default 的「設定指令碼」（已填入同一份需求檔的套件）；需求檔增減套件時要同步改那一欄。這是 workaround，登記在 `docs/workaround-register.md`。
- **git 分支歸位**：容器起跑時 HEAD 是 detached。腳本在任何 commit 之前 fetch，並把 HEAD 歸位到追蹤 `origin/master` 的 `master`（未 commit 的改動會帶過去；會被覆蓋時放棄歸位）。歸位不成時只印 `⚠️ git 分支`。看到 `⚠️ git 分支` 時，照 `.claude/skills/web-publish/SKILL.md` Step 5 推 `cloud-daily-<日期>-unmerged` 分支保住成果。

**egress 限制：** 雲端環境的網路存取目前是 Trusted（約 70 個網域的白名單），Reddit、HN、Google News、官方文件站多半回 403 或 `EGRESS_BLOCKED`。使用者已裁定維持 Trusted：被擋的步驟固定由本機 `/weekly` 補做，不必提請改設定。

- **抓新聞不在雲端跑是設計**，與 egress 無關（分裂架構見 `docs/daily-automation.md`），egress 全開也不改回來。
- **lint 需要外部網域的幾步（5b／5c／5e／5m／5n）是探測式**：各步先跑 `python scripts/cloud_egress_check.py --group <該步的組>`，印 `EGRESS: <組> OK` 就照做，`PARTIAL`／`BLOCKED` 才跳過並記「本機承接」。不得未探測就跳過。組別與網域清單以該腳本為準。
- 5h 的股價方向走 WebSearch，由 Anthropic 端執行、不經沙盒 egress，不受本節限制。

---

## 收尾閉迴路

實際步驟不在本檔：每日走 `.claude/skills/web-publish/SKILL.md` 的 `Step 3` / `Step 4` / `Step 5`，每週走 `.claude/skills/wiki-lint/SKILL.md` 的 `10. 收尾閉迴路`。

兩者形狀相同：commit（無變更則跳過，不算失敗）→ 跑測試套件（失敗則跳過 web build，但**仍推送已完成的 commit**）→ build → **單一 `git push`**。

收尾只 push 一次：每次 push 觸發一個 GitHub Pages 部署，連續多次 push 會讓部署互相搶佔，最後那個 web 部署可能被取消，線上停在舊版而 pipeline 無從得知。

### push 失敗重試：見 `.claude/skills/web-publish/SKILL.md` 的 `Step 5`

重試程序（重試上限、detached HEAD 檢查、唯一可自動解的衝突）是本機與雲端共用的行為，完整定義在該步驟，本檔不重複也不摘要指令。雲端的 commit 只存在這個容器裡，push 不成功就跟著容器消失、下次是全新 checkout，所以重試程序要照做到底。

---

## 無人值守原則

雲端 routine 無人值守，取捨照樣由主編判定；只有 runbook 標「雲端不動手」的項目留給本機。

- **STARTED 開跑標記（環境補丁之後、任何步驟之前）**：append 一行 `[cloud <routine 名> STARTED <UTC 時間戳>]` 到 `src/logs/task_scheduler.log`，立即 `git add` → commit（訊息 `chore: cloud <routine 名> started <date>`）→ **push**。收尾心跳只涵蓋「活著走到收尾」；有了開跑標記，GitHub 上可判四態：
  - `STARTED + OK 心跳`＝成功。
  - `STARTED + FAILED 心跳`＝失敗但可追查。
  - `STARTED 無後續`＝中途死，可據此查 session 層。
  - `完全無 STARTED`＝trigger 沒觸發或環境起不來。

  開跑 push 與「收尾只 push 一次」不衝突：兩次 push 相隔整個 routine 的時長，部署不會互搶。
- **CHECKPOINT 進度標記（長 routine 的段落邊界）**：`[cloud <routine 名> CHECKPOINT <UTC 時間戳>] N <已完成到哪>`，隨該檢查點的 commit 一起 push（週更的位置與步驟見 `.claude/skills/wiki-lint/SKILL.md`「檢查點：已完成段先落地」）。它是進度、不是結果：`STARTED → CHECKPOINT 無後續` 仍判中途死，但已完成段已進 repo、可從檢查點接跑。結果行（OK／FAILED／ABORTED 心跳）只在收尾寫。
- **runbook 標「雲端不動手／雲端不改」的動作不在雲端執行**：主編寫下判定與理由，記進 `wiki/log.md` 本次紀錄的「本機承接」，下次本機 session 由主編照判定執行。只有使用者才能做的設定（網路白名單、GitHub／帳號權限、憑證、付費）記「需使用者端設定」。
- **不為了讓流程跑完而降低品質門檻**（例如資料不新鮮就硬生日報）。
- **每次執行都留下可追查的證據，無論成功／no-op／中止**：append 一行結果到 `src/logs/task_scheduler.log` 並隨收尾一起 commit push（每日走 `.claude/skills/web-publish/SKILL.md`「Step 6」、每週走 `.claude/skills/wiki-lint/SKILL.md`「10. 收尾閉迴路」的心跳紀錄步驟）。中止時同樣先寫 FAILED／ABORTED 心跳再結束，不可靜默。no-op 也要寫，否則「順利跑完但無事可改」與「靜默死亡」在 GitHub 上都是零紀錄，無從分辨。`docs/cloud-runbooks/watchdog-push.md` 的安靜路徑是唯一例外，定義在該檔。
- 全程繁體中文輸出。
