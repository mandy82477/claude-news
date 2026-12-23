"""來源關鍵字與靜默失效的防線：API 發行說明新版面、產品線查詢詞、廠商 feed 預篩、連續零產出警示。"""
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

import check_gather_health as health  # noqa: E402
from news_aggregator import watch_terms  # noqa: E402
from news_aggregator.sources import api_docs, blogroll  # noqa: E402

NEW_PAGE = '''
<h3 id="december-18-2026">December 18, 2026</h3>
<!--$--><ul class="docs-public-part">
<li id="mcp-tool-images-beta" data-note-title="Images from MCP tools">We&#39;ve launched images in beta.</li>
<li id="p-384-tls-certificates" data-note-title="TLS certificates are changing">The API will require <code>TLS 1.3</code>.
<ul><li>nested detail</li></ul></li>
</ul>
<h3 id="december-17-2026">December 17, 2026</h3>
<ul><li id="efs" data-note-title="Safeguards">One note.</li></ul>
'''
OLD_PAGE = '<h3 id="august-7-2026"><div>August 7, 2026</div></h3><ul><li>first</li><li>second</li></ul>'


class ApiDocsParse(unittest.TestCase):
    def test_new_layout_one_item_per_note(self):
        days = api_docs._DAY_RE.findall(NEW_PAGE)
        self.assertEqual([d[0] for d in days], ["december-18-2026", "december-17-2026"])
        notes = api_docs._NOTE_RE.findall(days[0][2])
        self.assertEqual([n[0] for n in notes], ["mcp-tool-images-beta", "p-384-tls-certificates"])
        self.assertIn("TLS 1.3", api_docs._strip_html(notes[1][2]))
        self.assertIn("nested detail", api_docs._strip_html(notes[1][2]))  # 巢狀 <li> 不切斷
        self.assertEqual(len(api_docs._NOTE_RE.findall(days[1][2])), 1)

    def test_old_layout_still_parses(self):
        days = api_docs._DAY_RE.findall(OLD_PAGE)
        self.assertEqual(days[0][:2], ("august-7-2026", "August 7, 2026"))
        self.assertEqual(api_docs._NOTE_RE.findall(days[0][2]), [])

    def test_unparseable_page_logs_warning(self):
        """抓得到卻解析不出＝搬家。必須留下 warning，main 才會把來源標成失敗。"""
        class R:
            text = "<html>moved</html>"
            def raise_for_status(self): pass
        orig = api_docs.requests.get
        api_docs.requests.get = lambda *a, **k: R()
        try:
            with self.assertLogs(api_docs.logger, level="WARNING"):
                self.assertEqual(api_docs.ApiDocs().fetch(), [])
        finally:
            api_docs.requests.get = orig


class ZeroStreak(unittest.TestCase):
    def rows(self, counts):
        return [{"date": f"2026-12-{i+1:02d}", "sources": {"S": {"ok": True, "gathered": c}}}
                for i, c in enumerate(counts)]

    def test_flags_only_trailing_run_at_threshold(self):
        self.assertEqual(health.zero_streaks(self.rows([3] + [0] * 14)), {"S": 14})
        self.assertEqual(health.zero_streaks(self.rows([3] + [0] * 13)), {})
        self.assertEqual(health.zero_streaks(self.rows([0] * 20 + [1])), {})

    def test_same_day_reruns_take_max_and_unrun_days_skip(self):
        rows = self.rows([0] * 14)
        rows.append({"date": "2026-12-14", "sources": {"S": {"ok": True, "gathered": 2}}})
        self.assertEqual(health.zero_streaks(rows), {})
        rows = self.rows([0] * 14) + [{"date": "2026-12-15", "sources": {"S": {"ok": None, "gathered": 0}}}]
        self.assertEqual(health.zero_streaks(rows), {"S": 14})


class WatchTerms(unittest.TestCase):
    def test_names_come_from_live_model_and_tool_pages(self):
        names = watch_terms.product_names()
        self.assertIn("Claude Code", names)
        self.assertTrue(any(n.startswith("Claude Opus") for n in names))
        self.assertTrue(all(n.startswith("Claude ") for n in names))

    def test_multi_version_title_takes_latest(self):
        self.assertEqual(watch_terms._latest_version_name("Claude Fable 5、5.1 與 5.2"), "Claude Fable 5.2")
        self.assertEqual(watch_terms._latest_version_name("Claude Duet"), "Claude Duet")

    def test_queries_chunked_and_skip_fixed(self):
        qs = watch_terms.google_news_queries(["Claude Code"] + [f"Claude P{i}" for i in range(7)])
        self.assertEqual(len(qs), 2)
        self.assertNotIn("Claude Code", " ".join(qs))
        self.assertEqual(watch_terms.model_version_terms(["Claude Opus 5.6", "Claude Duet"]), ["Opus 5.6"])

    def test_missing_index_degrades_to_empty(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(watch_terms.product_names(Path(d) / "nope.md"), [])


class VendorKeywords(unittest.TestCase):
    def test_own_keywords_override_default(self):
        self.assertTrue(blogroll._matches_keywords("Copilot coding agent GA", "", ["coding agent"]))
        self.assertFalse(blogroll._matches_keywords("Notification email fix", "", ["coding agent"]))

    def test_every_topic_feed_has_keywords(self):
        """廠商 feed 不套一般關鍵字閘；沒有自帶 keywords 就等於整個新聞室照單全收。"""
        for b in blogroll._load_blogs():
            if b.get("topic"):
                self.assertTrue(b.get("keywords"), b.get("slug"))


if __name__ == "__main__":
    unittest.main()
