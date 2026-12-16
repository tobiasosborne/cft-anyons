"""Finite diagnostic for the two crossing tests proposed in W72.

The ground-truth input is the untwisted double of S3, given in the bundle
picture: for a simple X graded by conjugacy-class elements and a simple Y
with induced S3-action rho_Y, the flip-removed crossing is

    R_{X,Y} = sum_g  P_{X,g} (x) rho_Y(g).

Each fibre FX is then conjugated by an independent deterministic unitary,
so the recovery below sees only the obscured matrices R_{X,Y} and the
dimensions.  From those alone it forms the left slices, their simultaneous
eigenspaces, the distinct tuples g = (g_Y)_Y and the componentwise product
(gh)_Y = g_Y h_Y.  This is a finite check of the proposed tests on one
example and on the C3 pointed counterexample, not a proof of W72.

Run: python3 -B -m scripts.crossing_input
"""
from dataclasses import dataclass
from itertools import combinations, permutations

import numpy as np

TOL = 1e-6          # acceptance tolerance for recovered identities
CLUSTER = 1e-6      # eigenvalue clustering tolerance when splitting blocks
SEED = 20261216

# ---------------------------------------------------------------- S3 basics

PERMS = list(permutations(range(3)))
IDENTITY = (0, 1, 2)


def compose(p, q):
    return tuple(p[q[i]] for i in range(3))


def inverse(p):
    out = [0] * 3
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def conjugate(g, x):
    return compose(compose(g, x), inverse(g))


def sign(p):
    return -1.0 if sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3)) % 2 else 1.0


def standard_matrix(p):
    """The 2-dimensional irrep of S3 on the sum-zero plane, orthonormal basis."""
    perm = np.zeros((3, 3))
    for i in range(3):
        perm[p[i], i] = 1.0
    basis = np.array([[1, 1], [-1, 1], [0, -2]], dtype=float)
    basis[:, 0] /= np.sqrt(2)
    basis[:, 1] /= np.sqrt(6)
    return basis.T @ perm @ basis


def centralizer(a):
    return [g for g in PERMS if compose(g, a) == compose(a, g)]


def _power_index(a, h):
    power, k = IDENTITY, 0
    while power != h:
        power, k = compose(a, power), k + 1
        if power == IDENTITY:
            raise ValueError('Element outside the cyclic subgroup')
    return k


@dataclass
class Simple:
    name: str
    dim: int
    grades: tuple          # grade of each basis vector of FX
    rho: dict              # g -> matrix of the S3-action on FX


def induced_simple(name, a, sigma, sigma_dim):
    """Induce sigma from the centralizer of a; pieces are labelled by grades."""
    reps = []              # (t, grade t a t^-1), one per conjugacy-class element
    for t in PERMS:
        grade = conjugate(t, a)
        if grade not in [g for _, g in reps]:
            reps.append((t, grade))
    piece_of = {grade: i for i, (_, grade) in enumerate(reps)}
    dim = len(reps) * sigma_dim
    rho = {}
    for g in PERMS:
        mat = np.zeros((dim, dim), dtype=complex)
        for i, (t_i, grade_i) in enumerate(reps):
            j = piece_of[conjugate(g, grade_i)]
            h = compose(compose(inverse(reps[j][0]), g), t_i)   # centralizes a
            block = np.atleast_2d(sigma(h))
            mat[j * sigma_dim:(j + 1) * sigma_dim,
                i * sigma_dim:(i + 1) * sigma_dim] = block
        rho[g] = mat
    grades = tuple(grade for _, grade in reps for _ in range(sigma_dim))
    return Simple(name, dim, grades, rho)


def s3_simples():
    """All 8 simples of the untwisted S3 double: (class, centralizer irrep)."""
    transposition = (1, 0, 2)
    cycle = (1, 2, 0)
    omega = np.exp(2j * np.pi / 3)
    simples = [
        induced_simple("electric trivial", IDENTITY, lambda g: 1.0, 1),
        induced_simple("electric sign", IDENTITY, lambda g: sign(g), 1),
        induced_simple("electric standard", IDENTITY, standard_matrix, 2),
    ]
    for j in range(2):
        simples.append(induced_simple(
            f"transposition class, C2 character {j}", transposition,
            lambda h, j=j: 1.0 if h == IDENTITY else (-1.0) ** j, 1))
    for j in range(3):
        simples.append(induced_simple(
            f"3-cycle class, C3 character {j}", cycle,
            lambda h, j=j: omega ** (j * _power_index(cycle, h)), 1))
    return simples


# ------------------------------------------------------- crossings, obscured

