"""Finite path and connectivity controls for A34 and A35."""
from collections import defaultdict, deque
from itertools import product
import unittest

try:
    import numpy as np
except ImportError:
    np = None


GRAPHS = {
    "A4": (4, [(0, 1), (1, 2), (2, 3)]),
    "E8": (8, [(j, j + 1) for j in range(6)] + [(2, 7)]),
    "parallel": (4, [(0, 1), (0, 1), (1, 2), (2, 3)]),
}


def path_operators(size, edges, start, n):
    adjacency = np.zeros((size, size))
    neighbors = defaultdict(list)
    for edge, (a, b) in enumerate(edges):
        adjacency[a, b] += 1
        adjacency[b, a] += 1
        neighbors[a].append((edge, b))
        neighbors[b].append((edge, a))
    eigenvalues, eigenvectors = np.linalg.eigh(adjacency)
    d, w = eigenvalues[-1], abs(eigenvectors[:, -1])
    paths = [((start,), ())]
    for _ in range(2 * n):
        paths = [(vertices + (b,), strand + (edge,))
                 for vertices, strand in paths
                 for edge, b in neighbors[vertices[-1]]]
    paths = [(vertices, strand) for vertices, strand in paths
             if vertices[-1] == start]
    v = np.zeros(len(paths))
    cups = []
    for gap in range(1, 2 * n):
        groups = defaultdict(list)
        cup = np.zeros((len(paths), len(paths)))
        for j, (vertices, strand) in enumerate(paths):
            if strand[gap - 1] == strand[gap]:
                key = strand[:gap - 1] + strand[gap + 1:]
                groups[key].append((j, np.sqrt(w[vertices[gap]] / w[vertices[gap - 1]])))
            if gap == 1 and strand[::2] == strand[1::2]:
                v[j] = np.prod(np.sqrt(w[list(vertices[1::2])] / w[start]))
        for group in groups.values():
            indices, coefficients = zip(*group)
            cup[np.ix_(indices, indices)] = np.outer(coefficients, coefficients)
        cups.append(cup)
    return d, w, adjacency * w / (d * w[:, None]), np.array(
        [vertices for vertices, _ in paths]), v, cups


def strip_connectivity(n, before, after):
    """Count closed strands and find distances between adjacent gap regions."""
    events = before + after
    width, slices = 2 * n, len(events) + 1
    strands = {(t, i): (t, i) for t in range(slices) for i in range(width)}
    regions = {(t, i): (t, i) for t in range(slices) for i in range(width + 1)}

    def root(links, point):
        while links[point] != point:
            point = links[point]
        return point

    def join(links, a, b):
        links[root(links, a)] = root(links, b)

    for t, gap in enumerate(events):
        for i in range(width):
            if i not in (gap - 1, gap):
                join(strands, (t, i), (t + 1, i))
        for row in (t, t + 1):
            join(strands, (row, gap - 1), (row, gap))
            join(regions, (row, gap - 1), (row, gap + 1))
        for i in range(width + 1):
            if i != gap:
                join(regions, (t, i), (t + 1, i))
    for row in (0, slices - 1):
        for i in range(0, width, 2):
            join(strands, (row, i), (row, i + 1))
            join(regions, (row, 0), (row, i + 2))
    neighbors = defaultdict(set)
    for t in range(slices):
        for i in range(width):
            a, b = root(regions, (t, i)), root(regions, (t, i + 1))
            neighbors[a].add(b)
            neighbors[b].add(a)
    exterior = root(regions, (0, 0))
    distance = {exterior: 0}
    queue = deque([exterior])
    while queue:
        a = queue.popleft()
        for b in neighbors[a] - distance.keys():
            distance[b] = distance[a] + 1
            queue.append(b)
    depths = [distance[root(regions, (len(before), i))] for i in range(width + 1)]
    primal = len({root(regions, (t, i)) for t, i in regions if i % 2 == 0})
    dual = len({root(regions, (t, i)) for t, i in regions if i % 2 == 1})
    return sum(point == parent for point, parent in strands.items()), primal, dual, depths


@unittest.skipIf(np is None, "requires numpy")
class StripLoopsTest(unittest.TestCase):
    def test_fixed_event_sandwiches(self):
        words = [()] + list(product(range(1, 4), repeat=1)) + list(product(range(1, 4), repeat=2))
        for name, (size, edges) in GRAPHS.items():
            with self.subTest(graph=name):
                start = 2
                d, _, p, heights, v, cups = path_operators(size, edges, start, 2)

                def evolve(word):
                    state = v
                    for gap in word:
                        state = cups[gap - 1] @ state
                    return state

                vectors = {word: evolve(word) for word in words}
                for before, after in product(words, repeat=2):
                    loops, primal, dual, depths = strip_connectivity(2, before, after)
                    imbalance = sum(1 if gap % 2 else -1 for gap in before + after)
                    self.assertEqual(loops, 2 + imbalance + 2 * (primal - 1))
                    self.assertEqual(primal + dual, loops + 1)
                    masses = vectors[before] * vectors[after[::-1]]
                    np.testing.assert_allclose(masses.sum(), d**loops, rtol=1e-12)
                    for gap, depth in enumerate(depths):
                        self.assertEqual(depth % 2, gap % 2)
                        actual = np.bincount(heights[:, gap], weights=masses, minlength=size)
                        expected = np.linalg.matrix_power(p, depth)[start]
                        np.testing.assert_allclose(actual / d**loops, expected, atol=1e-12)
                # Repeated cuts isolate the middle even gap from the wired exterior.
                self.assertEqual(strip_connectivity(2, (2,), (2,))[3][2], 2)
                self.assertLess((p @ p)[start, start], 1)

    def test_ground_line_and_stationary_floor(self):
        for name, (size, edges) in GRAPHS.items():
            for start in (1, 2):
                with self.subTest(graph=name, endpoint=start):
                    d, w, p, heights, v, cups = path_operators(size, edges, start, 2)
                    color_class = np.linalg.matrix_power(p, 2 * size)[start] > 0
                    stationary = w[start]**2 / np.sum(w[color_class]**2)
                    returns = [np.linalg.matrix_power(p, depth)[start, start]
                               for depth in range(0, 2 * size + 2, 2)]
                    self.assertGreaterEqual(min(returns), stationary - 1e-12)
                    odd = cups[0] + cups[2]
                    np.testing.assert_allclose(cups[0] @ cups[2], np.outer(v, v), atol=1e-12)
                    for beta in (0, 0.6, 1.0, 1.4):
                        eigenvalues, eigenvectors = np.linalg.eigh(odd + beta * cups[1])
                        self.assertGreater(eigenvalues[-1] - eigenvalues[-2], 1e-10)
                        ground = eigenvectors[:, -1]
                        self.assertGreater(abs(ground @ v) / d, 1e-10)
                        pinned = np.sum(ground[heights[:, 2] == start]**2)
                        self.assertGreaterEqual(pinned, stationary - 1e-12)
                        if beta == 0:
                            self.assertAlmostEqual(pinned, 1)
                            self.assertLess(stationary, pinned)
