"""個別頁面加工的行為測試 — 從 app.js 抽純函式交給 node 跑，DOM 用最小假元素。

夾具都取自 2026-12-25 八位記者複驗時點名的實例：
- ledgerVerdict：上市標的的「✅」對的是股價方向，等的事沒出現也會是 ✅，只印「說中」會被讀成押中漲幅。
- issueState：「🔴 指路行」「✅ 已恢復」漏認；沒有狀態的說明句不算條目。
- entOrder：清單標「新的在上」，原表列序卻不是日期順序。
- personCallout：fiona-fung 頁頂沒有動態、john-jumper 第一個引用是「查無官方」標記。
- headsUnder／entryListName：月份清單收該月全部 h4，不管版型認不認得。
- pageSays：一句話要配那一句自己的日期。
沒有 node 的環境跳過。
"""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JS = (ROOT / "web_reader" / "assets" / "app.js").read_text(encoding="utf-8")


def _fn(name: str) -> str:
    m = re.search(r"\n  function " + name + r"\([^\n]*\) \{\n.*?\n  \}\n", JS, re.S)
    assert m, f"app.js 缺 {name}()——改名就必須同步本測試"
    return m.group(0)


def _const(name: str) -> str:
    m = re.search(r"\n  const " + name + r" = .*?;[^\n]*\n", JS, re.S)
    assert m, f"app.js 缺常數 {name}——改名就必須同步本測試"
    return m.group(0)


SRC = "".join(
    [_const(c) for c in ("LEDGER_DIR", "isDayHead", "TOC_SOURCES", "ENTRY_SOURCES", "BILL_STATES", "issueNos")]
    + [JS[JS.index("  const isEntrySource = "):JS.index("  // 標題 HTML → {")]]
    + [_fn(f) for f in ("ledgerVerdict", "issueState", "entDay", "entOrder", "personCallout", "headsUnder", "entryListName",
                        "splitTailParen", "isSourcePrefix", "splitHtmlTop", "splitEntryHead", "billState", "pageSays")]
) + """
const plainMd = s => s, isPersonPage = k => 'anthropicRel' in k;
// 一串兄弟元素：[標籤, 文字, 子元素…]
function sibs(list) {
  const els = list.map(([tagName, text, kids = []]) => {
    const e = {tagName, nodeName: tagName, textContent: text, innerHTML: text, children: kids.filter(k => k.nodeName !== '#text'), firstChild: kids[0] || null,
      querySelector(q) { for (const k of this.children) { if (k.tagName.toLowerCase() === q) return k; const r = k.querySelector(q); if (r) return r; } return null; }};
    kids.forEach((k, i) => { k.nextSibling = kids[i + 1] || null; });
    return e;
  });
  els.forEach((e, i) => { e.nextElementSibling = els[i + 1] || null; });
  return els;
}
const el = (...a) => sibs([a])[0], txt = t => ({nodeName: '#text', textContent: t});
"""


