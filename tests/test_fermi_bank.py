"""Regression for scripts/fermi_bank.py: the one-body symbols of the Fermi-sea banks W19 and W22.

Checks, not proofs.  Every identity is tested at finite sizes (L up to 7 for the full ring
algebra, towers to n = 256), on finite theta grids and to stated floating-point tolerances; a
passing check bounds a defect by its tolerance and says nothing about other n, other cutoffs
theta0 or the smoothness of the symbols beyond the sampled germs.  Where the module computes
a quantity through the fibres, the test compares it with the site basis: dense hopping
matrices, plane waves, projectors, determinants.  Deliberate negatives (a missing C_det, the
wrong order of m12 and m23, a periodic Bloch grid, a reversed Bloch phase, a missing vacant
triple) must fail by a wide margin.  The analytic statements live in research/fermi-bank.md
and research/fermi-routing.md, the shift and orientation
conventions in research/fermi-limit.md.  NumPy-dependent tests skip cleanly when it is absent.
"""
import cmath
import importlib.util
import math
import subprocess
import sys
import unittest
from math import pi
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fermi_bank as fb  # noqa: E402

HAVE_NP = importlib.util.find_spec("numpy") is not None
needs_np = unittest.skipUnless(HAVE_NP, "NumPy not installed")
if HAVE_NP:
    import numpy as np

TOL = 1e-10
W19, W22 = fb.symbol_w19, fb.symbol_w22
SYMBOLS = (("W19", W19), ("W22", W22))


def theta_grid(count=401):
    return [2 * pi * i / (count - 1) for i in range(count)]


class TestPureStdlib(unittest.TestCase):
    """Cutoffs, arcs and mode energies: no NumPy needed."""

    def test_cutoffs_flat_ends_and_monotone(self):
        self.assertEqual(fb.cutoff_w22(1.5 * pi), 0.0)
        self.assertEqual(fb.cutoff_w22(1.75 * pi), 1.0)
        self.assertAlmostEqual(fb.cutoff_w22(1.625 * pi), 0.5, places=14)
        self.assertEqual(fb.cutoff_w19(0.6, 0.6), 0.0)
        self.assertEqual(fb.cutoff_w19(2 * pi - 0.6, 0.6), 1.0)
        self.assertAlmostEqual(fb.cutoff_w19(pi, 0.6), 0.5, places=14)
        for g in (fb.cutoff_w22, fb.cutoff_w19):
            vals = [g(t) for t in theta_grid(200)]
            self.assertTrue(all(b >= a for a, b in zip(vals, vals[1:])))
            self.assertTrue(all(0.0 <= v <= 1.0 for v in vals))

    def test_arcs_tile_the_circle_up_to_the_transition_intervals(self):
        n = 4096
        for i in range(n):
            k = fb.wrap_angle(2 * pi * (i + 0.5) / n)
            in_transition = (-pi / 8 <= k <= -pi / 16) or (7 * pi / 8 <= k <= 15 * pi / 16)
            self.assertEqual(fb.arc_label(k) == 0, in_transition, k)
        self.assertEqual(fb.arc_label(0.0), 1)
        self.assertEqual(fb.arc_label(pi), -1)

    def test_routed_momentum_halves_the_distance(self):
        for s in (1, -1):
            for x in (-0.5 * pi, -0.1, 0.0, 0.3, 0.37 * pi):
                k = s * pi / 2 + x
                self.assertAlmostEqual(fb.wrap_angle(fb.routed_momentum(k) - (s * pi / 2 + x / 2)), 0.0, places=14)
                self.assertAlmostEqual(fb.fermi_distance(fb.routed_momentum(k)), abs(x) / 2, places=14)
        self.assertIsNone(fb.routed_momentum(-0.1 * pi))

    def test_fermi_distance_and_cosine(self):
        for k in (0.1, 1.0, 2.0, -2.5, 3.1):
            self.assertAlmostEqual(abs(math.cos(k)), math.sin(fb.fermi_distance(k)), places=14)
        self.assertAlmostEqual(fb.fermi_distance(0.0), pi / 2)

    def test_mode_energy_and_time_convention(self):
        # (n/2pi) sin(2 pi mu/n) -> mu, with the spacing 1 of unit-normalised L0 at large n.
        self.assertAlmostEqual(fb.mode_energy(8192, 1.5) - fb.mode_energy(8192, 0.5), 1.0, places=5)
        self.assertLess(fb.mode_energy(64, 3.5), 3.5)
        self.assertAlmostEqual(fb.word_energy(64, [0.5, 1.5]), fb.mode_energy(64, 0.5) + fb.mode_energy(64, 1.5))
        # tau = n t/(4 pi): a signal of speed one sweeps t = 2 pi when it crosses the ring, tau = n/2,
        # that is n sites at the Fermi velocity 2.
        self.assertAlmostEqual(fb.lattice_time(64, 2 * pi), 32.0, places=12)

    def test_guards(self):
        for bad in (0.0, pi, -0.1, 4.0, float("nan")):
            with self.assertRaises(fb.BankError):
                fb.cutoff_w19(1.0, bad)
        for bad in (float("inf"), "x", None):
            with self.assertRaises(fb.BankError):
                fb.cutoff_w22(bad)
        for n in (2, 6, 10, 12.5, True):
            with self.assertRaises(fb.BankError):
                fb.mode_energy(n, 0.5)
        for mu in (0.0, 1.0, 0.75, -0.5):
            with self.assertRaises(fb.BankError):
                fb.mode_energy(16, mu)
        with self.assertRaises(fb.BankError):
            fb.mode_energy(16, 4.5)  # 2 pi mu/n = 9 pi/16 > pi/2: outside the branch
        with self.assertRaises(fb.BankError):
            fb.lattice_time(18, 1.0)

    def test_imports_without_numpy(self):
        code = (
            "import sys; sys.modules['numpy'] = None; sys.path.insert(0, %r); import fermi_bank as f; "
            "print(f.cutoff_w22(7 * 3.141592653589793 / 4)); "
            "\ntry:\n f.symbol_w22(1.0)\nexcept ImportError:\n print('needs numpy')"
            % str(Path(__file__).resolve().parents[1] / "scripts")
        )
        out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout.split("\n")
        self.assertEqual(out[0], "1.0")
        self.assertEqual(out[1], "needs numpy")


