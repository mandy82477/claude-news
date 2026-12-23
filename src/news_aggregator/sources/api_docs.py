"""Claude API / Platform release notes — server-rendered changelog page.

platform.claude.com/docs/en/release-notes/overview has no RSS feed, but the HTML is
server-rendered: each day's changes live under an ``id="month-day-year"`` <h3>
anchor followed by a <ul>; each <li> carries its own id and data-note-title.
(The page lived at docs.claude.com/en/release-notes/api until it moved.)

Note: docs.claude.com/en/release-notes/claude-code redirects to the
claude-code GitHub CHANGELOG.md, which is already covered by
GitHubReleases (via the Releases API) — scraping the GitHub markdown
render here would be redundant and more fragile, so only the API/platform
release notes page is scraped.
"""
import logging
import re
from datetime import datetime, timedelta, timezone

import requests

import news_aggregator.config as _cfg
from news_aggregator.config import REQUEST_TIMEOUT
from news_aggregator.sources.base import BaseSource, FeedItem, outline_summary, prose_summary

logger = logging.getLogger(__name__)

RELEASE_NOTES_URL = "https://platform.claude.com/docs/en/release-notes/overview"
_TAG_RE = re.compile(r"<[^>]+>")
# 每天一個 `<h3 id="december-18-2026">December 18, 2026</h3>`，其後到下一個 <h3> 為止是當天的
# <ul>；每則 <li id="..." data-note-title="..."> 自帶錨點與標題。舊站（docs.claude.com）的
# <h3> 內還包一層 <div>，兩種都吃。
_DAY_RE = re.compile(
    r'<h3[^>]*\bid="([a-z0-9-]+-20\d\d)"[^>]*>(?:(?!</h3>).)*?([A-Z][a-z]+ \d{1,2}, 20\d\d)(?:(?!</h3>).)*?</h3>'
    r"(.*?)(?=<h3\b|\Z)",
    re.S,
)
_NOTE_RE = re.compile(
    r'<li\b(?=[^>]*\bid="([^"]+)")(?=[^>]*\bdata-note-title="([^"]*)")[^>]*>(.*?)(?=<li\b[^>]*\bdata-note-title=|\Z)',
    re.S,
)


_LI_RE = re.compile(r"<li\b[^>]*>(.*?)(?=<li\b|</ul>|\Z)", re.S)


def _notes_summary(ul_html: str) -> str:
    """一天的更新說明 → 摘要。逐項列出每個 <li>（同一天公告多件事時，只留前 200 字會漏掉後面的）。"""
    entries = [_strip_html(li) for li in _LI_RE.findall(ul_html)]
    entries = [e for e in entries if e]
    return outline_summary(entries) if entries else prose_summary(_strip_html(ul_html))


def _strip_html(fragment: str) -> str:
    text = _TAG_RE.sub(" ", fragment)
    text = text.replace("&#x27;", "'").replace("&quot;", '"').replace("&amp;", "&").replace("&#39;", "'")
    return re.sub(r"\s+", " ", text).strip()


class ApiDocs(BaseSource):
    def fetch(self) -> list[FeedItem]:
        try:
            cutoff = datetime.now(tz=timezone.utc) - timedelta(hours=_cfg.LOOKBACK_HOURS)
            resp = requests.get(
                RELEASE_NOTES_URL,
                headers={"User-Agent": "ClaudeNewsBot/1.0"},
                timeout=REQUEST_TIMEOUT,
            )
            resp.raise_for_status()
            html = resp.text

            items = []
            days = _DAY_RE.findall(html)
            if not days:
                # 抓得到頁面卻一段都解析不出來＝頁面搬家或改版。記成抓取錯誤，讓 main 把來源標為失敗；
                # 否則會像 2026-08 到 2026-12 那樣每天「正常、0 則」而沒人發現。
                logger.warning("ApiDocs: 頁面抓到 %d 字卻解析不出任何日期段落，疑似搬家或改版", len(html))
                return []
            for anchor, date_str, body in days:
                try:
                    day = datetime.strptime(date_str, "%B %d, %Y").replace(tzinfo=timezone.utc)
                except ValueError:
                    continue
                # 條目只有日期沒有時刻：比「當日結束」而不是 00:00，否則發布當天還沒上線、
                # 隔天 cutoff 又已越過它的 00:00，永遠抓不到。
                if day + timedelta(hours=23, minutes=59, seconds=59) < cutoff:
                    continue
                notes = _NOTE_RE.findall(body)
                if not notes:
                    # 舊版面：一天一則，摘要逐項列出
                    notes = [(anchor, f"{date_str} 異動", body)]
                    summaries = [_notes_summary(body)]
                else:
                    summaries = [prose_summary(_strip_html(b)) for _, _, b in notes]
                for (note_id, title, _), summary in zip(notes, summaries):
                    url = f"{RELEASE_NOTES_URL}#{note_id}"
                    items.append(FeedItem(
                        title=f"[API Docs] {_strip_html(title)}",
                        url=url,
                        # `_normalize_url` 會去掉 fragment；dedup_key 原樣使用，保住每則的錨點。
                        dedup_key=url,
                        source="Claude API Release Notes",
                        published=day,
                        score=0,
                        summary=summary,
                        category="official",
                    ))
            return items
        except Exception as e:
            logger.warning("ApiDocs.fetch failed: %s", e)
            return []
