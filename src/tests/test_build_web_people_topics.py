"""build_web：人物最新一句、牽動哪些事、子頁的已結算判讀。"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import build_web  # noqa: E402


class TestPersonLatest(unittest.TestCase):
    def test_callout_date_wins(self):
        raw = "# A\n\n> **說了什麼**（2026-12-20）\n> 內文\n\n## 歷史記錄\n\n- 2026-12-24：別的\n"
        self.assertEqual(build_web.person_latest(raw, "說了什麼：內文"), {"date": "2026-12-20", "text": "說了什麼：內文", "eventDate": "2026-12-24"})

    def test_history_uses_newest_even_if_ascending(self):
        raw = "# A\n\n## 歷史記錄\n\n- 2026-10-01：舊\n- 2026-12-01：**新**的一條（來源：Google News）\n"
        self.assertEqual(build_web.person_latest(raw, ""), {"date": "2026-12-01", "text": "新的一條", "eventDate": "2026-12-01"})

    def test_event_date_skips_entries_about_someone_else(self):
        """dario-amodei：頁頂 12-14、本人最新 12-19；寫明不是本人的那條不能把日期往後推。"""
        raw = ("# A\n\n> **頁頂**（2026-12-14）\n> 內文\n\n## 歷史記錄\n\n- 2026-12-22：未具名，不得視為本人\n"
               "- 2026-12-19：本人的\n- 2026-12-05：舊\n")
        got = build_web.person_latest(raw, "頁頂：內文")
        self.assertEqual((got["date"], got["eventDate"]), ("2026-12-14", "2026-12-19"))
        older = build_web.person_latest(raw.replace("2026-12-19", "2026-12-01"), "頁頂：內文")
        self.assertEqual(older["eventDate"], "2026-12-14", "歷史較舊時用頁頂日期")

    def test_correction_entry_prints_nothing(self):
        raw = "# A\n\n## 歷史記錄\n\n- 2026-11-08：報導；經確認發言人為他人，與本頁人物無關\n- 2026-06-23：舊\n"
        self.assertIsNone(build_web.person_latest(raw, "報導"))


class TestPersonAffects(unittest.TestCase):
    PAGES = {"ipo": {"id": "ipo", "pageType": "topic", "name": "上市"},
             "fable-5": {"id": "fable-5", "pageType": "entity", "name": "Fable 5"},
             "bob": {"id": "bob", "pageType": "entity", "name": "Bob", "identity": None}}

    def test_shapes(self):
        raw = ("# A\n\n## 相關議題\n\n- [[topics/ipo]] — 直播\n- [[entities/fable-5]]（旗艦）\n"
               "- [[entities/bob]]、[[topics/ipo#時程]] — 一起\n- [[entities/bob]] — 只有人\n- [[topics/ipo]]：冒號\n\n## 歷史記錄\n- [[topics/ipo]] — 不算\n")
        got = build_web.parse_person_affects(raw, self.PAGES)
        self.assertEqual([[l["id"] for l in a["links"]] for a in got], [["ipo"], ["fable-5"], ["ipo"], ["ipo"]])
        self.assertEqual([a["why"] for a in got], ["直播", "旗艦", "一起", "冒號"])
        self.assertEqual(got[2]["links"][0]["anchor"], "時程")

    def test_no_section(self):
        self.assertEqual(build_web.parse_person_affects("# A\n", self.PAGES), [])


class TestMarketSettled(unittest.TestCase):
    ARCHIVE = ("### 結算：甲\n\n| 判讀日 | 線 | 當時判斷 | 催化劑（結算日） | 兩週後 | 對錯 |\n|---|---|---|---|---|---|\n"
               "| 2026-10-01 | a | b | c | d | ✅ |\n| 2026-12-01 | a | b | c | d | ❌ |\n| 2026-11-01 | a | b | c\\|x | d | ～ |\n"
               "\n### 結算：乙\n\n| 2026-12-09 | a | b | c | d | ✅ |\n")

    def test_newest_first_from_linked_section_only(self):
        rows = build_web.parse_market_settled("逐列在 [[topics/market-signals-archive#結算：甲]]。", self.ARCHIVE, n=2)
        self.assertEqual([(r[0], r[5]) for r in rows], [("2026-12-01", "❌"), ("2026-11-01", "～")])
        self.assertEqual(rows[1][3], "c|x")

    def test_missing_link_or_section(self):
        self.assertEqual(build_web.parse_market_settled("沒有連結", self.ARCHIVE), [])
        self.assertEqual(build_web.parse_market_settled("[[topics/market-signals-archive#結算：丙]]", self.ARCHIVE), [])

    def test_live_children_have_rows(self):
        archive = build_web.read_md(build_web.MARKET_ARCHIVE_PAGE)
        for n in ("ipo", "legal", "compute", "customers"):
            with self.subTest(page=n):
                raw = build_web.read_md(ROOT / "wiki" / "topics" / f"market-signals-{n}.md")
                self.assertTrue(build_web.parse_market_settled(raw, archive))


if __name__ == "__main__":
    unittest.main()
