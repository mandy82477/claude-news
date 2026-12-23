"""check_distill_backlog：該下沉的月份判得出、三種不搬認得、--apply 逐字搬且月份標題留著。

2026-12-22：蒸餾連五輪「提案 22～47、已執行 0」，例外條件要人核所以沒人做。
守四件事：滿 3 個月列待辦／滿 4 個月才 FAIL；錨點、結論層引用、懸置標記三種不搬；
apply 後原文一字不差在封存頁、主頁月份標題與去向連結在；趨勢頁淡出逾 60 天與摘要條列會紅。
"""
import tempfile
import unittest
from datetime import date
from pathlib import Path

from tests._helpers import load_script_module

mod = load_script_module("check_distill_backlog")
TODAY = date(2026, 12, 22)
PAGES = {"disc": ("disc-archive", None), "sub": ("tree-archive", "sub（子頁）")}


def node(title: str, extra: str = "") -> str:
    return f"#### {title}\n\n- **來源：** 某處\n- **核心論點：** 內容 {title}{extra}\n"


DISC = f"""# 討論

## 現在吵到哪

| 爭論 | 最後一則證據 |
|---|---|
| A | 2026-08-02「被表引用」（[[topics/disc#2026-08]]） |

## 技術彙整

### 2026-12

{node('新的（2026-12-01）')}
### 2026-09

{node('九月甲（2026-09-10）')}
{node('九月乙（2026-09-05）')}
### 2026-08

{node('被表引用的那一則（2026-08-02）')}
{node('有懸置的（2026-08-03）', ' ⟨Q-01⟩')}
{node('被錨點指到（2026-08-04）')}
{node('八月該搬（2026-08-05）')}
**懸置細節**
- ⟨Q-01⟩ 細節

---

## 相關實體
"""


