"""來源「0 則且有抓取錯誤」必須標成失敗，不可顯示成功。

Reddit 自 2026-11-17 起每個請求都被擋，卻連續 26 天顯示 ok=true、count=0；
2026-11-28 的 Google News 全數 503 也一樣。
"""
import logging
import unittest
from unittest import mock

from news_aggregator.main import _FetchErrorCounter, fetch_succeeded
from news_aggregator.sources import google_news


class TestFetchFailureFlag(unittest.TestCase):
    def setUp(self):
        self.counter = _FetchErrorCounter()
        log = logging.getLogger("news_aggregator.sources")
        log.addHandler(self.counter)
        self.addCleanup(log.removeHandler, self.counter)

    def _google(self, get):
        with mock.patch.object(google_news.requests, "get", side_effect=get):
            return google_news.GoogleNews().fetch()

    def test_every_request_blocked_is_a_failure(self):
        items = self._google(RuntimeError("503"))
        errors = self.counter.counts.get(google_news.GoogleNews.__module__, 0)
        self.assertEqual(items, [])
        self.assertGreater(errors, 0)
        self.assertFalse(fetch_succeeded(items, errors))

    def test_quiet_day_is_not_a_failure(self):
        empty = mock.Mock(content=b'<rss version="2.0"><channel><title>x</title></channel></rss>')
        items = self._google(lambda *a, **k: empty)
        errors = self.counter.counts.get(google_news.GoogleNews.__module__, 0)
        self.assertEqual((items, errors), ([], 0))
        self.assertTrue(fetch_succeeded(items, errors))

    def test_partial_failure_with_items_still_counts(self):
        self.assertTrue(fetch_succeeded(["item"], 3))


if __name__ == "__main__":
    unittest.main()
