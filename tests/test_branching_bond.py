"""Finite exact HJ10 checks for PR102, independent of the spectral estimates."""
import unittest
from scripts import haagerup_overlap as hj


rho = hj.R[0]


def dim(c):
    return hj.ONE if c in hj.G else hj.D


def multiplier(c):
    return hj.D if c in hj.G else -hj.INV


def compressed_entry(source, target, total, block):
    """Trace the exposed Fb leg after recoupling both trees.

    At the intermediate cut, the b crossing with the first site exits
    into the ordinary unit. The last two labels then feed the tested block.
    Keep the output multiplied by the dimension of the original total.
    """
    def leg(a, pair, outer):
        left, right = pair
        return (hj.f(a, left, right, outer, left, total)
                * hj.crossing(left, left, a, 0))

    return sum((dim(outer)*leg(a, source, outer)*leg(a, target, outer)
                * block.get(outer, hj.ZERO)
                for a in hj.B for outer in hj.fusion(a, total)), hj.ZERO)


class BranchingBondTest(unittest.TestCase):
    def test_height_multiplier_and_arc(self):
        for c in hj.ALL:
            self.assertEqual(hj.D*hj.crossing(c, c, 0, 0), multiplier(c))
            weight = sum((dim(a)*dim(t)*multiplier(a)*multiplier(t)
                          for a in hj.ALL for t in hj.fusion(a, c)), hj.ZERO)
            norm = dim(c)*sum((dim(a)*dim(a) for a in hj.ALL), hj.ZERO)
            self.assertEqual(weight, norm*hj.crossing(c, c, 0, 0))

    def test_cut_on_each_block(self):
        attenuation = -hj.INV*hj.INV
        vacant = (0, 0)
        left, right = (0, rho), (rho, 0)
        pair = (rho, rho)
        # One coefficient at a time, before the scalar weights in the bond.
        for src, dst, label in ((vacant, pair, 0), (left, right, rho),
                                (left, pair, rho), (right, pair, rho)):
            for a, b in ((src, dst), (dst, src)):
                self.assertEqual(compressed_entry(a, b, label, {label: hj.ONE}),
                                 dim(label)*attenuation)
        for a in (vacant, left, right, pair):
            identity = {label: hj.ONE for label in hj.fusion(*a)}
            for label in identity:
                self.assertEqual(compressed_entry(a, a, label, identity),
                                 dim(label))
        trivalent = {c: hj.f(rho, rho, rho, c, rho, rho)
                     for c in hj.fusion(*pair)}
        trace = sum((dim(c)*v for c, v in trivalent.items()), hj.ZERO)
        self.assertEqual(trace, hj.ZERO)
        for label, coeff in trivalent.items():
            self.assertEqual(compressed_entry(pair, pair, label, trivalent),
                             dim(label)*attenuation*coeff)

    def test_marked_paths(self):
        states = ("", "23", "234", "134", "034", "0234", "1234", "234", "23", "")
        kinds = []
        for src, dst in zip(states, states[1:]):
            a, b = set(map(int, src)), set(map(int, dst))
            links = []
            for j in range(8):
                edge = {j, (j+1) % 8}
                if a-edge != b-edge:
                    continue
                counts = (len(a & edge), len(b & edge))
                if counts == (1, 1):
                    links.append((j, "H"))
                elif sum(counts) == 3:
                    links.append((j, "B"))
                elif set(counts) == {0, 2}:
                    links.append((j, "J"))
            self.assertEqual(len(links), 1)
            kinds.append(links[0][1])
        self.assertEqual("".join(kinds), "JBHHBHBBJ")
        # In a unit triple the first pair has total rho. The two
        # four-particle preparations differ by a single recoupling.
        coefficient = (hj.f(rho, rho, rho, rho, rho, rho)
                       * 3**kinds.count("H") / 2**(kinds.count("B")//2))
        self.assertEqual(coefficient, 9*(2-hj.S)/4)
