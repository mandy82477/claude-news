"""web reader 搜尋排序與週報行內文字 — app.js 純函式的行為契約。

做法同 test_web_router.py：從 app.js 抽出函式原始碼交給 node 跑，測真的程式碼。
沒有 node 的環境跳過。

- rankSearch：查詢以空白拆詞、每個詞都要命中；封存頁與舊日報降權，現行 wiki 頁在前；
  內文命中次數多的在前；同分時日期新的在前；中文問句整串找不到時退回 2 字元片段。
- weeklyInlineText：行內 code 與 markdown 連結要轉成 HTML，不露出原始語法；其餘照樣跳脫。
"""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
APP_JS = ROOT / "web_reader" / "assets" / "app.js"

CORPUS = [
    {"id": "claude-code-archive", "type": "entity", "name": "Claude Code——原始條目封存",
     "summary": "", "text": "rate limit rate limit rate limit auto mode auto mode advisor advisor"},
    {"id": "claude-code-known-issues", "type": "entity", "name": "Claude Code 已知問題",
     "summary": "", "text": "遇到 rate limit 怎麼辦。auto mode 會卡住。advisor 關閉。"},
    {"id": "model-comparison", "type": "topic", "name": "Claude 模型選型對照",
     "summary": "", "text": "auto 路由怎麼選"},
    {"id": "community-integrations", "type": "topic", "name": "社群做法：MCP、plugin 與外部工具整合",
     "summary": "", "text": "MCP server 的設定寫在 .mcp.json，怎麼接見下表"},
    {"id": "2026-08-31", "type": "digest", "name": "2026-08-31 日報",
     "summary": "", "text": "auto mode 上線。auto mode 預設開。rate limit 調整"},
    {"id": "2026-12-22", "type": "digest", "name": "2026-12-22 日報",
     "summary": "", "text": "auto mode 上線。auto mode 預設開。rate limit 調整"},
    {"id": "page-old", "type": "entity", "name": "舊頁", "summary": "", "text": "zebra 一次"},
    {"id": "page-new", "type": "entity", "name": "新頁", "summary": "", "text": "zebra 一次"},
    {"id": "page-many", "type": "entity", "name": "多次頁", "summary": "", "text": "zebra zebra zebra zebra"},
]
DATES = {"page-old": "2026-08-01", "page-new": "2026-12-20", "page-many": "2026-01-01",
         "claude-code-known-issues": "2026-12-22"}


def _extract(js: str, name: str) -> str:
    m = re.search(r"\n  function " + name + r"\([^)]*\) \{\n.*?\n  \}\n", js, re.S)
    assert m, f"app.js 缺 {name}()——改名就必須同步本測試"
    return m.group(0)


@unittest.skipUnless(shutil.which("node"), "需要 node 才能執行 app.js 片段")
class TestWebSearch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        js = APP_JS.read_text(encoding="utf-8")
        cls.src = (
            _extract(js, "esc") + _extract(js, "searchTerms") + _extract(js, "rankSearch")
            + "function wikilinkButtonHtml(p) { return '<WL:' + p + '>'; }\n"
            + _extract(js, "weeklyInlineText")
            + "const CORPUS = " + json.dumps(CORPUS, ensure_ascii=False) + ";\n"
            + "const DATES = " + json.dumps(DATES) + ";\n"
            + "const ids = q => rankSearch(CORPUS, q, DATES).map(r => r.item.id);\n"
        )

    def run_js(self, expr: str):
        script = self.src + "\nprocess.stdout.write(JSON.stringify(" + expr + "));"
        out = subprocess.run(["node", "-e", script], capture_output=True, text=True,
                             encoding="utf-8", timeout=20)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)

    def test_current_wiki_page_beats_archive_and_old_digest(self):
        for q in ("auto mode", "rate limit", "advisor"):
            ids = self.run_js(f"ids({json.dumps(q)})")
            self.assertEqual(ids[0], "claude-code-known-issues", f"{q}: {ids}")
            self.assertIn("claude-code-archive", ids, "封存頁是降權，不是搜不到")

    def test_recent_digest_before_old_digest(self):
        ids = self.run_js("ids('auto mode')")
        self.assertLess(ids.index("2026-12-22"), ids.index("2026-08-31"))

    def test_terms_are_anded_and_latin_term_needs_whole_word_in_title(self):
        ids = self.run_js("ids('auto mode')")
        self.assertNotIn("model-comparison", ids, "mode 不該咬到 model 就算命中")

    def test_cjk_question_falls_back_to_bigrams(self):
        ids = self.run_js("ids('MCP 怎麼設定')")
        self.assertEqual(ids[:1], ["community-integrations"])

    def test_hit_count_then_recency(self):
        self.assertEqual(self.run_js("ids('zebra')"), ["page-many", "page-new", "page-old"])

    def test_empty_query(self):
        self.assertEqual(self.run_js("ids('   ')"), [])

    def test_weekly_inline_code_and_link(self):
        html = self.run_js(
            "weeklyInlineText('`/advisor` 關閉（[更新紀錄](https://example.com/a?b=1)）見 [[topics/x|某頁]] <b>')")
        self.assertIn("<code>/advisor</code>", html)
        self.assertIn('<a href="https://example.com/a?b=1" target="_blank" rel="noopener">更新紀錄</a>', html)
        self.assertIn("<WL:topics/x|某頁>", html)
        self.assertIn("&lt;b&gt;", html)
        self.assertNotIn("`", html)
        self.assertNotIn("](", html)

    def test_weekly_inline_leaves_non_http_link_as_text(self):
        html = self.run_js("weeklyInlineText('[x](javascript:alert(1))')")
        self.assertNotIn("<a ", html)


if __name__ == "__main__":
    unittest.main()
