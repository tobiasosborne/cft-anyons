"""Finite Gram and trace checks for L33 and the detection test in HJ15."""
from importlib.util import find_spec
from math import exp, sqrt
import unittest

if find_spec("numpy"):
    import numpy as np


def observed_trace(preparations, heat):
    gram = preparations.conj().T@preparations
    q = preparations.conj().T@heat@preparations
    return np.trace(np.linalg.solve(gram, q)).real


def trace_norm(x):
    return sum(np.linalg.svd(x, compute_uv=False))


def toy(length, a, t):
    size = 2**length
    e = np.eye(size)
    v = sqrt(a)*e[1]+sqrt(1-a)*e[size//2]
    vacuum = np.outer(e[0], e[0])
    low = np.outer(v, v)
    return vacuum+exp(-t)*low+exp(-t*length**2)*(e-low-vacuum)


@unittest.skipUnless(find_spec("numpy"), "requires NumPy")
class OneArcHeat(unittest.TestCase):
    def test_equal_spectra_different_visibility(self):
        for length in (4, 6):
            frames = np.eye(2**length)[:, :2]
            for a in (0., .3, 1.):
                t = .7
                heat = toy(length, a, t)
                high = exp(-t*length**2)
                self.assertAlmostEqual(np.trace(heat), 1+exp(-t)+(2**length-2)*high)
                # The two preparations use only the first qubit and need
                # not be orthogonal or normalised.
                probes = frames@np.array([[2, 1j], [-.5, 1]])
                self.assertAlmostEqual(observed_trace(probes, heat), 1+a*exp(-t)+(1-a)*high)
                v = frames[:, 1]
                moment = v@heat@v
                defect = v@toy(length, a, 2*t)@v-moment**2
                self.assertAlmostEqual(defect, a*(1-a)*(exp(-t)-high)**2)

    def test_trace_error_with_off_diagonal_entries(self):
        rng = np.random.default_rng(16)
        for rank in range(1, 10):
            x = rng.normal(size=(11, 6))+1j*rng.normal(size=(11, 6))
            probes = rng.normal(size=(11, rank))+1j*rng.normal(size=(11, rank))
            b = x@x.conj().T
            frame = np.linalg.qr(probes)[0]
            p = frame@frame.conj().T
            kept = observed_trace(probes, b)
            self.assertAlmostEqual(np.trace(p@b@p).real, kept)
            missing = np.trace(b).real-kept
            self.assertLessEqual(trace_norm(b-p@b@p), missing+2*sqrt(missing*kept)+1e-10)

    def test_distinguish_old_stage_heat(self):
        # Every finite ground has a mark at its last qubit. The limit
        # on fixed observables is the all-zero product state.
        for length in (2, 4, 6):
            energies = np.full(2**length, length**2, dtype=float)
            energies[2**(length-1)] = 0.
            heat = np.exp(-energies)
            self.assertEqual(heat[2**(length-1)], 1.)
            self.assertAlmostEqual(heat[0], exp(-length**2))
            self.assertLessEqual(sum(heat)-1, 2**length*exp(-length**2)+1e-13)

    def test_energy_intervals_and_nested_preparations(self):
        rng = np.random.default_rng(216)
        t = 1.25
        h = np.array([0., .4, .4, .8, 1., 1.5, 2., 4., 7.])
        heat = np.diag(np.exp(-t*h))
        raw = rng.normal(size=heat.shape)+1j*rng.normal(size=heat.shape)
        previous = np.zeros_like(h)
        for size in range(1, len(h)+1):
            a = raw[:, :size]
            gram = a.conj().T@a
            q = a.conj().T@heat@a
            values, vectors = np.linalg.eigh(gram)
            invroot = (vectors/np.sqrt(values))@vectors.conj().T
            mu = np.zeros_like(h)
            mu[:size] = np.linalg.eigvalsh(invroot@q@invroot)[::-1]
            deficit = np.trace(heat)-mu.sum()
            self.assertTrue(np.all(mu >= previous-1e-12))
            self.assertTrue(np.all(mu <= np.exp(-t*h)+1e-12))
            self.assertTrue(np.all(np.exp(-t*h) <= mu+deficit+1e-12))
            previous = mu
        np.testing.assert_allclose(-np.log(previous)/t, h, atol=1e-10)

    def test_product_and_charged_columns(self):
        # Only the first four top spaces of HJ8. The columns weighted
        # below are algebraic test vectors, not finite-lattice fields.
        t = 1.25
        gaps = np.repeat([0., 2/3, 10/13, 12/13], [1, 9, 25, 49])
        heat = np.diag(np.exp(-t*gaps))
        frame = np.eye(len(gaps))
        missing = 9*exp(-2*t/3)+25*exp(-10*t/13)+49*exp(-12*t/13)
        self.assertAlmostEqual(observed_trace(frame, heat)-observed_trace(frame[:, :1], heat),
                               missing)


if __name__ == "__main__":
    unittest.main()
