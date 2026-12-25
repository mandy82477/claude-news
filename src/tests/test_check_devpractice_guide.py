# -*- coding: utf-8 -*-
"""check_devpractice_guide：手冊第 1–9 段版本號次數的閘。"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import check_devpractice_guide as cdg  # noqa: E402


def _page(sections: dict[int, str]) -> str:
    body = ["# 手冊", "", "## 我想問的是", "v2.1.1 v2.1.2 v2.1.3 v2.1.4 v2.1.5 v2.1.6 v2.1.7", ""]
    for n in range(1, 10):
        body += [f"## {n}. 第 {n} 段標題", sections.get(n, "沒有版本號。"), ""]
    body += ["## 參考來源", "v2.1.8 v2.1.9"]
    return "\n".join(body)


def _run(text: str, limit: int = 3):
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        p = root / cdg.GUIDE
        p.parent.mkdir(parents=True)
        p.write_text(text, encoding="utf-8")
        return cdg.check(root, limit)


class CountTest(unittest.TestCase):
    def test_counts_only_numbered_sections(self):
        c = cdg.count_versions(_page({4: "v2.1.300 起；stable 2.1.352。"}))
        self.assertEqual(c[4][1], 2)  # 帶 v 與不帶 v 都算
        self.assertEqual(sum(v[1] for v in c.values()), 2)  # 「我想問的是」「參考來源」不算

    def test_comment_not_counted(self):
        c = cdg.count_versions(_page({2: "正文 v2.1.1。\n%% 查證 v2.1.2、v2.1.3\n跨行 v2.1.4 %%"}))
        self.assertEqual(c[2][1], 1)

    def test_not_fooled_by_longer_numbers(self):
        c = cdg.count_versions(_page({1: "sdk-v12.1.3 與 1.2.1.5 不是 Claude Code 版本"}))
        self.assertEqual(c[1][1], 0)


class CheckTest(unittest.TestCase):
    def test_within_limit_passes(self):
        ok, lines = _run(_page({6: "v2.1.1 v2.1.2 v2.1.3"}))
        self.assertTrue(ok, lines)

    def test_over_limit_fails_and_names_section(self):
        ok, lines = _run(_page({6: "v2.1.1 v2.1.2 v2.1.3 v2.1.4"}))
        self.assertFalse(ok)
        self.assertTrue(any("第 6 段" in l and "4 次" in l for l in lines), lines)

    def test_missing_section_fails(self):
        text = _page({1: "v2.1.1"}).replace("## 7. 第 7 段標題", "## 七、第 7 段標題")
        ok, lines = _run(text)
        self.assertFalse(ok)
        self.assertTrue(any("第 7 段" in l for l in lines), lines)

    def test_no_version_anywhere_fails(self):
        text = "\n".join(f"## {n}. 標題\n沒有版本" for n in range(1, 10))
        ok, lines = _run(text)
        self.assertFalse(ok)
        self.assertTrue(any("VERSION_RE" in l for l in lines), lines)

    def test_real_page_is_green(self):
        ok, lines = cdg.check()
        self.assertTrue(ok, lines)




class SymptomTest(unittest.TestCase):
    """tools 頁決策表的症狀句都要逐字在手冊症狀主表第一欄。"""

    GUIDE = "# 手冊\n\n## 我想問的是⋯⋯\n\n| 我卡在這裡 | 去哪一段 |\n|---|---|\n| 它說做完了，但根本沒做 | 第 6 段 |\n| 只有手冊有的 | 第 1 段 |\n\n## 1. 段\n\n| 不是症狀表 | x |\n|---|---|\n| 別的表 | y |\n"

    def _run(self, tools: str | None, guide: str | None = None):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "wiki" / "topics").mkdir(parents=True)
            (root / cdg.GUIDE).write_text(self.GUIDE if guide is None else guide, encoding="utf-8")
            if tools is not None:
                (root / cdg.TOOLS).write_text(tools, encoding="utf-8")
            return cdg.check_symptoms(root)

    @staticmethod
    def _tools(*symptoms: str) -> str:
        rows = "".join(f"| {s} | 工具 | 分界 | 證據 |\n" for s in symptoms)
        return f"# tools\n\n## 我卡在這裡\n\n| 我的症狀 | 先裝這個 | 什麼時候改裝別的 | 證據 |\n|---|---|---|---|\n{rows}\n## 工具目錄\n\n| 別的 | a |\n|---|---|\n| 目錄列 | b |\n"

    def test_same_sentence_passes(self):
        ok, lines = self._run(self._tools("它說做完了，但根本沒做"))
        self.assertTrue(ok, lines)

    def test_reworded_symptom_fails_and_is_named(self):
        ok, lines = self._run(self._tools("它說做完了，但根本沒做", "它說做完了，我怎麼知道"))
        self.assertFalse(ok)
        self.assertEqual(len(lines), 1)
        self.assertIn("它說做完了，我怎麼知道", lines[0])

    def test_other_tables_not_read(self):
        self.assertEqual(cdg.first_column(self._tools("甲"), cdg.TOOLS_TABLE_H), ["甲"])
        self.assertEqual(cdg.first_column(self.GUIDE, cdg.GUIDE_TABLE_H), ["它說做完了，但根本沒做", "只有手冊有的"])

    def test_missing_table_heading_fails(self):
        ok, lines = self._run(self._tools("甲"), guide="# 手冊\n\n## 改名了\n")
        self.assertFalse(ok)
        self.assertTrue(any("症狀主表" in l for l in lines), lines)

    def test_no_tools_page_is_not_an_error(self):
        self.assertEqual(self._run(None), (True, []))


class FirstStepsTest(unittest.TestCase):
    STEPS = "\n**先做這幾步：**\n\n1. 甲\n2. 乙\n\n正文\n"

    def page(self, **over):
        out = []
        for b in cdg.STEP_BLOCKS:
            if b == "2a":
                out.append("## 2. 探索\n\n拆成兩半。\n")
            out.append(f"{'###' if b[0] == '2' else '##'} {b}. 標題\n" + over.get("s" + b, self.STEPS))
        return "\n".join(out)

    def test_ok_with_crlf(self):
        self.assertEqual(cdg.check_first_steps(self.page()), [])
        self.assertEqual(cdg.check_first_steps(self.page().replace("\n", "\r\n")), [])

    def test_missing_late_or_too_many(self):
        for bad in ("\n正文先來\n" + self.STEPS, "\n**先做這幾步：**\n\n沒有編號列\n",
                    self.STEPS.replace("2. 乙", "2. 乙\n3. 丙\n4. 丁")):
            for b in ("2b", "7"):
                fails = cdg.check_first_steps(self.page(**{"s" + b: bad}))
                self.assertEqual(len(fails), 1, fails)
                self.assertIn(f"第 {b} 段", fails[0])

    def test_missing_heading(self):
        self.assertEqual(len(cdg.check_first_steps(self.page().replace("### 2b. ", "### 二b "))), 1)

    def test_real_page(self):
        self.assertEqual(cdg.check_first_steps((ROOT / cdg.GUIDE).read_text(encoding="utf-8")), [])


if __name__ == "__main__":
    unittest.main()
