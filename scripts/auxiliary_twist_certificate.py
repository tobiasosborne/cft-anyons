"""PR84, exact real polynomial certificate for a doubled Haagerup line.

Run from the repository root with
    python3 -B -m scripts.auxiliary_twist_certificate
The only imports beyond Python's standard library are the HJ10 data and
arithmetic. Polynomials are in increasing degree. All signs are decided by
rational comparisons in the positive embedding of the two square roots.
"""
from fractions import Fraction
from itertools import combinations

from scripts import haagerup_overlap as hj


def require(condition, what):
    if not condition:
        raise AssertionError(what)


def sign(x):
    return int(x > 0) - int(x < 0)


def field_sign(a):
    """Sign of b + c*s + (e + f*s)*v, s = sqrt(13), v = sqrt(6+6*s)."""
    def base(u, w):
        if sign(u)*sign(w) < 0:
            return sign(u)*sign(u*u - 13*w*w)
        return sign(u) or sign(w)

    terms = dict(a)
    require(not terms.keys() - {0, 1, 4, 5}, "outside the coefficient field")
    b, c, e, f = [terms.get(i, 0) for i in [0, 1, 4, 5]]
    if base(b, c)*base(e, f) < 0:
        u = b + c*hj.S
        w = e + f*hj.S
        return base(b, c)*field_sign(u*u - w*w*(6 + 6*hj.S))
    return base(b, c) or base(e, f)


class Poly(tuple):
    """The zero polynomial is the empty tuple."""

    def __new__(cls, coeffs=()):
        a = list(map(hj.scalar, coeffs))
        while a and not a[-1]:
            a.pop()
        return super().__new__(cls, a)

    def __add__(self, other):
        if not isinstance(other, Poly):
            other = Poly([other])
        a = list(self)
        a.extend([hj.ZERO]*max(0, len(other) - len(self)))
        for k, r in enumerate(other):
            a[k] += r
        return Poly(a)

    __radd__ = __add__

    def __neg__(self):
        return Poly(-a for a in self)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        if not isinstance(other, Poly):
            other = Poly([other])
        if not self or not other:
            return Poly()
        a = [hj.ZERO]*(len(self) + len(other) - 1)
        for i, r in enumerate(self):
            for j, s in enumerate(other):
                a[i+j] += r*s
        return Poly(a)

    __rmul__ = __mul__

    def __truediv__(self, k):
        return self * Fraction(1, k)


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum(((-1)**j*r*det([x[:j] + x[j+1:] for x in rows[1:]])
                for j, r in enumerate(rows[0]) if r), Poly())


def cramer(rows, col):
    """Numerators only, for a common denominator det(rows)."""
    return [det([r[:j] + [c] + r[j+1:] for r, c in zip(rows, col)])
            for j in range(len(rows))]


def bend(g, m):
    """The ten occupied coefficients before the ordinary full transpose."""
    first = sum(row[0] for row in m) + g*hj.INV
    rows = [[sum(m[k][j]*hj.TABLE[j][(k+l) % 3] for k in range(3))
             + g*hj.INV*int(j == 0) for j in range(3)] for l in range(3)]
    return first, rows


