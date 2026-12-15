"""HJ3 diagnostics: a prime screen for complements of the proposed Haagerup affine pairs.

Exact rational arithmetic only.  A complement is a product of factors of two
kinds, each recorded as a pair (kind, parameter):

    ("su2", k)  the simple affine SU(2) VOA at level k >= 1,
                c = 3k/(k+2) = 3 - 6/(k+2);
    ("vir", m)  the unitary Virasoro minimal model M(m, m+1), m >= 3,
                c = 1 - 6/(m(m+1)).

For n >= 2 put z_n = exp(2 pi i/n).  The global dimension used here is

    D^2(su2_k) = 2n / |1 - z_n|^2,                     n = k + 2,
    D^2(vir_m) = D^2(su2_{m-2}) D^2(su2_{m-1}) / 2 = 2m(m+1) / (|1-z_m|^2 |1-z_{m+1}|^2).

|1 - z_n|^2 is a unit unless n is a prime power l^a, and then it has l-adic
valuation 2/phi(l^a) at every prime above l.  So the l-adic valuation of D^2,
normalised by v(l) = 1, is an exact rational number computed below.
"""

from fractions import Fraction
from itertools import product
from math import floor

TARGETS = {  # (k1, k2): complementary central charge 8 - c(k1) - c(k2)
    (3, 13): Fraction(18, 5),
    (1, 39): Fraction(170, 41),
}
SCREEN = {3: 2, 13: 1}  # 117 = 3^2 * 13 must divide FPdim Rep T


def central(kind, p):
    if kind == "su2":
        return Fraction(3 * p, p + 2)
    return 1 - Fraction(6, p * (p + 1))


def defect(kind, p):
    """c_max - c, with c_max = 3 for su2 and 1 for vir."""
    return Fraction(6, p + 2) if kind == "su2" else Fraction(6, p * (p + 1))


def _vint(prime, n):
    v = 0
    if n < 1 or prime < 2:
        raise ValueError("valuation requires a positive integer and prime at least two")
    while n % prime == 0:
        n //= prime
        v += 1
    return v


def _prime_power(n):
    """Return (l, a) if n = l^a with l prime and a >= 1, else None."""
    for l in range(2, n + 1):
        if n % l == 0:
            a = _vint(l, n)
            return (l, a) if l ** a == n else None
    return None


def _cyclo_loss(prime, n):
    """l-adic valuation of |1 - z_n|^2."""
    pp = _prime_power(n)
    if pp is None or pp[0] != prime:
        return Fraction(0)
    l, a = pp
    return Fraction(2, (l - 1) * l ** (a - 1))


def val_su2(prime, k):
    n = k + 2
    return _vint(prime, 2 * n) - _cyclo_loss(prime, n)


def val(prime, factor):
    kind, p = factor
    if kind == "su2":
        return val_su2(prime, p)
    return val_su2(prime, p - 2) + val_su2(prime, p - 1) - _vint(prime, 2)


def val_product(prime, factors):
    return sum((val(prime, f) for f in factors), Fraction(0))


def enumerate_products(target, kinds=("vir",)):
    """All multisets of factors of the given kinds with total central charge = target.

    Finite without a cutoff: with a factors of type su2 and b of type vir the
    defects sum to E = 3a + b - target > 0, and the largest remaining defect is
    at least (remaining)/(number left), which bounds its parameter.
    """
    found = set()
    amax = floor(target) if "su2" in kinds else 0
    for a in range(amax + 1):
        bmax = floor(2 * (target - a)) if "vir" in kinds else 0
        for b in range(bmax + 1):
            if a + b == 0 or 3 * a + b <= target or a + Fraction(b, 2) > target:
                continue
            _fill(3 * a + b - target, a, b, None, (), found)
    return sorted(found)


def _params(kind, lo, hi):
    """Parameters whose defect lies in [lo, hi]."""
    if kind == "su2":  # 6/(k+2) >= lo  <=>  k <= 6/lo - 2
        top = floor(6 / lo) - 2
        return [k for k in range(1, top + 1) if lo <= defect(kind, k) <= hi]
    top = 3
    while defect(kind, top + 1) >= lo:
        top += 1
    return [m for m in range(3, top + 1) if lo <= defect(kind, m) <= hi]