def crossings(simples):
    """Flip-removed crossings R[X][Y] in the grade basis of each simple."""
    out = []
    for x in simples:
        row = []
        for y in simples:
            mat = np.zeros((x.dim * y.dim, x.dim * y.dim), dtype=complex)
            for grade in dict.fromkeys(x.grades):
                proj = np.diag([1.0 if g == grade else 0.0 for g in x.grades])
                mat += np.kron(proj, y.rho[grade])
            row.append(mat)
        out.append(row)
    return out


def random_unitary(rng, dim):
    z = rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))
    q, r = np.linalg.qr(z)
    return q * np.exp(-1j * np.angle(np.diag(r)))


def obscured(simples, seed=SEED):
    """Conjugate every fibre by an independent unitary. Returns (R, unitaries)."""
    rng = np.random.default_rng(seed)
    unitaries = [random_unitary(rng, s.dim) for s in simples]
    plain = crossings(simples)
    out = []
    for i in range(len(simples)):
        row = []
        for j in range(len(simples)):
            u = np.kron(unitaries[i], unitaries[j])
            row.append(u @ plain[i][j] @ u.conj().T)
        out.append(row)
    return out, unitaries


def c3_pointed():
    """Vec_{C3} with crossing exp(2 pi i a b / 3): dims and R matrices."""
    dims = [1, 1, 1]
    r = [[np.array([[np.exp(2j * np.pi * a * b / 3)]]) for b in range(3)]
         for a in range(3)]
    return dims, r


# ------------------------------------------------------------------ recovery

def left_slices(dims, r, x):
    """All (1 (x) ell) R_{X,Y}: the dx*dx blocks of R_{X,Y} over Y-basis pairs."""
    dx = dims[x]
    out = []
    for y, dy in enumerate(dims):
        r4 = r[x][y].reshape(dx, dy, dx, dy)
        out += [r4[:, k, :, l] for k in range(dy) for l in range(dy)]
    return out


def _split_blocks(slices_, dim):
    """Common eigenspaces of the slices, by splitting on Hermitian parts."""
    hermitian = []
    for s in slices_:
        hermitian += [(s + s.conj().T) / 2, (s - s.conj().T) / 2j]
    blocks = [np.eye(dim, dtype=complex)]
    for h in hermitian:
        split = []
        for q in blocks:
            if q.shape[1] == 1:
                split.append(q)
                continue
            values, vectors = np.linalg.eigh((q.conj().T @ h @ q))
            start = 0
            for k in range(1, len(values) + 1):
                if k == len(values) or values[k] - values[k - 1] > CLUSTER:
                    split.append(q @ vectors[:, start:k])
                    start = k
        blocks = split
    return blocks


def _tuple_distance(first, second):
    return float(np.sqrt(sum(np.linalg.norm(a - b) ** 2
                             for a, b in zip(first, second))))


@dataclass
class Recovery:
    dims: list
    commutative: bool
    max_commutator: float
    blocks: list            # per simple: list of orthonormal block bases
    block_residual: float   # how far slices / crossings are from block-scalar
    tuples: list            # distinct tuples: each a list of matrices over Y
    block_tuple: list       # per simple: tuple index of each block
    multiplication: list    # table of indices, None where no product is found
    identity: object        # index of the identity tuple, or None
    electric: list          # simple indices supported on the identity grade
    sum_of_squares: int

    @property
    def passes_first(self):
        return self.commutative

    @property
    def passes_second(self):
        return self.sum_of_squares == len(self.tuples) ** 2


