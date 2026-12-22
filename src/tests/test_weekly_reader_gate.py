# -*- coding: utf-8 -*-
"""讀者把關（W51 起機械四項、W52 起冷讀紀錄必備）。

2026-12-22：W50、W51 連兩期頭條選錯。W51 初稿頭條寫「多數人不用動」，同一期「本週要動的事」
第一條卻是 2027-02-16 的期限；預告表裡的「Fable Next」正文一次都沒提；清單裡的
「（見本週官方出了什麼）」指向的那一節沒有那件事。文字規則每一條都過。
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

import check_weekly_ledger as cwl  # noqa: E402


def _issue(headline_tail="值得現在試。", action="- **用 auto mode 的人**：2027-02-16 前升版（見頭條）",
           forecast="**`/buddy` 下架**：到期前無事可做", extra=""):
    return f"""# CLAUDE NEWS 週報 · 2026-W52

## 一、頭條敘事：一句話

這週出了新東西。{headline_tail}

---

## 二、技術討論與深挖

### 本週官方出了什麼

- **`/buddy` 回來了**：終端機小生物。{extra}

### 討論綜述

- **一場討論**：一句。

### 深挖：一題

#### 開發實務｜標題

內文。

### 本週要動的事

{action}

---

## 三、下週看什麼

### 下週值得關注：新開 1 條

| 類型 | 預告 | 判準 |
|------|------|------|
| **到期日型** | {forecast} | 若下架 → 記一筆<!-- 查證：buddy --> |

## 四、本週數字

- **1**——一個數字。
"""


def _run(text, record="default", week="2026-W52"):
    with tempfile.TemporaryDirectory() as d:
        wd = Path(d)
        (wd / f"{week}.md").write_text(text.replace("2026-W52", week), encoding="utf-8")
        if record == "default":
            record = {"issue": week, "headline_pick": {"candidates": ["a", "b", "c"], "reader_pick": "a",
                                                      "editor_pick": "a", "override_reason": ""},
                      "rounds": [{"round": 1, "opening": 4, "worth": 4, "better_headline": ""}],
                      "passed": True, "unresolved": ""}
        if record is not None:
            (wd / cwl.COLD_READ_LOG).write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
        report: list[str] = []
        return cwl.check_reader_gate(report, wd), "\n".join(report)


class TestMechanical(unittest.TestCase):
    def test_clean_issue_passes(self):
        ok, rep = _run(_issue())
        self.assertTrue(ok, rep)

    def test_headline_says_no_action_but_actions_have_deadline(self):
        ok, rep = _run(_issue(headline_tail="多數人不用動。"))
        self.assertFalse(ok)
        self.assertIn("帶期限", rep)

    def test_no_action_headline_is_fine_when_nothing_is_dated(self):
        ok, rep = _run(_issue(headline_tail="目前不用動，等官方說法。", action="- **想試的人**：開來用用看（見頭條）"))
        self.assertTrue(ok, rep)

    def test_pointer_to_missing_column_fails(self):
        ok, rep = _run(_issue(action="- **用 auto mode 的人**：2027-02-16 前升版（見社群專文）"))
        self.assertFalse(ok)
        self.assertIn("見社群專文", rep)

    def test_pointer_to_existing_column_passes(self):
        ok, rep = _run(_issue(action="- **用 auto mode 的人**：2027-02-16 前升版（見頭條與開發實務專文）"))
        self.assertTrue(ok, rep)

    def test_forecast_subject_never_introduced_fails(self):
        ok, rep = _run(_issue(forecast="**請求被導向未發布模型「Fable Next」**：沒有官方說法"))
        self.assertFalse(ok)
        self.assertIn("Fable Next", rep)

    def test_redirect_link_fails(self):
        ok, rep = _run(_issue(extra="（[媒體](https://news.google.com/rss/articles/CBMiabc?oc=5)）"))
        self.assertFalse(ok)
        self.assertIn("轉址", rep)

    def test_frozen_issues_are_not_checked(self):
        ok, rep = _run(_issue(headline_tail="多數人不用動。"), record=None, week="2026-W50")
        self.assertTrue(ok, rep)


class TestColdReadRecord(unittest.TestCase):
    def test_missing_record_fails_from_w52(self):
        ok, rep = _run(_issue(), record=None)
        self.assertFalse(ok)
        self.assertIn("沒有這一期的讀者把關紀錄", rep)

    def test_w51_without_record_is_tolerated(self):
        ok, rep = _run(_issue(), record=None, week="2026-W51")
        self.assertTrue(ok, rep)

    def test_override_needs_reason(self):
        rec = {"issue": "2026-W52", "headline_pick": {"candidates": ["a", "b", "c"], "reader_pick": "a",
                                                     "editor_pick": "b", "override_reason": ""},
               "rounds": [{"round": 1, "opening": 4, "worth": 4, "better_headline": ""}], "passed": True}
        ok, rep = _run(_issue(), record=rec)
        self.assertFalse(ok)
        self.assertIn("override_reason", rep)

    def test_passed_must_match_last_round(self):
        rec = {"issue": "2026-W52", "headline_pick": {"candidates": ["a", "b", "c"], "reader_pick": "a", "editor_pick": "a"},
               "rounds": [{"round": 1, "opening": 2, "worth": 4, "better_headline": "auto mode 期限"}], "passed": True}
        ok, rep = _run(_issue(), record=rec)
        self.assertFalse(ok)
        self.assertIn("紀錄寫 passed", rep)

    def test_honest_failure_warns_but_does_not_block(self):
        rec = {"issue": "2026-W52", "headline_pick": {"candidates": ["a", "b", "c"], "reader_pick": "a", "editor_pick": "a"},
               "rounds": [{"round": 1, "opening": 2, "worth": 3, "better_headline": "x"},
                          {"round": 2, "opening": 2, "worth": 3, "better_headline": ""}],
               "passed": False, "unresolved": "開頭兩輪都只有 2 分"}
        ok, rep = _run(_issue(), record=rec)
        self.assertTrue(ok, rep)
        self.assertIn("⚠", rep)

    def test_blind_pick_needs_three_candidates(self):
        rec = {"issue": "2026-W52", "headline_pick": {"candidates": ["a"], "reader_pick": "a", "editor_pick": "a"},
               "rounds": [{"round": 1, "opening": 4, "worth": 4, "better_headline": ""}], "passed": True}
        ok, rep = _run(_issue(), record=rec)
        self.assertFalse(ok)


class TestLength(unittest.TestCase):
    def _check(self, text, week="2026-W52"):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / f"{week}.md").write_text(text, encoding="utf-8")
            report: list[str] = []
            return cwl.check_length(report, Path(d)), "\n".join(report)

    def test_short_issue_passes(self):
        ok, rep = self._check(_issue())
        self.assertTrue(ok, rep)

    def test_long_body_fails(self):
        ok, rep = self._check(_issue(extra="字" * (cwl.BODY_MAX + 1)))
        self.assertFalse(ok)
        self.assertIn("上限", rep)

    def test_forecast_tables_do_not_count(self):
        ok, rep = self._check(_issue(forecast="**`/buddy` 下架**：" + "字" * (cwl.BODY_MAX + 1)))
        self.assertTrue(ok, rep)

    def test_frozen_issues_are_not_checked(self):
        ok, rep = self._check(_issue(extra="字" * (cwl.BODY_MAX + 1)), week="2026-W51")
        self.assertTrue(ok, rep)


if __name__ == "__main__":
    unittest.main()
