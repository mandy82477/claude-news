#!/usr/bin/env python3
"""daily_health_check.py — 每日產出是否齊全的單一判準來源。

分裂架構有兩段（① GitHub Actions 抓料、② 雲端 routine 產日報/wiki/網站），
任一段失敗時系統本身不會喊。本腳本定義「今天到底算不算成功」，由兩個地方共用：

  - `.github/workflows/daily-watchdog.yml`（01:00 UTC，查前一個 UTC 日）：失敗即 job 失敗 → GitHub 寄信
  - 雲端 routine `daily-watchdog-push`（01:30 UTC = 09:30 台北，查前一個 UTC 日）：失敗才推播到手機

**判準只能有一份。** 這兩處原本各寫一套的話，遲早會出現「信說壞了、推播說好」的
狀況，那時你會兩邊都不信。所以邏輯放這裡，兩邊都只負責呼叫與呈現。

檢查四項：
  ① 抓料：`src/gathered_archive/YYYY-MM-DD.json` 存在且 items 非空
     —— 讀按日分檔的 archive，不讀單槽的 `gathered_items.json`：本檢查查的是
     前一個 UTC 日，而單槽檔會被下一班抓料覆寫（理由詳見 check() 內註解）
  ② 日報：`news/YYYY-MM-DD.md` 存在
  ③ 網站：`web_reader/data/digest/YYYY-MM-DD.json` 存在
     —— 單獨檢查是因為「日報有、網站沒有」是真實會發生的半成品狀態
     （2026-07-31 就是這樣：日報與 wiki 都好，只有 web build 被跳過）
  ③b 讀者版：`daily/YYYY-MM-DD.md` 存在（日報改版乙起，2026-09-12 生效）
     —— Step 2b 漏跑時網站只會靜默退回舊格式，沒人會知道；這一項讓
     「沒跑」和「跑了」在看門狗上長得不一樣。改版日之前的日期不檢查。
  ④ 近 7 天缺口：Step 0 只看昨天，連漏數天時要能一次看到全貌

  ⑥ 中途斷掉的班次：`src/logs/task_scheduler.log` 裡當日有 `[cloud <routine> STARTED …]`
     卻沒有任何後續結果行（OK／ABORTED／FAILED…）。`_shared.md` 早在 2026-07-27
     就把「STARTED 無後續＝中途死」定為四態之一，但一直沒有程式去讀它——
     2026-09-27 17:00 班撞帳號 5 小時用量上限（HTTP 429）後連 ABORTED 都寫不出來，
     靠 22:00 班補上才沒缺件，事後翻 log 才發現。日報齊全時也要喊：同樣的死法
     落在當日最後一班就是整天缺件，而且每次都代表用量或環境出了狀況。
     仍在跑的班次（開跑未滿 ORPHAN_GRACE）不算。

外加一項（`parked_branches()`，只在 CLI 路徑跑、不進 check()）：
  ⑤ 未併分支：雲端 routine push 撞衝突時會把「已做完的成果」停在
     `cloud-daily-YYYY-MM-DD-unmerged` 分支而非併回 master（2026-08-11 實際
     發生：routine 撞上手動大量推送、rebase 失敗，日報＋wiki ingest 全做完
     卻停在分支兩天）。這種狀態下 watchdog 原本只會說「日報缺件、跑
     /news-pipeline 補」——但那是重抓重生，會浪費掉已完成的成果。偵測到未併
     分支就改口「成果已停在分支、用 git 救回勿重跑」，救法完全不同。
     git 查詢失敗一律當「無未併分支」，絕不讓看門狗自己崩掉。

用法：
    python scripts/daily_health_check.py                  # 人看的摘要
    python scripts/daily_health_check.py --format md      # GitHub job summary 用
    python scripts/daily_health_check.py --format push    # 一行推播訊息（<200 字元）
    python scripts/daily_health_check.py --date 2026-07-31

exit code：0 = 齊全，1 = 有缺件、未併分支或中途斷掉的班次（近 7 天缺口只提示，不影響 exit code——
補歷史洞是另一件事，不該讓今天的告警一直紅著）。
"""
from __future__ import annotations

import argparse
import io
import json
import re
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
READER_DIGEST_SINCE = date(2026, 9, 12)  # 日報改版乙生效日：此日起 daily/<date>.md 為必要產出


