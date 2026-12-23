# -*- coding: utf-8 -*-
"""check_model_comparison.py — 模型比較頁不得建議選型表以外的模型。

2026-12-22 編輯部檢討：新模型發布隔天，wiki/topics/model-comparison.md 的情境推薦仍建議
兩代前的 Sonnet、成本表六列沒有一列是現行陣容（沿革見 docs/rules-changelog/reporter-models.md
2026-12-22）。規則早就寫了「換代時整表重判」，只是沒有東西會紅。這道閘把它變成檢查：

- `## 情境推薦` 表「建議」欄出現的每個模型名，都要是 `## 快速選型表` 第一欄的模型；
- `### 換代的實付成本` 表第一欄的每個模型名同上；該格標「非可選項」的列（換代前基準線）放行，至多 1 列。

- 選型表每一列連到的模型頁，`## 現況` 要有兩欄、至多七列的速答表，列名與順序照使用者實際在問的
  （會怎麼吃額度／拿到的是不是它／怎麼確認與換回來／會擋什麼正當工作／有沒有變笨的回報／
  該不該用、給誰用／模型 ID 與升級會壞什麼；2026-12-23 市調後改版），且最後一列要含選型表
  同一列的 model ID——兩頁的 ID 不得各說各話。
- 比較頁要有 `## 現在到底是哪個模型在跑`：「怎麼確認與換回來」全站只寫在那一節，各模型頁連過去。

模型名＝「Fable／Opus／Sonnet／Haiku／Mythos＋版本號」。規則端：
.claude/reporter-rules/models/pages.md E、I 條與「模型頁通用契約」。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = "wiki/topics/model-comparison.md"
SELECT = "## 快速選型表"
SCENARIO = "## 情境推薦"
COST = "### 換代的實付成本"
BASELINE_MARK = "非可選項"
STATUS = "## 現況"
WHICH = "## 現在到底是哪個模型在跑"
QUICK_ROWS = ("會怎麼吃額度", "拿到的是不是它", "怎麼確認與換回來", "會擋什麼正當工作",
              "有沒有變笨的回報", "該不該用、給誰用", "模型 ID 與升級會壞什麼")
ID_ROW = QUICK_ROWS[-1]
CONFIRM_ROW = "怎麼確認與換回來"
MAX_ROWS = 7
LINK_RE = re.compile(r"\[\[(entities/[^\]|\\#]+)")
ID_RE = re.compile(r"`(claude-[a-z0-9-]+)`")
MODEL_RE = re.compile(r"(Fable|Opus|Sonnet|Haiku|Mythos)\s*(\d+(?:\.\d+)?)")


def models_in(text: str) -> list[str]:
    return [f"{m.group(1)} {m.group(2)}" for m in MODEL_RE.finditer(text)]


def first_table(lines: list[str], heading: str) -> list[list[str]] | None:
    """回傳 heading（前綴比對）之後、下一個標題之前第一張表的資料列（已拆格）；找不到回 None。"""
    try:
        start = next(i for i, ln in enumerate(lines) if ln.startswith(heading))
    except StopIteration:
        return None
    rows: list[list[str]] = []
    for ln in lines[start + 1:]:
        if ln.startswith("#"):
            break
        if ln.lstrip().startswith("|"):
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln.strip().strip("|"))]
            rows.append(cells)
        elif rows:
            break
    if len(rows) < 2:
        return None
    return rows[2:]  # 去表頭與分隔列


def check(text: str) -> tuple[bool, list[str]]:
    lines = text.splitlines()
    msgs: list[str] = []
    select = first_table(lines, SELECT)
    if not select:
        return False, [f"  ❌ 找不到「{SELECT}」的表"]
    allowed = {m for row in select for m in models_in(row[0])}
    if not allowed:
        return False, [f"  ❌ 「{SELECT}」第一欄讀不到任何模型名"]

    scenario = first_table(lines, SCENARIO)
    if scenario is None:
        msgs.append(f"  ❌ 找不到「{SCENARIO}」的表")
    else:
        for row in scenario:
            advice = row[1] if len(row) > 1 else ""
            for m in models_in(advice):
                if m not in allowed:
                    msgs.append(f"  ❌ 情境推薦「{row[0]}」建議了 {m}，它不在快速選型表——換成現行模型，或把它加回選型表")

    cost = first_table(lines, COST)
    if cost is None:
        msgs.append(f"  ❌ 找不到「{COST}」的表")
    else:
        baselines = 0
        for row in cost:
            if BASELINE_MARK in row[0]:
                baselines += 1
                continue
            for m in models_in(row[0]):
                if m not in allowed:
                    msgs.append(f"  ❌ 成本表列了 {m}，它不在快速選型表——換成現行模型，或在該格標「{BASELINE_MARK}」當換代前基準線")
        if baselines > 1:
            msgs.append(f"  ❌ 成本表有 {baselines} 列標「{BASELINE_MARK}」，換代前基準線至多 1 列")
    if not any(ln.strip() == WHICH for ln in lines):
        msgs.append(f"  ❌ 找不到「{WHICH}」這一節——各模型頁的「{CONFIRM_ROW}」都連到它")
    return (not msgs), msgs


def selected_pages(text: str) -> list[tuple[str, str]]:
    """選型表每一列的（模型頁 slug, model ID）；該列沒有連結或沒有 ID 的略過。"""
    out: list[tuple[str, str]] = []
    for row in first_table(text.splitlines(), SELECT) or []:
        link = LINK_RE.search(row[0])
        mid = ID_RE.search(row[1]) if len(row) > 1 else None
        if link and mid:
            out.append((link.group(1), mid.group(1)))
    return out


def check_quick_answers(slug: str, model_id: str, page_text: str) -> list[str]:
    """模型頁 `## 現況` 的速答表：兩欄、七列依序都在、不多於七列，ID 列含選型表的 ID，確認列連到比較頁。"""
    rows = first_table(page_text.splitlines(), STATUS)
    if rows is None:
        return [f"  ❌ {slug}：`{STATUS}` 底下沒有速答表（兩欄：你會問｜答案）"]
    by_q = {r[0]: (r[1] if len(r) > 1 else "") for r in rows}
    msgs = [f"  ❌ {slug}：速答表缺「{q}」這一列" for q in QUICK_ROWS if q not in by_q]
    if not msgs and [r[0] for r in rows if r[0] in QUICK_ROWS] != list(QUICK_ROWS):
        msgs.append(f"  ❌ {slug}：速答表列序不對——照 {'／'.join(QUICK_ROWS)} 排")
    if len(rows) > MAX_ROWS:
        msgs.append(f"  ❌ {slug}：速答表有 {len(rows)} 列，至多 {MAX_ROWS} 列")
    if any(len(r) != 2 for r in rows):
        msgs.append(f"  ❌ {slug}：速答表只能兩欄（你會問｜答案）")
    if ID_ROW in by_q and model_id not in by_q[ID_ROW]:
        msgs.append(f"  ❌ {slug}：速答表「{ID_ROW}」列不含選型表寫的 `{model_id}`——兩頁對齊成同一個值")
    if CONFIRM_ROW in by_q and "model-comparison#" + WHICH[3:] not in by_q[CONFIRM_ROW]:
        msgs.append(f"  ❌ {slug}：「{CONFIRM_ROW}」列要連到 [[topics/model-comparison#{WHICH[3:]}]]，不在各頁重抄")
    return msgs


def main() -> int:
    text = (ROOT / PAGE).read_text(encoding="utf-8")
    ok, msgs = check(text)
    for slug, model_id in selected_pages(text):
        f = ROOT / "wiki" / f"{slug}.md"
        if not f.exists():
            msgs.append(f"  ❌ 選型表連到 {slug}，但沒有這一頁")
            continue
        msgs += check_quick_answers(slug, model_id, f.read_text(encoding="utf-8"))
    ok = ok and not msgs
    if msgs:
        print("\n".join(msgs))
    print(f"{'OK' if ok else 'FAIL'}: check_model_comparison — "
          + ("情境推薦與成本表的模型都在快速選型表裡，各模型頁速答表齊全" if ok
             else f"{len(msgs)} 處要修（選型表以外的模型，或模型頁速答表不齊）"))
    return 0 if ok else 1


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main())
