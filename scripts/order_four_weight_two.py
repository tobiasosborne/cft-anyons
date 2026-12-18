"""Exact weight-two current multiplicities and the two charge-five paths, PR40."""

from itertools import combinations_with_replacement
from flint import ctx, fmpq as Q, fmpq_mat
from scripts.order_four_modular import TWISTS
from scripts.order_four_characters import _forms, _require, coefficients
from scripts.order_four_moments import basis, level_four_columns, traces
from scripts.order_four_quartic import dual_rows, solve


def initial_data(metric, t, k, fixed, p, q):
    """The vacuum constant, initial nonintegral coefficients, grade-one
    integral coefficients, and vacuum fourth moment at grade one."""
    linear = [r[0]*metric+r[2]*t+r[3]*k for r in traces()]
    solution = solve(metric, t, k, fixed, [12, 24])
    fourth = fixed | {12: p, 24: q} | {i: x+a*p+b*q for i, (x, a, b) in solution.items()}
    dim = [v[int(u == 0)] for v, u in zip(coefficients(2), TWISTS)]
    c = Q(metric**2, 48)
    h = [12*y-metric*d for y, d in zip(linear, dim)]
    w = [fourth[i]-Q(metric, 2)*linear[i]+c*dim[i] for i in range(26)]
    h[0] += 32*metric
    w[0] -= 56*c
    return (h, -metric), (w, c), fourth[0]


def derivative(w, a, b, d):
    return -5*w*a, (60-5*w)*b+120*w*a, (120-5*w)*d+120*w*b+360*w*a


def jets():
    """For each column store residues t_i/20, and vacuum grades 1 and 2."""
    old = ctx.cap
    try:
        ctx.cap = 5
        _, main, correction, extra, _ = _forms(3)
        # q^2 in u^8, u^4 v^4, v^8 has coefficients 112,128,256.
        q2 = [112*p[0].get(0, 0)+128*p[0].get(4, 0)+256*p[0].get(8, 0)
              for p in level_four_columns()]
        q2.extend([main[0][2], correction[0][2], extra[0][2], 53])
        six, eight = [], []
        for f, d in zip(basis(), q2, strict=True):
            c, b = f[0]
            vals = [v[0] for v in f]
            first = [(3*u-20)*v for u, v in zip(TWISTS, vals)]
            triple = derivative(4, c, b, d)
            six.append((first, *triple[1:]))
            eight.append((vals, b+240*c, d+240*b+2160*c))
            eight.append(([(3*u-30)*v for u, v in zip(TWISTS, first)],
                          *derivative(6, *triple)[1:]))
        all_six = list(dual_rows())
        _require([s[:2] for s in six] == all_six[:12], "Serre derivative")
        # Remaining pure forms and mixed derivative from PR38 step 2.
        for (r, b), d in zip(all_six[12:], [8448, 0, 7440, -2060], strict=True):
            six.append((r, b, d))
        return six, eight
    finally:
        ctx.cap = old


def predict(columns, target):
    """Interpolate leading powers plus the vacuum q^1 coefficient."""
    v, const = target
    mat = [[*r, b] for r, b, _ in columns]
    wanted = [const, *[v[i] if TWISTS[i] else 0 for i in range(1, 26)], v[0]]
    rank = fmpq_mat([*mat, wanted]).rank()
    _require(rank == fmpq_mat(mat).rank(), "no match")
    # Matching all t_i/20 makes the difference divisible by Delta.
    # This includes the nine other integral grade-one coefficients
    # implicitly. Check consistency of the interpolation on its span.
    augmented = fmpq_mat([row+[col[-1]] for row, col in zip(mat, columns)])
    a, aug_rank = augmented.rref()
    _require(rank == aug_rank, "ambiguous vacuum second grade")
    return sum(wanted[next(i for i, x in enumerate(row) if x)]*row[-1]
               for row in a.tolist()[:rank])


def vacuum_moments():
    six, eight = jets()
    given = {11: 0, 14: 0, 16: 0, 23: 0}
    data = [(8, 8, 40, {0: 32, 1: 544, 18: 0, 19: 0, 25: 4}, 8, 352),
            (10, 0, 0, {0: 0, 1: 0, 18: 34, 19: 2, 25: Q(1, 4)}, Q(41, 2), 198),
            (18, 8, 40, {0: 32, 1: 544, 18: 34, 19: 2, 25: Q(41, 4)}, Q(177, 2), 886)]
    for metric, t, k, known, p, q in data:
        h, w, f1 = initial_data(metric, t, k, given | known, p, q)
        h2, w2 = predict(six, h), predict(eight, w)
        b2 = (h2+77*metric)/12+8*t
        f2 = w2+8*f1+Q(metric, 2)*(b2-32*t)-Q(metric**2, 48)*677
        yield b2, f2


def charge_pairs():
    """Unordered square partitions with at most six and five parts."""
    t = [p for p in combinations_with_replacement(range(7), 6) if sum(x*x for x in p) == 40]
    s = [p for p in combinations_with_replacement(range(6), 5) if sum(x*x for x in p) == 25]
    return [(u, v) for u in t for v in s
            if 3*sum(x**4 for x in u)+sum(x**4 for x in v) == 2461]


if __name__ == "__main__":
    print(list(vacuum_moments()))
    print(charge_pairs())
