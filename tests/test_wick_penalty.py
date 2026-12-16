"""Finite checks for the branch filters and the positive sum in T15.

Small degrees test identities on actual Fourier grids. The asymptotic
powers in the study follow from its analytic estimates.
"""
import math
import unittest

try:
    import numpy as np
except ImportError:
    np = None


def majority(r, p):
    return sum(math.comb(r, k)*p**k*(1-p)**(r-k) for k in range(r//2+1, r+1))


def weight(n, r, modes):
    return majority(r, np.cos(np.pi*modes/n)**20)


def stencil(n, r):
    theta = 2*np.pi/n
    return np.sin(theta*r)*(4-np.cos(theta*r))/(3*theta)


@unittest.skipIf(np is None, "NumPy required for the finite grids")
class WickPenalty(unittest.TestCase):
    def agree(self, a, b, tol=2e-12):
        np.testing.assert_allclose(a, b, atol=tol, rtol=0)

    def test_quartic_alias_survives_the_broad_filter(self):
        for n in (32, 64, 128, 256):
            r = -n/4 + .5
            # Four distinct Majoranas create at r. A positive mode +2
            # should kill the vacuum, but their frequency wraps to 2.
            self.assertEqual(4*r+n, 2)
            signal = np.exp(2j*np.pi*np.arange(n)*4*r/n)
            self.agree(np.fft.fft(signal)[2]/n, 1)
            p_old = (1 + math.cos(2*math.pi*r/n))/2
            self.assertGreaterEqual(majority(9, p_old)**4, 1/16)
            self.assertLess(float(weight(n, 9, r))**4, 1e-12)

    def test_half_weight_and_stencil_on_both_spin_grids(self):
        r = 5
        for n in (128, 256, 512):
            ns = np.arange(-n//2, n//2) + .5
            per = ns - .5
            left = (weight(n, r, ns)**2)[ns < 0].sum()
            self.agree((weight(n, r, per)**2)[per <= 0].sum()-left, .5)
            self.agree((weight(n, r, per)**2)[per < 0].sum()-left, -.5)
            for modes in (ns, per):
                # Signed real-field stencil adds just two sites of radius.
                coeff = np.fft.fft(weight(n, r, modes)*stencil(n, modes))/n
                self.agree(coeff[10*r+3:-(10*r+2)], 0)

    def test_demodulated_annihilation_and_wrapped_support(self):
        n = 160
        r = 3
        y = np.arange(n)
        for offset in (0., .5):
            for eps in (-1, 1):
                modes = np.arange(-n//2, n//2) + offset
                k = eps*np.pi/2 + eps*2*np.pi*modes/n
                basis = np.exp(1j*y[:, None]*k)/math.sqrt(n)
                filt = (basis*weight(n, r, modes)) @ basis.conj().T
                # Move site zero through a lifted window from either side.
                for site in (-2, 0, n-2, n+1):
                    delta = np.zeros(n, dtype=complex)
                    delta[site % n] = (-1 if offset else 1)**(site//n)
                    sampled = filt @ delta
                    dist = (y-site+n//2) % n - n//2
                    self.agree(sampled[abs(dist) > 10*r], 0)
                    annihilator = math.sqrt(n)*np.exp(-1j*eps*np.pi*site/2)*sampled.conj() @ basis
                    expected = weight(n, r, modes)*np.exp(2j*eps*np.pi*modes*site/n)
                    self.agree(annihilator, expected)

    def test_positive_frequency_sum_is_a_local_commutator_correction(self):
        # A noncommuting Hermitian family, with a nonzero Nyquist mode.
        x = np.array([[0, 1], [1, 0]], dtype=complex)
        z = np.diag([1, -1])
        for n in (8, 12, 16):
            y = np.arange(n)
            t = 2*np.pi*y/n
            js = (np.cos(t)+.5*(-1.)**y)[:, None, None]*x + np.sin(t)[:, None, None]*z
            modes = np.fft.fft(js, axis=0)/n
            direct = (modes[0]@modes[0] + modes[n//2]@modes[n//2])/2
            local = (js @ js).sum(axis=0)/(2*n)
            for m in range(1, n//2):
                direct += modes[-m] @ modes[m]
                local += (modes[-m] @ modes[m] - modes[m] @ modes[-m])/2
            self.agree(direct, local)
            self.assertGreater(np.linalg.eigvalsh(direct).min(), 0)
            self.assertGreater(np.linalg.norm(direct - (js @ js).sum(axis=0)/(2*n)), .5)


if __name__ == "__main__":
    unittest.main()
