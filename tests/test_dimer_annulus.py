"""Finite orbital diagnostics for W31, W32, W38 and W39.

Site-basis calculations use plane waves exp(2 pi i v y/n) and wedges ordered by
increasing v. They compare energies, rotations, sea transport and overlaps
against the formulas in research/dimer-{spectrum,tower,probe,annulus}.md.
Orbital comparisons use floating point at the stated sizes. The W39 partition
identities use exact rational arithmetic and run without NumPy.
"""
import cmath
import itertools
import math
import sys
import unittest
from fractions import Fraction
from math import pi
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fermi_bank as fb  # noqa: E402

try:
    import numpy as np
except ImportError:
    np = None

needs_np = unittest.skipIf(np is None, "NumPy not installed")

C0 = 0.7373907117661888  # W38 item 5, as quoted there


def levels(L, alpha=0):
    """S = {-L+1/2..L-1/2} shifted by alpha, as v with kappa = 2 pi v/n, n = 4L."""
    return [-L + 0.5 + k + alpha for k in range(2 * L)]


def d_cauchy(n, R, S):
    """|<R|S>| by the Cauchy formula (W38 item 3)."""
    s = lambda a, b: abs(math.sin(pi * (a - b) / n))
    lg = -len(R) * math.log(n)
    lg += sum(math.log(s(b, a)) for X in (R, S) for a, b in itertools.combinations(X, 2))
    return math.exp(lg - sum(math.log(s(r, t)) for r in R for t in S))


def c_insert(n, R, S, conj_rho=False):
    """C(R) = <R|n0 n1|S>/<R|S> = ((1-rho)^2 + rho |tau|^2)/4 (W38 item 3)."""
    z = lambda v: cmath.exp(2j * pi * v / n)
    rho = cmath.exp(2j * pi * (sum(S) - sum(R)) / n)
    rho = rho.conjugate() if conj_rho else rho
    return ((1 - rho) ** 2 + rho * abs(sum(map(z, S)) - sum(map(z, R))) ** 2) / 4


def phase4(L, alpha):
    """<R_alpha|S>/D(R_alpha) = (-1)^C(2L-m,2) e^{i pi alpha/2}, alpha = +-(m+1/2) (W38 item 4)."""
    return (-1) ** math.comb(2 * L - int(abs(alpha) - 0.5), 2) * cmath.exp(1j * pi * alpha / 2)


def d_lam(lam):
    """d_lambda = prod_{i<j}(h_i-h_j)/prod h_i!, h_i = lambda_i + r - i (W39), exact."""
    lam = [x for x in lam if x]
    r, h = len(lam), [x + len(lam) - 1 - i for i, x in enumerate(lam)]
    return Fraction(math.prod(h[i] - h[j] for i in range(r) for j in range(i + 1, r)), math.prod(map(math.factorial, h)))


def content(lam, alpha):
    return math.prod(alpha + a - i for i, row in enumerate(lam, 1) for a in range(1, row + 1))


def partition_overlap_ratio(n, alpha, lam, mu):
    """Finite determinant ratio from W39 Lemma 1."""
    delta = pi / n
    sn = lambda x: math.sin(delta * x)
    cs = lambda x: math.cos(delta * x)

    def edge(part, shift):
        length = len(part)
        vandermonde = math.prod(sn(part[i] - part[j] + j - i) / sn(j - i)
                                for i, j in itertools.combinations(range(length), 2))
        cells = math.prod(cs(a - i) / sn(length - i + a) * math.tan(delta * (shift + a - i))
                          for i, row in enumerate(part, 1) for a in range(1, row + 1))
        return vandermonde * cells

    cross = 1.0
    for i, row in enumerate(lam, 1):
        for j, col in enumerate(mu, 1):
            a = 1 - i - j
            cross *= cs(a + row + col) * cs(a) / (cs(a + row) * cs(a + col))
    phase = cmath.exp(1j * delta * (sum(lam) - sum(mu)))
    return phase * edge(lam, alpha) * edge(mu, -alpha) * cross


def partitions(m, top=None):
    top = m if top is None else top
    for first in range(min(m, top), 0, -1):
        for rest in partitions(m - first, first):
            yield (first,) + rest
    if m == 0:
        yield ()


