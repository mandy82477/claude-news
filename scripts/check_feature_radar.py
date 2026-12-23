"""feature-radar 索引層對帳：當月詳細條目 ↔ 全覽表列。

**為什麼需要機械檢查**

`wiki/feature-radar.md` 的 `## 📋 功能全覽表` 與 `## 🆕 最新功能（YYYY-MM）` 是同一件事的
兩個入口：表是掃描用的索引，詳細條目是內文。只寫詳細條目不補表列，該功能在索引上等於
不存在——2026-08-09 讀者回報：08 月 6 條詳細條目只有 4 條進表，漏的正是跨 session 訊息
互通與 Auto 模式預設化，當月最重要的兩條，且雙雙已進「現在值得跟的三件」與「⏰ 倒數中」，唯獨
索引查無。

規則已寫進 `.claude/reporter-rules/features/pages.md`，但當初失敗的正是「靠記者記得補」這一層，
所以再補一道機械檢查。

**只對帳當月**：舊月份的詳細條目會被封存或裁撤（見 `feature-radar-archive-*.md`），
表列則長期保留，因此舊月份表列多於詳細條目屬正常，不是缺漏。

**升版階梯表的「核對到 vX」不能過期**

`## ⚠️ 升級前要知道的預設值與破壞性變更` 表上一句寫「核對到 vX」，表下對讀者保證「上表對不上號
就沒有東西擋著你升級」。核對靠人每週手動掃官方 changelog，沒人看守就會停住：2026-12-22 檢討時
它停在 v2.1.330，現行已是 v2.1.355，那句保證對 25 個沒核過的版本照樣說。故比對
`wiki/entities/claude-code-releases.md` 版本表：比 vX 新的 CLI 版本裡，最早那一版發布超過
`LADDER_MAX_LAG_DAYS` 天仍沒被核對就 FAIL。

用法：
    python scripts/check_feature_radar.py              # 以今天所屬月份對帳
    python scripts/check_feature_radar.py 2026-08-09   # 指定日期（測試用）
"""

from __future__ import annotations

import io
import re
import sys
from datetime import date, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
RADAR = REPO_ROOT / "wiki" / "feature-radar.md"
RELEASES = REPO_ROOT / "wiki" / "entities" / "claude-code-releases.md"

# 階梯表核對落後上限（天）。stable 通道約晚 latest 一週、核對是每週一次，
# 14 天＝容許漏一輪；再久就代表「核對到」那句已經不能替表下的保證句背書。
LADDER_MAX_LAG_DAYS = 14
LADDER_SECTION_RE = re.compile(r"^##\s+⚠️")
LADDER_CHECKED_RE = re.compile(r"核對到\s*v(\d+(?:\.\d+)+)")
# releases 版本表的 CLI 列：| **v2.1.355** | 2026-12-22 | …（SDK 列首格不是 v 開頭，不算）
RELEASE_ROW_RE = re.compile(r"^\|\s*\*\*v(\d+(?:\.\d+)+)\*\*\s*\|\s*(\d{4}-\d{2}-\d{2})")

TABLE_HEADER_RE = re.compile(r"^##\s+📋\s+功能全覽表")
MONTH_SECTION_RE = re.compile(r"^##\s+🆕\s+最新功能（(\d{4}-\d{2})）")
# 表列的發布日期欄：允許「2026-08-14 生效（08-07 公告）」這類未生效寫法
ROW_DATE_RE = re.compile(r"\|\s*(\d{4}-\d{2})-\d{2}[^|]*\|")

# 熱度／試用價值單一家守門（2026-09-06）：只住 ## 📋 功能全覽表，詳細條目標頭與
# 推薦節不得再複製一份——範圍寫死兩條，不可全檔搜「熱度 🔥」（會誤中 ## 評分說明 圖例）。
DETAIL_HEADER_RE = re.compile(r"^\*\*發布：\*\*")
RECOMMEND_SECTION_RE = re.compile(r"^##\s+⭐")


