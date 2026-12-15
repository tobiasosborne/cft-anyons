"""Finite-size diagnostics for the antiferromagnetic Fibonacci chain.

Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -B -m scripts.golden_chain 8 10 12 14 16 18 20.
Lengths count tau strands. The basis is the full periodic fusion-path space,
with a marked cut and matching endpoint labels. The total-unit dimension is
reported separately. The unit of energy is the coefficient of a vacuum
projector in H = -sum_i P_i.

The tricritical Ising comparison is a finite-size diagnostic, with the
benchmark spectrum in Feiguin et al., Figure 4 and Eq. (8),
https://arxiv.org/pdf/cond-mat/0612341v1#page=3. The Fourier probes select
nonnegligible spectral weight at finite size. They do not determine the
topological charge or construct scaling embeddings or a continuum net.
"""

from argparse import ArgumentParser
from dataclasses import dataclass
from math import log, pi, sqrt


PHI = (1 + sqrt(5)) / 2
ENERGY_TOL = 1e-8
WEIGHT_TOL = 1e-10


def fusion_dimensions(length):
    """Return dimensions of the closed paths and Hom(1, tau**length)."""
    if length < 2:
        raise ValueError("a ring needs at least two strands")
    # Multiplication by tau has matrix ((0, 1), (1, 1)). After length
    # steps the first column has the unit and tau multiplicities.
    unit, tau = 1, 0
    for _ in range(length):
        unit, tau = tau, unit + tau
    return 2 * unit + tau, unit


def closed_paths(length):
    """List the periodic paths as bit sets of positions labelled 1."""
    if length < 2:
        raise ValueError("a ring needs at least two strands")
    # Track paths without and with a 1 at the last site, respectively.
    vacant, occupied = [0], [1]
    for site in range(1, length):
        vacant, occupied = vacant + occupied, [path | (1 << site) for path in vacant]
    return sorted(vacant + [path for path in occupied if not path & 1])


class GoldenChain:
    """Sparse real Temperley–Lieb projectors in the periodic path basis."""

    def __init__(self, length):
        import numpy as np
        from scipy.sparse import csr_matrix

        if length < 4 or length % 2:
            raise ValueError("use an even number of strands, at least four")
        self.length = length
        self.paths = np.array(closed_paths(length), dtype=np.int64)
        self._indices = np.arange(len(self.paths))
        self._matrix = csr_matrix

    def bond(self, site):
        import numpy as np

        site %= self.length
        left = (self.paths >> ((site - 1) % self.length)) & 1
        centre = (self.paths >> site) & 1
        right = (self.paths >> ((site + 1) % self.length)) & 1
        both_tau = (left == 0) & (right == 0)
        both_unit = (left == 1) & (right == 1)

        # With outer tau, the vacuum column on the middle labels (1, tau)
        # is (phi**-1, phi**-1/2). With outer 1 it is the sole middle tau.
        diagonal = np.where(both_tau, np.where(centre, PHI**-2, PHI**-1), both_unit)
        diagonal_indices = self._indices[diagonal != 0]
        columns = self._indices[both_tau]
        rows = np.searchsorted(self.paths, self.paths[both_tau] ^ (1 << site))
        values = np.concatenate((diagonal[diagonal_indices], np.full(len(rows), PHI**-1.5)))
        return self._matrix(
            (values, (np.concatenate((diagonal_indices, rows)),
                      np.concatenate((diagonal_indices, columns)))),
            shape=(len(self.paths), len(self.paths)),
        )

    def hamiltonian(self):
        return -sum(self.bond(site) for site in range(self.length))

    def fourier_bonds(self, momentum, vector):
        """Apply sum_i exp(2 pi i momentum i / L) P_i to a vector."""
        import numpy as np

        phases = np.exp(2j * pi * momentum * np.arange(self.length) / self.length)
        return sum(phase * (self.bond(site) @ vector) for site, phase in enumerate(phases))


@dataclass(frozen=True)
class ProbeLevel:
    gap: float
    weight: float
    multiplicity: int


def probe_level(energies, vectors, probe, *, weight_tol=WEIGHT_TOL, complete=False):
    """Use the weight of the whole resolved energy eigenspace, |P_E probe|**2.

    When the spectrum is truncated, discard the highest returned group of
    eigenvalues because its degeneracy could extend outside the window.
    """
    import numpy as np

    weights = np.abs(vectors.conj().T @ probe)**2
    cutoff = weight_tol * np.vdot(probe, probe).real
    start = 0
    while start < len(energies):
        stop = np.searchsorted(energies, energies[start] + ENERGY_TOL)
        if stop == len(energies) and not complete:
            break
        weight = weights[start:stop].sum()
        if start > 0 and weight > cutoff:
            gap = float(energies[start:stop].mean() - energies[0])
            return ProbeLevel(gap, float(weight), int(stop - start))
        start = stop
    return None


