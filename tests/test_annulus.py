"""Exact toy checks behind the annulus test, independent of any research note.

(i)  Twisted shift on a Vec_Z3 regular site, charge z=(a,chi), chi(g)=w^g.
(ii) Positive diagonal spectra at one step q: three-width residual, spectral
     windows, and fixed-radius descendants that survive spin projection.
(iii) Temperley-Lieb vacancy and occupied-fraction bounds, loop weight d>1.
All arithmetic is exact (phases as exponents mod 3, Fractions). No lattice
model is simulated and nothing here is a continuum claim.
"""
import unittest
from fractions import Fraction as F
from itertools import product


# (i) twisted shift -----------------------------------------------------------
def shift(word, k=1, twist=True):
    """Move the final letter to the front with phase chi(g)=w^(k g); return (word, exponent)."""
    g = word[-1]
    return (g,) + word[:-1], (k * g) % 3 if twist else 0


def run(word, steps, **kw):
    e = 0
    for _ in range(steps):
        word, d = shift(word, **kw)
        e = (e + d) % 3
    return word, e


def split(word, l, off=0):
    return tuple(x for g in word for x in (l(g), (g - l(g) + off) % 3))


def coarse_vs_fine(word, l, k=1, off=0):
    """Return (coarse shift then split, split then two fine shifts) as (word, exponent)."""
    w1, e1 = shift(word, k)
    fine, e2 = run(split(word, l, off), 2, k=k)
    return (split(w1, l, off), e1), (fine, e2)


class TwistedShift(unittest.TestCase):
    def test_full_turn_is_chi_of_total_charge(self):
        for L, k in product((1, 2, 3, 4, 5), (1, 2)):
            for w in product(range(3), repeat=L):
                back, e = run(w, L, k=k)
                self.assertEqual(back, w)
                self.assertEqual(e, (k * sum(w)) % 3)

    def test_seam_sign_controls(self):
        for L in (3, 4):
            seen = set()
            for w in product(range(3), repeat=L):
                a = sum(w) % 3
                _, e_wrong = run(w, L, k=2)       # conjugate character
                _, e_flat = run(w, L, twist=False)  # untwisted seam
                self.assertEqual(e_flat, 0)
                self.assertEqual(e_wrong, (2 * a) % 3)
                if a:
                    self.assertNotEqual(e_wrong, a % 3)
                    self.assertNotEqual(e_flat, a % 3)
                seen.add(a)
            self.assertEqual(seen, {0, 1, 2})

    def test_equal_charge_split_commutes_with_shift(self):
        half = lambda g: (2 * g) % 3          # g/2 in Z3, so both parts equal g/2 and sum to g
        for L, k in product((1, 2, 3, 4), (1, 2)):
            for w in product(range(3), repeat=L):
                self.assertEqual(sum(split(w, half)) % 3, sum(w) % 3)
                for l in (half, lambda g: g, lambda g: (g * g + 1) % 3):
                    c, f = coarse_vs_fine(w, l, k)
                    self.assertEqual(c, f)

    def test_charge_violation_control(self):
        l = lambda g: g                      # fine pair (g, 1): total charge g+1, not g
        for L in (2, 3):
            for w in product(range(3), repeat=L):
                self.assertEqual(sum(split(w, l, 1)) % 3, (sum(w) + L) % 3)
                c, f = coarse_vs_fine(w, l, off=1)
                self.assertEqual(c[0], f[0])                  # words agree
                self.assertEqual((f[1] - c[1]) % 3, 1)         # phases do not


# (ii) positive diagonal spectra ---------------------------------------------
def mom(spec, j):
    return sum(w * x ** j for x, w in spec)


def resid(spec, q):
    return mom(spec, 2) - 2 * q * mom(spec, 1) + q * q * mom(spec, 0)


def grid_spectra():
    s = 7
    for _ in range(40):
        pts = {}
        for _ in range(4):
            s = (s * 1103 + 12345) % 9973
            pts[F(1 + s % 12, 12)] = F(1 + s % 7, 3)
        yield sorted(pts.items())


