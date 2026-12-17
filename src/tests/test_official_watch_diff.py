"""Tests for official_docs_watch 的段落級 diff。

**行為測試一律走 `_hash_item` 或 `fetch()`，不直接呼叫摘要函式。** 這是 2026-08-29
六輪 review 換來的紀律：前幾輪的缺陷每一個都在單元層綠燈、卻漏在層與層之間——
「濾完沒差異卻照樣發條目」漏在 `_boilerplate` 與摘要之間；「價格改動端到端 0 則」
漏在摘要與長度閘之間（當時的測試直接呼叫摘要函式，繞過了那道閘）。測到決策層
才守得住。

釘住的事：

1. **價格數字改動必須報得出來**——它是長度守恆的（$2 → $3 差 0 字元），而本
   清單存在的目的就是追蹤這類數字事實。
2. **輪替雜訊仍要擋**——長度閘沒被廢掉，只是不再排在段落 diff 前面。
3. **跨頁共用區的變動不得歸因到個別頁**——6 個 support 頁共享一份會變的文章
   索引，官方發一篇新文章不該讓 6 頁各發一則。
4. **價格必須和它的主詞留在同一段**——切到 td 或 div 會讓 `$2 / MTok` 變成低於
   門檻的碎片被丟掉。
5. **hash／length 的算法不得改動**——改了會讓部署當天所有頁同時報假警報。
6. **不得丟棄昨天的基線**，也不得謊稱「尚無可比對的前一版段落」。
"""
import hashlib
import json
import logging
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from news_aggregator.sources import official_docs_watch as mod

URL = "https://p.test/x"


def _page(*paragraphs):
    return "<html><body>" + "".join(f"<p>{p}</p>" for p in paragraphs) + "</body></html>"


BEFORE = _page(
    "Claude Sonnet 5 costs two dollars per million input tokens.",
    "Introductory pricing runs through August 31, 2026.",
)
AFTER = _page(
    "Claude Sonnet 5 costs two dollars per million input tokens.",
    "The scheduled increase to three dollars will not occur.",
)


def _price_table(price):
    return ("<html><body><table>"
            f"<tr><td>Claude Sonnet 5</td><td>{price} / MTok</td><td>$10 / MTok</td></tr>"
            "<tr><td>Claude Opus 5</td><td>$5 / MTok</td><td>$25 / MTok</td></tr>"
            "</table></body></html>")


class _Watch:
    """把 config／state 導到暫存目錄並打樁 `_fetch_body`。全程不連網。

    連網實跑這個模組會**消費掉真實事件**：state 是「已消費」的帳本不是快取，
    新 hash 一旦寫進去，那則官方變動就再也不會進日報（2026-08-29 第 4 輪
    reviewer 發現我用連網驗證吃掉了一則 desktop.md 的真實變動）。
    """

    def __init__(self, urls):
        self._tmp = TemporaryDirectory()
        d = Path(self._tmp.name)
        self.cfg = d / "c.json"
        self.cfg.write_text(json.dumps({"pages": [
            {"name": f"p{i}", "url": u, "status": "active"} for i, u in enumerate(urls)
        ]}), encoding="utf-8")
        self.state = d / "s.json"

    def run(self, body_of):
        with patch.object(mod, "CONFIG_PATH", self.cfg), \
             patch.object(mod, "STATE_PATH", self.state), \
             patch.object(mod, "_fetch_body", body_of):
            return mod.OfficialDocsWatch().fetch()

    def __enter__(self):
        logging.disable(logging.CRITICAL)
        return self

    def __exit__(self, *exc):
        logging.disable(logging.NOTSET)
        self._tmp.cleanup()


