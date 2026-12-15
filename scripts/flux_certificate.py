"""Integer proof checker for R21, the vacuum obstruction for linear energy filters.

Run python3 -B -m scripts.flux_certificate. No numerical packages or optimiser
are used. Each supplied file describes a local polynomial on n strands. A row
has a kind, a word in zero-based bond indices, and signed integer coefficients
for all its translates fitting in that interval. Divide by 100000. See
research/flux-obstruction.md for the passage from a finite inequality to F_1.
"""

from collections import defaultdict
from math import isqrt
from pathlib import Path


DEN = 100_000
Q = 10**22
DATA = Path(__file__).with_name("certificates")
# Name, Coxeter number, interval length, upper bound in hundredths before errors
CASES = (("fibonacci", 5, 11, 111), ("half_e8", 30, 10, 123))


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def dimensions(h, n):
    """Enclose [j] = sin(j pi/h) / sin(pi/h) in units of Q^(-2)."""
    unit = Q**2
    lo, hi = unit, 2 * unit
    while hi - lo > 1:
        x = (lo + hi) // 2
        # The integers are [j](x/unit) times unit**j.
        a, b = 0, unit
        for _ in range(2, h + 1):
            a, b = b, x * b - unit**2 * a
            if b <= 0:
                lo = x
                break
        else:
            hi = x
    # Enclose each path weight [j] by outward rounding of the recurrence.
    bounds = [(0, 0), (unit, unit)]
    for _ in range(2, min(h, n + 2)):
        a, b = bounds[-1]
        lower = lo * a // unit - bounds[-2][1]
        upper = (hi * b + unit - 1) // unit - bounds[-2][0]
        require(lower > 0, "positive path weights required")
        bounds.append((lower, upper))
    return bounds


