"""列表卡片的「最新一句」不得帶懸置標記的機器括號。

`latest_headline()` 取時序首條當卡片主文；時序條目若是待查證項，前面會掛
`⟨Q-nn⟩ ❓ 待查證（標 日期｜查 關鍵字｜複 日期）：`——括號是給掃描器與記者的 metadata，
2026-10-03 在「你可能也想看」卡片上整句露出。讀者只需要「待查證」＋題目。
同時釘住 parse_wiki 的 pageRole：前端用它分流子頁（封存／併回殼／真子題）。
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("build_web", REPO_ROOT / "scripts" / "build_web.py")
build_web = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_web)


class TestLatestHeadline(unittest.TestCase):
    def test_strips_pending_machine_brackets(self):
        raw = ("# 頁\n\n## 歷史記錄\n\n"
               "- 2026-09-23：⟨Q-04⟩ ❓ **待查證**（標 2026-09-21｜查 Opus 5.5｜複 2026-10-05）｜"
               "單一部落格稱 Opus 5.5 週二發布\n")
        h = build_web.latest_headline(raw)
        self.assertNotIn("⟨Q-", h)
        self.assertNotIn("（標 ", h)
        self.assertIn("待查證", h)
        self.assertIn("單一部落格稱 Opus 5.5 週二發布", h)

    def test_plain_headline_untouched(self):
        raw = "# 頁\n\n## 歷史記錄\n\n- 2026-09-01：v2.0 發布（來源：Changelog）\n"
        self.assertEqual(build_web.latest_headline(raw), "v2.0 發布（來源：Changelog）")


class TestHeadlineFromCallout(unittest.TestCase):
    """2026-12-25：列表印的是歷史記錄裡的舊聞，配上「最後新聞更新」的新日期。"""
    TAIL = "\n---\n\n## 歷史記錄\n\n- 2026-05-24：舊聞\n"

    def h(self, head: str, tail: str | None = None) -> str:
        return build_web.latest_headline("# 頁\n\n**狀態：** ongoing\n\n" + head + (self.TAIL if tail is None else tail))

    def test_sentence_carries_its_own_date(self):
        """「最新一句」旁印的是那一句的日期，不是「最後新聞更新」（2026-12-25：17 頁不符，如 sonnet-5）。"""
        raw = "# 頁\n\n**最後新聞更新：** 2026-09-28\n\n> **最新動態**（2026-12-23）\n> 退役日公布\n\n## 現況\n\n舊\n"
        self.assertEqual(build_web.headline_and_date(raw), ("退役日公布", "2026-12-23"))
        self.assertEqual(build_web.headline_and_date("# 頁\n\n## 現況\n\n只有現況的頁\n"), ("只有現況的頁", ""))

    def test_generic_label_uses_first_sentence_of_body(self):
        self.assertEqual(
            self.h("> **最新動態**（2026-12-24）\n> `v2.1` 改進（見 [[entities/a|甲頁]]。補充）判斷。第二句。\n"),
            "v2.1 改進（見 甲頁。補充）判斷")

    def test_label_that_is_a_headline_is_used_alone(self):
        self.assertEqual(self.h("> **dev.to 實測：AI reviewer 貴 25 倍卻比寫死規則更不準**（2026-12-20）\n> 內文。\n"),
                         "dev.to 實測：AI reviewer 貴 25 倍卻比寫死規則更不準")

    def test_short_label_is_joined_with_body(self):
        self.assertEqual(self.h("> **語氣爭議**（2026-12-24）\n> 開發者複測排名。\n"), "語氣爭議：開發者複測排名")

    def test_undated_disclaimer_is_skipped_and_newest_date_wins(self):
        head = ("> ⚠️ **教學型事件研究，非投資建議**\n> 作者非持牌投資顧問。\n>\n"
                "> **最新判讀**（2026-12-24）\n> - **新的判讀**：內容。\n\n"
                "> **本日熱度更新**（2026-12-20）\n> 舊的。\n")
        self.assertEqual(self.h(head), "新的判讀：內容")

    def test_date_with_note_and_inline_body(self):
        self.assertEqual(self.h("> **最新報導**（2026-07-07 報導）：某人加入。\n"), "某人加入")

    def test_pending_marker_is_stripped(self):
        out = self.h("> **今日動態**（2026-12-23）\n> - ⟨Q-04⟩ ❓ **待查證**（標 2026-12-21｜查 X｜複 2027-01-05）｜貼文刪除。\n")
        self.assertNotIn("⟨Q-", out)
        self.assertNotIn("（標 ", out)
        self.assertIn("貼文刪除", out)

    def test_no_dated_callout_falls_back(self):
        self.assertEqual(self.h("> 本頁保存原始條目。\n"), "舊聞")
        self.assertEqual(self.h("> **本頁是什麼**（快照 2026-12-24）\n> 自我介紹。\n"), "舊聞")

    def test_callout_below_first_h2_is_not_top_callout(self):
        self.assertEqual(self.h("", "\n## 現況\n\n> **最新動態**（2026-12-24）\n> 節內的。\n\n正文\n" + self.TAIL), "舊聞")

    def test_bare_label_is_never_a_headline(self):
        self.assertEqual(self.h("", "\n## 現況\n\n**版本：**\n\n- 目前是 v2\n"), "- 目前是 v2")

    def test_wiki_pages_have_no_bare_label(self):
        for d in (build_web.WIKI_ENTITIES, build_web.WIKI_TOPICS):
            for f in d.glob("*.md"):
                raw = build_web.read_md(f)
                out = build_web.latest_headline(raw)
                with self.subTest(page=f.stem):
                    self.assertNotRegex(out, r"^[^：:。]{0,16}[：:]$")
                    self.assertNotIn("[[", out)
                    if build_web.top_callout(raw):
                        self.assertTrue(out, "有帶日期的頁頂 callout，最新一句卻是空的")


class TestSnapshotDate(unittest.TestCase):
    """宣告新鮮度豁免的頁（吃外部榜單）列表日期取頁頂 callout，其餘頁不帶這個欄位。"""
    HEAD = "# 頁\n\n**領域：** 🤖 模型\n**最後更新：** 2026-12-24\n**最後新聞更新：** 2026-08-05\n"
    CALLOUT = "\n> **本週快照重點**（2026-12-23）\n> 內容。\n\n## 現況\n\n正文\n"

    def _parse(self, body: str) -> dict:
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "x.md"
            f.write_text(body, encoding="utf-8")
            return build_web.parse_wiki(f, "topic")

    def test_exempt_page_gets_callout_date(self):
        p = self._parse(self.HEAD + "**新鮮度豁免：** 吃外部榜單\n" + self.CALLOUT)
        self.assertEqual(p["snapshotDate"], "2026-12-23")
        self.assertEqual(p["lastNewsUpdate"], "2026-08-05")   # 原欄位不動：日報比對與地圖還要用

    def test_other_pages_unchanged(self):
        self.assertNotIn("snapshotDate", self._parse(self.HEAD + self.CALLOUT))

    def test_exempt_regex_matches_frontmatter_generator(self):
        src = (REPO_ROOT / "scripts" / "gen_wiki_frontmatter.py").read_text(encoding="utf-8")
        self.assertIn(build_web.STALENESS_EXEMPT_RE.pattern, src)


class TestPageRole(unittest.TestCase):
    def _parse(self, stem: str, body: str) -> dict:
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / f"{stem}.md"
            f.write_text(body, encoding="utf-8")
            return build_web.parse_wiki(f, "entity")

    def test_roles(self):
        head = "# 頁\n\n**領域：** 👤 人物\n**上層：** [[topics/hub]]\n"
        self.assertEqual(self._parse("x", head + "\n已併回 [[topics/hub]]。\n")["pageRole"], "redirect")
        self.assertEqual(self._parse("x-archive", head + "\n封存。\n")["pageRole"], "archive")
        self.assertEqual(self._parse("x", head + "\n正文。\n")["pageRole"], "child")
        self.assertEqual(self._parse("x", "# 頁\n\n**領域：** 👤 人物\n\n正文。\n")["pageRole"], "")


if __name__ == "__main__":
    unittest.main()
