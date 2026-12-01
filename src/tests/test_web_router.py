"""web reader hash 路由與頁底「往哪去」分組 — app.js 純函式的行為契約。

做法同 test_web_header_strip.py：從 app.js 抽出函式原始碼交給 node 跑，測真的程式碼。
沒有 node 的環境跳過。

- parseRoute / routeHash：#/wiki/<id>/<錨點> 的錨點可含中文、空白、斜線，來回不失真；
  舊式 #YYYY-MM-DD／#YYYY-Www（典藏與週報列原本的假 href）認得出來；非路由 hash（關於頁 #how）回 null。
- onwardGroups：互相引用＝兩個方向都有正文連結；引用本頁＝只有對方連過來；
  封存頁、redirect 殼、feature-radar 月封存、排除集合（同家族）不列；alsoSee 只補前兩組沒有的。
"""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
APP_JS = ROOT / "web_reader" / "assets" / "app.js"


def _extract(js: str, name: str) -> str:
    m = re.search(r"\n  function " + name + r"\([^)]*\) \{\n.*?\n  \}\n", js, re.S)
    assert m, f"app.js 缺 {name}()——改名就必須同步本測試"
    return m.group(0)


@unittest.skipUnless(shutil.which("node"), "需要 node 才能執行 app.js 片段")
class TestWebRouter(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        js = APP_JS.read_text(encoding="utf-8")
        cls.src = (
            "const ROUTE_VIEWS = ['today', 'wiki', 'archive', 'weekly', 'map', 'about'];\n"
            + _extract(js, "parseRoute") + _extract(js, "routeHash") + _extract(js, "onwardGroups")
        )

    def run_js(self, expr: str):
        script = self.src + "\nprocess.stdout.write(JSON.stringify(" + expr + "));"
        out = subprocess.run(["node", "-e", script], capture_output=True, text=True,
                             encoding="utf-8", timeout=20)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)

    def test_views(self):
        for v in ("today", "wiki", "archive", "weekly", "map", "about"):
            self.assertEqual(self.run_js(f"parseRoute('#/{v}')"), {"view": v})
        self.assertEqual(self.run_js("parseRoute('')"), {"view": "today"})

    def test_anchor_roundtrip_with_cjk_space_and_slash(self):
        anchor = "事故 現在還在發生嗎／2026-11 a/b"
        r = self.run_js(f"parseRoute(routeHash({{view:'page', id:'pricing', anchor:{json.dumps(anchor)}}}))")
        self.assertEqual(r, {"view": "page", "id": "pricing", "anchor": anchor})

    def test_page_without_anchor(self):
        self.assertEqual(self.run_js("routeHash({view:'page', id:'claude-code', anchor:''})"), "#/wiki/claude-code")
        self.assertEqual(self.run_js("parseRoute('#/wiki/claude-code')"),
                         {"view": "page", "id": "claude-code", "anchor": ""})

    def test_daily_weekly_and_legacy(self):
        self.assertEqual(self.run_js("parseRoute('#/daily/2026-11-27')"), {"view": "daily", "id": "2026-11-27"})
        self.assertEqual(self.run_js("parseRoute('#/weekly/2026-W47')"), {"view": "weekly-issue", "id": "2026-W47"})
        self.assertEqual(self.run_js("parseRoute('#2026-11-20')"), {"view": "daily", "id": "2026-11-20", "legacy": True})
        self.assertEqual(self.run_js("routeHash(parseRoute('#2026-W46'))"), "#/weekly/2026-W46")

    def test_non_route_hash_is_null(self):
        self.assertIsNone(self.run_js("parseRoute('#how')"))
        self.assertIsNone(self.run_js("parseRoute('#/daily/not-a-date')"))

    def test_onward_groups(self):
        graph = {
            "nodes": [{"id": i} for i in ("me", "a", "b", "c", "arch", "sib", "fra-x", "d")]
            + [{"id": "me", "alsoSee": [{"id": "a"}, {"id": "d", "shared": ["c"]}, {"id": "arch"}]}],
            "edges": [
                {"s": "me", "d": "a", "body": 3}, {"s": "a", "d": "me", "body": 1},   # 互相引用
                {"s": "me", "d": "b", "body": 1}, {"s": "b", "d": "me", "body": 5},   # 互相引用，總數較多排前
                {"s": "c", "d": "me", "body": 2},                                      # 只引用本頁
                {"s": "me", "d": "d", "body": 1},                                      # 只有本頁連出去：不列前兩組
                {"s": "arch", "d": "me", "body": 9},                                   # 封存頁：不列
                {"s": "sib", "d": "me", "body": 4}, {"s": "me", "d": "sib", "body": 4},  # 同家族：不列
                {"s": "feature-radar-archive-2026-06", "d": "me", "body": 2},
                {"s": "c", "d": "me", "body": 0, "tpl": 1},                            # 樣板區邊不算
            ],
        }
        graph["nodes"] = [n for n in graph["nodes"] if n["id"] != "me"] + [graph["nodes"][-1]]
        kb = {"arch": {"pageRole": "archive"}}
        g = self.run_js(f"onwardGroups('me', {json.dumps(graph)}, {json.dumps(kb)}, new Set(['sib']))")
        self.assertEqual([r["id"] for r in g["mutual"]], ["b", "a"])
        self.assertEqual(g["mutual"][0], {"id": "b", "out": 1, "in": 5})
        self.assertEqual(g["inbound"], [{"id": "c", "out": 0, "in": 2}])
        self.assertEqual(g["topical"], [{"id": "d", "out": 1, "shared": ["c"]}])


if __name__ == "__main__":
    unittest.main()
