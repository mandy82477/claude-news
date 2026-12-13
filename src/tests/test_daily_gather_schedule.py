"""Tests for daily-gather workflow 與下游 routine 的時間關係。

2026-08-27／08-28 連兩天日報開天窗。抓料 10:23 UTC、雲端 routine 13:00 UTC，緩衝
2.6 小時，而 GitHub 那兩天把排程事件晚了 10–11 小時才派下來（三支 workflow 一起中招，
還掉了一場——是 GitHub 側的問題，執行時間全都只有 2 分鐘）。

第一版修法是把 routine 移到 22:00 UTC，用 11.6 小時的緩衝蓋過實測變異。它有效，但
**那 11.6 小時全部是空等**：抓料 2 分鐘、pipeline 30–60 分鐘，常態日根本不需要等，
卻天天付最壞情況的代價（送達由台北 21:00 變隔日 06:00）。

現在改成**多班重試**：routine 一天排三班（12/17/22 UTC），資料到了就做，沒到就留給
下一班。這不需要新機制——「資料還沒到就不做」是 Step 1b 的新鮮度防線，「已經做過就
別再做」是 Step 0b 的冪等閘，兩道都早就在了。

初版排了六班、間隔 2 小時，被 reviewer 推翻兩點：班距恰等於一輪 pipeline 的最壞執行
時間（前一班還沒 push 完，後一班的冪等閘就會讀到「日報還不存在」而放行，兩條 pipeline
併行、wiki 對同一批新聞重複 prepend），而且五個空跑班次逼出一條「靜默」例外，與正典
檔四處明文牴觸。少排幾班讓那條例外整個不必存在。

2026-12-13 起連「等排程」也不等了：抓料的派工延遲由 +8.8 逐日拉長到 +16.4 小時，提早 cron
只是又猜了一次。雲端班次發現當日沒有料就用 workflow_dispatch 當場觸發並等它落地
（scripts/ensure_gathered.py），所以本檔**不再把任何延遲數字當成每日線的正確性依據**——
原本「第一班不早於中位延遲」「最後一班蓋得過最大延遲」兩類斷言隨之移除。週更線
（weekly-linkcheck → weekly lint）同日改成同一個做法（scripts/ensure_linkcheck.py），
「緩衝大於實測變異」的斷言也一併移除。

現在釘的是：「**班次真的會觸發抓料、重複觸發會被略過、班次之間不會撞在一起**」。
"""
import json
import os
import re
import subprocess
import sys
import textwrap
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from tests.test_settings_hooks import _bash as find_bash  # Windows 上要避開 WSL 的 bash

REPO_ROOT = Path(__file__).resolve().parent.parent.parent      # repo 根
WORKFLOW = REPO_ROOT / ".github" / "workflows" / "daily-gather.yml"
LINKCHECK = REPO_ROOT / ".github" / "workflows" / "weekly-linkcheck.yml"
TRIGGER = REPO_ROOT / "docs" / "cloud-runbooks" / "triggers" / "daily-news-pipeline-cloud.json"

# 一輪 pipeline 的實測執行時間上限（30–60 分鐘，取 2 小時當保守值）。
# 最後一班 + 這個值不得跨過 UTC 午夜——跨了的話後半段重算 `date -u +%F` 會拿到
# D+1，commit 訊息與檔名就會對不上。
MAX_RUNTIME_H = 2.0


CRON_RE = r'^\s*- cron: "([^"]+)"'


def _hours(cron):
    """cron 的小時清單（支援 `0 12,14,16 * * *`）。步進與範圍語法仍不支援。"""
    minute, hour = cron.split()[0], cron.split()[1]
    if not minute.isdigit() or not all(h.isdigit() for h in hour.split(",")):
        raise AssertionError(
            f"cron「{cron}」用了本檔不支援的語法（步進／範圍）。要改用它，"
            "先擴充 _hours() 再改 cron，否則時間推算會靜默失真")
    return sorted(int(h) + int(minute) / 60 for h in hour.split(","))


