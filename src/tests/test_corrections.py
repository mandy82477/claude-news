"""corrections.py 測試 — 更正小帳的比對、分組、到期與帳檔行為（全用臨時目錄，不碰正式帳）。"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import corrections  # noqa: E402


class CorrectionsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.wiki = Path(tmp.name) / "wiki"
        self.ledger = Path(tmp.name) / "data" / "corrections.jsonl"
        self.page("topics/a.md", "占位\n")

    def page(self, rel: str, text: str) -> None:
        path = self.wiki / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def run_cli(self, cmd: str, *args: str, today: str = "2026-12-27") -> str:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = corrections.main([cmd, "--wiki", str(self.wiki), "--ledger", str(self.ledger),
                                     "--today", today, *args])
        self.assertEqual(code, 0)
        return out.getvalue()

    def add(self, *terms: str, page: str = "topics/a", none=(), today: str = "2026-12-27") -> str:
        extra = ["--none", *none] if none else []
        return self.run_cli("add", "--page", page, "--terms", *terms, *extra,
                            "--new", "新說法", "--source", "來源", today=today)

    def assert_rejected(self, *argv: str) -> str:
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as ctx:
            self.run_cli(*argv)
        self.assertNotEqual(ctx.exception.code, 0)
        self.assertFalse(self.ledger.exists(), "參數錯誤不得留下帳")
        return err.getvalue()

    def scan(self, *terms: str, none=()):
        return corrections.scan(self.wiki, list(terms), list(none))

    # ---- 比對 ----

    def test_同一行共現才算且大小寫不敏感(self):
        self.page("topics/a.md", "enterprise 仍未列入\nEnterprise 可用\n別的未列入\n")
        current, history = self.scan("Enterprise", "未列入")
        self.assertEqual(current, ["wiki/topics/a.md:1: enterprise 仍未列入"])
        self.assertEqual(history, [])

    def test_none_of_排除(self):
        self.page("topics/a.md", "Duet 未列入\nDuet 原寫未列入，現為 Private Beta\n")
        current, _ = self.scan("Duet", "未列入", none=["private beta"])
        self.assertEqual([h.split(":")[1] for h in current], ["1"])

    def test_log_永遠排除但同名子目錄檔不排除(self):
        self.page("log.md", "Duet 未列入\n")
        self.page("topics/log.md", "Duet 未列入\n")
        current, history = self.scan("Duet", "未列入")
        self.assertEqual([h.split(":")[0] for h in current + history], ["wiki/topics/log.md"])

    def test_長行截斷仍看得到命中詞(self):
        self.page("topics/a.md", "Duet" + "前" * 500 + "Duet 的方案未列入" + "後" * 500 + "\n")
        hit = self.scan("Duet", "未列入")[0][0]
        self.assertIn("Duet 的方案未列入", hit)
        self.assertLess(len(hit), 250)

    # ---- 分組 ----

    def test_封存檔與日期列歸歷史(self):
        self.page("topics/a-archive.md", "Duet 未列入\n")
        self.page("topics/a.md",
                  "| 2026-12-10 | Duet 未列入 |\n"
                  "| **12-10** | Duet 未列入 |\n"
                  "| Duet | 2026-12-10 | 未列入 |\n")
        current, history = self.scan("Duet", "未列入")
        self.assertEqual([h.split(": ")[0] for h in current], ["wiki/topics/a.md:3"])
        self.assertEqual([h.split(": ")[0] for h in history],
                         ["wiki/topics/a-archive.md:1", "wiki/topics/a.md:1", "wiki/topics/a.md:2"])

    def test_歷史節含子節且遇同級標題結束(self):
        self.page("topics/a.md",
                  "## 現況\nDuet 未列入\n"
                  "## 📜 歷史記錄\n### 2026-12\n- Duet 未列入\n"
                  "```\n# 註解不是標題\n```\n- Duet 未列入\n"
                  "## 相關議題\nDuet 未列入\n")
        current, history = self.scan("Duet", "未列入")
        self.assertEqual([h.split(":")[1] for h in current], ["2", "11"])
        self.assertEqual([h.split(":")[1] for h in history], ["5", "9"])

    # ---- 帳檔 ----

    def test_add_登記欄位並立刻印命中且不改_wiki(self):
        self.page("topics/a.md", "Duet 未列入\n")
        out = self.add("Duet", "未列入", page="wiki/topics/a.md", none=["beta"])
        self.assertIn("現況頁：1 行", out)
        self.assertIn("wiki/topics/a.md:1: Duet 未列入", out)
        self.assertEqual(out.splitlines()[-1], "回掃摘要：#1 現況 1 行／歷史 0 行")
        self.assertEqual(self.run_cli("rescan").splitlines()[-1],
                         "回掃摘要（rescan 剩餘）：#1 現況 1 行／歷史 0 行")
        self.assertEqual(json.loads(self.ledger.read_text(encoding="utf-8")), {
            "date": "2026-12-27", "page": "topics/a", "all_of": ["Duet", "未列入"],
            "none_of": ["beta"], "new": "新說法", "source": "來源", "expires": "2027-02-25"})
        self.assertEqual((self.wiki / "topics/a.md").read_text(encoding="utf-8"), "Duet 未列入\n")

    def test_帳檔只_append_且補上缺的行尾換行(self):
        self.add("甲", "乙")
        first = self.ledger.read_text(encoding="utf-8").rstrip("\n")
        self.ledger.write_text(first, encoding="utf-8")
        self.add("丙", "丁")
        lines = self.ledger.read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], first)
        self.assertEqual([json.loads(x)["all_of"] for x in lines], [["甲", "乙"], ["丙", "丁"]])

    def test_到期條目不重掃也不列出(self):
        self.page("topics/a.md", "舊甲 舊乙\n新甲 新乙\n")
        self.add("舊甲", "舊乙", today="2026-10-01")  # 到期 2026-11-30
        self.add("新甲", "新乙", today="2026-12-01")
        for cmd in ("rescan", "list"):
            out = self.run_cli(cmd)
            self.assertNotIn("舊甲", out)
            self.assertIn("新甲", out)
        self.assertIn("舊甲", self.run_cli("rescan", today="2026-11-30"), "到期當天仍算未到期")

    def test_rescan_可依編號或頁面篩選(self):
        self.page("topics/b.md", "占位\n")
        self.add("甲一", "甲二")
        self.add("乙一", "乙二", page="topics/b")
        for args in (("--id", "2"), ("--page", "topics/b")):
            out = self.run_cli("rescan", *args)
            self.assertIn("乙一", out)
            self.assertNotIn("甲一", out)

    def test_壞行略過不擋整本帳(self):
        self.add("甲", "乙")
        with self.ledger.open("a", encoding="utf-8") as fh:
            fh.write("{壞掉\n")
        self.add("丙", "丁")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            out = self.run_cli("list")
        self.assertIn("#1 ", out)
        self.assertIn("#3 ", out)
        self.assertIn("第 2 行", err.getvalue())

    def test_沒有帳檔時_rescan_與_list_正常結束(self):
        for cmd in ("rescan", "list"):
            self.assertIn("沒有符合", self.run_cli(cmd))
        self.assertFalse(self.ledger.exists())

    # ---- 參數錯誤 ----

    def test_少於兩個不同的詞報錯並提示取詞法(self):
        tail = ("--new", "x", "--source", "y")
        for terms in (["Duet"], ["Duet", "duet"], ["Duet", " "]):
            err = self.assert_rejected("add", "--page", "topics/a", "--terms", *terms, *tail)
            self.assertIn("取詞法", err)

    def test_頁面不存在報錯(self):
        err = self.assert_rejected("add", "--page", "a", "--terms", "甲", "乙",
                                   "--new", "x", "--source", "y")
        self.assertIn("找不到頁面", err)

    def test_正式帳逐行可讀(self):
        """data/corrections.jsonl 若存在，每一行都要是讀得懂的條目。"""
        if not corrections.LEDGER.exists():
            self.skipTest("尚未起帳")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            entries = corrections.load(corrections.LEDGER)
        self.assertEqual(err.getvalue(), "")
        for _, entry in entries:
            self.assertGreaterEqual(len(entry["all_of"]), 2)
            self.assertLessEqual(date.fromisoformat(entry["date"]), date.fromisoformat(entry["expires"]))


if __name__ == "__main__":
    unittest.main()
