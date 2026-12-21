"""Exact checks for the two-site graded ribbon projection."""

from fractions import Fraction
from itertools import combinations, product
import unittest


CHARGES = tuple(product(range(2), repeat=2))
ZERO = (0, 0)
EMPTY = (None, 0)
# Singleton coordinates represent vertices and two-element coordinates edges.
COORDINATES = tuple((q,) for q in CHARGES) + tuple(combinations(CHARGES, 2))
LOCAL_BASIS = (EMPTY, (None, 1)) + tuple(product(CHARGES, COORDINATES))
WORD_BASIS = tuple(product(LOCAL_BASIS, repeat=2))


def add(p, q):
    return p[0] ^ q[0], p[1] ^ q[1]


def grade(letter):
    charge, coordinate = letter
    return coordinate if charge is None else charge[0]


def coupon(site, charge, vector):
    """Shift the local register or spare grade, with the prefix character."""
    output = {}
    for word, coefficient in vector.items():
        register, coordinate = word[site]
        if register is None:
            shifted = (None, coordinate ^ charge[0])
        else:
            shifted = (add(register, charge), coordinate)
        target = word[:site] + (shifted,) + word[site + 1:]
        sign = (-1) ** (charge[1] * sum(map(grade, word[:site])))
        output[target] = sign * coefficient
    return output


def physical_vector(charge):
    """Unnormalized equal sum of the eight one-mark basis words."""
    vector = {}
    for coordinate in COORDINATES:
        if charge in coordinate:
            mark = (charge, coordinate)
            vector[(mark, EMPTY)] = 1
            vector[(EMPTY, mark)] = 1
    return vector


def project(charge, vector):
    line = physical_vector(charge)
    overlap = sum(coefficient * vector.get(word, 0) for word, coefficient in line.items())
    norm_squared = sum(coefficient**2 for coefficient in line.values())
    amplitude = Fraction(overlap, norm_squared)
    return {word: amplitude * coefficient for word, coefficient in line.items()} if amplitude else {}


class RibbonProjectionTest(unittest.TestCase):
    def test_unitary_fusion_and_exchange_on_the_word_basis(self):
        for site, charge in product(range(2), CHARGES):
            image = [coupon(site, charge, {word: 1}) for word in WORD_BASIS]
            self.assertTrue(all(len(vector) == 1 for vector in image))
            self.assertEqual({next(iter(vector)) for vector in image}, set(WORD_BASIS))
            for word, vector in zip(WORD_BASIS, image):
                target, coefficient = next(iter(vector.items()))
                self.assertEqual(abs(coefficient), 1)
                self.assertEqual(sum(map(grade, target)) % 2, (sum(map(grade, word)) + charge[0]) % 2)
        for word in WORD_BASIS:
            vector = {word: 1}
            for site in range(2):
                self.assertEqual(coupon(site, ZERO, vector), vector)
                for p, r in product(CHARGES, repeat=2):
                    self.assertEqual(coupon(site, r, coupon(site, p, vector)),
                                     coupon(site, add(p, r), vector))
            for p, r in product(CHARGES, repeat=2):
                left_first = coupon(1, r, coupon(0, p, vector))
                right_first = coupon(0, p, coupon(1, r, vector))
                sign = (-1) ** (p[0] * r[1])
                self.assertEqual(left_first, {key: sign * value for key, value in right_first.items()})

    def test_projection_changes_the_exchange_relation(self):
        p, r = (1, 0), (0, 1)
        for q in CHARGES:
            with self.subTest(spectator=q):
                initial = physical_vector(q)
                self.assertEqual(sum(coefficient**2 for coefficient in initial.values()), 8)
                for site, charge in product(range(2), CHARGES):
                    if charge != ZERO:
                        shifted = add(q, charge)
                        expected = {key: Fraction(1, 8) for key in physical_vector(shifted)}
                        self.assertEqual(project(shifted, coupon(site, charge, initial)), expected)

                target = add(add(q, p), r)
                left_first = coupon(1, r, coupon(0, p, initial))
                right_first = coupon(0, p, coupon(1, r, initial))
                self.assertTrue(left_first)
                self.assertEqual(left_first, {key: -value for key, value in right_first.items()})
                self.assertEqual(project(target, left_first), {})
                self.assertEqual(project(target, right_first), {})

                projected_left_first = project(target, coupon(1, r, project(add(q, p), coupon(0, p, initial))))
                projected_right_first = project(target, coupon(0, p, project(add(q, r), coupon(1, r, initial))))
                expected = {key: Fraction(1, 64) for key in physical_vector(target)}
                self.assertEqual(projected_left_first, expected)
                self.assertEqual(projected_right_first, expected)
                self.assertEqual(
                    {key: projected_left_first[key] + projected_right_first[key] for key in expected},
                    {key: Fraction(1, 32) for key in expected},
                )


if __name__ == "__main__":
    unittest.main()
