"""Exact finite checks of disk vectors and branching on bipartite multigraphs.

States are cyclic closed walks (a_p; e_p), e_p the edge identifier from a_{p-1}
to a_p. U_i acts on an exact backtrack (a_{i-1}=a_{i+1}, e_i=e_{i+1}) and
replaces it by any edge at that vertex, weight d_new/d_outer for the Perron
vector d with loop weight 2. J(P) has the product over regions of the weight of
the height, constant on each region, with equal edges on paired points. Finite
identities only; no continuum claim.
"""
import unittest
from collections import Counter
from fractions import Fraction as F
from math import comb, prod

if __package__:
    from .test_disk import loops, pairings, regions
else:
    from test_disk import loops, pairings, regions

DELTA = 2


class Graph:
    def __init__(self, edges, weights=None):
        self.d = [F(w) for w in weights or [1] * (1 + max(map(max, edges)))]
        self.adj = [[] for _ in self.d]
        for k, (u, v) in enumerate(edges):
            self.adj[u].append((k, v))
            self.adj[v].append((k, u))
        self.par, queue = {0: 0}, [0]  # bipartition by search from vertex 0
        for u in queue:
            for _, v in self.adj[u]:
                if v not in self.par:
                    self.par[v] = 1 - self.par[u]
                    queue.append(v)


def tree(*arms):
    """A star of paths from vertex 0, with the given arm lengths."""
    edges, v = [], 1
    for length in arms:
        edges += [(0 if k == 0 else v + k - 1, v + k) for k in range(length)]
        v += length
    return Graph(edges)


SQUARE = Graph([(0, 1), (1, 2), (2, 3), (3, 0)])
DOUBLE = Graph([(0, 1), (0, 1)])
STAR = Graph([(0, k) for k in range(1, 5)], [2, 1, 1, 1, 1])
WINDING = ((0, 1, 0, 1), (1, 0, 1, 0))  # on DOUBLE: alternates the two edges


def walks(g, n):
    def extend(a, e):
        if len(a) == n:
            for k, w in g.adj[a[-1]]:
                if w == a[0]:
                    yield tuple(a), (k,) + tuple(e)
            return
        for k, w in g.adj[a[-1]]:
            yield from extend(a + [w], e + [k])
    for v in range(len(g.d)):
        yield from extend([v], [])


def disk_vector(g, pattern, states, strict=True):
    faces = regions(dict(enumerate(pattern)))
    return {s: prod((g.d[s[0][f[0]]] for f in faces), start=F(1))
            for s in states
            if all(len({s[0][i] for i in f}) == 1 for f in faces)
            and (not strict or all(s[1][i] == s[1][q] for i, q in enumerate(pattern)))}


def act(g, vector, i, exact=True):
    """U_i on a vector. With exact=False the edge identifiers are ignored."""
    image = {}
    for (a, e), c in vector.items():
        j = (i + 1) % len(a)
        if a[i - 1] != a[j] or (exact and e[i] != e[j]):
            continue
        r = a[i - 1]
        for k, b in g.adj[r]:
            a2, e2 = list(a), list(e)
            a2[i], e2[i], e2[j] = b, k, k
            t = (tuple(a2), tuple(e2))
            image[t] = image.get(t, 0) + c * g.d[b] / g.d[r]
    return image


def defects(g, n, parity, exact=True, strict=True):
    """Pairs (P, i) where U_i J(P) is not 2 J(P) or J(reconnected P)."""
    states = [s for s in walks(g, n) if g.par[s[0][0]] == parity]
    vec = {}
    for p in pairings(list(range(n))):
        pattern = tuple(map(p.get, range(n)))
        vec[pattern] = disk_vector(g, pattern, states, strict)
    bad = [(p, None) for p, v in vec.items() if not v]
    for pat, v in vec.items():
        for i in range(n):
            j = (i + 1) % n
            a, b = pat[i], pat[j]
            if a == j:
                want = {s: DELTA * c for s, c in v.items()}
            else:
                t = list(pat)
                t[i], t[j], t[a], t[b] = j, i, b, a
                want = vec[tuple(t)]
            if act(g, v, i, exact) != want:
                bad.append((pat, i))
    return bad


def first_fork(g, root, kmax=60):
    """First k with at least two non-backtracking walks of length k, else None."""
    layer = Counter({(root, None): 1})
    for k in range(1, kmax + 1):
        nxt = Counter()
        for (v, last), c in layer.items():
            for e, w in g.adj[v]:
                if e != last:
                    nxt[w, e] += c
        if sum(nxt.values()) != 1:
            return k if nxt else None
        layer = nxt


def returns(g, root, m):
    """Number of closed walks of length 2m at the root, counting edge identifiers."""
    count = Counter({root: 1})
    for _ in range(2 * m):
        nxt = Counter()
        for v, c in count.items():
            for _, w in g.adj[v]:
                nxt[w] += c
        count = nxt
    return count[root]


def catalan(m):
    return comb(2 * m, m) // (m + 1)


