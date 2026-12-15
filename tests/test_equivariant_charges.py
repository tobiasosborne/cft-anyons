"""Finite checks for lifted charged punctures on Rep(G) exterior-site rings (W59).

Fock spaces use the ordered exterior identification of W50: sites in order,
flavours in order within a site, Jordan-Wigner creation operators.
"""

import itertools
import unittest

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None


TOL = 1e-10


def jw_ops(modes):
    """Annihilators a_k on (C^2)^{modes}, lexicographic Jordan-Wigner order."""
    a = np.array([[0.0, 1.0], [0.0, 0.0]])
    zsign = np.diag([1.0, -1.0])
    eye = np.eye(2)
    ops = []
    for k in range(modes):
        factors = [zsign] * k + [a] + [eye] * (modes - k - 1)
        op = np.array([[1.0]])
        for f in factors:
            op = np.kron(op, f)
        ops.append(op)
    return ops


def occupations(modes):
    return list(itertools.product((0, 1), repeat=modes))


def index(occ):
    return int("".join(map(str, occ)), 2)


def basis_vector(ops, occ):
    """Ordered wedge: creators applied in lexicographic order to the vacuum."""
    dim = 2 ** len(occ)
    v = np.zeros(dim)
    v[0] = 1.0
    for k in reversed(range(len(occ))):
        if occ[k]:
            v = ops[k].T @ v
    return v


def second_quantised(ops, one_body):
    """Gamma(u) for a real orthogonal one-body u, built on ordered wedges."""
    modes = len(ops)
    dim = 2 ** modes
    gamma = np.zeros((dim, dim))
    for occ in occupations(modes):
        v = np.zeros(dim)
        v[0] = 1.0
        for k in reversed(range(modes)):
            if occ[k]:
                creator = sum(one_body[j, k] * ops[j].T for j in range(modes))
                v = creator @ v
        gamma[:, index(occ)] = v
    return gamma


def site_rotation(n, d, lift):
    """Tensor-site rotation 'last cell to front', with z^lift on the moved cell.

    This is U = L_Y^{-1} of A1 for the half-braiding e_B = flip o (1 (x) z_B^a)
    after the computation in W59 section 2: on the ordered tensor basis it is a
    pure permutation of site occupations times (-1)^{a r}, r the moved degree.
    The tensor basis vector of an occupation word is the ordered wedge, so
    the tensor rotation of words is expressed through the wedge basis.
    """
    modes = n * d
    ops = jw_ops(modes)
    dim = 2 ** modes
    rot = np.zeros((dim, dim))
    for occ in occupations(modes):
        cells = [occ[s * d:(s + 1) * d] for s in range(n)]
        new = cells[-1:] + cells[:-1]
        r = sum(cells[-1])
        new_occ = tuple(x for c in new for x in c)
        # Tensor rotation sends w_0 (x) ... (x) w_{n-1} to w_{n-1} (x) w_0 ...
        # and tensor words are identified with ordered wedges, so no sign
        # other than the lift appears in the tensor basis.
        rot[index(new_occ), index(occ)] = (-1) ** (lift * r)
    # Transport from the tensor basis to the Jordan-Wigner basis.
    change = np.column_stack([basis_vector(ops, occ) for occ in occupations(modes)])
    return change @ rot @ change.T, ops


def shift(n, d, antiperiodic):
    modes = n * d
    u = np.zeros((modes, modes))
    for j in range(n):
        for b in range(d):
            target = ((j + 1) % n) * d + b
            u[target, j * d + b] = -1.0 if (antiperiodic and j == n - 1) else 1.0
    return u


def parity(ops):
    number = sum(a.T @ a for a in ops)
    return np.diag((-1.0) ** np.round(np.diag(number)))