@needs_np
class TestFrames(unittest.TestCase):
    def test_frames_orthonormal_and_shift_relations(self):
        th = 1.234
        psi = np.array([fb.psi_frame(b, th) for b in range(-4, 4)])
        self.assertLess(np.linalg.norm(psi.conj() @ psi.T - np.eye(8)), TOL)
        coarse = np.array([fb.phi_frame(a, th) for a in range(4)] + [fb.detail_frame(b) for b in (1, -1, 3, -3)])
        self.assertLess(np.linalg.norm(coarse.conj() @ coarse.T - np.eye(8)), TOL)
        # (G): phi_a(theta + 2 pi) = phi_(a+1)(theta), psi_b likewise, details fixed.
        for a in range(-2, 3):
            self.assertLess(np.linalg.norm(fb.phi_frame(a, th + 2 * pi) - fb.phi_frame(a + 1, th)), TOL)
        for b in range(-4, 4):
            self.assertLess(np.linalg.norm(fb.psi_frame(b, th + 2 * pi) - fb.psi_frame(b + 1, th)), TOL)
        # a, b only matter modulo 4 and 8 on the slots.
        self.assertLess(np.linalg.norm(fb.phi_frame(5, th) - fb.phi_frame(1, th)), TOL)
        self.assertLess(np.linalg.norm(fb.detail_frame(5) - fb.detail_frame(-3)), TOL)

    def test_frame_guards(self):
        with self.assertRaises(fb.BankError):
            fb.detail_frame(2)
        with self.assertRaises(fb.BankError):
            fb.phi_frame(0.5, 1.0)
        with self.assertRaises(fb.BankError):
            fb.psi_frame(0, float("nan"))

    def test_detail_unitary_takes_slots_to_filled_details(self):
        C = fb.detail_unitary()
        self.assertLess(np.linalg.norm(C.conj().T @ C - np.eye(4)), TOL)
        self.assertLess(np.linalg.norm(C[:, 0] - fb.detail_frame(1)[4:]), TOL)  # slot 4 -> d_1
        self.assertLess(np.linalg.norm(C[:, 1] - fb.detail_frame(-1)[4:]), TOL)  # slot 5 -> d_-1


