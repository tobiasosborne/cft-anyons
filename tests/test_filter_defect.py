"""Finite checks for L88. The smooth-flow and uniform estimates are analytic."""

import unittest

import numpy as np


class FilterDefect(unittest.TestCase):
    def test_composed_compressions(self):
        rng = np.random.default_rng(20261217)

        def matrix(rows, cols):
            return rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))

        a, b = matrix(9, 9), matrix(9, 9)
        v = np.linalg.qr(matrix(9, 6))[0]
        w = np.linalg.qr(matrix(6, 3))[0]

        def compress(v, a):
            return v.conj().T @ a @ v

        def defect(v, a, b):
            return (compress(v, a.conj().T @ b)
                    - compress(v, a).conj().T @ compress(v, b))

        direct = defect(v @ w, a, b)
        transported = compress(w, defect(v, a, b))
        last = defect(w, compress(v, a), compress(v, b))
        np.testing.assert_allclose(direct, transported + last, atol=1e-12)
        for x in (a, b):
            rejected = (np.eye(9) - v @ v.conj().T) @ x @ v @ w
            np.testing.assert_allclose(compress(w, defect(v, x, x)),
                                       rejected.conj().T @ rejected, atol=1e-12)

    def test_two_point_averages(self):
        for m in (1, 4, 32, 256):
            mix = np.eye(2) + np.array([[-1, 1], [1, -1]]) / (2 * m)
            a = np.array([1., -1.])
            for _ in range(m):
                delta = mix @ a**2 - (mix @ a)**2
                self.assertTrue(np.all((delta >= -1e-14) & (delta <= 2/m + 1e-14)))
                a = mix @ a
            np.testing.assert_allclose(1 - a**2, 1 - (1 - 1/m)**(2*m))

    def test_instantaneous_flux_and_resolved_energy(self):
        for r in (1, 2, 5):
            # Two active coordinates. Products have no frequency above 8r.
            n = 20*r + 1
            q = np.arange(n) * (2*np.pi / n)
            x, y = r*q[:, None], 4*r*q[None, :]
            k = np.rint(n*np.fft.fftfreq(n))
            weight = np.maximum(1 - abs(k)/(2*r), 0)
            kernel = np.outer(weight, weight)
            amplitude = r**(-1/3)

            def filtered(f):
                return np.fft.ifft2(kernel * np.fft.fft2(f)).real

            data = []
            for sign in (-1, 1):
                shear = sign * amplitude * np.cos(x + y)
                u = np.array([shear, -shear/4, amplitude*(np.sin(x) + np.cos(y))])
                resolved = np.array([filtered(a) for a in u])
                powers = abs(np.fft.fft2(u, norm="forward"))**2
                data.append((resolved, u**2, powers))

                flux = np.zeros_like(shear)
                for i in range(3):
                    for j, frequency in enumerate((k[:, None], k[None, :])):
                        grad = np.fft.ifft2(1j*frequency*np.fft.fft2(resolved[i])).real
                        tau = filtered(u[i] * u[j]) - resolved[i]*resolved[j]
                        flux -= grad*tau
                self.assertAlmostEqual(flux.mean(), -sign/16, places=12)
                # Independent check from the material transport in (2).
                w_dot = -r*shear*amplitude*(np.cos(x) + np.sin(y))
                self.assertAlmostEqual(np.mean(resolved[2]*filtered(w_dot)),
                                       -flux.mean(), places=12)

            for left, right in zip(*data):
                np.testing.assert_allclose(left, right, atol=1e-13)


if __name__ == "__main__":
    unittest.main()
