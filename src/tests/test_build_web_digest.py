"""Regression tests for scripts/build_web.py digest (news/*.md) parsing.

Covers:
- parse_digest() correctly splits the six digest sections and counts items.
- mediaReports section is parsed.
- sourceStatus table is parsed.
- Regression (2026-07-02 format-breakage incident): bullet-style entries
  ("- **標題**：內文") must NOT be recognized as valid story entries — this
  locks in the parser's contract that only "**[標題](url)**" headline lines
  count, so a future format regression is caught immediately by this test
  rather than silently producing an empty section on the live site.
"""
import unittest
from pathlib import Path

from tests._helpers import load_script_module, FIXTURES_DIR, REPO_ROOT

build_web = load_script_module("build_web")


class TestParseDigest(unittest.TestCase):
    def setUp(self):
        self.fixture = FIXTURES_DIR / "sample_digest.md"

    def test_header_metadata(self):
        d = build_web.parse_digest(self.fixture)
        self.assertEqual(d["date"], "sample_digest")
        self.assertEqual(d["articleCount"], 5)
        self.assertEqual(d["generatedAt"], "2026-01-01 23:59 UTC")

    def test_section_counts(self):
        d = build_web.parse_digest(self.fixture)
        self.assertEqual(len(d["topStories"]), 1)
        self.assertEqual(len(d["techUpdates"]), 1)
        self.assertEqual(len(d["mediaReports"]), 1)
        self.assertEqual(len(d["discussions"]), 2)
        self.assertEqual(len(d["billing"]), 1)

    def test_media_reports_parsed(self):
        d = build_web.parse_digest(self.fixture)
        self.assertEqual(len(d["mediaReports"]), 1)
        story = d["mediaReports"][0]
        self.assertEqual(story["title"], "媒體報導標題")
        self.assertEqual(story["url"], "https://example.com/story-3")
        self.assertEqual(story["source"], "Google News / Example")

    def test_source_status_table_parsed(self):
        d = build_web.parse_digest(self.fixture)
        self.assertEqual(len(d["sourceStatus"]), 3)
        names = {s["name"] for s in d["sourceStatus"]}
        self.assertEqual(names, {"Anthropic Blog", "Hacker News", "GitHub"})
        github_row = next(s for s in d["sourceStatus"] if s["name"] == "GitHub")
        self.assertFalse(github_row["ok"])
        self.assertEqual(github_row["count"], 0)
        hn_row = next(s for s in d["sourceStatus"] if s["name"] == "Hacker News")
        self.assertTrue(hn_row["ok"])
        self.assertEqual(hn_row["count"], 2)

    def test_focus_ref_urls_extracted(self):
        d = build_web.parse_digest(self.fixture)
        self.assertEqual(len(d["focus"]), 2)
        # FOCUS_RE captures the bracketed tag including its brackets verbatim.
        self.assertEqual(d["focus"][0]["tag"], "[重大事件]")
        self.assertEqual(d["focus"][0]["ref_urls"], ["https://example.com/focus-1"])
        self.assertEqual(
            d["focus"][1]["ref_urls"],
            ["https://example.com/story-2", "https://example.com/story-3"],
        )

    def test_discussion_body_contains_sentiment_marker(self):
        # NOTE: SENTIMENT_RE (`` `情緒：(.+?)` `` with backticks) is defined in
        # build_web.py but never invoked inside parse_digest — sentiment text
        # (plain "情緒：😊", no backticks) ends up folded into the story body,
        # and the "sentiment" field is always "". This test locks in the
        # *current* observed behavior so a future accidental change is caught;
        # it is not asserting this is the desired behavior.
        d = build_web.parse_digest(self.fixture)
        bodies = {s["title"]: s for s in d["discussions"]}
        self.assertEqual(bodies["討論標題一"]["sentiment"], "")
        self.assertIn("情緒：😊", bodies["討論標題一"]["body"])
        self.assertEqual(bodies["討論標題二"]["sentiment"], "")
        self.assertIn("情緒：😤", bodies["討論標題二"]["body"])


class TestBulletStyleRegression(unittest.TestCase):
    """2026-07-02 incident: a digest written with bullet-style entries instead
    of the required '**[title](url)**' headline format silently produced an
    empty section on the web reader. This test locks in that the parser does
    NOT recognize bullet-style entries as stories, so any future change that
    accidentally "fixes" this (making bullets parse) is caught — the true
    fix belongs in digest generation (.claude/skills/news-digest/), not the parser.
    """

    def test_bullet_entries_not_parsed_as_stories(self):
        fixture = FIXTURES_DIR / "bullet_style_digest.md"
        d = build_web.parse_digest(fixture)
        # The bullet-style line under ⭐ 重點話題 must NOT produce a story.
        self.assertEqual(d["topStories"], [])


