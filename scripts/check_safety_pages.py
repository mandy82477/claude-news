# -*- coding: utf-8 -*-
"""check_safety_pages.py — 安全政策頁兩種會悄悄過期的寫法。

  1. 現況表「下一個時點」欄：格首必須是日期（YYYY-MM-DD／YYYY-MM）或「無時程」，且日期不得早於
     該頁標頭的「最後更新」。日期一過，就該改寫成結果或「無時程」。
  2. `## 目前結論` 的條目不得以日期加「新增／升級」開頭——那是事件流水帳，要併回既有分類。

比對基準用頁面自己的「最後更新」而不是執行當日：結果只由檔案內容決定，拿歷史 commit 重跑不會
因為「今天」往後走而變紅；頁面每被更新一次，過期的時點就得在同一批處理掉。

範圍：標頭領域為 🏛️ 政策/安全 的 wiki 頁（封存頁除外）。條文的家是
`.claude/reporter-rules/safety-policy/pages.md`。純標準庫、零網路。
用法：python scripts/check_safety_pages.py [wiki_dir]；exit 0＝通過、1＝違規。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "🏛️ 政策/安全"
NEXT_COL = "下一個時點"
CONCLUSION_HEADING = "## 目前結論"

DOMAIN_RE = re.compile(r"^\*\*領域[：:]\*\*\s*(.+?)\s*$", re.M)
UPDATED_RE = re.compile(r"^\*\*最後更新[：:]\*\*\s*(\d{4}-\d{2}-\d{2})", re.M)
LEAD_DATE_RE = re.compile(r"^\**(\d{4})-(\d{2})(?:-(\d{2}))?")
LEDGER_RE = re.compile(r"^\s*[-*]\s+\**\s*(?:\d{4}-)?\d{1,2}-\d{1,2}\s*(?:新增|升級)")


def _cells(line: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def check_text(rel: str, text: str) -> list[str]:
    """回傳一頁的違規訊息。"""
    fails: list[str] = []
    m = UPDATED_RE.search(text)
    updated = m.group(1) if m else ""
    col = None            # 目前所在表格「下一個時點」的欄位索引
    in_table = False
    in_conclusion = False
    in_comment = False
    for no, line in enumerate(text.splitlines(), 1):
        if line.count("%%") % 2 == 1:
            in_comment = not in_comment
            continue
        if in_comment:
            continue
        if line.startswith("## "):
            in_conclusion = line.strip() == CONCLUSION_HEADING
        if line.lstrip().startswith("|"):
            cells = _cells(line)
            if not in_table:
                in_table = True
                col = cells.index(NEXT_COL) if NEXT_COL in cells else None
                continue
            if col is None or col >= len(cells) or set(cells[col]) <= set("-: "):
                continue
            cell = cells[col]
            if cell.lstrip("*").startswith("無時程"):
                continue
            d = LEAD_DATE_RE.match(cell)
            if not d:
                fails.append(f"{rel}:{no} 「{NEXT_COL}」格首不是日期也不是「無時程」：{cell[:30]}")
                continue
            when = "-".join(x for x in d.groups() if x)
            if updated and when < updated[: len(when)]:
                fails.append(f"{rel}:{no} 「{NEXT_COL}」{when} 早於本頁最後更新 {updated}——改寫成結果或「無時程」")
        else:
            in_table, col = False, None
            if in_conclusion and LEDGER_RE.match(line):
                fails.append(f"{rel}:{no} 「目前結論」條目以日期加「新增／升級」開頭——併回既有分類：{line.strip()[:30]}")
    return fails


def target_files(wiki_dir: Path) -> list[Path]:
    out = []
    for sub in ("entities", "topics"):
        for p in sorted((wiki_dir / sub).glob("*.md")):
            if p.stem.endswith("-archive"):
                continue
            head = "\n".join(p.read_text(encoding="utf-8-sig").splitlines()[:60])
            d = DOMAIN_RE.search(head)
            if d and d.group(1).strip() == DOMAIN:
                out.append(p)
    return out


def check(wiki_dir: Path) -> tuple[int, list[str]]:
    files = target_files(wiki_dir)
    fails: list[str] = []
    for p in files:
        rel = p.relative_to(wiki_dir.parent).as_posix() if wiki_dir.parent in p.parents else p.as_posix()
        fails += check_text(rel, p.read_text(encoding="utf-8-sig"))
    return len(files), fails


def main(argv: list[str]) -> int:
    wiki_dir = Path(argv[1]) if len(argv) > 1 else ROOT / "wiki"
    n, fails = check(wiki_dir)
    for f in fails:
        print(f"  ❌ {f}")
    if fails:
        print(f"FAIL: check_safety_pages — {n} 頁中有 {len(fails)} 處過期時點或流水帳條目")
        return 1
    print(f"OK: check_safety_pages — {n} 頁的「{NEXT_COL}」與「目前結論」都合格")
    return 0


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main(sys.argv))
