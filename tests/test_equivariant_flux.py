"""Finite checks for twisted (non-central flux) punctures on Rep(G) rings (W61).

Conventions follow W59: ordered exterior identification of Y^{(x)n} with
Lambda^*(C^n (x) V), sites in order, flavours in order within a site,
Jordan-Wigner creation operators.  A puncture (g, pi) is Ind_C^G pi with
fibres a_k (k conjugate to g) and half-braiding e_B(v (x) b) = k b (x) v for
v in a_k.  The A1 operator L_Y is computed literally from R_Y, e and ev.
"""

import cmath
import itertools
import math
import unittest

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None

TOL = 1e-9


# ---------------------------------------------------------------- groups

def closure(gens):
    elems = [np.eye(2, dtype=complex)]
    frontier = list(elems)
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = g @ x
                if not any(np.allclose(y, e) for e in elems):
                    elems.append(y)
                    new.append(y)
        frontier = new
    return elems


def group(name):
    if name == "D8":
        gens = [np.array([[0, -1], [1, 0]], dtype=complex),
                np.array([[1, 0], [0, -1]], dtype=complex)]
    elif name == "Q8":
        gens = [np.array([[1j, 0], [0, -1j]]),
                np.array([[0, 1], [-1, 0]], dtype=complex)]
    else:
        raise ValueError(name)
    elems = closure(gens)
    assert len(elems) == 8
    return elems


def find(elems, x):
    for i, e in enumerate(elems):
        if np.allclose(e, x):
            return i
    raise KeyError


def mult_table(elems):
    return [[find(elems, a @ b) for b in elems] for a in elems]


def inverse(elems, i):
    return find(elems, np.linalg.inv(elems[i]))


def centraliser(elems, gi):
    g = elems[gi]
    return [i for i, c in enumerate(elems) if np.allclose(c @ g, g @ c)]


def conj_class(elems, gi):
    g = elems[gi]
    out = []
    for t in elems:
        k = find(elems, t @ g @ np.linalg.inv(t))
        if k not in out:
            out.append(k)
    return out


def irreps(elems, sub):
    """Irreps of the subgroup `sub` (list of indices) as dicts i -> matrix.

    One-dimensional characters by brute force over fourth roots of unity,
    plus the defining two-dimensional representation when sub is the whole
    group (D8 and Q8 each have exactly one 2-dim irrep, the defining one).
    """
    table = mult_table(elems)
    roots = [1, 1j, -1, -1j]
    chars = []
    assert sub[0] == 0  # identity
    for values in itertools.product(roots, repeat=len(sub) - 1):
        chi = dict(zip(sub, (1,) + values))
        ok = all(abs(chi[table[x][y]] - chi[x] * chi[y]) < 1e-12
                 for x in sub for y in sub)
        if ok:
            chars.append({i: np.array([[chi[i]]]) for i in sub})
    reps = chars
    if len(sub) == len(elems):
        reps = reps + [{i: elems[i] for i in sub}]
    assert sum(r[sub[0]].shape[0] ** 2 for r in reps) == len(sub)
    return reps


def punctures(elems):
    """All simple objects (g, pi) of Z(Rep G), one g per class."""
    seen = set()
    out = []
    for gi in range(len(elems)):
        cls = tuple(sorted(conj_class(elems, gi)))
        if cls in seen:
            continue
        seen.add(cls)
        cent = centraliser(elems, gi)
        for pi in irreps(elems, cent):
            out.append((gi, cent, pi))
    return out


# ---------------------------------------------------------------- Fock

def jw_ops(modes):
    a = np.array([[0.0, 1.0], [0.0, 0.0]])
    zsign = np.diag([1.0, -1.0])
    ops = []
    for k in range(modes):
        op = np.array([[1.0]])
        for f in [zsign] * k + [a] + [np.eye(2)] * (modes - k - 1):
            op = np.kron(op, f)
        ops.append(op.astype(complex))
    return ops


def occupations(modes):
    return list(itertools.product((0, 1), repeat=modes))


def index(occ):
    return int("".join(map(str, occ)), 2) if occ else 0


def second_quantised(ops, one_body):
    modes = len(ops)
    dim = 2 ** modes
    gamma = np.zeros((dim, dim), dtype=complex)
    for occ in occupations(modes):
        v = np.zeros(dim, dtype=complex)
        v[0] = 1.0
        for k in reversed(range(modes)):
            if occ[k]:
                v = sum(one_body[j, k] * ops[j].conj().T for j in range(modes)) @ v
        gamma[:, index(occ)] = v
    return gamma


