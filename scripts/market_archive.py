# -*- coding: utf-8 -*-
"""market_archive.py — 投資訊號四子頁只留近況，其餘搬封存頁。

子頁原本「累積，永久保留」：判讀、已結算列、已結案里程碑都留在頁上，ipo 子頁長到手機 115 屏
（沿革見 docs/rules-changelog/reporter-market.md 2026-12-22「短而有結論」）。這支腳本把
「什麼該留在子頁」寫成程式，條文只留一句指過來：

  1. `## 近期判讀`：判讀日早於「該子頁最後更新 − 14 天」的整則搬走（`各線後續` 的單行同理）
  2. `## 回顧結算`：對錯欄已填的列搬走，子頁只留 ⏳ 列與一句合計
  3. `## 追蹤中的里程碑`：已查證的條目搬走，子頁只留 ❓／🔎
  4. 母頁 `## 回顧結算` 合計表由封存頁＋子頁的列重算（命中率不因搬家而變）

全部逐字搬進 `wiki/topics/market-signals-archive.md`；指向被搬判讀的 `[[…#💰 …]]` 連結一併改指
封存頁，別部門的頁還連著舊錨點時在子頁留一個 h4 指路殼並印出來。

用法：
    python scripts/market_archive.py            # 只檢查：有東西該搬而沒搬 → exit 1
    python scripts/market_archive.py --apply    # 動手搬

基準日用子頁標頭的「最後更新」而不是今天：沒有人動頁面的日子，檢查不會自己變紅。
"""
from __future__ import annotations

import re
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOPICS = ROOT / "wiki" / "topics"
MOTHER = "market-signals"
ARCHIVE = "market-signals-archive"
LESSONS = "market-lessons"
SUBPAGES = {  # slug 尾 → 封存頁分組用的名字
    "ipo": "IPO 與財務揭露",
    "legal": "官司、監管與政府",
    "compute": "算力與融資",
    "customers": "定價、通路與客戶",
}
KEEP_DAYS = 14

H_JUDGE, H_SETTLE, H_MILES = "## 近期判讀", "## 回顧結算", "## 追蹤中的里程碑"
A_FOLLOW, A_SETTLE, A_MILES = "## 各線後續", "## 回顧結算（已結案）", "## 里程碑（已結案）"
SETTLE_HEADER = ("| 判讀日 | 線 | 當時判斷 | 催化劑（結算日） | 兩週後 | 對錯 |\n"
                 "|---|---|---|---|---|---|")

JUDGE_RE = re.compile(r"^### 💰\s*(.+?)（(\d{4}-\d{2}-\d{2})）\s*$", re.M)
FOLLOW_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2})｜線：")
UPDATED_RE = re.compile(r"^\*\*最後更新：\*\*\s*(\d{4}-\d{2}-\d{2})", re.M)
CLOSED_RE = re.compile(r"^- (?:已查證|\*\*[^*\n]+\*\*（\d{4}-\d{2}-\d{2} 查證)")
ITEM_START_RE = re.compile(r"^- (?:❓|🔎|已查證|\*\*[^*\n]+\*\*（\d{4}-\d{2}-\d{2} 查證)")
VERDICTS = ("✅", "❌", "～", "—")


def slug(sub: str) -> str:
    return f"{MOTHER}-{sub}"


def archive_skeleton(today: str) -> str:
    parts = [
        "# 投資訊號判讀 — 較早的判讀與已結算紀錄",
        "",
        "**類型：** event",
        "**狀態：** resolved（封存頁）",
        "**領域：** 💼 商業",
        f"**上層：** [[topics/{MOTHER}]]",
        "**開始日期：** 2026-08-13",
        f"**最後更新：** {today}",
        "**最後新聞更新：** 2026-08-13",
        "",
        f"> 本頁收四個判讀子頁搬出來的原文：超過 {KEEP_DAYS} 天的判讀、已結算的列、已結案的里程碑，一字未改。"
        f"現在怎麼判、還沒結算的與還在追的，看 [[topics/{MOTHER}]] 與四個子頁。",
        "",
        "---",
        "",
    ]
    for title in SUBPAGES.values():
        parts += [f"## 判讀：{title}", "", "---", ""]
    parts += [A_FOLLOW, "", "---", "", A_SETTLE, ""]
    for title in SUBPAGES.values():
        parts += [f"### 結算：{title}", "", SETTLE_HEADER, ""]
    parts += ["---", "", A_MILES, ""]
    for title in SUBPAGES.values():
        parts += [f"### 里程碑：{title}", ""]
    return "\n".join(parts)


# ── 節的切割 ──────────────────────────────────────────────────────────────

