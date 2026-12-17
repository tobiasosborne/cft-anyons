"""T27c. Four code cells with the quaternion group in its two-dimensional irrep.

Use literal bosonic bonds and check the global Jordan-Wigner sign separately.
Only the finite gauge model is exercised, not the scaling-limit assertions.
"""
import unittest

from tests.test_equivariant_flux import (
    centraliser, conj_class, find, group, jw_ops, np, seam_shift, second_quantised,
)


@unittest.skipIf(np is None, "NumPy required for the gauge checks")
class FixedGauge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = group("Q8")
        c = jw_ops(2)
        cls.rep = [second_quantised(c, h) for h in cls.g]
        parity = np.diag([1, -1, -1, 1])
        cls.bonds = []
        for link in cls.g:
            hop = sum(link[a, b]*np.kron(c[a].conj().T @ parity, c[b])
                      for a in range(2) for b in range(2))
            cls.bonds.append(-hop-hop.conj().T)

    def test_covariance_at_both_ends(self):
        for i, g in enumerate(self.g):
            for j, link in enumerate(self.g):
                for left, right in ((i, 0), (0, i)):
                    move = np.kron(self.rep[left], self.rep[right])
                    new_link = g @ link if left else link @ g.conj().T
                    np.testing.assert_array_equal(
                        move @ self.bonds[j] @ move.conj().T,
                        self.bonds[find(self.g, new_link)])

    def test_axial_holonomy_and_two_seam_signs(self):
        # Noncommuting prefix, with one final link for every possible flux.
        rng = np.random.default_rng(27)
        parity = np.array([(-1)**i.bit_count() for i in range(256)])
        prefix = [np.eye(2), self.g[1], self.g[1] @ self.g[2], self.g[2]]
        self.assertFalse(np.array_equal(prefix[2], self.g[2] @ self.g[1]))
        local = [self.rep[find(self.g, h)] for h in prefix]

        def apply(v, gate, sites):
            order = sites + tuple(i for i in range(4) if i not in sites)
            data = v.reshape((4,)*4).transpose(order).reshape(len(gate), -1)
            return (gate @ data).reshape((4,)*4).transpose(np.argsort(order)).ravel()

        def gauge(v):
            for i, gate in enumerate(local):
                v = apply(v, gate, (i,))
            return v

        for flux in self.g:
            links = [find(self.g, p.conj().T @ q)
                     for p, q in zip(prefix, prefix[1:] + [flux])]
            for sigma in (1, -1):
                v = (rng.normal(size=256)+1j*rng.normal(size=256))*(parity == sigma)
                image = sum(apply(v, self.bonds[k], (j, (j+1) % 4))
                            for j, k in enumerate(links))
                u = seam_shift(4, -sigma*flux.conj().T)
                # Independent exterior action, using the number of occupied
                # orbitals strictly between the source and destination.
                h = -u-u.conj().T
                v_ax = gauge(v)
                result = np.zeros_like(v)
                for i, j in zip(*np.nonzero(h)):
                    a, b = 1 << (7-int(i)), 1 << (7-int(j))
                    between = max(a, b) - 2*min(a, b)
                    for k in range(256):
                        if k & b and not k & a:
                            sign = (-1)**(k & between).bit_count()
                            result[k ^ a ^ b] += sign*h[i, j]*v_ax[k]
                np.testing.assert_allclose(gauge(image), result, atol=1e-12)

    def test_physical_rank_from_gauss_trace_and_flux_blocks(self):
        # Averaging the gauge trace on the closed ring contracts identical
        # vertex tensors. A link contributes its fixed label count.
        block = np.zeros((8, 8), complex)
        for i, g in enumerate(self.g):
            for j, h in enumerate(self.g):
                fixed = sum(np.array_equal(g @ k, k @ h) for k in self.g)
                block[i, j] = fixed * np.trace(self.rep[i])/8
        self.assertAlmostEqual(np.trace(np.linalg.matrix_power(block, 4)), 304)
        sizes = []
        for i in range(8):
            if i != min(conj_class(self.g, i)):
                continue
            c = centraliser(self.g, i)
            sizes.append(sum(np.trace(self.rep[g])**4 for g in c)/len(c))
        np.testing.assert_allclose(sorted(z.real for z in sizes), [44, 44, 72, 72, 72])


if __name__ == "__main__":
    unittest.main()