@needs_np
class TestSymbols(unittest.TestCase):
    def test_both_unitary_on_a_grid(self):
        for name, sym in SYMBOLS:
            worst = max(fb.unitarity_defect(sym(t)) for t in theta_grid(301))
            self.assertLess(worst, TOL, name)

    def test_w19_matching_identity(self):
        # W19 item 1: Q^ [phi_a, d_(2a+1)] = [psi_(2a), psi_(2a+1)] m for every theta and every a.
        for t in theta_grid(61):
            g = fb.cutoff_w19(t)
            e = cmath.exp(-1j * pi * g)
            m = np.array([[1 + e, 1 - e], [1 - e, 1 + e]]) / 2
            Q = W19(t)
            for a in range(4):
                lhs = Q @ np.array([fb.phi_frame(a, t), fb.detail_frame(2 * a + 1)]).T
                rhs = np.array([fb.psi_frame(2 * a, t), fb.psi_frame(2 * a + 1, t)]).T @ m
                self.assertLess(np.linalg.norm(lhs - rhs), TOL, (t, a))

    def test_w19_logarithm_is_hermitian_periodic_and_exact(self):
        h = np.zeros((8, 8), dtype=complex)
        for r in range(4):
            h[np.ix_([r, r + 4], [r, r + 4])] = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
        for t in theta_grid(61):
            Th = fb.theta_hat_w19(t)
            self.assertLess(np.linalg.norm(Th - Th.conj().T), TOL)
            w, v = np.linalg.eigh(Th)
            self.assertLess(np.linalg.norm(v @ np.diag(np.exp(1j * w)) @ v.conj().T @ h - W19(t)), TOL)
        self.assertLess(np.linalg.norm(fb.theta_hat_w19(2 * pi) - fb.theta_hat_w19(0.0)), TOL)

    def test_w22_assignments_at_the_two_ends(self):
        # Below 3 pi/2 the symbol is the frame permutation B; above 7 pi/4 the cycle has acted.
        t = 1.0
        img = lambda f, th: W22(th) @ f  # noqa: E731
        for a, b in ((0, 1), (-1, -2), (-2, -3), (1, 2)):
            self.assertLess(np.linalg.norm(img(fb.phi_frame(a, t), t) - fb.psi_frame(b, t)), TOL)
        for d, b in ((1, 0), (-1, -1), (-3, -4), (3, 3)):
            self.assertLess(np.linalg.norm(img(fb.detail_frame(d), t) - fb.psi_frame(b, t)), TOL)
        t = 1.9 * pi
        for f, b in ((fb.phi_frame(-1, t), 0), (fb.detail_frame(1), -1), (fb.detail_frame(-1), -2),
                     (fb.phi_frame(1, t), -4), (fb.detail_frame(-3), 3), (fb.detail_frame(3), 2),
                     (fb.phi_frame(0, t), 1), (fb.phi_frame(-2, t), -3)):
            self.assertLess(np.linalg.norm(img(f, t) - fb.psi_frame(b, t)), TOL)

    def test_filled_subspace_maps_onto_fine_sea_fibrewise(self):
        for name, sym in SYMBOLS:
            for t in theta_grid(121)[1:-1]:
                inp = np.array([fb.phi_frame(0, t), fb.phi_frame(-1, t), fb.detail_frame(1), fb.detail_frame(-1)]).T
                out = np.array([fb.psi_frame(b, t) for b in (-2, -1, 0, 1)]).T
                self.assertLess(np.linalg.norm(sym(t) @ inp @ inp.conj().T @ sym(t).conj().T
                                               - out @ out.conj().T), TOL, (name, t))

    def test_determinant_phase_and_winding(self):
        for name, sym in SYMBOLS:
            self.assertEqual(fb.determinant_winding(sym)[0], 0, name)
            self.assertLess(fb.determinant_winding(sym)[1], 1e-6, name)
            ratios = [np.linalg.det(sym(t)) / cmath.exp(2j * t - 4j * pi * (fb.cutoff_w19(t) if name == "W19"
                                                                           else fb.cutoff_w22(t)))
                      for t in theta_grid(121)]
            self.assertLess(max(abs(r - ratios[0]) for r in ratios), 1e-9, name)  # c e^(2 i theta - 4 pi i g)
            self.assertAlmostEqual(abs(ratios[0]), 1.0, places=10)
        # The W19 constant is 1 (four factors det H = -1); W22 only promises a unit constant.
        self.assertLess(abs(np.linalg.det(W19(0.7)) / cmath.exp(1.4j) - 1), TOL)

    def test_germs_at_zero_and_two_pi_agree(self):
        for eps in (-0.5, -0.3, -0.05, 0.0, 0.05, 0.3, 0.5):
            self.assertLess(np.linalg.norm(W19(2 * pi + eps) - W19(eps)), TOL, eps)
        for eps in (-0.7, -0.3, 0.0, 0.3, 0.7):
            self.assertLess(np.linalg.norm(W22(2 * pi + eps) - W22(eps)), TOL, eps)

    def test_negatives_break_the_gluing(self):
        for kw in ({"swap": True}, {"t2": False}):
            self.assertGreater(np.linalg.norm(W22(2 * pi + 0.3, **kw) - W22(0.3, **kw)), 1.0, kw)
        # Without the vacant cycle the determinant winds once, so Lemma E does not apply.
        self.assertEqual(fb.determinant_winding(lambda t: W22(t, t2=False))[0], 1)

    def test_theta0_changes_w19_only_inside_the_ramp(self):
        a, b = fb.symbol_w19(0.3, 0.4), fb.symbol_w19(0.3, 0.8)
        self.assertLess(np.linalg.norm(a - b), TOL)  # g = 0 for both
        self.assertGreater(np.linalg.norm(fb.symbol_w19(1.5, 0.4) - fb.symbol_w19(1.5, 0.8)), 0.1)  # inside the ramp
        self.assertLess(fb.unitarity_defect(fb.symbol_w19(1.5, 0.8)), TOL)


