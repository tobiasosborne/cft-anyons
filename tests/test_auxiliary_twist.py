"""Exact regression for the PR84 terminal path."""

import unittest
from scripts import auxiliary_twist_certificate as cert


class AuxiliaryTwistTest(unittest.TestCase):
    def test_terminal_path(self):
        table = cert.certificate()
        self.assertEqual(list(map(len, table.values())), [4, 19, 37, 55, 25])
        self.assertEqual(table["R"].count("-"), 1)
        self.assertEqual(table["R"][-1], "-")


if __name__ == "__main__":
    unittest.main()