def split_section(text: str, heading: str) -> tuple[str, str, str] | None:
    """(標題行以前含標題行, 節本體, 之後)。本體到下一個同級或更高級標題為止。"""
    m = re.search(r"^" + re.escape(heading) + r"[ \t]*\n", text, re.M)
    if not m:
        return None
    level = len(heading) - len(heading.lstrip("#"))
    n = re.search(r"^#{2,%d} " % level, text[m.end():], re.M)
    end = m.end() + n.start() if n else len(text)
    return text[:m.end()], text[m.end():end], text[end:]


def core_and_rule(body: str) -> tuple[str, bool]:
    """節本體去掉頭尾空行與節尾的 `---` 分隔線，回傳 (內容, 原本有沒有分隔線)。"""
    core = body.strip("\n")
    has_rule = core.endswith("\n---") or core == "---"
    if has_rule:
        core = core[:-3].rstrip("\n")
    return core, has_rule


def rebuild(head: str, core: str, has_rule: bool, tail: str) -> str:
    out = head + "\n" + (core + "\n\n" if core else "")
    if has_rule:
        out += "---\n\n"
    return out + tail


def replace_core(text: str, heading: str, fn) -> str:
    """把某節的內容交給 fn 改寫；節不存在就丟 KeyError（封存頁骨架缺節時要讓人知道）。"""
    parts = split_section(text, heading)
    if parts is None:
        raise KeyError(heading)
    head, body, tail = parts
    core, has_rule = core_and_rule(body)
    return rebuild(head, fn(core), has_rule, tail)


def prepend(core: str, block: str) -> str:
    return block if not core else block + "\n\n" + core


# ── 三種內容的拆法 ────────────────────────────────────────────────────────

def split_blocks(core: str) -> tuple[str, list[str]]:
    """判讀節 → (第一個 h3／h4 之前的文字, [每個標題起頭的區塊])。"""
    marks = [m.start() for m in re.finditer(r"^#{3,4} ", core, re.M)]
    if not marks:
        return core.strip("\n"), []
    blocks = [core[a:b].strip("\n") for a, b in zip(marks, marks[1:] + [len(core)])]
    return core[:marks[0]].strip("\n"), blocks


def split_rows(core: str) -> tuple[list[str], list[str]]:
    """結算節 → (表格資料列, 表以外的非空段落)。表頭與合計句由本腳本重寫，不算在內。"""
    rows, extras, buf = [], [], []
    for line in core.splitlines():
        if line.startswith("|"):
            if not line.startswith(("| 判讀日", "|---", "| ---")):
                rows.append(line)
        elif line.startswith(("已結算 ", "怎麼讀、", "目前沒有")):
            continue
        elif line.strip():
            buf.append(line)
        elif buf:
            extras.append("\n".join(buf))
            buf = []
    if buf:
        extras.append("\n".join(buf))
    return rows, extras


def verdict_of(row: str) -> str:
    """結算列最後一格的第一個記號：⏳／✅／❌／～／—；認不得的回傳 '?'。"""
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    last = cells[-1] if cells else ""
    for v in ("⏳", *VERDICTS):
        if last.startswith(v):
            return v
    return "?"


def split_items(core: str) -> tuple[str, list[str]]:
    """里程碑節 → (清單前的文字, [條目])。不以 ❓／🔎／已查證 開頭的頂層條列是上一條的補充，跟著走。"""
    pre, items = [], []
    for line in core.splitlines():
        if ITEM_START_RE.match(line):
            items.append(line)
        elif not line.strip():
            continue
        elif items:
            items[-1] += "\n" + line
        else:
            pre.append(line)
    return "\n".join(pre), items


def is_closed(item: str) -> bool:
    return bool(CLOSED_RE.match(item))


# ── 主流程 ────────────────────────────────────────────────────────────────

def settle_counts(pages: dict[str, str]) -> dict[str, dict[str, int]]:
    """每個子頁的結算列數：封存頁的已結算列＋子頁表上的列，依對錯欄記號分類。"""
    out = {}
    for sub, title in SUBPAGES.items():
        c = {v: 0 for v in ("⏳", *VERDICTS, "?")}
        for name, heading in ((ARCHIVE, f"### 結算：{title}"), (slug(sub), H_SETTLE)):
            parts = split_section(pages.get(name, ""), heading)
            if parts:
                for row in split_rows(core_and_rule(parts[1])[0])[0]:
                    c[verdict_of(row)] += 1
        out[sub] = c
    return out


def summary_line(title: str, c: dict[str, int]) -> str:
    n = sum(c[v] for v in VERDICTS)
    return (f"已結算 {n} 列：✅ {c['✅']}、❌ {c['❌']}、～ 仍懸 {c['～']}、— 不可驗證 {c['—']}，"
            f"逐列在 [[topics/{ARCHIVE}#結算：{title}]]。下表只留還沒到結算日的；"
            f"怎麼讀、四頁合計見 [[topics/{MOTHER}#回顧結算]]。")


