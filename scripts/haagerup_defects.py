"""Haagerup diagonal defect sectors from the centre and the chiral top table.

The labels d_j are indexed by twists 6 j^2/13 modulo one. All arithmetic
after the source inputs is integral or rational. This is a consequence of
the proposed defect interpretation, not a diagonalisation of a lattice.
"""
from collections import Counter
from fractions import Fraction
from itertools import product


LABELS = ("0", "b", "a", "c0", "c1", "c2", "d1", "d2", "d3", "d4", "d5", "d6")
WEIGHTS = tuple(Fraction(t, 39) for t in (0, 39, 39, 39, 13, 26, 18, 33, 45, 15, 21, 24))
TOPS = (1, 80, 81, 81, 3, 27, 7, 42, 119, 5, 13, 14)
ALL = range(len(LABELS))


def fusion(x, y, z):
    """N_xy^z for three self-dual labels in the order LABELS. See HJ21."""
    if any(t not in ALL for t in (x, y, z)):
        raise ValueError("use a label index in 0..11")
    i, j, k = sorted((x, y, z))
    if i == 0:
        return int(j == k)
    if i == 1:                       # b b *, b A *, b d d
        if j == 1:
            return 1
        if k < 6:
            return 1 + (j == k)
        return int(j != k)
    if i < 6:                        # A A A, or A d *
        if k < 6:
            return 1 + (len({i, j, k}) != 2)
        return 1
    # d d d. Subtract the occurrences of ±k in the two sign orbits.
    a, b, c = i-5, j-5, k-5
    return 1 - sum(u % 13 in (c, 13-c) for u in (a+b, a-b))


def sector(z):
    """Iterate (left, right, number of copies) for an incoming defect z."""
    for j, i in product(ALL, repeat=2):
        multiplicity = fusion(i, z, j)
        if multiplicity:
            yield j, i, multiplicity


def ground(z):
    """Minimum energy, degeneracy and contributing ordered pairs with copies."""
    levels = Counter()
    pairs = {}
    for j, i, m in sector(z):
        energy = WEIGHTS[j] + WEIGHTS[i]
        levels[energy] += m * TOPS[j] * TOPS[i]
        pairs.setdefault(energy, []).append((LABELS[j], LABELS[i], m))
    energy = min(levels)
    return energy, levels[energy], pairs[energy]


def phases(z):
    """Fractional spins in R/Z, recorded as rationals in [0,1)."""
    return {(WEIGHTS[j] - WEIGHTS[i]) % 1 for j, i, _ in sector(z)}


def main():
    print("input  copies   spins    lowest   dimension   contributing (left,right) with multiplicity")
    for z in ALL:
        n = sum(m for _, _, m in sector(z))
        energy, multiplicity, pairs = ground(z)
        print(f"{LABELS[z]:>5}  {n:6}  {len(phases(z)):6}  {str(energy):>8}"
              f"  {multiplicity:10}   " + " + ".join(f"{m}({j},{i})" for j, i, m in pairs))


if __name__ == "__main__":
    main()
