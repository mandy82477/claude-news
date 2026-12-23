#!/usr/bin/env python3
"""check_title_only_writes.py — 只有標題的報導不寫進 wiki：歸因列對到「無可讀內文」的原料就擋。

「只有標題、沒有可讀內文的報導不寫進 wiki」各部門規則檔都寫過，沒有人驗：2026-12-09～12-23
的歸因帳裡，人物 41 筆有 31 筆、安全政策 151 筆有 92 筆、商業 164 筆有 63 筆出自原料摘要是殼層
（Google News 只給標題）的條目。派工包現在逐則標 `可讀內文：無（只有標題）`，本腳本驗記者有沒有
照著不寫——記者要報「來源歸因」才算得到來源貢獻，所以寫了就會在歸因列現形。

判定（與派工包同一份程式：build_ingest_packets.title_only_urls）：歸因列的 item_url 在當日原料裡，
該則摘要是殼層，且同事件組裡派給同一類的其他則也都是殼層 → 違規。不擋的三種：
  - 專頁定向條目（原料 topic 欄非空，例如 topics/ai-talent-flow）：收錄判準是該專頁的觸發條件
  - 投資分析記者的歸因：股價素材的收錄判準另由 check_market_pages.py 看守
  - 主編在 routing 補了 summary_override 的條目（主編讀過原文、補了可讀摘要）

兩種跑法：
    python scripts/check_title_only_writes.py --date D                # 收報後、落帳前後皆可
    python scripts/check_title_only_writes.py --date D --reports DIR  # 指定回報夾
    python scripts/check_title_only_writes.py                         # 稽核歸因帳，只印不擋

帶 --date 時讀 data/ingest-packets/D/reports/ 的記者回報（夾不存在才退回讀歸因帳）。紅了的修法：
請該記者把那一行從 wiki 拿掉、把回報存檔裡那筆歸因刪掉，重跑；主編確實讀到內文的，在 routing 補
summary_override 後重產包。歸因帳 append only，已落帳的舊列改不了，所以不帶 --date 的稽核只印不擋。

ENFORCE_FROM 之前的日期一律只警示：當時派工包沒有這個標記，已寫進 wiki 的不溯及。
原料逾 14 天保留窗（src/gathered_archive/D.json 不在）無從判定，跳過。

exit 0 通過或只有警示｜1 有違規（D >= ENFORCE_FROM）｜2 用法錯誤
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
ARCHIVE = ROOT / "src" / "gathered_archive"
LOG = ROOT / "data" / "classification-log.jsonl"
ATTRIBUTION = ROOT / "data" / "source_attribution.jsonl"
PACKETS = ROOT / "data" / "ingest-packets"

ENFORCE_FROM = "2026-12-24"  # 派工包開始標「可讀內文：無」的隔日；之前的歸因不溯及
EXEMPT_CATEGORIES = {"投資分析"}


def _load(name: str):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


bip = _load("build_ingest_packets")


def routing_from_log(log_rows: list[dict], date: str) -> dict:
    """分類帳 → routing 形狀（同 URL 同日最後一行為準）。"""
    routing: dict[str, dict] = {}
    for r in log_rows:
        if isinstance(r, dict) and r.get("date") == date and isinstance(r.get("url"), str):
            routing[r["url"]] = {"categories": list(r.get("categories") or []),
                                 "summary_override": r.get("summary_override") or ""}
    return routing


def violations(rows: list[tuple[str, str, str, str]], items: list[dict], routing: dict) -> list[str]:
    """rows：(類別, page, item_url, item_title)。回傳逐筆訊息。"""
    by_url = {it.get("url"): it for it in items}
    cache: dict[str | None, set[str]] = {}

    def title_only(cat: str | None) -> set[str]:
        if cat not in cache:
            cache[cat] = bip.title_only_urls(items, routing, cat)
        return cache[cat]

    out: list[str] = []
    for cat, page, url, title in rows:
        if cat in EXEMPT_CATEGORIES or url not in by_url:
            continue
        routed = (routing.get(url) or {}).get("categories") or []
        if url in title_only(cat if cat in routed else None):
            out.append(f"[{cat}] {page} ← {str(title or by_url[url].get('title', ''))[:70]}｜{url[:90]}")
    return out


def rows_from_reports(reports_dir: Path) -> list[tuple[str, str, str, str]]:
    crr = _load("collect_reporter_reports")
    rows = []
    for f in sorted(reports_dir.glob("*.md")):
        rep = crr.parse_report(f.read_text(encoding="utf-8"))
        if not rep:
            continue
        parsed, _ = crr.parse_attribution(rep["fields"].get("來源歸因", ""))
        rows += [(rep["category"], page, url, title) for _slug, _cat, page, url, title in parsed]
    return rows


def rows_from_ledger(path: Path, date: str) -> list[tuple[str, str, str, str]]:
    return [(r.get("category", ""), r.get("page", ""), r.get("item_url", ""), r.get("item_title", ""))
            for r in bip.load_attribution(path) if r.get("date") == date]


def check_date(date: str, rows, archive_dir: Path, log_rows: list[dict]) -> list[str] | None:
    """None＝原料不在保留窗，無從判定。"""
    archive = archive_dir / f"{date}.json"
    if not archive.exists():
        return None
    items = json.loads(archive.read_text(encoding="utf-8")).get("items") or []
    return violations(rows, items, routing_from_log(log_rows, date))


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="只有標題的報導不寫進 wiki")
    ap.add_argument("--date", help="TARGET_DATE；省略＝稽核歸因帳（只印不擋）")
    ap.add_argument("--reports", type=Path, help="記者回報夾，預設 data/ingest-packets/<date>/reports/")
    ap.add_argument("--archive-dir", type=Path, default=ARCHIVE)
    ap.add_argument("--log", type=Path, default=LOG)
    ap.add_argument("--attribution", type=Path, default=ATTRIBUTION)
    a = ap.parse_args(argv)
    if a.date and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.date):
        print("用法：--date YYYY-MM-DD")
        return 2
    if a.reports and not a.date:
        print("用法：--reports 要搭配 --date")
        return 2
    log_rows = _load("check_classification_log").load_log(a.log)

    if not a.date:  # 稽核：歸因帳上 ENFORCE_FROM 起、原料還在的每一天
        dates = sorted({r.get("date", "") for r in bip.load_attribution(a.attribution)
                        if r.get("date", "") >= ENFORCE_FROM})
        total = 0
        for d in dates:
            found = check_date(d, rows_from_ledger(a.attribution, d), a.archive_dir, log_rows)
            for v in found or []:
                print(f"  ⚠️ {d} {v}")
            total += len(found or [])
        print(f"{'WARN' if total else 'OK'}: check_title_only_writes 稽核（{ENFORCE_FROM} 起 {len(dates)} 天）"
              f"— 歸因帳上 {total} 筆出自只有標題的原料")
        return 0

    reports = a.reports or (PACKETS / a.date / "reports")
    if reports.is_dir():
        rows, src = rows_from_reports(reports), f"回報夾 {reports.name}/"
    else:
        rows, src = rows_from_ledger(a.attribution, a.date), "歸因帳"
    found = check_date(a.date, rows, a.archive_dir, log_rows)
    if found is None:
        print(f"OK: check_title_only_writes {a.date} — 原料已不在保留窗，無從判定，跳過")
        return 0
    enforce = a.date >= ENFORCE_FROM
    for v in found:
        print(f"  {'❌' if enforce else '⚠️'} {v}")
    if found and enforce:
        print(f"FAIL: check_title_only_writes {a.date}（{src}）— {len(found)} 筆歸因出自只有標題的原料"
              "（派工包標了「可讀內文：無」）：請記者把那一行從 wiki 拿掉並刪掉回報裡那筆歸因；"
              "主編讀過原文的，在 routing 補 summary_override 後重產包")
        return 1
    tail = f"{len(found)} 筆出自只有標題的原料（{ENFORCE_FROM} 前不溯及，只警示）" if found else "沒有歸因出自只有標題的原料"
    print(f"{'WARN' if found else 'OK'}: check_title_only_writes {a.date}（{src}，{len(rows)} 筆歸因）— {tail}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
