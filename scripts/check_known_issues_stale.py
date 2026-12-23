# -*- coding: utf-8 -*-
"""check_known_issues_stale.py — 已知問題頁的 🔴 條目退場閘。

`wiki/entities/claude-code-known-issues.md` 原本只進不出：2026-12-22 版面檢討時 341 條 🔴 未修復，
其中約百條最後日期在 9 月或更早，讀者要的「現在還會遇到什麼」被存量淹掉。退場條款住
`.claude/reporter-rules/features/pages.md`「entities/claude-code-known-issues」節：
90 天無新回報且非資料完整性類 → 移 `wiki/entities/claude-code-archive.md`。
這支腳本是那一條的執行點，名單由它列，不靠人記得。

判定：
    - 條目＝以 `- 🔴 **` 開頭的頂層條列，連同其下縮排的子條列（彙整區的指路短句不帶粗體標籤，不算）
    - 最後日期＝條目內出現過的最晚日期（`YYYY-MM-DD`，或 `MM-DD`／`M/D` 短寫，短寫取不晚於今天的最近一年）
    - 最後日期距今 > STALE_DAYS 天 → 該移了（列出）；整條找不到日期 → 一樣算（沒有日期就證明不了近期有人回報）
    - 擋（exit 1）的線是 STALE_DAYS + GRACE_DAYS：搬移是每週 `/wiki-lint` 的工作，寬限一個週期；
      每週照名單搬就永遠不會紅，漏一輪才紅。無日期條目不給寬限
    - 豁免：條目內有 `%% …資料完整性… %%` 註記者不因天數移出（資料遺失類，讀者無法自行復原）

用法：
    python scripts/check_known_issues_stale.py              # 以今天為準
    python scripts/check_known_issues_stale.py 2026-12-22   # 指定日期（測試用）

exit 0 = 沒有超過寬限的 🔴（已過 90 天的仍會列出，供每週搬移）；1 = 有條目超過寬限或沒有日期。
"""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = "wiki/entities/claude-code-known-issues.md"
ARCHIVE = "wiki/entities/claude-code-archive.md"
STALE_DAYS = 90
GRACE_DAYS = 7  # 一個 /wiki-lint 週期

ENTRY_RE = re.compile(r"^- 🔴 \*\*")
FULL_DATE_RE = re.compile(r"(20\d\d)-(\d{2})-(\d{2})")
SHORT_DATE_RE = re.compile(r"(?<![\d.\-/])(\d{1,2})[-/](\d{1,2})(?![\d\-/.])")
EXEMPT_RE = re.compile(r"%%[^%]*資料完整性[^%]*%%")


def last_date(text: str, today: date) -> date | None:
    """條目內不晚於 today 的最晚日期；找不到回 None。"""
    found: list[date] = []
    for m in FULL_DATE_RE.finditer(text):
        try:
            found.append(date(int(m.group(1)), int(m.group(2)), int(m.group(3))))
        except ValueError:
            pass
    for m in SHORT_DATE_RE.finditer(FULL_DATE_RE.sub(" ", text)):
        for year in (today.year, today.year - 1):
            try:
                d = date(year, int(m.group(1)), int(m.group(2)))
            except ValueError:
                break
            if d <= today:
                found.append(d)
                break
    found = [d for d in found if d <= today]
    return max(found) if found else None


def entries(text: str) -> list[dict]:
    """回傳每條 🔴：{line（1 起算）, end（不含）, group, text, last, exempt}；last 由呼叫端補。"""
    lines = text.split("\n")
    out: list[dict] = []
    group = ""
    cur: dict | None = None
    for i, line in enumerate(lines):
        if line.startswith("#"):
            group, cur = line.lstrip("# ").strip(), None
            continue
        if line.startswith("- "):
            cur = None
            if ENTRY_RE.match(line):
                cur = {"line": i + 1, "end": i + 1, "group": group, "text": line}
                out.append(cur)
            continue
        if cur is not None and line.startswith("  ") and line.strip():
            cur["text"] += "\n" + line
            cur["end"] = i + 1
        elif line.strip():
            cur = None
    for e in out:
        e["exempt"] = bool(EXEMPT_RE.search(e["text"]))
    return out


def is_blocking(entry: dict, today: date) -> bool:
    """逾期條目是否已超過寬限（無日期一律算）。"""
    return entry["last"] is None or (today - entry["last"]).days > STALE_DAYS + GRACE_DAYS


def check(text: str, today: date) -> tuple[list[dict], int, int]:
    """回傳 (逾 STALE_DAYS 天的條目, 豁免數, 🔴 總數)；哪些要擋用 is_blocking 判。"""
    all_entries = entries(text)
    stale: list[dict] = []
    for e in all_entries:
        e["last"] = last_date(e["text"], today)
        if e["exempt"]:
            continue
        if e["last"] is None or (today - e["last"]).days > STALE_DAYS:
            stale.append(e)
    return stale, sum(1 for e in all_entries if e["exempt"]), len(all_entries)


def main(argv: list[str]) -> int:
    today = date.fromisoformat(argv[1]) if len(argv) > 1 else date.today()
    path = ROOT / PAGE
    if not path.exists():
        print(f"OK: check_known_issues_stale — {PAGE} 不存在，跳過")
        return 0
    stale, n_exempt, n_all = check(path.read_text(encoding="utf-8-sig"), today)
    for e in stale:
        when = f"最後日期 {e['last']}（{(today - e['last']).days} 天）" if e["last"] else "找不到日期"
        title = e["text"].split("\n", 1)[0][:70]
        mark = "❌" if is_blocking(e, today) else "⚠️"
        print(f"  {mark} {PAGE}:{e['line']}  {when}｜{e['group'][:12]}｜{title}")
    blocking = [e for e in stale if is_blocking(e, today)]
    if stale:
        print(
            f"  修法：逾 {STALE_DAYS} 天無新回報的 🔴 原文照搬到 {ARCHIVE}「已知問題：逾 90 天無新回報」節，"
            "並改該組組頭統計；\n"
            "        真有新回報就把日期與互動數補上；資料遺失類要留在頁上的，在該條行尾加 `%% 資料完整性類：不因天數移出 %%`"
        )
    if blocking:
        print(
            f"FAIL: check_known_issues_stale — {len(blocking)} 條 🔴 逾 {STALE_DAYS + GRACE_DAYS} 天無新回報或沒有日期"
            f"（逾 {STALE_DAYS} 天共 {len(stale)} 條；全頁 {n_all} 條 🔴、豁免 {n_exempt} 條）"
        )
        return 1
    print(
        f"OK: check_known_issues_stale — {n_all} 條 🔴，逾 {STALE_DAYS} 天待搬 {len(stale)} 條、"
        f"無一超過 {GRACE_DAYS} 天寬限（資料完整性類豁免 {n_exempt} 條）"
    )
    return 0


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main(sys.argv))
