"""build_web 端的投資訊號解析契約（wiki/topics/market-signals.md → 日報頁 💰 條目）。

判讀標題 `### 💰 事件名（YYYY-MM-DD）` 是規格（`.claude/reporter-rules/market/daily.md`
「判讀格式（機械契約字串）」表）與程式（`MARKET_SIGNAL_RE`）的共同契約。形狀漂了
不會有任何錯誤訊息——網站上的 💰 條目只是消失，正是 2026-08-14 日報區塊 emoji
的死法。本檔把三件事釘住：

  1. 取的是子樹裡最新一則（各頁最新在上、跨頁比日期）且標題／日期／所在頁解析正確
     （2026-11-02 第 22 波起判讀住四子頁，母頁沒有 `### 💰`；只讀母頁的話 💰 條目會靜默消失）
  2. 日期對得上的那天才注入 marketSignal，其餘日期不動
  3. 頁面不存在或無任何判讀時回 None（無訊號的日子頁面本來就不動）

另加一條真實頁面的煙霧測試：正式頁若有判讀，必須解析得出來。
"""
import tempfile
import unittest
from pathlib import Path

from tests._helpers import load_script_module, REPO_ROOT

build_web = load_script_module("build_web")

PAGE = """# 投資訊號判讀

**狀態：** ongoing

## 近期判讀

### 💰 最新事件名（2026-09-04）

**方向**：某公司 ↑。

### 💰 較舊事件名（2026-08-26）

**方向**：某公司 ～。
"""


class TestParseMarketSignal(unittest.TestCase):
    def _write(self, text: str) -> Path:
        d = Path(tempfile.mkdtemp())
        f = d / "market-signals.md"
        f.write_text(text, encoding="utf-8")
        return f

    def test_takes_latest_entry(self):
        sig = build_web.parse_market_signal(self._write(PAGE))
        self.assertEqual(sig, {"title": "最新事件名", "date": "2026-09-04", "page": "market-signals"})

    def test_takes_latest_across_pages(self):
        """子頁的日期比母頁新 → 取子頁那則，並帶出所在頁（網站點擊直達子頁）。"""
        d = Path(tempfile.mkdtemp())
        (d / "market-signals.md").write_text("# 母頁\n\n本頁不放判讀。\n", encoding="utf-8")
        (d / "market-signals-ipo.md").write_text(PAGE, encoding="utf-8")
        (d / "market-signals-legal.md").write_text("### 💰 更新的一則（2026-09-05）\n", encoding="utf-8")
        sig = build_web.parse_market_signal([d / "market-signals.md", d / "market-signals-ipo.md",
                                             d / "market-signals-legal.md"])
        self.assertEqual(sig, {"title": "更新的一則", "date": "2026-09-05", "page": "market-signals-legal"})

    def test_h4_shell_is_not_a_signal(self):
        """母頁的同名指路殼用 h4，不得被當成判讀（只認 ###）。"""
        self.assertIsNone(build_web.parse_market_signal(self._write("#### 💰 殼（2026-09-29）\n")))

    def test_missing_page_returns_none(self):
        self.assertIsNone(build_web.parse_market_signal(Path("no-such-file.md")))

    def test_no_signal_entries_returns_none(self):
        f = self._write("# 投資訊號判讀\n\n## 近期判讀\n\n本週無訊號。\n")
        self.assertIsNone(build_web.parse_market_signal(f))

    def test_heading_shape_must_match(self):
        """缺 💰、缺全形括號日期、或標成 h2 都不算判讀（契約收得夠緊）。"""
        for bad in ("### 事件名（2026-09-04）",
                    "### 💰 事件名 (2026-09-04)",
                    "## 💰 事件名（2026-09-04）"):
            with self.subTest(bad=bad):
                self.assertIsNone(build_web.parse_market_signal(self._write(bad + "\n")))


class TestAttachMarketSignal(unittest.TestCase):
    def setUp(self):
        self.digests = {"2026-09-04": {"date": "2026-09-04"},
                        "2026-09-03": {"date": "2026-09-03"}}

    def test_injects_only_on_matching_date(self):
        sig = {"title": "事件", "date": "2026-09-04"}
        build_web.attach_market_signal(self.digests, sig)
        self.assertEqual(self.digests["2026-09-04"]["marketSignal"], sig)
        self.assertNotIn("marketSignal", self.digests["2026-09-03"])

    def test_no_signal_injects_nothing(self):
        build_web.attach_market_signal(self.digests, None)
        for d in self.digests.values():
            self.assertNotIn("marketSignal", d)

    def test_date_without_digest_is_noop(self):
        build_web.attach_market_signal(self.digests, {"title": "事件", "date": "2026-01-01"})
        for d in self.digests.values():
            self.assertNotIn("marketSignal", d)


