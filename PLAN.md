# Physical reconstruction from fusion data

*Research plan and handoff · 19 December 2026*

## Current handoff

**Goal.** [PR0](#direct-reconstruction-conjecture) remains open beyond the classes with fixed passing interactions. The missing result is a categorical rule that produces a fixed bond and uniform estimates for every nontrivial unitary fusion category. [PR69](research/reconstruction/group-theoretical.md) settles the group-theoretical class. [PR57](research/reconstruction/permutation-cups.md) supplies a multiplicity-free nonintegral family. [L94](#the-uniform-inverse-construction) remains the separate supplied-theory theorem.

**Decisive tests.** For the order-four trial, find a change of band outside the excluded fixed small-field neighborhood, or settle the compressed heat tests at large field. For Haagerup, seek a fixed interaction with the pre-gap sequence estimates and a uniform positive lower bound on the lowest scaled energy in puncture $b$. The known transfer moves from named seeds cannot reach these Haagerup-type targets through the stated routes. [Order-four experiment](#the-order-four-experiment) · [Haagerup test](research/reconstruction/zero-algebra.md#3-haagerup-and-an-improvement-for-a-pointed-input) · [Closure limits](research/reconstruction/closure-limits.md)

**Active studies.** PR61–62 supply finite estimates for a tested family of source interactions; selecting a passing member remains open. PR72–73 are under investigation. The [claim register](research/README.md) governs mathematical status. [Programme](notes/programme.md) · [Proof map](research/reconstruction/README.md) · [18 December handoff](archive/2026-12-18/PLAN.md)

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

## Next analytic steps

| Priority | What is open | Decisive check |
|---|---|---|
| Interaction selection | No common recipe yet covers the inputs left outside the reviewed families and transfers. | Keep a candidate density fixed, test it on a multiplicity-free generating site first, and prove the same bounds on the full schedule. |
| Order-four testbed | Fixed small interior fields with the cut bond held fixed are excluded. | Locate a band change, or prove the three compressed heat moments and off-support bound for a large-field bond. [PR46](research/reconstruction/field-controls.md) · [PR53](research/reconstruction/compressed-dynamics.md) |
| Haagerup testbed | One puncture detects the gap under the full pre-gap sequence hypotheses. | Produce one fixed interaction and bound the bottom of its puncture $b$ away from zero in scaled units. [PR71](research/reconstruction/zero-algebra.md) |
| Local preparation and propagation | Positive shell comparisons remain conditional beyond the verified controls. Common speed is independent of preparation. | Test effects on the full word algebra with the unit tests where (R) is available, and use the general joint tests otherwise. [Annular criterion](research/reconstruction/annular-preparation.md) · [Unequal speeds](research/reconstruction/families.md) |

**19 December 2026.** [PR49 §2](research/reconstruction/variational-selection.md#2-testing-the-cylinders-on-a-mesh-of-circumferences) gives a fixed-interaction even mesh, for example $m_j=2j^2$, with spatial samples at $2m_j$ and $\mathcal D>1$ for PR10 T-C. The separate compact-family example shows why small moving test defects alone are insufficient. [PR50](research/reconstruction/pressure-stability.md) can transfer moving estimates when the two-sided pressure remainder and relative drift are controlled. For the spatial comparison include $n$ and $2n$, so $c\le1$ and $C\ge2$ in its comparison window. The affine case also needs interior compactness and uniform strict cylinder slack.

**19 December 2026.** [PR66](research/reconstruction/massive-certificate.md) can certify an exponentially narrow band with a uniform unscaled gap above it from a successful two-size seed. The explicit two-element group control shows why failure of the certificate is compatible with first-order coexistence.

**19 December 2026.** [PR61](research/reconstruction/interaction-seed.md) constructs one family of fixed, two-orientation bonds from categorical data on large even cell counts. It proves energy regularity and a bounded second scaled unit energy. [PR62](research/reconstruction/seed-estimates.md) gives a tower of unit excitations if the simple unit ground has a uniform scaled gap. The [corrected Theorem X](research/reviews/reconstruction/interaction-obstruction-check.md) excludes every minimum-dimension choice in PR61 §5 on the stated Tambara–Yamagami product family, with or without the optional preference. Larger sites, balanced exchanges, other coefficients and the Haagerup choices remain outside this obstruction. A bounded second unit energy and a tower under this hypothesis do not certify preparation, charged survival or the wave law.

## The half-turn test

For fixed (R) bonds on all sufficiently large even rings, the reviewed unit route uses strict unit purity, shrinking-window preparation or a half-turn test, a common-speed wave test and the absolute order threshold below $\log 2$ for some fixed pair of separated windows. The wave can be tested by five static responses, with nonvanishing at the third harmonic and a comparison across independently large even sizes. When purity and shrinking-window preparation, or the two-temperature condition, hold on all sufficiently large even rings, order and static speed may be tested on a chosen unbounded even schedule. The conclusion then holds on that schedule. [Schedule supplement](research/reviews/reconstruction/velocity-schedules.md) Only the half-turn measurement can be restricted to multiples of 40. For an interaction without (R), the PR47/58 route still assumes its joint pre-gap estimates. [Unit criterion and static speed](research/reconstruction/neutral-reconstruction.md) · [Gap and survival check](research/reviews/reconstruction/order-cross-check.md)

The half-turn test excludes an appreciably nonconstant bit read with vanishing disagreement on opposite short arcs. The original PR13 reduction used both strict cylinder estimates; PR48 uses unit purity in their place. [PR67](research/reconstruction/thermal-preparation.md) can replace unit purity and preparation by the two-temperature inequality on the full interval algebra. Restrict the normalized global thermal square and fix the temperatures and arc before the size limit. A repeated thermal bit can have vanishing vacuum probability. The separate vacuum estimate excludes a repeated nonconstant vacuum bit when the unit ground is simple and uniformly gapped.

**19 December 2026.** PR43 gives a conditional shell criterion and Ising controls. PR65 proves even periodic shrinking-window preparation by finite covariances and gives fixed-arc preparation for equal-rate signed seams without a fixed-arc rate. Its even-schedule replacement does not change the odd-schedule PR43.3 argument or the other hypotheses of PR1. [PR43](research/reconstruction/annular-preparation.md) · [PR65](research/reconstruction/free-preparation.md)

The order observable measures relative entropy from deleting the charged operations between two windows. A nonunit zero forces a lower bound for each fixed separated pair under the stated pre-gap inputs. With the joint gap, heat growth and preparation, necessity gives an eligible fixed pair, not passage at every prescribed pair. The independently reviewed S1 supplement gives a separate fixed-pair survival argument. [PR51](research/reconstruction/charged-order.md) · [PR58](research/reconstruction/order-gap.md) · [S1](research/reviews/reconstruction/survival-supplement.md)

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

**19 December 2026.** [PR73](research/reconstruction/noninvertible-twist.md) gives a charged upper bound when a Lipschitz path of crossings on one strand satisfies both unitarities and the two-site bond identity, and its terminal lift contains the central unit. In the even-cell $S_3$ control the scaled deficit tends to $2\pi/9$, using the usual continuous $U(1)$ twist for a noninvertible puncture. A modified control has an exact charged zero. Exact-path rigidity concerns the specified single-strand endpoints; the limiting-density restriction needs the whole-trial hypotheses of §5.

**19 December 2026.** [PR74](research/reconstruction/winding-bound.md) identifies the flux punctures and the unit ground of the three-colour Potts chain. The two-sided order-$1/N$ estimate for both nonidentity classes, and the lower bound for every centraliser representation over those classes, use the two-direction critical crossing input at cluster weight three. The estimates cover all sufficiently large sizes. The equal-parameter path obstruction concerns only the two specified lifts and this bond.

**19 December 2026.** [PR76](research/reconstruction/interaction-rigidity.md) excludes the exact path for the two specified Haagerup seed bonds using the trivalent exchange. Its extension to a limiting density requires the stated density test. The balanced family reduces to a plain path on the full orientation, and unequal weights reduce to a path on the noninvertible label. The source gap and cylinder tests remain open.

**19 December 2026.** [PR79](research/reconstruction/twist-determinant.md) rules out the specified plain Haagerup lift path on the single-strand data needed by the balanced bond. Its determinant class can cancel for multiple copies. The obstruction does not rule out a conformal limit or another preparation mechanism.

**19 December 2026.** [PR75](research/reconstruction/biunitary-path.md) identifies the six phase orbits as connected components for crossings of one Haagerup $\rho$ with the specified fixed $X$. Both unitarities are imposed on the actual finite crossing maps. Compactness separates these components from the stated endpoint by a positive path defect, without a numerical margin. The exact certificate checks all 48 specified reductions, including 24 distinct ones. This local component calculation is separate from the determinant invariant of [PR79](research/reconstruction/twist-determinant.md). The [PR73 second check and supplement review](research/reviews/reconstruction/twist-supplements.md) accept C1 and C2. C3 remains proposed pending its citation repair.

**19 December 2026.** [PR82](research/reconstruction/auxiliary-stiffness.md) proves a strictly positive microscopic gap in puncture $b$ for the balanced PR76 Haagerup bond at every scheduled even size. The auxiliary twist curvature supplies a lower bound through the smaller of $1/(2N)$ and $\log((1+d_\rho)/2)$ times that response. Positivity supplies no uniform inverse-circumference lower bound. The small-size diagnostic suggests decay of the scaled response, without proving a rate. [PR85](research/reconstruction/annular-flux.md) proves the strict auxiliary inequality required by S1.

**19 December 2026.** [PR85](research/reconstruction/annular-flux.md) computes the charge-zero gap of the balanced Haagerup bond as the exact finite pressure difference $G_N=P_N(D)-P_N(\mu)$, with the two weights $D=1+d_\rho$ and $\mu=1-d_\rho^{-1}$. On the inherited even schedule, the full microscopic gap in $b$ is at least $\min\{G_N,1/(2N)\}$ and at most $G_N\le C/N$ with the common unit subtraction. The pressure comparison uses the charge-zero annular matrix. The unresolved lower bound is whether $NG_N$ stays bounded away from zero.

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

**18 December 2026.** The common inverse construction is a reviewed achievement. PR0 is the active goal. Focus on analytic inequalities, with no large numerical searches. Previous studies are available as tools and controls. The [archive](archive/2026-12-18/README.md) records the superseded work plan, including failed approaches and earlier decisions.

The coordinator updates this handoff and the [claim register](research/README.md) when results land. Record the precise hypotheses, verdict, failure mode and next decisive test. Follow [AGENTS.md](AGENTS.md) for proof and review conventions and the [README](README.md#running-the-checks) for checks.
