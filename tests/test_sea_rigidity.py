"""T29 on eight sites, with the NS seam in every position-space letter.

Compare direct Fock actions with the four-flip contribution and test the
exceptional staggered pairing channel. These are finite checks only.
"""
import itertools
import unittest

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None, "NumPy required for the finite Fock check")
class SeaRigidity(unittest.TestCase):
    n = 8

    def setUp(self):
        n = self.n
        self.k = 2*np.pi*(np.arange(n)+.5)/n
        self.e = -2*np.cos(self.k)
        self.inside = np.flatnonzero(self.e < 0)
        self.outside = np.flatnonzero(self.e > 0)
        self.sea = sum(1 << int(j) for j in self.inside)
        self.omega = np.zeros(2**n, complex)
        self.omega[self.sea] = 1
        self.flips = []
        self.free = np.zeros(2**n)
        for j in range(n):
            lo = np.array([s for s in range(2**n) if not s & (1 << j)])
            hi = lo + (1 << j)
            sign = np.array([(-1)**(int(s) % (1 << j)).bit_count() for s in lo])
            self.flips.append((lo, hi, sign))
            self.free[hi] += self.e[j]
        self.free -= self.free[self.sea]

    def letter(self, x, v, star=False):
        result = np.zeros_like(v)
        for j, (lo, hi, sign) in enumerate(self.flips):
            phase = np.exp(1j*self.k[j]*x)/np.sqrt(self.n)
            if star:
                result[hi] += phase.conjugate()*sign*v[lo]
            else:
                result[lo] += phase*sign*v[hi]
        return result

    def pair(self, v, staggered):
        result = np.zeros_like(v)
        for x in range(self.n):
            weight = (-1)**x if staggered else 1
            result += weight * (
                self.letter(x, self.letter(x+1, v)) +
                self.letter(x+1, self.letter(x, v, True), True))
        return result

    def number(self, x, v):
        return self.letter(x, self.letter(x, v), True)

    def test_quartic_symbol_and_stationarity(self):
        # A = sum_x w_x n_x n_{x+1}. Contractions contribute fewer flips.
        # Compare exactly the four-flip part at three reciprocal momenta.
        n = self.n
        x = np.arange(n)
        for weights in (np.ones(n), (-1.)**x, np.cos(np.pi*x/2+.3)):
            action = sum(w*self.number(j, self.number(j+1, self.omega))
                         for j, w in enumerate(weights))
            energy = 0.
            for inside in itertools.combinations(self.inside, 2):
                k, l = self.k[list(inside)]
                for outside in itertools.combinations(self.outside, 2):
                    p, q = self.k[list(outside)]
                    coeff = np.mean(weights*np.exp(1j*(k+l-p-q)*x))
                    amplitude = (coeff * (np.exp(1j*k)-np.exp(1j*l))
                                 * (np.exp(-1j*p)-np.exp(-1j*q)) / n)
                    state = self.sea ^ sum(1 << int(j) for j in inside+outside)
                    self.assertAlmostEqual(abs(action[state]), abs(amplitude), places=13)
                    energy += self.free[state]*abs(amplitude)**2
            # Lower degrees cannot cancel this contribution to (2).
            self.assertGreater(energy, .01)
            self.assertGreaterEqual(np.vdot(action, self.free*action).real + 1e-12,
                                    energy)

    def test_only_staggered_pairing_keeps_the_sea(self):
        self.assertLess(np.linalg.norm(self.pair(self.omega, True)), 1e-13)
        self.assertGreater(np.linalg.norm(self.pair(self.omega, False)), 1.)

    def test_edge_heat_with_staggered_pairing(self):
        # Two flips at each edge, ordered ++, --, then the four mixed pairs.
        plus, minus = (1, 2), (5, 6)
        pairs = [plus, minus, *itertools.product(plus, minus)]
        indices = [self.sea ^ (1 << i) ^ (1 << j) for i, j in pairs]
        words = np.zeros((2**self.n, 6), complex)
        words[indices, range(6)] = 1
        output = np.column_stack([self.free*v+.23*self.pair(v, True) for v in words.T])
        block = output[indices]
        np.testing.assert_allclose(output, words @ block, atol=1e-13)
        np.testing.assert_allclose(block, block.conj().T, atol=1e-13)
        self.assertGreater(np.linalg.norm(block-np.diag(np.diag(block))), .01)
        energies, modes = np.linalg.eigh(block)
        for s in (.1, 1., 2.):
            diag = abs(modes)**2 @ np.exp(-s*energies)
            self.assertGreaterEqual(sum(diag[2:])**2, 4*diag[0]*diag[1])


if __name__ == "__main__":
    unittest.main()
