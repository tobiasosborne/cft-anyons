"""Finite permutation regressions for F13 and F14 on D8."""

import itertools
import unittest

if __package__:
    from .test_cube_selection import G, INV, R, S, coordinates, mul, shift
else:
    from test_cube_selection import G, INV, R, S, coordinates, mul, shift


def conjugate(h, g):
    return mul(mul(h, g), INV[h])


def shift_state(state, steps):
    seam, heights = state
    for _ in range(abs(steps)):
        if steps < 0:
            heights = (*heights[1:], mul(seam, heights[0]))
        else:
            heights = shift(seam, heights)
    return seam, heights


def endpoint(state, grade, site=0):
    """Use a conjugation basis, with a vector of grade g labelled by g."""
    seam, heights = shift_state(state, -site)
    output = conjugate(INV[heights[0]], grade)
    return shift_state((mul(seam, grade), heights), site), output


def tensor_endpoint(state, g, h):
    seam, heights = state
    acting = INV[heights[0]]
    return (mul(seam, mul(g, h)), heights), (conjugate(acting, g), conjugate(acting, h))


def translate_heights(h, heights):
    return tuple(mul(h, x) for x in heights)


def cut_chart(state):
    seam, heights = state
    return mul(INV[seam], heights[-1]), *heights[:-1]


def store_chart(seam, chart):
    return seam, (*chart[1:], mul(seam, chart[0]))


def cut_gate(state):
    """Swap the two interior heights of the chart interval [-2, 1]."""
    left, right, *rest = cut_chart(state)
    return store_chart(state[0], (right, left, *rest))


class CubeStringTests(unittest.TestCase):
    def test_tensor_order_at_cut(self):
        for seam, first in itertools.product(G, repeat=2):
            state = seam, (first, R, S, 0)
            after_v, v = endpoint(state, R)
            after_w, w = endpoint(after_v, S)
            self.assertEqual((after_w, (v, w)), tensor_endpoint(state, R, S))

            after_w_first, _ = endpoint(state, S)
            reversed_order, _ = endpoint(after_w_first, R)
            self.assertNotEqual(reversed_order[0], after_w[0])

    def test_exchange_from_shift(self):
        j, k = 1, 3
        for seam, first, second in itertools.product(G, repeat=3):
            state = seam, (S, first, R, second, 0)
            g, h = R, S
            after_w, w = endpoint(state, h, k)
            self.assertEqual(after_w, (
                mul(seam, h),
                (*translate_heights(INV[h], state[1][:k]), *state[1][k:]),
            ))
            lhs, v = endpoint(after_w, g, j)

            after_v, crossed_v = endpoint(state, conjugate(h, g), j)
            rhs, crossed_w = endpoint(after_v, h, k)
            self.assertEqual((lhs, v, w), (rhs, crossed_v, crossed_w))

            uncrossed_v, _ = endpoint(state, g, j)
            uncrossed_rhs, _ = endpoint(uncrossed_v, h, k)
            self.assertNotEqual(lhs[0], uncrossed_rhs[0])

    def test_cut_gate_correction_is_seam_independent(self):
        for seam, left, right, g in itertools.product(G, repeat=4):
            chart = (left, right, S, R)
            state = store_chart(seam, chart)
            # Apply L D_g L* D_g* from right to left in stored heights.
            before = (mul(seam, INV[g]), state[1])
            after_adjoint_gate = cut_gate(before)
            defect = (seam, after_adjoint_gate[1])
            corrected = cut_gate(defect)
            self.assertEqual(cut_chart(corrected),
                             (mul(g, left), mul(INV[g], right), S, R))
            self.assertEqual(corrected[0], seam)

            for h in (R, S):
                tube_state = conjugate(h, seam), translate_heights(h, state[1])
                gated_seam, gated_heights = cut_gate(state)
                self.assertEqual(cut_gate(tube_state),
                                 (conjugate(h, gated_seam), translate_heights(h, gated_heights)))
        self.assertNotEqual(cut_chart(cut_gate((R, (S, 0, R, S)))),
                            cut_chart((R, (S, 0, R, S))))


class CubeStripTests(unittest.TestCase):
    def test_difference_gate_preserves_endpoints_and_prefix_equivariance(self):
        spins = coordinates((R, INV[R], S))
        bits = [sum((sign != spins[0][i]) << i for i, sign in enumerate(row))
                for row in spins]
        heights = {word: g for g, word in enumerate(bits)}

        def gate(path, mask):
            first, middle, last = map(bits.__getitem__, path)
            a, b = first ^ middle, middle ^ last
            # Apply a two-link swap on each selected component.
            new_a = a ^ ((a ^ b) & mask)
            return path[0], heights[first ^ new_a], path[-1]

        asymmetric_failure = False
        for first, middle, last, h in itertools.product(G, repeat=4):
            path = first, middle, last
            translated = translate_heights(h, path)
            gated = gate(path, 0b111)
            self.assertEqual(gated, (first, heights[bits[first] ^ bits[middle] ^ bits[last]], last))
            self.assertEqual(gate(gated, 0b111), path)
            self.assertEqual(gate(translated, 0b111), translate_heights(h, gated))
            asymmetric_failure |= (
                gate(translated, 0b001) != translate_heights(h, gate(path, 0b001))
            )
        self.assertTrue(asymmetric_failure)
