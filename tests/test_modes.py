"""Exact sign and cyclic-offset regression for research/{virasoro,range,balance}.md.

Symbolic conventions only, not a physical model and not a proof.  Elements are
dicts {(word, k): int}: `word` is a tuple of bond generators e_j normalised
modulo swapping letters at cyclic distance >= 2, and q^k is a central phase
with q^M = 1 (the group ring Z[Z/M]).  No floating point appears.
"""
import unittest
from fractions import Fraction as F
from math import comb


class Alg:
    def __init__(self, N, M=None, cyc=True):
        self.N, self.M, self.cyc = N, M or N, cyc

    def commute(self, a, b):
        d = abs(a - b)
        return min(d, self.N - d) >= 2 if self.cyc else d >= 2

    def nf(self, w):  # lex-least word in the class modulo swaps of commuting letters
        w, out = list(w), []
        while w:  # a letter can be moved to the front if it commutes with all letters before it
            free = [i for i, a in enumerate(w) if all(self.commute(a, b) for b in w[:i])]
            i = min(free, key=lambda i: w[i])
            out.append(w.pop(i))
        return tuple(out)

    def mul(self, x, y):
        out = {}
        for (w1, k1), c1 in x.items():
            for (w2, k2), c2 in y.items():
                key = (self.nf(w1 + w2), (k1 + k2) % self.M)
                out[key] = out.get(key, 0) + c1 * c2
        return {k: c for k, c in out.items() if c}

    def lin(self, *terms):  # sum of integer * element
        out = {}
        for c, x in terms:
            for k, v in x.items():
                out[k] = out.get(k, 0) + c * v
        return {k: c for k, c in out.items() if c}

    def cm(self, x, y):
        return self.lin((1, self.mul(x, y)), (-1, self.mul(y, x)))

    def e(self, j):
        return {((j % self.N,), 0): 1}

    def q(self, *ks):  # sum of q^k, e.g. q(1, -1) = q + q^-1
        return self.lin(*[(1, {((), k % self.M): 1}) for k in ks])

    def raw(self, *terms):  # signed raw words, normalised
        return self.lin(*[(c, {(self.nf(tuple(w % self.N for w in ws)), 0): 1}) for c, ws in terms])

    def u(self, j):  # u_j = [e_j, e_{j+1}], so q_j = i u_j
        return self.cm(self.e(j), self.e(j + 1))

    def mode(self, m, dens):  # sum_j q^{mj} dens(j), j = 0..N-1 unreduced
        return self.lin(*[(1, self.mul(self.q(m * j), dens(j))) for j in range(self.N)])

    def neg(self, x):
        return self.lin((-1, x))

    def power(self, x, p):
        out = self.q(0)
        for _ in range(p):
            out = self.mul(out, x)
        return out


class Nf(unittest.TestCase):
    def test_noncommutative_and_seam(self):
        A = Alg(5)
        self.assertNotEqual(A.nf((0, 1)), A.nf((1, 0)))
        self.assertEqual(A.nf((2, 0, 4)), A.nf((0, 2, 4)))   # 0,2 commute; 4,2 commute; 4,0 do not
        self.assertNotEqual(A.nf((4, 0)), A.nf((0, 4)))        # seam bond is a real bond
        self.assertEqual(Alg(5, cyc=False).nf((4, 0)), (0, 4))  # control: open ring drops it


class RangeOne(unittest.TestCase):
    def f(self, A, m, dens=None):
        dens = dens or A.e
        return A.cm(A.mode(m, dens), A.mode(-m, dens))

    def test_f2_equals_2cos_f1_with_seam(self):
        for N in (5, 6, 7):
            A = Alg(N)
            f1, f2 = self.f(A, 1), self.f(A, 2)
            self.assertTrue(f1)
            self.assertEqual(f2, A.mul(A.q(1, -1), f1))
            Asum = A.lin(*[(1, A.u(j)) for j in range(N)])  # includes the seam bond u_{N-1}
            for m in (1, 2, 3):
                self.assertEqual(self.f(A, m), A.mul(A.lin((1, A.q(-m)), (-1, A.q(m))), Asum))
            # controls: sign, and phases not N-periodic (seam pair gets q^{m(N-1)} != q^{-m})
            self.assertNotEqual(f2, A.neg(A.mul(A.q(1, -1), f1)))
            B = Alg(N, M=2 * N)
            self.assertNotEqual(self.f(B, 2), B.mul(B.q(1, -1), self.f(B, 1)))

    def test_range_two_cos_combination(self):
        for N, t in ((7, 2), (8, -2)):
            A = Alg(N)
            h = lambda j: A.lin((1, A.e(j)), (t, A.u(j)))   # sites j..j+2
            Br = lambda r: A.lin(*[(1, A.cm(h(l + r), h(l))) for l in range(N)])
            B1, B2 = Br(1), Br(2)
            self.assertEqual(Br(3), {})                      # range 2
            f = lambda m: self.f(A, m, h)
            self.assertEqual(f(1), A.lin((1, A.mul(A.lin((1, A.q(1)), (-1, A.q(-1))), B1)),
                                          (1, A.mul(A.lin((1, A.q(2)), (-1, A.q(-2))), B2))))
            lhs = A.lin((1, f(2)), (-1, A.mul(A.q(1, -1), f(1))))
            c = A.mul(A.lin((1, A.q(2)), (-1, A.q(-2))), A.lin((1, A.q(2, -2)), (-1, A.q(1, -1))))
            self.assertEqual(lhs, A.mul(c, B2))
            self.assertTrue(B2)
            self.assertNotEqual(lhs, A.neg(A.mul(c, B2)))   # orientation control

    def test_bulk_identity_R4(self):
        for N in (5, 6, 7):
            A = Alg(N)
            S = A.mode(0, A.e)
            for m in (1, 2, -1):
                lhs = A.cm(S, A.mode(m, A.e))
                Q = A.mode(m, A.u)
                rhs = A.mul(A.lin((1, A.q(m)), (-1, A.q(0))), Q)
                self.assertEqual(lhs, rhs)
                self.assertTrue(lhs)
                # controls: seam bond dropped; wrong exponent; wrong bond orientation
                Qno = A.lin(*[(1, A.mul(A.q(m * j), A.u(j))) for j in range(N - 1)])
                self.assertNotEqual(lhs, A.mul(A.lin((1, A.q(m)), (-1, A.q(0))), Qno))
                self.assertNotEqual(lhs, A.mul(A.lin((1, A.q(-m)), (-1, A.q(0))), Q))
                self.assertNotEqual(lhs, A.neg(rhs))
            B = Alg(N, M=2 * N)   # q^N = -1: odd m breaks the cyclic reindexing at the seam
            self.assertNotEqual(B.cm(B.mode(0, B.e), B.mode(1, B.e)),
                                B.mul(B.lin((1, B.q(1)), (-1, B.q(0))), B.mode(1, B.u)))


