"""Exact Wick coefficients for the two proposed half-E8 constraints (T15, T17).

Run python3 -B scripts/exceptional_chain.py [--terms] for a summary or the
complete list of nonzero quartic terms. Indices start at 1 in the output.
The bilinear coefficients multiply the free single-Majorana stress, and the
quartic coefficients multiply normal products in increasing index order.
This constructs the chiral input to the filter, not an exponentially large
matrix on the spin ring.
"""
import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations


# The calibrated three-form in the ordered Majorana basis of T17.
PHI = {(1, 2, 7): 1, (3, 4, 7): 1, (5, 6, 7): 1, (1, 3, 5): 1,
       (2, 3, 6): -1, (1, 4, 6): -1, (2, 4, 5): -1}


def orientation(indices):
    """Sign for moving a list of distinct indices to increasing order."""
    return (-1) ** sum(a > b for a, b in combinations(indices, 2))


def phi(i, j, k):
    return orientation((i, j, k)) * PHI.get(tuple(sorted((i, j, k))), 0)


@dataclass(frozen=True)
class AffineAction:
    """A frame for the sum of current squares in the basic form.

    A generator is i times a real skew matrix, specified above the diagonal.
    Multiply the sum over the possibly redundant frame by weight.
    """

    name: str
    real_count: int
    level: int
    dual_coxeter: int
    dimension: int
    generators: tuple
    weight: Fraction

    @property
    def charge(self):
        return Fraction(self.level * self.dimension, self.level + self.dual_coxeter)

    def stress(self):
        """Return the coefficients of T, before taking the difference D - T."""
        casimir = defaultdict(int)
        four = defaultdict(int)
        for upper in self.generators:
            # Q = sum A^2. The real skew matrices have A = i R, A^2 = R R^t.
            columns = defaultdict(dict)
            for (i, j), a in upper.items():
                columns[j][i] = a
                columns[i][j] = -a
            for col in columns.values():
                for i, a in col.items():
                    for j, b in col.items():
                        casimir[i, j] += a*b
            # The two possible pair orders contribute equally. Swapping the
            # order within either pair cancels that skew matrix's minus sign.
            for (pair, a), (other, b) in combinations(upper.items(), 2):
                indices = pair + other
                if len(set(indices)) == 4:
                    four[tuple(sorted(indices))] -= a*b*orientation(indices)
        if any(c for (i, j), c in casimir.items() if i != j):
            raise ValueError("the single-species formula requires diagonal Q")
        factor = self.weight / (self.level + self.dual_coxeter)
        two = tuple(factor * casimir[i, i] for i in range(1, self.real_count+1))
        return two, {q: factor * c for q, c in sorted(four.items()) if c}

    def penalty_density(self):
        """S = D - T. Spectators contribute their full free stresses."""
        two, four = self.stress()
        return tuple(1-x for x in two), {q: -x for q, x in four.items()}


def triplets(p=14, spectators=0):
    """Diagonal action on p copies of the real vector representation."""
    if p < 1 or spectators < 0:
        raise ValueError("need a positive number of triplets and nonnegative spectators")
    matrices = tuple({(3*r+i, 3*r+j): 1 for r in range(p)}
                     for i, j in combinations((1, 2, 3), 2))
    return AffineAction("SU(2)", 3*p+spectators, 2*p, 2, 3, matrices, Fraction(2))


def exceptional_seven(spectators=35):
    """G2 via the orthogonal projection onto the stabiliser of PHI.

    C contracts a two-form against PHI. C C^t = 3 I and the columns
    of 3 I - C^t C have frame operator 9 times the projection onto ker C.
    """
    if spectators < 0:
        raise ValueError("need nonnegative spectators")
    pairs = list(combinations(range(1, 8), 2))
    rows = [{pair: phi(i, *pair) for pair in pairs} for i in range(1, 8)]
    frame = []
    for pair in pairs:
        col = {}
        for other in pairs:
            value = 3 * (pair == other) - sum(r[pair]*r[other] for r in rows)
            if value:
                col[other] = value
        frame.append(col)
    return AffineAction("G2", 7+spectators, 1, 4, 14, tuple(frame), Fraction(1, 9))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--terms", action="store_true", help="print the individual coefficients")
    args = parser.parse_args()
    for edge, action in ((-1, triplets()), (1, exceptional_seven())):
        two, four = action.penalty_density()
        print(f"Edge {edge:+d}   {action.name} level {action.level}   c = {action.charge}")
        for coefficient in sorted(set(two)):
            indices = [i for i, x in enumerate(two, 1) if x == coefficient]
            print(f"  {coefficient} times the free stress of Majoranas {indices[0]}–{indices[-1]}")
        print(f"  {len(four)} quartics in S = D - T")
        if args.terms:
            for indices, coefficient in four.items():
                print("   ", *indices, "  ", coefficient)
    print("Also impose the edge +1 number current for Majoranas 9 and 10.")


if __name__ == "__main__":
    main()