class DistillBacklogTest(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.wiki = Path(self._td.name)
        t = self.wiki / "topics"
        t.mkdir()
        (t / "disc.md").write_text(DISC, encoding="utf-8")
        (t / "disc-archive.md").write_text("# 封存\n\n## 2026-06\n\n#### 舊的\n", encoding="utf-8")
        (t / "sub.md").write_text(f"# 子頁\n\n## 技術彙整\n\n### 2026-09\n\n{node('子頁九月（2026-09-01）')}", encoding="utf-8")
        (t / "tree-archive.md").write_text("# 封存\n\n## 2026-08\n\n### sub（子頁）\n\n#### 更舊\n\n## 趨勢封存\n", encoding="utf-8")
        (t / "other.md").write_text("見 [[topics/disc#被錨點指到（2026-08-04）]]\n", encoding="utf-8")

    def tearDown(self):
        self._td.cleanup()

    def test_due_and_kept(self):
        info = mod.judge(self.wiki, TODAY, PAGES)["disc"]
        self.assertEqual(sorted(n.title[:4] for n in info["due"]), ["九月乙（", "九月甲（", "八月該搬"])
        self.assertEqual({n.title[:4]: n.keep for n in info["kept"]},
                         {"被表引用": "結論層引用", "有懸置的": "懸置標記未結案", "被錨點指": "有錨點指到這一則"})

    def test_fail_only_after_four_months(self):
        ok, lines = mod.check(self.wiki, TODAY, PAGES)
        self.assertFalse(ok)  # 2026-08 滿 4 個月
        self.assertTrue(any("❌ topics/disc 2026-08：1 則" in l for l in lines), lines)
        self.assertTrue(any("⏰ topics/disc 2026-09：2 則" in l for l in lines), lines)
        ok, _ = mod.check(self.wiki, date(2026, 11, 30), PAGES)  # 11 月看：08 才滿 3 個月
        self.assertTrue(ok)

    def test_apply_moves_verbatim_and_keeps_month_heading(self):
        before = mod.judge(self.wiki, TODAY, PAGES)
        moved = {slug: [n.text for n in i["due"]] for slug, i in before.items()}
        mod.apply(self.wiki, TODAY, PAGES)
        disc = (self.wiki / "topics/disc.md").read_text(encoding="utf-8")
        arch = (self.wiki / "topics/disc-archive.md").read_text(encoding="utf-8")
        for text in moved["disc"]:
            self.assertIn(text, arch)
            self.assertNotIn(text, disc)
        for h in ("### 2026-09", "### 2026-08", "#### 被表引用的那一則（2026-08-02）", "**懸置細節**", "#### 新的（2026-12-01）"):
            self.assertIn(h, disc)
        self.assertIn("原始條目見 [[topics/disc-archive#2026-09]]", disc)
        # 封存頁月份新到舊；既有月份不動
        self.assertLess(arch.index("## 2026-09"), arch.index("## 2026-08"))
        self.assertLess(arch.index("## 2026-08"), arch.index("## 2026-06"))
        # 樹狀封存頁：放進該月的子頁分組，不越過非月份節
        tree = (self.wiki / "topics/tree-archive.md").read_text(encoding="utf-8")
        self.assertLess(tree.index("## 2026-09"), tree.index("### sub（子頁）\n\n#### 子頁九月"))
        self.assertLess(tree.index("#### 子頁九月"), tree.index("## 2026-08"))
        self.assertLess(tree.index("#### 更舊"), tree.index("## 趨勢封存"))
        ok, lines = mod.check(self.wiki, TODAY, PAGES)
        self.assertTrue(ok, lines)
        self.assertEqual(lines, [])

    def test_trends_faded_and_summary(self):
        p = self.wiki / "topics" / f"{mod.TRENDS}.md"
        good = "## 摘要\n\n一段。\n\n兩段。\n\n---\n\n## 已收斂的方向\n\n### 趨勢六：看板　`方向已收斂`　最近一次動靜 ↘ 淡出・2026-11-11\n"
        p.write_text(good, encoding="utf-8")
        self.assertEqual(mod.check_trends(self.wiki, TODAY), [])
        self.assertEqual(len(mod.check_trends(self.wiki, date(2027, 1, 11))), 1)  # 61 天
        p.write_text(good.replace("兩段。", "- **兩把尺**：…"), encoding="utf-8")
        self.assertEqual(len(mod.check_trends(self.wiki, TODAY)), 1)

    def test_live_repo_is_green(self):
        ok, lines = mod.check()
        self.assertTrue(ok, lines)
        self.assertEqual(mod.check_trends(), [])




class StarOnlyGateTest(unittest.TestCase):
    """來源只有 GitHub Search 的新節點要寫得出門檻依據；生效日前與討論頁不查。"""

    def _run(self, nodes: str, pages=None):
        with tempfile.TemporaryDirectory() as d:
            wiki = Path(d)
            (wiki / "topics").mkdir()
            (wiki / "topics" / "sub.md").write_text(f"# 子頁\n\n## 技術彙整\n\n### 2026-12\n\n{nodes}", encoding="utf-8")
            (wiki / "topics" / "disc.md").write_text(f"# 討論\n\n## 技術彙整\n\n### 2026-12\n\n{nodes}", encoding="utf-8")
            return mod.check_star_only(wiki, PAGES if pages is None else pages, since="2026-12-24")

    @staticmethod
    def _node(title: str, source: str, note: str) -> str:
        return f"#### {title}\n\n- **核心模式：** x\n- **可信度註記：** {note}\n- **來源：** {source}\n\n"

    def test_star_only_without_basis_fails_and_names_node(self):
        fails = self._run(self._node("某工具（2026-12-25）", "GitHub Search；[GitHub](u)", "僅有 GitHub Search 星數（500★）"))
        self.assertEqual(len(fails), 1, fails)  # 只有 sub 一頁被查，disc 是討論頁
        self.assertIn("topics/sub", fails[0])
        self.assertIn("某工具", fails[0])

    def test_basis_prefix_passes(self):
        for b in mod.BASIS:
            self.assertEqual(self._run(self._node("某工具（2026-12-25）", "GitHub Search；[GitHub](u)", f"{b}作者附 120 次測試")), [])

    def test_other_source_not_checked(self):
        self.assertEqual(self._run(self._node("某文（2026-12-25）", "dev.to；[原文](u)", "第一手實測")), [])

    def test_before_enforce_date_not_checked(self):
        self.assertEqual(self._run(self._node("舊工具（2026-12-23）", "GitHub Search；[GitHub](u)", "僅有星數")), [])

if __name__ == "__main__":
    unittest.main()
