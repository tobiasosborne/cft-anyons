"""PR75: local isolation of the occupied Haagerup biunitary, modulo phases.

All linear algebra is over F_157. At a specialization, a complex entry is
stored as its values at the two roots of i^2 = -1. Conjugation swaps them.
Run with: python3 -B -m scripts.biunitary_certificate
"""

from itertools import combinations_with_replacement, product
from math import comb

import numpy as np

from scripts import haagerup_lift as lift
from scripts import haagerup_overlap as overlap


if not __debug__:
    raise RuntimeError("Run the biunitary certificate without -O so its assertions are enabled.")


PRIME = 157
INDICES = range(3)
TOTALS = range(6)
WIDTHS = (1, 1, 1, 3, 3, 3)
ENTRY_COUNT = sum(width**2 for width in WIDTHS)
PHASE_ROWS = (0, 0, 0, 1, 2)
PHASE_COLS = (0, 1, 2, 0, 0)


def reciprocal(value):
    return pow(int(value) % PRIME, -1, PRIME)


def scalar_modulo(value, s, v):
    result = 0
    for mask, coefficient in value:
        assert mask in (0, 1, 4, 5)
        monomial = (s if mask & 1 else 1) * (v if mask & 4 else 1)
        result += coefficient.numerator * reciprocal(coefficient.denominator) * monomial
    return result % PRIME


def specializations():
    """Enumerate all possible reductions of the four algebraic generators."""
    i_roots = [i for i in range(PRIME) if (i*i + 1) % PRIME == 0]
    s_roots = [s for s in range(PRIME) if (s*s - 13) % PRIME == 0]
    assert len(i_roots) == len(s_roots) == 2
    for s in s_roots:
        v_roots = [v for v in range(PRIME) if (v*v - 6 - 6*s) % PRIME == 0]
        coefficients = [scalar_modulo(c, s, 0) for c in lift.MODULUS] + [1]
        q_roots = [q for q in range(1, PRIME) if q != 1 and pow(q, 13, PRIME) == 1
                   and sum(c * pow(q, k, PRIME) for k, c in enumerate(coefficients)) % PRIME == 0]
        assert len(v_roots) == 2
        assert len(q_roots) == 6
        for v, q, i in product(v_roots, q_roots, i_roots):
            yield s, v, q, i


def chart_data(s, v, q):
    """The HJ10 bend data and the six occupied HJ20 blocks."""
    d = (3 + s) * reciprocal(2) % PRIME
    inverse_dimension = reciprocal(d)
    associator = np.array([[scalar_modulo(a, s, v) for a in row]
                           for row in overlap.TABLE], dtype=np.int64)

    def evaluate(entry, root):
        return sum(scalar_modulo(c, s, v) * pow(root, k, PRIME)
                   for k, c in enumerate(entry)) % PRIME

    blocks = []
    for total, width in enumerate(WIDTHS):
        incoming = range(3, 6) if width == 3 else (3 + total,)
        outgoing = range(3, 6) if width == 3 else (3 + (-total) % 3,)
        blocks.append(np.array([[
            [evaluate(lift.crossing(3, total, a, b), root) for b in outgoing]
            for a in incoming] for root in (q, reciprocal(q))], dtype=np.int64))
    return associator, inverse_dimension, blocks


def row_reduce(matrix, column_limit):
    """Return reduced rows, using only the first column_limit for pivots."""
    reduced = matrix.copy() % PRIME
    pivots = []
    for col in range(column_limit):
        row = len(pivots)
        candidate = next((idx for idx in range(row, len(reduced)) if reduced[idx, col]), None)
        if candidate is None:
            continue
        reduced[[row, candidate]] = reduced[[candidate, row]]
        reduced[row] = reduced[row] * reciprocal(reduced[row, col]) % PRIME
        scalars = reduced[:, col].copy()
        scalars[row] = 0
        reduced = (reduced - scalars[:, None] * reduced[row]) % PRIME
        pivots.append(col)
    return reduced, pivots


