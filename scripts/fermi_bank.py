"""Reference one-body symbols of the Fermi-sea banks W19 and W22 (a checking tool).

Implements the exact fibre symbols of research/fermi-bank.md (W19) and
research/fermi-routing.md (W22), the dense antiperiodic ring operators they define for
small n, and the site-basis bookkeeping needed to test them: Fermi seas, filled versus
physical detail slots, transport of orbital sets, rescaled energies, shifts and wedge signs.
It is a checking tool, not a proof and not a fit.  The two symbols differ only in the
cutoff g and in the routing of the frames:

  W19  cutoff g = s((theta - theta0)/(2 pi - 2 theta0)), theta0 in (0, pi); Q = Delta H Z m Z' on
       the pairs (r, r+4).  Every coarse mode is dilated about one of 0, +-pi/2, pi.
  W22  cutoff g = s((theta - 3 pi/2)/(pi/4)); Q = B S with B a frame permutation and S the
       cycle m12 m23 on the occupied triple T1 and the vacant triple T2.  Every coarse mode
       lands within 5 pi/16 of a Fermi point.

Conventions (W19 section 1, W22 section 1, W21 section 1).
  Ring.      Functions u(y + n) = -u(y); (h_n u)(y) = -u(y+1) - u(y-1); 4 | n.  Dense
             matrices use the window y = 0..n-1, so the wrap entries of h_n and of the shift
             carry the sign -1.  Plane waves psi_kappa(y) = n^(-1/2) exp(i kappa y) with
             kappa in (2 pi/n)(Z + 1/2) and energy -2 cos kappa.  The sea S_n holds cos > 0.
  Slots.     Cells of 8 fine sites; slots 0..3 are c-slots, 4..7 detail slots.  P sends
             coarse site 4X + r to fine site 8X + r.  C_det is the cellwise unitary of the
             detail slots with columns d_1, d_-1, d_3, d_-3, so physical slots 4, 5 become the
             FILLED pair d_1, d_-1 only after C_det.  Leaving C_det out is a deliberate negative.
  Fibres.    u^(theta)_rho = sum_X exp(-i theta X) u(8X + rho), theta in (2 pi/L)(m + 1/2),
             m = 0..L-1.  The ring kernel is A(X, Y) = (1/L) sum_theta exp(i theta (X - Y)) A^(theta),
             equivalently sum_j (-1)^j a(X - Y + jL) by Poisson summation.  The fibre of a shift
             by one cell is exp(-i theta).  Theta never contains 0, where the seas exchange a line.
  Frames.    phi_a = (1/2)(exp(i k_a r)) on c-slots, k_a = (theta + 2 pi a)/4; psi_b =
             8^(-1/2)(exp(i kappa_b rho)), kappa_b = (theta + 2 pi b)/8; d_beta = (1/2)(exp(i pi beta r/4))
             on d-slots, beta odd.  phi_a(theta + 2 pi) = phi_(a+1)(theta), likewise psi_b.
  Time.      K_n = n/(4 pi) (H_n - E_n) >= 0 with H_n = dGamma(h_n), E_n = -2/sin(pi/n).  The
             Fermi velocity is 2 sites per lattice time tau, so exp(-i t K_n) = exp(-i tau (H_n - E_n))
             with tau = n t/(4 pi): t is the angle swept by a unit-speed signal on a circle of
             circumference 2 pi.  A mode at distance d from a Fermi point costs (n/2 pi) sin d.
  Shift.     (T_r u)(y) = u(y - r) has phase i^(-eps r) exp(-2 pi i j r/n) at kappa = eps pi/2 + 2 pi j/n.
             For 4 | r it fixes the sea with determinant 1, and r ~ n phi/(2 pi) is the rotation by
             the angle phi of research/fermi-limit.md (W25).  Under exp(-i t K_n) the branch eps = +1 moves right.
  Phase.     Low modes are mapped with coefficient exactly 1 (no phase).  The vacuum phase c in
             V Omega_N = c Omega_M is reported for ordered columns: the sea of the coarse ring and
             of the fine ring by increasing kappa, then the filled details cell by cell as
             d_1, d_-1.  Rephasing Omega_(j+1) := V_j Omega_j is the tower convention of W22.
  Signs.     A wedge amplitude is the determinant of the rows of the orbital matrix at a sorted
             set of sites; the filled pair on adjacent slots (8X+4, 8X+5) has even parity and
             inserts with sign +1.

Floating point.  Every check is a computed defect compared with an absolute tolerance, so it
can only fail to detect a defect below that tolerance and never shows an identity to be exact.
"Single plane wave" means the other coefficients are below `tol`; the cutoffs g are flat to all
orders but not identically small at the sample points.  Finite sizes, finite grids and finite
towers test the statements on the cases run and prove nothing for other n, L or theta0.  Smoothness
of the periodic extension is tested only through germs agreeing on a finite window.

NumPy is imported lazily; the cutoffs, arc bookkeeping and mode energies need only the stdlib.
"""
from __future__ import annotations

