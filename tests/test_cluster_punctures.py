"""Finite checks for L5 (cluster-punctures.md).

These are diagnostics, not proofs.

1. A Rep(S3) model of the punctured word space Hom(a, B^p) with B the
   two-dimensional irrep, the cup cluster (q = 2) and the three-letter pattern
   penalty of W28'.  The bend through the puncture is modelled by the
   Drinfeld-double half-braiding: the strand passing a vector of grade g picks
   up rho_B(g).  The model has the properties the proof uses (unitary,
   natural, full turn equal to the twist), but it is not checked against the
   A1 formula.  We check the cyclic kernel dimension 2h, the C-action on it,
   the exact j-diagonal identity of Lemma 3 and that the Gram matrix of the
   cluster patterns genuinely differs from the neutral one.
2. The determinantal count law for a wedge of plane waves (Lemma 4).
3. The half-E8 list of punctures with h > 0 against the Lagrangian dimension
   identity and the twists (consistency only).
"""

import itertools
import math
import unittest

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None


# ---------------------------------------------------------------- S3 data

def compose(a, b):
    return tuple(a[b[i]] for i in range(3))


def inverse(a):
    out = [0, 0, 0]
    for i, ai in enumerate(a):
        out[ai] = i
    return tuple(out)


G = list(itertools.permutations(range(3)))
E = (0, 1, 2)
T12 = (1, 0, 2)
C123 = (1, 2, 0)


def rho_b(g):
    perm = np.zeros((3, 3))
    for i in range(3):
        perm[g[i], i] = 1.0
    basis = np.array([[1, -1, 0], [1, 1, -2]], dtype=float).T
    basis /= np.linalg.norm(basis, axis=0)
    return basis.T @ perm @ basis


def sign(g):
    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if g[i] > g[j])
    return (-1) ** inv


def puncture(g0, char):
    """Drinfeld-double module (class of g0, rep `char` of the centraliser).

    Returns (rho_a(h) for h in G as dict, list of grades of basis vectors).
    `char` is a function on the centraliser returning a square matrix.
    """
    cent = [c for c in G if compose(c, g0) == compose(g0, c)]
    reps = []
    for x in G:
        if not any(compose(inverse(y), x) in cent for y in reps):
            reps.append(x)
    dim = char(E).shape[0]
    size = dim * len(reps)
    act = {}
    for h in G:
        mat = np.zeros((size, size), dtype=complex)
        for i, x in enumerate(reps):
            hx = compose(h, x)
            for j, y in enumerate(reps):
                c = compose(inverse(y), hx)
                if c in cent:
                    mat[j * dim:(j + 1) * dim, i * dim:(i + 1) * dim] = char(c)
        act[h] = mat
    grades = []
    for x in reps:
        grades += [compose(compose(x, g0), inverse(x))] * dim
    return act, grades


def sectors():
    omega = np.exp(2j * np.pi / 3)

    def one(value):
        return lambda c: np.array([[value(c)]], dtype=complex)

    def z3(k):
        def ch(c):
            power = {E: 0, C123: 1, compose(C123, C123): 2}[c]
            return np.array([[omega ** (k * power)]])
        return ch

    return {
        "e,triv": (puncture(E, one(lambda c: 1)), 1),
        "e,sign": (puncture(E, one(sign)), 0),
        "e,2d": (puncture(E, lambda c: rho_b(c).astype(complex)), 0),
        "12,triv": (puncture(T12, one(lambda c: 1)), 1),
        "12,sign": (puncture(T12, one(sign)), 0),
        "123,1": (puncture(C123, z3(0)), 1),
        "123,w": (puncture(C123, z3(1)), 0),
        "123,w2": (puncture(C123, z3(2)), 0),
    }


def kron_all(mats):
    out = np.eye(1)
    for m in mats:
        out = np.kron(out, m)
    return out


def rho_word(g, p):
    return kron_all([rho_b(g)] * p)


def equivariant_basis(act, p):
    """Orthonormal basis of Hom_G(a, B^p), as matrices (2^p x dim a)."""
    dim_a = act[E].shape[0]
    big = 2 ** p
    rows = []
    for h in (T12, C123):
        left = np.kron(rho_word(h, p), np.eye(dim_a))
        right = np.kron(np.eye(big), act[h].T)
        rows.append(left - right)
    mat = np.vstack(rows)
    _, s, vh = np.linalg.svd(mat)
    null = vh[np.sum(s > 1e-9):].conj().T
    return [null[:, i].reshape(big, dim_a) for i in range(null.shape[1])]


