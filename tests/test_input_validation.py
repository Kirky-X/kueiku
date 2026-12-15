"""Regression tests for friendly input errors (issue: bare IndexError/ValueError)."""

import json
import unittest

from common import CSVTestCase


class TestEmptyCsv(CSVTestCase):

    def test_header_only_csv_friendly_error(self):
        """Empty table must exit with a friendly message, not rows[0] IndexError."""
        proc = self.write_and_run("empty.csv", "name,reach,impact,confidence,effort\n", "rice")
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("empty", proc.stderr.lower())
        self.assertNotIn("Traceback", proc.stderr)

    def test_zero_byte_csv_friendly_error(self):
        proc = self.write_and_run("zero.csv", "", "riskparity")
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("empty", proc.stderr.lower())
        self.assertNotIn("Traceback", proc.stderr)

    def test_empty_csv_abtest(self):
        proc = self.write_and_run("empty2.csv", "variant,users,conversions\n", "abtest")
        self.assertNotEqual(proc.returncode, 0)
        self.assertNotIn("Traceback", proc.stderr)


class TestBadNumeric(CSVTestCase):

    def test_rice_bad_float_row_message(self):
        """Non-numeric value must report the row and field, not a raw ValueError."""
        proc = self.write_and_run(
            "bad.csv",
            "name,reach,impact,confidence,effort\nA,500,2,80,2\nB,twentyk,3,50,1\n",
            "rice")
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("row 3", proc.stderr)
        self.assertIn("reach", proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)

    def test_perf_bad_return_row_message(self):
        proc = self.write_and_run(
            "bad2.csv",
            "date,return\n2024-01-02,0.01\n2024-01-03,oops\n",
            "perf")
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("row 3", proc.stderr)
        self.assertIn("return", proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)


class TestDecisionMatrixInputs(CSVTestCase):
    header = "option,criterion,weight,score\n"

    def test_invalid_matrix_does_not_return_ranking(self):
        rows = {
            "missing score": "A,Cost,50,3\nA,Risk,50,4\nB,Cost,50,4\n",
            "duplicate": "A,Cost,100,3\nA,Cost,100,4\n",
            "inconsistent weight": "A,Cost,100,3\nB,Cost,80,4\n",
            "finite number": "A,Cost,100,NaN\n",
            "positive weight": "A,Cost,0,3\n",
        }
        for reason, data in rows.items():
            with self.subTest(reason=reason):
                proc = self.write_and_run("matrix.csv", self.header + data, "dmatrix", "--json")
                self.assertNotEqual(proc.returncode, 0)
                self.assertIn(reason, proc.stderr)
                self.assertNotIn("Traceback", proc.stderr)
                self.assertEqual(proc.stdout, "")

    def test_ties_do_not_depend_on_csv_order(self):
        for options in (("A", "B"), ("B", "A")):
            data = "".join(f"{opt},Cost,100,3.5\n" for opt in options)
            proc = self.write_and_run("ties.csv", self.header + data, "dmatrix", "--json")
            self.assertEqual(proc.returncode, 0, proc.stderr)
            result = json.loads(proc.stdout)
            self.assertEqual(result["leaders"], ["A", "B"])
            self.assertFalse(result["sensitivity"][0]["changed"])
            self.assertIsNone(result["sensitivity"][0]["winner_if_reduced"])

    def test_rejects_ragged_and_duplicate_csv_header(self):
        for data, message in ((self.header + "A,Cost,100\n", "wrong number"),
                              ("option,criterion,weight,weight\nA,Cost,100,0\n", "duplicate column")):
            with self.subTest(message=message):
                proc = self.write_and_run("invalid.csv", data, "dmatrix")
                self.assertNotEqual(proc.returncode, 0)
                self.assertIn(message, proc.stderr)

    def test_rejects_infinite_cli_option(self):
        proc = self.write_and_run("dummy.csv", "date,return\n2024-01-02,0.01\n", "perf", "--periods-per-year", "Inf")
        self.assertEqual(proc.returncode, 2)
        self.assertIn("--periods-per-year", proc.stderr)


if __name__ == "__main__":
    unittest.main()