class Differences(unittest.TestCase):
    def test_fourth_difference_explicit_pairs(self):
        N, t, k = 7, 2, 1
        A = Alg(N)
        h = lambda j: A.lin((1, A.e(j)), (t, A.u(j)))
        L = lambda m: A.mode(m, h)
        F_ = lambda m: A.cm(L(m), L(k - m))
        m0, p = -2, 4
        lhs = A.lin(*[((-1) ** (p - i) * comb(p, i), F_(m0 + i)) for i in range(p + 1)])

        def explicit(power, sign=1):
            terms = []
            for j in range(N):
                for l in range(N):
                    if min((j - l) % N, (l - j) % N) in (1, 2):  # all other pairs commute
                        d = sign * (j - l)
                        phi1 = A.lin((1, A.q(d)), (-1, A.q(0)))
                        ph = A.mul(A.q(m0 * (j - l) + k * l), A.power(phi1, power))
                        terms.append((1, A.mul(ph, A.cm(h(j), h(l)))))
            return A.lin(*terms)

        self.assertTrue(lhs)
        self.assertEqual(lhs, explicit(4))
        self.assertNotEqual(lhs, explicit(3))        # wrong order of difference
        self.assertNotEqual(lhs, explicit(4, -1))    # wrong orientation phi = q^{l-j}

    def test_four_site_mixed_jacobi(self):
        for N in (6, 7):
            A = Alg(N)
            for l in range(N):  # includes l with wrap through the seam
                a, b, c, d = (A.e(l + 2), A.e(l + 3), A.e(l), A.e(l + 1))
                tau = A.cm(a, A.u(l))                         # [e_{l+2},[e_l,e_{l+1}]]
                lhs = A.cm(A.u(l + 2), A.u(l))                # [u_{l+2}, u_l]
                self.assertEqual(lhs, A.neg(A.cm(b, tau)))    # Jacobi, using [e_{l+3},u_l]=0
                w = (l + 2, l + 3, l, l + 1), (l + 2, l + 3, l + 1, l), (l + 3, l + 2, l, l + 1), (l + 3, l + 2, l + 1, l)
                v = (l, l + 1, l + 2, l + 3), (l, l + 1, l + 3, l + 2), (l + 1, l, l + 2, l + 3), (l + 1, l, l + 3, l + 2)
                expl = A.raw((1, w[0]), (-1, w[1]), (-1, w[2]), (1, w[3]),
                             (-1, v[0]), (1, v[1]), (1, v[2]), (-1, v[3]))
                self.assertEqual(lhs, expl)
                self.assertTrue(lhs)
                self.assertNotEqual(lhs, A.cm(b, tau))        # sign control
                self.assertEqual(A.cm(A.u(l), A.u(l + 2)), A.neg(lhs))
                # [q_{l+1},e_l] = [e_{l+2},[e_l,e_{l+1}]],  [e_{l+1},q_l] = -[e_{l+1},[e_{l+1},e_l]]
                self.assertEqual(A.cm(A.u(l + 1), c), tau)
                self.assertEqual(A.cm(d, A.u(l)), A.neg(A.cm(d, A.cm(d, c))))
                self.assertNotEqual(A.cm(c, A.u(l + 1)), tau)


class Cubic(unittest.TestCase):
    def test_exact_cubic_and_central_normalisation(self):
        c = F(8)                                   # half-E8 comparator
        p = lambda m: c / 12 * (m ** 3 - m)        # f(m) = 2mL0 + (c/12)(m^3 - m) with L0 = 0
        d = lambda g, n, m: g(m) if n == 0 else d(g, n - 1, m + 1) - d(g, n - 1, m)
        for m in range(-3, 4):
            self.assertEqual(d(p, 4, m), 0)
            self.assertEqual(d(p, 3, m), c / 2)    # third difference of (m^3 - m) is 6
        self.assertEqual((p(0), p(1), p(-1)), (0, 0, 0))
        self.assertEqual(p(2), c / 2)              # f(2) = c/2 fixes B = c/12 from the roots 0, +-1
        self.assertNotEqual(c / 24 * (2 ** 3 - 2), c / 2)


if __name__ == "__main__":
    unittest.main()
