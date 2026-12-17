"""Finite diagnostics for A15–A17 on the even-based E8 path ring.

    OPENBLAS_NUM_THREADS=1 python3 -B -m scripts.annulus_search

The optional --cells 3 diagonalises a 3951 by 3951 fine Hamiltonian.
All thermal traces include every eigenvalue. No large-size extrapolation.
"""

from argparse import ArgumentParser
from dataclasses import dataclass
from math import cos, sin, sqrt

import numpy as np
from scipy.sparse import csr_matrix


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

    def spectrum(self, g, beta):
        """Use H = -N sum(p+gq), with N the cell count on a unit circle."""
        if not np.isfinite(beta) or beta <= 0 or not np.isfinite(g):
            raise ValueError("use a finite coupling and positive finite beta")
        h = -self.cells*(sum(self.internal) + g*sum(self.boundary))
        eigenvalues, vectors = np.linalg.eigh(h.toarray())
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
        """One disjoint layer on the pairs (old cell, new cell)."""
        lam = self.d**-2
        for j in range(1, self.cells, 2):
            p, q = self.internal[j], self.boundary[j]
            skew = (q @ p - p @ q)/sqrt(lam*(1-lam))
            first = skew @ v
            v = v + sin(angle)*first + (1-cos(angle))*(skew @ first)
        return v


def compare(cells, g, beta, angles):
    """Reuse the two complete spectra for any list of refinement angles."""
    coarse, fine = HalfE8(cells), HalfE8(2*cells)
    c, u = coarse.spectrum(g, beta)
    f, w = fine.spectrum(g, beta)
    inserted = fine.insert(coarse) @ u
    return [step(c, f, w.T @ fine.rotate(inserted, a)) for a in angles]


def opposite_vacancies(cells, g, beta):
    """Finite A16 score for two vacancy probes, with no tail estimate."""
    ring = HalfE8(cells)
    roots, u = ring.spectrum(g, beta)
    return response((u*roots) @ u.T, ring.internal[0].toarray(),
                    ring.internal[cells//2].toarray())


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cells", type=int, choices=(2, 3), default=2)
    parser.add_argument("--beta", type=float, default=1.)
    parser.add_argument("--couplings", type=float, nargs="+", default=(0., 1.))
    parser.add_argument("--angles", type=float, nargs="+", default=(0., .25, .55))
    parser.add_argument("--response", action="store_true",
                        help="also measure opposite vacancies on four cells")
    args = parser.parse_args()
    print(f"cells {args.cells} -> {2*args.cells}  beta {args.beta}")
    print("g  angle  overlap  compressed  escape  missed")
    for g in args.couplings:
        results = compare(args.cells, g, args.beta, args.angles)
        for a, s in zip(args.angles, results):
            print(f"{g:g}  {a:g}  {s.overlap:.8f}  {s.compressed:.8f}  "
                  f"{s.escape:.8f}  {s.missed:.8f}")
    if args.response:
        print("g  four-cell response score")
        for g in args.couplings:
            print(f"{g:g}  {opposite_vacancies(4, g, args.beta):.10f}")


if __name__ == "__main__":
    main()
