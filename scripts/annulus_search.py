"""Finite diagnostics for A15–A18 and A25 on the even-based E8 path ring.

    OPENBLAS_NUM_THREADS=1 python3 -B -m scripts.annulus_search

Rotation layers act on every new (odd) cup p_j and alternate between the
boundary q on its left (first layer), its right, its left, and so on. A layer
is exp(angle K) with K = [q,p_j]/sqrt(lambda(1-lambda)), a norm one operator.
--angles gives one layer per value, --layers gives one sequence of layer angles
and may be repeated, --scan takes every (left, right) pair from its values.

--stationarity adds the A17.1 test on the transported coarse Gibbs state
rho = W diag(c**2) W*, where c**2 are the coarse Gibbs weights. It prints
|Tr rho [H,K]| for K beside old (even) and new (odd) cells, on the left and
right, taking the largest over the cells of one parity, and r = that number
divided by 2 ||[H,K]||. A17.1 gives r <= d = ||B_fine - W diag(c) W*||_2,
independently of the scale of H. A small r does not show that d is small.

--fit (two to four cells only) adds the A25 relative entropy fit. Each value of
--couplings is a supplied coarse coupling g, transported by each rotation to
sigma = W diag(c**2) W*. The fine coupling g' in [0,2] then minimises
Phi(g') = Tr sigma log(sigma) - Tr sigma log(tau), where tau is the Gibbs state
of H(g') at the same beta. It prints Tr sigma Q / N for the boundary sum Q and
N = 4 fine cells, the same mean in tau at g' = 0 (the threshold of A25.3), the
minimiser g' and Phi(g'). A difference of means within 1e-12 of zero at
g' = 0 counts as zero. At large beta the true gap falls below that, so the
table does not resolve the choice there.

The optional --cells 3 diagonalises a 3951 by 3951 fine Hamiltonian.
All thermal traces include every eigenvalue. No large-size extrapolation.
"""

from argparse import ArgumentParser
from dataclasses import dataclass
from itertools import product
from math import cos, sin, sqrt

import numpy as np
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
from scipy.special import logsumexp, xlogy


@dataclass(frozen=True)
class Step:
    """The overlap and three contributions to 2(1-overlap) in A15 (2)."""

    overlap: float
    compressed: float
    escape: float
    missed: float


def step(coarse, fine, mapping):
    """Normalised heat eigenvalues and an isometry in the two energy bases."""
    c, f = np.asarray(coarse), np.asarray(fine)
    v = np.asarray(mapping)
    if c.ndim != 1 or f.ndim != 1 or v.shape != (f.size, c.size):
        raise ValueError("incompatible energy bases")
    if any(not np.isrealobj(x) or np.any(x < 0)
           or not np.isclose(x @ x, 1, atol=1e-10, rtol=0) for x in (c, f)):
        raise ValueError("use nonnegative Hilbert–Schmidt unit vectors")
    if not np.allclose(v.conj().T @ v, np.eye(c.size), atol=1e-10, rtol=0):
        raise ValueError("the refinement must be isometric")
    fv = f[:, None]*v
    compressed = v.conj().T @ fv
    return Step(float(np.diag(compressed).real @ c),
                float(np.linalg.norm(compressed - np.diag(c))**2),
                float(np.linalg.norm(fv - v @ compressed)**2),
                max(0., 1 - float(np.vdot(fv, fv).real)))


def response(root, first, second):
    """A16 (2) in one common basis, for self-adjoint probes."""
    square = root @ root
    cube = square @ root
    value = (cube @ first @ root + root @ first @ cube)/2 - square @ first @ square
    return float(np.einsum("ij,ji->", value, second).real)


