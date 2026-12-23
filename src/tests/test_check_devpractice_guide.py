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


if __name__ == "__main__":
    unittest.main()
