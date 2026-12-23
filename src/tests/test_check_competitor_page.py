# -*- coding: utf-8 -*-
"""商業部選型頁版面閘：硬答案條數與層數、時序自標詞、tracker 摘要清單。"""
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

import check_competitor_page as ccp  # noqa: E402

TABLE = "| a | b |\n|---|---|\n"


def _page(hard: str = "- **問？** 答（2026-12-01 查證）。\n", timeline: str = "- **對手**：一句話（來源）\n",
          radar_rows: int = 2) -> str:
    return (
        "# 頁\n\n> **本週衝擊**（2026-12-22）\n> - 🔴 一行\n\n"
        "## 對手雷達\n\n" + TABLE + "| x | y |\n" * radar_rows + "\n"
        "## 硬答案\n\n" + hard + "\n"
        "## 競品定價對照\n\n" + TABLE + "| x | y |\n\n"
        "## 雷達細節\n\n### 甲\n- 一\n\n"
        "## 時序\n\n### 2026-12\n\n" + timeline
    )


class TestCompetitorPage(unittest.TestCase):
    def test_clean_page_passes(self):
        self.assertEqual(ccp.check_competitor(_page()), [])

    def test_seven_hard_answers_fail(self):
        errs = ccp.check_competitor(_page(hard="- **問？** 答。\n" * 7))
        self.assertTrue(any("頂層 7 條" in e for e in errs), errs)

    def test_second_level_ok_third_level_fails(self):
        self.assertEqual(ccp.check_competitor(_page(hard="- **問？** 答。\n  - 補一句\n")), [])
        errs = ccp.check_competitor(_page(hard="- **問？** 答。\n  - 補一句\n    - 查證流水帳\n"))
        self.assertTrue(any("第三層" in e for e in errs), errs)

    def test_comment_is_not_counted(self):
        hard = "- **問？** 答。\n" * 6 + "%% 維運備忘：\n- 舊條一\n    - 流水帳 %%\n"
        self.assertEqual(ccp.check_competitor(_page(hard=hard)), [])

    def test_timeline_self_labels_fail(self):
        for label in ("（官方一手，非編碼工具）：發布某物", "不列入「對手雷達」表", "不列入對手雷達", "非對手雷達等級變化"):
            errs = ccp.check_competitor(_page(timeline=f"- **對手**：{label}（來源）\n"))
            self.assertTrue(any("自標" in e for e in errs), (label, errs))

    def test_radar_over_cap_fails(self):
        errs = ccp.check_competitor(_page(radar_rows=ccp.RADAR_ROWS_MAX + 1))
        self.assertTrue(any("對手雷達" in e and "上限" in e for e in errs), errs)


class TestTrackerSummary(unittest.TestCase):
    def test_sentence_plus_table_passes(self):
        text = "## 摘要\n\n追蹤 55 家。\n\n%% 計數口徑：甲乙丙 %%\n\n" + TABLE + "| x | y |\n\n## 下一節\n\n- 清單在別節不算\n"
        self.assertEqual(ccp.check_tracker(text), [])

    def test_list_and_counting_notes_fail(self):
        errs = ccp.check_tracker("## 摘要\n\n追蹤 55 家。\n\n- **某公司**：新增\n\n**計數口徑：** 甲乙丙\n\n## 下一節\n")
        self.assertEqual(len(errs), 2, errs)


class TestRepoIsGreen(unittest.TestCase):
    def test_current_pages_pass(self):
        ok, lines = ccp.check()
        self.assertTrue(ok, lines)


if __name__ == "__main__":
    unittest.main()
