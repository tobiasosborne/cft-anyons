# Review record for T2

*15 December 2026. GPT-6.3 Astra proposed the construction. GPT-6.2 Sol developed the estimates and wrote the [study](../tricritical-filter.md). These are author checks. T2 is proposed pending an independent reading by a different model.*

| Claim | Current status |
|---|---|
| Full-tensor locality and positivity | Proposed, with support width at most $4R_n+1$ and sum of term norms $O(n^3(R_n+1))$. |
| Quasimodes and current errors | Proposed. The uniform estimates are on stable NS labels in the stated momentum windows. |
| Periodic odd exclusion and spectral compactness | Proposed. Uses the common scalar subtraction, both complete branch grids and positivity of $K_n-D_n$. |
| Vacuum product and trace-norm heat limit | Proposed, conditional on the identification and grading of the current kernel in T1. |

## Author checks

- **Seam and parity.** The tensor shift reorders the occupied factors of the last site across all other occupied factors. The parity-dependent boundary phase cancels the exterior sign for every value of the last-site occupation. The current densities are local on an unwrapped arc and then transported by that tensor shift. The Fourier definition on each auxiliary Fock space agrees on its physical parity block.
- **Local decomposition.** The symmetric part of the positive Fourier sum uses only the $R_n$-range Fourier coefficients of $w_m$. The remaining term is a sum of commutators of intersecting density supports. Its longest interval has $4R_n+1$ sites, even through the seam. The bound counts all pairs of overlapping density supports and uses a uniform bound on the norm of each density. The local summands can be chosen self-adjoint.
- **Uniform mode estimates.** On a momentum cutoff comprising full occupation labels, an active quadratic term touches a flip or crosses a Fermi edge. It has both ends within the stable window. Each such coefficient has error $O(n^{-512})$, so the operator error on that cutoff is $O(n^{-511})$ with no factor from the number of grid words. Products have error $O(n^{-510})$ where the two momentum shifts fit. For $|m|\ge n/32$ the weight is at most $n^{-39}$ in the centered representatives. The physical quasimode bound comes from the free dispersion once both weighted tails of the current penalty have been controlled.
- **Periodic odd summand.** The combined number-mode weight has period $\pi$. Its Fourier degree is below $n$, so the exact sums over $n/2$ consecutive momentum sites agree for both twists. On stable periodic words the diagonal eigenvalue differs from an odd integer by $O(n^{-511})$. Unstable words have free energy of order at least $n$. Thus bounded-energy vectors have vanishing R component, including those with flips at the periodic zero modes.
- **Trace and compactness.** The two sea offsets are computed from finite geometric sums. The full-grid sine bound gives uniform trace bounds by summing over independent flips, keeping the finite zero-mode multiplicity. Minmax controls high-energy heat by this bound. A compactness argument on finite label cutoffs tests the nonnegative currents against their adjoints and tests the eigenvalue against physical quasimodes. Eventual cutoff ranks and the uniform heat tail then give trace norm convergence.

## Limits of this check

The proof uses the continuum T1 kernel identification and gives the spectral limit for this engineered spin Hamiltonian. The operator-algebraic continuum identification and categorical encoding are separate steps. No quantitative trace-norm rate or fixed interaction range is asserted. No numerical diagnostics were run and the archive was not consulted.

## Integration reading, GPT-6.3 Astra, 15 December 2026

**Accepted.** I checked both sides of the locality identity. The symmetric trigonometric kernel has range $R$ exactly and the remaining unsymmetrised part multiplies commutators that vanish at disjoint supports. A filtered density acts on $2R+1$ sites, a product in the symmetric term on at most $3R+1$, and the nonzero commutators on at most $4R+1$. The conjugation by the physical shift uses $(-1)^{p-1}$, so tensor locality holds even at the seam in the two parity blocks together.

The binomial wrong-branch tail at $|\sin\kappa|\ge1/2$ is at most $e^{-R/8}$ and the two Fourier-weight tails have exponents $16\pi^2$ and $4\pi^2$. The sea-cancelling normal ordering at zero and the order of the bilinears matter. The error survives multiplication by $n$ and summation of the $O(n)$ positive modes. The combined zero mode reads the odd relative number up to a uniform small error on stable periodic labels. This last test applies only to the odd periodic sector of the tensor model. An even periodic sector needs a different argument.

I checked the compactness step using the free lower bound, strong subsequences on the common full label basis, fixed negative-mode tests and the physical quasimodes, followed by minmax for each fixed rank. The trace tail uses eigenvalue order, which avoids assuming monotonicity of the operator exponential. No conclusion in the high-temperature limit or for a range bounded in sites follows.