def _hour(cron):
    """單一時刻的 cron。多時刻請用 _hours()。"""
    hs = _hours(cron)
    assert len(hs) == 1, f"cron「{cron}」有多個時刻，呼叫端該用 _hours()"
    return hs[0]


def _routine_attempts():
    return _hours(json.loads(TRIGGER.read_text(encoding="utf-8"))["cron_expression"])


# 各 routine 的實測執行時間。碰撞檢查比的是佔用區間，不是起跑點距離。
# 沒列到的一律給 0.5h（watchdog、健康檢查這類短工作）。
_RUNTIME_H = {"daily-news-pipeline-cloud": MAX_RUNTIME_H,
              "weekly-wiki-lint-cloud": MAX_RUNTIME_H}


def _occupied():
    """{trigger 名: [(起, 迄), …]}，單位為 UTC 小時。多班次的 routine 有多個區間。"""
    out = {}
    for path in sorted(TRIGGER.parent.glob("*.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        if d.get("cron_expression"):
            run = _RUNTIME_H.get(path.stem, 0.5)
            out[path.stem] = [(s, s + run) for s in _hours(d["cron_expression"])]
    return out


def _crons():
    # 刻意不用 PyYAML：它沒登記在 src/requirements_news.txt，乾淨環境會 ImportError。
    # 必須錨定行首（只容許空白），否則註解裡提到的 cron 字串也會被當成真的——
    # 本檔就有一句「加回 `- cron: "17 0 * * *"` 即可」，2026-08-29 實測它讓緩衝
    # 算成 12.7h 而非 2.6h，整條不變式因此失效。
    return re.findall(CRON_RE, WORKFLOW.read_text(encoding="utf-8"), flags=re.M)


def assert_gated(case, workflow, gate_command):
    """gate 用指定指令判斷，且它之後每一步都只在 needed=true 時執行。"""
    steps = re.split(r"(?m)^      - name: ", workflow)[1:]
    names = [s.splitlines()[0] for s in steps]
    gate = next(i for i, s in enumerate(steps) if "id: gate" in s)
    case.assertIn(gate_command, steps[gate])
    case.assertNotRegex(steps[gate], r"(?m)^\s+python3 .*\|\s*tee", "沒有 pipefail，腳本掛掉會變綠燈空跑")
    case.assertGreater(len(steps), gate + 1)
    for name, body in zip(names[gate + 1:], steps[gate + 1:]):
        case.assertIn("if: steps.gate.outputs.needed == 'true'", body, name)


class TestAttempts(unittest.TestCase):
    """多班重試：抓料觸發失敗或 pipeline 中途死掉時，下一班接手。"""

    def setUp(self):
        self.attempts = _routine_attempts()

    def test_there_is_more_than_one_attempt(self):
        """只剩一班的話，那一班觸發抓料失敗或中途死掉，當天就沒有日報。"""
        self.assertGreater(len(self.attempts), 1)

    def test_attempts_are_spaced_wider_than_one_run(self):
        """班距**不得小於等於**一輪 pipeline 的最壞執行時間。

        初版六班的間隔正好是 2 小時，與 MAX_RUNTIME_H 相同：前一班還沒走到 Step 5
        統一 push，後一班的 Step 0b 就讀到「日報還不存在」而放行，兩條 pipeline 併行，
        六記者對同一批新聞各 prepend 一次——而 wiki 重複條目要人工逐頁挑。
        """
        for a, b in zip(self.attempts, self.attempts[1:]):
            self.assertGreater(
                b - a, MAX_RUNTIME_H,
                f"{a:.2f}h 與 {b:.2f}h 只隔 {b - a:.2f}h，不大於一輪執行時間 "
                f"{MAX_RUNTIME_H}h——兩班可能併行")

    def test_the_last_attempt_finishes_inside_the_same_utc_day(self):
        """TARGET_DATE 取自 `date -u +%F`（一句指令，不是一次求值），跑到後半段
        若重算就會拿到 D+1，commit 訊息與檔名對不上。

        這條曾經寫成 `assertLess(routine, 24)`——而時數最大只會是 23.98，所以它恆真、
        永遠不會紅，卻被 commit 訊息記了功勞。看的必須是**收尾**不是起跑。
        """
        last = self.attempts[-1]
        self.assertLessEqual(
            last + MAX_RUNTIME_H, 24,
            f"最後一班 {last:.2f}h + 執行 {MAX_RUNTIME_H}h 會跨過 UTC 午夜")

    def test_the_watchdog_checks_the_previous_utc_day(self):
        """最後一班在 UTC 午夜收尾，所以看門狗**不可能**在當天判斷當天。

        這條原本寫成「看門狗時刻 ≥ 最後一班收尾」——而看門狗查前一日，換算後恆為
        真，永遠不會紅（2026-08-29 破壞測試當場抓到，是同一天第五條假綠的斷言）。
        真正要釘的是它查哪一天：改成查當日就會天天在班次還沒跑完時喊缺件。
        """
        self.assertGreaterEqual(self.attempts[-1] + MAX_RUNTIME_H, 24,
                                "最後一班若不再頂到 UTC 午夜，本條的前提就要重想")
        body = (REPO_ROOT / ".github" / "workflows" / "daily-watchdog.yml"
                ).read_text(encoding="utf-8")
        self.assertIn("date -u -d yesterday", body,
                      "看門狗必須查前一個 UTC 日——最後一班 22:00 起跑、跨到午夜才收尾")


class TestGatherIsTriggeredNotAwaited(unittest.TestCase):
    """每日線的正確性依據：班次自己觸發抓料，重複的 run 安全略過。"""

    def setUp(self):
        self.workflow = WORKFLOW.read_text(encoding="utf-8")
        self.runbook = (REPO_ROOT / "docs" / "cloud-runbooks" / "daily.md").read_text(encoding="utf-8")

    def test_runbook_ensures_data_before_copying_it(self):
        row = next(l for l in self.runbook.splitlines() if l.startswith("| `Step 1a：新聞抓取`"))
        ensure = row.find("python3 scripts/ensure_gathered.py --date TARGET_DATE")
        copy = row.find("cp src/gathered_archive/TARGET_DATE.json")
        self.assertGreaterEqual(ensure, 0, "Step 1a 沒有觸發抓料，班次又退回被動等排程")
        self.assertGreater(copy, ensure, "要先確保資料到齊，再 cp")

    def test_workflow_can_be_dispatched(self):
        self.assertRegex(self.workflow, r"(?m)^  workflow_dispatch:")

    def test_schedule_is_kept_as_backup(self):
        """雲端 routine 整天沒開工時，當日原料仍要歸檔，事後才補得回來。"""
        self.assertTrue(_crons())

    def test_every_step_after_the_gate_is_conditional(self):
        """漏掛一步，遲到的排程班就會在日報寫完後重抓、覆寫單槽檔與去重快取。"""
        assert_gated(self, self.workflow, "ensure_gathered.py --check")

    def test_gate_sees_the_previous_runs_push(self):
        """排隊的 run 預設 checkout 事件當下的 commit，看不到前一班剛推的資料。"""
        self.assertIn("ref: ${{ github.ref_name }}", self.workflow)
        self.assertRegex(self.workflow, r"concurrency:\n  group: daily-gather\n  cancel-in-progress: false")


class TestLinkcheckIsTriggeredNotAwaited(unittest.TestCase):
    """週更線同一個根因、同一個做法：lint 開工時自己觸發死鏈掃描，不靠緩衝猜延遲。

    2026-12-11 的排程班延遲 +17.2 小時，穿透 16.7 小時緩衝，lint 讀到上週報告；而它的
    新鮮度門檻是 8 天，7 天的舊報告照樣通過。
    """

    def setUp(self):
        self.workflow = LINKCHECK.read_text(encoding="utf-8")
        self.runbook = (REPO_ROOT / "docs" / "cloud-runbooks" / "weekly-lint.md").read_text(encoding="utf-8")

    def test_runbook_ensures_the_report_before_any_lint_step(self):
        ensure = self.runbook.find("python3 scripts/ensure_linkcheck.py")
        table = self.runbook.find("| skill ＋步驟標題 |")
        self.assertGreaterEqual(ensure, 0, "lint 沒有觸發死鏈掃描，又退回被動等排程")
        self.assertGreater(table, ensure, "要在 lint 各步之前：之後本機有未推的 commit，報告快轉不進來")

    def test_runbook_handles_a_scan_longer_than_one_bash_call(self):
        """全量掃描已到 13.3 分鐘，超過 Bash 單次 10 分鐘；沒有這句，每月全量週就讀不到新報告。"""
        line = next(l for l in self.runbook.splitlines() if "exit 2" in l)
        self.assertIn("再執行一次", line)

    def test_workflow_can_be_dispatched_and_keeps_the_schedule(self):
        self.assertRegex(self.workflow, r"(?m)^  workflow_dispatch:")
        self.assertTrue(re.findall(CRON_RE, self.workflow, flags=re.M))

    def test_every_step_after_the_gate_is_conditional(self):
        assert_gated(self, self.workflow, "ensure_linkcheck.py --check")

    def test_gate_sees_the_previous_runs_push(self):
        self.assertIn("ref: ${{ github.ref_name }}", self.workflow)
        self.assertRegex(self.workflow, r"concurrency:\n  group: weekly-linkcheck\n  cancel-in-progress: false")

    def test_a_crashed_scan_turns_the_job_red(self):
        """repo 裡一直有上週的報告，只驗檔案存在的話，掃描腳本崩潰仍是綠燈、沒人收到信。

        直接跑 workflow 裡「掃描」「驗報告」兩步的 shell，只把掃描腳本換成假的。
        """
        bash = find_bash()
        if not bash:
            self.skipTest("找不到 bash")
        steps = re.split(r"(?m)^      - name: ", self.workflow)
        scan, verify = (textwrap.dedent(next(s for s in steps if s.startswith(n)).split("        run: |\n", 1)[1])
                        for n in ("Check external links", "Verify report was produced"))
        scan = re.sub(r"python scripts/check_links\.py .*? --report", "python fake_scan.py --report", scan)
        self.assertIn("fake_scan.py", scan)
        report = ("{'checked_at':'2026-12-12','mode':'full','checked':1,'total_unique_links':1,"
                  "'dead':[],'anti_bot':[],'unverified':[]}")
        # 睡 1.1 秒：舊版 bash 的 -nt 只比到秒。真實掃描至少一分鐘，不受影響
        write = f"import json, time; time.sleep(1.1); json.dump({report}, open('data/link_health.json','w'))\n"
        for name, body, expect_ok in (("寫完報告、因有死鏈 exit 1", write + "raise SystemExit(1)\n", True),
                                      ("沒寫報告就崩潰", "raise RuntimeError('boom')\n", False)):
            with self.subTest(name), TemporaryDirectory() as t:
                root = Path(t)
                (root / "data").mkdir()
                old = root / "data" / "link_health.json"
                old.write_text(report.replace("'", '"'), encoding="utf-8")
                os.utime(old, (1_000_000_000, 1_000_000_000))      # 上週那份
                (root / "fake_scan.py").write_text(body, encoding="utf-8")
                env = {**os.environ, "RUNNER_TEMP": root.as_posix(), "PYTHONUTF8": "1",
                       "PATH": str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]}
                runs = [subprocess.run([bash, "-e", "-c", s], cwd=root, env=env, capture_output=True)
                        for s in (scan, verify)]
                rcs = [r.returncode for r in runs]
                outs = [(r.stdout + r.stderr).decode("utf-8", "replace") for r in runs]
                self.assertEqual(rcs[0], 0, "掃描步驟本身不紅，紅燈由驗報告那步決定")
                self.assertEqual(rcs[1] == 0, expect_ok, "\n".join(outs))

    def test_week_boundary_matches_the_cron(self):
        """「本週」由 source_scorecard 的排定時刻起算；只改 cron 一邊，gate 會擋錯週。"""
        sys.path.insert(0, str(REPO_ROOT / "scripts"))
        import source_scorecard as sc
        cron = re.findall(CRON_RE, self.workflow, flags=re.M)[0]
        self.assertEqual(
            cron, f"{sc.LINKCHECK_SLOT_MIN} {sc.LINKCHECK_SLOT_HOUR} * * {sc.LINKCHECK_SLOT_WEEKDAY + 1}")


class TestReplayCannotSilentlyCopyTheWrongDay(unittest.TestCase):
    """手動補跑仍然 `cp gathered_archive/<date>.json`，檔名差一個字就 replay 錯一天。

    這條測試在 2026-08-29 隨 v2 撤回被一起刪掉，但它與 v1/v2 無關——補跑路徑沒消失，
    護欄卻消失了。那是那一輪唯一淨減少的保護，由 reviewer 抓出後搬回。
    """

    def test_the_freshness_guard_still_checks_the_date(self):
        steps = (REPO_ROOT / ".claude" / "skills" / "news-digest" / "SKILL.md"
                 ).read_text(encoding="utf-8")
        self.assertIn("確認 `date` 等於 TARGET_DATE 且 `items` 非空", steps)


class TestCloudRoutinesDoNotCollide(unittest.TestCase):
    """兩個會 push 的雲端 routine 排在同一小時 → 非快轉推送被打掉，而且是靜默的。

    2026-08-29 移動排程時親自踩到：watchdog-push 移到 01:30，沒注意 weekly-wiki-lint
    就排在 01:00 週六。
    """

    def test_pushing_routines_do_not_overlap(self):
        """比的是**佔用區間**，不是起跑點的距離。

        門檻曾寫死 1 小時，於是 watchdog-push 排在 23:00 會通過——而每日 routine
        22:00 起跑、最長跑 2 小時，那正是該 trigger 檔的 _cron_note 明文記載「會在
        pipeline 還沒跑完時相撞」的配置。護欄放行了文件已裁定為錯的設定。
        """
        occupied = _occupied()
        for a, ia in occupied.items():
            for b, ib in occupied.items():
                if a <= b:            # <= 而非 <：同一個 routine 的多班次也要互比
                    for i, (sa, ea) in enumerate(ia):
                        for j, (sb, eb) in enumerate(ib):
                            if a == b and i >= j:
                                continue
                            # 各自往前後繞一圈，處理跨 UTC 午夜的區間
                            overlap = any(sa < eb + k and sb + k < ea for k in (-24, 0, 24))
                            self.assertFalse(
                                overlap,
                                f"{a}（{sa:.2f}–{ea:.2f}h）與 {b}（{sb:.2f}–{eb:.2f}h）"
                                "佔用區間重疊，兩者都會 push 同一個 repo")


class TestDataActuallyLands(unittest.TestCase):
    def test_push_retries_with_rebase(self):
        """裸 push 會在兩分鐘視窗內被任何併發推送打掉，當天抓料整包不落地。"""
        body = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("git pull --rebase", body)
        # 2026-09-22 事故：裸 rebase 在整頁覆寫的 skill-interest-watch.md 衝突，
        # 三次重試全在半套 rebase 狀態下重跑，抓料整包不落地。GATHER_PATHS 全是
        # 本 run 重產的機器檔，衝突時本 run 版本（rebase 的 theirs）必須自動勝出，
        # 且 rebase 失敗要 abort 回乾淨狀態再重試。
        self.assertIn("git pull --rebase -X theirs origin master || git rebase --abort", body)
        # 重試耗盡必須讓 job 失敗——GitHub 寄信是本系統唯一的主動告警管道
        self.assertIn("::error::", body)
        self.assertIn("exit 1", body)


if __name__ == "__main__":
    unittest.main()
