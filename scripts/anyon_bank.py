"""Reference routines for rectangular N -> M anyon wavelet banks (a checking tool).

What is here is the *model-independent* part of research/rectangular.md (W9),
research/anyon-bank.md (W10), research/hopping.md (W11),
research/filled-details.md (W12) and research/pair-wavelet.md (W16).  Everything is a statement about ordered
positions: complex matrices of size M x N, their p x p minors and the free
one-body hopping matrices they intertwine.  It is not a proof and not a fit.
Tolerances are explicit; floating point never gives exact zeros, so
"supported in a band" always means "entries outside are below a stated
tolerance" and is reported as a measured leakage, never assumed.

What is absent.  The breadth-first Legendre schedule of research/all-scales.md (W15) is not
implemented.  A categorical chain carries, on top of positions, a label in
Hom(z, B^p) for the p occupied cells.  Those labels are *spectators*: every
position map below acts as Lambda^p S (x) 1 on them, and this module never
builds that tensor factor.  Not built either: the crossing (half-braiding)
that carries a charged detail past a coarse strand (needed only for the
unital refinement alpha of W10), the puncture bend C_{z,p} whose eigenvalue
lambda fixes the seam twist gamma = (-1)^(p-1) lambda in W11, F-symbols, and
the cup that inserts a neutral pair into a word.  No such data is faked: the
twist gamma is an input, and the pair gate below is a scalar 2 x 2 rotation.

Conventions.  Sites and modes are 0-indexed in code.  Subsets are increasing
tuples ordered lexicographically (itertools.combinations).  NumPy is imported
lazily inside the matrix routines; neutral_pair_rotation, pair_bank_count_law
and count_law_moments need only the standard library.

Floating point.  Every matrix check here is a comparison of a computed defect
with an absolute tolerance.  Such a check can only *fail to detect* a defect
below the tolerance; it never shows that a defect is zero, that a support is
exact, or that a rank decision is right in exact arithmetic.  Rank decisions
(Gram-Schmidt pivots) and tie decisions (the Fourier cut at gamma = +-1) are
snapped or flagged near the noise level, so inputs within a tolerance of a
degenerate case are treated *as* that case; results then hold for the
snapped data, up to an error of order the tolerance times the conditioning.
Tolerances are absolute, so badly scaled inputs (large n**2 Laplacians, huge
hoppings) need tolerances scaled by hand.  The count laws are exact when given
exact numbers (int, fractions.Fraction); with floats they are exact up to
rounding of the arithmetic only.

Contents
  completion   check_isometry, balanced_anchors, complete_isometry (W9),
               verify_completion, bandwidth
  exterior     subsets, exterior_power, amplitude, image_state,
               second_quantise
  filled       filled_detail_matrix, filled_detail_density (W12, any filling l)
  hopping      shift_matrix, laplacian_matrix, hopping_matrix, twist_modes,
               fourier_isometry, intertwining_defect (W11)
  pair gate    neutral_pair_rotation, pair_bank_count_law, count_law_moments (W16)
"""
from __future__ import annotations

import cmath
import math
import numbers
from dataclasses import dataclass, field
from itertools import combinations

__all__ = [
    "BankError", "IllConditioned", "Completion",
    "check_isometry", "balanced_anchors", "bandwidth", "complete_isometry",
    "verify_completion", "subsets", "exterior_power", "amplitude",
    "image_state", "second_quantise", "filled_detail_matrix",
    "filled_detail_density", "shift_matrix", "laplacian_matrix",
    "hopping_matrix", "twist_modes", "fourier_isometry",
    "intertwining_defect", "neutral_pair_rotation", "pair_bank_count_law",
    "count_law_moments",
]


class BankError(ValueError):
    """Input or output violates a stated hypothesis or tolerance."""


class IllConditioned(BankError):
    """A rank or accuracy decision is too close to the noise level to trust."""


def _np():
    try:
        import numpy
    except ImportError as exc:  # pragma: no cover - exercised only without NumPy
        raise ImportError("this routine needs NumPy; the pair-gate routines do not") from exc
    return numpy


def _matrix(A, name="matrix", allow_empty=False):
    np = _np()
    A = np.array(A, dtype=complex)
    if A.ndim != 2 or A.shape[0] < 1 or (A.shape[1] < 1 and not allow_empty):
        raise BankError(f"{name} must be a non-empty 2-d array, got shape {A.shape}")
    if not np.all(np.isfinite(A)):
        raise BankError(f"{name} has non-finite entries")
    return A


# ---------------------------------------------------------------- completion

