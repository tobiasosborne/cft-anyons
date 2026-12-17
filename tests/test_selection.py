"""Finite controls for L89 and A23–A24. No limit is inferred."""

import unittest

import numpy as np
from scipy.linalg import expm


def turn(t):
    """S_X of A24 §1 for ordinary matrices, T in End(C^D x C^D).

    The left half is indexed as its conjugate word, nearest strand first.
    """
    d = round(t.shape[0]**.5)
    return t.reshape(d, d, d, d).transpose(2, 0, 3, 1).reshape(d*d, d*d)


def kron(*factors):
    out = np.eye(1)
    for factor in factors:
        out = np.kron(out, factor)
    return out


class QuarterTurn(unittest.TestCase):
    def test_inverse_and_multiplication_order(self):
        rng = np.random.default_rng(20261217)
        for d in (2, 3):
            one, two = np.eye(d), np.eye(d*d)
            cup = one.reshape(d*d, 1)

            def random():
                return (rng.normal(size=(d*d, d*d))
                        + 1j*rng.normal(size=(d*d, d*d)))

            t, u = random(), random()
            literal = kron(two, cup.T) @ kron(one, t, one) @ kron(cup, two)
            np.testing.assert_allclose(turn(t), literal, atol=1e-12)

            def back(f):
                return kron(cup.T, two) @ kron(one, f, one) @ kron(two, cup)

            np.testing.assert_allclose(back(turn(t)), t, atol=1e-12)
            np.testing.assert_allclose(turn(back(t)), t, atol=1e-12)
            # The quarter turn is not its own inverse.
            self.assertGreater(np.linalg.norm(turn(turn(t)) - t), 1)

            m = kron(one, cup.T, one)
            product = turn(t @ u)
            np.testing.assert_allclose(
                m @ kron(turn(u), turn(t)) @ m.T, product, atol=1e-11)
            self.assertGreater(np.linalg.norm(
                m @ kron(turn(t), turn(u)) @ m.T - product), 1)

    def test_positivity_and_longer_term(self):
        # Two qubit strands per half, each listed from the cut outwards.
        one = np.eye(2)
        z = np.diag([1., -1.])
        cup = one.reshape(4, 1)
        unit = turn(np.eye(16))/4
        np.testing.assert_allclose(unit @ unit, unit, atol=1e-12)
        q = np.eye(16) - unit

        # Centred cup on the two strands next to the cut: left 1 and right 1.
        bond = (cup @ cup.T - np.eye(4)/2).reshape(2, 2, 2, 2)
        # Indices are outputs abcd, then inputs efgh.
        short = np.einsum("aceg,bf,dh->abcdefgh", bond, one, one).reshape(16, 16)
        np.testing.assert_allclose(short, (
            kron(z, one, z, one) + kron([[0, 1], [1, 0]], one, [[0, 1], [1, 0]], one)
            + kron([[0, -1], [1, 0]], one, [[0, -1], [1, 0]], one))/2, atol=1e-12)
        for sign in (1, -1):
            values = np.linalg.eigvalsh(q @ turn(sign*short) @ q)
            if sign > 0:
                self.assertGreater(values[0], -1e-12)
                self.assertGreater(values[-1], .5)
                # Here H = -short, and full turned heat is positive too.
                for time in (.1, 3.):
                    self.assertGreater(np.linalg.eigvalsh(
                        turn(expm(time*short)))[0], -1e-9)
            else:
                self.assertLess(values[0], -.5)

        # Length three, two strands on the left and one on the right.
        # Factors are (left 1, left 2, right 1, right 2).
        long = kron(z, z, z, one)
        turned = turn(long)
        # P2 = 1 on this strip and P1 keeps a cup on strand 2.
        keep = (cup @ cup.T/2).reshape(2, 2, 2, 2)
        p1 = np.einsum("bdfh,ae,cg->abcdefgh", keep, one, one).reshape(16, 16)
        np.testing.assert_allclose(p1 @ p1, p1, atol=1e-12)
        np.testing.assert_allclose(p1 @ unit, unit, atol=1e-12)
        outer = np.eye(16) - p1
        np.testing.assert_allclose(outer @ turned @ outer, 0, atol=1e-12)
        self.assertGreater(np.linalg.norm(outer @ turned @ (p1 - unit)), 1)
        # A single asymmetric term is not Hermitian after the turn.
        # Include its reflected translate before taking eigenvalues.
        pair = turn(long + kron(z, one, z, z))
        np.testing.assert_allclose(pair, turned + turned.T, atol=1e-12)
        for sign in (1, -1):
            self.assertLess(np.linalg.eigvalsh(sign * q @ pair @ q)[0], -.5)


class Multiplicities(unittest.TestCase):
    def test_qubit_corner_on_two_half_e8_cells(self):
        # Ordinary trace on multiplicity and exterior, not a dimension weight.
        rng = np.random.default_rng(20261217)
        discarded = retained = total = 0.
        for copies, outside in ((2, 3), (3, 5), (1, 2)):
            m = copies*outside
            x = rng.normal(size=(m, m)) + 1j*rng.normal(size=(m, m))
            rho = x @ x.conj().T
            reduced = np.trace(rho.reshape(copies, outside, copies, outside),
                               axis1=1, axis2=3)
            weights, basis = np.linalg.eigh(reduced)
            total += np.trace(rho).real
            if copies < 2:
                discarded += weights.sum()
                continue
            discarded += weights[:-2].sum()
            v = basis[:, -2:]
            units = [[kron(np.outer(a, b.conj()), np.eye(outside))
                      for b in v.T] for a in v.T]
            np.testing.assert_allclose(units[0][1] @ units[1][0], units[0][0],
                                       atol=1e-12)
            retained += np.trace(rho @ (units[0][0] + units[1][1])).real
        self.assertAlmostEqual((total-retained)/total, discarded/total)


class TwoLevel(unittest.TestCase):
    beta = 1.

    def root(self, energies):
        weights = np.exp(-self.beta*(energies - energies.min()))
        return np.diag(np.sqrt(weights/weights.sum()))

    def test_consistent_but_escaping_output(self):
        # A23 (1) passes for a flip to a level of energy k, while (2) fails.
        flip = np.array([[0., 1.], [1., 0.]])
        products = [flip @ self.root(np.array([0., k])) for k in (40, 80, 160)]
        for first, later in zip(products, products[1:]):
            self.assertLess(np.linalg.norm(later - first), 1e-8)
        for k, product in zip((40, 80, 160), products):
            for cut in (1, k/2):
                above = np.diag([0., float(k > cut)])
                self.assertAlmostEqual(np.linalg.norm(above @ product), 1)

    def test_common_minimum_keeps_the_sector_gap(self):
        for gap in (1., 40.):
            common = self.root(np.array([0., gap]))**2
            self.assertAlmostEqual(common[1, 1], 1/(1 + np.exp(self.beta*gap)))
            separate = [self.root(np.array([e]))[0, 0]**2 for e in (0., gap)]
            self.assertEqual(separate, [1., 1.])


if __name__ == "__main__":
    unittest.main()
