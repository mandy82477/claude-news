"""功能雷達 → 網站頁頂「最新功能怎麼用」與可篩選清單的資料契約（build_web.parse_radar_features）。"""
import unittest

from tests._helpers import load_script_module, REPO_ROOT

build_web = load_script_module("build_web")

PAGE = """# 官方功能熱度雷達

## 📋 功能全覽表（2026-04-25 起）

| 功能 | 發布日期 | 熱度 | 試用價值 | 狀態 |
|------|----------|------|----------|------|
| **Claude Code `/buddy` 限時回歸**（終端機小生物） | 2026-12-15 | 🔥🔥🔥 | ⚡ 有條件推薦 | 限時開放 |
| **Claude Code 語音對話**（網頁與桌面版） | 2026-12-15 | 🔥 | ⏳ 觀望 | Beta |
| **anthropic-sdk-python v2.21.0** | 2026-12-14 | 🔥 | ✅ 強烈推薦 | 正式發布 |
| **舊功能** | 2026-05-01 | 🔥🔥 | ❌ 暫不推薦 | 正式發布 |

%% | **註解裡的列** | 2026-12-16 | 🔥 | ✅ 推薦 | 正式發布 | %%

## 評分說明

| 指標 | 說明 |
|---|---|
| **不是功能** | 2026-12-01 |

## 🆕 最新功能（2026-12）

### Claude Code `/buddy` 限時回歸
**發布：** 2026-12-15（release notes） | **狀態：** 限時開放

**是什麼：** 孵一隻小生物。

**現在要試嗎：** 想玩的人。

**快速上手：**
```
輸入 /buddy
```

**使用條件（[官方說明頁](https://example.com)，2026-12-17 查）：**
- 終端機要 v2.1.347 以上。

**注意事項：** 1 月 3 日之後未載。

---

### Claude Code 桌面版：用語音通話跟 Claude 對話
**發布：** 2026-12-15（官方文件） | **狀態：** Beta

**是什麼：** 用講的。

---
"""


class TestParseRadarFeatures(unittest.TestCase):
    def setUp(self):
        self.feats = build_web.parse_radar_features(PAGE)
        self.by = {f["name"]: f for f in self.feats}

    def test_only_table_rows_of_the_overview_section(self):
        self.assertEqual(len(self.feats), 4)
        self.assertEqual(self.feats[-1]["name"], "舊功能")          # 新到舊
        self.assertNotIn("不是功能", self.by)
        self.assertNotIn("註解裡的列", self.by)

    def test_row_fields(self):
        f = self.by["Claude Code `/buddy` 限時回歸"]
        self.assertEqual((f["date"], f["heat"], f["verdict"], f["verdictText"], f["status"], f["gist"], f["product"]),
                         ("2026-12-15", 3, "maybe", "有條件推薦", "限時開放", "終端機小生物", "code"))

    def test_verdict_goes_by_symbol_not_wording(self):
        self.assertEqual([self.by[n]["verdict"] for n in
                          ("anthropic-sdk-python v2.21.0", "Claude Code 語音對話", "舊功能")], ["yes", "wait", "no"])
        self.assertEqual(self.by["anthropic-sdk-python v2.21.0"]["product"], "api")

    def test_entry_details_are_attached(self):
        f = self.by["Claude Code `/buddy` 限時回歸"]
        self.assertEqual(f["what"], "孵一隻小生物。")
        self.assertIn("輸入 /buddy", f["how"])
        self.assertIn("v2.1.347", f["req"])
        self.assertEqual(f["fit"], "想玩的人。")
        self.assertEqual(f["notes"], "1 月 3 日之後未載。")

    def test_entry_title_differs_from_row_name_but_still_pairs(self):
        f = self.by["Claude Code 語音對話"]
        self.assertEqual(f["anchor"], "Claude Code 桌面版：用語音通話跟 Claude 對話")
        self.assertEqual(f["what"], "用講的。")

    def test_rows_without_entry_keep_only_the_row(self):
        self.assertNotIn("anchor", self.by["舊功能"])
        self.assertNotIn("anchor", self.by["anthropic-sdk-python v2.21.0"])

    def test_page_without_table_gives_empty_list(self):
        self.assertEqual(build_web.parse_radar_features("# 封存頁\n\n## 🆕 最新功能（2026-05）\n\n### X\n"), [])

    def test_real_page_mostly_pairs_recent_rows(self):
        raw = (REPO_ROOT / "wiki" / "feature-radar.md").read_text(encoding="utf-8")
        feats = build_web.parse_radar_features(raw)
        self.assertGreater(len(feats), 50)
        recent = feats[:15]
        self.assertGreaterEqual(sum(1 for f in recent if f.get("anchor")), 12,
                                "最新的功能大多配不到詳細條目——頁頂的「怎麼用」會是空的")
        self.assertTrue(any(f.get("how") for f in recent))


if __name__ == "__main__":
    unittest.main()
