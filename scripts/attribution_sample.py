#!/usr/bin/env python3
"""
attribution_sample.py — 歸因忠實度抽查（wiki-lint 5d）的取樣器：印出多頁組與隨機組。

只用標準庫、零 LLM、不連網、唯讀（不寫任何檔）。只負責「抽哪幾筆」；比對由主編照
.claude/skills/wiki-lint-sweeps/references/sweeps.md 5d 節做。

用法：
    python scripts/attribution_sample.py                     # 今天，多頁組至多 3 筆＋隨機組補到 5 筆
    python scripts/attribution_sample.py --today 2026-10-17  # 重現某一天的取樣（只看該日以前的歸因）

多頁組：近 --days 天內同一 URL 落在 ≥ --min-pages 個不同頁，排除常設網址；
        排序＝非一手來源先 → 標題含數量者先 → 落頁數多者先 → 日期新者先 → URL。
        這一組要抓的是「轉述走樣又擴散」，官方頁自己就是原文，所以排後面（不排除，不足時仍補上）。
隨機組：近 60 天其餘歸因抽（--total − 多頁組實得數）筆；預設以當天日期為 seed，同一天重跑結果相同。

常設網址（內容隨時改寫，拿現在的頁面比對當時的歸因沒有意義）有兩條判定，任一成立即排除：
    1. STANDING_PATTERNS：URL 形狀。單一版本的 releases/tag 頁與 claude.com/changelog/<單則>
       內容固定，不算常設。
    2. 帳內出現在 ≥ STANDING_MIN_DATES 個不同日期。
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ATTRIBUTION_FILE = REPO_ROOT / "data" / "source_attribution.jsonl"

RANDOM_DAYS = 60

# 2026-12-27 真資料：落 ≥2 頁的非 issue 網址裡，≥5 個日期的 10 個全是常設頁（官方文件、定價、說明中心），
# 4 個日期的 0 個，≤3 個日期的幾乎都是單篇文章。
STANDING_MIN_DATES = 5

STANDING_PATTERNS = [re.compile(p, re.IGNORECASE) for p in (
    r"/[^/]*release-notes(/overview)?(\.md)?$",
    r"/changelog(\.md)?$",
    r"/(pricing|plans)(\.md)?$",
    r"/llms(-full)?\.txt$",
    r"^https?://(code|platform|docs|support)\.(claude|anthropic)\.com(/docs)?(/en)?(/(home|overview|intro))?(\.md)?$",
    r"^https?://status\.(claude|anthropic)\.com$",
    r"^https?://github\.com/[^/]+/[^/]+(/releases)?$",
    r"^https?://(www\.)?npmjs\.com/package/(@[^/]+/)?[^/]+$",
)]

# 一手來源：Anthropic 自己發布的頁面（網域含子網域）與其 GitHub 組織。
FIRST_PARTY = re.compile(
    r"^https?://(([^/]+\.)?(anthropic\.com|claude\.com|claude\.ai)|(www\.)?github\.com/anthropics)(/|\?|$)",
    re.IGNORECASE)

# 標題「含數量」：先認金額、百分比、帶單位的數、數量詞；再剝掉版本號、模型代號、issue 號與年份，看還有沒有數字。
# 不剝的話，「Opus 5.6」「v2.1.352」會讓幾乎每則標題都算有數字，這條排序就失去作用。
QUANTITY = re.compile(
    r"[$€£¥]\s?\d|\d\s?[%％]|\d(\.\d+)?\s?(兆|美元|times\b|x\b)"
    r"|\b(half|double|triple|percent|billion|million|trillion)\b"
    r"|倍|近半|過半|億|萬|[\d一二三四五六七八九]成",  # 「成」要接在數字後，否則「完成」「成為」都會命中
    re.IGNORECASE)
NOT_QUANTITY = re.compile(
    r"\b(opus|sonnet|haiku|fable|mythos|claude|gpt|gemini|grok)[\s-]*\d+(\.\d+)*"
    r"|v?\d+(\.\d+)+|#\d+|\b20\d\d\b",
    re.IGNORECASE)


def has_quantity(title: str) -> bool:
    return bool(QUANTITY.search(title) or re.search(r"\d", NOT_QUANTITY.sub(" ", title)))


def is_first_party(url: str) -> bool:
    return bool(FIRST_PARTY.search(url))


def normalize_url(url: str) -> str:
    return (url or "").strip().split("#", 1)[0].rstrip("/")


def load_rows(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                dt.date.fromisoformat(row["date"])
                row["page"], row["item_url"], row["item_title"]
            except (ValueError, KeyError, TypeError) as e:
                raise SystemExit(f"❌ {path} 第 {n} 行讀不懂：{e!r}")
            rows.append(row)
    return rows


def in_window(rows: list[dict], today: dt.date, days: int) -> list[dict]:
    """今天往回 days 天，兩端都含：隔 14 天跑一次時，上輪當天稍晚才寫入的歸因也不會漏。"""
    start = (today - dt.timedelta(days=days)).isoformat()
    return [r for r in rows if start <= r["date"] <= today.isoformat()]


def is_standing(url: str, n_dates: int) -> bool:
    return n_dates >= STANDING_MIN_DATES or any(p.search(url.split("?", 1)[0]) for p in STANDING_PATTERNS)


def multi_page_group(rows: list[dict], today: dt.date, days: int, min_pages: int) -> tuple[list[dict], int]:
    """回傳（排好序的全部合格候選, 因常設而排除的 URL 數）。"""
    dates: dict[str, set[str]] = defaultdict(set)
    for r in rows:
        if r["date"] <= today.isoformat():
            dates[normalize_url(r["item_url"])].add(r["date"])
    grouped: dict[str, list[dict]] = defaultdict(list)
    for r in in_window(rows, today, days):
        if normalize_url(r["item_url"]):
            grouped[normalize_url(r["item_url"])].append(r)

    found, standing = [], 0
    for url, rs in grouped.items():
        pages = sorted({r["page"] for r in rs})
        if len(pages) < min_pages:
            continue
        if is_standing(url, len(dates[url])):
            standing += 1
            continue
        found.append({"url": rs[0]["item_url"], "key": url, "title": rs[0]["item_title"] or "",
                      "pages": pages, "dates": sorted({r["date"] for r in rs})})
    found.sort(key=lambda c: (is_first_party(c["key"]), not has_quantity(c["title"]), -len(c["pages"]),
                              -dt.date.fromisoformat(c["dates"][-1]).toordinal(), c["key"]))
    return found, standing


def random_group(rows: list[dict], today: dt.date, n: int, seed: str, exclude: set[str]) -> list[dict]:
    """以 seed＋內容雜湊排序取前 n：不受帳檔行序影響，當天再 append 幾筆也幾乎不改變結果。"""
    pool = {(r["date"], r["page"], r["item_url"], r["item_title"]): r
            for r in in_window(rows, today, RANDOM_DAYS) if normalize_url(r["item_url"]) not in exclude}
    order = sorted(pool, key=lambda k: hashlib.sha256(json.dumps([seed, *k]).encode()).hexdigest())
    return [pool[k] for k in order[:max(0, n)]]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--days", type=int, default=14, help="多頁組的天數窗（預設 14）")
    ap.add_argument("--min-pages", type=int, default=2, help="多頁組至少落幾頁（預設 2）")
    ap.add_argument("--multi", type=int, default=3, help="多頁組至多幾筆（預設 3）")
    ap.add_argument("--total", type=int, default=5, help="兩組合計筆數（預設 5）")
    ap.add_argument("--today", type=dt.date.fromisoformat, default=None, metavar="YYYY-MM-DD")
    ap.add_argument("--seed", default=None, help="隨機組種子（預設為當天日期）")
    ap.add_argument("--file", type=Path, default=ATTRIBUTION_FILE, help="歸因帳路徑")
    args = ap.parse_args(argv)
    if not args.file.is_file():
        raise SystemExit(f"❌ 找不到歸因帳：{args.file}")

    today = args.today or dt.date.today()
    seed = args.seed if args.seed is not None else today.isoformat()
    rows = load_rows(args.file)
    candidates, standing = multi_page_group(rows, today, args.days, args.min_pages)
    multi = candidates[:max(0, min(args.multi, args.total))]
    rand = random_group(rows, today, args.total - len(multi), seed, {c["key"] for c in multi})

    print(f"# 5d 取樣 {today}（seed {seed}）：多頁組 {len(multi)} 筆／隨機組 {len(rand)} 筆")
    print(f"\n## 多頁組（近 {args.days} 天落 ≥{args.min_pages} 頁；"
          f"合格 {len(candidates)} 則取前 {len(multi)}，另排除常設網址 {standing} 個）——對原文")
    for i, c in enumerate(multi, 1):
        print(f"{i}. {c['title']}\n   日期：{'、'.join(c['dates'])}\n   落 {len(c['pages'])} 頁：{'、'.join(c['pages'])}"
              f"\n   {c['url']}")
    print(f"\n## 隨機組（近 {RANDOM_DAYS} 天）——對日報")
    for i, r in enumerate(rand, 1):
        print(f"{i}. {r['item_title']}\n   日期：{r['date']}\n   頁：{r['page']}\n   {r['item_url']}")
    return 0


if __name__ == "__main__":
    from console_safe import make_console_safe  # 同目錄；Windows cp950 印 emoji 不可當掉
    make_console_safe()
    sys.exit(main())
