"""補寫期（後一期已發布才補的舊週次）不在帳本鏈上。

2026-12-12：W49 在 W50 發布後才補。檢查器把檔名排序的最後兩期當「上一期／本期」，
於是正確回收 W48 的 W50 會被誤判成跳期。
"""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

from tests._helpers import load_script_module

ledger = load_script_module("check_weekly_ledger")

CRITERION = "若修好 → 照常使用；若兩週無 → 維持原建議<!-- 查證：某線 -->"
FORECASTS = "| 類型 | 預告 | 判準 |\n|---|---|---|\n" + "".join(
    f"| **修復追蹤型** | **第{n}條線的長名字** | {CRITERION} |\n" for n in "甲乙丙")
RECAP = "| 上週預告 | 判準 | 本週結果 |\n|---|---|---|\n" + "".join(
    f"| **第{n}條線的長名字** | {CRITERION} | ❌ 零命中，結案 |\n" for n in "甲乙丙")
W48 = f"# W48\n\n### 下週值得關注：新開 3 條\n\n導言。\n\n{FORECASTS}"
W50 = f"# W50\n\n{FORECASTS}\n### 上週的線怎麼了（2026-W48）\n\n導言。\n\n{RECAP}"
MARK = "### 本期補寫，不開預告\n\n舊線見下一期。\n"


class TestBackfill(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.weekly = Path(tmp.name)

    def _run(self, **issues):
        for stem, text in issues.items():
            (self.weekly / f"2026-{stem}.md").write_text(text, encoding="utf-8")
        report: list[str] = []
        with mock.patch.object(ledger, "WEEKLY_DIR", self.weekly):
            ok = ledger.check(report)
            ok = ledger.check_backfill(report, weekly_dir=self.weekly) and ok
        return ok, "\n".join(report)

    def test_marked_backfill_is_skipped_in_chain(self):
        ok, out = self._run(W48=W48, W49=MARK, W50=W50)
        self.assertTrue(ok, out)
        self.assertIn("2026-W50 ← 2026-W48", out)

    def test_unmarked_middle_issue_still_reports_gap(self):
        ok, out = self._run(W48=W48, W49="# W49\n", W50=W50)
        self.assertFalse(ok)
        self.assertIn("跳期未處理", out)

    def test_latest_issue_cannot_claim_backfill(self):
        ok, out = self._run(W48=W48, W50=W50, W51=MARK)
        self.assertFalse(ok)
        self.assertIn("2026-W51", out)

    def test_backfill_cannot_open_forecasts(self):
        ok, out = self._run(W48=W48, W49=MARK + "\n" + FORECASTS, W50=W50)
        self.assertFalse(ok)
        self.assertIn("沒有人回收", out)


if __name__ == "__main__":
    unittest.main()
