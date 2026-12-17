"""Finite checks of F6 (ising-selection.md), F7.1 (ising-punctures.md), F8.1 (ising-strip.md).

Spin matrices are built directly from the Pauli terms. These are diagnostics at
small sizes. They do not test circuit locality, error rates or any limit.
"""

from importlib.util import find_spec
from itertools import combinations
from math import cos, pi, sin, sqrt, tan
import unittest

from scripts import ising_strip as strip

HAVE_NUMPY = find_spec("numpy") is not None
if HAVE_NUMPY:
    import numpy as np

TOL = 1e-9
BLOCKS = ((1, 1), (-1, -1), (1, -1), (-1, 1))  # (s, chi)


def site(op, j, spins):
    return np.kron(np.kron(np.eye(2 ** j), op), np.eye(2 ** (spins - j - 1)))


def paulis(spins):
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    return [[site(op, j, spins) for j in range(spins)] for op in (x, y, z)]


def majoranas(spins):
    """gamma_0, ..., gamma_{2N-1} in the order e_0, o_0, ... of F6.1 step 2."""
    x, y, z = paulis(spins)
    prefix, out = np.eye(2 ** spins), []
    for j in range(spins):
        out += [prefix @ x[j], -(prefix @ y[j])]
        prefix = prefix @ z[j]
    return out


def hamiltonian(spins, a=1.0, b=1.0, chi=None):
    """-a sum(2p-1) - b sum(2q-1); chi is the sign of the closing bond, None deletes it."""
    x, _, z = paulis(spins)
    one = np.eye(2 ** spins)
    h = sum(-a * (2 * (one + zj) / 2 - one) for zj in z)
    for j in range(spins - 1):
        h = h - b * (2 * (one + x[j] @ x[j + 1]) / 2 - one)
    if chi is not None:
        h = h - b * chi * x[-1] @ x[0]
    return h


def parity_indices(spins, s):
    return [w for w in range(2 ** spins) if (-1) ** bin(w).count("1") == s]


def block_spectrum(h, s):
    keep = parity_indices(h.shape[0].bit_length() - 1, s)
    return np.linalg.eigvalsh(h[np.ix_(keep, keep)])


def occupation_energies(costs, s=None):
    """Sorted subset sums, restricted to (-1)^size == s when s is given."""
    return np.sort([sum(c) for k in range(len(costs) + 1) for c in combinations(costs, k)
                    if s is None or (-1) ** k == s])


