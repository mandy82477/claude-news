#!/usr/bin/env python3
"""ensure_linkcheck.py — 確保本週死鏈報告已在 origin/master，沒有就當場觸發 weekly-linkcheck 並等它落地。

**為什麼需要：** 週更 lint 週六 03:00 UTC 讀 data/link_health.json，報告原本靠週五的排程先產好。
2026-12-11 那班派工延遲 +17.2 小時，穿透 16.7 小時的緩衝，lint 讀到上週報告。觸發與等待的做法、
為什麼不再調緩衝，見 `dispatch_and_wait.py` 與 `ensure_gathered.py`。

**「本週」怎麼算：** checked_at 不早於最近一次排定時刻（週五）的日期。判準與記分卡的落地檢查同一個
函式（`source_scorecard.last_linkcheck_slot`），lint 觸發端、workflow 的 gate、記分卡三處不會各說各話。

**等待：** 分層掃描 1–4 分鐘，每月一次的全量 2026-10～12 為 8.7、10.5、13.3 分鐘且逐月變長，超過 Bash
工具單次 10 分鐘上限。所以單次只等 8 分鐘，還在跑就 exit 2，再執行一次會接著等同一班、不重複觸發。

用法：
    python scripts/ensure_linkcheck.py                   # 雲端 lint 開工時
    python scripts/ensure_linkcheck.py --check           # workflow 用，印 needed=true|false 與 mode=full|incremental
    python scripts/ensure_linkcheck.py --check --force   # 同上，needed 恆為 true

exit：0 本週報告已在目前工作樹｜1 沒拿到（原因在最後一行）｜2 還在跑，再執行一次接著等。--check 恆為 0。
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dispatch_and_wait as dw  # noqa: E402
from source_scorecard import LINKCHECK_WORKFLOW, last_linkcheck_slot  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
REPORT = "data/link_health.json"


def is_this_week(text: str | None, now: datetime) -> bool:
    try:
        checked = date.fromisoformat(json.loads(text or "")["checked_at"])
    except (ValueError, KeyError, TypeError):
        return False
    return checked >= last_linkcheck_slot(now).date()


def scan_mode(now: datetime) -> str:
    """每月第一個週五那一週跑全量。看排定的週五而不是執行當天：週五 7 號的那班若在週六 8 號才跑，
    看執行日會整個月都沒有全量。"""
    return "full" if last_linkcheck_slot(now).day <= 7 else "incremental"


def _target(now: datetime) -> dw.Target:
    return dw.Target(workflow=LINKCHECK_WORKFLOW, path=REPORT,
                     ready=lambda text: is_this_week(text, now), label="本週死鏈報告")


def ensure(repo: Path, now: datetime, actions=None, wait: float = dw.WAIT_SECONDS,
           poll: float = dw.POLL_SECONDS, sleep=time.sleep) -> int:
    return dw.ensure(repo, _target(now), actions, wait, poll, sleep)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="確保本週死鏈報告到齊，沒有就觸發 weekly-linkcheck")
    ap.add_argument("--check", action="store_true", help="只看工作樹，印 needed= 與 mode=")
    ap.add_argument("--force", action="store_true", help="搭配 --check：本週報告已存在仍重掃")
    ap.add_argument("--wait", type=float, default=dw.WAIT_SECONDS)
    ns = ap.parse_args(argv)
    now = datetime.now(timezone.utc)
    if ns.check:
        needed = ns.force or not dw.in_worktree(REPO, _target(now))
        print(f"needed={'true' if needed else 'false'}")
        print(f"mode={scan_mode(now)}")
        return 0
    return ensure(REPO, now, wait=ns.wait)


if __name__ == "__main__":
    from console_safe import make_console_safe  # 同目錄；Windows cp950 印 emoji 不可當掉
    make_console_safe()
    sys.stdout.reconfigure(line_buffering=True)  # 等待期間的進度要即時看得到
    sys.exit(main())