def totals_rows(counts: dict[str, dict[str, int]]) -> list[str]:
    rows, tot = [], {v: 0 for v in ("⏳", *VERDICTS)}
    for sub in SUBPAGES:
        c = counts[sub]
        for v in tot:
            tot[v] += c[v]
        rows.append(f"| [[topics/{slug(sub)}]] | {sum(c[v] for v in VERDICTS)} | {c['✅']} | {c['❌']} "
                    f"| {c['～']} | {c['—']} | {c['⏳']} |")
    rows.append(f"| **合計** | **{sum(tot[v] for v in VERDICTS)}** | **{tot['✅']}** | **{tot['❌']}** "
                f"| **{tot['～']}** | **{tot['—']}** | **{tot['⏳']}** |")
    return rows


def rewrite_totals(mother: str, counts: dict[str, dict[str, int]]) -> str:
    """母頁合計表：`| [[topics/market-signals-*]] …` 四列與合計列整組換掉，表頭與上下文字不動。"""
    parts = split_section(mother, H_SETTLE)
    if parts is None:
        return mother
    head, body, tail = parts
    lines, out, done = body.split("\n"), [], False
    for line in lines:
        if line.startswith(f"| [[topics/{MOTHER}-") or line.startswith("| **合計**"):
            if not done:
                out += totals_rows(counts)
                done = True
            continue
        out.append(line)
    return head + "\n".join(out) + tail


def run(pages: dict[str, str], today: str, external_ref=lambda old: False) -> tuple[dict[str, str], list[str]]:
    """pages：{頁名: 全文}（母頁、四子頁、封存頁，教材頁可有可無）。回傳 (改寫後的 pages, 搬了什麼)。

    external_ref(舊連結字首) → 這組頁面以外還有沒有頁連著；有的話在子頁留指路殼。
    """
    pages = dict(pages)
    report: list[str] = []
    if ARCHIVE not in pages:
        pages[ARCHIVE] = archive_skeleton(today)
        report.append(f"封存頁不存在，已建立 {ARCHIVE}")
    arch = pages[ARCHIVE]
    relinks: list[tuple[str, str]] = []
    aged_follow: list[str] = []

    for sub, title in SUBPAGES.items():
        name = slug(sub)
        text = pages[name]
        m = UPDATED_RE.search(text)
        if not m:
            report.append(f"{name}：讀不到「最後更新」，判讀沒有基準日可比")
            continue
        cutoff = (date.fromisoformat(m.group(1)) - timedelta(days=KEEP_DAYS)).isoformat()

        # 1. 判讀與各線後續
        moved_blocks: list[str] = []

        def judge(core: str) -> str:
            pre, blocks = split_blocks(core)
            keep_pre, keep, shells = [], [], []
            for line in pre.splitlines():
                fm = FOLLOW_RE.match(line)
                if fm and fm.group(1) < cutoff:
                    aged_follow.append(line)
                else:
                    keep_pre.append(line)
            for b in blocks:
                jm = JUDGE_RE.match(b.split("\n", 1)[0])
                if jm and jm.group(2) < cutoff:
                    moved_blocks.append(b)
                    anchor = b.split("\n", 1)[0][4:].strip()
                    old = f"[[topics/{name}#{anchor}"
                    relinks.append((old, f"[[topics/{ARCHIVE}#{anchor}"))
                    if external_ref(old):
                        shells.append(f"#### {anchor}\n\n這則判讀搬到了 [[topics/{ARCHIVE}#{anchor}]]。")
                        report.append(f"{name}：別的頁還連著「{anchor}」，已留指路殼；改指封存頁後可刪")
                else:
                    keep.append(b)
            pre_text = "\n".join(keep_pre).strip("\n")
            return "\n\n".join(x for x in [pre_text, *keep, *shells] if x)

        text = replace_core(text, H_JUDGE, judge)
        if moved_blocks:
            arch = replace_core(arch, f"## 判讀：{title}", lambda c: prepend(c, "\n\n".join(moved_blocks)))
            report.append(f"{name}：{len(moved_blocks)} 則判讀早於 {cutoff}，搬封存頁")

        # 2. 已結算列
        parts = split_section(text, H_SETTLE)
        if parts:
            rows, extras = split_rows(core_and_rule(parts[1])[0])
            settled = [r for r in rows if verdict_of(r) != "⏳"]
            pending = [r for r in rows if verdict_of(r) == "⏳"]
            if settled or extras:
                def add_rows(core: str) -> str:
                    lines = core.split("\n")
                    at = next((i for i, ln in enumerate(lines) if ln.startswith("|---")), None)
                    if at is None:
                        lines, at = SETTLE_HEADER.split("\n") + ([""] + lines if core else []), 1
                    lines[at + 1:at + 1] = settled
                    return "\n".join(lines).rstrip("\n") + ("\n\n" + "\n\n".join(extras) if extras else "")
                arch = replace_core(arch, f"### 結算：{title}", add_rows)
                report.append(f"{name}：{len(settled)} 列已結算、{len(extras)} 段結算細節，搬封存頁")
            text = replace_core(text, H_SETTLE, lambda c: "\n".join(["@@合計句@@", "", SETTLE_HEADER, *pending]))
            pages[ARCHIVE], pages[name] = arch, text
            text = text.replace("@@合計句@@", summary_line(title, settle_counts(pages)[sub]))

        # 3. 已結案里程碑
        closed: list[str] = []

        def miles(core: str) -> str:
            pre, items = split_items(core)
            closed.extend(i for i in items if is_closed(i))
            return "\n\n".join(x for x in [pre, "\n".join(i for i in items if not is_closed(i))] if x)

        if split_section(text, H_MILES):
            text = replace_core(text, H_MILES, miles)
        if closed:
            arch = replace_core(arch, f"### 里程碑：{title}", lambda c: "\n".join(x for x in ["\n".join(closed), c] if x))
            report.append(f"{name}：{len(closed)} 條里程碑已結案，搬封存頁")
        pages[name] = text

    if aged_follow:
        arch = replace_core(arch, A_FOLLOW, lambda c: "\n".join(x for x in ["\n".join(sorted(aged_follow, reverse=True)), c] if x))
        report.append(f"各線後續 {len(aged_follow)} 行過期，搬封存頁")
    if report and UPDATED_RE.search(arch):
        arch = UPDATED_RE.sub(f"**最後更新：** {today}", arch, count=1)
    pages[ARCHIVE] = arch

    # 4. 連結改指、合計表重算
    for name in list(pages):
        for old, new in relinks:
            pages[name] = pages[name].replace(old, new)
    if MOTHER in pages:
        counts = settle_counts(pages)
        new_mother = rewrite_totals(pages[MOTHER], counts)
        if new_mother != pages[MOTHER]:
            report.append(f"{MOTHER}：回顧結算合計表與實際列數不符，已重算")
            pages[MOTHER] = new_mother
        for sub, c in counts.items():
            if c["?"]:
                report.append(f"{slug(sub)}：{c['?']} 列結算的對錯欄認不出記號（要以 ⏳／✅／❌／～／— 開頭）")
    return pages, report


