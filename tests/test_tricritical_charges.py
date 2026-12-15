"""Diagnostics for the charged positive-mode highest spaces (T9).

Exact residue arithmetic for Lemma 2 and Proposition 4, and a small Fock
kernel computation for the multiplicities quoted in the study, section 5.
"""

import itertools
import unittest
from fractions import Fraction as Fr

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None

KAC = [Fr(0), Fr(1, 10), Fr(3, 5), Fr(3, 2), Fr(7, 16), Fr(3, 80)]


def casimir(j3, jc, qz, qw):
    return j3 * (j3 + 1) / 5 + jc * (jc + 1) / 4 + Fr(qz * qz, 8) + Fr(qw * qw, 4)


def residue_weight(j3, jc, qz, qw):
    target = (Fr(qz + qw, 2) - casimir(j3, jc, qz, qw)) % 1
    hits = [h for h in KAC if h % 1 == target]
    return hits[0] if hits else None


def spins(a, b):
    out, j = [], abs(a - b)
    while j <= a + b:
        out.append(j)
        j += 1
    return out


class ResidueArithmetic(unittest.TestCase):
    def test_kac_list_distinct_mod_one(self):
        self.assertEqual(len({h % 1 for h in KAC}), 6)
        self.assertEqual(sorted(KAC), sorted({Fr((5 * p - 4 * q) ** 2 - 1, 80)
                         for p in range(1, 4) for q in range(1, 5)}))

    def test_single_fermion(self):
        self.assertEqual(casimir(Fr(1, 2), Fr(1, 2), 1, 0), Fr(37, 80))
        self.assertEqual(Fr(1, 2) - casimir(Fr(1, 2), Fr(1, 2), 1, 0), Fr(3, 80))
        self.assertEqual(residue_weight(Fr(1, 2), Fr(1, 2), -1, 0), Fr(3, 80))

    def test_bottom_table(self):
        four = {0: [(0, 0)], 1: [(Fr(1, 2), Fr(1, 2))], 2: [(1, 0), (0, 1)],
                3: [(Fr(1, 2), Fr(1, 2))]}
        seen = {}
        for qz in range(-9, 10):
            k, r = divmod(abs(qz), 4)
            dz = 2 * k * k + r * (k + Fr(1, 2))
            for qw in range(-5, 6):
                kw, e = divmod(abs(qw), 2)
                dw = kw * kw + e * (kw + Fr(1, 2))
                for (s4, jc) in four[r]:
                    for j3 in spins(Fr(s4), Fr(e, 2)):
                        h = dz + dw - casimir(j3, Fr(jc), qz, qw)
                        self.assertIn(h, KAC)
                        self.assertEqual(h, residue_weight(j3, Fr(jc), qz, qw))
                        seen.setdefault(h, set()).add((qz, qw))
        self.assertEqual(set(seen), set(KAC) - {Fr(3, 2)})
        for h in seen:
            self.assertGreater(len(seen[h]), 10)

    def test_neutral_sectors_exclude_sigma_weights(self):
        for j3 in range(0, 8):
            for jc in range(0, 8):
                h = residue_weight(Fr(j3), Fr(jc), 0, 0)
                self.assertNotIn(h, (Fr(3, 80), Fr(7, 16)))


