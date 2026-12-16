"""Exact low-grade and normalisation checks for the T17 affine actions."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
import unittest

from scripts import exceptional_chain as ec


def rank(columns):
    """Sparse rational elimination. The dimensions here are at most 861."""
    pivots = {}
    for column in columns:
        v = {k: F(x) for k, x in column.items() if x}
        while v:
            pivot = min(v)
            scale = v[pivot]
            if pivot not in pivots:
                pivots[pivot] = {k: x / scale for k, x in v.items()}
                break
            for k, x in pivots[pivot].items():
                a = v.get(k, 0) - scale*x
                if a:
                    v[k] = a
                elif k in v:
                    del v[k]
    return len(pivots)


def skew(upper, i, j):
    return upper.get((i, j), 0) - upper.get((j, i), 0)


def variation(upper):
    """Infinitesimal action of the skew matrix on the three-form."""
    out = {}
    for i, j, k in combinations(range(1, 8), 3):
        value = sum(skew(upper, i, a)*ec.phi(a, j, k) +
                    skew(upper, j, a)*ec.phi(i, a, k) +
                    skew(upper, k, a)*ec.phi(i, j, a) for a in range(1, 8))
        if value:
            out[i, j, k] = value
    return out


def act(upper, word):
    """Infinitesimal exterior action, with the factor i stripped off."""
    out = defaultdict(int)
    for (a, b), x in upper.items():
        for i, j, s in ((a, b, x), (b, a, -x)):
            if j in word and i not in word:
                first, second = (i, word[1]) if word[0] == j else (word[0], i)
                if first < second:
                    out[first, second] += s
                else:
                    out[second, first] -= s
    return out


def current_square(action, word):
    """T_0 on grade one via J_0^2 + 2 J_{-1} J_1, before Wick expansion."""
    out = defaultdict(int)
    for g in action.generators:
        for mid, a in act(g, word).items():
            for final, b in act(g, mid).items():
                out[final] -= a*b
        for final, a in g.items():
            out[final] += 2*g.get(word, 0)*a
    factor = action.weight / (2*(action.level+action.dual_coxeter))
    return {k: v*factor for k, v in out.items() if v}


def wick_stress(action):
    """T_0 via the density. A quartic consumes two distinct -1/2 modes."""
    two, four = action.stress()
    columns = {q: defaultdict(F) for q in combinations(range(1, action.real_count+1), 2)}
    for (a, b), column in columns.items():
        column[a, b] = (two[a-1] + two[b-1]) / 2
    for indices, value in four.items():
        for incoming in combinations(indices, 2):
            outgoing = tuple(i for i in indices if i not in incoming)
            # Move the two annihilators to the right, then contract them
            # against the two ordered creators of the input in reverse order.
            sign = (-1)**sum(i < j for i in incoming for j in outgoing)
            columns[incoming][outgoing] -= sign * value
    return columns


class ExceptionalChain(unittest.TestCase):
    def test_exact_stabiliser(self):
        action = ec.exceptional_seven()
        # Independent infinitesimal test. The complete stabiliser has rank 14.
        tangent = [variation({pair: 1}) for pair in combinations(range(1, 8), 2)]
        self.assertEqual(rank(tangent), 7)
        self.assertEqual(rank(action.generators), 14)
        for upper in action.generators:
            self.assertEqual(variation(upper), {})

    def test_normalised_frame(self):
        for action in (ec.triplets(), ec.exceptional_seven()):
            self.assertEqual(action.charge, F(14, 5))
            # On the image of the skew matrices the frame operator is k I.
            for x in action.generators:
                y = defaultdict(F)
                for g in action.generators:
                    coefficient = action.weight*sum(x.get(q, 0)*a for q, a in g.items())
                    for q, a in g.items():
                        y[q] += coefficient*a
                self.assertEqual({q: v for q, v in y.items() if v},
                                 {q: v*action.level for q, v in x.items()})

    def test_penalty_coefficients(self):
        two, four = ec.triplets().penalty_density()
        self.assertEqual(two, (F(13, 15),)*42)
        self.assertEqual(len(four), 273)
        self.assertEqual(set(four.values()), {F(1, 15)})
        two, four = ec.exceptional_seven().penalty_density()
        self.assertEqual(two, (F(1, 5),)*7 + (F(1),)*35)
        self.assertEqual(len(four), 7)
        self.assertEqual(set(map(abs, four.values())), {F(1, 5)})

    def test_grade_one_current_vs_wick(self):
        for action, expected in ((ec.triplets(), 3), (ec.exceptional_seven(), 14),
                                 (ec.triplets(2), 8), (ec.triplets(4), 3)):
            with self.subTest(action=action.name, level=action.level):
                columns = wick_stress(action)
                for word, column in columns.items():
                    self.assertEqual({q: x for q, x in column.items() if x},
                                     current_square(action, word))
                    column[word] -= 1  # Compute the kernel of T_0 - D_0.
                self.assertEqual(len(columns)-rank(columns.values()), expected)

    def test_integral_weight_is_not_enough(self):
        integral = [s for s in range(15) if (s*(s+1)) % 30 == 0]
        self.assertEqual(integral, [0, 5, 9, 14])
        self.assertEqual([s for s in integral if F(s, 2) <= F(s*(s+1), 30)], [0, 14])


if __name__ == "__main__":
    unittest.main()