def wedge_change(ops):
    """Columns: ordered wedge of each occupation word in the JW basis."""
    modes = len(ops)
    cols = []
    for occ in occupations(modes):
        v = np.zeros(2 ** modes, dtype=complex)
        v[0] = 1.0
        for k in reversed(range(modes)):
            if occ[k]:
                v = ops[k].conj().T @ v
        cols.append(v)
    return np.column_stack(cols)


def seam_shift(n, S):
    """u_S: e_j (x) v -> e_{j+1} (x) v, and e_{n-1} (x) v -> e_0 (x) S v."""
    d = S.shape[0]
    u = np.zeros((n * d, n * d), dtype=complex)
    for j in range(n - 1):
        u[(j + 1) * d:(j + 2) * d, j * d:(j + 1) * d] = np.eye(d)
    u[0:d, (n - 1) * d:n * d] = S
    return u


# ---------------------------------------------------------------- A1

def induced(elems, gi, cent, pi):
    """Ind_C^G pi with fibre projectors; returns rho_a, fibre list, iota_g."""
    table = mult_table(elems)
    reps = []  # coset representatives t with t g t^{-1} distinct
    for t in range(len(elems)):
        if not any(find(elems, np.linalg.inv(elems[s]) @ elems[t]) in cent
                   for s in reps):
            reps.append(t)
    m = pi[cent[0]].shape[0]
    dim = len(reps) * m
    rho = []
    for h in range(len(elems)):
        mat = np.zeros((dim, dim), dtype=complex)
        for i, t in enumerate(reps):
            ht = table[h][t]
            for jj, s in enumerate(reps):
                c = find(elems, np.linalg.inv(elems[s]) @ elems[ht])
                if c in cent:
                    mat[jj * m:(jj + 1) * m, i * m:(i + 1) * m] = pi[c]
                    break
        rho.append(mat)
    fibres = []
    for i, t in enumerate(reps):
        k = find(elems, elems[t] @ elems[gi] @ np.linalg.inv(elems[t]))
        proj = np.zeros((dim, dim))
        proj[i * m:(i + 1) * m, i * m:(i + 1) * m] = np.eye(m)
        fibres.append((k, proj))
    iota = np.zeros((dim, m))
    i0 = [i for i, t in enumerate(reps)
          if find(elems, elems[t] @ elems[gi] @ np.linalg.inv(elems[t])) == gi][0]
    iota[i0 * m:(i0 + 1) * m, :] = np.eye(m)
    return rho, fibres, iota


def equivariant_basis(rho_w, rho_a):
    dw, da = rho_w[0].shape[0], rho_a[0].shape[0]
    M = sum(np.kron(w, a.conj()) for w, a in zip(rho_w, rho_a)) / len(rho_w)
    vals, vecs = np.linalg.eigh((M + M.conj().T) / 2)
    return [vecs[:, i].reshape(dw, da) for i in range(len(vals)) if vals[i] > 0.5]


def literal_L(f, rho_y, fibres, dy):
    """A1: L_Y f = (g_f e_{Ybar} (x) 1_Y)(1_a (x) R_Y), R_Y = sum ebar_m (x) e_m."""
    dw, da = f.shape
    dv = dw // dy
    out = np.zeros((dw, da), dtype=complex)
    for alpha in range(da):
        for k, proj in fibres:
            w = proj[:, alpha]
            if not w.any():
                continue
            F = (f @ w).reshape(dy, dv)          # f(w) = sum_y e_y (x) F[y]
            ybar = rho_y[k].conj()               # Ybar action of k
            for m in range(dy):
                xbar = ybar[:, m]                # k . ebar_m
                vec_v = xbar @ F                 # ev(xbar (x) e_y) = xbar_y
                out[:, alpha] += np.kron(vec_v, np.eye(dy)[m])
    return out


# ---------------------------------------------------------------- modes

def alphas(S):
    """alpha_j in (-1/2, 1/2] with exp(2 pi i alpha) = -(eigenvalue of S)."""
    out = []
    for lam in np.linalg.eigvals(S):
        a = cmath.phase(-lam) / (2 * math.pi)
        if a <= -0.5 + 1e-12:
            a += 1.0
        out.append(a)
    return sorted(out)


def joint_modes(S, Vc):
    """Joint eigenpairs (alpha, mu) of commuting unitaries S and V(c)."""
    vals, vecs = np.linalg.eig(S)
    pairs = []
    done = np.zeros(len(vals), bool)
    for i in range(len(vals)):
        if done[i]:
            continue
        same = [j for j in range(len(vals)) if abs(vals[j] - vals[i]) < 1e-8]
        for j in same:
            done[j] = True
        Q, _ = np.linalg.qr(vecs[:, same])
        mus = np.linalg.eigvals(Q.conj().T @ Vc @ Q)
        a = alphas(np.array([[vals[i]]]))[0]
        pairs += [(a, mu) for mu in mus]
    return pairs


