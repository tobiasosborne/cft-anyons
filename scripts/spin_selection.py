"""Finite permutation-site example for A36 and F23–25.

A permutation lists the destination of each coordinate. Heights are bitmasks.
The seam d satisfies x[j + N] = d x[j]. The centre grade is d inverse.
Edges cost twice the Hamming distance, and sites use the cube Laplacian.
This keeps the scalar shifts of A36 (2). F23 subtracts them on the ring.
"""

from collections.abc import Iterator
from math import isfinite

Permutation = tuple[int, ...]
Word = tuple[int, ...]


def inverse(permutation: Permutation) -> Permutation:
    """Invert a zero-based coordinate permutation."""
    size = len(permutation)
    if set(permutation) != set(range(size)):
        raise ValueError("expected a permutation of zero-based coordinates")
    result = [0] * size
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def permute_height(height: int, permutation: Permutation) -> int:
    """Map a subset to its image under the given coordinate permutation."""
    if not 0 <= height < 1 << len(permutation):
        raise ValueError("height does not fit the coordinates")
    return sum(((height >> source) & 1) << target
               for source, target in enumerate(permutation))


def positive_shift(word: Word, seam: Permutation) -> Word:
    """Move the last height to the front, applying d inverse there."""
    if not word:
        raise ValueError("the ring is empty")
    return (permute_height(word[-1], inverse(seam)),) + word[:-1]


def full_turn(word: Word, seam: Permutation) -> Word:
    """Apply the N-fold positive shift."""
    backward = inverse(seam)
    return tuple(permute_height(height, backward) for height in word)


def group_action(word: Word, seam: Permutation,
                 group_element: Permutation) -> tuple[Permutation, Word]:
    """Apply T_h to a joint seam and word label."""
    if len(seam) != len(group_element):
        raise ValueError("permutations must act on the same coordinates")
    inverse(seam)
    backward = inverse(group_element)
    conjugated = tuple(group_element[seam[index]] for index in backward)
    return conjugated, tuple(permute_height(height, group_element) for height in word)


def cut_string(word: Word, seam: Permutation, group_element: Permutation,
               cut: int) -> tuple[Permutation, Word]:
    """Apply the bare F24 cut permutation, with no refinement collars.

    Its output seam is d g. The first cut heights transform by g inverse.
    """
    if not 0 <= cut <= len(word):
        raise ValueError("cut must lie between sites")
    if len(seam) != len(group_element):
        raise ValueError("permutations must act on the same coordinates")
    inverse(seam)
    backward = inverse(group_element)
    output_seam = tuple(seam[index] for index in group_element)
    prefix = tuple(permute_height(height, backward) for height in word[:cut])
    return output_seam, prefix + word[cut:]


def edge_energy(left: int, right: int, strength: float = 1.0) -> float:
    return 2 * strength * (left ^ right).bit_count()


def site_action(height: int, bits: int, strength: float = 1.0
                ) -> Iterator[tuple[int, float]]:
    """Yield the nonzero basis terms of the shifted one-site energy."""
    yield height, strength * bits
    for coordinate in range(bits):
        yield height ^ (1 << coordinate), -strength


def hamiltonian_action(word: Word, bits: int, seam: Permutation | None = None,
                       strength: float = 1.0) -> Iterator[tuple[Word, float]]:
    """Yield H acting on one basis word at equal site and bond strengths.

    Use seam=None for an open free strip and the identity permutation
    for the untwisted ring. Construction is sparse in the word basis.
    """
    if bits < 1:
        raise ValueError("a cube needs at least one coordinate")
    if not isfinite(strength) or strength <= 0:
        raise ValueError("strength must be finite and positive")
    if not word or any(not 0 <= height < 1 << bits for height in word):
        raise ValueError("word must contain heights in the chosen cube")
    diagonal = sum(edge_energy(left, right, strength)
                   for left, right in zip(word, word[1:]))
    if seam is not None:
        if len(seam) != bits:
            raise ValueError("seam must permute the chosen coordinates")
        inverse(seam)
        diagonal += edge_energy(word[-1], permute_height(word[0], seam), strength)
    yield word, diagonal + len(word) * bits * strength
    for site, height in enumerate(word):
        action = site_action(height, bits, strength)
        next(action)  # Its diagonal has already been included.
        for updated, coefficient in action:
            yield word[:site] + (updated,) + word[site + 1:], coefficient


def main() -> None:
    """Show the natural faithful S3 site and a sample twisted ring."""
    bits = 3
    seam = (1, 2, 0)
    word = (1, 2, 4, 0, 7, 3)
    print("S3 permutes three bits. Its height orbits are the four Hamming weights.")
    print("The empty and full masks are fixed by all of S3.")
    print("K|empty> has coefficients", dict(site_action(0, bits)))
    print("The coefficients at the singleton heights couple two unit copies.")
    print(f"Ring on seam {seam}, with heights {word}")
    print("Positive shift", positive_shift(word, seam))
    print("Full turn", full_turn(word, seam))
    column = dict(hamiltonian_action(word, bits, seam))
    print("Hamiltonian diagonal and support size", column[word], len(column))
    print("Bare cut through the first two sites", cut_string(word, seam, (1, 0, 2), 2))


if __name__ == "__main__":
    main()