import math
from math import pi

__all__ = [
    "BankError", "THETA0_W19", "smooth_step", "cutoff_w19", "cutoff_w22", "wrap_angle",
    "fermi_distance", "arc_label", "routed_momentum", "mode_energy", "word_energy",
    "lattice_time", "phi_frame", "psi_frame", "detail_frame", "symbol_w19", "symbol_w22",
    "theta_hat_w19", "image_modes", "determinant_winding", "ring_operator",
    "ring_operator_poisson", "ring_shift", "cell_shift", "hopping_matrix", "plane_wave", "fermi_sea",
    "sea_energy", "sea_orbitals", "label_orbitals", "embedding", "detail_unitary",
    "detail_change", "transport", "vacuum_phase", "rescaled_energy", "projector_distance",
    "unitarity_defect", "tower", "wedge_amplitude", "insertion_sign",
]

THETA0_W19 = 0.6  # the cutoff used in the W19 diagnostics; any value in (0, pi) is admissible


class BankError(ValueError):
    """Input violates a stated hypothesis."""


def _np():
    try:
        import numpy
    except ImportError as exc:  # pragma: no cover - exercised only without NumPy
        raise ImportError("this routine needs NumPy; the cutoffs and mode energies do not") from exc
    return numpy


# ------------------------------------------------------------ guards

def _real(x, name):
    try:
        x = float(x)
    except (TypeError, ValueError):
        raise BankError(f"{name} must be a real number, got {x!r}") from None
    if not math.isfinite(x):
        raise BankError(f"{name} must be finite")
    return x


def _int(x, name, lo=None):
    try:
        ok = not isinstance(x, (bool, str)) and int(x) == x
    except (TypeError, ValueError, OverflowError):
        ok = False
    if not ok:
        raise BankError(f"{name} must be an integer, got {x!r}")
    x = int(x)
    if lo is not None and x < lo:
        raise BankError(f"{name} must be at least {lo}, got {x}")
    return x


def _ring_size(n, name="n"):
    n = _int(n, name, 4)
    if n % 4:
        raise BankError(f"{name} must be divisible by 4 (the sea is then unique), got {n}")
    return n


def _theta0(theta0):
    theta0 = _real(theta0, "theta0")
    if not 0.0 < theta0 < pi:
        raise BankError(f"theta0 must lie in (0, pi), got {theta0}")
    return theta0


# ------------------------------------------------- cutoffs and angles (stdlib)

def smooth_step(x):
    """s(x) = e^(-1/x)/(e^(-1/x) + e^(-1/(1-x))) on (0,1), 0 below, 1 above; flat to all orders.

    >>> smooth_step(0.5), smooth_step(-1.0), smooth_step(2.0)
    (0.5, 0.0, 1.0)
    """
    x = _real(x, "x")
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    a, b = math.exp(-1.0 / x), math.exp(-1.0 / (1.0 - x))
    return a / (a + b)


