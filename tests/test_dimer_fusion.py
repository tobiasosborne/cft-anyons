"""Finite numerical diagnostics for W20, W27, W28, W28', W31, W38 and W48.

B is a two-dimensional irreducible representation of a finite group, realised by
explicit matrices: the real standard representation of S3 (Frobenius-Schur +1) and
the pseudoreal representation of Q8 in SU(2) (Frobenius-Schur -1). Hom(1, B^p) is the
invariant subspace of (C^2)^{(x)p}, the bend C moves the last tensor factor to the
front, and d = 2. The matrix comparisons and spectral checks use floating point.
"""
import itertools
import math
import unittest
from functools import lru_cache, reduce

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None

TOL = 1e-10
NAMES = ("S3", "Q8")
FS = {"S3": 1, "Q8": -1}


def kr(*ms):
    return reduce(np.kron, ms, np.ones((1, 1)))


def eye(legs):
    return np.eye(2 ** legs)


@lru_cache(maxsize=None)
def group(name):
    if name == "S3":
        c, s = math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3)
        rotation = np.array([[c, -s], [s, c]])
        reflection = np.diag([1, -1])
        return tuple(r @ f for r in (np.eye(2), rotation, rotation.T)
                     for f in (np.eye(2), reflection))
    i = np.diag([1j, -1j])
    j = np.array([[0, 1], [-1, 0]])
    return tuple(sign * g for g in (np.eye(2), i, j, i @ j) for sign in (1, -1))


@lru_cache(maxsize=None)
def invariants(name, p):
    """Orthonormal basis of Hom(1, B^p) as columns, by averaging a random sketch over G."""
    G = group(name)
    dim = int(round(sum(np.trace(g).real ** p for g in G) / len(G)))
    R = np.random.default_rng(p).standard_normal((2,) * p + (dim + 6,)).astype(complex)
    avg = np.zeros_like(R)
    for g in G:
        T = R
        for leg in range(p):
            T = np.moveaxis(np.tensordot(g, T, axes=([1], [leg])), 0, leg)
        avg += T
    A = avg.reshape(2 ** p, -1)
    w, v = np.linalg.eigh(A.conj().T @ A)  # small Gram matrix; top dim eigenvectors span the range
    assert dim == 0 or w[-dim] > 1e-8 * w[-1] > 0 and w[-dim - 1] < 1e-8 * w[-1]
    Q = A @ v[:, ::-1][:, :dim] / np.sqrt(w[::-1][:dim])
    return np.linalg.qr(Q)[0] if dim else Q


def apply_on(X, a, V, p):
    """Apply X, acting on legs a+1..a+l, to the columns of V."""
    l = int(round(math.log2(X.shape[0])))
    T = V.reshape(2 ** a, 2 ** l, -1)
    return np.einsum("ij,ajb->aib", X, T).reshape(2 ** p, -1)


def beta(name):
    Q = invariants(name, 2)
    assert Q.shape[1] == 1
    return Q


def cups(name, h):
    return kr(*[beta(name)] * h)


def bend(p):
    """Right bend C = L_B^{-1}: the last tensor factor moves to the front."""
    N = 2 ** p
    return np.moveaxis(np.eye(N).reshape((2,) * p + (N,)), p - 1, 0).reshape(N, N)


def on(X, a, p):
    return kr(eye(a), X, eye(p - a - int(round(math.log2(X.shape[0])))))


def nu(name):
    b = beta(name)
    z = kr(b.conj().T, eye(1)) @ kr(eye(1), b)
    return int(round((2 * z[0, 0]).real)), z


