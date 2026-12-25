"""scripts/market_archive.py 與 scripts/check_market_pages.py：投資訊號子頁只留近況、每週則數與格式上限。"""
import unittest

from tests._helpers import load_script_module

ma = load_script_module("market_archive")
cmp_ = load_script_module("check_market_pages")

HEAD = "| 判讀日 | 線 | 當時判斷 | 催化劑（結算日） | 兩週後 | 對錯 |\n|---|---|---|---|---|---|\n"


def sub(updated="2026-12-22", judgments="", rows="", miles="", pre=""):
    return (f"# 子頁\n\n**最後更新：** {updated}\n\n---\n\n## 現在怎麼判\n\n- 結論\n\n---\n\n"
            f"## 近期判讀\n\n{pre}{judgments}---\n\n## 回顧結算\n\n怎麼讀、見母頁。\n\n{HEAD}{rows}\n---\n\n"
            f"## 追蹤中的里程碑\n\n{miles}\n---\n\n## 相關\n\n- x\n")


def j(title, d, hard="官方一手", first="結論一句"):
    return (f"### 💰 {title}（{d}）\n\n**一眼**：{first}｜📈 正面（數字型）｜誰有感：ANT｜硬度：{hard}｜線：甲線 ▸ 第 2 則\n\n"
            f"**為什麼這樣判**：新資訊是甲。\n\n")


MOTHER = ("# 母頁\n\n## 摘要\n\n最近一個查到的收盤價只記在 [[topics/anthropic-ipo#掛牌後股價大事]]。\n\n## 回顧結算\n\n"
          "| 子頁 | 已結算 | ✅ 對 | ❌ 錯 | ～ 仍懸 | — 不可驗證 | ⏳ 待結算 |\n|---|---|---|---|---|---|---|\n"
          "| [[topics/market-signals-ipo]] | 9 | 9 | 9 | 9 | 9 | 9 |\n| **合計** | **9** | **9** | **9** | **9** | **9** | **9** |\n\n說明。\n")


def pages(**over):
    p = {ma.MOTHER: MOTHER, **{ma.slug(s): sub() for s in ma.SUBPAGES}}
    p.update({ma.slug(k): v for k, v in over.items()})
    return p


