"""Claude 產品更新公告（claude.com/changelog）——有 RSS，一則公告一件事。

為什麼要有這個來源（2026-12-17）：
`/buddy` 限時回歸的使用條件「終端機需 v2.1.347 以上、要開全螢幕模式」只寫在
code.claude.com/docs/en/buddy。那一頁不在 llms.txt 也不在 sitemap.xml，Claude Code 的
CHANGELOG（2.1.347～2.1.351）也沒提——唯一指向它的地方是這則公告的「Related links」。
既有 14 個來源沒有一個讀這個公告頁，所以公告本身靠 Help Center release notes 撿到，
說明頁則完全看不到。

做兩件事：
1. 逐則公告出一筆，內文取公告頁本身（RSS 只有標題與連結）。
2. 順著公告的 Related links 讀官方說明頁，把條列（需求、限制）列進摘要——
   條件寫在說明頁而不是公告裡，是這類公告的常態，不跟著讀就等於只抓到標題。
"""
import html as _html
import logging
import re
from datetime import datetime, timedelta, timezone

import feedparser
import requests

from news_aggregator import emitted_cache
from news_aggregator.config import REQUEST_TIMEOUT
from news_aggregator.sources.base import BaseSource, FeedItem, outline_summary, parse_feed_time, prose_summary

logger = logging.getLogger(__name__)

CHANGELOG_RSS = "https://claude.com/changelog/rss.xml"
_UA = {"User-Agent": "Mozilla/5.0 (compatible; ClaudeNewsBot/1.0)"}
# 只跟官方文件網域：公告也會連到合作夥伴或行銷頁，那些不是「使用條件」的出處
_DOC_HOSTS = ("code.claude.com/docs/", "platform.claude.com/docs/", "docs.claude.com/",
              "support.claude.com/", "claude.com/docs/")
# 官方一天發十則以上公告是常態（2026-12-15 當天 9 則、72 小時 20 則以上），
# 共用的每來源 20 則名額會把後半天切掉，而被切掉的下一班不一定還在回看時窗內。
MAX_ENTRIES = 60
# 回看 10 天，不跟每日的回看時窗（約一天）走：漏一班、或這個來源剛上線時，前幾天的公告
# 照樣補得回來。已經出過的靠 emitted cache 擋（14 天才過期，比這個窗長），不會重複出；
# 已出過的連公告頁都不再抓，所以平常一班只多抓當天那幾則。
WINDOW_DAYS = 10
MAX_RELATED_DOCS = 3
MAX_DOC_BULLETS = 20
BODY_CHARS = 600

_SCRIPT_RE = re.compile(r"<(script|style)\b.*?</\1>", re.S)
_ARTICLE_RE = re.compile(r"<article\b.*?</article>", re.S)
_RELATED_RE = re.compile(r"Related links</dt>\s*<dd\b[^>]*>(.*?)</dd>", re.S)
_HREF_RE = re.compile(r'href="(https?://[^"#]+)')
_META_DESC_RE = re.compile(r'<meta name="description" content="([^"]*)"')
_TAG_RE = re.compile(r"<[^>]+>")
_MD_BULLET_RE = re.compile(r"^\s{0,3}(?:[-*+]|\d+\.)\s+(.*\S)\s*$")
_MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]*\)")


def _text(fragment: str) -> str:
    return re.sub(r"\s+", " ", _html.unescape(_TAG_RE.sub(" ", fragment))).strip()


def parse_entry_page(page_html: str) -> tuple[str, list[str]]:
    """公告頁 → (內文, 官方說明頁連結)。

    公告頁底下還列了其他公告的卡片（也是 <article>），所以內文只取第一個 <article>
    加上 meta description；連結只取「Related links」那一格，不掃整頁。
    """
    clean = _SCRIPT_RE.sub("", page_html)
    desc = _META_DESC_RE.search(clean)
    first = _ARTICLE_RE.search(clean)
    parts = [_html.unescape(desc.group(1)).strip() if desc else "", _text(first.group(0)) if first else ""]
    body = " ".join(p for p in dict.fromkeys(parts) if p)
    related = _RELATED_RE.search(clean)
    links = []
    for href in _HREF_RE.findall(related.group(1) if related else ""):
        if any(h in href for h in _DOC_HOSTS) and href not in links:
            links.append(href)
    return body, links


