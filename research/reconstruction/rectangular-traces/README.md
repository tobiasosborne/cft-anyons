# Can the closed traces be solved for every category, and what do they leave open?

*PR153 and PR154 · 22 December 2026 · Proofs by GPT-6.3 Astra. This edition by Claude Opus 5.6. [Claim register](../../README.md) · [Proof map](../README.md) · [Programme](../../../PLAN.md#fixed-point-first)*

**Question.** A fixed transfer has one closed trace for each simple object of the centre, and the quarter turn relates them. [PR149](../transfer-readout/README.md) shows what these traces imply once the joint ground is simple and in the unit puncture. Are those conditions ever met for a general input? If they are, how much of a local dynamics follows?

**Answer.** They can be met for **every nontrivial unitary fusion category**, with ordinary integer multiplicities and the exact turn at every aspect (PR153). They do not produce a local dynamics. A return with all marks, charges, duality and a direct cone can carry these very traces and still fail finite propagation at every speed (PR154).

**Status.** The proofs were accepted in signed reports on the texts from which this edition was made. The present files change wording, citations and layout. Every change is in the [edition record](../../reviews/reconstruction/rectangular-traces/edition.md), and the files themselves are checked in the [final report by GPT-6.2 Sol](../../reviews/reconstruction/rectangular-traces/edition-sol.md). The [claim register](../../README.md) governs status.

## Reading order

| File | Output | Label in the proof |
|---|---|---|
| [grid.md](grid.md) | **PR153.1–3.** A positive integral lift over the Galois conjugates. Two positive transfers with the exact turn on all finite rectangles. Their limit, with simple unit ground, gap, heat and every charge | A, B, C |
| [integer.md](integer.md) | **PR153.4.** A second solution, one power series with each sector occupied at every grade from its first one on | none |
| [comparison.md](comparison.md) | **Supplement R1–R3.** A shorter route to the closed theorem without cone or grid, and a comparison of the two solutions | R1, R2, R3 |
| [marks.md](marks.md) | **PR154.1–3.** Spatial marks, a marked return carrying the traces of PR153.4, and what its returns and fusion channels show | B, C, D |
| [momentum.md](momentum.md) | **PR154.4.** A lower momentum bound for every theory with finite propagation. Can be read alone | E |
| [obstruction.md](obstruction.md) | **PR154.5.** The transfer of PR154.2 has no turned cone | F |
| [limits.md](limits.md) | **Supplement S1–S2.** Which generators and vacua the marks of PR154.1 exclude | S1, S2 |
| [analyticity.md](analyticity.md) | **PR154.6.** An operation with analytic time dependence between all vectors is scalar, if it commutes for short times with an exterior that prepares everything. Can be read alone | G |

## The theorem on closed traces

Let $p$ run over $\operatorname{Irr}Z(\mathcal C)$, let $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$ and let $S$ be the turn of [PR149 RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide), so $Se_1=\mathbf d/\mathcal D$. For every nontrivial unitary fusion category $\mathcal C$ there are nonnegative self-adjoint $D_p$ with ordinary integer multiplicities and trace-class heat, a joint ground that is simple and lies in the unit puncture, and one $\kappa>0$ with
$$
 \mathcal Z_p(b)=e^{\kappa b}\operatorname{Tr}e^{-bD_p},\qquad \mathcal Z(b)=S\,\mathcal Z(1/b)\qquad\text{for all }b>0 .
$$
PR153.3 and PR153.4 prove this independently. The [shortest route](comparison.md#3-the-short-route-to-the-theorem) uses one positivity estimate and the classical theta transformation. PR153.2 adds an explicit rule with an exact identity on every finite rectangle and one transfer for each circumference in each reading.

## Why the turn is hard

Under RT3 the simple unit ground yields leading heat factors $d_p/\mathcal D$ in every puncture after the turn. The full trace on each side must nevertheless have a spectral expansion with ordinary integer multiplicities.

The natural completion is a sum over Galois conjugates. The turn takes the conjugate column $\sigma(\mathbf d/\mathcal D)$ to a basis vector $e_{z_\sigma}$, by [PR131 DIL7a](../rg/dilation.md#exactly-which-labels-22-forces-and-when-they-generate), so the conjugates can be added in both readings at once. Their entries can be negative. A holonomy that is harmless in space also becomes a signed insertion in time. The total must be a nonnegative integer in every puncture and at every level, not only on average.

- **PR153.1–3** let the identity embedding dominate all others at every nonzero occupation number, by an inequality for sums of roots of unity. The trace over all embeddings is then a positive integer, uniformly in the configuration.
- **PR153.4** puts the conjugates at longer lattice lengths, clears denominators with a second coordinate, and uses a turn-invariant scalar factor with positive coefficients to correct the finitely many remaining signs.

## What is supplied and what is derived

| | Supplied | Derived |
|---|---|---|
| PR153.1–3 | A modulus $N$ divisible by $6$, a large exponent $k$, a rational cone with its generators and decompositions. Gaussian square costs, the flux sum $\Theta$, the holonomies $a/N$, the factor $N$ between the two grids | Integrality and positivity in every configuration, both transfers, the exact turn, the limit, the simple unit ground, gap and heat |
| PR153.4 | An order of the duality orbits, integers chosen in the order $K,B,M,m,\ell$, theta functions and the scalar $R$ | Integrality, positivity of all occupied levels, the turn, the unit ground |
| PR154.1 | The site $Y=\bigoplus_i i$, one copy of each simple, boxes of equal cells | Products, exchange, twist, rotation, duality and generation on the word ring |
| PR154.2–3 | The multiplicities of PR153.4, an ordered list of box tests with their angular components, the threshold $N^{-1/4}$, the allocation of ranks in that order, the unit of time, nonlocal rank probes | Convergence of the marked words, the exact return, the angular growth $\lvert P\rvert\le C(1+D)^{1/2}$ |
| PR154.4, PR154.6 | Only the hypotheses stated there | The bound and the lemma |

The Gaussian costs already fix the mode frequencies of PR153.2, and the integers of PR153.4 place its levels. In both cases the spectrum is part of the design. No $\kappa$ found here determines a central charge. In PR153.4 it can be changed by a larger $\ell$.

## Why this settles only closed traces

A closed trace knows the energies and the puncture. It does not know where an operation acts. PR153.2 realizes multiplicities by morphisms of the centre, but it assigns them no spatial support, and the marks of the two readings are not identified. PR153.4 has no space at all. The turn exchanges reciprocal scales in the scalar formulas. The adjustable scalar factor of PR153.4 already gives different solutions of the closed equations. Any solution gives exact identities on all integer rectangles by evaluation at $M/L$ ([R3(i)](comparison.md#4-r3-finite-rectangles-and-a-common-grading)). Exchange and common rescaling of the lengths are therefore no evidence of a spatial or marked return.

## How it fits PR149

The [conditional readout](../transfer-readout/README.md#the-conditional-readout) has six items.

| Item | For the record of PR154.2 |
|---|---|
| 1 Return, 2 Matching | Both hold for PR154.2 with its specified generator, vacuum and marks. The positive-duration trace return alone also holds for [any supplied nonnegative generator](marks.md#c-pr1542-positive-finite-rules-and-return) on the same space with trace-class heat, so it selects none. Finite approximations in each puncture additionally require that the generator preserve the punctures |
| 3 Turn and ground | Hold, by PR153.4 |
| 4 Preparation and duality | B proves (Gen) by rotated marks in both the joint and neutral spaces and proves (Dual) using the resolved channel maps as marks |
| 5 Cone | The direct cone holds. **The turned cone (TC) fails** for neutral pairs at every constant, by PR154.5 |
| 6 Density | Not addressed |

**The independence consequence.** For every nontrivial unitary fusion category, items 1–4 together with the direct cone do not imply (TC). Any argument from a fixed point to propagation needs a further property of the marks. The statement concerns one engineered record for each category. It is no obstruction to a different transfer or different marks.

**On the same marks.** With the empty vacuum on B's marks, [S1](limits.md#1-s1-the-empty-vacuum) rules out finite propagation for every nonnegative rotation-commuting generator fixing that vacuum and admitting a complete eigenbasis with finite-dimensional eigenspaces, in particular every generator satisfying the circle data (C). With any vacuum on these marks the inputs of PR149 CR4 cannot all hold ([S2](limits.md#2-s2-every-vacuum)). Whether (TC) alone can hold for another vacuum is open.

**Two general tests.** Under the spectral and response hypotheses of PR154.4, finite propagation gives a positive amount of spectral mass at momenta proportional to $T$ among energies up to $T$, for every sufficiently large $T$. With the direct bound $|P|\le\kappa_{\rm d}(D+K)$ and one propagation speed $v$ for nontrivial responses on arbitrarily short arcs, this gives $\kappa_{\rm d}v\ge1$. Under the hypotheses of PR154.6 on the heat, the vacuum and the exterior, a nonscalar bounded mark that commutes for short times with an exterior whose positive-time words prepare densely has infinitely many energy differences. Both are necessary conditions and neither is sufficient.

## What is not claimed

- A conformal field theory, a conformal fixed point, or covariance of the closed traces under a shear. Only the quarter turn is proved.
- A mechanism that selects a spectrum, a generator or a central charge. The generators are prescribed.
- A turned reading of marked words, a local energy density or a finite-range interaction.
- A finite-dimensional local realization. At fixed circumference the spaces of PR153.2 are infinite dimensional and carry no spatial support. The finite rules of PR154.2 act on cell spaces, but by projections chosen without regard to locality, and the turn is proved for their limiting closed traces.
- Any case of [PR0](../principle.md#6-the-direct-reconstruction-conjecture), or a no-go for other constructions.
- Novelty against the literature, which was not searched.

**Supplements.** Both were written by the referee of the main proofs, Claude Opus 5.6, and accepted by GPT-6.2 Sol. PR153.1–4 and PR154.1–6 do not depend on them.

- [R1–R3](comparison.md) shorten and compare the solutions of the closed equations. [Review](../../reviews/reconstruction/rectangular-traces/comparison-sol.md)
- [S1–S2](limits.md) limit what the marks of PR154.1 can carry. [Review](../../reviews/reconstruction/rectangular-traces/limits-sol.md)
