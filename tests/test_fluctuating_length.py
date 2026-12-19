"""Small finite tests of the fluctuating-length Ising chain and PR78."""

from itertools import combinations, product
import unittest

import numpy as np


def occupation_hops(n, p, phase):
    """Build the two moves directly on short/long strings, before fermionisation."""
    strings = list(combinations(range(n), p))
    index = {x: j for j, x in enumerate(strings)}
    shift = np.zeros((len(strings), len(strings)), complex)
    hops = np.zeros((n, len(strings), len(strings)), complex)
    for j, x in enumerate(strings):
        rotated = tuple(sorted((i+1) % n for i in x))
        shift[index[rotated], j] = phase**(1 + int(n-1 in x))
        for i in x:
            other = (i+1) % n
            if other in x:
                continue
            y = tuple(sorted(set(x) ^ {i, other}))
            # At the wrap a long cell passes right, then a short one passes left.
            amplitude = phase**2 / phase if i == n-1 else 1
            hops[i, index[y], j] = -amplitude
            hops[i, j, index[y]] = -np.conj(amplitude)
    return np.array(strings), shift, hops


def majoranas(length):
    """Pauli strings for an even list, adding one unused generator for an odd list."""
    dim = 2**((length+1)//2)
    positions = np.arange(dim)
    sign = np.ones(dim)
    out = []
    for j in range((length+1)//2):
        flip = positions ^ (1 << j)
        bit = 1 - 2*((positions >> j) & 1)
        x = np.eye(dim)[:, flip] * sign
        out.extend((x, -1j*x*bit))
        sign *= bit
    return np.array(out[:length])


class FluctuatingLengthTests(unittest.TestCase):
    def test_seam_and_filled_run(self):
        n = 8
        for p, angle in product((3, 4), (0., np.pi, -.71)):
            phase = np.exp(1j*angle)
            strings, shift, hops = occupation_hops(n, p, phase)
            t = np.arange(p) - (p-1)/2 + angle/(2*np.pi)
            plane = np.exp(-2j*np.pi*np.outer(np.arange(n), t)/n)/np.sqrt(n)
            filled = np.linalg.det(plane[strings])
            self.assertAlmostEqual(np.linalg.norm(filled), 1)
            expected = -2*np.sin(np.pi*p/n)*np.cos(angle/n)/np.sin(np.pi/n)
            np.testing.assert_allclose(hops.sum(axis=0) @ filled, expected*filled, atol=1e-12)
            np.testing.assert_allclose(shift @ filled, phase*np.exp(2j*np.pi*t.sum()/n)*filled,
                                       atol=1e-12)
            self.assertAlmostEqual(np.linalg.eigvalsh(hops.sum(axis=0))[0], expected)
            np.testing.assert_allclose(np.linalg.matrix_power(shift, n),
                                       phase**(n+p)*np.eye(len(strings)), atol=1e-12)

    def test_boundary_signs_and_zero_planes(self):
        for length, seam in product((5, 6, 8, 9), (-1, 1)):
            gammas = majoranas(length)
            bonds = [1j * gammas[j] @ gammas[(j+1) % length] for j in range(length)]
            bonds[-1] *= seam
            # Odd length includes an auxiliary generator. Compare on one parity.
            h = -sum(bonds)
            if length % 2:
                even = [j for j in range(len(h)) if j.bit_count() % 2 == 0]
                h = h[np.ix_(even, even)]
            spectrum = np.linalg.eigvalsh(h)
            if length % 2:
                reference = -1/np.tan(np.pi/(2*length))
            elif seam == 1:
                reference = -2/np.tan(np.pi/length)
            else:
                reference = -2/np.sin(np.pi/length)
            self.assertAlmostEqual(spectrum[0], reference)
            expected = 2 if length % 2 == 0 and seam == 1 else 1
            self.assertEqual(np.count_nonzero(np.isclose(spectrum, reference)), expected)

    def test_cell_mode_versus_fine_mode(self):
        n = 8
        p = n//2
        length = n+p
        strings, _, hops = occupation_hops(n, p, 1.)
        t = np.arange(p) - (p-1)/2
        plane = np.exp(-2j*np.pi*np.outer(np.arange(n), t)/n)/np.sqrt(n)
        sea = np.linalg.det(plane[strings])
        phi = np.exp(2j*np.pi*np.arange(n)/n)
        # First orbital harmonic vanishes on the reference sea.
        np.testing.assert_allclose(np.einsum("i,ijk,k->j", phi, hops, sea), 0, atol=1e-12)
        # Each strand has one owner. A nonconstant cell profile is generally
        # different from the same angular profile on the fine circle.
        for j in range(n):
            prefix = (strings < j).sum(axis=1)
            self.assertAlmostEqual(np.dot(abs(sea)**2, j+prefix), length*j/n)
        differences = []
        for x in strings:
            owners = np.repeat(np.arange(n), 1+np.isin(np.arange(n), x).astype(int))
            fine = np.exp(2j*np.pi*np.arange(length)/length)
            differences.append(np.linalg.norm(phi[owners]-fine)**2)
        self.assertGreater(np.dot(abs(sea)**2, differences), 0)
        # The comparison fine harmonic changes the orbital seam.
        angle = -4*np.pi/length
        _, _, moved = occupation_hops(n, p, np.exp(1j*angle))
        cost = np.vdot(sea, ((moved-hops).sum(axis=0)) @ sea)
        self.assertAlmostEqual(cost.real,
                               2*(1-np.cos(angle))/(n*np.sin(np.pi/n)))
        self.assertAlmostEqual(cost.imag, 0)

    def test_noncommuting_gaussian_determinant(self):
        # PR78.1: for two modes the Fock blocks have dimensions 1,2,1.
        a = np.diag([.25, .6])
        c = np.array([[.4, .25j], [-.25j, .7]])
        identity = np.eye(2)

        def density(matrix):
            out = np.zeros((4, 4), complex)
            out[0, 0] = np.linalg.det(identity-matrix)
            out[1:3, 1:3] = matrix - np.linalg.det(matrix)*identity
            out[3, 3] = np.linalg.det(matrix)
            return out

        expected = np.linalg.det((identity-c) @ (identity-c) @ a + c @ c @ (identity-a))
        expected /= np.linalg.det((identity-a) @ a)
        measured = np.trace(density(c) @ density(c) @ np.linalg.inv(density(a)))
        self.assertAlmostEqual(measured, expected)