def last_to_front(p):
    """Permutation matrix moving the last of p two-dimensional legs first."""
    big = 2 ** p
    out = np.zeros((big, big))
    for idx in range(big):
        digits = [(idx >> (p - 1 - k)) & 1 for k in range(p)]
        new = [digits[-1]] + digits[:-1]
        out[int("".join(map(str, new)), 2), idx] = 1.0
    return out


def bend(grades, p):
    """C f = sum_g (rho_B(g) (x) 1) sigma f P_g for vectors of grade g."""
    sigma = last_to_front(p)
    dim_a = len(grades)

    def apply(f):
        out = np.zeros_like(f, dtype=complex)
        for i in range(dim_a):
            g = grades[i]
            lift = np.kron(rho_b(g), np.eye(2 ** (p - 1)))
            out[:, i] = lift @ sigma @ f[:, i]
        return out
    return apply


def bend_inverse(grades, p):
    sigma = last_to_front(p)
    dim_a = len(grades)

    def apply(f):
        out = np.zeros_like(f, dtype=complex)
        for i in range(dim_a):
            g = grades[i]
            lift = np.kron(rho_b(g), np.eye(2 ** (p - 1)))
            out[:, i] = sigma.T @ lift.T @ f[:, i]
        return out
    return apply


def cup():
    return (np.eye(2).reshape(4) / math.sqrt(2)).astype(complex)


def pattern_penalty():
    b = cup().reshape(4, 1)
    cols = np.hstack([np.kron(b, np.eye(2)), np.kron(np.eye(2), b)])
    q, _ = np.linalg.qr(cols)
    return np.eye(8) - q @ q.conj().T


def inner(f, g):
    return np.trace(f.conj().T @ g)


def matrix_on(basis, op):
    n = len(basis)
    m = np.zeros((n, n), dtype=complex)
    for j, f in enumerate(basis):
        image = op(f)
        for i, e in enumerate(basis):
            m[i, j] = inner(e, image)
    return m


def invariant_functional(act):
    """Basis of Hom_G(a, 1) as row vectors t with t rho_a(h) = t."""
    dim_a = act[E].shape[0]
    mat = np.vstack([act[h].T - np.eye(dim_a) for h in (T12, C123)])
    _, s, vh = np.linalg.svd(mat)
    null = vh[np.sum(s > 1e-9):].conj().T
    return [null[:, i].reshape(1, dim_a) for i in range(null.shape[1])]


