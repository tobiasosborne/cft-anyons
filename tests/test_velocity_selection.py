"""Finite checks for the spatial signs in PR63 and the contact term in PR64."""

from fractions import Fraction
import unittest

import numpy as np


class VelocitySelectionTests(unittest.TestCase):
    def test_signed_columns(self):
        # PR63 §2. Keep positive, negative, staggered and zero eigenvalues.
        n = 16
        nodes = np.sin(np.pi * np.arange(n//2) / n)**2 * (n / np.pi)**2
        for z in (0, 0.5, -0.5, 1, -1):
            with self.subTest(z=z):
                positions = np.arange(1, n)
                hessian = [z**(r-1) + z**(n-r-1) for r in positions]
                measured = np.cos(2*np.pi*np.outer(np.arange(n//2), positions)/n) @ hessian
                if 0 < abs(z) < 1:
                    size = n*n / (4*np.pi**2*z*z)
                    alpha = n*n * (1-z)**2 / (4*np.pi**2*z)
                    expected = size * (1-z**n) * (1-z*z) / (alpha + nodes)
                elif z == 1:
                    expected = 2*n * (nodes == 0)
                else:
                    expected = np.zeros_like(nodes)
                # Independent contact terms of range 1 do not affect differences.
                measured += 3 - 0.2 * nodes
                for m in (3, 5, 7):
                    locations = [0, 1, 2, m]
                    divided = np.zeros_like(nodes)
                    for i in locations:
                        divided[i] = -1 / np.prod([nodes[i]-nodes[j] for j in locations if i != j])
                    self.assertAlmostEqual(divided @ measured, divided @ expected, places=11)
                    self.assertGreaterEqual(divided @ measured, -1e-12)

    def test_dimer_contact(self):
        identity = np.eye(2)
        z = np.diag([1, -1])
        field = z + np.array([[0, 1], [1, 0]])
        internal = np.kron(z, z)
        left = np.kron(field, identity)
        right = np.kron(identity, field)
        energy, vectors = np.linalg.eigh(-internal-left-right)
        delta = 1-energy[0]
        psi = vectors[:, 0]
        weight = np.linalg.norm((right-left) @ psi)**2
        self.assertGreater(weight, 0.0)
        for n in (8, 24):
            for m in (1, 2, 3):
                # Decompose the vacuum output on each cell in its exact eigenbasis.
                phases = np.exp(2j*np.pi*m*np.arange(n)/n)
                excited = np.zeros((n, 3), complex)
                for j, phase in enumerate(phases):
                    for site, matrix in ((j, right+internal/2), ((j+1) % n, left+internal/2)):
                        excited[site] -= n*phase * (vectors[:, 1:].T @ matrix @ psi)
                for order in (1, 3, 5):
                    measured = np.sum(abs(excited)**2 / (n*(energy[1:]-energy[0]))**order)
                    expected = n**3 * np.sin(np.pi*m/n)**2 * weight / (n*delta)**order
                    self.assertAlmostEqual(measured, expected, places=12)

    def test_two_independent_sizes(self):
        # Two different extraction speeds pass either diagonal determinant.
        def data(speed, mass, contact):
            second = 3*mass/8 + 4*contact
            third = mass + 9*contact
            return ((32*third - 72*second)/5, mass/(9*speed**2), mass/(81*speed**4))

        def defect(x, y):
            a, j, q = (left + right for left, right in zip(x, y))
            return a*q - j*j

        first = data(2, Fraction(3), Fraction(2, 5))
        second = data(3, Fraction(4), Fraction(3, 7))
        self.assertEqual(defect(first, first), 0)
        self.assertEqual(defect(second, second), 0)
        self.assertGreater(defect(first, second), 0)
        self.assertEqual(defect(first, data(2, Fraction(1), Fraction(0))), 0)
