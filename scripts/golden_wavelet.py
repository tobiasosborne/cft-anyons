"""Finite golden-chain comparison of cup insertion and local gate sweeps.

Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
and python3 -B -m scripts.golden_wavelet.
Use --replay to load the 24-layer joint fit from F2 without optimisation.

Angles are fitted on one finite volume, either to the vacuum alone or also
to the staggered band and the Hamiltonian residuals. All held-out comparisons
use frozen angles. The staggered probe and its spectral
projection are computed independently at each size. This tests states of a
finite periodic fusion-path model and supplies no continuum scaling estimate.
"""

from argparse import ArgumentParser
from dataclasses import dataclass
from math import cos, sin, sqrt

from scripts.golden_chain import ENERGY_TOL, PHI, GoldenChain, probe_level


R = 1 / PHI
KAPPA = R * sqrt(1 - R * R)

# The finite L = 8 joint fit in F2, rounded to ten significant digits.
# Replaying it avoids dependence on the optimiser's stopping point.
JOINT_24 = (
    -0.004717826357, 0.005415147324, -0.003020836924, -0.3543131095,
    -0.3374560885, -0.04138970579, -0.04734502088, -0.4094321311,
    0.2079488713, -0.06360386361, 0.2031206924, 0.4625444743,
    -0.07097237009, 0.2887338552, 0.1343295006, -0.05746296788,
    0.04768422886, -0.08271757586, 0.3013210843, 0.06223948984,
    0.03081031182, 0.02163864879, -0.2101648099, -0.03478486354,
)


