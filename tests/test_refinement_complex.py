"""Finite checks for PR108 (research/reconstruction/refinement-complex.md).

These fix signs and conventions and probe the uniform estimates at a few sizes.
They are diagnostics and prove none of the estimates.
"""
import unittest

import numpy as np


def word(terms, cells):
    c = np.zeros((4 * cells, 4 * cells))
    for x, y, value in terms:
        c[x, y] += value
        c[y, x] -= value
    return c


BASE = word([(1, 2, .5), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, .5)], 2)
MASS = word([(0, 1, 1), (2, 3, 1)], 2)
TILT = word([(s, s + 2, 1) for s in range(4)], 2)


def symbol(c, kappa):
    """T(kappa) for the density -(i/2) sum c_xy gamma_x gamma_y."""
    k = len(c) // 4
    blocks = c.reshape(k, 4, k, 4).transpose(0, 2, 1, 3)
    out = np.zeros((4, 4), complex)
    for a in range(k):
        for b in range(k):
            out += blocks[a, b] * np.exp(1j * kappa * (b - a))
    return -2j * out


def mass(c):
    z = (1j * symbol(c, 0) / 2).real
    plus = [z[0, 1] + z[2, 3], z[0, 2] - z[1, 3], z[0, 3] + z[1, 2]]
    minus = [z[0, 1] - z[2, 3], z[0, 2] + z[1, 3], z[0, 3] - z[1, 2]]
    return np.linalg.norm(plus) - np.linalg.norm(minus)


def modes(c, n, seam):
    """Scaled increments by label (p, i). The label (0, 0) is the zero plane."""
    out = {}
    for j in range(n):
        p = j - n // 2 + (1 if seam == 1 else .5)
        e = np.linalg.eigvalsh(symbol(c, 2 * np.pi * p / n))
        out[p, 0], out[p, 1] = (n * e[2], n * e[3])
    return out


def lower(c, n):
    return (sum(modes(c, n, -1).values()) - sum(modes(c, n, 1).values())) / 2


def levels(c, n, seam):
    """Scaled levels by parity, from the mode rule of PR108.1."""
    values = modes(c, n, seam)
    base = lower(c, n) if seam == 1 else 0.
    sign = -1 if seam == 1 and mass(c) < 0 else 1
    out = {1: [base], -1: []}
    for value in values.values():
        out = {s: out[s] + [e + value for e in out[-s]] for s in (1, -1)}
    return {s: np.sort(out[s * sign]) for s in (1, -1)}


def gamma_scaling(y):
    s = np.linspace(-14, 5, 4001)
    u = np.exp(s)
    j = np.arange(1, 4002, 2)[:, None]
    psi = (np.exp(-u - (j * y) ** 2 / (4 * u)) * u).sum(1) * (s[1] - s[0])
    return 2 / np.pi * (psi / j[:, 0] ** 2).sum()


def dispersion(c):
    """beta, w_0 and the tilt a, from the low pair near kappa = 0."""
    k = np.linspace(.05, 1, 12)
    e = np.array([np.linalg.eigvalsh(symbol(c, q))[1:3] for q in k])
    poly = np.polynomial.polynomial
    q = poly.polyfit(np.r_[0, k**2],
                     np.r_[mass(c)**2, ((e[:, 1] - e[:, 0]) / 2)**2], 8)
    roots = poly.polyroots(q)
    beta = np.sqrt(max(0, -roots[np.argmin(abs(roots))].real))
    tilt = poly.polyfit(k**2, e.sum(1) / 2 / k, 6)[0]
    return beta, (abs(mass(c)) / beta if beta > 1e-6 else q[1] ** .5), tilt