class TestNumericChangesSurvive(unittest.TestCase):
    def test_a_length_neutral_price_change_is_reported_with_the_model_name(self):
        """$2 → $3 差 0 字元。長度閘若排在段落 diff 前面，這則永遠報不出來，
        而且新值會被吸收進基線——本模組唯一存在理由的那類變動就此消失。"""
        with _Watch([URL]) as w:
            w.run(lambda u: _price_table("$2"))
            items = w.run(lambda u: _price_table("$3"))
        self.assertEqual(len(items), 1)
        self.assertIn("Claude Sonnet 5 $3 / MTok", items[0].summary)
        self.assertIn("Claude Sonnet 5 $2 / MTok", items[0].summary)

    def test_a_removal_is_reported_not_just_an_addition(self):
        """「9/1 漲價取消」在頁面上就是少了一句話，是最容易靜默的方向。"""
        with _Watch([URL]) as w:
            w.run(lambda u: BEFORE)
            items = w.run(lambda u: AFTER)
        self.assertEqual(len(items), 1)
        self.assertIn("移除", items[0].summary)
        self.assertIn("August 31", items[0].summary)


class TestNoiseIsStillSuppressed(unittest.TestCase):
    @staticmethod
    def _churn(extra):
        return _page("a" * 500 + extra)

    def test_a_small_non_numeric_edit_is_still_ignored(self):
        """長度閘沒被廢掉，只是不再排在段落 diff 前面。實測 state 的 git 歷史：
        22 個 commit 中有 28 次字數差 <40 的變動被它擋掉。"""
        with _Watch([URL]) as w:
            w.run(lambda u: self._churn(""))
            self.assertEqual(w.run(lambda u: self._churn("bbbbb")), [])

    def test_a_large_non_numeric_edit_still_gets_through(self):
        with _Watch([URL]) as w:
            w.run(lambda u: self._churn(""))
            self.assertEqual(len(w.run(lambda u: self._churn("b" * 60))), 1)

    def test_a_rolling_relative_timestamp_is_not_a_change(self):
        """support.claude.com 的 Intercom 小工具每週自己滾一次「Updated over N
        weeks ago」。它是長度守恆的**數字**變動——與價格同型，任何以數字為鍵的
        規則都分不開兩者。所以從源頭剝掉：hash 不為它而變，問題不存在。

        沒有這條測試，第 6 輪的數字繞道會讓 3–4 個真實監看頁每週各發一則，而且
        時間戳與文章首段同段，摘要讀起來像整段說明被改寫（第 7 輪 reviewer 用
        真 state 的段落實測過）。"""
        def page(stamp):
            return _page(
                f"Updated over {stamp} ago Copy for LLM This article explains credits.",
                "Claude Sonnet 5 costs two dollars per million input tokens.")
        with _Watch([URL]) as w:
            w.run(lambda u: page("2 weeks"))
            self.assertEqual(w.run(lambda u: page("3 weeks")), [])
            self.assertEqual(w.run(lambda u: page("4 weeks")), [])

    def test_a_price_change_still_surfaces_through_a_rolling_timestamp(self):
        """對照組：剝掉時間戳不得連帶把同頁的真變動一起吃掉。"""
        def page(stamp, price):
            return _page(
                f"Updated over {stamp} ago Copy for LLM This article explains credits.",
                f"Claude Sonnet 5 costs {price} / MTok input.")
        with _Watch([URL]) as w:
            w.run(lambda u: page("2 weeks", "$2"))
            items = w.run(lambda u: page("3 weeks", "$3"))
        self.assertEqual(len(items), 1)
        self.assertIn("$3 / MTok", items[0].summary)

    def test_an_unchanged_page_emits_nothing(self):
        with _Watch([URL]) as w:
            w.run(lambda u: BEFORE)
            self.assertEqual(w.run(lambda u: BEFORE), [])


class TestSharedChrome(unittest.TestCase):
    """6 個 support 頁共享一份會變動的 Help Center 文章索引（實測 350 段）。"""

    IDX = [f"Help Center article number {n} title text" for n in range(30)]
    URLS = [f"https://support.test/p{i}" for i in range(6)]

    @staticmethod
    def _own(u):
        return f"Own content of page {u[-2:]} here and then some."

    def _body(self, own_of, idx):
        return lambda u: _page(*(idx + [own_of(u)]))

    def test_a_shared_index_change_emits_nothing_at_all(self):
        """官方發一篇新文章，6 頁都「變了」但沒有一頁自己改。修法前這裡是 6 則
        空條目，而下游 enricher 會把空條目改寫成看起來像新聞的摘要。"""
        with _Watch(self.URLS) as w:
            w.run(self._body(self._own, self.IDX))
            grown = self.IDX + ["Help Center article number 30 title text"]
            self.assertEqual(w.run(self._body(self._own, grown)), [])

    def test_a_real_change_on_one_page_still_names_the_segment(self):
        new = "Sonnet 5 pricing rises to three dollars per million input tokens in September."
        with _Watch(self.URLS) as w:
            w.run(self._body(self._own, self.IDX))
            items = w.run(self._body(
                lambda u: new if u.endswith("p2") else self._own(u), self.IDX))
        self.assertEqual(len(items), 1)
        self.assertIn("p2", items[0].title)
        self.assertIn("Sonnet 5 pricing rises", items[0].summary)