CHILDREN = {"market-signals-ipo", "market-signals-legal", "market-signals-compute", "market-signals-customers"}


class TestRealPage(unittest.TestCase):
    def test_subtree_found_by_parent_field(self):
        """子頁清單從標頭「上層」現算：四子頁都要被找到（漏一頁＝那頁的判讀永遠上不了網站）。"""
        page = REPO_ROOT / "wiki" / "topics" / "market-signals.md"
        if not page.exists():
            self.skipTest("market-signals.md 不存在")
        found = {f.stem for f in build_web.market_signal_pages(page)}
        self.assertTrue(CHILDREN <= found, f"上層指向 market-signals 的子頁少了：{CHILDREN - found}")

    def test_live_subtree_parses_if_it_has_entries(self):
        pages = build_web.market_signal_pages()
        texts = [f.read_text(encoding="utf-8") for f in pages if f.exists()]
        if not any("### 💰" in t for t in texts):
            self.skipTest("正式頁目前無判讀條目")
        sig = build_web.parse_market_signal(pages)
        self.assertIsNotNone(sig, "子樹有 ### 💰 標題卻解析不出——標題形狀已漂")
        self.assertRegex(sig["date"], r"^\d{4}-\d{2}-\d{2}$")
        newest = max(m[1] for t in texts for m in build_web.MARKET_SIGNAL_RE.findall(t))
        self.assertEqual(sig["date"], newest, "取到的不是子樹裡最新的一則")

    def test_disclaimer_callout_is_first_callout(self):
        """頁首免責 callout 常駐、不得移除（.claude/reporter-rules/market/daily.md「定位與禁止指令措辭」）。

        2026-10-03 前這條只有文字。禁詞（買進／加碼／布局…）刻意不做機械掃描：規則本身豁免
        「引用他人行為的事實敘述」，當天正式頁 9 處命中全是這類（Nvidia 加碼投資、算力布局），
        掃了只會誤報。
        """
        for name in ["market-signals", *sorted(CHILDREN)]:
            page = REPO_ROOT / "wiki" / "topics" / f"{name}.md"
            if not page.exists():
                continue
            with self.subTest(page=name):
                body = page.read_text(encoding="utf-8").split("\n# ", 1)[-1]
                first_callout = next((ln for ln in body.splitlines() if ln.startswith(">")), "")
                self.assertIn("非投資建議", first_callout)


EVENTS_PAGE = """# 投資訊號判讀

## 接下來要盯的事件

先看這張表。

| 什麼時候 | 事件 | 為什麼重要、到時候看什麼 | 誰有感 |
|---|---|---|---|
| **2026-12-21**（媒體一致） | 納入指數 | 基金必須買。看成交量 | ANT、CRWV、持有 ETF 的人 |
| 約 2027-02 至 03（本頁推論） | 第一份財報 | 第一次定期公布。看財報日 | ANT、AMZN |
| 約 2027-05 中旬（本頁推算） | 鎖定期到期 | 可賣股數變多。看解禁股數 | ANT |
| 未定 | 信用評等 | 決定借錢利率。看評等 | ANT、BX |

%% | 2099-01-01 | 註解裡的假列 | 不該被讀到 | ANT | %%

## 摘要

| 標的 | 關係 | 方向 | 催化劑 |
|---|---|---|---|
| 2030-01-01 | 別節的表 | 不算 | ANT |
"""


