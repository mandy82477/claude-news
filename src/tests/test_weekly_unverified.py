# -*- coding: utf-8 -*-
"""週報寫「只讀到標題／沒查到」之前，wiki 有沒有（W52 起，警告級）。

事故：W51 資安段引了 Vite 漏洞與 GitHub issue 假修復兩則報導，寫「兩則本刊都只讀到標題，
受影響的版本與手法沒查到，給不出升版建議」；同一週 wiki 的漏洞頁已經查到 CVE 編號與修補版本。
"""
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

import check_weekly_ledger as cwl  # noqa: E402

VITE = "https://www.csoonline.com/article/4260355/hackers-exploit-vite-flaw-to-steal-claude-code-codex-and-antigravity-credentials.html"
PARA = (f"**兩則資安報導要不要理？** 有人利用 Vite 的漏洞偷登入憑證（[CSO Online]({VITE})）；"
        "另一則見 [某站](https://example.com/in-wiki/)。兩則本刊都只讀到標題，手法沒查到。"
        "懷疑外流就重新登入（[官方文件](https://code.claude.com/docs/en/authentication.md)）。\n")


class Refs(unittest.TestCase):
    def test_只收觸發句之前的連結(self):
        refs = [r for _, r in cwl.unverified_refs(PARA)]
        self.assertIn(VITE, refs)
        self.assertIn("https://example.com/in-wiki/", refs)
        self.assertFalse(any("authentication" in r for r in refs))   # 句子之後的官方文件不算

    def test_CVE_編號也收(self):
        refs = cwl.unverified_refs("CVE-2026-140097 細節不明，等官方公告。\n")
        self.assertEqual(refs, [("細節不明", "CVE-2026-140097")])

    def test_沒有觸發字眼就不收(self):
        self.assertEqual(cwl.unverified_refs(f"有人利用漏洞（[CSO]({VITE})）。\n"), [])

    def test_註解裡的不算(self):
        self.assertEqual(cwl.unverified_refs("<!-- 查證：CVE-2026-1 沒查到 -->\n"), [])

    def test_短路徑不拿來比標題(self):
        self.assertEqual(cwl._url_slug("https://claude.com/pricing"), "")
        self.assertTrue(cwl._url_slug(VITE).startswith("hackers-exploit-vite"))


class Check(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        root = Path(self._td.name)
        self.weekly, self.wiki = root / "weekly", root / "wiki"
        (self.wiki / "topics").mkdir(parents=True)
        self.weekly.mkdir()
        (self.wiki / "topics" / "vulns.md").write_text(
            "# 漏洞頁\n\nVite 漏洞（CVE-2026-140097），修補版 6.4.6。\n", encoding="utf-8")
        (self.wiki / "topics" / "other.md").write_text(
            "# 另一頁\n\n（[某站](https://example.com/in-wiki)）\n", encoding="utf-8")
        (self.wiki / "log.md").write_text(f"# log\n\n{VITE}\n", encoding="utf-8")
        self.ledger = root / "attr.jsonl"
        self.ledger.write_text(
            '{"date": "2026-12-14", "page": "topics/vulns", "item_url": "https://news.google.com/rss/articles/CBMi", '
            '"item_title": "Hackers exploit Vite flaw to steal Claude Code, Codex, and Antigravity credentials - CSO Online"}\n',
            encoding="utf-8")

    def tearDown(self):
        self._td.cleanup()

    def _run(self, issue: str, text: str):
        (self.weekly / f"{issue}.md").write_text(text, encoding="utf-8")
        report: list[str] = []
        ok = cwl.check_unverified_claims(report, self.weekly, self.wiki, self.ledger)
        return ok, report

    def test_連結在頁內或帳本記著同標題都提示頁名_且不擋(self):
        ok, report = self._run("2026-W52", PARA)
        self.assertTrue(ok)
        self.assertEqual(len(report), 2)
        self.assertTrue(all(r.lstrip().startswith("⚠") for r in report))
        self.assertTrue(any("wiki 已有：漏洞頁" in r for r in report))    # 帳本標題對上原文網址
        self.assertTrue(any("wiki 已有：另一頁" in r for r in report))    # 連結就在頁內
        self.assertFalse(any("log" in r for r in report))                 # log 不是讀者頁

    def test_CVE_編號對到頁(self):
        _, report = self._run("2026-W52", "CVE-2026-140097 的修補版本沒查到。\n")
        self.assertEqual(len(report), 1)
        self.assertIn("wiki 已有：漏洞頁", report[0])

    def test_wiki_沒有就不出聲(self):
        _, report = self._run("2026-W52", "這則只讀到標題（[某站](https://example.com/unknown-story-nobody-filed-yet)）。\n")
        self.assertEqual(report, [])

    def test_W51_以前不回溯(self):
        _, report = self._run("2026-W51", PARA)
        self.assertEqual(report, [])

    def test_現有週報不因本項變紅(self):
        report: list[str] = []
        self.assertTrue(cwl.check_unverified_claims(report))
        self.assertFalse(any("❌" in r for r in report))


if __name__ == "__main__":
    unittest.main()
