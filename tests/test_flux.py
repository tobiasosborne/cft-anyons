"""Exact checks of Temperley-Lieb, seam and current identities on cyclic E8 height paths.

Diagnostics in Q(d), d = 2cos(pi/30), with no continuum statement.  States are closed
height paths a_0..a_{2N-1} on E8 (heights alternate between EVEN and odd nodes).
U_i replaces a_i by any b adjacent to r when a_{i-1}=a_{i+1}=r, with weight d_b/d_r
(a diagonal similarity of the unitary TL matrix; d is the Perron-Frobenius vector).
Indices are cyclic mod 2N; odd U are internal, even U sit on boundaries.  Commutators
are the real words [A,B]=AB-BA, with no factor of i.  The identities are checked on
chosen paths only (nonzero outputs are asserted), not on the whole path space.
"""
import math
import unittest
from fractions import Fraction as F
from functools import lru_cache

if __package__:
    from .test_half_e8 import ADJ, EVEN
else:
    from test_half_e8 import ADJ, EVEN

LOW = (1, 0, -8, 0, 14, 0, -7, 0)  # low coefficients of d^8-7d^6+14d^4-8d^2+1
NBR = [[b for b in range(8) if ADJ[a][b]] for a in range(8)]
N = 5
PATHS = [(4, 3, 4, 5, 4, 3, 4, 5, 4, 3), (4, 7, 4, 3, 4, 5, 4, 7, 4, 3)]  # many returns; node 7
JS = (0, N - 1)  # j = N-1 wraps the seam


class Q:
    """Element of Q[x]/(x^8-7x^6+14x^4-8x^2+1), x = d."""
    __slots__ = ("c",)

    def __init__(self, c):
        self.c = tuple(c)

    def __add__(self, o):
        return Q(a + b for a, b in zip(self.c, o.c))

    def __sub__(self, o):
        return Q(a - b for a, b in zip(self.c, o.c))

    def __hash__(self):
        return hash(self.c)

    def __eq__(self, other):
        return isinstance(other, Q) and self.c == other.c

    @lru_cache(maxsize=4096)
    def __mul__(self, o):
        if not isinstance(o, Q):
            return Q(a * o for a in self.c)
        p = [F(0)] * 15
        for i, a in enumerate(self.c):
            if a:
                for j, b in enumerate(o.c):
                    p[i + j] += a * b
        for k in range(14, 7, -1):  # x^8 = -sum LOW[i] x^i
            for i, m in enumerate(LOW):
                p[k - 8 + i] -= p[k] * m
        return Q(p[:8])

    def zero(self):
        return not any(self.c)


ZERO, ONE, X = Q([F(0)] * 8), Q([F(1)] + [F(0)] * 7), Q([F(0), F(1)] + [F(0)] * 6)


def inverse(q):
    """Solve q*y = 1 by Gaussian elimination (the quotient ring is a field)."""
    cols = [q * Q([F(int(i == j)) for i in range(8)]) for j in range(8)]
    m = [[cols[j].c[i] for j in range(8)] + [F(int(i == 0))] for i in range(8)]
    for k in range(8):
        piv = next(r for r in range(k, 8) if m[r][k])
        m[k], m[piv] = m[piv], m[k]
        m[k] = [v / m[k][k] for v in m[k]]
        for r in range(8):
            if r != k and m[r][k]:
                m[r] = [a - m[r][k] * b for a, b in zip(m[r], m[k])]
    return Q(m[i][8] for i in range(8))


# Perron-Frobenius vector of ADJ: chain d_0=1, d_1=d, ..., d_4; d_7 = d_4/d; then d_5, d_6.
DIM = [ONE, X]
for _ in range(3):
    DIM.append(DIM[-1] * X - DIM[-2])
D7 = DIM[4] * inverse(X)
DIM += [DIM[4] * X - DIM[3] - D7, None, D7]
DIM[6] = DIM[5] * X - DIM[4]
W = {(r, b): DIM[b] * inverse(DIM[r]) for r in range(8) for b in NBR[r]}


def vsum(*terms):
    """sum of c*v over (c, v) with c a Fraction or Q; vectors are dicts path -> Q."""
    out = {}
    for c, v in terms:
        for s, x in v.items():
            out[s] = out.get(s, ZERO) + x * c
    return {s: x for s, x in out.items() if not x.zero()}


def U(i):
    def apply(v):
        out = {}
        for s, x in v.items():
            j, r = i % len(s), s[i % len(s) - 1]
            if r == s[(j + 1) % len(s)]:
                for b in NBR[r]:
                    u = s[:j] + (b,) + s[j + 1:]
                    out[u] = out.get(u, ZERO) + x * W[(r, b)]
        return {s: x for s, x in out.items() if not x.zero()}
    return apply


def comm(A, B):
    return lambda v: vsum((1, A(B(v))), (-1, B(A(v))))


