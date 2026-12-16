"""Finite diagnostics for the Fourier conventions and residuals in L45."""
import unittest

import numpy as np
from scipy.linalg import expm


class NetDiffeomorphisms(unittest.TestCase):
    def test_paired_second_harmonic(self):
        # c=8 vacuum ladder. L_{-2}/2 takes |n> to (n+1)|n+1>.
        # Cut on total energy, including the boundary where one more
        # raising operator would leave the window.
        d, phase = 5, .61
        lower = np.diag(np.arange(1, d+1), 1)
        fourier = np.exp(1j*phase)/(2j)  # sin(2 theta + phase)
        left = 2j*(fourier*lower + fourier.conjugate()*lower.T)
        unit = np.eye(d+1)
        full = np.kron(left, unit) + np.kron(unit, left.conj())
        n, m = np.where(np.add.outer(np.arange(d+1), np.arange(d+1)) <= d)
        indices = n*(d+1) + m
        generator = full[np.ix_(indices, indices)]
        np.testing.assert_allclose(generator, -generator.conj().T)

        for s in (.22, -.22):
            trial = expm(s*generator)[:, 0]
            exact = (-np.tanh(s))**(n+m)*np.exp(1j*(m-n)*phase)/np.cosh(s)**2
            # Integrated incoming amplitude from the first rejected grade.
            error = np.sqrt(d+1)*abs(np.tanh(s))**(d+2)
            self.assertLessEqual(np.linalg.norm(trial-exact), error+1e-13)
            self.assertGreater(np.linalg.norm(trial-exact.conj()), .1)

    def test_velocity_variations_in_lift(self):
        # This nonconstant velocity tests the Jacobian in (6). Compare
        # derivatives at fixed final coordinate by differentiating the
        # integrals in the starting coordinate.
        x = 2*np.pi*np.arange(512)/512
        u = .09 + .24*np.sin(2*x) - .08*np.cos(3*x)
        du = .48*np.cos(2*x) + .24*np.sin(3*x)
        h = .07*np.sin(3*x) + .11*np.cos(x)
        dh = .21*np.cos(3*x) - .11*np.sin(x)
        t, eps = .63, 1e-5
        self.assertGreater(min(1+du), .2)
        for k in (-5, -2, 0, 1, 3):
            def coefficient(time, r):
                z = u+r*h
                density = z*(1+time*(du+r*dh))
                return np.mean(density*np.exp(-1j*k*(x+time*z)))

            phase = np.exp(-1j*k*(x+t*u))
            variation = (coefficient(t, eps)-coefficient(t, -eps))/(2*eps)
            self.assertLess(abs(variation-np.mean(h*phase)), 1e-9)
            time_derivative = (coefficient(t+eps, 0)-coefficient(t-eps, 0))/(2*eps)
            self.assertLess(abs(time_derivative+np.mean(u*du*phase)), 1e-9)


if __name__ == "__main__":
    unittest.main()
