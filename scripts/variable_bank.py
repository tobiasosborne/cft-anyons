"""Dense finite-ring reference for the exact-symbol orbital transform of W42.

Inputs have 4 | N, 4 | M and 4 <= N <= M. Equal sizes give the identity.
A twist alpha in (0, 1] means e_j(y + n) = exp(2 pi i alpha) e_j(y).
The detail streams are site-ordered, with the first filled and the second vacant.
The opt-in balanced symbol uses the W45 phase in the vacant stream.
This finite floating-point implementation covers the orbital transform. The
approximating circuit, categorical lift and continuum proofs are outside its scope.

Run `python3 -m scripts.variable_bank` for the 12-to-20 example.
"""
from functools import cache
from math import cos, pi, sin
from numbers import Real

from .fermi_bank import BankError, _check_orbitals, _int, _np

NS, R = 0.5, 1.0


def _sizes(n, m):
    n, m = _int(n, "n", 4), _int(m, "m", 4)
    if n % 4 or m % 4 or n > m:
        raise BankError("require 4 | n, 4 | m and n <= m")
    return n, m


def _twist(alpha):
    if isinstance(alpha, bool) or not isinstance(alpha, Real) or not 0 < alpha <= 1:
        raise BankError("alpha must be real and lie in (0, 1]")
    return float(alpha)