def lc(*terms):
    """Linear combination of operators: lc((c, A), ...)."""
    return lambda v: vsum(*[(c, A(v)) for c, A in terms])


def hams(alpha=F(1, 2)):
    """h_j = U_{2j} + (1-alpha) U_{2j-1} + alpha U_{2j+1}; alpha=1/2 is the symmetric split."""
    return [lc((1, U(2 * j)), (1 - alpha, U(2 * j - 1)), (alpha, U(2 * j + 1))) for j in range(N)]


def t(i):
    return comm(U(i), U(i + 1))


def tau(i):
    return comm(U(i + 2), t(i))


def B(i):
    return lc((2, U(i)), (1, tau(i - 1)))


def diff(a, b):
    return vsum((1, a), (-1, b))


def sums(h):
    """total Hamiltonian, nearest-neighbour fluxes [h_j,h_{j+1}], and total current."""
    flux = [comm(h[j], h[(j + 1) % N]) for j in range(N)]
    return lc(*[(1, g) for g in h]), flux, lc(*[(1, f) for f in flux])


class TestFlux(unittest.TestCase):
    def test_field_and_paths(self):
        x = 2 * math.cos(math.pi / 30)
        self.assertAlmostEqual(x ** 8 + sum(m * x ** i for i, m in enumerate(LOW)), 0, places=9)
        self.assertEqual((X * inverse(X)).c, ONE.c)
        for r in range(8):  # exact PF eigenvector: sum over neighbours = d * d_r, d_r > 0
            self.assertEqual(sum((DIM[b] for b in NBR[r]), ZERO).c, (DIM[r] * X).c)
            self.assertGreater(sum(float(a) * x ** i for i, a in enumerate(DIM[r].c)), 0)
        for p in PATHS:
            self.assertEqual(len(p), 2 * N)
            self.assertTrue(all(ADJ[p[i - 1]][p[i]] for i in range(len(p))))
            self.assertTrue(all(a in EVEN for a in p[::2]))

    def test_temperley_lieb_and_seam(self):
        n2, hits = 2 * N, 0
        for p in PATHS:
            v = {p: ONE}
            for i in range(n2):
                hits += bool(U(i)(v))
                self.assertEqual(diff(U(i)(U(i)(v)), lc((X, U(i)))(v)), {})
                for k in (i - 1, i + 1):  # includes the seam pair (2N-1, 0)
                    self.assertEqual(diff(U(i)(U(k)(U(i)(v))), U(i)(v)), {})
                for k in range(i + 2, i + n2 - 1):
                    self.assertEqual(comm(U(i), U(k))(v), {})
        self.assertGreater(hits, 8)

    def test_current_identities(self):
        h = hams()
        S, flux, J = sums(h)
        hits = [0, 0, 0]
        for p in PATHS:
            v = {p: ONE}
            self.assertEqual(diff(S(v), lc(*[(1, U(i)) for i in range(2 * N)])(v)), {})
            for j in JS:
                half = F(1, 2)
                eqs = [(flux[j], lc((half, t(2 * j)), (half, t(2 * j + 1)))),
                       (comm(S, flux[j]), lc((half, B(2 * j + 2)), (-half, B(2 * j)))),
                       (comm(h[(j + 2) % N], flux[j]), lc((F(1, 4), tau(2 * j + 1))))]
                for k, (lhs, rhs) in enumerate(eqs):
                    self.assertEqual(diff(lhs(v), rhs(v)), {})
                    hits[k] += bool(lhs(v))
        v = {PATHS[0]: ONE}
        self.assertEqual(comm(S, J)(v), {})  # conserved total current
        self.assertTrue(J(v) and all(c >= 2 for c in hits[:3]), hits)

    def test_negative_controls(self):
        S, flux, J = sums(hams())
        gS, gflux, gJ = sums(hams(F(1, 3)))  # asymmetric split: same sum, other local terms
        seam = lc(*[(1, U(i)) for i in range(2 * N - 1)])  # drops U_{2N-1}: seam error
        bad = dict.fromkeys(("split", "split_flux", "sign", "seam"), 0)
        v = {PATHS[0]: ONE}
        self.assertEqual(diff(gS(v), S(v)), {})
        bad["split_flux"] += bool(comm(gS, gJ)(v))
        bad["seam"] += bool(comm(seam, J)(v))
        for p in PATHS:
            v = {p: ONE}
            for j in JS:
                rhs = lc((F(1, 2), B(2 * j + 2)), (-F(1, 2), B(2 * j)))(v)
                bad["split"] += bool(diff(comm(gS, gflux[j])(v), rhs))
                wrong = lc((F(1, 2), t(2 * j)), (-F(1, 2), t(2 * j + 1)))(v)  # sign error
                bad["sign"] += bool(diff(flux[j](v), wrong))
        for name, c in bad.items():
            self.assertGreater(c, 0, name)


if __name__ == "__main__":
    unittest.main()