def cutoff_w19(theta, theta0=THETA0_W19):
    """W19 g: 0 for theta <= theta0, 1 for theta >= 2 pi - theta0, smooth between."""
    t0 = _theta0(theta0)
    return smooth_step((_real(theta, "theta") - t0) / (2 * pi - 2 * t0))


def cutoff_w22(theta):
    """W22 g: 0 for theta <= 3 pi/2, 1 for theta >= 7 pi/4, smooth between."""
    return smooth_step((_real(theta, "theta") - 1.5 * pi) / (0.25 * pi))


def wrap_angle(x):
    """Representative of x modulo 2 pi in (-pi, pi]."""
    y = (_real(x, "angle") + pi) % (2 * pi) - pi
    return pi if y == -pi else y


def fermi_distance(kappa):
    """d(kappa) in [0, pi/2]: distance from kappa to {+pi/2, -pi/2} modulo 2 pi, so |cos| = sin d."""
    k = wrap_angle(kappa)
    return min(abs(wrap_angle(k - pi / 2)), abs(wrap_angle(k + pi / 2)))


def arc_label(k):
    """+1 or -1 if k lies in the arc A_(+-pi/2) = +-pi/2 + (-9 pi/16, 3 pi/8), else 0 (transition).

    The arcs are disjoint and miss only [-pi/8, -pi/16] and [7 pi/8, 15 pi/16] (W22 item 2(c)).

    >>> arc_label(1.0), arc_label(-1.0), arc_label(-0.3)
    (1, -1, 0)
    """
    for s in (1, -1):
        x = wrap_angle(k - s * pi / 2)
        if -9 * pi / 16 < x < 3 * pi / 8:
            return s
    return 0


def routed_momentum(k):
    """The W22 dilation k_F + (k - k_F)/2 on the arc of k, or None in a transition interval.

    >>> import math
    >>> abs(routed_momentum(math.pi / 2 + 0.2) - (math.pi / 2 + 0.1)) < 1e-15
    True
    """
    s = arc_label(k)
    if s == 0:
        return None
    return wrap_angle(s * pi / 2 + wrap_angle(k - s * pi / 2) / 2)


def mode_energy(n, mu):
    """Rescaled energy (n/2 pi) sin(2 pi mu/n) of one excitation at label mu in 1/2 + Z>=0, W22 item 7.

    >>> abs(mode_energy(4096, 0.5) - 0.5) < 1e-6
    True
    """
    n = _ring_size(n)
    mu = _real(mu, "mu")
    if mu <= 0 or abs(2 * mu - round(2 * mu)) > 1e-12 or round(2 * mu) % 2 == 0:
        raise BankError(f"mu must be a positive half-odd integer, got {mu}")
    if 2 * pi * mu / n >= pi / 2:
        raise BankError("label outside the branch: need 2 pi mu/n < pi/2")
    return n / (2 * pi) * math.sin(2 * pi * mu / n)


def word_energy(n, mus):
    """K_n eigenvalue of a particle-hole word with labels mus: sum of mode energies."""
    return sum(mode_energy(n, m) for m in mus)


def lattice_time(n, t):
    """tau = n t/(4 pi): exp(-i t K_n) = exp(-i tau (H_n - E_n)); Fermi velocity is 2 sites per tau."""
    return _ring_size(n) * _real(t, "t") / (4 * pi)


# ------------------------------------------------------------- frames

def phi_frame(a, theta):
    """phi_a(theta) in C^8, supported on the c-slots 0..3."""
    np = _np()
    a, theta = _int(a, "a"), _real(theta, "theta")
    v = np.zeros(8, dtype=complex)
    v[:4] = 0.5 * np.exp(1j * (theta + 2 * pi * a) / 4 * np.arange(4))
    return v


