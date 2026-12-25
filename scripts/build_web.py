#!/usr/bin/env python3
"""
build_web.py — converts wiki/*.md + news/*.md → web_reader/data/data.js

Usage:
    python scripts/build_web.py

Output:
    web_reader/data/data.js   (window.WIKI_DATA + window.DIGEST_ALL)
"""

import json
import re
import sys
import time
from pathlib import Path

# 共用主控台編碼防護（原本定義在本檔；抽出後各腳本共用，行為不變）。測試以 spec_from_file_location
# 載入本檔時 scripts/ 不在 sys.path，所以先補。
sys.path.insert(0, str(Path(__file__).resolve().parent))
from console_safe import make_console_safe  # noqa: E402

ROOT = Path(__file__).parent.parent
WIKI_DIR      = ROOT / "wiki"
WIKI_ENTITIES = ROOT / "wiki" / "entities"
WIKI_TOPICS   = ROOT / "wiki" / "topics"
WIKI_RADAR    = ROOT / "wiki" / "feature-radar.md"
READER_TAGS   = ROOT / "data" / "reader-tags.json"
NEWS_DIR      = ROOT / "news"
# daily/ = 讀者版日報（2026-09-12 改版「乙」）。news/ 降為原料層，照產照存；
# 讀者版日期只有它的 📌 今日聚焦與 ⭐ 重點話題仍上站（乙-2，app.js readerNewsTopHtml），其餘新聞區塊不畫。
DAILY_DIR     = ROOT / "daily"
WEEKLY_DIR    = ROOT / "weekly"
OUT_JS           = ROOT / "web_reader" / "data" / "data.js"
OUT_WIKI_DIR     = ROOT / "web_reader" / "data" / "wiki"
OUT_DIGEST_DIR   = ROOT / "web_reader" / "data" / "digest"
OUT_WEEKLY_DIR   = ROOT / "web_reader" / "data" / "weekly"
OUT_SEARCH_INDEX = ROOT / "web_reader" / "data" / "search-index.json"

# ── Markdown 讀取（統一剝除 YAML frontmatter）──────────────────────────────

FRONTMATTER_RE = re.compile(r"\A---\r?\n.*?\r?\n---\r?\n", re.DOTALL)

# Obsidian 註解 `%% … %%`（單行與跨行皆吃）——維運備忘的家，見
# `.claude/reporter-rules/shared.md`「維運備忘的家」。非貪婪，且不跨越
# 另一組 `%%`（否則兩則相鄰備忘之間的正文會被一起吞掉）。
OBSIDIAN_COMMENT_RE = re.compile(r"%%(?:(?!%%).)*?%%", re.DOTALL)
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)


def strip_editorial_comments(md: str) -> str:
    """剝除註解區塊，讓維運備忘有地方寫而不外洩給讀者。

    2026-09-05：內部維運用語外洩是冷讀者兩輪都抓到的全站病，而有些備忘本來就
    刪不掉（「這張表為什麼只留 12 列」「這節不回訪、到期日是哪天」）。給它們一個
    家的前提，是那個家真的不會上站——本函式即該保證，故放在 `read_md()` 這唯一
    的讀檔漏斗裡，`markdown` 欄位、`search-index.json`、日報 digest 一次全涵蓋。

    只留一行空白（不留空字串接空字串），避免剝除後把上下兩段黏成同一段。
    """
    md = OBSIDIAN_COMMENT_RE.sub("", md)
    md = HTML_COMMENT_RE.sub("", md)
    # 整行只剩空白的殘骸清掉，但保留段落分隔
    md = re.sub(r"^[ \t]+$", "", md, flags=re.MULTILINE)
    return re.sub(r"\n{4,}", "\n\n\n", md)


def read_md(f: Path) -> str:
    """讀 markdown 並剝掉檔頭 YAML frontmatter 與編輯備忘註解。

    wiki 頁面的 frontmatter 由 scripts/gen_wiki_frontmatter.py 生成，是給 Obsidian
    Bases 查詢用的機器投影，**不是給讀者看的內容**。若不在此剝除，下游 md_to_text()
    的 `^---+$` 規則只會抹掉兩條分隔線、把 `type: model` 這類欄位留在正文裡，直接
    外洩到網站頁面與搜尋索引。

    對沒有 frontmatter 的檔案（news/、weekly/、以及尚未生成的頁面）為 no-op。
    """
    raw = FRONTMATTER_RE.sub("", f.read_text(encoding="utf-8-sig"), count=1)
    return strip_editorial_comments(raw)


# ── Markdown → plain text (for search index) ────────────────────────────────

def strip_markdown_to_text(md: str) -> str:
    """Strip markdown syntax to plain searchable text."""
    text = md
    # Remove fenced code blocks (keep content — useful for command search)
    text = re.sub(r'```\w*\n?', '', text)
    # Remove inline code backticks (keep text)
    text = re.sub(r'`([^`\n]+)`', r'\1', text)
    # Remove heading markers
    text = re.sub(r'^#{1,6}\s+', '', text, flags=re.MULTILINE)
    # Remove bold/italic markers (keep text)
    text = re.sub(r'\*{1,3}([^*\n]+)\*{1,3}', r'\1', text)
    # Remove wiki links [[page]] or [[page|label]] → keep label or page name
    text = re.sub(r'\[\[(?:[^\]|]+\|)?([^\]]+)\]\]', r'\1', text)
    # Remove markdown links [text](url) → keep text
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    # Remove table separator rows
    text = re.sub(r'^\|[-:| ]+\|$', '', text, flags=re.MULTILINE)
    # Replace table pipes with space
    text = re.sub(r'\|', ' ', text)
    # Remove horizontal rules
    text = re.sub(r'^---+$', '', text, flags=re.MULTILINE)
    # Collapse whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'[ \t]{2,}', ' ', text)
    return text.strip()


# ── Status → CSS pill class ──────────────────────────────────────────────────

STATUS_MAP = {
    "active":      "active",
    "ongoing":     "active",
    "beta":        "info",
    "monitoring":  "warn",
    "deprecated":  "danger",
    "acquired":    "gray",
    "resolved":    "gray",
}


def pill_class(status: str) -> str:
    # 只取「（」之前的主值再匹配，忽略括號內的補充說明
    s = re.split(r"[（(]", status.strip())[0].strip().lower()
    return STATUS_MAP.get(s, "gray")


# ── Wiki page parser ─────────────────────────────────────────────────────────

META_RE = {
    "entityType": re.compile(r"\*\*類型[：:]\*\*\s*(.+)"),
    "type":       re.compile(r"\*\*類型[：:]\*\*\s*(.+)"),
    "status":     re.compile(r"\*\*狀態[：:]\*\*\s*(.+)"),
    "domain":     re.compile(r"\*\*領域[：:]\*\*\s*(.+)"),
    "firstSeen":  re.compile(r"\*\*首次出現[：:]\*\*\s*(.+)"),
    "startDate":  re.compile(r"\*\*開始日期[：:]\*\*\s*(.+)"),
    "lastUpdated":    re.compile(r"\*\*最後更新[：:]\*\*\s*(.+)"),
    "lastNewsUpdate": re.compile(r"\*\*最後新聞更新[：:]\*\*\s*(.+)"),
    "updateFreq":     re.compile(r"\*\*更新頻率[：:]\*\*\s*(.+)"),
    "parent":         re.compile(r"\*\*上層[：:]\*\*\s*\[\[([^\]|#]+)\]\]"),  # 子故事階層（2026-09-03）
    # 🛠️ 頁在產品對照表裡的角色（2026-10-23）：產品／功能／專用版／方案／追蹤頁＋括號補充。
    # 規則見 .claude/reporter-rules/page-templates.md「對照角色欄位」；追蹤頁區由它機械算出
    "matrixRole":     re.compile(r"\*\*對照角色[：:]\*\*\s*(.+)"),
    # 人物頁標頭四欄（只對 類型＝person 有意義；其他頁型 parse_wiki 會把這四個 key 移除、輸出端不帶）
    "identity":     re.compile(r"\*\*身分[：:]\*\*\s*(.+)"),
    "anthropicRel": re.compile(r"\*\*與 ?Anthropic[：:]\*\*\s*(.+)"),
    "func":         re.compile(r"\*\*職能[：:]\*\*\s*(.+)"),
    "why":          re.compile(r"\*\*為何追蹤[：:]\*\*\s*(.+)"),
}

# 與 scripts/gen_wiki_frontmatter.py 的 STALENESS_EXEMPT_RE 同字（.claude/review-registry.json 有登記）
STALENESS_EXEMPT_RE = re.compile(r"^\*\*新鮮度豁免[：:]\*\*\s*(\S.*?)\s*$", re.MULTILINE)

PERSON_FIELDS = ("identity", "anthropicRel", "func", "why")

# 人物頁列舉（字面值契約）。不在內 → null＋WARN，不 fail build
VALID_ANTHROPIC_RELS = ("創辦團隊", "治理", "現任", "前員工", "投資人", "同業", "外部觀察者")
VALID_PERSON_FUNCS = ("經營者", "研究者", "工程產品", "政策治理", "投資人", "評論媒體", "其他")

_IDENTITY_CUT_RE = re.compile(r"[，；。（(]|\s*↳")
_INDEX_ROW_RE = re.compile(r"^\|\s*\[\[(?:[^\]|]*/)?([^\]|/]+)\]\]\s*\|(.*)\|\s*$")

SUMMARY_HEADERS = ["## 現況", "## 摘要"]

# 六個標準領域值（見 .claude/reporter-rules/page-templates.md「命名與分類規則」）
# 💻 開發實務＝開發實務記者認領的頁（coding-workflow-guide，2026-10-04 起；手冊 10-04 移交後領域欄跟著改，
# 否則它同時出現在「工具/功能」與「開發實務」兩個分頁）
VALID_DOMAINS = {"🤖 模型", "🛠️ 工具/功能", "👤 人物", "💼 商業", "🏛️ 政策/安全", "🌐 社群", "💻 開發實務"}


def readable_inline(text: str) -> str:
    """把 wikilink / markdown link 轉為可讀文字，供列表 snippet 使用。

    直接刪除 [[...]] 會留下「本頁從 的具體模式中」這種懸空斷句（2026-07-28
    讀者 review 高影響項），故一律以顯示文字取代：
    [[a|b]] → b；[[topics/x]] → x（取末段）；[text](url) → text。
    """
    text = re.sub(r'\[\[([^\]|]+)\|([^\]]+)\]\]', r'\2', text)
    text = re.sub(r'\[\[([^\]]+)\]\]', lambda m: m.group(1).split('/')[-1], text)
    text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
    return text


def identity_from_index_desc(desc: str) -> str:
    """index.md 描述欄 → 人物身分句：去 wikilink 語法後，在第一個 ，；。（( 之前切
    （另在「↳ 子故事」前切，那是階層註記不是身分）。"""
    text = readable_inline(desc or "").strip()
    return _IDENTITY_CUT_RE.split(text, maxsplit=1)[0].strip()


_INDEX_DESC_CACHE: dict | None = None


def index_descriptions() -> dict:
    """slug → wiki/index.md 該列描述欄（第五欄；描述內若含 | 則併回）。"""
    global _INDEX_DESC_CACHE
    if _INDEX_DESC_CACHE is None:
        out: dict[str, str] = {}
        try:
            for line in (WIKI_DIR / "index.md").read_text(encoding="utf-8-sig").splitlines():
                m = _INDEX_ROW_RE.match(line.rstrip("\r"))
                if not m:
                    continue
                cells = [c.strip() for c in m.group(2).split("|")]
                if len(cells) >= 4:
                    out.setdefault(m.group(1), "|".join(cells[3:]).strip())
        except OSError:
            pass
        _INDEX_DESC_CACHE = out
    return _INDEX_DESC_CACHE


# 頁頂 callout 的標籤列：`> **標籤**（…日期…）後文`。日期寫法不只一種（「2026-06-30 報導」
# 「事件 2026-09-29｜建頁 2026-10-01」「官方頁 2026-10-11 查證」），所以括號整段收進來再找日期。
_CALLOUT_LABEL_RE = re.compile(r"^\*\*([^*\n]+?)\*\*\s*[（(]([^）)\n]*)[）)]\s*(.*)$")
_ISO_DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
# 只說「這是動態」、本身沒有內容的標籤 → 略過標籤，取內文
_CALLOUT_GENERIC_RE = re.compile(
    r"^(?:最新|今日|近日|近期|最近|本日|本週)[^，：；。]{0,8}(?:動態|報導|表態|判讀|變動|異動|觀察|重點|衝擊|沉澱|更新)$|^官方補了沒更新$|^子線更新$")
# 頁面自我介紹（快照日、封存日）不是動態 → 整個 callout 不採用
_CALLOUT_INTRO_RE = re.compile(r"^(?:本頁|這頁)(?:是什麼|在回答什麼)|^原始條目封存")
_CALLOUT_LABEL_ENOUGH = 28   # 標籤長到這個顯示寬度（中文算 2、英數算 1），本身就是一句話


def _display_width(text: str) -> int:
    return sum(1 if ord(ch) < 0x2E80 else 2 for ch in text)


def top_callout(raw: str) -> dict | None:
    """頁頂（第一個 `## ` 之前）日期最新的 callout → {"date","label","lines"}；沒有就 None。

    同一個引用區塊裡可能疊好幾則（免責聲明＋最新判讀），所以以標籤列切段，不以空行切段。
    """
    found: list[dict] = []
    cur: dict | None = None
    for line in re.split(r"^## ", raw, maxsplit=1, flags=re.M)[0].splitlines():
        s = line.strip()
        if not s.startswith(">"):
            cur = None
            continue
        body = s.lstrip("> ").strip()
        m = _CALLOUT_LABEL_RE.match(body)
        dates = _ISO_DATE_RE.findall(m.group(2)) if m else []
        if dates:
            cur = {"date": max(dates), "label": m.group(1).strip(), "lines": []}
            found.append(cur)
            body = m.group(3).lstrip("：:｜ ").strip()
        elif re.match(r"^\*\*[^*]+\*\*$", body):   # 沒日期的標籤列：換段，內容不算前一則的
            cur = None
        if cur is not None and body:
            cur["lines"].append(body)
    found = [c for c in found if not _CALLOUT_INTRO_RE.match(c["label"])]
    return max(found, key=lambda c: c["date"]) if found else None   # 同日取最上面那則


def _first_sentence(text: str) -> str:
    """第一個句號（不在括號或引號裡的）之前；沒有句號就整段。"""
    depth = 0
    for i, ch in enumerate(text):
        if ch in "（(「『":
            depth += 1
        elif ch in "）)」』":
            depth = max(0, depth - 1)
        elif ch == "。" and depth == 0 and i:
            return text[:i]
    return text


def _is_bare_label(text: str) -> bool:
    """「版本：」這種只剩標籤的空殼。"""
    return not text.strip("：:｜| ") or bool(re.fullmatch(r"[^：:。]{1,16}[：:]", text))


def latest_headline(raw: str) -> str:
    return headline_and_date(raw)[0]


def headline_and_date(raw: str) -> tuple[str, str]:
    """→（頁面的「最新一句」, 那一句的日期）。日期只在句子取自頁頂 callout 時有，其餘回空字串。

    頁面的「最新一句」：頁頂有帶日期的 callout 就用它，沒有才往時序、現況找。

    2026-12-25 根因：原本從不看 callout，直接取歷史記錄／時序／現況的第一條——時序是
    子標題分組或表格時抓到的是舊條目，列表卻配上「最後新聞更新」的日期，變成舊聞配新日期。
    """
    def clean_line(ls: str) -> str:
        text = re.sub(r'^-\s*', '', ls)           # strip leading "- "
        text = re.sub(r'^\*{0,2}\d{4}-\d{2}-\d{2}\*{0,2}\s*.?\s*', '', text)  # strip date (bold or plain) + any colon
        text = re.sub(r'^\*\*\[[^\]]*\]\*\*\s*', '', text)       # strip **[tag]**
        text = re.sub(r'\*{1,3}([^*\n]+)\*{1,3}', r'\1', text)  # strip bold/italic
        # 懸置標記的機器括號（⟨Q-nn⟩、「（標 …｜查 …｜複 …）」）是給掃描器與記者看的，
        # 卡片與列表只留「待查證」＋題目（正文另由 app.js collapsePendingMeta 摺疊）
        text = re.sub(r'⟨Q-\d+⟩\s*', '', text)
        text = re.sub(r'（標 [^）]*）[｜:：]?\s*', ' ', text)
        text = re.sub(r'\s*\[\[#([^\]|]+)\]\]', r'「\1」', text)             # 本頁錨點 → 節名
        text = re.sub(r'\[\[([^\]|#]+)#[^\]|]+\]\]', r'[[\1]]', text)     # 別頁錨點 → 只留頁
        text = readable_inline(text).replace('`', '')
        text = re.sub(r'\s{2,}', ' ', text).strip()
        return '' if _is_bare_label(text) else text[:160]

    callout = top_callout(raw)
    if callout:
        label = clean_line(callout["label"])
        first = next((t for t in (clean_line(_first_sentence(l)) for l in callout["lines"]) if t), "")
        if _CALLOUT_GENERIC_RE.match(callout["label"]):
            result = first
        elif _display_width(label) >= _CALLOUT_LABEL_ENOUGH or not first:
            result = label
        elif first.split("：", 1)[0] in label:   # 內文條列自己的標籤已含在大標籤裡，不疊兩層
            result = first
        else:
            result = f"{label}：{first}"
        if result:
            return result[:160], callout["date"]

    # Pattern 1: ## 歷史記錄 — "- YYYY-MM-DD：text"
    hist_m = re.search(r'##\s*歷史記錄\s*\n([\s\S]*?)(?:\n##|\n---|\Z)', raw)
    if hist_m:
        for line in hist_m.group(1).splitlines():
            ls = line.strip()
            if ls.startswith('- '):
                result = clean_line(ls)
                if result:
                    return result, ""
    # Pattern 2: ## 時序 — "### YYYY-MM-DD\n- **[tag] description**"
    time_m = re.search(r'##\s*時序\s*\n([\s\S]*?)(?:\n##|\Z)', raw)
    if time_m:
        for line in time_m.group(1).splitlines():
            ls = line.strip()
            if ls.startswith('- '):
                result = clean_line(ls)
                if result:
                    return result, ""
    # Pattern 3: ## 歷史記錄 table — "| YYYY-MM-DD | description |"
    hist_table_m = re.search(r'##\s*歷史記錄\s*\n([\s\S]*?)(?:\n##|\Z)', raw)
    if hist_table_m:
        for line in hist_table_m.group(1).splitlines():
            ls = line.strip()
            if not ls.startswith('|') or '|---' in ls or '日期' in ls:
                continue
            cols = [c.strip() for c in ls.strip('|').split('|')]
            if len(cols) >= 2 and re.match(r'\d{4}-\d{2}-\d{2}', cols[0]):
                text = re.sub(r'\*{1,3}([^*\n]+)\*{1,3}', r'\1', cols[1]).strip()
                text = readable_inline(text).strip()
                if not _is_bare_label(text):
                    return text[:160], ""
    # Pattern 4: ## 現況 — first non-empty content line (strip bold markers)
    summary_m = re.search(r'##\s*(?:現況|摘要)\s*\n([\s\S]*?)(?:\n##|\Z)', raw)
    if summary_m:
        for line in summary_m.group(1).splitlines():
            ls = line.strip()
            if not ls or ls.startswith('#') or ls.startswith('---') or ls.startswith('|'):
                continue
            text = re.sub(r'\*{1,3}([^*\n]+)\*{1,3}', r'\1', ls).strip()
            text = readable_inline(text).strip()
            if not _is_bare_label(text):
                return text[:160], ""
    return '', ""


