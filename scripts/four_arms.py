"""Exact local action of the 3^Z4 trial in PR32. No diagonalisation.

Number the four tips 0..3, the inner even vertices 4..7, the outer odd
vertices 8..11 and the central vertex 12. A closed path starts at an even
vertex and omits the repeated last vertex. Blocks start at 0, 4, 8, ...

Each basis vector here is the unit vector of PR32 times the square root
of its mass (the product of the vertex weights). Thus an operator matrix
is D^{-1} L D for D = diag(sqrt(mass)), with a weighted scalar product.
The rescaling removes square roots from the local arithmetic. ring_terms
returns the two columns of the heat generator in units of delta, namely
(sum U_i / delta, sum Z_j). Combine with coefficient lambda / delta.
The PR20 scalar -N/delta^2 in these units is omitted.

Run python3 -B -m scripts.four_arms for the local path counts.
"""

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from math import prod


@dataclass(frozen=True)
class Scalar:
    """a + b phi + (c + d phi) t, phi^2 = phi + 1 and t = i sqrt(phi)."""

    a: int | Fraction = 0
    b: int | Fraction = 0
    c: int | Fraction = 0
    d: int | Fraction = 0

    def __bool__(self):
        return bool(self.a or self.b or self.c or self.d)

    def conjugate(self):
        return Scalar(self.a, self.b, -self.c, -self.d)

    def __neg__(self):
        return Scalar(-self.a, -self.b, -self.c, -self.d)

    def __add__(self, other):
        if not isinstance(other, Scalar):
            return Scalar(self.a + other, self.b, self.c, self.d)
        return Scalar(self.a + other.a, self.b + other.b,
                      self.c + other.c, self.d + other.d)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        a, b, c, d = self.a, self.b, self.c, self.d
        if not isinstance(other, Scalar):
            return Scalar(a*other, b*other, c*other, d*other)
        e, f, g, h = other.a, other.b, other.c, other.d
        u = c*h + d*g + d*h
        return Scalar(a*e + b*f - u,
                      a*f + b*e + b*f - c*g - d*h - u,
                      a*g + b*h + c*e + d*f,
                      a*h + b*g + b*h + c*f + d*e + d*f)

    __rmul__ = __mul__


ONE, PHI = Scalar(1), Scalar(0, 1)
D = 1 + 2*PHI
K = (PHI - 1) * Fraction(1, 2)  # 1/(d-1)
INV_D = D - 4
INV_Q = K * (PHI - 1)  # 1/(d+1)
ZETA = Scalar(0, -1, 1)  # z of Izumi, with positive imaginary part
CENTRE = 12
EVEN = range(8)
WEIGHT = (ONE,)*4 + (D,)*4 + (ONE,)*4 + (D-1,)
# Inverse sum of the weights at neighbours of each vertex.
NORMALISE = (ONE,)*4 + (INV_D,)*4 + (INV_Q,)*4 + (INV_D * Fraction(1, 4),)


def neighbours(v):
    if v == CENTRE:
        return (4, 5, 6, 7)
    if 8 <= v < 12:
        return (v-8, v-4)
    if 4 <= v < 8:
        return (v+4, CENTRE)
    if 0 <= v < 4:
        return (v+8,)
    raise ValueError(f"Unknown vertex {v}")


def arm_shift(path, amount=2, sign=1):
    """The default adds two, and (amount=0, sign=-1) is time reversal's permutation."""
    return tuple(v if v == CENTRE else v - v % 4 + (sign*v + amount) % 4 for v in path)


def paths(start, steps):
    """Open graph paths, including both endpoints."""
    if steps == 0:
        yield (start,)
    else:
        for v in neighbours(start):
            for tail in paths(v, steps-1):
                yield (start,) + tail


def mass(path):
    return prod((WEIGHT[v] for v in path), start=ONE)