def psi_frame(b, theta):
    """psi_b(theta) in C^8 (all eight slots)."""
    np = _np()
    b, theta = _int(b, "b"), _real(theta, "theta")
    return np.exp(1j * (theta + 2 * pi * b) / 8 * np.arange(8)) / math.sqrt(8)


def detail_frame(beta):
    """d_beta in C^8, supported on the detail slots 4..7; beta odd."""
    np = _np()
    beta = _int(beta, "beta")
    if beta % 2 == 0:
        raise BankError("beta must be odd")
    v = np.zeros(8, dtype=complex)
    v[4:] = 0.5 * np.exp(1j * pi * beta / 4 * np.arange(4))
    return v


# ------------------------------------------------------------- symbols

def _pauli_exp(phi, axis):
    """exp(-i phi sigma_axis) for axis in 'x', 'z'."""
    np = _np()
    sig = np.array([[0, 1], [1, 0]], dtype=complex) if axis == "x" else np.diag([1.0, -1.0]).astype(complex)
    return math.cos(phi) * np.eye(2) - 1j * math.sin(phi) * sig


def _m(g):
    """m(g) = exp(-i pi g (1 - sigma_x)/2): 1 at g=0, sigma_x at g=1, determinant exp(-i pi g)."""
    np = _np()
    e = np.exp(-1j * pi * g)
    return np.array([[1 + e, 1 - e], [1 - e, 1 + e]]) / 2


def symbol_w19(theta, theta0=THETA0_W19):
    """W19 fibre Q^(theta) = (+)_r Delta H Z_r m Z'_r on the pairs of slots (r, r+4); a unitary of C^8."""
    np = _np()
    theta, g = _real(theta, "theta"), cutoff_w19(theta, theta0)
    m = _m(g)
    delta = np.diag([1.0, np.exp(1j * theta / 2)])
    had = np.array([[1, 1], [1, -1]], dtype=complex) / math.sqrt(2)
    Q = np.zeros((8, 8), dtype=complex)
    for r in range(4):
        z = np.diag([np.exp(-1j * pi * r / 8), np.exp(1j * pi * r / 8)])
        zp = np.diag([np.exp(-1j * (theta - pi) * r / 8), np.exp(1j * (theta - pi) * r / 8)])
        Q[np.ix_([r, r + 4], [r, r + 4])] = delta @ had @ z @ m @ zp
    return Q


def theta_hat_w19(theta, theta0=THETA0_W19):
    """Hermitian logarithm of W19 item 2, Q^ = exp(i Theta^) (1_4 (x) H), as an 8 x 8 matrix."""
    np = _np()
    theta, g = _real(theta, "theta"), cutoff_w19(theta, theta0)
    alpha = theta / 4 - pi * g / 2
    out = np.zeros((8, 8), dtype=complex)
    for r in range(4):
        w = (_pauli_exp(theta / 4, "z") @ _pauli_exp(pi * r / 8, "x")
             @ _pauli_exp(-pi * g / 2, "z") @ _pauli_exp((theta - pi) * r / 8, "x"))
        c = float(np.real(np.trace(w)) / 2)
        if c <= -1 + 1e-9:
            raise BankError("principal logarithm undefined: c_r = -1")
        c = min(c, 1.0)
        f = math.acos(c) / math.sqrt(1 - c * c) if 1 - c * c > 1e-16 else 1 + (1 - c) / 3
        x = f * (w - w.conj().T) / 2j
        out[np.ix_([r, r + 4], [r, r + 4])] = alpha * np.eye(2) + x
    return out


