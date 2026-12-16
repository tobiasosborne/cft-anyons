"""Exclude X_+ = c_0 using a necessary system of crossing equations (HJ14).

Run with python-flint 0.9.0 and numpy. The floating-point pseudo-inverse
only suggests a witness, checked on the actual matrix with Arb. All analytic
bounds, including the omitted infinite tail, are in the accompanying note.
"""
from argparse import ArgumentParser

import numpy as np
from flint import acb, acb_mat, arb, arb_mat, ctx

from scripts import haagerup_recoupling as rec
from scripts.haagerup_weights import weights


# The four affine types in the common channels, and their dimensions in
# units of 1/15 of conformal energy. First pair AA, BB. Second pair AB, AB.
TYPES = ((0, 0), (0, 2), (1, 3), (1, 5))
AFFINE = (0, 2, 6, 11)
# Which types are present at grade zero (Arhancet I, Table 2, case II).
ALLOWED = {
    "0": (0,), "b": (1, 2, 3), "c0": (1, 2, 3), "a": (1, 2, 3),
    "c2": (0, 2), "c1": (1,), "d3": (0, 1, 2, 3), "d1": (1,),
    "d2": (0, 1, 2, 3), "d4": (0,), "d5": (2,), "d6": (1, 2),
}
# Channel, affine type, grade. These thirteen equations couple the four
# primary blocks to those with the relative derivative at infinity.
CONSTRAINTS = (
    ("0", 0, 0), ("c2", 0, 0), ("c1", 1, 0), ("c2", 2, 0), ("b", 3, 0),
    ("0", 1, 1), ("0", 2, 1), ("0", 3, 1), ("0", 0, 2),
    ("0", 2, 2), ("0", 3, 2), ("c0", 3, 0), ("a", 3, 0),
)
DEGREE = 16
Y = arb(1)/2


def labels():
    return [(name, typ, n)
            for typ in range(4) for i, name in enumerate(rec.NAMES)
            for n in range(DEGREE)
            if (typ >= 2 or (-1)**(n+typ) == rec.PARITY[i])
            and (n or typ in ALLOWED[name])]


def frequency(label, p):
    name, typ, n = label
    return (arb(rec.WEIGHTS[rec.NAMES.index(name)])/39 - arb(AFFINE[typ])/15
            - arb(1)/5 - arb(p)/2 + n)


def affine_matrices():
    # The first row is fixed by quantum dimensions. All other phases
    # follow from the relation of the two modular generators.
    def dim(a):
        return (arb(a+1)/15).sin_pi()/(arb(1)/15).sin_pi()

    a, b = [(dim(k)/(dim(1)*dim(4))).sqrt() for k in (3, 5)]
    c = [[a, b], [b, -a]]
    inner = []
    for i in range(2):
        row = []
        for j in range(2):
            z = acb(0)
            for k in range(2):
                phase = arb(48 - AFFINE[2+i] - AFFINE[2+j] - AFFINE[k])/15
                z += c[k][i]*c[k][j]*(-1)**k*acb(phase).exp_pi_i()
            if not z.imag.contains(0):
                raise ValueError("the affine reversal must be real")
            row.append(z.real)
        inner.append(row)
    return c, inner


def integral_table(exponents, p):
    """Gauss integration with an analytic error enclosure (HJ14, Sec. 3)."""
    nodes, weights_ = [], []
    for j in range(4):  # positive half only, take twice the real part
        for k in range(40):
            x, w = arb.legendre_p_root(40, k, weight=True)
            nodes.append((2*j+1+x)/16)
            weights_.append(w/8)
    tau = [acb(x, Y) for x in nodes]
    weight = arb(2)/5-p
    left = [(-1)**p*w*(z*acb(0, -1))**(-weight) for w, z in zip(weights_, tau)]
    a = acb_mat([[v*acb(-m*x).exp_pi_i() for v, x in zip(left, nodes)] for m in exponents])
    b = acb_mat([[((Y-acb(0, 1)/z)*arb.pi()*m).exp() for m in exponents] for z in tau])
    return (a*b).real


