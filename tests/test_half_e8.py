"""Exact integer regression for the running example: the even half of E8.

These are consistency checks in Z, not proofs.  They fix the fusion ring, the
underlying objects of 18 candidate labels of the quantum double, and the
resulting finite lists of lifts.  They do NOT prove that the quantum double is
equivalent to these labels (the centre equivalence), that a vacuum-preserving
lift exists as a unitary object of the centre, or anything about F- or
R-symbols.  The split of the fixed-point label v_14 into two equal halves is an
assumption, supported here only by a dimension identity.  The sector counts at
the end are dimension counts for the four-tap/Haar kinematics, not statements
about the transform.

Basis order of the ring: (1, x, y, t) = even nodes (0, 2, 4, 6) of E8.
"""
import unittest
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd

EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 7)]  # chain 0..6, edge 4-7
EVEN = (0, 2, 4, 6)
ONE, X, Y, T = range(4)
EYE = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
E = EYE  # E[i] is the basis vector of simple i


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0])))
                 for i in range(len(a)))


def comb(a, b, c):
    """a + c*b for matrices."""
    return tuple(tuple(p + c * q for p, q in zip(r, s)) for r, s in zip(a, b))


def apply(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(len(v))) for i in range(len(m)))


def add(*vs):
    return tuple(map(sum, zip(*vs)))


# x acts as the even block of adj(E8)^2 - I.
ADJ = [[int((i, j) in EDGES or (j, i) in EDGES) for j in range(8)] for i in range(8)]
ADJ2 = matmul(ADJ, ADJ)
MX = tuple(tuple(ADJ2[i][j] - (i == j) for j in EVEN) for i in EVEN)
# y and t from x^2 = 1 + x + y and x y = x + 2y + t, as operators.
MY = comb(comb(matmul(MX, MX), EYE, -1), MX, -1)
MT = comb(comb(matmul(MX, MY), MX, -1), MY, -2)
MUL = (EYE, MX, MY, MT)
N = [[apply(MUL[a], E[b]) for b in range(4)] for a in range(4)]  # N[a][b] = a*b in basis


def mul(u, v):
    return tuple(sum(u[a] * v[b] * N[a][b][c] for a in range(4) for b in range(4))
                 for c in range(4))


def power(u, n):
    r = E[ONE]
    for _ in range(n):
        r = mul(r, u)
    return r


def support(v):
    return {i for i, c in enumerate(v) if c}


S = (1, 1, 1, 1)  # the minimal full-support site: one copy of each simple

# Underlying objects of the first column: v_0 = 1, v_2 = x, v_{j+2} = (x-1) v_j - v_{j-2}.
V = {0: E[ONE], 2: E[X]}
for j in range(2, 14, 2):
    xv = apply(MX, V[j])
    V[j + 2] = tuple(a - b - c for a, b, c in zip(xv, V[j], V[j - 2]))