class TestSegmentation(unittest.TestCase):
    def test_prices_stay_with_their_subject(self):
        """切到 td 會讓 `$2 / MTok` 變成 9 字元碎片、低於門檻被整個丟掉；行銷頁
        把每個價格各包一個 div，切 div 同樣碎掉。"""
        segs = mod._visible_segments(_price_table("$2"))
        self.assertIn("Claude Sonnet 5 $2 / MTok $10 / MTok", segs)
        self.assertTrue(all("$" in s for s in segs))
        marketing = "<div><div>Claude Sonnet 5</div><div>$2 / MTok</div></div>"
        self.assertEqual(mod._visible_segments(marketing), {"Claude Sonnet 5 $2 / MTok"})

    def test_markdown_newlines_are_preserved(self):
        md = "# Title\n\nSonnet 5 costs two dollars per million tokens.\n\nOpus 5 costs five.\n"
        self.assertIn("Sonnet 5 costs two dollars per million tokens.",
                      mod._visible_segments(md))


class TestStateDiscipline(unittest.TestCase):
    # 固定 fixture 與它的 golden digest。任何改動 _visible_text 行為的修改都會
    # 讓下面那條測試紅——那正是重點：hash 算法一改，部署當天每一頁都會報「變了」，
    # 一次假警報就足以把整個來源訓練成可忽略。要改就更新這個常數，並在 commit 裡
    # 說明為何值得讓所有頁重報一次。
    #
    # fixture 刻意同時含：style 區塊（該剝）、相對時間戳 chrome（該剝）、價格表
    # （該留）、以及正文裡帶「N 天前」的計費事實（該留——第 8 輪發現 volatile
    # regex 的 updated 前綴若可選，這句話的退款期限會被吃掉）。
    ALGO_FIXTURE = (
        "<html><head><style>.x{color:red}</style></head><body>"
        "<h2>Pricing</h2>"
        # inline markup 的時間戳：第 8 輪的相對斷言看不見它一起漂移
        "<p>Updated <time>over <b>2</b> weeks ago</time> Copy for LLM This article "
        "explains credits.</p>"
        # 跨原始換行的時間戳：第 9 輪發現逐行剝的話段落側剝不掉
        "<p>Updated over 3\n  weeks ago Second paragraph of the article body here.</p>"
        "<table><tr><td>Claude Sonnet 5</td><td>$2 / MTok</td></tr></table>"
        # 正文裡帶相對日期的計費事實：該留（第 8 輪 A1）
        "<p>If you purchased less than 14 days ago, you may request a refund.</p>"
        "</body></html>")
    # 這個值刻意寫死：它是「有人改了 _visible_text 卻沒發現」的警報。
    # 蓄意改算法時，跑一次 `python -c "import hashlib,sys;sys.path.insert(0,'src');
    # from news_aggregator.sources import official_docs_watch as m"` 取新值填回，
    # 並在 commit 訊息寫清楚為什麼——不要無聲更新，那等於把警報關掉。
    ALGO_DIGEST = "760c7266436dfcfed4b5915654b8ef720fa44e0a69f40dcb6bf2a8bed9b590e7"
    def test_visible_text_algorithm_is_pinned(self):
        """守住 hash 算法本身。

        原本這裡是「把 _visible_text(X) 餵進 _hash_item 再對同一個 X 算 sha256」，
        那只證明 _hash_item 沒竄改參數。第 8 輪 reviewer 指出：第 7 輪正是修改
        _visible_text 的 commit，而該測試全程綠燈——宣稱的護欄從未生效過。
        """
        digest = hashlib.sha256(
            mod._visible_text(self.ALGO_FIXTURE).encode("utf-8")).hexdigest()
        self.assertEqual(digest, self.ALGO_DIGEST)

    def test_no_variant_of_a_timestamp_survives_in_either_function(self):
        """**絕對**斷言：兩邊都不得殘留時間戳。

        第 8 輪這裡寫的是 `_visible_segments(html) == {_visible_text(html)}`——相對
        於受測物自己的斷言，兩個函式一起漂移就穿透（第 9 輪 reviewer 實跑：對稱
        回退後 18/18 全綠，而 inline markup 的時間戳重新進了 hash）。與第 8 輪剛
        淘汰掉的那條是同一個形狀。golden digest 有效正因為它是絕對值。
        """
        for html in (
            "<p>Updated <time>over <b>2</b> weeks ago</time> Copy for LLM Credits.</p>",
            "<p>Updated over 2 weeks ago Copy for LLM Credits.</p>",
            "<p>Updated <span>over 2 weeks ago</span> Copy for LLM Credits.</p>",
            "<p>Updated over 2\n  weeks ago Copy for LLM Credits.</p>",
            "<p>Updated\nover 2 weeks ago Copy for LLM Credits.</p>",
        ):
            with self.subTest(html=html[:34]):
                self.assertNotIn("weeks ago", mod._visible_text(html))
                self.assertFalse([x for x in mod._visible_segments(html)
                                  if "weeks ago" in x])
                # 一致性仍要查，但它是附帶條件不是主張
                self.assertEqual(mod._visible_segments(html), {mod._visible_text(html)})
    def test_a_real_fact_containing_a_relative_date_is_not_stripped(self):
        """「purchased less than 14 days ago」是退款期限，不是 chrome。volatile
        regex 的 updated 前綴若可選就會吃掉它，而且因為 _visible_text 也剝，
        hash 不變 → 這條計費事實從此不可能被偵測到。"""
        fact = "If you purchased your subscription less than 14 days ago, request a refund."
        self.assertIn(fact, mod._visible_text(f"<p>{fact}</p>"))
    def test_stored_segments_are_unfiltered(self):
        """儲存未過濾全量是整個設計的關鍵：存進去的東西一旦帶著「當時的樣板
        基準」，基準一變昨天今天就不可比——那是前三輪三個缺陷的共同根源。"""
        state: dict = {}
        segs = sorted(mod._visible_segments(BEFORE))
        mod._hash_item("x", URL, mod._visible_text(BEFORE), None, state,
                       segments=segs, boilerplate=set(segs))
        self.assertEqual(state[URL]["segments"], segs)

    def test_yesterdays_baseline_survives_a_page_we_cannot_segment(self):
        """今日切不出段落（骨架頁、版型改版）不代表昨天的基線該丟。丟了之後
        訊息會說「本頁尚無可比對的前一版段落」——而那句話必定是假的。"""
        prev = {"hash": "old", "length": 900, "segments": ["Yesterday's real sentence."]}
        state: dict = {}
        item = mod._hash_item("x", URL, "ok", prev, state, segments=[], boilerplate=set())
        self.assertEqual(state[URL]["segments"], ["Yesterday's real sentence."])
        self.assertIn("未能從頁面解析出可比對的段落", item.summary)

    def test_yesterdays_baseline_survives_a_page_beyond_the_hard_ceiling(self):
        prev = {"hash": "old", "length": 10, "segments": ["Yesterday's real sentence."]}
        state: dict = {}
        huge = [f"segment number {n} with enough characters" for n in range(mod.MAX_HASHED_SEGMENTS + 5)]
        mod._hash_item("x", URL, "x" * 900, prev, state, segments=huge, boilerplate=set())
        self.assertEqual(state[URL]["segments"], ["Yesterday's real sentence."])


