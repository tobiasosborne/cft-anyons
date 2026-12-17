"""Finite regressions for A30 (cube-bonds) and F11 (cube-rings); exact, stdlib only.

These are checks on one group of order eight (and its abelian comparison), not
proofs. The turn d S_X(P(g)) = R_g is taken in its grade-to-translation form.
F11 is checked on sampled basis words at N=6; no spectra are computed.
"""
import itertools
import random
import unittest
from fractions import Fraction as Q
from math import comb

G = range(8)  # D8: i+4j stands for r^i s^j


def mul(g, h):
    i, j, k, l = g % 4, g // 4, h % 4, h // 4
    return (i + (-k if j else k)) % 4 + 4 * (j ^ l)


INV = [next(h for h in G if mul(g, h) == 0) for g in G]
S, R = 4, 1


def graph_distance(B, product=mul):
    """All-pairs BFS in the graph x -- x*b (8 if unreachable)."""
    table = []
    for x in G:
        row, frontier = {x: 0}, [x]
        for y in frontier:
            for b in B:
                z = product(y, b)
                if z not in row:
                    row[z] = row[y] + 1
                    frontier.append(z)
        table.append([row.get(y, 8) for y in G])
    return table


def cube_isomorphic(B, product=mul, inverse=INV.__getitem__):
    """Backtracking search for a bijection onto the binary 3-cube."""
    if any(inverse(b) not in B for b in B):
        return False
    edges = [{product(x, b) for b in B} for x in G]

    def extend(image):
        x = len(image)
        return x == 8 or any(
            v not in image
            and all((y in edges[x]) == ((v ^ w).bit_count() == 1)
                    for y, w in enumerate(image))
            and extend(image + [v]) for v in G)

    return extend([])


MINIMISERS = [B for B in itertools.combinations(range(1, 8), 3) if cube_isomorphic(B)]


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def combine(terms):
    return [[sum(c * M[y][x] for c, M in terms) for x in G] for y in G]


# R_g |x> = |x g^-1>, matrices indexed [row][column].
RT = [[[int(y == mul(x, INV[g])) for x in G] for y in G] for g in G]


class CubeBondTests(unittest.TestCase):
    def test_all_minimising_triples_act_noncentrally(self):
        rotations = {(R, 3, S + i) for i in range(4)}
        reflections = set(itertools.combinations(range(4, 8), 3))
        self.assertEqual(set(MINIMISERS), {tuple(sorted(t)) for t in rotations} | reflections)
        P2 = combine([(Q(1, 2), RT[0]), (Q(-1, 2), RT[2])])  # 2-dim isotypic block
        for B in MINIMISERS:
            A = combine([(1, RT[b]) for b in B])
            self.assertTrue(any(matmul(A, RT[g]) != matmul(RT[g], A) for g in G))
            AP = matmul(A, P2)
            scalar = sum(AP[i][i] for i in G) / sum(P2[i][i] for i in G)
            self.assertNotEqual(AP, combine([(scalar, P2)]))

    def test_elementary_abelian_minimisers_are_the_bases(self):
        found = [B for B in itertools.combinations(range(1, 8), 3)
                 if cube_isomorphic(B, int.__xor__, lambda b: b)]
        bases = [B for B in itertools.combinations(range(1, 8), 3) if B[0] ^ B[1] != B[2]]
        self.assertEqual(found, bases)
        self.assertEqual(len(found), 28)

    def test_translations_and_two_direction_polynomial(self):
        for g, h in itertools.product(G, G):
            self.assertEqual(matmul(RT[g], RT[h]), RT[mul(g, h)])
            left = [[int(y == mul(h, x)) for x in G] for y in G]
            self.assertEqual(matmul(RT[g], left), matmul(left, RT[g]))
            # d S(P(g)) = R_g is Hilbert-Schmidt isometric with d^2 = 8.
            overlap = sum(RT[g][y][x] * RT[h][y][x] for y in G for x in G)
            self.assertEqual(Q(overlap, 8), int(g == h))
        for B in MINIMISERS:
            dist = graph_distance(B)
            H = dist[0]
            A = combine([(1, RT[b]) for b in B])
            projections = []
            for i in range(4):
                P = RT[0]
                for k in set(range(4)) - {i}:
                    factor = combine([(Q(1, 2 * (k - i)), A), (Q(2 * k - 3, 2 * (k - i)), RT[0])])
                    P = matmul(P, factor)
                projections.append(P)
                self.assertEqual(matmul(P, P), P)
                self.assertEqual(sum(P[x][x] for x in G), comb(3, i))
            for t in (Q(-1), Q(0), Q(2, 7), Q(1), Q(3)):
                turned = combine([(t ** H[g], RT[g]) for g in G])
                self.assertEqual(turned, [[t ** dist[y][x] for x in G] for y in G])
                self.assertEqual(turned, combine(
                    [((1 - t) ** i * (1 + t) ** (3 - i), P) for i, P in enumerate(projections)]))


