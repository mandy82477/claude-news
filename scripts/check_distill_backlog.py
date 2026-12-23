# -*- coding: utf-8 -*-
"""check_distill_backlog.py — 逐則筆記該下沉而未下沉的月份。

蒸餾原本要等主編逐輪核三條例外，結果連續五輪「提案 22～47 個、已執行 0 個」，討論頁的結論被
八個月的逐則筆記淹沒（沿革見 docs/rules-changelog/reporter-community.md 2026-12-22）。
這支腳本把「哪些節點該搬、哪些不搬」改成程式可判，判完就能直接搬，不必等人核：

  該搬：登記頁 `## 技術彙整` 裡，月份距今 ≥ 3 個月的 `####` 節點。
  不搬（三種，全部可機械判定）：
    1. 有 `[[頁#節點標題]]` 錨點指到這一則；
    2. 被結論層引用——任何頁（封存頁、log 除外）在 `## 技術彙整` 以外的一行，同時連到
       `[[頁#YYYY-MM]]`、寫出這一則的日期、並在「」裡引了它的標題；
    3. 節點內還有懸置標記（`⟨Q-nn⟩` 或 `（標 YYYY-MM-DD｜查 …）`；要和細節區成對搬，留給人）。

  月份標題留在原頁（全站有幾百個 `#YYYY-MM` 錨點指進來），底下留一句去向與封存頁連結。

另管趨勢頁（topics/community-pattern-trends）同一種病——只進不出：
  標題標「↘ 淡出・日期」逾 60 天的方向，要壓成 `## 已淡出的方向` 裡的一行；`## 摘要` 不超過兩段、不放條列
  （量尺怎麼讀住頁尾「怎樣算方向已收斂」）。

也管做法子頁的入口——只憑星數進來的新節點（2026-12-23 回頭清掉 35 則，佔那兩週新節點七成）：
  來源只有 GitHub Search 的節點，`**可信度註記：**` 必須以三種依據之一開頭（量過的數字／使用回饋／
  可照做的機制），否則 FAIL。規則端：.claude/reporter-rules/community/daily.md「新節點門檻」。

用法：
  python scripts/check_distill_backlog.py            # 檢查：滿 4 個月還沒搬就 FAIL；剛滿 3 個月的列為待辦
  python scripts/check_distill_backlog.py --apply    # 把清單上的節點逐字搬進封存頁（/wiki-lint 跑這個）
"""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
SECTION = "技術彙整"
DUE_MONTHS = 3    # 月序差 ≥ 3：該搬（--apply 會搬）
FAIL_MONTHS = 4   # 月序差 ≥ 4 還有該搬的節點：FAIL（給週更一個月的時間做）

# 登記頁：slug → (封存頁 slug, 封存頁該月底下的分組標題；None＝直接放在月份底下)
PATTERNS_ARCHIVE = "community-tech-patterns-archive"
PAGES: dict[str, tuple[str, str | None]] = {
    "community-tech-discussions": ("community-tech-discussions-archive", None),
    "community-multi-agent": (PATTERNS_ARCHIVE, "community-multi-agent（Multi-agent）"),
    "community-memory": (PATTERNS_ARCHIVE, "community-memory（記憶與 Context）"),
    "community-cost": (PATTERNS_ARCHIVE, "community-cost（成本與用量）"),
    "community-skills": (PATTERNS_ARCHIVE, "community-skills（Skills）"),
    "community-guardrails": (PATTERNS_ARCHIVE, "community-guardrails（規則強制、審查與安全）"),
    "community-integrations": (PATTERNS_ARCHIVE, "community-integrations（外掛與 MCP 整合）"),
    "community-creative-tools": (PATTERNS_ARCHIVE, "community-creative-tools（創意工具）"),
    "community-interfaces": (PATTERNS_ARCHIVE, "community-interfaces（介面與行動裝置）"),
}

MONTH_H = re.compile(r"^### (\d{4})-(\d{2})(?!-\d)")
NODE_H = re.compile(r"^#### (.+?)\s*$")
HEADING = re.compile(r"^#{1,4} ")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
QUOTE = re.compile(r"「([^」]+)」")
# 節點的尾巴到這些行為止：它們屬於月份，不屬於某一則
NODE_STOP = re.compile(r"^(?:---\s*$|\*\*懸置細節\*\*|%%)")


