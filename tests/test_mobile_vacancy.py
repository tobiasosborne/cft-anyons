"""PR93, four-site regression for the marked cylinder amplitudes.

Use a three-dimensional real occupied space with the ordinary Euclidean
cup. The two physical seams are identity and diag(1,-1,-1) on this space.
This is a test of the circle and through-path evaluations on pinned
vectors, not a reconstruction or a finite-size gap estimate.
"""
from functools import lru_cache
import unittest


# Coefficients in Z[p] with p^2=p+1. The tilted weight is p^2 and the
# auxiliary cup weights are p, p-1. For the circle value -1 a second
# variable w has w^2+w+1=0. Track its exponent modulo 3 in each state.
ONE = (1, 0)
ZERO = (0, 0)
PHI = (0, 1)
PHI_INV = (-1, 1)


def product(x, y):
    a, b = x
    c, d = y
    return a*c + b*d, a*d + b*c + b*d


@lru_cache(None)
def transitions(word, auxiliary, seam):
    """Expand 48*T after a positive diagonal similarity.

    Each extra pair of occupied letters multiplies a basis amplitude by
    sqrt(3), so creation has coefficient 48 and annihilation 16. The
    similarity cancels at the specified endpoints.
    """
    pairs = {(1, -1): PHI, (-1, 1): PHI_INV} if auxiliary else {
        (j, j): ONE for j in (1, 2, 3)
    }
    out = []
    diag = 0
    for i, a in enumerate(word):
        j = (i+1) % len(word)
        b = word[j]
        diag += 3 if bool(a) == bool(b) else -3
        if not (a or b):
            moves = [(c, d, 48, weight) for (c, d), weight in pairs.items()]
        elif bool(a) != bool(b):
            moves = [(b, a, 144, ONE)]
        elif (a, b) in pairs:
            moves = [(0, 0, 16, pairs[a, b])]
        else:
            moves = []
        for c, d, scalar, weight in moves:
            phase = 0
            if j == 0:
                if auxiliary and seam == "tilt":
                    weight = product(weight, {1: (1, 1), -1: (2, -1)}[d-b])
                elif auxiliary and seam == "phase":
                    phase = d-b
                elif not auxiliary and seam == "flip":
                    if (d in (2, 3)) != (b in (2, 3)):
                        scalar = -scalar
            y = list(word)
            y[i], y[j] = c, d
            out.append((tuple(y), phase, product((scalar, 0), weight)))
    return out + [(word, 0, (diag, 0))]


def pinned(pin, auxiliary, seam, marks=()):
    state = {(pin, 0): ONE}
    result = []
    for step in range(13):
        for time, site, occupied in marks:
            if time == step:
                state = {key: c for key, c in state.items()
                         if bool(key[0][site]) == occupied}
        (x, y), (a, b), (u, v) = [state.get((pin, k), ZERO) for k in range(3)]
        result.append((x-u, y-v, a-u, b-v))
        new = {}
        for (word, exponent), coeff in state.items():
            for target, shift, weight in transitions(word, auxiliary, seam):
                key = target, (exponent+shift) % 3
                x, y = new.get(key, ZERO)
                a, b = product(coeff, weight)
                new[key] = x+a, y+b
        state = new
    return result


class MobileVacancyTest(unittest.TestCase):
    def test_vacant_pin(self):
        pin = (0, 0, 0, 0)
        for marks in ((), ((3, 0, True), (7, 2, False))):
            self.assertEqual(pinned(pin, False, "ordinary", marks),
                             pinned(pin, True, "tilt", marks))
            self.assertEqual(pinned(pin, False, "flip", marks),
                             pinned(pin, True, "phase", marks))

    def test_one_through(self):
        # The first colour is fixed by the physical seam.
        pin = (1, 0, 0, 0)
        for marks in ((), ((2, 3, True), (6, 1, False))):
            self.assertEqual(pinned(pin, False, "flip", marks),
                             pinned(pin, True, "ordinary", marks))

    def test_first_winding(self):
        pin = (0, 0, 0, 0)
        plain = pinned(pin, False, "ordinary")
        flipped = pinned(pin, False, "flip")
        self.assertEqual(plain[:4], flipped[:4])
        self.assertGreater(plain[4][0], flipped[4][0])


if __name__ == "__main__":
    unittest.main()