@unittest.skipUnless(shutil.which("node"), "需要 node 才能執行 app.js 片段")
class TestPageEnhance(unittest.TestCase):
    def run_js(self, expr: str, setup: str = ""):
        out = subprocess.run(["node", "-"], input=f"{SRC}\n{setup}\nprocess.stdout.write(JSON.stringify({expr}));",
                             capture_output=True, text=True, encoding="utf-8", timeout=20)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)

    # ── 對帳列 ──
    def test_verdict_says_what_was_right(self):
        v = lambda s, after: self.run_js(f"ledgerVerdict({json.dumps(s)}, {json.dumps(after)})")
        self.assertEqual(v("✅", "未出現（12-19 查：日報無官方權重）｜↑ 約 +4～9%（$126.00→12-16 收 $131.40）"), "股價方向說中，等的事沒出現")
        self.assertEqual(v("❌（判 ⚖️，實際兩週明確上漲）", "部分出現（12-19 查）｜↑ 約 +18%"), "股價方向說錯（判兩面，實際兩週明確上漲）")
        self.assertEqual(v("❌（判 〰 未定，實際單向上漲、非橫盤）", "出現（2026-12-05）｜↑ 約 +42%"), "股價方向說錯（判未定，實際單向上漲、非橫盤）")
        self.assertEqual(v("✅（催化劑如期出現）", "出現（2026-11-18～19：定價 $83，高於 $70～78 區間）"), "事件走向說中（催化劑如期出現）")
        self.assertEqual(v("❌（前提是 Anthropic 補貼，實為 Schwab 提供）", "出現（2026-11-14）｜股價 —（見表下註）"),
                         "事件走向說錯（前提是 Anthropic 補貼，實為 Schwab 提供）")
        self.assertEqual(v("～ 仍懸", "未出現（2026-10-17 查證）"), "還沒有答案，等的事沒出現")
        self.assertEqual(v("～（判未定且 CSCO 確實橫盤）", "出現（2026-10-10）｜CSCO ～（+1%）"), "股價大致持平，不算對錯（判未定且 CSCO 確實橫盤）")
        self.assertEqual(v("—（不可驗證）", "出現（2026-10-26）｜股價 —（見表下註）"), "無法驗證")
        self.assertEqual(v("—（不可驗證：查不到收盤價）", ""), "無法驗證（查不到收盤價）")

    # ── 已知問題、計費事故 ──
    def test_issue_state(self):
        st = lambda t: self.run_js(f"issueState({json.dumps(t)})")
        self.assertEqual(st("🔴 未修復｜某某"), "未修復")
        self.assertEqual(st("🔴 刪除 session 的功能請求：見「💡 功能請求」組 #13514 條目。"), "未修復")
        self.assertEqual(st("✅ 已修復 v2.1.309｜沙箱"), "已修復")
        self.assertEqual(st("✅ 已恢復（限時到 2027-01-03）｜/buddy"), "已修復")
        self.assertEqual(st("⛔ 30 天自動刪 session，官方拒修"), "其他")
        self.assertEqual(st("❓ 待查證（標 2026-12-01）"), "其他")
        for note in ("Claude API 單次請求上限為 128 MB", "讀者可做的事：自行定期備份", "已解決的 Anthropic Status 事故 40 起"):
            self.assertEqual(st(note), "", "沒有狀態的說明句不算條目")

    def test_billing_state_and_issue_numbers(self):
        self.assertEqual(self.run_js("['🔴 2026-12-21：新','⚖️ 2026-11-07：法院','✅ 2026-12-02：官方','2026-10-30：Reddit'].map(billState)"),
                         ["未解", "司法中", "已修", "沒標狀態"])
        self.assertEqual(self.run_js("issueNos('另見 #80872、#64480；第 #1 名')"), ["#80872", "#64480"])

    # ── 企業清單 ──
    def test_enterprise_rows_newest_first(self):
        rows = [{"eventDate": "", "confirmedDate": "2026-10-01"}, {"eventDate": "", "confirmedDate": "2026-11-09"},
                {"eventDate": "2025", "confirmedDate": "2026-10-05"}, {"eventDate": "2026-07-10", "confirmedDate": "2026-12-01"},
                {"eventDate": "", "confirmedDate": "2026-10-01（首見 2026-07-06）"}]
        self.assertEqual(self.run_js(f"entOrder({json.dumps(rows)})"), [1, 0, 4, 3, 2])

    # ── 人物頁頂動態 ──
    def test_person_callout(self):
        dated = "el('BLOCKQUOTE','',[el('P','',[el('STRONG','最新報導'),txt('（2026-06-26）')])])"
        pending = "el('BLOCKQUOTE','',[el('P','',[txt('🔎 '),el('STRONG','查無官方'),txt('（標 2026-08-10｜查 Alphabet）')])])"
        bare = "el('BLOCKQUOTE','',[el('P','',[el('STRONG','查無官方'),txt('（標 2026-08-10）')])])"
        inside = "el('BLOCKQUOTE','',[el('P','',[el('STRONG','歸屬釐清：'),txt(' 此論述')])])"
        at = lambda kids: self.run_js(f"(k => k.indexOf(personCallout({{children: k}})))([{kids}])")
        self.assertEqual(at(f"{pending},{dated},el('H2','現況')"), 1)
        self.assertEqual(at(f"{bare},{dated},el('H2','現況')"), 1)
        self.assertEqual(at(f"el('H2','現況'),{inside},{dated}"), -1, "第一個 h2 之後的都不是頁頂動態")

    # ── 月份清單 ──
    def test_month_collects_every_h4_until_next_month(self):
        page = "sibs([['H3','2026-11'],['H4','a'],['UL',''],['H4','認不出欄位的'],['P',''],['H4','c'],['H3','2026-10'],['H4','d']])"
        self.assertEqual(self.run_js(f"headsUnder({page}[0], 'H4').map(h => h.textContent)"), ["a", "認不出欄位的", "c"])
        nested = "sibs([['H2','2026-09'],['H4','散的'],['H3','組'],['H4','組內'],['H2','2026-08'],['H4','x']])"
        self.assertEqual(self.run_js(f"headsUnder({nested}[0], 'H4').map(h => h.textContent)"), ["散的", "組內"])

    def test_entry_names(self):
        name = lambda sibs: self.run_js(f"entryListName(sibs({sibs})[0])")
        self.assertEqual(name("[['H4','Reuters：估值上調（2026-12-15，單一來源）']]"), {"d": "12-15", "name": "估值上調"})
        self.assertEqual(name("[['H4','沒有日期的標題']]"), {"d": "", "name": "沒有日期的標題"})
        self.assertEqual(name("[['H4','2026-12-21'],['UL','',[el('LI','',[el('STRONG','第八則：')]),el('LI','')]],['H4','x']]"),
                         {"d": "12-21", "name": "第八則（當天共 2 條）"})
        self.assertEqual(name("[['H4','✅ 2026-05-20：Claude Code 定價溝通混亂事件']]"), {"d": "05-20", "name": "✅ Claude Code 定價溝通混亂事件"})

    def test_month_lists_do_not_depend_on_entry_layout(self):
        self.assertIn("monthEntryLists(id, bodyEl);", JS)

    # ── 一句話與它的日期 ──
    def test_page_says_pairs_sentence_with_its_own_date(self):
        says = lambda k: self.run_js(f"pageSays({json.dumps(k)})")
        self.assertEqual(says({"latestHeadline": "退役日", "headlineDate": "2026-12-23", "lastNewsUpdate": "2026-09-28"}),
                         {"text": "退役日", "date": "2026-12-23"})
        self.assertEqual(says({"latestHeadline": "x", "lastNewsUpdate": "2026-12-22"})["date"], "2026-12-22")
        person = {"anthropicRel": "現任", "identity": "工程副總裁", "lastNewsUpdate": "2026-11-08"}
        self.assertEqual(says(person), {"text": "工程副總裁", "date": ""}, "身分句不配新聞日期")
        self.assertEqual(says({**person, "personLatest": {"date": "2026-06-22", "text": "受訪"}}), {"text": "工程副總裁｜受訪", "date": "2026-06-22"})

    def test_person_head_prints_event_date(self):
        head = lambda k: self.run_js(f"personHeadHtml({json.dumps(k)})", _fn("personHeadHtml") + "const esc = s => s;")
        self.assertIn("最後動態<b>2026-12-19</b>", head({"personLatest": {"date": "2026-12-14", "text": "x", "eventDate": "2026-12-19"}}))
        self.assertIn("最後新聞<b>2026-06-26</b>", head({"lastNewsUpdate": "2026-06-26"}))

    def test_list_tags_sentence_date_only_when_it_differs(self):
        tag = lambda k: self.run_js(f"saidTag({json.dumps(k)})", _fn("listDate") + _fn("saidTag") + "const esc = s => s;")
        k = {"latestHeadline": "退役日", "headlineDate": "2026-12-23", "lastNewsUpdate": "2026-09-28"}
        self.assertIn(">12-23 的消息</span>", tag(k))
        self.assertEqual(tag({**k, "lastNewsUpdate": "2026-12-23"}), "")
        self.assertEqual(tag({**k, "headlineDate": None}), "")
        label = re.search(r"key: 'lastNewsUpdated', label: '([^']+)'", JS).group(1)
        self.assertIn(f'<div class="entity-colhead">{label}</div>', JS, "右欄欄名要與排序鈕同名")

    def test_lead_callout_goes_before_check_note(self):
        """john-jumper：第一個引用是「查無官方」註記，頁頂框的樣式套錯塊。"""
        mk = ("const body = kids => { const b = {children: kids, querySelector: () => kids.find(k => k.tagName === 'BLOCKQUOTE') || null};"
              "kids.forEach(k => { k.before = x => { kids.splice(kids.indexOf(x), 1); kids.splice(kids.indexOf(k), 0, x); }; }); return b; };"
              "const run = kids => { leadCalloutFirst(body(kids)); return kids.map(k => k.textContent.slice(0, 6)); };") + _fn("leadCalloutFirst")
        note = "el('BLOCKQUOTE','🔎 查無官方（標 2026-08-10）',[el('P','',[txt('🔎 '),el('STRONG','查無官方'),txt('（標 2026-08-10）')])])"
        news = "el('BLOCKQUOTE','最新報導（2026-06-26）',[el('P','',[el('STRONG','最新報導'),txt('（2026-06-26）')])])"
        other = "el('BLOCKQUOTE','這頁在回答什麼',[el('P','',[el('STRONG','這頁在回答什麼')])])"
        self.assertEqual(self.run_js(f"run([{note},{news}])", mk)[0], "最新報導（2")
        self.assertEqual(self.run_js(f"run([{other},{news}])", mk)[0], "這頁在回答什", "不是查證註記就不搬")
        self.assertEqual(len(self.run_js(f"run([{note}])", mk)), 1)

    def test_long_identifier_in_heading_can_wrap(self):
        """功能雷達頁 h3 的 CLAUDE_CODE_DISABLE_FILE_MENTIONS 曾把 375px 撐寬 42px。"""
        css = (ROOT / "web_reader" / "assets" / "design.css").read_text(encoding="utf-8")
        self.assertRegex(css, r"\.detail__body :is\(h2, h3, h4, p, li\) \{ overflow-wrap: break-word; \}")

    def test_flag_search_buttons_and_long_names_are_styled(self):
        """真瀏覽器看到的：區名鈕是預設灰底、長旗標名蓋到「首見」欄。"""
        css = (ROOT / "web_reader" / "assets" / "design.css").read_text(encoding="utf-8")
        self.assertIn('class="textbtn"', _fn("flagSearch"))
        self.assertRegex(css, r"\n\.textbtn \{[^}]*background: none;")
        self.assertRegex(css, r"\n\.detail__body \.flagfold__table td:first-child, [^{]*code \{ white-space: normal;")

    def test_numbered_headings_skip_phone_counter(self):
        css = (ROOT / "web_reader" / "assets" / "design.css").read_text(encoding="utf-8")
        self.assertRegex(css, r"\.detail__body h2\.h2--num::before \{ content: none;")
        self.assertIn("'h2--num'", JS)


if __name__ == "__main__":
    unittest.main()
