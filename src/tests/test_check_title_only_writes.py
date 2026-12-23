"""Tests for scripts/check_title_only_writes.py 與派工包的「可讀內文：無」標記。

守的是：歸因列對到只有標題的原料要紅並點名頁與標題；同組另一則有內文、主編補了
summary_override、專頁定向條目、投資分析記者的歸因這四種不擋；生效日前只警示；
派工包與檢查用同一份判定，包上標了的才會被擋。
"""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from tests._helpers import load_script_module

ctw = load_script_module("check_title_only_writes")
bip = ctw.bip

LONG = "這是一段足夠長的原文摘要，寫出了事件的數字、當事人與原因，記者讀得到內文可以下筆。"
ON = "2099-01-02"  # 一定在生效日之後


def item(url, title, summary="", source="Google News / X", topic="", dedup=""):
    return {"title": title, "url": url, "source": source, "summary": summary, "published": "01/02 03:04 UTC",
            "score": 0, "score_unit": "", "source_count": 1, "topic": topic, "dedup_key": dedup}


def routing(**cats):
    return {u: {"categories": c, "summary_override": ""} for u, c in cats.items()}


A, B, C = "https://a.test/1", "https://b.test/2", "https://c.test/3"


class TestViolations(unittest.TestCase):
    def test_title_only_attribution_is_named(self):
        items = [item(A, "Dario says golden retriever - BI")]
        got = ctw.violations([("人物", "entities/dario-amodei", A, "")], items, routing(**{A: ["人物"]}))
        self.assertEqual(len(got), 1)
        self.assertIn("entities/dario-amodei", got[0])
        self.assertIn("golden retriever", got[0])

    def test_readable_item_passes(self):
        items = [item(A, "Alpha ships widget", LONG)]
        self.assertEqual(ctw.violations([("功能", "entities/x", A, "")], items, routing(**{A: ["功能"]})), [])

    def test_group_sibling_with_body_clears_it(self):
        items = [item(A, "Alpha ships widget - Outlet", dedup="k"), item(B, "Alpha ships widget today", LONG, dedup="k")]
        r = routing(**{A: ["功能"], B: ["功能"]})
        self.assertEqual(ctw.violations([("功能", "entities/x", A, "")], items, r), [])

    def test_sibling_in_another_packet_does_not_clear_it(self):
        """有內文的那則只派給商業，功能記者的包裡看不到——對功能記者仍是只有標題。"""
        items = [item(A, "Alpha ships widget - Outlet", dedup="k"), item(B, "Alpha ships widget today", LONG, dedup="k")]
        r = routing(**{A: ["功能"], B: ["商業"]})
        self.assertEqual(len(ctw.violations([("功能", "entities/x", A, "")], items, r)), 1)

    def test_summary_override_clears_it(self):
        items = [item(A, "Alpha ships widget - Outlet")]
        r = routing(**{A: ["功能"]})
        r[A]["summary_override"] = LONG
        self.assertEqual(ctw.violations([("功能", "entities/x", A, "")], items, r), [])

    def test_topic_watch_item_is_exempt(self):
        items = [item(A, "Researcher leaves Lab for Rival - Outlet", topic="ai-talent-flow")]
        self.assertEqual(ctw.violations([("商業", "topics/ai-talent-flow", A, "")], items, routing(**{A: ["商業"]})), [])

    def test_market_reporter_is_exempt(self):
        items = [item(A, "Anthropic stock falls 8% - Outlet")]
        self.assertEqual(ctw.violations([("投資分析", "topics/market-signals", A, "")], items,
                                        routing(**{A: ["商業"]})), [])

    def test_url_not_in_archive_is_ignored(self):
        self.assertEqual(ctw.violations([("功能", "entities/x", "https://other.test/", "")], [], {}), [])


class TestPacketCarriesTheSameMark(unittest.TestCase):
    def _packets(self, items, r):
        for v in r.values():
            v.setdefault("reason", "")
            v.setdefault("note", "")
        return bip.build_packets(ON, items, r, "# 日報\n", [], [])

    def test_mark_only_on_title_only_items(self):
        items = [item(A, "Alpha ships widget - Outlet"), item(B, "Bravo raises prices for teams", LONG)]
        text = self._packets(items, routing(**{A: ["功能"], B: ["功能"]}))["功能"][0]
        a_block, b_block = text.split("### Bravo")[0], text.split("### Bravo")[1]
        self.assertIn(bip.NO_BODY_LINE, a_block)
        self.assertNotIn(bip.NO_BODY_LINE, b_block)

    def test_topic_item_not_marked(self):
        items = [item(A, "Researcher leaves Lab for Rival - Outlet", topic="ai-talent-flow")]
        text = self._packets(items, routing(**{A: ["商業"]}))["商業"][0]
        self.assertNotIn(bip.NO_BODY_LINE, text)
        self.assertIn("專頁定向", text)

    def test_excluded_packet_not_marked(self):
        items = [item(A, "Alpha ships widget - Outlet"), item(C, "Unrelated charlie story - Outlet")]
        r = routing(**{A: ["功能"], C: []})
        r[C]["reason"] = "與 Claude 無關"
        self.assertNotIn(bip.NO_BODY_LINE, self._packets(items, r)["排除"][0])


