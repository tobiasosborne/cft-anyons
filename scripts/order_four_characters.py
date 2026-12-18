"""Exact modular character calculation for the unitary 3^Z4 centre at c=8.

Run with python3 -B -m scripts.order_four_characters --verify.
No input spectrum, numerical fitting, or character database is used.
PR35 specifies the analytic argument and the finite checks performed here.
"""

from argparse import ArgumentParser
from functools import cache
from math import comb, isqrt

from flint import ctx, fmpq_series as Series

from scripts.order_four_modular import LABELS, TWISTS, modular_data, times


# Pure quartic-weight contributions, multiplied by 4. Each key is the
# exponent of the second variable in a homogeneous binary polynomial.
A0 = {0: 2, 4: 5, 8: 1}
A1 = {4: 9, 8: -1}
A2 = {4: 7, 8: 1}
A3 = {4: 16}
A4 = {2: 8, 6: 8}
FOUR = [A0, A1, A0, A1, A2, A2, A2, A2, A3, A4, A3,
        {1: 2, 5: 14}, A4, {3: 14, 7: 2}] + [{}]*12
B0 = {0: 1, 5: -136, 15: -136, 20: -1}
B1 = {2: 14, 7: 544, 12: -442, 17: 52}
B2 = {3: 52, 8: 442, 13: 544, 18: -14}
FIVE = [B0, B0] + [{j: -x for j, x in B0.items()}]*2 + [{}]*14 + [B1, B1, B2, B2] + [{}]*4

# Two weight-two triples.
LEFT = ({0: 1, 4: -1}, {1: 4}, {3: 4})
RIGHT = ({0: 1, 5: 14, 10: -1}, {2: 10, 7: 20}, {3: 20, 8: -10})
# Signed, one-based entries of the 3 x 3 tensor, in row-major order.
MIX = (1, -1, -1, 1) + (0,)*10 + (4, 7, 4, 7, -2, 2, -3, 3, 5, 8, 6, 9)
L = (50, -15, -1)
R = (-140, 6, 1)
R_EXTRA = (-200, 0, 1)


def theta_series(residue, level, n):
    """Remove q^(residue^2/(4 level)) from the unary theta of index level."""
    c = [0]*n
    bound = isqrt(n) + 2
    for j in range(-bound, bound+1):
        power = j*(level*j+residue)
        if 0 <= power < n:
            c[power] += 1
    return Series(c)


def eisenstein(weight, n):
    coeff = [0]*n
    coeff[0] = 1
    for i in range(1, n):
        value = {2: -24, 4: 240, 6: -504}[weight]*i**(weight-1)
        for j in range(i, n, i):
            coeff[j] += value
    return Series(coeff)


