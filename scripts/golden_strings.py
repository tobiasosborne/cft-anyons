"""Small Fibonacci rings with a closed line, a cut line and two endpoints.

Run python3 -B -m scripts.golden_strings 6 8 10. Heights are numbered from
zero, and bit one denotes the tensor unit as in scripts.golden_chain.
All matrices are dense or small sparse finite checks. No continuum fit.
"""

from argparse import ArgumentParser
from math import sqrt

from scripts.golden_chain import GoldenChain, PHI, closed_paths


def _entry(a, b, c, z):
    """F^(tau a tau)_z[c,b] for admissible paths, zero if a vertical edge fails."""
    if (a and c) or (b and z):
        return 0.
    if a or z:
        return 1.
    if b != c:
        return 1 / sqrt(PHI)
    return (1 if b else -1) / PHI


def loop(chain):
    """Contract the closed tau line directly, using the product of F entries."""
    import numpy as np

    n = chain.length
    states = [[(int(path) >> i) & 1 for i in range(n)] for path in chain.paths]
    result = np.empty((len(states), len(states)))
    for row, y in enumerate(states):
        for col, x in enumerate(states):
            value = 1.
            for i in range(n):
                j = (i + 1) % n
                value *= _entry(x[i], x[j], y[i], y[j])
                if not value:
                    break
            result[row, col] = value
    return result


def move(length):
    """Unitary moving a marked tau defect forward by one edge in the cut frame.

    A twisted path is (a,b,...,c) with c in tau x a. The next one is
    (b,...,c,z). The dual, unitary F matrix uses b,c as exterior heights.
    """
    from scipy.sparse import csr_matrix

    paths = closed_paths(length + 1)
    rank = {path: i for i, path in enumerate(paths)}
    rows, cols, values = [], [], []
    for col, path in enumerate(paths):
        a, b, c = path & 1, (path >> 1) & 1, path >> length
        for z in range(2):
            new = (path >> 1) | (z << length)
            if new in rank:
                rows.append(rank[new])
                cols.append(col)
                values.append(_entry(b, z, a, c))
    return csr_matrix((values, (rows, cols)), shape=(len(paths), len(paths)))


def junction(chain, site):
    """Emit a tau in the tau-to-tau channel at a marked gap, in its cut frame."""
    from scipy.sparse import csr_matrix

    n = chain.length
    rank = {path: i for i, path in enumerate(closed_paths(n + 1))}
    site %= n
    paths = [int(x) for x in chain.paths]
    cols = [i for i, x in enumerate(paths) if not ((x >> site) & 1)]
    # Rotate the gap to bit zero and append a repeated tau at the incoming end.
    rows = [rank[(paths[i] >> site) | ((paths[i] % (1 << site)) << (n - site))]
            for i in cols]
    return csr_matrix(([1.] * len(rows), (rows, cols)), shape=(len(rank), len(paths)))


def segment(chain, start, steps):
    """Emit at start and absorb at start+steps via the chosen junctions."""
    if not 0 < steps < chain.length:
        raise ValueError("use a proper directed arc of at least one edge")
    shift = move(chain.length)
    left = junction(chain, start)
    for _ in range(steps):
        left = shift @ left
    return (junction(chain, start + steps).T @ left).toarray()


def example(n):
    import numpy as np

    chain = GoldenChain(n)
    line = loop(chain)
    identity = np.eye(len(chain.paths))
    vacuum = (line + identity / PHI) / sqrt(5)
    charged = identity - vacuum
    energies, vectors = np.linalg.eigh(chain.hamiltonian().toarray())
    ground = vectors[:, 0]
    pair = segment(chain, 0, n // 2)
    excited = pair @ ground
    first = vectors[:, abs(energies - energies[1]) < 1e-8]
    return (n, round(np.trace(vacuum)), round(np.trace(charged)),
            np.linalg.norm(charged @ excited)**2,
            np.linalg.norm(first.T @ charged @ excited)**2)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("sizes", type=int, nargs="*", default=[6, 8, 10])
    sizes = parser.parse_args().sizes
    if any(n < 4 or n > 12 or n % 2 for n in sizes):
        parser.error("this dense diagnostic uses even lengths from 4 to 12")
    print(" L   rank(1)  rank(tau)   charged weight   charged first-level weight")
    for n in sizes:
        _, a, b, weight, first = example(n)
        print(f"{n:2d} {a:9d} {b:10d} {weight:16.9g} {first:28.9g}")


if __name__ == "__main__":
    main()
