"""The exact orthogonal bank of F8.1 (research/ising-strip.md), N to 2N spins.

The switch here is smooth and symmetric with the stated plateaux, built from
exp(-1/x^2). The finite identities use only those two properties. The two-layer
circuit of F8.2 and its error estimates are not implemented.
"""


def switch(x):
    """Zero through 2/5, one from 3/5, with switch(1 - x) == 1 - switch(x)."""
    import math
    t = 10 * x - 5
    f = lambda u: math.exp(-u ** -2) if u > 0 else 0.0
    return f(1 + t) / (f(1 + t) + f(1 - t))


def cutoffs(x):
    """(c(x), s(x)) of F8 section 1."""
    import math
    angle = math.pi / 2 * switch(x)
    return math.cos(angle), math.sin(angle)


def wave(spins, p):
    """w_p of F6.2 on the 2*spins real strands, numbered from one."""
    import numpy as np
    length = 2 * spins + 1
    x = np.arange(1, length)
    phase = np.exp(1j * np.pi * p * x / length)
    return (phase - (-1.0) ** x * phase.conj()) / np.sqrt(2 * length)


def layout(spins):
    """Fine positions (from zero) of the retained strands and of the two detail strands."""
    import numpy as np
    start = 4 * np.arange(spins)
    return np.column_stack((start, start + 1)).ravel(), start + 2, start + 3


def open_bank(spins):
    """The real 4N x 4N matrix O, with inputs placed by layout(N)."""
    import numpy as np
    n, length = spins, 2 * spins + 1
    offsets = np.arange(n) + 0.5
    c, s = np.array([cutoffs(p / length) for p in offsets]).T
    direct = np.column_stack([wave(2 * n, p) for p in offsets])
    reflected = np.column_stack([wave(2 * n, length - p) for p in offsets])
    rotated = direct * c - reflected * s
    partners = direct * s + reflected * c
    details = np.column_stack((partners[:, 1:], wave(2 * n, length / 2)))
    j = np.arange(1, n + 1)
    sines = np.sqrt(2 / n) * np.sin(np.pi * np.outer(j - 0.5, j) / n)
    sines[:, -1] /= np.sqrt(2)
    images = details @ sines.T
    coarse = np.column_stack([wave(n, p) for p in offsets])
    retained, first, second = layout(n)
    bank = np.empty((4 * n, 4 * n))
    bank[:, retained] = 2 * (rotated @ coarse.conj().T).real
    bank[:, first] = np.sqrt(2) * images.real
    bank[:, second] = np.sqrt(2) * images.imag
    return bank