class HalfE8:
    """H12 projected cap matrices in the positive closed-walk basis of H14."""

    def __init__(self, cells):
        if cells < 2:
            raise ValueError("need at least two cells")
        self.cells = cells
        adjacency = np.zeros((8, 8))
        for a, b in [(i, i+1) for i in range(6)] + [(4, 7)]:
            adjacency[a, b] = adjacency[b, a] = 1
        values, vectors = np.linalg.eigh(adjacency)
        self.d, self.weights = values[-1], abs(vectors[:, -1])
        self.neighbours = [np.flatnonzero(row) for row in adjacency]

        def extend(path):
            if len(path) == 2*cells:
                if adjacency[path[-1], path[0]]:
                    yield path
            else:
                for vertex in self.neighbours[path[-1]]:
                    yield from extend(path + (vertex,))

        self.paths = [p for start in range(0, 7, 2) for p in extend((start,))]
        self.index = {p: i for i, p in enumerate(self.paths)}
        self.internal = [self.projector(2*j + 1) for j in range(cells)]
        self.boundary = [self.projector(2*j) for j in range(cells)]

    def projector(self, i):
        rows, cols, entries = [], [], []
        w = self.weights
        for col, p in enumerate(self.paths):
            outside = p[i-1]
            if outside != p[(i+1) % len(p)]:
                continue
            for b in self.neighbours[outside]:
                rows.append(self.index[p[:i] + (b,) + p[i+1:]])
                cols.append(col)
                entries.append(sqrt(w[b]*w[p[i]])/(self.d*w[outside]))
        return csr_matrix((entries, (rows, cols)), shape=(len(self.paths),)*2)

    def skew(self, j, side):
        """[q,p_j] normalised; q is left (side 0) or right (side 1) of cell j."""
        lam = self.d**-2
        p, q = self.internal[j], self.boundary[(j + side) % self.cells]
        return (q @ p - p @ q)/sqrt(lam*(1-lam))

    def hamiltonian(self, g):
        """H = -N sum(p+gq), with N the cell count on a unit circle."""
        return -self.cells*(sum(self.internal) + g*sum(self.boundary))

    def spectrum(self, g, beta):
        """Square roots of the Gibbs weights of H, and its eigenvectors."""
        if not np.isfinite(beta) or beta <= 0 or not np.isfinite(g):
            raise ValueError("use a finite coupling and positive finite beta")
        eigenvalues, vectors = np.linalg.eigh(self.hamiltonian(g).toarray())
        roots = np.exp(-beta*(eigenvalues - eigenvalues[0])/2)
        return roots/np.linalg.norm(roots), vectors

    def insert(self, coarse):
        """Every new odd cell is an independent normalised cup."""
        if self.cells != 2*coarse.cells:
            raise ValueError("expected a doubling")
        v = np.zeros((len(self.paths), len(coarse.paths)))
        for row, p in enumerate(self.paths):
            if p[2::4] != p[4::4] + (p[0],):
                continue
            old = tuple(x for j, x in enumerate(p) if j % 4 < 2)
            v[row, coarse.index[old]] = np.prod([
                sqrt(self.weights[b]/(self.d*self.weights[a]))
                for a, b in zip(p[2::4], p[3::4])])
        return v

    def rotate(self, v, angle):
        """Rotate every new cup, alternating left and right neighbours.

        A scalar is one left layer. A sequence gives angles in application
        order. The pairs within one layer are disjoint.
        """
        for layer, theta in enumerate(np.atleast_1d(angle)):
            for j in range(1, self.cells, 2):
                skew = self.skew(j, layer % 2)
                first = skew @ v
                v = v + sin(theta)*first + (1-cos(theta))*(skew @ first)
        return v


def commutator_expectations(ring, g, carried, roots):
    """Signed Tr(rho [H,K]) by (cell, side), rho = W diag(roots**2) W*.

    W = carried is in the path basis. K is anti-self-adjoint, so each term is
    2 Re <Hw,Kw>.
    """
    energy = ring.hamiltonian(g) @ carried
    return np.array([[
        2*float(np.sum(np.conj(energy)*(ring.skew(j, side) @ carried), axis=0).real
                @ roots**2)
        for side in (0, 1)] for j in range(ring.cells)])


def commutator_norm(ring, g, j=0, side=0):
    """Operator norm of the self-adjoint [H,K], from its full spectrum.

    Translation by one cell and reflection are symmetries of the ring, so the
    norm does not depend on j or side.
    """
    h, k = ring.hamiltonian(g), ring.skew(j, side)
    return float(np.abs(np.linalg.eigvalsh((h @ k - k @ h).toarray())).max())


def compare(cells, g, beta, angles, stationary=False):
    """Reuse the two complete spectra for any list of refinement angles.

    Each entry is one angle or a sequence of layer angles. With stationary,
    also return the signed commutator expectations of every entry.
    """
    coarse, fine = HalfE8(cells), HalfE8(2*cells)
    c, u = coarse.spectrum(g, beta)
    f, w = fine.spectrum(g, beta)
    inserted = fine.insert(coarse) @ u
    steps, expectations = [], []
    for a in angles:
        carried = fine.rotate(inserted, a)
        steps.append(step(c, f, w.T @ carried))
        if stationary:
            expectations.append(commutator_expectations(fine, g, carried, c))
    return (steps, expectations) if stationary else steps


