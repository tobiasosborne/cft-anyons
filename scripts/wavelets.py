"""Exact finite simulation of the two-site rotation circuit (standard library only).

This is a checking tool, not a proof.  It knows the gates and nothing about
wavelet filters, so tests can compare it with closed-form claims.

K is the field Q(√2,√3) with coordinates on 1, √2, √3, √6 (no floats anywhere).
A state is {sorted tuple of occupied sites: amplitude}.  A two-site rotation
[[c,-s],[s,c]] acts on 10/01 and as the identity on 00/11.  This is a statement
about this circuit only; it says nothing about anyon statistics.
"""
from fractions import Fraction

_W = (1, 2, 3, 6)  # e_m * e_n = _W[m & n] * e_{m ^ n}, bit 0 <-> √2, bit 1 <-> √3


class K:
    """Exact element of Q(√2,√3)."""

    def __init__(self, a=0, b=0, c=0, d=0):
        self.v = tuple(map(Fraction, (a, b, c, d)))

    @staticmethod
    def of(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, o):
        return K(*(x + y for x, y in zip(self.v, K.of(o).v)))

    __radd__ = __add__

    def __neg__(self):
        return K(*(-x for x in self.v))

    def __sub__(self, o):
        return self + (-K.of(o))

    def __mul__(self, o):
        r = [Fraction(0)] * 4
        for m, x in enumerate(self.v):
            for n, y in enumerate(K.of(o).v):
                r[m ^ n] += x * y * _W[m & n]
        return K(*r)

    __rmul__ = __mul__

    def __eq__(self, o):
        return self.v == K.of(o).v

    def __bool__(self):
        return any(self.v)

    def __repr__(self):
        return "K(" + ", ".join(map(str, self.v)) + ")"


SQ2, SQ3 = K(0, 1), K(0, 0, 1)
SQ6 = SQ2 * SQ3
Q = Fraction
THETA = ((SQ6 + SQ2) * Q(1, 4), (SQ6 - SQ2) * Q(1, 4))  # (cos, sin) of  π/12
PHI = (SQ3 * Q(1, 2), K(Q(-1, 2)))                       # (cos, sin) of -π/6


def gate(state, a, cs):
    """Apply the rotation (c, s) on sites (a, a+1) to every configuration."""
    c, s = cs
    out = {}

    def put(conf, amp):
        conf = tuple(sorted(conf))
        out[conf] = out.get(conf, K()) + amp

    for conf, amp in state.items():
        rest = tuple(x for x in conf if x not in (a, a + 1))
        left, right = a in conf, a + 1 in conf
        if left == right:                                  # 00 or 11
            put(conf, amp)
        elif left:                                         # 10 -> c·10 + s·01
            put(rest + (a,), amp * c)
            put(rest + (a + 1,), amp * s)
        else:                                              # 01 -> -s·10 + c·01
            put(rest + (a,), -s * amp)
            put(rest + (a + 1,), amp * c)
    return {k: v for k, v in out.items() if v}


def _layer(state, offset, rotation):
    """Only pairs touched by the input can change in a disjoint layer."""
    starts = {x - (x - offset) % 2 for conf in state for x in conf}
    for a in sorted(starts):
        state = gate(state, a, rotation)
    return state


def first(state, theta=THETA):
    """Pairs (2j, 2j+1) by θ."""
    return _layer(state, 0, theta)


def second(state, phi=PHI):
    """Pairs (2j-1, 2j) by φ."""
    return _layer(state, 1, phi)


def circuit(state, theta=THETA, phi=PHI):
    return second(first(state, theta), phi)


def pad(*coarse):
    """Coarse sites j occupy fine 2j. The odd fine sites are empty."""
    if len(set(coarse)) != len(coarse):
        raise ValueError("A cell can hold at most one particle")
    return {tuple(sorted(2 * j for j in coarse)): K(1)}
