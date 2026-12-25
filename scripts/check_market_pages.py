# -*- coding: utf-8 -*-
"""check_market_pages.py — 投資訊號版面「短而有結論」的閘。

規則原本寫「每週合計 3–5 則」「現在怎麼判 ≤ 4 條」，實際每週寫到 6–16 則、ipo 子頁 7 條，
而且每則永久留在頁上（沿革見 docs/rules-changelog/reporter-market.md 2026-12-22）。
條文沒有人驗，所以改成程式擋：

  1. 子頁只留近況：超過 14 天的判讀、已結算列、已結案里程碑沒搬封存頁（scripts/market_archive.py）
  2. 每個 ISO 週新開的判讀 > 5 則（自 START_DATE 那一週起算，歷史週不溯及）
  3. 新判讀的格式：硬度不得是「單一標題」（只有標題的報導只在既有線加一行）、
     不寫固定的「(a) 什麼都不做」、一眼第一欄是一句結論
  4. 各子頁 `## 現在怎麼判` 至多 4 條、不夾「YYYY-MM-DD 查：」這類查證流水帳
  5. 母頁與教材頁不寫收盤價（全站只記在 topics/anthropic-ipo「掛牌後股價大事」，這兩頁放連結）；
     母頁「買得到的標的」三張表合計至多 12 列
  6. 教材頁三個固定節都在、不是空的（2026-12-25 一輪改寫曾把「買不到的消息線」整節誤刪，沒有檢查轉紅）；
     `## 一課一課學` 至多 15 列

用法：python scripts/check_market_pages.py   （exit 0／1）
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import market_archive as ma  # noqa: E402

START_DATE = "2026-12-21"   # 2026-W52 的週一；這天以前的判讀照舊格式，不回頭要求
WEEKLY_CAP = 5
NOW_CAP = 4
TARGETS_CAP = 12
LESSONS_CAP = 15
# 節名是契約：.claude/reporter-rules/market/pages.md「結論表的歸屬」與 weekly.md「教材頁週更」
LESSONS_SECTIONS = ("## IPO 這條線，你要先懂的", "## 買不到的消息線（教材）", "## 一課一課學")

COMMENT_RE = re.compile(r"%%.*?%%", re.S)
LEDGER_RE = re.compile(r"^[ \t]*- \d{4}-\d{2}-\d{2} (?:再)?查[：:]", re.M)
TICKER_ROW_RE = re.compile(r"^\| [^|]*（(?:NASDAQ|NYSE)[:：] ?[A-Z.]+）", re.M)
PRICE_RE = re.compile(r"(\d{1,2}-\d{2})[^$]{0,12}\$(\d+(?:\.\d+)?)")
SIGNS = ("📈", "📉", "⚖️", "〰")


def visible(text: str) -> str:
    return COMMENT_RE.sub("", text)


def section(text: str, heading: str) -> str:
    parts = ma.split_section(text, heading)
    return parts[1] if parts else ""


def judgments(pages: dict[str, str]) -> list[tuple[str, str, str, str]]:
    """[(頁名, 日期, 標題, 整則文字)]，母頁、子頁與封存頁都算（同一則只會住一頁）。"""
    out = []
    for name, text in pages.items():
        if name == ma.LESSONS:
            continue
        marks = list(ma.JUDGE_RE.finditer(text))
        for i, m in enumerate(marks):
            end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
            nxt = re.search(r"^#{2,4} ", text[m.end():end], re.M)
            body = text[m.end():m.end() + nxt.start()] if nxt else text[m.end():end]
            out.append((name, m.group(2), m.group(1), body))
    return out


def check_weekly_cap(pages: dict[str, str]) -> list[str]:
    weeks = Counter()
    for _, d, _, _ in judgments(pages):
        if d >= START_DATE:
            y, w, _ = date.fromisoformat(d).isocalendar()
            weeks[f"{y}-W{w:02d}"] += 1
    return [f"{wk} 新開 {n} 則判讀，超過每週 {WEEKLY_CAP} 則：把只有標題或沒有新資訊的幾則改成「各線後續」的一行"
            for wk, n in sorted(weeks.items()) if n > WEEKLY_CAP]


def check_new_format(pages: dict[str, str]) -> list[str]:
    fails = []
    for name, d, title, body in judgments(pages):
        if d < START_DATE:
            continue
        tag = f"{name}「{title}（{d}）」"
        glance = next((ln for ln in body.splitlines() if ln.startswith("**一眼**")), "")
        if not glance:
            fails.append(f"{tag}：缺「**一眼**」行")
            continue
        fields = glance.split("：", 1)[-1].split("｜")
        if re.search(r"硬度：[^｜]*單一標題", glance):
            fails.append(f"{tag}：硬度是「單一標題」——只有標題的報導不開新則，改在既有線的「各線後續」加一行")
        if len(fields) < 5 or fields[0].strip().startswith(SIGNS):
            fails.append(f"{tag}：一眼第一欄要是一句結論，後面才接正負、誰有感、硬度、線")
        if "(a) 什麼都不做" in body or "（a）什麼都不做" in body:
            fails.append(f"{tag}：「你的選項」不再寫固定的「(a) 什麼都不做」")
    return fails


def check_now_sections(pages: dict[str, str]) -> list[str]:
    fails = []
    for sub in ma.SUBPAGES:
        name = ma.slug(sub)
        sec = visible(section(pages.get(name, ""), "## 現在怎麼判"))
        n = len(re.findall(r"^- ", sec, re.M))
        if n > NOW_CAP:
            fails.append(f"{name}：「現在怎麼判」{n} 條，超過 {NOW_CAP} 條——整段重寫，只留結論")
        if re.search(r"^[ \t]+- ", sec, re.M) or LEDGER_RE.search(sec):
            fails.append(f"{name}：「現在怎麼判」夾了子條列或「YYYY-MM-DD 查：」查證紀錄——查證過程放 %% 註解或里程碑")
    return fails


PRICE_HOME = "topics/anthropic-ipo「掛牌後股價大事」"


def closing_prices(mother: str) -> set[tuple[str, str]]:
    """頁面讀者看得到的文字裡，講收盤價的句子帶出的（日期, 價格）。路線圖第 5 步的掛牌首日收盤是步驟事實，不算。"""
    found = set()
    for line in visible(mother).splitlines():
        if line.startswith("| 5 "):
            continue
        for sent in re.split(r"[。；|]", line):
            if "收盤" in sent or re.search(r"收\s*\$", sent):
                found |= set(PRICE_RE.findall(sent))
    return found


def check_mother(pages: dict[str, str]) -> list[str]:
    mother = pages.get(ma.MOTHER, "")
    fails = []
    for name in (ma.MOTHER, ma.LESSONS):
        prices = closing_prices(pages.get(name, ""))
        if prices:
            shown = "、".join(f"{d} ${p}" for d, p in sorted(prices))
            fails.append(f"{name}：寫了收盤價（{shown}）——收盤價只記在 {PRICE_HOME}，這頁改成連結")
    n = len(TICKER_ROW_RE.findall(visible(section(mother, "## 買得到的標的"))))
    if n > TARGETS_CAP:
        fails.append(f"{ma.MOTHER}：「買得到的標的」{n} 列，超過 {TARGETS_CAP} 列——刪掉沒有帶金額消息、或最久沒有新判讀的列")
    return fails


def check_lessons(pages: dict[str, str]) -> list[str]:
    sec = visible(section(pages.get(ma.LESSONS, ""), "## 一課一課學"))
    rows = [ln for ln in sec.splitlines() if ln.startswith("|") and not ln.startswith(("| 課名", "| ---", "|---"))]
    if len(rows) > LESSONS_CAP:
        return [f"{ma.LESSONS}：課表 {len(rows)} 列，超過 {LESSONS_CAP} 列——新課先併進相近的既有列"]
    return []


def check_lessons_sections(pages: dict[str, str]) -> list[str]:
    text = pages.get(ma.LESSONS, "")
    missing = [h for h in LESSONS_SECTIONS if not visible(section(text, h)).replace(h, "", 1).strip(" \n-")]
    return [f"{ma.LESSONS}：少了「{h[3:]}」一節或整節是空的——每週 5h 要寫進這一節，改名要同步 LESSONS_SECTIONS" for h in missing]


def check(topics: Path = ma.TOPICS) -> tuple[bool, list[str]]:
    pages = ma.load(topics)
    ok_arch, fails = ma.check(topics)
    fails = [f"{f}（跑 python scripts/market_archive.py --apply）" for f in fails] if not ok_arch else []
    for fn in (check_weekly_cap, check_new_format, check_now_sections, check_mother, check_lessons, check_lessons_sections):
        fails += fn(pages)
    return not fails, fails


def main() -> int:
    ok, fails = check()
    for f in fails:
        print(f"  ❌ {f}")
    print(f"{'OK' if ok else 'FAIL'}: check_market_pages — " +
          ("子頁只留近況、每週新判讀與各表都在上限內" if ok else f"{len(fails)} 項不合格"))
    return 0 if ok else 1


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main())
