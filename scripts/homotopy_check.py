"""Diagnostics for PR114 (research/reconstruction/homotopy.md). Small exact checks of signs, closed forms and identities.

They prove no uniform estimate. The vacuum-overlap printout concerns a remark the study does not make.
Run from the repository root with the project .venv python, one thread:
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python3 scripts/homotopy_check.py
"""
from itertools import combinations, product
from math import pi, sin, tan, cos, log, sqrt

import numpy as np

cot = lambda x: 1 / tan(x)
csc = lambda x: 1 / sin(x)


# ---------- exact matrices on one full seam ----------
def majoranas(sites):
    one, x = np.eye(2), np.array([[0, 1], [1, 0]])
    y, z = np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])

    def place(ops):
        out = np.eye(1)
        for j in range(sites):
            out = np.kron(out, ops.get(j, one))
        return out

    out = []
    for j in range(sites):
        s = {l: z for l in range(j)}
        out += [place({**s, j: x}), -place({**s, j: y})]
    return out, place({j: z for j in range(sites)})


def ring_sum(terms, gam, n, eps):
    """terms: list of (coefficient, positions) in the first cells, summed over n cells."""
    L, out = 4 * n, 0
    for a in range(n):
        for c, pos in terms:
            m = c * np.eye(len(gam[0]), dtype=complex)
            for q in pos:
                q += 4 * a
                m = m @ gam[q % L] * eps ** (q // L)
            out = out + m
    return out


H0 = [(-1j, (0, 1)), (-1j, (1, 2)), (-1j, (2, 3)), (-1j, (3, 4))]
W1 = [(-1j, (0, 1)), (-1j, (2, 3))]
Q0 = [(1, (0, 1, 2, 3))]
U1 = [(-1j, (0, 1)), (1j, (2, 3))]


def occupation_states(n, eps):
    """Orthonormal occupation vectors with their lists; R lists carry the zero-mode sign zeta."""
    L = 4 * n
    gam, par = majoranas(2 * n)
    S = ring_sum(H0, gam, n, eps)
    ks = [2 * pi * (j + (.5 if eps < 0 else 0)) / L for j in range(L)]
    ks = [k for k in ks if 1e-9 < k < pi - 1e-9]
    cre = [sum(np.exp(1j * k * x) * gam[x] for x in range(L)) / sqrt(2 * L) for k in ks]
    val, vec = np.linalg.eigh(S)
    ground = vec[:, abs(val - val[0]) < 1e-8]
    refs = []
    if eps < 0:
        assert ground.shape[1] == 1
        refs = [(0, ground[:, 0])]
    else:
        g0 = sum(gam) / sqrt(L)
        gp = sum((-1) ** x * gam[x] for x in range(L)) / sqrt(L)
        z, w = np.linalg.eigh(ground.conj().T @ (1j * g0 @ gp) @ ground)
        # zeta is defined by the sign with which it enters the ring sum of w_1
        refs = [(int(round(t)), ground @ w[:, i]) for i, t in enumerate(z)]
    states = []
    for zeta, v in refs:
        for r in range(len(ks) + 1):
            for A in combinations(range(len(ks)), r):
                w = v
                for a in A:
                    w = cre[a] @ w
                states.append((zeta, [ks[a] for a in A], w))
    return gam, par, S, states


def c_vac(r, L, eps):
    if r % 2 == 0:
        return 0.
    return 2 / L * (csc(pi * r / L) if eps < 0 else cot(pi * r / L))


def diag_q0(n, eps, zeta, A):
    """n <S_n(q_0)> in the occupation list A, closed form (study, section 4)."""
    L = 4 * n
    c = {r: c_vac(r, L, eps) - 4 / L * sum(sin(r * k) for k in A) for r in (1, 2, 3)}
    return n * n * (-c[1] ** 2 + c[2] ** 2 - c[1] * c[3] + 2 * zeta / L * (3 * c[1] - c[3]))


def check_q0():
    worst, bottoms = 0, {}
    for n in (2, 4):
        for eps in (-1, 1):
            gam, par, S, states = occupation_states(n, eps)
            Q, W = ring_sum(Q0, gam, n, eps), ring_sum(W1, gam, n, eps)
            signs = set()
            for zeta, A, v in states:
                assert abs(np.linalg.norm(v) - 1) < 1e-9
                exact = n * (v.conj() @ Q @ v).real
                # fix the sign convention of zeta once, from w_1
                if eps > 0 and not A:
                    odd = (v.conj() @ W @ v).real + 2 * n * c_vac(1, 4 * n, 1)
                    signs.add(int(round(odd * zeta)))
                worst = max(worst, min(abs(exact - diag_q0(n, eps, t * zeta, A))
                                       for t in ((1, -1) if eps > 0 else (1,))))
            if eps > 0:
                assert len(signs) == 1
                t = signs.pop()
                for zeta, A, v in states:
                    exact = n * (v.conj() @ Q @ v).real
                    worst = max(worst, abs(exact - diag_q0(n, eps, t * zeta, A)))
                    if not A:
                        s = int(round((v.conj() @ par @ v).real))
                        assert s == -t * zeta            # zeta = -parity on the two bottoms
                        bottoms[n, s] = exact
    print("diagonal of q_0 in all occupation lists, n=2,4: max error", worst)
    for n in (2, 4):
        x = pi / (4 * n)
        print("  n", n, "b_- - b_+ first order", bottoms[n, -1] - bottoms[n, 1],
              "closed form", .5 * (3 * cot(x) - cot(3 * x)))


def check_expansions():
    for m in (8, 16, 32):
        n = 2 * m
        f = lambda j: .5 * (3 * cot(pi / 4 / j) - cot(3 * pi / 4 / j))
        res = f(n) - f(m) - (n - m) * 16 / (3 * pi)
        print("  residue of Lambda after tuning, times m^3:", res * m**3,
              "predicted", pi**3 / 240 * ((m / n) ** 3 - 1))
        for eps, A, pred in (
                (-1, [(0, .5)], pi**2 / 12 * .5 - 11 * pi**2 / 9 * .125),
                (-1, [(0, .5), (1, .5)], pi**2 / 12 - 11 * pi**2 / 9 * .25 - pi**2),
                (1, [(0, 1), (1, 2)], pi**2 / 72 - pi**2 / 6 * 3 - 11 * pi**2 / 9 * 9 - 8 * pi**2)):
            def d(j):
                ks = [2 * pi * p / (4 * j) if b == 0 else pi - 2 * pi * p / (4 * j) for b, p in A]
                return diag_q0(j, eps, 0, ks) - diag_q0(j, -1, 0, [])
            lead = 16 / 3 * sum(p for _, p in A) + (2 / 3 if eps > 0 else 0)
            print("    n^2 coefficient", (d(m) - lead) * m * m, "predicted", pred)


# ---------- plane coefficient of a general word ----------
def mass_coefficient(pos, c, z=1.):
    """z-linear part of the bottom expectation of prod gamma_pos, cell sum per unit (study 4)."""
    ev, od = [p for p in pos if p % 2 == 0], [p for p in pos if p % 2]
    if len(ev) != len(od):
        return 0.
    M = np.array([[c(b - a) for b in od] for a in ev])
    r = len(ev)
    one = np.ones((r, r))
    return np.linalg.det(M + one) - np.linalg.det(M)


def check_mass_coefficient():
    def c_of(L):
        if L is None:
            return lambda r: 2 / (pi * r)
        return lambda r: 2 / L * cot(pi * r / L)
    rng = np.random.default_rng(1)
    worst = 0
    for _ in range(40):
        r = int(rng.integers(1, 4))
        ev = 2 * rng.choice(8, r, replace=False)
        od = 2 * rng.choice(8, r, replace=False) + 1
        pos = list(ev) + list(od)
        d = [abs(mass_coefficient(pos, c_of(4 * n)) - mass_coefficient(pos, c_of(None))) * n**4
             for n in (64, 128)]
        worst = max(worst, d[1] / max(d[0], 1e-3))
    print("n^4 * (finite minus plane mass coefficient): ratio between n=128 and 64, worst", worst)


# ---------- diagonal projection of a general word ----------
def pfaffian(M):
    if len(M) == 0:
        return 1.
    return sum((-1) ** (j - 1) * M[0, j] * pfaffian(np.delete(np.delete(M, [0, j], 0), [0, j], 1))
               for j in range(1, len(M)))


def diag_word(pos, n, eps, zeta, A):
    """n <S_n(gamma_pos)> minus the unit value, in the list A of (branch, offset)."""
    L, pos = 4 * n, sorted(pos)
    ks = [2 * pi * p / L if b == 0 else pi - 2 * pi * p / L for b, p in A]

    def value(e, z, lst):
        M = np.zeros((len(pos),) * 2, complex)
        for i, x in enumerate(pos):
            for j in range(i + 1, len(pos)):
                r = pos[j] - x
                c = c_vac(r, L, e) - 4 / L * sum(sin(r * k) for k in lst)
                M[i, j] = -1j * (c - (2 * z / L * (-1) ** x if r % 2 else 0))
                M[j, i] = -M[i, j]
        return pfaffian(M) * (1j) ** (len(pos) // 2 % 2)
    return n * n * (value(eps, zeta, ks) - value(-1, 0, [])).real


def check_general_word():
    rng = np.random.default_rng(5)
    worst = 0
    for _ in range(25):
        pos = sorted(rng.choice(12, int(rng.choice([2, 4, 6])), replace=False))
        for eps, A in ((-1, [(0, .5), (1, 1.5)]), (1, [(0, 1), (1, 1), (1, 2)])):
            zs = (0,) if eps < 0 else (1, -1)
            vals = {}
            for n in (64, 128, 256, 512):
                d = [diag_word(pos, n, eps, z, A) for z in zs]
                vals[n] = [(d[0] + d[-1]) / 2, (d[0] - d[-1]) / 2 / n]
            # size-independent part settles like n^-2, zero-mode coefficient like n^-4
            worst = max(worst, abs(vals[512][0] - vals[256][0]) * 256**2)
            worst_m = abs(vals[512][1] - vals[256][1]) * 256**4
            assert abs(vals[512][0] - vals[256][0]) <= .3 * abs(vals[256][0] - vals[128][0]) + 1e-7
            assert worst_m < 1e4
    print("general words: n^2 * change of the even part between n and 2n, worst", worst)


# ---------- extensive vacuum response ----------
def check_extensive():
    for n in (2, 4):
        gam, par, S, states = occupation_states(n, -1)
        v = states[0][2]
        U = ring_sum(U1, gam, n, -1)
        w = U @ v - (v.conj() @ U @ v) * v
        e = np.linalg.eigvalsh(S)[0]
        rayleigh = n * ((w.conj() @ S @ w).real / (w.conj() @ w).real - e)
        print("  |(S(u_1)-<>)Omega|^2", (w.conj() @ w).real, "closed form", 2 * n - 2 * csc(pi / (2 * n)),
              " mean energy/n", rayleigh / n)


def symbol(bonds, kappa):
    T = np.zeros((4, 4), complex)
    for x, y, val in bonds:
        cx, ix, cy, iy = x // 4, x % 4, y // 4, y % 4
        T[ix, iy] += -2j * val * np.exp(1j * kappa * (cy - cx))
        T[iy, ix] += 2j * val * np.exp(-1j * kappa * (cy - cx))
    return T


def check_overlap():
    def occupied(r, kappa):
        e, v = np.linalg.eigh(symbol([(0, 1, r), (1, 2, 1), (2, 3, 1 / r), (3, 4, 1)], kappa))
        return v[:, :2]
    for t in (.1, .05):
        out = []
        for n in (64, 256):
            s = sum(-log(abs(np.linalg.det(occupied(1., k).conj().T @ occupied(np.exp(t), k))))
                    for k in [2 * pi * (j + .5) / n for j in range(n // 2)])
            out.append(s / (n * t * t))
        print("  -log overlap/(n t^2) at t =", t, out, "limit", (4 / pi - 1) / 16)


# ---------- homotopy identities ----------
def check_homotopy():
    rng = np.random.default_rng(2)
    dp, d = (3, 3), (5, 6)
    blk = lambda sizes: np.concatenate([[i] * s for i, s in enumerate(sizes)])
    a, b = blk(d), blk(dp)
    diag_mask = a[:, None] == b[None, :]
    cplx = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
    herm = lambda m: (m + m.conj().T) / 2
    D = herm(cplx(11, 11)) * (a[:, None] == a[None, :]) * 2
    Dp = herm(cplx(6, 6)) * (b[:, None] == b[None, :]) * 2
    V = np.linalg.qr(cplx(5, 3))[0]
    W = np.linalg.qr(cplx(6, 3))[0]
    V = np.block([[V, np.zeros((5, 3))], [np.zeros((6, 3)), W]])
    q = lambda X: X * ~diag_mask
    eD, uD = np.linalg.eigh(D)
    eP, uP = np.linalg.eigh(Dp)
    eta = lambda w: np.clip(2 - 2 * abs(w), 0, 1)
    g = lambda w: np.where(abs(w) < .5, 0, (1 - eta(w)) / np.where(w == 0, 1, w))

    def mult(f, X, left, right):
        (el, ul), (er, ur) = left, right
        return ul @ (f(el[:, None] - er[None, :]) * (ul.conj().T @ X @ ur)) @ ur.conj().T
    A, B = (eD, uD), (eP, uP)
    X, J, Pi = cplx(11, 6), herm(cplx(6, 6)), q(cplx(11, 6))
    s = lambda Y: mult(g, Y, A, B)
    sp = lambda Y: mult(g, Y, B, B)
    d1 = lambda v: (D @ v - v @ Dp, V.conj().T @ v + v.conj().T @ V, q(v))
    d2 = lambda X, J, Pi: (V.conj().T @ X - X.conj().T @ V - (Dp @ J - J @ Dp),
                           q(X) - D @ Pi + Pi @ Dp)
    x1, x2, x3 = d1(s(X))
    c1, c2 = d2(X, J, Pi)
    T = V.conj().T @ s(X) - sp(V.conj().T @ X)
    errs = [np.abs(x1 - (X - mult(eta, X, A, B))).max(),
            np.abs(x2 - sp(c1) - (J - mult(eta, J, B, B)) - T - T.conj().T).max(),
            np.abs(x3 - s(c2) - (Pi - mult(eta, Pi, A, B))).max()]
    E = D @ V - V @ Dp
    errs.append(np.abs(V - s(E) - mult(eta, V, A, B)).max())
    print("homotopy identities, max error", max(errs), " |T| =", np.abs(T).max(), "with |E| =", np.abs(E).max())


if __name__ == "__main__":
    check_homotopy()
    check_q0()
    check_expansions()
    check_mass_coefficient()
    check_general_word()
    print("vacuum response")
    check_extensive()
    check_overlap()
