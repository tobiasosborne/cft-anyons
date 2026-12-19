"""Small algebra and spin checks of PR72, independent of the Haagerup gap."""

from itertools import combinations
import unittest

import numpy as np


class ChannelTransportTests(unittest.TestCase):
    def test_noncommuting_positive_parts_with_kernel(self):
        # The positive pieces need not be spectral projections of their sum.
        vectors = np.array([[1, 0, 0], [1, 1j, 0], [0, 2, 0]], dtype=complex)
        pieces = np.array([np.outer(x, x.conj()) for x in vectors])
        total = pieces.sum(axis=0)
        eig, basis = np.linalg.eigh(total)
        root = (basis * np.sqrt(eig)) @ basis.conj().T
        inverse = np.linalg.pinv(root)
        twisted = np.einsum("i,ijk->jk", np.exp(1j*np.array([0.3, -1.7, 0.9])), pieces)
        contraction = inverse @ twisted @ inverse
        np.testing.assert_allclose(root @ contraction @ root, twisted, atol=1e-12)
        self.assertLessEqual(np.linalg.norm(contraction, 2), 1+1e-12)

    def test_fine_current_and_winding(self):
        # Scalar positive turned channels, fixed Q=0 sector of eight strands.
        size = 8
        cells = size//2
        words = [frozenset(x) for x in combinations(range(size), cells)]
        index = {x: j for j, x in enumerate(words)}
        hops = np.zeros((size, len(words), len(words)))
        diagonal = []
        for j, x in enumerate(words):
            signs = [1 if i in x else -1 for i in range(size)]
            diagonal.append(-sum(signs[i-1]*signs[i] for i in range(size))/4)
            for i in range(size):
                right = (i+1) % size
                if i not in x and right in x:
                    hops[i, index[(x-{right}) | {i}], j] = 1

        def heat_sum(angles):
            plus = np.einsum("i,ijk->jk", .4*np.exp(1j*angles[0]) + .6*np.exp(1j*angles[1]), hops)
            return np.diag(diagonal) + plus + plus.conj().T

        zeros = np.zeros((2, size))
        unmarked = heat_sum(zeros)
        energies, vectors = np.linalg.eigh(-unmarked)
        vacuum = vectors[:, 0]
        scaled = cells * (energies-energies[0])
        excited = vectors[:, 1:]
        hop = hops[0] + hops[0].T
        mean = (vacuum @ hop @ vacuum).real
        currents = 1j*(hops-hops.transpose(0, 2, 1))
        for m in (0, 1, 2, 4):
            phase = np.exp(2j*np.pi*m*np.arange(size)/size)
            current = np.einsum("i,ijk->jk", phase, currents)
            coeff = excited.conj().T @ current @ vacuum
            weight = np.sum(abs(coeff)**2/scaled[1:])
            if m:
                self.assertAlmostEqual(weight, mean, places=11)
            else:
                self.assertLessEqual(weight, mean+1e-12)
                high = (scaled[1:] > 4)
                correction = excited @ (high*coeff/(2*scaled[1:]))
        self.assertAlmostEqual(abs(np.vdot(vacuum, correction)), 0, places=12)
        angles = np.arange(2*size).reshape(2, size)/7
        moved = np.linalg.eigvalsh(-heat_sum(angles))
        for beta in (.25, 1., 4.):
            self.assertLessEqual(np.exp(-beta*moved).sum(), np.exp(-beta*energies).sum()+1e-10)
        ramp = np.exp(2j*np.pi*np.array([sum(x) for x in words])/size)
        wound = heat_sum(zeros+2*np.pi/size)
        np.testing.assert_allclose(wound, ramp.conj()[:, None]*unmarked*ramp[None, :], atol=1e-12)
        trial = ramp*(vacuum+2*np.pi*correction)
        self.assertAlmostEqual(abs(np.vdot(vacuum, trial)), 0, places=11)
