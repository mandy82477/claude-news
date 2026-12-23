import dataclasses
import html as _html
import logging
import re as _re
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone

import feedparser
import requests

import news_aggregator.config as _cfg
from news_aggregator.config import MAX_ITEMS_PER_SOURCE, REQUEST_TIMEOUT
from news_aggregator.sources.base import BaseSource, FeedItem, parse_feed_time

logger = logging.getLogger(__name__)

QUERIES = [
    "Claude Code",
    "Anthropic AI",
    "Anthropic Claude",
    "Claude API",
    "MCP server Anthropic",
    # 持股讀者要的：股價、財報、估值。公司名加股票用語，避免撈到螞蟻（ant）相關雜訊。
    "Anthropic stock",
    "Anthropic shares earnings",
]


def all_queries() -> list[str]:
    """固定查詢＋從 wiki 現有產品頁長出來的查詢（見 news_aggregator.watch_terms）。
    wiki 讀不到時退回固定查詢，不讓抓料因此失敗。"""
    try:
        from news_aggregator.watch_terms import google_news_queries
        extra = google_news_queries()
    except Exception as e:  # noqa: BLE001
        logger.warning("GoogleNews: 產品線查詢詞讀取失敗，只用固定查詢：%s", e)
        extra = []
    return QUERIES + [q for q in extra if q not in QUERIES]

_URL_RESOLVE_WORKERS = 8
_TAG_RE = _re.compile(r"<[^>]*>|<[^>]*$")  # 含未閉合的半截標籤（截斷後常見）


def _description_summary(raw: str, title: str) -> str:
    """RSS description 剝完 HTML 通常只剩「標題 - 出版者 出版者」——那不是摘要，是標題回聲。
    回聲直接給空字串：enricher 會去抓原文；抓不到（付費牆）就維持空，下游的殼層判定
    （check_classification_log、派工包）才會如實把它標成「無可讀摘要」，而不是拿標題冒充摘要。"""
    vis = _visible_text(raw)
    # 真實形狀：<title> 是「標題 - 出版者」，錨文字只有「標題」，<font> 是出版者——比對要用去掉
    # 「 - 出版者」尾巴的標題核心，不然整個 title 永遠不會出現在 description 裡（2026-09-27 實抓 0/100）。
    core = title.strip().rsplit(" - ", 1)[0].strip()
    if not vis or (core and vis in title):
        return ""
    rest = vis.replace(core, "", 1).strip(" -–—|·") if core else vis
    return "" if len(rest) < 40 else vis


def _visible_text(raw: str) -> str:
    """Google News RSS 的 description 是一段 HTML（<a href=news.google.com…>標題</a> <font>出版者</font>），
    原樣截 200 字元會留下半截 <a href=…> 標籤：既沒有內容，又因為長度 ≥ enricher 的薄摘要門檻而
    永遠不會去抓原文（2026-09-26 實測：當日 29 則 Google News 經 enricher 後 0 則有可用摘要）。
    先剝標籤、解實體、壓空白，留下的只有標題與出版者名，enricher 才會判定為薄而去抓原文。"""
    return _re.sub(r"\s+", " ", _html.unescape(_TAG_RE.sub(" ", raw or ""))).strip()

_URL_RESOLVE_TIMEOUT = 10


def _resolve_google_url(url: str) -> str:
    """Resolve a Google News RSS redirect URL to the actual article URL."""
    if "news.google.com" not in url:
        return url
    try:
        from googlenewsdecoder import new_decoderv1
        result = new_decoderv1(url, interval=0)
        if result.get("status") and result.get("decoded_url"):
            return result["decoded_url"]
    except Exception as e:
        logger.debug("URL resolve failed for %s: %s", url[:60], e)
    return url


def _resolve_items(items: list[FeedItem]) -> list[FeedItem]:
    """Resolve Google News URLs in parallel, fall back to original on failure."""
    def resolve_one(item: FeedItem) -> FeedItem:
        resolved = _resolve_google_url(item.url)
        if resolved != item.url:
            return dataclasses.replace(item, url=resolved)
        return item

    with ThreadPoolExecutor(max_workers=_URL_RESOLVE_WORKERS) as pool:
        return list(pool.map(resolve_one, items))


def _fetch_google_query(query: str, cutoff: datetime) -> list[FeedItem]:
    url = (
        f"https://news.google.com/rss/search"
        f"?q={query.replace(' ', '+')}&hl=en-US&gl=US&ceid=US:en"
    )
    try:
        raw = requests.get(url, headers={"User-Agent": "ClaudeNewsBot/1.0"}, timeout=REQUEST_TIMEOUT)
        raw.raise_for_status()
        feed = feedparser.parse(raw.content)
        if feed.bozo and not feed.entries:
            logger.warning("GoogleNews feed malformed for '%s': %s", query, feed.bozo_exception)
            return []
        result = []
        for entry in feed.entries[:MAX_ITEMS_PER_SOURCE]:
            pub = parse_feed_time(entry)
            if pub and pub < cutoff:
                continue
            source_name = "Google News"
            if hasattr(entry, "source") and hasattr(entry.source, "title"):
                source_name = f"Google News / {entry.source.title}"
            result.append(FeedItem(
                title=entry.get("title", "(no title)"),
                url=entry.get("link", ""),
                source=source_name,
                published=pub or datetime.now(tz=timezone.utc),
                score=0,
                summary=_description_summary(entry.get("summary", ""), entry.get("title", ""))[:200],
                category="media",
            ))
        return result
    except Exception as e:
        logger.warning("GoogleNews query '%s' failed: %s", query, e)
        return []


class GoogleNews(BaseSource):
    def fetch(self) -> list[FeedItem]:
        try:
            cutoff = datetime.now(tz=timezone.utc) - timedelta(hours=_cfg.LOOKBACK_HOURS)
            items: list[FeedItem] = []
            queries = all_queries()
            with ThreadPoolExecutor(max_workers=len(queries)) as pool:
                futures = [pool.submit(_fetch_google_query, q, cutoff) for q in queries]
                for fut in as_completed(futures):
                    items.extend(fut.result())
            resolved = _resolve_items(items)
            ok = sum(1 for a, b in zip(items, resolved) if a.url != b.url)
            logger.info("GoogleNews: resolved %d/%d URLs", ok, len(items))
            return resolved
        except Exception as e:
            logger.warning("GoogleNews.fetch failed: %s", e)
            return []