class TestParseMarketEvents(unittest.TestCase):
    """母頁事件表 → 網站頁頂時間軸的資料（app.js renderMarketBoard 吃這個形狀）。"""

    def _events(self, text):
        d = Path(tempfile.mkdtemp())
        f = d / "market-signals.md"
        f.write_text(text, encoding="utf-8")
        return build_web.parse_market_events(f)

    def test_reads_only_rows_of_the_events_section(self):
        evs = self._events(EVENTS_PAGE)
        self.assertEqual([e["title"] for e in evs], ["納入指數", "第一份財報", "鎖定期到期", "信用評等"])

    def test_exact_date_can_be_counted_down(self):
        ev = self._events(EVENTS_PAGE)[0]
        self.assertEqual((ev["precision"], ev["date"], ev["when"], ev["source"]),
                         ("exact", "2026-12-21", "2026-12-21", "媒體一致"))

    def test_approximate_month_is_not_an_exact_date(self):
        evs = self._events(EVENTS_PAGE)
        self.assertEqual((evs[1]["precision"], evs[1]["date"], evs[1]["dateTo"]), ("approx", "2027-02", "2027-03"))
        self.assertEqual((evs[2]["precision"], evs[2]["date"]), ("approx", "2027-05"))
        self.assertNotIn("dateTo", evs[2])

    def test_undated_event_is_tbd(self):
        ev = self._events(EVENTS_PAGE)[3]
        self.assertEqual((ev["precision"], ev["date"]), ("tbd", ""))

    def test_tickers_are_split_from_other_audiences(self):
        ev = self._events(EVENTS_PAGE)[0]
        self.assertEqual(ev["who"], ["ANT", "CRWV", "持有 ETF 的人"])
        self.assertEqual(ev["tickers"], ["ANT", "CRWV"])

    def test_missing_section_or_file_gives_empty_list(self):
        self.assertEqual(self._events("# 頁\n\n## 摘要\n\n沒有事件表\n"), [])
        self.assertEqual(build_web.parse_market_events(Path("no-such-file.md")), [])

    def test_real_page_has_events_the_site_can_draw(self):
        evs = build_web.parse_market_events()
        self.assertGreaterEqual(len(evs), 1)
        for ev in evs:
            self.assertIn(ev["precision"], ("exact", "approx", "tbd"))
            self.assertTrue(ev["title"] and ev["why"] and ev["who"], ev)


class TestParseMarketRoadmap(unittest.TestCase):
    """母頁「上市路線圖」→ 網站頁頂步驟圖。"""

    PAGE = """# 頁

## 上市路線圖

十步。

| 第幾步 | 這一步是什麼、要注意什麼 | Anthropic 的情況 | 狀態 |
|---|---|---|---|
| 1 機密遞件 | 草稿交給證管會 | 2026-06-01 送交 | 已完成 |
| 2 公開招股書（S-1） | 第一份真實財報 | 2026-10-26 提交 | 下一步 |
| 3 定價 | 掛牌前一晚定價 | 未定 | 還沒到 |
| 沒有步驟號 | x | y | 已完成 |

## 接下來要盯的事件

| 什麼時候 | 事件 | 為什麼 | 誰 |
|---|---|---|---|
| 4 假列 | 別節的表 | 不算 | 已完成 |
"""

    def _steps(self, text):
        f = Path(tempfile.mkdtemp()) / "market-signals.md"
        f.write_text(text, encoding="utf-8")
        return build_web.parse_market_roadmap(f)

    def test_steps_in_order_with_status(self):
        steps = self._steps(self.PAGE)
        self.assertEqual([(s["n"], s["name"], s["status"]) for s in steps],
                         [(1, "機密遞件", "done"), (2, "公開招股書（S-1）", "next"), (3, "定價", "todo")])
        self.assertEqual((steps[0]["what"], steps[0]["case"]), ("草稿交給證管會", "2026-06-01 送交"))

    def test_missing_section_gives_empty_list(self):
        self.assertEqual(self._steps("# 頁\n\n## 摘要\n"), [])

    def test_real_page_has_exactly_one_next_step(self):
        steps = build_web.parse_market_roadmap()
        self.assertGreaterEqual(len(steps), 6)
        self.assertEqual([s["n"] for s in steps], list(range(1, len(steps) + 1)))
        self.assertEqual(sum(1 for s in steps if s["status"] == "next"), 1,
                         "路線圖同時只能有一列是「下一步」——網站靠它標出現在在哪")
        nxt = next(i for i, s in enumerate(steps) if s["status"] == "next")
        self.assertTrue(all(s["status"] == "done" for s in steps[:nxt]))
        self.assertTrue(all(s["status"] == "todo" for s in steps[nxt + 1:]))