def check_isometry(S, tol=1e-10):
    """Return S as a complex M x N array after checking N <= M and ||S*S - 1|| <= tol.

    >>> import numpy as np
    >>> check_isometry([[1], [0], [0]]).shape
    (3, 1)
    >>> try: check_isometry([[2], [0]])
    ... except ValueError as e: print("rejected")
    rejected
    """
    np = _np()
    A = _matrix(S, "S")
    M, N = A.shape
    if N > M:
        raise BankError(f"an isometry needs N <= M, got N={N}, M={M}")
    defect = np.linalg.norm(A.conj().T @ A - np.eye(N), 2)
    if defect > tol:
        raise BankError(f"S is not an isometry: ||S*S - 1|| = {defect:.3e} > {tol:.1e}")
    return A


def balanced_anchors(N, M):
    """0-indexed balanced anchors a_j = ceil(j M / N) - 1, j = 1..N (strictly increasing).

    >>> balanced_anchors(3, 7)
    [2, 4, 6]
    """
    if not 1 <= N <= M:
        raise BankError("need 1 <= N <= M")
    return [-(-j * M // N) - 1 for j in range(1, N + 1)]


def bandwidth(U, tol=1e-10):
    """Largest |i - k| with |U_ik| > tol (a measurement, not an exact support)."""
    np = _np()
    i, k = np.nonzero(np.abs(np.asarray(U)) > tol)
    return int(np.max(np.abs(i - k))) if i.size else 0


def _windows(S, anchors, radius, windows, support_tol):
    """Ordered column windows [lo_j, hi_j] (0-indexed, clipped) and the anchors used."""
    np = _np()
    M, N = S.shape
    if windows is not None:
        lo, hi = (np.array(x, dtype=int) for x in windows)
        anchors = None if anchors is None else list(anchors)
    else:
        a = balanced_anchors(N, M) if anchors is None else [int(x) for x in anchors]
        if len(a) != N or any(x < 0 or x >= M for x in a) or any(y < x for x, y in zip(a, a[1:])):
            raise BankError("anchors must be N nondecreasing integers in [0, M-1]")
        if radius is None:   # measured support of the given S, not a fit
            rows = np.nonzero(np.abs(S) > support_tol)
            radius = int(max((abs(i - a[j]) for i, j in zip(*rows)), default=0))
        if radius < 0:
            raise BankError("radius must be >= 0")
        lo = np.maximum(np.array(a) - radius, 0)
        hi = np.minimum(np.array(a) + radius, M - 1)
        anchors = a
    if lo.shape != (N,) or hi.shape != (N,) or np.any(lo > hi) or np.any(lo < 0) or np.any(hi >= M):
        raise BankError("windows must be N pairs 0 <= lo_j <= hi_j <= M-1")
    if np.any(np.diff(lo) < 0) or np.any(np.diff(hi) < 0):
        raise BankError("windows must be ordered (lo and hi nondecreasing); "
                        "the Gram-Schmidt argument fails otherwise (rectangular.md, after W9')")
    return lo, hi, anchors, radius


@dataclass
class Completion:
    """Result of complete_isometry.  All indices are 0-indexed.

    U            M x M unitary with U[:, slots] = S and U[:, details] = W
    slots        increasing coarse slots b_j (non-pivots), length N
    details      increasing detail slots p (pivots), length M - N
    lo, hi       the column windows used; bound = max(hi - lo) is the proved
                 bandwidth bound (= 2r for radius r, before clipping)
    residuals    Gram-Schmidt residual ||Q e_i - projection|| for every i
    """
    U: object
    S: object
    slots: list
    details: list
    lo: object
    hi: object
    bound: int
    anchors: list | None = None
    radius: int | None = None
    residuals: object = None
    report: dict = field(default_factory=dict)

    @property
    def W(self):
        """The M x (M-N) detail columns."""
        return self.U[:, self.details]


def complete_isometry(S, anchors=None, radius=None, *, windows=None, tol=1e-8,
                      margin=100.0, passes=2, check_tol=1e-8, support_tol=1e-12):
    """Banded unitary completion of an arbitrary complex isometry S (Theorem W9 / W9').

    S is M x N with S*S = 1.  Its column j must be supported (to ``check_tol``)
    in the window [a_j - r, a_j + r] about nondecreasing anchors a_j, or in
    explicit ordered ``windows=(lo, hi)``.  Defaults: balanced anchors, and r =
    the measured support radius of S above ``support_tol``.  Nothing is fitted;
    a window that misses an entry of S is an error.

    Algorithm.  Q = 1 - S S*.  Run Gram-Schmidt (``passes`` projection sweeps,
    "twice is enough") on Q e_0, ..., Q e_{M-1} in this order.  Index i is a
    *pivot* if the residual exceeds ``tol``; the new unit vector is a detail
    column.  The N non-pivots b_j are the coarse slots, U e_{b_j} = s_j.  Pivoted
    QR is deliberately not used: it would reorder columns and destroy the
    flag that gives compact support.  Unpivoted Householder QR cannot decide
    rank, so Gram-Schmidt with an explicit threshold is the rank decision.

    Guarantees (proved for exact arithmetic, W9): b_j in [lo_j, hi_j], U unitary,
    U[:, b] = S, bandwidth <= max(hi - lo) (= 2r), detail column p supported in
    [p, max(p, hi_J(p))].  Here they are *measured* by ``verify_completion``
    to ``check_tol`` and an IllConditioned/BankError is raised on failure.

    Ill-conditioning.  A residual within a factor ``margin`` of ``tol`` (on
    either side) is a coin-flip rank decision and raises IllConditioned, as does
    a pivot count different from M - N.  Smallest accepted pivot residual and
    largest rejected one are in ``report``; the error amplification of a pivot
    is about 1/residual.  This is a heuristic guard, not a certificate.

    >>> import numpy as np
    >>> s = np.sqrt(0.5) * np.array([[1], [1], [0], [0]])   # 1 -> 4, spread over 2 sites
    >>> c = complete_isometry(s, anchors=[0], radius=1)
    >>> c.slots, c.details, c.bound
    ([1], [0, 2, 3], 1)
    >>> bool(c.report["unitarity"] < 1e-12 and c.report["reconstruction"] < 1e-12)
    True
    """
    np = _np()
    A = check_isometry(S, check_tol)
    M, N = A.shape
    K = M - N
    lo, hi, anchors, radius = _windows(A, anchors, radius, windows, support_tol)
    leak = max((abs(A[i, j]) for j in range(N) for i in range(M) if i < lo[j] or i > hi[j]), default=0.0)
    if leak > check_tol:
        raise BankError(f"S has an entry {leak:.3e} outside its windows (radius too small?)")

    Q = np.eye(M) - A @ A.conj().T
    B = np.zeros((M, M), complex)
    k, res, pivots = 0, np.zeros(M), []
    for i in range(M):
        v = Q[:, i].copy()
        for _ in range(max(passes, 1)):
            if k:
                v -= B[:, :k] @ (B[:, :k].conj().T @ v)
        res[i] = r = np.linalg.norm(v)
        if r > tol:
            B[:, k] = v / r
            k += 1
            pivots.append(i)
    if np.any((res > tol / margin) & (res < tol * margin)):
        bad = [i for i in range(M) if tol / margin < res[i] < tol * margin]
        raise IllConditioned(f"pivot decision within x{margin:g} of tol={tol:g} at rows {bad}")
    if k != K:
        raise IllConditioned(f"found {k} pivots, expected M-N = {K} (rank decision failed)")

    slots = [i for i in range(M) if i not in set(pivots)]
    U = np.zeros((M, M), complex)
    U[:, slots] = A
    U[:, pivots] = B[:, :K]
    piv, non = res[pivots], res[slots]
    comp = Completion(U, A, slots, pivots, lo, hi, int(np.max(hi - lo)), anchors, radius, res)
    comp.report = {"min_pivot": float(piv.min()) if K else None,
                   "max_nonpivot": float(non.max()) if N else None, "support_leak": float(leak)}
    comp.report.update(verify_completion(comp, check_tol))
    return comp


def verify_completion(c, tol=1e-8, raise_on_failure=True):
    """Measure every W9 guarantee of a Completion; raise if any exceeds ``tol``.

    Returned defects (all max-norms, or integers):
      unitarity        ||U*U - 1||
      reconstruction   max |U[:, slots] - S|
      band_leak        max |U_ik| over |i-k| > bound
      detail_leak      max |W| outside [p, max(p, hi_J(p))], J(p) = max{j : lo_j <= p}
      slot_violation   largest distance of a slot b_j outside [lo_j, hi_j]
      anchor_shift     max |b_j - a_j| (None without anchors)
      bandwidth        measured bandwidth of U above ``tol`` (informational)
    Orthogonality-type defects are IllConditioned, support-type are BankError.
    """
    np = _np()
    U, S, b, d = np.asarray(c.U), np.asarray(c.S), list(c.slots), list(c.details)
    M, N = S.shape
    rep = {"unitarity": float(np.linalg.norm(U.conj().T @ U - np.eye(M), 2)),
           "reconstruction": float(np.max(np.abs(U[:, b] - S))) if N else 0.0}
    ii, kk = np.indices((M, M))
    far = np.abs(ii - kk) > c.bound
    rep["band_leak"] = float(np.max(np.abs(U)[far], initial=0.0))
    leak = 0.0
    for p, col in zip(d, U[:, d].T):
        J = np.nonzero(c.lo <= p)[0]
        top = max(p, int(c.hi[J[-1]])) if J.size else p
        mask = (np.arange(M) < p) | (np.arange(M) > top)
        leak = max(leak, float(np.max(np.abs(col)[mask], initial=0.0)))
    rep["detail_leak"] = leak
    rep["slot_violation"] = int(max((max(c.lo[j] - b[j], b[j] - c.hi[j], 0) for j in range(N)), default=0))
    rep["anchor_shift"] = None if c.anchors is None else int(max(abs(b[j] - c.anchors[j]) for j in range(N)))
    rep["bandwidth"] = bandwidth(U, tol)
    if raise_on_failure:
        for key in ("unitarity", "reconstruction"):
            if rep[key] > tol:
                raise IllConditioned(f"{key} defect {rep[key]:.3e} > {tol:.1e}")
        for key in ("band_leak", "detail_leak"):
            if rep[key] > tol:
                raise BankError(f"{key} {rep[key]:.3e} > {tol:.1e}: support bound violated")
        if rep["slot_violation"]:
            raise BankError(f"a coarse slot lies {rep['slot_violation']} outside its window")
    return rep


# ----------------------------------------------------------------- exterior

def subsets(n, p):
    """Increasing p-subsets of range(n) in lexicographic order (the wedge basis)."""
    return list(combinations(range(n), p))


def exterior_power(A, p):
    """Lambda^p A: the C(M,p) x C(N,p) matrix of p x p minors det A[I, J].

    Rows and columns are increasing subsets in lexicographic order, so
    exterior_power(A, 1) = A, p = 0 gives [[1]], and p > N gives zero columns.
    Cauchy-Binet: exterior_power(A @ B, p) = exterior_power(A, p) @ exterior_power(B, p).
    This is the ordered-position part of V_S in W10; labels ride along unchanged.

    >>> import numpy as np
    >>> exterior_power(np.array([[1, 2], [3, 4], [5, 6]]), 2).real.round(6).tolist()
    [[-2.0], [-4.0], [-2.0]]
    """
    np = _np()
    A = _matrix(A, "A", allow_empty=True)
    if p < 0:
        raise BankError("p must be >= 0")
    if p == 0:
        return np.ones((1, 1), complex)
    if A.shape[1] == 0 or p > A.shape[0]:
        return np.zeros((math.comb(A.shape[0], p), math.comb(A.shape[1], p)), complex)
    R = np.array(subsets(A.shape[0], p), dtype=int).reshape(-1, p)
    C = np.array(subsets(A.shape[1], p), dtype=int).reshape(-1, p)
    return np.linalg.det(A[R[:, None, :, None], C[None, :, None, :]])


def _subset(J, n, name):
    J = tuple(int(x) for x in J)
    if any(y <= x for x, y in zip(J, J[1:])) or any(x < 0 or x >= n for x in J):
        raise BankError(f"{name} must be an increasing tuple in range({n}), got {J}")
    return J


def amplitude(S, J, Jp):
    """Amplitude <Jp| V_S |J> = det S[Jp, J] of the number-preserving coarse -> fine map.

    ``J`` (coarse) and ``Jp`` (fine) are increasing tuples of equal length.  Increasing
    order is the hard-core ordering; permuting a tuple would flip the sign.

    >>> import numpy as np
    >>> s = np.sqrt(0.5) * np.array([[1, 1j], [1, -1j], [0, 0]])
    >>> abs(amplitude(s, (0, 1), (0, 1)) ), round(abs(amplitude(s, (0, 1), (1, 2))), 6)
    (1.0, 0.0)
    """
    np = _np()
    A = _matrix(S, "S")
    J, Jp = _subset(J, A.shape[1], "J"), _subset(Jp, A.shape[0], "Jp")
    if len(J) != len(Jp):
        raise BankError("J and Jp must have the same size (particle number is preserved)")
    return complex(np.linalg.det(A[np.ix_(Jp, J)])) if J else 1.0 + 0j


def image_state(S, J, cutoff=0.0):
    """Fine-chain image of the coarse configuration J: {Jp: amplitude}, |amplitude| > cutoff.

    For an isometry the squared amplitudes sum to one (Cauchy-Binet).  This is the
    *vacuum slice* of W10 item 4: details empty, p particles preserved.
    """
    A = _matrix(S, "S")
    J = _subset(J, A.shape[1], "J")
    out = {Jp: amplitude(A, J, Jp) for Jp in subsets(A.shape[0], len(J))}
    return {k: v for k, v in out.items() if abs(v) > cutoff}


def second_quantise(h, p):
    """d Gamma_p(h) on Lambda^p C^n in the lexicographic subset basis (Jordan-Wigner signs).

    Satisfies exterior_power(U,p) @ dG(h) @ exterior_power(U,p)^* = dG(U h U^*) for unitary U.
    """
    np = _np()
    h = _matrix(h, "h")
    n = h.shape[0]
    if h.shape != (n, n) or p < 0 or p > n:
        raise BankError("h must be square and 0 <= p <= n")
    basis = subsets(n, p)
    index = {J: a for a, J in enumerate(basis)}
    G = np.zeros((len(basis), len(basis)), complex)
    for col, J in enumerate(basis):
        G[col, col] += sum(h[k, k] for k in J)
        for l in J:
            rest = tuple(x for x in J if x != l)
            for k in range(n):
                if k in rest or k == l:
                    continue
                sign = (-1) ** sum(min(k, l) < x < max(k, l) for x in rest)
                G[index[tuple(sorted(rest + (k,)))], col] += sign * h[k, l]
    return G


# ------------------------------------------------------------ filled details

def _detail_cols(K, ell, cols):
    """Selected detail columns: ``cols`` (increasing) or the first ``ell``; default all K."""
    if cols is None:
        ell = K if ell is None else ell
        if isinstance(ell, bool) or not isinstance(ell, numbers.Integral) or not 0 <= ell <= K:
            raise BankError(f"need an integer filling 0 <= ell <= K = {K}, got {ell!r}")
        return list(range(int(ell)))
    cols = list(_subset(cols, K, "cols"))
    if ell is not None and ell != len(cols):
        raise BankError(f"ell = {ell} disagrees with len(cols) = {len(cols)}")
    return cols


def _unitary_pair(S, W, tol):
    np = _np()
    A, Wm = _matrix(S, "S"), _matrix(W, "W", allow_empty=True)
    M, N = A.shape
    if Wm.shape[0] != M or N + Wm.shape[1] != M:
        raise BankError("need S (M x N) and W (M x (M-N))")
    full = np.hstack([A, Wm])
    defect = np.linalg.norm(full.conj().T @ full - np.eye(M), 2)
    if defect > tol:
        raise BankError(f"[S | W] is not unitary: defect {defect:.3e} > {tol:.1e}")
    return A, Wm


def filled_detail_matrix(S, W, p, ell=None, *, cols=None, tol=1e-8):
    """Number-changing slice with ell detail orbitals filled: p coarse -> p + ell fine (W12).

    S is M x N, W is M x K with K = M - N (K = 0 allowed), [S | W] unitary (e.g.
    Completion.W).  The filled detail space D is spanned by the detail columns
    ``cols`` (an increasing tuple in range(K)) or, if only ``ell`` is given, by the
    first ``ell`` of them; the default ell = K fills every slot, as before.  Column J
    (a p-subset of the coarse sites) is the wedge s_J ^ w_D expanded in the fine
    position basis: the (p+ell) x (p+ell) minors of [S[:, J] | W[:, cols]].  The
    result is an isometry C(N,p) -> C(M,p+ell), because those columns are
    orthonormal.  ell = 0 gives exterior_power(S, p); p = ell = 0 gives [[1]].
    Sign convention: coarse columns first, then details in the order of ``cols``.
    The sign for the interleaved slot word of a categorical chain is *not* fixed
    here, and the neutral label word eta (which must exist, Hom(1, B^ell) != 0) is
    a spectator not built here.  Unitarity is checked to ``tol`` only.
    """
    np = _np()
    A, Wm = _unitary_pair(S, W, tol)
    M, N = A.shape
    D = _detail_cols(Wm.shape[1], ell, cols)
    if isinstance(p, bool) or not isinstance(p, numbers.Integral) or not 0 <= p <= N:
        raise BankError("need an integer 0 <= p <= N")
    if p + len(D) == 0:
        return np.ones((1, 1), complex)
    cols_ = [exterior_power(np.hstack([A[:, list(J)], Wm[:, D]]), p + len(D))[:, 0]
             for J in subsets(N, p)]
    return np.stack(cols_, axis=1)


def filled_detail_density(S, corr=None, *, W=None, ell=None, cols=None, tol=1e-8):
    """Predicted fine one-site density: diag(S rho S* + P_D), P_D the filled detail projector.

    ``corr`` is the N x N one-body density matrix rho of the coarse state, rho_{lj} =
    <a_j^* a_l> (rho = psi psi^* for one particle in orbital psi; zero, the default,
    for the coarse vacuum).  With W, ell and cols omitted every detail is filled and
    P_D = 1 - S S*, the old behaviour.  With ``ell`` or ``cols`` (as in
    filled_detail_matrix) W is required and P_D = W_D W_D*.

    Exact for *every* coarse vector, not only Slater determinants: the image is
    f ^ w_D with f in Lambda(ran S) and w_D in Lambda(ran W_D), orthogonal
    one-body ranges, so the fine one-body density matrix is S rho S* + P_D.
    rho is checked to be N x N, Hermitian and with spectrum in [0, 1] to ``tol``.
    """
    np = _np()
    A = _matrix(S, "S")
    M, N = A.shape
    C = np.zeros((N, N), complex) if corr is None else _matrix(corr, "corr")
    if C.shape != (N, N):
        raise BankError(f"corr must be N x N = {N} x {N}, got {C.shape}")
    if np.abs(C - C.conj().T).max() > tol:
        raise BankError("corr must be Hermitian")
    ev = np.linalg.eigvalsh((C + C.conj().T) / 2)
    if ev.min() < -tol or ev.max() > 1 + tol:
        raise BankError("corr must have spectrum in [0, 1] (Pauli)")
    if W is None:
        if ell is not None or cols is not None:
            raise BankError("selecting a filling ell or cols needs the detail columns W")
        PD = np.eye(M) - A @ A.conj().T
    else:
        A, Wm = _unitary_pair(A, W, tol)
        D = _detail_cols(Wm.shape[1], ell, cols)
        PD = Wm[:, D] @ Wm[:, D].conj().T
    return np.real(np.diag(PD + A @ C @ A.conj().T))


# ------------------------------------------------------------------- hopping

def _unit(gamma, tol=1e-12):
    gamma = complex(gamma)
    if not (math.isfinite(gamma.real) and math.isfinite(gamma.imag)) or abs(abs(gamma) - 1.0) > tol:
        raise BankError(f"seam twist gamma must have modulus 1, got |gamma| = {abs(gamma)}")
    return complex(gamma)


def shift_matrix(n, gamma):
    """s_gamma e_j = e_{j+1} (j < n), s_gamma e_n = gamma e_1.  Seam twist gamma, |gamma| = 1."""
    np = _np()
    g = _unit(gamma)
    s = np.zeros((n, n), complex)
    for j in range(n - 1):
        s[j + 1, j] = 1
    s[0, n - 1] += g
    return s


def laplacian_matrix(n, gamma):
    """h_n^gamma = n^2 (2 - s_gamma - s_gamma^*): lattice -d^2/dx^2 on the twisted circle."""
    np = _np()
    s = shift_matrix(n, gamma)
    return n * n * (2 * np.eye(n) - s - s.conj().T)


def hopping_matrix(n, gamma, t, v=0.0):
    """One-body twisted hopping of W11 item 3 (n >= 3 so the n bonds are distinct).

    h = sum_j v_j |j><j| + sum_{j<n} (t_j |j+1><j| + h.c.) + (gamma t_n |1><n| + h.c.).
    ``t`` and ``v`` are scalars or length-n sequences (v real).  The many-body Hamiltonian
    on the block (p, lambda) is dGamma_p(h) (x) 1 with gamma = (-1)^(p-1) lambda; lambda
    comes from the puncture bend and is an input here.
    """
    np = _np()
    if n < 3:
        raise BankError("hopping_matrix needs n >= 3 (at n = 2 the two bonds coincide)")
    g = _unit(gamma)
    try:
        t = np.broadcast_to(np.asarray(t, dtype=complex), (n,))
        v = np.broadcast_to(np.asarray(v, dtype=float), (n,))
    except (TypeError, ValueError) as exc:
        raise BankError("t must be a scalar or length n; v a real scalar or length n") from exc
    h = np.diag(v).astype(complex)
    for j in range(n - 1):
        h[j + 1, j] += t[j]
        h[j, j + 1] += np.conj(t[j])
    h[0, n - 1] += g * t[n - 1]
    h[n - 1, 0] += np.conj(g * t[n - 1])
    return h


def _twist_alpha(gamma, tol):
    """(alpha, alpha_cut): e^{2 pi i alpha} = gamma, alpha in (-1/2 + tol, 1/2 + tol].

    alpha_cut is alpha snapped to exactly 0 or 1/2 when within ``tol``; it is used only
    for the mode window, so the tie decision at gamma = +-1 is made in exact arithmetic
    and is the same for -1, -1 - 0j, exp(+-i pi) and every gamma within tol of them.
    """
    g = _unit(gamma)
    alpha = cmath.phase(g) / (2 * math.pi)          # in [-1/2, 1/2]; -1/2 for phase -pi
    if alpha <= -0.5 + tol:
        alpha += 1.0
    half = round(2 * alpha) / 2
    return alpha, (half if abs(alpha - half) <= tol else alpha)


def twist_modes(n, gamma, tol=1e-9):
    """Eigenmodes of s_gamma: (m, q, Phi) with q = alpha + m, e^{2 pi i alpha} = gamma, m ascending.

    Phi[:, a] = n^{-1/2} exp(-2 pi i q_a j / n), j = 1..n, so s_gamma Phi = Phi diag(e^{2 pi i q/n}) and
    h_n^gamma (Laplacian) has eigenvalue 4 n^2 sin^2(pi q / n).  The window is q in (-n/2, n/2]: the
    tie at -n/2 is excluded and +n/2 included.  The labels use the branch alpha in (-1/2, 1/2].

    Near the cut.  If gamma is within ``tol`` (in alpha = arg(gamma)/2 pi) of +-1 the window is
    decided for gamma = +-1 exactly, so the labels m do not depend on rounding or on the sign of a
    zero imaginary part; q itself is computed from the true alpha, so Phi still diagonalises
    s_gamma exactly and q may then lie outside (-n/2, n/2] by at most ``tol``.  Farther from +-1
    the window is the exact one; it jumps at gamma = -1 (n odd) or +1 (n even), which is genuine.

    >>> import numpy as np
    >>> m, q, Phi = twist_modes(4, -1)
    >>> q.tolist()
    [-1.5, -0.5, 0.5, 1.5]
    >>> twist_modes(3, complex(-1, -0.0))[0].tolist() == twist_modes(3, -1)[0].tolist()
    True
    """
    np = _np()
    if isinstance(n, bool) or not isinstance(n, numbers.Integral) or n < 1:
        raise BankError("n must be a positive integer")
    alpha, cut = _twist_alpha(gamma, tol)
    top = math.floor(n / 2 - cut)                    # largest m with cut + m <= n/2
    m = np.arange(top - n + 1, top + 1)
    q = alpha + m
    j = np.arange(1, n + 1)[:, None]
    return m, q, np.exp(-2j * np.pi * q[None, :] * j / n) / math.sqrt(n)


def fourier_isometry(N, M, gamma):
    """The nested Fourier injection S_gamma: S phi_q^{(N)} = phi_q^{(M)}, q in W_N subset W_M (W11 item 5).

    An exact isometry C^N -> C^M for N <= M that carries each lowest mode of the twisted circle to the
    same mode at the finer size.  Composition holds exactly: S(L<-M) S(M<-N) = S(L<-N).  It is dense and
    non-local (slowly decaying kernel), so it is a Hilbert-space map, not a banded bank.

    >>> import numpy as np
    >>> S = fourier_isometry(3, 5, np.exp(0.7j))
    >>> bool(np.allclose(S.conj().T @ S, np.eye(3)))
    True
    """
    np = _np()
    if not 1 <= N <= M:
        raise BankError("need 1 <= N <= M")
    mN, _, PN = twist_modes(N, gamma)
    mM, _, PM = twist_modes(M, gamma)
    where = {int(x): a for a, x in enumerate(mM)}
    return PM[:, [where[int(x)] for x in mN]] @ PN.conj().T


def intertwining_defect(hM, S, hN, on=None):
    """Spectral norm ||(h_M S - S h_N) X||, with X = ``on`` (columns of C^N) or the identity.

    One-body statement behind W11 item 4: on p particles the many-body defect is at most p times it.
    """
    np = _np()
    D = _matrix(hM, "hM") @ _matrix(S, "S") - _matrix(S, "S") @ _matrix(hN, "hN")
    if on is not None:
        D = D @ _matrix(on, "on")
    return float(np.linalg.norm(D, 2))


# ------------------------------------------------------------- neutral pair gate

def neutral_pair_rotation(theta, phi=0.0, state=(1.0, 0.0), tol=1e-12):
    """Scalar neutral-pair rotation on span{|00>, |P>} of two adjacent cells (standard library only).

    |P> is the normalised pair B (x) B in the neutral (vacuum) fusion channel, with its phase
    absorbed in ``phi``.  In the basis (|00>, |P>)

        R(theta, phi) = [[cos t, -e^{-i phi} sin t], [e^{i phi} sin t, cos t]],

    so R|00> = cos t |00> + e^{i phi} sin t |P>.  The gate is 1 on every other state of the two cells.
    ``state = (a, b)`` is a normalised amplitude on (|00>, |P>) before the gate.  Returns
    ``(R, (a', b'), density)`` with R a 2 x 2 tuple of tuples, (a', b') = R (a, b), and
    ``density = |b'|^2`` the predicted occupation of *each* of the two cells (both are occupied together;
    the pair adds 2 |b'|^2 - 2 |b|^2 particles on average).  From vacuum, density = sin^2 t whatever phi.

    Model-independent: this is the scalar part only.  Inserting the real pair into a word needs
    the cup morphism and its position among the other occupied cells (spectator labels in
    Hom(z, B^p) -> Hom(z, B^{p+2})), which is categorical data not built here; no F-symbol is used
    or invented.  It changes the particle number, so it is not of the form Lambda^p S.

    >>> R, out, rho = neutral_pair_rotation(math.pi / 6, 0.3)
    >>> round(rho, 6)
    0.25
    >>> R, out, rho = neutral_pair_rotation(math.pi / 4, 0.0, state=(math.sqrt(.5), math.sqrt(.5)))
    >>> round(rho, 6)       # R(pi/4) maps (1,1)/sqrt2 to |P>
    1.0
    """
    a, b = complex(state[0]), complex(state[1])
    if abs(abs(a) ** 2 + abs(b) ** 2 - 1.0) > tol:
        raise ValueError("state must be normalised on (|00>, |P>)")
    if not all(map(math.isfinite, (theta, phi))):
        raise ValueError("theta and phi must be finite")
    c, s, e = math.cos(theta), math.sin(theta), cmath.exp(1j * phi)
    R = ((complex(c), -s / e), (s * e, complex(c)))
    out = (R[0][0] * a + R[0][1] * b, R[1][0] * a + R[1][1] * b)
    return R, out, abs(out[1]) ** 2


# ------------------------------------------------------- pair-bank count law

def _real_number(x, name):
    if isinstance(x, bool) or not isinstance(x, numbers.Real) or not math.isfinite(x):
        raise BankError(f"{name} must be a finite real number, got {x!r}")
    return x


def _count_law(law, top=None, tol=1e-12):
    """Validate a count law {n: weight} (or a sequence indexed by n); return a dict."""
    items = law.items() if hasattr(law, "items") else enumerate(law)
    out = {}
    for n, w in items:
        if isinstance(n, bool) or not isinstance(n, numbers.Integral) or n < 0:
            raise BankError(f"counts must be integers >= 0, got {n!r}")
        if top is not None and n > top:
            raise BankError(f"count {n} exceeds the {top} available cells")
        w = _real_number(w, f"weight of count {n}")
        if w < 0:
            raise BankError(f"weight of count {n} is negative: {w!r}")
        out[int(n)] = out.get(int(n), 0) + w
    if not out:
        raise BankError("empty count law")
    total = sum(out.values())
    exact = all(isinstance(w, numbers.Rational) for w in out.values())
    if (total != 1) if exact else abs(total - 1) > tol:
        raise BankError(f"count law is not normalised: total = {total!r}")
    return out


def pair_bank_count_law(law, N, M, theta=None, *, s2=None, tol=1e-12):
    """Count law of the pair bank V_1 f of W16 item 4: law(f) convolved with 2 Bin(P, s^2).

    ``law`` is the count law of the coarse input f, a mapping {n: Pr(n)} with 0 <= n <= N
    (or a sequence indexed by n); weights must be >= 0 and sum to 1 (exactly for int/Fraction
    weights, to ``tol`` otherwise).  The K = M - N details form P = floor(K/2) adjacent pairs,
    each rotated by the gate of neutral_pair_rotation from the empty pair; for odd K the last
    single detail stays empty and adds nothing.  Give either ``theta`` (s^2 = sin^2 theta,
    float) or ``s2`` directly in [0, 1]; with s2 and the weights int or Fraction the result
    is exact.  Returns {count: probability} on the support, ascending.

    The law depends on f only through its count law: phi, the coarse bank Gamma(U) and the
    fusion labels do not enter (W16 item 4).  This routine is the convolution only; it does
    not build or check a bank.

    >>> from fractions import Fraction as Fr
    >>> pair_bank_count_law({1: 1}, N=2, M=7, s2=Fr(1, 4))      # K = 5, P = 2
    {1: Fraction(9, 16), 3: Fraction(3, 8), 5: Fraction(1, 16)}
    """
    for x, name in ((N, "N"), (M, "M")):
        if isinstance(x, bool) or not isinstance(x, numbers.Integral):
            raise BankError(f"{name} must be an integer")
    if not 0 <= N <= M:
        raise BankError("need 0 <= N <= M")
    if (theta is None) == (s2 is None):
        raise BankError("give exactly one of theta and s2")
    if s2 is None:
        s2 = math.sin(_real_number(theta, "theta")) ** 2
    s2 = _real_number(s2, "s2")
    if not 0 <= s2 <= 1:
        raise BankError(f"s2 = sin^2 theta must lie in [0, 1], got {s2!r}")
    base = _count_law(law, N, tol)
    P = (M - N) // 2
    added = {2 * k: math.comb(P, k) * s2 ** k * (1 - s2) ** (P - k) for k in range(P + 1)}
    out = {}
    for n, w in base.items():
        for a, b in added.items():
            if w and b:
                out[n + a] = out.get(n + a, 0) + w * b
    return dict(sorted(out.items()))


def count_law_moments(law, tol=1e-12):
    """(mean, variance) of a count law {n: Pr(n)}; exact for int/Fraction weights.

    For pair_bank_count_law the mean is mean_in + 2 P s^2 and the variance var_in + 4 P s^2 c^2.
    """
    base = _count_law(law, tol=tol)
    mean = sum(n * w for n, w in base.items())
    return mean, sum((n - mean) ** 2 * w for n, w in base.items())
