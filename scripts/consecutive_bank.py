"""Finite orbital diagnostic for the nested layouts of W46.

Within 2m <= a <= 4m groups, the physical ring has 4a sites and the
virtual ring has 4m sites, with m a power of two. At 4m groups the next
step uses the new base 2m. Each insertion adds one filled pair and
two vacant sites. This models exact-symbol orbital maps in floating
point. Local approximation, dimer gates and proofs are outside its scope.

Run `python3 -m scripts.consecutive_bank` for a 12-to-32 example.
"""
from . import variable_bank as bank
from .fermi_bank import BankError, _check_orbitals, _np


def _interval(virtual, n):
    virtual, n = bank._sizes(virtual, n)
    base, a = virtual // 4, n // 4
    if base & (base - 1) or not 2 * base <= a <= 4 * base:
        raise BankError("require a dyadic virtual ring and 2*virtual <= n <= 4*virtual")
    return base, a


def _reverse_bits(i, width):
    result = 0
    for _ in range(width):
        result = (result << 1) | (i & 1)
        i >>= 1
    return result


def group_layout(virtual, n):
    """Unique (cell, position within cell) labels for the groups in physical order.

    The first group in each cell is retained, and subsequent groups are details.
    Both arguments count sites, with four sites per group.
    """
    base, a = _interval(virtual, n)
    rounds, extra = divmod(a - 2 * base, base)
    width = base.bit_length() - 1
    return tuple(
        (cell, local)
        for cell in range(base)
        for local in range(2 + rounds + (_reverse_bits(cell, width) < extra))
    )


def virtual_unitary(virtual, n, alpha=bank.NS):
    """Balanced W42 one-body unitary with input columns in nested physical order."""
    groups = group_layout(virtual, n)
    inherited = bank.layout(virtual, n)
    retained = [4 * i + r for i, (_, local) in enumerate(groups) if local == 0 for r in range(4)]
    filled = [4 * i + r for i, (_, local) in enumerate(groups) if local > 0 for r in (0, 1)]
    vacant = [site + 2 for site in filled]
    q = bank.ring_operator(virtual, n, alpha, balanced=True)
    reordered = _np().empty_like(q)
    for old, nested in zip(inherited, (retained, filled, vacant)):
        reordered[:, nested] = q[:, old]
    return reordered


def _interval_transport(virtual, n, m, orbitals, alpha):
    np = _np()
    before = group_layout(virtual, n)
    after = {group: i for i, group in enumerate(group_layout(virtual, m))}
    old_slots = [4 * after[group] + r for group in before for r in range(4)]
    base = virtual // 4
    width = base.bit_length() - 1
    new_groups = [
        (_reverse_bits(step % base, width), 2 + step // base)
        for step in range(n // 4 - 2 * base, m // 4 - 2 * base)
    ]
    filled_slots = [4 * after[group] + r for group in new_groups for r in (0, 1)]
    undo = virtual_unitary(virtual, n, alpha).conj().T
    apply = virtual_unitary(virtual, m, alpha)
    return np.column_stack((apply[:, old_slots] @ (undo @ orbitals), apply[:, filled_slots]))


def transport(n, m, orbitals, alpha=bank.NS):
    """Map ordered orthonormal Slater columns on n sites to m sites.

    Return the transported orbitals followed by the new filled pairs in
    insertion order. Each pair is adjacent in the layout, so moving it into
    physical site order in any input configuration has sign +1.
    Only dyadic endpoints split the requested step into separate intervals.
    """
    n, m = bank._sizes(n, m)
    if n < 8:
        raise BankError("consecutive transport starts at 8 sites")
    alpha = bank._twist(alpha)
    np = _np()
    orbitals = np.asarray(orbitals, dtype=complex)
    if orbitals.ndim != 2 or orbitals.shape[0] != n or not np.isfinite(orbitals).all():
        raise BankError("orbitals must be a finite matrix with n rows")
    if orbitals.shape[1]:
        orbitals = _check_orbitals(orbitals)

    while n < m:
        base = 1 << ((n // 8).bit_length() - 1)
        end = min(m, 16 * base)
        orbitals = _interval_transport(4 * base, n, end, orbitals, alpha)
        n = end
    return orbitals


if __name__ == "__main__":
    np = _np()
    n, m = 12, 32
    for alpha in (bank.NS, bank.R):
        image = transport(n, m, bank.fermi_sea(n, alpha), alpha)
        phase = np.linalg.det(bank.fermi_sea(m, alpha).conj().T @ image)
        assert abs(phase - bank.reference_phase(n, m)) < 1e-10
        print(f"{n} → {m}, alpha={alpha:g}, sea phase {phase.real:+.6f}{phase.imag:+.6f}j")
