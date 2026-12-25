"""「現在值得跟的三件」狀態行：建置時照入選規則重算，結果只拿來顯示與提醒。

規則的家是 .claude/reporter-rules/features/pages.md；門檻數字在程式裡也有一份，這裡釘住兩邊同值。
"""
import contextlib
import io
import re
import unittest

from tests._helpers import load_script_module, REPO_ROOT

build_web = load_script_module("build_web")
APP_JS = (REPO_ROOT / "web_reader" / "assets" / "app.js").read_text(encoding="utf-8")


def feat(name, date, heat=5, verdict="maybe"):
    return {"name": name, "date": date, "heat": heat, "verdict": verdict, "anchor": name}


def page(*names):
    return ("# 雷達\n\n## ⭐ 現在值得跟的三件（最後輪替 2026-12-12）\n\n"
            + "".join(f"- **{n}**：說明。**怎麼開始：** 動作\n" for n in names) + "\n## 下一節\n\n- **不算**：x\n")


def status(raw, feats, as_of="2026-12-24"):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        r = build_web.radar_pick_status(raw, feats, as_of)
    return r, out.getvalue()


class TestRadarPickStatus(unittest.TestCase):
    A, B, C = feat("甲", "2026-11-12"), feat("乙", "2026-11-09", 5, "yes"), feat("丙", "2026-11-05", 4)

    def test_nothing_new(self):
        wait = feat("丁", "2026-12-21", 5, "wait")
        r, out = status(page("甲（實驗性，預設關閉）", "乙", "丙"), [wait, self.A, self.B, self.C])
        self.assertEqual((r["asOf"], r["lastChanged"], r["windowDays"]), ("2026-12-24", "2026-12-12", 60))
        self.assertEqual(r["qualified"], ["乙", "甲", "丙"])   # 熱度降序，同熱度 ✅ 先
        self.assertEqual((r["due"], r["runnerUp"]), ([], []))
        self.assertEqual([w["name"] for w in r["waiting"]], ["丁"])
        self.assertEqual(out, "")

    def test_qualified_but_not_listed_is_due_and_warns(self):
        r, out = status(page("甲", "乙", "丙"), [feat("新", "2026-12-20"), self.A, self.B, self.C])
        self.assertEqual([d["name"] for d in r["due"]], ["新"])
        self.assertIn("WARN", out)

    def test_fourth_place_is_runner_up_not_due(self):
        r, _ = status(page("甲", "乙", "丙"), [self.A, self.B, self.C, feat("第四", "2026-11-01", 4)])
        self.assertEqual(r["due"], [])
        self.assertEqual([d["name"] for d in r["runnerUp"]], ["第四"])

    def test_gates(self):
        feats = [feat("熱度不足", "2026-12-20", 3), feat("不推薦", "2026-12-20", 5, "no"),
                 feat("出窗", "2026-10-24"), feat("邊界", "2026-10-25"), feat("未來", "2026-12-25")]
        r, _ = status(page("邊界"), feats)
        self.assertEqual(r["qualified"], ["邊界"])

    def test_thirty_day_window_used_when_full(self):
        fresh = [feat(n, "2026-12-01") for n in ("一", "二", "三")]
        r, _ = status(page("一", "二", "三"), fresh + [self.A])
        self.assertEqual((r["windowDays"], len(r["qualified"])), (30, 3))

    def test_no_status_when_result_would_be_unreliable(self):
        self.assertIsNone(status("# 雷達\n", [self.A])[0])
        self.assertIsNone(status(page("甲"), [self.A], as_of="")[0])
        r, out = status(page("表上沒有的功能"), [self.A])
        self.assertIsNone(r)
        self.assertIn("WARN", out)

    def test_thresholds_match_rule_file(self):
        rule = (REPO_ROOT / ".claude/reporter-rules/features/pages.md").read_text(encoding="utf-8")
        sec = rule.split("### ⭐ 現在值得跟的三件 自動更新規則", 1)[1].split("\n### ", 1)[0]
        self.assertEqual(len(re.search(r"熱度 (🔥+) 以上、試用價值 ✅ 或 ⚡", sec).group(1)), build_web.RADAR_PICK_HEAT)
        self.assertEqual(build_web.RADAR_PICK_VERDICTS, ("yes", "maybe"))
        first, second = build_web.RADAR_PICK_WINDOWS
        self.assertIn(f"發布日期距今 ≤ {first} 天", sec)
        self.assertIn(f"時間閘放寬至 {second} 天", sec)
        self.assertIn(f"取前 {build_web.RADAR_PICK_MAX} 名", sec)

    def test_real_page_yields_a_status(self):
        """節名、「最後輪替」日期或條目名一改寫法，狀態行會靜默消失。"""
        self.assertIsNotNone(build_web.parse_radar(build_web.WIKI_RADAR)["radarPicks"])

    def test_frontend_is_wired(self):
        self.assertIn("enhanceRadarPage($('#detail-content'), item.radarFeatures, item.radarPicks)", APP_JS)
        for key in ("asOf", "lastChanged", "due", "runnerUp", "waiting"):
            self.assertIn(f"p.{key}", APP_JS)


if __name__ == "__main__":
    unittest.main()