# ── 讀寫 ──────────────────────────────────────────────────────────────────

def load(topics: Path = TOPICS) -> dict[str, str]:
    names = [MOTHER, *(slug(s) for s in SUBPAGES), ARCHIVE, LESSONS]
    return {n: (topics / f"{n}.md").read_text(encoding="utf-8") for n in names if (topics / f"{n}.md").exists()}


def make_external_ref(wiki: Path, family: set[str]):
    others = [f.read_text(encoding="utf-8") for f in wiki.rglob("*.md") if f.stem not in family]
    return lambda old: any(old in t for t in others)


def check(topics: Path = TOPICS, today: str | None = None) -> tuple[bool, list[str]]:
    """有東西該搬而沒搬、或合計數字對不上 → (False, 原因)。不寫檔。"""
    pages = load(topics)
    missing = [n for n in (MOTHER, *(slug(s) for s in SUBPAGES)) if n not in pages]
    if missing:
        return False, [f"找不到頁面：{'、'.join(missing)}"]
    new, report = run(pages, today or date.today().isoformat())
    if not report and new != pages:
        report.append("子頁的結算合計句與實際列數不符")
    return not report, report


def main(argv: list[str]) -> int:
    apply = "--apply" in argv
    today = date.today().isoformat()
    pages = load()
    new, report = run(pages, today, make_external_ref(ROOT / "wiki", set(pages) | {ARCHIVE}))
    changed = [n for n in new if new[n] != pages.get(n)]
    for line in report:
        print(f"  {'↪' if apply else '❌'} {line}")
    if apply:
        for n in changed:
            (TOPICS / f"{n}.md").write_text(new[n], encoding="utf-8", newline="\n")
        print(f"OK: market_archive — 已改寫 {len(changed)} 頁" + (f"（{'、'.join(changed)}）" if changed else ""))
        return 0
    if changed:
        print(f"FAIL: market_archive — {len(changed)} 頁有該搬而沒搬的內容，跑 python scripts/market_archive.py --apply")
        return 1
    print(f"OK: market_archive — 子頁判讀都在 {KEEP_DAYS} 天內，結算表只剩待結算列，里程碑只剩未結案")
    return 0


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main(sys.argv[1:]))
