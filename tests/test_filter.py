"""Exact checks for research/{filter,moments,folding}.md.

Checks, not proofs.  Laurent filters are dicts {exponent: Fraction}.  Phases
live in Q[ζ]/(ζ^8+1), the ring of ζ=e^{iπ/N} for N=8 (ζ^N=-1, ζ^{2N}=1;
Φ_16=ζ^8+1 is irreducible, so ring equality is equality at ζ and a ring
inequality is a genuine inequality).  The 28-inequality is tested on rational
extremal g only.  Nothing here says anything about a continuum limit.
"""
import unittest
from collections import Counter
from fractions import Fraction as F
from math import comb

N = 8


def lau(m, l0, norm):  # t^l0 (1+t)^m / norm
    return {l0 + i: F(comb(m, i), norm) for i in range(m + 1)}


W2, W3, W5 = lau(2, -1, 2), lau(3, 0, 4), lau(4, -2, 8)
FILTERS = [(W2, 2), (W3, 3), (W5, 4)]


def shift(p, s=1):
    return {e + s: c for e, c in p.items()}


def div1(p):  # p/(1+t) -> (quotient, remainder); remainder = ±p(-1)
    lo, hi = min(p), max(p)
    q, prev = {}, F(0)
    for e in range(lo, hi):
        prev = p.get(e, F(0)) - prev
        q[e] = prev
    return q, p.get(hi, F(0)) - prev


def nz(p):
    return {e: c for e, c in p.items() if c}


def moment(p, j, sgn=-1):
    return sum(c * F(sgn)**e * e**j for e, c in p.items())


def order(p):  # order of the zero at t=-1
    m = 0
    while True:
        q, r = div1(p)
        if r:
            return m
        p, m = q, m + 1


# --- ring Q[ζ]/(ζ^N+1) ---
def zeta(e, c=1):
    e %= 2 * N
    return {e: F(c)} if e < N else {e - N: F(-c)}


def radd(*xs):
    out = {}
    for x in xs:
        for i, c in x.items():
            out[i] = out.get(i, 0) + c
    return nz(out)


def rmul(x, y):
    out = {}
    for i, a in x.items():
        for j, b in y.items():
            k, s = (i + j, 1) if i + j < N else (i + j - N, -1)
            out[k] = out.get(k, 0) + s * a * b
    return nz(out)


def sc(x, c):
    return nz({i: c * a for i, a in x.items()})


def ev(p, k, sign=1):  # p(sign * ζ^{-k})
    return radd(*(sc(zeta(-k * e), c * F(sign)**e) for e, c in p.items()))


