"""Finite local recovery diagnostics (L78).

Use block coordinates in which the allowed algebra is a direct sum of
M_left tensor 1_right. Each pair (left, right) gives Hilbert dimensions,
including multiplicities. All traces use the ordinary matrix trace.
"""

import numpy as np


def local_blocks(matrix, blocks):
    """Trace out the right factors and omit the off-diagonal blocks."""
    matrix = np.asarray(matrix)
    blocks = tuple(blocks)
    size = sum(left * right for left, right in blocks)
    if not size or matrix.shape != (size, size):
        raise ValueError("matrix size must equal the sum of block dimensions")
    start = 0
    for left, right in blocks:
        if min(left, right) < 1:
            raise ValueError("block dimensions must be positive")
        stop = start + left * right
        entries = matrix[start:stop, start:stop].reshape(left, right, left, right)
        yield slice(start, stop), right, np.trace(entries, axis1=1, axis2=3)
        start = stop


def local_polar(matrix, blocks):
    """Return max Re tr(W* matrix) and a maximising local unitary W."""
    score = 0.0
    unitary = np.zeros_like(matrix, dtype=complex)
    for index, right, block in local_blocks(matrix, blocks):
        u, singular, vh = np.linalg.svd(block)
        unitary[index, index] = np.kron(u @ vh, np.eye(right))
        score += singular.sum()
    return score, unitary


def unitary_test(comparison, target, density, blocks):
    """L78 (2) for V, U and rho. V may have a kernel."""
    v = np.asarray(comparison)
    vu = v @ target
    cross = vu @ density @ v.conj().T
    score, unitary = local_polar(cross, blocks)
    b = np.trace(v @ density @ v.conj().T + vu @ density @ vu.conj().T).real
    return score, b - 2 * score, unitary


def exterior_distance(x, y, blocks):
    """L78 (3) for purified vector matrices x=VU sqrt(rho), y=V sqrt(rho).

    The reference column is retained along with each right factor.
    """
    blocks = tuple(blocks)
    rows = sum(left * right for left, right in blocks)
    if x.shape != y.shape or x.ndim != 2 or x.shape[0] != rows:
        raise ValueError("expected two equally shaped purification matrices")
    distance = 0.0
    start = 0
    for left, right in blocks:
        stop = start + left * right
        a, b = (z[start:stop].reshape(left, -1) for z in (x, y))
        difference = a.T @ a.conj() - b.T @ b.conj()
        distance += np.abs(np.linalg.eigvalsh(difference)).sum()
        start = stop
    return distance


def local_half_distance(delta, blocks):
    """Half the dual norm of a Hermitian difference on the local algebra."""
    return sum(np.abs(np.linalg.eigvalsh(block)).sum()
               for _, _, block in local_blocks(delta, blocks)) / 2


def projection_test(comparison, target, density, blocks):
    """L81 (1). Return the minimum error and a local binary measurement."""
    v = np.asarray(comparison)
    ve = v @ target
    vh = v - ve
    x = ve @ density @ ve.conj().T
    y = vh @ density @ vh.conj().T
    measurement = np.zeros_like(x, dtype=complex)
    error = np.trace(x + y).real / 2
    for index, right, block in local_blocks(x - y, blocks):
        eigenvalues, eigenvectors = np.linalg.eigh(block)
        keep = eigenvectors[:, eigenvalues > 0]
        measurement[index, index] = np.kron(keep @ keep.conj().T, np.eye(right))
        error -= np.abs(eigenvalues).sum() / 2
    return error, measurement