def coordinates(B):
    dist = graph_distance(B)
    return [tuple(dist[b][x] - dist[0][x] for b in B) for x in G]


def cycles_of_seam(z, d):
    """Write z(dx)_c = sign_c z(x)_{source_c}; return [(cycle, product of signs)]."""
    source, sign = [], []
    for c in range(3):
        (p, s), = [(p, s) for p in range(3) for s in (1, -1)
                   if all(z[mul(d, x)][c] == s * z[x][p] for x in G)]
        source.append(p)
        sign.append(s)
    out, seen = [], set()
    for c in range(3):
        cycle, chi = [], 1
        while c not in seen:
            seen.add(c)
            cycle.append(c)
            chi *= sign[c]
            c = source[c]
        if cycle:
            out.append((cycle, chi))
    return out


def height(d, x, j):
    """Extend heights by x_{j+N} = d x_j (also for negative j)."""
    k, j = divmod(j, len(x))
    g = 0
    for _ in range(k % 8):  # element orders divide 8
        g = mul(g, d)
    return mul(g, x[j])


def shift(d, x):
    return tuple(height(d, x, j - 1) for j in range(len(x)))


def hamiltonian(B, d, x, a, b):
    """Direct height action: b(2H-3) on grades, -a R_g on the intervening height."""
    H = graph_distance(B)[0]
    out = {x: sum(b * (2 * H[mul(INV[x[j]], height(d, x, j + 1))] - 3) for j in range(len(x)))}
    for j in range(len(x)):
        start = height(d, x, j - 1)
        for g in B:
            y = list(x)
            y[j] = mul(start, mul(mul(INV[start], x[j]), INV[g]))  # fixed endpoints
            out[tuple(y)] = out.get(tuple(y), 0) - a
    return out


class CubeRingTests(unittest.TestCase):
    def test_nontrivial_seam_permutes_bits_with_negative_sign(self):
        found = sorted((len(c), chi) for c, chi in cycles_of_seam(coordinates((R, 3, S)), R))
        self.assertEqual(found, [(1, 1), (2, -1)])
        for B in MINIMISERS:
            z = coordinates(B)
            self.assertEqual(len(set(z)), 8)
            for d in range(1, 8):
                self.assertIn(-1, [chi for _, chi in cycles_of_seam(z, d)])

    def test_height_action_unfolds_to_twisted_chains(self):
        N, a, b = 6, 5, 7
        rng = random.Random(11)
        for B, d in itertools.product(MINIMISERS, G):
            z = coordinates(B)
            cycles = cycles_of_seam(z, d)

            def unfold(x):
                return [[z[height(d, x, t)][c[0]] for t in range(len(c) * N)] for c, _ in cycles]

            for _ in range(4):
                x = tuple(rng.randrange(8) for _ in range(N))
                w = unfold(x)
                action = hamiltonian(B, d, x, a, b)
                ising = -b * sum(
                    sum(s * t for s, t in zip(run, run[1:])) + chi * run[-1] * run[0]
                    for run, (_, chi) in zip(w, cycles))
                self.assertEqual(action.pop(x), ising)
                flips = []
                for y, amplitude in action.items():
                    self.assertEqual(amplitude, -a)
                    changed, = [(n, t) for n, (old, new) in enumerate(zip(w, unfold(y)))
                                for t in range(len(old)) if old[t] != new[t]]
                    flips.append(changed)
                self.assertEqual(sorted(flips),
                                 [(n, t) for n, run in enumerate(w) for t in range(len(run))])
                self.assertEqual(unfold(shift(d, x)),
                                 [[chi * run[-1]] + run[:-1] for run, (_, chi) in zip(w, cycles)])
                turned = x
                for _ in range(N):
                    turned = shift(d, turned)
                self.assertEqual(turned, tuple(mul(INV[d], g) for g in x))
                for h in G:  # tube T_h intertwines H and U between seams d and h d h^-1
                    e = mul(mul(h, d), INV[h])

                    def tube(y):
                        return tuple(mul(h, g) for g in y)

                    self.assertEqual(
                        hamiltonian(B, e, tube(x), a, b),
                        {tube(y): v for y, v in hamiltonian(B, d, x, a, b).items()})
                    self.assertEqual(shift(e, tube(x)), tube(shift(d, x)))


if __name__ == "__main__":
    unittest.main()
