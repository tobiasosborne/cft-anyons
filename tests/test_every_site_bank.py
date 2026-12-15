"""Finite integer-size orbital, energy and seam diagnostics for W47–48."""
from importlib.util import find_spec
from math import pi
import unittest

from scripts import consecutive_bank as consecutive
from scripts import every_site_bank as every
from scripts import variable_bank as bank

HAVE_NUMPY = find_spec("numpy") is not None
if HAVE_NUMPY:
    import numpy as np


def wave(n, v):
    return np.exp(2j * pi * v * np.arange(n) / n) / np.sqrt(n)


def shift(n, r, alpha):
    """Twisted site shift u(y) -> u(y-r), independent of the orbital symbol."""
    result = np.zeros((n, n), dtype=complex)
    seam = np.exp(2j * pi * alpha)
    for y in range(n):
        wraps, x = divmod(y - r, n)
        result[y, x] = seam**wraps
    return result


class Layout(unittest.TestCase):
    def test_partial_group_at_end_of_next_cell(self):
        order = (0, 2, 1, 3) * 2
        counts = [2] * 4
        for a, cell in enumerate(order, 8):
            end = 4 * sum(counts[:cell + 1])
            coarse, filled, vacant = every.layout(16, 4 * a)
            for s in (1, 2, 3):
                new = tuple(range(end, end + s))
                lift = lambda slots: tuple(site + s if site >= end else site for site in slots)
                self.assertEqual(every.layout(16, 4 * a + s),
                                 (lift(coarse), lift(filled), tuple(sorted(lift(vacant) + new))))
            counts[cell] += 1

    def test_bad_virtual_ring(self):
        for virtual, n in ((4, 17), (8, 15), (12, 24), (16, 8)):
            with self.assertRaises(bank.BankError):
                every.layout(virtual, n)
        for n, m in ((7, 8), (17, 16), (12, None), (11, 12.5)):
            with self.assertRaises(bank.BankError):
                every.stable_transport(n, m)