def seam(elems, gi, pi, cent):
    """S = (-1)^{a+1} V(g) with pi(z) = (-1)^a, z = -1."""
    zi = find(elems, -np.eye(2))
    a = 0 if abs(pi[zi][0, 0] - 1) < 1e-9 else 1
    return (-1) ** (a + 1) * elems[gi], a


def sector_spectrum(elems, gi, cent, pi, n):
    """Scaled energies K = n/(4pi)(H - E_n) on Hom_C(pi, F_n), with multiplicity."""
    S, _ = seam(elems, gi, pi, cent)
    dpi = pi[cent[0]].shape[0]
    e_n = -2 * 2 / math.sin(math.pi / n)
    acc = {}
    for c in cent:
        pairs = joint_modes(S, elems[c])
        energies, mus = [], []
        for a, mu in pairs:
            for m in range(n):
                k = 2 * math.pi * (m + 0.5 + a) / n
                energies.append(-2 * math.cos(k))
                mus.append(mu)
        energies = np.array(energies)
        mus = np.array(mus)
        M = len(energies)
        masks = np.arange(2 ** M)
        bits = ((masks[:, None] >> np.arange(M)) & 1).astype(bool)
        en = bits @ energies
        ph = np.prod(np.where(bits, mus[None, :], 1.0), axis=1)
        key = np.round(n / (4 * math.pi) * (en - e_n), 8)
        weight = np.conj(np.trace(pi[c])) / len(cent)
        keys, which = np.unique(key, return_inverse=True)
        weights = (np.bincount(which, weights=ph.real)
                   + 1j * np.bincount(which, weights=ph.imag))
        for kk, p in zip(keys, weights):
            acc[kk] = acc.get(kk, 0) + weight * p
    out = {k: v for k, v in acc.items() if abs(v) > 1e-6}
    for k, v in out.items():
        assert abs(v.imag) < 1e-6 and abs(v.real - round(v.real)) < 1e-6, (k, v)
    return {k: int(round(v.real)) for k, v in out.items()}, dpi


def finite_character(elems, gi, cent, pi, n, beta, l):
    """Tr over Hom_C(pi, F_n) of exp(-beta K_n) U^l, by the determinant formula."""
    S, _ = seam(elems, gi, pi, cent)
    e_n = -4 / math.sin(math.pi / n)
    total = 0
    for c in cent:
        # Pull the large Boltzmann prefactors from filled modes only.
        # A zero-mode factor can vanish, so never take its logarithm.
        exponent = beta * n / (4 * math.pi) * e_n
        product_value = 1 + 0j
        for a, mu in joint_modes(S, elems[c]):
            momenta = (2 * math.pi / n) * (np.arange(n) + 0.5 + a)
            log_boltzmann = (beta * n / (2 * math.pi)) * np.cos(momenta)
            phases = mu * np.exp(1j * l * momenta)
            occupied = log_boltzmann > 0
            exponent += log_boltzmann[occupied].sum()
            product_value *= np.prod(phases[occupied] + np.exp(-log_boltzmann[occupied]))
            product_value *= np.prod(1 + phases[~occupied] * np.exp(log_boltzmann[~occupied]))
        total += np.conj(np.trace(pi[c])) * math.exp(exponent) * product_value
    return total / len(cent)


def limit_character(elems, gi, cent, pi, beta, phi, cutoff=200):
    S, _ = seam(elems, gi, pi, cent)
    wr, wl = -beta + 1j * phi, -beta - 1j * phi   # q_R = e^{wr}, q_L = e^{wl}
    total = 0
    for c in cent:
        z = 1 + 0j
        for a, mu in joint_modes(S, elems[c]):
            z *= math.exp(-beta * a * a)
            for r0, sgn in ((0.5 + a, 1), (0.5 - a, -1)):
                for j in range(cutoff):
                    r = r0 + j
                    z *= (1 + mu ** sgn * cmath.exp(wr * r)) * (1 + mu ** (-sgn) * cmath.exp(wl * r))
        total += np.conj(np.trace(pi[c])) * z
    return total / len(cent)


# ---------------------------------------------------------------- tests