def til(p, s, k):  # sum over 2j+l=s of z^j p_l, z=ζ^{2k}
    return radd(*(zeta(2 * k * ((s - e) // 2), c) for e, c in p.items() if (s - e) % 2 == 0))


class Filters(unittest.TestCase):
    def test_zeros_and_moments(self):
        for W, m in FILTERS:
            self.assertEqual(sum(W.values()), 2)
            self.assertEqual(sum(c for e, c in W.items() if e % 2 == 0), 1)
            self.assertEqual(sum(c for e, c in W.items() if e % 2), 1)
            self.assertEqual(order(W), m)
            self.assertIsInstance(moment(W, m), F)
            self.assertTrue(all(isinstance(c, F) for c in ev(W, 1, -1).values()))
            self.assertEqual([moment(W, j) for j in range(m)], [0] * m)
            self.assertNotEqual(moment(W, m), 0)
            self.assertNotEqual(moment(W, 0, sgn=1), 0)  # control: no alternating sign
        self.assertEqual(W3, {0: F(1, 4), 1: F(3, 4), 2: F(3, 4), 3: F(1, 4)})
        self.assertEqual(sorted(W5.values()), [F(n, 8) for n in (1, 1, 4, 4, 6)])

    def test_three_sites_cannot_have_a_triple_zero(self):  # Vandermonde, rows j=0,1,2
        a = [[(-1) ** l * l**j for l in range(3)] for j in range(3)]
        det = (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
               - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
               + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
        self.assertNotEqual(det, 0)  # only w=0, contradicting W(1)=2

    def test_current_and_flux_filters(self):
        Q, r = div1(shift(W3))
        R, r2 = div1(Q)
        self.assertEqual((r, r2), (0, 0))
        self.assertEqual(Q, {1: F(1, 4), 2: F(1, 2), 3: F(1, 4)})  # t(1+t)^2/4
        self.assertEqual(R, {1: F(1, 4), 2: F(1, 4)})  # t(1+t)/4
        Q2, _ = div1(shift(W2))
        R2, r2 = div1(Q2)
        self.assertEqual((Q2, R2, r2), ({0: F(1, 2), 1: F(1, 2)}, {0: F(1, 2)}, 0))
        Q5, _ = div1(shift(W5))
        self.assertEqual(div1(Q5)[0], lau(2, -1, 8))
        # Q*(1+t)=tW exactly
        self.assertEqual(nz({e: Q.get(e, 0) + Q.get(e - 1, 0) for e in range(5)}), shift(W3))
        # control: a simple zero gives Q but R is not a Laurent polynomial
        W1 = {0: F(1), 1: F(1)}
        self.assertEqual(order(W1), 1)
        self.assertEqual(div1(shift(W1))[0], {1: F(1)})
        self.assertNotEqual(div1(div1(shift(W1))[0])[1], 0)


class Folding(unittest.TestCase):
    x = [r * r + 3 for r in range(2 * N)]  # generic scalar fine signal

    def fold_lhs(self, W, k):  # sum_j z^j sum_l w_l x_{2j+l}
        return radd(*(sc(zeta(2 * k * j), c * self.x[(2 * j + e) % (2 * N)])
                      for j in range(N) for e, c in W.items()))

    def fold_rhs(self, W, k, stag=-1):  # (W(t)D(p)+W(-t)D(p+π))/2, t=ζ^{-k}
        Dp = radd(*(sc(zeta(k * r), self.x[r]) for r in range(2 * N)))
        Dq = radd(*(sc(zeta(k * r), (-1) ** r * self.x[r]) for r in range(2 * N)))
        return sc(radd(rmul(ev(W, k), Dp), rmul(ev(W, k, stag), Dq)), F(1, 2))

    def test_decomposition(self):
        for W, _ in FILTERS:
            for k in range(0, 2 * N):
                self.assertEqual(self.fold_lhs(W, k), self.fold_rhs(W, k))
        k = 3  # controls
        self.assertNotEqual(self.fold_lhs(W3, k), self.fold_rhs(W3, k, stag=1))  # W(t) for W(-t)
        wrong = radd(*(sc(zeta(k * r), self.x[r]) for r in range(2 * N)))  # D(p) twice
        self.assertNotEqual(self.fold_lhs(W3, k), sc(radd(rmul(ev(W3, k), wrong), rmul(ev(W3, k, -1), wrong)), F(1, 2)))

    def test_local_gradients(self):
        for W, _ in FILTERS:
            Q, _ = div1(shift(W))
            R, _ = div1(Q)
            for k in (1, 2, 3, 5):
                z = zeta(2 * k)
                one_minus_z = radd({0: F(1)}, sc(z, -1))
                zb_minus_1 = radd(zeta(-2 * k), {0: F(-1)})
                for s in range(2 * N):
                    g1 = radd(til(W, s, k), sc(til(W, s + 1, k), -1))
                    self.assertEqual(g1, rmul(one_minus_z, til(Q, s, k)))
                    g2 = radd(til(Q, s - 1, k), sc(til(Q, s, k), -1))
                    self.assertEqual(g2, rmul(zb_minus_1, til(R, s, k)))
        # negative controls on W3, k=1: shifted Q, wrong sign, shifted R
        Q, _ = div1(shift(W3))
        R, _ = div1(Q)
        omz, opz = radd({0: F(1)}, sc(zeta(2), -1)), radd({0: F(1)}, zeta(2))
        bad = lambda f: any(f(s) for s in range(2 * N))  # noqa: E731
        d1 = lambda s: radd(til(W3, s, 1), sc(til(W3, s + 1, 1), -1))  # noqa: E731
        self.assertTrue(bad(lambda s: d1(s) != rmul(omz, til(shift(Q), s, 1))))
        self.assertTrue(bad(lambda s: d1(s) != rmul(opz, til(Q, s, 1))))
        d2 = lambda s: radd(til(Q, s - 1, 1), sc(til(Q, s, 1), -1))  # noqa: E731
        self.assertTrue(bad(lambda s: d2(s) != rmul(radd(zeta(-2), {0: F(-1)}), til(shift(R), s, 1))))


class LocalCoefficients(unittest.TestCase):
    def test_three_bond_spectral_coefficients(self):
        # TL at d=2 on qubits, U_i = 1 - swap. Orbit sum chosen to see
        # both cosines. The vector is unnormalised and need not be a ground state.
        word = tuple("0010110011")
        n = len(word)
        orbit = {word[j:] + word[:j] for j in range(n)}

        def value(*indices):
            vector = Counter(orbit)
            for i in reversed(indices):
                updated = Counter()
                for state, coeff in vector.items():
                    swapped = list(state)
                    j, k = i % n, (i + 1) % n
                    swapped[j], swapped[k] = swapped[k], swapped[j]
                    updated[state] += coeff
                    updated[tuple(swapped)] -= coeff
                vector = updated
            return sum(vector[state] for state in orbit)

        # Fourier coefficient at distance r is <[U_0,[sum U_j,U_r]]>.
        def coefficient(r):
            return sum(value(0, j, r) - value(0, r, j)
                       - value(j, r, 0) + value(r, j, 0) for j in range(n))

        u = value(0)
        b = value(0, 1) + value(1, 0)
        tau = value(2, 0, 1) - value(2, 1, 0) - value(0, 1, 2) + value(1, 0, 2)
        c1, c2 = 2*b - 2*u + tau, -tau
        self.assertEqual((c1, c2), (-8, 4))
        self.assertEqual([coefficient(r) for r in range(n)],
                         [-2*(c1+c2), c1, c2, 0, 0, 0, 0, 0, c2, c1])
        self.assertEqual(-4*c1 - 16*c2, 4*(2*u + 3*tau - 2*b))
        self.assertEqual(16*c2, -16*tau)


class Inequality28(unittest.TestCase):
    """F_k = K t_k g(2 t_k), t_k=v_k(1-v_k), v_2=4 v_1(1-v_1), g affine, g(v_1),g(1)>=0."""

    @staticmethod
    def ratio(v1, g):
        t1 = v1 * (1 - v1)
        v2 = 4 * t1
        t2 = v2 * (1 - v2)
        assert t2 == 4 * t1 * (1 - 2 * v1) ** 2
        return t2 * g(2 * t2) / (t1 * g(2 * t1))

    def test_extremals_and_bound(self):
        v1s = [F(1, 4), F(1, 10), F(1, 100), F(1, 10**4), F(1, 10**6)]
        for v1 in v1s:
            lo, hi = (lambda v: v - v1), (lambda v: 1 - v)
            for a, b in [(1, 0), (0, 1), (1, 1), (1, 5), (7, 1)]:
                g = lambda v: a * lo(v) + b * hi(v)  # noqa: E731
                self.assertGreater(g(2 * v1 * (1 - v1)), 0)
                self.assertLessEqual(self.ratio(v1, g), 28)
            self.assertLessEqual(self.ratio(v1, hi), 4)
        rs = [self.ratio(v1, lambda v, v1=v1: v - v1) for v1 in v1s]
        self.assertEqual(rs, sorted(rs))  # increases as v1 -> 0
        self.assertLess(28 - rs[-1], F(1, 1000))  # constant 28 approached
        self.assertGreater(rs[-2], 27)  # a premature 27 fails
        self.assertGreater(rs[-1], 27)


if __name__ == "__main__":
    unittest.main()
