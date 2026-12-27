#!/usr/bin/env python3
"""corrections.py — 更正小帳：把事實從 A 改成 B 時登記一筆，當場掃出全庫還在講 A 的行。

比對單位是「同一行同時出現的幾個詞」（一個專名＋舊數字或舊狀態詞），不是整句字串：
措辭一變整句就漏，共現不會。只在更正當下掃，不是閘——找到幾行都 exit 0，只有參數錯誤才非零。
純機械、只讀 wiki/；使用時機見 .claude/reporter-rules/shared-when.md「事實更正必回掃」，
立法依據與拆除線見 docs/rules-changelog/reporter-shared.md 2026-12-27。

子命令：
  add --page <頁slug> --terms 詞1 詞2 [...] [--none 排除詞 ...] --new "<新說法>" --source "<來源>"
                     append 一筆到 data/corrections.jsonl（60 天到期），並立刻印命中行
  rescan [--id N | --page <頁slug>]
                     重掃未到期條目的剩餘命中；N 是帳檔行號，list 會印
  list               列未到期條目

命中分兩組印：「現況頁」要逐行判斷；「封存／歷史」＝檔名含 -archive、首欄為日期的表格列、
或時序／歷史記錄類節內的行，僅供參考。wiki/log.md 永不掃（append-only 歷史）。

用法：python scripts/corrections.py add --page entities/claude-duet --terms Enterprise 未列入 \\
          --new "Enterprise 為 private beta" --source "官方方案頁 2026-12-25"
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
WIKI_DIR = REPO_ROOT / "wiki"
LEDGER = REPO_ROOT / "data" / "corrections.jsonl"

EXPIRE_DAYS = 60
EXCLUDE_FILES = {"log.md"}  # 相對 wiki 根
# 節標題以這些字開頭（去掉 emoji 與空白後）即視為歷史節，涵蓋其下所有子節
HISTORY_SECTIONS = ("時序", "歷史記錄", "時間線")
SNIPPET_CHARS = 160

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
# 首欄為日期的表格列：| 2026-12-10 | …、| **12-10** | …、| 2026-05 | …
DATE_ROW_RE = re.compile(r"^\s*\|[\s*~]*(?:\d{4}-\d{2}(?:-\d{2})?|\d{2}-\d{2})(?!\d)")
TERMS_HINT = "取詞法：一個專名＋舊數字或舊狀態詞，例如 --terms Enterprise 未列入；不要用整句"


def _is_history_heading(title: str) -> bool:
    return re.sub(r"^[^\w]+", "", title).startswith(HISTORY_SECTIONS)


def matches(line: str, all_of: list[str], none_of: list[str]) -> bool:
    low = line.lower()
    return all(t.lower() in low for t in all_of) and not any(t.lower() in low for t in none_of)


def snippet(line: str, terms: list[str]) -> str:
    """截斷長行，視窗對準各詞靠得最近的那一處（表格列動輒上千字，截行首看不到命中）。"""
    text = line.strip()
    if len(text) <= SNIPPET_CHARS:
        return text
    low = text.lower()
    spots = [[m.start() for m in re.finditer(re.escape(t.lower()), low)] for t in terms]

    def span(anchor: int) -> tuple[int, int]:
        near = [min(s, key=lambda p: abs(p - anchor)) for s in spots if s]
        return max(near) - min(near), min(near)

    first = min(span(a) for a in spots[0])[1] if spots and spots[0] else 0
    start = max(0, min(first - 40, len(text) - SNIPPET_CHARS))
    end = start + SNIPPET_CHARS
    return ("…" if start else "") + text[start:end] + ("…" if end < len(text) else "")


def scan(wiki: Path, all_of: list[str], none_of: list[str]) -> tuple[list[str], list[str]]:
    """回傳（現況頁命中, 封存／歷史命中），每筆為「wiki/相對路徑:行號: 內容」。"""
    current: list[str] = []
    history: list[str] = []
    for path in sorted(wiki.rglob("*.md")):
        rel = path.relative_to(wiki).as_posix()
        if rel in EXCLUDE_FILES:
            continue
        archived = "-archive" in path.name
        history_level = 0  # 目前所在歷史節的標題層級；0＝不在歷史節
        in_fence = False
        # 只以換行切行：splitlines() 會在 U+2028 等字元多切，行號就對不上編輯器
        for no, line in enumerate(path.read_text(encoding="utf-8", errors="replace").split("\n"), 1):
            if FENCE_RE.match(line):
                in_fence = not in_fence
            heading = None if in_fence else HEADING_RE.match(line)
            if heading:
                level = len(heading.group(1))
                if history_level and level <= history_level:
                    history_level = 0
                if not history_level and _is_history_heading(heading.group(2)):
                    history_level = level
            if matches(line, all_of, none_of):
                is_history = archived or history_level or DATE_ROW_RE.match(line)
                (history if is_history else current).append(
                    f"wiki/{rel}:{no}: {snippet(line, all_of)}")
    return current, history


def print_hits(wiki: Path, entry: dict) -> str:
    """印兩組命中，回傳可貼進回報的行數摘要。"""
    current, history = scan(wiki, entry["all_of"], entry.get("none_of", []))
    print(f"現況頁：{len(current)} 行")
    for hit in current:
        print(f"  {hit}")
    print(f"封存／歷史（僅供參考）：{len(history)} 行")
    for hit in history:
        print(f"  {hit}")
    return f"現況 {len(current)} 行／歷史 {len(history)} 行"


def load(ledger: Path) -> list[tuple[int, dict]]:
    """讀帳，回傳（帳檔行號, 條目）。壞行略過並提示，不擋整本帳。"""
    if not ledger.exists():
        return []
    entries = []
    for no, line in enumerate(ledger.read_text(encoding="utf-8").split("\n"), 1):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
            date.fromisoformat(entry["expires"])
            entry["page"], entry["all_of"]
        except (ValueError, KeyError, TypeError) as exc:
            print(f"⚠️ {ledger.name} 第 {no} 行讀不懂，略過：{exc!r}", file=sys.stderr)
            continue
        entries.append((no, entry))
    return entries


def append(ledger: Path, entry: dict) -> None:
    ledger.parent.mkdir(parents=True, exist_ok=True)
    lead = ""
    if ledger.exists() and ledger.stat().st_size:
        lead = "" if ledger.read_bytes().endswith(b"\n") else "\n"
    with ledger.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(lead + json.dumps(entry, ensure_ascii=False) + "\n")


def describe(no: int, entry: dict) -> str:
    none_of = entry.get("none_of") or []
    text = f"#{no} {entry.get('date', '?')} {entry['page']}｜{' ＋ '.join(entry['all_of'])}"
    if none_of:
        text += f"（排除 {'、'.join(none_of)}）"
    return text + f"｜新：{entry.get('new', '')}｜到期 {entry['expires']}"


def norm_page(slug: str) -> str:
    return slug.replace("\\", "/").removeprefix("wiki/").removesuffix(".md")


def clean_terms(terms: list[str]) -> list[str]:
    seen: dict[str, str] = {}
    for term in terms:
        if term.strip():
            seen.setdefault(term.strip().lower(), term.strip())
    return list(seen.values())


def build_parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--wiki", type=Path, default=WIKI_DIR, help="wiki 根目錄（測試／歷史回測用）")
    common.add_argument("--ledger", type=Path, default=LEDGER, help="帳檔路徑（測試／歷史回測用）")
    common.add_argument("--today", type=date.fromisoformat, default=None, help="YYYY-MM-DD（測試用）")

    parser = argparse.ArgumentParser(
        description="更正小帳：登記一筆事實更正，當場掃出全庫還在講舊說法的行（不是閘）")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_add = sub.add_parser("add", parents=[common], help="登記並立刻掃", epilog=TERMS_HINT)
    p_add.add_argument("--page", required=True, help="更正的那一頁，如 entities/claude-duet")
    p_add.add_argument("--terms", nargs="+", required=True, help="同一行要同時出現的詞，至少 2 個")
    p_add.add_argument("--none", nargs="+", default=[], help="該行含任一個就不算")
    p_add.add_argument("--new", required=True, help="新說法，一句")
    p_add.add_argument("--source", required=True, help="來源")
    p_re = sub.add_parser("rescan", parents=[common], help="重掃未到期條目")
    which = p_re.add_mutually_exclusive_group()
    which.add_argument("--id", type=int, help="帳檔行號（list 會印）")
    which.add_argument("--page", help="只掃這一頁登記的條目")
    sub.add_parser("list", parents=[common], help="列未到期條目")
    return parser


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = build_parser()
    args = parser.parse_args(argv)
    today = args.today or date.today()
    if args.cmd != "list" and not args.wiki.is_dir():
        parser.error(f"找不到 wiki 目錄：{args.wiki}")

    if args.cmd == "add":
        all_of = clean_terms(args.terms)
        if len(all_of) < 2:
            parser.error(f"--terms 至少要 2 個不同的詞。{TERMS_HINT}")
        page = norm_page(args.page)
        if not (args.wiki / f"{page}.md").is_file():
            parser.error(f"找不到頁面 {page}（要寫成 entities/xxx 或 topics/xxx）")
        entry = {
            "date": today.isoformat(), "page": page, "all_of": all_of,
            "none_of": clean_terms(args.none), "new": args.new, "source": args.source,
            "expires": (today + timedelta(days=EXPIRE_DAYS)).isoformat(),
        }
        append(args.ledger, entry)
        no = args.ledger.read_text(encoding="utf-8").count("\n")
        print(f"已登記 {describe(no, entry)}")
        summary = print_hits(args.wiki, entry)
        print(f"逐行判斷並改完後跑：python scripts/corrections.py rescan --page {page}")
        print(f"回掃摘要：#{no} {summary}")
        return 0

    entries = load(args.ledger)
    active = [(no, e) for no, e in entries if date.fromisoformat(e["expires"]) >= today]
    if args.cmd == "rescan":
        if args.id is not None:
            if args.id not in {no for no, _ in entries}:
                parser.error(f"帳內沒有 #{args.id}，用 list 查編號")
            active = [(no, e) for no, e in active if no == args.id]
        elif args.page:
            active = [(no, e) for no, e in active if e["page"] == norm_page(args.page)]
    if not active:
        print("沒有符合的未到期條目")
    for no, entry in active:
        print(describe(no, entry))
        if args.cmd == "rescan":
            print(f"回掃摘要（rescan 剩餘）：#{no} {print_hits(args.wiki, entry)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