class TestStdlib(unittest.TestCase):
    def test_partition_identities(self):
        self.assertEqual(d_lam((2, 1)), d_lam((2, 1, 0)))
        for m in range(1, 8):  # m d_lam = sum over removable boxes (W39 recursion)
            for lam in partitions(m):
                down = [lam[:i] + (lam[i] - 1,) + lam[i + 1:] for i in range(len(lam)) if lam[i] > (lam + (0,))[i + 1]]
                self.assertEqual(m * d_lam(lam), sum(d_lam(x) for x in down), lam)
        pochh = lambda x, m: math.prod(x + i for i in range(m))
        for alpha in (Fraction(1, 2), Fraction(3, 2), Fraction(-5, 2)):  # sum_{|lam|=m} (d_lam prod(alpha+c))^2
            for m in range(7):
                tot = sum((d_lam(lam) * content(lam, alpha)) ** 2 for lam in partitions(m))
                self.assertEqual(tot, pochh(alpha ** 2, m) / math.factorial(m), (alpha, m))
        self.assertNotEqual(sum((d_lam(l) * content(l, Fraction(1, 2))) ** 2 for l in partitions(3)), Fraction(1, 6))

    def test_c0_and_tan_ratio(self):
        # A finite truncation of the convergent series for C0.
        sigma = sum(-j * math.log1p(-1 / (4 * j * j)) - 1 / (4 * j) for j in range(1, 1001))
        self.assertAlmostEqual(math.sqrt(pi) * math.exp(-(1 + 0.5772156649015329) / 2 - 2 * sigma), C0, places=7)
        n = 4 * 64
        D2 = math.sqrt(n) * d_cauchy(n, levels(64, 0.5), levels(64)) ** 2
        self.assertLess(abs(D2 - C0), 1e-5)
        self.assertGreater(abs(D2 / 2 - C0), 0.1)  # wrong normalisation
        for a in (0.5, 1.5, 2.5):  # D(R_{alpha+1})/D(R_alpha) = prod_{v=-alpha}^{alpha} |tan(pi v/n)|
            r = d_cauchy(24, levels(6, a + 1), levels(6)) / d_cauchy(24, levels(6, a), levels(6))
            self.assertAlmostEqual(r, math.prod(abs(math.tan(pi * (-a + k) / 24)) for k in range(int(2 * a) + 1)), places=10)

    def test_delta_grid_sum(self):
        # W32 item 2, first form: Sigma = sum_m g(theta^-_m) - g(theta^+_m); delta_L = Sigma - 1/2 is small only asymptotically
        sig = lambda L: sum(fb.cutoff_w22(2 * pi * (m + 1) / L) - fb.cutoff_w22(2 * pi * (m + 0.5) / L) for m in range(L))
        self.assertTrue(all(abs(sig(L) - 0.5) < 1e-9 for L in (16, 24, 32)))
        self.assertGreater(abs(sig(12) - 0.5), 0.05)  # not small at L = 12, and not asserted to be


def orb(n, vs):
    y = np.arange(n)
    return np.array([np.exp(2j * pi * v * y / n) for v in vs]).T / math.sqrt(n)


def overlap(n, R, S):
    return np.linalg.det(orb(n, R).conj().T @ orb(n, S))


def sea(L, periodic, zero=1):
    """Reference levels at n = 4L: NS half-integers, R integers -L+1..L (zero=1, +pi/2 filled) or -L..L-1."""
    return (list(range(-L + 1, L + 1)) if zero > 0 else list(range(-L, L))) if periodic else levels(L)


def hop(n, periodic):
    h = np.diag(-np.ones(n - 1), 1) + np.diag(-np.ones(n - 1), -1)
    h[0, -1] = h[-1, 0] = -1.0 if periodic else 1.0
    return h


def shift(n, r, periodic):
    return np.roll(np.eye(n), r, axis=0) if periodic else fb.ring_shift(n, r)


def brute_n0n1(n, R, S):
    """sum over site sets J containing 0, 1 of conj(minor_R(J)) minor_S(J), that is <R|n0 n1|S>."""
    A, B = orb(n, R), orb(n, S)
    J = lambda rest: [0, 1, *rest]
    return sum(np.conj(np.linalg.det(A[J(c), :])) * np.linalg.det(B[J(c), :])
               for c in itertools.combinations(range(2, n), len(R) - 2))


def transport(L, periodic, vs):
    """Q C_det [P R | physical details] with the dense W22 ring operator (R from levels vs)."""
    det = np.zeros((8 * L, 2 * L))
    for X in range(L):
        det[8 * X + 4, 2 * X] = det[8 * X + 5, 2 * X + 1] = 1.0
    cols = np.hstack([fb.embedding(L) @ orb(4 * L, vs), det])
    return fb.ring_operator(fb.symbol_w22, L, antiperiodic=not periodic) @ fb.detail_change(L) @ cols


def fine_sea(L, periodic, zero=1):
    return orb(8 * L, sea(2 * L, periodic, zero))


def vac_c(L, periodic):
    return np.linalg.det(fine_sea(L, periodic).conj().T @ transport(L, periodic, sea(L, periodic)))


