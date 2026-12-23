"""週報預告帳本一致性檢查。

週報第 (3) 段是一本帳：每期立下可證偽預告，下一期回收。這本帳沒有外部事實來源
（刻意的——markdown 才是事實，web 只是視圖），因此它的完整性必須靠機械比對維持，
否則所有失敗都是靜默的：

  1. 漏收    上期立的預告，下期沒回收 → 該條靜默蒸發（2026-W31 實際發生：三條未結案的
             條目回收一次寫「未定」後就再也沒被提起）
  2. 改判準  回收時把當初的判準改寫成對自己有利的版本 → 帳面永遠好看，讀者無從查證
  3. 殭屍    同一條每期都「未定」，長住帳本卻不產生資訊
  4. 跳期    某週沒跑週報，下期不知道該回收哪一期
  5. 湊數    硬湊條數，混進沒把握怎麼驗的題目

檢查對象是 weekly/ 內**最新兩期**（更早的已凍結，不重複檢查）。
補寫期（下一期已發布後才補的舊週次）不在帳本鏈上，見 BACKFILL_HEADING_RE。
規格見 `.claude/skills/weekly-report/references/forecast.md` 第 (3) 段；欄名與標題為兩者共用錨點。
"""

from __future__ import annotations

import difflib
import io
import re
import sys
from pathlib import Path


def _stdout():
    """Windows 主控台預設 cp950，直接 print 狀態符號會 UnicodeEncodeError（同 check_rules.py）。"""
    if hasattr(sys.stdout, "buffer"):
        return io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    return sys.stdout

REPO_ROOT = Path(__file__).resolve().parent.parent
WEEKLY_DIR = REPO_ROOT / "weekly"

RECAP_HEADER_RE = re.compile(r"^\|\s*上週預告\s*\|\s*判準\s*\|\s*本週結果\s*\|\s*$", re.MULTILINE)
FORECAST_HEADER_RE = re.compile(r"^\|\s*類型\s*\|\s*預告\s*\|\s*判準\s*\|\s*$", re.MULTILINE)
RECAP_HEADING_RE = re.compile(r"^###\s*上週的線怎麼了（(\d{4}-W\d{2})）", re.MULTILINE)
SEPARATOR_RE = re.compile(r"^\|[-: |]+\|$")

# 補寫期：帳本鏈是「發布順序」，檔名排序只在每期準時出刊時才等於它。W49 在 W50 發布後才補，
# 照檔名排序會被當成 W50 的上一期，把 W50（正確回收 W48）誤判成跳期。補寫期以這個小標自報，
# 從鏈上跳過；代價是它不得有預告表或回收表——鏈上沒有人會回收它立的帳。
BACKFILL_HEADING_RE = re.compile(r"^###\s*本期補寫，不開預告\s*$", re.MULTILINE)

# 結案 vs 未結案：結果欄首字元決定。
# ⏰（到期日未到）算未結案——它必須一路帶到期限那週才結，否則會在中途靜默消失；
# 但它天生就會跨多期，故豁免下方的殭屍規則（到期日本身即內建結案時點）。
CLOSED_MARKS = ("✅", "❌")
OPEN_MARKS = ("⏳", "🟡", "⏰")
ZOMBIE_EXEMPT_MARKS = ("⏰",)

MIN_FORECASTS = 3
MAX_FORECASTS = 6

# 深挖小標必須恰好是 `###`——`scripts/build_web.py` 以 h3 切子區塊，再把「深挖：」
# 那節抽成專屬元件（kicker「深挖專欄 · DEEP DIVE」＋標題＋內文）。寫成 `####` 時
# 子區塊根本不存在，deepDive 變 None，整段內文被靜默併進「討論綜述」，網站上專欄
# 消失且無任何錯誤——2026-08-16 W33 踩過。規格檔的範例原本就寫成 `####`（那是規格
# 文件自己的巢狀深度，輸出檔少一層），W30–W32 三期各自從輸出結構推導出 `###`、
# 沒人回頭改規格，於是錯誤範例活了三週而無人察覺。
DEEPDIVE_HEADING_RE = re.compile(r"^(#{2,6})\s*深挖[：:]\s*(.*)$", re.MULTILINE)
DEEPDIVE_LEVEL = "###"
# 「本週數字」必須寫成 `- **值**——說明` 條列：build_web 的 WEEKLY_STAT_RE 只認這個形狀，
# 寫成表格會解析出 0 筆、網站上該節渲染成空殼，而 markdown 看起來完全正常。
# 2026-08-30 W35 踩過：整節寫成三欄表格，五個數字一個都沒上站，是使用者發現的。
STAT_BULLET_RE = re.compile(r"^-\s*\*\*(.+?)\*\*\s*——\s*(.+)$", re.MULTILINE)
NUMBERS_HEADING_RE = re.compile(r"^##\s*四、本週數字\s*$", re.MULTILINE)
STAT_MIN = 2  # 2026-09-25 起只收讀者用得上的數字，淡週 2 個合法
NUMBERS_RULES_SINCE = "2026-W35"  # 舊期凍結不回溯

# 只數「讀者讀得到的字」：URL、wikilink 路徑、程式碼反引號、粗體星號都不是。
# 2026-08-30 校準：舊版連 markup 一起數，佔比在 5%–20% 之間浮動（W31 5%、W34 20%），
# 於是同樣長度的兩段文字可能差 300 字才觸發提醒——那不是字數上限，是雜訊。
def deepdive_visible_len(body: str) -> int:
    """回傳深挖正文的可見字數（去空白、去 markdown 標記與連結目標）。"""
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", body)   # [文字](url) -> 文字
    s = re.sub(r"\[\[([^\]|#]*)[^\]]*\]\]", "", s)      # [[頁面#錨點]] -> 移除
    s = re.sub(r"`([^`]*)`", r"\1", s)                    # `code` -> code
    s = re.sub(r"\*{1,3}", "", s)                         # 粗體／斜體標記
    return len(re.sub(r"\s", "", s))