@unittest.skipUnless(HAVE_NUMPY, "NumPy not installed")
class IntegerOrbitals(unittest.TestCase):
    def close(self, actual, expected):
        np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-10)

    def test_unitarity_and_exact_fixed_index_routing(self):
        for virtual in (4, 8, 16):
            m = virtual // 4
            for n in range(2 * virtual, 4 * virtual + 1):
                a, s = divmod(n, 4)
                coarse, filled, _ = every.layout(virtual, n)
                for alpha in (.37, .5, 1):
                    q = every.virtual_unitary(virtual, n, alpha)
                    self.close(q.conj().T @ q, np.eye(n))
                    if s == 0:
                        self.close(q, consecutive.virtual_unitary(virtual, n, alpha))
                    for branch in (-1, 1):
                        for k in range(-m, m):
                            j = k + alpha
                            if abs(j) < 3 * m / 4:
                                self.close(q[:, coarse] @ wave(virtual, branch * m + j),
                                           wave(n, branch * a + j))
                    if alpha in (.5, 1):
                        image = np.column_stack((q[:, coarse] @ bank.fermi_sea(virtual, alpha), q[:, filled]))
                        target = every.stable_orbitals(n, alpha)
                        self.close(np.linalg.det(target.conj().T @ image), (-1j)**(a - m))

    def test_successors_and_empty_placeholders_on_stable_words(self):
        for n in range(8, 65):
            base = 1 << ((n // 8).bit_length() - 1)
            _, _, vacant = every.layout(4 * base, n)
            for alpha in (.5, 1):
                for flips in ((), ((-1, -1), (1, -1))):
                    before = every.stable_orbitals(n, alpha, flips=flips)
                    q = every.virtual_unitary(4 * base, n, alpha)
                    self.close(q[:, vacant].conj().T @ before, 0)
                    image = every.stable_successor(n, alpha, flips=flips)
                    target = every.stable_orbitals(n + 1, alpha, flips=flips)
                    self.close(image.conj().T @ image, np.eye(target.shape[1]))
                    self.close(np.linalg.det(target.conj().T @ image), -1j if n % 4 == 3 else 1)

    def test_sampled_balanced_winding(self):
        for virtual, n in ((4, 9), (4, 10), (4, 11), (4, 15), (8, 23), (8, 26)):
            det = [np.linalg.det(every.virtual_unitary(virtual, n, i / 128)) for i in range(1, 129)]
            increments = np.angle(np.roll(det, -1) * np.conj(det))
            self.close(np.abs(det), 1)
            self.assertLess(np.abs(increments).max(), pi / 2)
            self.close(increments.sum() / (2 * pi), 0)

    def test_integer_transport_and_exterior_phase(self):
        # All 16 combinations of endpoint residues, a grid change and
        # a partial group at either end. Compare full orbital columns,
        # since an overlap modulus alone would hide a missing sign.
        sizes = [(12 + s, 24 + t) for s in range(4) for t in range(4)]
        for n, m in sizes + [(9, 9), (13, 15), (18, 19), (27, 38), (31, 65)]:
            for alpha in (bank.NS, bank.R):
                for flips in ((), ((-1, -1), (1, -1))):
                    with self.subTest(n=n, m=m, alpha=alpha, flips=flips):
                        image = every.stable_transport(n, m, alpha, flips=flips)
                        direct = every.stable_orbitals(n, alpha, flips=flips)
                        for k in range(n, m):
                            direct = every._advance(k, direct, alpha)
                        self.close(image, direct)
                        target = every.stable_orbitals(m, alpha, flips=flips)
                        self.close(image.conj().T @ image, np.eye(target.shape[1]))
                        self.close(np.linalg.det(target.conj().T @ image),
                                   (-1j)**(m // 4 - n // 4))

    def test_detuning_removes_ns_zero_modes(self):
        for n in (10, 14, 18, 22):
            step = shift(n, 1, bank.NS)
            energies = np.linalg.eigvalsh(-step - step.conj().T)
            self.assertEqual(np.count_nonzero(abs(energies) < 1e-10), 2)
            shifted = energies + 2 * np.cos(2 * pi * (n // 4) / n)
            self.assertEqual(np.count_nonzero(shifted < 0), 2 * (n // 4))
            self.assertGreater(min(abs(shifted)), 0.1)

    def test_hopping_reference_energies(self):
        for n in range(8, 31):
            a = n // 4
            energies = []
            for alpha in (.5, 1):
                translate = shift(n, 1, alpha)
                hopping = -translate - translate.conj().T + 2 * np.cos(2 * pi * a / n) * np.eye(n)
                occupied = every.stable_orbitals(n, alpha)
                energy = np.trace(occupied.conj().T @ hopping @ occupied)
                energies.append(energy)
                self.close(energy, np.linalg.eigvalsh(hopping)[:2 * a].sum())
            self.close(energies[0], every.ns_energy(n))
            self.close(n / (4 * pi) * (energies[1] - energies[0]), every.ramond_offset(n))

    def test_composite_rotation_cancels_reference_and_branch_phases(self):
        for n in (64, 65, 66, 67, 128, 129, 130, 131):
            a, s = divmod(n, 4)
            r = 4 * (n // 16)
            phi = 2 * pi * r / n
            for alpha in (.5, 1):
                translate = shift(n, r, alpha)
                # k=0 is inside the negative Fermi edge and outside the positive edge.
                for flips in ((), ((-1, 0), (1, 0)), ((-1, -2), (1, 0))):
                    orbitals = every.stable_orbitals(n, alpha, flips=flips)
                    bare = np.linalg.det(orbitals.conj().T @ translate @ orbitals)
                    corrected = bare * every.seam_factor(n, r, alpha, flips=flips)
                    signed_offsets = []
                    for branch, k in flips:
                        occupied = -a < branch * a + k + alpha <= a
                        signed_offsets.append((-1 if occupied else 1) * (k + alpha))
                    expected = np.exp(-1j * phi * sum(signed_offsets))
                    if not flips or s == 0:
                        self.close(corrected, expected)
                    else:
                        # sin(branch*edge + x)/sin(edge) differs from branch
                        # by branch*(cos(x)-1) + cot(edge)*sin(x).
                        x = (2 * pi / n) * np.asarray(signed_offsets)
                        cot_edge = np.tan(pi * s / (2 * n))
                        bound = phi * s / 4 * np.sum(x**2 / 2 + cot_edge * abs(x))
                        self.assertLessEqual(abs(corrected - expected), bound + 1e-10)
                    if alpha == 1 and s and not flips:
                        self.assertGreater(abs(bare - expected), .1)
