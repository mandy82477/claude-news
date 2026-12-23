# -*- coding: utf-8 -*-
"""check_competitor_page.py — 商業部兩張選型頁的版面上限。

competitor-landscape 是選型雷達，enterprise-tool-tracker 是企業採用帳。兩頁都曾被「規則有寫、
沒人驗」的上限拖垮：硬答案上限 6 條實際 8 條且掛著查證流水帳，時序三個月 323 條裡 180 條自己
標明不列入雷達，tracker 摘要長成 30 多條清單（沿革見 docs/rules-changelog/reporter-commercial.md
2026-12-22 改版）。這裡把數得出來的上限交給程式，規則檔只留「收什麼、不收什麼」。

看守項：
  competitor-landscape
    1. `## 硬答案` 頂層條目 ≤ HARD_ANSWER_MAX，且不得有第三層清單（查證過程放 %% %%）
    2. `## 對手雷達`、`## 競品定價對照` 第一張表的資料列各 ≤ 上限
    3. `## 雷達細節` 的 ### 子節 ≤ RADAR_DETAIL_MAX
    4. 頂部「本週衝擊」callout 條列 ≤ CALLOUT_MAX
    5. `## 時序` 不得出現「這則不該收」的自標詞（TIMELINE_BANNED）
  enterprise-tool-tracker
    6. `## 摘要` 正文不得有清單項，也不得出現計數過程（SUMMARY_BANNED；放 %% %% 內不算）

用法：python scripts/check_competitor_page.py   （全過 exit 0，否則 exit 1）
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPETITOR = "wiki/topics/competitor-landscape.md"
TRACKER = "wiki/topics/enterprise-tool-tracker.md"

HARD_ANSWER_MAX = 6
RADAR_ROWS_MAX = 12
PRICING_ROWS_MAX = 12
RADAR_DETAIL_MAX = 8
CALLOUT_MAX = 3
# 記者拿來註明「這則其實不屬於本頁」的詞；出現就代表該則不該寫進來
TIMELINE_BANNED = [
    ("非編碼工具", re.compile(r"非編碼工具")),
    ("不列入對手雷達", re.compile(r"不列入「?對手雷達")),
    ("非對手雷達等級變化", re.compile(r"非對手雷達等級變化")),
]
SUMMARY_BANNED = ["計數口徑", "淨變化回顧"]

_COMMENT_RE = re.compile(r"%%.*?%%", re.S)
_LIST_RE = re.compile(r"^(\s*)[-*+] ")


def strip_comments(text: str) -> str:
    """拿掉 `%% … %%`（網站不渲染，維運備忘住這裡）。"""
    return _COMMENT_RE.sub("", text)


def section(text: str, heading: str) -> str | None:
    """回傳 `## heading` 到下一個 `## ` 之間的內文；節名以 heading 開頭即算（容許括號後綴）。"""
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines)
                  if l.startswith("## ") and l[3:].strip().startswith(heading)), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[start + 1:end])


def first_table_rows(body: str) -> int:
    """節內第一張表的資料列數（不含表頭與分隔列）。"""
    n, seen = 0, False
    for line in body.splitlines():
        if line.lstrip().startswith("|"):
            seen = True
            n += 1
        elif seen:
            break
    return max(n - 2, 0)


def check_competitor(text: str) -> list[str]:
    errs: list[str] = []
    body = strip_comments(text)

    hard = section(body, "硬答案")
    if hard is None:
        errs.append("找不到 `## 硬答案`（節名被改掉了？別處有錨點連入）")
    else:
        top = [l for l in hard.splitlines() if l.startswith("- ")]
        if len(top) > HARD_ANSWER_MAX:
            errs.append(f"`## 硬答案` 頂層 {len(top)} 條，上限 {HARD_ANSWER_MAX}——先汰除查證日最舊的")
        deep = [l for l in hard.splitlines()
                if (m := _LIST_RE.match(l)) and len(m.group(1).replace("\t", "  ")) >= 4]
        if deep:
            errs.append(f"`## 硬答案` 有第三層清單 {len(deep)} 行——查證過程放 `%% … %%`，不掛在條目下："
                        f"{deep[0].strip()[:40]}…")

    for name, cap in (("對手雷達", RADAR_ROWS_MAX), ("競品定價對照", PRICING_ROWS_MAX)):
        sec = section(body, name)
        if sec is None:
            errs.append(f"找不到 `## {name}`")
        elif (n := first_table_rows(sec)) > cap:
            errs.append(f"`## {name}` 表 {n} 列，上限 {cap}——先移出最舊或衝擊最低的一列")

    detail = section(body, "雷達細節")
    if detail is not None:
        n = sum(1 for l in detail.splitlines() if l.startswith("### "))
        if n > RADAR_DETAIL_MAX:
            errs.append(f"`## 雷達細節` {n} 個子節，上限 {RADAR_DETAIL_MAX}——只為 🔴 開，降級即移除")

    callout = re.search(r"^> \*\*本週衝擊\*\*.*\n((?:>.*\n?)*)", body, re.M)
    if callout:
        n = sum(1 for l in callout.group(1).splitlines() if l.startswith("> - "))
        if n > CALLOUT_MAX:
            errs.append(f"「本週衝擊」callout {n} 行，上限 {CALLOUT_MAX}")

    timeline = section(body, "時序")
    if timeline is None:
        errs.append("找不到 `## 時序`")
    else:
        for label, pat in TIMELINE_BANNED:
            hits = [l for l in timeline.splitlines() if pat.search(l)]
            if hits:
                errs.append(f"`## 時序` 有 {len(hits)} 行自標「{label}」——答不出對用 Claude 的人有什麼影響的"
                            f"不寫進本頁，整則刪掉：{hits[0].strip()[:40]}…")
    return errs


def check_tracker(text: str) -> list[str]:
    errs: list[str] = []
    summary = section(strip_comments(text), "摘要")
    if summary is None:
        return ["找不到 `## 摘要`"]
    items = [l for l in summary.splitlines() if _LIST_RE.match(l)]
    if items:
        errs.append(f"`## 摘要` 有 {len(items)} 行清單——摘要只放一句總數加退出表，個案寫進現況表與時序")
    for word in SUMMARY_BANNED:
        if word in summary:
            errs.append(f"`## 摘要` 正文出現「{word}」——計數過程放 `%% … %%`")
    return errs


def check(root: Path = ROOT) -> tuple[bool, list[str]]:
    lines: list[str] = []
    for rel, fn in ((COMPETITOR, check_competitor), (TRACKER, check_tracker)):
        path = root / rel
        if not path.exists():
            lines.append(f"  ❌ {rel}：檔案不存在")
            continue
        lines += [f"  ❌ {rel}：{e}" for e in fn(path.read_text(encoding="utf-8"))]
    return not lines, lines


def main() -> int:
    ok, lines = check()
    if lines:
        print("\n".join(lines))
    print(f"{'OK' if ok else 'FAIL'}: check_competitor_page — "
          + ("硬答案、雷達、定價表、時序與 tracker 摘要都在上限內" if ok else f"{len(lines)} 項超限"))
    return 0 if ok else 1


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main())