class DiagonalSpectra(unittest.TestCase):
    def test_residual_identities(self):
        q = F(1, 2)
        for spec in grid_spectra():
            m0, m1, m2 = (mom(spec, j) for j in range(3))
            r = resid(spec, q)
            self.assertEqual(r, sum(w * (x - q) ** 2 for x, w in spec))
            sew = m2 - m1 * m1 / m0                       # sewing defect, = M0 * variance
            self.assertGreaterEqual(sew, 0)
            self.assertEqual(r, sew + (m1 - q * m0) ** 2 / m0)  # so S <= ||R||^2
            self.assertEqual(r == 0, all(x == q for x, _ in spec))

    def test_eigenstate_and_negative_control(self):
        q, u, w = F(1, 2), F(1, 3), F(5, 2)
        eig = [(q, w)]
        self.assertEqual([mom(eig, j) for j in range(3)], [w, w * q, w * q * q])
        self.assertEqual(resid(eig, q), 0)
        two = [(q * (1 + u), w), (q * (1 - u), w)]      # not an eigenstate
        m0, m1, m2 = (mom(two, j) for j in range(3))
        self.assertEqual(m1, q * m0)                    # first ratio matches
        self.assertEqual(m2, q * q * m0 * (1 + u * u))  # second ratio does not
        self.assertEqual(resid(two, q), q * q * u * u * m0)

    def test_window_bounds_on_grids(self):
        q, n = F(1, 2), 0
        for spec in grid_spectra():
            r, m0 = resid(spec, q), mom(spec, 0)
            for a, b in product([F(k, 12) for k in range(0, 6)], [F(k, 12) for k in range(7, 13)]):
                above = sum(w for x, w in spec if x <= a)   # energy above the window
                below = sum(w for x, w in spec if x >= b)   # energy below the window
                inside = sum(w for x, w in spec if a < x < b)
                self.assertLessEqual(above, r / (q - a) ** 2)
                self.assertLessEqual(below, r / (b - q) ** 2)
                self.assertGreaterEqual(inside, m0 - r / min(q - a, b - q) ** 2)
                n += 1
        self.assertGreater(n, 1000)
        a, w0, w1 = F(1, 4), F(3), F(2)                     # equality case
        self.assertEqual(w1, resid([(q, w0), (a, w1)], q) / (q - a) ** 2)

    def test_point_insertion_descendants_survive_spin_projection(self):
        # sl2 norms: L1 L_{-1}^m|h> = m(2h+m-1) L_{-1}^{m-1}|h>  =>  N_m = m!(2h)_m
        h, nrm, fact, poch = F(1, 2), F(1), F(1), F(1)
        for m in range(1, 8):
            nrm *= m * (2 * h + m - 1)
            fact *= m
            poch *= 2 * h + m - 1
            self.assertEqual(nrm, fact * poch)
        # phi(z)|0> = sum z^m zb^n/(m!n!) L_{-1}^m Lb_{-1}^n |h,h>; spin 0 keeps m=n:
        # weight r^{4m} ((2h)_m/m!)^2 = r^{4m} at Delta = 1+2m. Take x = e^{-t Delta}.
        rho, lam, mu = F(1, 4), F(1, 2), F(1, 4)            # rho=r^4, lam=e^{-t}, mu=e^{-2t}
        spec = [(lam * mu ** m, rho ** m) for m in range(60)]
        closed = [1 / (1 - rho * mu ** j) * lam ** j for j in range(3)]
        for j in range(3):
            self.assertLess(abs(mom(spec, j) - closed[j]), F(1, 10 ** 30))
        res = closed[2] - 2 * lam * closed[1] + lam * lam * closed[0]
        self.assertEqual(res, lam ** 2 * F(68, 315))
        self.assertGreater(res, 0)   # every m>=1 carries weight rho^m>0: A3 correctly fails
        self.assertGreater(sum(w for x, w in spec if x < lam), 0)


# (iii) Temperley-Lieb --------------------------------------------------------
def matchings(pts):
    if not pts:
        yield ()
        return
    for k in range(1, len(pts), 2):
        for ins in matchings(pts[1:k]):
            for out in matchings(pts[k + 1:]):
                yield ((pts[0], pts[k]),) + ins + out


def loops(a, b):
    nb = {}
    for p, q in a + b:
        nb.setdefault(p, []).append(q)
        nb.setdefault(q, []).append(p)
    seen, c = set(), 0
    for s in nb:
        if s not in seen:
            c += 1
            st = [s]
            while st:
                x = st.pop()
                if x not in seen:
                    seen.add(x)
                    st += nb[x]
    return c


