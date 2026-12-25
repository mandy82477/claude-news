"""web reader 逐則內容的呈現 — 從 app.js 抽純函式交給 node 跑（同 test_web_toc.py）。

- bareUrlToken：裸網址在第一個全形標點或中文前截斷。
- judgeCard：投資判讀的六問卡，拆欄後一個字都不能少；認不出就回 null。
- ledgerRowHtml：結算表對帳列，⏳ 印「未結算」、方向與對錯只用文字。
- splitEntryHead：事件標題拆三段，接回來必須與原文相同（錨點靠它還原）。
- entryFieldOrder／pplRecent／pplBuildIssues（rel）／newerThanLatest／issueState。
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
CSS = (ROOT / "web_reader" / "assets" / "design.css").read_text(encoding="utf-8")
TOPICS = ROOT / "wiki" / "topics"
SAFETY = ["ai-agent-safety-product-vulns", "ai-agent-safety-prompt-injection",
          "ai-agent-safety-injection-defense", "ai-agent-safety-cyber"]


def _fn(name: str) -> str:
    m = re.search(r"\n  function " + name + r"\([^\n]*\) \{\n.*?\n  \}\n", JS, re.S)
    assert m, f"app.js 缺 {name}()——改名就必須同步本測試"
    return m.group(0)


def _const(name: str) -> str:
    m = re.search(r"\n  const " + name + r" = .*?;[^\n]*\n", JS, re.S)
    assert m, f"app.js 缺常數 {name}——改名就必須同步本測試"
    return m.group(0)


SRC = "".join(
    [_const(c) for c in ("BARE_URL_STOP", "JUDGE_KEY_RE", "LEDGER_DIR", "ledgerWords", "TOC_SOURCES", "ENTRY_SOURCES",
                         "ENTRY_FIELDS", "PPL_RECENT_DAYS", "MARKET_DIR_ICON")]
    + [re.search(r"\n  const isEntrySource = .*?\n  \}\);\n", JS, re.S).group(0)]
    + [_fn(f) for f in ("esc", "bareUrlToken", "splitHtmlTop", "marketDirIcon", "judgeCard", "ledgerVerdict",
                        "ledgerRowHtml", "splitTailParen", "isSourcePrefix", "splitEntryHead", "entryHeadHtml",
                        "entryFieldOrder", "pplRecent", "pplBuildIssues", "parseCcVersion", "cmpVersion",
                        "newerThanLatest", "issueState")]
)


def _md(path: Path) -> str:
    return re.sub(r"%%.*?%%", "", path.read_text(encoding="utf-8-sig"), flags=re.S)


def _html(md: str) -> str:
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", md)


def _chars(s: str) -> str:
    return "".join(sorted(re.sub(r"<[^>]*>|\s", "", s)))


@unittest.skipUnless(shutil.which("node"), "需要 node 才能執行 app.js 片段")
class TestEntryViews(unittest.TestCase):
    def run_js(self, expr: str, setup: str = ""):
        script = f"{SRC}\n{setup}\nprocess.stdout.write(JSON.stringify({expr}));"
        out = subprocess.run(["node", "-"], input=script, capture_output=True, text=True,
                             encoding="utf-8", timeout=30)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)

    # ── 自動連結 ──
    def test_bare_url_stops_before_cjk(self):
        cases = {"https://a.com/x）、另見": "https://a.com/x", "https://a.com/x。": "https://a.com/x",
                 "https://a.com/x；https://b.com": "https://a.com/x", "https://a.com/x查證": "https://a.com/x",
                 "https://en.wikipedia.org/wiki/A_(b)）": "https://en.wikipedia.org/wiki/A_(b)",
                 "https://a.com/?q=1&r=2，後文": "https://a.com/?q=1&r=2"}
        got = self.run_js(f"{json.dumps(list(cases))}.map(s => bareUrlToken(s).href)")
        self.assertEqual(got, list(cases.values()))

    def test_bare_url_without_cjk_falls_back_to_marked(self):
        self.assertEqual(self.run_js("['https://a.com/x 後文', 'https://a.com/x', '文字'].map(bareUrlToken)"), [False] * 3)
        self.assertIn("marked.use({ tokenizer: { url: bareUrlToken } })", JS)

    # ── 六問卡 ──
    def _judgements(self):
        out = []
        for f in sorted(TOPICS.glob("market-signals*.md")):
            if "archive" in f.stem:
                continue
            for m in re.finditer(r"^### 💰 .*$", raw := _md(f), re.M):
                body = re.split(r"^(?:#{1,6}\s|---\s*$)", raw[m.end():], maxsplit=1, flags=re.M)[0]
                paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
                cut = next((i for i, p in enumerate(paras) if p.startswith("**一課")), len(paras))
                out.append((m.group(0), [_html(p) for p in paras[:cut] if not p.startswith(">")]))
        return out

    def test_judge_card_keeps_every_character(self):
        items = self._judgements()
        if not items:
            self.skipTest("目前沒有判讀")
        cards = self.run_js(f"{json.dumps([p for _, p in items])}.map(judgeCard)")
        labels = ("一眼", "為什麼這樣判", "下一個催化劑", "你的選項", "誰有感", "硬度", "線")
        for (title, paras), card in zip(items, cards):
            with self.subTest(title=title):
                if card is None:   # 認不出就原樣渲染，不會丟字
                    continue
                values = re.sub(r"<dt>.*?</dt>|<svg.*?</svg>", "", card["html"], flags=re.S)
                source = "".join(paras)
                for k in labels:
                    source = re.sub(r"(<strong>|｜)" + k + r"[：:]?(</strong>)?[：:]?", r"", source)
                drop = str.maketrans("", "", "｜，,：:（）()📈📉⚖〰\ufe0f")
                self.assertEqual(_chars(values).translate(drop), _chars(source).translate(drop))
        self.assertTrue(any(cards), "沒有一則判讀認得出來——一眼那行的格式改了")

    def test_judge_card_puts_direction_after_reasoning(self):
        card = self.run_js("judgeCard(['<strong>一眼</strong>：📈 正面（數字型，營收）｜誰有感：ANT｜硬度：官方｜線：IPO 進程 ▸ 第 3 則',"
                           "'<strong>為什麼這樣判</strong>：是新的。因為甲。', '<strong>下一個催化劑</strong>：財報'])")
        self.assertEqual(card["line"], "IPO 進程")
        self.assertLess(card["html"].index("等什麼來解答"), card["html"].index("正面"))
        self.assertIn("<dt>是新資訊嗎</dt><dd>是新的。</dd>", card["html"])
        self.assertNotIn("📈", card["html"])

    def test_judge_card_unknown_shape_returns_null(self):
        self.assertIsNone(self.run_js("judgeCard(['<strong>一眼</strong>：正面｜誰有感：ANT'])"))
        self.assertIsNone(self.run_js("judgeCard(['沒有標籤的段落'])"))

    # ── 對帳列 ──
    def test_ledger_pending_and_settled(self):
        pend = ["2026-12-20", "定價", "ANT 📉（第 4 則）", "是否回應（2027-01-03）", "⏳", "⏳"]
        html = self.run_js(f"ledgerRowHtml({json.dumps(pend)}, '2026-12-25')")
        self.assertIn("未結算", html)
        self.assertIn("01-03 對答案", html)
        self.assertIn("判負面", html)
        self.assertNotRegex(html, "[⏳📉]")
        due = ["2026-12-10", "算力", "間接 📉", "核可（12-24）", "⏳", "⏳"]
        self.assertIn("12-24 已到期", self.run_js(f"ledgerRowHtml({json.dumps(due)}, '2026-12-25')"))
        nxt = ["2026-12-28", "算力", "間接 📉", "核可（01-11）", "⏳", "⏳"]
        self.assertIn("01-11 對答案", self.run_js(f"ledgerRowHtml({json.dumps(nxt)}, '2026-12-29')"))
        done = ["2026-12-02", "IPO", "本體 ⚖️", "股價（12-16）", "上漲", "❌（判 ⚖️，實際上漲）"]
        html = self.run_js(f"ledgerRowHtml({json.dumps(done)}, '2026-12-25')")
        self.assertIn("說錯", html)
        self.assertNotIn("未結算", html)

    def test_market_views_use_no_verdict_colour(self):
        for cls in (r"\.mdir", r"\.sixq", r"\.ledger", r"\.mcard__dir"):
            for block in re.findall(cls + r"[^{}]*\{[^}]*\}", CSS):
                self.assertNotRegex(block, r"--(success|warn|danger|info)\b|#[0-9a-fA-F]{3,6}\b")
        self.assertNotRegex(CSS, r"\.mcard__dir--up \{[^}]*background")
        self.assertNotIn("mcards__filter", JS)

    # ── 事件標題 ──
    def test_entry_head_is_lossless_on_real_pages(self):
        heads = [h for p in SAFETY for h in re.findall(r"^#### (.+)$", _md(TOPICS / f"{p}.md"), re.M)
                 if not re.match(r"\d{4}-", h)]
        parts = self.run_js(f"{json.dumps(heads)}.map(splitEntryHead)")
        for h, p in zip(heads, parts):
            if p:
                self.assertEqual(p["src"] + p["title"] + p["date"], h.strip())
        split = sum(1 for p in parts if p)
        self.assertGreater(split / len(heads), 0.9, f"只拆得出 {split}／{len(heads)} 則標題")

    def test_entry_head_keeps_products_and_people_in_title(self):
        got = self.run_js("['LM Studio Bionic：出事（2026-12-01）', 'Dark Reading／Wiz：出事（2026-12-01 新增）', '沒有日期：出事']"
                          ".map(s => { const p = splitEntryHead(s); return p && p.src; })")
        self.assertEqual(got, ["", "Dark Reading／Wiz：", None])

    def test_entry_fields_order(self):
        got = self.run_js("(n => entryFieldOrder(n).map(i => n[i]))(['主線', '核心模式', '後續', '來源', '成熟度'])")
        self.assertEqual(got, ["核心模式", "成熟度", "主線", "後續", "來源"])

    # ── 人物 ──
    def test_recent_people_use_sentence_date(self):
        ps = [{"id": "a", "personLatest": {"date": "2026-12-20", "text": "x"}},
              {"id": "b", "personLatest": {"date": "2026-11-01", "text": "x"}, "lastNewsUpdate": "2026-12-24"},
              {"id": "c"}, {"id": "d", "personLatest": {"date": "2026-12-24", "text": "x"}}]
        self.assertEqual(self.run_js(f"pplRecent({json.dumps(ps)}, '2026-12-25').map(p => p.id)"), ["d", "a"])

    def test_issues_count_related_section_as_zero_weight(self):
        g = {"nodes": [{"id": "p"}, {"id": "q"}, {"id": "t", "pageType": "topic"}],
             "edges": [{"s": "p", "d": "t", "body": 2, "rel": 1}, {"s": "q", "d": "t", "body": 0, "rel": 1}]}
        got = self.run_js(f"pplBuildIssues({json.dumps(g)}).map(c => [...c.links])",
                          "const window = {}, ppl = {people: [{id:'p'},{id:'q'}]};")
        self.assertEqual(got, [[["p", 2], ["q", 0]]])

    # ── 版本頁、已知問題頁 ──
    def test_newer_than_latest(self):
        self.assertEqual(self.run_js("newerThanLatest(['2.1.358','2.1.353','2.1.9'], {latest:'2.1.353'})"), ["2.1.358"])

    def test_issue_state(self):
        self.assertEqual(self.run_js("['🔴 未修復｜甲','✅ 已修復（2.1.3）','⛔ 官方拒修'].map(issueState)"),
                         ["未修復", "已修復", "其他"])


class TestWiring(unittest.TestCase):
    def test_disclaimer_on_daily_and_market_pages(self):
        self.assertIn("isMarketPage(it.page)", _fn("readerDigestHtml"))
        self.assertIn("MARKET_DISCLAIMER", _fn("focusSectionHtml"))
        self.assertIn("if (isMarketPage(id)) placeMarketDisclaimer(", JS)

    def test_ledger_header_matches_wiki(self):
        head = "| " + " | ".join(re.findall(r"'([^']+)'", _const("LEDGER_HEAD"))) + " |"
        for n in ("ipo", "legal", "compute", "customers"):
            self.assertIn(head, _md(TOPICS / f"market-signals-{n}.md"))

    def test_tools_panel_sits_next_to_table(self):
        fn = _fn("injectToolsInsights")
        self.assertIn("table.before(panel)", fn)
        self.assertIn("filter(f => f.n !== 0)", fn)


if __name__ == "__main__":
    unittest.main()