def _fallback_summary_lines(raw: str) -> list[str]:
    """`## 現況`／`## 摘要` 都不在時的後備摘要來源。

    先取頂部 delta-first callout（`>` 引用區塊，格式規則要求 ongoing/monitoring 頁必備），
    取不到再退到第一段正文。兩者皆跳過標頭欄位、分隔線、標題、表格與程式碼區塊。
    """
    lines = raw.splitlines()
    callout: list[str] = []
    prose: list[str] = []
    in_code = False

    for line in lines:
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s:
            # callout 收完就停：只要第一個引用區塊，不把後面的也吃進來
            if callout:
                break
            continue
        if s.startswith("#") or s.startswith("---") or s.startswith("|"):
            continue
        if re.match(r"\*\*[^*]+：\*\*", s):        # 標頭欄位（**狀態：** …）
            continue
        if s.startswith(">"):
            body = s.lstrip("> ").strip()
            # callout 首行是標籤（**最新動態**（2026-08-08）），內容在第二行起——標籤進了卡片
            # 只會佔掉 160 字裡的前 20 字卻不說明任何事
            if re.fullmatch(r"\*\*[^*]+\*\*(?:（[^）]*）|\([^)]*\))?", body):
                continue
            if body and not body.startswith("-"):
                callout.append(re.sub(r"\*{1,3}([^*\n]+)\*{1,3}", r"\1", body))
            continue
        if callout:
            break
        prose.append(s)
        if len(" ".join(prose)) >= 160:
            break

    return callout or prose



def safe_console(text: str) -> str:
    """把主控台編不出來的字元換掉。Windows 預設 cp950，訊息裡只要有 emoji 就會
    在 print 當下再拋一次例外，把原本的錯誤訊息整個蓋掉——2026-08-08 的頁面消失事故
    就是這樣變得無從診斷的。"""
    enc = (sys.stdout.encoding or "utf-8")
    return text.encode(enc, errors="replace").decode(enc, errors="replace")

def strip_llm_sections(md: str) -> str:
    """Remove any H2 section whose title contains '給 LLM' (and everything after it)."""
    return re.sub(r'\n## [^\n]*給 LLM[^\n]*\n[\s\S]*', '', md)


# ── Internal wikilink dead-link check ───────────────────────────────────────

WIKILINK_RE = re.compile(r'\[\[([^\]|#]+?)(?:\\?#[^\]|]*)?(?:\\?\|[^\]]*)?\]\]')


def _clean_wikilink_target(raw_target: str) -> str:
    """Strip a trailing markdown-table escape backslash, e.g. 'entities/foo\\' → 'entities/foo'."""
    return raw_target.rstrip('\\').strip()


ANCHORED_WIKILINK_RE = re.compile(r'\[\[([^\]|#]+?)\\?#([^\]|]+?)(?:\\?\|[^\]]*)?\]\]')

HEADING_RE = re.compile(r'^#{2,4}\s+(.+?)\s*$', flags=re.MULTILINE)


def _page_file(target: str) -> Path | None:
    """Resolve a wikilink target (with or without directory prefix) to its .md file."""
    target = target.strip()
    candidates = [
        WIKI_DIR / f"{target}.md",
        WIKI_ENTITIES / f"{target}.md",
        WIKI_TOPICS / f"{target}.md",
    ]
    for c in candidates:
        if c.exists():
            return c
    return None


def _headings_of(target: str) -> set[str] | None:
    """所有 h2–h4 標題文字（去掉粗體標記），查無頁面回傳 None。"""
    f = _page_file(target)
    if f is None:
        return None
    try:
        raw = read_md(f)
    except Exception:
        return None
    return {re.sub(r'\*{1,3}([^*]+)\*{1,3}', r'\1', h).strip() for h in HEADING_RE.findall(raw)}


def _rel(f: Path) -> str:
    """WARN 訊息用的相對路徑。測試會把 ROOT 換成 tmp 目錄而 WEEKLY_DIR／DAILY_DIR
    仍指真實目錄，此時 relative_to 會拋——一支只負責印 WARN 的路徑不該弄死建置。"""
    try:
        return str(f.relative_to(ROOT))
    except ValueError:
        return str(f)


def check_wikilink_anchors(all_md_files: list[Path]) -> int:
    """[[頁面#錨點]] 的錨點必須真的是目標頁的 h2–h4 標題，否則讀者點過去只會落在頁首。
    純頁面斷鏈由 check_wikilinks 負責，本函式只管錨點；同樣不中斷建置。
    回傳 WARN 數——WARN 原本只印在滾動輸出裡沒有消費端（2026-09-02 reviewer：
    「讓 WARN 有消費端」），呼叫端會在建置尾行印合計供心跳抄錄。"""
    warns = 0
    for f in all_md_files:
        try:
            raw = read_md(f)
        except Exception:
            continue
        for m in ANCHORED_WIKILINK_RE.finditer(raw):
            target = _clean_wikilink_target(m.group(1))
            anchor = m.group(2).replace('\\', '').strip()
            if not anchor.startswith('^'):  # 區塊 id 不在本檢查範圍
                headings = _headings_of(target)
                if headings is None:
                    continue  # 頁面本身斷鏈 → 交給 check_wikilinks 報
                if anchor not in headings:
                    warns += 1
                    print(f"WARN: {_rel(f)} 的 [[{target}#{anchor}]] 錨點不存在於該頁標題")
    return warns


def check_wikilinks(all_md_files: list[Path]) -> int:
    """Scan wiki/*.md for [[target]] / [[target|alias]] wikilinks and print a
    WARN for any target that doesn't resolve to a real page. Never raises —
    purely advisory, does not interrupt the build."""
    # 合法 target 集合：entities/topics 檔名（含/不含前綴）、特殊根頁面、news/ 日期頁
    entity_slugs = {f.stem for f in WIKI_ENTITIES.glob("*.md")}
    topic_slugs  = {f.stem for f in WIKI_TOPICS.glob("*.md")}
    root_slugs   = {f.stem for f in WIKI_DIR.glob("*.md")}  # feature-radar, feature-radar-archive-*, index, overview
    # daily/ 的日期也算合法 news/ target：讀者版存在而原料缺席時（例如手寫樣本）
    # `[[news/YYYY-MM-DD]]` 在網站上仍解析到該日日報頁，不該報斷鏈。
    news_dates   = {f.stem for f in NEWS_DIR.glob("*.md")} | {f.stem for f in DAILY_DIR.glob("*.md")}

    valid_targets = set(root_slugs)
    valid_targets |= entity_slugs | {f"entities/{s}" for s in entity_slugs}
    valid_targets |= topic_slugs | {f"topics/{s}" for s in topic_slugs}
    valid_targets |= {f"news/{d}" for d in news_dates}

    warns = 0
    for f in all_md_files:
        try:
            raw = read_md(f)
        except Exception:
            continue
        headings = set(re.findall(r'^##\s+(.+?)\s*$', raw, flags=re.MULTILINE))
        for m in WIKILINK_RE.finditer(raw):
            target = _clean_wikilink_target(m.group(1))
            if target in valid_targets:
                continue
            if target in headings:
                continue  # in-page section self-reference (e.g. [[已知問題]])
            warns += 1
            print(f"WARN: {_rel(f)} 含斷鏈 wikilink [[{target}]]")
    return warns


# 工具欄是自由文字（「Claude API（MCP 整合）」「Claude Code → Qoder」），篩選鈕要先歸成四類。
# 一格寫兩種工具就歸進兩類，所以各鈕的筆數相加會大於總筆數。
ENTERPRISE_TOOL_GROUPS = ("Claude Code", "Claude API", "Claude 其他", "其他工具")


def enterprise_tool_groups(tool: str) -> list[str]:
    found = set()
    # 括號裡是補充說明（「非僅 Claude Code」），只有「API 整合」這種會改變歸類
    for part in re.split(r"[＋+→]", re.sub(r"[（(]([^）)]*)[）)]", lambda m: "〔API〕" if m.group(1).startswith("API") else "", tool)):
        name = part.strip()
        if not name:
            continue
        if name.startswith("Claude Code"):
            found.add("Claude Code")
        elif name.startswith("Claude API") or name.startswith("Claude〔API〕"):
            found.add("Claude API")
        elif name.startswith("Claude"):
            found.add("Claude 其他")
        else:
            found.add("其他工具")
    return [g for g in ENTERPRISE_TOOL_GROUPS if g in found]


def _enterprise_sources(raw: str) -> tuple[list[str], list[tuple[str, str]]]:
    """（細節條目的粗體開頭, 時序段的 (標題, 內文)）；兩者的字串就是網頁上的錨點。"""
    details, dated = [], []
    section, head, buf = "", "", []
    for line in raw.splitlines() + ["## "]:
        if re.match(r"^#{2,4}\s", line):
            if head:
                dated.append((head, "\n".join(buf)))
            head, buf = "", []
            m = re.match(r"^(#{2,4})\s+(.*?)\s*$", line)
            if m and len(m.group(1)) == 2:
                section = m.group(2)
            elif m and section == "時序":
                head = m.group(2)
            continue
        if head:
            buf.append(line)
        m = re.match(r"^- \*\*(.+?)\*\*", line)
        if m and section == "企業工具使用現況":
            details.append(m.group(1))
    return details, dated


def enterprise_source_anchor(row: dict, details: list, dated: list) -> str:
    """這一列在本頁的來源段：同日的時序 → 同日的細節條目 → 同月的時序總結。

    只收內文真的提到這家企業的段落；找不到回空字串（讀者看到的是沒有連結，不是連錯）。
    不用「同名就好」當後備：同一家常有好幾筆，JPMorgan 香港退出會連到美國本部的支出上限。
    """
    name = re.split(r"[（(]", row["enterprise"])[0].strip()
    # 頁內對同一家有中英兩種寫法，只列實際出現過的
    names = [name] + {"Goldman Sachs": ["高盛"], "JPMorgan Chase": ["JPMorgan", "摩根大通"], "Fujitsu": ["富士通"],
                      "LG Group": ["LG"], "TCS": ["TCS"], "DXC Technology": ["DXC"], "哈佛 FAS": ["哈佛"],
                      "Alberta 省政府": ["Alberta"], "加州州政府": ["加州"], "美國參議院": ["參議院"]}.get(name, [])
    hit = lambda text: any(n in text for n in names)
    dates = _ISO_DATE_RE.findall(row["confirmedDate"]) + _ISO_DATE_RE.findall(row["eventDate"])
    for d in dates:
        for head, body in dated:
            if head == d and hit(body):
                return head
    for title in details:
        if hit(title) and any(d[5:] in title for d in dates):
            return title
    for d in dates:
        for head, body in dated:
            if head.startswith(d[:7]) and hit(body):
                return head
    return ""


def parse_enterprise_tracker(f: Path) -> dict | None:
    """Parse enterprise-tool-tracker.md table → structured matrix JSON."""
    if not f.exists():
        return None
    raw = read_md(f)

    STATUS_MAP = {"✅": "active", "⚠️": "warning", "🔄": "switching", "❌": "exited", "❓": "unknown"}

    rows: list[dict] = []
    in_table = False

    for line in raw.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            in_table = False
            continue
        if "企業" in line and "AI 編碼工具" in line:
            in_table = True
            continue
        if not in_table:
            continue
        if re.match(r"^\|[-: |]+\|$", line):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) < 7:
            print(f"WARN: {f.name} 現況表有一列少於 7 欄，不進清單：{line[:60]}")
            continue
        enterprise, size, tool, status_raw, event_date, note, confirmed_date = (cells + [""] * 7)[:7]
        status_key = next((v for k, v in STATUS_MAP.items() if k in status_raw), "unknown")
        rows.append({
            "enterprise": enterprise,
            "size": size,
            "tool": tool,
            "status": status_raw,
            "statusKey": status_key,
            "eventDate": "" if event_date in ("—", "-", "") else event_date,
            "note": note,
            "confirmedDate": confirmed_date,
            "toolGroups": enterprise_tool_groups(tool),
        })

    details, dated = _enterprise_sources(raw)
    for r in rows:
        r["source"] = enterprise_source_anchor(r, details, dated)

    # Unique enterprises + tools (insertion order)
    enterprises: dict[str, str] = {}   # name → size
    tools: list[str] = []
    for r in rows:
        enterprises.setdefault(r["enterprise"], r["size"])
        if r["tool"] not in tools:
            tools.append(r["tool"])

    # Matrix: enterprise → tool → cell
    # 同一企業同一工具可能有多列（每次事件一列）：留日期最新的那筆，比日期不靠列順序；
    # 同日或都沒日期時留先出現的（表是新的在上）。
    def _row_date(r: dict) -> str:
        return max(_ISO_DATE_RE.findall(r["confirmedDate"] + " " + r["eventDate"]), default="")

    matrix: dict[str, dict] = {}
    newest: dict[tuple, str] = {}
    for r in rows:
        key, d = (r["enterprise"], r["tool"]), _row_date(r)
        if key in newest and d <= newest[key]:
            continue
        newest[key] = d
        matrix.setdefault(r["enterprise"], {})
        matrix[r["enterprise"]][r["tool"]] = {
            "status": r["status"],
            "statusKey": r["statusKey"],
            "eventDate": r["eventDate"],
            "note": r["note"],
            "confirmedDate": r["confirmedDate"],
        }

    return {
        "enterprises": [{"name": k, "size": v} for k, v in enterprises.items()],
        "tools": tools,
        "matrix": matrix,
        "rows": rows,
    }


# ── 產品漏洞頁「填版本號」對照框（entities/claude-code-known-issues 安全節）──────────
VULN_SOURCE_PAGE = "claude-code-known-issues"
VULN_TARGET_PAGE = "ai-agent-safety-product-vulns"
_VULN_SECTION_RE = re.compile(r"^###[^\n]*安全與隱私([^\n]*)\n(.*?)(?=^#{1,3} |\Z)", re.M | re.S)
_VULN_ITEM_RE = re.compile(r"^- \S+ \*\*(?P<status>[^*]+)\*\*(?:（[^）\n]*）)?｜\*\*(?P<title>.+?)\*\*(?P<rest>.*)$")
_VERSION_RE = re.compile(r"v?(\d+\.\d+\.\d+)")
_VULN_KINDS = (("已修復", "fixed"), ("未修復", "open"), ("官方拒修", "refused"), ("查無官方", "unverified"))
_VULN_COUNT_WORDS = {"fixed": "已修復", "open": "未修復", "refused": "拒修", "unverified": "查無官方"}
_VULN_IMPACT_MAX = 90


def _version_key(v: str) -> tuple:
    return tuple(int(x) for x in v.split("."))


# 升到修補版本之後仍要自己動手的事（換金鑰、重新驗證）：已涵蓋的條目也要照印那一句
_VULN_AFTER_RE = re.compile(r"仍要|仍須|仍需|仍應|升[級版]後(?:還|仍|應|要|須|需|請)")


def _vuln_impact(rest: str, limit: int | None = _VULN_IMPACT_MAX) -> str:
    """條目標題之後的第一句。只有出處、或只在講 issue 開關與編號關係的句子不是影響，回空字串。"""
    text = re.sub(r"[，；]?[^，；。：]{0,4}見 ?\[\[[^\]]*\]\]", "", re.sub(r"^\s*[（(][^）)]*[）)]", "", rest))
    text = re.sub(r"[（(]\[[^\]]*\]\([^)]*\)[^（）()]*[）)]", "", text)  # （[CHANGELOG](…)，11-14 查）
    text = _first_sentence(readable_inline(text).replace("**", "").replace("`", "").lstrip("：: ")).strip()
    if re.match(r"issue \d|與 #\d", text):
        return ""
    if limit and len(text) > limit:
        cut = max(text.rfind(c, 0, limit) for c in "；，、")
        text = text[:cut if cut > 30 else limit] + "…"
    return text


def parse_vuln_fixes(raw: str) -> tuple[dict | None, list[str]]:
    """安全節每條 → {title, name, kind, fix, fixText, impact, after?}。回傳 (資料, 警告)。

    kind＝fixed／open／refused／unverified／unknown。寫了「已修復」卻沒有版本號、或整條開頭格式
    認不得的，一律進 unknown（畫面上的「版本不明」）——安全頁漏列等於告訴讀者沒事。
    狀態寫兩個版本時（「v2.1.216（v2.1.223 加固）」）取較新的那個比對。
    """
    m = _VULN_SECTION_RE.search(raw)
    if not m:
        return None, [f"{VULN_SOURCE_PAGE} 找不到「安全與隱私」節，版本對照框不顯示"]
    declared, body = m.groups()
    items, warns = [], []
    for line in body.splitlines():
        if not line.startswith("- "):
            continue
        im = _VULN_ITEM_RE.match(line)
        if not im:
            bold = re.search(r"\*\*(.+?)\*\*", line)
            title = readable_inline(bold.group(1) if bold else line[2:80]).replace("`", "").strip()
            items.append({"title": title, "name": title, "kind": "unknown", "fix": "", "fixText": "", "impact": ""})
            warns.append(f"{VULN_SOURCE_PAGE} 安全節有一條開頭格式認不得，列為版本不明：{title[:40]}")
            continue
        status = im["status"].strip()
        kind = next((k for word, k in _VULN_KINDS if status.startswith(word)), "unknown")
        versions = _VERSION_RE.findall(status) if kind == "fixed" else []
        title = readable_inline(im["title"]).replace("`", "").strip()
        if kind == "fixed" and not versions:
            kind = "unknown"
        if kind == "unknown":
            warns.append(f"{VULN_SOURCE_PAGE} 安全節有一條讀不到修補版本，列為版本不明：{title[:40]}")
        items.append({
            "title": title,
            "name": re.sub(r"\s*[（(][^（()）]*[）)]$", "", title) or title,
            "kind": kind,
            "fix": max(versions, key=_version_key) if versions else "",
            "fixText": re.sub(r"[（(]\d{4}-\d{2}-\d{2}[）)]", "", status[3:]).replace("v", "").strip() if versions else "",
            "impact": _vuln_impact(im["rest"]),
        })
        full = _vuln_impact(im["rest"], None)
        if kind == "fixed" and _VULN_AFTER_RE.search(full):
            items[-1]["after"] = full
    if not items:
        return None, [f"{VULN_SOURCE_PAGE} 安全節沒有任何條目，版本對照框不顯示"]
    # 節標題自己寫了各狀態條數：對不上代表漏讀，或標題沒跟著改
    for kind, word in _VULN_COUNT_WORDS.items():
        dm = re.search(r"(\d+) 條" + word, declared)
        got = sum(1 for i in items if i["kind"] == kind)
        if (int(dm.group(1)) if dm else 0) != got:
            warns.append(f"{VULN_SOURCE_PAGE} 安全節標題寫{word} {dm.group(1) if dm else 0} 條，解析到 {got} 條")
    items.sort(key=lambda i: _version_key(i["fix"]) if i["fix"] else (0,), reverse=True)
    return {"source": VULN_SOURCE_PAGE, "total": len(items), "items": items}, warns


def parse_cc_channels(raw: str) -> dict | None:
    """entities/claude-code 寫的 npm stable／latest 版號與查證日；讀不到回 None。"""
    for line in raw.splitlines():
        st = re.search(r"`stable`\s*[＝=]\s*\*{0,2}v?(\d+\.\d+\.\d+)", line)
        if not st:
            continue
        la = re.search(r"`latest`\s*[＝=]\s*\*{0,2}v?(\d+\.\d+\.\d+)", line)
        ck = re.search(r"查證\s*(\d{4}-\d{2}-\d{2})", line)
        return {"stable": st.group(1), "latest": la.group(1) if la else "", "checked": ck.group(1) if ck else ""}
    return None


# ── 模型陣容（列表身分標籤＋模型頁頂的陣容條）──────────────────────────────────
MODEL_COMPARISON_PAGE = "model-comparison"
_ML_LINK_RE = re.compile(r"\[\[(?:[^\]|#]*/)?([^\]|#/\\]+)\\?\|([^\]]+)\]\]")


