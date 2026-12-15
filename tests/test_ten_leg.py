"""Diagnostics for H21 (research/ten-leg.md): the ten-legged box of half-E8.

Floating-point checks in the E8 path model with Pasquier entries.  They test
the finite identities of items 3 and 4 and the seam-invariance of item 5 at
small sizes.  They prove nothing for general N and do not fix the chirality s.
E8 vertices: chain 0..6 with edge 4-7; 1 = 0, x = 2, y = 4, t = 6, and
5, 7 are the two vertices at distance five (5 is the neighbour of t).
"""
from importlib.util import find_spec
import unittest

EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 7)]


def setup():
    import numpy as np

    adj = np.zeros((8, 8))
    for i, j in EDGES:
        adj[i, j] = adj[j, i] = 1
    w, v = np.linalg.eigh(adj)
    dims = np.abs(v[:, -1]) / abs(v[0, -1])
    nbrs = {a: [b for b in range(8) if adj[a, b]] for a in range(8)}
    return w[-1], dims, nbrs


D_LOOP, DIM, NB = (None, None, None)


def qint(n):
    import numpy as np
    return np.sin(n * np.pi / 30) / np.sin(np.pi / 30)


def walks(n, start=0, end=None):
    out = [(start,)]
    for _ in range(n):
        out = [p + (b,) for p in out for b in NB[p[-1]]]
    return [p for p in out if end is None or p[-1] == end]


def cap(ws, i):
    """Open cap on strands i, i+1 of root-based walks: changes the label g_i."""
    import numpy as np
    idx = {p: k for k, p in enumerate(ws)}
    m = np.zeros((len(ws),) * 2)
    for k, p in enumerate(ws):
        a = p[i - 1]
        if a != p[i + 1]:
            continue
        for b in NB[a]:
            m[idx[p[:i] + (b,) + p[i + 1:]], k] = np.sqrt(DIM[p[i]] * DIM[b]) / DIM[a]
    return m


def jw(ws, n):
    import numpy as np
    f = np.eye(len(ws))
    for k in range(1, n):
        f = f - (qint(k) / qint(k + 1)) * f @ cap(ws, k) @ f
    return f


def end_proj(ws, n, c):
    import numpy as np
    return np.diag([float(p[n] == c) for p in ws])


def trace(ws, n, t):
    return sum(DIM[p[n]] * t[k, k] for k, p in enumerate(ws))


def extend(small, t, big, n):
    """T on the first n strands of longer root-based walks."""
    import numpy as np
    idx = {p: k for k, p in enumerate(small)}
    m = np.zeros((len(big),) * 2)
    groups = {}
    for k, p in enumerate(big):
        groups.setdefault(p[n:], []).append(k)
    for ks in groups.values():
        sub = [idx[big[k][:n + 1]] for k in ks]
        m[np.ix_(ks, ks)] = t[np.ix_(sub, sub)]
    return m


def partial_trace(big_ws, t, small_ws):
    """Right partial trace over the last strand, weight d_c / d_b."""
    import numpy as np
    idx = {p: k for k, p in enumerate(big_ws)}
    m = np.zeros((len(small_ws),) * 2)
    for i, p in enumerate(small_ws):
        for j, r in enumerate(small_ws):
            if p[-1] == r[-1]:
                b = p[-1]
                m[i, j] = sum(DIM[c] / DIM[b] * t[idx[p + (c,)], idx[r + (c,)]] for c in NB[b])
    return m


def span(vectors, ops, tol=1e-9):
    import numpy as np
    import scipy.linalg as sl
    q = sl.orth(np.array(vectors).T, rcond=tol)
    while True:
        q2 = sl.orth(np.hstack([q] + [o @ q for o in ops]), rcond=tol)
        if q2.shape[1] == q.shape[1]:
            return q2
        q = q2


def a29(n, j):
    v = [0] * 29
    v[0] = 1
    for _ in range(n):
        v = [(v[i - 1] if i else 0) + (v[i + 1] if i < 28 else 0) for i in range(29)]
    return v[j]


def ring(n):
    return [p[:-1] for s in (0, 2, 4, 6) for p in walks(n, s, s)]


