"""Test the consistency of the intrinsic four-b recoupling in HJ12."""
from importlib.util import find_spec
import unittest

if find_spec("flint"):
    from flint import acb, acb_mat, arb, ctx
    from scripts import haagerup_recoupling as rec


@unittest.skipUnless(find_spec("flint"), "requires python-flint")
class HaagerupRecoupling(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with ctx.workprec(256):
            cls.f = acb_mat(rec.recoupling())
            cls.r = acb_mat([[int(i == j)*s*acb(arb(n)/39).exp_pi_i()
                              for i, (s, n) in enumerate(zip(rec.PARITY, rec.WEIGHTS))]
                             for j in range(12)])

    def assert_small(self, difference):
        for value in difference.entries():
            self.assertTrue(value.contains(0))
            self.assertLess(abs(value).upper(), arb(2)**-180)

    def test_two_intrinsic_anchors(self):
        with ctx.workprec(256):
            s = arb(13).sqrt()
            self.assertTrue((self.f[2, 2]-(74-20*s)/3).contains(0))
            self.assertTrue((self.f[3, 3]-(36-10*s)/3).contains(0))
            self.assertLess(self.f[3, 3].real, 0)
            self.assertGreater(self.f[2, 2].real, 0)

    def test_positive_first_row_and_orthogonality(self):
        with ctx.workprec(256):
            self.assertTrue(all(self.f[0, j].real > 0 for j in range(12)))
            self.assert_small(self.f-self.f.transpose())
            unit = acb_mat([[int(i == j) for j in range(12)] for i in range(12)])
            self.assert_small(self.f*self.f-unit)

    def test_both_braid_words(self):
        with ctx.workprec(256):
            sigma1, sigma2 = self.f*self.r*self.f, self.r
            self.assert_small(sigma1*sigma2*sigma1-self.f)
            self.assert_small(sigma2*sigma1*sigma2-self.f)


if __name__ == "__main__":
    unittest.main()
