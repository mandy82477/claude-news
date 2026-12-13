"""ensure_gathered：當日抓料到齊就不觸發、沒到就觸發一次並等落地。

用真的 git 倉庫（bare origin＋clone），只把 GitHub API 換成假物件。
"""
import contextlib
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "scripts"))
import ensure_gathered as eg  # noqa: E402

D = "2026-12-13"


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(f"git {args}: {r.stderr}")
    return r.stdout.strip()


def land(work, origin, date=D, items=("x",)):
    """模擬 daily-gather 把當日原料推上 origin/master。"""
    f = work / "src" / "gathered_archive" / f"{date}.json"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps({"date": date, "items": list(items)}), encoding="utf-8")
    git(work, "add", "src")
    git(work, "commit", "-q", "-m", "data")
    git(work, "push", "-q", str(origin), "master")


class FakeActions:
    """timeline：每次 runs() 依序回一份；on_poll 在第 n 次查詢時執行（模擬落地）。"""

    def __init__(self, timeline, on_poll=None, error=None):
        self.timeline, self.on_poll, self.error = list(timeline), on_poll or {}, error
        self.calls = self.dispatched = 0

    def runs(self):
        self.on_poll.get(self.calls, lambda: None)()
        out = self.timeline[min(self.calls, len(self.timeline) - 1)]
        self.calls += 1
        return out

    def dispatch(self):
        self.dispatched += 1
        return self.error


OLD = {"id": 1, "status": "completed", "conclusion": "success"}
RUNNING = {"id": 2, "status": "in_progress", "conclusion": None}
FAILED = {"id": 2, "status": "completed", "conclusion": "failure"}


class TestEnsure(unittest.TestCase):
    def setUp(self):
        self._t = TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        t = Path(self._t.name)
        self.work = t / "seed"
        self.work.mkdir()
        git(self.work, "init", "-q", "-b", "master")
        (self.work / "a").write_text("a", encoding="utf-8")
        git(self.work, "add", "a")
        git(self.work, "commit", "-q", "-m", "init")
        self.origin = t / "origin.git"
        git(t, "clone", "-q", "--bare", str(self.work), str(self.origin))
        self.clone = t / "clone"
        git(t, "clone", "-q", str(self.origin), str(self.clone))

    def ensure(self, actions, **kw):
        kw.setdefault("today", D)
        with contextlib.redirect_stdout(io.StringIO()):  # cp950 主控台印不出 emoji，直接跑本檔會炸
            return eg.ensure(self.clone, D, actions=actions, wait=100, poll=20, sleep=lambda s: None, **kw)

    def test_data_already_on_origin_is_not_dispatched_again(self):
        land(self.work, self.origin)
        a = FakeActions([[OLD]])
        self.assertEqual(self.ensure(a), 0)
        self.assertEqual(a.dispatched, 0)
        self.assertTrue(eg.in_worktree(self.clone, D), "資料要快轉進工作樹，下一步 cp 才讀得到")

    def test_missing_data_dispatches_once_and_waits(self):
        a = FakeActions([[OLD], [RUNNING, OLD]], on_poll={2: lambda: land(self.work, self.origin)})
        self.assertEqual(self.ensure(a), 0)
        self.assertEqual(a.dispatched, 1)
        self.assertTrue(eg.in_worktree(self.clone, D))

    def test_run_in_flight_is_waited_for_not_duplicated(self):
        a = FakeActions([[RUNNING, OLD]], on_poll={1: lambda: land(self.work, self.origin)})
        self.assertEqual(self.ensure(a), 0)
        self.assertEqual(a.dispatched, 0)

    def test_failed_run_stops_waiting(self):
        a = FakeActions([[OLD], [FAILED, OLD]])
        self.assertEqual(self.ensure(a), 1)
        self.assertEqual(a.calls, 2, "run 已失敗就該立刻收手，不要等到逾時")

    def test_old_completed_runs_are_not_mistaken_for_ours(self):
        """dispatch 後清單還沒出現新 run 時，只看得到昨天那班 completed，不可當成失敗。"""
        a = FakeActions([[OLD], [OLD], [RUNNING, OLD]], on_poll={3: lambda: land(self.work, self.origin)})
        self.assertEqual(self.ensure(a), 0)

    def test_dispatch_error_and_timeout_return_1(self):
        self.assertEqual(self.ensure(FakeActions([[OLD]], error="HTTP 403")), 1)
        self.assertEqual(self.ensure(FakeActions([None])), 1)

    def test_other_day_is_never_dispatched(self):
        """daily-gather 抓的是執行當下的日期，替昨天觸發只會多抓一份今天的。"""
        a = FakeActions([[OLD]])
        self.assertEqual(self.ensure(a, today="2026-12-14"), 1)
        self.assertEqual(a.dispatched, 0)

    def test_not_on_master_is_refused(self):
        git(self.clone, "checkout", "-q", "--detach")
        a = FakeActions([[OLD]])
        self.assertEqual(self.ensure(a), 1)
        self.assertEqual(a.dispatched, 0)


class TestHasData(unittest.TestCase):
    def test_same_criterion_as_the_freshness_guard(self):
        self.assertTrue(eg.has_data('{"date":"%s","items":[1]}' % D, D))
        for bad in (None, "", "{", "[]", '{"date":"%s","items":[]}' % D, '{"date":"2026-12-12","items":[1]}'):
            self.assertFalse(eg.has_data(bad, D), bad)

    def test_slug_from_remote(self):
        with TemporaryDirectory() as t:
            git(t, "init", "-q")
            git(t, "remote", "add", "origin", "https://github.com/o/r-x.git")
            self.assertEqual(eg.repo_slug(Path(t)), "o/r-x")


if __name__ == "__main__":
    unittest.main()
