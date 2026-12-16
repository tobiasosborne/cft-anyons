"""Small checks of HJ14. Run scripts.haagerup_assignment for the full proof."""
from fractions import Fraction as Q
from importlib.util import find_spec
import unittest

HAVE_DEPS = find_spec("flint") and find_spec("numpy")
if HAVE_DEPS:
    from flint import acb, arb, ctx
    from scripts import haagerup_assignment as h


@unittest.skipUnless(HAVE_DEPS, "requires python-flint and NumPy")
class HaagerupAssignment(unittest.TestCase):
    def test_indices(self):
        rows = h.labels()
        self.assertEqual(len(rows), 564)
        self.assertEqual(len(set(rows)), 564)
        self.assertEqual(len(set(h.CONSTRAINTS)), 13)
        self.assertTrue(set(h.CONSTRAINTS) <= set(rows))
        for name, j, n in rows:
            i = h.rec.NAMES.index(name)
            a, b = h.TYPES[j]
            delta = Q(a*(a+2), 20)+Q(b*(b+2), 60)
            self.assertEqual(delta, Q(h.AFFINE[j], 15))
            for p in (0, 1):
                freq = Q(h.rec.WEIGHTS[i], 39)-delta-Q(1, 5)-Q(p, 2)+n
                self.assertGreaterEqual(freq, max(Q(-7, 10), n-Q(3, 2)))
                self.assertLess(freq, 16)
                self.assertTrue((h.frequency((name, j, n), p)
                                 - arb(freq.numerator)/freq.denominator).contains(0))

    def test_mixed_channel_orthogonality(self):
        with ctx.workprec(128):
            for m in h.affine_matrices():
                for j in range(2):
                    for k in range(2):
                        v = sum(m[j][l]*m[k][l] for l in range(2))-int(j == k)
                        self.assertTrue(v.contains(0))
                        self.assertLess(abs(v), arb(2)**-104)

    def test_quadrature_against_antiderivative(self):
        with ctx.workprec(128):
            for p in (0, 1):
                integral = h.integral_table([arb(0)], p)[0, 0]
                power = p+arb(3)/5
                exact = (-1)**p*2*(acb(h.Y, h.Y)**power).imag/power
                self.assertLess(abs(integral-exact), arb(2)**-56)

    def test_only_two_constraints_change(self):
        rows = h.labels()
        with ctx.workprec(120):
            a = h.conditions(rows, wrong=True)
            b = h.conditions(rows, wrong=False)
            diff = {(h.CONSTRAINTS[i], rows[j]) for i in range(a.nrows())
                    for j in range(len(rows)) if not (a[i, j]-b[i, j]).contains(0)}
            self.assertEqual(diff, {(t, t) for t in (("a", 3, 0), ("c0", 3, 0))})
            i = h.CONSTRAINTS.index(("0", 0, 2))
            j = rows.index(("0", 0, 0))
            # The vacuum derivative uses a different input grade.
            self.assertGreater(a[i, j], 0)
            self.assertLess(a[i, j], 1)
            self.assertEqual(a[i, len(rows)+rows.index(("0", 0, 2))], 1)

    def test_tail_and_panel_budgets(self):
        with ctx.workprec(96):
            pi = arb.pi()
            geometric = 1/(1-(-pi/2).exp())
            delta = 13*(-pi*(h.DEGREE-arb(3)/2)/2).exp()
            self.assertLess(10*geometric, 13)
            self.assertLess(delta, arb(2)/10**9)
            self.assertLess(10*(2*(pi*21/20).exp()+(-pi/4).exp()*geometric), 1024)
            self.assertLess(arb(1)/4+512*2048*delta, 1)
            self.assertLess(2*(2*pi+pi*7/10*(arb(8)/3-h.Y)).exp(), 2**18)


if __name__ == "__main__":
    unittest.main()