def _frames_w22(theta):
    """Ordered frames of W22: Phi (coarse/detail inputs), Psi (fine outputs), T1 and T2 (8 x 3)."""
    np = _np()
    ph = {a: phi_frame(a, theta) for a in (0, -1, -2, 1)}
    dd = {b: detail_frame(b) for b in (1, -1, -3, 3)}
    ps = {b: psi_frame(b, theta) for b in (1, -2, -3, 2, 0, -1, -4, 3)}
    Phi = np.array([ph[0], ph[-1], ph[-2], ph[1], dd[1], dd[-1], dd[-3], dd[3]]).T
    Psi = np.array([ps[1], ps[-2], ps[-3], ps[2], ps[0], ps[-1], ps[-4], ps[3]]).T
    T1 = np.array([ph[-1], dd[1], dd[-1]]).T
    T2 = np.array([ph[1], dd[-3], dd[3]]).T
    return Phi, Psi, T1, T2


def symbol_w22(theta, swap=False, t2=True):
    """W22 fibre Q^ = B S on [0, 2 pi], B = Psi Phi^*, S = c(g) on T1 and T2 with c = m12 m23.

    m23 acts first; at g = 1 this is the cycle e1 -> e2 -> e3 -> e1.  The switches exist only
    for deliberate negatives: swap=True uses m23 m12 (the inverse cycle at g = 1), t2=False
    leaves the vacant triple T2 alone.
    """
    np = _np()
    theta = _real(theta, "theta")
    Phi, Psi, T1, T2 = _frames_w22(theta)
    m = _m(cutoff_w22(theta))
    m12 = np.eye(3, dtype=complex)
    m12[:2, :2] = m
    m23 = np.eye(3, dtype=complex)
    m23[1:, 1:] = m
    c = m23 @ m12 if swap else m12 @ m23
    S = np.eye(8, dtype=complex)
    for T in (T1, T2) if t2 else (T1,):
        S = S + T @ (c - np.eye(3)) @ T.conj().T
    return Psi @ Phi.conj().T @ S


def image_modes(symbol, k, tol=1e-12):
    """Plane-wave components (kappa, coefficient) of Q P phi_k on the fine ring, |coefficient| > tol.

    k is a coarse momentum, 4k not a multiple of 2 pi.  The coefficients are <psi_b, Q^(theta) phi>
    for theta = 4k mod 2 pi; their squares sum to one because the psi_b form a basis of C^8.
    """
    np = _np()
    k = _real(k, "k")
    theta = (4 * k) % (2 * pi)
    if min(theta, 2 * pi - theta) < 1e-9:
        raise BankError("4k is a multiple of 2 pi: not an antiperiodic momentum")
    v = np.zeros(8, dtype=complex)
    v[:4] = 0.5 * np.exp(1j * k * np.arange(4))
    w = symbol(theta) @ v
    out = []
    for b in range(-4, 4):
        coef = np.vdot(psi_frame(b, theta), w)
        if abs(coef) > tol:
            out.append((wrap_angle((theta + 2 * pi * b) / 8), complex(coef)))
    return out


def determinant_winding(symbol, points=4001):
    """(winding number, distance of the winding from an integer) of det symbol(theta), theta in [0, 2 pi]."""
    np = _np()
    points = _int(points, "points", 64)
    dets = np.array([np.linalg.det(symbol(t)) for t in np.linspace(0.0, 2 * pi, points)])
    w = (np.unwrap(np.angle(dets))[-1] - np.angle(dets[0])) / (2 * pi)
    return int(round(w)), float(abs(w - round(w)))


# ---------------------------------------------------- ring operators (dense)

def ring_operator(symbol, L, antiperiodic=True, bloch_sign=1):
    """Dense 8L x 8L operator with Bloch symbol `symbol` on the antiperiodic fine ring of L cells.

    Kernel (1/L) sum_theta exp(i s theta (X - Y)) symbol(theta) over theta = 2 pi (m + 1/2)/L.
    antiperiodic=False (theta = 2 pi m/L) and bloch_sign=-1 are deliberate negatives only.
    """
    np = _np()
    L = _int(L, "L", 1)
    if bloch_sign not in (1, -1):
        raise BankError("bloch_sign must be +1 or -1")
    Q = np.zeros((8 * L, 8 * L), dtype=complex)
    X = np.arange(L)
    for m in range(L):
        th = 2 * pi * (m + (0.5 if antiperiodic else 0.0)) / L
        A = np.asarray(symbol(th), dtype=complex)
        if A.shape != (8, 8) or not np.all(np.isfinite(A)):
            raise BankError("symbol must return a finite 8 x 8 matrix")
        Q += np.kron(np.exp(1j * bloch_sign * th * (X[:, None] - X[None, :])), A) / L
    return Q


