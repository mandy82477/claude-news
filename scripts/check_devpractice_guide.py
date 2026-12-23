# -*- coding: utf-8 -*-
"""check_devpractice_guide.py — 開發實戰手冊不重抄版本新聞。

`wiki/topics/coding-workflow-guide.md` 的第 1–9 段承諾「每段是現在的答案」，但每週把升版、
issue 與定價消息落地進來，三個月就把第 4、6 段養成版本流水帳（單段 12 個版本號；沿革見
docs/rules-changelog/reporter-devpractice.md 2026-12-22）。禁止它的條文沒有程式在查，只能靠人提醒。

這道閘數每段的 Claude Code 版本號（`v2.1.348`、`2.1.352` 都算；`%% %%` 註解不算），
單段超過 MAX_VERSIONS_PER_SECTION 就擋。超過時的做法：把舊的那句縮成讀者語言＋
`[[entities/claude-code-releases]]` 連結，版本事實留在版本頁，不是調高門檻。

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
    if lines:
        print("\n".join(lines))
    counts = count_versions((ROOT / GUIDE).read_text(encoding="utf-8")) if (ROOT / GUIDE).exists() else {}
    summary = "／".join(str(counts[n][1]) for n in sorted(counts))
    print(f"{'OK' if ok else 'FAIL'}: check_devpractice_guide — 第 1–9 段版本號次數 {summary}（每段上限 {MAX_VERSIONS_PER_SECTION}）")
    return 0 if ok else 1


if __name__ == "__main__":
    from console_safe import make_console_safe
    make_console_safe()
    sys.exit(main())
