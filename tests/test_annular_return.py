"""One winding in Rep(S3) and Vec(C3), including actual multiplicity matrices."""
import unittest

import numpy as np

from scripts.crossing_input import PERMS, compose, s3_simples


def returned_columns(z, f, particles, wrong_weights=False):
    """J_z(f) for b the left regular representation, in the returned cut."""
    blocks = []
    for s in particles:
        # Splitting the emitted pair in a real orthonormal basis gives
        # (1_s x f x 1_s*) (e_s^z x 1_s*) (1_z x coev_s).
        weight = .5 if wrong_weights else np.sqrt(s.dim/6)
        action = np.stack([s.rho[g] for g in z.grades])
        block = weight*np.einsum("xpq,gx->pgqx", action, f)
        blocks.append(block.reshape(-1, z.dim))
    return np.vstack(blocks)


def regular_multiplicity(z):
    """ONB of Hom_G(Fz, regular) in the source trace inner product."""
    return [np.stack([z.rho[g][:, j].conj() for g in PERMS])/np.sqrt(6)
            for j in range(z.dim)]


def local_change(simples, wrong_weights=False):
    blocks = []
    for z in simples:
        for arrow in regular_multiplicity(z):
            j = returned_columns(z, arrow, simples[:3], wrong_weights)
            blocks.append(np.sqrt(z.dim)*j)
    return np.column_stack(blocks)


def direct_sum(blocks):
    return np.block([[b if i == j else np.zeros((len(a), len(b)))
                      for j, b in enumerate(blocks)] for i, a in enumerate(blocks)])


class AnnularReturn(unittest.TestCase):
    def test_return_is_local_unitary(self):
        simples = s3_simples()
        w = local_change(simples)
        self.assertEqual(w.shape, (36, 36))
        np.testing.assert_allclose(w.conj().T@w, np.eye(36), atol=1e-12)
        for g in PERMS:
            reg = np.eye(6)[:, [PERMS.index(compose(g, k)) for k in PERMS]]
            on_columns = direct_sum([np.kron(np.eye(z.dim), z.rho[g]) for z in simples])
            on_bond = direct_sum([np.kron(s.rho[g], np.kron(reg, s.rho[g].conj()))
                                  for s in simples[:3]])
            np.testing.assert_allclose(on_bond@w, w@on_columns, atol=1e-12)
        # A normalised but otherwise unweighted cup is still isometric on
        # each physical Hom space. It fails the joint arrow orthogonality.
        bad = local_change(simples, wrong_weights=True)
        self.assertGreater(np.linalg.norm(bad.conj().T@bad-np.eye(36)), .5)

    def test_joint_matrix_actions_with_reversed_order_control(self):
        simples = s3_simples()
        w = local_change(simples)
        rng = np.random.default_rng(116)
        m, n = [[rng.normal(size=(z.dim, z.dim))+1j*rng.normal(size=(z.dim, z.dim))
                 for z in simples] for _ in range(2)]

        def bond(table):
            return w@direct_sum([np.kron(matrix, np.eye(z.dim))
                                 for z, matrix in zip(simples, table)])@w.conj().T

        x, y = bond(m), bond(n)
        self.assertAlmostEqual(np.linalg.norm(x, 2), max(np.linalg.norm(a, 2) for a in m))
        self.assertGreater(np.linalg.norm(x@y-y@x), 1.)
        np.testing.assert_allclose(x@y, bond([a@b for a, b in zip(m, n)]), atol=1e-12)
        for z, matrix in zip(simples, m):
            basis = regular_multiplicity(z)
            for i, f in enumerate(basis):
                g = sum(col*arrow for col, arrow in zip(matrix[:, i], basis))
                np.testing.assert_allclose(x@returned_columns(z, f, simples[:3]),
                                           returned_columns(z, g, simples[:3]), atol=1e-12)

    def test_nonreal_bend(self):
        # Vec(C3), mark of grade one and all three central characters.
        # The left bend evaluates the character on the dual (negative) grade.
        omega = np.exp(2j*np.pi/3)
        w = omega**np.outer(np.arange(3), np.arange(3))/np.sqrt(3)
        np.testing.assert_allclose(w.conj().T@w, np.eye(3), atol=1e-12)
        for j in range(3):
            bend = omega**(-j*np.arange(3))
            emitted = np.ones(3)/np.sqrt(3)
            np.testing.assert_allclose(bend*w[:, j], emitted, atol=1e-12)
            if j:
                self.assertGreater(np.linalg.norm(bend*w[:, j].conj()-emitted), 1.)


if __name__ == "__main__":
    unittest.main()
