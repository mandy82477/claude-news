# -*- coding: utf-8 -*-
"""已知問題頁 🔴 退場閘：逾 90 天列出、逾寬限或無日期才擋、資料完整性註記豁免。"""
import unittest
from datetime import date

from tests._helpers import load_script_module

mod = load_script_module("check_known_issues_stale")

TODAY = date(2026, 12, 22)

PAGE = """# 已知問題

### 💰 計費與配額（3 條未修復）

- 🔴 **未修復**｜**新的（issue #1，2026-12-01）**：官方尚未回應。
- 🔴 **未修復**｜**剛過 90 天（issue #2，2026-09-20）**：官方尚未回應。
- 🔴 **未修復**｜**很舊（issue #3，2026-07-01）**：官方尚未回應。
  - 子條列跟著主條走
- ✅ **已修復 v2.1.1**｜**舊的已修復（2026-05-01）**：不歸本閘管。

### 📂 Session 與資料管理（2 條未修復）

- 🔴 指路短句：見下方 #4 條目。
- 🔴 **未修復**｜**對話內容遺失（issue #4，2026-06-01）**：無法復原。 %% 資料完整性類：不因天數移出 %%
"""


class TestStale(unittest.TestCase):
    def test_lists_entries_past_90_days(self):
        stale, n_exempt, n_all = mod.check(PAGE, TODAY)
        self.assertEqual(n_all, 4)  # 指路短句與 ✅ 不算
        self.assertEqual(n_exempt, 1)
        self.assertEqual([e["last"] for e in stale], [date(2026, 9, 20), date(2026, 7, 1)])

    def test_only_past_grace_blocks(self):
        stale, _, _ = mod.check(PAGE, TODAY)
        self.assertEqual([mod.is_blocking(e, TODAY) for e in stale], [False, True])

    def test_entry_carries_sub_bullets_and_group(self):
        stale, _, _ = mod.check(PAGE, TODAY)
        old = stale[1]
        self.assertIn("子條列跟著主條走", old["text"])
        self.assertEqual(old["end"] - old["line"], 1)
        self.assertTrue(old["group"].startswith("💰"))

    def test_undated_entry_blocks(self):
        stale, _, _ = mod.check("- 🔴 **未修復**｜**沒有日期的條目**：長年未解。\n", TODAY)
        self.assertEqual(len(stale), 1)
        self.assertTrue(mod.is_blocking(stale[0], TODAY))

    def test_short_date_counts_as_recent_report(self):
        stale, _, _ = mod.check("- 🔴 **未修復**｜**短寫日期（#5，12-13 更新）**：官方尚未回應。\n", TODAY)
        self.assertEqual(stale, [])

    def test_short_date_after_today_falls_back_to_last_year(self):
        self.assertEqual(mod.last_date("12-25 回報", TODAY), date(2025, 12, 25))

    def test_version_numbers_are_not_dates(self):
        self.assertIsNone(mod.last_date("v2.1.181 與 2.1.214 起", TODAY))

    def test_exempt_marker_must_be_in_comment(self):
        text = "- 🔴 **未修復**｜**提到資料完整性但沒有註記（2026-06-01）**：無。\n"
        stale, n_exempt, _ = mod.check(text, TODAY)
        self.assertEqual((len(stale), n_exempt), (1, 0))
