# -*- coding: utf-8 -*-
"""check_rule_budget.py — 規則檔字數預算。

每次被使用者提醒就加一段條文，三個月把週報規則養到 3.8 萬字，主編讀不完、該判斷的事被淹掉
（沿革見 docs/rules-changelog/weekly-report.md 2026-12-22）。這道閘讓「再加一段」必須先刪一段：
docs/rule-budget.json 登記的檔，字元數超過上限就擋。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUDGET_FILE = "docs/rule-budget.json"


def check(root: Path = ROOT) -> tuple[bool, list[str]]:
    cfg = json.loads((root / BUDGET_FILE).read_text(encoding="utf-8"))
    budgets = cfg["budgets"]
    ok, lines = True, []
    for g in cfg.get("globs", []):
        for path in sorted(root.glob(g)):
            rel = path.relative_to(root).as_posix()
            if rel not in budgets:
                ok = False
                lines.append(f"  ❌ {rel}：規則檔沒登記在 {BUDGET_FILE}——補一筆上限（新檔先想能不能併進既有的檔）")
    for rel, cap in sorted(budgets.items()):
        path = root / rel
        if not path.exists():
            ok = False
            lines.append(f"  ❌ {rel}：登記在 {BUDGET_FILE} 但檔案不存在（改名或刪檔要同步這張表）")
            continue
        n = len(path.read_text(encoding="utf-8"))
        if n > cap:
            ok = False
            lines.append(f"  ❌ {rel}：{n} 字，超過上限 {cap}——先刪或合併既有條文，或把這條改成程式檢查；不要只調高上限")
    return ok, lines


def main() -> int:
    ok, lines = check()
    if lines:
        print("\n".join(lines))
    n = len(json.loads((ROOT / BUDGET_FILE).read_text(encoding="utf-8"))["budgets"])
    print(f"{'OK' if ok else 'FAIL'}: check_rule_budget — {n} 個規則檔" + ("都在字數上限內" if ok else "有超過上限的"))
    return 0 if ok else 1


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main())
