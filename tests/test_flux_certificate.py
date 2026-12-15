"""Exact finite checks for the linear-filter obstruction, R21."""

from pathlib import Path
import tempfile
import unittest

from scripts import flux_certificate as fc


class FluxCertificate(unittest.TestCase):
    def test_integer_witnesses(self):
        expected = ({2: 89, 4: 55}, {1: 42, 3: 90, 5: 75, 7: 35, 9: 9, 11: 1})
        for case, dims in zip(fc.CASES, expected, strict=True):
            with self.subTest(model=case[0]):
                self.assertEqual(fc.check(*case), dims)

    def test_margins_and_means(self):
        good = "U 0 100000 0 0 0 0 0 0 0 0\n"
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "rows.txt"
            for bad, message in (
                ("D 01 1 1 0 0 0 0 0 0", "zero sum"),
                ("T 021 0 0 7 0 0 0 0", "truncated"),
                ("S 021 0 0 0 0 0 0 7", "truncated"),
                ("U 0 0 0 0 0 0 0 0 1 0", "sum to one"),
            ):
                p.write_text(good + bad)
                with self.assertRaisesRegex(ValueError, message):
                    fc.words(p, 10)

    def test_commutator_orientation(self):
        # If the row is [sum U, U_1 U_2], the contributions from U_0
        # and their adjoints must occur in this order, with these signs.
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "rows.txt"
            p.write_text("U 0 100000 0 0 0\nS 01 0 9 0\n")
            poly = fc.words(p, 5)
        self.assertEqual(poly[0, 1, 2], 9)
        self.assertEqual(poly[2, 1, 0], 9)
        self.assertEqual(poly[1, 2, 0], -9)
        self.assertEqual(poly[0, 2, 1], -9)

    def test_gram_check_rejects_bad_bound(self):
        fc.gram_check([[100, 8], [8, 100]], 100, 110)
        with self.assertRaisesRegex(ValueError, "Gram pivot"):
            fc.gram_check([[100, 8], [8, 100]], 100, 105)

    def test_single_bond_cannot_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "single.txt"
            p.write_text("U 0 100000 0 0 0 0 0 0 0 0 0\n")
            with self.assertRaisesRegex(ValueError, "Gram pivot"):
                fc.check(*fc.CASES[0], path=p)


if __name__ == "__main__":
    unittest.main()