def _table_after(raw: str, heading: str) -> list[list[str]]:
    """`## heading…` 節裡第一張表的資料列（不含表頭）；沒有回空。"""
    m = re.search(r"^## " + re.escape(heading) + r"[^\n]*\n(.*?)(?=^## |\Z)", raw, re.M | re.S)
    rows: list[list[str]] = []
    for line in (m.group(1).splitlines() if m else []):
        if line.strip().startswith("|"):
            rows.append([c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]])
        elif rows:
            break
    return rows[2:]


def build_model_lineup(entities: list, comparison_raw: str) -> tuple[dict | None, list[str]]:
    """給模型頁掛 modelRole（現行／前代／Legacy／限定機構），回傳 (陣容, 警告)。

    現行＝選型頁「快速選型表」第一欄；前代與 Legacy＝現行頁「這一族的前幾代」表，Legacy 看該頁狀態括號；
    限定機構＝選型頁明寫「X 僅限授權機構」。四種都要有正面證據：用「以上皆非」去猜，
    新模型頁一開就會被標成一般人不能用。算不出來的頁不掛欄位，畫面維持原本的狀態標籤。
    """
    models = {e["id"]: e for e in entities
              if e["entityType"] == "model" and e["pageRole"] != "archive"
              and not e["status"].startswith("resolved")}
    if not models:
        return None, []
    warns: list[str] = []
    is_legacy = lambda e: "Legacy" in e["status"]
    current = []
    for cells in _table_after(comparison_raw, "快速選型表"):
        m = _ML_LINK_RE.search(cells[0]) if cells else None
        if m and m.group(1) in models:
            current.append({"id": m.group(1), "name": m.group(2).strip(), "position": cells[2] if len(cells) > 2 else ""})
    if not current:
        return None, [f"{MODEL_COMPARISON_PAGE}「快速選型表」讀不到現行模型，模型頁維持原狀態標籤"]
    families: dict[str, list] = {}
    for c in current:
        page = models[c["id"]]
        family = c["name"].split()[0]
        page["modelRole"], page["modelFamily"] = "現行", family
        if is_legacy(page):
            warns.append(f"{c['id']} 在快速選型表裡，頁面狀態卻寫 Legacy（以選型表為準）")
        older = []
        for cells in _table_after(page["markdown"], "這一族的前幾代"):
            m = _ML_LINK_RE.search(cells[0]) if cells else None
            if not m or m.group(1) not in models:
                warns.append(f"{c['id']}「這一族的前幾代」有一列對不到模型頁：{cells[0][:40] if cells else ''}")
                continue
            old = models[m.group(1)]
            old["modelRole"], old["modelFamily"] = "Legacy" if is_legacy(old) else "前代", family
            if is_legacy(old) != cells[1].startswith("Legacy"):
                warns.append(f"{old['id']} 的頁面狀態「{old['status']}」與 {c['id']} 前幾代表「{cells[1][:12]}」不一致（以頁面狀態為準）")
            older.append({"id": old["id"], "name": m.group(2).strip(), "role": old["modelRole"],
                          "retire": cells[2] if len(cells) > 2 else ""})
        if older:
            families[family] = [{"id": c["id"], "name": c["name"], "role": "現行", "retire": ""}] + older
    for name in re.findall(r"([A-Z][A-Za-z]+)(?: [\d.]+)? 僅限授權機構", comparison_raw):
        for e in models.values():
            if not e.get("modelRole") and name in e["name"].split():
                e["modelRole"], e["modelFamily"] = "限定機構", name
    for e in models.values():
        if not e.get("modelRole"):
            warns.append(f"模型頁 {e['id']} 算不出身分（不在快速選型表、前幾代表，也沒寫僅限授權機構），維持原狀態標籤")
    return {"current": current, "families": families}, warns


# ── 產品 × 功能對照表（wiki/topics/anthropic-product-matrix.md → wiki_data["productMatrix"]）──
# 2026-10-23 使用者裁決：網站 🛠️ 分頁改渲染這張矩陣。頁面是事實的家，本函式只解析不補值；
# 結構不對就 raise，由 build() 併入致命集合——矩陣靜默變空，讀者看到的是「什麼功能都沒有」。
PRODUCT_MATRIX_PAGE = WIKI_TOPICS / "anthropic-product-matrix.md"
MATRIX_STATUSES = ("available", "beta", "preview", "no", "vague", "unknown")
MATRIX_ROLES = ("產品", "功能", "專用版", "方案", "追蹤頁")
_PM_PRODUCT_IDS = {"Claude app": "claude-app", "Claude Code": "claude-code", "Claude Tag": "tag",
                   "Claude Platform": "platform", "Claude Duet": "duet"}
_PM_LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#([^\]|]+))?(?:\|[^\]]*)?\]\]")
_PM_URL_RE = re.compile(r"\]\((https?://[^)\s]+)\)|(https?://[^\s｜)]+)")
_PM_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def matrix_role_main(value: str) -> str:
    """對照角色欄值 → 主詞（括號前）。不在五個主詞內回空字串。"""
    main = re.split(r"[（(]", (value or "").strip())[0].strip()
    return main if main in MATRIX_ROLES else ""


# 整串比對，不用開頭比對：「Pro／Max／Ultra／Team」曾被當成 Pro／Max，Team 用戶會以為用不到。
# 新增縮寫要同步圖例：app.js 對照表圖例、wiki/topics/anthropic-product-matrix.md「標記意義」
_PLAN_ABBR = {"Pro／Max／Team／Enterprise": "付費", "Pro／Max／Ultra／Team": "P/M/U/T",
              "Pro／Max": "P/M", "Team／Enterprise": "T/E"}


def plan_abbr(plans: str) -> str:
    """方案全文 → 格內縮寫（見 _PLAN_ABBR、API、美 P/M）；開頭那串方案名要整串對上，對不上就不縮寫（回空字串）。"""
    p = (plans or "").strip()
    if not p or p == "—":
        return ""
    if p.startswith("美國 Pro／Max"):
        return "美 P/M"
    if p.startswith("API"):
        return "API"
    if p.startswith("Free"):
        return "全"
    return _PLAN_ABBR.get(re.match(r"(?:(?:Pro|Max|Ultra|Team|Enterprise)／?)*", p).group(0), "")


def _pm_page(cell: str) -> dict | None:
    """出處格 → {id, pageType, anchor}；「—」或沒有 wikilink 回 None。"""
    m = _PM_LINK_RE.search(cell or "")
    if not m:
        return None
    target = m.group(1).strip()
    kind = "radar" if target == "feature-radar" else ("topic" if target.startswith("topics/") else "entity")
    return {"id": target.split("/")[-1], "slug": target, "pageType": kind, "anchor": (m.group(2) or "").strip()}


def _pm_urls(text: str) -> list[str]:
    return [a or b for a, b in _PM_URL_RE.findall(text or "")]


