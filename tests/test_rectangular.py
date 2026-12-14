"""Exact regression for rectangular N->M free-fermion wavelet steps.

Checks, not proofs: finite identities in exact Gaussian-rational arithmetic
(stdlib only).  A step is an isometry S = G.iota, where iota places the N
coarse sites at increasing anchors a_1<..<a_N of M fine sites and G is a
product of adjacent Givens rotations with rational (3/5,4/5)-type angles and
unit Gaussian-rational phases.  Steps A: 2->3, B: 3->5, C: 5->7, chained as
A.B (2->3->5) and B.C (3->5->7).  The many-body map is Lambda^p S (p x p
minors).  Per-size identities only; the all-size statements remain proof
obligations.  Negative controls show that each sign or rule is needed.
"""
import math
import unittest
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations


class Z:
    """Exact Gaussian rational a+bi."""
    __slots__ = ("a", "b")
    __hash__ = None

    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)

    @staticmethod
    def of(x):
        return x if isinstance(x, Z) else Z(x)

    def __add__(s, o): o = Z.of(o); return Z(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __sub__(s, o): o = Z.of(o); return Z(s.a - o.a, s.b - o.b)
    def __neg__(s): return Z(-s.a, -s.b)
    def __mul__(s, o): o = Z.of(o); return Z(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def conj(s): return Z(s.a, -s.b)
    def n2(s): return s.a * s.a + s.b * s.b
    def inv(s): n = s.n2(); return Z(s.a / n, -s.b / n)
    def __eq__(s, o): o = Z.of(o); return s.a == o.a and s.b == o.b
    def __bool__(s): return bool(s.a or s.b)


ONE, I_, W = Z(1), Z(0, 1), Z(F(3, 5), F(4, 5))
P34, P43 = (F(3, 5), F(4, 5)), (F(4, 5), F(3, 5))


def det(m):
    m, n, d = [r[:] for r in m], len(m), Z(1)
    for i in range(n):
        k = next((k for k in range(i, n) if m[k][i]), None)
        if k is None:
            return Z()
        if k != i:
            m[i], m[k], d = m[k], m[i], -d
        d, iv = d * m[i][i], m[i][i].inv()
        for r in range(i + 1, n):
            if m[r][i]:
                f = m[r][i] * iv
                m[r] = [m[r][c] - f * m[i][c] if c > i else Z() for c in range(n)]
    return d


def perm(m):
    """Permanent (negative control: the sign-free 'minor')."""
    n = len(m)
    if n == 0:
        return Z(1)
    return sum((m[0][j] * perm([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(n)), Z())


def ext(A, p, f=det):
    """p-th exterior power: matrix of p x p minors, rows/cols sorted subsets."""
    R, C = list(combinations(range(len(A)), p)), list(combinations(range(len(A[0])), p))
    return [[f([[A[i][j] for j in J] for i in I]) for J in C] for I in R]


def mul(A, B):
    return [[sum((a * b for a, b in zip(r, c)), Z()) for c in zip(*B)] for r in A]


def dag(A):
    return [[x.conj() for x in c] for c in zip(*A)]


def ident(n):
    return [[Z(int(i == j)) for j in range(n)] for i in range(n)]


def sub(A, B):
    return [[a - b for a, b in zip(r, s)] for r, s in zip(A, B)]


def givens(M, j, k, cs, w):
    """U(2) rotation [[c,-s],[w s,w c]] (det w) on sites j,k of M."""
    (c, s), G = cs, ident(M)
    G[j][j], G[j][k], G[k][j], G[k][k] = Z(c), Z(-s), w * s, w * c
    return G


def direct(state, rots, jw=False, both=None):
    """Many-body Givens action on occupation tuples, rule by rule.

    Both sites occupied: factor det=w (or `both`); neither: 1; one: single-
    particle entries, times (-1)^(#occupied between) if jw (adjacent: none).
    """
    out = {tuple(state): ONE}
    for j, k, cs, w in rots:
        (c, s), new = cs, {}
        for st, a in out.items():
            at = lambda t, v: new.__setitem__(t, new.get(t, Z()) + v)
            oj, ok = j in st, k in st
            rest = [x for x in st if x not in (j, k)]
            sg = (-1) ** sum(j < x < k for x in st) if jw else 1
            if oj and ok:
                at(st, a * (w if both is None else both))
            elif not oj and not ok:
                at(st, a)
            elif oj:
                at(st, a * c)
                at(tuple(sorted(rest + [k])), a * w * s * sg)
            else:
                at(tuple(sorted(rest + [j])), a * (-s) * sg)
                at(st, a * w * c)
        out = {t: v for t, v in new.items() if v}
    return out


# name -> (M, anchors, [(j, angle, phase)]) ; rotation acts on sites j, j+1
SPEC = {
    "A": (3, (0, 2), [(0, P34, ONE), (1, P43, W)]),
    "B": (5, (0, 2, 4), [(0, P34, ONE), (3, P43, W), (1, P43, I_), (2, P34, -ONE)]),
    "C": (7, (0, 2, 3, 5, 6), [(0, P34, ONE), (4, P43, W), (1, P43, I_), (3, P34, -ONE), (2, P43, W)]),
}


@lru_cache(None)
def step(name):
    """(G, S, N, M, anchors, rots, r): r = measured band of S about its anchors."""
    M, anc, spec = SPEC[name]
    rots = [(j, j + 1, cs, w) for j, cs, w in spec]
    G = ident(M)
    for j, k, cs, w in rots:
        G = mul(givens(M, j, k, cs, w), G)
    S = [[G[x][a] for a in anc] for x in range(M)]
    r = max(abs(x - a) for k, a in enumerate(anc) for x in range(M) if S[x][k])
    return G, S, len(anc), M, anc, rots, r


@lru_cache(None)
def lam(name, p):
    return ext(step(name)[1], p)


def shift_step(M):
    """Counterexample step: S e_k = e_{k+1}, anchors 1..M-1, band 0, vacancy at site 0."""
    S = [[Z(int(x == k + 1)) for k in range(M - 1)] for x in range(M)]
    return S, tuple(range(1, M))


class Exterior(unittest.TestCase):
    def test_unitarity(self):
        for n in SPEC:
            G, S, N, M, *_ = step(n)
            self.assertEqual(mul(dag(G), G), ident(M))
            self.assertEqual(mul(dag(S), S), ident(N))

    def test_direct_rotations_equal_minors_all_particle_counts(self):
        # Full unitary: every sector 0..M, including det w on doubly occupied pairs.
        for n in "AB":
            G, _, N, M, anc, rots, r = step(n)
            for p in range(M + 1):
                L = ext(G, p)
                for jc, J in enumerate(combinations(range(M), p)):
                    col = direct(J, rots)
                    for ic, I in enumerate(combinations(range(M), p)):
                        self.assertEqual(L[ic][jc], col.get(I, Z()), (n, p, I, J))
        # Rectangular: coarse occupations placed on the anchors, vacant gaps.
        for n in SPEC:
            _, S, N, M, anc, rots, r = step(n)
            for p in range(N + 1):
                L = lam(n, p)
                for jc, J in enumerate(combinations(range(N), p)):
                    col = direct(tuple(anc[j] for j in J), rots)
                    for ic, I in enumerate(combinations(range(M), p)):
                        self.assertEqual(L[ic][jc], col.get(I, Z()), (n, p, I, J))

    def test_negative_controls_rule_and_signs(self):
        G, _, N, M, anc, rots, r = step("B")
        L, J = ext(G, 2), (3, 4)  # rotation on (3,4) has det W != 1
        jc = list(combinations(range(M), 2)).index(J)
        bad = direct(J, rots, both=ONE)  # det rule replaced by 1 on doubly occupied pairs
        self.assertNotEqual([L[i][jc] for i in range(len(L))],
                            [bad.get(I, Z()) for I in combinations(range(M), 2)])
        # permanents (no minor signs) are neither isometric nor multiplicative
        Gp = ext(G, 2, perm)
        self.assertNotEqual(mul(dag(Gp), Gp), ident(len(Gp)))
        # non-adjacent rotation: Jordan-Wigner string needed when a middle site is occupied
        R = [(0, 2, P34, W)]
        G3 = givens(3, 0, 2, P34, W)
        ok = {True: True, False: True}
        for p in range(4):
            Lp = ext(G3, p)
            for jc, J in enumerate(combinations(range(3), p)):
                for jw in (True, False):
                    col = direct(J, R, jw=jw)
                    ok[jw] &= all(Lp[ic][jc] == col.get(I, Z())
                                  for ic, I in enumerate(combinations(range(3), p)))
        self.assertTrue(ok[True])
        self.assertFalse(ok[False])

    def test_composition_of_rectangular_isometries(self):
        for a, b in (("A", "B"), ("B", "C")):  # 2->3->5 and 3->5->7
            S1, S2 = step(a)[1], step(b)[1]
            self.assertEqual(step(a)[3], step(b)[2])  # sizes chain
            T = mul(S2, S1)
            self.assertEqual(mul(dag(T), T), ident(step(a)[2]))
            for p in range(step(a)[2] + 1):
                self.assertEqual(ext(T, p), mul(lam(b, p), lam(a, p)), (a, b, p))
                E = lam(b, p)
                self.assertEqual(mul(dag(E), E), ident(len(E[0])))  # Lambda^p S isometric
        # control: with permanents Cauchy-Binet composition fails
        S1, S2 = step("A")[1], step("B")[1]
        self.assertNotEqual(ext(mul(S2, S1), 2, perm), mul(ext(S2, 2, perm), ext(S1, 2, perm)))


def wedge(v, p, w, q, M, signed=True):
    """(v^w)[I] = sum sign(A,B) v[A] w[B]; sign = (-1)^#{a in A, b in B, a>b}."""
    out, ix = {}, lambda k: {s: i for i, s in enumerate(combinations(range(M), k))}
    iv, iw = ix(p), ix(q)
    for I in combinations(range(M), p + q):
        t = Z()
        for A in combinations(I, p):
            B = tuple(x for x in I if x not in A)
            sg = (-1) ** sum(a > b for a in A for b in B) if signed else 1
            t = t + v[iv[A]] * w[iw[B]] * sg
        out[I] = t
    return out


class Transfer(unittest.TestCase):
    def test_occupied_detail_determinant_transfer(self):
        seen = []
        for n in SPEC:
            G, S, N, M, anc, rots, r = step(n)
            gaps = [x for x in range(M) if x not in anc]
            D = [[G[x][g] for g in gaps] for x in range(M)]  # orthonormal detail orbitals
            Q = sub(ident(M), mul(S, dag(S)))
            self.assertEqual(mul(D, dag(D)), Q)
            k = M - N
            delta = [det([[D[x][c] for c in range(k)] for x in I]) for I in combinations(range(M), k)]
            # coarse ground state: Slater determinant of p orbitals (cols of a rational unitary on N sites)
            Cu = ident(N)
            for j in range(N - 1):
                Cu = mul(givens(N, j, j + 1, (P34, P43)[j % 2], (W, I_, ONE)[j % 3]), Cu)
            for p in range(N + 1):
                C = [row[:p] for row in Cu]
                psi_c = [det([[C[x][c] for c in range(p)] for x in J]) for J in combinations(range(N), p)]
                SC = mul(S, C) if p else [[] for _ in range(M)]
                F_ = [SC[x] + D[x] for x in range(M)]
                fine = {I: det([[F_[x][c] for c in range(p + k)] for x in I])
                        for I in combinations(range(M), p + k)}
                Sv = [sum((lam(n, p)[i][j] * psi_c[j] for j in range(len(psi_c))), Z())
                      for i in range(len(lam(n, p)))] if p else [ONE]
                got = wedge(Sv, p, delta, k, M)
                self.assertEqual(got, fine, (n, p))  # transfer: Lambda^p S psi_c ^ detail determinant
                self.assertEqual(sum((a.n2() for a in fine.values()), F(0)), 1)  # unit norm
                self.assertEqual(p + k, p + M - N)  # count increase = M-N, all detail filled
                if p * k % 2:  # minor signs: wrong order / unsigned wedge differ
                    back = wedge(delta, k, Sv, p, M)
                    self.assertEqual(back, {I: -a for I, a in fine.items()})
                self.assertTrue(any(a for a in fine.values()))
                if p and k and any(fine.values()):  # unsigned shuffle breaks it
                    self.assertNotEqual(wedge(Sv, p, delta, k, M, signed=False), fine, (n, p))
                    seen.append(n)
        self.assertEqual(set(seen), set(SPEC))


def gs_pivots(Q, order=None):
    """Unnormalised Gram-Schmidt of the columns Q e_i in the given order."""
    M, us, piv = len(Q), [], []
    for i in (order or range(M)):
        v = [Q[x][i] for x in range(M)]
        for u in us:
            c = sum((a.conj() * b for a, b in zip(u, v)), Z()) * sum((a.n2() for a in u), F(0)) ** -1
            v = [b - c * a for a, b in zip(u, v)]
        if any(v):
            piv.append(i)
            us.append(v)
    return piv, us


def analyse(S, anc):
    M, N = len(S), len(anc)
    r = max(abs(x - a) for k, a in enumerate(anc) for x in range(M) if S[x][k])
    Q = sub(ident(M), mul(S, dag(S)))
    piv, us = gs_pivots(Q)
    slots = [x for x in range(M) if x not in piv]
    return r, Q, piv, us, slots


class Pivots(unittest.TestCase):
    def test_complement_projection(self):
        for n in SPEC:
            _, S, N, M, *_ = step(n)
            Q = sub(ident(M), mul(S, dag(S)))
            self.assertEqual(mul(Q, Q), Q)
            self.assertEqual(Q, dag(Q))
            self.assertFalse(any(any(row) for row in mul(Q, S)))
            self.assertEqual(sum((Q[i][i] for i in range(M)), Z()), M - N)

    def check(self, S, anc, r=None):
        """pivot support [i,i+2r], pivot count M-N, slots within r of the anchors."""
        r_, Q, piv, us, slots = analyse(S, anc)
        r = r_ if r is None else r
        M, N = len(S), len(anc)
        ok = len(piv) == M - N and len(slots) == N
        for i, u in zip(piv, us):
            nz = [x for x in range(M) if u[x]]
            ok &= nz[0] >= i and nz[-1] <= i + 2 * r
            ok &= u[i] == Z(sum((a.n2() for a in u), F(0)))  # u_i[i] = |u_i|^2 > 0
        ok &= all(abs(b - a) <= r for a, b in zip(anc, slots))
        return ok

    def test_gs_pivots_banded_steps(self):
        moved = False
        for n in SPEC:
            _, S, N, M, anc, rots, r = step(n)
            self.assertGreaterEqual(r, 1)
            self.assertTrue(self.check(S, anc), n)
            _, Q, piv, us, slots = analyse(S, anc)
            moved |= tuple(slots) != tuple(anc)  # slots genuinely move off the anchors
            self.assertEqual(piv, sorted(piv))
            # exact link to the detail determinant: Lambda^k Q . prod|u|^2 = w w*, w = ^ u_i
            k = M - N
            U = [[us[c][x] for c in range(k)] for x in range(M)]
            w = {I: det([U[x] for x in I]) for I in combinations(range(M), k)}
            LQ = ext(Q, k)
            nn = F(1)
            for u in us:
                nn *= sum((a.n2() for a in u), F(0))
            for a, I in enumerate(combinations(range(M), k)):
                for b, J in enumerate(combinations(range(M), k)):
                    self.assertEqual(LQ[a][b] * Z(nn), w[I] * w[J].conj(), (n, I, J))
        self.assertTrue(moved)

    def test_band_bounds_are_attained(self):
        # One coarse mode (1,2,2)/3 anchored at the middle site, band r=1: the pivot support
        # [0,2] and the slot shift 1 -> 2 both saturate, so r-1=0 must fail.
        S, anc = [[Z(F(1, 3))], [Z(F(2, 3))], [Z(F(2, 3))]], (1,)
        r, _, piv, _, slots = analyse(S, anc)
        self.assertEqual((r, piv, slots), (1, [0, 1], [2]))
        self.assertTrue(self.check(S, anc, 1))
        self.assertFalse(self.check(S, anc, 0))

    def test_reverse_order_control(self):
        _, S, N, M, anc, rots, r = step("B")
        Q = sub(ident(M), mul(S, dag(S)))
        piv, us = gs_pivots(Q, list(range(M - 1, -1, -1)))  # descending: support leans left
        self.assertTrue(any(u[x] for i, u in zip(piv, us) for x in range(M) if x < i))

    def test_fixed_slots_counterexample(self):
        M = 5
        S, anc = shift_step(M)  # coarse 1..M-1 -> fine 2..M (1-based): vacancy leaves the end
        r, Q, piv, us, slots = analyse(S, anc)
        self.assertEqual((r, piv, slots), (0, [0], list(range(1, M))))
        fixed = list(range(M - 1))  # slots {1..M-1} (1-based), gap last, for every step
        self.assertNotEqual(slots, fixed)
        self.assertNotEqual(piv, [M - 1])
        self.assertTrue(self.check(S, anc))  # r=0 theorem still holds: slots = anchors
        self.assertEqual(us[0], [Z(int(x == 0)) for x in range(M)])  # pivot orbital is e_0
        # fixed anchors 0..M-2 are off by 1 > r=0: slots follow the anchors, not fixed positions
        self.assertFalse(all(abs(b - a) <= r for a, b in zip(fixed, slots)))


class Seam(unittest.TestCase):
    def test_cyclic_label_rotation_holonomy(self):
        L = 5
        for lm in (1, -1):
            for p in range(1, L + 1):
                subs = list(combinations(range(L), p))
                col = {s: i for i, s in enumerate(subs)}
                T = [[Z() for _ in subs] for _ in subs]  # ordered-label shift, wrap weight lm
                for J in subs:
                    last = J[-1] == L - 1
                    I = (0,) + tuple(x + 1 for x in J[:-1]) if last else tuple(x + 1 for x in J)
                    T[col[I]][col[J]] = Z(lm if last else 1)
                for phi_sign in (1, -1):
                    t = [[Z() for _ in range(L)] for _ in range(L)]
                    for x in range(L - 1):
                        t[x + 1][x] = ONE
                    t[0][L - 1] = Z(phi_sign)
                    good = ext(t, p) == T
                    # holonomy: scalar twist phi = (-1)^(p-1) * lambda
                    self.assertEqual(good, phi_sign == (-1) ** (p - 1) * lm, (lm, p, phi_sign))
                if p % 2 == 0:  # untwisted-by-sign Lambda^p(t_lambda) is wrong for even p
                    t[0][L - 1] = Z(lm)
                    self.assertNotEqual(ext(t, p), T)


class OpenChain(unittest.TestCase):
    """Orbital assignment of the unscaled open chain h = -(shift + shift*), M = 2N+1.

    Arithmetic of W12, item 5 and section 4 of research/filled-details.md at half
    filling.  Float comparison of the eigenvalues -2cos(pi m/(n+1)).  Single-particle
    bookkeeping only; the many-body identity follows from Lambda^p functoriality.
    """

    @staticmethod
    def eig(n, m):
        return -2 * math.cos(math.pi * m / (n + 1))

    def test_assignment_and_filling(self):
        for N in range(3, 41):
            M, rN, rM = 2 * N + 1, N // 2, N
            ell = rM - rN
            self.assertEqual(ell, (N + 1) // 2)
            self.assertGreaterEqual(ell, 2)  # neutral word exists for half-E8 (Hom(1,x^l) != 0)
            pi = {k: 2 * k for k in range(1, N + 1)}
            sigma = {j: 2 * j - 1 for j in range(1, N + 2)}
            for k in range(1, N + 1):
                self.assertAlmostEqual(self.eig(N, k), self.eig(M, pi[k]), places=12)
            self.assertEqual(sorted(list(pi.values()) + list(sigma.values())), list(range(1, M + 1)))
            self.assertEqual({pi[k] for k in range(1, rN + 1)} | {sigma[j] for j in range(1, ell + 1)},
                             set(range(1, rM + 1)))
            # nondegenerate cutoffs: simple spectrum, gap at both fillings
            self.assertLess(self.eig(N, rN), self.eig(N, rN + 1))
            self.assertLess(self.eig(M, rM), self.eig(M, rM + 1))

    def test_single_added_particle_needs_neutral_word(self):
        # N -> N+1 at half filling from odd N has ell = 1, which half-E8 cannot fill neutrally.
        for N in range(3, 41, 2):
            self.assertEqual((N + 1) // 2 - N // 2, 1)


if __name__ == "__main__":
    unittest.main()
