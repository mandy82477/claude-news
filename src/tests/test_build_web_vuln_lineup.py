"""產品漏洞頁版本對照框、模型陣容條的解析（build_web.py），都用小夾具。

- 安全節每一條都要進 JSON：讀不到修補版本、或開頭格式認不得，列為 unknown 並印警告，不得消失。
- 模型身分四種都要有正面證據；算不出來的頁不掛 modelRole、印警告。
"""
import unittest

from tests._helpers import load_script_module

build_web = load_script_module("build_web")

VULN = """# 已知問題

### 🛡️ 安全與隱私（1 條未修復、3 條已修復、1 條拒修、1 條查無官方）

- ✅ **已修復 v2.1.9**｜**舊洞（CVE-1，2026-01-01）**：影響一。後面不要。
  - ✅ **已修復 v9.9.9**｜**子項不算一條**：x
- ✅ **已修復 v2.1.216（v2.1.223 加固）**｜**`rm` 繞過**：v2.1.223 再補（[CHANGELOG](https://x/y)，查）。證據見 [[topics/a#b]]。
- ✅ **已修復 v2.1.100（2026-07-01）**｜**第三個**：與 #1 同一現象。
- 🔴 **未修復**｜**還開著**：小心，細節見 [[topics/a]]。
- 🔎 **查無官方**（標 2026-10-28｜查 v2.1.311｜複 2027-01-02）｜**傳聞**：查過。
- ⛔ **官方拒修**｜**不修**：就這樣。

### 💰 計費
- 🔴 **未修復**｜**別節的**：不收
"""


class TestVulnFixes(unittest.TestCase):
    def test_all_items_parsed_and_sorted_by_fix(self):
        data, warns = build_web.parse_vuln_fixes(VULN)
        self.assertEqual(warns, [])
        self.assertEqual(data["total"], 6)
        self.assertEqual([i["fix"] for i in data["items"][:3]], ["2.1.223", "2.1.100", "2.1.9"], "比版本號不是比字串")
        self.assertEqual([i["kind"] for i in data["items"][3:]], ["open", "unverified", "refused"])
        by = {i["name"]: i for i in data["items"]}
        self.assertEqual(by["rm 繞過"]["fixText"], "2.1.216（2.1.223 加固）")
        self.assertEqual(by["rm 繞過"]["impact"], "v2.1.223 再補")
        self.assertEqual(by["第三個"]["fixText"], "2.1.100")
        self.assertEqual(by["第三個"]["impact"], "", "只講編號關係的句子不是影響")
        self.assertEqual((by["舊洞"]["title"], by["舊洞"]["impact"]), ("舊洞（CVE-1，2026-01-01）", "影響一"))
        self.assertEqual(by["還開著"]["impact"], "小心")

    def test_unreadable_items_are_kept_as_unknown_with_warning(self):
        raw = VULN.replace("已修復 v2.1.9**", "已修復**").replace("- ⛔ **官方拒修**｜**不修**：就這樣。", "- **不修**：忘了寫狀態")
        data, warns = build_web.parse_vuln_fixes(raw)
        self.assertEqual(data["total"], 6)
        self.assertEqual({i["title"] for i in data["items"] if i["kind"] == "unknown"}, {"舊洞（CVE-1，2026-01-01）", "不修"})
        self.assertTrue(any("讀不到修補版本" in w for w in warns))
        self.assertTrue(any("開頭格式認不得" in w for w in warns))
        self.assertTrue(any("標題寫已修復 3 條，解析到 2 條" in w for w in warns))

    def test_after_upgrade_action_is_kept_in_full(self):
        raw = VULN.replace("影響一。後面不要。", "允許規則不寫檔" + "，前面很長的說明" * 12 + "，已外洩的金鑰仍要換。後面不要。")
        by = {i["name"]: i for i in build_web.parse_vuln_fixes(raw)[0]["items"]}
        self.assertTrue(by["舊洞"]["after"].endswith("已外洩的金鑰仍要換"), "升版後還要做的事不能被截斷掉")
        self.assertTrue(by["舊洞"]["impact"].endswith("…"))
        self.assertNotIn("after", by["rm 繞過"])

    def test_missing_section(self):
        data, warns = build_web.parse_vuln_fixes("# x\n\n## 別的\n")
        self.assertIsNone(data)
        self.assertEqual(len(warns), 1)

    def test_channels(self):
        line = "- npm `stable`＝**2.1.352**、`latest`＝**2.1.353**（dist-tags，查證 2026-12-19）"
        self.assertEqual(build_web.parse_cc_channels(line), {"stable": "2.1.352", "latest": "2.1.353", "checked": "2026-12-19"})
        self.assertIsNone(build_web.parse_cc_channels("stable 是最新版"))


