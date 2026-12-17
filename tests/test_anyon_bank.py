"""Regression for scripts/anyon_bank.py: the model-independent N -> M wavelet routines.

Checks, not proofs.  Every identity is tested at fixed seeds, at finite sizes (coprime N, M)
and to stated floating-point tolerances; exact floating-point sparsity is never asserted, only
a measured leakage.  A passing float check bounds a defect by its tolerance and nothing
more.  The pair-bank count law (W16) is checked in exact Fraction arithmetic.  The matrix
tests skip cleanly when NumPy is absent; the pair-gate tests need only the standard
library, and one of them imports the module with NumPy blocked.  The analytic statements (W9-W12, W16) live in
research/ and are not discharged here, and no categorical data (spectator labels,
half-braiding, F-symbols) is exercised, because the module does not model it.
"""
import cmath
import doctest
import importlib.util
import math
import subprocess
import sys
import unittest
from dataclasses import replace
from fractions import Fraction as Fr
from itertools import combinations, permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import anyon_bank as ab  # noqa: E402

HAVE_NP = importlib.util.find_spec("numpy") is not None
needs_np = unittest.skipUnless(HAVE_NP, "NumPy not installed")
if HAVE_NP:
    import numpy as np

TOL = 1e-10


def haar(w, rng):
    z = rng.normal(size=(w, w)) + 1j * rng.normal(size=(w, w))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def brick(M, w, rng):
    """Two layers of dense random complex w x w blocks (offsets 0 and w//2): a banded unitary."""
    U = np.eye(M, dtype=complex)
    for off in (0, w // 2):
        L = np.eye(M, dtype=complex)
        for s in range(off, M - w + 1, w):
            L[s:s + w, s:s + w] = haar(w, rng)
        U = L @ U
    return U


def random_isometry(N, M, w, seed, anchors=None):
    """Dense complex banded isometry: N columns of a brick circuit, at the given anchors."""
    rng = np.random.default_rng(seed)
    a = ab.balanced_anchors(N, M) if anchors is None else anchors
    return brick(M, w, rng)[:, a], a


def leibniz(m):
    n = len(m)
    out = 0
    for perm in permutations(range(n)):
        sign = (-1) ** sum(perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
        out += sign * math.prod(m[i][perm[i]] for i in range(n))
    return out


def permanent(m):
    n = len(m)
    return sum(math.prod(m[i][p[i]] for i in range(n)) for p in permutations(range(n)))


@needs_np
class Completion(unittest.TestCase):
    CASES = [(5, 8, 4, 1), (7, 11, 4, 2), (4, 9, 4, 3), (8, 13, 6, 4), (6, 17, 5, 5), (9, 10, 4, 6)]

    def test_coprime_dense_complex(self):
        for N, M, w, seed in self.CASES:
            with self.subTest(N=N, M=M):
                S, a = random_isometry(N, M, w, seed)
                self.assertGreater(np.abs(S.imag).max(), 0.1)           # genuinely complex
                c = ab.complete_isometry(S, anchors=a)
                r, U = c.radius, c.U
                self.assertEqual(len(c.slots), N)
                self.assertEqual(len(c.details), M - N)
                self.assertLess(np.linalg.norm(U.conj().T @ U - np.eye(M), 2), TOL)
                self.assertLess(np.abs(U[:, c.slots] - S).max(), TOL)
                self.assertLessEqual(c.bound, 2 * r)
                # band and detail supports, measured above a tolerance
                self.assertLessEqual(ab.bandwidth(U, 1e-9), c.bound)
                self.assertLessEqual(c.report["anchor_shift"], r)
                self.assertEqual(c.report["slot_violation"], 0)
                self.assertLess(c.report["min_pivot"] and 1.0 / c.report["min_pivot"], 1e6)
                for p, col in zip(c.details, c.W.T):               # w_p vanishes below p
                    self.assertLess(np.abs(col[:p]).max(initial=0), 1e-9)

    def test_independent_rank_count(self):
        """Non-pivots up to i number dim(P_i cap ran S) = (i+1) - rank Q[:, :i+1], by SVD (W9 item 2)."""
        for N, M, w, seed in self.CASES[:4]:
            S, a = random_isometry(N, M, w, seed)
            c = ab.complete_isometry(S, anchors=a)
            Q = np.eye(M) - S @ S.conj().T
            for i in range(M):
                rank = np.linalg.matrix_rank(Q[:, :i + 1], tol=1e-9)
                self.assertEqual(sum(b <= i for b in c.slots), i + 1 - rank)

    def test_explicit_radius_and_irregular_anchors(self):
        a = [1, 2, 5, 6, 9]                               # uneven, tied-neighbour spacing
        S, _ = random_isometry(5, 12, 4, 7, anchors=a)
        base = ab.complete_isometry(S, anchors=a)
        wide = ab.complete_isometry(S, anchors=a, radius=base.radius + 2)
        self.assertGreater(wide.bound, base.bound)
        self.assertLessEqual(wide.bound, 2 * (base.radius + 2))
        self.assertLessEqual(wide.report["anchor_shift"], base.radius + 2)
        self.assertLess(wide.report["unitarity"], TOL)

    def test_windows_interface_matches_radius(self):
        S, a = random_isometry(5, 11, 4, 9)
        c = ab.complete_isometry(S, anchors=a)
        d = ab.complete_isometry(S, windows=(c.lo, c.hi))
        self.assertEqual((c.slots, c.details), (d.slots, d.details))

    def test_fully_dense_input_gives_trivial_bound(self):
        rng = np.random.default_rng(11)
        S = haar(9, rng)[:, [0, 2, 3, 7]]                 # no locality: r = M-1
        c = ab.complete_isometry(S)
        self.assertEqual(c.radius, 8)
        self.assertLess(c.report["unitarity"], TOL)

    def test_degenerate_cases(self):
        rng = np.random.default_rng(12)
        ph = np.exp(2j * np.pi * rng.random(3))
        S = np.zeros((6, 3), complex)
        for j, (x, p) in enumerate(zip([0, 3, 5], ph)):
            S[x, j] = p
        c = ab.complete_isometry(S, anchors=[0, 3, 5])      # r = 0: diagonal, slots = anchors
        self.assertEqual((c.radius, c.slots, ab.bandwidth(c.U)), (0, [0, 3, 5], 0))
        S2, _ = random_isometry(6, 6, 4, 13)                  # M = N: U = S
        c2 = ab.complete_isometry(S2)
        self.assertEqual((c2.details, c2.slots), ([], list(range(6))))
        self.assertLess(np.abs(c2.U - S2).max(), TOL)

    def test_pinning_can_fail_but_gram_schmidt_does_not(self):
        """rectangular.md: M = N+1, s_j = e_{j+1}.  Pinning slots to anchors forces bandwidth M-1."""
        N, M = 6, 7
        S = np.eye(M)[:, 1:]
        c = ab.complete_isometry(S, anchors=list(range(N)), radius=1)
        self.assertEqual((c.slots, c.details), (list(range(1, M)), [0]))
        self.assertEqual(ab.bandwidth(c.U), 0)                # U = 1
        pinned = np.zeros((M, M))
        pinned[1:, :N] = np.eye(N)                            # U e_j = s_j for j < N ...
        pinned[0, N] = 1                                      # ... forces e_{M-1} -> e_0
        self.assertEqual(ab.bandwidth(pinned), M - 1)

    def test_negative_inputs(self):
        S, a = random_isometry(4, 9, 4, 3)
        with self.assertRaises(ab.BankError):
            ab.complete_isometry(1.1 * S, anchors=a)                          # not an isometry
        with self.assertRaises(ab.BankError):
            ab.complete_isometry(S.T)                                         # N > M
        with self.assertRaises(ab.BankError):
            ab.complete_isometry(S[:, :0])                                    # empty
        with self.assertRaises(ab.BankError):
            ab.complete_isometry(S, anchors=a[::-1])                          # decreasing anchors
        with self.assertRaises(ab.BankError):
            ab.complete_isometry(S, anchors=[0, 1, 2, 9])                     # out of range
        with self.assertRaises(ab.BankError):
            ab.complete_isometry(S, anchors=a, radius=0)                      # radius misses entries
        bad = S.copy()
        bad[0, 0] = np.nan
        with self.assertRaises(ab.BankError):
            ab.complete_isometry(bad)
        e = np.eye(3)
        with self.assertRaises(ab.BankError):                                 # unordered windows
            ab.complete_isometry(e[:, [2, 1]], windows=([0, 1], [2, 1]))

    def test_ill_conditioned_pivot_is_flagged(self):
        def tilted(delta):
            return np.array([[math.sqrt(1 - delta ** 2)], [delta]])
        ab.complete_isometry(tilted(1e-3))                  # well separated: accepted
        with self.assertRaises(ab.IllConditioned):
            ab.complete_isometry(tilted(1e-7))              # pivot residual ~ 1e-7, tol = 1e-8
        with self.assertRaises(ab.IllConditioned):
            ab.complete_isometry(tilted(0.3), tol=0.5)      # too-large tol: wrong pivot count

    def test_verify_detects_tampering(self):
        S, a = random_isometry(5, 11, 4, 21)
        c = ab.complete_isometry(S, anchors=a)
        U = c.U.copy()
        bad = lambda **kw: replace(c, **kw)
        U1 = U.copy(); U1[:, c.details[0]] *= 1.01
        with self.assertRaises(ab.IllConditioned):
            ab.verify_completion(bad(U=U1))                  # unitarity
        with self.assertRaises(ab.IllConditioned):
            ab.verify_completion(bad(slots=c.slots[::-1]))   # slot order: reconstruction
        U2 = U.copy(); U2[0, -1] += 1e-3
        with self.assertRaises(ab.BankError):
            ab.verify_completion(bad(U=U2))                  # leakage outside the band
        U3 = U.copy(); U3[-1, c.details[0]] += 1e-3
        with self.assertRaises(ab.BankError):
            ab.verify_completion(bad(U=U3))                  # detail leaks above its window
        rep = ab.verify_completion(bad(U=U2), raise_on_failure=False)
        self.assertGreater(rep["band_leak"], 5e-4)
        far = bad(lo=c.lo + 20, hi=c.hi + 20)
        self.assertGreater(ab.verify_completion(far, raise_on_failure=False)["slot_violation"], 0)


@needs_np
class Exterior(unittest.TestCase):
    def test_analysis_injectivity_exceptions(self):
        # W10(2) in finite Hilbert spaces, for B of dimension 0, 1 or 2.
        for m, n in ((1, 2), (2, 2), (2, 3)):
            s = np.eye(m, n)
            for dim in (0, 1, 2):
                ranks = []
                for p in range(n + 1):
                    block = ab.exterior_power(s, p)
                    np.testing.assert_array_equal(block @ block.conj().T,
                                                  np.eye(math.comb(m, p)))
                    rank = np.linalg.matrix_rank(block) if block.size else 0
                    ranks.append(rank * dim**p)
                self.assertEqual(sum(ranks), (1 + dim)**m)
                self.assertEqual(sum(ranks) < (1 + dim)**n, m < n and dim != 0)

    def setUp(self):
        self.rng = np.random.default_rng(31)

    def cplx(self, m, n):
        return self.rng.normal(size=(m, n)) + 1j * self.rng.normal(size=(m, n))

    def test_minors_match_leibniz(self):
        A = self.cplx(5, 4)
        E = ab.exterior_power(A, 3)
        for r, I in enumerate(ab.subsets(5, 3)):
            for c, J in enumerate(ab.subsets(4, 3)):
                self.assertAlmostEqual(abs(E[r, c] - leibniz([[A[i, j] for j in J] for i in I])), 0, delta=1e-12)

    def test_cauchy_binet_unitarity_adjoint(self):
        A, B = self.cplx(7, 5), self.cplx(5, 3)
        for p in range(4):
            lhs = ab.exterior_power(A @ B, p)
            self.assertLess(np.abs(lhs - ab.exterior_power(A, p) @ ab.exterior_power(B, p)).max(), 1e-10)
        S, _ = random_isometry(5, 11, 4, 5)
        for p in range(6):
            E = ab.exterior_power(S, p)
            self.assertLess(np.abs(E.conj().T @ E - np.eye(E.shape[1])).max(), TOL)
            self.assertLess(np.abs(ab.exterior_power(S.conj().T, p) - E.conj().T).max(), TOL)
        self.assertEqual(ab.exterior_power(S, 6).shape, (462, 0))      # p > N: no columns
        self.assertEqual(ab.exterior_power(S, 0).tolist(), [[1]])
        self.assertLess(np.abs(ab.exterior_power(S, 1) - S).max(), TOL)

    def test_permanent_is_not_the_functor(self):
        """Negative control: sign-free 'minors' break isometry and composition (hard-core order needs det)."""
        S, _ = random_isometry(4, 7, 4, 41)
        idx = ab.subsets(7, 2), ab.subsets(4, 2)
        P = np.array([[permanent([[S[i, j] for j in J] for i in I]) for J in idx[1]] for I in idx[0]])
        self.assertGreater(np.abs(P.conj().T @ P - np.eye(P.shape[1])).max(), 1e-2)

    def test_amplitudes_and_vacuum_slice(self):
        S, _ = random_isometry(5, 9, 4, 42)
        J = (0, 2, 3)
        img = ab.image_state(S, J)
        self.assertAlmostEqual(sum(abs(v) ** 2 for v in img.values()), 1.0, delta=1e-10)
        E = ab.exterior_power(S, 3)
        col = ab.subsets(5, 3).index(J)
        for Jp, v in img.items():
            self.assertAlmostEqual(abs(v - E[ab.subsets(9, 3).index(Jp), col]), 0, delta=1e-12)
        self.assertEqual(ab.amplitude(S, (), ()), 1)
        self.assertEqual(len(ab.image_state(S, J, cutoff=0.1)) < len(img), True)
        with self.assertRaises(ab.BankError):
            ab.amplitude(S, (2, 0), (0, 1))                          # unordered: sign would flip
        with self.assertRaises(ab.BankError):
            ab.amplitude(S, (0, 1), (0, 1, 2))                       # number not preserved
        with self.assertRaises(ab.BankError):
            ab.amplitude(S, (0, 5), (0, 1))                          # out of range

    def test_second_quantisation(self):
        n, p = 6, 3
        h = self.cplx(n, n)
        h = h + h.conj().T
        self.assertLess(np.abs(ab.second_quantise(h, 1) - h).max(), TOL)
        G = ab.second_quantise(h, p)
        self.assertLess(np.abs(G - G.conj().T).max(), TOL)
        U = np.linalg.qr(self.cplx(n, n))[0]
        L = ab.exterior_power(U, p)
        self.assertLess(np.abs(L @ G @ L.conj().T - ab.second_quantise(U @ h @ U.conj().T, p)).max(), 1e-9)
        eps = 1e-6
        fd = (ab.exterior_power(np.eye(n) + eps * h, p) - np.eye(len(G))) / eps
        self.assertLess(np.abs(fd - G).max(), 1e-4 * np.abs(G).max())   # O(eps) finite difference


@needs_np
class Filled(unittest.TestCase):
    def test_filled_detail_isometry_and_density(self):
        S, a = random_isometry(4, 9, 4, 51)
        c = ab.complete_isometry(S, anchors=a)
        K = 9 - 4
        for p in range(5):
            F = ab.filled_detail_matrix(S, c.W, p)
            self.assertEqual(F.shape, (len(ab.subsets(9, p + K)), len(ab.subsets(4, p))))
            self.assertLess(np.abs(F.conj().T @ F - np.eye(F.shape[1])).max(), 1e-9)
        # coarse vacuum: density = weight on details = Q_ii = sum_k |W_ik|^2
        dens0 = ab.filled_detail_density(S)
        self.assertLess(np.abs(dens0 - (np.abs(c.W) ** 2).sum(axis=1)).max(), TOL)
        self.assertAlmostEqual(dens0.sum(), K, delta=1e-9)
        # one coarse particle in orbital psi: density from the many-body vector agrees
        psi = np.random.default_rng(52).normal(size=4) + 1j * np.random.default_rng(53).normal(size=4)
        psi /= np.linalg.norm(psi)
        vec = ab.filled_detail_matrix(S, c.W, 1) @ psi
        occ = ab.subsets(9, 1 + K)
        fine = np.array([sum(abs(vec[r]) ** 2 for r, I in enumerate(occ) if i in I) for i in range(9)])
        pred = ab.filled_detail_density(S, np.outer(psi, psi.conj()))
        self.assertLess(np.abs(fine - pred).max(), 1e-9)

    def test_negative(self):
        S, a = random_isometry(3, 7, 4, 54)
        c = ab.complete_isometry(S, anchors=a)
        with self.assertRaises(ab.BankError):
            ab.filled_detail_matrix(S, c.W * 1.1, 1)        # [S|W] not unitary
        with self.assertRaises(ab.BankError):
            ab.filled_detail_matrix(S, c.W[:, :-1], 1)      # wrong number of details
        with self.assertRaises(ab.BankError):
            ab.filled_detail_matrix(S, c.W, 4)              # p > N
        for kw in ({"ell": 5}, {"ell": -1}, {"cols": (2, 1)}, {"cols": (0, 4)}, {"ell": 1, "cols": (0, 1)}):
            with self.assertRaises(ab.BankError):
                ab.filled_detail_matrix(S, c.W, 1, **kw)
        with self.assertRaises(ab.BankError):
            ab.filled_detail_density(S, ell=1)              # selecting a filling needs W
        with self.assertRaises(ab.BankError):
            ab.filled_detail_density(S, np.eye(2))          # wrong shape
        with self.assertRaises(ab.BankError):
            ab.filled_detail_density(S, 2 * np.eye(3))      # violates Pauli

    def test_partial_filling(self):
        """W12 with dim D = ell < K: shapes, isometry, ell = 0 is Lambda^p S, cols selects D."""
        N, M = 4, 9
        S, a = random_isometry(N, M, 4, 55)
        W = ab.complete_isometry(S, anchors=a).W
        K = M - N
        self.assertLess(np.abs(ab.filled_detail_matrix(S, W, 2) - ab.filled_detail_matrix(S, W, 2, K)).max(), 1e-12)
        for ell in range(K + 1):
            for p in range(N + 1):
                F = ab.filled_detail_matrix(S, W, p, ell)
                self.assertEqual(F.shape, (math.comb(M, p + ell), math.comb(N, p)))
                self.assertLess(np.abs(F.conj().T @ F - np.eye(F.shape[1])).max(), 1e-9)
        for p in range(N + 1):
            self.assertLess(np.abs(ab.filled_detail_matrix(S, W, p, 0) - ab.exterior_power(S, p)).max(), 1e-12)
        self.assertEqual(ab.filled_detail_matrix(S, W, 0, 0).tolist(), [[1]])
        # cols = (1, 3): same as filling a reordered W's first two columns
        Wr = W[:, [1, 3, 0, 2, 4]]
        F1 = ab.filled_detail_matrix(S, W, 2, cols=(1, 3))
        self.assertLess(np.abs(F1 - ab.filled_detail_matrix(S, Wr, 2, 2)).max(), 1e-12)
        # different D give orthogonal images (W12 item 3 uses this)
        F2 = ab.filled_detail_matrix(S, W, 2, cols=(1, 4))
        self.assertLess(np.abs(F1.conj().T @ F2).max(), 1e-9)

    def test_zero_details_and_zero_particles(self):
        S, _ = random_isometry(5, 5, 4, 56)                  # M = N: no detail columns at all
        W = np.zeros((5, 0))
        self.assertEqual(ab.filled_detail_matrix(S, W, 0).tolist(), [[1]])
        self.assertLess(np.abs(ab.filled_detail_matrix(S, W, 2) - ab.exterior_power(S, 2)).max(), 1e-12)
        self.assertLess(np.abs(ab.filled_detail_density(S, W=W)).max(), 1e-12)
        self.assertEqual(ab.exterior_power(np.zeros((3, 0)), 0).tolist(), [[1]])
        self.assertEqual(ab.exterior_power(np.zeros((3, 0)), 2).shape, (3, 0))
        self.assertEqual(ab.exterior_power(np.ones((2, 3)), 3).shape, (0, 1))

    def test_partial_density_any_coarse_state(self):
        """diag(S rho S* + W_D W_D*) from the many-body vector, for a non-Slater two-particle state."""
        N, M = 4, 8
        S, a = random_isometry(N, M, 4, 57)
        W = ab.complete_isometry(S, anchors=a).W
        rng = np.random.default_rng(58)
        f = rng.normal(size=6) + 1j * rng.normal(size=6)          # generic in Lambda^2 C^4: not a wedge
        f /= np.linalg.norm(f)
        pairs = ab.subsets(N, 2)
        rho = np.zeros((N, N), complex)                          # rho_{lj} = <a_j^* a_l>
        G = ab.second_quantise
        for l in range(N):
            for j in range(N):
                E = np.zeros((N, N)); E[j, l] = 1               # dGamma(|j><l|) = a_j^* a_l
                rho[l, j] = f.conj() @ G(E, 2) @ f
        for ell, cols in ((0, None), (2, None), (None, (0, 3)), (4, None)):
            D = list(range(ell)) if cols is None else list(cols)
            vec = ab.filled_detail_matrix(S, W, 2, ell, cols=cols) @ f
            occ = ab.subsets(M, 2 + len(D))
            fine = np.array([sum(abs(vec[r]) ** 2 for r, I in enumerate(occ) if i in I) for i in range(M)])
            pred = ab.filled_detail_density(S, rho, W=W, ell=ell, cols=cols)
            self.assertLess(np.abs(fine - pred).max(), 1e-9)
            self.assertAlmostEqual(pred.sum(), 2 + len(D), delta=1e-9)
        self.assertAlmostEqual(ab.filled_detail_density(S, W=W, ell=3).sum(), 3, delta=1e-9)   # coarse vacuum


@needs_np
class Hopping(unittest.TestCase):
    GAMMAS = [1, -1, cmath.exp(0.7j), cmath.exp(-2.1j), 1j]

    def test_modes_diagonalise_laplacian(self):
        for n in (1, 2, 5, 8):
            for g in self.GAMMAS:
                m, q, Phi = ab.twist_modes(n, g)
                self.assertEqual(len(q), n)
                self.assertTrue(np.all(q > -n / 2 + 1e-9) and np.all(q <= n / 2 + 1e-9))
                self.assertLess(np.abs(Phi.conj().T @ Phi - np.eye(n)).max(), TOL)
                eps = 4 * n * n * np.sin(np.pi * q / n) ** 2
                h = ab.laplacian_matrix(n, g)
                self.assertLess(np.abs(h @ Phi - Phi * eps).max(), 1e-8 * max(1, n * n))
                self.assertLess(np.abs(np.exp(2j * np.pi * q) - g).max(), 1e-10)

    def test_hopping_matches_transported_gate(self):
        """h_n^gamma = sum_j s^{j-1} (t_j |2><1| + h.c.) s^{1-j} + diag(v) (hopping.md, Step 4)."""
        rng = np.random.default_rng(61)
        for n in (3, 5, 7):
            g = cmath.exp(1.3j)
            t = rng.normal(size=n) + 1j * rng.normal(size=n)
            v = rng.normal(size=n)
            s = ab.shift_matrix(n, g)
            tot = np.diag(v).astype(complex)
            for j in range(n):
                gate = np.zeros((n, n), complex)
                gate[1, 0], gate[0, 1] = t[j], np.conj(t[j])
                sj = np.linalg.matrix_power(s, j)
                tot += sj @ gate @ sj.conj().T
            self.assertLess(np.abs(tot - ab.hopping_matrix(n, g, t, v)).max(), 1e-12)
        n = 6
        self.assertLess(np.abs(ab.hopping_matrix(n, 1j, -n * n, 2 * n * n) - ab.laplacian_matrix(n, 1j)).max(), 1e-9)

    def test_fourier_isometry_nesting_and_composition(self):
        for g in self.GAMMAS:
            S = {(n, m): ab.fourier_isometry(n, m, g) for n, m in [(5, 7), (7, 12), (5, 12), (4, 4)]}
            for s in S.values():
                self.assertLess(np.abs(s.conj().T @ s - np.eye(s.shape[1])).max(), TOL)
            self.assertLess(np.abs(S[7, 12] @ S[5, 7] - S[5, 12]).max(), TOL)
            self.assertLess(np.abs(S[4, 4] - np.eye(4)).max(), TOL)
            m, q, PN = ab.twist_modes(5, g)
            _, _, PM = ab.twist_modes(7, g)
            for a, x in enumerate(m):                       # mode label q is carried, column by column
                b = list(ab.twist_modes(7, g)[0]).index(x)
                self.assertLess(np.abs(S[5, 7] @ PN[:, a] - PM[:, b]).max(), TOL)

    def test_low_mode_defect_bound_and_rate(self):
        g, Qmax, last = cmath.exp(0.9j), 2.0, None
        for N, M in [(8, 13), (16, 27), (32, 53), (64, 101)]:
            S = ab.fourier_isometry(N, M, g)
            m, q, PN = ab.twist_modes(N, g)
            low = PN[:, np.abs(q) <= Qmax]
            d = ab.intertwining_defect(ab.laplacian_matrix(M, g), S, ab.laplacian_matrix(N, g), on=low)
            self.assertLessEqual(d, (4 * np.pi ** 4 / 3) * Qmax ** 4 / N ** 2 + 1e-9)
            self.assertGreater(d, 0)
            if last:
                self.assertLess(d, 0.3 * last)                  # about a factor 4 per doubling
            last = d
        full = ab.intertwining_defect(ab.laplacian_matrix(M, g), S, ab.laplacian_matrix(N, g))
        self.assertGreater(full, 1e3)                           # high modes are not intertwined

    def test_wrong_twist_is_detected(self):
        N, M, g = 9, 14, cmath.exp(0.9j)
        S = ab.fourier_isometry(N, M, g)
        _, q, PN = ab.twist_modes(N, g)
        low = PN[:, np.abs(q) <= 1.5]
        right = ab.intertwining_defect(ab.laplacian_matrix(M, g), S, ab.laplacian_matrix(N, g), on=low)
        wrong = ab.intertwining_defect(ab.laplacian_matrix(M, cmath.exp(0.2j)), S, ab.laplacian_matrix(N, g), on=low)
        self.assertGreater(wrong, 10 * right)

    def test_many_body_bound(self):
        """||dG(h_M) L^p S - L^p S dG(h_N)|| <= p ||h_M S - S h_N||, for any isometry S (W11 item 4)."""
        rng = np.random.default_rng(71)
        for N, M, p in [(4, 6, 2), (3, 7, 2), (5, 7, 3), (4, 5, 4)]:
            g = cmath.exp(1j * rng.random() * 6)
            hN = ab.hopping_matrix(max(N, 3), g, rng.normal(size=max(N, 3)) + 1j * rng.normal(size=max(N, 3)), rng.normal(size=max(N, 3)))[:N, :N]
            hM = ab.hopping_matrix(M, g, rng.normal(size=M) + 1j * rng.normal(size=M), rng.normal(size=M))
            S, _ = random_isometry(N, M, 4, 70 + N)
            D = ab.intertwining_defect(hM, S, hN)
            L = ab.exterior_power(S, p)
            many = np.linalg.norm(ab.second_quantise(hM, p) @ L - L @ ab.second_quantise(hN, p), 2)
            self.assertLessEqual(many, p * D + 1e-9)
            self.assertGreater(D, 1e-3)                          # a non-trivial test

    def test_twist_cut_at_plus_minus_one(self):
        """Exact ties: labels and q are the same for every spelling of gamma = +-1 and within tol of it."""
        minus = [-1, complex(-1, 0.0), complex(-1, -0.0), cmath.exp(1j * math.pi), cmath.exp(-1j * math.pi),
                 cmath.exp(1j * (math.pi - 1e-13)), cmath.exp(-1j * (math.pi - 1e-13))]
        plus = [1, complex(1, -0.0), cmath.exp(1e-13j), cmath.exp(-1e-13j)]
        for n in (1, 2, 3, 4, 7, 8):
            for group, half in ((minus, 0.5), (plus, 0.0)):
                ref_m, ref_q, _ = ab.twist_modes(n, group[0])
                self.assertEqual(ref_q.tolist(), [half + k for k in ref_m.tolist()])   # exact at the tie
                self.assertTrue(np.all(ref_q > -n / 2) and np.all(ref_q <= n / 2))     # (-n/2, n/2], no tol
                for g in group[1:]:
                    m, q, Phi = ab.twist_modes(n, g)
                    self.assertEqual(m.tolist(), ref_m.tolist())
                    self.assertLess(np.abs(q - ref_q).max(), 1e-12)
                    s = ab.shift_matrix(n, g)                   # true gamma is diagonalised
                    self.assertLess(np.abs(s @ Phi - Phi * np.exp(2j * np.pi * q / n)).max(), 1e-12)
        self.assertEqual(ab.twist_modes(4, 1)[1].tolist(), [-1.0, 0.0, 1.0, 2.0])     # +n/2 included
        self.assertEqual(ab.twist_modes(3, -1)[1].tolist(), [-0.5, 0.5, 1.5])

    def test_twist_near_plus_minus_one(self):
        """Beyond tol the window is exact and jumps across the cut; nesting survives on each side."""
        for d in (1e-7, 1e-4, 0.05):
            for n in (3, 4, 5, 8):
                for g in (cmath.exp(1j * (math.pi - d)), cmath.exp(-1j * (math.pi - d)), cmath.exp(1j * d), cmath.exp(-1j * d)):
                    m, q, Phi = ab.twist_modes(n, g)
                    self.assertEqual(len(set(m.tolist())), n)
                    self.assertTrue(np.all(q > -n / 2) and np.all(q <= n / 2), (n, g, q))
                    self.assertLess(np.abs(np.exp(2j * np.pi * q) - g).max(), 1e-12)
                    S = {k: ab.fourier_isometry(*k, g) for k in [(3, 5), (5, 8), (3, 8)]}
                    self.assertLess(np.abs(S[5, 8] @ S[3, 5] - S[3, 8]).max(), TOL)
            # the cut is real: on either side of gamma = -1 (n = 3) the extreme mode sits just inside the window
            qa = ab.twist_modes(3, cmath.exp(1j * (math.pi - d)))[1]
            qb = ab.twist_modes(3, cmath.exp(-1j * (math.pi - d)))[1]
            self.assertAlmostEqual(qa.max(), 1.5 - d / (2 * math.pi), delta=1e-12)
            self.assertAlmostEqual(qb.min(), -1.5 + d / (2 * math.pi), delta=1e-12)

    def test_negative(self):
        for bad in (complex("nan"), complex("inf"), float("nan")):
            with self.assertRaises(ab.BankError):
                ab.twist_modes(4, bad)
            with self.assertRaises(ab.BankError):
                ab.shift_matrix(4, bad)
        with self.assertRaises(ab.BankError):
            ab.hopping_matrix(5, 1, [1.0, 2.0])                 # wrong length
        with self.assertRaises(ab.BankError):
            ab.twist_modes(0, 1)
        for bad in (1.5, 0.5j, 0):
            with self.assertRaises(ab.BankError):
                ab.shift_matrix(4, bad)
            with self.assertRaises(ab.BankError):
                ab.twist_modes(4, bad)
        with self.assertRaises(ab.BankError):
            ab.hopping_matrix(2, 1, 1.0)
        with self.assertRaises(ab.BankError):
            ab.fourier_isometry(5, 4, 1)


class PairRotation(unittest.TestCase):
    """Standard library only."""

    def test_unitary_vacuum_density_and_phase_covariance(self):
        for theta in (0.0, 0.3, math.pi / 4, 1.1, math.pi):
            for phi in (0.0, 0.4, -2.0, 7.0):
                R, out, rho = ab.neutral_pair_rotation(theta, phi)
                for i in range(2):
                    for j in range(2):
                        g = sum(R[k][i].conjugate() * R[k][j] for k in range(2))
                        self.assertAlmostEqual(abs(g - (i == j)), 0, delta=1e-14)
                self.assertAlmostEqual(abs(R[0][0] * R[1][1] - R[0][1] * R[1][0] - 1), 0, delta=1e-14)
                self.assertAlmostEqual(rho, math.sin(theta) ** 2, delta=1e-14)    # phase-independent from vacuum
                self.assertAlmostEqual(abs(out[1] - cmath.exp(1j * phi) * math.sin(theta)), 0, delta=1e-14)
                d = (1, cmath.exp(1j * phi))                                     # R(t,phi) = D R(t,0) D^*
                R0 = ab.neutral_pair_rotation(theta, 0.0)[0]
                for i in range(2):
                    for j in range(2):
                        self.assertAlmostEqual(abs(R[i][j] - d[i] * R0[i][j] * d[j].conjugate()), 0, delta=1e-14)

    def test_interference_depends_on_phase(self):
        a, b, theta, phi = 0.6, 1.9, 0.8, 0.5
        state = (math.cos(a), cmath.exp(1j * b) * math.sin(a))
        rho = ab.neutral_pair_rotation(theta, phi, state)[2]
        closed = (math.sin(theta) ** 2 * math.cos(a) ** 2 + math.cos(theta) ** 2 * math.sin(a) ** 2
                  + 2 * math.sin(theta) * math.cos(theta) * math.cos(a) * math.sin(a) * math.cos(b - phi))
        self.assertAlmostEqual(rho, closed, delta=1e-14)
        self.assertGreater(abs(rho - ab.neutral_pair_rotation(theta, phi + 1.0, state)[2]), 1e-3)

    def test_group_law_and_special_values(self):
        def mul(A, B):
            return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        R1, R2, R3 = (ab.neutral_pair_rotation(t, 0.9)[0] for t in (0.3, 0.5, 0.8))
        for i, j in ((0, 0), (0, 1), (1, 0), (1, 1)):
            self.assertAlmostEqual(abs(mul(R2, R1)[i][j] - R3[i][j]), 0, delta=1e-14)
        s = math.sqrt(0.5)
        self.assertAlmostEqual(ab.neutral_pair_rotation(math.pi / 4, 0.0, (s, s))[2], 1.0, delta=1e-14)
        self.assertAlmostEqual(ab.neutral_pair_rotation(math.pi / 2, 1.0, (0, 1))[2], 0.0, delta=1e-14)

    def test_negative(self):
        with self.assertRaises(ValueError):
            ab.neutral_pair_rotation(0.3, 0.0, (1.0, 0.5))          # not normalised
        with self.assertRaises(ValueError):
            ab.neutral_pair_rotation(float("nan"))
        with self.assertRaises(ValueError):
            ab.neutral_pair_rotation(0.3, float("inf"))

    def test_annihilation_amplitude_and_count_generator(self):
        """W16 items 1, 2: R beta = c beta - e^{-i phi} s eps, and R^* z^n R in closed form."""
        for theta, phi in ((0.3, 0.0), (1.1, 0.8), (2.5, -2.0)):
            c, s, e = math.cos(theta), math.sin(theta), cmath.exp(1j * phi)
            R, out, rho = ab.neutral_pair_rotation(theta, phi, (0, 1))
            self.assertAlmostEqual(abs(out[0] - (-s / e)), 0, delta=1e-14)          # annihilation amplitude
            self.assertAlmostEqual(abs(out[1] - c), 0, delta=1e-14)
            self.assertAlmostEqual(2 * rho - 2, -2 * s * s, delta=1e-14)            # the pair loses 2 s^2
            for z in (0.0, 0.7, 1.0, 1.9):
                Zn = (1, z * z)                                                      # z^n on (eps, beta)
                lhs = [[sum(R[k][i].conjugate() * Zn[k] * R[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
                C = ((0, 1 / e), (e, 0))                                             # e^{i phi} beta eps^* + h.c.
                rhs = [[(c * c + z * z * s * s) * (i == j == 0) + (s * s + z * z * c * c) * (i == j == 1)
                        + (z * z - 1) * c * s * C[i][j] for j in range(2)] for i in range(2)]
                for i in range(2):
                    for j in range(2):
                        self.assertAlmostEqual(abs(lhs[i][j] - rhs[i][j]), 0, delta=1e-13)

    def test_module_imports_without_numpy(self):
        """Block NumPy in a fresh interpreter: the stdlib routines work, matrix routines raise ImportError."""
        code = (
            "import sys; sys.modules['numpy'] = None; sys.path.insert(0, %r)\n"
            "import anyon_bank as ab\n"
            "ab.neutral_pair_rotation(0.3)\n"
            "from fractions import Fraction as F\n"
            "assert ab.pair_bank_count_law({0: 1}, 1, 4, s2=F(1, 2)) == {0: F(1, 2), 2: F(1, 2)}\n"
            "try:\n    ab.shift_matrix(3, 1)\nexcept ImportError:\n    print('ok')\n"
        ) % str(Path(ab.__file__).parent)
        out = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, timeout=60)
        self.assertEqual((out.returncode, out.stdout.strip()), (0, "ok"), out.stderr)


class PairBankLaw(unittest.TestCase):
    """W16 item 4 count law: exact (Fraction) checks; standard library only."""

    LAWS = [{0: Fr(1)}, {3: Fr(1)}, {0: Fr(1, 6), 1: Fr(1, 3), 2: Fr(1, 2)}, [Fr(1, 4), 0, Fr(3, 4)]]

    @staticmethod
    def brute(law, P, s2):
        """The proof's expansion: sum over subsets S of the pairs, weight c^{2(P-|S|)} s^{2|S|}."""
        base = law.items() if hasattr(law, "items") else enumerate(law)
        out = {}
        for n, w in base:
            for k in range(P + 1):
                for S in combinations(range(P), k):
                    out[n + 2 * len(S)] = out.get(n + 2 * len(S), 0) + w * s2 ** k * (1 - s2) ** (P - k)
        return {n: w for n, w in sorted(out.items()) if w}

    def test_exact_law_moments_normalisation(self):
        for law in self.LAWS:
            mean0, var0 = ab.count_law_moments(law)
            for N, M in ((3, 3), (3, 4), (3, 5), (3, 8), (3, 9), (4, 13)):    # K = 0, 1 (no gate), 2, 5, 6, 9
                P = (M - N) // 2
                for s2 in (Fr(0), Fr(1, 3), Fr(3, 4), Fr(1)):
                    out = ab.pair_bank_count_law(law, N, M, s2=s2)
                    self.assertEqual(sum(out.values()), 1)                                 # exact
                    self.assertTrue(all(w > 0 for w in out.values()))
                    self.assertTrue(all(0 <= n <= M for n in out))
                    self.assertEqual(out, self.brute(law, P, s2))
                    mean, var = ab.count_law_moments(out)
                    self.assertEqual(mean, mean0 + 2 * P * s2)
                    self.assertEqual(var, var0 + 4 * P * s2 * (1 - s2))
                    self.assertGreaterEqual(min(out), min(n for n, w in (law.items() if hasattr(law, "items") else enumerate(law)) if w))
                    parity = {n % 2 for n, w in (law.items() if hasattr(law, "items") else enumerate(law)) if w}
                    self.assertEqual({n % 2 for n in out}, parity)                         # pairs keep parity

    def test_odd_K_single_detail_adds_nothing(self):
        for law in self.LAWS:
            for N, K in ((3, 1), (3, 3), (4, 7)):
                self.assertEqual(ab.pair_bank_count_law(law, N, N + K, s2=Fr(2, 5)),
                                 ab.pair_bank_count_law(law, N, N + K - 1, s2=Fr(2, 5)))

    def test_positive_added_density(self):
        """Added count >= 0 on every outcome, mean density 2 P s^2 / M > 0 whenever P >= 1 and s != 0."""
        for N, M in ((2, 6), (5, 11), (7, 21)):
            P = (M - N) // 2
            out = ab.pair_bank_count_law({0: 1}, N, M, theta=0.6)
            mean, var = ab.count_law_moments(out)
            s2 = math.sin(0.6) ** 2
            self.assertAlmostEqual(mean / M, 2 * P * s2 / M, delta=1e-12)
            self.assertGreater(mean, 0)
            self.assertAlmostEqual(var, 4 * P * s2 * (1 - s2), delta=1e-12)
            self.assertAlmostEqual(sum(out.values()), 1, delta=1e-12)
            self.assertEqual(min(out), 0)

    def test_theta_matches_s2(self):
        law = {1: 0.25, 2: 0.75}
        a = ab.pair_bank_count_law(law, 3, 8, theta=math.pi / 6)
        b = ab.pair_bank_count_law(law, 3, 8, s2=0.25)
        self.assertEqual(a.keys(), b.keys())
        for n in a:
            self.assertAlmostEqual(a[n], b[n], delta=1e-15)

    def test_negative(self):
        bad = [({0: Fr(1, 2)}, 2, 4, {"s2": Fr(1, 2)}),        # not normalised
               ({0: Fr(3, 2), 1: Fr(-1, 2)}, 2, 4, {"s2": 0}),  # negative weight
               ({3: 1}, 2, 4, {"s2": 0}),                       # count above N
               ({-1: 1}, 2, 4, {"s2": 0}),
               ({0.5: 1}, 2, 4, {"s2": 0}),
               ({0: float("nan")}, 2, 4, {"s2": 0}),
               ({}, 2, 4, {"s2": 0}),
               ({0: 1}, 4, 2, {"s2": 0}),                       # N > M
               ({0: 1}, 2, 4, {"s2": Fr(3, 2)}),                # s2 outside [0, 1]
               ({0: 1}, 2, 4, {}),                              # neither theta nor s2
               ({0: 1}, 2, 4, {"s2": 0, "theta": 0.1}),         # both
               ({0: 1}, 2, 4, {"theta": float("inf")})]
        for law, N, M, kw in bad:
            with self.subTest(law=law, N=N, M=M, kw=kw), self.assertRaises(ab.BankError):
                ab.pair_bank_count_law(law, N, M, **kw)
        self.assertTrue(issubclass(ab.BankError, ValueError))


@needs_np
class PairBankFock(unittest.TestCase):
    """End-to-end in C = Vec (B = C, qubits): the count law of Gamma(U) L J_0 f is law(f) * 2 Bin(P, s^2).

    A model with no charge, so it tests the convolution and the insertion bookkeeping only: pair
    gates on adjacent empty cells are even, so no Jordan-Wigner string enters the count law.
    """

    def test_statevector(self):
        rng = np.random.default_rng(81)
        for N, K, theta, phi in ((2, 2, 0.7, 0.3), (3, 3, 1.2, -1.0), (2, 5, 0.4, 2.0), (3, 4, math.pi / 2, 0.0)):
            M, P = N + K, K // 2
            f = rng.normal(size=2 ** N) + 1j * rng.normal(size=2 ** N)
            f /= np.linalg.norm(f)
            pop = lambda x: bin(x).count("1")
            law_in = {}
            for x in range(2 ** N):
                law_in[pop(x)] = law_in.get(pop(x), 0) + abs(f[x]) ** 2
            # fine order: coarse cells 0..N-1, then the K details (bit k = cell k)
            psi = np.zeros(2 ** M, complex)
            psi[: 2 ** N] = f
            c, s, e = math.cos(theta), math.sin(theta), cmath.exp(1j * phi)
            for t in range(P):
                a, b = N + 2 * t, N + 2 * t + 1
                new = psi.copy()
                for x in range(2 ** M):
                    ba, bb = (x >> a) & 1, (x >> b) & 1
                    if ba == bb:
                        y = x ^ (1 << a) ^ (1 << b)
                        new[x] = c * psi[x] + (-s / e if ba == 0 else s * e) * psi[y]
                psi = new
            # a random number-preserving unitary (block diagonal in popcount) stands in for Gamma(U)
            for k in range(M + 1):
                idx = [x for x in range(2 ** M) if pop(x) == k]
                psi[idx] = haar(len(idx), rng) @ psi[idx]
            law_out = {}
            for x in range(2 ** M):
                law_out[pop(x)] = law_out.get(pop(x), 0) + abs(psi[x]) ** 2
            pred = ab.pair_bank_count_law(law_in, N, M, theta=theta)
            for n in range(M + 1):
                self.assertAlmostEqual(law_out.get(n, 0), pred.get(n, 0), delta=1e-12)


@needs_np
class Docstrings(unittest.TestCase):
    def test_examples(self):
        res = doctest.testmod(ab, optionflags=doctest.ELLIPSIS)
        self.assertEqual(res.failed, 0)
        self.assertGreater(res.attempted, 15)


if __name__ == "__main__":
    unittest.main()