class General(unittest.TestCase):
    def test_inputs_are_weighted_bipartite_multigraphs(self):
        for g in (SQUARE, DOUBLE, STAR):
            for v, nbrs in enumerate(g.adj):
                self.assertTrue(all(g.par[w] != g.par[v] for _, w in nbrs))
                self.assertEqual(sum(g.d[w] for _, w in nbrs), DELTA * g.d[v])

    def test_reconnection_on_cycles_multiple_edges_and_star(self):
        for g in (SQUARE, DOUBLE, STAR):
            for n in (4, 6):
                for parity in (0, 1):
                    with self.subTest(vertices=len(g.d), n=n, parity=parity):
                        self.assertEqual(defects(g, n, parity), [])

    def test_disk_gram_with_parallel_edges(self):
        # Undo the path similarity. Every closed chord loop must carry
        # one common edge label, even between the same two vertices.
        for graph in (DOUBLE, SQUARE, STAR):
            paths = list(walks(graph, 6))
            for parity in (0, 1):
                states = [s for s in paths if graph.par[s[0][0]] == parity]
                z = sum(d*d for i, d in enumerate(graph.d) if graph.par[i] == parity)
                patterns = [tuple(p[i] for i in range(6)) for p in pairings(list(range(6)))]
                v = {p: disk_vector(graph, p, states) for p in patterns}
                metric = {s: prod(graph.d[a] for a in s[0]) for s in states}
                for p in patterns:
                    for q in patterns:
                        gram = sum(v[p][s]*v[q][s]/metric[s] for s in v[p].keys() & v[q].keys())
                        self.assertEqual(gram, z * DELTA**loops(p, q))

    def test_ignoring_edge_identifiers_fails_only_with_parallel_edges(self):
        # Winding is not a backtrack: every exact U_i kills it, vertex-only U_i does not.
        self.assertIn(WINDING, set(walks(DOUBLE, 4)))
        for i in range(4):
            self.assertEqual(act(DOUBLE, {WINDING: 1}, i), {})
            self.assertTrue(act(DOUBLE, {WINDING: 1}, i, exact=False))
        for options in ({"exact": False}, {"strict": False}):
            self.assertTrue(defects(DOUBLE, 4, 0, **options))
            for g in (SQUARE, STAR):  # edges are determined by their ends here
                self.assertEqual(defects(g, 4, 0, **options), [])

    def test_branching_and_cell_prediction(self):
        line, e8, d4 = tree(28), tree(4, 2, 1), tree(1, 1, 1)
        spur = Graph([(0, 1), (1, 2), (1, 2)])  # a path ending in a double edge
        cases = [(line, 0, None, None), (e8, 4, 5, 3), (d4, 1, 2, 1), (spur, 0, 2, 1), (DOUBLE, 0, 1, 1)]
        for g, root, fork, cell in cases:
            with self.subTest(vertices=len(g.d), root=root):
                self.assertEqual(first_fork(g, root), fork)
                if fork is None:
                    # Truncation removes exactly the one path reaching height 29.
                    self.assertEqual([returns(g, root, m) for m in range(30)],
                                     [catalan(m) for m in range(29)] + [catalan(29) - 1])
                    continue
                self.assertEqual((fork + 1) // 2, cell)  # ceil(s/2)
                for m in range(fork):
                    self.assertEqual(returns(g, root, m), catalan(m))
                self.assertGreater(returns(g, root, fork), catalan(fork))

    def test_subfactor_testbed(self):
        """PR19. Count on the rooted principal graphs, independently of the fusion tables."""
        # Jones–Morrison–Snyder, Thm 4.1, p. 21. The AH tree forks at depth
        # five, and the shorter of the two remaining arms forks once more.
        ah = Graph([(i, i + 1) for i in range(10)]
                   + [(5, 11), (11, 12), (12, 13), (12, 14)])
        cases = [
            # graph, root, support length, first fine fork, cell algebra, excess
            (tree(7, 3, 3), 7, 5, 8, 1431, 1),
            (ah, 0, 5, 6, 133, 1),
            (tree(3, 3, 3, 3), 3, 3, 4, 16, 2),
            (tree(2, 2, 2, 1), 2, 2, 3, 31, 17),
            (tree(2, 2, 2, 2, 1), 2, 2, 3, 43, 29),
            (tree(*([2] * 16), 1), 2, 2, 3, 343, 329),
        ]
        for g, root, b, s, dim, excess in cases:
            with self.subTest(dimension=dim):
                reached = {root}
                even = {v for v, parity in g.par.items() if parity == g.par[root]}
                for _ in range(b):
                    self.assertNotEqual(reached, even)
                    for _ in range(2):
                        reached = {w for v in reached for _, w in g.adj[v]}
                self.assertEqual(reached, even)
                self.assertEqual(first_fork(g, root), s)
                k = (s + 1) // 2
                self.assertEqual(returns(g, root, 2 * k), dim)
                # All these loop values exceed two, so no TL truncation occurs.
                self.assertEqual(dim - catalan(2 * k), excess)

    def test_equal_loop_different_unit_dimensions(self):
        """PR21. Use rho, not the basic subfactor strand, on the 3^Z4 side."""
        n = 4
        # Order the even vertices as alpha_g, r_g and the odd copies likewise.
        # Multiplication by rho sends alpha_g to r_g and r_g to alpha_g + sum r_h.
        gh = Graph([(g, 3 * n + g) for g in range(n)]
                   + [(n + g, 2 * n + g) for g in range(n)]
                   + [(n + g, 3 * n + h) for g in range(n) for h in range(n)])
        ix = tree(*([2] * (n * n)), 1)
        self.assertEqual((returns(gh, 0, 2), returns(ix, 2, 2)), (5, 2))
        for length in range(13):
            with self.subTest(cells=length):
                self.assertEqual(returns(gh, 0, length) - 1,
                                 n * (returns(ix, 2, length) - 1))


if __name__ == "__main__":
    unittest.main()