@dataclass(frozen=True)
class Diagnostic:
    length: int
    dimension: int
    unit_dimension: int
    ground_energy: float
    first_gap: float
    staggered: ProbeLevel
    spin_two: ProbeLevel

    @property
    def local_amplitude(self):
        return sqrt(self.staggered.weight) / self.length

    @property
    def velocity(self):
        """Velocity estimate if the spin-two probe gap has scaling dimension two."""
        return self.length * self.spin_two.gap / (4 * pi)


def diagnose(length, *, levels=24, weight_tol=WEIGHT_TOL):
    import numpy as np
    from scipy.sparse.linalg import eigsh

    if levels < 4 or not 0 < weight_tol < 1:
        raise ValueError("use at least four eigenvalues and a relative weight tolerance in (0, 1)")
    chain = GoldenChain(length)
    hamiltonian = chain.hamiltonian()
    dimension = len(chain.paths)
    complete = dimension <= max(64, levels)
    if complete:
        energies, vectors = np.linalg.eigh(hamiltonian.toarray())
    else:
        start = np.random.default_rng(42).standard_normal(dimension)
        energies, vectors = eigsh(hamiltonian, k=levels, which="SA", tol=1e-12,
                                  ncv=min(dimension, 4 * levels), v0=start)
        order = np.argsort(energies)
        energies, vectors = energies[order], vectors[:, order]

    residuals = np.linalg.norm(hamiltonian @ vectors - vectors * energies, axis=0)
    if max(residuals) >= ENERGY_TOL / 10 or energies[1] - energies[0] <= ENERGY_TOL:
        raise ValueError("the eigensolver did not resolve an isolated ground state and low levels")
    ground = vectors[:, 0]
    staggered, spin_two = (
        probe_level(energies, vectors, chain.fourier_bonds(momentum, ground),
                    weight_tol=weight_tol, complete=complete)
        for momentum in (length // 2, 2)
    )
    if staggered is None or spin_two is None:
        raise ValueError("no resolved probe level in the spectrum window; increase --levels")
    _, unit_dimension = fusion_dimensions(length)
    return Diagnostic(length, dimension, unit_dimension, float(energies[0]),
                      float(energies[1] - energies[0]), staggered, spin_two)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("lengths", type=int, nargs="*", default=list(range(8, 21, 2)))
    parser.add_argument("--levels", type=int, default=24)
    parser.add_argument("--weight-tol", type=float, default=WEIGHT_TOL)
    parser.add_argument("--conformal-fit", action="store_true",
                        help="compare conditional velocity and central-charge estimates")
    args = parser.parse_args()
    diagnostics = [diagnose(length, levels=args.levels, weight_tol=args.weight_tol)
                   for length in sorted(set(args.lengths))]
    print(" L  paths   unit       E0/L   full gap     pi gap   gap ratio    sqrt(w)/L   exponent")
    previous = None
    for result in diagnostics:
        exponent = "-"
        if previous is not None:
            exponent = f"{-log(result.local_amplitude / previous.local_amplitude) / log(result.length / previous.length):.4f}"
        print(f"{result.length:2} {result.dimension:6} {result.unit_dimension:6}"
              f" {result.ground_energy / result.length:11.7f} {result.first_gap:10.7f}"
              f" {result.staggered.gap:10.7f} {result.staggered.gap / result.first_gap:10.6f}"
              f" {result.local_amplitude:12.8f} {exponent:>10}")
        previous = result
    print("Tricritical Ising gap-ratio benchmark 35/3 = 11.666667.")
    if args.conformal_fit:
        print("Assuming a dimension-two stress excitation and")
        print("E0(L)/L = e_inf - pi*v*c/(6*L**2) + o(L**-2):")
        print(" L  spin-two gap  multiplicity     spin-two weight          v    two-size c")
        previous = None
        for result in diagnostics:
            central = "-"
            if previous is not None:
                vc = 6 / pi * (result.ground_energy / result.length
                               - previous.ground_energy / previous.length)
                vc /= previous.length**-2 - result.length**-2
                central = f"{vc / result.velocity:.6f}"
            print(f"{result.length:2} {result.spin_two.gap:13.8f} {result.spin_two.multiplicity:13}"
                  f" {result.spin_two.weight:19.8f} {result.velocity:10.6f} {central:>13}")
            previous = result


if __name__ == "__main__":
    main()
