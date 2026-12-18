"""One spectral face on the six-label Haagerup site (A101 and A102).

Labels 0,1,2 are the invertibles. Labels 3,4,5 are the three translates
of rho. Row and column indices for total charge c are pairs(c). Use the
HJ10 associator when combining blocks on overlapping pairs of sites.

Run python3 -m scripts.sum_vertex for the block sizes and couplings.
"""

from functools import cache
from itertools import product
from math import acosh, sqrt

import numpy as np

from scripts import haagerup_overlap as h

RHO_DIM = (3 + sqrt(13)) / 2
SITE_DIM = 3 * (1 + RHO_DIM)
LOOP = sqrt(SITE_DIM)
CROSSING = acosh(LOOP / 2)


@cache
def pairs(c):
    """Ordered input or output labels within total c in the fusion basis."""
    if c not in h.ALL:
        raise ValueError("the total label must belong to range(6)")
    return tuple((a, b) for a, b in product(h.ALL, repeat=2) if c in h.fusion(a, b))


def multiplication(a, b, c):
    """Real entries of the normalised associative multiplication in A102."""
    if c not in h.fusion(a, b):
        return 0.0
    if a in h.G or b in h.G:
        return 1.0
    if c in h.G:
        return sqrt(RHO_DIM)
    return sqrt((RHO_DIM - 1) / 3)


def _terms(c):
    m = np.array([multiplication(a, b, c) for a, b in pairs(c)])
    vacancies = np.array([(a == 0) + (b == 0) for a, b in pairs(c)])
    return np.outer(m, m) / SITE_DIM, vacancies


def _cup_factor(t, projector):
    f = np.sinh(t) / np.sinh(CROSSING - t)
    return np.eye(len(projector)) + (LOOP * f) * projector


def vertex(c, t, s=0):
    """W_s(t) on the c block. Avoid the poles of the spectral factors."""
    projector, vacancies = _terms(c)
    q = np.sinh(CROSSING + t) / np.sinh(CROSSING - t)
    left = _cup_factor(t + s, projector)
    right = _cup_factor(t - s, projector)
    return (left * (q ** vacancies)) @ right


def bond(c, s=0):
    """The two-site interaction -W_s'(0), Hermitian for imaginary s."""
    projector, vacancies = _terms(c)
    slope = 1 / np.tanh(CROSSING + s) + 1 / np.tanh(CROSSING - s)
    left = _cup_factor(s, projector)
    right = _cup_factor(-s, projector)
    return -2 * slope * projector - (LOOP / np.sinh(CROSSING)) * (
        (left * vacancies) @ right
    )


if __name__ == "__main__":
    print(f"loop = {LOOP:.9f}    crossing = {CROSSING:.9f}")
    for total in h.ALL:
        block = bond(total)
        off_diagonal = np.abs(block[~np.eye(len(block), dtype=bool)])
        print(f"total {total}    size {len(block):2d}    "
              f"smallest off-diagonal magnitude {off_diagonal.min():.9f}")