@unittest.skipIf(np is None, "NumPy unavailable")
class LiteralSeam(unittest.TestCase):
    """A1 contraction on the g-fibre equals Gamma(u_S)^{-1}, S=(-1)^{a+1}V(g)."""

    def check(self, name, n):
        elems = group(name)
        d = 2
        site_ops = jw_ops(d)
        site_change = wedge_change(site_ops)
        rho_y = [site_change.conj().T @ second_quantised(site_ops, g) @ site_change
                 for g in elems]
        rho_w = []
        for h in range(len(elems)):
            m = np.array([[1.0 + 0j]])
            for _ in range(n):
                m = np.kron(m, rho_y[h])
            rho_w.append(m)
        ops = jw_ops(n * d)
        change = wedge_change(ops)
        count = 0
        for gi, cent, pi in punctures(elems):
            rho_a, fibres, iota = induced(elems, gi, cent, pi)
            basis = equivariant_basis(rho_w, rho_a)
            S, a = seam(elems, gi, pi, cent)
            gam = second_quantised(ops, seam_shift(n, S))
            theta = pi[gi]  # scalar matrix
            self.assertLess(np.abs(theta - theta[0, 0] * np.eye(len(theta))).max(), TOL)
            for f in basis:
                L = literal_L(f, rho_y, fibres, 4)
                lhs = change @ L @ iota
                rhs = np.linalg.inv(gam) @ change @ f @ iota
                self.assertLess(np.abs(lhs - rhs).max(), TOL)
                # Full turn: L^n f = f theta^{-1} on the g-fibre.
                Ln = f
                for _ in range(n):
                    Ln = literal_L(Ln, rho_y, fibres, 4)
                self.assertLess(np.abs(Ln @ iota - f @ iota / theta[0, 0]).max(), TOL)
                count += 1
        self.assertGreater(count, 0)

    def test_d8(self):
        self.check("D8", 2)
        self.check("D8", 3)

    def test_q8(self):
        self.check("Q8", 2)
        self.check("Q8", 3)

    def test_wrong_sign_fails_for_noncentral_flux(self):
        # The inverse convention (g^{-1} on the moved cell) is detected.
        elems = group("D8")
        n, d = 3, 2
        r = find(elems, np.array([[0, -1], [1, 0]]))
        S = elems[r]
        ops = jw_ops(n * d)
        g1 = second_quantised(ops, seam_shift(n, S))
        g2 = second_quantised(ops, seam_shift(n, np.linalg.inv(S)))
        self.assertGreater(np.abs(g1 - g2).max(), 0.5)