@unittest.skipIf(np is None, "numpy unavailable")
class PuncturedClusterKernel(unittest.TestCase):

    def test_twist_and_kernel_dimension(self):
        qpen = pattern_penalty()
        for name, ((act, grades), h) in sectors().items():
            self.assertEqual(len(invariant_functional(act)), h, name)
            for p in (4, 5, 6):
                basis = equivariant_basis(act, p)
                if not basis:
                    continue
                cmat = matrix_on(basis, bend(grades, p))
                self.assertTrue(np.allclose(cmat.conj().T @ cmat, np.eye(len(basis))), name)
                full = np.linalg.matrix_power(cmat, p)
                self.assertTrue(np.allclose(full, full[0, 0] * np.eye(len(basis))), name)
                if h:
                    self.assertTrue(np.isclose(full[0, 0], 1.0), name)
                window = np.kron(qpen, np.eye(2 ** (p - 3)))
                cinv = np.linalg.inv(cmat)
                wmat = matrix_on(basis, lambda f: window @ f)
                total = sum(np.linalg.matrix_power(cmat, r) @ wmat @ np.linalg.matrix_power(cinv, r)
                            for r in range(p))
                evals = np.linalg.eigvalsh((total + total.conj().T) / 2)
                kernel = int(np.sum(evals < 1e-9))
                expected = 2 * h if p % 2 == 0 else 0
                self.assertEqual(kernel, expected, (name, p))

    def test_kernel_vectors_and_c_action(self):
        p = 6
        for name, ((act, grades), h) in sectors().items():
            if not h:
                continue
            t = invariant_functional(act)[0]
            clusters = kron_all([cup().reshape(4, 1)] * (p // 2))
            w0 = clusters @ t
            c = bend(grades, p)
            w1 = c(w0)
            self.assertTrue(np.allclose(c(w1), w0), name)
            qpen = pattern_penalty()
            for w in (w0, w1):
                for r in range(p):
                    v = w
                    for _ in range(r):
                        v = bend_inverse(grades, p)(v)
                    viol = np.kron(qpen, np.eye(2 ** (p - 3))) @ v
                    self.assertLess(np.linalg.norm(viol), 1e-9, (name, r))

    def test_diagonal_identity_and_gram_difference(self):
        rng = np.random.default_rng(5)
        p, pp = 6, 8
        neutral_act, neutral_grades = sectors()["e,triv"][0]
        seen_difference = False
        for name, ((act, grades), h) in sectors().items():
            if not h:
                continue
            t = invariant_functional(act)[0]
            # random equivariant alpha: B -> B^3 at the fourth leg (ranks >= 3 >= j)
            raw = rng.normal(size=(8, 2)) + 1j * rng.normal(size=(8, 2))
            alpha = sum(rho_word(g, 3) @ raw @ rho_b(g).T for g in G) / 6
            op = np.kron(np.kron(np.eye(4), alpha), np.eye(2 ** (p - 3)))
            for j in (0, 1):
                def word(pn, grd, tt):
                    v = kron_all([cup().reshape(4, 1)] * (pn // 2)) @ tt
                    for _ in range(j):
                        v = bend(grd, pn)(v)
                    return v
                z_val = inner(word(pp, grades, t), op @ word(p, grades, t))
                one = np.ones((1, 1))
                n_val = inner(word(pp, neutral_grades, one), op @ word(p, neutral_grades, one))
                self.assertTrue(np.isclose(z_val, n_val * inner(t, t)), (name, j))
            w0 = kron_all([cup().reshape(4, 1)] * (p // 2)) @ t
            z_gram = inner(w0, bend(grades, p)(w0))
            n0 = kron_all([cup().reshape(4, 1)] * (p // 2))
            n_gram = inner(n0, bend(neutral_grades, p)(n0))
            if abs(z_gram - n_gram) > 1e-3:
                seen_difference = True
        self.assertTrue(seen_difference)


@unittest.skipIf(np is None, "numpy unavailable")
class DeterminantalCount(unittest.TestCase):

    def test_count_law_and_tail(self):
        n, p, m = 12, 6, 5
        twist = 0.3
        levels = [-p / 2 + 0.5 + twist + i + (2 if i == p - 1 else 0) for i in range(p)]
        sites = np.arange(n)
        phi = np.exp(2j * np.pi * np.outer(sites, levels) / n) / math.sqrt(n)
        region = set(range(m))
        weights = {}
        for subset in itertools.combinations(range(n), p):
            amp = np.linalg.det(phi[list(subset), :])
            count = len(region.intersection(subset))
            weights[count] = weights.get(count, 0.0) + abs(amp) ** 2
        self.assertTrue(np.isclose(sum(weights.values()), 1.0))
        gram = phi[list(region), :].conj().T @ phi[list(region), :]
        lam = np.linalg.eigvalsh(gram)
        for s in (0.0, 0.4, 1.7):
            pgf = sum(w * s ** c for c, w in weights.items())
            self.assertTrue(np.isclose(pgf, np.prod(1 + (s - 1) * lam)))
        mean = p * m / n
        self.assertTrue(np.isclose(sum(c * w for c, w in weights.items()), mean))
        for k in range(p + 1):
            tail = sum(w for c, w in weights.items() if c < k)
            if k <= mean:
                self.assertLessEqual(tail, math.exp(-2 * (mean - k) ** 2 / p) + 1e-12)


class HalfE8Punctures(unittest.TestCase):

    def test_unit_multiplicities(self):
        def q(n):
            return math.sin(n * math.pi / 30) / math.sin(math.pi / 30)
        phi = (1 + math.sqrt(5)) / 2
        dim_c = 1 + q(3) ** 2 + q(5) ** 2 + phi ** 2
        # H3 table: F(z) contains 1 exactly once for these four, never otherwise
        lagrangian = 1 + q(11) + phi * q(7) + phi * q(13)
        self.assertAlmostEqual(lagrangian, dim_c, places=9)
        # SU(2)_28 weights j(j+2)/120 plus Fib^rev weight -2/5 on t
        for j, tau in ((0, 0), (10, 0), (6, 1), (12, 1)):
            weight = j * (j + 2) / 120 - 0.4 * tau
            self.assertAlmostEqual(weight, round(weight), places=12)


if __name__ == "__main__":
    unittest.main()