def check_hotness_single_home(raw: str) -> list[str]:
    """回傳違規訊息列表：detail-entry 標頭或「現在值得跟的三件」節內出現熱度副本。"""
    violations: list[str] = []
    lines = raw.split("\n")

    in_recommend = False
    for i, line in enumerate(lines, start=1):
        if line.startswith("## "):
            in_recommend = bool(RECOMMEND_SECTION_RE.match(line))
            continue

        if DETAIL_HEADER_RE.match(line) and "**熱度：**" in line:
            violations.append(f"  行 {i}：詳細條目標頭仍含 **熱度：**（應只住全覽表）：{line.strip()}")

        if in_recommend and "熱度 🔥" in line:
            violations.append(f"  行 {i}：「## ⭐」節內出現「熱度 🔥」副本（應只住全覽表）：{line.strip()}")

    return violations


COUNTDOWN_SECTION_RE = re.compile(r"^##\s+⏰")
# 倒數表首格：有完整日期就必須是 **YYYY-MM-DD**——scan_expiring_deadlines.py 的 _RADAR_ROW_RE
# 只認粗體全日期，沒加粗的列到期前不會被要求複查（2026-12-23 發現三列全沒被掃到）。
COUNTDOWN_BARE_DATE_RE = re.compile(r"^\|\s*(20\d{2}-\d{2}-\d{2})\b")


def check_countdown_dates(raw: str) -> list[str]:
    """回傳違規訊息列表：「## ⏰」表內首格是完整日期卻沒加粗的列。"""
    violations: list[str] = []
    in_countdown = False
    for i, line in enumerate(raw.split("\n"), start=1):
        if line.startswith("## "):
            in_countdown = bool(COUNTDOWN_SECTION_RE.match(line))
            continue
        if in_countdown and COUNTDOWN_BARE_DATE_RE.match(line):
            violations.append(f"  行 {i}：倒數表首格日期未加粗，到期掃描會漏掉：{line.strip()[:60]}")
    return violations


def _ver(text: str) -> tuple[int, ...]:
    return tuple(int(x) for x in text.split("."))


def check_ladder_freshness(radar_raw: str, releases_raw: str, today: date) -> list[str]:
    """回傳違規訊息列表：階梯表「核對到 vX」落後 releases 版本表逾 LADDER_MAX_LAG_DAYS 天。"""
    checked: tuple[int, ...] | None = None
    in_ladder = False
    for line in radar_raw.split("\n"):
        if line.startswith("## "):
            in_ladder = bool(LADDER_SECTION_RE.match(line))
            continue
        if in_ladder:
            m = LADDER_CHECKED_RE.search(line)
            if m:
                checked = _ver(m.group(1))
                break
    if checked is None:
        return ["  「## ⚠️」節找不到「核對到 vX.Y.Z」字樣——階梯表必須寫出核對到哪一版"]

    newer: list[tuple[date, tuple[int, ...]]] = []
    for line in releases_raw.split("\n"):
        m = RELEASE_ROW_RE.match(line)
        if m and _ver(m.group(1)) > checked:
            newer.append((date.fromisoformat(m.group(2)), _ver(m.group(1))))
    if not newer:
        return []
    oldest_day, oldest_ver = min(newer)
    if today - oldest_day <= timedelta(days=LADDER_MAX_LAG_DAYS):
        return []
    fmt = lambda v: "v" + ".".join(map(str, v))  # noqa: E731
    return [
        f"  階梯表只核對到 {fmt(checked)}，但 {fmt(oldest_ver)}（{oldest_day}）已發布 "
        f"{(today - oldest_day).days} 天仍未核對（上限 {LADDER_MAX_LAG_DAYS} 天；"
        f"releases 版本表最新為 {fmt(max(v for _, v in newer))}，共 {len(newer)} 版未核對）"
    ]


def _stdout():
    if hasattr(sys.stdout, "buffer"):
        return io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    return sys.stdout


def parse(raw: str) -> tuple[dict[str, int], dict[str, list[str]]]:
    """回傳 (全覽表各月列數, 各月詳細條目標題)。"""
    lines = raw.split("\n")

    table_rows: dict[str, int] = {}
    details: dict[str, list[str]] = {}

    in_table = False
    cur_month: str | None = None

    for line in lines:
        if TABLE_HEADER_RE.match(line):
            in_table, cur_month = True, None
            continue

        m = MONTH_SECTION_RE.match(line)
        if m:
            in_table, cur_month = False, m.group(1)
            details.setdefault(cur_month, [])
            continue

        # 其他 h2 結束當前區塊
        if line.startswith("## "):
            in_table, cur_month = False, None
            continue

        if in_table and line.startswith("|") and "**" in line:
            dm = ROW_DATE_RE.search(line)
            if dm:
                table_rows[dm.group(1)] = table_rows.get(dm.group(1), 0) + 1

        if cur_month and line.startswith("### "):
            details[cur_month].append(line[4:].strip())

    return table_rows, details


