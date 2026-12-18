"""Finite checks for L90 to L93. These diagnostics do not enter the proofs."""
from itertools import product
import unittest

import numpy as np

from scripts.crossing_input import PERMS, compose, inverse, s3_simples


def character_matrix(objects):
    """Trace the inverse double exchange in the graded basis of Rep(D(S3))."""
    def entry(z, p):
        trace = sum(z.rho[g][b, b] * p.rho[h][a, a]
                    for b, h in enumerate(z.grades) for a, g in enumerate(p.grades))
        return trace.conjugate() / len(PERMS)

    return np.array([[entry(z, p) for p in objects] for z in objects])


def regular_maps(z, p):
    """Two endpoint maps on every copy of Fz in the active regular object."""
    # Active state indexed by g, input in Fz by b, multiplicity by j.
    vectors = np.array([z.rho[inverse(g)].T for g in PERMS]) / np.sqrt(len(PERMS))
    dims = (p.dim, len(PERMS), p.dim, z.dim, z.dim)
    arrived = np.zeros(dims, complex)
    bent = np.zeros_like(arrived)
    # The moving conjugate applies the inverse grade to the active object.
    for a, h in enumerate(p.grades):
        arrived[a, :, a] = vectors[[PERMS.index(compose(h, g)) for g in PERMS]]
    # The source applies its grade to the probe retained at the mark.
    for b, h in enumerate(z.grades):
        bent[:, :, :, b] = np.einsum("al,gj->aglj", p.rho[h], vectors[:, b])
    return tuple(x.reshape(-1, z.dim) / np.sqrt(p.dim) for x in (arrived, bent))


def path(n, delta, d):
    """One history direction, one orthogonal direction, and a return test."""
    diffs = np.zeros((2*n, 2*n+1))
    diffs[0, 0] = -delta
    diffs[:, 1:] = np.eye(2*n)
    diffs[2:, 1:-2] -= np.eye(2*n-2)
    detector = np.zeros(2*n+1)
    detector[-2:] = [1/d, np.sqrt(1-1/d**2)]
    return diffs.T @ diffs, detector


class OccupiedSelector(unittest.TestCase):
    def test_return_and_reflection_on_the_entire_regular_space(self):
        labels = s3_simples()
        c = character_matrix(labels)
        np.testing.assert_allclose(c @ c.conj().T, np.eye(8), atol=1e-13)
        m = 2
        sine = np.sin(np.pi / (4*m+2))
        for i, z in enumerate(labels):
            arrived, bent = zip(*(regular_maps(z, p) for p in labels))
            start = np.vstack([p.dim * a / 6 for p, a in zip(labels, arrived)])
            complete = np.vstack([start, np.zeros_like(start)])
            outputs = []
            for q, row in zip(labels, c):
                end = np.vstack([w*b for w, b in zip(row, bent)])
                overlap = end.conj().T @ start
                expected = float(q is z) * np.eye(z.dim) / z.dim
                np.testing.assert_allclose(overlap, expected, atol=1e-13)
                x = q.dim * sine
                outputs.append(np.vstack([x*end, np.sqrt(1-x*x)*end]))
            columns = np.hstack(outputs)
            np.testing.assert_allclose(columns.conj().T @ columns,
                                       np.eye(columns.shape[1]), atol=1e-13)
            state = complete.copy()
            for _ in range(m):
                state -= 2 * columns @ (columns.conj().T @ state)
                state = 2 * complete @ (complete.conj().T @ state) - state
            np.testing.assert_allclose(state, outputs[i], atol=1e-13)

    def test_bond_rules_and_moves(self):
        pairs = {"0D", "D0", "ME", "MH", "HM", "DM", "EE", "DD", "EH", "HD"}
        for n in range(3, 7):
            words = {mark + "".join(body) for mark in "0M"
                     for body in product("DEH", repeat=n)}
            legal = {w for w in words if all(a+b in pairs for a, b in zip(w, w[1:]+w[0]))}
            path_words = ["0"+"D"*n] + ["M"+"E"*i+"H"+"D"*(n-i-1) for i in range(n)]
            self.assertEqual(legal, set(path_words))
            for j, word in enumerate(path_words):
                adj = {word.replace(x, y) for x, y in (("0D", "MH"), ("MH", "0D"),
                                                        ("HD", "EH"), ("EH", "HD"))
                       if x in word}
                self.assertEqual(adj, {path_words[i] for i in (j-1, j+1) if 0 <= i <= n})

    def test_selector_gap_and_calibration(self):
        phi = (1 + np.sqrt(5)) / 2
        for n, delta, d in product((3, 8, 15), (1., .17), (1., phi, phi**2, 3.)):
            h, detector = path(n, delta, d)
            g = delta**2 / ((1+d)**2 * (n+1)**2)
            pin = np.outer(detector, detector)
            self.assertGreaterEqual(np.linalg.eigvalsh(h + pin)[0], g)
            levels = np.linalg.eigvalsh(h)
            self.assertAlmostEqual(levels[0], 0.)
            self.assertGreaterEqual(levels[1], g)
            if delta == 1:
                self.assertLessEqual(levels[1], 2-2*np.cos(np.pi/(n+1)) + 1e-13)
            # Calibrate from the two scalar paths before testing the full matrix.
            e = g * delta**2 / ((1+n*delta**2) * d**2) / 5
            entries = []
            for idx in ([0] + list(range(1, 2*n, 2)), list(range(2, 2*n+1, 2))):
                a = h[np.ix_(idx, idx)]
                entries.append(np.linalg.inv(e*np.eye(len(idx))-a)[-1, -1])
            f = entries[0] / d**2 + (1 - 1/d**2) * entries[1]
            self.assertGreater(f, 0.)
            energies, vectors = np.linalg.eigh(h + pin/f)
            np.testing.assert_allclose(energies[0], e, atol=3e-15, rtol=2e-6)
            self.assertGreaterEqual(energies[1], g)
            idle_history = np.r_[1, np.tile([delta, 0], n)] / np.sqrt(1+n*delta**2)
            infidelity = 1 - abs(vectors[:, 0] @ idle_history)**2
            self.assertLessEqual(infidelity, e/g + 1e-13)


if __name__ == "__main__":
    unittest.main()
