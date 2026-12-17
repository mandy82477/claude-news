import calendar
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class FeedItem:
    title: str
    url: str
    source: str
    published: datetime
    score: int
    summary: str
    category: str  # "official" | "community" | "media"
    source_count: int = 1  # how many independent sources covered this item
    score_unit: str = ""   # what `score` counts: "分" (HN points) | "留言" (comments) | "" (n/a)
    # Non-empty when the item was fetched *for a specific wiki page* rather than by the
    # usual Claude/Anthropic relevance. Holds that page's slug (e.g. "ai-talent-flow").
    # It is the sole exemption key for filter.py's Google News title gate — see
    # sources/topic_watch.py for why the gate would otherwise drop these by design.
    topic: str = ""
    # Overrides the normalized URL as the emitted-cache key. Empty for normal news
    # items, whose URL identifies the story once and for all.
    #
    # Change-detection sources (official docs / skills / release-notes watchers) are
    # different: they re-report *the same stable URL* every time its content changes,
    # and their items carry score=0. Keyed by URL alone, the first change gets emitted
    # and confirmed, and every later change to that page is dropped forever — the
    # score-reignition escape hatch (>=2x and +10) can never fire from 0. That silently
    # killed 8 of 9 watched pages between 2026-08-07 and 2026-08-12, including
    # claude.com/pricing and the support-centre plan/quota articles that
    # `.claude/reporter-rules/commercial/daily.md` names as the authoritative source.
    #
    # Those sources set this to "<url>#<content-hash>", so each distinct change is a
    # distinct cache entry. Old bare-URL entries can never collide with it, so the
    # burned pages heal on their next change — no cache surgery needed.
    dedup_key: str = ""
    # Source labels of the copies merged *into* this item by dedup (own `source`
    # excluded — it is always a contributor). Empty for un-merged items.
    #
    # Dedup keeps one winner and discards the rest, so without this the losing
    # sources vanish from every downstream count. `source_count` says how many
    # covered the story but not which, and the funnel/scorecard credit only the
    # winner's label — so a low-volume source that reliably loses to Hacker News
    # or Google News reads as producing nothing. On 2026-08-15 the Anthropic Blog
    # supplied the day's biggest story (the text-watermark post) and scored
    # gathered 1 → filtered 0 → emitted 0, i.e. a 0% 收錄率 on the scorecard that
    # `/wiki-lint` 6e uses to decide whether to retire a source.
    contributors: tuple[str, ...] = ()


class BaseSource(ABC):
    @abstractmethod
    def fetch(self) -> list[FeedItem]:
        """Return items from the last LOOKBACK_HOURS. Never raise — on failure return []
        **and log a WARNING via the module logger**: main.py marks a source as failed
        when it returns nothing while its module logged warnings."""


def parse_feed_time(entry) -> datetime | None:
    """Parse published/updated time from a feedparser entry."""
    try:
        t = entry.get("published_parsed") or entry.get("updated_parsed")
        if t:
            return datetime.fromtimestamp(calendar.timegm(t), tz=timezone.utc)
    except Exception:
        pass
    return None


# ── 清單型來源的摘要 ─────────────────────────────────────────────────────────
# 一則文章只講一件事，摘要截前 200 字不會少掉事情；發行說明這類「一則裡包很多項」的
# 來源不一樣——截掉後半段等於丟掉幾條新聞，而且下游只讀摘要、不知道後面還有東西
# （2026-12-16 `/buddy is back` 即此類漏報，見 official_docs_watch.MAX_LISTED_DATED）。
# 所以清單型來源一律逐項列出開頭；真的超過名額時明寫還有幾項沒列，讓下游知道要回原頁。
OUTLINE_MAX_ITEMS = 40
OUTLINE_ITEM_CHARS = 140
PROSE_SUMMARY_CHARS = 200


def outline_summary(entries, max_items: int = OUTLINE_MAX_ITEMS, item_chars: int = OUTLINE_ITEM_CHARS) -> str:
    """把多項條目寫成「共 N 項｜1. …｜2. …」；超過名額的項數明寫，不靜默丟棄。"""
    import re as _re
    clean = [_re.sub(r"\s+", " ", e).strip() for e in entries]
    clean = [e for e in clean if e]
    if not clean:
        return ""
    parts = [f"共 {len(clean)} 項"]
    for i, e in enumerate(clean[:max_items], 1):
        parts.append(f"{i}. {e if len(e) <= item_chars else e[:item_chars].rstrip() + '…'}")
    if len(clean) > max_items:
        parts.append(f"另有 {len(clean) - max_items} 項未列，見原頁")
    return "｜".join(parts)


def prose_summary(text: str, limit: int = PROSE_SUMMARY_CHARS) -> str:
    """非清單內文的截斷：截掉時寫明全文長度，不讓下游以為這就是全部。"""
    import re as _re
    flat = _re.sub(r"\s+", " ", text or "").strip()
    if len(flat) <= limit:
        return flat
    return f"{flat[:limit].rstrip()}…（內文共 {len(flat)} 字，已截斷，見原頁）"
