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
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dispatch_and_wait as dw  # noqa: E402  觸發與等待的本體，與 ensure_linkcheck.py 共用
from dispatch_and_wait import repo_slug  # noqa: E402,F401

REPO = Path(__file__).resolve().parent.parent
WAIT_SECONDS = dw.WAIT_SECONDS   # 抓料實測 2.5 分鐘；8 分鐘留三倍


def has_data(text: str | None, date: str) -> bool:
    """archive 內容是否為該日的有效原料（與 news-digest 新鮮度防線同判準：日期相符且 items 非空）。"""
    try:
        data = json.loads(text or "")
    except ValueError:
        return False
    return isinstance(data, dict) and data.get("date") == date and bool(data.get("items"))


def _target(date: str) -> dw.Target:
    return dw.Target(workflow="daily-gather.yml", path=f"src/gathered_archive/{date}.json",
                     ready=lambda text: has_data(text, date), label="當日抓料")


def in_worktree(repo: Path, date: str) -> bool:
    return dw.in_worktree(repo, _target(date))


def ensure(repo: Path, date: str, actions=None, wait: float = WAIT_SECONDS,
           poll: float = dw.POLL_SECONDS, sleep=time.sleep, today: str | None = None) -> int:
    # daily-gather 抓的是它執行當下的 UTC 日，觸發它補不了別天
    other_day = date != (today or datetime.now(timezone.utc).date().isoformat())
    refuse = f"{date} 不是今天（UTC），daily-gather 只能抓當日，不觸發" if other_day else None
    rc = dw.ensure(repo, _target(date), actions, wait, poll, sleep, refuse)
    return 0 if rc == dw.LANDED else 1   # 沒等到就留給下一個雲端班次，不分失敗與仍在跑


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
