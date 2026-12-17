"""網站入口檔不得帶著 git 合併衝突標記進 repo。

2026-12-17：把 master 併進分支時 web_reader/index.html 自動合併留下標記，
測試與 build 都沒擋，直接進了 master——線上頁面頂端顯示標記文字、資源重複載入。
"""
import re
import unittest

from tests._helpers import REPO_ROOT

FILES = ["web_reader/index.html", "web_reader/sw.js", "web_reader/assets/app.js",
         "web_reader/assets/design.css", "scripts/build_web.py"]
MARKER_RE = re.compile(r"^(<{7} |={7}$|>{7} )", re.M)


class TestNoConflictMarkers(unittest.TestCase):
    def test_site_entry_files_are_clean(self):
        for rel in FILES:
            with self.subTest(file=rel):
                text = (REPO_ROOT / rel).read_text(encoding="utf-8")
                m = MARKER_RE.search(text)
                self.assertIsNone(m, f"{rel} 第 {text[:m.start()].count(chr(10)) + 1 if m else 0} 行有合併衝突標記")


if __name__ == "__main__":
    unittest.main()
