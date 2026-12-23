# -*- coding: utf-8 -*-
"""安全政策頁檢查：過期的「下一個時點」與「目前結論」流水帳條目要紅。"""
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

import check_safety_pages as csp  # noqa: E402

HEAD = "# 頁\n\n**狀態：** ongoing\n**領域：** 🏛️ 政策/安全\n**最後更新：** 2026-12-22\n\n"
TABLE = "## 現在有哪幾條線在動\n\n| 線 | 狀態 | 下一個時點 | 來源 |\n|---|---|---|---|\n"


def _page(body: str) -> list[str]:
    return csp.check_text("wiki/topics/x.md", HEAD + body)


class TestNextDate(unittest.TestCase):
    def test_past_date_fails(self):
        fails = _page(TABLE + "| A | 進行中 | 2026-11-03（寄信客戶） | 官方 |\n")
        self.assertEqual(len(fails), 1)
        self.assertIn("早於本頁最後更新", fails[0])

    def test_past_month_fails(self):
        self.assertEqual(len(_page(TABLE + "| A | 進行中 | 2026-10（估十月底） | 官方 |\n")), 1)

    def test_future_same_day_and_no_schedule_pass(self):
        rows = ("| A | 提案 | 2027-01-15（聽證） | 官方 |\n"
                "| B | 提案 | 2026-12-22 | 官方 |\n"
                "| C | 提案 | 2026-12（月底前） | 官方 |\n"
                "| D | 觀察 | 無時程（11-03 擴大一事查證 2026-11-07） | 官方 |\n")
        self.assertEqual(_page(TABLE + rows), [])

    def test_neither_date_nor_no_schedule_fails(self):
        fails = _page(TABLE + "| A | 觀察 | 何時開庭？ | 媒體 |\n")
        self.assertEqual(len(fails), 1)
        self.assertIn("不是日期也不是", fails[0])

    def test_tables_without_the_column_ignored(self):
        self.assertEqual(_page("## 表\n\n| 人 | 日期 |\n|---|---|\n| A | 2026-01-01 |\n"), [])


class TestConclusionLedger(unittest.TestCase):
    def test_dated_new_or_upgrade_fails(self):
        body = "## 目前結論\n\n- **還開著的**：甲、乙。\n- **12-08 新增**：某報導。\n- **2026-12-03 升級**：數字確認。\n"
        self.assertEqual(len(_page(body)), 2)

    def test_dates_inside_category_pass(self):
        body = "## 目前結論\n\n- **還開著的**：甲（12-08 新增一例）。\n- **2026-12-11，官方更新風險評估**：上修。\n"
        self.assertEqual(_page(body), [])

    def test_only_conclusion_section_checked(self):
        body = "## 目前結論\n\n- **甲**：乙。\n\n## 技術彙整\n\n- **12-08 新增**：事件流可以這樣寫。\n"
        self.assertEqual(_page(body), [])


class TestScope(unittest.TestCase):
    def test_only_safety_domain_non_archive_pages(self):
        d = Path(tempfile.mkdtemp())
        (d / "wiki" / "topics").mkdir(parents=True)
        (d / "wiki" / "entities").mkdir()
        bad = "## 目前結論\n\n- **12-08 新增**：x。\n"
        (d / "wiki" / "topics" / "a.md").write_text(HEAD + bad, encoding="utf-8")
        (d / "wiki" / "topics" / "a-archive.md").write_text(HEAD + bad, encoding="utf-8")
        (d / "wiki" / "topics" / "b.md").write_text(HEAD.replace("🏛️ 政策/安全", "💰 商業") + bad, encoding="utf-8")
        n, fails = csp.check(d / "wiki")
        self.assertEqual(n, 1)
        self.assertEqual(len(fails), 1)
        self.assertIn("wiki/topics/a.md", fails[0])

    def test_repo_is_green(self):
        _, fails = csp.check(REPO / "wiki")
        self.assertEqual(fails, [])


if __name__ == "__main__":
    unittest.main()
