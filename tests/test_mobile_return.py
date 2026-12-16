"""Finite tests of the one-mark path and the common hopping rule in L35."""
from itertools import combinations, product
from math import pi
import unittest

import numpy as np


def legal(word):
    pairs = "RR LL LH HR BR AL AH RB RA HA".split()
    return all(a+b in pairs for a, b in zip(word, word[1:]+word[:1]))


def exclusion_energy(n, k):
    sites = list(combinations(range(n), k))
    index = {x: j for j, x in enumerate(sites)}
    mat = 2*k*np.eye(len(sites))
    for j, x in enumerate(sites):
        for a in x:
            b = (a+1) % n
            if b not in x:
                i = index[tuple(sorted(set(x)-{a} | {b}))]
                mat[i, j] -= 1
                mat[j, i] -= 1
    return np.linalg.eigvalsh(mat)[0]


def branch(turn, gamma):
    return gamma+(turn-gamma+.5) % 1-.5


def unshifted(n, t, gamma):
    z = 1+(n-1)*n**-4
    return 2-2*np.cos(2*pi*(t-gamma)/n)/z


class MobileReturn(unittest.TestCase):
    def test_free_ends(self):
        for n in range(4, 8):
            words = {m+''.join(rest) for m in 'BA' for rest in product('RLH', repeat=n-1)
                     if legal(m+''.join(rest))}
            expected = {'B'+'R'*(n-1)}
            expected.update('A'+'L'*j+'H'+'R'*(n-2-j) for j in range(n-1))
            self.assertEqual(words, expected)
            for word in words:
                for a, b in [('BR', 'AH'), ('AH', 'BR'), ('HR', 'LH'), ('LH', 'HR')]:
                    for i in range(n):
                        j = (i+1) % n
                        if word[i]+word[j] == a:
                            changed = list(word)
                            changed[i], changed[j] = b
                            self.assertIn(''.join(changed), words)

    def test_free_path_gap_and_missing_channel(self):
        for n in (4, 8, 12):
            delta = n**-2
            for copies in (0, 2):
                emission = np.eye(3)[:, :copies]
                rows = np.zeros((3*(n-1), copies+3*(n-1)))
                rows[:3, :copies] = -delta*emission
                rows[:, copies:] = np.kron(np.eye(n-1)-np.eye(n-1, k=-1), np.eye(3))
                vals = np.linalg.eigvalsh(rows.T@rows)
                self.assertEqual(np.count_nonzero(vals < 1e-12), copies)
                self.assertGreaterEqual(n**2*vals[copies], 1.-1e-12)
                if copies:
                    frame = np.vstack([np.eye(copies)]+[delta*emission]*(n-1))
                    np.testing.assert_allclose(rows@frame, 0., atol=1e-12)
                    np.testing.assert_allclose(frame.T@frame, (1+(n-1)*delta**2)*np.eye(copies))

    def test_position_wave_and_return_correction(self):
        gamma = 1/11
        t = [branch(x, gamma) for x in (0., .5, 1/3, 2/3, 5/13)]
        for n in (4, 13, 51):
            z = 1+(n-1)*n**-4
            bmax = max(unshifted(n, x, gamma) for x in t)
            for x in t:
                shift = np.roll(np.eye(n, dtype=complex), 1, axis=0)
                shift[0, -1] = np.exp(2j*pi*x)
                p = np.exp(-2j*pi*gamma/n)
                plain = 2*np.eye(n)-(p*shift+(p*shift).conj().T)/z
                raw = plain-bmax*np.eye(n)
                correction = bmax-unshifted(n, x, gamma)
                self.assertGreaterEqual(correction, 0.)
                lifted = raw+correction*np.eye(n)
                wave = np.exp(-2j*pi*x*np.arange(n)/n)/np.sqrt(n)
                np.testing.assert_allclose(shift@wave, np.exp(2j*pi*x/n)*wave, atol=1e-12)
                np.testing.assert_allclose(lifted@wave, 0., atol=1e-12)
                vals = np.linalg.eigvalsh(lifted)
                self.assertAlmostEqual(vals[0], 0.)
                self.assertGreater(vals[1]*n**2, 1.)
                self.assertAlmostEqual(np.vdot(wave, raw@wave).real, -correction)

    def test_many_marks_and_two_mark_margin(self):
        # The crude quadratic bound alone is insufficient at k=2.
        for n in range(4, 10):
            for k in range(2, n+1):
                e = exclusion_energy(n, k)
                r = np.arange(k)-(k-1)/2
                self.assertAlmostEqual(e, sum(2-2*np.cos(2*pi*r/n)))
        for n in (100, 500, 3000):
            gamma = 1/11
            bmax = max(unshifted(n, branch(x, gamma), gamma) for x in (0., .5, 2/3))
            self.assertGreater(pi**2-n**2*bmax, 1.)
            self.assertGreater(n**2*(4-4*np.cos(pi/n)-bmax)-pi**2, 1.)
            for k in range(3, n+1):
                self.assertGreater(4*k*(k*k-1)/3-pi**2*(k-1)-n**2*bmax, 1.)


if __name__ == "__main__":
    unittest.main()
