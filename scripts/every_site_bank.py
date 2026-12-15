"""Finite site-basis diagnostics for the integer-size orbital maps of W47–48.

The dense symbol supports every n >= 8. Successor transport is defined here
on references and stable orbital words. Physical interactions, W20 gates,
local approximations and continuum limits are outside this module's scope.

Run `python3 -m scripts.every_site_bank` for a 13-to-27 example.
"""
from math import cos, pi, sin, tan

from . import consecutive_bank as consecutive
from . import variable_bank as bank
from .fermi_bank import BankError, _int, _np


def _base(n):
    n = _int(n, "n", 8)
    return 1 << ((n // 8).bit_length() - 1)


def _layout(virtual, n):
    a, s = divmod(_int(n, "n", 8), 4)
    m, _ = consecutive._interval(virtual, 4 * a)
    groups = consecutive.group_layout(virtual, 4 * a)
    sites = [(cell, group, r) for cell, group in groups for r in range(4)]
    if not s:
        return sites, ()
    if a == 4 * m:
        raise BankError("partial groups at a dyadic endpoint use the next virtual ring")
    turn, step = divmod(a - 2 * m, m)
    cell = consecutive._reverse_bits(step, m.bit_length() - 1)
    group = turn + 2
    start = sum(other <= cell for other, _ in groups) * 4
    sites[start:start] = [(cell, group, r) for r in range(s)]
    return sites, tuple(range(start, start + s))


def layout(virtual, n):
    """Nested stream positions (retained, filled, vacant), each in site order."""
    sites, placeholders = _layout(virtual, n)
    pending = set(placeholders)
    streams = ([], [], [])
    for i, (_, group, r) in enumerate(sites):
        stream = 2 if i in pending else 0 if group == 0 else 1 + (r >= 2)
        streams[stream].append(i)
    return tuple(tuple(slots) for slots in streams)


def virtual_unitary(virtual, n, alpha=bank.NS):
    """Balanced integer-size orbital unitary, with nested physical input slots."""
    virtual, n = _int(virtual, "virtual", 4), _int(n, "n", 8)
    alpha = bank._twist(alpha)
    streams = layout(virtual, n)
    symbol = bank._run_symbol(virtual, n, alpha, balanced=True)
    return bank._site_matrix(symbol, streams, alpha)


def _word(n, alpha, flips, m):
    """Momentum indices k with v=k+alpha, and the W31 exterior-word sign."""
    a = n // 4
    modes = list(range(-a, a))
    sign = 1
    labels = sorted((_int(branch, "branch"), _int(k, "offset")) for branch, k in flips)
    if len(set(labels)) != len(labels):
        raise BankError("stable flips must be distinct")
    for branch, k in reversed(labels):
        if branch not in (-1, 1) or abs(k + alpha) >= 3 * m / 4:
            raise BankError("flip must be stable on the virtual ring")
        mode = branch * a + k
        if mode in modes:
            position = modes.index(mode)
            modes.pop(position)
            sign *= (-1)**position
        else:
            modes.insert(0, mode)
    return modes, sign


def _orbitals(n, alpha, flips, m):
    modes, sign = _word(n, alpha, flips, m)
    result = bank._waves(n, modes, alpha)
    result[:, 0] *= sign
    return result


def stable_orbitals(n, alpha=bank.NS, *, flips=()):
    """Ordered reference or stable word with flips (branch ±1, integer offset k).

    The momentum index of a flip is branch*(n//4) + k + alpha.
    """
    n = _int(n, "n", 8)
    return _orbitals(n, bank._twist(alpha), flips, _base(n))


def stable_successor(n, alpha=bank.NS, *, flips=()):
    """Transport a generated stable word to n+1 using the outgoing virtual ring."""
    n = _int(n, "n", 8)
    return stable_transport(n, _int(n, "n", 8) + 1, alpha, flips=flips)


def _advance(n, orbitals, alpha):
    """One step on the image where all pending slots are vacant."""
    virtual = 4 * _base(n)
    before, placeholders = _layout(virtual, n)
    after, _ = _layout(virtual, n + 1)
    new_positions = {label: i for i, label in enumerate(after)}
    raw = virtual_unitary(virtual, n, alpha).conj().T @ orbitals
    end_of_group = n % 4 == 3
    if end_of_group:
        # The new site precedes the three empty placeholders. In the new
        # group the first two sites are then filled.
        cell, group, _ = before[placeholders[0]]
        for r, slot in enumerate(placeholders):
            before[slot] = (cell, group, r + 1)
        filled = [new_positions[cell, group, r] for r in (0, 1)]
    else:
        filled = []
    kept = [new_positions[label] for label in before]
    fine = virtual_unitary(virtual, n + 1, alpha)
    return _np().column_stack((fine[:, kept] @ raw, fine[:, filled]))


def stable_transport(n, m, alpha=bank.NS, *, flips=()):
    """Transport a stable word between any two integer sizes 8 <= n <= m.

    Keep filled pairs in insertion order. At most three single-site updates
    are needed at each end. In between, the four-site composites are the
    W46 maps. The common phase formula holds at alpha=NS and alpha=R.
    """
    n = _int(n, "n", 8)
    m = _int(m, "m", n)
    alpha = bank._twist(alpha)
    orbitals = stable_orbitals(n, alpha, flips=flips)
    while n < m and n % 4:
        orbitals = _advance(n, orbitals, alpha)
        n += 1
    end = m - m % 4
    if n < end:
        orbitals = consecutive.transport(n, end, orbitals, alpha)
        n = end
    while n < m:
        orbitals = _advance(n, orbitals, alpha)
        n += 1
    return orbitals


def ns_energy(n):
    """Unscaled NS reference energy with chemical shift 2 cos(2 pi a/n)."""
    n = _int(n, "n", 8)
    a = n // 4
    edge = 2 * pi * a / n
    return -2 * sin(edge) / sin(pi / n) + 4 * a * cos(edge)


def ramond_offset(n):
    """R minus NS reference energy in units n/(4 pi)."""
    n = _int(n, "n", 8)
    a = n // 4
    return n * sin(2 * pi * a / n) * tan(pi / (2 * n)) / (2 * pi)


def seam_factor(n, r, alpha=bank.NS, *, flips=()):
    """Scalar correction to the site shift by r (a multiple of four)."""
    n = _int(n, "n", 8)
    m = _base(n)
    r = _int(r, "r")
    if r % 4:
        raise BankError("rotation shift must be divisible by four")
    np = _np()
    alpha = bank._twist(alpha)
    modes, _ = _word(n, alpha, flips, m)
    a, s = divmod(n, 4)
    angles = 2 * pi * (np.asarray(modes) + alpha) / n
    current = np.sin(angles).sum() / sin(2 * pi * a / n)
    return np.exp(-1j * (2 * pi * r / n) * s / 4 * current)


if __name__ == "__main__":
    np = _np()
    n, m = 13, 27
    for name, alpha in (("NS", bank.NS), ("R", bank.R)):
        image = stable_transport(n, m, alpha)
        target = stable_orbitals(m, alpha)
        phase = np.linalg.det(target.conj().T @ image)
        assert abs(phase - (-1j)**(m // 4 - n // 4)) < 1e-10
        print(f"{n} → {m}, {name} occupied modes {2 * (n // 4)} → {image.shape[1]}, "
              f"phase {phase.real:+.6f}{phase.imag:+.6f}j")
