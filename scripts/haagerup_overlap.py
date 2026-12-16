"""Exact four-b recoupling in the centre of H3, with intrinsic labels.

Use the real transparent gauge of Huang and Lin (2007.00670, Sections
4 and 5.2.2). All square roots have the positive embedding. No data files,
numerical matrices or complex choices of bases in the centre are needed.
"""
from fractions import Fraction as Q
from functools import cache
from itertools import product


# Monomial masks use S=sqrt(13), U=sqrt(d), V=sqrt(6+6*S), T=sqrt((11*S-39)/2).
# Multiplication reduces equal generators without a minimal-polynomial oracle.
SQUARES = {1: (13, 0), 2: (Q(3, 2), Q(1, 2)), 4: (6, 6), 8: (Q(-39, 2), Q(11, 2))}


class Scalar(tuple):
    """Sorted sparse rational coefficients in the sixteen monomials."""

    def __add__(self, other):
        return add(self, scalar(other))

    __radd__ = __add__

    def __mul__(self, other):
        return multiply(self, scalar(other))

    __rmul__ = __mul__

    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __truediv__(self, integer):
        return self * Q(1, integer)


def scalar(n):
    if isinstance(n, Scalar):
        return n
    return Scalar(((0, Q(n)),)) if n else Scalar()


@cache
def add(a, b):
    if not a:
        return b
    if not b:
        return a
    z = dict(a)
    for i, t in b:
        z[i] = z.get(i, 0) + t
    return Scalar((i, t) for i, t in sorted(z.items()) if t)


@cache
def monomial(i, j):
    both = i & j
    if not both:
        return Scalar(((i ^ j, Q(1)),))
    bit = both & -both
    a, b = SQUARES[bit]
    r = monomial(i ^ bit, j ^ bit)
    return r * a + r * S * b if b else r * a


@cache
def multiply(a, b):
    if not a or not b:
        return ZERO
    z = {}
    for i, t in a:
        for j, v in b:
            for k, w in monomial(i, j):
                z[k] = z.get(k, 0) + t*v*w
    return Scalar((i, t) for i, t in sorted(z.items()) if t)


ZERO, ONE = scalar(0), scalar(1)
S, U, V, T = (monomial(i, 0) for i in SQUARES)
D = (3+S)/2
INV = D-3
G, R = (0, 1, 2), (3, 4, 5)
ALL, B = G+R, (0,)+R


@cache
def fusion(i, j):
    if i in G:
        return ((i+j) % 3 + 3*(j in R),)
    if j in G:
        return ((i-j) % 3 + 3,)
    return ((i-j) % 3,)+R


x, y, z, w = (2-S)/3, (5-S-V)/12, (5-S+V)/12, (1+S)/6
TABLE = ((x, y, z), (y, z, w), (z, w, y))


@cache
def f(i, j, k, l, p, q):
    """((ij)_p k)_l -> (i (jk)_q)_l."""
    if (p not in fusion(i, j) or q not in fusion(j, k)
            or l not in fusion(p, k) or l not in fusion(i, q)):
        return ZERO
    if min(i, j, k, l) < 3:
        return ONE
    if min(p, q) < 3:
        return INV if max(p, q) < 3 else U*INV
    return TABLE[(l-k+j-i) % 3][(p+q-i-k) % 3]


# Our half-braiding on B = 1 + rho + alpha rho + alpha^2 rho.
h = (S-1)*V/24
e, g, k = (19-5*S)/12, (1+S)/12, (5-S)/6
CROSS = (((7-2*S)/3, e+h, e-h), (g+h, k, g-h), (g-h, g+h, k))


@cache
def crossing(y, total, i, j):
    """Matrix of B y -> y B at total, with input summand i and output j."""
    if total not in fusion(i, y) or total not in fusion(y, j):
        return ZERO
    if y in G or total in G:
        return ONE
    if i == 0 or j == 0:
        return -INV*INV if i == j else T
    return CROSS[(total-y) % 3][(i+j+y) % 3]


def unitary(rows):
    if not rows or len(rows) != len(rows[0]):
        raise AssertionError("matrix is not square")
    for a, left in enumerate(rows):
        for b, right in enumerate(rows):
            if sum((i*j for i, j in zip(left, right)), ZERO) != scalar(a == b):
                raise AssertionError("non-orthogonal columns")