def _focus_lines_by_hand(path: Path) -> list[str]:
    """不靠 FOCUS_RE，用字串切法數 news 檔的聚焦條：📌 區內以粗體標籤開頭、
    標籤後有說明、且說明不是以冒號起頭（那是定義句）的行。"""
    out, inside = [], False
    others = [e for e in build_web.SECTION_EMOJI if e != "📌"]
    for line in path.read_text(encoding="utf-8").splitlines():
        head = line.lstrip("# ").strip()
        if head.startswith("📌"):
            inside = True
            continue
        if inside and any(head.startswith(e) for e in others):
            break
        if not inside:
            continue
        s = line[2:] if line.startswith("- ") else line
        if not s.startswith("**"):
            continue
        tag, sep, rest = s[2:].partition("**")
        rest = rest.strip()
        if sep and tag and rest and rest[0] not in "：:":
            out.append(line)
    return out


class TestFocusNothingDropped(unittest.TestCase):
    """每份日報寫了幾條聚焦，網站資料就要有幾條。

    事故：`**[持續追蹤]**（續 12-21）` 標籤後沒有空格，舊 FOCUS_RE 要求空白，
    整則被丟、沒有任何錯誤訊息；09-25、10-06、12-22 各掉一則。
    """

    def test_every_news_file_keeps_all_focus_items(self):
        files = sorted((REPO_ROOT / "news").glob("????-??-??.md"))
        self.assertGreater(len(files), 200)
        mismatched = {}
        for f in files:
            want = len(_focus_lines_by_hand(f))
            got = len(build_web.parse_digest(f)["focus"])
            if want != got:
                mismatched[f.stem] = (want, got)
        self.assertEqual(mismatched, {})

    def test_no_space_after_tag_is_kept(self):
        m = build_web.FOCUS_RE.match("- **[持續追蹤]**（續 12-21）反彈擴大到股價。")
        self.assertEqual(m.group(1), "[持續追蹤]")
        self.assertEqual(m.group(2), "（續 12-21）反彈擴大到股價。")

    def test_definition_and_heading_lines_are_not_focus(self):
        for line in ("- **[新工具]**：未達**中**門檻、無跨來源印證者不列入。",
                     "**選材門檻 `[加入: 2026-07-16]`：**",
                     "- **[新工具]** ： 冒號前有空白也一樣"):
            self.assertIsNone(build_web.FOCUS_RE.match(line), line)

    def test_preview_drops_leading_continuation_mark(self):
        d = build_web.parse_digest(REPO_ROOT / "news" / "2026-12-21.md")
        self.assertFalse(d["preview"].startswith("（續"), d["preview"][:30])
        self.assertTrue(d["focus"][0]["text"].startswith("（續"))   # 聚焦區本身不動

    def test_days_that_used_to_lose_items(self):
        for date, n in (("2026-07-17", 5), ("2026-07-18", 5), ("2026-09-25", 4),
                        ("2026-10-06", 3), ("2026-12-22", 4)):
            d = build_web.parse_digest(REPO_ROOT / "news" / f"{date}.md")
            self.assertEqual(len(d["focus"]), n, date)


if __name__ == "__main__":
    unittest.main()


class TestTopicRadarSection(unittest.TestCase):
    """Regression (2026-08-14): 「🧭 專頁雷達」區塊（Topic Watch 定向抓取，08-13 起）
    未列入 SECTION_EMOJI 時，其 bullet 條目會被吞進前一區（付費方案動態），
    且「📡 來源狀態」表格行會黏在最後一則故事的 body 上。"""

    def _write(self, tmp_dir: Path) -> Path:
        f = tmp_dir / "2026-08-14.md"
        f.write_text(
            "# 每日新聞摘要\n\n"
            "**日期：** 2026-08-14 | **來源：** 2/2 | **文章數：** 3 | **更新時間：** 2026-08-14 00:00 UTC\n\n"
            "### 💰 付費方案動態\n\n"
            "**[Price story](https://example.com/p)**\n計費相關內文。\n"
            "`Google News / FT` · 08/14 07:52 UTC\n\n"
            "### 🧭 專頁雷達（定向抓取）\n\n"
            "- **[Radar A](https://example.com/a)** — 一句話說明 A（→ ai-agent-safety）\n"
            "- **[Radar B](https://example.com/b)** — 一句話說明 B（→ topics/ai-talent-flow）\n\n"
            "### 📡 來源狀態\n\n"
            "| 來源 | 狀態 | 條數 |\n|------|------|------|\n| Topic Watch | ✅ | 2 |\n",
            encoding="utf-8",
        )
        return f

    def test_radar_items_parsed_and_not_leaked_into_billing(self):
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            d = build_web.parse_digest(self._write(Path(td)))
        self.assertEqual(len(d["billing"]), 1)
        self.assertNotIn("|", d["billing"][0]["body"])
        self.assertEqual(len(d["topicRadar"]), 2)
        a, b = d["topicRadar"]
        self.assertEqual(a["title"], "Radar A")
        self.assertEqual(a["body"], "一句話說明 A")
        self.assertEqual(a["topic"], "ai-agent-safety")
        self.assertEqual(b["topic"], "topics/ai-talent-flow")
        self.assertEqual([s["name"] for s in d["sourceStatus"]], ["Topic Watch"])
