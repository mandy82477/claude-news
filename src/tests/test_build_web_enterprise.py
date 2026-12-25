"""企業工具矩陣：同企業同工具有多列時留日期最新的一筆，不靠列順序。

2026-12-25：表是新的在上，原本逐列覆寫，留下的是舊的那筆（Rubrik 的 Claude Code 顯示 06-09）。
"""
import tempfile
import unittest
from pathlib import Path

from tests._helpers import load_script_module

build_web = load_script_module("build_web")

HEAD = "# 企業\n\n| 企業 | 規模 | AI 編碼工具 | 狀態 | 事件日期 | 備註 | 確認日期 |\n|---|---|---|---|---|---|---|\n"


def _row(event, note, confirmed, tool="Claude Code"):
    return f"| Rubrik | 上市 | {tool} | ✅ | {event} | {note} | {confirmed} |\n"


class TestEnterpriseMatrix(unittest.TestCase):
    def cell(self, *rows, tool="Claude Code"):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "t.md"
            f.write_text(HEAD + "".join(rows), encoding="utf-8")
            return build_web.parse_enterprise_tracker(f)["matrix"]["Rubrik"][tool]["note"]

    def test_newest_wins_in_either_order(self):
        new, old = _row("2026-06-30", "新", "2026-06-30"), _row("2026-06-09", "舊", "2026-06-09")
        self.assertEqual(self.cell(new, old), "新")
        self.assertEqual(self.cell(old, new), "新")

    def test_annotated_and_missing_dates(self):
        dated = _row("—", "有日期", "2026-08-10（首見 2026-07-29）")
        self.assertEqual(self.cell(_row("—", "沒日期", "—"), dated), "有日期")
        self.assertEqual(self.cell(dated, _row("—", "沒日期", "—")), "有日期")

    def test_tie_keeps_upper_row(self):
        self.assertEqual(self.cell(_row("2026-06-30", "上", "2026-06-30"), _row("2026-06-30", "下", "2026-06-30")), "上")

    def test_other_tool_untouched(self):
        self.assertEqual(self.cell(_row("2026-06-30", "a", "2026-06-30"),
                                   _row("2026-01-01", "b", "2026-01-01", tool="Cursor"), tool="Cursor"), "b")


class TestToolGroups(unittest.TestCase):
    def test_groups(self):
        g = build_web.enterprise_tool_groups
        self.assertEqual(g("Claude Code"), ["Claude Code"])
        self.assertEqual(g("Claude API（MCP 整合）"), ["Claude API"])
        self.assertEqual(g("Claude（API 整合）"), ["Claude API"])
        self.assertEqual(g("Claude API + Claude Code"), ["Claude Code", "Claude API"])
        self.assertEqual(g("Claude Code → Qoder（內部工具）"), ["Claude Code", "其他工具"])
        self.assertEqual(g("OpenAI Codex"), ["其他工具"])

    def test_parenthetical_mention_does_not_count(self):
        self.assertEqual(build_web.enterprise_tool_groups("Claude（泛指整體使用，非僅 Claude Code）"), ["Claude 其他"])


class TestSourceAnchor(unittest.TestCase):
    PAGE = ("# t\n\n## 企業工具使用現況\n\n" + HEAD.split("\n\n", 1)[1]
            + "| JPMorgan Chase（美國本部） | 頂尖 | Claude Code | ✅ | — | a | 2026-09-17 |\n"
            + "| JPMorgan Chase | 頂尖 | Claude API | ❌ | 2026-06-18 | b | 2026-06-18 |\n"
            + "| NEC | 頂尖 | Claude Code | ✅ | — | c [[topics/x\\|別名]] | 2026-12-04 |\n"
            + "| KPMG | 大型 | Claude API | ✅ | 2026-05-25 | d | 2026-05-25 |\n\n"
            + "- **JPMorgan Chase 美國本部（09-17）**：上限\n\n"
            + "## 時序\n\n#### 2026-12-04\n- NEC 導入\n\n### 2026-06（總結）\n- JPMorgan 香港退出\n\n### 2026-05\n- 別家\n")

    def test_anchor_order_and_no_wrong_link(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "t.md"
            f.write_text(self.PAGE, encoding="utf-8")
            rows = build_web.parse_enterprise_tracker(f)["rows"]
        self.assertEqual([r["source"] for r in rows],
                         ["JPMorgan Chase 美國本部（09-17）", "2026-06（總結）", "2026-12-04", ""])
        self.assertEqual(rows[2]["confirmedDate"], "2026-12-04", "格子裡的 \\| 不能被當成欄線")


if __name__ == "__main__":
    unittest.main()
