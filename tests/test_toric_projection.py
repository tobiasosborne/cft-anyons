"""Exact binary checks of the local circuit and region algebras in L85.

Each bit of a Python integer stands for one edge. X and Z masks are
propagated separately. No exponentially large state vector is allocated.
"""
import unittest


def edge(n, x, y, direction):
    """Positive horizontal (0) or vertical (1) edge leaving (x, y)."""
    return 1 << (direction*n*n + (y % n)*n + x % n)


def cells(n):
    return ((x, y) for y in range(n) for x in range(n))


def star(n, x, y):
    return (edge(n, x, y, 0) ^ edge(n, x-1, y, 0)
            ^ edge(n, x, y, 1) ^ edge(n, x, y-1, 1))


def face(n, x, y):
    return (edge(n, x, y, 0) ^ edge(n, x, y+1, 0)
            ^ edge(n, x, y, 1) ^ edge(n, x+1, y, 1))


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            k = row.bit_length()
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    return len(pivots)


def doubling(n):
    """Return coarse-to-fine positions, ancilla stabilisers and CNOTs."""
    place, plus, zero, gates = {}, [], [], []
    m = 2*n
    for x, y in cells(n):
        for d in (0, 1):
            t = edge(m, 2*x, 2*y, d)
            g = edge(m, 2*x+1-d, 2*y+d, d)
            place[edge(n, x, y, d)] = g
            plus.append(t)
            gates.append((t, g))

    for colour in (0, 1):
        for x, y in cells(n):
            if (x+y) % 2 != colour:
                continue
            i, j = 2*x, 2*y
            h = [edge(m, i+1, j, 1), edge(m, i+1, j+1, 0),
                 edge(m, i+1, j+1, 1), edge(m, i, j+1, 0)]
            plus.append(h[0])
            zero.extend(h[1:])
            controls = [h[0]]
            for target, corner in zip(h[1:], [
                [edge(m, i+1, j, 0), edge(m, i+2, j, 1)],
                [edge(m, i+2, j+1, 1), edge(m, i+1, j+2, 0)],
                [edge(m, i, j+2, 0), edge(m, i, j+1, 1)],
            ]):
                controls.extend(corner)
                gates.extend((source, target) for source in controls)
    return place, plus, zero, gates


def embed(mask, place):
    return sum(target for old, target in place.items() if old & mask)


def apply(mask, gates, z=False):
    for control, target in gates:
        if z:
            control, target = target, control
        if mask & control:
            mask ^= target
    return mask


def strip_loops(n, row):
    return tuple(sum(edge(n, x, row, d) for x in range(n)) for d in (0, 1))


class ToricProjection(unittest.TestCase):
    def test_refined_stabiliser_groups_and_holonomies(self):
        for n in (4, 8):
            place, plus, zero, gates = doubling(n)
            m = 2*n
            positions = [*place.values(), *plus, *zero]
            self.assertEqual(len(set(positions)), 2*m*m)
            self.assertEqual(sum(positions), (1 << (2*m*m))-1)
            for generator, ancillary, is_z in [(star, plus, False), (face, zero, True)]:
                old = [embed(generator(n, x, y), place) for x, y in cells(n)]
                refined = [apply(s, gates, is_z) for s in old + ancillary]
                fine = [generator(m, x, y) for x, y in cells(m)]
                self.assertEqual(rank(fine), m*m-1)
                self.assertEqual(rank(refined), m*m-1)
                self.assertEqual(rank(refined + fine), m*m-1)
                # The row loop acts as the same bit or flip at either size.
                for row in (0, n-1):
                    loop = strip_loops(n, row)[int(not is_z)]
                    image = apply(embed(loop, place), gates, is_z)
                    for other in (0, 1, m//2, m-1):
                        translated = strip_loops(m, other)[int(not is_z)]
                        self.assertEqual(rank(fine + [image ^ translated]), m*m-1)
                        self.assertEqual(rank(fine + [translated]), m*m)

    def test_every_flatness_equation_including_last_corner(self):
        n = 4
        m = 2*n
        place, plus, _, gates = doubling(n)
        # Equality of linear maps can be tested on a binary basis.
        for old, source in [*place.items(), *((0, s) for s in plus)]:
            output = apply(source, gates)
            for x, y in cells(n):
                coarse = (old & face(n, x, y)).bit_count() % 2
                for i, j in cells(2):
                    small = face(m, 2*x+i, 2*y+j)
                    self.assertEqual((output & small).bit_count() % 2,
                                     coarse if i == j == 0 else 0)

    def test_supported_logical_paulis_modulo_stabilisers(self):
        for n in (4, 8):
            checks = [[g(n, x, y) for x, y in cells(n)] for g in (star, face)]

            def logical_bits(region):
                # Kernel of the commutation tests on supported Paulis.
                dim = 2*region.bit_count()
                for rows in checks:
                    dim -= rank(r & region for r in rows)
                    # Remove global stabilisers vanishing on the exterior.
                    dim -= rank(rows) - rank(r & ~region for r in rows)
                return dim

            for start in range(n):
                rows = {start, (start+1) % n}
                band = sum(edge(n, x, y, d) for y in rows for x in range(n)
                           for d in (0, 1))
                box = sum(edge(n, x, y, d) for y in rows for x in rows for d in (0, 1))
                self.assertEqual(logical_bits(band), 2)
                self.assertEqual(logical_bits(box), 0)
            self.assertEqual(logical_bits((1 << (2*n*n))-1), 4)


if __name__ == "__main__":
    unittest.main()
