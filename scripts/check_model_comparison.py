# -*- coding: utf-8 -*-
"""check_model_comparison.py — 模型比較頁不得建議選型表以外的模型。

2026-12-22 編輯部檢討：新模型發布隔天，wiki/topics/model-comparison.md 的情境推薦仍建議
兩代前的 Sonnet、成本表六列沒有一列是現行陣容（沿革見 docs/rules-changelog/reporter-models.md
2026-12-22）。規則早就寫了「換代時整表重判」，只是沒有東西會紅。這道閘把它變成檢查：

- `## 情境推薦` 表「建議」欄出現的每個模型名，都要是 `## 快速選型表` 第一欄的模型；
- `### 換代的實付成本` 表第一欄的每個模型名同上；該格標「非可選項」的列（換代前基準線）放行，至多 1 列。

模型名＝「Fable／Opus／Sonnet／Haiku／Mythos＋版本號」。規則端：
.claude/reporter-rules/models/pages.md E、I 條。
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
    return (not msgs), msgs


def main() -> int:
    ok, msgs = check((ROOT / PAGE).read_text(encoding="utf-8"))
    if msgs:
        print("\n".join(msgs))
    print(f"{'OK' if ok else 'FAIL'}: check_model_comparison — "
          + ("情境推薦與成本表的模型都在快速選型表裡" if ok else f"{len(msgs)} 處建議了選型表以外的模型"))
    return 0 if ok else 1


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main())