def doc_bullets(markdown: str) -> list[str]:
    """說明頁（markdown）→ 條列項。需求與限制在官方說明頁幾乎都是條列。"""
    out = []
    for line in markdown.splitlines():
        m = _MD_BULLET_RE.match(line)
        if not m:
            continue
        item = _MD_LINK_RE.sub(r"\1", m.group(1)).replace("**", "").replace("`", "")
        if len(item) >= 12:           # 過短的多半是導覽連結
            out.append(item)
    return out


def _doc_url(url: str) -> str:
    # code.claude.com 的文件每頁都有 .md 版，比 HTML 乾淨得多
    if "code.claude.com/docs/" in url and not url.endswith(".md"):
        return url.rstrip("/") + ".md"
    return url


def build_summary(body: str, docs: list[tuple[str, list[str]]]) -> str:
    parts = [prose_summary(body, BODY_CHARS)] if body else []
    for url, bullets in docs:
        if bullets:
            parts.append(f"說明頁 {url}：{outline_summary(bullets, max_items=MAX_DOC_BULLETS)}")
        else:
            parts.append(f"說明頁 {url}（未能讀出條列，需開原頁）")
    return "｜".join(parts)


class ClaudeChangelog(BaseSource):
    def fetch(self) -> list[FeedItem]:
        try:
            cutoff = datetime.now(tz=timezone.utc) - timedelta(days=WINDOW_DAYS)
            resp = requests.get(CHANGELOG_RSS, headers=_UA, timeout=REQUEST_TIMEOUT)
            resp.raise_for_status()
            feed = feedparser.parse(resp.content)
            if feed.bozo and not feed.entries:
                raise ValueError(f"bozo feed: {feed.bozo_exception}")
        except Exception as e:
            logger.warning("ClaudeChangelog.fetch failed: %s", e)
            return []

        seen = emitted_cache.load_cache()
        items = []
        for entry in feed.entries:
            pub = parse_feed_time(entry)
            if pub and pub < cutoff:
                continue
            url = entry.get("link", "")
            if not url or emitted_cache.cache_key(url) in seen:
                continue
            items.append(FeedItem(
                title=f"[Claude 更新公告] {entry.get('title', '(no title)')}",
                url=url,
                source="Claude Changelog",
                published=pub or datetime.now(tz=timezone.utc),
                score=0,
                summary=self._summary(url),
                category="official",
            ))
            if len(items) >= MAX_ENTRIES:
                # 超過名額只會在補抓長空窗時發生；寫進 log，不靜默
                logger.warning("ClaudeChangelog: 回看時窗內超過 %d 則，其餘未抓", MAX_ENTRIES)
                break
        return items

    def _summary(self, url: str) -> str:
        """單則公告讀不到時回空字串——標題與連結照樣出，不讓一頁失敗拖掉整個來源。"""
        try:
            page = requests.get(url, headers=_UA, timeout=REQUEST_TIMEOUT)
            page.raise_for_status()
            body, links = parse_entry_page(page.text)
        except Exception as e:
            logger.warning("ClaudeChangelog entry fetch failed (%s): %s", url, e)
            return ""
        docs = []
        for link in links[:MAX_RELATED_DOCS]:
            try:
                d = requests.get(_doc_url(link), headers=_UA, timeout=REQUEST_TIMEOUT)
                d.raise_for_status()
                docs.append((link, doc_bullets(d.text)))
            except Exception as e:
                logger.warning("ClaudeChangelog related doc fetch failed (%s): %s", link, e)
                docs.append((link, []))
        return build_summary(body, docs)
