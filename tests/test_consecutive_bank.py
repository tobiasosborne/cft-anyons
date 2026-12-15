"""Finite diagnostics for the nested-group and orbital prescriptions of W46."""
from importlib.util import find_spec
from itertools import accumulate
import unittest

from scripts import consecutive_bank as consecutive
from scripts import variable_bank as bank

HAVE_NUMPY = find_spec("numpy") is not None
if HAVE_NUMPY:
    import numpy as np


def group_history(base):
    """Build the layouts by appending groups one at a time."""
    width = base.bit_length() - 1
    order = sorted(range(base), key=lambda i: format(i, f"0{width}b")[::-1])
    cells = [[(i, 0), (i, 1)] for i in range(base)]
    yield tuple(group for cell in cells for group in cell)
    for position in (2, 3):
        for i in order:
            cells[i].append((i, position))
            yield tuple(group for cell in cells for group in cell)


class Layout(unittest.TestCase):
    def test_exact_nesting_and_prefix_bound(self):
        for base in (1, 2, 4, 8, 16, 32, 64):
            previous = set()
            for a, expected in enumerate(group_history(base), 2 * base):
                groups = consecutive.group_layout(4 * base, 4 * a)
                self.assertEqual(groups, expected)
                if previous:
                    self.assertEqual(tuple(g for g in groups if g in previous), old)
                    self.assertEqual(len(set(groups) - previous), 1)
                old, previous = groups, set(groups)
                counts = [sum(group[0] == cell for group in groups) for cell in range(base)]
                for i, size in enumerate(accumulate(counts, initial=0)):
                    self.assertLessEqual(abs(size - a * i // base), i.bit_count())

    def test_guards_without_numpy(self):
        for virtual, n in ((0, 0), (12, 24), (8, 12), (8, 36), (4, 9)):
            with self.assertRaises(bank.BankError):
                consecutive.group_layout(virtual, n)
        for n, m, twist in ((4, 8, 1), (12, 8, 1), (8, 10, 1), (8, 8, 0)):
            with self.assertRaises(bank.BankError):
                consecutive.transport(n, m, (), twist)


@unittest.skipUnless(HAVE_NUMPY, "NumPy not installed")
class OrbitalTransport(unittest.TestCase):
    def close(self, actual, expected):
        np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-10)

    def test_keeps_all_old_slots_and_uses_both_endpoint_charts(self):
        alpha = .37
        for virtual, n, m in ((4, 12, 16), (8, 16, 20), (8, 24, 28), (16, 32, 36)):
            layouts = list(group_history(virtual // 4))
            old, new = layouts[n // 4 - virtual // 2], layouts[m // 4 - virtual // 2]
            undo_expected = np.zeros((m, n + 2))
            for i, group in enumerate(old):
                j = new.index(group)
                undo_expected[4 * j:4 * j + 4, 4 * i:4 * i + 4] = np.eye(4)
            added = new.index(next(group for group in new if group not in old))
            undo_expected[4 * added:4 * added + 2, n:] = np.eye(2)

            source = consecutive.virtual_unitary(virtual, n, alpha)
            target = consecutive.virtual_unitary(virtual, m, alpha)
            self.close(source.conj().T @ source, np.eye(n))
            # The fully occupied source tests all the old one-body columns,
            # including columns of the stream used as vacant by the reference.
            transported = consecutive.transport(n, m, source, alpha)
            self.close(target.conj().T @ transported, undo_expected)

    def test_composition_of_ordered_orbitals_and_wedge_amplitudes(self):
        rng = np.random.default_rng(140)
        for stages in ((16, 20, 24, 28, 32), (12, 16, 20, 32, 36, 44), (8, 12, 16)):
            n, m = stages[0], stages[-1]
            for alpha in (.367, .5, 1):
                for p in (0, 3, n):
                    source, _ = np.linalg.qr(rng.normal(size=(n, p)) + 1j * rng.normal(size=(n, p)))
                    direct = consecutive.transport(n, m, source, alpha)
                    self.close(consecutive.transport(n, n, source, alpha), source)
                    self.close(direct.conj().T @ direct, np.eye(direct.shape[1]))
                    for split in stages[1:-1]:
                        left = consecutive.transport(n, split, source, alpha)
                        via = consecutive.transport(split, m, left, alpha)
                        self.close(via, direct)
                        self.close(np.linalg.det(direct.conj().T @ via), 1)
                    successive = source
                    for a, b in zip(stages, stages[1:]):
                        successive = consecutive.transport(a, b, successive, alpha)
                    self.close(successive, direct)

    def test_reference_and_stable_flip_phases(self):
        def flip(n, alpha, depth=0):
            particle = -n / 4 + alpha - 1 - depth
            hole = n // 2 - 1 - depth
            added = np.exp(2j * np.pi * particle * np.arange(n) / n) / np.sqrt(n)
            # W31 orders the creator on the left. Annihilation contributes (-1)^hole.
            sea = np.delete(bank.fermi_sea(n, alpha), hole, axis=1)
            return np.column_stack(((-1)**hole * added, sea))

        for n, m in ((8, 12), (12, 16), (16, 20), (24, 32), (28, 36), (32, 60), (12, 68)):
            for alpha in (.5, 1):
                for state in (bank.fermi_sea, flip):
                    transported = consecutive.transport(n, m, state(n, alpha), alpha)
                    overlap = np.linalg.det(state(m, alpha).conj().T @ transported)
                    self.close(overlap, (-1j)**((m - n) // 4))
                if n >= 32:  # Stable even at depth 1 on this interval's virtual ring.
                    transported = consecutive.transport(n, m, flip(n, alpha, 1), alpha)
                    overlap = np.linalg.det(flip(m, alpha, 1).conj().T @ transported)
                    self.close(overlap, (-1j)**((m - n) // 4))

    def test_bad_orbitals(self):
        for orbitals in (np.zeros(8), np.zeros((8, 2)), np.empty((12, 0)), np.full((8, 1), np.nan)):
            with self.assertRaises(bank.BankError):
                consecutive.transport(8, 12, orbitals)
