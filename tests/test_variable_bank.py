"""Finite site-basis checks for W42, with NumPy optional."""
from fractions import Fraction
from importlib.util import find_spec
from itertools import combinations
from math import ceil, pi
import unittest

from scripts import variable_bank as bank
from scripts.fermi_bank import wedge_amplitude

HAVE_NUMPY = find_spec("numpy") is not None
if HAVE_NUMPY:
    import numpy as np

TOL = 1e-10
SIZES = ((4, 8), (8, 12), (12, 20), (12, 36), (60, 64), (4, 80), (88, 156))


def merged_slots(n, m):
    a, d = n // 4, (m - n) // 4
    groups = sorted([(Fraction(i, a), 0) for i in range(a)] +
                    [(Fraction(i, d), 1) for i in range(d)])
    coarse = [4 * c + r for c, (_, stream) in enumerate(groups) if stream == 0 for r in range(4)]
    filled = [4 * c + r for c, (_, stream) in enumerate(groups) if stream == 1 for r in (0, 1)]
    return tuple(coarse), tuple(filled), tuple(site + 2 for site in filled)


def wave(n, j):
    return np.array([np.exp(2j * pi * j * site / n) for site in range(n)]) / np.sqrt(n)


def reference(n, alpha):
    a = n // 4
    return np.column_stack([wave(n, k + alpha) for k in range(-a, a)])


def integral(right):
    # Composite Simpson quadrature, independent of the bank's Gauss rule.
    x = np.linspace(-1, right, 2049)
    with np.errstate(divide="ignore"):
        bump = np.exp(-(1 + x)**-2 - (1 - x)**-2)
    return (right + 1) / 6144 * (bump[0] + bump[-1] + 4 * sum(bump[1:-1:2])
                                 + 2 * sum(bump[2:-1:2]))


def site_bank(n, m, alpha, *, balanced=False):
    """Sum |image><input| in physical coordinates using the half-open W42 window."""
    a, b = n // 4, m // 4
    d = b - a
    h = a * d / (4 * b)
    coarse, *details = merged_slots(n, m)
    result = np.zeros((m, m), dtype=complex)

    def coefficients(j, run):
        if j <= -h:
            return 1, 0, 1
        if j >= h:
            return 0, 1, -1
        g = integral(j / h) / integral(1)
        sign = (-1)**(d + 1)
        if balanced and run == 1:
            sign = -2 - sign
        return np.cos(pi * g / 2), np.sin(pi * g / 2), np.exp(1j * pi * sign * g)

    first = ceil(-d + h - alpha)
    for run in (0, 1):
        for k in range(-a, a):
            j = k + alpha
            c, s, _ = coefficients(j, run)
            image = c * wave(m, j - d + 2 * b * run) + s * wave(m, j + d + 2 * b * run)
            result[:, coarse] += np.outer(image, wave(n, j + 2 * a * run).conj())
        for k in range(first, first + 2 * d):
            q = k + alpha
            image = wave(m, q + 2 * b * run)
            if q > d - h:
                c, s, phase = coefficients(q - d, run)
                image = phase * (c * image - s * wave(m, q - 2 * d + 2 * b * run))
            result[:, details[run]] += np.outer(image, wave(2 * d, q).conj())
    return result


class LayoutAndGuards(unittest.TestCase):
    def test_exact_merge(self):
        for n, m in SIZES + ((4, 4), (8, 16)):
            slots = bank.layout(n, m)
            self.assertEqual(slots, merged_slots(n, m))
            self.assertEqual(sorted(sum(slots, ())), list(range(m)))

    def test_bad_sizes_and_twists_rejected_before_numpy(self):
        for n, m in ((0, 4), (6, 8), (4, 10), (8, 4), (4.5, 8), (True, 8)):
            with self.assertRaises(bank.BankError):
                bank.ring_operator(n, m)
        for alpha in (0, -.2, 1.01, float("nan"), float("inf"), .5j, True, "0.5"):
            with self.assertRaises(bank.BankError):
                bank.symbol(4, 8, alpha)