class TestArchive(unittest.TestCase):
    def test_old_judgment_moves_recent_stays_and_links_follow(self):
        ipo = sub(judgments=j("新的", "2026-12-10") + j("舊的", "2026-12-07"))
        legal = sub(judgments=j("引用", "2026-12-20").replace("新資訊是甲", "見 [[topics/market-signals-ipo#💰 舊的（2026-12-07）]]"))
        new, report = ma.run(pages(ipo=ipo, legal=legal), "2026-12-22")
        self.assertIn("### 💰 新的（2026-12-10）", new["market-signals-ipo"])
        self.assertNotIn("### 💰 舊的", new["market-signals-ipo"])
        arch = new[ma.ARCHIVE]
        self.assertIn("### 💰 舊的（2026-12-07）", ma.split_section(arch, "## 判讀：IPO 與財務揭露")[1])
        self.assertIn("[[topics/market-signals-archive#💰 舊的（2026-12-07）]]", new["market-signals-legal"])
        self.assertTrue(any("1 則判讀" in r for r in report))

    def test_cutoff_follows_page_last_updated_not_today(self):
        ipo = sub(updated="2026-12-20", judgments=j("邊界", "2026-12-06"))
        new, _ = ma.run(pages(ipo=ipo), "2027-06-01")
        self.assertIn("### 💰 邊界", new["market-signals-ipo"], "判讀日＝最後更新−14 天，還在窗內")

    def test_external_link_leaves_a_shell(self):
        ipo = sub(judgments=j("舊的", "2026-11-01"))
        new, _ = ma.run(pages(ipo=ipo), "2026-12-22", external_ref=lambda old: True)
        self.assertIn("#### 💰 舊的（2026-11-01）", new["market-signals-ipo"])
        self.assertIsNone(ma.JUDGE_RE.search(new["market-signals-ipo"]), "殼是 h4，不算判讀")

    def test_settled_rows_move_and_totals_are_recomputed(self):
        rows = ("| 2026-12-15 | 甲 | 📈 | 事（12-29） | ⏳ | ⏳ |\n"
                "| 2026-12-01 | 甲 | 📈 | 事（12-15） | 出現 | ✅ |\n"
                "| 2026-11-20 | 甲 | 📉 | 事（12-04） | 未出現 | ～ 仍懸 |\n"
                "| 2026-11-19 | 甲 | 📉 | 事（12-03） | ↑ | ❌（判錯） |\n")
        new, _ = ma.run(pages(ipo=sub(rows=rows)), "2026-12-22")
        sec = ma.split_section(new["market-signals-ipo"], "## 回顧結算")[1]
        self.assertEqual(sum(1 for ln in sec.splitlines() if ln.startswith("| 2026")), 1)
        self.assertIn("已結算 3 列：✅ 1、❌ 1、～ 仍懸 1、— 不可驗證 0", sec)
        self.assertIn("| [[topics/market-signals-ipo]] | 3 | 1 | 1 | 1 | 0 | 1 |", new[ma.MOTHER])
        self.assertIn("| **合計** | **3** | **1** | **1** | **1** | **0** | **1** |", new[ma.MOTHER])
        again, report = ma.run(new, "2026-12-22")
        self.assertEqual((again, report), (new, []), "搬完再跑一次不該再有動作")

    def test_closed_milestones_move_with_their_notes(self):
        miles = ("- ❓ **待查證**（標 2026-12-15｜查 甲）｜**題**：文\n- 補充：跟著上一條\n"
                 "- 已查證（2026-12-20，來源）｜**題二**：文\n  - 子條\n- 🔎 **查無官方**（標 2026-12-01｜查 乙）｜**題三**\n")
        new, _ = ma.run(pages(ipo=sub(miles=miles)), "2026-12-22")
        kept = ma.split_section(new["market-signals-ipo"], "## 追蹤中的里程碑")[1]
        self.assertNotIn("已查證", kept)
        self.assertIn("補充：跟著上一條", kept)
        self.assertIn("🔎", kept)
        self.assertIn("已查證（2026-12-20，來源）｜**題二**：文\n  - 子條", new[ma.ARCHIVE])

    def test_aged_follow_up_lines_move(self):
        pre = "- 2026-12-20｜線：甲線｜新的一行（來源）\n- 2026-11-30｜線：甲線｜舊的一行（來源）\n\n"
        new, _ = ma.run(pages(ipo=sub(pre=pre, judgments=j("新的", "2026-12-21"))), "2026-12-22")
        self.assertIn("新的一行", new["market-signals-ipo"])
        self.assertNotIn("舊的一行", new["market-signals-ipo"])
        self.assertIn("舊的一行", ma.split_section(new[ma.ARCHIVE], "## 各線後續")[1])