# 雲端 routine 在 task_scheduler.log 的開跑／結果行：[cloud <routine> <STATE> <UTC 時間戳>…]
# 時間戳兩種寫法都出現過：2026-09-25T12:09:02Z 與 2026-09-25 12:09:02 UTC；
# 結果行也出現過只有日期、沒有時間（2026-10-24 12 UTC 班 `ABORTED 2026-10-24]`），
# 時間因此可省略——認不出結果行，前一筆 STARTED 就會被誤報成中途斷掉。
CLOUD_LOG_RE = re.compile(
    r"^\[cloud (?P<name>[\w-]+) (?P<state>[A-Z]+) (?P<ts>\d{4}-\d{2}-\d{2})(?:[T ](?P<hms>\d{2}:\d{2}(?::\d{2})?))?")
# 開跑後多久仍無結果行才算「斷掉」。日更最長實測約 70 分鐘（09-27 22:10→23:17），
# 週更約 45 分鐘；給足 4 小時，避免 01:00 看門狗把還在跑的 22:00 班誤判成死。
ORPHAN_GRACE = timedelta(hours=4)
# 刻意只寫 STARTED 不寫結果的 routine：watchdog-push 的 runbook 規定「產出齊全時不寫 log」
# （每天一筆平安紀錄會洗掉 log 可讀性），STARTED 無後續是它的正常靜默路徑，不是死掉。
# 2026-12-19 前後 trigger 從 `watchdog-push` 改名為 `daily-watchdog-push`（見
# docs/cloud-runbooks/README.md 登記的 trigger 名）；本集合未同步改名，導致
# 2026-12-19 起每個安靜（健康）的日子都被誤判成「中途斷掉」而誤推播——兩名都留著。
ORPHAN_EXEMPT = {"watchdog-push", "daily-watchdog-push"}
# 長 routine 的段落邊界進度標記（週更 lint 的檢查點）：已完成段已進 repo，但 routine 還沒結束。
# 它不是結果——STARTED → CHECKPOINT 無後續照樣算斷掉，只是推播多說一句停在哪。
PROGRESS_STATES = {"CHECKPOINT"}

# 雲端 routine 停泊未併成果的分支。runbook 慣例是 `-unmerged` 結尾，但無人值守的班次會自己
# 取名：2026-09-29 17:00 班推不上 master，把 commit 停在 `cloud-daily-2026-09-29-fix`，
# 只認 `-unmerged` 的舊規則看不到它。故認 `cloud-daily-<日期>` 加任意後綴。
PARKED_BRANCH_RE = re.compile(r"cloud-daily-\d{4}-\d{2}-\d{2}(?:-[\w-]+)?")


def _use_utf8_stdout() -> None:
    """Windows 主控台預設 cp950，印不出 ✅／⚠️ 會 UnicodeEncodeError。

    **只在 `__main__` 路徑呼叫，不可放模組層級**——模組層級換掉 `sys.stdout` 會在
    本檔被 import 時連帶關掉呼叫端的輸出流（`run_tests.py` 用 unittest discover
    匯入本檔的測試後噴 `ValueError: I/O operation on closed file`，2026-08-01 實際
    踩到；同樣的坑 `cloud_bootstrap.py` 也記過一次）。
    """
    if hasattr(sys.stdout, "buffer"):
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")