def ring_cap(ws, i, n):
    import numpy as np
    import scipy.sparse as sp
    idx = {p: k for k, p in enumerate(ws)}
    r, c, v = [], [], []
    for k, p in enumerate(ws):
        a = p[(i - 1) % n]
        if a != p[(i + 1) % n]:
            continue
        for b in NB[a]:
            p2 = p[:i] + (b,) + p[i + 1:]
            r.append(idx[p2]); c.append(k); v.append(np.sqrt(DIM[p[i]] * DIM[b]) / DIM[a])
    return sp.csr_matrix((v, (r, c)), shape=(len(ws),) * 2)


def cell_shift(ws):
    import numpy as np
    import scipy.sparse as sp
    idx = {p: k for k, p in enumerate(ws)}
    rows = [idx[p[2:] + p[:2]] for p in ws]
    return sp.csr_matrix((np.ones(len(ws)), (rows, range(len(ws)))), shape=(len(ws),) * 2)


def label_ten_test_ring(mirror):
    """H22 in the 11-dimensional A29 endpoint-10 walk block at 12 strands."""
    import numpy as np
    # Exactly one down step, at any position except the first.
    ws = [tuple(i if i < j else i-2 for i in range(13)) for j in range(2, 13)]
    dim = len(ws)
    rank = {p: i for i, p in enumerate(ws)}
    seed = np.array([np.sqrt(qint(p[11]+1) / qint(11)) if p[10] == 10 else 0
                     for p in ws], dtype=complex)
    root = np.exp(1j * mirror * np.pi/60)
    bend = np.eye(dim, dtype=complex) * root**-3
    ops = [None]
    for i in range(1, 12):
        c = np.zeros((dim, dim))
        for j, p in enumerate(ws):
            a = p[i-1]
            if a != p[i+1]:
                continue
            for b in (a-1, a+1):
                if b >= 0:
                    row = rank[p[:i] + (b,) + p[i+1:]]
                    c[row, j] = np.sqrt(qint(p[i]+1)*qint(b+1))/qint(a+1)
        ops.append(c)
        # Inverse of root I - U_i / root.
        bend = (np.eye(dim)/root - root*c) @ bend
    ops[0] = bend.conj().T @ ops[-1] @ bend
    return seed, ops, bend @ bend


def cyclic_columns(seed, operators):
    """Pull the last cup left by successive open generators."""
    import numpy as np
    columns = [seed]
    for i in range(10, 0, -1):
        columns.append(operators[i] @ columns[-1])
    return np.column_stack(columns)


