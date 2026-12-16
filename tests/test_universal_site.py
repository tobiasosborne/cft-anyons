"""Exhaustive small pointed examples for the grading bound in L48."""

import itertools
import unittest
from collections import Counter


def product(a, b):
    return tuple(a[i] for i in b)


def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))


def induced(group, reps):
    # Underlying graded dimensions of F I(X), with X supported on reps.
    return Counter(product(product(g, x), inverse(g)) for g in group for x in reps)


def powers(site):
    """Eventually stable support, for a site with a vacancy."""
    seen = set(site)
    while True:
        new = {product(a, b) for a in seen for b in site}
        if new == seen:
            return seen
        seen = new


def best(group):
    e = min(group)
    classes = {min(induced(group, (x,))) for x in group} - {e}
    sizes = []
    for r in range(len(classes)+1):
        for selected in itertools.combinations(classes, r):
            site = induced(group, (e,) + selected)
            if powers(site) == group:
                sizes.append(len(site))
            else:
                # One central simple over a missed conjugacy class cannot
                # have any overlap with any power of the site.
                absent = min(group - powers(site))
                assert powers(site).isdisjoint(induced(group, (absent,)))
    return min(sizes)


class UniversalSite(unittest.TestCase):
    def test_symmetric_and_alternating(self):
        for n, wanted, alt_wanted in ((3, 4, 2), (4, 7, 5), (5, 11, 13)):
            group = set(itertools.permutations(range(n)))
            alt = {x for x in group if sum(i > j for i, j in
                                            itertools.combinations(x, 2)) % 2 == 0}
            self.assertEqual(best(group), wanted)
            self.assertEqual(best(alt), alt_wanted)

    def test_elementary_abelian(self):
        for k in range(4):
            group = {tuple(x ^ a for x in range(2**k)) for a in range(2**k)}
            self.assertEqual(best(group), k + 1)

    def test_single_degree_at_return(self):
        group = set(itertools.permutations(range(4)))
        e = min(group)
        for x in group - {e}:
            t = x
            while t != e:
                t = product(t, x)
            self.assertNotIn(t, induced(group, (x,)))

    def test_s3_induction_retains_multiplicities(self):
        group = set(itertools.permutations(range(3)))
        site = induced(group, ((0, 1, 2), (1, 0, 2)))
        self.assertEqual(sorted(site.values()), [2, 2, 2, 6])
        self.assertEqual(powers(site), group)
        self.assertEqual(len(powers(induced(group, ((0, 1, 2), (1, 2, 0))))), 3)