def rounded_entry(dims, a, b, c):
    """Floor a lower bound for Q times sqrt([b][c])/[a], check upper error."""
    x = isqrt(Q**2 * dims[b][0] * dims[c][0] // dims[a][1]**2)
    require((x + 2)**2 * dims[a][0]**2 >= Q**2 * dims[b][1] * dims[c][1],
            "entry enclosure too wide")
    return x


def words(path, n):
    """Expand twice the real part of the polynomial, without dividing by DEN."""
    coefficients = defaultdict(int)
    mass = 0
    m = n - 1
    # S denotes the positive bond sum. T denotes the sum of the double brackets.
    sums = {"S": [(1, (i,)) for i in range(m)], "T": []}
    for i in range(m - 2):
        a, b, c = i, i + 1, i + 2
        sums["T"].extend([(1, (c, a, b)), (-1, (c, b, a)),
                          (-1, (a, b, c)), (1, (b, a, c))])

    def add(w, x):
        coefficients[w] += x
        coefficients[w[::-1]] += x

    for line in path.read_text().splitlines():
        kind, digits, *entries = line.split()
        offsets = tuple(map(int, digits))
        weights = list(map(int, entries))
        require(kind in ("U", "D", "S", "T") and min(offsets) == 0, "unknown row")
        require(len(weights) == m - max(offsets), "incorrect window length")
        if kind == "U":
            require(digits == "0", "the mean is a single bond")
            mass += sum(weights)
        elif kind == "D":
            require(sum(weights) == 0, "difference row must have zero sum")
        for j, x in enumerate(weights):
            if not x:
                continue
            w = tuple(j + r for r in offsets)
            if kind in sums:
                margin = 1 if kind == "S" else 3
                require(min(w) >= margin and max(w) < m - margin, "truncated commutator")
                for sign, v in sums[kind]:
                    if min(abs(a - b) for a in v for b in w) <= 1:
                        add(v + w, sign * x)
                        add(w + v, -sign * x)
            else:
                add(w, x)
    require(mass == DEN, "bond weights must sum to one")
    return {w: a for w, a in coefficients.items() if a}


def paths_by_endpoint(h, n):
    paths = [(1,)]
    for _ in range(n):
        paths = [p + (b,) for p in paths for b in (p[-1] - 1, p[-1] + 1) if 0 < b < h]
    groups = defaultdict(list)
    for p in paths:
        groups[p[-1]].append(p)
    return groups


def generators(paths, dims):
    """Integer columns of the rounded generators, with common denominator Q."""
    index = {p: j for j, p in enumerate(paths)}
    out = []
    for i in range(1, len(paths[0]) - 1):
        columns = []
        for p in paths:
            a = p[i - 1]
            column = []
            if a == p[i + 1]:
                for b in (a - 1, a + 1):
                    if 0 < b < len(dims):
                        q = p[:i] + (b,) + p[i + 1:]
                        column.append((index[q], rounded_entry(dims, a, b, p[i])))
            columns.append(column)
        out.append(columns)
    return out


def evaluate(polynomial, paths, dims):
    """Return the symmetric integer numerator and positive denominator exactly."""
    degree = max(map(len, polynomial))
    size = len(paths)
    bonds = generators(paths, dims)
    matrix = [[0] * size for _ in paths]
    for w, coeff in polynomial.items():
        factor = coeff * Q**(degree - len(w))
        for j in range(size):
            column = {j: factor}
            for letter in reversed(w):
                nxt = defaultdict(int)
                for k, z in column.items():
                    for i, t in bonds[letter][k]:
                        nxt[i] += t * z
                column = nxt
                if not column:
                    break
            for i, z in column.items():
                matrix[i][j] += z
    require(all(row[i] == matrix[i][j] for j, row in enumerate(matrix) for i in range(j)),
            "matrix must be symmetric")
    return matrix, 2 * DEN * Q**degree


def gram_check(matrix, den, bound):
    """Approximate bound/100 I - matrix/den by a rational Gram matrix.

    Acceptance uses only the exact residual row sums. The triangular factor
    is merely a convenient way of finding a Gram matrix with small error.
    """
    size = len(matrix)
    factor = [[0] * size for _ in matrix]
    errors = [0] * size
    for i, row in enumerate(matrix):
        for j in range(i + 1):
            a = (bound * den if i == j else 0) - 100 * row[j]
            residual = a * Q**2 - 100 * den * sum(
                factor[i][k] * factor[j][k] for k in range(j))
            if i == j:
                require(residual >= 0, "negative Gram pivot")
                factor[i][j] = isqrt(residual // (100 * den))
                require(factor[i][j] > 0, "zero Gram pivot")
            else:
                factor[i][j] = residual // (100 * den * factor[j][j])
            error = abs(residual - 100 * den * factor[i][j] * factor[j][j])
            errors[i] += error
            if i != j:
                errors[j] += error
    require(max(errors) * 10**6 < 100 * den * Q**2, "Gram residual exceeds tolerance")


def check(name, h, n, bound, path=None):
    if path is None:
        path = DATA / (name + ".txt")
    polynomial = words(path, n)
    # Each edge matrix differs by at most 4/Q in operator norm. Both
    # operators have norm at most 3. Telescope across the expanded words.
    loss = sum(abs(x) * len(w) * 3**(len(w) - 1) * 4 for w, x in polynomial.items())
    require(loss * 10**6 < 2 * DEN * Q, "rounding error exceeds tolerance")
    dims = dimensions(h, n)
    lo, hi = dims[2]
    # (d+1/d)/2 > bound/100 + 1/200, a strict gap before the two errors.
    unit = Q**2
    require(100 * (lo * hi + unit**2) > (2 * bound + 1) * hi * unit, "trial bound")
    groups = paths_by_endpoint(h, n)
    for paths in groups.values():
        matrix, den = evaluate(polynomial, paths, dims)
        gram_check(matrix, den, bound)
    return {a: len(group) for a, group in sorted(groups.items())}


if __name__ == "__main__":
    for case in CASES:
        blocks = check(*case)
        print(case[0], "verified, endpoint dimensions", blocks)
