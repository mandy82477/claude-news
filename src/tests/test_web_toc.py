"""web reader 頁內目錄、頁內連結與相關純函式 — 從 app.js 抽原始碼交給 node 跑（同 test_web_router.py）。

- tocLabel：去尾端括號、去認得的來源名、截長；人名與產品名前綴不能被當成來源拿掉。
- tocListHtml：h2 全列；h3 超過 12 則的節不列清單，只留「正在讀」一行。
- inPageHash：正文 `[文字](#錨點)` 改寫成和目錄同一種路由網址，不是頁內錨點回 null。
- prepMarkdown：全形標點收尾的粗體、程式碼裡的 [[…]] 與 **。
- cellSortValue／kvTableKind／pplBuildIssues：「⚠️ 高／中」分得出高低、速答表命中、子頁併回母頁。
沒有 node 的環境跳過。
"""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JS = (ROOT / "web_reader" / "assets" / "app.js").read_text(encoding="utf-8")


def _fn(name: str) -> str:
    m = re.search(r"\n  function " + name + r"\([^\n]*\) \{\n.*?\n  \}\n", JS, re.S)
    assert m, f"app.js 缺 {name}()——改名就必須同步本測試"
    return m.group(0)


def _const(name: str) -> str:
    m = re.search(r"\n  const " + name + r" = .*?;[^\n]*\n", JS, re.S)
    assert m, f"app.js 缺常數 {name}——改名就必須同步本測試"
    return m.group(0)


SRC = "".join(
    [_const(c) for c in ("ROUTE_VIEWS", "TOC_LABEL_MAX", "TOC_SOURCES", "TOC_SUB_MAX")]
    + [_fn(f) for f in ("esc", "parseRoute", "routeHash", "splitTailParen", "isSourcePrefix", "clipLabel",
                        "tocLabel", "tocGroups", "tocListHtml", "inPageHash", "prepMarkdown", "fixCjkBold",
                        "cellSortValue", "kvTableKind", "pplBuildIssues")]
)


