# Physical reconstruction from fusion data

*Research plan and handoff · 20 December 2026*

## Current handoff

**Goal.** [PR0](#direct-reconstruction-conjecture) asks for one fixed passing interaction from the finite data of every nontrivial unitary fusion category. [PR69](research/reconstruction/group-theoretical.md) gives the group-theoretical case. [L94](#the-uniform-inverse-construction) remains the separate supplied-theory theorem.

**Top research priority, decided 19 December 2026.** Develop a general quantitative theory of when one local Hamiltonian and a tower of refinement maps can be made compatible at every scale. Writing down the compatibility equations still leaves us testing categories one at a time. The proposed mechanism is a uniform *small implies near* statement. It would repair a small compatibility defect at a cost independent of depth, or identify what prevents the repair. This is a research programme with open conjectures. [Target](#small-implies-near) · [Ordered work](#next-analytic-steps)

**Start here.** The [first deliverable](#status-of-the-deliverable), a depth-uniform repair near the solved Ising bank of [PR95](research/reconstruction/refinement-energy.md), is reviewed for quadratic densities. Take up the [interacting question](#the-next-decisive-question) on the same bank. Develop the [convex test](#the-convex-foothold) with fixed maps in parallel.

**20 December 2026, quadratic Ising sector.** [PR108](research/reconstruction/refinement-complex.md) settles the mass direction in the quadratic Ising sector. Given a joint gap at the first size, a step of small generator defect $\delta$ forces $|\mu(h)|\,n\le28\,\delta$ at its fine size, for arbitrary puncture-preserving isometries and uniformly in depth. The defect cannot see the ratio of the two chiral speeds. [PR109](research/reconstruction/ising-repair.md) then repairs the tower. One mass correction of size at most $C\delta/n_L$, the same at every size, and local circuits give losses $O(n^{-2})$, a joint gap of at least $3/8$, heat growth, joint preparation (I) and survival of every puncture, with unequal speeds allowed. [PR110](research/reconstruction/ising-wave.md) treats the rest of PR1. All four conditions hold exactly when the mass, the speed difference and one improvement coefficient vanish, and a wave residual $\tau$ from two harmonics at one size bounds all three. One fixed density within $C(\delta/n_L+\tau+n_L^{-1})$ of the supplied one then passes PR1. A joint gap and $\tau$ on one ring already locate such a density without a tower. The refinement defect alone detects only the mass. [PR111](research/reconstruction/ising-trace.md) takes the first step beyond quadratic densities. For $h_0$ plus a small product of four consecutive Majoranas the scaled joint gap is bounded below uniformly in the ring size, at any value below the free limit $\pi/4$. A symmetry removes the mass there, so this is stability of one family and not an interacting repair theorem. [Status of the deliverable](#status-of-the-deliverable)

**Calibrations and secondary tasks.** The half-ring and individual-bond tests now serve as concrete checks on the general theory. Their reviewed scopes are unchanged.

- For the reflected Haagerup bond $T^\prime$, estimate the excess probability of invertible charge on half the ring. A uniform positive scaled $b$ gap requires this excess to be $O(1/\log M)$. The simple unit ground and strict joint separation at each tested size are established. The scaled lower bound remains open. [Half-ring test](#calibrations-and-secondary-tasks) · [Reflected branch](research/reconstruction/branching-turn.md)
- Find passing paired sources beyond the existing binary and ternary inputs or a new seed on a larger anisotropic Tambara–Yamagami component. A suitable homogeneous paired source would extend the graded transfer. [Graded transfer](research/reconstruction/graded-transfer.md) · [TY scope](research/reconstruction/ty-transfer.md#5-scope-and-the-failed-minimum-dimension-rule)

[Small implies near](#small-implies-near) · [Next analytic steps](#next-analytic-steps) · [Claim register](research/README.md) · [Proof map](research/reconstruction/README.md) · [Formalisation handoff](notes/formalisation.md) · [18 December record](archive/2026-12-18/PLAN.md)

## Small implies near

*Proposed on 19 December 2026. Nothing in this section is a theorem or a registered claim.*

Fix a nontrivial unitary fusion category $\mathcal C$, a generating site $Y$ containing the unit and an interaction range $k$. In the notation of [PR1 §1](research/reconstruction/principle.md#1-the-underlying-data), a tower consists of one density $h\in\operatorname{End}(Y^{\otimes k})$, its scaled energies $D_n$ on all punctures with the unit subtraction, and local synthesis isometries $V_n$ from the predecessor size $m$. Its generator defect is
$$
 E_n=D_nV_n-V_nD_m .
$$
There are two separate questions.

1. **A first approximation.** Does the finite data of every $\mathcal C$ supply a tower with small defects at every depth, strict spectral margins and a nonzero vacuum stress? No general rule is known.
2. **Repair.** Does every sufficiently good approximation have an admissible tower near it?

**Proposed repair statement.** Take a tower of any depth $L$ whose defect is at most $\delta$ at each step in a fixed physical norm. Suppose it has strict margins. For $\delta\le\delta_0$ there should be a tower on the same sizes with the following properties.

- One corrected density lies within $C\delta$ of the first. It is used at every scale and in every puncture, with the same unit subtraction and time convention.
- The new step errors are bounded by one summable sequence, chosen independently of $L$.
- The gates are local. Their widths may grow if the physical collars have a vanishing sum over the tail, as in [PR95 §5](research/reconstruction/refinement-energy.md#5-ascending-channels-time-and-ultraviolet-errors).
- The joint gap condition [PR95 (3)](research/reconstruction/refinement-energy.md#1-one-refinement-step-and-a-finite-spectral-margin) and a positive lower bound on the vacuum stress survive with a fixed fraction of their margins.

The constants $\delta_0,C$ may depend on $\mathcal C,Y,k$, the size ratios and the margins. They must be independent of $L$, the ring size and the growing Hilbert space dimension.

**Choosing the norm.** The norm must weight outputs by energy, retain the full output and charge for discarded states. [PR96](research/reconstruction/wavelet-stress.md) has small stress errors on fixed energy bands and a growing defect on the whole space. [PR97](research/reconstruction/filter-tradeoff.md) shows that compression can look better while the full generator error persists. In its even NS setting it also gives a nonzero lower bound on the generator error for a fixed stencil and every isometry. The target is therefore summable error. Exact finite-dimensional Virasoro relations and exactly bounded gate widths are outside the hypotheses.

**What PR1 still requires.** The $p=1$ inequality of PR95 controls the joint gap and heat. Preparation on arcs (I), the energy modes (II) and one common speed (III) need their own estimates. With preparation in hand, [PR59](research/reconstruction/order-quantization.md) gives survival of every puncture. A completed repair theorem must also deliver these inputs or say how they follow. [The four conditions](research/reconstruction/principle.md#2-a-criterion-for-any-unitary-input)

## The uniform inverse construction

> Every completely rational CFT (chiral or full, with trace-class heat) whose sectors realise $Z(\mathcal C)$ is an operator-algebraic scaling limit of local lattice models on fusion rings of $\mathcal C$, by one uniform prescription.

The reviewed vacuum prescription starts from a supplied conformal net and dynamics. Use the universal site of L48 and the finite-index time-zero input of L76, with a trivial second light ray for a diffeomorphism-covariant chiral net. The full input retains single-interval Haag duality, split, strong additivity, local spatial diffeomorphisms and the two positive light translations with their wedge inclusions. The local refinements, trace-norm heat limit, interval algebras and physical products and time follow from L38–L42 and L57. A22 gives a clock-free carrier under the same continuum hypotheses. [L48](research/universal-site.md) · [L76 and its review](research/reviews/rational-time-zero.md) · [L57](research/physical-time.md) · [A22](research/static-limit.md)

L49 additionally realises all chiral punctures with a common local interaction using Möbius covariance and sectorwise heat traces. L68 supplies state refinements and represented physical time under local diffeomorphism covariance. The neutral full result includes the fields that connect summands of its vacuum representation. Matching full-theory sectors to charged lattice punctures is a separate task. Keep target selection and fixed microscopic interactions in the direct construction programme. [Chiral inverse theorems](notes/inverse.md#chiral-sectors) · [Full-theory scope](notes/inverse.md#full-net-input)

The [L94 theorem](research/uniform-inverse.md) and [review](research/reviews/uniform-inverse.md) collect the common hypotheses and the spacetime conclusion. The construction permits sparse sizes, logarithmic interaction range in sites and growing couplings. The direct problem below fixes the microscopic interaction once.

## Direct reconstruction conjecture

**[PR0, open in general](research/reconstruction/principle.md#6-the-direct-reconstruction-conjecture).** From each nontrivial unitary fusion category choose a generating site containing the unit and a fixed finite-range Hermitian density. Use its translates at all sufficiently large multiples of a fixed integer, with the same unit ground subtraction and time scale in all punctures. A continuum Hamiltonian, target spectrum or clock programme is outside the input.

| Reviewed result | Exact scope |
|---|---|
| [PR69](research/reconstruction/group-theoretical.md) | Every nontrivial unitary group-theoretical input. A fixed range-three density works on all sufficiently large even rings with common physical scale $v=4\pi$. The rule selects from exact finite data and is algorithmic for exactly encoded algebraic coordinates. Its prescribed $N^N$ binary layers for global dimension $N$ can give a large site. [PR65](research/reconstruction/free-preparation.md) supplies even binary preparation. |
| [PR57](research/reconstruction/permutation-cups.md) | Faithful permutations of $r$ Fibonacci layers give a multiplicity-free site and equal charges $7r/10$ under the recorded analytic inputs. If the action is transitive and $r\ge3$, every generating site containing the unit in that equivariantization has dimension at least $1+\varphi^3>4$. |
| [PR44](research/reconstruction/annular-controls.md), [PR54](research/reconstruction/dominant-descent.md), [PR60](research/reconstruction/subcategory-transfer.md) | From a passing source, transfer through a supplied compatible Morita context, a dominant unitary tensor functor, or to a full nontrivial fusion subcategory, respectively. All preserve the common time and subtraction. Multiplicity-freeness need not survive. |
| [PR70](research/reconstruction/closure-limits.md) | The six categorical moves from weakly integral, Fibonacci and half-$E_8$ seeds cannot reach Haagerup, Asaeda–Haagerup, $2221$ or extended Haagerup. Field containment works at arbitrary cup levels. The stronger exclusion allowing full subcategories at principal ADE levels needs the reviewed ancestry restriction. |
| [PR59](research/reconstruction/order-quantization.md) | Joint gap, heat growth and preparation imply uniform bounds on every puncture bottom along the given unbounded schedule. This implication uses neither the compressed energy bound nor the wave test. |

The reconstruction conclusion preserves local products, physical time and the oriented word and regular-height inclusion on joint subsequences. The marked all-size comparison is a separate strengthening. [PR1](research/reconstruction/principle.md) · [PR17](research/reconstruction/comparison.md)

**19 December 2026.** [PR77](research/reconstruction/fluctuating-length.md) gives a fixed range-three interaction for the full Ising fusion category for either Frobenius–Schur sign. The multiplicity-free site is $1\oplus g\oplus\sigma$. Hopping conserves occupation, the number of two-strand cells. The counterterm $2/\pi$ cancels the solved strand bulk term and the coefficient $3/4$ matches the finite dispersion slopes in cell coordinates. The calculation uses no continuum spectrum and establishes the tests at those coefficients. [PR78](research/reconstruction/length-controls.md) compares arbitrary interval effects at the nearby discrete lengths. All nine punctures use the same unit subtraction and speed $4\pi$ on sufficiently large multiples of eight, with ray charges $3/2$ and reconstruction along joint subsequences. For the negative sign and this density, the [separate residue check](research/reviews/reconstruction/length-residue.md) gives a parity-lift state below the unit ground at sufficiently large $n\equiv4\pmod8$.

**19 December 2026.** [PR80–81](research/reconstruction/graded-transfer.md) transfer a homogeneous passing paired chain to a supplied faithfully two-graded category with a nontrivial even part. Require a self-dual odd generating strand of either pure sign, identical fine bonds at both positions, the paired reflection hypotheses, and PR1 at every sufficiently large even paired size. The output is range four on large multiples of eight, with speed $4\pi$ and each ray charge increased by one on simultaneous extractions. The density is tuned to the source bulk energy and speed; stability under coefficient changes is open. The examples with $1<d<2$ use the external R63 inputs, including A49 crossings, R47.1 pressure and R61.1 characters, and the A60.2 paired-to-diagram comparison. They include full $E_8$ at $289/145$ per ray from half-$E_8$ at $144/145$. The general transfer can use other passing paired inputs and has no dimension-below-two restriction.

**19 December 2026.** [PR86](research/reconstruction/ty-transfer.md#5-scope-and-the-failed-minimum-dimension-rule) gives range-four dynamics for the stated Tambara–Yamagami families at speed $4\pi$ on large multiples of eight. Each elementary two-group coordinate uses the reviewed binary spin input. Each ternary coordinate uses the R63 paired cup estimates at dimension $\sqrt3$, including the external crossing input at cluster weight three. The elementary sites are multiplicity-free. The isotropic quotient transfer retains the sign and may introduce site multiplicities; it needs a passing quotient on its source schedule. The cyclic examples overlap [Theorem X](research/reviews/reconstruction/interaction-obstruction-check.md) for $n=u^2q$ with $q=1,2,3,6$, $n\ge n_0$ and its specified group of order 21. This is a different interaction on those categories, and $n_0$ is not computed. The first uncovered cyclic prime in this method is five.

## Next analytic steps

**19 December 2026.** The work below implements the [top priority](#small-implies-near). Take the deformation complex first, specialised at once to the deliverable. The convex test can proceed in parallel.

### The deformation complex

Fix $\mathcal C$ and deform the dynamics and refinements relative to it. The proposed terms are as follows.

| Degree | Content |
|---|---|
| 0 | Redundancy. Unitary changes of cell and detail coordinates, scalars, the time scale, and lattice divergences $a\otimes1-1\otimes a$ in the density. [K14](research/finite-density.md) counts the remaining couplings. A divergence leaves every ring energy unchanged but can fail the wave test, so it is redundant for the energies only. [PR110](research/reconstruction/ising-wave.md) |
| 1 | Allowed changes. Hermitian finite-range changes of $h$ and local changes of the refinement maps and details. |
| 2 | Defects. The generator defect, failure of isometry or puncture preservation, and the energy cost of discarded states. |
| 3 | Identities among defects. |

For isometries the definitions already give two identities,
$$
 V_n^*E_n=E_n^*V_n,\qquad E_{n\leftarrow l}=E_nV_m+V_nE_m ,
$$
where $l$ precedes $m$ and $E_{n\leftarrow l}$ uses the composed map.

1. Write the linear maps between these terms, including the response of the unit ground energy. Prove that consecutive maps compose to zero at an exact tower. At an approximate tower bound the composition error by the defect in the chosen norm.
2. Separate defects removed by tuning finitely many coefficients of $h$ from defects that no allowed local change removes.
3. Test for a contracting homotopy on the remaining defects, bounded uniformly in size and preserving locality. Categorical averaging is the first candidate. [A13](research/annulus-cocycle.md) gives an explicit averaging proof for natural channel weights.

Davydov–Yetter vanishing and Ocneanu rigidity concern tensor data already supplied. They provide no first critical interaction and no estimate uniform in scale.

### The convex foothold

Fix the schedule, the analysis maps $U_n$, the detail numbers and cost, the unit vectors $\Omega_n$, the summable losses $\epsilon_n$ and the base margins of [PR95 §1](research/reconstruction/refinement-energy.md#1-one-refinement-step-and-a-finite-spectral-margin). Require each $\Omega_n$ to be an eigenvector of the unit energy sum, with eigenvalue $e_n(h)$. Then $e_n(h)$ is linear in $h$. At $p=1$ the comparison PR95 (1) and the base gap become affine matrix inequalities $F_n(h)\le0$. On a norm-bounded set of fixed-range densities they cut out compact convex sets. The question is whether one density satisfies them all.

1. **Finite alternative.** State and prove the separation argument on a finite list of sizes. When the vacuum equations have admissible solutions, the expected alternative to a common density is a list of positive matrices $W_n$ with total trace one and $\sum_n\operatorname{Tr}W_nF_n(h)>0$ for every admissible $h$. Treat an empty admissible set as a separate failure.
2. **Large scales.** Compactness should reduce failure on a whole schedule to a finite witness. If every tail of the schedule fails with the same margins, the witnesses can move to arbitrarily large sizes. Identify these escaping witnesses or exclude them by a uniform estimate.
3. **A Helly target.** If the admissible densities span $r$ real dimensions, a common point for every $r+1$ sizes should give one for the whole schedule. The $(r+1)$-tuples range over all sizes, so this supplies no bound on the sizes one must inspect.

No convexity is claimed when the maps or vacua vary, or for higher powers $p$. The wave test in PR95 uses $p=11$.

### First deliverable

Use the blocked Ising site and bank of [PR95 §4](research/reconstruction/refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width). Allow small quadratic Majorana densities of fixed range, invariant under translation by one cell, and quadratic changes of the circuit. Include every puncture and the direction that dimerises the Majorana bonds. Compute the complex, then seek the repair statement in this sector.

| Outcome | Criterion |
|---|---|
| Success | An analytic theorem with explicit $\delta_0,C$ independent of depth. It names the coefficients to tune, keeps one density in all punctures and preserves the margins, collars and summable losses listed above. |
| Useful failure | A specified small defect for which every allowed correction grows with depth, needs unbounded range or closes a margin. A positive dual witness in every tail of the schedule also counts. Say whether a larger range, site or detail space removes it. |
| Incomplete | A formal linear calculation without a uniform norm bound, or checks at finitely many sizes. |

#### Status of the deliverable

*20 December 2026.* The success criterion is met for quadratic densities, with two reservations. The constants exist and are independent of depth and ring size, but they are not computed. The repair gives one nearby density and a newly built tower. The supplied maps need not be close to the new ones.

| Part | State | Next decisive test |
|---|---|---|
| Complex, obstruction and mass bound | Reviewed as [PR108](research/reconstruction/refinement-complex.md). One coefficient, the mass, is tuned by the two Ramond bottoms. The one-sided comparison alone fails: every massive density in the ball has nonlocal maps passing it with summable losses. A margin repairs this. | Whether local maps permit a weaker margin. |
| One corrected density and a local tower | Reviewed as [PR109](research/reconstruction/ising-repair.md). The correction is independent of size and depth. One local rotation of the one-body symbol transports the known bank, and it cancels between steps. The ball is very small and its radius is not computed. | An explicit radius. On the line $h_0+tw_1$ the squared bands are $4t^2+16(1+t)\sin^2(\kappa/4)$ and the same with $\cos^2$, so explicit inequalities could replace compactness. This is not carried out. |
| Closeness of the supplied maps | Reviewed in PR109.4. On fixed energy bands they agree with the new maps composed with $X$, where $X$ nearly commutes with the energy after an output cutoff. Without the cutoff no bound is uniform over finite towers. | Whether locality of the supplied maps makes $X$ local. |
| PR1 (II)–(III) and stress | Reviewed as [PR110](research/reconstruction/ising-wave.md). Three coefficients are needed. A lattice divergence of the mass word is the third, and no refinement defect can see it. | The same count and finite test for a local interacting perturbation. |
| Interacting perturbations | The gap is reviewed for one symmetric family as [PR111](research/reconstruction/ising-trace.md). At fixed $u$ the three traces at inverse temperature $un$ share one bulk term up to $O(\lvert\lambda\rvert)$. | [A tuned mass](#the-next-decisive-question) for perturbations without the symmetry. |

#### The next decisive question

*Open. No part of this is proved.* [PR111](research/reconstruction/ising-trace.md) settles the gap for $h_0+\lambda q$ when the ring sum of $q$ is the sum of products of four consecutive Majoranas. Now let $q$ be any even local word of fixed range. Is there a $\lambda_0>0$, independent of the ring size, such that for every $|\lambda|\le\lambda_0$ one real $c(\lambda)$, the same at every size, gives $h_0+\lambda q-c(\lambda)w_1$ a joint gap of at least $1/4$ on all large even rings?

- **What changes.** Without the shift by one Majorana the expansion of PR111.5 has one more growing coefficient, the mass, and without the reflection one more constant coefficient, the tilt. The natural choice of $c(\lambda)$ makes the mass vanish at long distance in the infinite plane. The trace on R with parity inserted no longer vanishes and has to be bounded separately, since its free value at zero mass is zero.
- **What would make it a repair theorem.** The same control is needed for $h_0+\lambda q-(c(\lambda)+x/n)w_1$ at bounded $x$, with an error in the two R bottoms that is proportional to $x$. Only then can a small refinement defect $\delta$ bound the remaining mass by $C\delta/n$, as in PR108. An additive error $O(|\lambda|)$ is not enough.
- **After that.** The speed difference and the improvement coefficient need bounds on energy insertions, as in PR110. Local preparation and refinement maps for an interacting chain are at least as hard. The rotation of PR109 uses the one-body symbol and has no interacting version yet.

**Scoping of 20 December 2026, work stopped here.** *Proposed and unreviewed. No prover was assigned and nothing below is registered.*

- **Test word.** Take $q_0=\gamma_0\gamma_1\gamma_2\gamma_3$ once per cell. It breaks the shift by one Majorana. It keeps the reflection $\gamma_j\mapsto(-1)^j\gamma_{3-j}$, which fixes $w_1$ and forbids a tilt.
- **First order.** In a free R bottom of parity $s$ let $p=-s$ be the sign of the zero mode pair. The $p$-odd parts of the ring sums of $w_1$ and $q_0$ are $p$ and $\tfrac12(3d_1-d_3)p$ with $d_r=\tfrac2L\cot(r\pi/L)$, $L=4n$. The two bottoms therefore agree to first order when $c=\tfrac12(3d_1-d_3)\lambda$, which tends to $8\lambda/(3\pi)$. With the limiting value at every size, $\Delta_n=b_+-b_-$ is $-\lambda\pi^3/(240n^3)$ to first order in $\lambda$ and leading order in $n$. So one counterterm cannot make the R bottoms equal at every large size, and a defect bound read from them needs a remainder that vanishes with $n$.
- **The exact open estimate.** Write $S_0,W$ for the ring sums of $h_0,w_1$, put $F^0_{\varepsilon,\eta}(\beta;c)=\operatorname{Tr}_\varepsilon(U_\eta e^{-\beta(S_0-cW)})$, and let $F_{\varepsilon,\eta}(\beta;\lambda,c)$ be the same trace with $\lambda q_0$ added to the density. Find real analytic $c_*,v,\mu$ near zero with $c_*(0)=0$ and $v(0)=\mu(0)=1$, a fixed coupling interval and $\theta>0$ such that for each $X$ there are $C,N$ and numbers $B_n(\lambda,x)$, the same for all three traces and all $u$, with
$$
 \left|\log F_{\varepsilon,\eta}\!\left(un;\lambda,c_*+\tfrac xn\right)-4un^2B_n(\lambda,x)
 -\log F^0_{\varepsilon,\eta}\!\left(vun;\tfrac{\mu x}{vn}\right)\right|\le Cn^{-\theta}e^{Cu}
$$
for the three nonzero traces of PR111.5, $|x|\le X$, even $n\ge N$ and $4\le u\le\log n$. The expected proof extends PR111.5. It chooses $c_*$ by a contraction on the flow of the mass in the plane and keeps the kinetic and mass terms in the Gaussian reference. The contraction, the matrix form of the localisation step and the growth in $u$ have not been written out.
- **What it should give.** In R the positive traces are each at most their sum, so the three traces suffice for the gap at $x=0$. For the ordinary R trace $F$, $2F(2un)/F(un)^2-1$ equals $\tanh^2(u\Delta_n/2)$ up to excited levels, and the bulk term cancels. Taking $u$ a small multiple of $\log n$ should give $|\Delta_n(x)-2\mu x|\le Cn^{-\eta}$, with the sign fixed by continuity from $\lambda=0$. This avoids the R trace with parity inserted. Each R bottom before subtraction is concave in $c$, which should turn this into a Lipschitz bound in $x$ with error $Cn^{-\eta/2}$. The argument also needs a uniform separation of the second level inside each R parity.
- **Consequence sought.** For a step of defect $\delta$ from $m$ to $n$ inside the window, $n|c-c_*(\lambda)|\le C(\delta+m^{-\eta})$. Entry into the window from a base gap alone is not covered.
- **Limits found.** One fixed temperature does not determine the splitting of the R bottoms, because excited levels can compensate. Wrapping a long word literally around a small ring can destroy Hermiticity, so a version for all words must fix a convention at small sizes.
- **Diagnostic only.** Exact diagonalisation at $n=2,4,6,8$ and $\lambda=0.1,\pm0.3$ finds size-tuned values $c_n$ that settle quickly, with $n|c_n-c_{n-2}|\le2\cdot10^{-4}$ at $n=8$, and slopes $d\Delta_n/dx$ between $1.88$ and $2.14$ for $n\ge4$ that also settle. This tests no uniform bound.

**Next decisive test.** Prove or refute the displayed estimate at $x=0$ for $q_0$, starting with the contraction that defines $c_*$.

#### Controls

Check every repair statement against known cases.

| Control | What the theory must explain |
|---|---|
| [PR95](research/reconstruction/refinement-energy.md), [PR96](research/reconstruction/wavelet-stress.md), [PR97](research/reconstruction/filter-tradeoff.md), [PR98](research/reconstruction/ascending-fields.md) | The solved Ising bank passes. The norm must accept its controlled errors and detect its whole-space stress defect. The energy primary of PR98 suggests a coefficient to tune. |
| [F1](research/fibonacci-tree.md), [PR99](research/reconstruction/detail-charge.md) | Homogeneous product splits and fixed unit-charge blocks miss the Fibonacci vacuum. A correct bond scaling factor must not hide this. |
| [PR100](research/reconstruction/mobile-winding.md), [PR101](research/reconstruction/unbranched-mobile.md) | The stated nonbranching mobile Haagerup bonds lose the scaled gap. Retuning inside that family must remain obstructed. |
| [PR14](research/reconstruction/families.md), [PR15](research/reconstruction/coexistence.md), [PR49](research/reconstruction/variational-selection.md) | Unequal speeds and a hidden component violate different PR1 tests. In the PR49 family the testing cost has infimum zero with no passing member. Name the violated repair hypothesis or the extra direction that restores it. |

**Passing to infinite depth.** A recursive, compactness or stable manifold argument must prove three things. Repairs of successive prefixes are compatible or differ by a summable amount. The accumulated changes leave the spectral and stress margins strict. Energy leaving the retained space is controlled on the whole space at every step.

**What a universal proof would still need.** The quadratic Ising theorem leaves open a first approximation for every $\mathcal C$, bounds for interacting corrections, and the remaining PR1 estimates. Record each gap in the report.

### Calibrations and secondary tasks

Take these up when they test the general theory or supply an approximate tower. They retain their earlier decisive checks.

| Task | Decisive check |
|---|---|
| Branching Haagerup gap | On the [reflected bond](research/reconstruction/branching-turn.md#4-a-rank-one-branching-turn-and-an-excluded-control) at $M=2N$, prove $\sum_{b=L,R}\tau(D_b(F)^*D_b(F))\ge (c/M)\tau(F^*F)$ with one $c>0$ for physical charged eigenmatrices and unit eigenmatrices off the ground. Both boundary actions enter, and the control shows that qualitative strictness alone is insufficient. Estimate the maximum Fourier mass $\chi$ in the [actual $b$ trial](research/reconstruction/branching-bond.md) for either bond as a separate upper-bound test. [PR104](research/reconstruction/branching-algebra.md) identifies the word and puncture algebras generated by individual links for both choices. The two-cut estimate still concerns the summed Hamiltonian. |
| Beyond the joint gap | Prove joint heat growth and preparation on physical arcs, including matrices mixing length or occupancy. The reflected branch satisfies PR1 (II); its short-word probability estimates leave angular-arc preparation open. Establish the vacuum wave at one common speed. If the joint gap, heat growth and (I) hold, PR59 gives bounded bottoms in every puncture. [Preparation](research/reconstruction/overlap.md) · [Wave](research/reconstruction/wave.md) · [Survival](research/reconstruction/order-quantization.md) |
| Broader positive sources | Seek an anisotropic Tambara–Yamagami source beyond the two- and three-group coordinates, starting with five, or a passing homogeneous paired source for a new graded input. Keep the paired hypotheses and source speed. [PR86](research/reconstruction/ty-transfer.md#5-scope-and-the-failed-minimum-dimension-rule) · [PR80](research/reconstruction/graded-transfer.md) |
| Order-four testbed | Locate a band change outside the excluded fixed small-field neighborhood, or prove the three compressed heat moments and off-support bound for a large-field bond. The charge-eight chiral constraints concern a separate existence question. [PR46](research/reconstruction/field-controls.md) · [PR53](research/reconstruction/compressed-dynamics.md) · [Chiral scope](#the-separate-chiral-candidate-at-eight) |

**Half-ring test on the reflected bond.** Use the reflected bond $T^\prime$ of PR103 (9) and PR102 (4) at $M=2N$ on sufficiently large multiples of four. In its unit ground state $\omega$, let $I_N$ project onto all invertible ordinary total charges of a contiguous $N$-site half. Put $R_M=(1+d^{-2})(\omega(I_N)-1/(1+d^2))$. For the actual unit and $b$ heat tops the common-unit deficit obeys $0<g_b=M(\Lambda_1-\Lambda_b)\le C/[R_M\log(2+MR_M)]$. A uniform positive scaled gap requires $R_M=O(1/\log M)$. If $R_M\log M$ is unbounded, $g_b$ tends to zero on a subsequence. If $R_M\ge c/\log M$ eventually for fixed $c>0$, the microscopic $b$ deficit has an $O(1/M)$ upper bound. These probability rates are open. The coefficient-one bond $T$ retains its separate PR102 Fourier trial. [PR105](research/reconstruction/branching-order.md)

**Local charged trials on the same reflected bond.** With $M=2N$, $N\ge5$, a single nonzero interval coupon $s:Y^k Fb\to Y^k$ applied to the unit ground has normalized microscopic mean deficit at least $\exp(-C\,{28}^k)$ for $0\le k\le N-2$, even when the coupon depends on $M$. A mean of order $1/M$ therefore requires $k\ge(\log\log M)/\log 28-O(1)$. A bound on the true $b$ gap still needs a spectral argument for general vectors. [PR106](research/reconstruction/local-branch-cost.md)

**Nearby reflected bonds.** [PR107](research/reconstruction/branching-stability.md) preserves finite-size unit leadership, the short-word and single-coupon estimates, and the half-ring comparison on a neighborhood of a cup perturbation of $T^\prime$. The radius is existential. Estimating the half-ring excess and the actual scaled charged gap is still the next test for this bond.

**What survives the earlier failures.** The PR87 pair-only bond has finite estimates, and PR90 and PR91 exclude its coefficients as a universal choice through specific examples. PR89 excludes a different strong-diagonal regime. Mobile hopping removes the requirement for a new pair event on every step of a winding, while the positive-turn hopping bound explains why this stronger hop is outside the reflected method. PR93 proves both terms have positive means over links on bounded scaled bands. PR100 rules out the scaled gap for the original density. PR101 shows that retuning its two positive moves and adding bounded occupancy-only potentials within its hypotheses cannot rescue it. PR84 and PR85 already bound the lowest $b$ energy from above in their respective older Haagerup models; balanced finite strictness does not control its scaled lower limit. [Pair-only obstructions](research/reconstruction/large-loop-bound.md) · [Strong diagonal regime](research/reconstruction/vacancy-order.md) · [Positive-turn hopping bound](research/reconstruction/turn-transport.md) · [Mobile bond](research/reconstruction/mobile-vacancy.md#1-the-bond-and-its-two-processes) · [Original winding obstruction](research/reconstruction/mobile-winding.md) · [Retuning scope](research/reconstruction/unbranched-mobile.md)

**Variational control.** The fixed-interaction cylinder mesh of [PR49 §2](research/reconstruction/variational-selection.md#2-testing-the-cylinders-on-a-mesh-of-circumferences) uses, for example, even sizes $m_j=2j^2$ and spatial samples at $2m_j$, with $\mathcal D>1$ for PR10 T-C. The separate compact-family example shows why small moving defects alone are insufficient. [PR50](research/reconstruction/pressure-stability.md) transfers moving tests under two-sided pressure control, with interior compactness and uniform strict cylinder slack in its affine case. The spatial comparison includes $n$ and $2n$, so $c\le1$ and $C\ge2$ in its comparison window.

**Heat comparison for the PR93 bond.** The independently reviewed [PR93 heat supplement](research/reviews/reconstruction/mobile-supplements.md#s1-trace-comparison-and-the-uniform-heat-test) gives a sufficient criterion: control the normalized tilted zero-block heat and the sum of normalized zero-tilt heats over all nonnegative tag blocks, weighted by $d^k$, uniformly at scaled inverse times down to zero. This sufficient comparison is specific to the PR93 bond.

**Wavelets and primaries.** For a local refinement, test observable product intertwining and actual rescaled-generator intertwining separately, including the heat cost of discarded states. Then use products of scale-dependent compressions to look for a probe with nonzero physical form factors and a positive-mode Virasoro or Ward test. Reverse discovery of a primary in an interacting chain is open. F5 gives the original even NS benchmark with time. F1 shows that a bond factor of $3^{-2}$ can coexist with vanishing actual vacuum-image overlap, and PR15 controls hidden finite-energy states. [What the ascending maps measure](research/reconstruction/README.md#what-the-ascending-maps-measure) · [OAR](research/oar.md) · [F5](research/ising-limit.md) · [PR4](research/reconstruction/wave.md) · [PR15](research/reconstruction/coexistence.md)

The energy criteria and calibrations give different evidence. PR95 bounds the cost and heat of discarded states in the solved blocked-chain test. PR96 transports specified stress-mode products in full output norm on fixed neutral even NS bands, with a whole-operator obstruction along doubling. PR97 separates changing the fixed physical interaction from enlarging the gates: the fixed stencil's first gaps constrain the full generator error, even when compression looks better. [PR95](research/reconstruction/refinement-energy.md) · [PR96](research/reconstruction/wavelet-stress.md) · [PR97](research/reconstruction/filter-tradeoff.md)

**Whole-space refinement.** [PR95](research/reconstruction/refinement-energy.md) propagates the joint base margin and proves a heat bound at $p=1$ when the one-step lower inequality counts the discarded states and has summable losses. At $p=11$, decay of two specific local words, a supplied speed and exclusion of the first-harmonic near-speed resonance give a sufficient wave test. Local preparation needs a further estimate; in the all-large-even reflection setting the extra channel test gives the shrinking-window input. The two solved blocked Ising stencils calibrate these estimates. Identification of a primary in an interacting chain remains a separate problem.

**Physical stress on the F5 tower.** [PR96](research/reconstruction/wavelet-stress.md) supplies a separate result beyond the original F5 conclusion: the actual circuit intertwines fixed products of lattice stress modes on fixed neutral even NS energy bands in full output norm with error $O(N^{-2})$. Along doublings the whole-space stress defect instead grows at least linearly. A changed local density improves the physical energies to fourth order; fourth-order stress convergence also needs the separate chiral representative (8). That representative is used for the mode comparison. It is not identified with a physical continuity current for the changed interaction. Neither the Ramond sector nor an interacting-chain primary is supplied.

**Fixed-dispersion control.** [PR97](research/reconstruction/filter-tradeoff.md) proves a sharp $N^{-2s}$ full generator-intertwining error on fixed bands containing the first excitation for the optimal range-$2s-1$ Majorana stencil in the even NS F5 setting. The lower bound comes from the actual first gaps at the two sizes and applies to every isometry. The stencil and the actual F5 circuit attain the order. The separate periodic one-particle example has quadratic dispersion and $N^2$ scaling: the compressed comparison improves, while the full generator error does not vanish. This supplies a control for the wavelet direction without a result for interacting bonds.

**A solved primary selection on the F5 tower.** [PR98](research/reconstruction/ascending-fields.md) ascends fixed-coefficient centred four-strand bilinears in the physical heat quotient and obtains exact weights $1/2$ and $1/4$. Ward and vacuum form-factor tests identify the energy primary and separate its two derivatives from the two identity-family stresses. This is a fixed neutral even NS sector calculation, with no stationary finite channel or claim about other local fields. The next interacting test is to find a probe with nonzero physical form factors and verify its primary Ward data. [Ascending maps and controls](research/reconstruction/README.md#what-the-ascending-maps-measure)

**Interacting Fibonacci next test.** [PR99](research/reconstruction/detail-charge.md) excludes final fine images fixing even one proper contiguous block to unit charge, for any width and with internal entanglement allowed. The PR95 application requires a nonnegative predecessor energy. Test cut-crossing gates that mix the block charge against the fine vacuum and the whole-space energy comparison. The explicit local rotation can match one boundary bond expectation, leaving both comparisons open.

## The half-turn test

For fixed (R) bonds on all sufficiently large even rings, the reviewed unit route uses strict unit purity, shrinking-window preparation or a half-turn test, a common-speed wave test and the absolute order threshold below $\log 2$ for some fixed pair of separated windows. The wave can be tested by five static responses, with nonvanishing at the third harmonic and a comparison across independently large even sizes. When purity and shrinking-window preparation, or the two-temperature condition, hold on all sufficiently large even rings, order and static speed may be tested on a chosen unbounded even schedule. The conclusion then holds on that schedule. [Schedule supplement](research/reviews/reconstruction/velocity-schedules.md) Only the half-turn measurement can be restricted to multiples of 40. For an interaction without (R), the PR47/58 route still assumes its joint pre-gap estimates. [Unit criterion and static speed](research/reconstruction/neutral-reconstruction.md) · [Gap and survival check](research/reviews/reconstruction/order-cross-check.md)

The half-turn test excludes an appreciably nonconstant bit read with vanishing disagreement on opposite short arcs. The original PR13 reduction used both strict cylinder estimates; PR48 uses unit purity in their place. [PR67](research/reconstruction/thermal-preparation.md) can replace unit purity and preparation by the two-temperature inequality on the full interval algebra. Restrict the normalized global thermal square and fix the temperatures and arc before the size limit. A repeated thermal bit can have vanishing vacuum probability. The separate vacuum estimate excludes a repeated nonconstant vacuum bit when the unit ground is simple and uniformly gapped.

**19 December 2026.** PR43 gives a conditional shell criterion and Ising controls. PR65 proves even periodic shrinking-window preparation by finite covariances and gives fixed-arc preparation for equal-rate signed seams without a fixed-arc rate. Its even-schedule replacement does not change the odd-schedule PR43.3 argument or the other hypotheses of PR1. [PR43](research/reconstruction/annular-preparation.md) · [PR65](research/reconstruction/free-preparation.md)

The order observable measures relative entropy from deleting the charged operations between two windows. A nonunit zero forces a lower bound for each fixed separated pair under the stated pre-gap inputs. With the joint gap, heat growth and preparation, necessity gives an eligible fixed pair, not passage at every prescribed pair. The independently reviewed fixed-pair supplement S1 in the PR59 report gives a separate survival argument. [PR51](research/reconstruction/charged-order.md) · [PR58](research/reconstruction/order-gap.md) · [PR59 fixed-pair supplement](research/reviews/reconstruction/survival-supplement.md)

## Physical reconstruction

Keep three objects distinct in every report.

1. **States.** Take the support of the limiting positive-time heat with the same subtraction in all punctures. Survival is a spectral statement.
2. **Operations.** Use all local word endomorphisms for the net $A$ and the regular closed path heights for $B$. Track the output and adjoint on each physical input, including leakage in ordered products and time translates. A list of limiting energies cannot identify either net.
3. **Comparison across scales.** The [conditional theorem](research/reconstruction/principle.md) gives joint subsequences. Record the chosen comparisons and whether they preserve the inclusion, charges and their products. No exact nesting of the finite algebras is part of PR0.

Writing $\mathcal D=\sum_i d_i^2$, the expected outputs under the four tests are
$$
 \operatorname{DHR}(A)\simeq_{\rm br} Z(\mathcal C),\qquad
 [B(I):\pi A(I)]=\mathcal D,\qquad
 \mu_A=\mathcal D^2,\quad \mu_B=1.
$$
Here the sector assertion concerns localised representations on the cut line and the Minkowski patch. The [oriented inclusion](research/reconstruction/inclusion.md#5-fixing-the-tensor-order) and the multiplication of its local fields distinguish the original category within its Morita class. The regular height choice supplies that information microscopically. [Physical seams](research/reconstruction/seams.md) give a second calculation in the stated class of representations.

## Controls and open cases

- **Positive controls.** Use [half-$E_8$](research/generator.md) with $Y=1\oplus x$ and the [ordinary Fibonacci cups](research/uniform-conformal.md). PR16 identifies the [closed height nets](research/reconstruction/minimal.md) at $144/145$ and $7/10$ per ray, respectively. Their unmarked height comparison holds on the full sequence. The individual puncture decompositions and the full marked comparison remain separate.
- **Two independent failures.** [PR15](research/reconstruction/coexistence.md) has both cylinder ratios and the desired vacuum response, yet a bounded-energy state is orthogonal to every proper-arc preparation. [PR14](research/reconstruction/families.md) preserves preparation at unequal speeds and fails the propagation test. These are controls for proposed implications.
- **Beyond the cup range.** The [crossing estimates at $d=2$](research/endpoint-crossings.md) leave preparation and the stress estimates open there. A product of Fibonacci layers can have a generating strand of dimension above two. The threshold for one cup sum is not a categorical obstruction.
- **Haagerup.** Use [junction weights](research/positive-heights.md) or the [sum of simples](research/sum-vertex.md) to challenge a general rule. Require estimates at the needed aspect ratios. Neither [fixed-time winding](research/winding-transfer.md) nor a [commuting transfer](research/vertex-transfer.md) supplies them. The [supplied Haagerup theory](research/haagerup-vector.md) remains a benchmark.

**19 December 2026.** [PR71](research/reconstruction/zero-algebra.md) gives the charged zero spaces a connected commutative special dagger Frobenius algebra structure under the PR47.1 pre-gap extraction hypotheses. For Haagerup, with a uniform simple unit gap and such extractions along every size sequence, the joint gap is equivalent to a strictly positive lower limit for the lowest scaled energy in puncture $b$. The categorical part of HJ29 ensures that a nonunit zero forces that puncture to have a zero. The test still needs the sequence hypotheses and a bound for one chosen interaction.

**19 December 2026.** [PR70](research/reconstruction/closure-limits.md) bounds what these seed constructions can reach. Starting from weakly integral, Fibonacci and half-$E_8$ seeds, all six categorical moves leave Haagerup, Asaeda–Haagerup, $2221$ and extended Haagerup outside the available outputs. The moves are Morita changes, dominant unitary functors, Deligne products, faithful finite-group extensions, equivariantizations and full subcategories. At arbitrary ordinary cup levels the all-move field statement is containment. Prime-field ancestry supplies exclusion when there are no full-subcategory moves. For standard principal ADE and weakly integral seeds, the stronger exclusion allows full subcategories provided none lies downstream of a Morita change or a general dominant functor other than de-equivariantization. These statements concern the reach of specified seeds and moves. Direct selection for the target categories remains open. [Scope recheck](research/reviews/reconstruction/closure-scope.md)

**19 December 2026.** [PR72](research/reconstruction/channel-transport.md) conditionally rules out the bare scalar response as the whole current in the stated Haagerup variant. The argument needs a positive lower limit of the simple unit scaled gap; it takes the size lower limit at fixed energy cutoff before removing that cutoff. It leaves the gap and purity of the bonds open, including the possibility of dressed effective spin degrees of freedom.

**19 December 2026.** [PR73](research/reconstruction/noninvertible-twist.md) gives a charged upper bound when a Lipschitz path of crossings on one strand satisfies both unitarities and the two-site bond identity, and its terminal lift contains the central unit. In the even-cell $S_3$ control the scaled deficit tends to $2\pi/9$, using the usual continuous $U(1)$ twist for a noninvertible puncture. A modified control has an exact charged zero. Exact-path rigidity concerns the specified single-strand endpoints; the limiting-density restriction needs the whole-trial hypotheses of §5. PR73 supplements C1 and C2 passed independent review. The path-regularity supplement C3 remains proposed pending its citation repair. [PR73 supplement review](research/reviews/reconstruction/twist-supplements.md)

**19 December 2026.** [PR74](research/reconstruction/winding-bound.md) identifies the flux punctures and the unit ground of the three-colour Potts chain. The two-sided order-$1/N$ estimate for both nonidentity classes, and the lower bound for every centraliser representation over those classes, use the two-direction critical crossing input at cluster weight three. The estimates cover all sufficiently large sizes. The equal-parameter path obstruction concerns only the two specified lifts and this bond.

**19 December 2026.** [PR76](research/reconstruction/interaction-rigidity.md) excludes the exact path for the two specified Haagerup seed bonds using the trivalent exchange. Its extension to a limiting density requires the stated density test. The balanced family reduces to a plain path on the full orientation, and unequal weights reduce to a path on the noninvertible label. The source gap and cylinder tests remain open.

**19 December 2026.** [PR79](research/reconstruction/twist-determinant.md) rules out the specified plain Haagerup lift path on the single-strand data needed by the balanced bond. Its determinant class can cancel for multiple copies. The obstruction does not rule out a conformal limit or another preparation mechanism.

**19 December 2026.** [PR75](research/reconstruction/biunitary-path.md) identifies the six phase orbits as connected components for crossings of one Haagerup $\rho$ with the specified fixed $X$. Both unitarities are imposed on the actual finite crossing maps. Compactness separates these components from the stated endpoint by a positive path defect, without a numerical margin. The exact certificate checks all 48 specified reductions, including 24 distinct ones. This local component calculation is separate from the determinant invariant of [PR79](research/reconstruction/twist-determinant.md).

**19 December 2026.** [PR82](research/reconstruction/auxiliary-stiffness.md) proves a strictly positive microscopic gap in puncture $b$ for the balanced PR76 Haagerup bond at every scheduled even size. The auxiliary twist curvature supplies a lower bound through the smaller of $1/(2N)$ and $\log((1+d_\rho)/2)$ times that response. Positivity supplies no uniform inverse-circumference lower bound. The small-size diagnostic suggests decay of the scaled response, without proving a rate. [PR85](research/reconstruction/annular-flux.md) proves the strict auxiliary inequality required by stiffness supplement S1 of the PR82 report.

**19 December 2026.** [PR85](research/reconstruction/annular-flux.md) computes the charge-zero gap of the balanced Haagerup bond as the exact finite pressure difference $G_N=P_N(D)-P_N(\mu)$, with the two weights $D=1+d_\rho$ and $\mu=1-d_\rho^{-1}$. On the inherited even schedule, the full microscopic gap in $b$ is at least $\min\{G_N,1/(2N)\}$ and at most $G_N\le C/N$ with the common unit subtraction. The pressure comparison uses the charge-zero annular matrix. The unresolved lower bound is whether $NG_N$ stays bounded away from zero.

**19 December 2026.** [PR83–84](research/reconstruction/terminal-path.md) realize a charged winding upper bound for the Haagerup tensor generator $b$. The exact finite path starts at two copies of its central crossing and ends at a noncentral auxiliary seam preserving an ordinary unit. The selected state lies in the actual $b$ puncture, with the original interaction and unit subtraction. On sufficiently large even rings the lowest $b$ energy is bounded above by a constant times $1/N$ for the cup-algebra bonds of PR84.3, including balanced and unequal couplings. This supplies the upper clause for that generator. PR82 gives strict finite positivity for the balanced bond, and PR85 gives its complementary pressure comparison; no uniform positive scaled lower bound is supplied. The trivalent and orientation-identified bonds are outside the path result. Supplement S1 of the terminal cross-check places the trial at charge zero for the stated PR76 bonds. Its supplement C1 only excludes the specific Ising sign crossing with the stated auxiliary and cup conditions. [Independent verdict](research/reviews/reconstruction/terminal-supplements.md)

**19 December 2026.** [PR87](research/reconstruction/vacancy-chain.md) gives a vacancy-and-pair-conversion family on all nontrivial inputs, with finite reflection, energy regularity and common-subtraction estimates. The prescribed coefficients (2) fail as a universal choice: [PR90](research/reconstruction/vacancy-obstruction.md) treats every tied minimum in its exponent-two pointed example, and [PR91](research/reconstruction/large-loop-bound.md) treats the positive-sign cyclic Tambara–Yamagami examples with the large-dimension and positive fusion witness hypotheses. These rule out the stated bond choice, while some overlapping categories have a different passing chain by [PR86](research/reconstruction/ty-transfer.md). The tiny adverse Haagerup diagnostic does not establish a gap failure at that dimension.

For this family [PR88](research/reconstruction/vacancy-flux.md) proves finite strict positivity in its stated setting. A positive lower limit for both scaled auxiliary gaps would supply the uniform joint gap, and the two bounds are necessary if a fusion eigenvalue is strictly between zero and $d$. At the Haagerup trial point those scaled estimates remain open. The [joined review](research/reviews/reconstruction/vacancy-cross-check.md) accepts the core theorems; its proposed S1 and S2 remain separate.

**19 December 2026.** [PR89](research/reconstruction/vacancy-order.md) excludes a separate strong-diagonal regime. Its exponentially small tilt gain requires $k\ge10^{14}$ and the specified coefficient and finite-history hypotheses. A positive proper fusion witness turns that estimate into gap failure. This gives no conclusion at the prescribed $k=1/4$.

**19 December 2026.** [PR92](research/reconstruction/turn-transport.md) bounds the end-to-end hop across a vacancy by the normalized pair-conversion matrix element divided by $\sqrt d$ for an occupied simple of dimension $d$. This needs positivity of the full turn. It is an estimate on a single bond and gives no winding or uniform gap bound.

## Subfactor testbed

**18 December 2026.** Use [PR19](research/reconstruction/testbed.md) for the resolutions and source checks. The first interval length below counts original $Y=1\oplus x$ cells. The number of extra directions is the real dimension of the Hermitian complement of the internal Temperley–Lieb algebra there. Changing the site can change this number. Keep half-$E_8$ as the running positive control and PR0 as the goal across categories.

| Supplied example | First length and extra directions | Experiment |
|---|---|---|
| $3^{\mathbb Z_4}$ | 2 cells, 2 directions | Split $r_2$ from $r_1,r_3$. Use [ordinary closed heights](#the-order-four-experiment) at fixed nonzero field. |
| $2221$, classical Izumi–Xu | 2 cells, 17 directions | Known chiral control in the orientation of [Bischoff, Remark 4.8 p. 11](https://arxiv.org/pdf/1506.02606#page=11). Keep its complex conjugate separate. Withhold the chiral input when selecting the interaction. |
| Izumi–Xu near-group systems $\mathbb Z_4+4$ and $(\mathbb Z_4\times\mathbb Z_4)+16$ | 2 cells, 29 and 329 directions | Test estimates on the full repeated channel. Keep the two order-four systems distinct when using associators. Use the specified order-16 system in PR21. |
| Asaeda–Haagerup $\mathcal{AH}_2$ | 3 cells, 1 direction | Contrast $\alpha\pi$ and $\eta$ with categorical trace weights. Check the four-cell reflection construction and leakage from the bounded energy bands. |
| Extended Haagerup $\mathcal{EH}_2$ | 4 cells, 1 direction | Resolve the two depth-eight summands $P,Q'$ in the original principal even part. Compare with the other rank-22 centre above. |

### The order-four experiment

On $Y=1\oplus\rho$ the PR20 trial adds a fixed channel contrast on disjoint cell pairs. The ordinary closed-height test of PR31 seeks one dominant vacuum, an odd excitation at bounded scaled energy, local preparation and the wave response. [PR20](research/reconstruction/cut-bonds.md) · [PR31](research/reconstruction/closed-test.md)

| Date | Finding | Consequence for the fixed trial |
|---|---|---|
| 18 December 2026 | The zero-field chain retains only seven puncture labels at bounded scaled energy, with two nearly degenerate unit states. Shrinking fields do not repair the spatial comparison. | The uniform cup point and the measured weak window fail. [PR24](research/reconstruction/cup-cylinders.md) · [PR26](research/reconstruction/weak-channel.md) · [PR28](research/reconstruction/seven-punctures.md) |
| 19 December 2026 | With the cut held fixed, Hermitian transpose-invariant interior perturbations $tV$ with $\|V\|\le1$ fail throughout an existential interval $0\le t\le\eta$. The all-even scaled gap above the surviving band grows faster than $\log N$ at a fixed field; the uniform unscaled gap is dyadic. | The closed counts are 5, 8 or 13 at a fixed field. The next candidate needs to pass beyond this neighborhood. [PR46](research/reconstruction/field-controls.md) |
| 19 December 2026 | At large field PR53 gives a conditional obstruction and identifies the positive compressed bond on finite rings. | Test the dimension-weighted compressed heat divided by its bulk factor and by $\mathcal D$ at $bN,2bN,3bN$, and the off-support mass at $bN$ in both readings. No compressed phase presently passes those hypotheses. [PR53](research/reconstruction/compressed-dynamics.md) |

Use the [four-arm path matrices](research/reconstruction/four-arms.md) and [PR34 response threshold](research/reconstruction/ground-response.md) as independent controls. [PR21](research/reconstruction/matched-loops.md) shows why equality of cup-only vacuum measurements cannot replace the word and puncture tests.

### The separate chiral candidate at eight

**18 December 2026.** [PR35](research/reconstruction/order-four-characters.md) gives all possible unflavoured character vectors at $c=8$ with the order-four data and a unique weight-zero vacuum. [PR36](research/reconstruction/order-four-positivity.md) proves all three pass nonnegative integrality. Under the unitary VOA and labelled Zhu hypotheses of [PR37](research/reconstruction/order-four-currents.md) only $x=0$ survives. The vacuum begins $q^{-1/3}(1+4q+65q^2+460q^3+\cdots)$. The currents form $\mathfrak{sl}_2$ at level four and one abelian direction normalised to squared length ten. See the [guide](notes/order-four.md), [quartic restrictions](research/reconstruction/order-four-quartic.md) and [ambient lattice](research/reconstruction/order-four-lattice.md). Realisation remains open. Do not feed these chiral characters into the PR20 Hamiltonian.

**Next construction test.** Work in the lattice $L=\{m\in\mathbb Z^8:\sum m_i\in4\mathbb Z\}$. Start with the four fixed currents, the conformal vector and the [charge-five pair](research/reconstruction/order-four-fields.md#2-two-charged-fields-and-their-products). Determine the remaining multiplets in [PR40 (1)](research/reconstruction/order-four-fields.md#1-the-weight-two-space) by imposing closure of their singular products, starting with the unique charge-four singlet line. Test against the [stress split](research/reconstruction/order-four-coset.md). An extra current or an extra weight-two state rules out the proposed choice. A consistent low-grade space still requires all products, strong rationality and ribbon equivalence.

**A second route.** In the separate order-two extension, [PR42](research/reconstruction/order-four-rank-four.md) determines the commutant of the charge-four Virasoro algebra. It is the rank-four lattice theory of determinant 25 in (1) there. Determine the complementary charge-four theory and the allowed extension of their product. Keep the order-two extension separate from the order-four fixed lattice inside $E_8$.

**Separate comparisons.** PR16 identifies the full-sequence unmarked closed height net for the Fibonacci and half-$E_8$ cup controls under its hypotheses. It leaves the marked charged comparison to the extra joint table condition. The charge-eight order-four analysis constrains candidate characters, fields and products; a VOA construction and the full ribbon identification remain open. The [formalisation guide](notes/formalisation.md) tracks reviewed statements and their source pins independently of these existence questions. [Unmarked closed heights](research/reconstruction/minimal.md) · [Marked comparison](research/reconstruction/comparison.md)

## Review queue

The [register](research/README.md) governs mathematical status. The following earlier proposals still await independent review. Resume one when it bears on the current question or a claim needs checking.

| Proposals | Scope still to verify |
|---|---|
| [A89](research/intermediate-rigidity.md), [A90](research/full-cup-limit.md), [A91](research/fusion-phase.md), [A92](research/full-charge-limit.md) | Rigidity, adjacent sizes, phase choices and simultaneous marked charged products |
| [R66](research/commuting-sectors.md), [R67](research/chiral-parts.md), [R68](research/virasoro-branches.md), [R69](research/golden-spectrum.md), [R70](research/exceptional-rays.md), [R71](research/exceptional-spectrum.md) | Chiral extensions, matching and individual puncture spectra. PR16 does not use this chain. |
| [R72](research/massive-rows.md), [R73](research/square-interfaces.md), [A109](research/cellular-charges.md) | Uniformity in arrow flux, torus periods, rank-two contributions and winding on squares |
| [C2](research/particle-current.md), [C3](research/current-compression.md), [C4](research/sum-current.md) | One-site conserved endpoints, placements, partial traces and twist signs. These labels belong to the older current studies. |

[L2](research/golden-lines.md#4-physical-endpoints-and-actual-boundaries) on actual boundaries and [T8](research/branching-coset.md) on coset selection remain open. Retain the distinction between an open conjecture and a proof awaiting review.

## Decisions across projects

**19 December 2026.** The user made the [joint compatibility theory](#small-implies-near) the top research priority within PR0. The branching, half-ring, half-turn and individual-bond tests became calibrations. Past results, their review status and the separate L94 theorem are unchanged.

**18 December 2026.** The common inverse construction is a reviewed achievement. PR0 is the active goal. Focus on analytic inequalities, with no large numerical searches. Previous studies are available as tools and controls. The [archive](archive/2026-12-18/README.md) records the superseded work plan, including failed approaches and earlier decisions.

The coordinator updates this handoff and the [claim register](research/README.md) when results land. Record the precise hypotheses, verdict, failure mode and next decisive test. Follow [AGENTS.md](AGENTS.md) for proof and review conventions and the [README](README.md#running-the-checks) for checks.
