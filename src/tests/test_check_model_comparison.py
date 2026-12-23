# -*- coding: utf-8 -*-
"""模型比較頁閘：情境推薦與成本表不得出現快速選型表以外的模型。"""
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

import check_model_comparison as cmc  # noqa: E402


def _page(advice: str = "**Sonnet 5.6**", cost_rows: str = "| Sonnet 5.6 | $2 / $10 |\n") -> str:
    return (
        "## 快速選型表\n\n"
        "| 模型 | API model ID | 定位 |\n|---|---|---|\n"
        "| [[entities/opus-5-6\\|Opus 5.6]] | `claude-opus-5-6` | 次旗艦 |\n"
        "| [[entities/sonnet-5-6\\|Sonnet 5.6]] | `claude-sonnet-5-6` | 主力 |\n\n"
        "### 選型細節\n\n- Sonnet 4.6 已被取代（細節區不檢查）\n\n"
        "## 情境推薦\n\n"
        "| 你的情境 | 建議 | 依據 |\n|---|---|---|\n"
        f"| 日常開發 | {advice} | 官方稱優於 Sonnet 5.5（依據欄不檢查） |\n\n"
        "## 同一份工作，換設定差多少\n\n"
        "### 換代的實付成本：牌價相同不等於花費相同\n\n"
        "| 模型 | 牌價 |\n|---|---|\n"
        f"{cost_rows}"
    )


class TestCheckModelComparison(unittest.TestCase):
    def test_current_models_pass(self):
        ok, msgs = cmc.check(_page())
        self.assertTrue(ok, msgs)

    def test_stale_advice_fails(self):
        ok, msgs = cmc.check(_page(advice="**Sonnet 4.6**"))
        self.assertFalse(ok)
        self.assertIn("Sonnet 4.6", msgs[0])

    def test_stale_cost_row_fails(self):
        ok, msgs = cmc.check(_page(cost_rows="| Haiku 4.5 | $1 / $5 |\n"))
        self.assertFalse(ok)
        self.assertIn("Haiku 4.5", msgs[0])

    def test_one_baseline_row_allowed_two_fail(self):
        one = "| Sonnet 5.6 | $2 / $10 |\n| Opus 4.6（非可選項，換代前基準線） | $5 / $25 |\n"
        self.assertTrue(cmc.check(_page(cost_rows=one))[0])
        two = one + "| Sonnet 4.6（非可選項） | $3 / $15 |\n"
        self.assertFalse(cmc.check(_page(cost_rows=two))[0])

    def test_missing_table_fails(self):
        ok, msgs = cmc.check("## 快速選型表\n\n沒有表\n")
        self.assertFalse(ok)

    def test_repo_page_is_green(self):
        ok, msgs = cmc.check((REPO / cmc.PAGE).read_text(encoding="utf-8"))
        self.assertTrue(ok, msgs)


def _model_page(model_id: str = "`claude-opus-5-6`", drop: str = "") -> str:
    rows = [("該不該用", "新專案用"), ("給誰用", "長任務"), ("多少錢", "$4／$20"),
            ("模型 ID", model_id), ("升上去會壞什麼", "三項"), ("會擋你什麼", "見下")]
    body = "".join(f"| {q} | {a} |\n" for q, a in rows if q != drop)
    return "# Opus 5.6\n\n## 現況\n\n一句結論。\n\n| 你會問 | 答案 |\n|---|---|\n" + body + "\n## 你現在拿到的是什麼\n"


class TestQuickAnswers(unittest.TestCase):
    def test_selected_pages_reads_slug_and_id(self):
        self.assertEqual(cmc.selected_pages(_page()),
                         [("entities/opus-5-6", "claude-opus-5-6"), ("entities/sonnet-5-6", "claude-sonnet-5-6")])

    def test_complete_table_passes(self):
        self.assertEqual(cmc.check_quick_answers("entities/opus-5-6", "claude-opus-5-6", _model_page()), [])

    def test_missing_row_fails(self):
        msgs = cmc.check_quick_answers("entities/opus-5-6", "claude-opus-5-6", _model_page(drop="會擋你什麼"))
        self.assertEqual(len(msgs), 1)
        self.assertIn("會擋你什麼", msgs[0])

    def test_id_mismatch_fails(self):
        msgs = cmc.check_quick_answers("entities/opus-5-6", "claude-opus-5-6", _model_page(model_id="`claude-opus-5-5`"))
        self.assertEqual(len(msgs), 1)
        self.assertIn("claude-opus-5-6", msgs[0])

    def test_no_table_fails(self):
        msgs = cmc.check_quick_answers("entities/opus-5-6", "claude-opus-5-6", "# x\n\n## 現況\n\n只有文字。\n\n## 下一節\n")
        self.assertEqual(len(msgs), 1)


if __name__ == "__main__":
    unittest.main()
