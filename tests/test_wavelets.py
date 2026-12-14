"""Exact regression for the two-site-rotation wavelet circuit.

Checks, not proofs: each test is a finite identity at the listed sites, in
exact arithmetic over Q(√2,√3).  The N-body and all-site statements are proof
obligations that these tests cannot discharge; they only catch phase, shift,
contact and sign errors.  The 2×2 minors are the two-particle sector of this
hard-core circuit, not a claim about anyon statistics.
"""
import sys
import unittest
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from wavelets import PHI, SQ2, SQ3, THETA, K, circuit, first, pad  # noqa: E402

# Closed-form claim: low-pass h on sites 2j-1..2j+2 (√2·(1±√3 …)/8 = (1±√3 …)/(4√2)).
H = tuple(SQ2 * (p + q * SQ3) * F(1, 8) for p, q in ((1, 1), (3, 1), (3, -1), (1, -1)))
G = (H[3], -H[2], H[1], -H[0])  # high-pass, from odd input
PAIRS = list(combinations(range(-3, 5), 2))  # fine input sites p < q


def column(p, shift=0, g=G):
    """Single-particle output of fine input p: {site: amplitude}."""
    j, odd = divmod(p, 2)
    return {2 * j - 1 + i + shift: (g if odd else H)[i] for i in range(4)}


def minors(p, q, sign=-1, **kw):
    """x<y amplitudes a_p(x)a_q(y) + sign·a_p(y)a_q(x); sign=-1 is the determinant."""
    a, b, z = column(p, **kw), column(q, **kw), K()
    sites = sorted(a.keys() | b.keys())
    amps = {(x, y): a.get(x, z) * b.get(y, z) + sign * a.get(y, z) * b.get(x, z)
            for x, y in combinations(sites, 2)}
    return {k: v for k, v in amps.items() if v}


def agrees(sign=-1, phi=PHI, **kw):
    """Does the simulated circuit equal the closed-form minors on every pair?"""
    return all(circuit({(p, q): K(1)}, phi=phi) == minors(p, q, sign, **kw) for p, q in PAIRS)


class Filters(unittest.TestCase):
    def test_angles(self):
        (c, s), (cp, sp) = THETA, PHI
        self.assertEqual(c * c + s * s, 1)
        self.assertEqual((cp, sp), (c * c - s * s, -2 * c * s))  # φ = -2θ, so φ = -π/6

    def test_single_particle_matches_filters(self):
        for p in range(-4, 5):
            self.assertEqual(circuit({(p,): K(1)}), {(x,): a for x, a in column(p).items()})

    def test_orthonormal_and_moments(self):
        corr = lambda u, v, m: sum((u[i] * v[i + m] for i in range(4) if 0 <= i + m < 4), K())
        for u, v, d in ((H, H, 1), (G, G, 1), (H, G, 0)):
            self.assertEqual(corr(u, v, 0), d)
            self.assertEqual(corr(u, v, 2), 0)
            self.assertEqual(corr(v, u, 2), 0)
        self.assertEqual(sum(H, K()), SQ2)
        moment = lambda k: sum((i ** k * G[i] for i in range(4)), K())
        self.assertEqual((moment(0), moment(1)), (0, 0))  # exactly two zero moments
        self.assertNotEqual(moment(2), 0)


class TwoBody(unittest.TestCase):
    def test_padding_and_support(self):
        self.assertEqual(circuit(pad()), {(): K(1)})
        with self.assertRaises(ValueError):
            pad(0, 0)
        for j in (-1000, 1000):
            self.assertEqual(circuit(pad(j, j+1)), minors(2*j, 2*j+2))

    def test_equals_minors(self):
        self.assertTrue(agrees())

    def test_contact_amplitude(self):
        out = circuit(pad(0, 1))                    # coarse (0,1) = fine (0,2)
        self.assertEqual((H[1] * H[2], H[0] * H[3]), (F(3, 16), F(-1, 16)))
        self.assertEqual(out[(1, 2)], F(1, 4))      # 3/16 - (-1/16)
        self.assertEqual(out[(1, 2)] * out[(1, 2)], F(1, 16))

    def test_wrong_conventions_fail(self):
        self.assertEqual(minors(0, 2, sign=1)[(1, 2)], F(1, 8))  # permanent: 3/16 + (-1/16)
        for name, bad in {"permanent": dict(sign=1),
                          "shift +1": dict(shift=1), "shift -1": dict(shift=-1),
                          "high-pass order": dict(g=(H[0], -H[1], H[2], -H[3])),
                          "high-pass sign": dict(g=tuple(-x for x in G)),
                          "phi sign": dict(phi=(PHI[0], -PHI[1]))}.items():
            with self.subTest(name):
                self.assertFalse(agrees(**bad))

    def test_first_rotation_pair_index_gap(self):
        # After the θ layer, site x lies in second-layer pair (2m-1, 2m), m = (x+1)//2.
        # Coarse gap g: pair-index gap ≤ 1 survives with probability 15/16, 1/16, 0, 0 ...
        for g, near in ((1, F(15, 16)), (2, F(1, 16)), (3, 0), (4, 0), (5, 0)):
            out = first(pad(0, g))
            self.assertEqual(sum((a * a for a in out.values()), K()), 1)
            self.assertEqual(sum((a * a for (x, y), a in out.items()
                                  if (y + 1) // 2 - (x + 1) // 2 <= 1), K()), near)


if __name__ == "__main__":
    unittest.main()
