"""Quadratic current constraints for the 3^Z4 characters (PR37).

The only linear algebra is a 24 by 20 rational system and finite checks
of the modular identities in the two cyclotomic subfields. Run
python3 -B -m scripts.order_four_moments to print the resulting forms.
"""

from flint import ctx, fmpq, fmpq_mat
from scripts.order_four_characters import (
    MIX, _forms, _plus, _require, _scale, coefficients, substitution, theta_series,
)
from scripts.order_four_modular import LABELS, TWISTS, dot, modular_data, times


# Reverses twists without changing S. All unspecified entries are fixed.
REVERSE = [*range(11), 13, 12, 11, 15, 14, 17, 16, 20, 21, 18, 19, 25, 24, 23, 22]


def check_indicators():
    """For S'=40 S check |S' Theta^2 S'[:,0]|^2 = S'[:,0] * (S' 1).

    Here Theta^2 has order ten, and 2cos(j pi/5) belongs to Q(sqrt(5)).
    This is the Bantay identity for every indicator +1, after rescaling.
    """
    s = modular_data()
    cos2 = [(4, 0), (1, 1), (-1, 1), (1, -1), (-1, -1), (-4, 0)]
    cos2 += cos2[4:0:-1]  # 4 cos(j pi / 5)
    for i, row in enumerate(s):
        groups = [(0, 0)]*10
        for j, t in enumerate(TWISTS):
            groups[t % 10] = _plus(groups[t % 10], times(row[j], s[0][j]))
        lhs = (0, 0)
        for a, va in enumerate(groups):
            for b, vb in enumerate(groups):
                lhs = _plus(lhs, times(cos2[(a-b) % 10], times(va, vb)))
        rhs = times(row[0], dot(row, [(1, 0)]*26))
        _require(lhs == _scale(rhs, 4*40**2), ("indicator", i))


def level_four_columns():
    """Eight covariants in u^(8-j) v^j, with integer coefficients."""
    e = {0: 1, 4: 14, 8: 1}
    columns = []
    for single, double in [([0, 1, 2, 3], 4), ([0, 1, 2, 3], 5),
                           ([0, 2, 4, 5], 8), ([1, 3, 4, 5], 10)]:
        row = [{}]*26
        for i in single:
            row[i] = e
        row[double] = {j: (2 if double != 10 else -2)*v for j, v in e.items()}
        if double in (4, 5):
            row[double+2] = row[double]
        columns.append(row)
    for pos in (0, 1):
        col = [{}]*26
        for i in range(8):
            col[i] = {0: 1, 4: 6, 8: 1} if i in (pos, pos+2, 4, 5) else {4: 8}
        col[8+2*pos] = {4: 16*(-1)**pos}
        col[9+3*pos] = {2: 8*(-1)**pos, 6: 8*(-1)**pos}
        columns.append(col)
    columns.append([{4: 7, 8: 1}]*4 + [{0: 1, 4: 7}]*4 + [{}]*3
                   + [{1: -2, 5: -14}, {}, {3: -14, 7: -2}] + [{}]*12)
    columns.append([{}]*4 + [{4: -7, 8: -1}, {4: 7, 8: 1}, {0: -1, 4: -7}, {0: 1, 4: 7}]
                   + [{}]*6 + [{1: 1, 5: 7}, {3: 7, 7: 1},
                               {1: -1, 5: -7}, {3: -7, 7: -1}] + [{}]*8)
    s = modular_data()
    h, den = substitution(4, 8)
    for col in columns:
        for i, poly in enumerate(col):
            for r in poly:
                _require(5*r % 20 == TWISTS[i], ("T", i))
            for j in range(9):
                lhs = 40*sum(v*h[r, j][0] for r, v in poly.items())
                rhs = dot(s[i], [(c.get(j, 0), 0) for c in col])
                _require((lhs, 0) == times(den, rhs), ("S", i, j))
    return columns


def basis():
    """Twelve weight-four forms through q^1, with q^(t_i/20) removed."""
    old = ctx.cap
    try:
        ctx.cap = 5
        u, v = theta_series(0, 1, 5), theta_series(1, 1, 5)
        mon = [u**(8-j)*v**j for j in range(9)]
        out = []
        for col in level_four_columns():
            out.append([[sum(c*mon[j][n-j//4] for j, c in poly.items() if j//4 <= n)
                         for n in range(2)] for poly in col])
        _, main, correction, extra, eta = _forms(3)
        for m in (main, correction, extra):
            out.append([[0, 0] if not i else [int(i//abs(i))*m[abs(i)-1][n] for n in range(2)]
                        for i in MIX])
        # PR35's P + Q + I(M(0,0)) supplies the remaining level-five direction.
        out.append([[a, b-8*a] for a, b in coefficients(2)])
        return out
    finally:
        ctx.cap = old


def relations():
    """Each row kills the constant of dot(H,U) divided by Delta, U dual of weight eight."""
    s = modular_data()
    for i, j in enumerate(REVERSE):
        _require((TWISTS[i]+TWISTS[j]) % 20 == 0, "translation")
        _require([s[j][k] for k in REVERSE] == s[i], "inversion")
    rows = []
    for form in basis():
        for derivative in (False, True):
            lhs, rhs = [], 0
            for i, j in enumerate(REVERSE):
                c, d = form[j]
                t = 3*TWISTS[j]
                if derivative:
                    # Nabla_6 Nabla_4, with Nabla_k = 60 q d/dq - 5k E_2.
                    a, b = (t-20)*c, (t+40)*d + 480*c
                    c, d = (t-30)*a, (t+30)*b + 720*a
                else:
                    d += 240*c
                lhs.append(c)
                if i == 0:
                    rhs = d
            rows.append((lhs, rhs))
    return rows


def traces():
    """Solve for the form on each first tested grade in the basis
    (g, x*g, t, k, a, b). The index labels are given in PR35.
    """
    # H=eta^8 (12 Tr h0^2 - g E2 chi). Its vacuum constant is -g.
    # Unknown traces are at grade one when t_i=0 and grade zero otherwise.
    c0, c1 = coefficients(2), coefficients(2, 1)
    fixed = {0: 2, 1: 3, 11: None, 14: 4, 16: 5, 23: None}
    ids = [i for i in range(26) if i not in fixed]
    lhs, rhs = [], []
    for row, d in relations():
        r = [d-8*row[0], 0, 0, 0, 0, 0]
        for j, w in enumerate(row):
            a = int(TWISTS[j] == 0)
            r[0] += w*c0[j][a]
            r[1] += w*(c1[j][a]-c0[j][a])
            if fixed.get(j) is not None:
                r[fixed[j]] -= 12*w
        lhs.append([12*row[i] for i in ids])
        rhs.append(r)
    mat = fmpq_mat(lhs)
    aug = fmpq_mat([a+b for a, b in zip(lhs, rhs)])
    reduced, rank = aug.rref()
    _require(mat.rank() == rank == 20, "reduced system")
    sol = {i: row[20:] for i, row in zip(ids, reduced.tolist())}
    for i, k in fixed.items():
        sol[i] = [fmpq(int(j == k)) for j in range(6)]
    return [sol[i] for i in range(26)]


if __name__ == "__main__":
    check_indicators()
    print("position   label    g   x*g   t   k   a   b")
    for j, row in enumerate(traces()):
        print(f"{j:>2} {LABELS[j]:>11}   " + " ".join(str(x) for x in row))
