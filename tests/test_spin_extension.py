"""Exact local sign tests for W69–W70, with G=C3 and V=1+chi.

Four sites, two bits per site. Scalars are powers of exp(2 pi i/12).
Only the local identities are tested here. They need no sea divisibility.
"""
import unittest
from itertools import product


N = 4
WORDS = range(1 << (2 * N))
HALF = 6
THIRD = 4


def degree(word, site):
    return ((word >> (2 * site)) & 3).bit_count()


def diagonal(phases):
    return [(x, f % 12) for x, f in zip(WORDS, phases)]


def compose(*ops):
    """Apply the rightmost monomial matrix first, in ket order."""
    result = []
    for x in WORDS:
        phase = 0
        for op in reversed(ops):
            x, p = op[x]
            phase += p
        result.append((x, phase % 12))
    return result


def adjoint(op):
    inverse = [None] * len(op)
    for x, (y, phase) in enumerate(op):
        inverse[y] = (x, -phase % 12)
    return inverse


def majorana(site):
    """Physical CAR, on the fixed flavour at this site."""
    bit = 1 << (2 * site)
    return [(x ^ bit, HALF * ((x & (bit - 1)).bit_count() % 2))
            for x in WORDS]


def gauge(values):
    """W64 determinant phase times exterior action of diagonal site matrices."""
    scalar = -sum(a+b for a, b in values[::2])
    return diagonal(scalar + sum(p for j, p in enumerate(sum(values, ())) if x >> j & 1)
                    for x in WORDS)


def odd(site):
    # A sampled half turn. The two exterior plateaux are -1 and +1.
    angles = [HALF] * site + [3] + [0] * (N-site-1)
    return compose(majorana(site), gauge([(p, p) for p in angles]))


def shift_phase(op, extra):
    return [(y, (p+extra) % 12) for y, p in op]


class SpinExtension(unittest.TestCase):
    def test_jordan_wigner_prefix_cancels_on_every_word(self):
        for j in range(N):
            unitary = odd(j)
            scalar = -6 if j % 2 == 0 else 0
            for x in WORDS:
                self.assertEqual(unitary[x], (x ^ (1 << (2*j)), (scalar+3*degree(x, j)) % 12))
            self.assertEqual(compose(adjoint(unitary), unitary), compose())
        for j in range(N-1):
            self.assertEqual(compose(odd(j), odd(j+1)), compose(odd(j+1), odd(j)))
            # A bare field's string crosses earlier sites only.
            self.assertEqual(compose(majorana(j), odd(j+1)), compose(odd(j+1), majorana(j)))
            self.assertEqual(compose(odd(j), majorana(j+1)),
                             shift_phase(compose(majorana(j+1), odd(j)), HALF))

    def test_excess_flux_detected_on_both_charge_parities(self):
        # The physical grade is z^b g, and the charge parity is a.
        w = compose(adjoint(odd(0)), odd(3))
        for a, b, k in product(range(2), range(2), range(3)):
            psi = majorana(1) if a else compose()
            sign = HALF * (a+b)
            path = gauge([(0, 0), (1, 2), (3, 5), (sign, sign + k*THIRD)])
            image = compose(psi, path, w, adjoint(path), adjoint(psi))
            self.assertEqual(image, shift_phase(w, b*HALF))
            if a:
                self.assertNotEqual(compose(path, w, adjoint(path)), image)

    def test_odd_wrapped_matrix_needs_the_prefix_conjugation(self):
        # Swap charged bits at the two ends and flip the last fixed bit.
        # This is an ordinary odd G-invariant spin operator on the wrapped pair.
        swap = []
        for x in WORDS:
            change = (x >> 1 ^ x >> 7) & 1
            swap.append((x ^ (change << 1) ^ (change << 7) ^ (1 << 6), 0))
        for k in (1, 2):
            prefix = gauge([(0, k*THIRD), (0, 0), (0, 0), (0, 0)])
            source = compose(prefix, swap, adjoint(prefix))
            row = gauge([(0, 0), (0, 2), (0, 3), (0, k*THIRD)])
            self.assertEqual(compose(row, source), compose(swap, row))
            self.assertNotEqual(compose(row, swap), compose(swap, row))
            # Reversing the source orientation fails on a transition of each parity.
            wrong = compose(adjoint(prefix), swap, prefix)
            for x in (2, 3):
                self.assertNotEqual(compose(row, wrong)[x], compose(swap, row)[x])

    def test_spin_insertion_differs_from_retained_car_off_the_prepared_space(self):
        # c_0^* c_1 on two sites versus c_0^* c_2 on three, one mode per site.
        # Occupied slots are ordered by increasing index. Test input 0,p,1.
        for p in (0, 1):
            initial = (1 << 2) | (p << 1)
            final = 1 | (p << 1)
            spin = (final, 0)  # two-site hopping with identity on the inserted bit
            removed = initial ^ (1 << 2)
            car = (removed | 1, HALF * removed.bit_count())
            self.assertEqual(spin == car, p == 0)


if __name__ == "__main__":
    unittest.main()