@unittest.skipUnless(shutil.which("node"), "需要 node 才能執行 app.js 片段")
class TestWebToc(unittest.TestCase):
    def run_js(self, expr: str, setup: str = ""):
        script = f"{SRC}\n{setup}\nprocess.stdout.write(JSON.stringify({expr}));"
        out = subprocess.run(["node", "-"], input=script, capture_output=True, text=True,
                             encoding="utf-8", timeout=20)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)

    def label(self, text, *args):
        return self.run_js(f"tocLabel(...{json.dumps([text, *args])})")

    # ── 短標籤 ──
    def test_label_drops_tail_parens_and_source(self):
        self.assertEqual(self.label("⭐ 現在值得跟的三件（最後輪替 2026-12-12）"), "現在值得跟的三件")
        self.assertEqual(self.label("Quick Write（Claude Desktop（口述）打字，beta）", True), "Quick Write")
        self.assertEqual(self.label("BBC（經 Hacker News）：奇點已啟動（2026-12-17 新增）", True), "12-17 奇點已啟動")
        self.assertEqual(self.label("💰 Bloomberg／Yahoo Finance：估值上調（2026-12-15）", True), "12-15 估值上調")

    def test_label_keeps_people_and_products(self):
        for t in ("Jack Clark（BBC／NPR）：關閉開關", "Claude Code v2.1.352：堆疊審查", "趨勢一：變便宜"):
            self.assertEqual(self.label(t), t)

    def test_label_clips_and_keep_paren(self):
        got = self.label("一" * 40)
        self.assertEqual(got, "一" * 18 + "…")
        self.assertEqual(self.label("🆕 最新功能（2026-12）", False, True), "最新功能（2026-12）")
        self.assertEqual(self.label("（只有括號）"), "（只有括號）")

    # ── 清單 ──
    def test_list_expands_small_groups_only(self):
        def items(n):
            return [{"id": "h", "text": "H", "label": "H", "sub": False}] + [
                {"id": f"s{i}", "text": f"S{i}", "label": f"S{i}", "sub": True} for i in range(n)]
        small = self.run_js(f"tocListHtml(tocGroups({json.dumps(items(12))}), it => '#' + it.id)")
        self.assertEqual(small.count("wtoc__a--sub"), 12)
        self.assertIn('<div class="wtoc__subs" hidden>', small)
        big = self.run_js(f"tocListHtml(tocGroups({json.dumps(items(13))}), it => '#' + it.id)")
        self.assertEqual(big.count("wtoc__a--sub"), 1)
        self.assertIn("wtoc__a--now", big)
        self.assertIn(">13</span>", big)

    # ── 頁內連結 ──
    def test_in_page_hash(self):
        expr = "inPageHash({}, 'coding-workflow-guide', {})"
        got = self.run_js(expr.format("'#6-%E6%B8%AC%E8%A9%A6'", "raw => raw === '6-測試' ? '6. 測試' : raw"))
        self.assertEqual(self.run_js(f"parseRoute({json.dumps(got)})"),
                         {"view": "page", "id": "coding-workflow-guide", "anchor": "6. 測試"})
        self.assertEqual(self.run_js(expr.format("'#rank-swe'", "() => ''")), "#/wiki/coding-workflow-guide/rank-swe")
        for href in ("#/wiki/x", "#", "https://a.b/#c"):
            self.assertIsNone(self.run_js(expr.format(json.dumps(href), "r => r")))

    def test_in_page_links_wired_before_toc(self):
        body = JS[JS.index("async function renderWikiPage"):]
        self.assertLess(body.index("routeInPageLinks(id"), body.index("buildToc(id)"))

    # ── markdown 前處理 ──
    def test_cjk_bold_and_code(self):
        prep = lambda s: self.run_js(f"prepMarkdown({json.dumps(s)})")
        self.assertEqual(prep("**狀態怎麼看：**還在吵"), "<strong>狀態怎麼看：</strong>還在吵")
        self.assertEqual(prep("中文**「甲」**中文、**一般**粗體"), "中文<strong>「甲」</strong>中文、**一般**粗體")
        self.assertEqual(prep("跨行**甲\n乙。**丙"), "跨行<strong>甲\n乙。</strong>丙")
        self.assertEqual(prep("| **甲：**乙 | ** 不成對：**丙 ** |"), "| <strong>甲：</strong>乙 | ** 不成對：**丙 ** |")
        self.assertEqual(prep("- **甲\n- 乙：**丙"), "- **甲\n- 乙：**丙")
        for s in ("`a **b：**c [[x]]`", "```\n**b：**c [[x]]\n```"):
            self.assertEqual(prep(s), s)
        self.assertEqual(prep("[[a]] `[[b]]`"), "<WIKILINK>a</WIKILINK> `[[b]]`")

    # ── 表格 ──
    def test_severity_sort(self):
        self.assertEqual(self.run_js("['⚠️ 高','⚠️ 中','低','✅ 廣泛採用','⚠️ 存疑','高度對應'].map(cellSortValue)"),
                         [3, 2, 1, 3, 0, "高度對應"])

    def test_kv_table_kind(self):
        kind = lambda rows: self.run_js(f"kvTableKind({json.dumps(rows)})")
        self.assertEqual(kind([["你會問", "答案"], ["模型 ID 與升級會壞什麼", "x"]]), "ask")
        self.assertEqual(kind([["項目", "評分"], ["安全", "x"]]), "short")
        self.assertEqual(kind([["項目", "評分"], ["超過八個字的項目名稱", "x"]]), "")
        self.assertEqual(kind([["你會問", "答案", "依據"]]), "")

    def test_tools_filter_uses_tools_table(self):
        self.assertIn("findToolsTable(body)", JS[JS.index("window._setToolsFilter"):][:700])

    # ── 議題陣容 ──
    def test_issue_children_merge_into_parent(self):
        g = {"nodes": [{"id": "p"}, {"id": "q"}, {"id": "p-archive", "parent": "entities/p"},
                       {"id": "biz", "pageType": "topic"},
                       {"id": "biz-risks", "pageType": "topic", "parent": "topics/biz"}],
             "edges": [{"s": "p-archive", "d": "biz", "body": 1}, {"s": "p", "d": "biz-risks", "body": 2},
                       {"s": "q", "d": "biz-risks", "body": 1}]}
        got = self.run_js(f"pplBuildIssues({json.dumps(g)}).map(c => [c.id, [...c.links]])",
                          "const window = {}, ppl = {people: [{id:'p'},{id:'q'}]};")
        self.assertEqual(got, [["biz", [["p", 3], ["q", 1]]]])


if __name__ == "__main__":
    unittest.main()
