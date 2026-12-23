"""根層頁必須有頁面產物——防「index 連得到、網站點不開」。

死因（2026-09-12 lint 渲染層驗收抓到）：`wiki/overview.md` 每週被重寫，
`wiki/index.md` 概覽區第一列把它列為讀者入口，graph.json 也把它當節點，
但 `build_web.py` 從來沒有產出 `overview.json`——讀者在網站上點進去是死路。
build 綠燈、測試全綠、markdown 完全正確，壞的只有「讀者看到的東西」。

本測試看守的不是 overview 這一頁，而是那條規則：**`wiki/index.md` 用
wikilink 連到的每個根層頁（`wiki/*.md`，非 entities/ topics/），都必須有
對應的 `web_reader/data/wiki/<slug>.json`。**
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDEX_MD = ROOT / "wiki" / "index.md"
OUT_WIKI_DIR = ROOT / "web_reader" / "data" / "wiki"

# 這些根層頁刻意不上站（封存頁由母頁錨點承接，log 過長且只有維護者讀）
EXEMPT = {"log"}

WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)")


def root_pages_linked_from_index() -> set[str]:
    if not INDEX_MD.exists():
        return set()
    text = INDEX_MD.read_text(encoding="utf-8-sig")
    out = set()
    for target in WIKILINK_RE.findall(text):
        target = target.strip()
        if "/" in target:          # entities/ topics/ news/ 都不是根層頁
            continue
        if target in EXEMPT:
            continue
        if (ROOT / "wiki" / f"{target}.md").exists():
            out.add(target)
    return out


class TestRootPagesHaveProducts(unittest.TestCase):
    def test_every_root_page_linked_from_index_has_a_json_product(self):
        linked = root_pages_linked_from_index()
        self.assertTrue(linked, "index.md 應至少連到一個根層頁；抓不到代表解析壞了")
        missing = sorted(p for p in linked if not (OUT_WIKI_DIR / f"{p}.json").exists())
        self.assertEqual(
            missing, [],
            f"index.md 連到這些根層頁但網站沒有對應產物，讀者點進去是死路：{missing}。"
            f"修法二選一：(a) 在 build_web.py 產出該頁的 wiki/<slug>.json；"
            f"(b) 確認刻意不上站，則自 index.md 移除該列並加進本測試的 EXEMPT"
        )

    def test_overview_product_is_openable_shaped(self):
        """產物光存在還不夠——它得帶得動前端的開頁流程。"""
        f = OUT_WIKI_DIR / "overview.json"
        if not f.exists():
            self.skipTest("overview.json 尚未建置（build_web 未跑過）")
        data = json.loads(f.read_text(encoding="utf-8"))
        for key in ("id", "pageType", "name", "markdown"):
            self.assertIn(key, data, f"overview.json 缺 {key}，前端 openWikiPage 會渲染出空殼")
        self.assertEqual(data["id"], "overview")
        self.assertTrue(data["markdown"].strip(), "overview.json 的 markdown 是空的")


class TestIndexPageProduct(unittest.TestCase):
    """`#/wiki/index` 要開得起來：index 不在排除名單、產物略過給 agent 看的標頭。

    死因：index 被列在 ROOT_PAGE_NO_PRODUCT，網站卻把 `[[index]]` 渲染成連結，
    點進去是「載入失敗：index.json」；「我想……｜去哪」表在網站上沒有任何入口。
    """

    @classmethod
    def setUpClass(cls):
        from tests._helpers import load_script_module
        cls.bw = load_script_module("build_web")

    def test_index_is_not_excluded(self):
        self.assertNotIn("index", self.bw.ROOT_PAGE_NO_PRODUCT)

    def test_real_index_product_shape(self):
        d = self.bw.parse_root_page(INDEX_MD)
        self.assertEqual(d["id"], "index")
        self.assertEqual(d["pageType"], "overview")   # 與 overview 等根層頁同一種形狀
        for key in ("name", "markdown", "summary", "lastUpdated", "entityType"):
            self.assertIn(key, d)
        self.assertTrue(d["markdown"].startswith("# "))
        self.assertIn("| 我想…… | 去哪 |", d["markdown"])
        for internal in ("**角色：**", "**不收：**", "**讀法：**", "wiki/CLAUDE.md"):
            self.assertNotIn(internal, d["markdown"].split("\n## ")[0], internal)
        self.assertRegex(d["lastUpdated"], r"^\d{4}-\d{2}-\d{2}$")

    def test_strip_page_header(self):
        md = "# 標題\n\n**角色：** 內規\n\n---\n\n## 第一節\n\n正文\n\n---\n\n## 第二節\n"
        out = self.bw.strip_page_header(md)
        self.assertEqual(out, "# 標題\n\n## 第一節\n\n正文\n\n---\n\n## 第二節\n")
        self.assertEqual(self.bw.strip_page_header("# 沒有分隔線\n\n正文\n"), "# 沒有分隔線\n\n正文\n")

    def test_other_root_pages_keep_their_header(self):
        d = self.bw.parse_root_page(ROOT / "wiki" / "overview.md")
        self.assertIn("**最後更新：**", d["markdown"])


if __name__ == "__main__":
    unittest.main()
