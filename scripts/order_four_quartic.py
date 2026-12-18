"""Weight-four current traces for the unique quadratic survivor, PR38.

Run python3 -B -m scripts.order_four_quartic. All arithmetic is exact.
The three additional pure forms are checked by polynomial substitution.
"""

from flint import fmpq as Q, fmpq_mat

from scripts.order_four_characters import MIX, _require, coefficients, substitution
from scripts.order_four_modular import TWISTS, dot, modular_data, times
from scripts.order_four_moments import REVERSE, basis, traces


def neg(poly):
    return {j: -v for j, v in poly.items()}


def degree_six():
    """Additional tensor columns, each stored in homogeneous polynomial bases."""
    f = {4: 15, 8: 18, 12: -1}
    g = {0: -1, 4: 18, 8: 15}
    left = [f]*4 + [g]*4 + [{}]*3 + [{5: -48, 9: -16}, {}, {3: -16, 7: -48}] + [{}]*12
    a = {5: 24, 9: 8}
    b = {3: 8, 7: 24}
    right = [{}]*4 + [neg(f), f, neg(g), g] + [{}]*6 + [a, b, neg(a), neg(b)] + [{}]*8
    u = {0: 1, 5: 192, 10: 4785, 15: 510, 20: -4785, 25: 192, 30: -1}
    v = {7: -2550, 12: -7650, 17: -10950, 22: 3900, 27: -50}
    w = {3: -50, 8: -3900, 13: -10950, 18: 7650, 23: -2550}
    fifths = [u, u, neg(u), neg(u)] + [{}]*14 + [v, v, w, w] + [{}]*4
    s = modular_data()
    for col, level, degree in ((left, 4, 12), (right, 4, 12), (fifths, 5, 30)):
        h, den = substitution(level, degree)
        for i, poly in enumerate(col):
            for r in poly:
                _require(20*r//level % 20 == TWISTS[i], ("T", i))
            for j in range(degree+1):
                lhs = dot([(v, 0) for v in poly.values()], [h[r, j] for r in poly]) if poly else (0, 0)
                rhs = dot(s[i], [(c.get(j, 0), 0) for c in col])
                _require(times((-40, 0), lhs) == times(den, rhs), ("S", i, j))
        # Need each initial coefficient and the second one only on the vacuum.
        entries = [p.get((t*level)//20, 0)*(2**(t*level//20) if level == 4 else 1)
                   if t*level % 20 == 0 else 0 for p, t in zip(col, TWISTS)]
        second = (24*col[0].get(0, 0) + 16*col[0].get(4, 0) if level == 4
                  else 18*col[0].get(0, 0) + col[0].get(5, 0))
        yield entries, second


def dual_rows():
    for form in basis():
        yield [(3*t-20)*v[0] for t, v in zip(TWISTS, form)], 40*form[0][1] + 480*form[0][0]
    yield from degree_six()
    # I(Nabla_2 A tensor B) in the PR35 convention, carrying one q
    # in the last row, columns two and three, hence zero initial coefficient.
    a = [-10, 5*8, 35*32]
    b = [1, 10, 20]
    tensor = [h*k for h in a for k in b]
    tensor[7:] = (0, 0)
    yield [(1 if i > 0 else -1)*tensor[abs(i)-1] if i else 0 for i in MIX], -360


def system(metric, adjoint, sector, known):
    """Include the vacuum term of 1/Delta. Unknowns are the fourth moments."""
    unknown = [i for i in range(26) if i not in known]
    second = [a[0]*metric+a[2]*adjoint+a[3]*sector for a in traces()]
    dims = [v[int(t == 0)] for v, t in zip(coefficients(2), TWISTS)]
    c = Q(metric**2, 48)
    rest = [c*d-Q(metric, 2)*t for d, t in zip(dims, second)]
    rest[0] -= 56*c
    lhs, rhs = [], []
    for form, next0 in dual_rows():
        row = [form[i] for i in REVERSE]
        lhs.append([row[i] for i in unknown])
        rhs.append(-c*(next0+24*row[0]) - sum(a*(b+known.get(i, 0))
                                               for i, (a, b) in enumerate(zip(row, rest))))
    left = fmpq_mat(lhs)
    aug = fmpq_mat([a+[b] for a, b in zip(lhs, rhs)])
    return unknown, left.rank(), aug.rref()


def solve(metric, adjoint, sector, known, free):
    ids, rank, (r, aug_rank) = system(metric, adjoint, sector, known)
    _require(rank == aug_rank == len(ids)-len(free), (rank, aug_rank))
    params = [ids.index(k) for k in free]
    sol = {}
    for row in r.tolist()[:rank]:
        j = next(i for i, v in enumerate(row) if v)
        _require(j not in params, ("pivot", j))
        sol[ids[j]] = [row[-1], *[-row[i] for i in params]]
    return sol


def verify_fourth():
    fixed = {0: 32, 11: 0, 14: 0, 16: 0, 19: 0, 23: 0}
    _, rank, (_, aug_rank) = system(8, 8, 0, fixed | {1: 0, 18: 32, 25: 0})
    _require((rank, aug_rank) == (15, 16), "trivial action not excluded")
    simple = solve(8, 8, 40, fixed | {1: 544, 18: 0, 25: 4}, [12, 24])
    _require(simple[9] == [-28, -1, Q(1, 8)] and simple[22] == [368, 0, -1], "simple")
    central = solve(10, 0, 0, fixed | {0: 0, 1: 0, 19: 2, 25: Q(1, 4)}, [12, 24])
    _require(central[18] == [34, 0, 0], "central")
    return simple, central


if __name__ == "__main__":
    h, j = verify_fourth()
    print("Trivial simple action excluded. Coefficients in (1, F_12, F_24)")
    for i in h:
        print(i, "Cartan", h[i], "abelian", j[i])