class RefinementComplexTests(unittest.TestCase):
    def test_signs_against_exact_matrices(self):
        n, sites = 2, 4
        one, x = np.eye(2), np.array([[0, 1], [1, 0]])
        y, z = np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])

        def place(ops):
            out = np.eye(1)
            for j in range(sites):
                out = np.kron(out, ops.get(j, one))
            return out

        gamma = []
        for j in range(sites):
            string = {l: z for l in range(j)}
            gamma += [place({**string, j: x}), -place({**string, j: y})]
        parity = place({j: z for j in range(sites)})
        for s, t in ((.3, 0), (-.3, 0), (.2, .1), (-.2, .1), (0, .1)):
            c = BASE + s * MASS + t * TILT
            found = {}
            for seam in (1, -1):
                h = np.zeros((16, 16), complex)
                for shift in range(n):
                    for a in range(8):
                        for b in range(8):
                            p, q = a + 4 * shift, b + 4 * shift
                            sign = seam ** (p // 8 + q // 8)
                            h += (-.5j * sign * c[a, b]
                                  * gamma[p % 8] @ gamma[q % 8])
                for par in (1, -1):
                    keep = np.diag(parity).real == par
                    found[seam, par] = np.linalg.eigvalsh(
                        h[np.ix_(keep, keep)])
                    if t == 0:
                        # F6.1 with internal weight 1+s and chi=-seam*par.
                        chi = -seam * par
                        spin = -(1 + s) * sum(
                            place({j: z}) for j in range(sites))
                        spin = spin - sum(place({j: x, j + 1: x})
                                          for j in range(sites - 1))
                        spin = spin - chi * place({0: x, sites - 1: x})
                        np.testing.assert_allclose(
                            np.linalg.eigvalsh(spin[np.ix_(keep, keep)]),
                            found[seam, par], atol=1e-10)
            unit = found[-1, 1][0]
            for seam in (1, -1):
                rule = levels(c, n, seam)
                for par in (1, -1):
                    np.testing.assert_allclose(
                        n * (found[seam, par] - unit), rule[par], atol=1e-9)

    def test_mass_and_splitting_for_both_signs(self):
        rng = np.random.default_rng(3)
        for scale in (.1, -.1):
            extra = rng.normal(size=(8, 8))
            c = BASE + scale * MASS + .02 * (extra - extra.T)
            z = (1j * symbol(c, 0) / 2).real
            self.assertAlmostEqual(
                abs(mass(c)), 2 * np.linalg.svd(z, compute_uv=False)[-1])
            pf = z[0, 1]*z[2, 3] - z[0, 2]*z[1, 3] + z[0, 3]*z[1, 2]
            self.assertEqual(np.sign(mass(c)), np.sign(pf))
            for n in (4, 6):
                r = levels(c, n, 1)
                self.assertAlmostEqual(r[-1][0] - r[1][0], n * mass(c))

    def test_tilt_moves_the_minimum_and_ends_the_splitting(self):
        c = BASE + .1 * MASS + .1 * TILT
        _, w, a = dispersion(c)
        failed = []
        for n in range(8, 400, 8):
            v = modes(c, n, 1)
            zero = v.pop((0, 0))
            if min(v.values()) < zero:
                failed.append(zero)
        self.assertTrue(failed)
        self.assertGreater(failed[0], w**2 / abs(a))
        self.assertLess(failed[0], 2 * np.pi * w**2 / abs(a))

    def test_lower_bottom_finite_size_form(self):
        rng = np.random.default_rng(5)
        for s, t in ((0, 0), (0, .05), (.01, .05), (-.03, .02), (.1, 0)):
            extra = rng.normal(size=(8, 8))
            c = BASE + s * MASS + t * TILT + .003 * (extra - extra.T)
            beta, w, _ = dispersion(c)
            for n in (8, 24, 80):
                error = lower(c, n) - w * gamma_scaling(n * beta)
                self.assertLess(n**2 * abs(error), .5)
        for n in (4, 10):
            self.assertAlmostEqual(
                lower(BASE, n), 2 * n * np.tan(np.pi / (8 * n)))

    def test_odd_bottom_and_level_separation(self):
        for s in (.002, -.002, .02):
            c = BASE + s * MASS + .03 * TILT
            for m, n in ((20, 40), (20, 46), (40, 120)):
                self.assertGreater(min(modes(c, n, -1).values()),
                                   min(modes(c, m, -1).values()))
                if abs(n * mass(c)) < .2:
                    bottoms = [lower(c, m), lower(c, m) + m * abs(mass(c))]
                    v = modes(c, n, 1)
                    zero = v.pop((0, 0))
                    second = lower(c, n) + min(v.values())
                    self.assertGreater(second - max(bottoms), 4.5)
                    self.assertLess(zero, .2)

    def test_transcription_meets_both_comparisons(self):
        rng = np.random.default_rng(7)
        for s, t in ((0, 0), (0, .01), (.002, .002), (-.01, 0), (.3, 0)):
            extra = rng.normal(size=(8, 8))
            c = BASE + s * MASS + t * TILT + 2e-5 * (extra - extra.T)
            for m, n in ((4, 8), (4, 10), (6, 18)):
                # The proof gives an unspecified constant. One is observed here.
                size = abs(n * mass(c)) + 1 / m**2
                for seam in (1, -1):
                    old, new = modes(c, m, seam), modes(c, n, seam)
                    low = lower(c, m) if seam == 1 else 0
                    high = lower(c, n) if seam == 1 else 0
                    a, b = np.array([low]), np.array([high])
                    for key, value in old.items():
                        self.assertGreaterEqual(new[key], value - 1e-9)
                        a = np.r_[a, a + value]
                        b = np.r_[b, b + new[key]]
                    defect = np.max(abs(b - a) / (1 + abs(a))**3)
                    self.assertLess(defect, size)
                    loss = max(0, low - high) / (1 + high)
                    self.assertGreaterEqual(
                        np.min((1 + loss) * (1 + b) - 1 - a), -1e-9)
                    details = [new[k] for k in new if k not in old]
                    self.assertGreater(min(details), .9 * n)

    def test_two_speeds(self):
        t = .1
        c = BASE + t * TILT
        self.assertAlmostEqual(mass(c), 0)
        n = 200
        for p in (.5, 1.5, -2.5):
            q = 2 * np.pi * abs(p) / (4 * n)
            rate = 1 + np.sign(p) * 2 * t * np.cos(q)
            self.assertAlmostEqual(modes(c, n, -1)[p, 0],
                                   4 * n * np.sin(q) * rate)
        self.assertAlmostEqual(lower(c, n), lower(BASE, n), places=7)
        # Pair amplitudes of the second harmonic on the two branches.
        for side in (1, -1):
            k = [2 * np.pi * p / (4 * n) for p in (.5, 1.5)]
            k = k if side == 1 else [np.pi - q for q in k]
            total = 0
            for x in range(8):
                for y in range(8):
                    total += -.5j * c[x, y] * 2 / (4 * n) * (
                        np.exp(-1j * (k[0] * x + k[1] * y))
                        - np.exp(-1j * (k[1] * x + k[0] * y)))
            self.assertAlmostEqual(n * n * abs(total),
                                   np.pi * (1 + side * 2 * t), delta=.01)

    def test_complex_identities(self):
        rng = np.random.default_rng(11)

        def matrix(r, s):
            return rng.normal(size=(r, s)) + 1j * rng.normal(size=(r, s))

        def blocks(r, s):
            x = matrix(2 * r, 2 * s)
            x[:r, s:] = x[r:, :s] = 0
            return x

        def off(x):
            r, s = x.shape[0] // 2, x.shape[1] // 2
            y = x.copy()
            y[:r, :s] = y[r:, s:] = 0
            return y

        adj = lambda x: x.conj().T
        small, big = blocks(2, 2), blocks(5, 5)
        dm, dn = small + adj(small), big + adj(big)
        v = blocks(5, 2)
        v[:5, :2] = np.linalg.qr(v[:5, :2])[0]
        v[5:, 2:] = np.linalg.qr(v[5:, 2:])[0]
        e = dn @ v - v @ dm
        am, an = 1j * (dm @ dm - 2 * dm), 1j * (dn + dn @ dn)

        def first(um, un, w):
            return (un @ v - v @ um + dn @ w - w @ dm,
                    adj(v) @ w + adj(w) @ v, off(w))

        x, j, pi = first(.3 * dm, .3 * dn, an @ v - v @ am)
        np.testing.assert_allclose(x, .3 * e + an @ e - e @ am, atol=1e-9)
        np.testing.assert_allclose(j, 0, atol=1e-9)
        np.testing.assert_allclose(pi, 0, atol=1e-9)
        um, un, w = blocks(2, 2), blocks(5, 5), matrix(10, 4)
        um, un = um + adj(um), un + adj(un)
        x, j, pi = first(um, un, w)
        np.testing.assert_allclose(
            adj(v) @ x - adj(x) @ v - (dm @ j - j @ dm),
            adj(e) @ w - adj(w) @ e, atol=1e-9)
        np.testing.assert_allclose(
            off(x) - dn @ pi + pi @ dm, 0, atol=1e-9)


if __name__ == "__main__":
    unittest.main()