def check_pentagons():
    count = 0
    for a, b, c, u in product(ALL, repeat=4):
        left = [p for p in fusion(a, b) if u in fusion(p, c)]
        right = [q for q in fusion(b, c) if u in fusion(a, q)]
        if left or right:
            unitary([[f(a, b, c, u, p, q) for q in right] for p in left])
    for a, b, c, d in product(ALL, repeat=4):
        for p in fusion(a, b):
            for q in fusion(p, c):
                for u in fusion(q, d):
                    for y in fusion(c, d):
                        for z in fusion(b, y):
                            if u not in fusion(a, z):
                                continue
                            short = f(p, c, d, u, q, y)*f(a, b, y, u, p, z)
                            long = sum(f(a, b, c, q, p, j)*f(a, j, d, u, q, z)
                                       * f(b, c, d, z, j, y) for j in fusion(b, c))
                            if short != long:
                                raise AssertionError((a, b, c, d, p, q, u, y, z))
                            count += 1
    return count


def check_crossings():
    count = 0
    for y, t in product(ALL, repeat=2):
        ins = [i for i in B if t in fusion(i, y)]
        outs = [j for j in B if t in fusion(y, j)]
        if ins or outs:
            unitary([[crossing(y, t, i, j) for j in outs] for i in ins])
    for x, y, i, j in product(ALL, ALL, B, B):
        for r, s in product(fusion(x, y), repeat=2):
            for t in fusion(i, r):
                if t not in fusion(s, j):
                    continue
                direct = crossing(r, t, i, j) if r == s else ZERO
                split = ZERO
                for p in fusion(i, x):
                    for q in fusion(y, j):
                        outer = f(i, x, y, t, p, r)*f(x, y, j, t, s, q)
                        if outer:
                            split += outer * sum(crossing(x, p, i, b)*f(x, b, y, t, p, q)
                                                * crossing(y, q, b, j) for b in B)
                if direct != split:
                    raise AssertionError((x, y, i, j, r, s, t))
                count += 1
    return count


@cache
def pair_basis(v):
    return [(i, j) for i in B for j in B if v in fusion(i, j)]


def transported(g, y, v, j, c, e):
    """Cross the input pair ((i j)_g y)_t to (y (c e)_v)_t."""
    i, t = 3+(j+g) % 3, fusion(g, y)[0]
    return sum(f(i, j, y, t, g, p)*crossing(y, p, j, e)*f(i, y, e, t, r, p)
               * crossing(y, r, i, c)*f(y, c, e, t, r, v)
               for p in fusion(j, y) for r in fusion(i, y))


def projection_columns(g):
    """First and last unit-input columns of a positive multiple of P_X.

    For g=0 the zero-sum vector selects c_0. For g=1 the fixed vector
    selects a. The average over y makes the scale common to all three v.
    """
    if g not in (0, 1):
        raise ValueError('use g=0 for c_0 or g=1 for a')
    coeff = (1, 0, -1) if g == 0 else (1, 1, 1)
    left, right = {}, {}
    scales = []
    for v in R:
        vectors = []
        for y in R:
            vectors.append({(c, e): sum(z*transported(g, y, v, j, c, e)
                                        for j, z in zip(R, coeff))
                            for c, e in pair_basis(v)})
        scale = sum(k*k for vec in vectors for k in vec.values())
        if not scale:
            raise AssertionError("zero carrier")
        scales.append(scale)
        for i, j in pair_basis(v):
            left[i, j, v] = sum(b[i, j]*b[0, v] for b in vectors)
            right[v, i, j] = sum(b[i, j]*b[v, 0] for b in vectors)
        # Exact rank one from a nonzero column, checked without divisions.
        for b in vectors:
            for i, j in pair_basis(v):
                if left[0, v, v]*b[i, j] != left[i, j, v]*b[0, v]:
                    raise AssertionError("carrier dimension")
        if not left[0, v, v]:
            raise AssertionError("zero reference column")
    if len(set(scales)) != 1:
        raise AssertionError("normalisation varies with the simple")
    return left, right, scales[0]


def overlap(g):
    left, right, scale = projection_columns(g)
    norm = sum(v*v for v in left.values())
    if not norm or norm != sum(v*v for v in right.values()):
        raise AssertionError("inconsistent channel norms")
    if norm*D*D*D != (1+D*D)*scale*scale:
        raise AssertionError("unexpected partial trace")
    inner = sum(left[k]*right.get(k, ZERO) for k in left)
    expected = (74-20*S)/3 if g == 0 else (36-10*S)/3
    if inner != expected*norm:
        raise AssertionError("wrong channel overlap")
    return expected


if __name__ == "__main__":
    print("Hexagon entries", check_crossings())
    print("Pentagon entries", check_pentagons())
    for g, label in ((0, "c_0"), (1, "a")):
        print(label, "coefficients of 1, sqrt(13) in the real overlap",
              *(str(q) for _, q in overlap(g)))