def _fill(rest, a, b, cap, chosen, found):
    left = a + b
    if left == 0:
        if rest == 0:
            found.add(tuple(sorted(chosen)))
        return
    if rest <= 0:
        return
    lo, hi = rest / left, rest if cap is None else min(rest, cap)
    for kind, count in (("su2", a), ("vir", b)):
        if count == 0:
            continue
        for p in _params(kind, lo, hi):
            d = defect(kind, p)
            na, nb = (a - 1, b) if kind == "su2" else (a, b - 1)
            _fill(rest - d, na, nb, d, chosen + ((kind, p),), found)


def screen(pair, factors):
    """Valuations of FPdim Rep T at 3 and 13 and whether 117 divides it."""
    k1, k2 = pair
    vals = {l: val_su2(l, k1) + val_su2(l, k2) + val_product(l, factors) for l in SCREEN}
    return vals, all(vals[l] >= SCREEN[l] for l in SCREEN)


def low_weights_fit(factors):
    """Necessary condition of HJ3d under the target weight-space hypotheses."""
    return len(factors) <= 2 and all(kind != "su2" for kind, _ in factors)


def h_su2(k, a):
    return Fraction(a * (a + 2), 4 * (k + 2))


def h_spectrum(factors, cap=None):
    """Conformal weights of the simple modules of the product, those <= cap if given."""
    pieces = []
    for kind, p in factors:
        if kind == "su2":
            pieces.append({h_su2(p, a) for a in range(p + 1)})
        else:
            m = p
            pieces.append({Fraction(((m + 1) * r - m * s) ** 2 - 1, 4 * m * (m + 1))
                           for r in range(1, m) for s in range(1, m + 1)})
    out = {Fraction(0)}
    for piece in pieces:
        out = {x + y for x in out for y in piece if cap is None or x + y <= cap}
    return out


def one_seven_slots(pair, target=(1, 7)):
    """Weights h_M a complement module needs so that (1,7) can sit at weight 2.

    Necessary condition: a vector of weight 2 with zero-mode highest weights
    target lies in L(a) (x) L(b) (x) M at affine grades n_a, n_b, with a, b of the
    target parities, |a - t1| <= 2 n_a, |b - t2| <= 2 n_b, and the M-part at weight
    2 - h_a - h_b - n_a - n_b, which must be >= 0 and is a primary weight plus a
    nonnegative integer.  Returns the set of admissible values of
    (2 - h_a - h_b - n_a - n_b), from which primaries h_M <= value with equal
    fractional part qualify.
    """
    k1, k2 = pair
    t1, t2 = target
    out = set()
    for a in range(t1 % 2, k1 + 1, 2):
        for b in range(t2 % 2, k2 + 1, 2):
            for na, nb in product(range(3), repeat=2):
                if abs(a - t1) > 2 * na or abs(b - t2) > 2 * nb:
                    continue
                rest = 2 - h_su2(k1, a) - h_su2(k2, b) - na - nb
                if rest >= 0:
                    out.add(rest)
    return out


def one_seven_possible(pair, factors):
    slots = one_seven_slots(pair)
    spec = h_spectrum(factors, cap=max(slots, default=0))
    return sorted(h for h in spec for s in slots
                  if h <= s and (s - h).denominator == 1)


def report(kinds=("vir",)):
    rows = []
    for pair, c in TARGETS.items():
        for prod in enumerate_products(c, kinds):
            vals, ok = screen(pair, prod)
            rows.append((pair, prod, vals, ok))
    return rows


if __name__ == "__main__":
    for kinds in (("su2",), ("vir",), ("su2", "vir")):
        rows = report(kinds)
        print(kinds, "products:", len(rows), "pass primes:", sum(r[3] for r in rows),
              "pass both:", sum(ok and low_weights_fit(fs) for _, fs, _, ok in rows))
        for pair, prod, vals, ok in rows:
            if ok:
                print("  ", pair, prod, {l: str(v) for l, v in vals.items()},
                      "(1,7) slots:", [str(h) for h in one_seven_possible(pair, prod)])