@needs_np
class TestRing(unittest.TestCase):
    """Dense ring operators, odd and even cell counts, compared with the site basis."""

    def test_hopping_and_plane_waves_in_the_site_basis(self):
        n = 16
        h = fb.hopping_matrix(n)
        for m in range(-n // 2, n // 2):
            k = 2 * pi * (m + 0.5) / n
            self.assertLess(np.linalg.norm(h @ fb.plane_wave(n, k) + 2 * math.cos(k) * fb.plane_wave(n, k)), TOL)
        S = fb.fermi_sea(n)
        self.assertEqual(S.shape, (n, n // 2))
        self.assertLess(np.linalg.norm(S.conj().T @ S - np.eye(n // 2)), TOL)
        for n in (4, 8, 16, 32):
            S = fb.fermi_sea(n)
            self.assertAlmostEqual(float(np.real(np.trace(S.conj().T @ fb.hopping_matrix(n) @ S))),
                                   fb.sea_energy(n), places=10)

    def test_cell_shift_is_antiperiodic_and_commutes_with_hopping(self):
        for L in (1, 2, 3, 5):
            T, h = fb.cell_shift(L), fb.hopping_matrix(8 * L)
            self.assertLess(np.linalg.norm(T @ h - h @ T), TOL)
            self.assertLess(np.linalg.norm(np.linalg.matrix_power(T, L) + np.eye(8 * L)), TOL)  # T^L = -1

    def test_unitary_covariant_and_sea_preserving_for_odd_and_even_L(self):
        for name, sym in SYMBOLS:
            for L in range(1, 8):
                Q = fb.ring_operator(sym, L)
                self.assertLess(fb.unitarity_defect(Q), 1e-12, (name, L))
                T = fb.cell_shift(L)
                self.assertLess(np.linalg.norm(Q @ T - T @ Q), 1e-12, (name, L))
                R = fb.transport(sym, fb.fermi_sea(4 * L))
                self.assertEqual(R.shape, (8 * L, 4 * L))
                self.assertLess(fb.projector_distance(R, fb.fermi_sea(8 * L)), 1e-12, (name, L))
                self.assertAlmostEqual(abs(fb.vacuum_phase(sym, L)), 1.0, places=10)

    def test_missing_detail_change_does_not_land_on_the_sea(self):
        for name, sym in SYMBOLS:
            for L in (2, 3):
                R = fb.transport(sym, fb.fermi_sea(4 * L), filled=False)
                self.assertGreater(fb.projector_distance(R, fb.fermi_sea(8 * L)), 0.5, (name, L))
                # Q is still unitary, so only the input space is wrong: the overlap of the vacua drops.
                ov = abs(np.linalg.det(fb.fermi_sea(8 * L).conj().T @ R))
                self.assertLess(ov, 0.5, (name, L))

    def test_periodic_bloch_grid_ignores_the_seam(self):
        # theta = 2 pi m/L contains 0 and is covariant for the periodic ring, not the antiperiodic one.
        for name, sym in SYMBOLS:
            L = 4
            Qp = fb.ring_operator(sym, L, antiperiodic=False)
            T = fb.cell_shift(L)
            self.assertGreater(np.linalg.norm(Qp @ T - T @ Qp), 0.5, name)

    def test_reversed_bloch_phase_misroutes_momentum(self):
        for name, sym in SYMBOLS:
            L = 4
            Qr = fb.ring_operator(sym, L, bloch_sign=-1)
            self.assertLess(fb.unitarity_defect(Qr), 1e-12)  # still a unitary covariant operator ...
            R = Qr @ fb.detail_change(L) @ np.hstack([fb.embedding(L) @ fb.fermi_sea(4 * L),
                                                      _physical_details(L)])
            self.assertGreater(fb.projector_distance(R, fb.fermi_sea(8 * L)), 0.2, name)  # ... of the wrong kind

    def test_poisson_summation_gives_the_same_kernel(self):
        # W19 section 1: A(X, Y) = sum_j (-1)^j a(X - Y + jL), here from 1024 samples of the symbol.
        for name, sym in SYMBOLS:
            for L in (1, 3, 4):
                diff = np.linalg.norm(fb.ring_operator(sym, L) - fb.ring_operator_poisson(sym, L, 1024))
                self.assertLess(diff, 1e-8, (name, L))

    def test_ring_guards(self):
        with self.assertRaises(fb.BankError):
            fb.ring_operator(W22, 0)
        with self.assertRaises(fb.BankError):
            fb.ring_operator(W22, 2, bloch_sign=0)
        with self.assertRaises(fb.BankError):
            fb.ring_operator(lambda t: np.eye(4), 2)
        with self.assertRaises(fb.BankError):
            fb.ring_operator(lambda t: np.full((8, 8), np.nan), 2)
        with self.assertRaises(fb.BankError):
            fb.hopping_matrix(10)
        with self.assertRaises(fb.BankError):
            fb.plane_wave(16, 2 * pi * 3 / 16)  # a periodic momentum: the antiperiodic offset is missing
        with self.assertRaises(fb.BankError):
            fb.transport(W22, np.ones((16, 2)))  # not orthonormal
        with self.assertRaises(fb.BankError):
            fb.transport(W22, np.zeros((6, 1)))  # 4 does not divide 6
        with self.assertRaises(fb.BankError):
            fb.sea_orbitals(16, remove=(5,))  # vacant mode
        with self.assertRaises(fb.BankError):
            fb.sea_orbitals(16, add=(0,))  # occupied mode
        with self.assertRaises(fb.BankError):
            fb.sea_orbitals(16, remove=(99,))
        with self.assertRaises(fb.BankError):
            fb.label_orbitals(16, [(1, "hole", 0.5), (1, "hole", 0.5)])
        with self.assertRaises(fb.BankError):
            fb.label_orbitals(16, [(2, "hole", 0.5)])
        with self.assertRaises(fb.BankError):
            fb.projector_distance(np.eye(4)[:, :1], np.eye(8)[:, :1])


def _physical_details(L):
    D = np.zeros((8 * L, 2 * L))
    for X in range(L):
        D[8 * X + 4, 2 * X] = D[8 * X + 5, 2 * X + 1] = 1.0
    return D


@needs_np
class TestRouting(unittest.TestCase):
    N = 512

    def momenta(self):
        return [fb.wrap_angle(2 * pi * (m + 0.5) / self.N) for m in range(self.N)]

    def test_w22_routing_items_2a_to_2c_on_the_fibres(self):
        worst_d, worst_ratio = 0.0, 0.0
        for k in self.momenta():
            im = fb.image_modes(W22, k)
            self.assertAlmostEqual(sum(abs(c) ** 2 for _, c in im), 1.0, places=10)
            dk = fb.fermi_distance(k)
            for kap, _ in im:
                worst_d = max(worst_d, fb.fermi_distance(kap))
                worst_ratio = max(worst_ratio, fb.fermi_distance(kap) / dk)
            r = fb.routed_momentum(k)
            if r is not None:  # (c): single plane wave, coefficient exactly 1
                self.assertEqual(len(im), 1, k)
                self.assertLess(abs(fb.wrap_angle(im[0][0] - r)), 1e-12)
                self.assertLess(abs(im[0][1] - 1), 1e-12)
            if dk < 3 * pi / 8:  # (a): the dilation about the nearest Fermi point
                self.assertIsNotNone(r)
        self.assertLessEqual(worst_d, 5 * pi / 16 + 1e-12)  # (b)
        self.assertLessEqual(worst_ratio, 5 / 6 + 1e-12)
        self.assertGreater(worst_d, 0.30 * pi)  # the bound is nearly attained, not slack

    def test_w22_transition_has_two_components_and_the_stated_form(self):
        n = 0
        for k in self.momenta():
            if fb.arc_label(k) != 0:
                continue
            n += 1
            theta = (4 * k) % (2 * pi)
            g = fb.cutoff_w22(theta)
            e = cmath.exp(-1j * pi * g)
            m11, m21 = (1 + e) / 2, (1 - e) / 2
            a = round((4 * k - theta) / (2 * pi))
            self.assertIn(a % 4, (3, 1))
            low, deep = {3: (-2, 0), 1: (2, -4)}[a % 4]  # phi_-1 and phi_1 of the text
            expect = {fb.wrap_angle((theta + 2 * pi * low) / 8): m11, fb.wrap_angle((theta + 2 * pi * deep) / 8): m21}
            got = {kap: c for kap, c in fb.image_modes(W22, k, 1e-14)}
            self.assertEqual(len(got), len(expect), k)
            for kap, c in expect.items():
                self.assertLess(min(abs(kap - q) + abs(c - v) for q, v in got.items()), 1e-12)
        self.assertGreater(n, 20)

    def test_wrong_order_of_m12_and_m23_leaks_deep_modes(self):
        swapped = lambda t: W22(t, swap=True)  # noqa: E731
        deep_good = deep_bad = 0.0
        for k in self.momenta():
            if fb.arc_label(k) != 0:
                continue
            deep_good = max([deep_good] + [fb.fermi_distance(q) for q, c in fb.image_modes(W22, k, 1e-6)])
            deep_bad = max([deep_bad] + [fb.fermi_distance(q) for q, c in fb.image_modes(swapped, k, 1e-3)])
        self.assertLessEqual(deep_good, 5 * pi / 16 + 1e-12)
        self.assertGreater(deep_bad, 0.45 * pi)  # lands within pi/16 of 0 or pi

    def test_w19_dilates_about_all_four_points_and_leaves_modes_deep(self):
        # Modes near 0 stay deep in W19 (coarse hole at +-pi/N goes to +-pi/2N), unlike W22.
        deep19 = max(fb.fermi_distance(q) for k in self.momenta() for q, _ in fb.image_modes(W19, k))
        deep22 = max(fb.fermi_distance(q) for k in self.momenta() for q, _ in fb.image_modes(W22, k))
        self.assertGreater(deep19, 0.49 * pi)
        self.assertLess(deep22, 0.32 * pi)
        for k in (pi / 32, -pi / 32):
            (kap, c), = fb.image_modes(W19, k)
            self.assertAlmostEqual(kap, k / 2, places=12)
            self.assertAlmostEqual(abs(c), 1.0, places=12)
        self.assertEqual(len(fb.image_modes(W19, pi / 2 + 3 * pi / 64)), 1)

    def test_image_modes_guard(self):
        for bad in (0.0, pi / 2, pi, 2 * pi):
            with self.assertRaises(fb.BankError):
                fb.image_modes(W22, bad)  # 4k a multiple of 2 pi: not an antiperiodic momentum

    def test_site_basis_low_modes_have_coefficient_one(self):
        # Independent of the fibres: dense Q P applied to a site-basis plane wave, no phase at all.
        L = 16
        P = fb.embedding(L)
        for name, sym in (("W22", W22), ("W19", W19)):
            Q = fb.ring_operator(sym, L) @ fb.detail_change(L)
            exact = 0
            for m in range(-2 * L, 2 * L):
                k = 2 * pi * (m + 0.5) / (4 * L)
                if name == "W22":
                    kap = fb.routed_momentum(k)
                else:
                    s = 1 if math.sin(k) > 0 else -1
                    j = abs(k - s * pi / 2) * (4 * L) / (2 * pi)
                    kap = s * pi / 2 + (k - s * pi / 2) / 2 if j <= 1.5 + 1e-9 else None
                if kap is None:
                    continue
                exact += 1
                v = Q @ P @ fb.plane_wave(4 * L, k)
                self.assertLess(np.linalg.norm(v - fb.plane_wave(8 * L, fb.wrap_angle(kap))), 1e-12, (name, k))
            self.assertGreater(exact, 4)

    def test_w19_window_edge(self):
        # Outside the flat part of g (8 pi |j| > theta0 N) W19 is no longer an exact dilation.
        L, N = 16, 64
        Q = fb.ring_operator(W19, L) @ fb.detail_change(L)
        P = fb.embedding(L)
        mu = 6.5
        k = pi / 2 + 2 * pi * mu / N
        v = Q @ P @ fb.plane_wave(N, k)
        dil = fb.plane_wave(2 * N, pi / 2 + pi * mu / N)
        self.assertGreater(np.linalg.norm(v - dil), 0.1)


@needs_np
class TestTowers(unittest.TestCase):
    N0 = 32

    @staticmethod
    def predicted_two_hole_energies(symbol, n0, stages):
        """Rescaled energies from the fibre images only: sum of (n/2 pi) sin d over the two hole momenta."""
        ks, out, n = [pi / n0, -pi / n0], [], n0
        for _ in range(stages + 1):
            out.append(sum(n / (2 * pi) * math.sin(fb.fermi_distance(k)) for k in ks))
            ks = [fb.image_modes(symbol, k)[0][0] for k in ks]
            n *= 2
        return out

    def run_tower(self, sym, stages=3):
        R = fb.sea_orbitals(self.N0, remove=(0, -1))  # holes at kappa = +-pi/n, the band bottom
        return fb.tower(sym, self.N0, R, stages)

    def test_two_holes_near_zero_diverge_in_w19_and_converge_in_w22(self):
        tw19, tw22 = self.run_tower(W19), self.run_tower(W22)
        K19 = [fb.rescaled_energy(R) for _, R in tw19]
        K22 = [fb.rescaled_energy(R) for _, R in tw22]
        ns = [n for n, _ in tw19]
        # the site basis reproduces the fibre prediction
        for K, pred in ((K19, self.predicted_two_hole_energies(W19, self.N0, 3)),
                        (K22, self.predicted_two_hole_energies(W22, self.N0, 3))):
            for a, b in zip(K, pred):
                self.assertAlmostEqual(a, b, places=8)
        # W19: the holes sit at +-pi/n at every scale, K_n = (n/pi) cos(pi/n), doubling with n
        for n, K in zip(ns, K19):
            self.assertAlmostEqual(K, n / pi * math.cos(pi / n), places=8)
        self.assertGreater(K19[-1] / K19[0], 7.9)
        # W22: dilation about +pi/2 and -pi/2 halves d while n doubles, so K tends to n0/2
        self.assertTrue(all(b > a for a, b in zip(K22, K22[1:])))
        gaps = [self.N0 / 2 - K for K in K22]
        self.assertTrue(all(g > 0 for g in gaps))
        self.assertTrue(all(g1 < g0 / 3 for g0, g1 in zip(gaps[1:], gaps[2:])))
        self.assertLess(gaps[-1], 0.2)
        self.assertLess(K22[-1], 1.6 * K22[0])
        self.assertGreater(K19[-1], 5 * K22[-1])

    def test_stable_label_words_are_mapped_to_stable_label_words(self):
        # W22 item 6: V w_lambda^(j) = w_lambda^(j+1) as orbital spaces, labels with mu < 3 n/16.
        label = [(1, "hole", 0.5), (1, "particle", 1.5), (-1, "hole", 1.5), (-1, "particle", 0.5)]
        labels = sum(m for _, _, m in label)
        tw = fb.tower(W22, 16, fb.label_orbitals(16, label), 3)
        prev_gap = None
        for n, R in tw:
            self.assertLess(fb.projector_distance(R, fb.label_orbitals(n, label)), 1e-12)
            self.assertAlmostEqual(abs(np.linalg.det(fb.label_orbitals(n, label).conj().T @ R)), 1.0, places=10)
            # continuum energy error: site-basis K against sum mu sinc(2 pi mu/n) and sum mu
            Ej = fb.word_energy(n, [m for _, _, m in label])
            self.assertAlmostEqual(fb.rescaled_energy(R), Ej, places=10)
            self.assertLessEqual(Ej, labels)
            self.assertGreaterEqual(Ej, 0.78 * labels)
            gap = labels - Ej
            self.assertLessEqual(gap, 2 * pi ** 2 / (3 * n ** 2) * labels ** 3)
            if prev_gap is not None:
                self.assertLess(gap, prev_gap / 3.9)  # O(n^-2): a factor 4 per doubling
            prev_gap = gap

    def test_unstable_word_is_not_a_label_word_after_one_step(self):
        # mu = 3.5 > 3 n/16 at n = 16 sits in the transition region: the image is not the label word.
        n = 16
        R = fb.label_orbitals(n, [(1, "hole", 3.5), (1, "particle", 3.5)])
        img = fb.transport(W22, R)
        self.assertGreater(fb.projector_distance(img, fb.label_orbitals(2 * n, [(1, "hole", 3.5),
                                                                                  (1, "particle", 3.5)])), 0.1)

    def test_rescaled_time_phase_matches_the_site_basis(self):
        # <w|exp(-i tau (H - E_n))|w> = det(R^* exp(-i tau h) R) exp(i tau E_n) = exp(-i t K_w), tau = n t/4 pi.
        n, t = 32, 0.37
        label = [(1, "hole", 0.5), (-1, "particle", 1.5)]
        R = fb.label_orbitals(n, label)
        w, V = np.linalg.eigh(fb.hopping_matrix(n))
        tau = fb.lattice_time(n, t)
        amp = np.linalg.det(R.conj().T @ V @ np.diag(np.exp(-1j * tau * w)) @ V.T @ R) * cmath.exp(1j * tau * fb.sea_energy(n))
        self.assertLess(abs(amp - cmath.exp(-1j * t * fb.word_energy(n, [0.5, 1.5]))), 1e-10)
        # a wrong tau (dropping the 4 pi) is visibly off
        wrong = np.linalg.det(R.conj().T @ V @ np.diag(np.exp(-1j * t * w)) @ V.T @ R) * cmath.exp(1j * t * fb.sea_energy(n))
        self.assertGreater(abs(wrong - cmath.exp(-1j * t * fb.word_energy(n, [0.5, 1.5]))), 0.1)

    def test_fermi_velocity_is_two_sites_per_lattice_time(self):
        for s in (1, -1):
            d = 1e-6
            v = (-2 * math.cos(s * pi / 2 + d) + 2 * math.cos(s * pi / 2 - d)) / (2 * d)
            self.assertAlmostEqual(v, 2 * s, places=6)

    def test_vacuum_phase_is_a_unit_scalar_on_a_tower(self):
        # Rephase Omega_(j+1) := V_j Omega_j: the transported sea has unit overlap at every stage.
        R = fb.fermi_sea(16)
        for n in (16, 32, 64):
            R = fb.transport(W22, R)
            n2 = 2 * n
            self.assertAlmostEqual(abs(np.linalg.det(fb.fermi_sea(n2).conj().T @ R)), 1.0, places=10)
            self.assertAlmostEqual(fb.rescaled_energy(R), 0.0, places=8)
        self.assertLess(abs(abs(fb.vacuum_phase(W22, 4)) - 1), TOL)


@needs_np
class TestLimitConventions(unittest.TestCase):
    """Orientation, shift phases and time scale used by research/fermi-limit.md (W25)."""

    def test_shift_phases_and_sea_determinant(self):
        for n, r in ((16, 4), (32, 8), (64, 12), (64, 64), (64, -20), (64, 2), (64, 7)):
            T, S = fb.ring_shift(n, r), fb.fermi_sea(n)
            self.assertLess(fb.unitarity_defect(T), TOL)
            self.assertLess(np.linalg.norm(T @ fb.hopping_matrix(n) - fb.hopping_matrix(n) @ T), TOL)
            self.assertLess(abs(np.linalg.det(S.conj().T @ T @ S) - 1), TOL, (n, r))  # Gamma(T_r) fixes Omega_n
            for eps in (1, -1):
                for j in (-1.5, 0.5, 2.5):
                    v = fb.plane_wave(n, fb.wrap_angle(eps * pi / 2 + 2 * pi * j / n))
                    phase = cmath.exp(-2j * pi * j * r / n) * 1j ** (-eps * r % 4)
                    self.assertLess(abs(np.vdot(v, T @ v) - phase), TOL, (n, r, eps, j))
        # 4 | r removes the branch phase; odd r leaves a chirality-dependent one.
        v = [fb.plane_wave(64, fb.wrap_angle(e * pi / 2 + pi / 64)) for e in (1, -1)]
        T = fb.ring_shift(64, 1)
        self.assertGreater(abs(np.vdot(v[0], T @ v[0]) - np.vdot(v[1], T @ v[1])), 1.9)
        self.assertLess(np.linalg.norm(fb.ring_shift(16, 16) + np.eye(16)), TOL)  # a full turn is -1
        self.assertLess(np.linalg.norm(fb.ring_shift(40, 3) - np.linalg.matrix_power(fb.ring_shift(40, 1), 3)), TOL)
        for bad in ((15, 1), (16, 0.5), (16, "1"), (16, None)):
            with self.assertRaises(fb.BankError):
                fb.ring_shift(*bad)

    def test_rescaled_one_particle_eigenvalues_tend_to_eps_j(self):
        # (n/4 pi)(-2 cos(eps pi/2 + 2 pi j/n)) = eps (n/2 pi) sin(2 pi j/n), the values of W25 section 5.
        got = [64 / (4 * pi) * -2 * math.cos(pi / 2 + 2 * pi * j / 64) for j in (-1.5, 0.5, 2.5)]
        for a, b in zip(got, (-1.4946, 0.4998, 2.4750)):
            self.assertAlmostEqual(a, b, places=4)
        for eps in (1, -1):
            errs = [abs(n / (4 * pi) * -2 * math.cos(eps * pi / 2 + 2 * pi * 2.5 / n) - eps * 2.5) for n in (64, 128, 256)]
            self.assertTrue(errs[0] / errs[1] > 3.9 and errs[1] / errs[2] > 3.9)  # O(n^-2)

    def test_branch_plus_one_moves_right_at_unit_angular_speed(self):
        # Schroedinger evolution exp(-i t K_n) of a packet on the branch eps: the centre moves eps n t/(2 pi) sites.
        n, t = 512, 1.0
        w, V = np.linalg.eigh(fb.hopping_matrix(n))
        y = np.arange(n)
        for eps in (1, -1):
            v = np.exp(-((y - n / 2) ** 2) / 800.0) * 1j ** (eps * y % 4)
            v = v / np.linalg.norm(v)
            u = V @ (np.exp(-1j * fb.lattice_time(n, t) * w) * (V.conj().T @ v))
            moved = np.abs(u) ** 2 @ y - np.abs(v) ** 2 @ y
            self.assertLess(abs(moved - eps * n * t / (2 * pi)), 0.01 * n * t / (2 * pi), eps)


@needs_np
class TestOrderedSigns(unittest.TestCase):
    def test_filled_pair_insertion_has_sign_plus_one(self):
        rng = np.random.default_rng(20261214)
        L = 4
        for _ in range(40):
            sites = sorted(rng.choice(4 * L, size=rng.integers(0, 4 * L + 1), replace=False).tolist())
            cols = np.zeros((8 * L, len(sites) + 2 * L))
            for c, s in enumerate(sites):
                cols[8 * (s // 4) + s % 4, c] = 1.0
            for X in range(L):
                cols[8 * X + 4, len(sites) + 2 * X] = cols[8 * X + 5, len(sites) + 2 * X + 1] = 1.0
            rows = sorted(np.nonzero(cols.any(axis=1))[0].tolist())
            amp = fb.wedge_amplitude(cols, rows)  # determinant of a permutation matrix
            self.assertAlmostEqual(amp.real, fb.insertion_sign(sites, L))
            self.assertEqual(fb.insertion_sign(sites, L), 1)

    def test_a_pair_straddling_a_c_slot_has_an_occupation_dependent_sign(self):
        # slots (7, 12) enclose the c-slots 8..11; with one of them occupied the amplitude flips sign.
        def amp(occupied):
            # wedge order: the occupied c-slots first, then the pair (7, 12), as in P xi ^ omega_D
            cols = np.zeros((16, len(occupied) + 2))
            for c, s in enumerate(occupied):
                cols[s, c] = 1.0
            cols[7, -2] = cols[12, -1] = 1.0
            return fb.wedge_amplitude(cols, sorted(np.nonzero(cols.any(axis=1))[0].tolist()))
        self.assertAlmostEqual(amp([]).real, 1.0)
        self.assertAlmostEqual(amp([9]).real, -1.0)

    def test_wedge_and_sign_guards(self):
        with self.assertRaises(fb.BankError):
            fb.wedge_amplitude(np.eye(4)[:, :2], [1, 0])  # rows not increasing
        with self.assertRaises(fb.BankError):
            fb.wedge_amplitude(np.eye(4)[:, :2], [0])  # one row per column
        with self.assertRaises(fb.BankError):
            fb.insertion_sign([16], 4)
        with self.assertRaises(fb.BankError):
            fb.insertion_sign([0], 0)


if __name__ == "__main__":
    unittest.main()