def tl_module(n, d):
    basis = [tuple(sorted(m)) for m in matchings(tuple(range(n)))]
    idx = {b: i for i, b in enumerate(basis)}
    G = [[d ** loops(a, b) for b in basis] for a in basis]
    Es = []
    for i in range(n - 1):
        E = [[F(0)] * len(basis) for _ in basis]
        for s, b in enumerate(basis):
            pr = {}
            for p, q in b:
                pr[p], pr[q] = q, p
            if pr[i] == i + 1:
                E[s][s] += d
            else:
                a_, b_ = pr[i], pr[i + 1]
                new = tuple(sorted([x for x in b if i not in x and i + 1 not in x] + [(i, i + 1), tuple(sorted((a_, b_)))]))
                E[idx[new]][s] += 1
        Es.append(E)
    return basis, G, Es


def mm(A, B):
    return [[sum(x * y for x, y in zip(r, c)) for c in zip(*B)] for r in A]


def psd(M, strict=False):
    M = [r[:] for r in M]
    for k in range(len(M)):
        p = M[k][k]
        if p < 0 or (strict and p == 0):
            return False
        if p == 0:
            if any(M[k][j] for j in range(k + 1, len(M))):
                return False
            continue
        for i in range(k + 1, len(M)):
            f = M[i][k] / p
            for j in range(k + 1, len(M)):
                M[i][j] -= f * M[k][j]
    return True


class TemperleyLieb(unittest.TestCase):
    cases = [(F(2), 6), (F(5, 2), 6), (F(3, 2), 4), (F(2), 8)]  # d<2 only where the Gram form is positive

    def occ(self, G, P, v):
        n = sum(x * sum(g * y for g, y in zip(r, v)) for x, r in zip(v, G))
        Pv = [sum(p * y for p, y in zip(r, v)) for r in P]
        return sum(x * sum(g * y for g, y in zip(r, Pv)) for x, r in zip(v, G)) / n

    def test_vacuum_occupancy(self):
        for d, n in self.cases:
            basis, G, E = tl_module(n, d)
            self.assertTrue(psd(G, strict=True))
            I = [[F(int(i == j)) for j in range(len(basis))] for i in range(len(basis))]
            P = [[[x / d for x in r] for r in e] for e in E]
            for i, e in enumerate(E):
                gE = mm(G, e)
                self.assertEqual(gE, [list(r) for r in zip(*gE)])           # self-adjoint
                self.assertEqual(mm(e, e), [[d * x for x in r] for r in e])  # e^2 = d e
                if i:
                    self.assertEqual(mm(mm(E[i - 1], e), E[i - 1]), E[i - 1])  # e e' e = e
                    pp = mm(mm(P[i - 1], P[i]), P[i - 1])
                    self.assertEqual(pp, [[x / d ** 2 for x in r] for r in P[i - 1]])
                    c = 1 + 1 / d                                          # a_i + a_{i+1} <= 1 + 1/d
                    T = [[c * I[r][s] - P[i - 1][r][s] - P[i][r][s] for s in range(len(I))] for r in range(len(I))]
                    self.assertTrue(psd(mm(G, T)))
                    self.assertFalse(psd(mm(G, [[(c - F(1, 100)) * I[r][s] - P[i - 1][r][s] - P[i][r][s] for s in range(len(I))] for r in range(len(I))])))
            u = [F(int(b == tuple((2 * j, 2 * j + 1) for j in range(n // 2)))) for b in basis]
            self.assertEqual([self.occ(G, P[i], u) for i in range(n - 1)], [1 if i % 2 == 0 else 1 / d ** 2 for i in range(n - 1)])
            v = [x + sum(p * y for p, y in zip(r, u)) * d for x, r in zip(u, P[1])]   # u + Q u / c
            self.assertEqual(self.occ(G, P[0], v) + self.occ(G, P[1], v), 1 + 1 / d)  # bound is attained

    def test_occupation_separation(self):
        for d, _ in self.cases:
            lower, upper = (1 - 1/d)/2, (1 - 1/d**2)/2
            # A7: conserving the occupied count halves the occupied fraction.
            self.assertEqual(lower - upper/2, (1 - 1/d)**2 / 4)
            self.assertGreater(lower, upper/2)


if __name__ == "__main__":
    unittest.main()
