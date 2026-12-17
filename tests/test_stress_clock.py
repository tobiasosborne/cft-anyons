"""Small controls for R28. No large annular Hamiltonian is simulated."""

import unittest

import numpy as np


def two_paths(n):
    """Two difference-square paths of lengths n and n-1 off the idle entry."""
    delta = n**-2
    rows = np.zeros((2*n - 1, 2*n))
    for j in range(1, 2*n):
        first = j in (1, n+1)
        rows[j-1, j] = 1
        rows[j-1, 0 if first else j-1] = -delta if first else -1
    return rows.T @ rows


class StressClock(unittest.TestCase):
    def test_terminal_angle_and_perturbed_band(self):
        rng = np.random.default_rng(20261217)
        for n in (4, 7, 12):
            # Two internal states. Exclude both components of the final entry.
            c = np.kron(two_paths(n), np.eye(2))
            e, v = np.linalg.eigh(c)
            amplitude = n**-2 / np.sqrt(1 + (2*n - 1)*n**-4)
            self.assertAlmostEqual(e[1], 0, places=12)
            self.assertGreater(e[2], 0)
            high = v[:, 2:].T
            worst = np.linalg.svd(high[:, :-2], compute_uv=False)[-1]
            self.assertAlmostEqual(worst, amplitude, places=12)

            # A perturbation mixing clock and spin. Scale to keep the gap
            # resolvable in double precision, independently of the paper's powers.
            a = rng.normal(size=c.shape) + 1j*rng.normal(size=c.shape)
            w = a + a.conj().T
            beta = e[2]*amplitude/8
            w *= beta / np.linalg.norm(w, 2)
            shifted, basis = np.linalg.eigh(c + w)
            perturbed_high = basis[:, shifted >= e[2]/2].conj().T
            worst = np.linalg.svd(perturbed_high[:, :-2], compute_uv=False)[-1]
            self.assertGreaterEqual(worst, amplitude - 2*beta/e[2])

    def test_short_average_and_raw_derivative(self):
        # A two-level clock with gap n^5 and a spin excitation of energy 2.
        # The sample flips the spin only on the idle letter. In the energy
        # basis the excited output has one low and one high clock component.
        for n in (8, 32, 128, 512):
            delta = n**-2
            clock = np.array([[1., -delta], [delta, 1.]]) / np.hypot(1, delta)
            output = clock.T @ np.diag([1., 0.]) @ clock[:, 0]
            energies = np.array([2, n**5 + 2], dtype=np.int64)
            # Reduce the phase as an integer before converting to float.
            difference = n*np.expm1(2j*np.pi*(energies % n)/n)
            averaged = (difference / (2j*np.pi*energies))*output
            target = np.array([1., 0.])
            self.assertLess(np.linalg.norm(output-target), 2*delta)
            self.assertGreater(np.linalg.norm(energies*output), n**3 / 2)
            self.assertLess(np.linalg.norm(averaged-target), 7/n)
            self.assertLess(np.linalg.norm(2j*np.pi*energies*averaged
                                           - 4j*np.pi*target), 85/n)


if __name__ == "__main__":
    unittest.main()
