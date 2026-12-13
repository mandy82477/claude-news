#!/usr/bin/env python3
"""ensure_gathered.py — 確保當日抓料已在 origin/master，沒有就當場觸發 daily-gather 並等它落地。

**為什麼需要：** 抓料只能在 GitHub Actions 跑（雲端沙盒 egress 封鎖新聞網域），而 GitHub 對
本 repo 的 schedule 派工延遲沒有上限可言（2026-12-06～12-12 由 +8.8 一路到 +16.4 小時）。
提早 cron、加大緩衝、加班次都是在猜延遲，猜輸就整天缺報。`workflow_dispatch` 不走排程佇列，
2026-12-13 探針實測雲端 session 用 `gh api` 觸發後約 1 秒就建立 run
（`docs/cloud-runbooks/probe-trigger-gather-2026-12-13.md`），抓料本身約 2 分半。

**重複執行怎麼擋：** 「當日資料到齊了沒」只有一個判準 `has_data()`，兩端共用——
  - 雲端班次（預設模式）：已到齊就不觸發；已有 run 在排隊或執行就不重複觸發，只等它。
  - workflow（`--check`）：第一步先問，已到齊就略過後面所有步驟。遲到的排程班、兩班同時觸發
    都在這裡收掉；同時觸發時由 workflow 的 concurrency 排隊，後到的那個看到的是最新 master。

觸發失敗不做其他退路：排程班仍在，下一個雲端班次也會再試一次。

用法：
    python scripts/ensure_gathered.py --date 2026-12-13          # 雲端班次；最長等 8 分鐘
    python scripts/ensure_gathered.py --check --date 2026-12-13  # workflow 用，印 needed=true|false

exit：0 資料已在目前工作樹｜1 沒拿到（原因在最後一行）。--check 恆為 0。
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WORKFLOW = "daily-gather.yml"
WAIT_SECONDS = 480   # 抓料實測 2.5 分鐘；留三倍。須小於 Bash 工具單次上限 10 分鐘
POLL_SECONDS = 20


def _run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as e:
        return subprocess.CompletedProcess(cmd, 1, "", f"{type(e).__name__}: {e}")


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return _run(["git", "-C", str(repo), *args])


def has_data(text: str | None, date: str) -> bool:
    """archive 內容是否為該日的有效原料（與 news-digest 新鮮度防線同判準：日期相符且 items 非空）。"""
    try:
        data = json.loads(text or "")
    except ValueError:
        return False
    return isinstance(data, dict) and data.get("date") == date and bool(data.get("items"))


def in_worktree(repo: Path, date: str) -> bool:
    try:
        return has_data((repo / "src" / "gathered_archive" / f"{date}.json").read_text(encoding="utf-8"), date)
    except OSError:
        return False


def on_origin(repo: Path, date: str) -> bool:
    _git(repo, "fetch", "--quiet", "origin", "master")
    r = _git(repo, "show", f"origin/master:src/gathered_archive/{date}.json")
    return r.returncode == 0 and has_data(r.stdout, date)


def repo_slug(repo: Path) -> str | None:
    m = re.search(r"([\w.-]+/[\w.-]+?)(?:\.git)?/?$", _git(repo, "remote", "get-url", "origin").stdout.strip())
    return m.group(1) if m else None


class Actions:
    """daily-gather 的觸發與查詢。走 REST（雲端環境擋 GraphQL，`gh workflow run` 不可用）。"""

    def __init__(self, slug: str):
        self.base = f"repos/{slug}/actions/workflows/{WORKFLOW}"

    def runs(self) -> list[dict] | None:
        """近期 run 的 [{id, status, conclusion}]；查不到回 None。"""
        r = _run(["gh", "api", f"{self.base}/runs?per_page=10"])
        try:
            return json.loads(r.stdout)["workflow_runs"] if r.returncode == 0 else None
        except (ValueError, KeyError, TypeError):
            return None

    def dispatch(self) -> str | None:
        """觸發一次；成功回 None，失敗回錯誤訊息。"""
        r = _run(["gh", "api", "-X", "POST", f"{self.base}/dispatches", "-f", "ref=master"])
        return None if r.returncode == 0 else ((r.stderr or r.stdout).strip()[:200] or f"gh exit {r.returncode}")


def _land(repo: Path, date: str) -> int:
    r = _git(repo, "merge", "--ff-only", "origin/master")
    if r.returncode != 0 or not in_worktree(repo, date):
        print(f"❌ 抓料已在 origin/master，但本機 master 無法快轉：{(r.stderr or '').strip()[:200]}")
        return 1
    print(f"✅ 當日抓料已就緒：src/gathered_archive/{date}.json")
    return 0


def ensure(repo: Path, date: str, actions=None, wait: float = WAIT_SECONDS,
           poll: float = POLL_SECONDS, sleep=time.sleep, today: str | None = None) -> int:
    if _git(repo, "symbolic-ref", "-q", "--short", "HEAD").stdout.strip() != "master":
        print("❌ 目前不在 master，不觸發抓料（分支歸位見 scripts/cloud_bootstrap.py）")
        return 1
    if on_origin(repo, date):
        return _land(repo, date)
    # daily-gather 抓的是它執行當下的 UTC 日，觸發它補不了別天
    if date != (today or datetime.now(timezone.utc).date().isoformat()):
        print(f"❌ {date} 不是今天（UTC），daily-gather 只能抓當日，不觸發")
        return 1
    if actions is None:
        slug = repo_slug(repo)
        if not slug:
            print("❌ 從 origin 讀不出 owner/repo，無法觸發抓料")
            return 1
        actions = Actions(slug)

    before = actions.runs() or []
    watching = {r["id"] for r in before if r.get("status") != "completed"}
    known = {r["id"] for r in before}
    if watching:
        print("⏳ daily-gather 已有一班在排隊或執行，不重複觸發，等它落地")
    else:
        err = actions.dispatch()
        if err:
            print(f"❌ 觸發 daily-gather 失敗：{err}")
            return 1
        print("🚀 已觸發 daily-gather，等抓料落地")

    waited = 0.0
    while waited < wait:
        sleep(poll)
        waited += poll
        # 先查 run 再 fetch：push 發生在 run 結束之前，順序反過來會把剛落地的誤判成失敗
        runs = actions.runs() or []
        if on_origin(repo, date):
            return _land(repo, date)
        mine = [r for r in runs if r["id"] in watching or r["id"] not in known]
        if mine and all(r.get("status") == "completed" for r in mine):
            print(f"❌ daily-gather 已結束（{mine[0].get('conclusion')}）但當日抓料沒有落地，"
                  f"run id {mine[0]['id']}")
            return 1
    print(f"❌ 等了 {int(waited)} 秒，daily-gather 仍未落地，留給下一班")
    return 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="確保當日抓料到齊，沒有就觸發 daily-gather")
    ap.add_argument("--date", required=True)
    ap.add_argument("--check", action="store_true", help="只看工作樹，印 needed=true|false")
    ap.add_argument("--wait", type=float, default=WAIT_SECONDS)
    ns = ap.parse_args(argv)
    if ns.check:
        print(f"needed={'false' if in_worktree(REPO, ns.date) else 'true'}")
        return 0
    return ensure(REPO, ns.date, wait=ns.wait)


if __name__ == "__main__":
    from console_safe import make_console_safe  # 同目錄；Windows cp950 印 emoji 不可當掉
    make_console_safe()
    sys.stdout.reconfigure(line_buffering=True)  # 等待期間的進度要即時看得到
    sys.exit(main())