@unittest.skipUnless(find_spec("numpy") and find_spec("scipy"), "NumPy and SciPy required")
class TenLeg(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        global D_LOOP, DIM, NB
        D_LOOP, DIM, NB = setup()
        lam = D_LOOP ** -2
        cls.W4, cls.W5, cls.W6 = walks(4), walks(5), walks(6)
        cls.f5, cls.f6 = jw(cls.W5, 5), jw(cls.W6, 6)
        cls.Z5 = end_proj(cls.W5, 5, 5) - DIM[5] / qint(6) * cls.f5
        cls.Z = end_proj(cls.W6, 6, 6) - lam * cls.f6

    def test_dimensions(self):
        import numpy as np
        np.testing.assert_allclose(D_LOOP, qint(2), rtol=1e-13)
        np.testing.assert_allclose([DIM[4], DIM[5], DIM[7], DIM[6]],
                                   [qint(5), qint(7) / qint(2), qint(5) / qint(2), qint(7) / qint(2) ** 2],
                                   rtol=1e-12)

    def test_box_is_trace_orthogonal_and_uncappable(self):
        import numpy as np
        caps = [cap(self.W5, i) for i in range(1, 5)]
        words = span([np.eye(len(self.W5)).ravel()], [np.kron(c, np.eye(len(self.W5))) for c in caps])
        self.assertEqual(words.shape[1], 42)  # TL_5, Catalan
        self.assertEqual(sum(sum(p[-1] == c for p in self.W5) ** 2 for c in range(8)), 43)
        for k in range(words.shape[1]):
            w = words[:, k].reshape(len(self.W5), -1).T
            self.assertLess(abs(trace(self.W5, 5, self.Z5 @ w)), 1e-12)
        for c in caps:
            self.assertLess(np.abs(c @ self.Z5).max(), 1e-13)
            self.assertLess(np.abs(self.Z5 @ c).max(), 1e-13)
        self.assertLess(np.abs(partial_trace(self.W5, self.Z5, self.W4)).max(), 1e-13)

    def test_coefficient_and_partial_trace(self):
        import numpy as np
        lifted = self.f6 @ extend(self.W5, self.Z5, self.W6, 5) @ self.f6
        np.testing.assert_allclose(qint(6) / DIM[5] * lifted, self.Z, atol=1e-12)
        np.testing.assert_allclose(partial_trace(self.W6, self.Z, self.W5), self.Z5 / D_LOOP, atol=1e-12)

    def test_open_split_of_total_unit_space(self):
        import numpy as np
        for n in (12, 14):
            ws = walks(n, 0, 0)
            caps = [cap(ws, i) for i in range(1, n)]
            eta = np.array([float(all(p[2 * j] == 0 for j in range(n // 2 + 1))) for p in ws])
            w0 = span([eta], caps)
            psi = extend(self.W6, self.Z, ws, 6) @ (w0 @ np.random.default_rng(0).normal(size=w0.shape[1]))
            w10 = span([psi], caps)
            self.assertEqual((w0.shape[1], w10.shape[1]), (a29(n, 0), a29(n, 10)))
            self.assertEqual(len(ws), a29(n, 0) + a29(n, 10))
            self.assertLess(np.abs(w0.T @ w10).max(), 1e-10)

    def test_box_line_and_seam_at_six_cells(self):
        import numpy as np
        import scipy.linalg as sl
        w10 = walks(10, 0, 0)
        box = sl.null_space(np.vstack([cap(w10, i) for i in range(1, 10)]))
        self.assertEqual(box.shape[1], 1)
        r10 = ring(10)
        # Positive cap operators share precisely the kernel of their sum.
        # Avoid the much larger stacked rectangular SVD.
        caps10 = [ring_cap(r10, i, 10) for i in range(10)]
        vals, vectors = sl.eigh(sum(caps10).toarray(), subset_by_index=[0, 4])
        self.assertGreater(vals[4], 1e-8)
        kernel = vectors[:, np.abs(vals) < 1e-10]
        for op in caps10:
            self.assertLess(np.linalg.norm(op @ kernel), 1e-10)
        self.assertEqual(kernel.shape[1], 4)
        vals, vecs = np.linalg.eig(kernel.T @ cell_shift(r10).toarray() @ kernel)
        steps = sorted(np.round(np.angle(vals) / (2 * np.pi / 5)).astype(int))
        self.assertEqual(steps, [-2, -1, 1, 2])
        r12 = ring(12)
        idx = {p: k for k, p in enumerate(r12)}
        caps = [ring_cap(r12, i, 12) for i in range(12)]
        shift = cell_shift(r12)
        for k in range(4):
            phi = kernel @ vecs[:, k]
            sectors = [np.linalg.norm(phi[[i for i, p in enumerate(r10) if p[0] == b]]) / DIM[b]
                       for b in (0, 2, 4, 6)]
            x = np.zeros(len(r12), complex)
            for i, p in enumerate(r10):
                b = p[0]
                for c in NB[b]:
                    x[idx[p + (b, c)]] += phi[i] * np.sqrt(DIM[c] / DIM[b])
            s = span([x], caps[1:])
            leak = max(np.linalg.norm(o @ s - s @ (s.conj().T @ (o @ s))) for o in (caps[0], shift))
            if abs(np.angle(vals[k])) < 2 * np.pi / 5 + 0.1:
                np.testing.assert_allclose(sectors, sectors[0], rtol=1e-9)
                self.assertEqual(s.shape[1], a29(12, 10))
                self.assertLess(leak, 1e-10)
                sign = -1 if vals[k].imag > 0 else 1
                seed, projected, rot = label_ten_test_ring(sign)
                columns = cyclic_columns(x, caps)
                model = cyclic_columns(seed, projected)
                change = columns @ np.linalg.inv(model)
                np.testing.assert_allclose(change.conj().T @ change, np.eye(11), atol=1e-10)
                for full, small in zip(caps + [shift], projected + [rot]):
                    np.testing.assert_allclose(full @ change, change @ small, atol=1e-10)
                self.assertGreater(np.linalg.norm(shift @ change - change @ rot.conj()), 0.1)
            else:
                self.assertGreater(leak, 0.1)


if __name__ == "__main__":
    unittest.main()