REPORT = """## [人物] 記者回報
更新頁面：entities/dario-amodei
feature-radar 新增：無
index.md 狀態變更：無
新增頁面：無
同步自查：不適用
待查證命中處置：無命中
轉知處置：無待接手
分類回退：無
來源歸因：
google-news | 人物 | entities/dario-amodei | {url} | Dario says golden retriever
"""


class TestMain(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        (self.dir / "archive").mkdir()
        (self.dir / "reports").mkdir()

    def _run(self, date, summary="", with_reports=True, ledger_rows=()):
        (self.dir / "archive" / f"{date}.json").write_text(
            json.dumps({"items": [item(A, "Dario says golden retriever - BI", summary)]}), encoding="utf-8")
        (self.dir / "log.jsonl").write_text(json.dumps(
            {"date": date, "url": A, "title": "t", "source": "s", "summary": "", "categories": ["人物"],
             "reason": ""}) + "\n", encoding="utf-8")
        (self.dir / "att.jsonl").write_text("".join(json.dumps(r) + "\n" for r in ledger_rows), encoding="utf-8")
        argv = ["--archive-dir", str(self.dir / "archive"), "--log", str(self.dir / "log.jsonl"),
                "--attribution", str(self.dir / "att.jsonl")]
        if date:
            argv += ["--date", date]
        if with_reports:
            (self.dir / "reports" / "人物.md").write_text(REPORT.format(url=A), encoding="utf-8")
            argv += ["--reports", str(self.dir / "reports")]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ctw.main(argv)
        return rc, buf.getvalue()

    def test_report_attribution_of_title_only_item_fails(self):
        rc, out = self._run(ON)
        self.assertEqual(rc, 1, out)
        self.assertIn("entities/dario-amodei", out)
        self.assertIn("FAIL", out.splitlines()[-1])

    def test_readable_item_passes(self):
        rc, out = self._run(ON, LONG)
        self.assertEqual(rc, 0, out)
        self.assertTrue(out.splitlines()[-1].startswith("OK"))

    def test_before_enforce_date_only_warns(self):
        rc, out = self._run("2026-12-23")
        self.assertEqual(rc, 0, out)
        self.assertTrue(out.splitlines()[-1].startswith("WARN"))

    def test_missing_archive_is_skipped(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ctw.main(["--date", ON, "--archive-dir", str(self.dir / "archive"),
                           "--log", str(self.dir / "nolog.jsonl"), "--reports", str(self.dir / "reports")])
        self.assertEqual(rc, 0)
        self.assertIn("跳過", buf.getvalue())

    def test_ledger_audit_never_blocks(self):
        """歸因帳 append only：已落帳的列改不了，稽核只印不擋。"""
        row = {"date": ON, "source": "google-news", "category": "人物", "page": "entities/dario-amodei",
               "item_url": A, "item_title": "Dario says golden retriever"}
        (self.dir / "archive" / f"{ON}.json").write_text(
            json.dumps({"items": [item(A, "Dario says golden retriever - BI")]}), encoding="utf-8")
        (self.dir / "log.jsonl").write_text(json.dumps(
            {"date": ON, "url": A, "categories": ["人物"], "reason": ""}) + "\n", encoding="utf-8")
        (self.dir / "att.jsonl").write_text(json.dumps(row) + "\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ctw.main(["--archive-dir", str(self.dir / "archive"), "--log", str(self.dir / "log.jsonl"),
                           "--attribution", str(self.dir / "att.jsonl")])
        self.assertEqual(rc, 0)
        self.assertIn("1 筆", buf.getvalue().splitlines()[-1])

    def test_real_ledger_is_green(self):
        """既有帳面不溯及：真帳本上跑稽核與最近一天都不得紅。"""
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(ctw.main([]), 0)
            self.assertEqual(ctw.main(["--date", "2026-12-23"]), 0)


if __name__ == "__main__":
    unittest.main()