def residual_cubics(s, v, q, i):
    associator, inverse_dimension, endpoint = chart_data(s, v, q)

    def adjoint(block):
        return block[::-1].transpose(0, 2, 1)

    def components(entries):
        real = (entries[0] + entries[1]) * reciprocal(2)
        imaginary = (entries[0] - entries[1]) * reciprocal(2*i)
        return np.concatenate((real, imaginary)) % PRIME

    def flatten(blocks):
        return components(np.concatenate([block.reshape((2, -1)) for block in blocks], axis=1))

    def decode(coordinates):
        blocks = []
        start = 0
        for width in WIDTHS:
            end = start + width**2
            real = coordinates[start:end]
            imaginary = coordinates[ENTRY_COUNT+start:ENTRY_COUNT+end]
            blocks.append(np.array([real+i*imaginary, real-i*imaginary])
                          .reshape((2, width, width)) % PRIME)
            start = end
        return blocks

    def turn(blocks):
        bent = []
        for a in INDICES:
            mixed = sum(blocks[3+k][:, a, (-a) % 3] for k in INDICES)
            bent.append(blocks[a] * inverse_dimension + mixed.reshape((2, 1, 1)))
        for m in INDICES:
            block = np.zeros((2, 3, 3), dtype=np.int64)
            for a, b in product(INDICES, repeat=2):
                index = (a+b) % 3
                block[:, a, b] = sum(associator[index, (k+m) % 3] * blocks[3+k][:, a, b]
                                     for k in INDICES)
                if index == 0:
                    block[:, a, b] += inverse_dimension * blocks[a][:, 0, 0]
            bent.append(block)
        return [block % PRIME for block in bent]

    def gram(left, right):
        return [(left[t] @ adjoint(right[t])) % PRIME for t in TOTALS]

    def phase_gauge(blocks):
        products = (blocks[3][:, PHASE_ROWS, PHASE_COLS]
                    * endpoint[3][::-1, PHASE_ROWS, PHASE_COLS])
        return components(products)[len(PHASE_ROWS):]

    def output(direct, bent, gauge):
        return np.concatenate((flatten(direct), flatten(bent), gauge)) % PRIME

    bent_endpoint = turn(endpoint)
    identity = [np.stack([np.eye(width, dtype=np.int64)] * 2) for width in WIDTHS]
    assert np.array_equal(flatten(gram(endpoint, endpoint)), flatten(identity))
    assert np.array_equal(flatten(gram(bent_endpoint, bent_endpoint)), flatten(identity))
    assert np.all(endpoint[3][0, PHASE_ROWS, PHASE_COLS]
                  * endpoint[3][1, PHASE_ROWS, PHASE_COLS] % PRIME)

    def linear(coordinates):
        direct = decode(coordinates)
        bent = turn(direct)
        direct_derivative = [a+b for a, b in zip(gram(direct, endpoint), gram(endpoint, direct))]
        bent_derivative = [a+b for a, b in zip(gram(bent, bent_endpoint), gram(bent_endpoint, bent))]
        return output(direct_derivative, bent_derivative, phase_gauge(direct))

    def quadratic(left, right):
        return output(gram(left, right), gram(turn(left), turn(right)),
                      np.zeros(len(PHASE_ROWS), dtype=np.int64))

    size = 2*ENTRY_COUNT
    basis = np.eye(size, dtype=np.int64)
    jacobian = np.stack([linear(coordinates) for coordinates in basis], axis=1)
    augmented = np.concatenate((jacobian, np.eye(len(jacobian), dtype=np.int64)), axis=1)
    reduced, pivots = row_reduce(augmented, size)
    rank = len(pivots)
    assert rank == 56
    row_operations = reduced[:, size:]
    free_columns = sorted(set(range(size)) - set(pivots))
    free = range(len(free_columns))
    first = []
    for col in free_columns:
        coordinates = basis[col].copy()
        coordinates[pivots] = -reduced[:rank, col] % PRIME
        first.append(decode(coordinates))

    second = {}
    for a, b in combinations_with_replacement(free, 2):
        forcing = quadratic(first[a], first[b])
        if a != b:
            forcing += quadratic(first[b], first[a])
        assert not np.any(row_operations[rank:] @ forcing % PRIME)
        coordinates = np.zeros(size, dtype=np.int64)
        coordinates[pivots] = -(row_operations[:rank] @ forcing) % PRIME
        second[a, b] = decode(coordinates)

    cubic_monomials = list(combinations_with_replacement(free, 3))
    forcing = np.zeros((len(jacobian), len(cubic_monomials)), dtype=np.int64)
    for (a, first_term), (pair, second_term) in product(enumerate(first), second.items()):
        monomial = tuple(sorted((a,) + pair))
        column = cubic_monomials.index(monomial)
        forcing[:, column] += quadratic(first_term, second_term) + quadratic(second_term, first_term)
    remaining = row_operations[rank:] @ forcing % PRIME
    cubics, cubic_pivots = row_reduce(remaining, len(cubic_monomials))
    assert len(cubic_pivots) == 4
    return free, cubic_monomials, cubics[:len(cubic_pivots)]


def check_degree_nine(free, cubic_monomials, cubics):
    """Check that the degree-six multiples span the degree-nine monomials."""
    degree_nine = {monomial: idx for idx, monomial in
                   enumerate(combinations_with_replacement(free, 9))}
    rows = []
    for multiplier in combinations_with_replacement(free, 6):
        columns = [degree_nine[tuple(sorted(multiplier + monomial))]
                   for monomial in cubic_monomials]
        for cubic in cubics:
            row = np.zeros(len(degree_nine), dtype=np.int64)
            row[columns] = cubic
            rows.append(row)
    _, pivots = row_reduce(np.array(rows), len(degree_nine))
    assert len(pivots) == len(degree_nine) == comb(12, 3) == 220


def main():
    count = 0
    for s, v, q, i in specializations():
        check_degree_nine(*residual_cubics(s, v, q, i))
        count += 1
    assert count == 48
    print(f"{count} specializations: Jacobian rank 56, no quadratic residual, "
          "four residual cubics, degree-nine rank 220.")


if __name__ == "__main__":
    main()
