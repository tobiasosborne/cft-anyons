"""Six vacancy-preserving central lifts of the pure two-site Haagerup word.

An entry is the tuple of its coefficients in the powers q^0 through q^5.
Choose any q=exp(2*pi*i*r/13) with r in RESIDUES. The coefficients are
real radicals in the convention of haagerup_overlap. Identities are checked
simultaneously for all six choices, using exact rational arithmetic.
"""

from functools import cache
from itertools import product

from scripts import haagerup_overlap as h


RESIDUES = (1, 3, 4, 9, 10, 12)
# Product of X-q over the six roots, in ascending order, leading one omitted.
A, B = (1 - h.S)/2, -(1 + h.S)/2
MODULUS = (h.ONE, A, h.scalar(2), B, h.scalar(2), A)
ZERO = (h.ZERO,)*6
ONE = (h.ONE,) + ZERO[1:]


def reduce_powers(values):
    c = list(values) + [h.ZERO]*max(0, 6-len(values))
    while len(c) > 6:
        t = c.pop()
        for j, a in enumerate(MODULUS):
            c[j-6] -= t*a
    return tuple(c)


@cache
def power(p):
    return reduce_powers([h.ZERO]*(p % 13) + [h.ONE])


@cache
def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


@cache
def scale(a, x):
    return tuple(a*b for b in x)


@cache
def multiply(x, y):
    coeff = [h.ZERO]*11
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                if b:
                    coeff[i+j] += a*b
    return reduce_powers(coeff)


@cache
def adjoint(x):
    result = ZERO
    for i, a in enumerate(x):
        result = add(result, scale(a, power(-i)))
    return result


def entries(sign):
    """Terms for a choice of sign of V in the *entry* formulas alone."""
    y, z = (h.y, h.z) if sign == 1 else (h.z, h.y)
    w = h.w
    a = (h.ONE/2) + sign*(h.S-3)*h.V/24
    return (
        add(scale(-a, add(power(2), power(9))), scale(w-a, add(power(5), power(6)))),
        add(reduce_powers([h.ZERO, -z, z+w-1+a, y, z]), scale(-y, power(10))),
        add(scale(y, power(5)), scale(z, power(6))),
    )


FIRST, SECOND = entries(1), entries(-1)
PHASE = power(-2)
TABLE = (
    (add(add(ONE, PHASE), scale(h.w, add(power(5), power(6)))), FIRST[0], SECOND[0]),
    (FIRST[1], FIRST[2], multiply(PHASE, adjoint(SECOND[1]))),
    (SECOND[1], multiply(PHASE, adjoint(FIRST[1])), SECOND[2]),
)


@cache
def crossing(y, total, i, j):
    """(1 + sum r_i) y -> y (1 + sum r_j) at a specified total label."""
    if total not in h.fusion(i, y) or total not in h.fusion(y, j):
        return ZERO
    if i == 0 or j == 0:
        return ONE if i == j else ZERO
    if y in h.G:
        return ONE
    if total in h.G:
        return PHASE
    return TABLE[(total-y) % 3][(i+j+y) % 3]


def check_unitarity(braid=crossing):
    count = 0
    for y, t in product(h.ALL, repeat=2):
        ins = [i for i in h.B if t in h.fusion(i, y)]
        outs = [j for j in h.B if t in h.fusion(y, j)]
        if len(ins) != len(outs):
            raise AssertionError(("shape", y, t))
        for i, l in product(ins, repeat=2):
            inner = ZERO
            for j in outs:
                inner = add(inner, multiply(adjoint(braid(y, t, i, j)), braid(y, t, l, j)))
            if inner != (ONE if i == l else ZERO):
                raise AssertionError(("unitarity", y, t, i, l))
            count += 1
    return count


def check_hexagons(braid=crossing):
    """Compare paths through every pair of simple channels, also off diagonal."""
    count = 0
    for x, y, i, j in product(h.ALL, h.ALL, h.B, h.B):
        for p, q in product(h.fusion(i, x), h.fusion(y, j)):
            for t in h.fusion(p, y):
                if t not in h.fusion(x, q):
                    continue
                direct, split = ZERO, ZERO
                for r in h.fusion(x, y):
                    edge = h.f(i, x, y, t, p, r)*h.f(x, y, j, t, r, q)
                    if edge:
                        direct = add(direct, scale(edge, braid(r, t, i, j)))
                for k in h.B:
                    weight = h.f(x, k, y, t, p, q)
                    if weight:
                        term = multiply(braid(x, p, i, k), braid(y, q, k, j))
                        split = add(split, scale(weight, term))
                if split != direct:
                    raise AssertionError(("hexagon", x, y, i, j, p, q, t))
                count += 1
    return count


if __name__ == "__main__":
    print(f"{check_unitarity()} inner products and {check_hexagons()} hexagon entries"
          f" for each of {len(RESIDUES)} lifts")