def _big(n, extra=()):
    return sorted([f"Desktop section paragraph number {i} with enough characters." for i in range(n)]
                  + list(extra))


class TestOversizedPagesStillDiff(unittest.TestCase):
    """desktop.md 超過 1200 段後連四天只吐「段落數超過上限」，新功能一條也沒偵測
    （2026-11-02～05）。MAX_SEGMENTS 防的是 state 體積，不該綁死比對能力。"""

    def test_a_page_past_the_full_text_cap_still_names_what_was_added(self):
        n = mod.MAX_SEGMENTS + 100
        before = _big(n)
        prev = {"hash": "old", "length": 1000, "segments": before[:mod.MAX_SEGMENTS]}
        gone = prev["segments"][3]
        after = sorted((set(before) - {gone}) | {"Desktop now supports scheduled sessions."})
        state: dict = {}
        item = mod._hash_item("d", URL, "x" * 3000, prev, state, segments=after, boilerplate=set())
        self.assertIn("Desktop now supports scheduled sessions.", item.summary)
        self.assertIn(gone, item.summary)
        self.assertNotIn("超過", item.summary)

    def test_oversized_state_stores_hashes_not_full_text_and_diffs_next_day(self):
        n = mod.MAX_SEGMENTS + 100
        day1 = _big(n)
        state: dict = {}
        mod._hash_item("d", URL, "a" * 3000, None, state, segments=day1, boilerplate=set())
        self.assertNotIn("segments", state[URL])
        self.assertEqual(len(state[URL]["seg_hashes"]), n)
        prev = state[URL]
        day2 = _big(n, extra=["Brand new desktop feature paragraph here."])
        gone = day2.pop(-1)
        item = mod._hash_item("d", URL, "b" * 3200, prev, state, segments=day2, boilerplate=set())
        self.assertIn("Brand new desktop feature paragraph here.", item.summary)
        self.assertIn("另移除 1 段", item.summary)
        self.assertNotIn(gone, item.summary)

    def test_an_unchanged_oversized_page_emits_nothing(self):
        n = mod.MAX_SEGMENTS + 100
        segs = _big(n)
        state: dict = {}
        mod._hash_item("d", URL, "a" * 3000, None, state, segments=segs, boilerplate=set())
        item = mod._hash_item("d", URL, "a" * 3000 + " ", state[URL], state,
                              segments=segs, boilerplate=set())
        self.assertIsNone(item)

    def test_a_page_shrinking_back_under_the_cap_diffs_against_hashes(self):
        n = mod.MAX_SEGMENTS + 100
        state: dict = {}
        mod._hash_item("d", URL, "a" * 3000, None, state, segments=_big(n), boilerplate=set())
        small = _big(50, extra=["Only this paragraph is genuinely new today."])
        item = mod._hash_item("d", URL, "b" * 900, state[URL], state, segments=small, boilerplate=set())
        self.assertIn("Only this paragraph is genuinely new today.", item.summary)
        self.assertIn("segments", state[URL])
        self.assertNotIn("seg_hashes", state[URL])


    def test_the_message_matches_what_state_actually_holds(self):
        """訊息說「尚無可比對的前一版段落」時，state 裡就真的不能有。第 7 輪
        發現這句話在「段落集合相同」那條路徑上是假的——而當時的測試釘的是訊息
        文字，不是訊息與 state 相不相符，所以釘不住。"""
        # (a) 真的沒有前版段落（本功能部署前的舊 state）
        prev = {"hash": "old", "length": 10}
        state: dict = {}
        item = mod._hash_item("x", URL, "x" * 900, prev, state,
                              segments=["A real sentence here."], boilerplate=set())
        self.assertIn("尚無可比對的前一版段落", item.summary)

        # (b) 段落集合與前版相同、hash 卻變了（變動落在段落層看不見處）
        segs = ["Claude Sonnet 5 costs two dollars per million input tokens."]
        prev = {"hash": "old", "length": 10, "segments": segs}
        state = {}
        item = mod._hash_item("x", URL, "x" * 900, prev, state,
                              segments=segs, boilerplate=set())
        self.assertNotIn("尚無可比對的前一版段落", item.summary)
        self.assertEqual(state[URL]["segments"], segs)