def orphan_starts(target: date, repo: Path = REPO_ROOT, now: datetime | None = None) -> list[dict]:
    """當日開跑卻沒有任何後續結果的雲端班次（⑥）。

    有結果＝以下任一成立：
      (a) STARTED 行之後、下一個 `[cloud` 行之前夾著任何非空行——結果行格式歷來不一，
          有時漏了 `[cloud …]` 前綴（09-24 12:08 寫成 `ABORTED: …`），有時整段用本機格式
          （09-24 17:08 寫成 `[Thu 2026/09/24 …] Pipeline complete`）；只認嚴格格式會把
          正常跑完的班次誤報成死掉，而誤報會讓人開始忽略通知。
      (b) 同一 routine 的下一個事件是非 STARTED 狀態（結果行可能落在隔天 UTC，照檔案順序配對）。
    兩者皆否、且開跑已超過 ORPHAN_GRACE → 斷掉。讀檔失敗一律回 []：附加檢查不得讓看門狗崩掉。
    同 routine 的 CHECKPOINT 行對 (a)(b) 都是透明的（進度不是結果），只記下最後一個檢查點的編號。
    """
    now = now or datetime.now(timezone.utc)
    log = repo / "src" / "logs" / "task_scheduler.log"
    try:
        lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return []
    d = target.isoformat()
    parsed = []  # (line_index, name, state, ts)
    for idx, line in enumerate(lines):
        m = CLOUD_LOG_RE.match(line)
        if not m:
            continue
        raw = m.group("hms") or "00:00:00"
        hms = raw if raw.count(":") == 2 else raw + ":00"
        try:
            ts = datetime.fromisoformat(f"{m.group('ts')}T{hms}").replace(tzinfo=timezone.utc)
        except ValueError:
            continue
        parsed.append((idx, m.group("name"), m.group("state"), ts))
    by_line = {idx: (name, state) for (idx, name, state, _) in parsed}
    out = []
    for k, (idx, name, state, ts) in enumerate(parsed):
        if state != "STARTED" or name in ORPHAN_EXEMPT or ts.date().isoformat() != d:
            continue
        # (a) 緊接著的非 [cloud 行區塊；自己的 CHECKPOINT 行跳過不算結果，也不截斷區塊
        ended = False
        for j in range(idx + 1, len(lines)):
            if by_line.get(j) and by_line[j][0] == name and by_line[j][1] in PROGRESS_STATES:
                continue
            if lines[j].startswith("[cloud "):
                break
            if lines[j].strip():
                ended = True
                break
        # (b) 同 routine 的下一個非進度事件
        later = [(i2, st) for (i2, n2, st, _) in parsed[k + 1:] if n2 == name]
        if not ended:
            nxt = next((st for (_, st) in later if st not in PROGRESS_STATES), None)
            ended = nxt is not None and nxt != "STARTED"
        if not ended and now - ts >= ORPHAN_GRACE:
            o = {"routine": name, "started": ts.strftime("%H:%M")}
            # 本班的檢查點：下一個同 routine STARTED 之前的最後一個 CHECKPOINT
            cps = []
            for (i2, st) in later:
                if st == "STARTED":
                    break
                if st in PROGRESS_STATES:
                    cps.append(i2)
            if cps:
                rest = lines[cps[-1]].split("]", 1)[-1].split()
                o["checkpoint"] = rest[0] if rest else "?"
            out.append(o)
    return out


def _orphan_phrase(o: dict) -> str:
    """一班斷掉的說法：routine＋開跑時間，有檢查點時說停在哪（決定要從哪接跑，不是整輪重跑）。"""
    cp = f"，停在檢查點 {o['checkpoint']} 之後" if o.get("checkpoint") else ""
    return f"{o['routine']} {o['started']} UTC 班{cp}"