@unittest.skipUnless(HAVE_NUMPY, "NumPy not installed")
class OrbitalBank(unittest.TestCase):
    def close(self, actual, expected):
        np.testing.assert_allclose(actual, expected, rtol=0, atol=TOL)

    def test_all_columns_and_both_sectors(self):
        for n, m in SIZES:
            a = n // 4
            coarse, filled, vacant = merged_slots(n, m)
            for alpha in (.003, .3, .5, .7, .997, 1):
                with self.subTest(n=n, m=m, alpha=alpha):
                    q = bank.ring_operator(n, m, alpha)
                    self.close(q, site_bank(n, m, alpha))
                    self.close(q.conj().T @ q, np.eye(m))
                    self.close(bank.scaling_isometry(n, m, alpha), q[:, coarse])
                    for detail, offset in ((filled, 0), (vacant, 2 * a)):
                        source = reference(n, alpha) * (-1.)**(np.arange(n)[:, None] * (offset != 0))
                        target = reference(m, alpha) * (-1.)**(np.arange(m)[:, None] * (offset != 0))
                        image = np.column_stack((q[:, coarse] @ source, q[:, detail]))
                        self.close(image @ image.conj().T, target @ target.conj().T)

    def test_stable_waves_with_unit_coefficient(self):
        for n, m in SIZES:
            a, b = n // 4, m // 4
            h = a * (b - a) / (4 * b)
            for alpha in (.003, .5, 1):
                symbol = bank.symbol(n, m, alpha)
                scale = bank.scaling_isometry(n, m, alpha)
                for branch in (-1, 1):
                    for k in range(-a, a):
                        j = k + alpha
                        if abs(j) <= a - h:
                            self.assertEqual(symbol[(branch * b + k) % m, (branch * a + k) % n], 1)
                            self.assertEqual(np.count_nonzero(symbol[:, (branch * a + k) % n]), 1)
                            self.close(scale @ wave(n, branch * a + j), wave(m, branch * b + j))

    def test_common_phase_and_reference_zero_mode(self):
        for n, m in SIZES:
            for alpha in (.5, 1):
                with self.subTest(n=n, m=m, alpha=alpha):
                    self.close(bank.fermi_sea(n, alpha), reference(n, alpha))
                    image = bank.transport(reference(n, alpha), m, alpha)
                    phase = np.linalg.det(reference(m, alpha).conj().T @ image)
                    self.close(phase, bank.reference_phase(n, m))

    def test_phase_and_branch_negative_controls(self):
        n, m = 12, 20  # Even D, where the opposite sign in the R mixing phase fails.
        q = bank.ring_operator(n, m, 1)
        coarse, filled, _ = merged_slots(n, m)
        detail_at_zero = wave(len(filled), len(filled) // 2)
        wrong_phase = q[:, filled] @ (np.eye(len(filled)) - 2 * np.outer(detail_at_zero, detail_at_zero.conj()))
        image = np.column_stack((q[:, coarse] @ reference(n, 1), wrong_phase))
        wrong = np.linalg.det(reference(m, 1).conj().T @ image)
        self.assertGreater(abs(wrong - bank.reference_phase(n, m)), 1.9)
        self.assertGreater(np.linalg.norm(q[:, coarse] @ wave(n, n / 4) - wave(m, -m / 4)), 1.4)

    def test_two_step_reference_and_stable_flip(self):
        # W31 puts the negative-branch creator before the positive-branch annihilator.
        # Removing the last sea orbital contributes (-1)^(n/2-1) = -1.
        def flipped(n, alpha):
            particle = -n / 4 + alpha - 1
            return np.column_stack((-wave(n, particle), reference(n, alpha)[:, :-1]))

        for n, m, fine in ((8, 12, 24), (8, 16, 20)):
            self.assertEqual(bank.reference_phase(n, m) * bank.reference_phase(m, fine),
                             bank.reference_phase(n, fine))
            self.assertEqual(bank.reference_phase(n, fine), (-1j)**((fine - n) // 4))
            for alpha in (.5, 1):
                for orbitals in (reference, flipped):
                    initial = orbitals(n, alpha)
                    direct = bank.transport(initial, fine, alpha)
                    through = bank.transport(bank.transport(initial, m, alpha), fine, alpha)
                    self.close(np.linalg.det(direct.conj().T @ through), 1)
                    self.close(np.linalg.det(orbitals(fine, alpha).conj().T @ through),
                               bank.reference_phase(n, fine))

    def test_vacant_phase_and_physical_winding(self):
        for n, m in ((4, 8), (8, 16), (12, 24), (8, 24)):
            with self.subTest(n=n, m=m):
                coarse, filled, vacant = merged_slots(n, m)
                determinants = np.empty((2, 128), dtype=complex)
                d = (m - n) // 4
                for step in range(1, 129):
                    alpha = step / 128
                    regular = bank.ring_operator(n, m, alpha)
                    balanced = bank.ring_operator(n, m, alpha, balanced=True)
                    self.close(regular[:, coarse + filled], balanced[:, coarse + filled])
                    self.close(balanced.conj().T @ balanced, np.eye(m))
                    determinants[:, step - 1] = np.linalg.det(regular), np.linalg.det(balanced)
                q1 = bank.ring_operator(n, m, 1 / 32)
                q2 = bank.ring_operator(n, m, 1 / 32, balanced=True)
                self.close(q2, site_bank(n, m, 1 / 32, balanced=True))
                if d % 2:
                    self.assertGreater(np.linalg.norm(q1[:, vacant] - q2[:, vacant]), .1)
                else:
                    self.close(q1[:, vacant], q2[:, vacant])
                self.close(np.abs(determinants), 1)
                increments = np.angle(np.roll(determinants, -1, axis=1) * determinants.conj())
                self.assertLess(np.abs(increments).max(), pi / 2)
                self.close(increments.sum(axis=1) / (2 * pi), [2 * (d % 2), 0])

    def test_ordered_wedge_sign_with_interleaved_details(self):
        n, m = 8, 12
        coarse, filled, _ = merged_slots(n, m)
        q = bank.ring_operator(n, m)
        for p in (0, 1, 2, 3):
            for sites in combinations(range(n), p):
                inserted = tuple(coarse[i] for i in sites) + filled
                rows = sorted(inserted)
                self.close(wedge_amplitude(np.eye(m)[:, inserted], rows), 1)
                self.close(bank.transport(np.eye(n)[:, sites], m), q[:, inserted])
                self.close(wedge_amplitude(q[:, inserted], rows), wedge_amplitude(q[:, rows], rows))
        self.close(wedge_amplitude(np.eye(m)[:, (coarse[-1], *filled[::-1])],
                                   sorted((coarse[-1], *filled))), -1)

    def test_equal_sizes_empty_and_bad_orbitals(self):
        self.close(bank.ring_operator(8, 8, .41), np.eye(8))
        self.close(bank.scaling_isometry(8, 8, 1), np.eye(8))
        self.assertEqual(bank.reference_phase(8, 8), 1)
        self.assertEqual(bank.transport(np.empty((8, 0)), 8).shape, (8, 0))
        for bad in (np.zeros(8), np.zeros((8, 2)), np.empty((6, 0)), np.full((8, 1), np.nan)):
            with self.assertRaises(bank.BankError):
                bank.transport(bad, 12)
