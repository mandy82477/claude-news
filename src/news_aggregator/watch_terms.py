"""產品線關鍵字：從 wiki 自己長出來，不靠人記得更新。

Google News 與 HN 的查詢詞原本是寫死的五、六個（Claude Code、Anthropic…）。產品一多，
標題只寫「Fable 5.2」「Opus 5.6」而不帶 Claude／Anthropic 的報導就抓不到。這裡讀
`wiki/index.md` 裡領域為模型或工具／功能、狀態還在進行的實體頁，取頁名當查詢詞——
wiki 開了新產品頁，隔天的抓料就自動多查它。
"""
from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
INDEX_MD = REPO_ROOT / "wiki" / "index.md"
ENTITIES = REPO_ROOT / "wiki" / "entities"

# 實體表的列：| [[entities/slug]] | 類型 | 領域 | 狀態 | 摘要 |
_ROW_RE = re.compile(r"^\| \[\[entities/([a-z0-9-]+)\]\] \| [^|]* \| ([^|]+?) \| ([^|]+?) \|")
_DOMAINS = ("模型", "工具/功能")
_LIVE = {"ongoing", "active", "monitoring"}
_H1_RE = re.compile(r"^# (.+)$", re.M)
_VERSION_RE = re.compile(r"\b(Fable|Opus|Sonnet|Haiku|Mythos)\s+(\d+(?:\.\d+)?)\b")
# 頁名不是產品名（總覽、封存、事故紀錄）或單字太泛、查了只會進雜訊的，不拿來查
_SKIP_SLUG = re.compile(r"archive|known-issues|releases|experimental|features|incidents|history|comparison")
OR_CHUNK = 5


def _page_title(slug: str) -> str:
    try:
        raw = (ENTITIES / f"{slug}.md").read_text(encoding="utf-8-sig")
    except OSError:
        return ""
    m = _H1_RE.search(raw)
    if not m:
        return ""
    # 「Claude Opus 5.6（次旗艦）」「Claude Duet — 即時協作」→ 取括號、破折號前的名字
    return re.split(r"[（(—–:：｜|]", m.group(1))[0].strip()


def _latest_version_name(title: str) -> str:
    """「Claude Fable 5、5.1 與 5.2」→「Claude Fable 5.2」：一頁含多個版本時取最新的當查詢詞。"""
    m = re.match(r"^(Claude (?:Fable|Opus|Sonnet|Haiku|Mythos))\s+(\d.*)$", title)
    if not m:
        return title
    versions = re.findall(r"\d+(?:\.\d+)?", m.group(2))
    if not versions:
        return title
    latest = max(versions, key=lambda v: tuple(int(x) for x in v.split(".")))
    return f"{m.group(1)} {latest}"


def product_names(index_md: Path = INDEX_MD) -> list[str]:
    """還在進行的模型與產品實體頁的頁名，含「Claude」字樣者才收（避免泛用單字）。"""
    names: list[str] = []
    try:
        lines = index_md.read_text(encoding="utf-8-sig").splitlines()
    except OSError:
        return names
    for line in lines:
        m = _ROW_RE.match(line)
        if not m:
            continue
        slug, domain, status = m.groups()
        if not any(d in domain for d in _DOMAINS) or status not in _LIVE or _SKIP_SLUG.search(slug):
            continue
        title = _latest_version_name(_page_title(slug))
        if title.lower().startswith("claude ") and title not in names and len(title) <= 40:
            names.append(title)
    return names


def google_news_queries(names: list[str] | None = None) -> list[str]:
    """產品名每 OR_CHUNK 個串成一條 OR 查詢（一條查詢一次請求，不讓請求數跟產品數等比例長）。
    「Claude Code」已是固定查詢，不重複。"""
    names = [n for n in (product_names() if names is None else names) if n != "Claude Code"]
    quoted = [f'"{n}"' for n in names]
    return [" OR ".join(quoted[i:i + OR_CHUNK]) for i in range(0, len(quoted), OR_CHUNK)]


def model_version_terms(names: list[str] | None = None) -> list[str]:
    """「Opus 5.6」「Fable 5.2」這種不帶 Claude 的講法——HN 標題常這樣寫。只取帶版本號的模型名。"""
    names = product_names() if names is None else names
    out: list[str] = []
    for n in names:
        m = _VERSION_RE.search(n)
        if m:
            term = f"{m.group(1)} {m.group(2)}"
            if term not in out:
                out.append(term)
    return out