def eta_series(n):
    """Euler product with its initial q power removed."""
    e = [0]*n
    e[0] = 1
    for j in range(1, isqrt(n)+2):
        for power in (j*(3*j-1)//2, j*(3*j+1)//2):
            if power < n:
                e[power] = (-1)**j
    return Series(e)


def _forms(count):
    n = count + 2
    q = Series([0, 1])
    e2, e4, e6 = [eisenstein(w, n) for w in (2, 4, 6)]
    basis = (e4**3, e4*e6, e4**2, e6, e4)
    eta = eta_series(n)
    u, v = theta_series(0, 1, n), theta_series(1, 1, n)
    g = theta_series(1, 10, n) - q**2*theta_series(9, 10, n)
    h = theta_series(3, 10, n) - q*theta_series(7, 10, n)

    @cache
    def monomial(level, degree, j):
        if level == 4:
            return u**(degree-j)*v**j*q**(j//4)
        return g**(degree-j)*h**j*q**(j//5)/eta**(3*degree//5)

    def evaluate(poly, level, degree):
        return sum((c*monomial(level, degree, j) for j, c in poly.items()), Series([0]))

    def jets(f, residue):
        # Remove the same q^(residue/20) after every Serre derivative.
        def step(value, weight):
            qd = Series([j*value[j] for j in range(n)])
            return 60*qd + (3*residue-5*weight*e2)*value
        first = step(f, 2)
        return f, first, step(first, 4)

    left = [jets(evaluate(p, 4, 4), t) for p, t in zip(LEFT, (0, 5, 15))]
    right = [jets(evaluate(p, 5, 10), t) for p, t in zip(RIGHT, (0, 8, 12))]
    main, correction, extra = [], [], []
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            carry = i == 2 and j != 0
            main.append(a[0]*b[0]*(q if carry else 1))
            for target, weights in ((correction, R), (extra, R_EXTRA)):
                val = sum(L[r]*weights[s]*a[r]*b[s]*basis[r+s]
                          for r in range(3) for s in range(3))
                if not carry:
                    if val.prec <= count or val[0] != 0:
                        raise ArithmeticError("Uncancelled pole at the cusp")
                    val = Series([val[k+1] for k in range(count+1)])
                target.append(val/eta**24)

    pure = [(evaluate(f, 4, 8) + evaluate(g5, 5, 20))/4 for f, g5 in zip(FOUR, FIVE)]
    return pure, main, correction, extra, eta


def coefficients(count, polar=0, extra_polar=0, primary=False):
    """Return coefficients of q^(TWISTS[i]/20 - 1/3 + n), 0 <= n < count.

    primary=True removes the oscillator factor. The vacuum contribution
    then counts 1-q, so add one at n=1 to count weight-one primaries.
    """
    if count < 1:
        raise ValueError("A positive coefficient count is required")
    old = ctx.cap
    try:
        ctx.cap = count+2
        pure, main, corr, extra, eta = _forms(count)
        mixed = [(1+polar)*a/12 + (polar-2)*b/186624000 + extra_polar*c/62208000
                 for a, b, c in zip(main, corr, extra)]
        rows = []
        for v, entry in zip(pure, MIX):
            if entry:
                v += (1 if entry > 0 else -1)*mixed[abs(entry)-1]
            f = v / eta**(7 if primary else 8)
            if f.prec < count:
                raise ArithmeticError("Insufficient series precision")
            rows.append([f[j] for j in range(count)])
        return rows
    finally:
        ctx.cap = old


def _plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def _scale(x, c):
    return x[0]*c, x[1]*c


@cache
def _power(x, n):
    return (1, 0) if n == 0 else times(x, _power(x, n-1))


@cache
def substitution(level, d):
    """Coefficient array under S over Z[sqrt(5)], with common denominator."""
    p, q, norm = ((1, 0), 1, (2, 0)) if level == 4 else ((1, 1), 2, (10, 2))
    arr = {}
    for i in range(d+1):
        for j in range(d+1):
            c = (0, 0)
            for k in range(max(0, j-d+i), min(i, j)+1):
                coef = (-1)**k*comb(d-i, j-k)*comb(i, k)*q**(i+j-2*k)
                c = _plus(c, _scale(_power(p, d-i-j+2*k), coef))
            arr[i, j] = c
    return arr, _power(norm, d//2)


def _require(truth, msg):
    if not truth:
        raise ArithmeticError(msg)


def verify_transformations():
    """Compare every polynomial coefficient for S and T, before q-expansion."""
    s = modular_data()
    mixed = []
    for e in MIX:
        if e == 0:
            mixed.append({})
            continue
        r, t = divmod(abs(e)-1, 3)
        mixed.append({(j, k): (1 if e > 0 else -1)*a*b
                      for j, a in LEFT[r].items() for k, b in RIGHT[t].items()})
    for d, h, polys in ((8, 0, [{(i, 0): a for i, a in row.items()} for row in FOUR]),
                        (0, 20, [{(0, j): a for j, a in row.items()} for row in FIVE]),
                        (4, 10, mixed)):
        f, denf = substitution(4, d)
        g, deng = substitution(5, h)
        den = times(denf, deng)
        for i, row in enumerate(polys):
            for r, t in row:
                _require((5*r+4*t) % 20 == TWISTS[i], ("T", i, r, t))
            for j in range(d+1):
                for k in range(h+1):
                    lhs, rhs = (0, 0), (0, 0)
                    for (r, t), c in row.items():
                        lhs = _plus(lhs, _scale(times(f[r, j], g[t, k]), 40*c))
                    for p in range(26):
                        rhs = _plus(rhs, _scale(s[i][p], polys[p].get((j, k), 0)))
                    _require(lhs == times(den, rhs), ("S", d, h, i, j, k))


def verify():
    verify_transformations()
    for x in range(3):
        data = coefficients(241, x, primary=True)
        for i, row in enumerate(data):
            for n, a in enumerate(row):
                _require(a.denominator == 1 and a >= 0, ("coefficient", x, i, n, a))
                if TWISTS[i] + 20*n < 26:
                    _require(a <= 200, ("minor arc bound", i, n, a))
        print(f"x = {x}: all 26 stripped series pass through grade 240.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="run PR35's finite certificate")
    parser.add_argument("--count", type=int, default=4)
    parser.add_argument("--polar", type=int, default=0, help="common multiplicity at the two nu labels")
    parser.add_argument("--extra", type=int, default=0, help="test the h=3/20 polar variable")
    parser.add_argument("--primary", action="store_true", help="strip the oscillator factor")
    args = parser.parse_args()
    if args.verify:
        verify()
    else:
        data = coefficients(args.count, args.polar, args.extra, args.primary)
        for label, t, row in zip(LABELS, TWISTS, data):
            print(f"{label:8} {t:>2}/20  " + " ".join(str(a) for a in row))
