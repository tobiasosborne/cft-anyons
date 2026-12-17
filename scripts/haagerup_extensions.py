"""Integer checks for HJ29. Run python3 -B -m scripts.haagerup_extensions.

The first enumeration sees dimensions. The second uses only the modular
data. The last uses the *supplied* list of local module categories and
restriction rules. None of these computations constructs a Q-system.
"""
from collections import Counter
from itertools import product

from scripts.haagerup_defects import ALL, LABELS

PLANE = tuple(product(range(3), repeat=2))


def multiply(x, y):
    """Integral basis 1, w=(1+sqrt(13))/2 with w**2=w+3."""
    a, b = x
    c, d = y
    return a*c + 3*b*d, a*d + b*c + b*d


def vacuum_candidates():
    """Multiplicities of b, a and c0 with integral local dimension."""
    # u = 5 + 3w.  Each nontrivial summand costs >= u-1 and 4(u-1)>3u.
    ambient = multiply((15, 9), (15, 9))
    for b, a, c in product(range(4), repeat=3):
        m = b + a + c
        if m > 3 or (m == 3 and b == 0):
            continue
        dim = (1 - b + 5*m, 3*m)
        x, y = multiply(dim, dim)
        conjugate = (x+y, -y)
        norm, _ = multiply((x, y), conjugate)
        if all(z % norm == 0 for z in multiply(ambient, conjugate)):
            yield b, a, c


def modular_invariants():
    """All nonnegative integer Z commuting with S and T and Z[0,0]=1.

    T leaves a 4-by-4 block X and eight singleton entries. Nonzero
    off-diagonal S entries force common values t on the d's and p on
    c1,c2. The cross blocks of S require both X and its transpose to
    act on (1,-1,0,0) by t and (1,1,-1,-1) by p. This suffices since
    S on the first four labels is the identity on the orthogonal
    complement of those two lines. Solve the linear equations, then
    bound h from the four bottom-right nonnegativity conditions.
    """
    for t in (0, 1):
        for p in range(3 - t):
            total = 2 - t - p
            for a, c in product(range(total + 1), repeat=2):
                b, d = total - a, total - c
                for h in range(max(0, 2*c - 2*b), min(2*a+p, 2*c+p) + 1):
                    block = ((1, 1-t, c, d), (1-t, 1, c, d),
                             (a, a, h, 2*a+p-h), (b, b, 2*c+p-h, 2*b-2*c+h))
                    tail = (p, p) + (t,)*6
                    yield tuple(row + (0,)*8 for row in block) + tuple(
                        tuple(x if i == j else 0 for j in ALL)
                        for i, x in enumerate(tail, start=4))


def isometries():
    """All invertible linear maps preserving xy modulo 3."""
    for a, b, c, d in product(range(3), repeat=4):
        if (a*d - b*c) % 3 == 0:
            continue
        images = tuple(((a*x + b*y) % 3, (c*x + d*y) % 3) for x, y in PLANE)
        if all((x*y - u*v) % 3 == 0 for (x, y), (u, v) in zip(PLANE, images)):
            yield images


def restriction(point):
    """Underlying object of a local 1+b module in the HJ29 basis."""
    x, y = point
    if not x and not y:
        support = ("0", "b")
    elif not x:
        support = ("a",)
    elif not y:
        support = ("c0",)
    else:
        support = (f"c{x*y % 3}",)
    return tuple(int(name in support) for name in LABELS)


def extension_matrices():
    """One matrix per triple in HJ29, retaining repeated matrices."""
    yield "diagonal", tuple(tuple(int(i == j) for j in ALL) for i in ALL)
    for images in isometries():
        pairings = [(restriction(x), restriction(y)) for x, y in zip(PLANE, images)]
        yield "intermediate", tuple(tuple(sum(l[i]*r[j] for l, r in pairings)
                                           for j in ALL) for i in ALL)
    columns = [(1, 1, n, 2-n) + (0,)*8 for n in range(3)]
    for left, right in product(columns, repeat=2):
        yield "factorised", tuple(tuple(x*y for y in right) for x in left)


def merge_equal_labels(matrix):
    """Impose just chi_a = chi_c0 on the formal character expression."""
    labels = [(0,), (1,), (2, 3)] + [(i,) for i in range(4, len(LABELS))]
    return tuple(tuple(sum(matrix[i][j] for i in left for j in right)
                       for right in labels) for left in labels)


def main():
    candidates = list(vacuum_candidates())
    modular = set(modular_invariants())
    triples = list(extension_matrices())
    counts = Counter(matrix for _, matrix in triples)
    print("Vacuum multiplicities (b, a, c0)", candidates)
    print("Matrices commuting with S and T", len(modular))
    print("Triples by family", dict(Counter(family for family, _ in triples)))
    print("Distinct matrices, including repeats only once", len(counts))
    print("Predicted matrices outside the modular list", len(set(counts) - modular))
    print("Modular candidates outside the predicted list", len(modular - set(counts)))
    print("Expressions after merging a and c0", len({merge_equal_labels(z) for z in counts}))


if __name__ == "__main__":
    main()
