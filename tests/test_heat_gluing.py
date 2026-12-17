"""Finite checks for A43 gluing and A42 boundary wiring."""
from fractions import Fraction
from itertools import product
from math import prod
import unittest


def partition(size, edges):
    labels = list(range(size))
    for left, right in edges:
        keep, merge = labels[left], labels[right]
        labels = [keep if label == merge else label for label in labels]
    return labels


def component_count(size, edges):
    return len(set(partition(size, edges)))


def samples(edges):
    for mask in product((False, True), repeat=len(edges)):
        active = [edge for edge, opened in zip(edges, mask) if opened]
        yield [(a, b) for a, b, _ in active], prod(v for _, _, v in active)


class HeatGluingTests(unittest.TestCase):
    def test_exact_time_identification_and_join(self):
        q = Fraction(9, 4)
        for vertical in (Fraction(1, 3), Fraction(7, 2)):
            with self.subTest(vertical=vertical):
                # Two rows of two terminals, with time-reversal symmetry.
                edges = [(0, 1, Fraction(2, 3)), (2, 3, Fraction(2, 3)),
                         (0, 2, vertical), (1, 3, vertical)]
                configurations = list(samples(edges))
                closure = [(0, 2), (1, 3)]
                interface = [(2, 4), (3, 5)]
                z = z_circle = no_hit_circle = 0
                free_hit = free_top = wired_hit = wired_top = z_wired = 0
                for opened, activity in configurations:
                    labels = partition(4, opened)
                    hit = bool(set(labels[:2]) & set(labels[2:]))
                    free_weight = activity * q ** len(set(labels))
                    closed_weight = activity * q ** component_count(4, opened + closure)
                    wired_labels = partition(4, opened + [(0, 1)])
                    wired_weight = activity * q ** len(set(wired_labels))
                    z += free_weight
                    z_circle += closed_weight
                    z_wired += wired_weight
                    if hit:
                        free_hit += free_weight
                        wired_hit += wired_weight
                    else:
                        no_hit_circle += closed_weight
                    if labels[2] == labels[3]:
                        free_top += free_weight
                    if wired_labels[2] == wired_labels[3]:
                        wired_top += wired_weight

                z_two = sum(
                    a * b * q ** component_count(
                        8, first + [(x + 4, y + 4) for x, y in second] + interface
                    )
                    for (first, a), (second, b) in product(configurations, repeat=2)
                )
                p_circle = no_hit_circle / z_circle
                self.assertGreater(p_circle, 0)
                self.assertLess(p_circle, 1)
                self.assertLessEqual(p_circle * z_circle * z, z_two)
                self.assertGreater(z_circle * z, z_two)

                # On two terminals, connectedness determines the entire top partition.
                self.assertGreater(wired_top / z_wired, free_top / z)
                self.assertLessEqual(wired_top / z_wired - free_top / z,
                                     wired_hit / z_wired)
                self.assertLessEqual(wired_hit / z_wired, q * free_hit / z)

    def test_diagram_loop_powers(self):
        d = Fraction(3, 2)
        n = 3
        for ring in (False, True):
            last_generator = 2 * n if ring else 2 * n - 1
            words = [(), (1,), (2,), (1, 1), (2, 1, 2), (1, 3, 5),
                     tuple(range(2, last_generator + 1, 2))]
            for word in words:
                with self.subTest(ring=ring, word=word):
                    steps = len(word) + 1
                    # The last layer is a blank time interval.
                    strands, dual = [], []
                    for row, generator in enumerate((*word, 0)):
                        lower = 2 * n * row
                        upper = lower + 2 * n
                        if generator:
                            first, second = generator - 1, generator % (2 * n)
                            strands.extend([(lower + first, lower + second),
                                            (upper + first, upper + second)])
                        for site in range(2 * n):
                            if not generator or site not in (first, second):
                                strands.append((lower + site, upper + site))

                        cut = (generator - 1) // 2 if generator % 2 else None
                        for line in range(n):
                            if line != cut:
                                dual.append((n * row + line, n * (row + 1) + line))
                        if generator and generator % 2 == 0:
                            right = generator // 2
                            dual.append((n * row + right - 1, n * row + right % n))

                    strand_size = 2 * n * (steps + 1)
                    dual_size = n * (steps + 1)
                    cups = [(end + site, end + site + 1)
                            for end in (0, 2 * n * steps)
                            for site in range(0, 2 * n, 2)]
                    free_loops = component_count(strand_size, strands + cups)
                    free_components = component_count(dual_size, dual)
                    odd = sum(generator % 2 for generator in word)
                    even = len(word) - odd
                    activity = d ** (-odd + even)
                    self.assertEqual(d ** n * d ** free_loops,
                                     activity * (d ** 2) ** free_components)

                    closed_loops = component_count(
                        strand_size, strands + [(i, 2 * n * steps + i) for i in range(2 * n)]
                    )
                    closed_components = component_count(
                        dual_size, dual + [(i, n * steps + i) for i in range(n)]
                    )
                    closed_weight = activity * (d ** 2) ** closed_components
                    if ring and word == (2, 4, 6):
                        # A single thickened component wraps both torus cycles.
                        self.assertEqual(closed_weight, d ** 2 * d ** closed_loops)
                    else:
                        self.assertEqual(closed_weight, d ** closed_loops)