def check(target: date, repo: Path = REPO_ROOT, now: datetime | None = None) -> dict:
    d = target.isoformat()
    # 讀按日分檔的 archive，不讀單槽的 gathered_items.json。
    # 單槽檔會被下一班抓料覆寫：本檢查查的是**前一個 UTC 日**（01:00 執行），
    # 而看門狗自己若被 GitHub 排程延遲 ≥ 2.4 小時就會跑在 03:23 的抓料之後，
    # 此時單槽檔已前進到 D+1，健康的 D 會被判成抓料缺件——而看門狗延遲正是
    # 本系統踩過的事故本身。archive 按日分檔、已進 git，不受覆寫影響。
    archive = repo / "src" / "gathered_archive" / f"{d}.json"

    gather_n = 0
    if archive.exists():
        try:
            # encoding 明寫 utf-8：資料含中文，非 UTF-8 預設環境會讀失敗而誤報缺件
            gather_n = len(json.loads(archive.read_text(encoding="utf-8")).get("items") or [])
        except (json.JSONDecodeError, OSError):
            pass

    digest_ok = (repo / "news" / f"{d}.md").exists()
    web_ok = (repo / "web_reader" / "data" / "digest" / f"{d}.json").exists()
    # 讀者版（日報改版乙）：改版日起，有原料日報就該有讀者版；之前的日期不適用
    reader_applies = target >= READER_DIGEST_SINCE
    reader_ok = (repo / "daily" / f"{d}.md").exists()

    problems = []
    if gather_n == 0:
        problems.append(("抓料", f"src/gathered_archive/{d}.json 不存在或為空（daily-gather 失敗或被 GitHub 丟棄）"))
    if not digest_ok:
        problems.append(("日報", f"news/{d}.md 不存在（雲端 routine 未執行、中止、或 push 失敗）"))
    elif not web_ok:
        # 只有在日報存在時才算「網站沒跟上」；日報本身就沒有的話，上面那條已經涵蓋
        problems.append(("網站", f"web_reader/data/digest/{d}.json 不存在——日報有但網站沒重建（多半是 web build gate 擋下）"))
    if digest_ok and reader_applies and not reader_ok:
        problems.append(("讀者版", f"daily/{d}.md 不存在——原料日報有但讀者版沒產出（Step 2b 漏跑，網站靜默退回舊格式）"))

    holes = []
    for i in range(1, 8):
        past = (target - timedelta(days=i)).isoformat()
        if not (repo / "news" / f"{past}.md").exists():
            replayable = (repo / "src" / "gathered_archive" / f"{past}.json").exists()
            holes.append({"date": past, "replayable": replayable})

    return {
        "date": d,
        "healthy": not problems,
        "gather_n": gather_n,
        "digest_ok": digest_ok,
        "web_ok": web_ok,
        "reader_applies": reader_applies,
        "reader_ok": reader_ok,
        "problems": problems,
        "holes": holes,
        "orphans": orphan_starts(target, repo, now),
    }


def parked_branches(repo: Path = REPO_ROOT) -> list[str]:
    """查遠端有無雲端 routine 停泊的未併成果分支。

    **fail-safe：任何錯誤（git 不存在、無網路、逾時、非零退出）一律回 []。**
    看門狗自己因為一個附加檢查而崩掉，比漏報未併分支更糟——所以這裡只增益、
    不冒險。不放進 check()（那支要保持純檔案讀取、被 run_tests 匯入時不得有
    網路副作用），只在 main() 的 CLI 路徑呼叫。
    """
    try:
        out = subprocess.run(
            ["git", "-C", str(repo), "ls-remote", "--heads", "origin"],
            capture_output=True, text=True, timeout=15, encoding="utf-8",
        )
        if out.returncode != 0:
            return []
        return sorted({m.group(0) for m in PARKED_BRANCH_RE.finditer(out.stdout)})
    except Exception:
        return []


def render_md(r: dict) -> str:
    lines = [f"## 每日產出檢查 {r['date']} (UTC)"]
    if r["gather_n"] > 0:
        lines.append(f"- ✅ ① 抓料：{r['gather_n']} 則")
    else:
        lines.append(f"- ❌ ① 抓料缺件：src/gathered_archive/{r['date']}.json 不存在或為空（daily-gather 失敗或被 GitHub 丟棄）")
    lines.append(f"- ✅ ② 日報已上站：news/{r['date']}.md" if r["digest_ok"]
                 else f"- ❌ ② 日報缺件：news/{r['date']}.md 不存在（雲端 routine 未執行、中止、或 push 失敗）")
    if r["web_ok"]:
        lines.append("- ✅ ② web reader 已重建")
    elif r["digest_ok"]:
        lines.append(f"- ❌ ② 日報有但網站沒重建：web_reader/data/digest/{r['date']}.json 不存在（多半是 web build gate 擋下）")
    if r.get("reader_applies") and r["digest_ok"]:
        lines.append(f"- ✅ ③b 讀者版已產出：daily/{r['date']}.md" if r.get("reader_ok")
                     else f"- ❌ ③b 讀者版缺件：daily/{r['date']}.md 不存在（Step 2b 漏跑，網站靜默退回舊格式）")

    for o in r.get("orphans", []):
        cp = f"，最後停在檢查點 {o['checkpoint']}（之前的段已進 repo，從該檢查點接跑）" if o.get("checkpoint") else ""
        lines.append(f"- ⚠️ ⑥ 中途斷掉的班次：{o['routine']} {o['started']} UTC 開跑後沒有任何結果紀錄{cp}"
                     "（常見原因：撞帳號用量上限、session 被終止；用 RemoteTrigger get_run_log 查該班 session）")

    parked = r.get("parked", [])
    if parked:
        lines += ["", "### ⚠️ 未併成果分支（成果已完成、push 失敗停在分支）"]
        for b in parked:
            lines.append(f"- ⚠️ `{b}`：**用 git 救回，勿跑 /news-pipeline 重抓**（會浪費已完成的成果）")

    lines += ["", "### 近 7 天缺口"]
    if not r["holes"]:
        lines.append("- ✅ 近 7 天無缺口")
    for h in r["holes"]:
        if h["replayable"]:
            # 「可完整 replay」只對 news 層成立。補一個比現有日報**舊**的日期時，
            # wiki ingest 會把舊事件 prepend 到新事件上方（頁首 callout 被舊事件覆寫、
            # 歷史記錄首筆比第二筆舊）——那正是 daily.md 用來否決「掃 archive 補所有
            # 缺日」那一版的理由之一，建議文字不能自己漏掉它。
            lines.append(f"- ⚠️ {h['date']} 缺日報（原料副本在，news 可完整 replay：`/news-pipeline {h['date']}`；**但若已有更新日期的日報，wiki 會逆序 prepend，需人工核對**）")
        else:
            lines.append(f"- ⚠️ {h['date']} 缺日報（無原料副本，只能重抓，內容會偏稀疏）")

    if not r["healthy"] or parked:
        lines += ["", f"**補救**：本機執行 `/news-pipeline {r['date']}`（見 CLAUDE_NEWS/docs/daily-automation.md）"]
    return "\n".join(lines)


