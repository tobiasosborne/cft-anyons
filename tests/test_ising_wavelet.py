"""Finite checks of the real (Majorana) form of the W42 bank for the d = sqrt(2) cup chain.

These test F3 in research/ising-wavelet.md. They prove nothing. The cutoff here is
G(x) = f(1+x) / (f(1+x) + f(1-x)) with f(x) = exp(-1/x), which has G(-x) = 1 - G(x)
exactly. The exact statements of F3.1 use only that symmetry and the support of G'.
"""

import unittest
from importlib.util import find_spec


def _G(x):
    import math
    if x <= -1:
        return 0.0
    if x >= 1:
        return 1.0
    f = lambda s: math.exp(-1.0 / s) if s > 0 else 0.0
    return f(1 + x) / (f(1 + x) + f(1 - x))


def majorana_bank(a, b, alpha, sigma=-1, cutoff=_G):
    """Fibre at twist alpha of the real bank O on M = 4b strands, and the coarse positions."""
    import numpy as np
    N, M, D = 4 * a, 4 * b, b - a
    h = a * D / (4 * b)
    sD = (-1) ** (D + 1)
    t = lambda j: np.pi / 2 * cutoff(j / h)
    ph = lambda j: np.pi * sD * cutoff(j / h)
    pw = lambda n, j, y: np.exp(2j * np.pi * j * y / n) / np.sqrt(n)
    y = np.arange(M)
    gM = np.exp(-1j * np.pi * y / 2)
    ci = [i + -(-D * i // a) for i in range(a)]
    cd = [l + (a * l) // D + 1 for l in range(D)]
    cpos = [4 * ci[i] + r for i in range(a) for r in range(4)]

    def coarse_images(al):
        js = al + np.arange(-a - 1, 3 * a + 1)
        js = js[(js > -a + 1e-9) & (js <= 3 * a + 1e-9)]
        out = {}
        for j in js:
            jj, off = (j, 0) if j <= a + 1e-9 else (j - 2 * a, 2 * b)
            out[j] = np.cos(t(jj)) * pw(M, jj - D + off, y) + np.sin(t(jj)) * pw(M, jj + D + off, y)
        return out

    def detail_columns(al):
        qs = al + np.arange(-2 * D - 3, 2 * D + 3)
        qs = qs[(qs >= -D + h - 1e-9) & (qs < D + h - 1e-9)]
        assert len(qs) == 2 * D
        img = {}
        for q in qs:
            if abs(q) <= D - h + 1e-12:
                img[q] = pw(M, q, y)
            else:
                j = q - D
                img[q] = np.exp(1j * ph(j)) * (-np.sin(t(j)) * pw(M, j - D, y) + np.cos(t(j)) * pw(M, j + D, y))
        return {u: gM * sum(np.conj(pw(2 * D, q, u)) * img[q] for q in qs) for u in range(2 * D)}

    O = np.zeros((M, M), complex)
    imgs = coarse_images(alpha)
    for x in range(N):
        v = sum(np.conj(pw(N, j, x)) * imgs[j] for j in imgs)
        O[:, cpos[x]] = np.exp(1j * np.pi * x / 2) * gM * v
    here = detail_columns(alpha)
    there = detail_columns((1 - alpha) % 1 or 1.0)
    for l in range(D):
        for r in range(2):
            u, s = 2 * l + r, 4 * cd[l] + 2 * r
            v, w = here[u], np.conj(there[u])
            O[:, s] = (v + w) / np.sqrt(2)
            O[:, s + 1] = (v - w) / (np.sqrt(2) * 1j * sigma)
    return O, cpos


def vacuum_cov(n, alpha):
    """Covariance Gamma_xy = <i g_x g_y> of the ground state of -sum_x (1 + i g_x g_{x+1})/2."""
    import numpy as np
    A = np.zeros((n, n))
    for x in range(n):
        s = 1 if x < n - 1 else (-1 if alpha == 0.5 else 1)
        A[x, (x + 1) % n] += s
        A[(x + 1) % n, x] -= s
    w, V = np.linalg.eigh(1j * A)
    return (-1j * V @ np.diag(np.sign(w)) @ V.conj().T).real


def input_cov(a, b, cpos):
    import numpy as np
    M = 4 * b
    G = np.zeros((M, M))
    G[np.ix_(cpos, cpos)] = vacuum_cov(4 * a, 0.5)
    rest = sorted(set(range(M)) - set(cpos))
    for k in range(0, len(rest), 2):
        s, u = rest[k], rest[k + 1]
        assert u == s + 1
        G[s, u], G[u, s] = 1.0, -1.0
    return G


SIZES = [(1, 2), (2, 3), (3, 7), (7, 9), (4, 8), (5, 8)]


@unittest.skipUnless(find_spec("numpy"), "NumPy required")
class TestIsingWavelet(unittest.TestCase):
    def test_real_transport_and_determinant(self):
        import numpy as np
        for a, b in SIZES:
            O, cpos = majorana_bank(a, b, 0.5)
            self.assertLess(np.abs(O.imag).max(), 1e-9)
            O = O.real
            np.testing.assert_allclose(O.T @ O, np.eye(4 * b), atol=1e-9)
            np.testing.assert_allclose(O @ input_cov(a, b, cpos) @ O.T, vacuum_cov(4 * b, 0.5), atol=1e-9)
            self.assertAlmostEqual(np.linalg.det(O), 1.0, places=8)

    def test_original_bank_in_the_cup_basis(self):
        from scripts import variable_bank as bank
        import numpy as np
        for a, b in SIZES:
            n, m = 4 * a, 4 * b
            c, filled, vacant = bank.layout(n, m)
            pairs = sorted(filled + vacant)
            K = np.zeros((m, m), complex)
            K[c, c] = np.exp(0.5j * np.pi * np.arange(n))
            K[filled, pairs[::2]] = K[vacant, pairs[::2]] = 1 / np.sqrt(2)
            K[filled, pairs[1::2]] = 1j / np.sqrt(2)
            K[vacant, pairs[1::2]] = -1j / np.sqrt(2)
            phase = np.exp(-0.5j * np.pi * np.arange(m))[:, None]
            for t in (0.25, 0.5, 0.8, 1):
                O, _ = majorana_bank(a, b, t, cutoff=bank._cutoff)
                Q = bank.ring_operator(n, m, t)
                np.testing.assert_allclose(O, phase * Q @ K, atol=1e-11, rtol=0)
            for k in (0, 1):
                ua = (-1.)**(k * np.arange(n)) / np.sqrt(n)
                ub = (-1.)**(k * np.arange(m)) / np.sqrt(m)
                np.testing.assert_allclose(O[:, c] @ ua, ub, atol=1e-11)
            if (a, b) == (5, 8):
                # An offset grid samples the ramp away from its midpoint.
                # Here the balanced phase is wrong for the real completion.
                O, _ = majorana_bank(a, b, 0.1, cutoff=bank._cutoff)
                balanced = bank.ring_operator(n, m, 0.1, balanced=True)
                self.assertGreater(np.linalg.norm(O - phase * balanced @ K), 1.0)

    def test_index_parity(self):
        """Winding of det O over the twist circle: 2 at odd D and 0 at even D, so J(O) is even."""
        import numpy as np
        for a, b in [(1, 2), (2, 3), (3, 7), (7, 9), (5, 8)]:
            ds = [np.linalg.det(majorana_bank(a, b, al)[0]) for al in np.linspace(0.005, 1, 200)]
            ph = np.unwrap(np.angle(ds + [ds[0]]))
            wind = (ph[-1] - ph[0]) / (2 * np.pi)
            self.assertAlmostEqual(wind, 2 * ((b - a) % 2), places=6)
            self.assertAlmostEqual(ds[-1].real, 1.0, places=8)

    def test_branch_routing_and_contraction(self):
        import numpy as np
        for a, b in SIZES:
            n, m = 4*a, 4*b
            u = a / b
            rho = u * (5-u) / (3+u)
            O, retained = majorana_bank(a, b, 0.5)
            offsets = np.arange(a) + 0.5
            labels = np.r_[offsets, n/2-offsets]
            target = np.arange(m//2) + 0.5
            basis = np.exp(2j*np.pi*np.outer(np.arange(n), labels)/n) / np.sqrt(n)
            fine = np.exp(2j*np.pi*np.outer(np.arange(m), target)/m) / np.sqrt(m)
            image = O[:, retained] @ basis
            # A creator stays in the creator plane at either branch.
            self.assertLess(np.linalg.norm(fine.T @ image), 1e-10)
            transform = fine.conj().T @ image
            for col, p in enumerate(np.tile(offsets, 2)):
                occupied = target[np.abs(transform[:, col]) > 1e-10]
                self.assertGreater(len(occupied), 0)
                spread = np.minimum(occupied, m/2-occupied)
                self.assertLessEqual(max(spread)/m, rho*p/n + 1e-12)
                if p <= a - a*(b-a)/(4*b):
                    expected = p if col < a else m/2-p
                    self.assertAlmostEqual(transform[int(expected), col], 1, places=10)

    def test_pair_shift_keeps_cups(self):
        """Shifting the detail strands by two maps the cup covariance to itself."""
        import numpy as np
        a, b = 2, 3
        O, cpos = majorana_bank(a, b, 0.5)
        G = input_cov(a, b, cpos)
        V = sorted(set(range(4 * b)) - set(cpos))
        P = np.eye(4 * b)
        P[:, V] = P[:, V[2:] + V[:2]]
        sign = np.eye(4 * b)
        for v in V[-2:]:
            sign[v, v] = -1.0  # antiperiodic wrap of the stream at alpha = 1/2
        S = P @ sign
        np.testing.assert_allclose(S @ G @ S.T, G, atol=1e-12)

    def test_vacuum_parity_and_overlap_formula(self):
        import numpy as np
        X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1, -1]); I = np.eye(2)

        def kron(ms):
            r = np.array([[1.0]])
            for m in ms:
                r = np.kron(r, m)
            return r
        n = 8
        L = n // 2
        g = [kron([Z] * k + [P] + [I] * (L - k - 1)) for k in range(L) for P in (X, Y)]
        d = 2 ** L

        def spectrum():
            H = np.zeros((d, d), complex)
            for x in range(n):
                s = 1 if x < n - 1 else -1
                H -= (np.eye(d) + 1j * s * g[x] @ g[(x + 1) % n]) / 2
            return np.linalg.eigh(H)
        energies, vectors = spectrum()
        self.assertAlmostEqual(energies[0], -n/2 - 1/np.sin(np.pi/n))
        psi = vectors[:, 0]
        for p in (0.5, 1.5, 2.5, 3.5):
            phase = np.exp(2j*np.pi*p*np.arange(n)/n)
            creator = sum(u*x for u, x in zip(phase, g)) / np.sqrt(2*n)
            self.assertLess(np.linalg.norm(creator.conj().T @ psi), 1e-12)
            vec = creator @ psi
            self.assertAlmostEqual(np.linalg.norm(vec), 1.)
            gaps = energies - energies[0] - 2*np.sin(2*np.pi*p/n)
            self.assertLess(np.linalg.norm(gaps * (vectors.conj().T @ vec)), 1e-11)
        G1 = np.array([[(psi.conj() @ (0.5j * (g[x] @ g[y] - g[y] @ g[x])) @ psi).real for y in range(n)] for x in range(n)])
        np.testing.assert_allclose(G1, vacuum_cov(n, 0.5), atol=1e-12)
        # Pfaffian sign via the dimerised deformation: product state with i g_2k g_2k+1 = +1
        Gd = np.zeros((n, n))
        for k in range(0, n, 2):
            Gd[k, k + 1], Gd[k + 1, k] = 1, -1
        # a Gaussian rotation of the vacuum: compare overlap formula with direct overlap
        rng = np.random.default_rng(1)
        K = rng.normal(size=(n, n)); K = (K - K.T) * 0.1
        Hq = sum(0.25j * K[x, y] * g[x] @ g[y] for x in range(n) for y in range(n))
        w, V = np.linalg.eigh(Hq)
        U = V @ np.diag(np.exp(-1j * w)) @ V.conj().T
        phi = U @ psi
        G2 = np.array([[(phi.conj() @ (0.5j * (g[x] @ g[y] - g[y] @ g[x])) @ phi).real for y in range(n)] for x in range(n)])
        direct = abs(psi.conj() @ phi) ** 2
        formula = 2 ** (-n / 2) * np.sqrt(abs(np.linalg.det(G1 + G2)))
        self.assertAlmostEqual(direct, formula, places=10)
        self.assertGreater(np.linalg.det(Gd + G1), 0)  # same parity as the dimer state
        self.assertLessEqual(1 - direct, np.linalg.norm(G1 - G2)**2 / 8 + 1e-12)

        bonds = [1j * g[x] @ g[(x+1) % n] for x in range(n)]
        bonds[-1] *= -1
        aligned = np.linalg.multi_dot(bonds[::2])
        even = (np.eye(d) + aligned) / 2
        np.testing.assert_allclose(even @ psi, psi, atol=1e-12)
        np.testing.assert_allclose(np.linalg.multi_dot(bonds[1::2]), aligned)
        self.assertGreater(np.linalg.norm(-np.linalg.multi_dot(bonds[1::2]) - aligned), 1)
        P = [(np.eye(d) + s) / 2 for s in bonds]
        for j in range(1, n-2):
            bridge = (np.eye(d) + 1j * g[j-1] @ g[j+2]) / 2
            np.testing.assert_allclose(bridge @ P[j],
                                       2 * P[j] @ P[j-1] @ P[j+1] @ P[j], atol=1e-12)


if __name__ == "__main__":
    unittest.main()