def check_bend():
    """Compare every basis vector with the three tree recouplings of PR84."""
    rho = hj.R[0]

    def root(i):
        return hj.ONE if i in hj.G else hj.U

    def allowed(i, j):
        return [t for t in hj.fusion(i, rho) if t in hj.fusion(rho, j)]

    def coefficient(i, j, t, v):
        return (root(i)*hj.f(i, i, v, v, 0, rho)
                * hj.f(i, rho, j, rho, t, v)
                * hj.f(rho, j, j, rho, t, 0)*root(j))

    require(hj.crossing(1, 1, 0, 0) == hj.ONE, "alpha vacancy")
    for i in hj.B:
        require(hj.f(i, i, i, i, 0, 0)*root(i)*root(i) == hj.ONE, "cup")
        for j in hj.B:
            if i == 0 or j == 0:
                require(allowed(i, j) == [rho], "vacancy channel")
                require(coefficient(i, j, rho, rho) == hj.ONE, "vacancy bend")

    for col in range(10):
        g, *values = [hj.scalar(k == col) for k in range(10)]
        m = [values[3*l:3*l+3] for l in range(3)]
        gb, mb = bend(g, m)
        require(bend(gb, mb) == (g, m), "bend square")
        if col == 0:
            trace = gb
        else:
            trace += mb[(col-1)//3][(col-1) % 3]
        for i in hj.R:
            for j in hj.R:
                k = (i+j) % 3
                for v in allowed(i, j):
                    direct = sum(coefficient(i, j, t, v)
                                 * (g if t in hj.G else m[t-3][k])
                                 for t in allowed(i, j))
                    require(direct == (gb if v in hj.G else mb[v-3][k]),
                            "recoupling disagreement")
    require(trace == hj.scalar(2), "bend trace")


def path_data():
    """Fix the three directions, then solve the two real linear systems."""
    p, q = [], []
    for l, row in enumerate(hj.CROSS):
        h = (3*row[0] - sum(row))/2
        k = (row[1] - row[2])/2
        p.append(Poly([h, -2*k/3 if l == 0 else h]))
        q.append(Poly([k, [k, 2*h/5, -h/4][l]]))

    def shapes(a, b):
        return [[(2*r*v + u)/3, ((-r + 3*s)*v + u)/3, ((-r - 3*s)*v + u)/3]
                for u, v, r, s in zip(a, b, p, q)]

    def equations(col):
        g, a1, a2, a0, *bs = [Poly([i == col]) for i in range(7)]
        m = shapes([a0, a1, a2], bs)
        gb, mb = bend(g, m)
        return [gb - g] + [x-y for x, y in zip(mb[0], m[0])]

    system = [list(r) for r in zip(*(equations(col) for col in range(7)))]
    rows = [r[3:] for r in system]
    d = det(rows)
    cols = [cramer(rows, [-r[k] for r in system]) for k in range(3)]
    a, *b = [list(r) for r in zip(*cols)]
    for k in range(3):
        g, a1, a2 = [d*int(i == k) for i in range(3)]
        a0, *bs = cols[k]
        m = shapes([a0, a1, a2], bs)
        require(bend(g, m) == (g, m), "all ten fixed equations")

    pairs = list(combinations(range(3), 2))
    e = [r*r + 3*s*s for r, s in zip(p, q)]
    system = [[2*f*r[j]*r[k] for j, k in pairs] for f, r in zip(e, b)]
    rhs = [d*d - f*sum(v*v for v in r) for f, r in zip(e, b)]
    w = det(system)
    x, y, z = cramer(system, rhs)
    u = w*w - x*x
    v = (w*w - x*x - y*y - z*z)*w + 2*x*y*z
    slack = ((d*d - sum(t*t for t in a))*w
             - 2*(a[0]*a[1]*x + a[0]*a[2]*y + a[1]*a[2]*z))

    # At zero the three real unit vectors coincide. Check the resulting
    # entries including both mixed vacuum legs, squared with positive sign.
    require(x[0] == y[0] == z[0] == w[0], "initial Gram")
    a0, *bs = [sum(row)[0] for row in [a] + b]
    require(a0 == d[0]*hj.INV*hj.INV, "initial constant mode")
    require(bs == [d[0]]*3, "initial shape scales")
    m = shapes([Poly([a0]), d, d], [Poly([r]) for r in bs])
    for l, row in enumerate(m):
        for j, entry in enumerate(row):
            require(entry[0] == d[0]*hj.CROSS[l][j], "initial occupied rows")
    require(3*hj.T*hj.T == 1 - hj.INV*hj.INV*hj.INV*hj.INV, "initial mixing")
    require(field_sign(hj.T*hj.T) > 0, "positive mixing square")
    return {"D": d, "W": w, "U": u, "V": v, "R": slack}


def certificate():
    check_bend()
    polys = path_data()
    table = {k: "".join("0+-"[field_sign(c)] for c in p)
             for k, p in polys.items()}
    require(table == {"D": "-"*4, "W": "+"*19, "U": "0" + "+"*36,
                      "V": "00" + "+"*53, "R": "+"*24 + "-"},
            f"unexpected coefficients {table}")
    return table


if __name__ == "__main__":
    for key, signs in certificate().items():
        print(key, len(signs)-1, signs)
