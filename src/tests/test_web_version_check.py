"""版本對照框與企業清單篩選的純函式 — 從 app.js 抽原始碼交給 node 跑（同 test_web_toc.py）。"""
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


SRC = "".join([_const(c) for c in ("ET_STATUS", "VULN_KIND_LABEL")]
              + [_fn(f) for f in ("esc", "routeHash", "entStatusLabel", "entShortDate", "entMatches",
                                  "parseCcVersion", "cmpVersion", "vulnGroups", "vulnCheckOutHtml")])
ITEMS = [{"title": t, "name": t, "kind": k, "fix": f, "fixText": f, "impact": ""} for t, k, f in (
    ("新洞", "fixed", "2.1.100"), ("舊洞", "fixed", "2.1.9"), ("開著", "open", ""), ("拒修", "refused", ""),
    ("傳聞", "unverified", ""), ("不明", "unknown", ""), ("壞版本", "fixed", "abc"))]
DATA = {"source": "k", "total": len(ITEMS), "items": ITEMS,
        "channels": {"stable": "2.1.352", "latest": "2.1.353", "checked": "2026-12-19"}}


@unittest.skipUnless(shutil.which("node"), "需要 node 才能執行 app.js 片段")
class TestVersionCheck(unittest.TestCase):
    def run_js(self, expr: str):
        script = f"{SRC}\nconst D = {json.dumps(DATA, ensure_ascii=False)};\nprocess.stdout.write(JSON.stringify({expr}));"
        out = subprocess.run(["node", "-"], input=script, capture_output=True, text=True, encoding="utf-8", timeout=20)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)

    def test_parse_version(self):
        got = self.run_js("['2.1.311',' v2.1.311 ','2.1.311 (Claude Code)','2.1','','2.1.311-beta','abc'].map(parseCcVersion)")
        self.assertEqual(got, [[2, 1, 311]] * 3 + [None] * 4)

    def test_groups_compare_numbers_and_lose_nothing(self):
        got = self.run_js("(g => Object.fromEntries(Object.entries(g).map(([k, v]) => [k, v.map(i => i.name)])))(vulnGroups(D.items, [2,1,20]))")
        self.assertEqual(got, {"ahead": ["新洞"], "covered": ["舊洞"], "unknown": ["不明", "壞版本"],
                               "standing": ["開著", "拒修", "傳聞"]})

    def test_same_version_is_covered(self):
        self.assertEqual(self.run_js("vulnGroups(D.items, [2,1,100]).ahead.length"), 0)

    def test_empty_shows_stable_and_total(self):
        html = self.run_js("vulnCheckOutHtml(D, '')")
        self.assertIn("目前穩定版 2.1.352（2026-12-19 查證）", html)
        self.assertIn("共 7 條", html)
        self.assertIn("1 條版本不明", html)

    def test_filled_and_suspicious_version(self):
        html = self.run_js("vulnCheckOutHtml(D, '2.1.20')")
        for s in ("修補版本比你新，先升級", "已涵蓋：修補版本等於或早於 2.1.20<small>1 條</small>", ">舊洞</a>", "版本不明", "沒有修補版本可升"):
            self.assertIn(s, html)
        self.assertNotIn("沒有打錯", html)
        self.assertIn("沒有打錯", self.run_js("vulnCheckOutHtml(D, '2.1.3520')"), "多打一位數會變成全部已涵蓋，要提醒")

    def test_covered_item_prints_what_is_left_to_do(self):
        html = self.run_js("vulnCheckOutHtml({...D, items: D.items.map(i => i.name === '舊洞' ? {...i, impact: '不印這句', after: '已外洩的金鑰仍要換'} : i)}, '2.1.20')")
        self.assertIn("升版後還有事要做：已外洩的金鑰仍要換", html)
        self.assertNotIn("不印這句", html)

    def test_enterprise_helpers(self):
        self.assertEqual(self.run_js("['2026-06-30','2025',''].map(entShortDate)"), ["06-30", "2025", ""])
        self.assertEqual(self.run_js("[{status:'⚠️ 有爭議',statusKey:'warning'},{status:'❌',statusKey:'exited'}].map(entStatusLabel)"),
                         ["有爭議", "已退出"])
        r = "{statusKey:'exited',toolGroups:['Claude Code','其他工具']}"
        self.assertEqual(self.run_js(f"[{{}},{{status:'exited',tool:'其他工具'}},{{status:'active'}},{{tool:'Claude API'}}].map(s => entMatches({r}, s))"),
                         [True, True, False, False])


if __name__ == "__main__":
    unittest.main()
