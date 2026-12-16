"""Finite horizontal and stress data of HJ11, without external files."""
from fractions import Fraction as Q
import unittest

from scripts import haagerup_weights as w


class HaagerupWeights(unittest.TestCase):
    def test_signed_counts(self):
        states = w.lattice_weights()
        self.assertEqual({k: len(v) for k, v in states.items()},
                         {"b": 78, "c1": 3, "c2": 27, "+": 81, "-": 81})
        for name, a, b in w.RAW:
            self.assertEqual(sum(s for _, s in w.signed_weights(states[name], a, b)), 1)
        # Weyl subtraction matters for this one. Several weight-zero
        # vectors live in nontrivial horizontal representations.
        self.assertEqual(len(list(w.signed_weights(states["c2"], 0, 0))), 7)

    def test_total_coset_weights(self):
        energy = {"b": 1, "c1": Q(1, 3), "c2": Q(2, 3), "+": 1, "-": 1}
        for (name, a, b), entries in w.RAW.items():
            first = Q(entries.split()[0])
            self.assertEqual(first, energy[name]-Q(a*(a+2), 20)-Q(b*(b+2), 60))

    def test_charge_signs(self):
        data = w.weights()
        for name, sign in (("+", 1), ("-", -1)):
            self.assertEqual(data[name, 1, 5], (Q(26, 171), Q(sign, 171)))
            self.assertEqual(data[name, 0, 6], (Q(14, 171), Q(-2*sign, 171)))

    def test_rational_lines(self):
        known = {("b", 3, 1): Q(2, 19), ("b", 2, 4): Q(3, 19), ("b", 1, 5): Q(5, 57),
                 ("c1", 0, 2): Q(16, 171), ("c2", 0, 0): Q(10, 171),
                 ("c2", 1, 3): Q(13, 171), ("S", 1, 3): Q(1, 19), ("S", 1, 5): Q(68, 57)}
        for key, value in known.items():
            self.assertEqual(w.weights()[key], (value, 0))


if __name__ == "__main__":
    unittest.main()
