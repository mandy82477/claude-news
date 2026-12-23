# -*- coding: utf-8 -*-
"""feature-radar 升版階梯表「核對到 vX」過期閘，與同批加進讀者語言閘的三個維運詞。"""
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from tests._helpers import load_script_module

radar = load_script_module("check_feature_radar")
lang = load_script_module("check_reader_language")

RADAR = """## ⭐ 現在值得跟的三件

- 這裡寫「核對到 v9.9.9」不算，範圍只看 ⚠️ 節

## ⚠️ 升級前要知道的預設值與破壞性變更

本表的依據是官方 changelog（核對到 v2.1.352，2026-12-19）。

| 你若停在這一版之前 | 升上去會遇到 | 型態 | 你要做的事 |
|---|---|---|---|
"""

RELEASES = """## 最新版本

| 版本 | 發布日 | 重點 |
|------|------|------|
| **v2.1.355** | 2026-12-22 | Bug fixes |
| **anthropic-sdk-python v2.24.0** | 2026-11-01 | SDK 列不算 |
| **v2.1.353** | 2026-12-18 | 137 項 |
| **v2.1.352** | 2026-12-17 | 112 項 |
| **v2.1.340** | 2026-12-08 | runner |
"""


class TestLadderFreshness(unittest.TestCase):
    def test_within_14_days_passes(self):
        self.assertEqual(radar.check_ladder_freshness(RADAR, RELEASES, date(2027, 1, 1)), [])

    def test_oldest_unchecked_release_past_14_days_fails(self):
        out = radar.check_ladder_freshness(RADAR, RELEASES, date(2027, 1, 2))
        self.assertEqual(len(out), 1)
        self.assertIn("v2.1.353", out[0])
        self.assertIn("共 2 版未核對", out[0])

    def test_checked_up_to_latest_never_fails(self):
        text = RADAR.replace("v2.1.352", "v2.1.355")
        self.assertEqual(radar.check_ladder_freshness(text, RELEASES, date(2027, 6, 1)), [])

    def test_version_compare_is_numeric_not_lexical(self):
        releases = RELEASES + "| **v2.1.1000** | 2026-12-01 | 假想版 |\n"
        out = radar.check_ladder_freshness(RADAR, releases, date(2026, 12, 22))
        self.assertIn("v2.1.1000", out[0])

    def test_missing_marker_fails(self):
        text = RADAR.replace("核對到 v2.1.352", "已核對")
        out = radar.check_ladder_freshness(text, RELEASES, date(2026, 12, 22))
        self.assertIn("找不到", out[0])


class TestOpsTerms(unittest.TestCase):
    def scan(self, text: str) -> set[str]:
        with TemporaryDirectory() as d:
            p = Path(d) / "x.md"
            p.write_text(text, encoding="utf-8")
            return {h["term"] for h in lang.scan([p], allow=[])}

    def test_crawler_failure_wording_is_caught(self):
        terms = self.scan("> 2.1.355 旗標清單連續第八版異常：其餘黏連泛用建置環境變數，待下次補齊。\n")
        self.assertTrue({"黏連", "旗標資料異常", "待補齊"} <= terms)

    def test_ordinary_abnormal_wording_is_not_caught(self):
        self.assertEqual(self.scan("額度消耗異常偏快；旗標升到第 3 階。Opus 5 耗時異常長。\n"), set())

    def test_same_wording_inside_comment_is_fine(self):
        self.assertEqual(self.scan("正文。\n\n%% 2.1.341 旗標清單異常、名稱黏連 %%\n"), set())


class CountdownDateFormat(unittest.TestCase):
    """倒數表首格的完整日期必須加粗，否則到期掃描（scan_expiring_deadlines）看不到那一列。"""

    HEAD = "## ⏰ 倒數中\n\n| 日期 | 事件 | 到期後 | 你該做的決定 |\n|---|---|---|---|\n"

    def test_bare_full_date_is_flagged(self):
        raw = self.HEAD + "| 2027-01-05 | 某事 | 關閉 | 改用別的 |\n"
        self.assertEqual(len(radar.check_countdown_dates(raw)), 1)

    def test_bold_date_and_undated_rows_pass(self):
        raw = self.HEAD + (
            "| **2027-01-05** | 某事 | 關閉 | 改用別的 |\n"
            "| 2027-01（官方未給確切日） | 某事 | 停用 | 換新版 |\n"
            "| 官方未給日期 | 某事（公告 2026-12-18） | 連不上 | 開 TLS 1.3 |\n"
        )
        self.assertEqual(radar.check_countdown_dates(raw), [])

    def test_only_countdown_section_is_checked(self):
        raw = "## 📋 功能全覽表\n\n| 2027-01-05 | x |\n"
        self.assertEqual(radar.check_countdown_dates(raw), [])

    def test_bold_rows_are_what_the_deadline_scanner_reads(self):
        scanner = load_script_module("scan_expiring_deadlines")
        self.assertTrue(scanner._RADAR_ROW_RE.match("| **2027-01-05** | 某事 | 關閉 | 改 |"))
        self.assertIsNone(scanner._RADAR_ROW_RE.match("| 2027-01-05 | 某事 | 關閉 | 改 |"))