def recover(dims, r):
    """Run the two W72 tests on crossing matrices alone."""
    blocks, block_tuple = [], []
    max_commutator, residual = 0.0, 0.0
    representatives = []
    for x, dx in enumerate(dims):
        slices_ = left_slices(dims, r, x)
        generators = slices_ + [s.conj().T for s in slices_]
        for a, b in combinations(generators, 2):
            max_commutator = max(max_commutator, float(np.linalg.norm(a @ b - b @ a)))
        x_blocks = _split_blocks(slices_, dx)
        indices = []
        for q in x_blocks:
            proj = q @ q.conj().T
            for s in slices_:
                compressed = q.conj().T @ s @ q
                scalar = np.trace(compressed) / q.shape[1]
                residual = max(residual, float(np.linalg.norm(
                    compressed - scalar * np.eye(q.shape[1]))))
                residual = max(residual, float(np.linalg.norm(
                    (np.eye(dx) - proj) @ s @ q)))
            candidate = []
            for y, dy in enumerate(dims):
                r4 = r[x][y].reshape(dx, dy, dx, dy)
                mat = np.einsum("i,ikjl,j->kl", q[:, 0].conj(), r4, q[:, 0])
                local = np.kron(q.conj().T, np.eye(dy)) @ r[x][y] @ np.kron(q, np.eye(dy))
                residual = max(residual, float(np.linalg.norm(
                    local - np.kron(np.eye(q.shape[1]), mat))))
                candidate.append(mat)
            match = next((i for i, rep in enumerate(representatives)
                          if _tuple_distance(candidate, rep) < TOL), None)
            if match is None:
                representatives.append(candidate)
                match = len(representatives) - 1
            indices.append(match)
        blocks.append(x_blocks)
        block_tuple.append(indices)

    multiplication = []
    for first in representatives:
        row = []
        for second in representatives:
            product = [a @ b for a, b in zip(first, second)]
            distances = [_tuple_distance(product, rep) for rep in representatives]
            row.append(int(np.argmin(distances)) if min(distances) < TOL else None)
        multiplication.append(row)

    identity = next((i for i, rep in enumerate(representatives)
                     if all(np.linalg.norm(m - np.eye(len(m))) < TOL for m in rep)), None)
    electric = [x for x in range(len(dims))
                if identity is not None and all(i == identity for i in block_tuple[x])]
    return Recovery(dims=list(dims), commutative=max_commutator < TOL,
                    max_commutator=max_commutator, blocks=blocks,
                    block_residual=residual, tuples=representatives,
                    block_tuple=block_tuple, multiplication=multiplication,
                    identity=identity, electric=electric,
                    sum_of_squares=int(sum(d * d for d in dims)))


def group_invariants(recovery):
    """Element orders and conjugacy-class sizes of the recovered group."""
    table, e = recovery.multiplication, recovery.identity
    if not recovery.passes_first or e is None or any(None in row for row in table):
        raise ValueError("No complete tuple group recovered")
    n = len(table)
    inverse_of = [next(b for b in range(n) if table[a][b] == e) for a in range(n)]
    orders = []
    for a in range(n):
        power, order = a, 1
        while power != e:
            power, order = table[power][a], order + 1
            if order > n:
                raise ValueError("Tuple powers did not return to the identity")
        orders.append(order)
    seen, class_sizes = set(), []
    for a in range(n):
        if a not in seen:
            cls = {table[table[g][a]][inverse_of[g]] for g in range(n)}
            seen |= cls
            class_sizes.append(len(cls))
    return orders, sorted(class_sizes)


def minimal_faithful_site(recovery):
    """Smallest faithful V from electric simples, and dim of the site sum_p Lambda^p V."""
    e = recovery.identity
    best, winners = None, []
    for size in range(1, len(recovery.electric) + 1):
        for subset in combinations(recovery.electric, size):
            faithful = all(any(np.linalg.norm(recovery.tuples[g][x]
                                               - np.eye(recovery.dims[x])) > TOL
                               for x in subset)
                           for g in range(len(recovery.tuples)) if g != e)
            total = sum(recovery.dims[x] for x in subset)
            if faithful and (best is None or total < best):
                best, winners = total, [subset]
            elif faithful and total == best:
                winners.append(subset)
    return best, winners, (2 ** best if best is not None else None)


def main():
    simples = s3_simples()
    r, _ = obscured(simples)
    rec = recover([s.dim for s in simples], r)
    orders, classes = group_invariants(rec)
    dim_v, _, site = minimal_faithful_site(rec)
    print("S3 double, fibres obscured by independent unitaries")
    print(f"  simples: {len(rec.dims)}, dims {sorted(rec.dims)}")
    print(f"  test 1 (slices commute): {rec.passes_first}, "
          f"max commutator {rec.max_commutator:.2e}, block residual {rec.block_residual:.2e}")
    print(f"  recovered tuples |G| = {len(rec.tuples)}, orders {sorted(orders)}, "
          f"class sizes {classes}")
    print(f"  test 2 (sum of squares = |G|^2): {rec.passes_second} "
          f"({rec.sum_of_squares} vs {len(rec.tuples) ** 2})")
    print(f"  electric simples: dims {sorted(rec.dims[x] for x in rec.electric)}, "
          f"minimal faithful V of dim {dim_v}, site dim {site}")
    dims, r3 = c3_pointed()
    rec3 = recover(dims, r3)
    print("C3 pointed counterexample")
    print(f"  test 1: {rec3.passes_first}, |G| = {len(rec3.tuples)}, "
          f"test 2: {rec3.passes_second} ({rec3.sum_of_squares} vs {len(rec3.tuples) ** 2})")


if __name__ == "__main__":
    main()