@unittest.skipIf(np is None, "NumPy unavailable")
class LiftedSeam(unittest.TestCase):

    def test_lift_gives_antiperiodic_seam_in_both_parities(self):
        for n, d in ((4, 1), (3, 2), (6, 1)):
            ops = jw_ops(n * d)
            gam_ap = second_quantised(ops, shift(n, d, True))
            gam_p = second_quantised(ops, shift(n, d, False))
            par = parity(ops)
            for a in (0, 1):
                proj = (np.eye(len(par)) + (-1) ** a * par) / 2
                lifted, _ = site_rotation(n, d, a)
                plain, _ = site_rotation(n, d, 0)
                self.assertLess(np.abs((lifted - gam_ap) @ proj).max(), TOL)
                if a == 1:
                    # Without the lift the odd sector sees the periodic seam.
                    self.assertLess(np.abs((plain - gam_p) @ proj).max(), TOL)
                    self.assertGreater(np.abs((plain - gam_ap) @ proj).max(), 0.5)

    def test_left_bend_by_contraction(self):
        # A1 first inserts R, then crosses the source with the dual cell,
        # then evaluates the dual on the first output.  Keep the source
        # dimension two so the contraction cannot collapse to a scalar test.
        n, d = 3, 2
        cell, tail = 2 ** d, 2 ** (d * (n - 1))
        rng = np.random.default_rng(59)
        source = 2
        R = np.eye(cell)
        ev = R.conj()
        z_dual = np.diag([(-1)**sum(x) for x in occupations(d)])
        for a in (0, 1):
            f = rng.normal(size=(cell, tail, source))
            crossing = np.einsum("ab,ij->aibj",
                                 np.linalg.matrix_power(z_dual, a), np.eye(source))
            # R(b,k), crossing(a,i,b,j), f(l,t,i), evaluation(a,l).
            left = np.einsum("bk,aibj,lti,al->tkj", R, crossing, f, ev)
            U, _ = site_rotation(n, d, a)
            np.testing.assert_allclose(U @ left.reshape(-1, source),
                                       f.reshape(-1, source), atol=TOL)

    def test_full_turn_is_the_twist(self):
        n, d = 4, 1
        ops = jw_ops(n * d)
        par = parity(ops)
        for a in (0, 1):
            proj = (np.eye(len(par)) + (-1) ** a * par) / 2
            lifted, _ = site_rotation(n, d, a)
            full = np.linalg.matrix_power(lifted, n)
            self.assertLess(np.abs(full @ proj - (-1) ** a * proj).max(), TOL)

    def test_rotated_bonds_give_the_free_hamiltonian(self):
        n, d = 6, 1
        ops = jw_ops(n * d)
        par = parity(ops)
        hop = -(ops[0].T @ ops[1] + ops[1].T @ ops[0])  # bond on cells 0,1
        one = -(shift(n, d, True) + shift(n, d, True).T)
        free = sum(one[j, k] * ops[j].T @ ops[k] for j in range(n) for k in range(n))
        for a in (0, 1):
            proj = (np.eye(len(par)) + (-1) ** a * par) / 2
            u, _ = site_rotation(n, d, a)
            total = sum(np.linalg.matrix_power(u, j) @ hop
                        @ np.linalg.matrix_power(u, j).T for j in range(n))
            self.assertLess(np.abs((total - free) @ proj).max(), TOL)


def scaled_one_body(n, j):
    return n / (4 * np.pi) * 2 * np.sin(2 * np.pi / n * (j + 0.5))