def month_no(ym: str) -> int:
    return int(ym[:4]) * 12 + int(ym[5:7])


class Node:
    def __init__(self, title: str, ym: str, start: int, end: int, lines: list[str]):
        self.title, self.ym, self.start, self.end = title, ym, start, end
        self.text = "\n".join(lines[start:end])
        m = DATE.findall(title)
        self.date = m[-1] if m else None
        self.keep: str | None = None  # 不搬的理由


def section_range(lines: list[str]) -> tuple[int, int]:
    """`## 技術彙整` 的 [起, 迄) 行號；找不到回 (0, 0)。"""
    start = next((i for i, l in enumerate(lines) if l.rstrip() == f"## {SECTION}"), None)
    if start is None:
        return 0, 0
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return start, end


def parse_nodes(lines: list[str]) -> tuple[list[Node], dict[str, int]]:
    """回傳（節點清單, 月份 → 月份標題行號）。"""
    s, e = section_range(lines)
    nodes, months, ym, i = [], {}, None, s + 1
    while i < e:
        m = MONTH_H.match(lines[i])
        if m:
            ym = f"{m.group(1)}-{m.group(2)}"
            months.setdefault(ym, i)
        elif lines[i].startswith("### "):
            ym = None
        n = NODE_H.match(lines[i])
        if n and ym:
            j = i + 1
            while j < e and not HEADING.match(lines[j]) and not NODE_STOP.match(lines[j]):
                j += 1
            while j > i + 1 and not lines[j - 1].strip():  # 尾端空行留給月份
                j -= 1
            nodes.append(Node(n.group(1), ym, i, j, lines))
            i = j
            continue
        i += 1
    return nodes, months


def _outside_section_lines(text: str) -> list[str]:
    lines = text.split("\n")
    s, e = section_range(lines)
    return lines[:s] + lines[e:]


def judge(wiki: Path, today: date, pages: dict | None = None) -> dict[str, dict]:
    """每個登記頁：{lines, nodes(含 keep 理由), months, due: [Node…]}。"""
    pages = PAGES if pages is None else pages
    now = today.year * 12 + today.month
    texts = {p: p.read_text(encoding="utf-8") for p in sorted(wiki.rglob("*.md"))}
    cite_lines = []
    for p, t in texts.items():
        if p.name == "log.md" or p.stem.endswith("-archive"):
            continue
        cite_lines += [l for l in _outside_section_lines(t) if "[[" in l]
    all_text = "\n".join(texts.values())
    out = {}
    for slug in pages:
        path = wiki / "topics" / f"{slug}.md"
        if not path.exists():
            continue
        lines = texts[path].split("\n")
        nodes, months = parse_nodes(lines)
        old = [n for n in nodes if now - month_no(n.ym) >= DUE_MONTHS]
        for n in old:
            if f"{slug}#{n.title}]]" in all_text or f"{slug}#{n.title}|" in all_text:
                n.keep = "有錨點指到這一則"
            elif "⟨Q-" in n.text or "（標 20" in n.text:
                n.keep = "懸置標記未結案"
        by_month: dict[str, list[Node]] = {}
        for n in old:
            by_month.setdefault(n.ym, []).append(n)
        for ym, group in by_month.items():
            link = re.compile(re.escape(f"{slug}#{ym}") + r"[\]|]")
            for l in cite_lines:
                if not link.search(l):
                    continue
                quotes = QUOTE.findall(l)
                for n in group:
                    if n.keep or not n.date or n.date not in l:
                        continue
                    if any(q in n.title for q in quotes):
                        n.keep = "結論層引用"
        out[slug] = {"path": path, "lines": lines, "nodes": nodes, "months": months,
                     "due": [n for n in old if not n.keep],
                     "kept": [n for n in old if n.keep]}
    return out


