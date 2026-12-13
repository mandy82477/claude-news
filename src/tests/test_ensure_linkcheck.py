"""ensure_linkcheck：本週死鏈報告沒到就觸發一次並等落地，等不完可以接著等。

觸發與等待的共同行為（不重複觸發、失敗即收手、不在 master 拒絕…）由 test_ensure_gathered.py
釘住，兩支走同一個 dispatch_and_wait.ensure；本檔只驗週更線自己的判準與 exit 2。
"""
import contextlib
import io
import json
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ensure_linkcheck as el  # noqa: E402
from test_ensure_gathered import OLD, RUNNING, FakeActions, git  # noqa: E402


def utc(s):
    return datetime.fromisoformat(s).replace(tzinfo=timezone.utc)


def report(checked_at):
    return json.dumps({"checked_at": checked_at})


LINT = utc("2026-12-12T03:04")   # 事故當天 lint 開工；排程班 03:28 才派下來


class TestEnsure(unittest.TestCase):
    def setUp(self):
        self._t = TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        t = Path(self._t.name)
        self.work, self.origin, self.clone = t / "seed", t / "origin.git", t / "clone"
        self.work.mkdir()
        git(self.work, "init", "-q", "-b", "master")
        self.commit("2026-12-04")
        git(t, "clone", "-q", "--bare", str(self.work), str(self.origin))
        git(t, "clone", "-q", str(self.origin), str(self.clone))

    def commit(self, checked_at):
        f = self.work / "data" / "link_health.json"
        f.parent.mkdir(exist_ok=True)
        f.write_text(report(checked_at), encoding="utf-8")
        git(self.work, "add", "data")
        git(self.work, "commit", "-q", "-m", "data")

    def land(self):
        self.commit("2026-12-12")
        git(self.work, "push", "-q", str(self.origin), "master")

    def ensure(self, actions):
        with contextlib.redirect_stdout(io.StringIO()):
            return el.ensure(self.clone, LINT, actions=actions, wait=100, poll=20, sleep=lambda s: None)

    def checked_at(self):
        return json.loads((self.clone / "data/link_health.json").read_text(encoding="utf-8"))["checked_at"]

    def test_last_weeks_report_triggers_and_this_weeks_is_what_lint_reads(self):
        """重現 2026-12-12：開工時只有 12-04 的報告。"""
        a = FakeActions([[OLD], [RUNNING, OLD]], on_poll={2: self.land})
        self.assertEqual(self.ensure(a), 0)
        self.assertEqual(a.dispatched, 1)
        self.assertEqual(self.checked_at(), "2026-12-12")

    def test_this_weeks_report_is_not_triggered_again(self):
        self.land()
        a = FakeActions([[OLD]])
        self.assertEqual(self.ensure(a), 0)
        self.assertEqual(a.dispatched, 0)

    def test_long_scan_returns_2_and_a_rerun_resumes_the_same_run(self):
        """全量掃描超過單次等待上限；接著等時不可再觸發一班。"""
        a = FakeActions([[OLD], [RUNNING, OLD]])
        self.assertEqual(self.ensure(a), 2)
        a.on_poll = {a.calls + 2: self.land}
        self.assertEqual(self.ensure(a), 0)
        self.assertEqual(a.dispatched, 1)

    def test_dispatch_error_is_1_not_2(self):
        self.assertEqual(self.ensure(FakeActions([[OLD]], error="HTTP 403")), 1)


class TestCriterion(unittest.TestCase):
    def test_this_week(self):
        self.assertTrue(el.is_this_week(report("2026-12-11"), LINT))
        self.assertTrue(el.is_this_week(report("2026-12-12"), LINT))
        for bad in (None, "", "{", "[]", "{}", report(None), report("x"), report("2026-12-05"), report("2026-12-10")):
            self.assertFalse(el.is_this_week(bad, LINT), bad)

    def test_next_friday_schedule_is_not_skipped_by_saturdays_report(self):
        """lint 週六觸發的報告，不可讓下週五的排程班以為已經有了。"""
        self.assertFalse(el.is_this_week(report("2026-12-12"), utc("2026-12-18T10:17")))

    def test_every_month_gets_exactly_one_full_scan_when_run_on_saturday(self):
        """週五 7 號那週改由週六 8 號執行，仍要是全量（2027-05 即是）。"""
        self.assertEqual(el.scan_mode(utc("2027-05-08T03:10")), "full")
        self.assertEqual(el.scan_mode(utc("2027-05-01T03:10")), "incremental")  # 屬 4/30 那週
        self.assertEqual(el.scan_mode(utc("2026-12-12T03:10")), "incremental")


if __name__ == "__main__":
    unittest.main()