def opposite_vacancies(cells, g, beta):
    """Finite A16 score for two vacancy probes, with no tail estimate."""
    ring = HalfE8(cells)
    roots, u = ring.spectrum(g, beta)
    return response((u*roots) @ u.T, ring.internal[0].toarray(),
                    ring.internal[cells//2].toarray())


@dataclass(frozen=True)
class Fit:
    """A25 at one step, with means of Q per cell and the objective Phi."""

    mean: float
    threshold: float
    coupling: float
    objective: float


def fit_boundary(ring, beta, carried, roots, upper=2.):
    """Fit g in [0,upper] to sigma = W diag(roots**2) W*, W = carried.

    Phi is convex in g with slope beta*N*(Tr tau_g Q - Tr sigma Q), N = cells.
    """
    if not np.isfinite(beta) or beta <= 0 or not np.isfinite(upper) or upper < 0:
        raise ValueError("use finite positive beta and a finite nonnegative upper bound")
    weights = roots**2
    internal, boundary = sum(ring.internal), sum(ring.boundary)

    def mean_in_sigma(a):
        return float(np.sum(carried.conj()*(a @ carried), axis=0).real @ weights)

    def gibbs(g):
        """Boundary mean, shifted log partition function and minimum energy."""
        energies, u = np.linalg.eigh(ring.hamiltonian(g).toarray())
        exponents = -beta*(energies - energies[0])
        log_z = logsumexp(exponents)
        diagonal = np.sum(u.conj()*(boundary @ u), axis=0).real
        mean = float(np.exp(exponents - log_z) @ diagonal)/ring.cells
        return mean, log_z, energies[0]

    mean = mean_in_sigma(boundary)/ring.cells
    threshold = gibbs(0.)[0]
    if mean <= threshold + 1e-12:
        g = 0.
    elif gibbs(upper)[0] <= mean:
        g = float(upper)
    else:
        g = brentq(lambda x: gibbs(x)[0] - mean, 0., upper, xtol=1e-12)
    energy = -ring.cells*(mean_in_sigma(internal) + g*ring.cells*mean)
    _, log_z, minimum = gibbs(g)
    objective = float(xlogy(weights, weights).sum() + beta*(energy-minimum) + log_z)
    return Fit(mean, threshold, g, objective)


def fit_cups(g, beta, angles):
    """A25 from two to four cells at coarse coupling g, one Fit per rotation."""
    coarse, fine = HalfE8(2), HalfE8(4)
    roots, u = coarse.spectrum(g, beta)
    inserted = fine.insert(coarse) @ u
    return [fit_boundary(fine, beta, fine.rotate(inserted, a), roots)
            for a in angles]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cells", type=int, choices=(2, 3), default=2)
    parser.add_argument("--beta", type=float, default=1.)
    parser.add_argument("--couplings", type=float, nargs="+", default=(0., 1.))
    family = parser.add_mutually_exclusive_group()
    family.add_argument("--angles", type=float, nargs="+", default=(0., .25, .55))
    family.add_argument("--layers", type=float, nargs="+", action="append",
                        help="layer angles, left first; repeat to compare")
    family.add_argument("--scan", type=float, nargs="+",
                        help="every (left, right) pair from these angles")
    parser.add_argument("--stationarity", action="store_true",
                        help="also print the A17.1 commutator expectations")
    parser.add_argument("--response", action="store_true",
                        help="also measure opposite vacancies on four cells")
    parser.add_argument("--fit", action="store_true",
                        help="also fit the fine coupling by A25 (cells 2 only)")
    args = parser.parse_args()
    if args.fit and args.cells != 2:
        parser.error("--fit is only for --cells 2")
    if args.scan:
        sequences = list(product(args.scan, repeat=2))
    else:
        sequences = args.layers or [[a] for a in args.angles]
    labels = [",".join(f"{a:g}" for a in seq) for seq in sequences]
    print(f"cells {args.cells} -> {2*args.cells}  beta {args.beta}")
    print("g  angle  overlap  compressed  escape  missed")
    tests = []
    for g in args.couplings:
        results = compare(args.cells, g, args.beta, sequences, args.stationarity)
        if args.stationarity:
            results, expectations = results
            tests.append((g, results, expectations))
        for label, s in zip(labels, results):
            print(f"{g:g}  {label}  {s.overlap:.8f}  {s.compressed:.8f}  "
                  f"{s.escape:.8f}  {s.missed:.8f}")
        if args.scan:
            best = max(range(len(results)), key=lambda i: results[i].overlap)
            print(f"best at g={g:g}: {labels[best]}  {results[best].overlap:.8f}")
    if args.stationarity:
        print("g  angle  d  ||[H,K]||  then |Tr rho [H,K]| (r) for "
              "old-left old-right new-left new-right")
        for g, results, expectations in tests:
            norm = commutator_norm(HalfE8(2*args.cells), g)
            for label, s, value in zip(labels, results, expectations):
                largest = [np.abs(value[parity::2, side]).max()
                           for parity in (0, 1) for side in (0, 1)]
                d = sqrt(max(0., 2*(1-s.overlap)))
                print(f"{g:g}  {label}  {d:.8f}  {norm:.8f}  " + "  ".join(
                    f"{x:.8f} ({x/(2*norm):.8f})" for x in largest))
    if args.fit:
        print("g  angle  Tr sigma Q/N  threshold at 0  fitted g in [0,2]  objective")
        for g in args.couplings:
            for label, f in zip(labels, fit_cups(g, args.beta, sequences)):
                print(f"{g:g}  {label}  {f.mean:.8f}  {f.threshold:.8f}  "
                      f"{f.coupling:.6f}  {f.objective:.8f}")
    if args.response:
        print("g  four-cell response score")
        for g in args.couplings:
            print(f"{g:g}  {opposite_vacancies(4, g, args.beta):.10f}")


if __name__ == "__main__":
    main()