def columns():
    """18 labelled columns (label, underlying vector); v_14 = 2y split into two equal halves."""
    out = []
    for j, v in V.items():
        vt = apply(MT, v)  # second column: multiplication by t
        if j == 14:
            h, ht = tuple(c // 2 for c in v), tuple(c // 2 for c in vt)
            out += [((j, "1a"), h), ((j, "1b"), h), ((j, "ta"), ht), ((j, "tb"), ht)]
        else:
            out += [((j, "1"), v), ((j, "t"), vt)]
    return out


COLS = columns()


def decompositions(target, need_vacuum=True):
    """All multiplicity-free selections of columns summing to target."""
    found = []
    # Every column contributes at least one summand. Distinct simple labels
    # remain distinct even when their images under the forgetful functor agree.
    candidates = [(lab, v) for lab, v in COLS if all(a <= b for a, b in zip(v, target))]
    for size in range(sum(target) + 1):
        for choice in combinations(candidates, size):
            labels = [lab for lab, _ in choice]
            if need_vacuum and (0, "1") not in labels:
                continue
            if add((0,) * 4, *(v for _, v in choice)) == target:
                found.append(labels)
    return found


class Ring(unittest.TestCase):
    def test_multiplication_by_x_is_even_block(self):
        self.assertEqual(MX, ((0, 1, 0, 0), (1, 1, 1, 0), (0, 1, 2, 1), (0, 0, 1, 0)))
        self.assertEqual(N[X][X], (1, 1, 1, 0))  # x^2 = 1 + x + y
        self.assertEqual(N[X][Y], (0, 1, 2, 1))  # xy = x + 2y + t
        self.assertEqual(N[X][T], (0, 0, 1, 0))  # xt = y
        self.assertEqual(N[T][T], (1, 0, 0, 1))  # t^2 = 1 + t

    def test_derived_operators_are_unital_commutative_associative(self):
        for a in range(4):
            self.assertEqual(N[ONE][a], E[a])
            for b in range(4):
                self.assertEqual(N[a][b], N[b][a])
                # associativity as operators: M_a M_b = sum_c N_ab^c M_c
                lhs = matmul(MUL[a], MUL[b])
                rhs = tuple(tuple(sum(N[a][b][c] * MUL[c][i][j] for c in range(4))
                                  for j in range(4)) for i in range(4))
                self.assertEqual(lhs, rhs)
                self.assertTrue(all(n >= 0 for n in N[a][b]))
        self.assertTrue(all(mul(mul(E[a], E[b]), E[c]) == mul(E[a], mul(E[b], E[c]))
                            for a in range(4) for b in range(4) for c in range(4)))

    def test_every_simple_is_its_own_dual(self):
        # Hom(1, a b) has dimension N_ab^1 = delta_ab.
        self.assertTrue(all(N[a][b][ONE] == int(a == b) for a in range(4) for b in range(4)))

    def test_minimal_site(self):
        s2 = mul(S, S)
        self.assertEqual(s2, (4, 9, 14, 6))
        self.assertEqual(s2[ONE], sum(c * c for c in S))  # dim End(S) = 4
        self.assertEqual(s2[ONE], 4)

    def test_support_growth(self):
        self.assertEqual([support(power(E[X], n)) for n in range(5)],
                         [{0}, {1}, {0, 1, 2}, {0, 1, 2, 3}, {0, 1, 2, 3}])
        self.assertEqual([support(power(E[T], n)) for n in range(5)], [{0}, {3}] + [{0, 3}] * 3)
        self.assertTrue(all(support(power(S, n)) == {0, 1, 2, 3} for n in range(1, 6)))


class Centre(unittest.TestCase):
    def test_underlying_objects(self):
        self.assertEqual(V, {0: (1, 0, 0, 0), 2: (0, 1, 0, 0), 4: (0, 0, 1, 0), 6: (0, 0, 1, 1),
                             8: (0, 1, 1, 0), 10: (1, 1, 1, 0), 12: (0, 1, 1, 1), 14: (0, 0, 2, 0)})
        self.assertEqual(len(COLS), 18)
        self.assertTrue(all(sum(v) > 0 and min(v) >= 0 for _, v in COLS))

    def test_split_assumption_dimension_identity(self):
        # sum of squares of underlying objects = (sum_a a^2)^2 holds in the ring (all characters)
        # for the split list; an unsplit v_14 fails.  Supports, does not prove, the split.
        sq = lambda vs: add(*[mul(v, v) for v in vs])
        d = sq(E)
        self.assertEqual(sq([v for _, v in COLS]), mul(d, d))
        unsplit = [w for j in V for w in (V[j], apply(MT, V[j]))]
        self.assertNotEqual(sq(unsplit), mul(d, d))

    def test_ten_vacuum_preserving_lifts(self):
        lifts = decompositions(S)
        self.assertEqual(len(lifts), 10)
        self.assertEqual([l for l in lifts if len(l) == 2], [[(0, "1"), (12, "1")]])
        self.assertEqual(sorted(len(l) for l in lifts), [2, 3, 3, 3, 3, 3, 4, 4, 4, 4])
        # the two halves of v_14 are distinct labels: each occurs in its own lifts
        halves = [l for l in lifts if any(lab[0] == 14 for lab in l)]
        self.assertEqual(sorted(lab for l in halves for lab in l if lab[0] == 14),
                         [(14, "1a"), (14, "1b"), (14, "ta"), (14, "tb")])

    def test_t_column_alone_is_excluded(self):
        col = dict(COLS)
        self.assertEqual(col[(6, "t")], S)  # same underlying object as 1+x+y+t ...
        singles = [l for l in decompositions(S, need_vacuum=False) if len(l) == 1]
        self.assertEqual(singles, [[(6, "t")]])
        self.assertNotIn([(6, "t")], decompositions(S))  # ... but no vacuum summand


class Sectors(unittest.TestCase):
    """Dimension counts for a block of two sites X = S (Haar/four-tap pair kinematics)."""

    def test_trivial_charge_detail_exceeds_empty_detail(self):
        # Hom(1, X X) has dimension 4 (all simples self-dual); the empty detail is one vector,
        # the other 3 are a (x) a -> 1 pairs, a in {x, y, t}.  One cell: Hom(1, X) = 1 = empty.
        self.assertEqual(mul(S, S)[ONE], 4)
        self.assertEqual(S[ONE], 1)
        self.assertEqual(mul(S, S)[ONE] - 1, 3)

    def test_vacancy_and_one_species(self):
        site = add(E[ONE], E[X])
        self.assertEqual(power(site, 2), (2, 3, 1, 0))
        self.assertEqual(power(site, 3), (5, 9, 6, 1))
        self.assertEqual(decompositions(site), [[(0, "1"), (2, "1")]])
        # A vacancy and t never generate the other two labels.
        self.assertEqual(support(power(add(E[ONE], E[T]), 2)), {ONE, T})

    def test_two_site_real_dimensions(self):
        # Each n x n Hermitian block has n² real coordinates.
        for site, site_dim, bond_dim in ((S, 4, 329), (add(E[ONE], E[X]), 2, 14)):
            self.assertEqual(sum(m*m for m in site), site_dim)
            self.assertEqual(sum(m*m for m in mul(site, site)), bond_dim)

    def test_first_extra_local_channel(self):
        # Walk on A_29 for the unfused TL block multiplicities. At six
        # fine strands only the last label branches, V6 → y+t.
        site = add(E[ONE], E[X])
        counts = [1] + [0] * 28
        for n in range(1, 7):
            counts = [0] + counts + [0]
            counts = [counts[j-1] + counts[j+1] for j in range(1, 30)]
            if n % 2:
                continue
            block = power(site, n // 2)
            restriction = tuple(sum(counts[j] * V[j][b] for j in range(0, n+1, 2))
                                for b in range(4))
            self.assertEqual(restriction, block)
            excess = sum(m*m for m in block) - sum(m*m for m in counts)
            self.assertEqual(excess, 11 if n == 6 else 0)
        self.assertEqual(counts[:7:2], [5, 9, 5, 1])
        self.assertEqual(V[6], add(E[Y], E[T]))
        # d_y + d_t = (1 + d_x) d_t, fixing the trace subtraction.
        self.assertEqual(mul(site, E[T]), V[6])

    def test_vacancy_tiles_on_the_ring(self):
        # R6′. Each tile contributes one x after choosing xx → x inside xx0.
        words = {0: {()}, 1: set()}
        traces = []
        for n in range(2, 10):
            words[n] = {w + tile for tile in ((X, ONE), (X, X, ONE))
                        for w in words.get(n - len(tile), ())}
            self.assertEqual(len(words[n]), len(words[n-2]) + len(words.get(n-3, ())))
            if n < 3:
                continue
            count = 0
            for w in words[n]:
                self.assertEqual((w[-1], w[0]), (ONE, X))
                self.assertTrue(all(N[a][b][X] == 1 for a, b in zip(w, w[1:] + w[:1])))
                charge = power(E[X], w.count(ONE))
                count += sum(mul(a, charge)[i] for i, a in enumerate(E))
            traces.append(count)
        self.assertEqual(traces, [3, 11, 22, 38, 81, 160, 343])

    def test_one_species_pair_phases(self):
        # (2,1)² = (0,1) + (2,1) + (4,1) in the double. The
        # corresponding spaces downstairs have total charge 1, x, y.
        self.assertEqual(add(V[0], V[2], V[4]), N[X][X])
        angles = [Fraction(j*(j+2) - 2*2*4, 120) % 1 for j in (0, 2, 4)]
        self.assertEqual(angles, [Fraction(13, 15), Fraction(14, 15), Fraction(1, 15)])

    def test_rank_and_cyclic_multiplicities(self):
        # The stage counts in V3 and the multiplicity across a cut in V3′.
        self.assertEqual([power(S, n)[ONE] for n in range(1, 7)],
                         [1, 4, 33, 329, 3387, 35047])
        self.assertEqual(sum(power(S, 6)), 362948)
        self.assertEqual([sum(mul(e, power(S, k))[a] for a, e in enumerate(E))
                          for k in range(4)], [4, 13, 111, 1117])

    def test_cyclic_bond_rank_threshold(self):
        # R7 conditions on the two endpoint charges of a cyclic path.
        dims = mul(S, S)
        caps = tuple(size // 4 for size in dims)
        self.assertEqual(caps, (1, 2, 3, 1))
        for a in E:
            for rank, size in zip(mul(a, caps), mul(a, dims)):
                self.assertLessEqual(4 * rank, size)
        ring = sum(mul(a, power(S, 4))[i] for i, a in enumerate(E))
        self.assertEqual(ring, 11519)
        self.assertEqual((ring + 7) // 8, 1440)

    def test_one_scale_dimension_count(self):
        # Hom(z, X^4) = sum_{y,w} dim Hom(y,X^2) dim Hom(w,X^2) N_{yw}^z, charge by charge.
        k = mul(S, S)
        coarse_detail = tuple(sum(k[y] * k[w] * N[y][w][z] for y in range(4) for w in range(4))
                              for z in range(4))
        self.assertEqual(coarse_detail, power(S, 4))

    def test_double_braid_on_occupied_pairs(self):
        # V_12 squared contains the even labels 0,...,24 once. Work in turns
        # modulo 1 so that balancing is exact, with no numerical roots of unity.
        def weight(j):
            return Fraction(j * (j + 2), 120)

        spectra = [Counter() for _ in EVEN]
        for j in range(0, 25, 2):
            folded = min(j, 28 - j)
            self.assertEqual((weight(j) - weight(folded)) % 1, 0)
            phase = (weight(j) - 2 * weight(12)) % 1
            for b, multiplicity in enumerate(V[folded]):
                if multiplicity:
                    spectra[b][phase] += multiplicity
        self.assertEqual(spectra[ONE], {Fraction(1, 5): 3})
        occupied = (0, 1, 1, 1)
        self.assertEqual(tuple(sum(s.values()) for s in spectra), mul(occupied, occupied))
        self.assertEqual(set().union(*spectra), {Fraction(j, 15) for j in (1, 3, 4, 6, 9, 13)})


class NeutralHopping(unittest.TestCase):
    def test_free_ground_multiplicity(self):
        # Dimensions as Laurent polynomials at z = exp(2 pi i / 30), in basis order.
        dim = ((0,), (-1, 0, 1), (-2, -1, 0, 1, 2), (-3, 3))

        def reduce_at_z(terms):
            coeffs = [0] * 30
            for exponent, coefficient in terms:
                coeffs[exponent % 30] += coefficient
            # Subtract multiples of Phi_30, whose leading coefficient is 1.
            phi = (1, 1, 0, -1, -1, -1, 0, 1, 1)
            for degree in range(29, 7, -1):
                leading = coeffs[degree]
                for i, coefficient in enumerate(phi):
                    coeffs[degree - 8 + i] -= leading * coefficient
            return tuple(coeffs[:8])

        global_dim = reduce_at_z((a + b, 1) for exponents in dim for a in exponents for b in exponents)
        self.assertTrue(any(global_dim))

        def indicator_numerator(word, m, t_twist=-12):
            terms = []
            for (j, label), image in COLS:
                twist = j * (j + 2) // 4 + (t_twist if label.startswith("t") else 0)
                multiplicity = sum(a * b for a, b in zip(word, image))
                for count, exponents in zip(image, dim):
                    terms.extend((m * twist + k, multiplicity * count) for k in exponents)
            return reduce_at_z(terms)

        for sites, expected, multiplicities in (
            (8, {1: 1, 2: 3, 4: 3}, (2, 1)),
            (16, {1: 1, 2: 3, 4: 23, 8: 167}, (25, 24)),
        ):
            p = sites // 2
            # W26 and Ng–Schauenburg, Thm. 4.1 (arXiv:math/0601012v3, p. 10).
            # For h|p, Tr(C^-h) = nu_(p/h)(x^h). Check its numerator exactly.
            for h, trace in expected.items():
                self.assertEqual(indicator_numerator(power(E[X], h), p // h),
                                 tuple(trace * c for c in global_dim), (sites, h))
            self.assertEqual(expected[p], power(E[X], p)[ONE])
            # Traces with the same gcd are Galois conjugate, hence equal here.
            # The +1 bend gives the unique filled antiperiodic sea (W26).
            for sign, multiplicity in zip((1, -1), multiplicities):
                self.assertEqual(sum(sign ** k * expected[gcd(p, k)] for k in range(p)),
                                 p * multiplicity, (sites, sign))
        self.assertNotEqual(indicator_numerator(E[X], 4, t_twist=0), global_dim)


if __name__ == "__main__":
    unittest.main()
