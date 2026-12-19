"""Exact low-mode diagnostics for PR96–98 in the even NS convention of F5.

Use finite plane-wave matrix elements of local Majorana words and rational
Taylor coefficients. The doubling check assumes exact routing of the tested
labels. The dispersion check uses the nearest-neighbour and range-three bonds.
Circuit errors, heat estimates and limiting Ward identities are outside scope.
"""

from fractions import Fraction as F
from itertools import combinations
from math import factorial
import unittest


MODES = tuple((branch, F(offset, 2)) for branch in (0, 1) for offset in (1, 3))
PAIRS = tuple(combinations(MODES, 2))


def wave_coefficient(degree, *legs, centre=0):
    """Product of inverse Fourier waves at order (i h)^degree, h = 2 pi/n."""
    stagger = sum(x * branch for x, (branch, _) in legs) % 2
    winding = centre + sum(x * (2 * branch - 1) * p for x, (branch, p) in legs)
    return F((-1) ** stagger, factorial(degree)) * winding ** degree


def pair_coefficient(degree, bond, pair, *, centre=0):
    """Exterior minor for the two-creation part, with 2/n factored out.

    Vacuum centring has zero entry between the vacuum and an occupied pair.
    """
    a, b = bond
    left, right = pair
    return (wave_coefficient(degree, (a, left), (b, right), centre=centre)
            - wave_coefficient(degree, (a, right), (b, left), centre=centre))


def word_jet(word, size_ratio):
    """Coefficients in n/i times the word, in powers of i h at the coarse size."""
    return tuple(
        tuple(F(2, size_ratio ** (degree + 1)) * sum(
            weight * pair_coefficient(degree, bond, pair)
            for bond, weight in word.items()) for pair in PAIRS)
        for degree in (0, 1)
    )


class WaveletFields(unittest.TestCase):
    def test_four_strand_directions_and_doubling(self):
        zero = (0,) * len(PAIRS)
        # Each block is 00, 0pi (four offset pairs), pipi in F5 occupation order.
        # The five nonzero rows are independent when the two orders are stacked.
        cases = (
            ("energy", {(0, 3): F(1, 4), (0, 1): F(-3, 4)},
             (0, 2, 2, 2, 2, 0), zero),
            ("derivative difference", {(2, 3): F(1, 4), (0, 1): F(-1, 4)},
             zero, (0, 0, -2, 2, 0, 0)),
            ("derivative sum", {(0, 2): F(1, 4), (1, 3): F(-1, 4)},
             zero, (0, 2, 4, 4, 6, 0)),
            ("stress sum", {(2, 3): F(1, 4), (0, 1): F(1, 4), (0, 3): F(-1, 2)},
             zero, (2, 0, 0, 0, 0, 2)),
            ("stress difference", {(0, 2): F(1, 4), (1, 3): F(1, 4)},
             zero, (-2, 0, 0, 0, 0, 2)),
            ("sampled kernel", {(0, 1): 1, (0, 3): -1, (1, 2): 1, (2, 3): 1},
             zero, zero),
        )
        for name, word, constant, linear in cases:
            with self.subTest(word=name):
                self.assertEqual(word_jet(word, 1), (constant, linear))
                self.assertEqual(word_jet(word, 2),
                                 (tuple(F(c, 2) for c in constant),
                                  tuple(F(c, 4) for c in linear)))

    def test_level_two_chiral_normalization(self):
        stencils = (
            ({1: 1}, {2: F(1, 2)}, (F(-5, 96), F(1, 32))),
            ({1: F(9, 8), 3: F(-1, 24)},
             {2: F(87, 128), 4: F(-3, 32), 6: F(1, 384)}, (0, 0)),
        )
        for branch, pair in enumerate((PAIRS[0], PAIRS[-1])):
            # The harmonic that creates the pair is +2 at 0 and -2 at pi.
            sign = 1 - 2 * branch
            for energy, chiral_split, quadratic in stencils:
                with self.subTest(branch=branch, energy=energy):
                    for degree, expected in ((0, (F(-1, 2), 0)), (2, quadratic)):
                        # The centred bond sum contributes 1/(2 i h) times
                        # the centred exterior minor at the selected harmonic.
                        e, p = (F(1, 2) * sum(
                            weight * pair_coefficient(degree + 1, (0, a), pair,
                                                      centre=sign * a)
                            for a, weight in stencil.items())
                            for stencil in (energy, chiral_split))
                        self.assertEqual(((e + sign * p) / 2, (e - sign * p) / 2),
                                         expected)

    def test_first_even_gap(self):
        stencils = (
            ({1: 1}, (1, F(-1, 24), F(1, 1920))),
            ({1: F(9, 8), 3: F(-1, 24)}, (1, 0, F(-3, 640))),
        )
        occupied = (MODES[0], MODES[2])
        for stencil, expected in stencils:
            with self.subTest(stencil=stencil):
                gap = []
                for degree in (0, 2, 4):
                    # Filling a mode reverses its vacuum contraction. Each
                    # term gains -i from n translates of -i gamma_0 gamma_a/2
                    # with the factor 2/n, then K_n divides by 2h.
                    coefficient = sum(
                        weight * (wave_coefficient(degree + 1, (a, (branch, -p)))
                                  - wave_coefficient(degree + 1, (a, (branch, p))))
                        for branch, p in occupied for a, weight in stencil.items()
                    )
                    gap.append(F((-1) ** (degree // 2), 2) * coefficient)
                self.assertEqual(tuple(gap), expected)
