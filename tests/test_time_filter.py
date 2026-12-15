"""Diagnostics for research/time-filter.md (R22). Sanity checks only, not proofs.

Temperley-Lieb ring at d=2 in the Heisenberg representation, L=8 strands.
"""
import math
import unittest

try:
    import numpy as np
except ImportError:
    np = None

L = 8
DIM = 2 ** L


def _bond(i):
    """U_i = 2 * singlet projector on qubits i, i+1 (cyclic)."""
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]])
    sz = np.diag([1.0, -1.0]).astype(complex)
    def op(a, site):
        mats = [np.eye(2)] * L
        mats[site] = a
        out = mats[0]
        for m in mats[1:]:
            out = np.kron(out, m)
        return out
    j = (i + 1) % L
    sdots = sum(op(a, i) @ op(a, j) for a in (sx, sy, sz))
    return 0.5 * (np.eye(DIM) - sdots)  # 2 * (1 - s.s)/4 = singlet projector times 2


def kernel(K, n=401):
    """Real C_c^infty kernel on [-1,1] with int=1 and moments 1..K-1 zero."""
    t = np.linspace(-1, 1, n)
    b = np.zeros_like(t)
    inside = np.abs(t) < 1
    b[inside] = np.exp(-1 / (1 - t[inside] ** 2))
    dt = t[1] - t[0]
    G = np.array([[np.sum(b * t ** (p + q)) * dt for q in range(K)] for p in range(K)])
    rhs = np.zeros(K)
    rhs[0] = 1.0
    c = np.linalg.solve(G, rhs)
    phi = b * sum(c[q] * t ** q for q in range(K))
    return t, phi, dt


def phihat(t, phi, dt, x):
    x = np.asarray(x, dtype=float)
    return (np.exp(1j * np.multiply.outer(x, t)) * phi).sum(-1) * dt


def multipliers(t, phi, dt, r, lam):
    """Matrices phihat(r w) and (phihat(r w)-1)/(i w) for w = lam_a - lam_b."""
    w = np.subtract.outer(lam, lam)
    flat = np.unique(np.round(w, 12))
    vals = phihat(t, phi, dt, r * flat)
    idx = np.searchsorted(flat, np.round(w, 12))
    ph = vals[idx]
    m1 = np.sum(t * phi) * dt * r  # at w=0: int Phi_r = int t phi_r
    safe = np.where(np.abs(w) > 1e-12, w, 1.0)
    Phi = np.where(np.abs(w) > 1e-12, (ph - 1) / (1j * safe), m1)
    return ph, Phi


def average(X, H, mult):
    lam, V = np.linalg.eigh(H)
    return V @ (mult(lam) * (V.conj().T @ X @ V)) @ V.conj().T


@unittest.skipIf(np is None, "NumPy is optional")
class TimeFilterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.u = [-_bond(i) for i in range(L)]
        cls.S = sum(cls.u)
        cls.J = [1j * (a @ b - b @ a)
                 for a, b in zip(cls.u, cls.u[1:] + cls.u[:1])]

    def test_continuity_equation(self):
        S, u, J = self.S, self.u, self.J
        for j in range(L):
            lhs = 1j * (S @ u[j] - u[j] @ S)
            self.assertLess(np.abs(lhs - (J[j - 1] - J[j])).max(), 1e-12)

    def test_divergence_form_and_truncation(self):
        t, phi, dt = kernel(1)
        r = 1.0
        S, u, J = self.S, self.u, self.J
        exact = [average(u[j], S, lambda lam: multipliers(t, phi, dt, r, lam)[0]) for j in range(L)]
        Kfull = [average(J[j], S, lambda lam: multipliers(t, phi, dt, r, lam)[1]) for j in range(L)]
        for j in range(L):
            div = u[j] + Kfull[j - 1] - Kfull[j]
            self.assertLess(np.abs(div - exact[j]).max(), 1e-9)
        errs = []
        for ell in (0, 1, 2):
            Khat = []
            for j in range(L):
                bonds = [(j + k) % L for k in range(-ell, 2 + ell)]
                SL = sum(u[b] for b in bonds)
                Khat.append(average(J[j], SL, lambda lam: multipliers(t, phi, dt, r, lam)[1]))
            hhat = [u[j] + Khat[j - 1] - Khat[j] for j in range(L)]
            self.assertLess(np.abs(sum(hhat) - S).max(), 1e-10)  # exact sum
            errs.append(max(np.linalg.norm(hhat[j] - exact[j], 2) for j in range(L)))
        self.assertTrue(errs[0] > errs[1] > errs[2], errs)

    def test_pitch_two_current(self):
        # Five taps span three cells. Two-cell jumps enter both currents.
        u = self.u
        h = [sum(w * u[(2*j+i) % L] for i, w in enumerate((1, 4, 6, 4, 1))) / 8
             for j in range(L // 2)]
        self.assertLess(np.max(np.abs(sum(h) - self.S)), 1e-12)
        # Work at pitch two with a three-bond hull to avoid the antipodal
        # ambiguity of the five-bond hull on this particular eight-site ring.
        h = [0.5 * (u[2*j] + 2*u[2*j+1] + u[(2*j+2) % L]) for j in range(L // 2)]
        J = [1j * (a @ b - b @ a) for a, b in zip(h, h[1:] + h[:1])]
        for j, a in enumerate(h):
            lhs = 1j * (self.S @ a - a @ self.S)
            self.assertLess(np.max(np.abs(lhs - J[j-1] + J[j])), 1e-12)

    def test_compressed_moment_bound(self):
        S, u = self.S, self.u
        lam, V = np.linalg.eigh(S)
        k = int(np.searchsorted(lam, lam[0] + 3.0, side="right"))  # spectral window
        P = V[:, :k] @ V[:, :k].conj().T
        width = lam[k - 1] - lam[0]
        self.assertGreater(k, 1)
        z = np.exp(2j * np.pi / L)
        E1 = sum(z ** j * u[j] for j in range(L))
        Y = P @ E1 @ P
        for K, r in ((1, 0.3), (3, 0.3)):
            t, phi, dt = kernel(K)
            Et = average(E1, S, lambda l: multipliers(t, phi, dt, r, l)[0])
            err = np.linalg.norm(P @ (Et - E1) @ P, 2)
            muK = np.sum(np.abs(t) ** K * np.abs(phi)) * dt
            bound = muK / math.factorial(K) * (2 * r * width) ** K * np.linalg.norm(Y, 2)
            self.assertLessEqual(err, bound + 1e-10)


if __name__ == "__main__":
    unittest.main()