@unittest.skipIf(np is None, "numpy required")
class FockKernel(unittest.TestCase):
    """Floating-point kernel of positive modes for D <= 2 (flips at |t| <= 3/2)."""

    @classmethod
    def setUpClass(cls):
        lv = [Fr(-3, 2), Fr(-1, 2), Fr(1, 2), Fr(3, 2)]
        cls.modes = [(t, i) for t in lv for i in range(6)]
        cls.idx = {m: k for k, m in enumerate(cls.modes)}
        cls.neg = [k for k, (t, _) in enumerate(cls.modes) if t < 0]
        cls.pos = [k for k, (t, _) in enumerate(cls.modes) if t > 0]
        s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]),
             np.array([[1, 0], [0, -1]])]
        T = [x / np.sqrt(2) for x in s]

        def emb(b4, b2=None):
            a = np.zeros((6, 6), complex)
            a[:4, :4] = b4
            if b2 is not None:
                a[4:, 4:] = b2
            return a
        cls.X = [emb(np.kron(t, np.eye(2)), t) for t in T]
        cls.Y = [emb(np.kron(np.eye(2), t)) for t in T]
        Z = emb(np.eye(4))
        W = np.zeros((6, 6), complex)
        W[4:, 4:] = np.eye(2)
        cls.dirs = cls.X + cls.Y + [Z, W]

    def states(self, D, qz, qw):
        sea, out = frozenset(self.neg), []
        for nh in range(5):
            for H in itertools.combinations(self.neg, nh):
                dh = sum(-self.modes[k][0] for k in H)
                if dh > D:
                    continue
                for npart in range(5):
                    for P in itertools.combinations(self.pos, npart):
                        if dh + sum(self.modes[k][0] for k in P) != D:
                            continue
                        q = [0, 0]
                        for k in P:
                            q[self.modes[k][1] >= 4] += 1
                        for k in H:
                            q[self.modes[k][1] >= 4] -= 1
                        if q == [qz, qw]:
                            out.append((sea - set(H)) | set(P))
        return out

    def op(self, A, m, src, tgt):
        ti = {S: k for k, S in enumerate(tgt)}
        M = np.zeros((len(tgt), len(src)), complex)
        for c, S in enumerate(src):
            for (t, i) in self.modes:
                if (t - m, 0) not in self.idx:
                    continue
                for j in range(6):
                    if A[i, j] == 0:
                        continue
                    p, q = self.idx[(t - m, i)], self.idx[(t, j)]
                    if q not in S:
                        continue
                    sg = sum(1 for k in S if k < q)
                    S2 = S - {q}
                    if p in S2:
                        continue
                    sg += sum(1 for k in S2 if k < p)
                    S3 = frozenset(S2 | {p})
                    if S3 in ti:
                        M[ti[S3], c] += A[i, j] * (-1) ** sg
        return M

    def isotypic(self, D, qz, qw):
        src = [frozenset(S) for S in self.states(D, qz, qw)]
        rows = []
        for m in range(1, int(D) + 1):
            tgt = [frozenset(S) for S in self.states(D - m, qz, qw)]
            if tgt:
                rows += [self.op(A, m, src, tgt) for A in self.dirs]
        if rows:
            _, sv, vh = np.linalg.svd(np.vstack(rows))
            K = vh[(sv > 1e-9).sum():].conj().T
        else:
            K = np.eye(len(src))
        c3 = sum(self.op(A, 0, src, src) @ self.op(A, 0, src, src) for A in self.X)
        cc = sum(self.op(A, 0, src, src) @ self.op(A, 0, src, src) for A in self.Y)
        ev = np.linalg.eigvalsh(K.conj().T @ (c3 + np.pi * cc) @ K)
        res = {}
        for j3 in [0, .5, 1, 1.5, 2]:
            for jc in [0, .5, 1, 1.5]:
                n = int(np.sum(np.abs(ev - 2 * j3 * (j3 + 1) - np.pi * 2 * jc * (jc + 1)) < 1e-6))
                if n:
                    res[(j3, jc)] = n / ((2 * j3 + 1) * (2 * jc + 1))
        self.assertEqual(sum(res[k] * (2 * k[0] + 1) * (2 * k[1] + 1) for k in res), K.shape[1])
        return res

    def test_single_fermion_sector(self):
        self.assertEqual(self.isotypic(Fr(1, 2), 1, 0), {(0.5, 0.5): 1})

    def test_mixed_sector(self):
        self.assertEqual(self.isotypic(Fr(1), 1, -1), {(0, 0.5): 1, (1, 0.5): 1})

    def test_weight_three_halves_at_grade_two(self):
        self.assertEqual(self.isotypic(Fr(2), 0, 0),
                         {(0, 0): 1, (1, 0): 1, (1, 1): 1, (0, 1): 1})


if __name__ == "__main__":
    unittest.main()
