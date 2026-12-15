"""Regression tests for user-provided Markdown table values."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from utils import md_table


class MarkdownTableTests(unittest.TestCase):
    def test_pipe_and_multiline_cell_stay_in_one_row(self):
        out = md_table(["方案|名称", "描述"], [[r"方案 A\B | C", "第一行\r\n第二行"]])
        self.assertEqual(len(out.splitlines()), 3)
        self.assertIn(r"方案\|名称", out)
        self.assertIn(r"方案 A\\B \| C", out)
        self.assertIn("第一行<br>第二行", out)

    def test_ordinary_values_and_empty_table_are_unchanged(self):
        self.assertIn("A | 12", md_table(["名", "数"], [["A", 12]]))
        self.assertEqual(md_table(["A"], []), "(empty table)\n")