class TestW22BothTwists(unittest.TestCase):
    @needs_np
    def test_seas_map_onto_seas_with_fixed_zero_mode(self):
        for L in (2, 3, 4, 5, 6):
            for per in (False, True):
                Rt = transport(L, per, sea(L, per))
                self.assertLess(fb.projector_distance(Rt, fine_sea(L, per)), 1e-10, (L, per))
                self.assertAlmostEqual(abs(vac_c(L, per)), 1, places=10)
        for L in (2, 5):  # antiperiodic: independent of the fermi_bank sea and phase
            self.assertLess(fb.projector_distance(fb.fermi_sea(8 * L), transport(L, False, sea(L, False))), 1e-10)
            self.assertAlmostEqual(abs(vac_c(L, False) - fb.vacuum_phase(fb.symbol_w22, L)), 0, places=10)
        for z in (1, -1):  # periodic: +pi/2 filled goes to +pi/2 filled, and not crosswise
            Rt = transport(4, True, sea(4, True, z))
            self.assertLess(fb.projector_distance(Rt, fine_sea(4, True, z)), 1e-10)
            self.assertGreater(fb.projector_distance(Rt, fine_sea(4, True, -z)), 0.99)

    @needs_np
    def test_vacuum_phase_ratio(self):
        for L in (2, 3, 4, 5, 6, 17):  # first form of W32 item 2, exact for odd and even L
            sigma = sum(fb.cutoff_w22(2 * pi * (m + 1) / L) - fb.cutoff_w22(2 * pi * (m + 0.5) / L) for m in range(L))
            self.assertAlmostEqual(abs(vac_c(L, True) / vac_c(L, False) - (-1) ** (L - 1) * cmath.exp(-2j * pi * sigma)),
                                   0, places=9, msg=L)
        for L in (16, 24):  # second form (-1)^L where delta_L < 1e-9; the opposite sign must fail
            r = vac_c(L, True) / vac_c(L, False)
            self.assertAlmostEqual(abs(r - (-1) ** L), 0, places=7)
            self.assertGreater(abs(r + (-1) ** L), 1.9)

    @needs_np
    def test_coarse_shift_by_four_is_fine_shift_by_eight(self):
        for L in (3, 4):
            for per in (False, True):
                vs = sea(L, per)[:-1] + [sea(L, per)[-1] + 1]  # one particle-hole pair, phase exp(-2 pi i/L)
                Rc, Rf = orb(4 * L, vs), transport(L, per, vs)
                ec = np.linalg.det(Rc.conj().T @ shift(4 * L, 4, per) @ Rc)
                ef = np.linalg.det(Rf.conj().T @ shift(8 * L, 8, per) @ Rf)
                bad = np.linalg.det(Rf.conj().T @ shift(8 * L, 4, per) @ Rf)
                self.assertAlmostEqual(abs(ec - cmath.exp(-2j * pi / L)), 0, places=10)
                self.assertAlmostEqual(abs(ec - ef), 0, places=9)
                self.assertGreater(abs(ec - bad), 0.5)  # a shift by 4 on the fine ring is wrong


class TestW31Orbitals(unittest.TestCase):
    @needs_np
    def test_energies_and_shift_phases(self):
        for L in (4, 6):  # mode (eps, j) is v = eps L + j; K = delta + (n/2pi) sum |sin(2 pi j/n)|
            n = 4 * L
            jof = lambda v: v - (L if v > 0 else -L)
            for per, words in ((False, [([L - .5], [L + .5]), ([-L + .5], [-L - .5])]),
                               (True, [([L], [-L]), ([L - 1], [L + 1]), ([-L + 1], [-L - 1])])):
                delta = n / (2 * pi) * math.tan(pi / (2 * n)) if per else 0.0
                for rem, add in words:
                    R = orb(n, sorted(set(sea(L, per)) - set(rem) | set(add)))
                    K = n / (4 * pi) * (np.trace(R.conj().T @ hop(n, per) @ R).real + 2 / math.sin(pi / n))
                    self.assertAlmostEqual(K, delta + n / (2 * pi) * sum(abs(math.sin(2 * pi * jof(v) / n)) for v in rem + add), 9)
                    jsum = sum(map(jof, add)) - sum(map(jof, rem))
                    ph = np.linalg.det(R.conj().T @ shift(n, 4, per) @ R)
                    self.assertAlmostEqual(abs(ph - cmath.exp(-2j * pi * 4 * jsum / n)), 0, places=9)
                    if abs(ph.imag) > 0.1:
                        self.assertGreater(abs(ph - cmath.exp(2j * pi * 4 * jsum / n)), 0.1)  # reversed sign fails

    @needs_np
    def test_ramond_reference_offset(self):
        for L in (3, 8):
            n, delta = 4 * L, 4 * L / (2 * pi) * math.tan(pi / (8 * L))
            K = lambda vs: n / (4 * pi) * (np.trace(orb(n, vs).conj().T @ hop(n, True) @ orb(n, vs)).real + 2 / math.sin(pi / n))
            self.assertAlmostEqual(K(sea(L, True)), delta, places=10)
            self.assertAlmostEqual(K(sea(L, True, -1)), delta, places=10)  # twofold through the zero modes
            self.assertTrue(0.25 < delta <= 0.25 + 1 / (4 * n * n))