def _strip_bold(text: str) -> str:
    return re.sub(r"\*{1,3}([^*]+)\*{1,3}", r"\1", text).strip()


def _parse_table(body: str, header_re: re.Pattern) -> list[list[str]]:
    m = header_re.search(body)
    if not m:
        return []
    rows: list[list[str]] = []
    started = False
    for line in body[m.end():].splitlines():
        ls = line.strip()
        if not ls.startswith("|"):
            if started:
                break
            continue
        if SEPARATOR_RE.match(ls):
            started = True
            continue
        if not started:
            continue
        cells = [_strip_bold(c.strip()) for c in ls.strip("|").split("|")]
        if len(cells) >= 3:
            rows.append(cells)
    return rows


def _norm(text: str) -> str:
    """比對用正規化：去空白與全半形括號差異，避免換行/排版差異造成假失敗。"""
    t = re.sub(r"\s+", "", text)
    for a, b in (("（", "("), ("）", ")"), ("／", "/"), ("，", ",")):
        t = t.replace(a, b)
    return t


def _issues() -> list[Path]:
    return sorted(WEEKLY_DIR.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md"))


def _is_backfill(path: Path) -> bool:
    return bool(BACKFILL_HEADING_RE.search(path.read_text(encoding="utf-8-sig")))


def check_backfill(report: list[str], weekly_dir: Path = WEEKLY_DIR) -> bool:
    """補寫期的兩個前提：後面已有正常出刊的一期、自己不帶帳。缺一就不准跳過帳本鏈。"""
    ok = True
    files = sorted(weekly_dir.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md")) if weekly_dir.exists() else []
    regular = [f.stem for f in files if not _is_backfill(f)]
    for path in files:
        if path.stem in regular:
            continue
        if not regular or path.stem > regular[-1]:
            report.append(f"  ❌ {path.stem}：標為補寫，但後面沒有已發布的期別——最新一期要照常回收與開預告")
            ok = False
        text = path.read_text(encoding="utf-8-sig")
        if FORECAST_HEADER_RE.search(text) or RECAP_HEADER_RE.search(text):
            report.append(f"  ❌ {path.stem}：補寫期不得有預告表或回收表——它不在帳本鏈上，立的帳沒有人回收")
            ok = False
    return ok


def check(report: list[str]) -> bool:
    if not WEEKLY_DIR.exists():
        return True  # 尚未啟用週報體裁

    files = [f for f in _issues() if not _is_backfill(f)]
    if len(files) < 2:
        report.append(f"  ℹ️ 週報僅 {len(files)} 期，無上一期可比對，跳過帳本檢查")
        return True

    prev_f, curr_f = files[-2], files[-1]
    prev_raw = prev_f.read_text(encoding="utf-8-sig")
    curr_raw = curr_f.read_text(encoding="utf-8-sig")
    prev_id, curr_id = prev_f.stem, curr_f.stem

    ok = True

    # ── 1. 跳期：回收小標必須指名實際的上一期 ────────────────────────────────
    m = RECAP_HEADING_RE.search(curr_raw)
    if not m:
        report.append(f"  ❌ {curr_id}：找不到回收小標（需為 `### 上週的線怎麼了（{prev_id}）`）")
        ok = False
    elif m.group(1) != prev_id:
        report.append(
            f"  ❌ {curr_id}：回收小標指向 {m.group(1)}，但 weekly/ 內實際的上一期是 {prev_id}"
            f"（跳期未處理，帳會斷）"
        )
        ok = False

    prev_forecasts = _parse_table(prev_raw, FORECAST_HEADER_RE)
    prev_recap = _parse_table(prev_raw, RECAP_HEADER_RE)
    curr_recap = _parse_table(curr_raw, RECAP_HEADER_RE)
    curr_forecasts = _parse_table(curr_raw, FORECAST_HEADER_RE)

    if not curr_recap:
        report.append(f"  ❌ {curr_id}：回收表解析不到任何列（欄名須為 `| 上週預告 | 判準 | 本週結果 |`）")
        return False

    def _pair(forecast: str) -> list[str] | None:
        """把「應收」條目配到回收表的某一列。

        逐字比對太脆——同一條在回收表裡順手縮寫措辭就會誤報漏收；但完全放寬又會讓
        真正的漏收混過去。折衷：先試完全相同，再用相似度／包含關係配對，配到了才
        進一步檢查判準是否被改。配不到才算漏收。
        """
        key = _norm(forecast)
        for row in curr_recap:
            if _norm(row[0]) == key:
                return row
        best, best_ratio = None, 0.0
        for row in curr_recap:
            cand = _norm(row[0])
            if key in cand or cand in key:
                return row
            ratio = difflib.SequenceMatcher(None, key, cand).ratio()
            if ratio > best_ratio:
                best, best_ratio = row, ratio
        return best if best_ratio >= 0.6 else None

    # ── 2. 漏收：上期「新立的」＋「仍未結案的」都必須被回收 ────────────────────
    owed: list[tuple[str, str, str]] = []          # (預告, 判準, 來源)
    for row in prev_forecasts:
        owed.append((row[1], row[2], "上期新立"))
    for row in prev_recap:
        result = row[2]
        if result.startswith(OPEN_MARKS):
            owed.append((row[0], row[1], "上期未結案"))

    for forecast, criterion, origin in owed:
        row = _pair(forecast)
        if row is None:
            report.append(f"  ❌ {curr_id}：漏收（{origin}）「{forecast[:40]}」")
            ok = False
            continue
        # ── 3. 改判準：回收時的判準必須與立案當期逐字相同 ──────────────────
        if _norm(row[1]) != _norm(criterion):
            report.append(
                f"  ❌ {curr_id}：判準遭改寫「{forecast[:30]}」\n"
                f"       立案（{prev_id}）：{criterion[:70]}\n"
                f"       回收（{curr_id}）：{row[1][:70]}"
            )
            ok = False

    # ── 4. 結果欄必須帶狀態符號，未結案者必須寫明續盯去向 ──────────────────────
    for row in curr_recap:
        result = row[2]
        if not result.startswith(CLOSED_MARKS + OPEN_MARKS):
            report.append(
                f"  ❌ {curr_id}：結果欄缺狀態符號（需 ✅／❌／⏰ 結案，或 ⏳／🟡 續盯）"
                f"——「{row[0][:30]}」"
            )
            ok = False
        elif result.startswith(OPEN_MARKS) and "續盯" not in result:
            report.append(
                f"  ❌ {curr_id}：未結案卻未寫續盯去向（需「→ 續盯至 Wnn」）——「{row[0][:30]}」"
            )
            ok = False

    # ── 5. 殭屍：同一條連續兩期未結案 → 應強制結案 ────────────────────────────
    prev_open = {
        _norm(r[0]) for r in prev_recap
        if r[2].startswith(OPEN_MARKS) and not r[2].startswith(ZOMBIE_EXEMPT_MARKS)
    }
    for row in curr_recap:
        if (_norm(row[0]) in prev_open and row[2].startswith(OPEN_MARKS)
                and not row[2].startswith(ZOMBIE_EXEMPT_MARKS)):
            report.append(
                f"  ❌ {curr_id}：殭屍條目——「{row[0][:36]}」連續兩期未結案，"
                f"依規格應強制結案（無結論／降級為未證實）"
            )
            ok = False

    # ── 6. 條數與可查證性 ────────────────────────────────────────────────────
    n = len(curr_forecasts)
    if not (MIN_FORECASTS <= n <= MAX_FORECASTS):
        report.append(f"  ❌ {curr_id}：新開 {n} 條，規格為 {MIN_FORECASTS}–{MAX_FORECASTS} 條（寧缺勿湊）")
        ok = False
    missing_probe = [r[1] for r in curr_forecasts if not PROBE_TAIL_RE.search(r[2])]
    if missing_probe:
        for forecast in missing_probe:
            report.append(
                f"  ❌ {curr_id}：判準缺查證線索（結尾需「<!-- 查證：關鍵字1、關鍵字2 -->」）——「{forecast[:36]}」"
            )
        ok = False

    if ok:
        report.append(
            f"  ✅ {curr_id} ← {prev_id}：回收 {len(curr_recap)} 筆、應收 {len(owed)} 筆全數到位；"
            f"判準無改寫；新開 {n} 條均帶查證線索"
        )
    return ok


def check_weekly_numbers(report: list[str], weekly_dir: Path = WEEKLY_DIR) -> bool:
    """『本週數字』必須解析得出 stats，否則網站上是空殼。

    硬擋：這是靜默失敗——markdown 讀起來正常，只有網站上少一整節，
    而沒有任何人會去比對 JSON。W30–W34 各 5 筆，W35 寫成表格得 0 筆。
    """
    ok = True
    files = sorted(weekly_dir.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md")) if weekly_dir.exists() else []
    for path in files:
        if path.stem < NUMBERS_RULES_SINCE:
            continue
        text = path.read_text(encoding="utf-8-sig")
        m = NUMBERS_HEADING_RE.search(text)
        if not m:
            continue
        body = re.split(r"^##\s", text[m.end():], maxsplit=1, flags=re.MULTILINE)[0]
        n = len(STAT_BULLET_RE.findall(body))
        if n < STAT_MIN:
            ok = False
            hint = ("該節寫成表格了？" if "|" in body else "格式須為 `- **值**——說明`（全形破折號）")
            report.append(
                f"  ❌ {path.stem}：本週數字只解析出 {n} 筆（需 ≥ {STAT_MIN}）——{hint}"
                "；build_web 的 WEEKLY_STAT_RE 只認條列，網站上該節會是空殼"
            )
    return ok


def check_deepdive(report: list[str]) -> bool:
    """深挖（專欄）小標層級：錯了網站上專欄元件整個消失（見 DEEPDIVE_HEADING_RE 註解），故硬擋。

    篇幅與寫法是編輯判斷，不機械檢查。
    """
    ok = True
    for path in _issues():
        text = path.read_text(encoding="utf-8-sig")
        matches = DEEPDIVE_HEADING_RE.findall(text)
        if not matches:
            # 規格允許「查無不補位」時整段省略，故不硬擋，只提醒。
            report.append(f"  ⚠️ {path.stem}：找不到深挖小標（若為本週略過，忽略此提醒）")
            continue
        if len(matches) > 1:
            report.append(f"  ❌ {path.stem}：出現 {len(matches)} 個深挖小標，專欄應只有一個")
            ok = False
        level, title = matches[0]
        if level != DEEPDIVE_LEVEL:
            report.append(
                f"  ❌ {path.stem}：深挖小標為 `{level}`，必須是 `{DEEPDIVE_LEVEL}`"
                f"——build_web.py 以 h3 切子區塊，其他層級會讓專欄元件整個不渲染、"
                f"內文被靜默併進「討論綜述」"
            )
            ok = False

        # 回收小標與表格之間的導言：build_web 抽成 nextweek.intro，缺了網站上會
        # 從小標直接跳進表格。只 WARN——它不影響內容正確性，只影響版面一致。
        for heading_re, label, why in (
            (r"^###\s*上週的線怎麼了（\d{4}-W\d{2}）\s*$",
             "回收表",
             "build_web 的 nextweek.recapIntro 會是空的，盤點摘要不會出現在網站上"),
            (r"^###\s*下週值得關注：新開\s*\d+\s*條\s*$",
             "新開表",
             "它與節導言合併為網站的 nextweek.intro，缺了讀者不知道這 N 條是不是全部"),
        ):
            gap = re.search(heading_re + r"(.*?)^\|", text, re.MULTILINE | re.DOTALL)
            if gap and not gap.group(1).strip():
                report.append(f"  ⚠️ {path.stem}：{label}小標與表格之間缺導言一行（{why}）")

    return ok


# ── 頭條標題（W36 起）──────────────────────────────────────────────────────
# 只看網站需要的：`## 一、頭條敘事：<一句話>`，冒號後那句渲染成頭條副標，≤60 字。
# 寫法（日期位置、粗體、句型）是編輯判斷，2026-10-08 起不再機械檢查。
HEADLINE_DECK_SINCE = "2026-W36"
HEADLINE_DECK_RE = re.compile(r"^##\s*一、頭條敘事[：:]\s*(\S.*?)\s*$", re.MULTILINE)
HEADLINE_DECK_MAX = 60


def check_headline(report: list[str], weekly_dir: Path = WEEKLY_DIR) -> bool:
    """頭條標題存在且 ≤60 字（網站副標的來源）。"""
    ok = True
    files = sorted(weekly_dir.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md")) if weekly_dir.exists() else []
    for path in files:
        if path.stem < HEADLINE_DECK_SINCE:
            continue
        text = path.read_text(encoding="utf-8-sig")
        dm = HEADLINE_DECK_RE.search(text)
        if not dm:
            report.append(
                f"  ❌ {path.stem}：`## 一、頭條敘事` 後缺頭條標題"
                "（格式 `## 一、頭條敘事：<一句話>`，見 weekly-report/references/contracts.md）"
            )
            ok = False
        elif len(dm.group(1)) > HEADLINE_DECK_MAX:
            report.append(f"  ❌ {path.stem}：頭條標題 {len(dm.group(1))} 字，上限 {HEADLINE_DECK_MAX}")
            ok = False
    return ok


# ── 探針活性（W39 起生效）────────────────────────────────────────────────────
# 探針要能在日報 grep 到後續，前提是它**用的是日報的詞**。撰稿者立預告時很容易
# 用自己在頭條裡造的詞（W37「週配額、17%、撞上限」），而日報寫的是另一套
# （「用量縮減、額度、usage limits、25%」）。這種探針在立案當週就找不到生出它的那則
# 新聞，當然永遠找不到後續——下期回收只會看到「零命中」，然後把有事的線判成沒事。
# 2026-09-20 回溯量測：九期 150 個探針中 21% 立案當週即零命中；整條全滅的 3 條
# （W36 沙箱、W37 額度被偷／配額換軌）後來全數以「零命中」收場，其中配額換軌那條
# 實際有 5 則相關日報條目，是判錯。W31–W35 無一條全滅，零誤擋。
PROBE_LIVENESS_SINCE = "2026-W39"
# 兩種形狀都收：W41 起新立判準用 HTML 註解（讀者在 Obsidian／GitHub 看不到）；
# 舊形 `｜查證：` 仍會出現——回收表逐字沿用 W40 以前立案的判準。
PROBE_TAIL_RE = re.compile(r"(?:｜查證[：:]\s*(.+?)|<!--\s*查證[：:]\s*(.+?)\s*-->)\s*$")
# 探針分隔：全形頓號／逗號一律切；半角逗號只在不是「數字,數字」時切（「50,000」是一個關鍵字，2026-10-18）
PROBE_SEP_RE = re.compile(r"、|，|(?<!\d),|,(?!\d)")


def probe_keywords(cell: str) -> list[str]:
    """判準儲存格 → 查證關鍵字清單（無線索回空 list）。"""
    m = PROBE_TAIL_RE.search(cell)
    if not m:
        return []
    return [x.strip() for x in re.split(PROBE_SEP_RE, m.group(1) or m.group(2)) if x.strip()]
NEWS_DIR = REPO_ROOT / "news"


def _issue_window_text(issue_id: str, news_dir: Path) -> str | None:
    """該期 ISO 週（含前一日，週報常於週日寫、涵蓋上週六起）的日報全文；一份都沒有回 None。"""
    from datetime import date, timedelta
    m = re.match(r"(\d{4})-W(\d{2})$", issue_id)
    if not m:
        return None
    monday = date.fromisocalendar(int(m.group(1)), int(m.group(2)), 1)
    chunks = []
    for i in range(-1, 7):
        f = news_dir / f"{(monday + timedelta(days=i)).isoformat()}.md"
        if f.exists():
            chunks.append(f.read_text(encoding="utf-8-sig"))
    return "\n".join(chunks) if chunks else None


def check_probe_liveness(report: list[str], weekly_dir: Path = WEEKLY_DIR,
                         news_dir: Path = NEWS_DIR) -> bool:
    """新開預告的探針，在立案當週的日報至少要有一個命中——全滅即硬擋。"""
    files = sorted(weekly_dir.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md")) if weekly_dir.exists() else []
    files = [f for f in files if not _is_backfill(f)]
    if not files:
        return True
    curr = files[-1]
    if curr.stem < PROBE_LIVENESS_SINCE:
        return True  # 舊期已凍結，不回溯
    text = _issue_window_text(curr.stem, news_dir)
    if text is None:
        report.append(f"  ℹ️ {curr.stem}：找不到該週日報，探針活性略過（不當作通過的證據）")
        return True
    hay = text.lower()
    ok = True
    for row in _parse_table(curr.read_text(encoding="utf-8-sig"), FORECAST_HEADER_RE):
        if len(row) < 3:
            continue
        probes = probe_keywords(row[2])
        if not probes:
            continue  # 缺線索由 check() 另行硬擋
        if probes and not any(p.lower() in hay for p in probes):
            ok = False
            report.append(
                f"  ❌ {curr.stem}：探針在立案當週的日報全數零命中——「{_strip_bold(row[1])[:30]}」"
                f"（{'、'.join(probes)}）。連生出這條預告的新聞都找不到的探針，找不到後續；"
                "改用日報原文裡真的出現過的字串（產品名、issue 編號、機構名）"
            )
    if ok:
        report.append(f"  ✅ {curr.stem}：新開預告的探針在當週日報皆有命中")
    return ok


# ── 讀者面（W39 起生效，舊期凍結不回溯）：第三節以後不放編輯台的帳、新立判準不寫 wiki 頁名
READER_RULES_SINCE = "2026-W39"
DESK_WORDS_RE = re.compile(r"初版|同日更正|整期改版|改版一次|待查證|本刊 ?wiki|日報收錄|收錄的文章|來源數")
SECTION_THREE_RE = re.compile(r"^##\s*三、", re.MULTILINE)
# 2026-10-04：W36–W38 新立判準一再寫「→ 寫入 claude-code」「→ 升為 anthropic-business 風險表列」，
# 冷讀者對抗輪（10-03）判為全刊最大的內部語言外洩。英文 slug 形狀回溯 W30–W40 零誤擋。
DISPATCH_SINCE = "2026-W41"
SLUG_RE = re.compile(r"(?<![\w./-])[a-z][a-z0-9]*(?:-[a-z0-9]+)+(?![\w-])")


def check_reader_rules(report: list[str], weekly_dir: Path = WEEKLY_DIR) -> bool:
    ok = True
    files = sorted(weekly_dir.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md")) if weekly_dir.exists() else []
    for path in files:
        if path.stem < READER_RULES_SINCE:
            continue
        text = path.read_text(encoding="utf-8-sig")

        three = SECTION_THREE_RE.search(text)

        # 第三、四節與檔尾不放編輯台的帳
        # 判準欄是凍結的程式契約（columns.md「全篇通則」讀者語言的射程），不查
        tail = text[three.start():] if three else ""
        prose = [l for l in tail.splitlines() if not l.lstrip().startswith("|")]
        cells = [c for r in _parse_table(tail, RECAP_HEADER_RE) for c in (r[0], r[-1])]
        cells += [c for r in _parse_table(tail, FORECAST_HEADER_RE) for c in r[:2]]
        tail = "\n".join(prose + cells)
        hits = sorted(set(DESK_WORDS_RE.findall(tail)))
        if hits:
            ok = False
            report.append(
                f"  ❌ {path.stem}：第三節以後出現編輯台用語（{'、'.join(hits)}）——製作過程、"
                "收錄量與 wiki 維護指標記進 wiki/log.md，週報只寫讀者要的結果"
            )

        # 新立判準不寫派工指令與 wiki 頁名（W41 起；已立判準凍結不查）
        if path.stem >= DISPATCH_SINCE:
            for row in _parse_table(text, FORECAST_HEADER_RE):
                body = PROBE_TAIL_RE.sub("", row[2])
                slugs = sorted(set(SLUG_RE.findall(body))) + (["[[…]]"] if "[[" in body else [])
                if slugs:
                    ok = False
                    report.append(
                        f"  ❌ {path.stem}：新立判準寫了 wiki 頁名（{'、'.join(slugs)}）——「{_strip_bold(row[1])[:30]}」。"
                        "分支的「則」寫讀者會看到的結果（「本刊改寫自保建議」），不寫記到哪一頁"
                    )
    return ok


# ── 篇幅形狀（W41 起，舊期凍結不回溯）──────────────────────────────
# 2026-10-11：W41 第一版八項功能更新只寫進兩項，討論綜述卻有八條。四段裡沒有一段的題目是
# 「官方出了什麼」，功能只能靠搶到頭條進週報；其餘各段只有下限沒有上限，素材有多少就長多少。
SHAPE_SINCE = "2026-W41"
OFFICIAL_HEADING_RE = re.compile(r"^###\s*本週官方出了什麼\s*$", re.MULTILINE)
OFFICIAL_MAX = 6
ROUNDUP_MAX = 4
ACTIONS_MAX = 4
RECAP_RESULT_MAX = 80


def _h3_body(text: str, title: str) -> str | None:
    m = re.search(rf"^###\s*{re.escape(title)}[^\n]*\n(.*?)(?=^#{{2,3}}\s|\Z)", text, re.MULTILINE | re.DOTALL)
    return m.group(1) if m else None


def _bullets(body: str | None) -> int:
    return sum(1 for l in (body or "").splitlines() if l.startswith("- "))


def _visible(cell: str) -> str:
    cell = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell)
    return re.sub(r"[*`]", "", cell).strip()


def check_shape(report: list[str], weekly_dir: Path = WEEKLY_DIR) -> bool:
    ok = True
    files = sorted(weekly_dir.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md")) if weekly_dir.exists() else []
    for path in files:
        if path.stem < SHAPE_SINCE:
            continue
        text = path.read_text(encoding="utf-8-sig")
        if not OFFICIAL_HEADING_RE.search(text):
            ok = False
            report.append(
                f"  ❌ {path.stem}：缺 `### 本週官方出了什麼`——新功能與新產品的固定位置；"
                "沒有就寫一行「本週官方沒有出新東西」，不可整段省略"
            )
        for title, cap in (("本週官方出了什麼", OFFICIAL_MAX), ("討論綜述", ROUNDUP_MAX), ("本週要動的事", ACTIONS_MAX)):
            n = _bullets(_h3_body(text, title))
            if n > cap:
                ok = False
                report.append(f"  ❌ {path.stem}：「{title}」{n} 條，上限 {cap} 條——挑讀者會因此改做法的，其餘不寫")
        for row in _parse_table(text, RECAP_HEADER_RE):
            n = len(_visible(row[-1]))
            if n > RECAP_RESULT_MAX:
                ok = False
                report.append(
                    f"  ❌ {path.stem}：回收結果欄 {n} 字（上限 {RECAP_RESULT_MAX}）——「{_strip_bold(row[0])[:24]}」。"
                    "只寫還要不要盯與一句為什麼，查證過程不寫"
                )
    return ok


# ── 讀者把關（2026-12-22）──────────────────────────────────────────────
# W50、W51 連兩期頭條選錯，都是「主編自己選、自己寫、自己驗收」，文字規則每條都過。
# 這裡只查機械看得出來的四件事與冷讀紀錄在不在；選對沒有，由
# `.claude/skills/weekly-report/references/cold-read.md` 的兩關讀者判斷。
READER_GATE_SINCE = "2026-W51"   # 四項機械檢查
COLD_READ_SINCE = "2026-W52"     # 冷讀紀錄必備
REDIRECT_SINCE = "2026-W52"      # 轉址連結（W51 以前各期已凍結，日報原始資料就帶轉址）
COLD_READ_LOG = "cold-read.jsonl"
COLD_READ_MIN = 3
NO_ACTION_RE = re.compile(r"不用動|不用做任何|不需要做任何|不必做任何|什麼都不用做")
DEADLINE_RE = re.compile(r"\d{4}-\d{2}-\d{2}|\d{1,2}\s*月\s*\d{1,2}\s*日")
POINTER_RE = re.compile(r"見(?:「)?(頭條|本週官方出了什麼|討論綜述|本週要動的事|下週看什麼|本週數字|[^\s，。、（）「」與和]{2,6}?專文)")
POINTER_TARGETS = {
    "頭條": r"^##\s*一、頭條敘事", "本週官方出了什麼": r"^###\s*本週官方出了什麼", "討論綜述": r"^###\s*討論綜述",
    "本週要動的事": r"^###\s*本週要動的事", "下週看什麼": r"^##\s*三、下週看什麼", "本週數字": r"^##\s*四、本週數字",
}
REDIRECT_LINK_RE = re.compile(r"https?://news\.google\.com/[^\s)]+")
SUBJECT_TERM_RE = re.compile(r"`([^`]+)`|([A-Z][A-Za-z0-9.]+(?: [A-Z0-9][A-Za-z0-9.]*)+)")


def _section_one(text: str) -> str:
    m = re.search(r"^##\s*一、頭條敘事[^\n]*\n(.*?)(?=^##\s|\Z)", text, re.MULTILINE | re.DOTALL)
    return m.group(1) if m else ""


def check_reader_gate(report: list[str], weekly_dir: Path = WEEKLY_DIR) -> bool:
    ok = True
    files = sorted(weekly_dir.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md")) if weekly_dir.exists() else []
    for path in files:
        if path.stem < READER_GATE_SINCE or _is_backfill(path):
            continue
        text = path.read_text(encoding="utf-8-sig")
        m3 = SECTION_THREE_RE.search(text)
        body = text[: m3.start()] if m3 else text
        # 1. 頭條說不用動，要動的事卻有期限
        said = NO_ACTION_RE.search(_section_one(text))
        dated = [l for l in (_h3_body(text, "本週要動的事") or "").splitlines()
                 if l.startswith("- ") and DEADLINE_RE.search(l) and not NO_ACTION_RE.search(l)]
        if said and dated:
            ok = False
            report.append(
                f"  ❌ {path.stem}：頭條寫「{said.group(0)}」，「本週要動的事」卻有 {len(dated)} 條帶期限——"
                f"「{_visible(dated[0])[:30]}…」。有期限、讀者要動手的事優先當頭條，或頭條收尾改成指向它"
            )
        # 2. 「見某節」要指得到
        for name in sorted(set(POINTER_RE.findall(text))):
            if name in POINTER_TARGETS:
                hit = re.search(POINTER_TARGETS[name], text, re.MULTILINE)
            else:
                hit = re.search(rf"^####\s*{re.escape(name[:-2])}｜", text, re.MULTILINE)
            if not hit:
                ok = False
                report.append(f"  ❌ {path.stem}：文中寫「見{name}」，但這一期沒有這一節——讀者翻不到")
        # 3. 預告表的主角要在前兩節出現過
        for row in _parse_table(text, FORECAST_HEADER_RE):
            if len(row) < 2:
                continue
            terms = [a or b for a, b in SUBJECT_TERM_RE.findall(row[1])]
            if terms and not any(t in body for t in terms):
                ok = False
                report.append(
                    f"  ❌ {path.stem}：預告「{_visible(row[1])[:24]}…」提到的 {'、'.join(terms[:3])} 在前兩節沒出現過——"
                    "讀者第一次看到它就是在預告表裡。先在正文交代，或不開這條"
                )
        # 4. 轉址連結
        for url in (REDIRECT_LINK_RE.findall(text) if path.stem >= REDIRECT_SINCE else []):
            ok = False
            report.append(f"  ❌ {path.stem}：連結是 Google News 轉址（{url[:60]}…）——換成原文網址，查不到原文就不引這一則")
    return check_cold_read(report, weekly_dir) and ok


LENGTH_SINCE = "2026-W52"
BODY_MAX = 3600  # 第一、二節合計可見字；「全文五分鐘讀完」（W51 這兩節 3,710 字，全文 5,198 字）


def check_length(report: list[str], weekly_dir: Path = WEEKLY_DIR) -> bool:
    ok = True
    files = sorted(weekly_dir.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md")) if weekly_dir.exists() else []
    for path in files:
        if path.stem < LENGTH_SINCE or _is_backfill(path):
            continue
        text = path.read_text(encoding="utf-8-sig")
        m1, m3 = HEADLINE_DECK_RE.search(text), SECTION_THREE_RE.search(text)
        body = text[m1.end() if m1 else 0: m3.start() if m3 else len(text)]
        body = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL)
        body = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", body)
        n = len(re.sub(r"[\s|*`#-]", "", body))
        if n > BODY_MAX:
            ok = False
            report.append(f"  ❌ {path.stem}：第一、二節合計 {n} 字（上限 {BODY_MAX}）——砍掉讀者不會因此改做法的條目，不是把每條都縮一點")
    return ok


def check_cold_read(report: list[str], weekly_dir: Path = WEEKLY_DIR) -> bool:
    """每期（W52 起）要有一筆讀者把關紀錄；紀錄自相矛盾也擋。沒過關但照實寫了不擋，印警告。"""
    import json
    ok = True
    records: dict[str, dict] = {}
    log = weekly_dir / COLD_READ_LOG
    if log.exists():
        for n, line in enumerate(log.read_text(encoding="utf-8-sig").splitlines(), 1):
            if not line.strip():
                continue
            try:
                rec = json.loads(line)
                records[rec["issue"]] = rec
            except (ValueError, KeyError, TypeError):
                ok = False
                report.append(f"  ❌ {COLD_READ_LOG} 第 {n} 行讀不出來（要是一行一個 JSON、帶 issue）")
    files = sorted(weekly_dir.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md")) if weekly_dir.exists() else []
    for path in files:
        if _is_backfill(path):
            continue
        rec = records.get(path.stem)
        if rec is None:
            if path.stem >= COLD_READ_SINCE:
                ok = False
                report.append(
                    f"  ❌ {path.stem}：`weekly/{COLD_READ_LOG}` 沒有這一期的讀者把關紀錄——"
                    "照 `.claude/skills/weekly-report/references/cold-read.md` 跑頭條盲選與出刊前冷讀"
                )
            continue
        pick = rec.get("headline_pick")
        if pick is None and path.stem >= COLD_READ_SINCE:
            ok = False
            report.append(f"  ❌ {path.stem}：讀者把關紀錄缺 headline_pick（頭條盲選沒做）")
        if pick:
            if len(pick.get("candidates") or []) < 3:
                ok = False
                report.append(f"  ❌ {path.stem}：頭條盲選的候選不到 3 個")
            if pick.get("reader_pick") != pick.get("editor_pick") and not (pick.get("override_reason") or "").strip():
                ok = False
                report.append(f"  ❌ {path.stem}：讀者選的頭條與主編用的不同，卻沒寫 override_reason")
        rounds = rec.get("rounds") or []
        if not rounds:
            ok = False
            report.append(f"  ❌ {path.stem}：讀者把關紀錄沒有任何一輪出刊前冷讀")
            continue
        last = rounds[-1]
        try:
            passed = (int(last.get("opening", 0)) >= COLD_READ_MIN and int(last.get("worth", 0)) >= COLD_READ_MIN
                      and not (last.get("better_headline") or "").strip())
        except (TypeError, ValueError):
            passed = False
        if bool(rec.get("passed")) and not passed:
            ok = False
            report.append(
                f"  ❌ {path.stem}：紀錄寫 passed，但最後一輪開頭 {last.get('opening')} 分、值不值 {last.get('worth')} 分、"
                f"讀者認為更該當頭條的是「{last.get('better_headline') or '無'}」——過關要兩項都 ≥{COLD_READ_MIN} 且讀者沒有另指頭條"
            )
        elif not rec.get("passed"):
            if not (rec.get("unresolved") or "").strip():
                ok = False
                report.append(f"  ❌ {path.stem}：讀者把關沒過，卻沒寫 unresolved（還沒解決的是什麼）")
            else:
                report.append(f"  ⚠ {path.stem}：讀者把關 {len(rounds)} 輪後仍沒過——{rec['unresolved'][:60]}")
        else:
            report.append(f"  ✅ {path.stem}：讀者把關 {len(rounds)} 輪過關（開頭 {last.get('opening')}、值不值 {last.get('worth')}）")
    return ok


# ── 說「沒查到」之前，wiki 有沒有 ─────────────────────────────────────────────
# 週報寫「只讀到標題／沒查到／細節不明」時，同一則報導或同一個 CVE 常常已經在 wiki 某頁
# 查證過了（W51 資安段兩則報導寫「只讀到標題」）。寫稿的人不會每次記得去翻，所以由程式比：
# 這類句子所在的段落，到該句為止引過的連結與 CVE 編號，只要 wiki 讀者頁裡有，就提示頁名。
# 只提示、不擋：wiki 有那個連結不代表有讀者要的細節，要不要改寫由主編讀過那頁再決定。
UNVERIFIED_SINCE = "2026-W52"
UNVERIFIED_RE = re.compile(r"只讀到標題|只依標題|只有標題|沒查到|查不到|細節不明|原文未能開啟|原文未取")
MD_LINK_URL_RE = re.compile(r"\]\((https?://[^\s()]+(?:\([^\s()]*\))?[^\s()]*)\)")
CVE_RE = re.compile(r"CVE-\d{4}-\d{4,}")
WIKI_DIR = REPO_ROOT / "wiki"
ATTRIBUTION = REPO_ROOT / "data" / "source_attribution.jsonl"
WIKI_NON_READER = {"log.md", "index.md", "CLAUDE.md", "metrics.md", "reader-notes.md"}


def _wiki_pages(wiki_dir: Path) -> list[tuple[str, str, str]]:
    """[(相對路徑, 頁名, 全文)]；頁名取 H1，沒有就用檔名。"""
    out = []
    for f in sorted(wiki_dir.rglob("*.md")) if wiki_dir.exists() else []:
        if f.name in WIKI_NON_READER or "_views" in f.parts:
            continue
        text = f.read_text(encoding="utf-8-sig")
        m = re.search(r"^#\s+(.+?)\s*$", text, re.MULTILINE)
        out.append((f.relative_to(wiki_dir).as_posix(), m.group(1) if m else f.stem, text))
    return out


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def _url_slug(url: str) -> str:
    """原文網址最後一段路徑的標題 slug；太短（不到四個詞）不拿來比，免得撞名。"""
    tail = re.sub(r"\.(?:html?|md)$", "", url.split("?")[0].rstrip("/").rsplit("/", 1)[-1])
    slug = _slug(tail)
    return slug if slug.count("-") >= 3 and len(slug) >= 20 else ""


def _ledger_titles(ledger: Path) -> list[tuple[str, str]]:
    """歸因帳本 → [(標題 slug, 頁路徑)]。日報的連結多是 Google News 轉址，週報引的是原文網址，
    兩邊網址對不上；原文網址的路徑通常就是標題，所以拿標題比。"""
    import json
    out = []
    for line in ledger.read_text(encoding="utf-8").splitlines() if ledger.exists() else []:
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        if rec.get("item_title") and rec.get("page"):
            out.append((_slug(rec["item_title"]), rec["page"]))
    return out


def unverified_refs(text: str) -> list[tuple[str, str]]:
    """[(觸發字眼, 連結或 CVE 編號)]：每個帶觸發字眼的段落裡，到該句句尾為止出現過的連結與 CVE。"""
    out: list[tuple[str, str]] = []
    for line in re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL).splitlines():
        for m in UNVERIFIED_RE.finditer(line):
            end = line.find("。", m.end())
            scope = line[: end if end != -1 else len(line)]
            for ref in MD_LINK_URL_RE.findall(scope) + CVE_RE.findall(scope):
                if (m.group(0), ref) not in out:
                    out.append((m.group(0), ref))
    return out


def check_unverified_claims(report: list[str], weekly_dir: Path = WEEKLY_DIR, wiki_dir: Path = WIKI_DIR,
                            ledger: Path = ATTRIBUTION) -> bool:
    """警告級，永遠回 True。兩種命中：連結或 CVE 編號就寫在某頁正文；或歸因帳本記著同標題的報導收進了某頁。"""
    files = sorted(weekly_dir.glob("[0-9][0-9][0-9][0-9]-W[0-9][0-9].md")) if weekly_dir.exists() else []
    pages: list[tuple[str, str, str]] | None = None
    titles: list[tuple[str, str]] = []
    for path in files:
        if path.stem < UNVERIFIED_SINCE:
            continue
        seen: set[tuple[str, str]] = set()
        for phrase, ref in unverified_refs(path.read_text(encoding="utf-8-sig")):
            if pages is None:
                pages = _wiki_pages(wiki_dir)
                titles = _ledger_titles(ledger)
            needle, slug = ref.rstrip("/"), _url_slug(ref) if ref.startswith("http") else ""
            filed = {page + ".md" for title, page in titles if slug and slug in title}
            for rel, name, body in pages:
                if (needle in body or rel in filed) and (ref, rel) not in seen:
                    seen.add((ref, rel))
                    report.append(
                        f"  ⚠ {path.stem}：寫「{phrase}」的那段引了 {ref[:70]}，wiki 已有：{name}（wiki/{rel}）——"
                        "先讀那頁，有細節就寫進去"
                    )
    return True


def main() -> int:
    report: list[str] = []
    ok = check(report)
    ok = check_backfill(report) and ok
    ok = check_weekly_numbers(report) and ok
    ok = check_deepdive(report) and ok
    ok = check_headline(report) and ok
    ok = check_probe_liveness(report) and ok
    ok = check_reader_rules(report) and ok
    ok = check_shape(report) and ok
    ok = check_reader_gate(report) and ok
    ok = check_length(report) and ok
    check_unverified_claims(report)
    out = _stdout()
    print("# check_weekly_ledger.py 報告\n", file=out)
    print("\n".join(report) if report else "  （無週報）", file=out)
    print(file=out)
    print("狀態：" + ("✅ 週報帳本一致" if ok else "❌ 週報帳本有缺口"), file=out)
    out.flush()
    return 0 if ok else 1


if __name__ == "__main__":
    from console_safe import make_console_safe  # 同目錄；Windows cp950 印 emoji 不可當掉
    make_console_safe()
    sys.exit(main())
