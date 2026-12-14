"""Disk colouring check for H16 on E8 and A29 in the same exact number field.

Use the diagonal similarity of test_flux. A region contributes its Perron
weight once, regardless of how many gaps of the boundary it meets.
"""
import unittest
from math import prod

if __package__:
    from .test_flux import NBR, DIM, X, ZERO, ONE, inverse
else:
    from test_flux import NBR, DIM, X, ZERO, ONE, inverse


def pairings(points):
    """Enumerate planar pairings by resolving the chord from the first point."""
    if not points:
        yield {}
        return
    i = points[0]
    for k in range(1, len(points), 2):
        j = points[k]
        for inside in pairings(points[1:k]):
            for outside in pairings(points[k+1:]):
                yield {i: j, j: i, **inside, **outside}


def regions(pair):
    # The gap following i shares a region with the gap preceding its partner.
    rest = set(pair)
    blocks = []
    while rest:
        orbit, i = [], min(rest)
        while i in rest:
            rest.remove(i)
            orbit.append(i)
            i = (pair[i] - 1) % len(pair)
        blocks.append(orbit)
    return blocks


def closed_paths(neighbours, n):
    def extend(path):
        if len(path) == n:
            if path[0] in neighbours[path[-1]]:
                yield path
            return
        for b in neighbours[path[-1]]:
            yield from extend(path + (b,))
    for a in range(len(neighbours)):
        yield from extend((a,))


def loops(left, right):
    """Components when the disks are glued by corresponding boundary points."""
    unseen = set(range(len(left)))
    count = 0
    while unseen:
        stack = [min(unseen)]
        count += 1
        while stack:
            i = stack.pop()
            if i in unseen:
                unseen.remove(i)
                stack.extend((left[i], right[i]))
    return count


class Disk(unittest.TestCase):
    def test_six_points_including_seam(self):
        # A_29 has the same Perron eigenvalue as E_8. Generate its weights
        # by the path recurrence instead of using a table or sines.
        line = [[b for b in (a-1, a+1) if 0 <= b < 29] for a in range(29)]
        dims = [ONE, X]
        for _ in range(27):
            dims.append(X * dims[-1] - dims[-2])
        self.assertEqual(X * dims[-1], dims[-2])
        n = 6
        patterns = list(pairings(list(range(n))))
        self.assertEqual(len(patterns), 5)
        for neighbours, d in ((NBR, DIM), (line, dims)):
            vectors = {}
            paths = list(closed_paths(neighbours, n))
            for pair in patterns:
                faces = regions(pair)
                self.assertEqual(len(faces), 1 + n // 2)
                vectors[tuple(map(pair.get, range(n)))] = {
                    path: prod((d[path[f[0]]] for f in faces), start=ONE)
                    for path in paths
                    if all(len({path[i] for i in f}) == 1 for f in faces)
                }

            for pattern, vector in vectors.items():
                self.assertTrue(vector)
                for i in range(n):
                    j = (i + 1) % n
                    a, b = pattern[i], pattern[j]
                    target = list(pattern)
                    if a != j:
                        target[i], target[j], target[a], target[b] = j, i, b, a
                    expected = vectors[tuple(target)]
                    factor = X if a == j else ONE
                    # Multiply both sides by the outer weight to avoid division.
                    image = {}
                    for path, c in vector.items():
                        if path[i-1] != path[j]:
                            continue
                        for h in neighbours[path[j]]:
                            out = path[:i] + (h,) + path[i+1:]
                            image[out] = image.get(out, ZERO) + d[h] * c
                    self.assertEqual(image, {p: d[p[j]] * factor * c
                                             for p, c in expected.items()})

            # Undo the similarity on both vectors at once. Fixing a
            # marked gap selects its parity, so no extra factor of two.
            inv = [inverse(weight) for weight in d]
            metric = {p: prod((inv[a] for a in p), start=ONE) for p in paths}
            for left, v in vectors.items():
                for right, w in vectors.items():
                    inner = {p: v[p] * w[p] * metric[p] for p in v.keys() & w.keys()}
                    weight = prod([X] * loops(left, right), start=ONE)
                    for j in (0, 1, n - 1):
                        marked = [ZERO] * len(d)
                        for path, c in inner.items():
                            a = path[j]
                            marked[a] = marked[a] + c
                        self.assertEqual(marked, [weight * b * b for b in d])