class TestParseMarketLatest(unittest.TestCase):
    """母頁頁頂「最新判讀」：跨子頁取最新幾則的全文。"""

    def _pages(self, **files):
        d = Path(tempfile.mkdtemp())
        out = []
        for name, text in files.items():
            f = d / f"{name}.md"
            f.write_text(text, encoding="utf-8")
            out.append(f)
        return out

    A = ("# 算力頁\n\n## 近期判讀\n\n### 💰 新的（2026-12-16）\n\n**一眼**：📈 正面\n\n**一課｜先問是不是同一筆**\n\n- 概念：甲\n\n"
         "### 💰 舊的（2026-12-01）\n\n**一眼**：〰 未定\n\n---\n\n## 追蹤中的里程碑\n\n不該被讀進來\n")
    B = "# 法律頁\n\n### 💰 中間（2026-12-10）\n\n**一眼**：📉 負面\n%% 註解 %%\n\n#### 💰 殼（2026-12-17）\n\n搬走了\n"

    def test_newest_first_across_pages(self):
        got = build_web.parse_market_latest(self._pages(a=self.A, b=self.B))
        self.assertEqual([(e["date"], e["title"], e["page"]) for e in got],
                         [("2026-12-16", "新的", "a"), ("2026-12-10", "中間", "b"), ("2026-12-01", "舊的", "a")])

    def test_body_is_the_whole_entry_and_stops_at_next_heading(self):
        got = build_web.parse_market_latest(self._pages(a=self.A, b=self.B))
        self.assertIn("一課｜先問是不是同一筆", got[0]["markdown"])
        self.assertIn("- 概念：甲", got[0]["markdown"])
        self.assertNotIn("舊的", got[0]["markdown"])
        self.assertNotIn("不該被讀進來", got[2]["markdown"])
        self.assertNotIn("註解", got[1]["markdown"])
        self.assertEqual(got[0]["pageName"], "算力頁")

    def test_h4_shell_is_not_an_entry_and_n_caps(self):
        pages = self._pages(a=self.A, b=self.B)
        self.assertNotIn("殼", [e["title"] for e in build_web.parse_market_latest(pages)])
        self.assertEqual(len(build_web.parse_market_latest(pages, n=2)), 2)

    def test_real_subtree_has_latest_entries_with_a_lesson(self):
        got = build_web.parse_market_latest(build_web.market_signal_pages())
        self.assertEqual(len(got), build_web.MARKET_LATEST_N)
        self.assertEqual(got, sorted(got, key=lambda e: e["date"], reverse=True))
        # 「一課」自 2026-12-22 起只在有新課時寫，最新幾則可以都沒有，不再要求
        self.assertTrue(all("**一眼**" in e["markdown"] for e in got))


class TestJudgmentSpec(unittest.TestCase):
    """判讀格式的規格端（daily.md 的 fence）與檢查端（check_market_pages）說的是同一件事。"""

    SPEC = REPO_ROOT / ".claude" / "reporter-rules" / "market" / "daily.md"

    def test_spec_skeleton_passes_its_own_check(self):
        cmp_ = load_script_module("check_market_pages")
        spec = self.SPEC.read_text(encoding="utf-8")
        fence = spec.split("```markdown\n", 1)[1].split("```", 1)[0]
        page = fence.replace("YYYY-MM-DD", "2099-01-05").replace("五值之一", "官方一手").replace("四值之一", "官方一手")
        self.assertEqual(cmp_.check_new_format({"market-signals-ipo": page}), [])

    def test_spec_dropped_the_boilerplate(self):
        spec = self.SPEC.read_text(encoding="utf-8")
        self.assertNotIn("什麼都不做", spec, "固定的 (a) 選項已刪，規格不該再要求")
        self.assertNotIn("複習：", spec, "一課只在有新課時寫，沒有「複習」寫法")


class TestOwnership(unittest.TestCase):
    """懸置命中與轉知帳都要派給投資分析記者——領域欄是商業，沒有覆寫就會派給商業記者
    （第 22 波查到 data/pending-signals.jsonl 本頁 285 筆命中全記在商業記者名下）。"""

    def test_pending_hits_go_to_market_reporter(self):
        pm = load_script_module("pending_markers")
        spv = load_script_module("scan_pending_verifications")
        for name in ["market-signals", *sorted(CHILDREN)]:
            with self.subTest(page=name):
                r = pm.reporter_of(pm.WIKI_DIR / "topics" / f"{name}.md")
                self.assertEqual(r, "wiki-reporter-market")
                self.assertEqual(spv.REPORTER_LABEL.get(r), "投資分析", "標籤缺了，scan 的分組輸出會整組漏印")

    def test_handoff_owner_is_market(self):
        ph = load_script_module("pending_handoffs")
        for name in ["market-signals", *sorted(CHILDREN)]:
            with self.subTest(page=name):
                self.assertEqual(ph.OWNER_OVERRIDES.get(f"topics/{name}"), "投資分析")


if __name__ == "__main__":
    unittest.main()