class TestDatedEntriesAreNeverTruncated(unittest.TestCase):
    """2026-12-16：release notes 當天新增 28 段，字母序前 5 全是分類標籤，
    「Dec 15, 2026 /buddy is back」落在「另有 23 段未列」——日報因此沒報 /buddy 回歸，
    還在同一天報請願「官方未回應」。以日期開頭的條目標題必須排最前、不受 5 條名額限制。"""

    CHIPS = [f"Beta Admin controls Usage and billing +{i} extra" for i in range(1, 9)]
    ENTRIES = ["Dec 15, 2026 /buddy is back",
               "Dec 15, 2026 Claude profiles now available on Max plans",
               "Dec 15, 2026 MCP events are now in beta in Claude Code",
               "Dec 15, 2026 SSH sessions in Claude Desktop are now generally available",
               "Dec 15, 2026 Salesforce in Claude is now generally available",
               "Dec 14, 2026 Dec 14, 2026 Claude Design is now built into Claude",
               "2026-12-14 Model router now available in beta"]

    def _run(self, before, after):
        prev = {"hash": "old", "length": 10, "segments": before}
        return mod._hash_item("Release notes", URL, "x" * 900, prev, {},
                              segments=after, boilerplate=set())

    def test_every_dated_entry_is_named_even_behind_many_other_segments(self):
        base = ["An older paragraph that stays on the page."]
        item = self._run(base, base + self.CHIPS + self.ENTRIES)
        for title in ("/buddy is back", "Claude profiles now available", "MCP events are now in beta",
                      "Salesforce in Claude", "Model router now available"):
            self.assertIn(title, item.summary)
        # 條目標題排在分類標籤之前（下游封包只取摘要前 400 字）
        self.assertLess(item.summary.index("/buddy is back"), item.summary.index("Beta Admin controls"))
        # 頁面重複印出的日期只留一次
        self.assertIn("Dec 14, 2026 Claude Design is now built", item.summary)
        self.assertNotIn("Dec 14, 2026 Dec 14, 2026", item.summary)

    def test_the_hidden_count_is_honest(self):
        base = ["An older paragraph that stays on the page."]
        item = self._run(base, base + self.CHIPS + self.ENTRIES)
        # 15 段新增：7 條目全列＋其他段落 5 條 → 還有 3 段沒列
        self.assertIn("新增 15 段", item.summary)
        self.assertIn("另有 3 段未列", item.summary)

    def test_removed_entries_do_not_get_the_larger_quota(self):
        """舊條目滾出頁面不是新聞：移除方向維持 5 條名額。"""
        base = ["An older paragraph that stays on the page."]
        item = self._run(base + self.ENTRIES, base)
        removed_part = item.summary.split("移除", 1)[1]
        self.assertIn("另有 2 段未列", removed_part)

    def test_pages_without_dated_entries_keep_the_old_shape(self):
        base = ["An older paragraph that stays on the page."]
        item = self._run(base, base + self.CHIPS)
        self.assertIn("新增 8 段", item.summary)
        self.assertIn("另有 3 段未列", item.summary)



