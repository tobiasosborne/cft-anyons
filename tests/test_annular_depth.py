"""Small-ring causal cones for the one-bond winding readout of L37."""
import unittest

import numpy as np


def edge_ends(j, n):
    return (1 << j) | (1 << ((j+1) % n))


def layers(n):
    # All matchings, including idle vertices.
    for mask in range(1 << n):
        if mask & ((mask << 1) | (mask >> (n-1))):
            continue
        yield [(1 << j, edge_ends(j, n)) for j in range(n) if mask & (1 << j)]


def first_full_cone(n):
    choices = list(layers(n))
    full = (1 << n)-1
    reach = {(edge_ends(0, n), 1)}
    for d in range(1, n):
        nxt = set()
        for sites, edges in reach:
            for layer in choices:
                supports, bonds = sites, edges
                for bit, ends in layer:
                    if ends & sites:
                        supports |= ends
                        bonds |= bit
                if bonds == full:
                    return d
                nxt.add((supports, bonds))
        reach = nxt
    raise AssertionError("no returning cone")


def opposing_paths(n):
    # Edges in time order. The first is a cup, then adjacent unitary
    # exchanges send the particles in opposite directions.
    ops = [[0]]
    left, right = 0, 1
    while (left-right) % n != 1:
        layer = [right]
        right = (right+1) % n
        if (left-right) % n != 1:
            left = (left-1) % n
            layer.append(left)
        ops.append(layer)
    return ops, right


class AnnularDepth(unittest.TestCase):
    def test_exhaustive_last_edge_obstruction(self):
        for n in range(4, 13):
            self.assertEqual(first_full_cone(n), (n+1)//2)

    def test_explicit_circuit(self):
        for n in range(4, 76):
            layers_used, measured = opposing_paths(n)
            self.assertEqual(len(layers_used), (n+1)//2)
            reached = {measured}
            for layer in layers_used:
                if len(layer) == 2:
                    self.assertFalse(edge_ends(layer[0], n) & edge_ends(layer[1], n))
                reached.update(layer)
            self.assertEqual(reached, set(range(n)))

    def test_character_readout_and_wrong_crossing(self):
        # Vec(C5). Right-moving grade j and left-moving grade -j.
        # Moving the latter through the left cut uses its dual j.
        omega = np.exp(2j*np.pi/5)
        for k in range(5):
            cup = np.ones(5)/np.sqrt(5)
            meet = cup * omega**(k*np.arange(5))
            for label in range(5):
                column = omega**(label*np.arange(5))/np.sqrt(5)
                probability = abs(np.vdot(column, meet))**2
                self.assertAlmostEqual(probability, int(k == label))
                if label == k and k:
                    self.assertAlmostEqual(abs(np.vdot(column, meet.conj())), 0.)


if __name__ == "__main__":
    unittest.main()