COMPARISON = """# 選型
## 快速選型表

說明一行。

| 模型 | ID | 定位 |
|---|---|---|
| [[entities/opus-9\\|Opus 9]] | `x` | 次旗艦 |
| [[entities/haiku-9\\|Haiku 9]] | `x` | 輕量 |

**不進表的選項：** Mythos 5.2 僅限授權機構。
"""
OPUS = """# Claude Opus 9
## 這一族的前幾代

| 世代 | 狀態 | 退役下限 |
|---|---|---|
| [[entities/opus-8\\|Opus 8]] | 前代，仍可呼叫 | 不早於 2027-09-22 |
| [[entities/opus-7\\|Opus 7]] | Legacy | 不早於 2027-07-24 |
"""


def _page(pid, name, status="active", md="", etype="model", role=""):
    return {"id": pid, "name": name, "status": status, "markdown": md, "entityType": etype, "pageRole": role}


class TestModelLineup(unittest.TestCase):
    def pages(self):
        return [_page("opus-9", "Claude Opus 9", md=OPUS), _page("opus-8", "Claude Opus 8"),
                _page("opus-7", "Claude Opus 7", "active（Legacy）"), _page("haiku-9", "Claude Haiku 9"),
                _page("mythos", "Claude Mythos"), _page("opus-7-archive", "x", "resolved（封存頁）", role="archive"),
                _page("cowork", "Cowork", etype="product")]

    def test_roles(self):
        pages = self.pages()
        lineup, warns = build_web.build_model_lineup(pages, COMPARISON)
        self.assertEqual(warns, [])
        self.assertEqual({p["id"]: p.get("modelRole") for p in pages},
                         {"opus-9": "現行", "opus-8": "前代", "opus-7": "Legacy", "haiku-9": "現行",
                          "mythos": "限定機構", "opus-7-archive": None, "cowork": None})
        self.assertEqual([m["name"] for m in lineup["families"]["Opus"]], ["Opus 9", "Opus 8", "Opus 7"])
        self.assertEqual(lineup["families"]["Opus"][1]["retire"], "不早於 2027-09-22")
        self.assertNotIn("Haiku", lineup["families"], "沒有前代頁就不排第二列")
        self.assertEqual(lineup["current"][0]["position"], "次旗艦")

    def test_unplaceable_page_keeps_status_and_warns(self):
        pages = self.pages() + [_page("sonnet-9", "Claude Sonnet 9")]
        _, warns = build_web.build_model_lineup(pages, COMPARISON)
        self.assertNotIn("modelRole", pages[-1], "不能用「以上皆非」猜成限定機構")
        self.assertEqual(len(warns), 1)
        self.assertIn("sonnet-9", warns[0])

    def test_table_renamed_falls_back(self):
        pages = self.pages()
        lineup, warns = build_web.build_model_lineup(pages, COMPARISON.replace("快速選型表", "規格"))
        self.assertIsNone(lineup)
        self.assertEqual(len(warns), 1)
        self.assertFalse(any("modelRole" in p for p in pages))

    def test_status_conflict_warns(self):
        pages = self.pages()
        pages[2]["status"] = "active"
        _, warns = build_web.build_model_lineup(pages, COMPARISON)
        self.assertTrue(any("opus-7" in w and "不一致" in w for w in warns))


if __name__ == "__main__":
    unittest.main()
