"""scripts/attribution_sample.py 的確定性單元測試（不讀真實 data/，全部用暫存帳檔）。"""
import contextlib
import datetime as dt
import io
import json
import tempfile
import unittest
from pathlib import Path

from tests._helpers import load_script_module

mod = load_script_module("attribution_sample")
TODAY = dt.date(2026, 12, 27)


def row(url, page, days_ago=1, title="Some title"):
    return {"date": (TODAY - dt.timedelta(days=days_ago)).isoformat(), "source": "x", "category": "商業",
            "page": page, "item_url": url, "item_title": title}


def spread(url, n_pages, **kw):
    return [row(url, f"topics/p{i}", **kw) for i in range(n_pages)]


def filler(n=30):
    return [row(f"https://ex.com/f{i}", "topics/f", days_ago=30, title=f"filler-{i}") for i in range(n)]


def multi_urls(rows, days=14, min_pages=2):
    return [c["url"] for c in mod.multi_page_group(rows, TODAY, days, min_pages)[0]]


class TestMultiPageGroup(unittest.TestCase):
    def test_needs_two_distinct_pages(self):
        rows = spread("https://ex.com/two", 2) + [row("https://ex.com/one", "topics/a"),
                                                  row("https://ex.com/one", "topics/a", days_ago=2)]
        self.assertEqual(multi_urls(rows), ["https://ex.com/two"])

    def test_window_edges_and_future_rows(self):
        rows = (spread("https://ex.com/d14", 2, days_ago=14) + spread("https://ex.com/d15", 2, days_ago=15)
                + spread("https://ex.com/future", 2, days_ago=-1))
        self.assertEqual(multi_urls(rows), ["https://ex.com/d14"])

    def test_page_outside_window_does_not_count(self):
        rows = [row("https://ex.com/a", "topics/a"), row("https://ex.com/a", "topics/b", days_ago=20)]
        self.assertEqual(multi_urls(rows), [])

    def test_standing_by_pattern(self):
        for url in ("https://claude.com/pricing",
                    "https://support.claude.com/en/articles/12138966-release-notes",
                    "https://code.claude.com/docs/llms.txt",
                    "https://code.claude.com/docs/en/overview",
                    "https://github.com/anthropics/claude-code",
                    "https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md"):
            self.assertEqual(multi_urls(spread(url, 3)), [], url)

    def test_single_entry_pages_are_not_standing(self):
        for url in ("https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6",
                    "https://github.com/anthropics/claude-code/releases/tag/v2.1.347",
                    "https://news.google.com/rss/articles/CBMi?oc=5"):
            self.assertEqual(multi_urls(spread(url, 2)), [url])

    def test_standing_by_distinct_dates(self):
        def with_dates(url, n):  # 窗內落 2 頁，其餘日期在窗外
            return spread(url, 2) + [row(url, "topics/p0", days_ago=20 + i) for i in range(n - 1)]
        n = mod.STANDING_MIN_DATES
        rows = with_dates("https://ex.com/often", n) + with_dates("https://ex.com/seldom", n - 1)
        self.assertEqual(multi_urls(rows), ["https://ex.com/seldom"])

    def test_order_quantity_then_pages_then_recency(self):
        rows = (spread("https://ex.com/plain-old", 2, days_ago=5) + spread("https://ex.com/plain-new", 2)
                + spread("https://ex.com/money", 2, days_ago=9, title="Raises $30 billion")
                + spread("https://ex.com/three", 3, days_ago=9))
        self.assertEqual(multi_urls(rows), ["https://ex.com/money", "https://ex.com/three",
                                            "https://ex.com/plain-new", "https://ex.com/plain-old"])

    def test_first_party_ranks_last_but_stays(self):
        official = ["https://claude.com/changelog/x", "https://www.anthropic.com/news/x",
                    "https://code.claude.com/docs/en/hooks", "https://claude.ai/x",
                    "https://github.com/anthropics/claude-code/issues/1"]
        rows = [r for u in official for r in spread(u, 5, title="Raises $30 billion")]
        rows += spread("https://ex.com/anthropic.com", 2) + spread("https://notclaude.com/x", 2)
        got = multi_urls(rows)
        self.assertEqual(set(got[:2]), {"https://ex.com/anthropic.com", "https://notclaude.com/x"})
        self.assertEqual(set(got[2:]), set(official))

    def test_quantity_words(self):
        for t in ("relies on Amazon for nearly half its sales", "Revenue to double", "營收近半", "占七成", "上億用戶"):
            self.assertTrue(mod.has_quantity(t), t)
        for t in ("Anthropic 完成收購", "成為首選", "Behalf of users", "Doubled down"):
            self.assertFalse(mod.has_quantity(t), t)

    def test_quantity_ignores_versions(self):
        for t in ("營收占比 47%", "stock jumps 4.5%", "$2.5 billion deal", "Down 11 in 2 Days", "快 3.5 倍"):
            self.assertTrue(mod.has_quantity(t), t)
        for t in ("Claude Opus 5.6 and Sonnet 5.6", "[claude-code] v2.1.352", "issue #48407", "Outlook for 2027"):
            self.assertFalse(mod.has_quantity(t), t)


class TestCli(unittest.TestCase):
    def run_cli(self, rows, *extra):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "a.jsonl"
            f.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
            before = f.read_bytes()
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(mod.main(["--file", str(f), "--today", TODAY.isoformat(), *extra]), 0)
            self.assertEqual(f.read_bytes(), before)
            self.assertEqual([p.name for p in Path(d).iterdir()], ["a.jsonl"])
        return out.getvalue()

    def test_multi_capped_at_three(self):
        rows = filler() + [r for i in range(5) for r in spread(f"https://ex.com/m{i}", 2)]
        self.assertIn("多頁組 3 筆／隨機組 2 筆", self.run_cli(rows))

    def test_random_fills_up_to_total(self):
        self.assertIn("多頁組 1 筆／隨機組 4 筆", self.run_cli(filler() + spread("https://ex.com/m", 2)))
        self.assertIn("多頁組 0 筆／隨機組 5 筆", self.run_cli(filler()))

    def test_random_window_is_sixty_days_and_excludes_multi(self):
        rows = (spread("https://ex.com/m", 2) + [row("https://ex.com/in", "topics/a", days_ago=60),
                                                 row("https://ex.com/out", "topics/a", days_ago=61)])
        out = self.run_cli(rows)
        self.assertIn("多頁組 1 筆／隨機組 1 筆", out)
        self.assertIn("https://ex.com/in", out)

    def test_seed_reproducible(self):
        rows = filler()
        self.assertEqual(self.run_cli(rows), self.run_cli(list(reversed(rows))))
        self.assertEqual(self.run_cli(rows), self.run_cli(rows, "--seed", TODAY.isoformat()))
        self.assertNotEqual(self.run_cli(rows, "--seed", "a").split("##", 1)[1],
                            self.run_cli(rows, "--seed", "b").split("##", 1)[1])

    def test_bad_line_reports_line_number(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "a.jsonl"
            f.write_text(json.dumps(row("https://ex.com/a", "topics/a")) + "\n{broken\n", encoding="utf-8")
            with self.assertRaisesRegex(SystemExit, "第 2 行"):
                mod.main(["--file", str(f)])


if __name__ == "__main__":
    unittest.main()
