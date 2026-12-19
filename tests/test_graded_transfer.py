"""Small checks of PR80–81. The finite turn examples do not assume criticality."""

from itertools import combinations
import unittest

import numpy as np


def bond():
    """Two distinct odd labels in Vec_(Z2 x Z2), with a complex centred bond."""
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    return sum(np.kron(a, a.conj()) for a in (x + .3*y, .7*y, .9*z))


def ring(weights, charge=0, character=0):
    """First degree equals length mod two. Restrict the second degree to charge."""
    length = len(weights)
    labels = np.array([b for b in range(2**length) if b.bit_count() % 2 == charge])
    indices = {b: i for i, b in enumerate(labels)}
    shift = np.zeros((len(labels), len(labels)))
    for i, b in enumerate(labels):
        wrapped = b % 2
        rotation = (b >> 1) + (wrapped << (length-1))
        shift[indices[rotation], i] = (-1)**(character*wrapped)
    # The character of the first degree would just negate this shift.
    initial = np.kron(bond(), np.eye(2**(length-2)))[np.ix_(labels, labels)]
    heat = np.zeros_like(initial)
    for weight in reversed(weights):
        heat = (shift @ heat @ shift.T) + weight * initial
    return labels, shift, heat


def marked_trace(weights, charge=0, character=0, mark=None):
    labels, _, heat = ring(weights, charge, character)
    values, basis = np.linalg.eigh(heat)
    if mark is None:
        return np.exp(.37*values).sum()
    restriction = mark[np.ix_(labels, labels)]
    diagonal = (basis.conj() * (restriction @ basis)).sum(axis=0).real
    return np.exp(.37*values) @ diagonal


class GradedTransferTests(unittest.TestCase):
    def test_selfdual_phase_and_positive_top(self):
        # PR81.2 uses a reflected cone even for a reducible strand.
        t = bond().reshape(2, 2, 2, 2)
        turned = t.transpose(2, 0, 3, 1).reshape(4, 4)
        cup = np.eye(2).ravel()
        np.testing.assert_allclose(turned @ cup, 0, atol=1e-14)
        self.assertGreater(np.linalg.eigvalsh(turned + np.outer(cup, cup))[0], .1)
        np.testing.assert_allclose(t, t.transpose(3, 2, 1, 0), atol=1e-14)
        self.assertGreater(np.linalg.norm(t.imag), 0)
        labels, shift, heat = ring(np.ones(8))
        values, basis = np.linalg.eigh(heat)
        self.assertGreater(values[-1]-values[-2], .001)
        top = basis[:, -1]
        np.testing.assert_allclose(shift @ top, top, atol=1e-12)
        full = np.zeros(256, complex)
        full[labels] = top
        reverse = [int(f"{j:04b}"[::-1], 2) for j in range(16)]
        matrix = full.reshape(16, 16)[reverse, :].T
        matrix /= np.trace(matrix)
        np.testing.assert_allclose(matrix, matrix.conj().T, atol=1e-12)
        self.assertGreater(np.linalg.eigvalsh(matrix)[0], 1e-8)

    def test_odd_reflection_with_full_mark(self):
        # PR81.3, a seven-strand circle cut into four and three strands.
        c = np.array([1.3, .7, .8, 1.4, .4, .9, 1.2])
        first = c[[0, 1, 2, 3, 2, 1, 0, 6]]
        second = c[[4, 5, 6, 5, 4, 3]]
        vector = np.array([1, 0, 0, 1j])/np.sqrt(2)
        mark = np.outer(vector, vector.conj())
        mirror = mark.reshape(2, 2, 2, 2).transpose(3, 2, 1, 0).reshape(4, 4)
        strip = np.kron(np.kron(np.eye(2), mark), np.eye(2))
        other = np.kron(np.kron(np.eye(2), mirror), np.eye(2))
        double = marked_trace(first, mark=np.kron(strip, other))
        single = marked_trace(first, mark=np.kron(strip, np.eye(16)))
        self.assertLess(double, single)
        for charge in (0, 1):
            for character in (0, 1):
                original = marked_trace(c, charge, character, np.kron(strip, np.eye(8)))
                self.assertLessEqual(original**2, double * marked_trace(second) + 1e-9)

    def test_position_jumps_and_count_determinant(self):
        # PR80.3 checks all Fourier aliases of a short half-filled sea.
        n = 8
        length = 3*n//2
        t = np.arange(n//2)-(n//2-1)/2
        orbitals = np.exp(-2j*np.pi*np.outer(np.arange(n), t)/n)/np.sqrt(n)
        strings = np.array(list(combinations(range(n), n//2)))
        weights = abs(np.linalg.det(orbitals[strings]))**2
        self.assertAlmostEqual(weights.sum(), 1.)
        counts = (strings[:, :, None] < np.arange(n)).sum(axis=1)
        starts = counts + np.arange(n)
        laws = orbitals @ orbitals.conj().T
        for ell in range(-length//2+1, length//2+1):
            theta = 2*np.pi*ell/length
            for width in range(1, n):
                p = np.linalg.eigvalsh(laws[:width, :width])
                char = weights @ np.exp(-1j*theta*counts[:, width])
                expected = np.prod(1-p+p*np.exp(-1j*theta))
                self.assertAlmostEqual(abs(char-expected), 0.)
                var = weights @ (counts[:, width]-width/2)**2
                self.assertLessEqual(abs(char), np.exp(-2*np.sin(theta/2)**2*var)+1e-12)
            for m in (-2, 1, 3):
                phase = np.exp(2j*np.pi*m*np.arange(n)/n)
                owners = (starts[:, :, None] <= np.arange(length)).sum(axis=1)-1
                fourier = phase[owners] @ np.exp(-1j*theta*np.arange(length))/length
                jumps = np.exp(-1j*theta*starts) @ phase
                np.testing.assert_allclose((1-np.exp(-1j*theta))*fourier,
                                           (1-np.exp(-2j*np.pi*m/n))*jumps/length,
                                           atol=1e-12)

    def test_filtered_density_and_staggered_alias(self):
        # PR80.4 compares the two staggerings on arbitrary local coefficients.
        length = 16
        entries = np.sin(np.arange(length)**2)
        fine = -(entries + 2*np.roll(entries, -1) + np.roll(entries, -2))/4
        paired = -entries[1::2] - .5*(entries[::2]+np.roll(entries[::2], -1))
        for m in (-3, -1, 1, 2):
            angle = 2*np.pi*m/length
            phase = np.exp(1j*angle*np.arange(length))
            staggered = phase*(-1.)**np.arange(length)
            self.assertAlmostEqual(abs((phase+staggered) @ fine-phase[::2] @ paired), 0.)
            expected = -(1-np.exp(-1j*angle))**2 * (staggered @ entries)/4
            self.assertAlmostEqual(abs(staggered @ fine-expected), 0.)


if __name__ == "__main__":
    unittest.main()
