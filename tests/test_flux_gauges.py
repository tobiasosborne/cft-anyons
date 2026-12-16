"""Finite tests for W64. Test the phase, including where sea overlap vanishes."""
from itertools import combinations
import unittest

try:
    import numpy as np
except ImportError:
    np = None


def matrix(values):
    """On-site multiplication in site-first order."""
    n, d = values.shape[:2]
    return (np.eye(n)[:, None, :, None] * values[:, :, None, :]).reshape(n*d, n*d)


def phase(values):
    return 1 / np.linalg.det(values[::2]).prod()


def wedge(values, degree):
    q = matrix(values)
    basis = np.array(list(combinations(range(len(q)), degree)), dtype=np.intp)
    minors = q[basis[:, None, :, None], basis[None, :, None, :]]
    return phase(values) * np.linalg.det(minors)


def plane(n, m, shift=0.):
    return np.exp(-2j*np.pi*np.arange(n)*(m+.5+shift)/n) / np.sqrt(n)


def path(g, x):
    """Spectral path from 1 to g. Include -1 at the positive endpoint."""
    eig, vec = np.linalg.eig(g)
    theta = np.angle(eig)
    theta[np.isclose(eig, -1)] = np.pi
    return (vec * np.exp(1j*x[:, None, None]*theta)) @ np.linalg.inv(vec)


def star(g):
    return g.swapaxes(-1, -2).conj()


@unittest.skipIf(np is None, "NumPy required")
class FluxGauges(unittest.TestCase):
    def agree(self, a, b):
        np.testing.assert_allclose(a, b, atol=2e-12, rtol=0)

    def test_winding_phase_on_the_particle_hole_word(self):
        for n in (4, 8, 12, 16, 20):
            first, last = -n//4, n//4 - 1
            modes = list(range(first, last+1))
            old = np.stack([plane(n, m) for m in modes], axis=1)
            for direction in (1, -1):
                u = np.exp(2j*np.pi*direction*np.arange(n)/n)[:, None, None]
                rotated = matrix(u) @ old
                self.agree(np.linalg.det(old.conj().T @ rotated), 0)
                removed = last if direction == 1 else first
                added = first-1 if direction == 1 else last+1
                # Create on the left after removing at the original position.
                word = [added] + [m for m in modes if m != removed]
                target = np.stack([plane(n, m) for m in word], axis=1)
                raw = (-1)**modes.index(removed) * np.linalg.det(target.conj().T @ rotated)
                self.agree(raw, -1)
                self.agree(phase(u) * raw, 1)

    def test_shifted_seas_and_constant_conjugation(self):
        n = 8
        angles = np.array([.5, -.25])
        x = np.arange(n) / n
        b = np.array([np.diag(np.exp(-2j*np.pi*t*angles)) for t in x])
        k = np.array([[1, 1j], [1j, 1]]) / np.sqrt(2)
        def sea(shifts, flavour):
            return np.stack([np.kron(plane(n, m, a), flavour[:, j])
                             for j, a in enumerate(shifts) for m in range(-n//4, n//4)], axis=1)
        old = sea([0., 0.], np.eye(2))
        twisted = sea(angles, np.eye(2))
        self.agree(matrix(b) @ old, twisted)
        self.agree(matrix(k @ b @ star(k)) @ sea([0., 0.], k), sea(angles, k))
        self.agree(phase(k @ b @ star(k)), phase(b))
        self.agree(phase(np.tile(k, (n, 1, 1))) * np.linalg.det(old.conj().T @ np.kron(np.eye(n), k) @ old), 1)
        # Its last occupied mode in the periodic flavour is at +pi/2.
        self.agree(twisted[::2, n//2-1], np.exp(-.5j*np.pi*np.arange(n))/np.sqrt(n))

    def test_flux_product_with_noncommuting_seams(self):
        # The four sites sample two constant ends and the interior of a step.
        x = np.array([0., .17, .64, 1.])
        i = np.diag([1j, -1j])
        j = np.array([[0, 1], [-1, 0]], dtype=complex)
        k = i @ j
        def loop(s, t):
            return path(s, x) @ path(t, x) @ star(path(s @ t, x))
        picked = ((i, j, i), (j, i, k), (k, j, j), (i, i, i))
        wrong = 0.
        for s, t, r in picked:
            a, b = loop(s, t), loop(s @ t, r)
            c, d = loop(t, r), loop(s, t @ r)
            for l in (a, b, c, d):
                self.agree(l[0], np.eye(2))
                self.agree(l[-1], np.eye(2))
            for degree in (0, 1, 2):
                U = wedge(path(s, x), degree)
                A, B, C, D = (wedge(q, degree) for q in (a, b, c, d))
                self.agree(A @ B, U @ C @ star(U) @ D)
                self.agree(star(A), wedge(star(a), degree))
                self.agree(A @ B, wedge(a @ b, degree))
                wrong = max(wrong, np.linalg.norm(A @ B - C @ D))
        self.assertGreater(wrong, 1.)  # Omitting the path action really changes the product.

    def test_normal_order_scalar_and_crossings(self):
        for n in (8, 12, 16, 24):
            x = np.arange(n) / n
            occupied = np.arange(-n//4, n//4)
            sea = np.stack([plane(n, m) for m in occupied], axis=1)
            for ell in (0, 1, -3, n//2, n+1):
                wave = np.exp(2j*np.pi*ell*x)
                scalar = np.trace(sea.conj().T @ (wave[:, None] * sea)) - wave[::2].sum()
                self.agree(scalar, -n/2 if ell % n == n//2 else 0)
                allm = np.arange(-n//2, n//2)
                basis = np.stack([plane(n, m) for m in allm], axis=1)
                shift = basis.conj().T @ (wave[:, None] * basis)
                occ = np.isin(allm, occupied)
                cross = shift[occ[:, None] != occ]
                self.agree(np.vdot(cross, cross), 2*min(ell % n, -ell % n))


if __name__ == "__main__":
    unittest.main()
