import unittest
from collections import defaultdict
from fractions import Fraction

from scripts.haagerup_overlap import INV, ONE, ZERO, f, fusion


RHO = 3
ALLOWED_PAIRS = (4, 5)


def nullspace(rows, width):
    """Use fraction-free elimination on the exact Haagerup scalars."""
    rows = [list(row) for row in rows]
    pivots = []
    for column in range(width):
        start = len(pivots)
        index = next((i for i in range(start, len(rows)) if rows[i][column]), None)
        if index is None:
            continue
        rows[start], rows[index] = rows[index], rows[start]
        pivot = rows[start]
        for i in range(start + 1, len(rows)):
            row = rows[i]
            rows[i] = [pivot[column] * x - row[column] * y for x, y in zip(row, pivot)]
        pivots.append(column)

    for free in sorted(set(range(width)) - set(pivots)):
        vector = [ZERO] * width
        vector[free] = ONE
        for column, row in reversed(list(zip(pivots, rows))):
            value = sum((x * y for x, y in zip(row, vector)), ZERO)
            vector = [row[column] * x for x in vector]
            vector[column] = -value
        yield vector


def extend_kernel(previous):
    """Append a strand and impose the last pair's cap and merge in the left tree."""
    candidates = defaultdict(list)
    for vector in previous:
        total = next(iter(vector))[-1]
        for output in fusion(total, RHO):
            candidates[output].append({path + (output,): x for path, x in vector.items()})

    for output, basis in candidates.items():
        rows = {}
        for column, vector in enumerate(basis):
            for path, coefficient in vector.items():
                prefix = path[:-2]
                for channel in (0, RHO):
                    overlap = f(prefix[-1], RHO, RHO, output, path[-2], channel)
                    if overlap:
                        row = rows.setdefault((prefix, channel), [ZERO] * len(basis))
                        row[column] += coefficient * overlap
        for kernel_vector in nullspace(rows.values(), len(basis)):
            combined = defaultdict(lambda: ZERO)
            for factor, vector in zip(kernel_vector, basis):
                for path, coefficient in vector.items():
                    combined[path] += factor * coefficient
            yield {path: x for path, x in combined.items() if x}


class BranchingAlgebraTest(unittest.TestCase):
    def test_occupied_kernel_disappears_at_six(self):
        kernel = [{(RHO, charge): ONE} for charge in ALLOWED_PAIRS]
        for sites, totals in [(3, [1, 2, 4, 5]), (4, [RHO]), (5, [0]), (6, [])]:
            kernel = list(extend_kernel(kernel))
            self.assertEqual(sorted(next(iter(vector))[-1] for vector in kernel), totals, sites)

    def test_spectator_mark_from_squared_bond(self):
        # Diagonals of T² on 00, a fixed mixed placement, the occupied
        # unit channel, the occupied rho channel, and the other channels.
        c2 = Fraction(1, 16) ** 2
        vacant = cup = c2 + 1
        mixed = c2 + 3**2 + Fraction(1, 2)
        branch = c2 + Fraction(1, 2) + Fraction(1, 2)
        other = c2
        occupied_partial_trace = cup * INV * INV + (branch + 2 * other) * INV

        # Compress q+_12 T²_23 q-_12. Site 1 kills the crossed 00/cup terms.
        # Its squared coefficients separate vacancy from occupation on site 3.
        vacancy_coefficient = ONE * ((vacant - mixed) / 2)
        occupied_coefficient = (mixed - occupied_partial_trace) / 2
        self.assertNotEqual(
            vacancy_coefficient * vacancy_coefficient,
            occupied_coefficient * occupied_coefficient,
        )