class TestChecks(unittest.TestCase):
    def test_weekly_cap_counts_only_from_start_week(self):
        old = "".join(j(f"舊{i}", "2026-12-16") for i in range(9))
        ok5 = "".join(j(f"新{i}", "2026-12-22") for i in range(5))
        self.assertEqual(cmp_.check_weekly_cap({"a": old + ok5}), [])
        fails = cmp_.check_weekly_cap({"a": old + ok5, "b": j("第六則", "2026-12-27")})
        self.assertEqual(len(fails), 1)
        self.assertIn("2026-W52 新開 6 則", fails[0])

    def test_new_format_rules_do_not_reach_back(self):
        legacy = j("舊", "2026-12-15", hard="單一標題（Yahoo）", first="📈 正面") + "**你的選項**：(a) 什麼都不做，x；(b) y。\n"
        self.assertEqual(cmp_.check_new_format({"a": legacy}), [])

    def test_new_judgment_format(self):
        self.assertEqual(cmp_.check_new_format({"a": j("好", "2026-12-22")}), [])
        self.assertTrue(any("單一標題" in f for f in cmp_.check_new_format({"a": j("壞", "2026-12-22", hard="單一標題（Axios）")})))
        self.assertTrue(any("結論" in f for f in cmp_.check_new_format({"a": j("壞", "2026-12-22", first="📉 負面（敘事型）")})))
        bad = j("壞", "2026-12-22") + "**你的選項**：(a) 什麼都不做，沒有數字；(b) 看財報。\n"
        self.assertTrue(any("什麼都不做" in f for f in cmp_.check_new_format({"a": bad})))

    def test_now_section_cap_and_ledger(self):
        five = sub().replace("- 結論\n", "- 一\n- 二\n- 三\n- 四\n- 五\n")
        ledger = sub().replace("- 結論\n", "- 結論\n  - 2026-11-08 查：官方公告確認\n")
        hidden = sub().replace("- 結論\n", "- 結論\n\n%% 備查：\n- 一\n- 二\n- 三\n- 四\n  - 2026-11-08 查：x\n%%\n")
        self.assertEqual(cmp_.check_now_sections(pages()), [])
        self.assertEqual(len(cmp_.check_now_sections(pages(ipo=five))), 1)
        self.assertEqual(len(cmp_.check_now_sections(pages(legal=ledger))), 1)
        self.assertEqual(cmp_.check_now_sections(pages(compute=hidden)), [], "%% 註解裡的備查不算")

    def test_mother_and_lessons_no_closing_price_and_target_cap(self):
        self.assertEqual(cmp_.check_mother({ma.MOTHER: MOTHER}), [])
        stale = "# 教材\n\n| IPO 進程 | ⚖️ 兩面——12-16 收 $131.40（媒體稱） |\n"
        fails = cmp_.check_mother({ma.MOTHER: MOTHER, ma.LESSONS: stale})
        self.assertEqual(len(fails), 1)
        self.assertIn("12-16 $131.40", fails[0])
        two = MOTHER + "\n| 5 掛牌首日 | x | 2026-11-19 開盤 $111.50、收盤 $97.17 | 已完成 |\n| 7 上市後 | x | 12-10 收 $116.20 | 已完成 |\n"
        fails = cmp_.check_mother({ma.MOTHER: two})
        self.assertEqual(len(fails), 1)
        self.assertIn("12-10 $116.20", fails[0])
        self.assertNotIn("97.17", fails[0], "路線圖第 5 步的掛牌首日收盤是步驟事實")
        rows = "".join(f"| 公司{i}（NASDAQ: AB{chr(65 + i)}） | 關係 | 📈 | 事 |\n" for i in range(13))
        many = MOTHER + "\n## 買得到的標的\n\n| 標的 | 關係 | 方向 | 催化劑 |\n|---|---|---|---|\n" + rows
        self.assertTrue(any("13 列" in f for f in cmp_.check_mother({ma.MOTHER: many})))

    def test_lessons_cap(self):
        def page(n):
            return "# 教材\n\n## 一課一課學\n\n| 課名 | 下次怎麼認 | 例題 | 押對了嗎 |\n| --- | --- | --- | --- |\n" + \
                "".join(f"| 課{i} | a | b | ✅ |\n" for i in range(n))
        self.assertEqual(cmp_.check_lessons({ma.LESSONS: page(15)}), [])
        self.assertEqual(len(cmp_.check_lessons({ma.LESSONS: page(16)})), 1)

    def test_lessons_sections_must_exist_and_have_content(self):
        full = "# 教材\n\n" + "\n---\n\n".join(f"{h}\n\n內容\n" for h in cmp_.LESSONS_SECTIONS)
        self.assertEqual(cmp_.check_lessons_sections({ma.LESSONS: full}), [])
        gone = full.replace("## 買不到的消息線（教材）", "## 別的")
        self.assertEqual(len(cmp_.check_lessons_sections({ma.LESSONS: gone})), 1)
        self.assertIn("買不到的消息線", cmp_.check_lessons_sections({ma.LESSONS: gone})[0])
        self.assertEqual(len(cmp_.check_lessons_sections({ma.LESSONS: full.replace("內容", "", 1)})), 1, "只剩標題也算沒有")
        self.assertEqual(len(cmp_.check_lessons_sections({})), 3)

    def test_real_repo_is_green(self):
        ok, fails = cmp_.check()
        self.assertTrue(ok, "\n".join(fails))


if __name__ == "__main__":
    unittest.main()