class TestFewSegmentsKeepTheirFullRow(unittest.TestCase):
    """只變動幾段時不能把一整列表格切在關鍵句之前（2026-12-17 指令總表 `/buddy` 列）。"""

    ROW = ("| `/buddy` | From December 15 through January 3 UTC, hatch or pick a [virtual pet]"
           "(https://code.claude.com/docs/en/buddy) that sits beside the message box. Requires a Pro, Max, "
           "or Ultra plan. In the terminal, use Claude Code v2.1.347 or later and [fullscreen mode]"
           "(https://code.claude.com/docs/en/fullscreen.md) |")

    def test_single_added_row_keeps_version_requirement(self):
        s = mod._diff_summary("頭。", [self.ROW], [])
        self.assertIn("v2.1.347 or later", s)

    def test_cut_segment_is_marked(self):
        s = mod._diff_summary("頭。", ["x" * 900], [])
        self.assertIn("x" * mod.SEGMENT_PREVIEW_CHARS_FEW + "…", s)

    def test_many_segments_stay_short(self):
        rows = [f"Dec {i:02d}, 2026 " + "y" * 300 for i in range(1, 13)]
        s = mod._diff_summary("頭。", rows, [])
        self.assertLess(len(s), 12 * (mod.SEGMENT_PREVIEW_CHARS + 20) + 100)


if __name__ == "__main__":
    unittest.main()
