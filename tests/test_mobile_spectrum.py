"""Exact four-site regression for the PR94 prefix flip and seam sign."""
from collections import defaultdict
from itertools import product as words
import unittest

from test_mobile_vacancy import ONE, ZERO, product, transitions


def prefix_flip(word):
    # At d=3, xi=1+phi and xi^(-1)=2-phi. Work in Z[phi].
    q, inverse = (-2, 1), (-1, -1)
    coefficient = ONE
    for j, tag in enumerate(word):
        if tag == -1:
            yield word[:j] + (1,) + word[j+1:], coefficient
            coefficient = product(coefficient, inverse)
        elif tag == 1:
            coefficient = product(coefficient, q)


def tilted(word):
    for target, _, coefficient in transitions(word, True, "tilt"):
        yield target, coefficient


def antiperiodic(word):
    for target, _, coefficient in transitions(word, True, "ordinary"):
        # A change in the first and last letters specifies the seam move.
        if target[0] != word[0] and target[-1] != word[-1]:
            coefficient = tuple(-entry for entry in coefficient)
        yield target, coefficient

def compose(first, second, word):
    output = defaultdict(lambda: ZERO)
    for middle, initial in first(word):
        for target, final in second(middle):
            a, b = output[target]
            c, d = product(initial, final)
            output[target] = a + c, b + d
    return {target: coefficient for target, coefficient in output.items() if coefficient != ZERO}


class MobileSpectrumTest(unittest.TestCase):
    def test_prefix_flip_intertwines_tilt_and_antiperiodic_seam(self):
        for word in words((0, 1, -1), repeat=4):
            if sum(word) == 0:
                self.assertEqual(compose(tilted, prefix_flip, word),
                                 compose(prefix_flip, antiperiodic, word), word)


if __name__ == "__main__":
    unittest.main()
