"""Claude 更新公告來源：公告內文＋順著 Related links 讀官方說明頁的條列。

固定樣本是 2026-12-15「/buddy is back」公告頁與它連到的說明頁（2026-12-17 擷取）。
這一則就是本來源存在的理由：版本條件只寫在說明頁，而說明頁不在任何索引裡。
"""
import unittest
from datetime import datetime, timezone
from unittest import mock

from tests._helpers import FIXTURES_DIR
from news_aggregator.sources import claude_changelog as cc

FX = FIXTURES_DIR / "claude_changelog"
ENTRY = (FX / "entry_buddy.html").read_text(encoding="utf-8")
DOC = (FX / "buddy.md").read_text(encoding="utf-8")


class TestParseEntryPage(unittest.TestCase):
    def test_body_is_this_entry_not_the_other_cards(self):
        body, _ = cc.parse_entry_page(ENTRY)
        self.assertIn("Now hatching on Pro, Max, and Ultra accounts through Jan 3", body)
        self.assertIn("type /buddy in Claude Code", body)
        self.assertNotIn("Salesforce", body)   # 頁面下方別則公告的卡片

    def test_related_links_are_official_docs_only(self):
        _, links = cc.parse_entry_page(ENTRY)
        self.assertEqual(links, ["https://code.claude.com/docs/en/buddy"])

    def test_page_without_related_links(self):
        body, links = cc.parse_entry_page('<meta name="description" content="Hi &amp; bye"/><article><p>Text</p></article>')
        self.assertEqual((body, links), ("Hi & bye Text", []))

    def test_non_doc_hosts_are_not_followed(self):
        html = ('<article>x</article><dt>Related links</dt><dd><a href="https://partner.example.com/a">P</a>'
                '<a href="https://support.claude.com/en/articles/1-x">Help</a></dd>')
        self.assertEqual(cc.parse_entry_page(html)[1], ["https://support.claude.com/en/articles/1-x"])


class TestDocBullets(unittest.TestCase):
    def test_requirements_are_captured(self):
        text = "｜".join(cc.doc_bullets(DOC))
        self.assertIn("Terminal version: use Claude Code v2.1.347 or later", text)
        self.assertIn("fullscreen mode", text)
        self.assertIn("DISABLE_TELEMETRY", text)
        self.assertNotIn("](", text)            # markdown 連結已攤平成文字

    def test_code_docs_are_fetched_as_markdown(self):
        self.assertEqual(cc._doc_url("https://code.claude.com/docs/en/buddy"),
                         "https://code.claude.com/docs/en/buddy.md")
        self.assertEqual(cc._doc_url("https://support.claude.com/en/articles/1-x"),
                         "https://support.claude.com/en/articles/1-x")


class TestBuildSummary(unittest.TestCase):
    def test_summary_carries_the_version_requirement(self):
        body, links = cc.parse_entry_page(ENTRY)
        s = cc.build_summary(body, [(links[0], cc.doc_bullets(DOC))])
        self.assertIn("v2.1.347", s)
        self.assertIn("說明頁 https://code.claude.com/docs/en/buddy：共", s)

    def test_unreadable_doc_is_named_not_dropped(self):
        s = cc.build_summary("內文", [("https://code.claude.com/docs/en/x", [])])
        self.assertIn("未能讀出條列，需開原頁", s)


def _resp(text="", content=b"", status=200):
    r = mock.Mock(text=text, content=content, status_code=status)
    r.raise_for_status = mock.Mock(side_effect=None if status < 400 else Exception(f"HTTP {status}"))
    return r


RSS = b"""<?xml version="1.0"?><rss version="2.0"><channel><title>Claude changelog</title>
<item><title>/buddy is back</title><link>https://claude.com/changelog/buddy</link>
<pubDate>%s</pubDate></item>
<item><title>Old thing</title><link>https://claude.com/changelog/old</link>
<pubDate>Tue, 01 Jan 2019 00:00:00 GMT</pubDate></item></channel></rss>"""


class TestFetch(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(cc.emitted_cache, "load_cache", return_value={})
        p.start()
        self.addCleanup(p.stop)

    def _rss(self):
        return RSS % datetime.now(tz=timezone.utc).strftime("%a, %d %b %Y %H:%M:%S GMT").encode()

    def test_fetch_follows_doc_and_skips_old_entries(self):
        def get(url, **kw):
            if url.endswith("rss.xml"):
                return _resp(content=self._rss())
            if url.endswith("/changelog/buddy"):
                return _resp(text=ENTRY)
            if url == "https://code.claude.com/docs/en/buddy.md":
                return _resp(text=DOC)
            raise AssertionError(f"unexpected fetch {url}")
        with mock.patch.object(cc.requests, "get", side_effect=get):
            items = cc.ClaudeChangelog().fetch()
        self.assertEqual([i.title for i in items], ["[Claude 更新公告] /buddy is back"])
        self.assertEqual((items[0].source, items[0].category), ("Claude Changelog", "official"))
        self.assertIn("v2.1.347", items[0].summary)

    def test_entries_from_missed_days_are_still_picked_up(self):
        """回看窗是 10 天，不是每日的一天——漏班或來源剛上線時前幾天的公告要補得回來。"""
        from datetime import timedelta
        old = (datetime.now(tz=timezone.utc) - timedelta(days=6)).strftime("%a, %d %b %Y %H:%M:%S GMT")
        rss = RSS % old.encode()
        def get(url, **kw):
            return _resp(content=rss) if url.endswith("rss.xml") else _resp(text="<article>x</article>")
        with mock.patch.object(cc.requests, "get", side_effect=get):
            self.assertEqual(len(cc.ClaudeChangelog().fetch()), 1)

    def test_already_reported_entry_is_not_fetched_again(self):
        calls = []
        def get(url, **kw):
            calls.append(url)
            return _resp(content=self._rss())
        seen = {cc.emitted_cache.cache_key("https://claude.com/changelog/buddy"): {"first_emitted": "2026-12-16"}}
        with mock.patch.object(cc.requests, "get", side_effect=get), \
                mock.patch.object(cc.emitted_cache, "load_cache", return_value=seen):
            self.assertEqual(cc.ClaudeChangelog().fetch(), [])
        self.assertEqual(calls, [cc.CHANGELOG_RSS])

    def test_entry_page_failure_still_reports_the_entry(self):
        def get(url, **kw):
            return _resp(content=self._rss()) if url.endswith("rss.xml") else _resp(status=500)
        with mock.patch.object(cc.requests, "get", side_effect=get), self.assertLogs(cc.logger, "WARNING"):
            items = cc.ClaudeChangelog().fetch()
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].summary, "")

    def test_feed_failure_returns_empty_and_warns(self):
        with mock.patch.object(cc.requests, "get", return_value=_resp(status=503)), \
                self.assertLogs(cc.logger, "WARNING"):
            self.assertEqual(cc.ClaudeChangelog().fetch(), [])


if __name__ == "__main__":
    unittest.main()