def cup_insertion(coarse, fine):
    """Keep two edges, then add a normalised cup, around the whole circle."""
    import numpy as np
    from scipy.sparse import csr_matrix

    if fine.length != 2 * coarse.length:
        raise ValueError("cup insertion doubles the coarse ring")
    paths = fine.paths
    allowed = np.ones(len(paths), dtype=bool)
    old = np.zeros_like(paths)
    amplitudes = np.ones(len(paths))
    for cell in range(coarse.length // 2):
        offset = 4 * cell
        a = (paths >> (offset + 2)) & 1
        b = (paths >> (offset + 3)) & 1
        ending = (paths >> ((offset + 4) % fine.length)) & 1
        allowed &= a == ending
        old |= ((paths >> offset) & 3) << (2 * cell)
        # A bit is the unit label. The d_b / (phi d_a) normalisation
        # is the ordinary Perron-vector rule for a closed two-edge path.
        amplitudes *= np.where(a, 1, np.where(b, R, sqrt(R)))
    rows = np.flatnonzero(allowed)
    columns = np.searchsorted(coarse.paths, old[allowed])
    return csr_matrix((amplitudes[allowed], (rows, columns)),
                      shape=(len(paths), len(coarse.paths)))


class Sweep:
    """Successive residues 0, 1, 2, 3 mod four for the height between edges i-1 and i."""

    def __init__(self, chain):
        if chain.length % 4:
            raise ValueError("the fine length must be divisible by four")
        self.length = chain.length
        bonds = [chain.bond(site) for site in range(chain.length)]
        self.layers = [[] for _ in range(4)]
        for site, p in enumerate(bonds):
            other = bonds[(site + 1) % chain.length]
            generator = (p @ other - other @ p) / KAPPA
            self.layers[site % 4].append((generator, generator @ generator))

    def rotate(self, vector, angle, residue, *, cut=None):
        sine, cosine_loss = sin(angle), 1 - cos(angle)
        for offset, (generator, square) in enumerate(self.layers[residue]):
            # A strip deletes P_cut. The gate at site i uses P_i and P_(i+1).
            if cut is not None and (cut - (4 * offset + residue)) % self.length in (0, 1):
                continue
            vector = vector + sine * (generator @ vector) + cosine_loss * (square @ vector)
        return vector

    def apply(self, vector, angles, *, cut=None):
        """For a strip, omit every gate using the bond at the given fine-ring cut."""
        for depth, angle in enumerate(angles):
            vector = self.rotate(vector, angle, depth % 4, cut=cut)
        return vector

    def adjoint(self, vector, angles, *, cut=None):
        """Undo each layer on its original residue in reverse time order."""
        for depth in reversed(range(len(angles))):
            vector = self.rotate(vector, -angles[depth], depth % 4, cut=cut)
        return vector

    def loss_gradient(self, angles, initial, target, *, hamiltonian=None, energy=0., scale=1.):
        """Minus target weight plus optional squared energy error in units of scale.

        target is one unit vector or an orthonormal frame for a whole band.
        """
        import numpy as np

        outputs = []
        vector = initial
        for depth, angle in enumerate(angles):
            vector = self.rotate(vector, angle, depth % 4)
            outputs.append(vector)
        overlap = target.T @ vector
        loss = -float(np.vdot(overlap, overlap))
        projected = overlap * target if target.ndim == 1 else target @ overlap
        adjoint = -2 * projected
        if hamiltonian is not None:
            residual = hamiltonian @ vector - energy * vector
            loss += float(residual @ residual) / scale**2
            adjoint += (2 / scale**2) * (hamiltonian @ residual - energy * residual)
        gradient = np.empty(len(angles))
        for depth in reversed(range(len(angles))):
            residue = depth % 4
            # The generators in each layer commute. Differentiate the
            # layer by applying their sum to its output.
            derivative = sum(generator @ outputs[depth] for generator, _ in self.layers[residue])
            gradient[depth] = adjoint @ derivative
            adjoint = self.rotate(adjoint, -angles[depth], residue)
        return loss, gradient


@dataclass
class States:
    hamiltonian: object
    ground_energy: float
    ground: object
    staggered_gap: float
    staggered: object
    staggered_band: object
    staggered_density: object
    staggered_amplitude: float
    spin_two: object
    spin_two_band: object


def low_states(chain, levels=20):
    import numpy as np
    from scipy.sparse.linalg import eigsh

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
    ground = vectors[:, 0]
    residuals = np.linalg.norm(hamiltonian @ vectors - vectors * energies, axis=0)
    if max(residuals) >= ENERGY_TOL / 10 or energies[1] - energies[0] <= ENERGY_TOL:
        raise ValueError("unresolved low levels or vacuum")
    def select(probe):
        level = probe_level(energies, vectors, probe, complete=complete)
        if level is None:
            raise ValueError("unresolved probe level; increase --levels")
        band = vectors[:, np.abs(energies - energies[0] - level.gap) <= ENERGY_TOL]
        if band.shape[1] != level.multiplicity:
            raise ValueError("ambiguous probe band multiplicity")
        vector = band @ (band.T @ probe) / sqrt(level.weight)
        return level, vector, band

    density = sum((-1)**site * chain.bond(site) for site in range(chain.length)) / chain.length
    level, vector, band = select(density @ ground)
    _, spin_two, spin_two_band = select(chain.fourier_bonds(2, ground))
    return States(hamiltonian, float(energies[0]), ground, level.gap, vector, band,
                  density, sqrt(level.weight), spin_two, spin_two_band)


def fit_angles(sweep, initial, target, layers, *, maxiter=120):
    import numpy as np
    from scipy.optimize import minimize

    seed = np.random.default_rng(21).normal(0, .1, layers)
    return minimize(sweep.loss_gradient, seed, args=(initial, target), jac=True,
                    method="L-BFGS-B", options={"maxiter": maxiter, "gtol": 1e-9, "ftol": 1e-13})


def refine_transport(pair, angles, *, maxiter=120):
    """Continue a vacuum fit using both states and the gap of the training ring."""
    from scipy.optimize import minimize

    insertion, sweep, coarse, fine = pair
    states = ((insertion @ coarse.ground, fine.ground, fine.ground_energy),
              (insertion @ coarse.staggered, fine.staggered_band,
               fine.ground_energy + fine.staggered_gap))

    def objective(x):
        loss, grad = 2., 0.
        for source, target, energy in states:
            term, derivative = sweep.loss_gradient(
                x, source, target, hamiltonian=fine.hamiltonian, energy=energy,
                scale=fine.staggered_gap)
            loss += term
            grad += derivative
        return loss, grad

    return minimize(objective, angles, jac=True, method="L-BFGS-B",
                    options={"maxiter": maxiter, "gtol": 1e-9, "ftol": 1e-13})


def compare(length, insertion, sweep, coarse, fine, angles):
    import numpy as np

    vacuum = sweep.apply(insertion @ coarse.ground, angles)
    excited = sweep.apply(insertion @ coarse.staggered, angles)
    weights = (abs(fine.ground @ vacuum)**2,
               np.linalg.norm(fine.staggered_band.T @ excited)**2)
    residuals = tuple(2 * length * np.linalg.norm(fine.hamiltonian @ vector - energy * vector)
                      for vector, energy in ((vacuum, fine.ground_energy),
                                             (excited, fine.ground_energy + fine.staggered_gap)))
    stress_image = sweep.apply(insertion @ coarse.spin_two, angles)
    stress_weight = np.linalg.norm(fine.spin_two_band.T @ stress_image)**2
    # The relative phase of the two states is fixed by the staggered density.
    # Reporting the signed matrix element tests more than the two overlaps.
    ascending = float(excited @ (fine.staggered_density @ vacuum)) / coarse.staggered_amplitude
    return weights + residuals + (stress_weight, ascending)


def ring_pair(length, levels):
    coarse, fine = GoldenChain(length), GoldenChain(2 * length)
    return (cup_insertion(coarse, fine), Sweep(fine), low_states(coarse, levels),
            low_states(fine, levels))


def image_weight(insertion, sweep, fine, angles):
    """Best squared vacuum overlap allowing an arbitrary unit coarse state."""
    import numpy as np

    pulled = insertion.T @ sweep.adjoint(fine.ground, angles)
    return float(np.vdot(pulled, pulled).real)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--train", type=int, default=8, metavar="L")
    parser.add_argument("--test", type=int, nargs="+", default=[10, 12], metavar="L")
    parser.add_argument("--depths", type=int, nargs="+", metavar="LAYERS")
    parser.add_argument("--levels", type=int, default=20)
    parser.add_argument("--maxiter", type=int, default=120)
    parser.add_argument("--transport", action="store_true",
                        help="also fit the excitation and energy residuals after the vacuum fit")
    parser.add_argument("--replay", action="store_true",
                        help="use the saved 8 to 16 joint fit instead of fitting angles")
    parser.add_argument("--image-weight", action="store_true",
                        help="also compute the best vacuum weight over all coarse inputs")
    args = parser.parse_args()
    if args.replay and (args.train != 8 or args.depths or args.transport):
        parser.error("--replay uses a fixed 24-layer joint fit at L=8")
    if args.train in args.test or args.levels < 4 or args.maxiter < 1:
        parser.error("use different held-out lengths, at least four levels and positive iterations")
    depths = [] if args.replay else sorted(set(args.depths or [4, 16]))
    if any(layers < 1 for layers in depths):
        parser.error("use positive layer counts")

    training = ring_pair(args.train, args.levels)
    insertion, sweep, coarse, fine = training
    fitted = {("cups", 0): ()}
    if args.replay:
        fitted["joint", len(JOINT_24)] = JOINT_24
    for layers in depths:
        fit = fit_angles(sweep, insertion @ coarse.ground, fine.ground, layers, maxiter=args.maxiter)
        fitted["vacuum", layers] = fit.x
        angles = " ".join(f"{angle:.10g}" for angle in fit.x)
        print(f"fit L={args.train}, layers={layers}, iterations={fit.nit}, success={fit.success}: {fit.message}")
        print(f"angles {angles}")
        if args.transport:
            refined = refine_transport(training, fit.x, maxiter=args.maxiter)
            fitted["joint", layers] = refined.x
            print(f"joint fit L={args.train}, layers={layers}, iterations={refined.nit},"
                  f" success={refined.success} {refined.message}")
            print("angles", " ".join(f"{angle:.10g}" for angle in refined.x))

    print(" role     fit        L layers     vacuum F²    staggered F²    vacuum residual"
          "    staggered residual    k=2 band F²    stag. ratio"
          + ("    image weight" if args.image_weight else ""))
    for length in (args.train, *args.test):
        role = "train" if length == args.train else "held-out"
        pair = training if length == args.train else ring_pair(length, args.levels)
        for (objective, layers), angles in fitted.items():
            vacuum, excited, vacuum_error, excited_error, stress, ratio = compare(length, *pair, angles)
            extra = ""
            if args.image_weight:
                extra = f" {image_weight(pair[0], pair[1], pair[3], angles):15.8f}"
            print(f" {role:8} {objective:7} {length:4} {layers:6} {vacuum:13.8f} {excited:15.8f}"
                  f" {vacuum_error:18.8f} {excited_error:21.8f} {stress:14.8f} {ratio:14.8f}{extra}")
        source, target = pair[2:]
        print(f" staggered gaps {source.staggered_gap:.8f} → {target.staggered_gap:.8f},"
              f" multiplicities {source.staggered_band.shape[1]} → {target.staggered_band.shape[1]}")
        print(f" reference staggered ratio {target.staggered_amplitude / source.staggered_amplitude:.8f}")
    print("Residuals use the fine target band energy and 2L as the energy multiplier.")


if __name__ == "__main__":
    main()