def render_push(r: dict) -> str:
    """一行推播訊息。開頭直接講哪一段壞了，讓通知列不用點開就能判斷要不要現在處理。"""
    parked = r.get("parked", [])
    # 未併分支優先：它的救法（git 救回）與缺件的救法（重抓）相反，先講清楚免得重跑白費
    if parked:
        b = parked[0]
        extra = f"（另有 {len(parked) - 1} 條）" if len(parked) > 1 else ""
        return f"每日新聞：成果停在未併分支 {b}{extra}，push 曾失敗。用 git 救回勿跑 /news-pipeline 重抓"[:200]
    orphans = r.get("orphans", [])
    if r["healthy"] and orphans:
        o = orphans[0]
        extra = f"等 {len(orphans)} 班" if len(orphans) > 1 else ""
        return (f"每日新聞 {r['date']} 產出齊全，但 {_orphan_phrase(o)}{extra}開跑後無結果紀錄"
                "（中途斷，疑撞用量上限），查該班 run log")[:200]
    if r["healthy"]:
        return f"每日新聞 {r['date']} 產出齊全"
    what = "、".join(p[0] for p in r["problems"])
    msg = f"每日新聞 {r['date']} 缺件：{what}。本機跑 /news-pipeline {r['date']} 補"
    if orphans:
        # 點名第一班：週更 lint 斷掉的救法不是 /news-pipeline，只寫「另有 N 班」會被前一句的救法蓋掉
        more = f"等 {len(orphans)} 班" if len(orphans) > 1 else ""
        msg += f"（另有 {_orphan_phrase(orphans[0])}{more}開跑後無結果紀錄）"
    if r["holes"]:
        msg += f"（另有近 7 天 {len(r['holes'])} 個舊缺口）"
    return msg[:200]


def main() -> int:
    _use_utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", help="檢查日期 YYYY-MM-DD，預設今日（UTC）")
    ap.add_argument("--format", choices=["text", "md", "push"], default="text")
    args = ap.parse_args()

    target = (datetime.strptime(args.date, "%Y-%m-%d").date() if args.date
              else datetime.now(timezone.utc).date())
    r = check(target)
    # 未併分支查詢只在 CLI 路徑做（有網路副作用），不進 check()
    r["parked"] = parked_branches()

    print(render_push(r) if args.format == "push" else render_md(r))
    # 未併分支＝有成果被卡住沒整合，即使今天的檔案齊全也該喊——這正是本輪要補的靜默洞
    return 0 if (r["healthy"] and not r["parked"] and not r.get("orphans")) else 1


if __name__ == "__main__":
    from console_safe import make_console_safe  # 同目錄；Windows cp950 印 emoji 不可當掉
    make_console_safe()
    sys.exit(main())
