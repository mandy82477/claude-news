# -*- coding: utf-8 -*-
"""規則檔字數預算閘：超過上限擋、登記了卻不存在擋。"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

import check_rule_budget as crb  # noqa: E402


def _root(files: dict, budgets: dict) -> Path:
    d = Path(tempfile.mkdtemp())
    (d / "docs").mkdir()
    (d / "docs" / "rule-budget.json").write_text(json.dumps({"budgets": budgets}), encoding="utf-8")
    for rel, text in files.items():
        (d / rel).write_text(text, encoding="utf-8")
    return d


class TestRuleBudget(unittest.TestCase):
    def test_within_budget_passes(self):
        ok, lines = crb.check(_root({"a.md": "x" * 10}, {"a.md": 10}))
        self.assertTrue(ok, lines)

    def test_over_budget_fails(self):
        ok, lines = crb.check(_root({"a.md": "x" * 11}, {"a.md": 10}))
        self.assertFalse(ok)
        self.assertIn("超過上限", lines[0])

    def test_missing_file_fails(self):
        ok, lines = crb.check(_root({}, {"gone.md": 10}))
        self.assertFalse(ok)

    def test_unregistered_rule_file_fails(self):
        d = _root({"a.md": "x", "b.md": "x"}, {"a.md": 10})
        cfg = json.loads((d / "docs" / "rule-budget.json").read_text(encoding="utf-8"))
        cfg["globs"] = ["*.md"]
        (d / "docs" / "rule-budget.json").write_text(json.dumps(cfg), encoding="utf-8")
        ok, lines = crb.check(d)
        self.assertFalse(ok)
        self.assertIn("沒登記", lines[0])

    def test_real_repo_is_within_budget(self):
        ok, lines = crb.check()
        self.assertTrue(ok, lines)


if __name__ == "__main__":
    unittest.main()
