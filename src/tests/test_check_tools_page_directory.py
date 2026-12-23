"""check_tools_page 第 3 條：工具目錄不收 ⏳、列數有上限。

2026-12-22：入目錄門檻過低＋⏳ 要 60 天才出得去，目錄養到 297 列、268 列沒人判斷過。
"""
import unittest

from tests._helpers import load_script_module

mod = load_script_module("check_tools_page")

HEAD = ("## 我卡在這裡\n\n| 我的症狀 | 先裝這個 | 什麼時候改裝別的 | 證據 |\n|---|---|---|---|\n"
        "| 卡住 | **甲** | — | 🟡 單一實測（08-27 判定） |\n\n## 工具目錄\n\n"
        "| 工具 | 類型 | 採用 | 首次出現 | 簡介 |\n| --- | --- | --- | --- | --- |\n")


def row(i: int, mark: str = "⚡") -> str:
    return f"| [**t{i}**](https://example.com/{i}) | 其他 | {mark} | 2026-12-01 | 簡介 |\n"


class DirectoryTest(unittest.TestCase):
    def test_clean_directory_passes(self):
        self.assertEqual(mod.check(HEAD + row(1) + row(2, "✅")), [])

    def test_watch_row_fails(self):
        fails = mod.check(HEAD + row(1) + row(2, "⏳"))
        self.assertEqual(len(fails), 1)
        self.assertIn("⏳", fails[0])

    def test_row_cap(self):
        text = HEAD + "".join(row(i) for i in range(mod.DIRECTORY_MAX + 1))
        self.assertTrue(any("超過上限" in f for f in mod.check(text)))
        self.assertEqual(mod.check(HEAD + "".join(row(i) for i in range(mod.DIRECTORY_MAX))), [])


if __name__ == "__main__":
    unittest.main()
