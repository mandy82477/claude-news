"""
test_callout_single.py — scripts/check_callout_coverage.py 的「人物頁頁頂 callout 至多一則」。

看守的形狀：人物頁更新時沒有覆寫 callout，而是在舊的上面再疊一則——頁頂掛著幾個月前的事。
只管人物頁；別的頁型合法地有「自介＋當日」兩則。
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tests._helpers import load_script_module

cov = load_script_module("check_callout_coverage")

TWO = "> **今日動態**（2026-12-20）\n> 新的。\n\n> **舊事已查實**（2026-08-26，2026-09-20 查證）\n> 舊的。"


def _page(kind: str, callouts: str) -> str:
    return (
        f"# 某頁\n\n**類型：** {kind}\n**狀態：** active\n**領域：** 👤 人物\n\n{callouts}\n\n---\n\n## 現況\n\n"
        "> **正文裡的引述**（2026-09-01）\n> 第一個節標題之後的不算頁頂。\n"
    )


class TestSingleCallout(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.wiki = Path(self._td.name)
        (self.wiki / "entities").mkdir()
        (self.wiki / "topics").mkdir()

    def tearDown(self):
        self._td.cleanup()

    def _write(self, slug: str, text: str):
        (self.wiki / f"{slug}.md").write_text(text, encoding="utf-8")

    def test_person_page_with_one_callout_passes(self):
        self._write("entities/ok", _page("person", "> **今日動態**（2026-12-20）\n> 只有一則。"))
        self.assertEqual(cov.single_callout_problems(self.wiki), ([], 1))

    def test_person_page_with_two_callouts_is_flagged(self):
        self._write("entities/two", _page("person", TWO))
        problems, seen = cov.single_callout_problems(self.wiki)
        self.assertEqual(seen, 1)
        self.assertEqual(len(problems), 1)
        self.assertIn("entities/two", problems[0])
        self.assertIn("2 則", problems[0])

    def test_two_titles_inside_one_quote_block_count_as_two(self):
        self._write("entities/glued", _page("person", "> **甲**（2026-05-19）\n> 一。\n> **乙**（2026-08-02）\n> 二。"))
        self.assertEqual(len(cov.single_callout_problems(self.wiki)[0]), 1)

    def test_pending_marker_block_is_not_a_callout(self):
        self._write("entities/pending", _page(
            "person", "> 🔎 **查無官方**（標 2026-08-10｜查 某詞｜複 2027-01-02）｜某事\n\n> **最新報導**（2026-06-26）\n> 一則。"))
        self.assertEqual(cov.single_callout_problems(self.wiki)[0], [])

    def test_non_person_pages_are_not_checked(self):
        self._write("entities/product", _page("product", TWO))
        self._write("topics/topic", _page("person", TWO))  # topics/ 不看，就算欄位寫錯
        self.assertEqual(cov.single_callout_problems(self.wiki), ([], 0))

    def test_only_limits_to_named_pages(self):
        self._write("entities/two", _page("person", TWO))
        self._write("entities/other", _page("person", TWO))
        problems, seen = cov.single_callout_problems(self.wiki, only={"two"})
        self.assertEqual((len(problems), seen), (1, 1))

    def test_repo_person_pages_are_clean(self):
        problems, seen = cov.single_callout_problems()
        self.assertGreater(seen, 0)
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