class TestW38Overlaps(unittest.TestCase):
    @needs_np
    def test_cauchy_and_insertion_by_brute_force(self):
        gen = [(3, [-4, -2, -1, 1, 3, 5], [-5.5, -3.5, -0.5, 0.5, 2.5, 4.5]), (3, [-5, -1, 0, 2, 3, 4], [-4.5, -2.5, .5, 1.5, 3.5, 5.5])]
        cases = [(L, levels(L, a), levels(L)) for L, a in ((2, .5), (2, -.5), (2, 1.5), (2, -1.5), (3, .5), (3, -.5), (3, 1.5))] + gen
        for L, R, S in cases:
            n, ov = 4 * L, overlap(4 * L, R, S)
            self.assertAlmostEqual(abs(ov), d_cauchy(n, R, S), places=12)
            self.assertAlmostEqual(abs(brute_n0n1(n, R, S) - ov * c_insert(n, R, S)), 0, places=12)
        tot, ov = brute_n0n1(12, gen[0][1], gen[0][2]), overlap(12, gen[0][1], gen[0][2])
        for wrong in (c_insert(12, gen[0][1], gen[0][2], conj_rho=True), c_insert(12, gen[0][1], gen[0][2]) / 4):
            self.assertGreater(abs(tot / ov - wrong), 1e-2)

    @needs_np
    def test_shifted_seas_phase_and_ratio_i(self):
        for L in (2, 3, 4, 5, 6):
            n, S = 4 * L, levels(L)
            for alpha in [s * (m + .5) for m in range(L) for s in (1, -1)]:
                R, rho = levels(L, alpha), cmath.exp(-1j * pi * alpha)
                self.assertAlmostEqual(abs(overlap(n, R, S) - phase4(L, alpha) * d_cauchy(n, R, S)), 0, places=11, msg=(L, alpha))
                closed = ((1 - rho) ** 2 + 4 * rho * (math.sin(pi * alpha / n) / math.sin(pi / n)) ** 2) / 4
                self.assertAlmostEqual(abs(c_insert(n, R, S) - closed), 0, places=11)
            a = [overlap(n, levels(L, s / 2), S) * c_insert(n, levels(L, s / 2), S) for s in (1, -1)]
            self.assertAlmostEqual(abs(a[1] - 1j * a[0]), 0, places=12)
            self.assertGreater(abs(a[1] + 1j * a[0]), 1e-3)
            half = 0.25j * (2 - 1 / math.cos(pi / (2 * n)) ** 2)
            self.assertAlmostEqual(abs(c_insert(n, levels(L, .5), S) - half), 0, places=12)

    @needs_np
    def test_amplitude_near_limit(self):
        L = 16
        n, S = 4 * L, levels(L)
        for s, ph in ((1, 3j * pi / 4), (-1, -3j * pi / 4)):
            val = n ** 0.25 * (-1) ** L * overlap(n, levels(L, s / 2), S) * c_insert(n, levels(L, s / 2), S)
            ref = math.sqrt(C0) / 4
            self.assertLess(abs(val - ref * cmath.exp(ph)), 2e-3)
            self.assertGreater(abs(val - ref * cmath.exp(-ph)), 0.1)  # conjugate phase
            self.assertGreater(abs(val - math.sqrt(2) * ref * cmath.exp(ph)), 0.05)  # wrong normalisation


class TestW39Partitions(unittest.TestCase):
    @needs_np
    def test_relative_product_with_partitions(self):
        n, L = 32, 8
        S = levels(L)
        for alpha, lam, mu in [(.5, (2, 1), (1,)), (1.5, (3, 1, 1), (2,)), (-.5, (1,), ()), (1.5, (), (2,))]:
            base = levels(L, alpha)
            R = base.copy()
            for i, a in enumerate(lam):  # top rows move right by lambda_i
                R[-1 - i] += a
            for i, a in enumerate(mu):  # bottom rows move left by mu_i
                R[i] -= a
            ratio = overlap(n, R, S) / overlap(n, base, S)
            predicted = partition_overlap_ratio(n, alpha, lam, mu)
            self.assertAlmostEqual(abs(ratio / predicted - 1), 0, places=11, msg=(alpha, lam, mu))
            self.assertGreater(abs(ratio / partition_overlap_ratio(n, alpha, mu, lam) - 1), 5e-2)
            if sum(lam) != sum(mu):
                self.assertGreater(abs(ratio / predicted.conjugate() - 1), 4e-2)


if __name__ == "__main__":
    unittest.main()