def eta(name, p):
    return cups(name, p // 2)[:, 0]


def bend_vec(v, p):
    return np.moveaxis(v.reshape((2,) * p), p - 1, 0).reshape(-1)


def zeta(name, p):
    return bend_vec(eta(name, p), p)


def v_pat(name, l, sigma):
    q = l % 2
    if sigma == 0:
        return kr(cups(name, l // 2), eye(q))
    return kr(eye(1), cups(name, (l - 1) // 2), eye(1 - q))


def proj(cols):
    u, s, _ = np.linalg.svd(cols, full_matrices=False)
    u = u[:, s > 1e-9]
    return u @ u.conj().T


def S_proj(name, l):
    return proj(np.hstack([v_pat(name, l, 0), v_pat(name, l, 1)]))


def q_pen(name, l):
    return np.eye(2 ** l) - S_proj(name, l)


def kernel_dim(H):
    return int(np.sum(np.abs(np.linalg.eigvalsh(H)) < 1e-9))


def chi(name, p, sign):
    v = eta(name, p) + sign * zeta(name, p)
    return v / np.linalg.norm(v)


@unittest.skipIf(np is None, "NumPy not installed")
class SignsAndDimers(unittest.TestCase):
    def test_frobenius_schur_sign_bend_and_lb_formula(self):
        for name in NAMES:
            n_, z = nu(name)
            G = group(name)
            self.assertEqual(round(sum(np.trace(g @ g).real for g in G) / len(G)), FS[name])
            self.assertEqual(n_, FS[name])
            self.assertTrue(np.allclose(z, n_ / 2 * np.eye(2)))
            b = beta(name)
            other = kr(eye(1), b.conj().T) @ kr(b, eye(1))
            self.assertTrue(np.allclose(other, z))
            self.assertTrue(np.allclose(bend(2) @ b, n_ * b))
            for p in (2, 3, 4):  # L_B f = d (b* x 1 x 1)(1 x f x 1) b moves the first factor to the end
                for f in invariants(name, p).T:
                    lb = 2 * kr(b.conj().T, eye(p)) @ kr(eye(1), f[:, None], eye(1)) @ b
                    self.assertTrue(np.allclose(lb[:, 0], bend(p).T @ f))

    def test_overlap_and_twist_eigenvectors(self):
        for name in NAMES:
            n_ = nu(name)[0]
            for h in (2, 3, 4):
                p = 2 * h
                e, z = eta(name, p), zeta(name, p)
                formula = n_ * kr(eye(1), cups(name, h - 1), eye(1)) @ beta(name)
                self.assertTrue(np.allclose(z, formula[:, 0]))
                self.assertTrue(np.allclose(bend(p) @ z, e))
                self.assertAlmostEqual(np.vdot(e, z).real, n_ ** h * 2.0 ** (1 - h), places=12)
                for s in (1, -1):
                    nrm2 = np.linalg.norm(e + s * z) ** 2
                    self.assertAlmostEqual(nrm2, 2 + 2 * s * n_ ** h * 2.0 ** (1 - h), places=12)
                    self.assertTrue(np.allclose(bend(p) @ chi(name, p, s), s * chi(name, p, s)))
                if h % 2:  # control: the opposite sign gets the odd-h overlap wrong
                    self.assertGreater(abs(np.vdot(e, z) - (-n_) ** h * 2.0 ** (1 - h)), 0.1)


@unittest.skipIf(np is None, "NumPy not installed")
class W20BlockInsertion(unittest.TestCase):
    @staticmethod
    def block_map(name, m, k, q):
        ins = lambda a: kr(eye(a), cups(name, q), eye(m - a))
        P = kr(cups(name, k) @ cups(name, k).conj().T, eye(m - 2 * k))
        return ins(2 * k) @ P + ins(2 * k + 1) @ (np.eye(2 ** m) - P), P, ins

    def test_one_block_isometry_and_both_branches(self):
        for name, (h, k, q) in itertools.product(NAMES, [(3, 1, 1), (3, 1, 2), (4, 1, 1), (4, 2, 1)]):
            p, d, n_ = 2 * h, 2.0, nu(name)[0]
            T, P, ins = self.block_map(name, p, k, q)
            self.assertTrue(np.allclose(T.conj().T @ T, np.eye(2 ** p)))  # every label vector
            e, z = eta(name, p), zeta(name, p)
            self.assertTrue(np.allclose(P @ e, e))
            self.assertTrue(np.allclose(T @ e, eta(name, p + 2 * q)))
            self.assertAlmostEqual(np.linalg.norm(P @ z), d ** -k, places=12)
            err = np.linalg.norm(T @ z - ins(2 * k + 1) @ z)
            self.assertAlmostEqual(err, d ** -k * math.sqrt(2 - 2 * (n_ / d) ** q), places=12)
            self.assertTrue(np.allclose(ins(2 * k + 1) @ z, zeta(name, p + 2 * q)))
            # control: naive insertion at the fixed slot 2k leaves the dimer plane
            w = ins(2 * k) @ z
            plane = proj(np.stack([eta(name, p + 2 * q), zeta(name, p + 2 * q)], 1))
            self.assertGreater(np.linalg.norm(w - plane @ w), 0.1)

    def test_two_blocks_transport(self):
        k, q, m1, m2, d = 1, 1, 3, 5, 2.0
        for name in NAMES:
            n_ = nu(name)[0]
            T1, T2 = self.block_map(name, m1, k, q)[0], self.block_map(name, m2, k, q)[0]
            exact = d ** -k * math.sqrt(2 - 2 * (n_ / d) ** q)
            coarse = np.stack([eta(name, 8), zeta(name, 8)], axis=-1).reshape(2 ** m1, 2 ** m2, 2)
            fine = np.einsum("ai,bj,ijs->abs", T1, T2, coarse, optimize=True).reshape(2 ** 12, 2)
            for idx, f in enumerate((eta, zeta)):  # each branch is misaligned in exactly one block
                self.assertAlmostEqual(np.linalg.norm(fine[:, idx] - f(name, 12)), exact, places=12)
            for s in (1, -1):
                norm = np.linalg.norm(eta(name, 8) + s * zeta(name, 8))
                error = fine[:, 0] + s * fine[:, 1] - eta(name, 12) - s * zeta(name, 12)
                self.assertLessEqual(np.linalg.norm(error) / norm, 4 * d ** -k)

    def test_w48_last_slot_swap_on_all_pending_configurations(self):
        # Three pending Y sites followed by three occupied B sites. The new
        # site is prepended. Trit 0 is vacant, trits 1 and 2 are the B basis.
        dim = 3**3 * 2**3
        vacancy = np.eye(3 * dim, dim)
        empty = vacancy[:, :8]
        for name in NAMES:
            word = self.block_map(name, 3, 1, 1)[0]
            for g in group(name):
                np.testing.assert_allclose(kr(*([g] * 5)) @ word,
                                           word @ kr(g, g, g), atol=TOL)

            def insert(first, second):
                # Put the five output labels in ordered occupied slots.
                target = np.zeros_like(empty, dtype=complex)
                tensor = target.reshape(3, 3, 3, 3, 8, 8)
                for a, b in itertools.product(range(2), repeat=2):
                    trits = [0] * 4
                    trits[first], trits[second] = a + 1, b + 1
                    tensor[tuple(trits)] = word.reshape(2, 2, 8, 8)[a, b]
                return target

            target = insert(0, 1)
            # W48 Lemma 2 in low-rank form, U = 1 - (vp-t)(vp-t)*.
            difference = empty - target

            def gate(vectors):
                return vectors - difference @ (difference.conj().T @ vectors)

            image = gate(vacancy)
            np.testing.assert_allclose(image[:, :8], target, atol=TOL)
            np.testing.assert_allclose(image[:, 8:], vacancy[:, 8:], atol=TOL)
            np.testing.assert_allclose(image.conj().T @ image, np.eye(dim), atol=TOL)
            np.testing.assert_allclose(gate(image), vacancy, atol=TOL)
            # Filling only old slots would collide with the unchanged branch.
            wrong = insert(1, 2)
            self.assertAlmostEqual(np.linalg.norm(vacancy[:, 8:].T @ wrong),
                                   math.sqrt(8), places=11)


@unittest.skipIf(np is None, "NumPy not installed")
class W27W28Patterns(unittest.TestCase):
    def test_snake_orthogonalisation_and_block_map(self):
        for name, k in itertools.product(NAMES, (1, 2)):
            n_, d = nu(name)[0], 2.0
            for l in range(2 * k + 1, min(2 * k + 4, 8)):
                v0, v1 = v_pat(name, l, 0), v_pat(name, l, 1)
                snake = kr(cups(name, k).conj().T, eye(l - 2 * k)) @ v1
                self.assertTrue(np.allclose(snake, (n_ / d) ** k * v_pat(name, l - 2 * k, 1)))
                Pk = kr(cups(name, k) @ cups(name, k).conj().T, eye(l - 2 * k))
                self.assertTrue(np.allclose(v1.conj().T @ Pk @ v1, d ** (-2 * k) * np.eye(v1.shape[1])))
                c = math.sqrt(1 - d ** (-2 * k))
                w1 = (np.eye(2 ** l) - Pk) @ v1 / c
                self.assertTrue(np.allclose(w1.conj().T @ w1, np.eye(w1.shape[1])))
                self.assertTrue(np.allclose(v0.conj().T @ w1, 0))
                self.assertAlmostEqual(np.linalg.norm(v1 - w1, 2), math.sqrt(2 - 2 * c), places=12)
                S = np.eye(2 ** l) + (v1 - w1) @ w1.conj().T
                self.assertTrue(np.allclose(S @ v0, v0) and np.allclose(S @ w1, v1))
                Sinv = np.eye(2 ** l) - (v1 - w1) @ w1.conj().T / c
                self.assertTrue(np.allclose(S @ Sinv, np.eye(2 ** l)))

    def test_w28_block_pair_kernel(self):
        parts = {6: (3, 3), 7: (3, 4), 8: (4, 4), 9: (3, 3, 3), 10: (3, 3, 4)}
        for name, (p, part) in itertools.product(NAMES, parts.items()):
            Q = invariants(name, p)
            starts = np.cumsum((0,) + part)
            pens = [(q_pen(name, part[i] + part[i + 1]), starts[i]) for i in range(len(part) - 1)]
            H = lambda V: sum(apply_on(X, a, V, p) for X, a in pens)
            HM = Q.conj().T @ H(Q)
            self.assertEqual(kernel_dim(HM), 2 if p % 2 == 0 else 0)
            if p % 2 == 0:
                self.assertLess(np.linalg.norm(H(np.stack([eta(name, p), zeta(name, p)], 1))), TOL)
            spec = np.linalg.eigvalsh(HM)
            if spec[spec > 1e-9].size:  # finite diagnostic only, not the W28 constant
                self.assertGreater(spec[spec > 1e-9].min(), 1e-3)


@unittest.skipIf(np is None, "NumPy not installed")
class W28PrimeWidthThree(unittest.TestCase):
    def test_rank_nesting_and_kernel_on_full_space(self):
        for name in NAMES:
            self.assertEqual(round(np.trace(q_pen(name, 3)).real), 2 * (4 - 2))  # d(d^2-2)
            self.assertTrue(np.allclose(q_pen(name, 2), 0))
            for l in (4, 5, 6):
                A, B = kr(S_proj(name, l - 1), eye(1)), kr(eye(1), S_proj(name, l - 1))
                w, v = np.linalg.eigh(2 * np.eye(2 ** l) - A - B)
                meet = v[:, w < 1e-9] @ v[:, w < 1e-9].conj().T
                self.assertTrue(np.allclose(meet, S_proj(name, l)))
            for l in range(3, 8):
                Qsum = sum(on(q_pen(name, 3), a, l) for a in range(l - 2))
                w, v = np.linalg.eigh(Qsum)
                self.assertTrue(np.allclose(v[:, w < 1e-9] @ v[:, w < 1e-9].conj().T, S_proj(name, l)))
            # control: translates at 0 and 3 only leave a larger kernel on B^6
            sparse = on(q_pen(name, 3), 0, 6) + on(q_pen(name, 3), 3, 6)
            self.assertGreater(kernel_dim(sparse), round(np.trace(S_proj(name, 6)).real))

    def test_cyclic_translates_on_words(self):
        for name, p in itertools.product(NAMES, range(4, 9)):
            Q = invariants(name, p)
            term = on(q_pen(name, 3), 0, p)
            T = term.copy()
            for _ in range(p - 1):
                # Conjugation by the bend permutes tensor legs on the input and output.
                tensor = term.reshape((2,) * (2 * p))
                term = np.moveaxis(tensor, (p - 1, 2 * p - 1), (0, p)).reshape(term.shape)
                T += term
            self.assertEqual(kernel_dim(Q.conj().T @ T @ Q), 2 if p % 2 == 0 else 0)
            if p % 2 == 0:
                self.assertLess(np.linalg.norm(T @ eta(name, p)) + np.linalg.norm(T @ zeta(name, p)), TOL)


@unittest.skipIf(np is None, "NumPy not installed")
class W38AndW31(unittest.TestCase):
    def test_w38_band_compression_and_leakage(self):
        for name, p in itertools.product(NAMES, (6, 8)):
            e, u = 0.25, np.vdot(eta(name, p), zeta(name, p)).real
            Pc = beta(name) @ beta(name).conj().T
            ZBB = (2 * Pc - (1 + e) * np.eye(4)) / (1 - e)
            basis = np.stack([chi(name, p, 1), chi(name, p, -1)], 1)
            Qb = proj(basis)
            for i in (1, 2, 3):
                Z = on(ZBB, i - 1, p)
                off = (-1) ** (i - 1) / math.sqrt(1 - u * u)
                want = np.array([[u / (1 + u), off], [off, -u / (1 - u)]])
                self.assertTrue(np.allclose(basis.conj().T @ Z @ basis, want))
                leak = np.linalg.norm(Z @ chi(name, p, 1) - Qb @ Z @ chi(name, p, 1)) ** 2
                formula = (1 + e + u - u * e) / ((1 + u) * (1 - e)) - u * u / (1 + u) ** 2 - 1 / (1 - u * u)
                self.assertAlmostEqual(leak, formula, places=12)

    def test_w31_ring_n8_p4(self):
        """Label picture of the p=4 block at n=8 with the cyclic width-3 penalty, unit couplings."""
        n, p = 8, 4
        for name in NAMES:
            Q, C = invariants(name, p), bend(p)
            CM = Q.conj().T @ C @ Q
            r = Q.shape[1]
            Js = list(itertools.combinations(range(n), p))
            idx = {J: a for a, J in enumerate(Js)}
            base = Q.conj().T @ on(q_pen(name, 3), 0, p) @ Q
            qrho = [np.linalg.matrix_power(CM, j) @ base @ np.linalg.matrix_power(CM.conj().T, j) for j in range(p)]
            hop, pen = np.zeros((len(Js) * r,) * 2, complex), np.zeros((len(Js) * r,) * 2, complex)
            blk = lambda J1, J0: (slice(idx[J1] * r, idx[J1] * r + r), slice(idx[J0] * r, idx[J0] * r + r))
            for J in Js:
                for y in range(n):
                    y2 = (y + 1) % n
                    if (y in J) != (y2 in J):
                        src, dst = (y, y2) if y in J else (y2, y)
                        J1 = tuple(sorted(set(J) - {src} | {dst}))
                        M = np.eye(r) if y < n - 1 else (CM if src == n - 1 else CM.conj().T)
                        hop[blk(J1, J)] -= M
                    if {y, (y + 1) % n, (y + 2) % n} <= set(J):
                        pen[blk(J, J)] += qrho[sum(j < y for j in J)]
            H = hop + pen
            self.assertTrue(np.allclose(H, H.conj().T))

            def theta(js, vec):
                U = np.exp(1j * np.outer(np.arange(n), 2 * np.pi * np.array(js) / n)) / math.sqrt(n)
                amp = np.array([np.linalg.det(U[list(J), :]) for J in Js])
                return np.kron(amp, Q.conj().T @ vec)

            ns = theta([-1.5, -0.5, 0.5, 1.5], chi(name, p, 1))
            rm = theta([-1, 0, 1, 2], chi(name, p, -1))
            E_ns = -2 / math.sin(math.pi / n)
            E_r = -2 * sum(math.cos(2 * math.pi * j / n) for j in (-1, 0, 1, 2))
            self.assertTrue(np.allclose(H @ ns, E_ns * ns) and np.allclose(H @ rm, E_r * rm))
            self.assertLess(np.linalg.norm(pen @ ns) + np.linalg.norm(pen @ rm), TOL)
            w = np.linalg.eigvalsh(H)
            self.assertAlmostEqual(w[0], E_ns, places=10)
            self.assertGreater(w[1] - w[0], 1e-6)  # unique in this block
            # control: free hopping alone is degenerate on all of M_{4,+1}
            m_plus = int(np.sum(np.abs(np.linalg.eigvals(CM) - 1) < 1e-9))
            w0 = np.linalg.eigvalsh(hop)
            self.assertEqual(int(np.sum(w0 < E_ns + 1e-9)), m_plus)
            self.assertGreaterEqual(m_plus, 2)


if __name__ == "__main__":
    unittest.main()