def ring_operator_poisson(symbol, L, samples=2048):
    """The same operator from Fourier coefficients: A(X, Y) = sum_j (-1)^j a(X - Y + jL).

    a(z) is the inverse DFT of `symbol` on `samples` points of [0, 2 pi), kept for |z| < samples/2,
    so it agrees with `ring_operator` only up to the aliasing and truncation of the coefficients.
    """
    np = _np()
    L, K = _int(L, "L", 1), _int(samples, "samples", 8 * L)
    A = np.array([symbol(t) for t in 2 * pi * np.arange(K) / K])
    a = np.fft.ifft(A, axis=0)
    Q = np.zeros((8 * L, 8 * L), dtype=complex)
    for X in range(L):
        for Y in range(L):
            tot = np.zeros((8, 8), dtype=complex)
            jmax = K // (2 * L) + 1
            for j in range(-jmax, jmax + 1):
                z = X - Y + j * L
                if abs(z) < K // 2:
                    tot += (-1) ** j * a[z % K]
            Q[8 * X:8 * X + 8, 8 * Y:8 * Y + 8] = tot
    return Q


def ring_shift(n, r):
    """Antiperiodic shift (T_r u)(y) = u(y - r) on the window 0..n-1, n > 0 even, any integer r.

    A wrapped entry carries (-1) per passage through the seam, so T_r psi_kappa = exp(-i kappa r) psi_kappa.
    """
    np = _np()
    n, r = _int(n, "n", 2), _int(r, "r")
    if n % 2:
        raise BankError(f"n must be even, got {n}")
    T = np.zeros((n, n))
    for y in range(n):
        T[y, (y - r) % n] = (-1.0) ** ((y - r) // n)
    return T


def cell_shift(L):
    """Antiperiodic shift by one cell of 8 sites: ring_shift(8 L, 8)."""
    return ring_shift(8 * _int(L, "L", 1), 8)


def hopping_matrix(n):
    """h_n u(y) = -u(y+1) - u(y-1) on the window 0..n-1 of the antiperiodic ring (wrap entries +1)."""
    np = _np()
    n = _ring_size(n)
    h = np.zeros((n, n))
    for y in range(n - 1):
        h[y, y + 1] = h[y + 1, y] = -1.0
    h[n - 1, 0] = h[0, n - 1] = 1.0
    return h


def plane_wave(n, kappa):
    """n^(-1/2) exp(i kappa y), y = 0..n-1; kappa must be an antiperiodic momentum, exp(i n kappa) = -1."""
    np = _np()
    n, kappa = _ring_size(n), _real(kappa, "kappa")
    if abs(np.exp(1j * n * kappa) + 1) > 1e-8:
        raise BankError("kappa is not an antiperiodic momentum 2 pi (m + 1/2)/n")
    return np.exp(1j * kappa * np.arange(n)) / math.sqrt(n)


def _mode(n, m):
    return 2 * pi * (int(m) + 0.5) / n


def _occupied(n, m):
    return math.cos(_mode(n, m)) > 0


def fermi_sea(n):
    """n x (n/2) matrix whose columns are the occupied plane waves (cos kappa > 0) by increasing kappa."""
    np = _np()
    n = _ring_size(n)
    ms = [m for m in range(-n // 2, n // 2) if _occupied(n, m)]
    return np.array([plane_wave(n, _mode(n, m)) for m in ms]).T


def sea_energy(n):
    """E_n = -2/sin(pi/n), the energy of the sea (W21 section 1)."""
    return -2.0 / math.sin(pi / _ring_size(n))


def sea_orbitals(n, remove=(), add=()):
    """Sea S_n with the plane waves m in `remove` (occupied) taken out and those in `add` (vacant) put in.

    Modes are indexed by integers m, kappa = 2 pi (m + 1/2)/n, m in [-n/2, n/2).  Columns are ordered
    by m.
    """
    np = _np()
    n = _ring_size(n)
    remove, add = {_int(m, "m") for m in remove}, {_int(m, "m") for m in add}
    for m in remove | add:
        if not -n // 2 <= m < n // 2:
            raise BankError(f"mode index {m} outside [-n/2, n/2)")
    if any(not _occupied(n, m) for m in remove) or any(_occupied(n, m) for m in add):
        raise BankError("remove must be occupied modes and add must be vacant modes")
    ms = sorted({m for m in range(-n // 2, n // 2) if _occupied(n, m)} - remove | add)
    return np.array([plane_wave(n, _mode(n, m)) for m in ms]).T


def label_orbitals(n, label):
    """Orbitals of the particle-hole word with `label` = ((sigma, 'hole'|'particle', mu), ...) on ring n.

    The mode sits at kappa = sigma pi/2 + s 2 pi mu/n with s = -sigma for a hole and +sigma for a
    particle, so holes lie inside the sea (W22 item 6).
    """
    n = _ring_size(n)
    rem, add = [], []
    for sigma, kind, mu in label:
        if sigma not in (1, -1) or kind not in ("hole", "particle"):
            raise BankError("label entries are (+-1, 'hole' or 'particle', mu)")
        mode_energy(n, mu)  # guards mu and the branch
        s = -sigma if kind == "hole" else sigma
        m = round(sigma * n / 4 + s * mu - 0.5)
        (rem if kind == "hole" else add).append(m)
    if len(set(rem)) < len(rem) or len(set(add)) < len(add):
        raise BankError("label repeats a mode")
    return sea_orbitals(n, rem, add)


# ------------------------------------------------- slots, details, transport

def embedding(L):
    """P: C^N -> C^M, coarse site 4X + r to fine site 8X + r (N = 4L, M = 8L)."""
    np = _np()
    L = _int(L, "L", 1)
    P = np.zeros((8 * L, 4 * L))
    for X in range(L):
        for r in range(4):
            P[8 * X + r, 4 * X + r] = 1.0
    return P


def detail_unitary():
    """The 4 x 4 C_det of one cell: slot r goes to d_1, d_-1, d_3, d_-3 (as columns)."""
    np = _np()
    return np.array([detail_frame(b)[4:] for b in (1, -1, 3, -3)]).T


def detail_change(L):
    """C_det on every cell: identity on the c-slots, `detail_unitary` on the detail slots (8L x 8L)."""
    np = _np()
    L = _int(L, "L", 1)
    C = np.eye(8 * L, dtype=complex)
    for X in range(L):
        C[8 * X + 4:8 * X + 8, 8 * X + 4:8 * X + 8] = detail_unitary()
    return C


def _check_orbitals(R, name="orbitals", tol=1e-8):
    np = _np()
    R = np.asarray(R, dtype=complex)
    if R.ndim != 2 or R.shape[0] < 4 or R.shape[0] % 4 or R.shape[1] > R.shape[0]:
        raise BankError(f"{name} must be an n x p array with 4 | n and p <= n")
    if np.linalg.norm(R.conj().T @ R - np.eye(R.shape[1]), 2) > tol:
        raise BankError(f"{name} are not orthonormal")
    return R


def transport(symbol, orbitals, filled=True):
    """Image Q C_det [P orbitals | physical details e_(8X+4), e_(8X+5)] on the fine ring, M x (p + 2L).

    filled=False omits C_det, so the details stay on the physical slots: a deliberate negative.
    For one-body orbitals this is the span of the many-body vector V xi of W19 item 5 / W22 item 5.
    """
    np = _np()
    R = _check_orbitals(orbitals)
    L = R.shape[0] // 4
    det = np.zeros((8 * L, 2 * L))
    for X in range(L):
        det[8 * X + 4, 2 * X] = det[8 * X + 5, 2 * X + 1] = 1.0
    cols = np.hstack([embedding(L) @ R, det])
    Q = ring_operator(symbol, L)
    return Q @ (detail_change(L) @ cols if filled else cols)


def vacuum_phase(symbol, L):
    """c = det(S_M^* Q C_det [P S_N | D]) for ordered columns (see module docstring); |c| = 1 iff the seas match."""
    np = _np()
    R = transport(symbol, fermi_sea(4 * _int(L, "L", 1)))
    return complex(np.linalg.det(fermi_sea(8 * L).conj().T @ R))


def tower(symbol, n0, orbitals, stages):
    """[(n_j, orbitals_j)] for j = 0..stages, n_j = 2^j n0, by repeated `transport` of a word."""
    n0, stages = _ring_size(n0), _int(stages, "stages", 0)
    out = [(n0, _check_orbitals(orbitals))]
    for _ in range(stages):
        n, R = out[-1]
        out.append((2 * n, transport(symbol, R)))
    return out


# ------------------------------------------------------- site-basis diagnostics

def rescaled_energy(orbitals):
    """K = n/(4 pi) (<H> - E_n) of the Slater vector on `orbitals`, from the dense hopping matrix."""
    np = _np()
    R = _check_orbitals(orbitals)
    n = R.shape[0]
    return float(n / (4 * pi) * (np.real(np.trace(R.conj().T @ hopping_matrix(n) @ R)) - sea_energy(n)))


def projector_distance(A, B):
    """Operator-norm distance between the projectors on the column spans of A and B (orthonormal columns)."""
    np = _np()
    A, B = _check_orbitals(A, "A"), _check_orbitals(B, "B")
    if A.shape[0] != B.shape[0]:
        raise BankError("A and B must live on the same ring")
    return float(np.linalg.norm(A @ A.conj().T - B @ B.conj().T, 2))


def unitarity_defect(U):
    """||U^* U - 1|| in the operator norm."""
    np = _np()
    U = np.asarray(U, dtype=complex)
    if U.ndim != 2 or U.shape[0] != U.shape[1]:
        raise BankError("U must be square")
    return float(np.linalg.norm(U.conj().T @ U - np.eye(U.shape[0]), 2))


def wedge_amplitude(columns, rows):
    """Amplitude of e_rows (rows sorted increasing) in the wedge of the given orbital columns: a minor."""
    np = _np()
    A = np.asarray(columns, dtype=complex)
    rows = [_int(r, "row", 0) for r in rows]
    if rows != sorted(set(rows)) or len(rows) != A.shape[1]:
        raise BankError("rows must be an increasing list with one row per column")
    return complex(np.linalg.det(A[rows, :]))


def insertion_sign(coarse_sites, L):
    """Sign of sorting P(coarse_sites) (increasing) followed by the filled pairs (8X+4, 8X+5), X = 0..L-1.

    Computed as the parity of inversions of the concatenated sequence.  It is +1 for every occupation,
    because each pair is an even block on adjacent slots (W19 item 5(b)).
    """
    L = _int(L, "L", 1)
    sites = sorted({_int(s, "site", 0) for s in coarse_sites})
    if sites and sites[-1] >= 4 * L:
        raise BankError("coarse site outside the ring")
    seq = [8 * (s // 4) + s % 4 for s in sites] + [8 * X + d for X in range(L) for d in (4, 5)]
    inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq)) if seq[i] > seq[j])
    return -1 if inv % 2 else 1