def cup(path, j):
    """Column of U_j/delta at a middle vertex. The end positions wrap."""
    a = path[j-1]
    if a != path[(j+1) % len(path)]:
        return {}
    coefficient = NORMALISE[a] * WEIGHT[path[j]]
    return {path[:j] + (b,) + path[j+1:]: coefficient for b in neighbours(a)}


def act(column, vector):
    """Apply a sparse column rule to a finite vector."""
    out = defaultdict(Scalar)
    for path, coefficient in vector.items():
        for target, amplitude in column(path).items():
            out[target] += coefficient * amplitude
    return {p: x for p, x in out.items() if x}


@cache
def _kernel(path, r):
    # Jones-Wenzl recursion in the normalised projections, r = 1,...,4.
    if r == 1:
        return {path: ONE}
    previous = _kernel(path, r-1)
    middle = act(lambda p: cup(p, r-1), previous)
    removed = act(lambda p: _kernel(p, r-1), middle)
    factor = (ONE, (D+1)*INV_D, D*K)[r-2]
    result = previous.copy()
    for p, x in removed.items():
        result[p] = result.get(p, Scalar()) - factor*x
    return {p: x for p, x in result.items() if x}


def kernel(path):
    """Column of the common kernel projection on one four-step block."""
    return _kernel(path, 4).copy()


@cache
def _channel_vector(start, stop):
    """PR32 (1) after dividing by sqrt(mass of internal vertices).

    Multiply by sqrt(d)(d-1)/k for equal endpoints and d(d-1)/k
    otherwise. Each replacement of a central odd vertex by a leaf
    contributes -(d-1) in this metric. Return the inverse squared
    norm as well.
    """
    i, c = start % 4, (stop - start) % 4
    z, bar = ZETA, ZETA.conjugate()
    rows = ((-INV_D, -ONE, D-2, -ONE),
            (-bar, bar, z, -z),
            (ONE, -bar*bar, ONE, -z*z),
            (-z, -bar, bar, z))
    v = {}
    for p in paths(start, 4):
        if p[-1] != stop:
            continue
        if p[2] < 4:
            v[p] = (D-1)*(D-1)
        else:
            x = rows[c][(p[2]-i) % 4]
            for odd in (p[1], p[3]):
                if odd != CENTRE:
                    x *= 1-D
            v[p] = x
    return v, K*K*K*K * INV_D * (INV_D if c else ONE)


def channel(path):
    """Column of p_{r_2} with outer heights fixed."""
    start, stop = path[0], path[-1]
    if min(start, stop) < 4:
        if max(start, stop) >= 4 and (start-stop) % 4 == 2:
            return {path: ONE}
        return {}
    v, inv_norm = _channel_vector(start, stop)
    scale = inv_norm * mass(path[1:-1]) * v[path].conjugate()
    return {p: x*scale for p, x in v.items()}


def contrast(path):
    """Column of the inversion-invariant splitting Z, before multiplying by lambda."""
    result = channel(path)
    for p, x in kernel(path).items():
        result[p] = result.get(p, Scalar()) - Fraction(1, 3)*x
    return {p: x for p, x in result.items() if x}


def ring_terms(path):
    """Return two sparse columns on a closed walk of length 4N, N even."""
    n = len(path)
    if (n < 8 or n % 8 or path[0] not in EVEN
            or any(v not in neighbours(path[i-1]) for i, v in enumerate(path))):
        raise ValueError("Expected an even-based closed graph walk of length 8k, k >= 1")
    base, extra = defaultdict(Scalar), defaultdict(Scalar)
    for j in range(n):
        for p, x in cup(path, j).items():
            base[p] += x
    closed = path + (path[0],)
    for j in range(0, n, 4):
        for p, x in contrast(closed[j:j+5]).items():
            extra[path[:j] + p[:4] + path[j+4:]] += x
    return tuple({p: x for p, x in part.items() if x} for part in (base, extra))


if __name__ == "__main__":
    for start in (0, 4):
        blocks = list(paths(start, 4))
        print(f"Start {start}, {len(blocks)} four-step paths, "
              f"{sum(bool(channel(p)) for p in blocks)} meeting the selected channel.")