@unittest.skipIf(np is None, "NumPy unavailable")
class ChargedSectorsZ4(unittest.TestCase):
    """G = Z_4, V the generating character, z = 2 acting by -1."""

    def sector_minima(self, n):
        ops = jw_ops(n)
        one = -(shift(n, 1, True) + shift(n, 1, True).T)
        free = sum(one[j, k] * ops[j].T @ ops[k] for j in range(n) for k in range(n))
        number = np.round(np.diag(sum(a.T @ a for a in ops))).astype(int)
        e_vac = np.linalg.eigvalsh(free).min()
        minima = {}
        for c in range(4):
            mask = (number % 4) == ((n // 2 + c) % 4)
            block = free[np.ix_(mask, mask)]
            minima[c] = n / (4 * np.pi) * (np.linalg.eigvalsh(block).min() - e_vac)
        return e_vac, minima

    def test_positivity_and_lowest_weights(self):
        for n in (8,):
            e_vac, minima = self.sector_minima(n)
            self.assertAlmostEqual(e_vac, -2 / np.sin(np.pi / n), places=9)
            for c, value in minima.items():
                self.assertGreaterEqual(value, -TOL)
            # One particle or hole at the Fermi point for odd charge, one each
            # side for charge two; limits 0, 1/2, 1, 1/2.
            e0 = scaled_one_body(n, 0)
            self.assertAlmostEqual(minima[0], 0.0, places=9)
            self.assertAlmostEqual(minima[1], e0, places=9)
            self.assertAlmostEqual(minima[3], e0, places=9)
            self.assertAlmostEqual(minima[2], 2 * e0, places=9)

    def test_odd_retained_words_and_even_details(self):
        # Character of order four. Interleave four filled details after
        # the first slot. Crossing them costs +1 even for an odd suffix.
        small, big = jw_ops(3), jw_ops(7)
        J = np.zeros((128, 8))
        for word in occupations(3):
            new = word[:1] + (1,) * 4 + word[1:]
            J[index(new), index(word)] = 1
            self.assertEqual(1j**sum(word), 1j**sum(new))
        for j, k in enumerate((0, 5, 6)):
            np.testing.assert_array_equal(J @ small[j], big[k] @ J)
            np.testing.assert_array_equal(J @ small[j].T, big[k].T @ J)

    def test_one_body_bounds(self):
        for n in (8, 64, 1024):
            for j in range(n // 4):
                value = scaled_one_body(n, j)
                self.assertLessEqual(value, j + 0.5 + TOL)
                self.assertGreaterEqual(value, 2 / np.pi * (j + 0.5) - TOL)


@unittest.skipIf(np is None, "NumPy unavailable")
class GroupChargeChannels(unittest.TestCase):
    def test_singlet_exchange_and_recoupling(self):
        # The four real Bell matrices give the character channels inside V x V.
        identity = np.eye(2)
        x = np.array([[0, 1], [1, 0]])
        z = np.diag([1, -1])
        j = x @ z
        basis = [identity, x, z, j]
        swap = np.eye(4)[[0, 2, 1, 3]]
        for name, generators, expected in (("D8", (j, z), -1), ("Q8", (1j*z, -j), 1)):
            with self.subTest(group=name):
                channels = {}
                for matrix in basis:
                    vector = matrix.reshape(-1) / np.sqrt(2)
                    signs = []
                    for g in generators:
                        image = np.kron(g, g) @ vector
                        sign = round(np.vdot(vector, image).real)
                        np.testing.assert_allclose(image, sign * vector, atol=TOL)
                        signs.append(sign)
                    channels[tuple(signs)] = matrix
                self.assertEqual(set(channels), set(itertools.product((-1, 1), repeat=2)))
                singlet = channels[1, 1]
                np.testing.assert_allclose(-swap @ singlet.flatten(),
                                           expected * singlet.flatten())
                # Resolve V^3 in both orders. U sends V to character x V.
                order = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
                left, right = [], []
                for key in order:
                    vector = channels[key].reshape(4, 1) / np.sqrt(2)
                    U = channels[key] @ singlet.conj().T
                    left.append(np.kron(vector, identity) @ U)
                    right.append(np.kron(identity, vector) @ U)
                    for g in generators:
                        triple = np.kron(np.kron(g, g), g)
                        for inclusion in (left[-1], right[-1]):
                            np.testing.assert_allclose(triple @ inclusion, inclusion @ g, atol=TOL)
                L, R = np.hstack(left), np.hstack(right)
                F = np.array([[np.trace(l.conj().T @ r) / 2 for r in right] for l in left])
                np.testing.assert_allclose(L.conj().T @ R, np.kron(F, identity), atol=TOL)
                np.testing.assert_allclose(F.conj().T @ F, np.eye(4), atol=TOL)
                np.testing.assert_allclose(abs(F), 0.5, atol=TOL)
                self.assertAlmostEqual(F[0, 0], -expected / 2)


if __name__ == "__main__":
    unittest.main()