def _pm_sections(raw: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for title, body in _split_by_heading(raw, re.compile(r"^## (.+?)\s*$", re.M)):
        out[title.strip()] = body
    return out


def _pm_table(body: str) -> list[list[str]]:
    rows = []
    for line in body.splitlines():
        s = line.strip()
        if not s.startswith("|") or re.match(r"^\|[-: |]+\|$", s):
            continue
        rows.append([c.strip() for c in s.strip("|").split("|")])
    return rows[1:]  # 去表頭


def _pm_split_name(name: str) -> tuple[str, str]:
    m = re.match(r"^(.+?)（(.+)）$", name.strip())
    return (m.group(1).strip(), m.group(2).strip()) if m else (name.strip(), "")


def parse_product_matrix(f: Path) -> dict:
    """解析對照頁 → productMatrix（tracking 由 build_matrix_tracking 另算）。結構錯誤一律 raise ValueError。"""
    if not f.exists():
        raise ValueError(f"{f.name} 不存在")
    raw = read_md(f)
    secs = _pm_sections(raw)
    need = ("官方自己的分法", "產品", "對照表", "只在一個產品裡", "專用版")
    miss = [n for n in need if n not in secs]
    if miss:
        raise ValueError(f"缺少章節：{'、'.join(miss)}")
    m = re.search(r"^\*\*最後更新[：:]\*\*\s*(\d{4}-\d{2}-\d{2})", raw, re.M)
    verified = m.group(1) if m else ""

    official = [{"group": r[0], "members": [x.strip() for x in r[1].split("、") if x.strip()]}
                for r in _pm_table(secs["官方自己的分法"]) if len(r) >= 2]

    products = []
    for r in _pm_table(secs["產品"]):
        if len(r) < 5:
            raise ValueError(f"產品表欄數不足：{r}")
        base, sub = _pm_split_name(r[0])
        pid = _PM_PRODUCT_IDS.get(base)
        if not pid:
            raise ValueError(f"產品表出現未知產品「{r[0]}」")
        products.append({"id": pid, "name": r[0], "short": base, "entry": r[1], "whoStarts": r[2],
                         "note": readable_inline(r[3]), "page": _pm_page(r[4])})
    if [p["id"] for p in products] != list(_PM_PRODUCT_IDS.values()):
        raise ValueError(f"產品欄順序或成員不對：{[p['id'] for p in products]}")
    # 產品表下方的條列補充（**Claude app 的 Cowork**：… 這類），掛到對應產品面板
    for line in secs["產品"].splitlines():
        mm = re.match(r"^-\s+\*\*(.+?)(?:[：:]\*\*|\*\*[：:])\s*(.+)$", line.strip())
        if not mm:
            continue
        key = next((k for k in _PM_PRODUCT_IDS if mm.group(1).startswith(k)), None)
        if key:
            p = next(x for x in products if x["id"] == _PM_PRODUCT_IDS[key])
            p.setdefault("extra", []).append({"label": mm.group(1), "text": readable_inline(mm.group(2)),
                                              "sources": _pm_urls(mm.group(2))})

    features = []
    for title, body in _split_by_heading(secs["對照表"], re.compile(r"^### (.+?)\s*$", re.M)):
        name, sub = _pm_split_name(title)
        feat = {"id": name, "name": name, "sub": sub, "full": title.strip(), "group": "", "cells": {}, "page": None}
        for line in body.splitlines():
            mm = re.match(r"^-\s+\*\*(.+?)[：:]\*\*\s*(.*)$", line.strip())
            if not mm:
                continue
            key, val = mm.group(1).strip(), mm.group(2).strip()
            if key == "分組":
                feat["group"] = val
            elif key == "出處":
                feat["page"] = _pm_page(val)
            elif key in _PM_PRODUCT_IDS:
                parts = [x.strip() for x in val.split("｜")]
                if len(parts) != 6:
                    raise ValueError(f"「{title}」×{key} 應為 6 欄（狀態｜方案｜說明｜來源｜查證日｜來源種類），實得 {len(parts)}")
                status, plans, note, src, checked, kind = parts
                if status not in MATRIX_STATUSES:
                    raise ValueError(f"「{title}」×{key} 狀態「{status}」不在 {MATRIX_STATUSES}")
                urls = _pm_urls(src)
                if not urls or not _PM_DATE_RE.match(checked) or not kind:
                    raise ValueError(f"「{title}」×{key} 來源／查證日／來源種類缺漏")
                plans = "" if plans == "—" else plans
                feat["cells"][_PM_PRODUCT_IDS[key]] = {
                    "status": status, "plans": plans, "abbr": plan_abbr(plans), "note": readable_inline(note),
                    "source": urls[0], "checked": checked, "kind": kind}
        if not feat["group"]:
            raise ValueError(f"「{title}」缺 **分組：**")
        lack = [k for k, v in _PM_PRODUCT_IDS.items() if v not in feat["cells"]]
        if lack:
            raise ValueError(f"「{title}」缺產品格：{'、'.join(lack)}")
        features.append(feat)
    if not features:
        raise ValueError("對照表沒有任何功能小節")

    ex_detail = {}
    for line in secs["只在一個產品裡"].splitlines():
        mm = re.match(r"^-\s+\*\*(.+?)\*\*[：:]\s*(.+)$", line.strip())
        if mm:
            parts = [x.strip() for x in mm.group(2).split("｜")]
            ex_detail[mm.group(1).strip()] = parts
    exclusive = []
    for r in _pm_table(secs["只在一個產品裡"]):
        if len(r) < 5:
            raise ValueError(f"只在一個產品裡表欄數不足：{r}")
        pid = _PM_PRODUCT_IDS.get(r[0])
        if not pid or r[2] not in MATRIX_STATUSES:
            raise ValueError(f"只在一個產品裡表列不合法：{r}")
        det = ex_detail.get(r[1], [])
        name, sub = _pm_split_name(r[1])
        plans = "" if r[3] == "—" else r[3]
        exclusive.append({"id": r[1], "name": name, "sub": sub, "full": r[1], "product": pid, "status": r[2],
                          "plans": plans, "abbr": plan_abbr(plans), "page": _pm_page(r[4]),
                          "note": readable_inline(det[0]) if det else "",
                          "source": (_pm_urls(det[1]) or [""])[0] if len(det) > 1 else "",
                          "checked": det[2] if len(det) > 2 else "", "kind": det[3] if len(det) > 3 else ""})

    names = {f_["name"]: f_["id"] for f_ in features}
    names.update({x["full"]: x["id"] for x in exclusive})
    names.update({x["name"]: x["id"] for x in exclusive})
    sp_detail = {}
    for line in secs["專用版"].splitlines():
        mm = re.match(r"^-\s+\*\*(.+?)\*\*[：:]\s*(.+)$", line.strip())
        if mm:
            sp_detail[mm.group(1).strip()] = [x.strip() for x in mm.group(2).split("｜")]
    specialized = []
    for r in _pm_table(secs["專用版"]):
        if len(r) < 7:
            raise ValueError(f"專用版表欄數不足：{r}")
        uses = []
        for u in [x.strip() for x in r[4].split("、") if x.strip()]:
            if u in _PM_PRODUCT_IDS:
                uses.append({"kind": "product", "id": _PM_PRODUCT_IDS[u], "label": u})
            elif u in names:
                uses.append({"kind": "feature", "id": names[u], "label": u})
            else:
                raise ValueError(f"專用版「{r[0]}」用到的功能「{u}」對不上任何產品或功能名")
        det = sp_detail.get(r[0], [])
        specialized.append({"id": r[0], "name": r[0], "officialGroup": r[1], "isProduct": r[1] == "Specialized",
                            "builtOn": r[2], "model": r[3], "uses": uses, "plans": r[5], "page": _pm_page(r[6]),
                            "note": readable_inline(det[0]) if det else "",
                            "sources": _pm_urls(det[1]) if len(det) > 1 else [],
                            "checked": det[2] if len(det) > 2 else "", "kind": det[3] if len(det) > 3 else ""})

    return {"checked": verified, "official": official, "products": products, "features": features,
            "exclusive": exclusive, "specialized": specialized, "tracking": []}


def matrix_covered_pages(pm: dict) -> set[str]:
    """矩陣出處欄連到的頁 slug（產品、功能、專屬、專用版）；feature-radar 不算（它是固定追蹤頁）。"""
    pages = [p.get("page") for p in pm["products"]] + [f_.get("page") for f_ in pm["features"]] \
        + [x.get("page") for x in pm["exclusive"]] + [s.get("page") for s in pm["specialized"]]
    return {p["slug"] for p in pages if p and p["slug"] != "feature-radar"}


def build_matrix_tracking(pm: dict, entities: list, topics: list, radar_file: Path | None = None) -> tuple[list, list[str]]:
    """追蹤頁區：feature-radar（固定第一列）＋標頭「對照角色：追蹤頁」的 🛠️ 根頁。

    交叉驗證：另用「index 領域欄 🛠️ 的頁 − 矩陣出處已涵蓋 − 對照頁本身」算一次，兩者不一致回傳 WARN 字串
    （常見原因：新 🛠️ 頁忘了加對照角色欄，或角色寫成追蹤頁卻被矩陣某格當出處）。
    """
    by_slug = {("entities/" if i["pageType"] == "entity" else "topics/") + i["id"]: i for i in entities + topics}
    descs: dict[str, str] = {}  # slug → index 列最後一格（鉤子）；entities 與 topics 欄數不同，取最後一格
    rows = []
    if radar_file and radar_file.exists():
        r = parse_radar(radar_file)
        rows.append({"id": "feature-radar", "pageType": "radar", "name": r["name"], "status": "",
                     "pill": "gray", "lastUpdated": r["lastUpdated"], "hook": r["summary"]})
    header_set = set()
    for slug, it in sorted(by_slug.items()):
        if it.get("domain") != "🛠️ 工具/功能" or it.get("parent"):
            continue
        if matrix_role_main(it.get("matrixRole", "")) == "追蹤頁":
            header_set.add(slug)
    index_tool = set()
    _idx = WIKI_DIR / "index.md"
    for line in (_idx.read_text(encoding="utf-8-sig") if _idx.exists() else "").splitlines():
        mm = re.match(r"^\|\s*\[\[([^\]|]+)\]\]\s*\|(.*)\|\s*$", line.rstrip("\r"))
        if not mm:
            continue
        cells = [c.strip() for c in mm.group(2).split("|")]
        descs[mm.group(1).strip()] = cells[-1]
        if any("🛠️ 工具/功能" in c for c in cells[:2]):
            index_tool.add(mm.group(1).strip())
    computed = index_tool - matrix_covered_pages(pm) - {"topics/anthropic-product-matrix"}
    warns = []
    if computed != header_set:
        only_h = sorted(header_set - computed)
        only_i = sorted(computed - header_set)
        warns.append("對照表追蹤頁兩種算法不一致——"
                     f"只在標頭「對照角色：追蹤頁」：{'、'.join(only_h) or '無'}；"
                     f"只在「index 🛠️ − 矩陣出處」：{'、'.join(only_i) or '無'}")
    for slug in sorted(header_set, key=lambda s: by_slug[s].get("lastNewsUpdate", ""), reverse=True):
        it = by_slug[slug]
        hook = re.split(r"\s*↳", readable_inline(descs.get(slug, "")))[0].strip() or it.get("latestHeadline", "")
        rows.append({"id": it["id"], "pageType": it["pageType"], "name": it["name"], "status": it.get("status", ""),
                     "pill": it.get("pill", "gray"), "lastUpdated": it.get("lastNewsUpdate") or it.get("lastUpdated", ""),
                     "hook": hook})
    return rows, warns


RADAR_TABLE_HEADING_RE = re.compile(r"^##\s.*功能全覽表.*$", re.M)
RADAR_MONTH_HEADING_RE = re.compile(r"^##\s.*最新功能（(\d{4}-\d{2})）\s*$", re.M)
_RADAR_FIELD_RE = re.compile(r"^\*\*(發布|是什麼|為何熱|現在要試嗎|快速上手|注意事項|要小心|使用條件)[^*]*?[：:]\*\*[ \t]*", re.M)
_RADAR_FIELD_KEYS = {"是什麼": "what", "現在要試嗎": "fit", "快速上手": "how", "注意事項": "notes",
                     "要小心": "warn", "使用條件": "req"}


def _radar_verdict(cell: str) -> str:
    """試用價值格 → 四值。全覽表裡寫法不只四種（「✅ 強烈推薦」「⚡有條件推薦」「⏳ 觀察中」…），以記號為準。"""
    if "❌" in cell:
        return "no"
    if "✅" in cell:
        return "yes"
    if "⚡" in cell:
        return "maybe"
    return "wait"


def _radar_product(name: str) -> str:
    low = name.lower()
    if re.search(r"sdk|\bapi\b|bedrock|vertex|foundry|opentelemetry", low):
        return "api"
    if re.search(r"claude code|v2\.\d+\.\d+|hook|code review|`/|mcp|plugin|agents\.md|auto mode", low):
        return "code"
    return "app"


def _radar_norm(name: str) -> str:
    return re.sub(r"[`\s：:（）()＋+／/]", "", name).lower()


def parse_radar_features(raw: str) -> list[dict]:
    """功能雷達 → 網站頁頂「最新功能怎麼用」與可篩選清單用的結構化資料。

    兩個來源合併：全覽表的每一列（名稱、日期、熱度、試用價值、狀態）是骨架；
    `## 🆕 最新功能（YYYY-MM）` 底下的詳細條目提供「是什麼／怎麼用／適合誰／注意事項」。
    表格列名與條目標題不是逐字相同（條目常多帶副標），所以同月內用名稱相似度配對；
    配不到的列照樣輸出，只是沒有詳細欄位（較早月份的條目住在封存頁）。
    """
    import difflib
    raw = re.sub(r"%%.*?%%", "", raw, flags=re.S)
    feats: list[dict] = []
    m = RADAR_TABLE_HEADING_RE.search(raw)
    if m:
        section = re.split(r"^##\s", raw[m.end():], maxsplit=1, flags=re.M)[0]
        for line in section.splitlines():
            if not line.startswith("| **"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != 5:
                continue
            nm = re.match(r"\*\*(.+?)\*\*\s*(.*)$", cells[0])
            dm = re.match(r"\d{4}-\d{2}-\d{2}", cells[1])
            if not nm or not dm:
                continue
            gist = re.sub(r"^（(.*)）$", r"\1", nm.group(2).strip())
            feats.append({
                "name": nm.group(1).strip(), "gist": gist, "date": dm.group(0),
                "heat": cells[2].count("🔥"), "verdict": _radar_verdict(cells[3]),
                "verdictText": re.sub(r"[✅⚡⏳❌]\s*", "", cells[3]).strip(),
                "status": cells[4], "product": _radar_product(nm.group(1)),
            })

    months = list(RADAR_MONTH_HEADING_RE.finditer(raw))
    for i, mh in enumerate(months):
        end = months[i + 1].start() if i + 1 < len(months) else len(raw)
        body = re.split(r"^##\s", raw[mh.end():end], maxsplit=1, flags=re.M)[0]
        for chunk in re.split(r"^###\s+", body, flags=re.M)[1:]:
            title, _, rest = chunk.partition("\n")
            title = title.strip()
            rest = re.split(r"^---\s*$", rest, maxsplit=1, flags=re.M)[0]
            entry: dict = {"anchor": title}
            marks = list(_RADAR_FIELD_RE.finditer(rest))
            for j, fm in enumerate(marks):
                val = rest[fm.end():marks[j + 1].start() if j + 1 < len(marks) else len(rest)].strip()
                key = fm.group(1)
                if key == "發布":
                    dm = re.search(r"\d{4}-\d{2}-\d{2}", val)
                    entry["date"] = dm.group(0) if dm else ""
                elif key in _RADAR_FIELD_KEYS and val:
                    entry[_RADAR_FIELD_KEYS[key]] = val
            # 配對：同月、還沒配過的列裡名稱最像的；同一天的優先
            cands = [f for f in feats if f["date"][:7] == mh.group(1) and "anchor" not in f]
            best, best_score = None, 0.0
            for f in cands:
                a, b = _radar_norm(f["name"]), _radar_norm(title)
                score = 1.0 if (a in b or b in a) else difflib.SequenceMatcher(None, a, b).ratio()
                if f["date"] == entry.get("date"):
                    score += 0.15
                if score > best_score:
                    best, best_score = f, score
            if best is not None and best_score >= 0.5:
                best.update({k: v for k, v in entry.items() if k != "date"})
                best["product"] = _radar_product(best["name"] + " " + title)
    feats.sort(key=lambda f: f["date"], reverse=True)
    return feats


# ⭐ 三件的入選門檻。規則的家是 `.claude/reporter-rules/features/pages.md`「⭐ 現在值得跟的三件
# 自動更新規則」；這裡只拿來顯示狀態與提醒，不自動換榜（test_build_web_radar_picks.py 釘住兩邊同值）。
RADAR_PICK_HEAT = 4
RADAR_PICK_VERDICTS = ("yes", "maybe")
RADAR_PICK_MAX = 3
RADAR_PICK_WINDOWS = (30, 60)
RADAR_PICKS_RE = re.compile(r"^##\s*⭐[^\n]*最後輪替 (\d{4}-\d{2}-\d{2})[^\n]*\n([\s\S]*?)(?=^## |\Z)", re.M)


def radar_pick_status(raw: str, feats: list[dict], as_of: str) -> dict | None:
    """用全覽表把入選規則重算一次，給讀者看「有重新比對、為什麼沒換」。

    as_of＝雷達頁的「最後更新」，不是建置當天：停更時不能假裝有人在看。
    規則裡「本輪評級有變動也可入選」單看表格算不出來，仍由主編判斷。
    算不出可信結果（沒有該節、日期壞掉、頁上某件在全覽表對不到）就回 None，不印狀態。
    """
    from datetime import date
    m = RADAR_PICKS_RE.search(raw)
    dm = _ISO_DATE_RE.match(as_of or "")
    if not m or not dm:
        return None
    base = date.fromisoformat(dm.group(0))
    norm = {i: _radar_norm(f["name"]) for i, f in enumerate(feats)}
    listed: set[int] = set()
    for name in re.findall(r"^- \*\*(.+?)\*\*", m.group(2), flags=re.M):
        n = _radar_norm(name)
        # 先找同名；頁上常多帶括號註記（「Code Mode（實驗性）」），再退到開頭相同、取最長的
        hit = [i for i, x in norm.items() if x == n] or sorted(
            (i for i, x in norm.items() if n.startswith(x) or x.startswith(n)), key=lambda i: -len(norm[i]))
        if not hit:
            print(f"WARN: feature-radar ⭐ 的「{name}」在功能全覽表找不到，狀態行不印")
            return None
        listed.add(hit[0])

    def pool(days: int, verdicts: tuple) -> list[int]:
        ids = [i for i, f in enumerate(feats) if f["heat"] >= RADAR_PICK_HEAT and f["verdict"] in verdicts
               and 0 <= (base - date.fromisoformat(f["date"])).days <= days]
        # 熱度降序 → ✅ 先於 ⚡ → 新的在前
        ids.sort(key=lambda i: feats[i]["date"], reverse=True)
        ids.sort(key=lambda i: (-feats[i]["heat"], feats[i]["verdict"] != "yes"))
        return ids

    window = RADAR_PICK_WINDOWS[0]
    qualified = pool(window, RADAR_PICK_VERDICTS)
    if len(qualified) < RADAR_PICK_MAX:
        window = RADAR_PICK_WINDOWS[1]
        qualified = pool(window, RADAR_PICK_VERDICTS)
    due = [i for i in qualified[:RADAR_PICK_MAX] if i not in listed]
    if due:
        print("WARN: feature-radar ⭐ 有達標但還沒換上的功能：" + "、".join(feats[i]["name"] for i in due))
    brief = lambda i: {k: feats[i].get(k, "") for k in ("name", "date", "heat", "anchor")}
    return {
        "asOf": dm.group(0), "lastChanged": m.group(1), "windowDays": window,
        "qualified": [feats[i]["name"] for i in qualified],
        "due": [brief(i) for i in due],                                       # 進前三、頁上沒有
        "runnerUp": [brief(i) for i in qualified[RADAR_PICK_MAX:] if i not in listed],  # 達標、排第四以後
        "waiting": [brief(i) for i in pool(window, ("wait",))],
    }


def parse_radar(f: Path) -> dict:
    raw = read_md(f)
    lines = raw.splitlines()
    name = lines[0].lstrip("# ").strip() if lines else f.stem

    last_updated = ""
    lu_re = re.compile(r"\*\*最後更新[：:]\*\*\s*(.+)")
    for line in lines:
        m = lu_re.match(line)
        if m:
            # strip parenthetical annotations like "（含 5/13 ingest 更新）"
            last_updated = re.sub(r'[（(][^）)]*[）)]', '', m.group(1)).strip()
            break

    feats = parse_radar_features(raw)
    picks = radar_pick_status(raw, feats, last_updated) if feats else None
    return {
        "id": "feature-radar",
        "pageType": "radar",
        "name": name,
        "entityType": "meta",
        "status": "",
        "pill": "warn",
        "lastUpdated": last_updated,
        "markdown": strip_llm_sections(raw),
        "summary": "這禮拜官方動了什麼、值不值得現在跟，以及跟上去會遇到什麼。",
        # 只有主頁有全覽表；月度封存頁回空 list，網站就不畫頁頂的功能清單
        "radarFeatures": feats,
        **({"radarPicks": picks} if picks else {}),
    }


# 根層頁（wiki/*.md）中不產頁面產物者：log 只有維護者讀、
# metrics 與 reader-notes 是內部帳、CLAUDE.md 是規則檔、feature-radar 另走
# data.js 的 `radar` 鍵行內渲染。其餘一律要有產物，否則 index 連過去就是死路。
# index 自己也要有產物：站內多處把 `[[index]]` 渲染成連結，`#/wiki/index` 沒有檔就是
# 「載入失敗：index.json」；它的「我想……｜去哪」表也是讀者找頁的入口。
ROOT_PAGE_NO_PRODUCT = {"log", "metrics", "reader-notes", "CLAUDE", "feature-radar"}

ROOT_PAGE_SUMMARY = {
    "overview": "現在整個 Claude / Anthropic 生態在發生什麼——每週重寫的當前局勢總覽。",
    "index": "我想做某件事，該去哪一頁——依任務與領域排的入口表。",
}

# 這些根層頁的頁首（H1 到第一條 `---`）是寫給 agent 的內規（角色／收／不收／讀法），
# 上站時整段略過，只留 H1 與分隔線之後的正文。
ROOT_PAGE_SKIP_HEADER = {"index"}


def strip_page_header(md: str) -> str:
    """留 H1，丟掉 H1 之後到第一條 `---` 為止的標頭；沒有分隔線就原樣回傳。"""
    lines = md.splitlines()
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            body = "\n".join(lines[i + 1:]).strip("\n")
            return f"{lines[0]}\n\n{body}\n"
    return md


def parse_root_page(f: Path) -> dict:
    """根層頁（overview、feature-radar 的月度封存頁…）的頁面產物。

    死因看守：radar 另有 data.js 的 `radar` 鍵可行內渲染，這些頁沒有——
    它們只靠 wiki/<id>.json 這一條路。2026-09-12 抓到 overview 沒有產物，
    而 index.md 把它列為讀者入口，點進去是死路。
    """
    d = parse_radar(f)
    d["id"] = f.stem
    d["pageType"] = "overview"
    d["summary"] = ROOT_PAGE_SUMMARY.get(f.stem, d["name"])
    if f.stem in ROOT_PAGE_SKIP_HEADER:
        d["markdown"] = strip_page_header(d["markdown"])
    return d


SEDIMENT_SECTIONS = ("topStories", "techUpdates", "mediaReports", "discussions", "billing")


def load_sediment_index(f: Path) -> dict:
    """讀 data/source_attribution.jsonl，建 (日報日期, 條目 URL) → [wiki 頁路徑]。

    這份帳本是主編每日 append 的「哪一則新聞寫進哪一頁」，是徽章唯一的真相來源。
    壞行略過不致命——帳本壞掉只該讓徽章消失，不該讓整個建置倒下。
    """
    idx: dict = {}
    if not f.exists():
        return idx
    for line in f.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
        except ValueError:
            continue
        date_str, url, page = r.get("date"), r.get("item_url"), r.get("page")
        if not (date_str and page and isinstance(url, str) and url.startswith("http")):
            continue
        pages = idx.setdefault((date_str, url), [])
        if page not in pages:
            pages.append(page)
    return idx


def attach_sedimented_badges(digest_all: dict, entities: list, topics: list,
                             sediment_idx: dict | None = None) -> None:
    """為每篇日報標記「已沉澱」。

    徽章按 `data/source_attribution.jsonl` 的 (日期, 條目 URL) 比對——那是主編登記
    的「這則新聞寫進了哪一頁」。**不可改回用頁名在標題/內文裡做字串比對**：頁名
    「Claude Code」幾乎出現在每一則條目裡，2026-09-14 當天 8 個徽章有 5 個是錯的
    （2 則根本沒進 wiki、3 則指到沒收它的頁），點下去會把讀者帶到找不到那條新聞
    的頁面。沒有歸因紀錄的日期不標徽章——不知道就不要猜。

    sedimentedToday（頁尾「今日 wiki 動態」）仍用 wiki 頁的 lastNewsUpdate：它答的
    是「今天哪些頁動了」，包含使用者提問通道等非日報來源，與單則條目的歸屬無關。
    """
    all_pages = entities + topics
    by_id = {p["id"]: p for p in all_pages if p.get("id")}
    if sediment_idx is None:
        sediment_idx = load_sediment_index(ROOT / "data" / "source_attribution.jsonl")

    def page_ref(page_path: str) -> dict | None:
        p = by_id.get(str(page_path).split("/")[-1])
        return {"id": p["id"], "pageType": p["pageType"]} if p else None

    for date_str, d in digest_all.items():
        # 專頁雷達條目：把「→ slug」解析成可點的 wiki 頁（slug 可能帶 topics/ 前綴）
        for item in d.get("topicRadar", []):
            slug = item.get("topic", "").split("/")[-1]
            p = by_id.get(slug)
            item["topicPage"] = ({"id": p["id"], "name": p["name"], "pageType": p["pageType"]}
                                 if p else None)
        d["sedimentedToday"] = [
            {"id": p["id"], "name": p["name"], "pageType": p["pageType"]}
            for p in all_pages
            if p.get("lastNewsUpdate") == date_str and p.get("name")
        ]
        for sec in SEDIMENT_SECTIONS:
            for s in d.get(sec, []):
                url = s.get("url")
                if not url:
                    continue
                refs = [r for r in (page_ref(pp)
                                    for pp in sediment_idx.get((date_str, url), []))
                        if r]
                if refs:
                    s["sedimented"] = refs[:3]


# ── 投資訊號（wiki/topics/market-signals.md 與其子頁 → 日報頁 💰 條目）──────────
# 判讀標題是規格與程式的共同契約：`### 💰 事件名（YYYY-MM-DD）`。規格端住
# `.claude/reporter-rules/market/daily.md`「判讀格式（機械契約字串）」表，兩端互相指認
# 並登記於 .claude/review-registry.json 的 sync_pairs——標題形狀改了而這裡沒跟，
# 網站上的 💰 條目會靜默消失（同 2026-08-14 日報區塊 emoji 的死法）。
MARKET_SIGNALS_PAGE = ROOT / "wiki" / "topics" / "market-signals.md"
MARKET_SIGNAL_RE = re.compile(r"^###\s+💰\s*(.+?)（(\d{4}-\d{2}-\d{2})）\s*$", re.MULTILINE)


def market_signal_pages(root_page: Path = MARKET_SIGNALS_PAGE) -> list[Path]:
    """母頁＋標頭 `**上層：** [[topics/market-signals]]` 指向它的子頁（2026-11-02 第 22 波起判讀住四子頁）。
    子頁清單從上層欄現算、不寫死：日後增減子頁不必改這裡，漏改也不會讓 💰 條目靜默消失。"""
    slug = f"{root_page.parent.name}/{root_page.stem}"
    pages = [root_page]
    for f in sorted(root_page.parent.parent.glob("*/*.md")):
        if f == root_page:
            continue
        m = META_RE["parent"].search("\n".join(read_md(f).splitlines()[:60]))
        if m and m.group(1).strip() == slug:
            pages.append(f)
    return pages


def parse_market_signal(pages: Path | list[Path]) -> dict | None:
    """取子樹裡最新的一則判讀。每頁 `## 近期判讀` 最新在上，故各頁第一個命中即該頁最新；
    跨頁取日期最大者，同日取清單先出現者（母頁在前、子頁依檔名）。"""
    if isinstance(pages, Path):
        pages = [pages]
    best = None
    for f in pages:
        if not f.exists():
            continue
        m = MARKET_SIGNAL_RE.search(read_md(f))
        if m and (best is None or m.group(2) > best["date"]):
            best = {"title": m.group(1).strip(), "date": m.group(2), "page": f.stem}
    return best


MARKET_ROADMAP_HEADING = "## 上市路線圖"
_ROADMAP_STATUS = {"已完成": "done", "下一步": "next", "還沒到": "todo"}


def parse_market_roadmap(page: Path = MARKET_SIGNALS_PAGE) -> list[dict]:
    """母頁 `## 上市路線圖` 的表 → 網站頁頂的步驟圖。

    契約住 `.claude/reporter-rules/market/pages.md`「上市路線圖」：四欄
    （第幾步｜這一步是什麼、要注意什麼｜Anthropic 的情況｜狀態），狀態三值。
    狀態寫了別的詞就當 todo；節或表不存在回空 list，網站不畫、正文的表照常顯示。
    """
    if not page.exists():
        return []
    raw = re.sub(r"%%.*?%%", "", read_md(page), flags=re.S)
    m = re.search(r"^" + re.escape(MARKET_ROADMAP_HEADING) + r"\s*$", raw, flags=re.M)
    if not m:
        return []
    section = re.split(r"^##\s", raw[m.end():], maxsplit=1, flags=re.M)[0]
    steps: list[dict] = []
    for line in section.splitlines():
        line = line.strip()
        if not line.startswith("|") or re.match(r"^\|[\s:|-]+\|$", line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        sm = re.match(r"^(\d+)\s*(.+)$", cells[0]) if len(cells) == 4 else None
        if not sm:
            continue
        steps.append({"n": int(sm.group(1)), "name": sm.group(2).strip(),
                      "what": readable_inline(cells[1]), "case": readable_inline(cells[2]),
                      "status": _ROADMAP_STATUS.get(cells[3], "todo")})
    return steps


MARKET_LATEST_N = 5


def parse_market_latest(pages: list[Path], n: int = MARKET_LATEST_N) -> list[dict]:
    """子樹裡最新的 n 則判讀**全文**（跨頁、新到舊）→ 母頁頁頂「最新判讀」。

    讀者打開母頁要先讀到的是判讀本身（一眼／為什麼這樣判／下一個催化劑／你的選項／一課），
    不是導覽——判讀住四個子頁，母頁只有一張指路表，所以由 build 把最新幾則投影上來。
    一則的範圍：`### 💰 標題（日期）` 到下一個標題（任何層級）或分隔線之前。
    """
    out: list[dict] = []
    for order, f in enumerate(pages):
        if not f.exists():
            continue
        raw = re.sub(r"%%.*?%%", "", read_md(f), flags=re.S)
        name_m = re.search(r"^#\s+(.+)$", raw, flags=re.M)
        marks = list(MARKET_SIGNAL_RE.finditer(raw))
        for m in marks:
            rest = raw[m.end():]
            stop = re.search(r"^(#{1,6}\s|---\s*$)", rest, flags=re.M)
            body = (rest[:stop.start()] if stop else rest).strip()
            if not body:
                continue
            out.append({"title": m.group(1).strip(), "date": m.group(2), "page": f.stem,
                        "pageName": name_m.group(1).strip() if name_m else f.stem,
                        "markdown": body, "_order": order})
    out.sort(key=lambda e: (e["date"], -e["_order"]), reverse=True)
    for e in out:
        del e["_order"]
    return out[:n]


MARKET_EVENTS_HEADING = "## 接下來要盯的事件"
_MARKET_WHEN_RE = re.compile(r"^(約\s*)?(\d{4})-(\d{2})(?:-(\d{2}))?(?:\s*至\s*(\d{2}))?")
_TICKER_RE = re.compile(r"^[A-Z]{2,5}$")


def parse_market_events(page: Path = MARKET_SIGNALS_PAGE) -> list[dict]:
    """母頁 `## 接下來要盯的事件` 那張表 → 網站頁頂時間軸用的結構化事件。

    表的契約住 `.claude/reporter-rules/market/pages.md`「接下來要盯的事件」：四欄
    （什麼時候｜事件｜為什麼重要、到時候看什麼｜誰有感），日期格括號寫出處。
    precision 三值：exact＝有年月日且沒寫「約」（可以倒數）；approx＝只到月份或寫「約」；
    tbd＝未定。節或表不存在回空 list——網站就不畫時間軸，正文的表照常顯示。
    """
    if not page.exists():
        return []
    raw = re.sub(r"%%.*?%%", "", read_md(page), flags=re.S)
    m = re.search(r"^" + re.escape(MARKET_EVENTS_HEADING) + r"\s*$", raw, flags=re.M)
    if not m:
        return []
    section = re.split(r"^##\s", raw[m.end():], maxsplit=1, flags=re.M)[0]
    events: list[dict] = []
    for line in section.splitlines():
        line = line.strip()
        if not line.startswith("|") or re.match(r"^\|[\s:|-]+\|$", line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 4 or cells[0].startswith("什麼時候"):
            continue
        when = readable_inline(cells[0].replace("**", ""))
        src = re.search(r"（([^）]*)）", when)
        label = re.sub(r"（[^）]*）", "", when).strip()
        wm = _MARKET_WHEN_RE.match(label)
        ev = {"when": label, "source": src.group(1) if src else "",
              "title": readable_inline(cells[1]), "why": readable_inline(cells[2]),
              "precision": "tbd", "date": "", "who": [], "tickers": []}
        if wm:
            approx, y, mo, dd, mo_to = wm.groups()
            if dd and not approx:
                ev["precision"], ev["date"] = "exact", f"{y}-{mo}-{dd}"
            else:
                ev["precision"], ev["date"] = "approx", f"{y}-{mo}"
                if mo_to:
                    ev["dateTo"] = f"{y}-{mo_to}"
        for who in re.split(r"[、,，]", readable_inline(cells[3])):
            who = who.strip()
            if who:
                ev["who"].append(who)
                if _TICKER_RE.match(who):
                    ev["tickers"].append(who)
        events.append(ev)
    return events


MARKET_ARCHIVE_PAGE = ROOT / "wiki" / "topics" / "market-signals-archive.md"
MARKET_SETTLED_N = 3
# 子頁 → 封存頁「### 結算：<線組>」的節名（子頁自己的「已結算 N 列」那句也指到同一節）
_SETTLED_LINK_RE = re.compile(r"\[\[topics/market-signals-archive#(結算：[^\]|]+)\]\]")


def parse_market_settled(child_raw: str, archive_raw: str, n: int = MARKET_SETTLED_N) -> list[list[str]]:
    """這個子頁已對過答案的判讀，依判讀日取最新 n 列（六格原文）。

    不挑說中的、不算命中率。節名從子頁自己的連結讀，讀不到或表的欄數不對就回空 list。
    """
    m = _SETTLED_LINK_RE.search(child_raw)
    if not m:
        return []
    head = re.search(r"^###\s+" + re.escape(m.group(1).strip()) + r"\s*$", archive_raw, flags=re.M)
    if not head:
        return []
    section = re.split(r"^#{1,3}\s", archive_raw[head.end():], maxsplit=1, flags=re.M)[0]
    rows = []
    for line in section.splitlines():
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if len(cells) == 6 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", cells[0]):
            rows.append(cells)
    rows.sort(key=lambda r: r[0], reverse=True)   # 穩定排序：同日維持表內順序
    return rows[:n]


def attach_market_signal(digest_all: dict, signal: dict | None) -> None:
    """最新判讀的日期若等於某日日報，該日 digest JSON 掛上 marketSignal。

    只掛最新一則、只掛日期對得上的那一天——舊判讀不回頭補（日報頁是當日快照，
    補歷史等於讓舊頁面在讀者不知情下長出新東西）。
    """
    if not signal:
        return
    d = digest_all.get(signal["date"])
    if d is not None:
        d["marketSignal"] = signal


# ── Weekly 結構化解析（journal 版面用，§A）──────────────────────────────────
# 週報是自由行文的四段式 markdown；解析器用內容關鍵字對應四大段（頭條/技術討論/
# 下週/數字），不依賴「一、二、三、四、」編號（編號可能改版），任一段缺失時
# 對應欄位為 None/[]，不報錯（淡週容忍）。解析失敗的段落仍保留在整段 `markdown`
# 供前端 fallback 走舊的 marked 渲染路徑。

WEEKLY_LEDE_RE = re.compile(r'^>\s*\*\*本週一句話\*\*[：:]\s*(.+)$', re.MULTILINE)
WEEKLY_H2_RE = re.compile(r'^##\s+(.+?)\s*$', re.MULTILINE)
WEEKLY_H3_RE = re.compile(r'^###\s+(.+?)\s*$', re.MULTILINE)
WEEKLY_FOOTER_RE = re.compile(r'\n-{3,}\s*\n+(\*\*素材涵蓋窗.*)\Z', re.DOTALL)
WEEKLY_FORECAST_HEADER_RE = re.compile(r'^\|\s*類型\s*\|\s*預告\s*\|\s*判準\s*\|\s*$', re.MULTILINE)
# 回收表（回頭看上一期預告的結果）——欄名與 forecasts 表刻意不同，兩張表才能在同段共存。
# 欄名若改動，`.claude/skills/weekly-report/references/forecast.md` 第 (3) 段的欄位定義必須同步（見 review-registry sync_pair）。
WEEKLY_RECAP_HEADER_RE = re.compile(r'^\|\s*上週預告\s*\|\s*判準\s*\|\s*本週結果\s*\|\s*$', re.MULTILINE)
# 回收小標與回收表之間那行盤點摘要（幾條活著／幾條死了／幾筆判錯）。2026-08-30 新增：
# 新順序（新開在上、回收在下）下，節導言與新開導言併入 intro，回收導言需獨立欄位才進得了網站。
WEEKLY_RECAP_HEADING_RE = re.compile(r"^###\s*上週的線怎麼了（(\d{4}-W\d{2})）\s*$", re.MULTILINE)
WEEKLY_STAT_RE = re.compile(r'^-\s*\*\*(.+?)\*\*\s*——\s*(.+)$', re.MULTILINE)


def _weekly_strip_bold(text: str) -> str:
    return re.sub(r'\*{1,3}([^*\n]+)\*{1,3}', r'\1', text)


def _weekly_clean_trailing_hr(text: str) -> str:
    """移除區塊尾端殘留的 '---' 分隔線（H2/H3 切段後，前一段結尾常留下它）。"""
    return re.sub(r'\n?-{3,}\s*\Z', '', text).strip()


def _split_by_heading(body: str, heading_re: re.Pattern) -> list[tuple[str, str]]:
    """依標題 regex 切段，回傳 [(標題文字, 段落內文), …]，內文含到下一個同層標題前。"""
    matches = list(heading_re.finditer(body))
    parts: list[tuple[str, str]] = []
    for i, m in enumerate(matches):
        title = m.group(1).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        parts.append((title, body[start:end]))
    return parts


def _classify_weekly_h2(title: str) -> str | None:
    if "頭條" in title:
        return "headline"
    if "技術討論" in title or "深挖" in title:
        return "discussion"
    if "下週" in title:
        return "nextweek"
    if "數字" in title:
        return "numbers"
    return None


def _parse_weekly_forecasts(body: str) -> list[dict]:
    """解析『下週看什麼』段落內的三欄表格（類型/預告/判準），依表頭順序輸出。"""
    header_m = WEEKLY_FORECAST_HEADER_RE.search(body)
    if not header_m:
        return []
    rest = body[header_m.end():].splitlines()
    forecasts: list[dict] = []
    started = False
    for line in rest:
        ls = line.strip()
        if not ls.startswith("|"):
            if started:
                break
            continue
        if re.match(r"^\|[-: |]+\|$", ls):
            started = True
            continue
        if not started:
            # 表頭與分隔線之間不該有其他內容，但保守略過非分隔線的雜訊行
            continue
        cells = [c.strip() for c in ls.strip("|").split("|")]
        if len(cells) < 3:
            continue
        cells = [_weekly_strip_bold(c) for c in cells]
        forecasts.append({"type": cells[0], "forecast": cells[1], "criterion": cells[2]})
    return forecasts


def _parse_weekly_recap(body: str) -> list[dict]:
    """解析『下週看什麼』段落內的**回收表**（上週預告/判準/本週結果），依表頭順序輸出。

    與 _parse_weekly_forecasts 的差別是方向：回收表講「上一期預告的結果」（回頭看），
    forecasts 表講「這一期新立的預告」（往前看）。兩張表同段並列時，若只解析後者，
    回收表會被整張吃掉不進 JSON——2026-W31 首次出現回收表時即如此（網站看不到對帳，
    且回收小標被 _parse_weekly_nextweek_intro 誤當引言印在新預告卡片上方）。
    """
    header_m = WEEKLY_RECAP_HEADER_RE.search(body)
    if not header_m:
        return []
    rest = body[header_m.end():].splitlines()
    recap: list[dict] = []
    started = False
    for line in rest:
        ls = line.strip()
        if not ls.startswith("|"):
            if started:
                break
            continue
        if re.match(r"^\|[-: |]+\|$", ls):
            started = True
            continue
        if not started:
            continue
        cells = [c.strip() for c in ls.strip("|").split("|")]
        if len(cells) < 3:
            continue
        cells = [_weekly_strip_bold(c) for c in cells]
        result = cells[2]
        mark_m = re.match(r"^([^\w\s一-鿿]+)\s*", result)
        recap.append({
            "forecast": cells[0],
            "criterion": cells[1],
            "result": result,
            "mark": mark_m.group(1).strip() if mark_m else "",
        })
    return recap


def _parse_weekly_stats(body: str) -> list[dict]:
    """解析『本週數字』段落內的 bullet（格式：- **數值**——說明）。"""
    return [
        {"value": m.group(1).strip(), "desc": m.group(2).strip()}
        for m in WEEKLY_STAT_RE.finditer(body)
    ]


def _parse_weekly_recap_intro(body: str) -> str:
    """回收小標與回收表之間的盤點摘要一行。舊期用舊小標，抓不到即回空字串（不報錯）。"""
    m = WEEKLY_RECAP_HEADING_RE.search(body)
    if not m:
        return ""
    out: list[str] = []
    for line in body[m.end():].splitlines():
        ls = line.strip()
        if ls.startswith("|"):
            break
        if ls and not ls.startswith("#"):
            out.append(_weekly_strip_bold(ls))
    return " ".join(out).strip()


def _parse_weekly_nextweek_intro(body: str) -> str:
    """『下週看什麼』表格前的引言段（如「每條都立了判準，下週開欄先回收對錯。」）。

    取到第一個 `|` 開頭行之前的非空文字；無引言（表格緊接標題）時回傳空字串。
    **跳過 `#` 開頭的子標題行**——段內子標題（如「### 先回收上週的六條」）是結構，不是引言；
    2026-W31 曾因此把回收小標印在新預告卡片上方，讀者無從分辨哪張表是回頭看、哪張是往前看。
    """
    intro_lines: list[str] = []
    for line in body.splitlines():
        ls = line.strip()
        if ls.startswith("|"):
            break
        if ls.startswith("#"):
            continue
        if ls:
            intro_lines.append(_weekly_strip_bold(ls))
    return " ".join(intro_lines).strip()


def parse_weekly(f: Path) -> dict:
    """週報頁解析（weekly/YYYY-Wnn.md）。

    保留原有欄位（id/pageType/name/preview/markdown）向下相容；額外萃取結構化
    欄位供期刊版面渲染：lede、sections.{headline,discussion,nextweek,numbers}、
    extraSections、footer。任一段解析失敗只印警告、留 None/[]，不中斷整體 build。
    """
    raw = read_md(f)
    lines = raw.splitlines()
    week_id = f.stem  # e.g. "2026-W30"
    name = lines[0].lstrip("# ").strip() if lines else week_id

    # ── 既有欄位：preview（原邏輯不動，向下相容）──────────────────────────────
    preview = ""
    for line in lines[1:]:
        ls = line.strip()
        if not ls or ls.startswith("#") or ls.startswith(">") or ls.startswith("---"):
            continue
        preview = re.sub(r'\*{1,3}([^*\n]+)\*{1,3}', r'\1', ls)
        preview = readable_inline(preview).strip()[:160]
        if preview:
            break

    result: dict = {
        "id": week_id,
        "pageType": "weekly",
        "name": name,
        "preview": preview,
        "markdown": raw,
        "lede": None,
        "sections": {"headline": None, "discussion": None, "nextweek": None, "numbers": None},
        "extraSections": [],
        "footer": None,
    }

    # ── lede：H1 後第一個 "> **本週一句話**：…" ───────────────────────────────
    try:
        m = WEEKLY_LEDE_RE.search(raw)
        if m:
            result["lede"] = _weekly_strip_bold(m.group(1)).strip()
    except Exception as e:
        print(f"  [warn] weekly {f.name}: lede 解析失敗：{e}")

    # ── footer：檔尾『素材涵蓋窗』——先切掉，避免混進「本週數字」段落 body ──────
    content_for_sections = raw
    try:
        fm = WEEKLY_FOOTER_RE.search(raw)
        if fm:
            footer_text = fm.group(1).strip()
            footer_text = _weekly_strip_bold(footer_text)
            footer_text = re.sub(r'`([^`]+)`', r'\1', footer_text)
            result["footer"] = footer_text.strip()
            content_for_sections = raw[:fm.start()]
    except Exception as e:
        print(f"  [warn] weekly {f.name}: footer 解析失敗：{e}")

    # ── 四大段（依內容關鍵字分類，非編號）──────────────────────────────────────
    try:
        for title, body in _split_by_heading(content_for_sections, WEEKLY_H2_RE):
            body = _weekly_clean_trailing_hr(body)
            kind = _classify_weekly_h2(title)

            if kind == "headline":
                result["sections"]["headline"] = {"title": title, "body": body}

            elif kind == "discussion":
                disc = {"title": title, "body": body,
                        "versionNote": None, "official": None, "roundup": None, "deepDive": None,
                        "actions": None}
                try:
                    for sub_title, sub_body in _split_by_heading(body, WEEKLY_H3_RE):
                        sub_body = _weekly_clean_trailing_hr(sub_body)
                        if "本週官方出了什麼" in sub_title:  # W41 起；舊期用下一支
                            disc["official"] = sub_body
                        elif "本週版本" in sub_title:
                            disc["versionNote"] = sub_body
                        elif "討論綜述" in sub_title:
                            disc["roundup"] = sub_body
                        elif "本週要動的事" in sub_title:
                            disc["actions"] = sub_body
                        elif sub_title.startswith("深挖"):
                            dd_title = re.sub(r'^深挖[：:]\s*', '', sub_title).strip()
                            disc["deepDive"] = {"title": dd_title, "body": sub_body}
                except Exception as e:
                    print(f"  [warn] weekly {f.name}: discussion 子段解析失敗：{e}")
                result["sections"]["discussion"] = disc

            elif kind == "nextweek":
                nw = {"title": title, "body": body, "forecasts": [], "recap": [], "intro": "", "recapIntro": "", "recapFrom": ""}
                try:
                    nw["forecasts"] = _parse_weekly_forecasts(body)
                except Exception as e:
                    print(f"  [warn] weekly {f.name}: forecasts 表格解析失敗：{e}")
                try:
                    nw["recap"] = _parse_weekly_recap(body)
                except Exception as e:
                    print(f"  [warn] weekly {f.name}: recap 表格解析失敗：{e}")
                try:
                    nw["intro"] = _parse_weekly_nextweek_intro(body)
                    nw["recapIntro"] = _parse_weekly_recap_intro(body)
                    # 上一期未必是週次減一（W49 缺刊時 W50 回收的是 W48），以回收小標寫的期別為準
                    recap_from = WEEKLY_RECAP_HEADING_RE.search(body)
                    nw["recapFrom"] = recap_from.group(1) if recap_from else ""
                except Exception as e:
                    print(f"  [warn] weekly {f.name}: nextweek intro 解析失敗：{e}")
                result["sections"]["nextweek"] = nw

            elif kind == "numbers":
                nums = {"title": title, "body": body, "stats": []}
                try:
                    nums["stats"] = _parse_weekly_stats(body)
                except Exception as e:
                    print(f"  [warn] weekly {f.name}: stats 解析失敗：{e}")
                result["sections"]["numbers"] = nums

            else:
                result["extraSections"].append({"title": title, "body": body})
    except Exception as e:
        print(f"  [warn] weekly {f.name}: 段落切分失敗：{e}")

    return result


def collect_weekly(weekly_dir: Path) -> tuple[dict, list]:
    """Parse all weekly/*.md under weekly_dir into (weekly_all, weekly_index).

    Returns empty containers when weekly_dir doesn't exist — this is the
    contract the front-end's "尚無週報" empty state depends on (no weekly/
    directory yet is a normal, expected state, not an error)."""
    weekly_all: dict = {}
    weekly_index: list = []
    if not weekly_dir.exists():
        return weekly_all, weekly_index
    for f in sorted(weekly_dir.glob("*.md"), reverse=True):
        try:
            w = parse_weekly(f)
            weekly_all[w["id"]] = w
            weekly_index.append({"id": w["id"], "name": w["name"], "preview": w["preview"]})
        except Exception as e:
            print(f"  [warn] weekly {f.name}: {e}")
    return weekly_all, weekly_index


def parse_wiki(f: Path, page_type: str) -> dict:
    raw = read_md(f)
    lines = raw.splitlines()

    _first = next((l for l in lines if l.strip()), "")
    name = _first.lstrip("# ").strip() or f.stem  # 取首個非空行：frontmatter 後多一空行曾讓 name 變空、全站 wikilink 退化為 slug（2026-09-02）
    entity_id = f.stem

    meta: dict = {
        "id": entity_id,
        "pageType": page_type,
        "name": name,
        "entityType": "",
        "status": "",
        "domain": "",
        "pill": "gray",
        "firstSeen": "",
        "startDate": "",
        "lastUpdated": "",
        "lastNewsUpdate": "",
        "updateFreq": "",
        "parent": "",
        "summary": "",
        "latestHeadline": "",
        "markdown": raw,
    }

    in_summary = False
    summary_lines: list[str] = []

    for raw_line in lines[1:]:
        # 根因修復：CRLF 檔案逐行 split 後行尾仍殘留 \r，一併清掉，避免污染解析值
        line = raw_line.rstrip("\r")
        for field, rx in META_RE.items():
            m = rx.match(line)
            if m:
                # .strip() 涵蓋 \r 與任何欄位值首尾空白，不只限於本次發現的 domain 欄位
                val = m.group(1).strip()
                if field in ("entityType", "type"):
                    meta["entityType"] = val
                else:
                    meta[field] = val

        if line.strip() in SUMMARY_HEADERS:
            in_summary = True
            continue
        if in_summary:
            if line.startswith("## "):
                in_summary = False
            elif line.strip():
                summary_lines.append(line.strip())

    # 後備：SUMMARY_HEADERS 只認「## 現況 / ## 摘要」兩個標題名，任何用其他首節標題的頁面
    # 都會靜默產出空摘要，在 wiki 列表頁變成一張空卡（2026-08-08 發現，當時全庫已有 2 頁中招）。
    # 改為往下退：頂部 delta-first callout → 第一段正文。頁面該叫什麼標題是編輯決定，
    # 不該為了餵這支腳本而被限定。
    if not summary_lines:
        summary_lines = _fallback_summary_lines(raw)

    # first 160 chars of summary（wikilink 先轉可讀文字，避免截斷後懸空斷句）
    raw_summary = readable_inline(" ".join(summary_lines))
    meta["summary"] = raw_summary[:160] + ("…" if len(raw_summary) > 160 else "")
    # headlineDate 只給畫面印在那一句旁邊；排序與新鮮度照舊看 lastNewsUpdate
    meta["latestHeadline"], _said = headline_and_date(raw)
    if _said:
        meta["headlineDate"] = _said
    # 宣告「新鮮度豁免」的頁不吃新聞（例：每週抓一次的外部榜單），「最後新聞更新」依規則永遠不動，
    # 列表拿它當日期就會把昨天才更新的頁排到最後。這種頁改給頁頂 callout 的日期。
    # 不用「最後更新」：純格式修改也會推進它。
    if STALENESS_EXEMPT_RE.search(raw):
        _co = top_callout(raw)
        if _co and _co["date"] > meta["lastNewsUpdate"][:10]:
            meta["snapshotDate"] = _co["date"]
    meta["pill"] = pill_class(meta["status"])
    # 階層角色給前端分流（判準同 scripts/gen_wiki_frontmatter.py 的 page_role）：
    # redirect＝已併回母頁的殼（詳頁不列、推薦不推）、archive＝封存頁、child＝真子題
    _head60 = "\n".join(lines[:60])
    if meta["parent"] and "已併回" in _head60:
        meta["pageRole"] = "redirect"
    elif "-archive" in entity_id:
        meta["pageRole"] = "archive"
    else:
        meta["pageRole"] = "child" if meta["parent"] else ""

    # ── 人物頁新欄位：只給 類型＝person；其餘頁型把 key 拿掉（輸出端不帶，非 null）──
    if meta["entityType"].strip().lower().startswith("person"):
        rel, fn = meta.get("anthropicRel") or None, meta.get("func") or None
        if rel is not None and rel not in VALID_ANTHROPIC_RELS:
            print(f"  WARN: {page_type}/{f.name} 「與 Anthropic」值不在七選一內：{rel!r}（改為 null）")
            rel = None
        if fn is not None and fn not in VALID_PERSON_FUNCS:
            print(f"  WARN: {page_type}/{f.name} 「職能」值不在七選一內：{fn!r}（改為 null）")
            fn = None
        meta["anthropicRel"], meta["func"] = rel, fn
        meta["why"] = meta.get("why") or None
        ident = meta.get("identity") or None
        if ident:
            meta["identitySource"] = "page"
        else:
            ident = identity_from_index_desc(index_descriptions().get(entity_id, "")) or None
            meta["identitySource"] = "index" if ident else None
        meta["identity"] = ident
    else:
        for k in PERSON_FIELDS:
            meta.pop(k, None)

    # ── 防呆：缺少領域欄位、或領域值不在六個標準值內 ──────────────────────────
    if not meta["domain"]:
        print(f"  WARN: {page_type}/{f.name} 缺少「領域」欄位")
    elif meta["domain"] not in VALID_DOMAINS:
        print(f"  WARN: {page_type}/{f.name} 領域值不在標準七選一內：{meta['domain']!r}")

    return meta


# ── 人物頁：最新一句、他牽動哪些事 ─────────────────────────────────────────────
# 歷史記錄寫明「這條其實不是他」的更正，不能當成他的動態
_NOT_THIS_PERSON_RE = re.compile(r"與本頁人物無關|非本人|不得視為本人|身分未確認|未確認是否為本人")
_SOURCE_NOTE_RE = re.compile(r"（(?:來源|僅標題)[^（）]*）")


def person_latest(raw: str, headline: str) -> dict | None:
    """人物的最新一句＋**那句話自己的日期** → {"date","text","eventDate"}；抓不準就回 None（寧可不印）。

    eventDate 給標頭「最後動態」：頁頂動態不一定是最新一件事，取它與歷史記錄最新一條的較晚者，
    寫明與本人無關的條目不算。

    有頁頂動態就用它（headline 即 latest_headline 的結果）；沒有才看歷史記錄裡日期最新的一條，
    而那條若寫明與本人無關，整個不印，不往更舊的找。
    """
    callout = top_callout(raw)
    m = re.search(r"^##\s*歷史記錄\s*$([\s\S]*?)(?=^##\s|\Z)", raw, flags=re.M)
    rows = re.findall(r"^-\s*\*{0,2}(\d{4}-\d{2}-\d{2})\*{0,2}\s*[：:]\s*(.+)$", m.group(1), flags=re.M) if m else []
    if callout:
        own = [d for d, t in rows if not _NOT_THIS_PERSON_RE.search(t)]
        return {"date": callout["date"], "text": headline, "eventDate": max([callout["date"], *own])} if headline else None
    if not rows:
        return None
    date, text = max(rows, key=lambda r: r[0])   # 同日取最上面那條
    if _NOT_THIS_PERSON_RE.search(text):
        return None
    text = readable_inline(re.sub(r"\*{1,3}([^*\n]+)\*{1,3}", r"\1", text)).replace("`", "")
    text = _SOURCE_NOTE_RE.sub("", _first_sentence(text)).strip()
    return {"date": date, "text": text[:160], "eventDate": date} if text else None


RELATED_TOPICS_HEADING = "相關議題"
_AFFECT_LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#([^\]|]+))?(?:\|([^\]]+))?\]\]")


def parse_person_affects(raw: str, by_page: dict) -> list[dict]:
    """人物頁「## 相關議題」→ [{"links":[{"id","pageType","name","anchor"?}], "why"}]。

    只收議題、產品、模型；連到別的人物的條目留在頁底（那是人際關係，頁上另有關聯圖）。
    """
    m = re.search(r"^##\s*" + RELATED_TOPICS_HEADING + r"\s*$([\s\S]*?)(?=^##\s|\Z)", raw, flags=re.M)
    out: list[dict] = []
    for line in (m.group(1) if m else "").splitlines():
        lm = re.match(r"^-\s+((?:\[\[[^\]]+\]\](?:\s*[、,，／/]\s*)?)+)\s*(.*)$", line)
        if not lm:
            continue
        links = []
        for page, anchor, label in _AFFECT_LINK_RE.findall(lm.group(1)):
            it = by_page.get(page.strip().split("/")[-1])
            if not it or "identity" in it:
                continue
            link = {"id": it["id"], "pageType": it["pageType"], "name": label.strip() or it["name"]}
            if anchor:
                link["anchor"] = anchor.strip()
            links.append(link)
        if not links:
            continue
        why = lm.group(2).strip()
        wrapped = re.fullmatch(r"（(.*)）", why)
        why = wrapped.group(1) if wrapped else re.sub(r"^[—–\-：:]+\s*", "", why)
        out.append({"links": links, "why": readable_inline(why.replace("**", "")).replace("`", "").strip()})
    return out


# ── Digest parser ─────────────────────────────────────────────────────────────

SECTION_EMOJI = {"🔔": "bulletin", "⭐": "topStories", "🔧": "techUpdates", "📰": "mediaReports",
                 "💬": "discussions", "💰": "billing", "📌": "focus",
                 # 🧭 專頁雷達（2026-08-13 起，Topic Watch 定向抓取）——獨立區塊，不混入正文六區。
                 # 📡 來源狀態必須也列入：否則它的表格行會被當成前一區最後一則故事的 body
                 # （2026-08-14 症狀：專頁雷達條目跑進「付費方案動態」，來源表黏在最後一條底下）。
                 "🧭": "topicRadar", "📡": "sourceStatusSection"}

# 專頁雷達每行：`- **[標題](url)** — 一句話說明（→ 專頁 slug）`
TOPIC_RADAR_RE = re.compile(
    r"^-\s+\*\*\[(.+?)\]\((.+?)\)\*\*\s*(?:[—–-]+\s*(.*?))?\s*(?:[（(]→\s*([\w./-]+)\s*[）)])?\s*$"
)

SENTIMENT_RE = re.compile(r"`情緒：(.+?)`")
# star stories start with "⭐ **[Title](url)**" — strip any leading emoji/chars before **
STORY_RE = re.compile(r"\*\*\[(.+?)\]\((.+?)\)\*\*")
# source/timestamp line — two sentiment styles observed in real news/*.md:
#   舊格式（如 2026-04-26/27）：`Source` · MM/DD HH:MM UTC · `情緒：😊 正面`（反引號包住、前有額外 ·）
#   現行格式（2026-07 起）：    `Source` · MM/DD HH:MM UTC 情緒：😤          （裸文字，無反引號、無額外 ·）
# group(3) = 舊格式的情緒值，group(4) = 現行格式的情緒值；兩者最多命中一個。
SOURCE_RE = re.compile(
    r"^`(.+?)`\s*·\s*(.+?)(?:\s*UTC)?"
    r"(?:\s*·\s*`情緒[：:]\s*(.+?)`"
    r"|\s*情緒[：:]\s*(.+?))?"
    r"\s*$"
)
# 聚焦行：`- **[標籤]** 說明`。標籤後的空白容忍缺漏——`**[持續追蹤]**（續 MM-DD）` 這種
# 緊貼全形括號的寫法曾讓整則從網站消失（09-25、10-06、12-22 各掉一則）。
# 兩種不是聚焦的行要擋在外面：標籤後接冒號的是定義句（07-17、07-18 混進聚焦區的
# 「選材門檻」說明），整行只有粗體沒有說明的是小標。標籤內不得有 `*`，免得回溯時
# 把定義句裡的第二組粗體當成標籤結尾。
# scripts/check_focus.py 匯入這條 regex 當寫入閘，兩邊不會各寫各的。
FOCUS_RE    = re.compile(r"^(?:-\s+)?\*\*([^*]+?)\*\*(?!\s*[：:])\s*(\S.*)")
# 舊格式：今日聚焦行內直接嵌完整 URL，如 "（ref: https://...）"。
FOCUS_REF_RE = re.compile(r"（ref:\s*(https?://[^\s（）)]+)[）)]")
# 中期格式（2026-07-24～2026-09-03，見 digest.py::reformat_presentation）：行內只留編號
# 引用 "[N]"，完整 URL 移到檔尾「今日聚焦參考連結」清單，須另外解析還原。
FOCUS_NUM_RE = re.compile(r"\[(\d+)\]")
# 現行格式（2026-09-04 起，冷讀者 review 改版）：句末行內 markdown 連結
# `（[來源名](url)）`，多則頓號並列。抽 URL 進 ref_urls（餵 focus badge 與典藏頁
# 標籤），顯示文字把整個括號連結群移除——app.js 的 focus text 是純轉義不渲染
# markdown，不移除會印出字面 `（[HN](https://…)）`。
FOCUS_INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://(?:[^\s()]|\([^\s()]*\))+)\)")
FOCUS_INLINE_GROUP_RE = re.compile(
    r"[（(]\s*(?:\[[^\]]+\]\(https?://(?:[^\s()]|\([^\s()]*\))+\)\s*[、,，]?\s*)+[）)]"
)
FOCUS_REF_LIST_RE = re.compile(
    r"今日聚焦參考連結[：:]\**\s*\n((?:\d+\.\s+\S+\s*\n?)+)"
)
FOCUS_REF_LIST_ITEM_RE = re.compile(r"^\d+\.\s+(\S+)\s*$", re.MULTILINE)
SOURCE_TABLE_RE = re.compile(r"^\|\s*(.+?)\s*\|\s*(✅|❌)\s*\|\s*(\d+)\s*\|")


def parse_digest(f: Path) -> dict:
    raw = read_md(f)
    lines = raw.splitlines()
    date_str = f.stem  # YYYY-MM-DD

    result: dict = {
        "date": date_str,
        "generatedAt": "",
        "articleCount": 0,
        "sourceCount": "",
        "bulletin": "",
        "topStories": [],
        "techUpdates": [],
        "mediaReports": [],
        "discussions": [],
        "billing": [],
        "focus": [],
        "topicRadar": [],
        "sourceStatus": [],
        "preview": "",
    }

    # header line: **日期：** … | **來源：** … | **文章數：** … | **更新時間：** …
    # 分隔符實際上有兩種：真實 news/*.md 一律用純 "|"；digest.py 原始碼另有一支
    # "&nbsp;|&nbsp;" 版本（目前尚未有任何實檔採用，但保留相容不吃虧）——兩者都要停。
    header_re = re.compile(r"\*\*文章數[：:]\*\*\s*(\d+)")
    gen_re = re.compile(r"\*\*更新時間[：:]\*\*\s*(.+)")
    src_count_re = re.compile(r"\*\*來源[：:]\*\*\s*(.+?)(?:\s*[|&]|$)")

    current_section: str | None = None
    current_story: dict | None = None
    current_body: list[str] = []
    focus_ref_nums: list[list[int]] = []  # 新格式 [N] 編號，索引對齊 result["focus"]

    def flush_story():
        nonlocal current_story, current_body
        if current_story and current_section and current_section != "focus":
            current_story["body"] = " ".join(current_body).strip()
            result[current_section].append(current_story)
        current_story = None
        current_body = []

    for line in lines:
        # header metadata
        m = header_re.search(line)
        if m:
            result["articleCount"] = int(m.group(1))
        m = gen_re.search(line)
        if m:
            result["generatedAt"] = m.group(1).strip()
        m = src_count_re.search(line)
        if m:
            result["sourceCount"] = m.group(1).strip()

        # section header
        for emoji, key in SECTION_EMOJI.items():
            if re.match(rf"^(?:#+\s+)?{re.escape(emoji)}\s+(?!\*\*\[)", line):
                flush_story()
                current_section = key
                break
        else:
            if current_section is None:
                continue

            # source status table — check before focus handling so it works in any section
            m = SOURCE_TABLE_RE.match(line)
            if m:
                src_name, status_icon, count = m.group(1), m.group(2), m.group(3)
                if src_name.strip() not in ("來源", "---", "------"):
                    result["sourceStatus"].append({
                        "name": src_name.strip(),
                        "ok": status_icon == "✅",
                        "count": int(count),
                    })
                continue

            # bulletin — single line of plain text
            if current_section == "bulletin":
                stripped = line.strip()
                if stripped and not stripped.startswith("#") and not stripped.startswith("---"):
                    if not result["bulletin"]:
                        result["bulletin"] = stripped
                continue

            # 專頁雷達：每行一條 bullet，無來源行；讀者需看到「這是為哪個專頁抓的」
            if current_section == "topicRadar":
                m = TOPIC_RADAR_RE.match(line.strip())
                if m:
                    result["topicRadar"].append({
                        "title": m.group(1), "url": m.group(2),
                        "body": (m.group(3) or "").strip(),
                        "topic": (m.group(4) or "").strip(),
                    })
                continue
            if current_section == "sourceStatusSection":
                continue  # 表格行已在上方 SOURCE_TABLE_RE 處理

            # focus items
            if current_section == "focus":
                m = FOCUS_RE.match(line)
                if m:
                    tag, text_raw = m.group(1).strip(), m.group(2).strip()
                    ref_urls = FOCUS_REF_RE.findall(text_raw)  # 舊格式：行內完整 URL
                    ref_nums = [int(n) for n in FOCUS_NUM_RE.findall(text_raw)]  # 中期格式：[N] 編號
                    # 現行格式（2026-09-04 起）：行內 markdown 連結——先抽 URL 再整群移除
                    ref_names = [n for n, _ in FOCUS_INLINE_LINK_RE.findall(text_raw)]  # 來源名，網站 hover 用
                    ref_urls += [u for _, u in FOCUS_INLINE_LINK_RE.findall(text_raw)]
                    text = FOCUS_INLINE_GROUP_RE.sub("", text_raw)
                    text = FOCUS_INLINE_LINK_RE.sub(r"\1", text)  # 群外落單連結：留來源名
                    text = FOCUS_REF_RE.sub("", text)
                    text = FOCUS_NUM_RE.sub("", text).strip()
                    text = re.sub(r"\s+([。．.，,])", lambda m: m.group(1), text)  # 半形括號群移除後的收尾空白
                    result["focus"].append({"tag": tag, "text": text, "ref_urls": ref_urls,
                                            "ref_names": ref_names if len(ref_names) == len(ref_urls) else []})
                    focus_ref_nums.append(ref_nums)
                continue

            # story title line: **[Title](url)** (may be preceded by ⭐ or other chars)
            m = STORY_RE.search(line)
            if m:
                flush_story()
                title = m.group(1)
                # 修復缺左括號的標題（如「BUG] xxx」）：日報產生時 LLM 偶爾把
                # 標題自身的開頭方括號併入連結語法吞掉（**[BUG] t](url)**）。
                # 判準：第一個 ] 之前沒有任何 [ → 補回開頭的 [。
                if ']' in title and '[' not in title.split(']', 1)[0]:
                    title = '[' + title
                current_story = {"title": title, "url": m.group(2),
                                  "source": "", "time": "", "sentiment": "", "body": ""}
                current_body = []
                continue

            # source / timestamp line
            if current_story:
                m = SOURCE_RE.match(line.strip())
                if m:
                    current_story["source"] = m.group(1).strip()
                    current_story["time"] = m.group(2).strip()
                    sentiment = m.group(3) or m.group(4)
                    if sentiment:
                        current_story["sentiment"] = sentiment.strip()
                    flush_story()
                    continue
                # body text
                if line.strip() and not line.startswith("#") and not line.startswith("---"):
                    current_body.append(line.strip())

    flush_story()

    # ── 新格式：解析檔尾「今日聚焦參考連結」清單，把 [N] 編號還原成實際 URL ──
    # 舊格式檔案沒有這份清單（FOCUS_REF_LIST_RE 找不到就整段跳過），focus_ref_nums
    # 對應的 ref_nums 全空，等同無操作。
    ref_list_m = FOCUS_REF_LIST_RE.search(raw)
    if ref_list_m:
        ref_list = FOCUS_REF_LIST_ITEM_RE.findall(ref_list_m.group(1))
        for focus_item, nums in zip(result["focus"], focus_ref_nums):
            for n in nums:
                if 1 <= n <= len(ref_list):
                    focus_item["ref_urls"].append(ref_list[n - 1])

    # preview：優先取「今日聚焦」第一條（編輯已判定當日最重要的事），
    # 沒有聚焦才退回第一則重點話題標題——避免典藏頁用離題條目當當日門面
    # （2026-07-28 讀者 review：07-22 曾以「space economy SIM in Rust」代表當日）。
    if result["focus"]:
        # 第一則若是續報，開頭的「（續 MM-DD）」是給聚焦區看的標記，當摘要開頭沒有意義
        result["preview"] = re.sub(r"^（續 \d{2}-\d{2}）\s*", "", result["focus"][0]["text"])[:160]
    elif result["topStories"]:
        result["preview"] = result["topStories"][0]["title"]
    elif result["techUpdates"]:
        result["preview"] = result["techUpdates"][0]["title"]

    # ── Post-process: assign focusTags to each story ─────────────────────────
    # Google News RSS URLs have unstable base64 tails; normalize to first 100 chars.
    def _norm(url: str) -> str:
        u = url.rstrip("/")
        return u[:100] if "news.google.com" in u else u

    url_tag: dict[str, str] = {}
    for f in result["focus"]:
        for u in (f.get("ref_urls") or []):
            url_tag[u] = f["tag"]
            url_tag[_norm(u)] = f["tag"]

    for sec in ("topStories", "techUpdates", "mediaReports", "discussions", "billing"):
        for s in result[sec]:
            su = s.get("url", "")
            tag = url_tag.get(su) or url_tag.get(_norm(su)) or ""
            s["focusTags"] = [tag] if tag else []

    return result


# ── 讀者版日報（daily/YYYY-MM-DD.md）──────────────────────────
# 2026-09-12 日報改版「乙」：讀者版回答「今天 wiki 學到什麼」，六領域分節；原料 news/*.md 照產照存
# （溯源用），讀者版日期只保留它的今日聚焦與重點話題上站（乙-2），其餘新聞區塊不畫。
# 2026-09-13 改版「丙」：讀者版不再由 LLM 讀 wiki diff 重新消化，改由 scripts/build_reader_digest.py
# 把各頁頂部當日（括號日期＝TARGET_DATE）的 callout 原樣搬出來——每個事實只有一個家（頁頂 callout），
# 日報是它們按六領域排好的投影。每頁一個 `### [[頁名|頁面標題]]` 小節，底下是 callout 原文。
# 規格端住 `.claude/skills/reader-digest/references/format.md`（步驟在 `.claude/skills/reader-digest/SKILL.md`），
# 其「機械契約字串」表與本段互相指認並登記 .claude/review-registry.json 的 sync_pairs——
# 節名或標記行改了而這裡沒跟，該領域整段靈默消失（同 2026-08-14 區塊 emoji 的死法）。

READER_TITLE_RE = re.compile(r"^#\s+(\d{4}-\d{2}-\d{2})\s+今天 wiki 學到什麼\s*$", re.MULTILINE)
# 無新知行：`> 今日 wiki 無新知（YYYY-MM-DD）`——wiki 當日零實質改動時的唯一內容
READER_NO_NEWS_RE = re.compile(r"^>\s*今日 wiki 無新知（(\d{4}-\d{2}-\d{2})）\s*$", re.MULTILINE)
# 六個領域節名——順序即版面順序；emoji 與 wiki 標頭「領域」欄同源。
# 沒有內容的領域整節省略（規格），解析端也不留空殼。
READER_DOMAIN_SECTIONS = [
    ("🛠️ 功能",      "features"),
    ("🤖 模型",      "models"),
    ("💼 商業",      "commercial"),
    ("🏛️ 安全政策",  "safetyPolicy"),
    ("🌐 社群",      "community"),
    ("👤 人物",      "people"),
]
READER_H2_RE = re.compile(r"^##\s+(.+?)\s*$")
# daily/ 頂部兩節（產生器從 news/ 搬來給 Obsidian 讀者看的）：解析端認得但不收——
# 網站上這兩節的資料取自 news/ 解析結果（focus 帶標籤與 ref_urls、readerTopStories 剔重），不重複解析
READER_PASSTHROUGH_SECTIONS = {"📌 今日聚焦", "⭐ 重點話題"}
# 頁面小節 `### [[頁名|頁面標題]]`——一頁一節，別名是頁面 H1（前端仍以 wikiPageName 為準）
READER_PAGE_RE = re.compile(r"^###\s+\[\[([^\]|]+?)(?:\|([^\]]*))?\]\]\s*$")
# callout 首行 `> **標籤**（YYYY-MM-DD…）`——標籤自由（最新動態／最新判讀／本週衝擊…），
# 日期是「這則 callout 是哪天覆寫的」；與 build_reader_digest.CALLOUT_RE 同形
# 丙-3（2026-09-13）：日報裡不印日期（產生器剝掉），首行只剩 `> **標籤**`；帶日期的舊檔仍認得
READER_CALLOUT_RE = re.compile(r"^>\s*\*\*([^*\n]+?)\*\*\s*(?:（(\d{4}-\d{2}-\d{2})[^）\n]*）)?(.*)$")
READER_WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")


def _reader_item_from_block(page: str, name: str, quote_lines: list[str]) -> dict:
    """一個頁面小節 → item。quote_lines 是去掉 `>` 前綴後的 callout 原文行。"""
    label, date_str, body = "", "", list(quote_lines)
    if body:
        m = READER_CALLOUT_RE.match("> " + body[0])
        if m:
            label, date_str = m.group(1).strip(), (m.group(2) or "")
            rest = m.group(3).strip()
            body = ([rest] if rest else []) + body[1:]
    return {
        "page": page,
        "name": name,
        "label": label,
        "date": date_str,
        "body": "\n".join(body).strip(),
    }


def parse_reader_digest(f: Path) -> dict:
    """daily/YYYY-MM-DD.md → 讀者版 payload（掛進該日 digest JSON 的 `reader` 欄）。

    sections[].items[] 每個 item 是一頁：page（wiki 路徑）、name（頁面標題）、label／date
    （callout 首行的標籤與日期）、body（callout 其餘原文，markdown，前端用 mdToHtml 渲染）。"""
    raw = read_md(f)
    date_str = f.stem
    result: dict = {"date": date_str, "summary": "", "noNews": False,
                    "sections": [], "itemCount": 0}

    m = READER_NO_NEWS_RE.search(raw)
    if m:
        result["noNews"] = True
        result["summary"] = f"今日 wiki 無新知（{m.group(1)}）"
        return result

    by_label = dict(READER_DOMAIN_SECTIONS)
    current: dict | None = None
    page: tuple[str, str] | None = None
    quote: list[str] = []

    def flush():
        nonlocal page, quote
        if current is not None and page is not None and quote:
            current["items"].append(_reader_item_from_block(page[0], page[1], quote))
        page, quote = None, []

    for line in raw.splitlines():
        h = READER_H2_RE.match(line)
        if h:
            flush()
            label = h.group(1).strip()
            key = by_label.get(label)
            if key:
                current = {"label": label, "key": key, "items": []}
                result["sections"].append(current)
            else:
                current = None  # 不認得的節名（含頂部兩節）：其下內容不收，不靈默走進前一節
            continue
        pm = READER_PAGE_RE.match(line)
        if pm:
            flush()
            page = (pm.group(1).strip(), (pm.group(2) or "").strip())
            continue
        stripped = line.strip()
        if not stripped:
            continue
        # 總結句：標題下、第一個領域節之前的 `>` 引述（丙版產生器不寫，手寫時仍認得）
        if current is None and page is None and stripped.startswith(">"):
            if not result["summary"]:
                result["summary"] = stripped.lstrip(">").strip()
            continue
        if page is not None and stripped.startswith(">"):
            quote.append(stripped[1:].strip())
    flush()

    result["sections"] = [sec for sec in result["sections"] if sec["items"]]
    result["itemCount"] = sum(len(sec["items"]) for sec in result["sections"])
    return result


READER_TOP_STORIES_MAX = 5


def reader_top_stories(d: dict) -> list:
    """讀者版日期的 ⭐ 重點話題：剔掉 URL 已在 📌 今日聚焦 ref_urls 裡的（聚焦已經講過），前 5 則。
    與 build_reader_digest.top_stories_minus_focus 同一套規則，那邊產 daily/ 檔，這邊產網站資料。"""
    focus_urls = {u for f in d.get("focus", []) for u in f.get("ref_urls", [])}
    return [s for s in d.get("topStories", []) if s.get("url") not in focus_urls][:READER_TOP_STORIES_MAX]


def reader_preview(r: dict) -> str:
    """當日沒有聚焦時的日報卡片 preview：有總結句用總結句；沒有（丙版產生器不寫）就拿第一頁的頁名＋callout 首句。"""
    if r.get("summary"):
        return r["summary"]
    for sec in r.get("sections", []):
        for it in sec["items"]:
            first = strip_markdown_to_text(it.get("body", "")).split("\n")[0].strip().lstrip("-*• ").strip()
            if first:
                return f"{it.get('name') or it.get('page')}：{first}"
    return ""


def collect_reader_digests(daily_dir: Path) -> dict:
    out: dict = {}
    for f in sorted(daily_dir.glob("*.md")):
        try:
            out[f.stem] = parse_reader_digest(f)
        except Exception as e:
            print(f"  [warn] reader digest {f.name}: {e}")
    return out


def empty_digest(date_str: str) -> dict:
    """讀者版存在但當日原料缺席時的底座（例：手寫樣本、原料已過期）。"""
    return {"date": date_str, "generatedAt": "", "articleCount": 0, "sourceCount": "",
            "bulletin": "", "topStories": [], "techUpdates": [], "mediaReports": [],
            "discussions": [], "billing": [], "focus": [], "topicRadar": [],
            "sourceStatus": [], "preview": ""}


def attach_reader_digests(digest_all: dict, reader_all: dict) -> None:
    """有讀者版的日期：digest JSON 掛上 `reader`，前端改渲染讀者版。
    沒有的日期（改版日之前）一字不動，歷史頁照舊的 news/ 解析結果渲染。
    原料欄位（sourceStatus / articleCount）在兩種日期上都保留——它們是 lint 6e
    來源健康檢查與 pipeline-change-check 的量測面板，不是讀者看得到的內容。"""
    for date_str, r in reader_all.items():
        d = digest_all.get(date_str)
        if d is None:
            d = empty_digest(date_str)
            digest_all[date_str] = d
        d["reader"] = r
        d["readerTopStories"] = reader_top_stories(d)
        # 典藏列的摘要：當日有聚焦就留聚焦第一則（parse_digest 已填好），
        # 沒有聚焦才用讀者版第一頁。第一頁只是站內連結數最高的頁，常是旗標清單或
        # 互動數更新，代表不了當天（12-22 Opus 5.6 發布日曾以旗標清單異常當門面）。
        if not d.get("focus"):
            pv = reader_preview(r)
            if pv:
                d["preview"] = pv[:160]


def reader_search_text(r: dict, d: dict | None = None) -> str:
    """讀者版日期的搜尋文字：讀者版全文，加上該日仍上站的今日聚焦與重點話題標題（乙-2）。
    其餘新聞區塊（技術更新／媒體／討論／付費）不上站，也不索引——搜到卻看不到是死連結。"""
    segs = [r.get("summary", "")]
    for sec in r.get("sections", []):
        for it in sec["items"]:
            segs.append(f"{it.get('name', '')}；{it.get('label', '')}；{strip_markdown_to_text(it.get('body', ''))}")
    if d:
        segs.extend(f["text"] for f in d.get("focus", []) if f.get("text"))
        tops = d.get("readerTopStories")
        if tops is None:
            tops = reader_top_stories(d)
        segs.extend(s["title"] for s in tops if s.get("title"))
    return "；".join(x for x in segs if x)


# ── Build ─────────────────────────────────────────────────────────────────────

def build():
    make_console_safe()
    # ── Internal wikilink dead-link check (free, runs every build) ───────────
    all_wiki_md = sorted(WIKI_DIR.glob("*.md")) + sorted(WIKI_ENTITIES.glob("*.md")) + sorted(WIKI_TOPICS.glob("*.md"))
    # 錨點檢查另外補掃 weekly/——`[[頁#錨點]]` 也會出現在週報裡（2026-09-05 model-comparison
    # 健檢 §8.2 實測：weekly/ 內錨點連結 1 個，先前完全沒被掃到）。不可併入 all_wiki_md 本身，
    # 否則 check_wikilinks() 會對 weekly/ 裡的 news/ 連結誤報斷鏈。
    # daily/ 讀者版也掃：它的每一條都以 [[頁名]] 指向當日被改的 wiki 頁，指錯就是斷鏈。
    daily_md = sorted(DAILY_DIR.glob("*.md"))
    anchor_scan = all_wiki_md + sorted(WEEKLY_DIR.glob("*.md")) + daily_md
    _broken = check_wikilinks(all_wiki_md + daily_md)
    _anchor = check_wikilink_anchors(anchor_scan)
    print(f"wikilink 健檢合計：斷鏈 WARN {_broken}／錨點 WARN {_anchor}（此行供 lint 心跳抄錄——WARN 要有消費端）")

    # 解析失敗 = 該頁在網站上直接消失。原本只印一行 [warn] 就繼續，build 照樣 exit 0，
    # 於是「少了一頁」沒有任何人會發現（2026-08-08：標頭領域欄一個全形斜線就讓整頁蒸發，
    # 而輸出只差在 53 vs 54 個檔）。改為蒐集後統一致命，讓 gate_web_build 攔得到。
    wiki_parse_failures: list[str] = []

    # 錨點失效併入同一組致命集合（2026-09-05 §8.2 裁決：改為致命，不再只印 WARN）——
    # 錨點打錯字會讓讀者點過去落在頁首，且今天的存量成本是 0（實測 wiki 20 個、
    # weekly 1 個錨點連結全部有效），把它擋在 pipeline 之外遠比事後才發現划算。
    if _anchor:
        wiki_parse_failures.append(f"錨點健檢：{_anchor} 筆 [[頁面#錨點]] 指向的標題不存在（見上方明細）")

    entities = []
    for f in sorted(WIKI_ENTITIES.glob("*.md")):
        try:
            entities.append(parse_wiki(f, "entity"))
        except Exception as e:
            wiki_parse_failures.append(f"entity {f.name}: {e}")

    topics = []
    for f in sorted(WIKI_TOPICS.glob("*.md")):
        try:
            topics.append(parse_wiki(f, "topic"))
        except Exception as e:
            wiki_parse_failures.append(f"topic {f.name}: {e}")

    # 產品 × 功能對照表：🛠️ 分頁整個靠它，解析失敗與頁面解析失敗同等致命
    product_matrix = None
    _pm_file = WIKI_TOPICS / PRODUCT_MATRIX_PAGE.name  # 呼叫時才解析路徑（測試會換掉 WIKI_TOPICS）
    _index_md = WIKI_DIR / "index.md"
    _pm_listed = _index_md.exists() and "[[topics/anthropic-product-matrix]]" in _index_md.read_text(encoding="utf-8-sig")
    try:
        if not _pm_file.exists() and not _pm_listed:
            # index 沒登記這頁＝這份 wiki 本來就沒有對照表（最小夾具）；🛠️ 分頁退回列表。
            # index 有登記卻找不到檔 → 照常進 parse 報「不存在」、致命
            raise FileNotFoundError
        product_matrix = parse_product_matrix(_pm_file)
        product_matrix["tracking"], _pm_warns = build_matrix_tracking(product_matrix, entities, topics, WIKI_RADAR)
    except FileNotFoundError:
        print("WARN: wiki/index.md 未登記 topics/anthropic-product-matrix，🛠️ 分頁退回列表")
    except Exception as e:
        wiki_parse_failures.append(f"product matrix {PRODUCT_MATRIX_PAGE.name}: {e}")
    else:
        # 警告在 try 外印：print 失敗不該被當成解析失敗
        for _w in _pm_warns:
            print(f"WARN: {_w}")
    for _it in entities + topics:
        if _it.get("matrixRole") and not matrix_role_main(_it["matrixRole"]):
            print(f"WARN: {_it['id']} 的對照角色「{_it['matrixRole']}」主詞不在 {MATRIX_ROLES}")

    if wiki_parse_failures:
        print("ERROR: 下列 wiki 頁面解析失敗，會從網站上整頁消失：")
        for msg in wiki_parse_failures:
            print(f"  - {safe_console(msg)}")
        sys.exit(1)

    digest_all: dict = {}
    for f in sorted(NEWS_DIR.glob("*.md"), reverse=True):
        try:
            d = parse_digest(f)
            digest_all[d["date"]] = d
        except Exception as e:
            print(f"  [warn] digest {f.name}: {e}")

    # ── 已沉澱徽章（按 source_attribution 帳本比對）／今日 wiki 動態 ──
    attach_sedimented_badges(digest_all, entities, topics)

    # ── 讀者版日報：有 daily/<date>.md 的日期，網站日報頁改渲染讀者版 ──────
    reader_all = collect_reader_digests(DAILY_DIR)
    attach_reader_digests(digest_all, reader_all)

    # ── 投資訊號：最新判讀日期對得上的那天，日報頁末尾加一則 💰 條目 ──────────
    # 讀者版的日期不注入：市場記者的判讀本就是當日 wiki diff 的一部分，
    # 由讀者版自己寫在 💼 商業節末一條——注入與自寫擇一，不要雙份。
    _signal = parse_market_signal(market_signal_pages())
    if _signal and _signal["date"] in reader_all:
        _signal = None
    attach_market_signal(digest_all, _signal)

    digest_index: list = []
    for date_str in sorted(digest_all.keys(), reverse=True):
        d = digest_all[date_str]
        r = d.get("reader")
        digest_index.append({
            "date": date_str,
            "kind": "reader" if r else "news",
            "articleCount": d["articleCount"],
            "itemCount": r["itemCount"] if r else 0,
            "preview": d["preview"],
            "topCount": len(d["topStories"]),
        })

    # ── Parse weekly reports (weekly/YYYY-Wnn.md) ─────────────────────────────
    weekly_all, weekly_index = collect_weekly(WEEKLY_DIR)

    # ── Parse feature radar (root-level wiki doc) ─────────────────────────────
    radar = None
    if WIKI_RADAR.exists():
        try:
            radar = parse_radar(WIKI_RADAR)
        except Exception as e:
            print(f"  [warn] feature-radar: {e}")

    root_pages = []
    for _f in sorted(WIKI_DIR.glob("*.md")):
        if _f.stem in ROOT_PAGE_NO_PRODUCT:
            continue
        try:
            root_pages.append(parse_root_page(_f))
        except Exception as e:
            print(f"  [warn] root page {_f.stem}: {e}")

    # ── Enrich enterprise-tool-tracker with matrix data ──────────────────────
    tracker_md = ROOT / "wiki" / "topics" / "enterprise-tool-tracker.md"
    tracker_data = parse_enterprise_tracker(tracker_md)
    if tracker_data:
        for t in topics:
            if t["id"] == "enterprise-tool-tracker":
                t["enterpriseTracker"] = tracker_data
                break

    # ── 產品漏洞頁：版本對照框（資料在已知問題頁與 claude-code 頁，這裡只搬運）──────
    _by_page = {it["id"]: it for it in entities + topics}
    _vuln_page, _vuln_src = _by_page.get(VULN_TARGET_PAGE), _by_page.get(VULN_SOURCE_PAGE)
    if _vuln_page and _vuln_src:
        _vuln, _vuln_warns = parse_vuln_fixes(_vuln_src["markdown"])
        if _vuln:
            _vuln["channels"] = parse_cc_channels((_by_page.get("claude-code") or {}).get("markdown", ""))
            if not _vuln["channels"]:
                _vuln_warns.append("entities/claude-code 讀不到 npm stable 版號，對照框不顯示目前穩定版")
            _vuln_page["vulnCheck"] = _vuln
        for _w in _vuln_warns:
            print(f"WARN: {safe_console(_w)}")

    # ── 版本頁：通道現況一行（與漏洞對照框同一個來源）──────────────────────────
    if "claude-code-releases" in _by_page:
        _ch = parse_cc_channels((_by_page.get("claude-code") or {}).get("markdown", ""))
        if _ch:
            _by_page["claude-code-releases"]["ccChannels"] = _ch

    # ── 人物頁：最新一句、他牽動哪些事 ──────────────────────────────────────
    for _it in entities:
        if "identity" not in _it or _it["pageRole"]:
            continue
        _pl = person_latest(_it["markdown"], _it["latestHeadline"])
        if _pl:
            _it["personLatest"] = _pl
        _af = parse_person_affects(_it["markdown"], _by_page)
        if _af:
            _it["affects"] = _af

    # ── 模型頁：身分標籤與陣容條 ────────────────────────────────────────────
    model_lineup = None
    if MODEL_COMPARISON_PAGE in _by_page:
        model_lineup, _ml_warns = build_model_lineup(entities, _by_page[MODEL_COMPARISON_PAGE]["markdown"])
        for _w in _ml_warns:
            print(f"WARN: {safe_console(_w)}")

    # ── 投資訊號母頁：頁頂時間軸的事件；子頁列表的一句話改取最新一則判讀 ──────
    market_events = parse_market_events()
    _market_ids = {f.stem for f in market_signal_pages()}
    _archive_raw = read_md(MARKET_ARCHIVE_PAGE) if MARKET_ARCHIVE_PAGE.exists() else ""
    for t in topics:
        if t["id"] in _market_ids and t["id"] != "market-signals":
            _settled = parse_market_settled(t["markdown"], _archive_raw)
            if _settled:
                t["marketSettled"] = _settled
        if t["id"] == "market-signals" and market_events:
            t["marketEvents"] = market_events
        if t["id"] == "market-signals":
            _roadmap = parse_market_roadmap()
            if _roadmap:
                t["marketRoadmap"] = _roadmap
            _latest = parse_market_latest(market_signal_pages())
            if _latest:
                t["marketLatest"] = _latest
        if t["id"] in _market_ids and t["id"] != "market-signals" and not t.get("latestHeadline"):
            _sig = parse_market_signal(ROOT / "wiki" / "topics" / f"{t['id']}.md")
            if _sig:
                # 這幾頁沒有時序節，原本退回頁首第一段——五頁全是同一句免責聲明
                t["latestHeadline"] = f"{_sig['date'][5:]} {_sig['title']}"
                t["headlineDate"] = _sig["date"]

    # ── Write per-wiki JSON files (full content including markdown) ──────────
    OUT_WIKI_DIR.mkdir(parents=True, exist_ok=True)
    existing_wiki_ids = {f.stem for f in OUT_WIKI_DIR.glob("*.json")}
    current_wiki_ids  = {item["id"] for item in entities + topics}
    if radar:
        current_wiki_ids.add(radar["id"])  # prevent stale-cleanup of feature-radar.json
    current_wiki_ids |= {rp["id"] for rp in root_pages}
    for stale in existing_wiki_ids - current_wiki_ids:
        (OUT_WIKI_DIR / f"{stale}.json").unlink()
        print(f"  [clean] removed stale wiki/{stale}.json")
    for item in entities + topics:
        with (OUT_WIKI_DIR / f"{item['id']}.json").open("w", encoding="utf-8") as fp:
            json.dump(item, fp, ensure_ascii=False, indent=2)
    if radar:
        with (OUT_WIKI_DIR / "feature-radar.json").open("w", encoding="utf-8") as fp:
            json.dump(radar, fp, ensure_ascii=False, indent=2)
    for rp in root_pages:
        with (OUT_WIKI_DIR / f"{rp['id']}.json").open("w", encoding="utf-8") as fp:
            json.dump(rp, fp, ensure_ascii=False, indent=2)

    # ── Write per-digest JSON files ───────────────────────────────────────────
    OUT_DIGEST_DIR.mkdir(parents=True, exist_ok=True)
    existing_digest_dates = {f.stem for f in OUT_DIGEST_DIR.glob("*.json")}
    current_digest_dates  = set(digest_all.keys())
    for stale in existing_digest_dates - current_digest_dates:
        (OUT_DIGEST_DIR / f"{stale}.json").unlink()
        print(f"  [clean] removed stale digest/{stale}.json")
    for date_str, d in digest_all.items():
        with (OUT_DIGEST_DIR / f"{date_str}.json").open("w", encoding="utf-8") as fp:
            json.dump(d, fp, ensure_ascii=False, indent=2)

    # ── Write per-weekly JSON files ────────────────────────────────────────────
    OUT_WEEKLY_DIR.mkdir(parents=True, exist_ok=True)
    existing_weekly_ids = {f.stem for f in OUT_WEEKLY_DIR.glob("*.json")}
    current_weekly_ids  = set(weekly_all.keys())
    for stale in existing_weekly_ids - current_weekly_ids:
        (OUT_WEEKLY_DIR / f"{stale}.json").unlink()
        print(f"  [clean] removed stale weekly/{stale}.json")
    for week_id, w in weekly_all.items():
        with (OUT_WEEKLY_DIR / f"{week_id}.json").open("w", encoding="utf-8") as fp:
            json.dump(w, fp, ensure_ascii=False, indent=2)

    # ── Write slim data.js (no markdown, no DIGEST_ALL) ───────────────────────
    def slim(item):
        return {k: v for k, v in item.items() if k not in ("markdown", "vulnCheck", "affects", "marketSettled", "ccChannels")}

    def reader_tags():
        """讀者標籤（只給網站 HTML）：`data/reader-tags.json` 是成員名單的唯一來源。

        與 wiki 標頭的「領域」無關——領域是記者認領欄（誰維護），標籤是讀者分類（網站
        怎麼分頁）；一頁可掛多個標籤。**不再從 index 路由表推導**：2026-09-03 曾為了把
        claude-code 擋出 tab 而改成只抽表格列，09-06 有人在表裡加一列就讓它靜默回來——
        成員資格住進自己的檔，改動才會出現在 git diff 上。
        """
        try:
            cfg = json.loads(READER_TAGS.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            print(f"WARN: reader-tags.json 讀不到，讀者標籤全部跳過（{e}）")
            return {}, {}
        by_page: dict[str, list[str]] = {}
        members: dict[str, list[str]] = {}
        for tag, spec in (cfg.get("tags") or {}).items():
            pages = list(spec.get("pages") or [])
            members[tag] = pages
            for slug in pages:
                by_page.setdefault(slug, []).append(tag)
        return by_page, members

    # 讀者分類（2026-09-03 使用者裁決）：wiki 標頭的「領域」是記者認領欄（誰維護），網站不需要
    # 知道記者是誰——讀者看到的是 readerDomains（多值）：領域值照放，再加上本頁掛的讀者標籤
    # （不獨佔——模型選型頁在 🤖 與 💻 下都找得到；同日第二次裁決）。
    _tag_by_page, _tag_members = reader_tags()
    for _it in entities + topics:
        _tags = [_it["domain"]] if _it["domain"] else []
        _tags += [t for t in _tag_by_page.get(_it["id"], []) if t not in _tags]
        _it["readerDomains"] = _tags

    # 名單裡的頁必須真的存在：打錯一個 slug，那頁就靜默從 tab 消失，畫面上看不出差別
    # （舊機制留下的 feature-radar 就是這種死 id）。消費端＝src/tests/test_reader_tags.py
    _dead = sorted(set(_tag_by_page) - {i["id"] for i in entities + topics})
    if _dead:
        print(f"WARN: reader-tags.json 有 {len(_dead)} 個 id 不是 wiki 頁面：{'、'.join(_dead)}")

    # ── 連結地圖 graph.json（網站「地圖」頁；資料源 scripts/wiki_graph.py）────────
    # 節點＝wiki 頁、邊＝wikilink（依 zone 分 正文／樣板／階層）。讀者視角：頁名、領域、
    # 距上次新聞天數、被引用數；不放維運診斷字眼（孤兒／盲區那些留在 wiki_graph CLI）。
    try:
        import importlib.util as _ilu
        from datetime import datetime, timezone
        _g_spec = _ilu.spec_from_file_location("wiki_graph", ROOT / "scripts" / "wiki_graph.py")
        _g = _ilu.module_from_spec(_g_spec)
        _g_spec.loader.exec_module(_g)
        _pages, _, _links = _g.build()
        _by_id = {it["id"]: it for it in entities + topics}
        _today = datetime.now(timezone.utc).date()
        _nodes, _edges = [], {}
        for _slug, _f in sorted(_pages.items()):
            _pid = _slug.split("/")[-1]
            _it = _by_id.get(_pid)
            if _it:
                _name, _dom, _ptype = _it["name"], _it["domain"], _it["pageType"]
                _tags, _lnu, _parent = _it.get("readerDomains", []), _it.get("lastNewsUpdate", ""), _it.get("parent", "")
            else:  # feature-radar / overview / 封存頁等根層頁
                _first = next((l.lstrip("# ").strip() for l in _f.read_text(encoding="utf-8-sig").split("\n")
                               if l.startswith("# ")), _pid)
                _name, _dom, _ptype, _tags, _lnu, _parent = _first, "", "root", [], "", ""
            _days = None
            if _lnu and re.match(r"\d{4}-\d{2}-\d{2}", _lnu):
                try:
                    _days = (_today - datetime.strptime(_lnu[:10], "%Y-%m-%d").date()).days
                except ValueError:
                    _days = None
            _node = {"id": _pid, "slug": _slug, "name": _name, "domain": _dom, "tags": _tags,
                     "pageType": _ptype, "daysSinceNews": _days, "parent": _parent,
                     "lines": sum(1 for _ in _f.open(encoding="utf-8-sig"))}
            if _it and "identity" in _it:  # 人物節點（類型＝person）才帶；地圖人物關係網／關聯圖用
                _node.update({k: _it[k] for k in ("identity", "identitySource", "anthropicRel", "func")})
            _nodes.append(_node)
        for _l in _links:
            if _l.src == _l.dst:
                continue
            _k = (_l.src.split("/")[-1], _l.dst.split("/")[-1])
            _e = _edges.setdefault(_k, {"s": _k[0], "d": _k[1], "body": 0, "tpl": 0, "part": 0})
            _e["part" if _l.zone == "階層" else "tpl" if _l.zone == "樣板" else "body"] += 1
            # 人物頁「相關議題」段的連結：議題陣容要算（.claude/reporter-rules/people/daily.md），
            # tpl 混了參考來源等別的段，所以另記一欄；只有人物頁帶
            if _l.heading == RELATED_TOPICS_HEADING and "identity" in (_by_id.get(_k[0]) or {}):
                _e["rel"] = _e.get("rel", 0) + 1
        _ids = {n["id"] for n in _nodes}
        for _n in _nodes:
            _n["inBody"] = sum(1 for e in _edges.values() if e["d"] == _n["id"] and e["body"])
            _n["inAll"] = sum(1 for e in _edges.values() if e["d"] == _n["id"])
            _n["lastNewsUpdate"] = (_by_id.get(_n["id"]) or {}).get("lastNewsUpdate", "")[:10]
            _n["sources"] = {}
        # 來源疊層：哪個新聞來源餵哪頁（data/source_attribution.jsonl，主編每日 append）
        _src_names = {"user-query": "使用者提問"}
        try:
            for _s in json.loads((ROOT / "data" / "source_registry.json").read_text(encoding="utf-8")).get("sources", []):
                if _s.get("slug") and _s.get("name"):
                    _src_names[_s["slug"]] = _s["name"]
        except Exception:
            pass
        _node_by_id = {n["id"]: n for n in _nodes}
        _attr = ROOT / "data" / "source_attribution.jsonl"
        if _attr.exists():
            for _ln in _attr.read_text(encoding="utf-8").splitlines():
                if not _ln.strip():
                    continue
                try:
                    _r = json.loads(_ln)
                except ValueError:
                    continue
                _n = _node_by_id.get(str(_r.get("page", "")).split("/")[-1])
                if _n and _r.get("source"):
                    _n["sources"][_r["source"]] = _n["sources"].get(_r["source"], 0) + 1
        _src_totals = {}
        for _n in _nodes:
            for _k, _v in _n["sources"].items():
                _src_totals[_k] = _src_totals.get(_k, 0) + _v
        # 你可能也想看：與本頁最相關的頁（scripts/wiki_graph.py related_pages；直接互引也算，2026-10-03）
        _slug_of = {n["id"]: n["slug"] for n in _nodes}
        # 併回殼不推（點進去只會被指回母頁）；pageRole 由 parse_wiki 算
        _shells = {s for s in _pages if (_by_id.get(s.split("/")[-1]) or {}).get("pageRole") == "redirect"}
        _is_arch = lambda sl: bool(_g._ARCHIVE_RE.search(sl))
        for _n in _nodes:
            # 上下層不推：麵包屑與「本頁的子題」已經給了
            _family = {_n["parent"]} | {m["slug"] for m in _nodes if m["parent"] == _n["slug"]}
            _recs = _g.related_pages(_n["slug"], _pages, _links, top=3, min_score=0.1, exclude=_shells | _family)
            _deg = lambda sl: sum(1 for e in _edges.values() if e["body"] and sl.split("/")[-1] in (e["s"], e["d"]))
            _n["alsoSee"] = [{"id": r[0].split("/")[-1], "direct": r[3],
                              # 最具體的共享鄰居優先，不列樞紐；封存頁與併回殼對讀者是雜訊，不列
                              "shared": [x.split("/")[-1] for x in sorted(
                                  (x for x in r[2] if not _is_arch(x) and x not in _shells), key=_deg)[:3]]}
                             for r in _recs]
        _latest = max((n["lastNewsUpdate"] for n in _nodes if n["lastNewsUpdate"]), default="")
        _graph = {"generated": str(_today), "latestNews": _latest, "nodes": _nodes,
                  "sources": [{"slug": k, "name": _src_names.get(k, k), "count": v}
                              for k, v in sorted(_src_totals.items(), key=lambda kv: -kv[1])],
                  "edges": [e for e in _edges.values() if e["s"] in _ids and e["d"] in _ids]}
        _out_graph = ROOT / "web_reader" / "data" / "graph.json"
        with _out_graph.open("w", encoding="utf-8") as fp:
            json.dump(_graph, fp, ensure_ascii=False, separators=(",", ":"))
        print(f"    -> {_out_graph} ({len(_nodes)} nodes, {len(_graph['edges'])} edges)")
    except Exception as e:  # 地圖失敗不阻擋 build，前端優雅缺席
        print(f"WARN: graph.json skipped ({e})")

    # ── stats.json（README 的動態 badge 讀這支）──────────────────────────────
    # 為什麼要有：README 的規模數字原本是人工點算寫死的，隔一個月就不準。改由
    # 建置產出，badge 去讀它，數字永遠跟著實際內容走。
    # sources 刻意解析 news_aggregator/main.py 的註冊清單而非數 sources/*.py：
    # 那個資料夾含 base.py（抽象基底）與 lobsters.py（模組存在但從未註冊），
    # 數檔案會得到 16，實際會跑的只有 14。
    try:
        _src_n = None
        _main_py = ROOT / "src" / "news_aggregator" / "main.py"
        _m = re.search(r"^    sources = \[(.*?)^    \]", _main_py.read_text(encoding="utf-8"),
                       re.S | re.M)
        if _m:
            _src_n = len(re.findall(r'^\s*\("', _m.group(1), re.M))
        _stats = {
            "generated": str(_today),
            "latestNews": digest_index[0]["date"] if digest_index else "",
            "latestWeekly": max((w["id"] for w in weekly_index), default=""),
            "digests": len(digest_index),
            "weeklies": len(weekly_index),
            "wikiPages": len(entities) + len(topics),
        }
        if _src_n:
            _stats["sources"] = _src_n
        _out_stats = ROOT / "web_reader" / "data" / "stats.json"
        with _out_stats.open("w", encoding="utf-8") as fp:
            json.dump(_stats, fp, ensure_ascii=False, indent=2)
        print(f"    -> {_out_stats} ({_stats['digests']} digests, "
              f"{_stats['wikiPages']} wiki pages, {_stats.get('sources', '?')} sources)")
    except Exception as e:  # badge 資料失敗不阻擋 build
        print(f"WARN: stats.json skipped ({e})")

    wiki_data = {
        "entities":    [slim(e) for e in entities],
        "topics":      [slim(t) for t in topics],
        "readerTags":  _tag_members,
        "digestIndex": digest_index,
        "weeklyIndex": weekly_index,
        "radar": radar if radar else None,  # include markdown — rendered inline, no fetch needed
        "modelLineup": model_lineup,      # 模型頁頂的陣容條（build_model_lineup）
        "productMatrix": product_matrix,  # 🛠️ 分頁的產品 × 功能矩陣（parse_product_matrix）
    }

    # ── 來源透明度資料（scripts/source_scorecard.py，隨每日 build 更新）────────────
    transparency = None
    try:
        import importlib.util
        _sc_spec = importlib.util.spec_from_file_location(
            "source_scorecard", ROOT / "scripts" / "source_scorecard.py")
        _sc = importlib.util.module_from_spec(_sc_spec)
        _sc_spec.loader.exec_module(_sc)
        transparency = _sc.compute(
            _sc.load_registry(), _sc.load_funnel(),
            _sc.load_attribution(), _sc.load_domain_scores())
    except Exception as e:  # 記分卡失敗不阻擋 build，透明度區塊在前端優雅缺席
        print(f"WARN: transparency data skipped ({e})")

    OUT_JS.parent.mkdir(parents=True, exist_ok=True)
    with OUT_JS.open("w", encoding="utf-8") as fp:
        fp.write("// AUTO-GENERATED — do not edit. Run: python scripts/build_web.py\n")
        fp.write("window.WIKI_DATA = ")
        json.dump(wiki_data, fp, ensure_ascii=False, indent=2)
        fp.write(";\n")
        fp.write("window.TRANSPARENCY = ")
        json.dump(transparency, fp, ensure_ascii=False, separators=(",", ":"))
        fp.write(";\n")
        fp.write("// Digest content is loaded on-demand from data/digest/{date}.json\n")
        fp.write("// Wiki content is loaded on-demand from data/wiki/{id}.json\n")

    # Update cache-busting version in index.html (data.js + app.js + design.css)
    ver = str(int(time.time()))
    index = ROOT / "web_reader" / "index.html"
    if index.exists():
        html = index.read_text(encoding="utf-8")
        import re as _re
        html = _re.sub(r'data/data\.js(\?v=\d+)?', f'data/data.js?v={ver}', html)
        html = _re.sub(r'assets/app\.js(\?v=\d+)?', f'assets/app.js?v={ver}', html)
        html = _re.sub(r'assets/design\.css(\?v=\d+)?', f'assets/design.css?v={ver}', html)
        index.write_text(html, encoding="utf-8")

    # Bump the service-worker cache version so each deploy ships a fresh cache
    # name → clients auto-drop stale content (PWA offline cache).
    sw = ROOT / "web_reader" / "sw.js"
    if sw.exists():
        import re as _re2
        sw_txt = sw.read_text(encoding="utf-8")
        sw_txt = _re2.sub(r"const SW_VERSION = '[^']*';",
                          f"const SW_VERSION = '{ver}';", sw_txt, count=1)
        sw.write_text(sw_txt, encoding="utf-8")

    # ── Write search index (full plain text, stripped of markdown syntax) ────────
    search_index = []
    for item in entities + topics:
        search_index.append({
            "id":      item["id"],
            "type":    item["pageType"],
            "name":    item["name"],
            "summary": item["summary"],
            "text":    strip_markdown_to_text(item.get("markdown", "")),
        })
    if radar:
        search_index.append({
            "id":      radar["id"],
            "type":    "radar",
            "name":    radar["name"],
            "summary": radar["summary"],
            "text":    strip_markdown_to_text(radar.get("markdown", "")),
        })
    # Digests: index 今日聚焦 text + all story titles + story bodies —
    # body 補入前索引只到標題層，關鍵字若只出現在條目內文（未出現在標題）就搜不到。
    for date_str, d in digest_all.items():
        # 讀者版的日期：索引讀者版內容＋仍上站的聚焦與重點話題標題；其餘新聞區塊不索引。
        if d.get("reader"):
            r = d["reader"]
            search_index.append({
                "id":      date_str,
                "type":    "digest",
                "name":    f"日報 {date_str}",
                "summary": (r.get("summary") or "")[:90],
                "text":    reader_search_text(r, d),
            })
            continue
        focus_txt = "；".join(f["text"] for f in d.get("focus", []))
        titles = "；".join(
            s["title"]
            for sec in ("topStories", "techUpdates", "mediaReports", "discussions", "billing")
            for s in d.get(sec, [])
        )
        bodies = "；".join(
            s["body"]
            for sec in ("topStories", "techUpdates", "mediaReports", "discussions", "billing")
            for s in d.get(sec, [])
            if s.get("body")
        )
        search_index.append({
            "id":      date_str,
            "type":    "digest",
            "name":    f"日報 {date_str}",
            "summary": (d.get("preview") or "")[:90],
            "text":    f"{focus_txt}；{titles}；{bodies}",
        })
    for week_id, w in weekly_all.items():
        search_index.append({
            "id":      week_id,
            "type":    "weekly",
            "name":    w["name"],
            "summary": w.get("preview", ""),
            "text":    strip_markdown_to_text(w.get("markdown", "")),
        })
    with OUT_SEARCH_INDEX.open("w", encoding="utf-8") as fp:
        json.dump(search_index, fp, ensure_ascii=False, separators=(",", ":"))

    print(f"    -> 讀者版日報 {len(reader_all)} 份（daily/），其餘 {len(digest_all) - len(reader_all)} 日退回 news/ 解析")
    print(f"OK: {len(entities)} entities, {len(topics)} topics, {len(digest_all)} digests, "
          f"{len(weekly_all)} weekly reports" + (" + radar" if radar else ""))
    print(f"    -> {OUT_JS} ({OUT_JS.stat().st_size//1024} KB)")
    print(f"    -> {OUT_SEARCH_INDEX} ({OUT_SEARCH_INDEX.stat().st_size//1024} KB)")
    print(f"    -> {OUT_WIKI_DIR}/ ({len(entities)+len(topics)} files)")
    print(f"    -> {OUT_DIGEST_DIR}/ ({len(digest_all)} files)")
    print(f"    -> {OUT_WEEKLY_DIR}/ ({len(weekly_all)} files)")


if __name__ == "__main__":
    build()