@unittest.skipIf(np is None, "NumPy unavailable")
class Spectra(unittest.TestCase):

    def test_positivity_and_lowest_levels_n8(self):
        n = 8
        for name in ("D8", "Q8"):
            elems = group(name)
            totals = {}
            for gi, cent, pi in punctures(elems):
                spec, dpi = sector_spectrum(elems, gi, cent, pi, n)
                totals[gi] = totals.get(gi, 0) + dpi * sum(spec.values())
                self.assertGreaterEqual(min(spec), -1e-8)
                S, _ = seam(elems, gi, pi, cent)
                sea = sum(n / (4 * math.pi) * 2 * (1 - math.cos(2 * math.pi * a / n))
                          / math.sin(math.pi / n) for a in alphas(S))
                self.assertGreaterEqual(min(spec), sea - 1e-8)
            # The centraliser blocks exhaust the Fock space of each flux.
            for gi, tot in totals.items():
                self.assertEqual(tot, 2 ** (2 * n))

    def test_reflection_minimum_depends_on_reflection_sign(self):
        elems = group("D8")
        r = find(elems, np.diag([1, -1]))
        cent = centraliser(elems, r)
        n = 8
        cost = n / math.pi * math.sin(math.pi / (2*n))**2 / math.sin(math.pi / n)
        ns = n / (2*math.pi) * math.sin(math.pi/n)
        found = set()
        for pi in irreps(elems, cent):
            _, parity = seam(elems, r, pi, cent)
            negative = pi[r][0, 0].real < 0
            found.add((parity, negative))
            spectrum, _ = sector_spectrum(elems, r, cent, pi, n)
            self.assertAlmostEqual(min(spectrum), cost + negative * ns, places=7)
            self.assertEqual(spectrum[min(spectrum)], 8 if negative else 2)
        self.assertEqual(len(found), 4)

    def test_sea_cost_scales_to_alpha_squared(self):
        for a in (0.25, 0.5, -0.25, 1 / 3):
            for n in (64, 1024, 16384):
                cost = n / (4 * math.pi) * 2 * (1 - math.cos(2 * math.pi * a / n)) / math.sin(math.pi / n)
                self.assertLessEqual(a * a * (2 / math.pi) ** 2 - 1e-12, cost)
            self.assertAlmostEqual(cost, a * a, places=6)

    def test_characters_converge(self):
        # Relative error decays like n^{-2}; at n=2048 it is below 1e-4.
        for name in ("D8", "Q8"):
            elems = group(name)
            for gi, cent, pi in punctures(elems):
                n = 2048
                for beta, l in ((1.0, 0), (1.0, n // 8)):
                    fin = finite_character(elems, gi, cent, pi, n, beta, l)
                    lim = limit_character(elems, gi, cent, pi, beta, 2 * math.pi * l / n)
                    self.assertLess(abs(fin - lim), 2e-4 * abs(lim))

    def test_full_turn_is_the_twist(self):
        # Finite: Tr(e^{-bK} U^n) = theta Tr(e^{-bK}).  Limit: phi -> phi + 2 pi.
        for name in ("D8", "Q8"):
            elems = group(name)
            for gi, cent, pi in punctures(elems):
                theta = pi[gi][0, 0]
                n = 16
                a0 = finite_character(elems, gi, cent, pi, n, 0.5, 0)
                an = finite_character(elems, gi, cent, pi, n, 0.5, n)
                self.assertLess(abs(an - theta * a0), 1e-8 * abs(a0))
                b0 = limit_character(elems, gi, cent, pi, 0.8, 0.3, cutoff=80)
                b1 = limit_character(elems, gi, cent, pi, 0.8, 0.3 + 2 * math.pi, cutoff=80)
                self.assertLess(abs(b1 - theta * b0), 1e-8 * abs(b0))

    def test_spectral_coincidences(self):
        # Number of distinct limit characters among the 22 punctures.
        points = [(0.9, 0.3), (1.3, 1.1), (0.6, 2.0)]
        expected = {"D8": (13, 11), "Q8": (10, 8)}
        for name, (labelled, heat) in expected.items():
            elems = group(name)
            lab, unl = [], []
            for gi, cent, pi in punctures(elems):
                lab.append([limit_character(elems, gi, cent, pi, b, p, 80) for b, p in points])
                unl.append([limit_character(elems, gi, cent, pi, b, 0.0, 80) for b, _ in points])

            def classes(rows):
                reps = []
                for r in rows:
                    if not any(np.allclose(r, q, rtol=1e-10, atol=0) for q in reps):
                        reps.append(r)
                return len(reps)
            self.assertEqual(len(lab), 22)
            self.assertEqual(classes(lab), labelled)
            self.assertEqual(classes(unl), heat)

@unittest.skipIf(np is None, "NumPy unavailable")
class FluxChartChecks(unittest.TestCase):
    def test_exact_orbital_sea_at_negative_exponent(self):
        from scripts import variable_bank as bank

        def sea(n, shift):
            levels = np.arange(-n//4, n//4) + 0.5 + shift
            return np.exp(-2j*np.pi*np.outer(np.arange(n), levels)/n) / np.sqrt(n)

        for shift in (-0.25, 0., 0.25, 0.5):
            n, m = 12, 24
            coarse, filled, _ = bank.layout(n, m)
            inserted = np.zeros((m, m//2), complex)
            inserted[coarse, :n//2] = sea(n, shift)
            inserted[filled, n//2:] = np.eye(len(filled))
            twist = (0.5 - shift) % 1 or 1.0
            out = bank.ring_operator(n, m, twist, balanced=True) @ inserted
            ref = sea(m, shift)
            np.testing.assert_allclose(out @ out.conj().T, ref @ ref.conj().T, atol=1e-12)

    def test_an_empty_and_a_filled_packet_read_the_seam(self):
        # The idealised packet compression before the group average in W63.
        f0, f1, h0, h1 = jw_ops(4)
        f, h = (f0, f1), (h0, h1)
        empty = np.eye(16)[:, 0]
        ready = h0.T @ h1.T @ empty
        for group_name in ("D8", "Q8"):
            for V in group(group_name):
                wrapped = sum(V[i, j] * (f[i].T @ h[j])
                              for i in range(2) for j in range(2))
                np.testing.assert_allclose(wrapped @ empty, 0, atol=1e-12)
                for i, j in itertools.product(range(2), repeat=2):
                    readout = h[j].T @ f[i] @ wrapped
                    np.testing.assert_allclose(readout @ ready, V[i, j] * ready, atol=1e-12)
                    np.testing.assert_allclose(readout.conj().T @ ready,
                                               V[i, j].conj() * ready, atol=1e-12)


if __name__ == "__main__":
    unittest.main()
