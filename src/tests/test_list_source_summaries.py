"""清單型來源（發行說明、API 更新說明）的摘要不得靜默截掉條目。

2026-12-16 `/buddy is back` 漏報的同類風險：一則裡包很多件事的來源，只留前 200 字
會丟掉後面的事，而下游只讀摘要。契約：每一項都列得出來；超過名額時明寫還有幾項。
"""
import unittest

from news_aggregator.sources import api_docs
from news_aggregator.sources.base import OUTLINE_MAX_ITEMS, outline_summary, prose_summary
from news_aggregator.sources.github_releases import release_body_summary


class TestOutlineSummary(unittest.TestCase):
    def test_every_entry_is_listed(self):
        s = outline_summary([f"第 {i} 件事 " + "x" * 60 for i in range(1, 13)])
        self.assertTrue(s.startswith("共 12 項"))
        for i in range(1, 13):
            self.assertIn(f"第 {i} 件事", s)

    def test_overflow_is_stated_not_dropped_silently(self):
        s = outline_summary([f"item{i}" for i in range(OUTLINE_MAX_ITEMS + 7)])
        self.assertIn(f"共 {OUTLINE_MAX_ITEMS + 7} 項", s)
        self.assertIn("另有 7 項未列，見原頁", s)

    def test_long_entry_is_shortened_with_ellipsis(self):
        s = outline_summary(["a" * 500, "最後一項"])
        self.assertIn("…", s)
        self.assertIn("最後一項", s)
        self.assertLess(len(s), 250)

    def test_empty(self):
        self.assertEqual(outline_summary(["", "  "]), "")

    def test_prose_truncation_says_so(self):
        self.assertEqual(prose_summary("短短的"), "短短的")
        s = prose_summary("字" * 900)
        self.assertIn("內文共 900 字，已截斷", s)


class TestReleaseBody(unittest.TestCase):
    BODY = "## What's changed\r\n\r\n" + "\r\n".join(
        [f"- Fixed thing number {i} that affected a lot of people in some way" for i in range(1, 15)]
        + ["  - nested detail that should not count", "- `/buddy` is back for a limited time"])

    def test_last_bullet_survives(self):
        s = release_body_summary(self.BODY)
        self.assertIn("共 15 項", s)
        self.assertIn("`/buddy` is back", s)
        self.assertNotIn("nested detail", s)

    def test_body_without_bullets_falls_back_to_prose(self):
        self.assertEqual(release_body_summary("Just a hotfix."), "Just a hotfix.")
        self.assertIn("已截斷", release_body_summary("word " * 200))


class TestApiNotes(unittest.TestCase):
    def test_each_li_is_an_entry(self):
        ul = "".join(f"<li>We&#x27;ve launched <a href='/x'>feature {i}</a> " + "detail " * 30 + "</li>"
                     for i in range(1, 6))
        s = api_docs._notes_summary(ul)
        self.assertTrue(s.startswith("共 5 項"))
        self.assertIn("We've launched feature 5", s)

    def test_no_li_falls_back(self):
        self.assertEqual(api_docs._notes_summary("<p>plain note</p>"), "plain note")


if __name__ == "__main__":
    unittest.main()
