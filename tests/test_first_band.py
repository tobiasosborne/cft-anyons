"""Finite integer checks of T30, using energies in sixteenths."""
from collections import Counter
import itertools
import unittest


def even_sums(weights):
    """Count all subsets using the indices, so equal energies stay distinct."""
    counts = Counter({(0, 0): 1})
    for x in weights:
        counts.update({(p ^ 1, e + x): c for (p, e), c in counts.items()})
    return Counter({e: c for (p, e), c in counts.items() if not p})


class FirstBand(unittest.TestCase):
    def test_star_bound_and_strict_thresholds(self):
        for gap in (15, 16, 17):
            # Include the boundary at which all partner pairs cost 3/2.
            for centre in range(gap - 12 + 1):
                spectrum = even_sums([centre] + [gap-centre]*17)
                self.assertEqual(spectrum[gap], 17)
                self.assertEqual(sum(v for k, v in spectrum.items() if k < 24), 18)
                self.assertEqual(sum(v for k, v in spectrum.items() if 24 <= k <= 34), 136)
                self.assertEqual(spectrum[24], 136 if centre == gap - 12 else 0)
                self.assertEqual(sum(v for k, v in spectrum.items() if k < 34),
                                 18 if (centre, gap) == (0, 17) else 154)

    def test_nearby_counts_and_necessity_of_nonnegative_costs(self):
        self.assertEqual(even_sums([8]*6)[16], 15)
        self.assertEqual(even_sums([8]*7)[16], 21)
        # One negative signed cost can have a positive even gap. The
        # ground-state energy-density argument is necessary for T30.2.
        spectrum = even_sums([-8] + [24]*17)
        self.assertEqual(spectrum[16], 17)
        self.assertEqual(sum(v for k, v in spectrum.items() if k <= 34), 18)

    def test_free_upper_bound_on_second_grade(self):
        # Seven real NS modes at each of grades 1/2 and 3/2.
        grade = even_sums([8]*7 + [24]*7)
        self.assertEqual(grade[32], 84)
        # Three index -2 currents, then ordered pairs of index -1 currents.
        left = 3 + len(list(itertools.combinations_with_replacement(range(3), 2)))
        self.assertEqual(left + 3*14 + grade[32], 135)


if __name__ == "__main__":
    unittest.main()