def modes(spins, eps):
    """(branch, offset p) of F7.1, without the periodic zero mode; n = 2N."""
    if eps == -1:
        return [(branch, k + 0.5) for branch in (0, 1) for k in range(spins // 2)]
    paired = [(branch, k) for branch in (0, 1) for k in range(1, spins // 2)]
    return paired + [(0, spins // 2)]


def ring_formula(spins, s, chi):
    """Spectrum of K_n in the block (s, chi) by F7.1."""
    eps = -s * chi
    costs = [spins / pi * sin(pi * p / spins) for _, p in modes(spins, eps)]
    if eps == -1:
        return occupation_energies(costs, s)
    # The zero mode supplies whichever parity is needed, once.
    return occupation_energies(costs) + spins / (2 * pi) * tan(pi / (4 * spins))


@unittest.skipUnless(HAVE_NUMPY, "NumPy is not installed")
class RingTests(unittest.TestCase):

    def test_all_four_spectra_at_the_selected_point(self):
        for spins in (4, 6, 8):
            vacuum = -2 / sin(pi / (2 * spins))
            periodic = -2 / tan(pi / (2 * spins))
            for s, chi in BLOCKS:
                with self.subTest(spins=spins, s=s, chi=chi):
                    found = block_spectrum(hamiltonian(spins, chi=chi), s)
                    np.testing.assert_allclose(spins / (4 * pi) * (found - vacuum),
                                               ring_formula(spins, s, chi), atol=TOL)
                    ground = {(1, 1): vacuum, (1, -1): periodic, (-1, 1): periodic}
                    if (s, chi) in ground:
                        self.assertAlmostEqual(found[0], ground[s, chi], delta=TOL)

    def test_seam_negative_control(self):
        spins = 6
        vacuum = -2 / sin(pi / (2 * spins))
        for s, chi in BLOCKS:
            with self.subTest(s=s, chi=chi):
                found = block_spectrum(hamiltonian(spins, chi=-chi), s)
                error = spins / (4 * pi) * (found - vacuum) - ring_formula(spins, s, chi)
                self.assertGreater(np.abs(error).max(), 0.1)

    def test_dyon_gap_on_and_off_the_selected_point(self):
        for spins in (4, 6, 8):
            for a, b in ((1, 1), (1, 0.4), (0.3, 1.7), (1, 0), (0, 1)):
                with self.subTest(spins=spins, a=a, b=b):
                    gap = (block_spectrum(hamiltonian(spins, a, b, chi=-1), -1)[0]
                           - block_spectrum(hamiltonian(spins, a, b, chi=1), 1)[0])
                    formula = 2 * sqrt((a - b) ** 2 + 4 * a * b * sin(pi / (2 * spins)) ** 2)
                    self.assertAlmostEqual(gap, formula, delta=TOL)

    def test_word_basis_parity_energy_and_cell_shift(self):
        for spins in (4, 6):
            n, dim = 2 * spins, 2 ** spins
            gamma = majoranas(spins)
            parity = np.array([(-1) ** bin(w).count("1") for w in range(dim)])
            for eps in (-1, 1):
                ends = gamma + [eps * gamma[0]]
                full = -1j * sum(ends[x] @ ends[x + 1] for x in range(n))
                shift = np.zeros((dim, dim))
                for s in (1, -1):
                    chi = -eps * s
                    keep = parity_indices(spins, s)
                    np.testing.assert_allclose(
                        full[np.ix_(keep, keep)],
                        hamiltonian(spins, chi=chi)[np.ix_(keep, keep)], atol=TOL)
                    for w in keep:  # word bits are most significant first
                        last = w & 1
                        shift[(w >> 1) | (last << (spins - 1)), w] = chi ** last

                def gamma_of(q):
                    return sum(np.exp(2j * pi * q * x / n) * g
                               for x, g in enumerate(gamma)) / sqrt(n)

                keep = parity_indices(spins, 1)
                values, vectors = np.linalg.eigh(full[np.ix_(keep, keep)])
                vacuum = np.zeros(dim, complex)
                vacuum[keep] = vectors[:, 0]
                zero_energy = 0 if eps == -1 else spins / (2 * pi) * tan(pi / (4 * spins))
                subtraction = -2 / sin(pi / (2 * spins))
                self.assertAlmostEqual(spins / (4 * pi) * (values[0] - subtraction),
                                       zero_energy, delta=TOL)

                words, energies, momenta = [vacuum], [zero_energy], [0.0]
                for branch, p in reversed(modes(spins, eps)):
                    creator = gamma_of(p if branch == 0 else n / 2 - p) / sqrt(2)
                    words += [creator @ v for v in words]
                    energies += [e + n / (2 * pi) * sin(2 * pi * p / n) for e in energies]
                    momenta += [m + (p if branch == 0 else -p) for m in momenta]
                if eps == 1:
                    words += [gamma_of(0) @ v for v in words]
                    energies, momenta = energies * 2, momenta * 2
                basis = np.column_stack(words)
                np.testing.assert_allclose(basis.conj().T @ basis, np.eye(dim), atol=TOL)
                scaled = spins / (4 * pi) * (full - subtraction * np.eye(dim))
                np.testing.assert_allclose(scaled @ basis, basis * energies, atol=TOL)
                np.testing.assert_allclose(
                    shift @ basis, basis * np.exp(-2j * pi * np.array(momenta) / spins),
                    atol=TOL)
                occupations = [bin(k).count("1") for k in range(2 ** len(modes(spins, eps)))]
                zero = (0,) if eps == -1 else (0, 1)
                expected = [(-1) ** (k + b) for b in zero for k in occupations]
                np.testing.assert_allclose((np.abs(basis) ** 2).T @ parity, expected, atol=TOL)


@unittest.skipUnless(HAVE_NUMPY, "NumPy is not installed")
class StripTests(unittest.TestCase):

    def test_open_spectrum_in_both_parities(self):
        for spins in (2, 3, 4, 6, 8):
            length = 2 * spins + 1
            ground = 1 - 1 / sin(pi / (2 * length))
            costs = [4 * sin(pi * (k + 0.5) / length) for k in range(spins)]
            h = hamiltonian(spins)
            for s in (1, -1):  # regular endpoints (u, v) have s = (-1)^(u+v)
                with self.subTest(spins=spins, s=s):
                    np.testing.assert_allclose(block_spectrum(h, s),
                                               ground + occupation_energies(costs, s), atol=TOL)
            np.testing.assert_allclose(np.linalg.eigvalsh(h),
                                       ground + occupation_energies(costs), atol=TOL)
            # Endpoint control: keeping the closing bond does not give the strip.
            self.assertGreater(abs(block_spectrum(hamiltonian(spins, chi=1), 1)[0] - ground), 0.1)

    def test_boundary_offset_from_the_closed_formulae(self):
        spins = 4000
        excess = (1 / sin(pi / (2 * spins)) * 2 + 1 - 1 / sin(pi / (4 * spins + 2))
                  - (1 - 2 / pi))
        self.assertAlmostEqual(spins / (4 * pi) * excess, 1 / 32, delta=1e-5)


def covariance(state, gamma):
    """G_xy = (i/2) <[gamma_x, gamma_y]>."""
    applied = np.column_stack([g @ state for g in gamma])
    result = 1j * (applied.conj().T @ applied)
    np.fill_diagonal(result, 0)
    np.testing.assert_allclose(result.imag, 0, atol=TOL)
    return result.real


def one_body_vacuum(spins):
    """Ground covariance of -i sum gamma_x gamma_{x+1} on an open chain."""
    step = np.eye(2 * spins, k=1) - np.eye(2 * spins, k=-1)
    values, vectors = np.linalg.eigh(-2j * step)
    result = 1j * (vectors * np.sign(values)) @ vectors.conj().T
    np.testing.assert_allclose(result.imag, 0, atol=TOL)
    return result.real


@unittest.skipUnless(HAVE_NUMPY, "NumPy is not installed")
class OpenBankTests(unittest.TestCase):

    def test_vacuum_with_vacant_cells_from_spin_matrices(self):
        for spins in (2, 3, 4):
            with self.subTest(spins=spins):
                ground = np.linalg.eigh(hamiltonian(spins))[1][:, 0]
                inserted = ground
                for j in range(spins):  # a vacancy (bit zero) after each old cell
                    inserted = np.moveaxis(
                        np.multiply.outer(inserted.reshape((2,) * (spins + j)), [1, 0]),
                        -1, 2 * j + 1).ravel()
                fine = np.linalg.eigh(hamiltonian(2 * spins))[1][:, 0]
                gamma = majoranas(2 * spins)
                bank = strip.open_bank(spins)
                np.testing.assert_allclose(bank @ covariance(inserted, gamma) @ bank.T,
                                           covariance(fine, gamma), atol=TOL)

    def test_orientation_vacuum_and_stable_modes(self):
        for spins in (2, 3, 8, 16, 32, 64):
            with self.subTest(spins=spins):
                length = 2 * spins + 1
                bank = strip.open_bank(spins)
                np.testing.assert_allclose(bank.T @ bank, np.eye(4 * spins), atol=TOL)
                sign, log = np.linalg.slogdet(bank)
                self.assertAlmostEqual(sign, 1, delta=TOL)
                self.assertAlmostEqual(log, 0, delta=TOL)

                retained, first, second = strip.layout(spins)
                source = np.zeros((4 * spins, 4 * spins))
                source[np.ix_(retained, retained)] = one_body_vacuum(spins)
                source[first, second], source[second, first] = 1, -1
                np.testing.assert_allclose(bank @ source @ bank.T,
                                           one_body_vacuum(2 * spins), atol=TOL)

                allowed = np.column_stack(
                    [strip.wave(2 * spins, k + 0.5) for k in range(2 * spins)
                     if k + 0.5 <= 2 * (4 * spins + 1) / 5])
                for k in range(spins):
                    p = k + 0.5
                    lifted = np.zeros(4 * spins, complex)
                    lifted[retained] = strip.wave(spins, p)
                    image = bank @ lifted
                    self.assertAlmostEqual(np.linalg.norm(allowed.conj().T @ image), 1,
                                           delta=TOL)
                    if p <= 2 * length / 5:
                        np.testing.assert_allclose(image, strip.wave(2 * spins, p), atol=TOL)

    def test_reflected_and_central_columns(self):
        """The retained kernel of F8.2 step 2 and the detail sum of step 3."""
        for spins in (3, 8, 16, 32):
            with self.subTest(spins=spins):
                length, fine = 2 * spins + 1, 4 * spins + 1
                bank = strip.open_bank(spins)
                retained, first, second = strip.layout(spins)
                if spins >= 8:  # some direct and reflected pair is really mixed
                    self.assertTrue(any(0 < strip.switch((k + 0.5) / length) < 1
                                        for k in range(spins)))
                offsets = [k + 0.5 for k in range(-2 * length, 2 * length)]
                kernel = sum(
                    strip.cutoffs(abs(p) / length)[0]
                    * np.outer(strip.wave(2 * spins, p), strip.wave(spins, p).conj())
                    for p in offsets if abs(p) < 0.6 * length)
                np.testing.assert_allclose(bank[:, retained], kernel, atol=TOL)
                for l in range(1, spins + 1):
                    image = sqrt(2 / spins) * sum(
                        strip.cutoffs((j + 0.5) / length)[0]
                        * strip.wave(2 * spins, fine / 2 - j)
                        * sin(pi * j * (l - 0.5) / spins)
                        for j in range(1, 2 * spins))
                    np.testing.assert_allclose(bank[:, first[l - 1]], sqrt(2) * image.real,
                                               atol=TOL)
                    np.testing.assert_allclose(bank[:, second[l - 1]], sqrt(2) * image.imag,
                                               atol=TOL)


if __name__ == "__main__":
    unittest.main()