def layout(n, m):
    """Physical slots (coarse, filled, vacant), each in its stream's site order."""
    n, m = _sizes(n, m)
    a, d = n // 4, (m - n) // 4
    coarse_cells = [i + (d * i + a - 1) // a for i in range(a)]
    detail_cells = [l + a * l // d + 1 for l in range(d)]
    return (
        tuple(4 * c + r for c in coarse_cells for r in range(4)),
        tuple(4 * c + r for c in detail_cells for r in (0, 1)),
        tuple(4 * c + r for c in detail_cells for r in (2, 3)),
    )


@cache
def _quadrature():
    return _np().polynomial.legendre.leggauss(96)


def _bump_integral(right):
    """Integral of the even W42 bump from -1 to right, with s_0 = 3/2."""
    np = _np()
    nodes, weights = _quadrature()
    half_width = (right + 1) / 2
    x = half_width * (nodes + 1) - 1
    with np.errstate(divide="ignore", over="ignore"):
        bump = np.exp(-1 / (1 + x)**2 - 1 / (1 - x)**2)
    return half_width * (weights @ bump)


@cache
def _half_bump_mass():
    return _bump_integral(0)


def _cutoff(x):
    if x <= -1:
        return 0.0
    if x >= 1:
        return 1.0
    if x > 0:
        return 1 - _cutoff(-x)
    return _bump_integral(x) / (2 * _half_bump_mass())


def symbol(n, m, alpha=NS, *, balanced=False):
    """W42 matrix in momentum bases, before conversion to physical slots.

    Each basis uses e_(k+alpha), k = 0, ..., size-1, in its stream.
    Columns concatenate the coarse, filled-detail and vacant-detail bases.
    With balanced=True the vacant detail phase sign is -2-s_D instead of s_D.
    """
    n, m = _sizes(n, m)
    alpha = _twist(alpha)
    np = _np()
    if n == m:
        return np.eye(n, dtype=complex)

    return _run_symbol(n, m, alpha, balanced)


def _run_symbol(n, m, alpha, balanced):
    """Two momentum runs for a validated 4-site input grid and a larger grid.

    W42 has two equally long detail streams. W48 assigns the remaining
    m % 4 slots to the vacant stream and moves that run's upper edge.
    """
    np = _np()
    a, b = n // 4, m // 4
    d = b - a
    h = a * d / (4 * b)
    phase_sign = (-1)**(d + 1)
    matrix = np.zeros((m, m), dtype=complex)
    for run in (0, 1):
        extra = run * (m % 4)
        length = 2 * d + extra
        run_phase_sign = -2 - phase_sign if balanced and run == 1 else phase_sign
        coarse_offset, fine_offset = 2 * run * a, 2 * run * b
        detail_offset = n + 2 * run * d
        # A mixing block replaces the default entry of the detail column
        # at k+D+extra modulo the length of this stream.
        for k in range(-d, d + extra):
            matrix[(k + fine_offset) % m, detail_offset + k % length] = 1

        for k in range(-a, a):
            j = k + alpha
            coarse = (k + coarse_offset) % n
            left = (k - d + fine_offset) % m
            right = (k + d + fine_offset + extra) % m
            if j <= -h:
                matrix[left, coarse] = 1
            elif j >= h:
                matrix[right, coarse] = 1
            else:
                g = _cutoff(j / h)
                c, s = cos(pi * g / 2), sin(pi * g / 2)
                phase = np.exp(1j * pi * run_phase_sign * g)
                detail = detail_offset + (k + d + extra) % length
                matrix[left, coarse], matrix[right, coarse] = c, s
                matrix[left, detail], matrix[right, detail] = -phase * s, phase * c
    return matrix


def _waves(n, indices, alpha):
    np = _np()
    sites = np.arange(n)[:, None]
    return np.exp((2j * pi / n) * sites * (np.asarray(indices) + alpha)) / np.sqrt(n)


def ring_operator(n, m, alpha=NS, *, balanced=False):
    """One-body unitary Q_alpha in fine physical site order, with the symbol's phase option."""
    n, m = _sizes(n, m)
    alpha = _twist(alpha)
    np = _np()
    if n == m:
        return np.eye(n, dtype=complex)

    return _site_matrix(_run_symbol(n, m, alpha, balanced), layout(n, m), alpha)


def _site_matrix(momentum, slots, alpha):
    """Use physical output coordinates and interleave three input site streams."""
    np = _np()
    m = momentum.shape[0]
    result = _waves(m, range(m), alpha) @ momentum
    bank = np.empty_like(result)
    start = 0
    for stream_slots in slots:
        size = len(stream_slots)
        frame = _waves(size, range(size), alpha)
        bank[:, stream_slots] = result[:, start:start + size] @ frame.conj().T
        start += size
    return bank


def scaling_isometry(n, m, alpha=NS):
    """M by N matrix of the coarse site columns after application of Q_alpha."""
    coarse, _, _ = layout(n, m)
    return ring_operator(n, m, alpha)[:, coarse]


def fermi_sea(n, alpha=NS):
    """Ordered occupied orbitals for j in (-n/4, n/4], including +n/4 at R."""
    n, _ = _sizes(n, n)
    return _waves(n, range(-n // 4, n // 4), _twist(alpha))


def transport(orbitals, m, alpha=NS):
    """Apply Q_alpha to the given ordered coarse orbitals followed by filled sites.

    The output columns represent their exterior product. The adjacent filled
    pairs can be interleaved into the coarse configurations with sign +1.
    """
    np = _np()
    orbitals = np.asarray(orbitals, dtype=complex)
    if not np.isfinite(orbitals).all():
        raise BankError("orbitals must be finite")
    # The shared checker uses a spectral norm, so handle its empty matrix case.
    if orbitals.ndim != 2 or orbitals.shape[1]:
        orbitals = _check_orbitals(orbitals)
    n = orbitals.shape[0]
    coarse, filled, _ = layout(n, m)
    bank = ring_operator(n, m, alpha)
    return np.column_stack((bank[:, coarse] @ orbitals, bank[:, filled]))


def reference_phase(n, m):
    """Common NS/R sea phase with filled details wedged in site order.

    W42 gives exp(-i pi D(2D-1)/2) = (-i)^D since D(D-1) is even.
    """
    n, m = _sizes(n, m)
    d = (m - n) // 4
    return (1, -1j, -1, 1j)[d % 4]


if __name__ == "__main__":
    np = _np()
    n, m = 12, 20
    for name, alpha in (("NS", NS), ("R", R)):
        image = transport(fermi_sea(n, alpha), m, alpha)
        phase = np.linalg.det(fermi_sea(m, alpha).conj().T @ image)
        assert abs(phase - reference_phase(n, m)) < 1e-10
        print(f"{n} → {m}, {name} sea phase {phase.real:+.6f}{phase.imag:+.6f}j")
