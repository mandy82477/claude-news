# -*- coding: utf-8 -*-
"""check_devpractice_guide.py — 開發實戰手冊不重抄版本新聞。

`wiki/topics/coding-workflow-guide.md` 的第 1–9 段承諾「每段是現在的答案」，但每週把升版、
issue 與定價消息落地進來，三個月就把第 4、6 段養成版本流水帳（單段 12 個版本號；沿革見
docs/rules-changelog/reporter-devpractice.md 2026-12-22）。禁止它的條文沒有程式在查，只能靠人提醒。

這道閘數每段的 Claude Code 版本號（`v2.1.348`、`2.1.352` 都算；`%% %%` 註解不算），
單段超過 MAX_VERSIONS_PER_SECTION 就擋。超過時的做法：把舊的那句縮成讀者語言＋
`[[entities/claude-code-releases]]` 連結，版本事實留在版本頁，不是調高門檻。

第二道閘：症狀句只有一份。手冊「我想問的是⋯⋯」是全站症狀主表，`topics/community-tech-tools`
「我卡在這裡」決策表的每個症狀句都要逐字出現在主表第一欄——兩張表各寫各的，讀者同一個症狀
會在兩頁看到兩種說法（2026-12-23 選材分頁會議裁決）。tools 頁新增或改症狀句時，手冊同批補列。

第三道閘：每段開頭有「先做這幾步」。契約在 `.claude/reporter-rules/devpractice/pages.md`：第 1–9 段
（第 2 段是 2a、2b 各一塊）標題下第一行就是 `**先做這幾步：**`，接一到三條編號列。

Claude Code 升到 2.2 時，VERSION_RE 要跟著改，否則本閘會靜默失效——
`check()` 在全頁一個版本號都數不到時會直接報錯提醒。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = "wiki/topics/coding-workflow-guide.md"

# 門檻依據（2026-12-22 實測）：清理前九段為 6/10/0/15/4/20/0/1/2，清理後 4/1/0/1/4/0/0/1/2。
# 取 5：現況最大值 4 之上留一筆餘裕（一段寫進一個新版本不必先刪舊的），
# 但第 6 筆起就得換掉舊的——清理前被點名的三段（10、15、20）都擋得住。
MAX_VERSIONS_PER_SECTION = 5

VERSION_RE = re.compile(r"(?<![\w.])v?2\.1\.\d+")
SECTION_RE = re.compile(r"^## ([1-9])\. (.+)$")
COMMENT_RE = re.compile(r"%%.*?%%", re.S)


def count_versions(text: str) -> dict[int, tuple[str, int]]:
    """回傳 {段號: (標題, 版本號出現次數)}；只看 `## 1.`–`## 9.`，到下一個 `## ` 為止。"""
    text = COMMENT_RE.sub("", text)
    out: dict[int, tuple[str, int]] = {}
    cur = None
    for line in text.split("\n"):
        if line.startswith("## "):
            m = SECTION_RE.match(line)
            cur = int(m.group(1)) if m else None
            if cur is not None:
                out[cur] = (m.group(2).strip(), 0)
            continue
        if cur is not None:
            title, n = out[cur]
            out[cur] = (title, n + len(VERSION_RE.findall(line)))
    return out


STEPS_MARK = "**先做這幾步：**"
MAX_STEPS = 3
STEP_HEAD_RE = re.compile(r"^(?:## ([13-9])\.|### (2[ab])\.) ")   # 第 2 段拆成 2a、2b
STEP_BLOCKS = ("1", "2a", "2b", "3", "4", "5", "6", "7", "8", "9")


def check_first_steps(text: str) -> list[str]:
    """每段標題下第一個非空行要是 STEPS_MARK，接 1–MAX_STEPS 條編號列；不合的逐段列出。"""
    lines = COMMENT_RE.sub("", text.replace("\r\n", "\n")).split("\n")
    seen, fails = set(), []
    for i, line in enumerate(lines):
        m = STEP_HEAD_RE.match(line)
        if not m:
            continue
        name = m.group(1) or m.group(2)
        seen.add(name)
        rest = [l.strip() for l in lines[i + 1:i + 40] if l.strip()]
        if not rest or rest[0] != STEPS_MARK:
            fails.append(f"  ❌ 第 {name} 段：標題下第一行不是 `{STEPS_MARK}`")
            continue
        n = 0
        while n + 1 < len(rest) and re.match(r"\d+\. ", rest[n + 1]):
            n += 1
        if not 1 <= n <= MAX_STEPS:
            fails.append(f"  ❌ 第 {name} 段：「先做這幾步」有 {n} 條編號列，要 1–{MAX_STEPS} 條")
    fails += [f"  ❌ 第 {b} 段：找不到標題，查不到「先做這幾步」" for b in STEP_BLOCKS if b not in seen]
    return fails


TOOLS = "wiki/topics/community-tech-tools.md"
GUIDE_TABLE_H = "## 我想問的是"
TOOLS_TABLE_H = "## 我卡在這裡"


def first_column(text: str, heading: str) -> list[str] | None:
    """`heading` 開頭的那個 h2 底下，表格第一欄的儲存格（表頭與分隔列不算）；找不到該節回 None。"""
    lines = COMMENT_RE.sub("", text).split("\n")
    start = next((i for i, l in enumerate(lines) if l.startswith(heading)), None)
    if start is None:
        return None
    cells, seen_sep = [], False
    for l in lines[start + 1:]:
        if l.startswith("## "):
            break
        if not l.startswith("|"):
            continue
        first = l.strip().strip("|").split("|")[0].strip()
        if set(first) <= {"-", ":", " "}:
            seen_sep = True
        elif seen_sep and first:
            cells.append(first)
    return cells


def check_symptoms(root: Path = ROOT) -> tuple[bool, list[str]]:
    guide, tools = root / GUIDE, root / TOOLS
    if not guide.exists() or not tools.exists():
        return True, []  # 手冊不在由 check() 報；tools 頁不在時沒有東西可對
    main = first_column(guide.read_text(encoding="utf-8"), GUIDE_TABLE_H)
    spoke = first_column(tools.read_text(encoding="utf-8"), TOOLS_TABLE_H)
    if main is None:
        return False, [f"  ❌ {GUIDE}：找不到 `{GUIDE_TABLE_H}` 症狀主表——節名被改了，同步本腳本"]
    if spoke is None:
        return False, [f"  ❌ {TOOLS}：找不到 `{TOOLS_TABLE_H}` 決策表——節名被改了，同步本腳本"]
    missing = [s for s in spoke if s not in main]
    return not missing, [
        f"  ❌ tools 頁症狀句「{s}」不在手冊「我想問的是⋯⋯」表第一欄——兩邊症狀句要逐字一致，手冊補一列或改成同一句"
        for s in missing
    ]


def check(root: Path = ROOT, limit: int = MAX_VERSIONS_PER_SECTION) -> tuple[bool, list[str]]:
    path = root / GUIDE
    if not path.exists():
        return False, [f"  ❌ {GUIDE} 不存在（改名要同步本腳本的 GUIDE）"]
    text = path.read_text(encoding="utf-8")
    counts = count_versions(text)
    ok, lines = True, []
    missing = [n for n in range(1, 10) if n not in counts]
    if missing:
        ok = False
        lines.append(f"  ❌ {GUIDE}：找不到第 {'、'.join(map(str, missing))} 段的 `## N. ` 標題——段號被改了，本閘數不到")
    if not VERSION_RE.search(COMMENT_RE.sub("", text)):
        ok = False
        lines.append(f"  ❌ {GUIDE}：全頁數不到任何版本號——Claude Code 若已不是 2.1.x，改 VERSION_RE")
    for n, (title, c) in sorted(counts.items()):
        if c > limit:
            ok = False
            lines.append(
                f"  ❌ 第 {n} 段「{title[:20]}」：版本號出現 {c} 次，上限 {limit}——"
                "把舊的縮成一句讀者語言＋[[entities/claude-code-releases]] 連結，版本事實留在版本頁"
            )
    return ok, lines


def main() -> int:
    ok, lines = check()
    ok2, lines2 = check_symptoms()
    steps = check_first_steps((ROOT / GUIDE).read_text(encoding="utf-8")) if (ROOT / GUIDE).exists() else []
    ok, lines = ok and ok2 and not steps, lines + lines2 + steps
    if lines:
        print("\n".join(lines))
    counts = count_versions((ROOT / GUIDE).read_text(encoding="utf-8")) if (ROOT / GUIDE).exists() else {}
    summary = "／".join(str(counts[n][1]) for n in sorted(counts))
    print(f"{'OK' if ok else 'FAIL'}: check_devpractice_guide — 第 1–9 段版本號次數 {summary}（每段上限 {MAX_VERSIONS_PER_SECTION}）；tools 頁症狀句{'皆在' if ok2 else '有不在'}手冊主表；段首步驟{'齊全' if not steps else f'缺 {len(steps)} 處'}")
    return 0 if ok else 1


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main())
