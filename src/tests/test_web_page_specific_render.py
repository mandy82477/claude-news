"""個別頁面專屬渲染的結構契約 — app.js／design.css 字串斷言，不需瀏覽器。

四個頁面的畫面排列是靠 app.js 用「節標題／表頭文字」對 markdown 接線的：
標題或表頭一改名，接線就靜默失效（畫面退回舊樣子，沒有任何檢查轉紅）。
這裡守兩件事：(1) 接線用的字串在對應的 wiki 頁真的存在；(2) 已裁決的畫面規則沒被改回去。

1. 功能雷達：當日 callout → ⭐ → ⏰ 先出現，卡片上限 3，評分說明在頁尾，篩選鈕在卡片之前。
2. 實驗功能頁：階＝1 的列收進「只有名字的旗標（N）」，markdown 不動。
3. 投資母頁：已畫成步驟圖／時間軸的兩張原始表收進「展開原始表格」。
4. 企業工具追蹤：現況表改成可篩選清單、矩陣接在清單後面；≤480px 不顯示矩陣，改一句說明指回清單。

像素層級的驗收（420px 下「⏰ 倒數中」y < 2580 等）只能靠 Playwright，不在這裡。
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
APP_JS = ROOT / "web_reader" / "assets" / "app.js"
CSS = ROOT / "web_reader" / "assets" / "design.css"
WIKI = ROOT / "wiki"


def _func(js: str, name: str) -> str:
    m = re.search(r"\n  function " + name + r"\([^)]*\) \{\n.*?\n  \}\n", js, re.S)
    assert m, f"app.js 缺 {name}()——改名就必須同步本測試"
    return m.group(0)


def _h2s(path: Path) -> list[str]:
    return [l[3:].strip() for l in path.read_text(encoding="utf-8").splitlines() if l.startswith("## ")]


def _js_list(js: str, const: str) -> list[str]:
    m = re.search(r"const " + const + r" = \[([^\]]*)\]", js)
    assert m, f"app.js 缺 {const} 常數"
    return re.findall(r"'([^']+)'", m.group(1))


class TestPageSpecificRender(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = CSS.read_text(encoding="utf-8")

    # ── 1. 功能雷達 ──────────────────────────────────────────────────────────
    def test_radar_card_cap_is_three(self):
        m = re.search(r"RADAR_NEW_MAX = (\d+)", self.js)
        self.assertIsNotNone(m)
        self.assertLessEqual(int(m.group(1)), 3, "卡片上限已裁決為 3，放大會把 ⭐／⏰ 再擠下去")

    def test_radar_lead_and_tail_sections_exist_in_page(self):
        h2s = _h2s(WIKI / "feature-radar.md")
        lead, tail = _js_list(self.js, "RADAR_LEAD"), _js_list(self.js, "RADAR_TAIL")
        self.assertEqual([s[0] for s in lead], ["⭐", "⏰"], "先 ⭐ 再 ⏰")
        self.assertEqual(tail, ["評分說明"])
        for name in lead + tail:
            self.assertTrue(any(h.startswith(name) for h in h2s),
                            f"wiki/feature-radar.md 沒有以「{name}」開頭的 ## 節——節名改了要同步 app.js")

    def test_radar_board_is_moved_after_lead_sections(self):
        fn = _func(self.js, "enhanceRadarPage")
        self.assertIn("RADAR_LEAD.forEach", fn)
        self.assertIn("slot.replaceWith(board)", fn)
        self.assertIn("RADAR_TAIL.forEach", fn)
        self.assertLess(fn.index("RADAR_LEAD.forEach"), fn.index("slot.replaceWith(board)"))

    def test_radar_filter_chips_come_before_cards(self):
        fn = _func(self.js, "renderRadarBoard")
        tpl = fn[fn.index('<section class="rboard"'):]
        self.assertLess(tpl.index("rboard__vchips"), tpl.index('class="rcards"'),
                        "篩選鈕要在卡片區一開始就看得到")

    # ── 2. 實驗功能頁 ────────────────────────────────────────────────────────
    def test_flag_fold_columns_match_page_table_header(self):
        cols = dict(re.findall(r"(FLAG_\w+_COL) = '([^']+)'", self.js))
        self.assertEqual(set(cols), {"FLAG_TIER_COL", "FLAG_NAME_COL"})
        text = (WIKI / "topics" / "claude-code-experimental.md").read_text(encoding="utf-8")
        headers = [[c.strip() for c in l.strip("|").split("|")] for l in text.splitlines() if l.startswith("| 旗標 |")]
        self.assertTrue(any(cols["FLAG_TIER_COL"] in h and cols["FLAG_NAME_COL"] in h for h in headers),
                        "旗標追蹤表的表頭改了——app.js foldNameOnlyFlags 會找不到表，三百多列全攤開")

    def test_flag_fold_is_wired_and_labelled(self):
        self.assertIn("if (id === 'claude-code-experimental') foldNameOnlyFlags(", self.js)
        fn = _func(self.js, "foldNameOnlyFlags")
        self.assertIn("只有名字的旗標（${bare.length}）", fn)
        self.assertIn("createElement('details')", fn)
        self.assertRegex(self.css, r"\.flagfold__table tr\.lf-off \{ display: none; \}")
        # 搜尋要涵蓋每一區：只搜「只有名字的」會讓有證據的旗標看起來查無資料
        self.assertIn("flagOtherAreas(body, table, fold)", fn)
        h2s = _h2s(WIKI / "topics" / "claude-code-experimental.md")
        for name in re.findall(r"sec\('([^']+)'\)", _func(self.js, "flagOtherAreas")):
            self.assertIn(name, h2s, "旗標搜尋接線的節名不在頁上")

    # ── 3. 投資母頁 ──────────────────────────────────────────────────────────
    def test_market_source_tables_are_folded_not_hidden(self):
        fn = _func(self.js, "enhanceMarketPage")
        # `.detail__body table { display: block }` 會蓋掉 hidden 屬性：只設 hidden 等於沒收
        self.assertNotIn("tbl.hidden = true", fn)
        self.assertEqual(fn.count("foldSourceTable(sectionTable("), 2)
        self.assertIn("展開原始表格", fn)
        h2s = _h2s(WIKI / "topics" / "market-signals.md")
        for name in re.findall(r"startsWith\('([^']+)'\)", fn):
            self.assertTrue(any(h.startswith(name) for h in h2s),
                            f"wiki/topics/market-signals.md 沒有以「{name}」開頭的 ## 節")

    # ── 4. 企業工具追蹤 ──────────────────────────────────────────────────────
    def test_enterprise_matrix_hidden_on_phone(self):
        fn = _func(self.js, "renderEnterpriseMatrix")
        self.assertIn("矩陣請用桌機查看", fn)
        self.assertIn('class="et-mobile-note"', fn)
        self.assertRegex(self.css, r"\n\.et-mobile-note \{ display: none; \}")
        m = re.search(r"@media \(max-width: 480px\) \{\n(?:  .*\n|\n)*?\}\n?", self.css[self.css.index("\n.et-mobile-note { display: none; }"):])
        self.assertIsNotNone(m, "找不到 .et-mobile-note 之後的 ≤480px 區塊")
        block = m.group(0)
        self.assertRegex(block, r"\.et-wrap \.et-scroll[^{]*\{ display: none; \}")
        self.assertRegex(block, r"\.et-mobile-note \{\s*display: block;")

    def test_enterprise_matrix_comes_after_list_not_before_body(self):
        fn = _func(self.js, "enhanceEnterprisePage")
        self.assertLess(fn.index("tbl.replaceWith(box)"), fn.index("box.insertAdjacentHTML('afterend', renderEnterpriseMatrix"))
        page = self.js[self.js.index("async function renderWikiPage("):]
        self.assertNotIn("trackerHtml = renderEnterpriseMatrix", page, "矩陣又被塞回正文之前，會把 callout 推到三千多 px 之後")

    def test_enterprise_status_has_no_traffic_light_colour(self):
        for cls in (r"\.et-cell", r"\.entl__st", r"\.pill--role", r"\.vchk"):
            for block in re.findall(cls + r"[^{}]*\{[^}]*\}", self.css):
                self.assertNotRegex(block, r"--(success|warn|danger|info)\b|rgba?\(|#[0-9a-fA-F]{3,6}\b", block)

    def test_enterprise_note_points_to_existing_section(self):
        m = re.search(r"const ET_TABLE_ANCHOR = '([^']+)'", self.js)
        self.assertIsNotNone(m)
        self.assertIn(m.group(1), _h2s(WIKI / "topics" / "enterprise-tool-tracker.md"),
                      "手機說明句指到的節不存在——節名改了要同步 app.js")


if __name__ == "__main__":
    unittest.main()
