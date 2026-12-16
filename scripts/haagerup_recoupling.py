"""Certified four-current change of basis from the six-object H3 data (HJ12).

Use python-flint 0.9.0. All numbers used subsequently are real or complex
balls. No stored centre tables, numerical eigensolvers or chosen eigenvector
phases enter the calculation.
"""
from functools import reduce
from itertools import product
from operator import mul

from flint import acb, acb_mat, arb, ctx

from scripts import haagerup_overlap as h


# Labels and their lowest weights in units of 1/39. The order fixes the
# intrinsic a and c_0 labels. No choice of X_+ or X_- enters this file.
NAMES = ("0", "b", "c0", "a", "c2", "c1", "d3", "d1", "d2", "d4", "d5", "d6")
WEIGHTS = (0, 39, 39, 39, 26, 13, 45, 18, 33, 15, 21, 24)
PARITY = (1, -1, -1, -1, 1, -1, 1, -1, 1, 1, 1, -1)


def real(q):
    return arb(q.numerator) / q.denominator


def radicals():
    s = arb(13).sqrt()
    roots = (s, ((3+s)/2).sqrt(), (6*(1+s)).sqrt(), ((11*s-39)/2).sqrt())
    return [reduce(mul, (z for i, z in enumerate(roots) if mask & (1 << i)), arb(1))
            for mask in range(16)]


def projections(v, monomials):
    """The ten projected channels besides 0 and b on the output r_v."""
    keys = h.pair_basis(v)

    def evaluate(x):
        return sum((real(q)*monomials[m] for m, q in x), arb(0))

    # Half-braiding past each direct summand of B, identifications as in HJ10.
    c = acb_mat([[evaluate(h.crossing(j, v, i, l)) if j == k else 0
                  for i, j in keys] for k, l in keys])
    ident = acb_mat([[int(i == j) for j in keys] for i in keys])
    ps = {}
    for g, label in ((0, 2), (1, 3)):
        seed = (1, 0, -1) if g == 0 else (1, 1, 1)
        w = acb_mat([[evaluate(sum(a*h.transported(g, 3, v, j, k, l)
                                   for a, j in zip(seed, h.R)))] for k, l in keys])
        norm2 = (w.transpose()*w)[0, 0].real
        if not norm2 > 0:
            raise ValueError("the chosen transported seed did not separate the line")
        ps[label] = (w*w.transpose())/norm2

    # Squared crossing fixes the eigenvalues by balancing, with order 39.
    c2 = c*c
    powers = [ident]
    for _ in range(38):
        powers.append(powers[-1]*c2)
    for i in range(4, 12):
        value = acb_mat(len(keys), len(keys))
        for p, power in enumerate(powers):
            value += power*acb(arb(-2*p*WEIGHTS[i])/39).exp_pi_i()
        ps[i] = value/39
    ps[1] = ident-sum((ps[j] for j in range(2, 12)), acb_mat(len(keys), len(keys)))
    for i, projector in ps.items():
        target = PARITY[i]*acb(arb(WEIGHTS[i])/39).exp_pi_i()
        if not abs((c*projector).trace()-target) < arb(2)**-40:
            raise ValueError(f"unresolved braiding sign for {NAMES[i]}")
    return {i: {(x, y): p[j, k] for j, x in enumerate(keys) for k, y in enumerate(keys)}
            for i, p in ps.items() if i > 1}


def recoupling():
    """Cup-normalised matrix. The entries are real by spherical symmetry."""
    monomials = radicals()
    d = (3+monomials[1])/2
    dims = [arb(1), d*d]+[1+d*d]*4+[3*d]*6
    p = {v: projections(v, monomials) for v in h.R}
    left, right = {}, {}
    for t in range(2, 12):
        left[t], right[t] = [], []
        for i, j, k in product(h.B, repeat=3):
            left[t].append(p[k][t].get(((i, j), (0, k)), acb(0)) if k in h.R else acb(0))
            right[t].append(p[i][t].get(((j, k), (i, 0)), acb(0)) if i in h.R else acb(0))
    f = [[arb(0) for _ in range(12)] for _ in range(12)]
    for i in range(12):
        f[0][i] = f[i][0] = dims[i].sqrt()/(d*d)
    for i, j in product(range(2, 12), repeat=2):
        numerator = sum(x.conjugate()*y for x, y in zip(left[i], right[j]))
        val = numerator*d**3/(dims[i]*dims[j]).sqrt()
        if not val.imag.contains(0):
            raise ValueError("the real cup convention failed")
        f[i][j] = val.real
    # Orthogonality to the unit row fixes the remaining line, diagonal last.
    for j in range(11, 0, -1):
        f[1][j] = f[j][1] = -sum(f[0][k]*f[k][j] for k in range(12) if k != 1)/f[0][1]
    return f


if __name__ == "__main__":
    ctx.prec = 256
    result = recoupling()
    for name, row in zip(NAMES, result):
        print(name, " ".join(f"{float(x):+.5f}" for x in row))