def block(rows, f, p):
    c, inner = affine_matrices()
    freqs = [frequency(label, p) for label in rows]
    if not all(x > -1 and x < 16 for x in freqs):
        raise ValueError("frequency outside proof bounds")
    integrals = integral_table(freqs, p)
    error = arb(0, 2.**-56)
    entries = []
    for name, typ, n in rows:
        i = rec.NAMES.index(name)
        entries.append((i, typ, rec.PARITY[i]*(-1)**n))
    out = arb_mat(len(rows), len(rows))
    for a, (i, j, s) in enumerate(entries):
        for b, (k, l, t) in enumerate(entries):
            if j < 2:
                if l < 2:
                    out[a, b] = int(a == b)
                    continue
                coeff = c[j][l-2]*t
            elif l < 2:
                coeff = c[l][j-2]*s/2
            else:
                coeff = inner[j-2][l-2]/2
            out[a, b] = int(a == b)-coeff*f[i][k]*(integrals[a, b]+error)
    return out


def conditions(rows, wrong):
    data = weights()
    s = arb(13).sqrt()

    def h2(name, typ):
        x, y = data[(name, *typ)]
        return rec.real(x)+s*rec.real(y)

    ha, hb = h2("b", (3, 1)), h2("b", (2, 4))
    h, ratio = arb(1)/5, 5*ha
    c1, c2 = arb(182)/95, arb(32)/19
    vacuum = 256*(4*(h-ha)*(h-hb)*ratio/c1 + 4*ha*hb*(ratio-1)/c2)
    order = {"0": "S", "c0": "+" if wrong else "-", "a": "-" if wrong else "+"}
    a = arb_mat(len(CONSTRAINTS), 2*len(rows))
    for r, label in enumerate(CONSTRAINTS):
        name, typ, n = label
        j = i = rows.index(label)
        a[r, len(rows)+i] = 1
        if label == ("0", 0, 2):
            j = rows.index(("0", 0, 0))
            value = vacuum
        elif name == "0" and n < 2:
            continue
        else:
            coset = frequency(label, 0)+h
            value = ratio*coset-h2(order.get(name, name), TYPES[typ])
            if typ >= 2:
                value += hb-ha
        a[r, j] = -value*((frequency(rows[j], 0)-frequency(label, 1))*arb.pi()*Y).exp()
    return a


def assemble(left, right, bottom):
    m = left.nrows()
    a = arb_mat(2*m+bottom.nrows(), 2*m)
    for i in range(m):
        for j in range(m):
            a[i, j], a[m+i, m+j] = left[i, j], right[i, j]
    for i in range(bottom.nrows()):
        for j in range(2*m):
            a[2*m+i, j] = bottom[i, j]
    return a


def infinity_norm(a):
    return max(sum(abs(a[i, j]) for j in range(a.ncols())).upper() for i in range(a.nrows()))


def check(matrix):
    # Plain floats propose the linear map C. Convert each binary float
    # back to an Arb enclosure before testing either inequality.
    middle = np.array([[float(matrix[i, j]) for j in range(matrix.ncols())]
                       for i in range(matrix.nrows())])
    guess = np.linalg.pinv(middle, rcond=1e-12)
    c = arb_mat(guess.tolist())
    defect = c*matrix
    for i in range(defect.nrows()):
        defect[i, i] -= 1
    norm, residual = infinity_norm(c), infinity_norm(defect)
    print("Maximum row sums for C and I-CM", norm, residual, flush=True)
    return norm < 512 and residual < arb(1)/4


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--control", action="store_true",
                        help="also try the other ordering, which should not be excluded")
    args = parser.parse_args()
    ctx.prec = 256
    f = rec.recoupling()
    rows = labels()
    print("Unknowns per four-point function", len(rows), flush=True)
    with ctx.workprec(100):
        g = block(rows, f, 0)
        h = block(rows, f, 1)
        if not check(assemble(g, h, conditions(rows, wrong=True))):
            raise ValueError("no exclusion certificate obtained")
        print("Excluded X_+ = c_0 under the analytic inputs of HJ13 and HJ14", flush=True)
        if args.control:
            if check(assemble(g, h, conditions(rows, wrong=False))):
                raise ValueError("both assignments excluded: check all inputs")
            print("Control did not exclude X_+ = a")


if __name__ == "__main__":
    main()