def check(wiki: Path = WIKI, today: date | None = None, pages: dict | None = None) -> tuple[bool, list[str]]:
    today = today or date.today()
    now = today.year * 12 + today.month
    ok, lines = True, []
    for slug, info in judge(wiki, today, pages).items():
        counts: dict[str, int] = {}
        for n in info["due"]:
            counts[n.ym] = counts.get(n.ym, 0) + 1
        for ym in sorted(counts):
            late = now - month_no(ym) >= FAIL_MONTHS
            ok = ok and not late
            lines.append(f"  {'❌' if late else '⏰'} topics/{slug} {ym}：{counts[ym]} 則該下沉"
                         + ("（已滿 4 個月）" if late else "（剛滿 3 個月，下次週更搬）"))
    return ok, lines


TRENDS = "community-pattern-trends"
FADE_DAYS = 60
FADED_H = re.compile(r"^### (趨勢[^　\s：]*)[：:]?.*↘ 淡出・(\d{4})-(\d{2})-(\d{2})")


def check_trends(wiki: Path = WIKI, today: date | None = None) -> list[str]:
    today = today or date.today()
    path = wiki / "topics" / f"{TRENDS}.md"
    if not path.exists():
        return []
    lines, fails = path.read_text(encoding="utf-8").split("\n"), []
    for l in lines:
        m = FADED_H.match(l)
        if m:
            days = (today - date(int(m.group(2)), int(m.group(3)), int(m.group(4)))).days
            if days > FADE_DAYS:
                fails.append(f"  ❌ topics/{TRENDS} {m.group(1)}：淡出已 {days} 天（> {FADE_DAYS}），壓成「已淡出的方向」裡的一行")
    s = next((i for i, l in enumerate(lines) if l.rstrip() == "## 摘要"), None)
    if s is not None:
        e = next((i for i in range(s + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        body = [l for l in lines[s + 1:e] if l.strip() and l.strip() != "---"]
        if any(l.lstrip().startswith(("- ", "* ")) for l in body) or len(body) > 2:
            fails.append(f"  ❌ topics/{TRENDS} 摘要：超過兩段或有條列——解釋量尺的話放頁尾「怎樣算方向已收斂」")
    return fails


# ── 做法子頁的新節點門檻 ────────────────────────────────────────────────────

STAR_ONLY_FROM = "2026-12-24"  # 門檻生效日；之前的存量已人工清過，不回頭查
STAR_SOURCE = "GitHub Search"
BASIS = ("量過的數字：", "使用回饋：", "可照做的機制：")
FIELD = re.compile(r"^-\s*\*\*(來源|可信度註記)：\*\*\s*(.*)$", re.M)


def check_star_only(wiki: Path = WIKI, pages: dict | None = None, since: str = STAR_ONLY_FROM) -> list[str]:
    """做法子頁（共用 patterns 封存頁的那幾頁）裡，來源只有 GitHub Search 卻沒寫門檻依據的新節點。"""
    pages = PAGES if pages is None else pages
    fails = []
    for slug, (_archive, group) in pages.items():
        path = wiki / "topics" / f"{slug}.md"
        if group is None or not path.exists():  # group=None 是討論頁，不適用
            continue
        nodes, _ = parse_nodes(path.read_text(encoding="utf-8").split("\n"))
        for n in nodes:
            if not n.date or n.date < since:
                continue
            fields = dict(FIELD.findall(n.text))
            if not fields.get("來源", "").startswith(STAR_SOURCE):
                continue
            if not fields.get("可信度註記", "").startswith(BASIS):
                fails.append(f"  ❌ topics/{slug}「{n.title[:30]}」：來源只有 {STAR_SOURCE}，可信度註記沒以"
                             f"「{'」「'.join(BASIS)}」之一開頭——只有星數的新 repo 不寫節點")
    return fails


# ── 搬 ──────────────────────────────────────────────────────────────────────

def _insert_into_archive(alines: list[str], ym: str, group: str | None, blocks: list[str]) -> list[str]:
    """把節點原文 append 到封存頁 `## ym`（必要時新開月份／分組）。月份依新到舊排。"""
    heads = [(i, m.group(1)) for i, l in enumerate(alines) if (m := re.match(r"^## (\d{4}-\d{2})\s*$", l))]
    payload = "\n\n".join(blocks).split("\n")
    pos = next((i for i, h in heads if h == ym), None)
    if pos is None:
        before = next((i for i, h in heads if h < ym), None)
        if before is None:  # 比現有月份都舊，或封存頁還沒有月份：放在最後一個月份節之後
            if heads:
                last = heads[-1][0]
                before = next((i for i in range(last + 1, len(alines)) if alines[i].startswith("## ")), len(alines))
            else:
                before = len(alines)
        new = [f"## {ym}", ""] + ([f"### {group}", ""] if group else []) + payload + [""]
        return alines[:before] + new + alines[before:]
    end = next((i for i in range(pos + 1, len(alines)) if alines[i].startswith("## ")), len(alines))
    if group:
        g = next((i for i in range(pos + 1, end) if alines[i].rstrip() == f"### {group}"), None)
        if g is None:
            at, add = end, [f"### {group}", ""] + payload + [""]
        else:
            at = next((i for i in range(g + 1, end) if alines[i].startswith("### ")), end)
            add = payload + [""]
    else:
        at, add = end, payload + [""]
    while at > pos + 1 and not alines[at - 1].strip():
        at -= 1
    return alines[:at] + [""] + add + alines[at:]


def apply(wiki: Path = WIKI, today: date | None = None, pages: dict | None = None) -> list[str]:
    """把該下沉的節點逐字搬進封存頁；回傳每頁每月搬了幾則的報告行。"""
    today = today or date.today()
    pages = PAGES if pages is None else pages
    report = []
    for slug, info in judge(wiki, today, pages).items():
        if not info["due"]:
            continue
        archive, group = pages[slug]
        apath = wiki / "topics" / f"{archive}.md"
        alines = apath.read_text(encoding="utf-8").split("\n")
        lines = info["lines"]
        by_month: dict[str, list[Node]] = {}
        for n in info["due"]:
            by_month.setdefault(n.ym, []).append(n)
        drop: set[int] = set()
        notes: dict[int, list[str]] = {}
        for ym in sorted(by_month):
            moved = by_month[ym]
            alines = _insert_into_archive(alines, ym, group, [n.text for n in moved])
            for n in moved:
                drop.update(range(n.start, n.end))
                k = n.end
                while k < len(lines) and not lines[k].strip():  # 連同節點後的空行
                    drop.add(k)
                    k += 1
            head = info["months"][ym]
            nxt = next((i for i in range(head + 1, len(lines)) if HEADING.match(lines[i]) and not lines[i].startswith("####")), len(lines))
            target = f"[[topics/{archive}#{ym}]]"
            if not any(target in lines[i] for i in range(head + 1, nxt) if i not in drop):
                left = sum(1 for n in info["kept"] if n.ym == ym)
                stay = f"，本頁留下 {left} 則：別處還直接連到它，或它還有事沒查實" if left else ""
                notes[head] = ["", f"{ym} 的 {len(moved)} 則逐則筆記已移出本頁，原文一字未改{stay}。", "",
                               f"原始條目見 {target}", ""]
            report.append(f"  topics/{slug} {ym}：{len(moved)} 則 → topics/{archive}")
        out = []
        for i, l in enumerate(lines):
            if i in drop:
                continue
            out.append(l)
            if i in notes:
                out += notes[i]
        text = re.sub(r"\n{3,}", "\n\n", "\n".join(out))
        info["path"].write_text(text, encoding="utf-8")
        apath.write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(alines)), encoding="utf-8")
    return report


def main(argv: list[str]) -> int:
    if "--apply" in argv:
        report = apply()
        print("\n".join(report) if report else "  （沒有該下沉的節點）")
        print("  搬完請把動到的頁與封存頁的「最後更新」改成今天，再跑一次本檢查。")
    ok, lines = check()
    trend_fails = check_trends()
    star_fails = check_star_only()
    ok, lines = ok and not trend_fails and not star_fails, lines + trend_fails + star_fails
    if lines:
        print("\n".join(lines))
    due = sum(1 for l in lines if "⏰" in l)
    print(f"{'OK' if ok else 'FAIL'}: check_distill_backlog — {len(PAGES)} 頁"
          + ("沒有逾期未下沉的月份，趨勢頁沒有逾期未收的淡出方向" if ok else "有逾期未下沉的月份（跑 --apply）、趨勢頁該收未收，或只憑星數的新節點")
          + (f"（{due} 個月份剛滿 3 個月待搬）" if ok and due else ""))
    return 0 if ok else 1


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main(sys.argv[1:]))
