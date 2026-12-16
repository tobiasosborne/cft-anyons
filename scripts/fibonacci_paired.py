"""Finite matrices for the paired Fibonacci walkthrough.

Use the neutral left comb, with labels 0 (unit) and 1 (tau). Occupied
positions and the ordered fusion word are separate indices. No fermions
or continuum input are used to diagonalise the finite Hamiltonian.
"""
import argparse
from functools import lru_cache
from itertools import combinations
from math import comb, pi, sin, sqrt

import numpy as np


PHI = (1+sqrt(5))/2
F = np.array([[1/PHI, 1/sqrt(PHI)], [1/sqrt(PHI), -1/PHI]])


@lru_cache(None)
def paths(p):
    """Output after each occupied slot, including the initial and final unit."""
    words = [(0,)]
    for _ in range(p):
        words = [(*word, out) for word in words for out in (0, 1) if word[-1] or out]
    return tuple(word for word in words if word[-1] == 0)


@lru_cache(None)
def right_bend(p):
    """Move the last tau to the front by bending, then reassociate into a left comb."""
    words = paths(p)
    c = np.ones((len(words), len(words)))
    for i, out in enumerate(words):
        for j, old in enumerate(words):
            # tau (old[k-1] tau) -> (tau old[k-1]) tau at fixed out[k+1].
            # Every one-dimensional F-matrix in this gauge is +1.
            for k in range(p-1, 1, -1):
                if not (old[k-1] or out[k]):
                    c[i, j] = 0
                    break
                if old[k-1] and out[k+1]:
                    c[i, j] *= F[out[k], old[k]]
    return c


def pair(p, start):
    """Projection to the unit on an adjacent pair away from the seam."""
    out = np.zeros((len(paths(p)),)*2)
    k = start+1
    for i, a in enumerate(paths(p)):
        if a[k-1] != a[k+1]:
            continue
        v = F[:, 0] if a[k-1] else (0., 1.)
        for j, b in enumerate(paths(p)):
            if a[:k] == b[:k] and a[k+1:] == b[k+1:]:
                out[i, j] = v[a[k]]*v[b[k]]
    return out


@lru_cache(None)
def triples(p):
    """All occupied-word q3 matrices, including the two seam translates."""
    if p < 3:
        return ()
    a, b, c = pair(p, 0), pair(p, 1), right_bend(p)
    q = np.eye(len(c))-(a+b-a@b-b@a)/(1-PHI**-2)
    qs = []
    for _ in range(p):
        qs.append(q)
        q = c@q@c.T
    return tuple(qs)


def dimension(n, p):
    return comb(n, p)*len(paths(p))


def block(n, p, penalty=1.):
    """Sparse fixed-occupation Hamiltonian in position-major order."""
    from scipy.sparse import coo_matrix

    if n < 4 or p < 0 or p > n:
        raise ValueError("use n >= 4 and 0 <= p <= n")
    states = {word: i for i, word in enumerate(combinations(range(n), p))}
    c, qs = right_bend(p), triples(p)
    unit = np.eye(len(c))
    rows, cols, coeffs = [], [], []

    def insert(i, j, a):
        r, s = np.nonzero(np.abs(a) > 2e-13)
        rows.extend(i*len(c)+r)
        cols.extend(j*len(c)+s)
        coeffs.extend(a[r, s])

    for word, j in states.items():
        diag = np.zeros_like(unit)
        for k, x in enumerate(word):
            y = (x+1) % n
            if y not in word:
                other = tuple(sorted((*word[:k], *word[k+1:], y)))
                i = states[other]
                hop = -c if y == 0 else -unit
                insert(i, j, hop)
                insert(j, i, hop.T)
            elif (x+2) % n in word:
                diag += penalty*qs[k]
        insert(j, j, diag)
    size = dimension(n, p)
    return coo_matrix((coeffs, (rows, cols)), shape=(size, size)).tocsr()


def low_levels(n, penalty=1., count=10):
    """First few levels of each nonempty particle block, then merged."""
    from scipy.sparse.linalg import eigsh

    if n % 4 or n < 4 or count < 1:
        raise ValueError("use 4 | n, n >= 4 and a positive level count")
    records = []
    for p in range(n+1):
        m = dimension(n, p)
        if not m:
            continue
        h = block(n, p, penalty)
        if m <= max(256, count+1):
            values = np.linalg.eigvalsh(h.toarray())[:count]
        else:
            rng = np.random.default_rng(42+p)
            values = eigsh(h, k=min(count+6, m-1), which="SA", v0=rng.normal(size=m),
                           return_eigenvectors=False, tol=1e-12)
        records.extend((float(e), p) for e in values)
    return sorted(records)[:count]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=[4, 8, 12], nargs="?", default=8)
    parser.add_argument("--penalty", type=float, default=1.)
    parser.add_argument("--levels", type=int, default=10)
    args = parser.parse_args()
    n = args.n
    levels = low_levels(n, args.penalty, args.levels)
    print(f"{n} sites, total dimension {sum(dimension(n, p) for p in range(n+1))}")
    print(" p        energy       scaled gap")
    for e, p in levels:
        print(f"{p:2d}  {e:13.9f}    {(e-levels[0][0])*n/(4*pi):11.8f}")
    print(f"Sea reference {-2/sin(pi/n):.9f}")


if __name__ == "__main__":
    main()