def main(argv: list[str]) -> int:
    stream = _stdout()

    if not RADAR.exists():
        stream.write(f"WARN: {RADAR} 不存在，跳過 feature-radar 對帳\n")
        stream.flush()
        return 0

    today = date.fromisoformat(argv[1]) if len(argv) > 1 else date.today()
    month = today.strftime("%Y-%m")

    raw = RADAR.read_text(encoding="utf-8-sig")
    table_rows, details = parse(raw)

    hotness_violations = check_hotness_single_home(raw)
    if hotness_violations:
        stream.write("\n[熱度單一家] feature-radar 出現熱度／試用價值副本：\n")
        for v in hotness_violations:
            stream.write(v + "\n")
        stream.write(
            "  修法：熱度與試用價值只寫在 ## 📋 功能全覽表；詳細條目標頭只留「發布」與「狀態」，\n"
            "        推薦節不寫熱度括號（.claude/reporter-rules/features/pages.md「feature-radar」節「熱度／試用價值欄」條）\n"
        )
        stream.flush()
        return 1

    countdown_violations = check_countdown_dates(raw)
    if countdown_violations:
        stream.write("\n[倒數表日期] feature-radar「## ⏰」表有日期列未加粗：\n")
        for v in countdown_violations:
            stream.write(v + "\n")
        stream.write(
            "  修法：首格改成 | **YYYY-MM-DD** |；官方沒給日期的列首格寫「官方未給日期」\n"
            "        （.claude/reporter-rules/features/pages.md「⏰ 倒數中」條）\n"
            "FAIL: feature-radar 倒數表日期格式\n"
        )
        stream.flush()
        return 1

    if RELEASES.exists():
        ladder_violations = check_ladder_freshness(
            raw, RELEASES.read_text(encoding="utf-8-sig"), today
        )
        if ladder_violations:
            stream.write("\n[階梯表過期] feature-radar「## ⚠️」升版階梯表的核對落後：\n")
            for v in ladder_violations:
                stream.write(v + "\n")
            stream.write(
                "  修法二選一：(a) 對官方 CHANGELOG 逐版補核到最新版，把表上一句「核對到 vX」與日期改掉\n"
                "        （.claude/reporter-rules/features/pages.md「⚠️ 升級前要知道的預設值與破壞性變更」節）；\n"
                "        (b) 這一輪核不了，就把表下「沒有東西擋著你升級」改成寫明「vX 之後尚未核對」的有條件句——\n"
                "        (b) 不會讓本檢查轉綠，只是先不對讀者說假話\n"
                "FAIL: feature-radar 階梯表核對過期\n"
            )
            stream.flush()
            return 1

    n_detail = len(details.get(month, []))
    n_rows = table_rows.get(month, 0)

    # 當月還沒有任何新功能是正常的（月初、或整月無官方發布）
    if n_detail == 0 and n_rows == 0:
        stream.write(f"OK: feature-radar 對帳通過（{month} 當月尚無新功能條目）\n")
        stream.flush()
        return 0

    if n_detail == n_rows:
        stream.write(
            f"OK: feature-radar 對帳通過（{month}：詳細條目 {n_detail} 條 = 全覽表 {n_rows} 列）\n"
        )
        stream.flush()
        return 0

    stream.write(
        f"\n[索引缺漏] feature-radar {month}：詳細條目 {n_detail} 條，"
        f"全覽表僅 {n_rows} 列\n"
    )
    for title in details.get(month, []):
        stream.write(f"  - 詳細條目：{title}\n")
    stream.write(
        "  修法：詳細條目與全覽表列必須一一對應。缺列 → 依 "
        ".claude/reporter-rules/features/pages.md\n"
        "        「新條目必須同時補全覽表一列」補上（五欄，依發布日期插入；熱度／試用價值\n"
        "        只寫在全覽表，不寫進詳細條目標頭）；表列多於詳細條目 → 確認是否誤把舊月份條目\n"
        "        寫進當月區塊\n"
    )
    stream.flush()
    return 1


if __name__ == "__main__":
    from console_safe import make_console_safe  # 同目錄；Windows cp950 印 emoji 不可當掉
    make_console_safe()
    sys.exit(main(sys.argv))
