"""Exact bend conventions and the PR75 local certificate."""

from itertools import product
import unittest

from scripts import biunitary_certificate as certificate
from scripts import haagerup_overlap as haagerup


class BiunitaryPathTest(unittest.TestCase):
    def test_opposite_bend_associators(self):
        for i, j, total, bent_total in product(haagerup.B, haagerup.B, haagerup.ALL, haagerup.ALL):
            dual = (-bent_total) % 3 if bent_total in haagerup.G else bent_total
            self.assertEqual(haagerup.f(i, 3, j, 3, total, bent_total),
                             haagerup.f(3, j, 3, i, total, dual))

    def test_all_certificate_reductions(self):
        reductions = set(certificate.specializations())
        self.assertEqual(len(reductions), 48)
        for reduction in sorted(reductions):
            with self.subTest(reduction=reduction):
                certificate.check_degree_nine(*certificate.residual_cubics(*reduction))
