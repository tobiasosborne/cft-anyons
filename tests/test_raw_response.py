"""Finite diagnostics for the two different time constructions in L64–L67.

The first tests use the position band of the cyclic clock. The others
exercise the alternating register algebra with a finite Fourier leg.
They do not approximate a Haagerup Hamiltonian.
"""
import unittest

import numpy as np


def quarters(n):
    a = (np.arange(n) < n//4).astype(float)
    return a, np.roll(a, n//2)


def position_response(n):
    """Act on the two cuts of the constant vector, at the L64 time."""
    a, b = quarters(n)
    # t = Z/(8*pi*n**38). Combine it with n**40/Z before exponentiation.
    phase = (n*n/(2*np.pi))*np.sin(np.pi*np.fft.fftfreq(n))**2
    evolved = np.fft.ifft(np.exp(-1j*phase)*np.fft.fft(b))
    amplitude = a@evolved/n
    return amplitude - amplitude.conjugate()


def register_propagators(depth):
    """L65 (2) at a time when the one-leg return vanishes exactly.

    The three equally weighted leg energies 3, 4, 5 give a cyclic
    permutation at 2*pi/3 in the Fourier basis. There are two nonempty
    letters, hence 2**r states of length r. Use propagators at positive
    time with the Heisenberg sign. The unmatched energy 3 gives phase 1.
    """
    size = 2**(depth+1)-1
    for colour in (0, 1):
        u = np.eye(size)
        for r in range(colour, depth, 2):
            # One tail, paired with its two possible prefixed states.
            for j in range(2**r):
                tail = 2**r-1+j
                first = 2**(r+1)-1+j
                second = first+2**r
                u[:, [tail, first, second]] = u[:, [first, second, tail]]
        yield u


class RawResponse(unittest.TestCase):
    def test_signed_position_response(self):
        # Cross-check Fourier propagation against direct diagonalisation.
        n = 20
        a, b = quarters(n)
        shift = np.roll(np.eye(n), 1, axis=0)
        e, v = np.linalg.eigh(2*np.eye(n)-shift-shift.T)
        plus = (v*np.exp(1j*e*(n*n/(8*np.pi))))@v.T
        at = plus@np.diag(a)@plus.conj().T
        comm = at@np.diag(b)-np.diag(b)@at
        self.assertAlmostEqual(comm.sum()/n, position_response(n), places=12)
        self.assertLess(abs(position_response(2**14)-.25j), .001)

    def test_fixed_quarters_and_frequency_pairs(self):
        for n in (16, 24, 64):
            a, b = quarters(n)
            for q in (2, 3, 5):
                for coarse, fine in zip((a, b), quarters(n*q)):
                    np.testing.assert_array_equal(np.repeat(coarse, q), fine)
            # Pair m with -m before squaring. For these sizes the Nyquist
            # coefficient is zero. Compare with the exact overlap count.
            coeff = np.fft.fft(a)/n
            self.assertAlmostEqual(np.linalg.norm(coeff[1::2])**2, 1/8)
            variance = 8*np.sum(abs(coeff[1:n//2])**4)
            self.assertAlmostEqual(variance, 5/192+1/(3*n*n))

    def test_opposite_durations_do_not_erase_a_record(self):
        u0, u1 = register_propagators(4)
        for u in (u0, u1):
            np.testing.assert_array_equal(u.T@u, np.eye(len(u)))
        self.assertEqual(u1[0, 0], 1)
        self.assertEqual(u0[0, 0], 0)
        self.assertEqual((u0@u1@u0.T)[0, 0], 0)
        self.assertEqual((u0@u0.T)[0, 0], 1)

    def test_linear_response_does_not_control_a_finite_intervention(self):
        # L65 review. V and M act on distinct qubits. The spectator
        # register couples through P, with the physical vector at energy 0.
        u0, u1 = register_propagators(3)
        omega = np.array([np.sqrt(3)/2, 0, 0, .5])
        p = np.outer(omega, omega)
        u = np.kron(p, u1)+np.kron(np.eye(4)-p, u0)
        state = np.kron(omega, np.eye(len(u0))[0])
        v = np.kron(np.diag([1, 1, -1, -1]), np.eye(len(u0)))
        m = np.kron(np.diag([1, 0, 1, 0]), np.eye(len(u0)))
        np.testing.assert_array_equal(v@m, m@v)
        mt = u@m@u.T
        self.assertAlmostEqual(state@(mt@v-v@mt)@state, 0.)
        self.assertAlmostEqual(state@mt@state, 3/4)
        self.assertAlmostEqual(state@v@mt@v@state, 3/8)


if __name__ == "__main__":
    unittest.main()
