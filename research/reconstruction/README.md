# Direct reconstruction on fusion rings

*25 December 2026. A guide to the proofs and their hypotheses.*

The [direct conjecture PR0](principle.md#6-the-direct-reconstruction-conjecture) asks for one fixed finite-range interaction from each nontrivial unitary fusion category. The [conditional theorem PR1](principle.md#2-a-criterion-for-any-unitary-input) specifies what must hold about that choice. **The current task comes before that choice, and only analytic results for arbitrary unitary fusion categories count towards it.** Proofs for an example or a subclass, $\operatorname{Rep}G$ included, are background and count as no progress. Construct a conformal fixed point of positive, reflection-positive transfer data with charged insertions from the category, then read its local dynamics off it. The [proofs for the transfer step](#fixed-points-of-the-transfer-step) treat every nontrivial unitary fusion category, except PR148 and PR150 on two restricted classes. None constructs a passing rule. [PR151](vacuum-return/README.md) is the leading test, for a simple joint vacuum in the closed limits. The other studies say what would make a rule pass, what an exact return costs, and what the local operations of a supplied rule do. [PR149](transfer-readout/README.md) is a conditional readout. Existence for a general category, the marked hypotheses of that readout and a finite-range interaction are open. The other proofs listed here treat explicit or supplied interactions. Some give passing choices for special inputs, as [PR69](group-theoretical.md) does. The others recognise a good interaction, exclude a bad one or measure what a compression loses. [Fixed point first](../../PLAN.md#fixed-point-first) · [Clock guide](clock/README.md) · [Wilsonian guide](rg/README.md) · [Current handoff](../../PLAN.md#current-handoff)

The interacting Ising work is closed. The [joint compatibility problem](../../PLAN.md#small-implies-near) remains open beyond its reviewed special cases. In the reflected setting the [half-turn experiment](antipode.md) tests preparation under its stated hypotheses, and the [hidden-phase](coexistence.md) and [unequal-speed](families.md) examples show that separate tests are needed. The [uniform inverse theorem L94](../uniform-inverse.md) answers the separate question in which the conformal net is supplied.

## Which hypotheses go where?

1. Fix the site and interaction, the full word algebras and the regular path heights of [PR1 §1](principle.md#1-the-underlying-data). On a general schedule use the four tests of §2. They concern the joint puncture spectrum, local access from the vacuum, energy matrix elements between bounded energy bands and propagation of the vacuum energy response at one speed.
2. The [quarter-turn condition](pressure.md#1-bonds-measurements-and-the-spatial-transfer) on alternating bonds gives (II) for the symmetric cell density. On all sufficiently large even rings the first [strict trace inequality](pressure.md#3-two-strict-purity-tests) also gives the uniform joint gap and heat growth. The second strict inequality supplies survival independently of preparation. With both inequalities the reflected route still needs one local test and [one positive-time response](principle.md#3-one-positive-time-comparison). The general criterion does not require the quarter-turn condition.
3. For the local test use a single scaled inverse temperature in the unit puncture. Test all projections of one short arc against their exact half-turns in [PR13](antipode.md). Equivalently compare the joint state on two distant shrinking windows with the product of its marginals in [PR12](shared.md), or compare the unit thermal state and the ground state on one shrinking window in [PR11](windows.md#3-the-vanishing-window-test). These equivalences use the hypotheses in step 2. The two cylinder inequalities alone can miss [an entire phase](coexistence.md).
4. With all four tests in hand one obtains both nets on common subsequences. For simultaneous comparisons of the marked operations along the **entire sequence**, there is an extra [compact table criterion](comparison.md). For the two ordinary cup examples [PR16](minimal.md) identifies the unmarked height net and its time along the entire sequence without that extra assumption.

There is a shorter route when the category passes the [finite tests in PR31 §2](closed-test.md#2-a-finite-condition-for-using-only-ordinary-heights). With the same finite reflection and size hypotheses one can test all of PR1 on ordinary closed heights. This applies to the order-four trial below.

## Proof map

Use the [foundations register](../README.md#direct-reconstruction) and the [later direct results](../README.md#preparation-interaction-estimates-and-transport) for status. A frozen study may retain its submitted “Proposed” header. Its current status and exact reviewed scope are recorded in the register and signed reports. The shorter labels in the proofs and their reports are local to this collection. For example, C2 in a height calculation means PR7 §2. The older register entry C2 concerns a Haagerup current.

| Register | Internal labels | What the proof supplies |
|---|---|---|
| [PR0](principle.md#6-the-direct-reconstruction-conjecture) | §6 | Open existence conjecture. The multiplicity-free choice is a stronger trial. |
| [PR1](principle.md) | §§1–5 | The conditional theorem, one Poisson profile comparison, the reflection route and the extra all-size hypothesis |
| [PR2](vacuum.md) | V1–V5 | Local preparations, joint representations and closure of surviving labels under fusion |
| [PR3](overlap.md) | M1–M3 | A fractional trace of reduced densities and a sufficient condition for sector survival |
| [PR4](wave.md) | Q1–Q4 | Virasoro fields from compressed energy bounds and damped vacuum measurements |
| [PR5](separation.md) | P1–P4 | Uniform bounds for joint measurements on separated intervals and complementary commutants |
| [PR6](puncture.md) | G1–G3 | Intertwiners away from a point and strong additivity |
| [PR7](height.md) | C1–C3 | The closed height fields, their local multiplication and conformal covariance |
| [PR8](inclusion.md) | D1–D5 | Factors, indices, all localised sectors and the tensor order recovered from the inclusion |
| [PR9](seams.md) | S-A to S-D | One-sided physical endomorphisms and fusion, with a stated restriction on the representation class |
| [PR10](pressure.md) | T-A to T-C | Alternating bonds, two cylinder ratios and the nonuniform local energy bound |
| [PR11](windows.md) | W1–W3 | How a missing component becomes visible on arbitrarily small arcs of the unit ring |
| [PR12](shared.md) | B1 | Three equivalent tests using only the unit thermal state on two arcs |
| [PR13](antipode.md) | B2 | One projection and the exact half-turn, including staggered actions |
| [PR14](families.md) | F-A to F-C | The two-speed control and transport to other heights through a supplied Morita context |
| [PR15](coexistence.md) | X1 | A bounded-energy state invisible to all local preparations from an otherwise critical vacuum |
| [PR16](minimal.md) | K1–K3 | Diagonal tricritical Ising and exceptional $(A_{28},E_8)$ as local height nets, with time, along the full size sequence |
| [PR17](comparison.md) | J1–J3 | A comparison of the whole labelled family from compact sets of three-insertion measurements |
| [PR18](energy.md) | E-A to E-C | An alternative stress criterion under stronger hypotheses on full energy outputs |
| [PR19](testbed.md) | §3 | First new interaction ranges and channel projections on six subfactor inputs |
| [PR20](cut-bonds.md) | §§1–2 | A family passing the finite quarter-turn condition, with a lower bound against all bounded-range cup sums |
| [PR21](matched-loops.md) | §§1–2 | Same vacuum cup measurements at two different sites, yet different sector ranks and density counts |
| [PR22](hyperbolic-row.md) | §§1–3 | Two-row inversion on graphs and arrows above loop value two. Each strip zero has a fixed energy cost |
| [PR23](massive-count.md) | §§1–3 | Counting the exceptional states and bounding the heat of all remaining levels |
| [PR24](cup-cylinders.md) | §§1–3 | Quantum winding, the two phase multiplicities and the two cylinder ratios at zero field |
| [PR25](strong-channel.md) | §§1–3 | Compressed bonds for both strong-field signs, energy density and leakage on a low band |
| [PR26](weak-channel.md) | §§1–3 | The unit pair, uniform quadratic upper bound and the obstruction in shrinking fields |
| [PR27](channel-response.md) | §§1–2 | Strict bulk response and a signed density estimate at every fixed nonzero field |
| [PR28](seven-punctures.md) | §§1–2 | Cellular rank from the multiplication and the order-four table of low levels |
| [PR29](fewer-seams.md) | §§1–2 | How an integer test on the modular matrix reduces the two cylinder measurements |
| [PR30](twisted-vacuum.md) | §§1–3 | Lifting local height operators and excluding a second vacuum in an invertible seam |
| [PR31](closed-test.md) | §§1–3 | Equivalent reconstruction tests on the ordinary closed ring, including the odd field on the four-arm graph |
| [PR32](four-arms.md) | §§1–3 | The path matrices, a phase obstruction and the antiunitary symmetry |
| [PR33](repeated-labels.md) | §§1–3 | Dimension shares at repeated modular entries and a conditional lower bound on $c$ |
| [PR34](ground-response.md) | §§1–3 | A static form of the vacuum comparison and the second-harmonic threshold |
| [PR35](order-four-characters.md) | §§1–3 | Chiral charge-eight modular characters for the rank-26 data and the two free polar coefficients |
| [PR36](order-four-positivity.md) | §§1–2 | A finite arithmetic certificate and an all-orders proof of nonnegative integrality |
| [PR37](order-four-currents.md) | §§1–2 | Quadratic current insertions leave a single candidate under the stated VOA hypotheses |
| [PR38](order-four-quartic.md) | Steps 1–5 | Fourth current traces determine the first representations and abelian charges |
| [PR39](order-four-lattice.md) | §§1–2 | The order-four fixed lattice in $E_8$, two extensions and the positions of the currents |
| [PR40](order-four-fields.md) | §§1–2 | All weight-two current multiplicities and the two forced vertex operators |
| [PR41](order-four-coset.md) | Steps 1–5 | The split into four commuting stresses and the charge-five weights |
| [PR42](order-four-rank-four.md) | Steps 1–4 | A rank-four lattice commutant in the order-two extension and its fixed part |
| [PR43](annular-preparation.md) | §§1–5 | Shell overlaps and full local matrices, the Ising power bound and signed-seam preparation, and two controls |
| [PR44](annular-controls.md) | §§1–3 | Recutting, the fixed join penalty and transfer of all four tests in a supplied compatible Morita context |
| [PR45](field-selection.md) | §§1–4 | Reference-band moments, two scalar compressions, a conditional dyadic relative bound and local filters |
| [PR46](field-controls.md) | §§1–5 | Fixed small-field stability and the resulting order-four purity and joint gap obstruction |
| [PR47](neutral-pair.md) | §§1–4 | Double-crossing bounds on the pair response and its test for the joint gap and charged bottom energies |
| [PR48](neutral-tests.md) | §§1–3 | Four tests on the unit ring in the reflection setting, with either shrinking windows or a half-turn |
| [PR49](variational-selection.md) | §§1–2 | A compactness counterexample for joint testing and an even-mesh criterion for cylinder traces of one fixed interaction |
| [PR50](pressure-stability.md) | §§1–4 | Pressure-controlled transfer from moving tests to a fixed interaction, and attainment with uniform slack in an affine region |
| [PR51](charged-order.md) | §§1–5 | Finite charged order, quarter-shift calibration and vanishing on shrinking separated windows |
| [PR52](group-transport.md) | §§1–4 | Both untwisted finite-group inputs on all large even rings, with the fixed interactions, preparation and physical time |
| [PR53](compressed-dynamics.md) | §§1–4 | Conditional persistence at large fixed penalty and the explicit positive compressed order-four bond |
| [PR54](dominant-descent.md) | §§1–3 | Descent of the four PR1 tests under a supplied dominant unitary tensor functor |
| [PR55](twisted-descent.md) | §§1–3 | Twisted finite pointed inputs via a finite cover. The [reviewed repaired S3](../reviews/reconstruction/group-theoretical-check.md) and PR65 give the group-theoretical extension. |
| [PR56](permutation-layers.md) | §§1–5 | Equivariant sites and transport of the four tests through a faithful permutation of reflected layers |
| [PR57](permutation-cups.md) | §§1–4 | Multiplicity-free Fibonacci equivariantizations, the site dimension bound and an optional critical spin addition |
| [PR58](order-gap.md) | §§1–4 | A fixed pair certifies the gap and bounds the dimension-weighted zero count |
| [PR59](order-quantization.md) | §§1–3 | Subcategory expectations and survival of every puncture from the joint gap, heat growth and preparation |
| [PR60](subcategory-transfer.md) | §§1–4 | Transfer of all four tests from a passing ambient chain to a full nontrivial fusion subcategory |
| [PR61](interaction-seed.md) | §§1–5 | Fixed two-orientation candidates, domination and unit energy bounds |
| [PR62](seed-estimates.md) | §§1–5 | Conditional unit excitation tower and a scalar-grading flux estimate |
| [PR63](velocity-selection.md) | §§1–5 | Five static measurements and a mixed-size test for a common speed |
| [PR64](response-estimates.md) | §§1–2 | A dimer response from escaping energies and tests on the unequal-speed and hidden-phase controls |
| [PR65](free-preparation.md) | §§1–3 | Finite covariance bounds, even periodic shrinking windows and the signed-seam preparation consequence |
| [PR66](massive-certificate.md) | §§1–5 | Conditional two-size certificate for a uniform unscaled gap, with a first-order coexistence control |
| [PR67](thermal-preparation.md) | §§1–4 | A two-temperature unit test for purity and preparation, and a distinct vacuum correlation bound |
| [PR68](neutral-reconstruction.md) | §§1–5 | Consolidated unit-ring tests with static speed and a two-temperature alternative |
| [PR69](group-theoretical.md) | §§1–4 | A finite prescription for every nontrivial unitary group-theoretical input and the reach of the two transports |
| [PR70](closure-limits.md) | §§1–3 | Dimension-field limits for the six moves from the named seeds and the separately scoped ADE cases |
| [PR71](zero-algebra.md) | §§1–3 | Zero-energy algebra and conditional gap tests, including one Haagerup puncture |
| [PR72](channel-transport.md) | §§1–4 | Phase comparisons and a conditional lower bound for non-scalar current response |
| [PR73](noninvertible-twist.md) | §§1–5 | A conditional noninvertible winding upper bound and single-strand obstructions |
| [PR74](winding-bound.md) | §§1–2 | Conditional winding bounds for Potts flux and a specific equal-parameter path obstruction |
| [PR75](biunitary-path.md) | §§1–6 | The six phase components for one fixed Haagerup strand and an existential defect along joining paths |
| [PR76](interaction-rigidity.md) | §§1–5 | Exact-path restrictions for specified Haagerup exchanges and a conditional density obstruction |
| [PR77](fluctuating-length.md) | §§1–6 | The full Ising fusion category with a multiplicity-free site and a fixed range-three density |
| [PR78](length-controls.md) | §§1–2 | Full-interval Gaussian comparison at nearby discrete lengths and fillings |
| [PR79](twist-determinant.md) | §§1–3 | Determinant obstruction for the specified Haagerup paths and the effect of multiplicities |
| [PR80](graded-transfer.md) | §§1–5 | Fluctuating-length transfer from a passing paired chain to the full graded category |
| [PR81](graded-controls.md) | §§1–6 | Paired controls, the second vacuum lift and the odd-length estimates for either pure sign |
| [PR82](auxiliary-stiffness.md) | §§1–2 and reviewed supplements | A finite strict Haagerup flux gap from the auxiliary twist response, with the size bound open |
| [PR83](auxiliary-twist.md) | §§1–2 | A noncentral terminal comparison for an upper bound in the actual charged sector |
| [PR84](terminal-path.md) | §§1–3 | A certified doubled path yielding the Haagerup $b$ upper bound |
| [PR85](annular-flux.md) | §§1–2 | Exact two-weight annular pressure in the charge-zero spaces and the full Haagerup $b$ gap bound |
| [PR86](ty-transfer.md) | §§1–5 | Fixed Tambara–Yamagami examples and an isotropic quotient transfer |
| [PR87](vacancy-chain.md) | §§1–4 | Vacancy and pair conversion, finite estimates and the conditional charged upper bound |
| [PR88](vacancy-flux.md) | §§1–4 | Two scaled matrix tests for the joint gap, with the converse under a positive proper fusion eigenvalue |
| [PR89](vacancy-order.md) | §§1–3 | Strong-diagonal occupation and conditional exponential tilt bounds |
| [PR90](vacancy-obstruction.md) | §§1–3 | Failure of the uniform gap for every tied minimum in the specified pointed example |
| [PR91](large-loop-bound.md) | §§1–3 | Exponential tilt bound and gap obstruction in the specified large-dimension examples |
| [PR92](turn-transport.md) | §§1–2 | Full turn positivity bounds label hopping and distinguishes it from pair conversion |
| [PR93](mobile-vacancy.md) | §§1–4 | Three necessary and sufficient scaled joint-gap tests for the specified mobile Haagerup bond |
| [PR94](mobile-spectrum.md) | Finite spectrum | The Hermitian physical matching sector and the two-tag quotient, with eigenvalue multiplicities |
| [PR95](refinement-energy.md) | §§1–5 | Whole-space refinement criteria for gaps, heat, waves and a separate local preparation test |
| [PR96](wavelet-stress.md) | §§1–5 | Fixed-band full-output Virasoro transport in the actual F5 circuit, with a whole-space obstruction |
| [PR97](filter-tradeoff.md) | §§1–3 | Sharp fixed-stencil generator error and a separate quadratic compression example |
| [PR98](ascending-fields.md) | §§1–5 | Exact ascending eigenvalues for a five-dimensional physical bilinear image and its Ward selection |
| [PR99](detail-charge.md) | §§1–3 | Fixed unit-block charge obstructs Fibonacci vacuum transport and the whole-space energy test |
| [PR100](mobile-winding.md) | §§1–5 | Vanishing scaled tilt gain for the fixed PR93 density at $d>3$ and failure of its Haagerup joint gap |
| [PR101](unbranched-mobile.md) | Steps 1–4 | Positive occupancy-only retuning preserves the nonbranching tilt obstruction at $d>3$ and the actual joint-gap failure in Haagerup |
| [PR102](branching-bond.md) | §§1–4 | Fourier trial bound in the actual Haagerup $b$ puncture and activity of the coefficient-one branch |
| [PR103](branching-turn.md) | §§1–4 | Strict finite-size joint unit gap and short-word probability bounds for a distinct reflected branching bond |
| [PR104](branching-algebra.md) | §§1–4 | Individual Haagerup branching links generate word and puncture algebras |
| [PR105](branching-order.md) | §§1–2 | Two-momentum reduction and half-ring invertible-charge test for the reflected bond |
| [PR106](local-branch-cost.md) | Single interval coupon | Microscopic mean-energy cost of local $b$ trials on the reflected branch |
| [PR107](branching-stability.md) | Reflected neighborhood | Open family of strictly positive turns retaining the finite-size and local tests |
| [PR108](refinement-complex.md) | PR108.1–PR108.9 | A small two-sided defect forces zero Majorana mass uniformly in depth, the deformation complex and the invisible speed ratio |
| [PR109](ising-repair.md) | PR109.1–PR109.4 | One corrected density, a local tower with losses summable uniformly in depth, preparation at unequal speeds, and what supplied maps must look like |
| [PR110](ising-wave.md) | PR110.1–PR110.5 | The three coefficients to tune, a finite wave measurement that bounds them, and one nearby density passing PR1, from a tower or from one gapped ring |
| [PR111](ising-quartic.md) | PR111.1–PR111.4 | An interaction that keeps the Ising mass at zero by symmetry, and a gap criterion from four traces at two temperatures |
| [PR111](ising-trace.md) | PR111.5–PR111.6 | One bulk term for the three traces uniformly in the ring size, and the resulting uniform gap for the interacting chain |
| [PR112](mass-flow.md) | PR112.1–PR112.10 | One analytic mass tuning for every small even density of fixed range, and one bulk term comparing the three selected traces with a cutoff Gaussian in the window, on the massive side and at short times |
| [PR113](density-repair.md) | PR113.1–PR113.8 | A quadratic chain for every jet, levels from many power sums, the tuned gap and heat bound, and a small refinement defect bounding the tuned mass |
| [PR114](homotopy.md) | PR114.1–PR114.9 | The time filter as an exact homotopy on a restricted complex, repairs at one density and their limits, the one coefficient an interacting word forces at first order, the per-cell cost, and rigidity of local Gaussian maps |
| [PR115](energy-density.md) | PR115.1–PR115.5 | A phase-free improvement witness and the exact divergence shift. Conditional (III) and a finite bound from (V), with the sign from $(V_\times)$, unconditional on the tuned subball with PR116. (II) from a heat sandwich. A first-order fixed-band structure with one optical contact, and contact controls |
| [PR116](energy-insertion.md) | PR116.1–PR116.8 | Marked PR112 integration with two fixed vertices, a stop before the last spatial scale, removal of the thermal ends, identification of the coefficients by the zero harmonic, the vacuum estimate (V), the signed cross estimate $(V_\times)$ and two calibrated witnesses |
| [PR135](intrinsic/README.md) | PR135.0, 0b, 1–6 | Auxiliary. Transfer of a supplied passing interaction between finite group extensions with the same bimodule classes, the ADE even parts with two exceptions, categories with one small generator, and Witt reduction for Tambara–Yamagami inputs with a conditional clock statement |
| [PR137](charged-recovery/survival.md) | PR137.1–PR137.6 | Survival and local preparation of every charge from the joint gap and joint heat growth, without reflection or (I) |
| [PR137](charged-recovery/component.md) | PR137.7–PR137.9 | One reachable space for all arcs, (I) reduced to one arc, and unitary charged operations with the fusion and exchange of the centre |
| [PR137](charged-recovery/conformal.md) | PR137.10 | The PR1 conclusions on the reachable space from (H), (G), (II) and (III) |
| [PR137](charged-recovery/response.md) | PR137.11–PR137.12 | What the charged response test says about a designated part, and survival in the fusion factor of an exact split |
| [PR145](vacuum-exhaustion/stability.md) | PR145.1 | Proposed and unreviewed. For a supplied interaction with (H) and (G), preparation as stability of the joint gap under perturbations of order one over the ring |

## Coherent motion and active fusion

The clock studies give obstructions to exact local coherence and examples of strict finite-size separation. Their positive-density and branch-deletion estimates do not settle the scaled spectrum. The selection conjecture of PR122 prescribes one fixed reflected bond pair on the full even schedule, so it is not the current route. It requires the unit preparation and propagation tests and a separate heat-weighted charged branch response. Read R14 for the precise compactness implication and the open finite-list feasibility question. [Clock guide](clock/README.md) · [Register and audit scope](../README.md#coherent-motion-and-active-fusion)

| Register | Internal labels | What the proof supplies |
|---|---|---|
| [PR117](clock/astra.md) | A–N, §§1–11 | Common-zero and inert-transport obstructions, finite-size branching and recoupling, a hidden grading and its repair, and winding tests. §11 is superseded. |
| [PR118](clock/neon.md) | Theorems 1–6 | Reviewed frustration, occupation and inert-word tests in §2. Theorems 4–6, on a finite turned bond and coupon and half-ring height bounds, remain proposed. PR122 qualifies the Q-system and bond arguments. |
| [PR119](clock/opus.md) | A–E, R | The strict reflected class, its unit-ring tests, coherent massive examples and the scope of the two-cup rule. The below-two case uses the stated cup inputs. |
| [PR120](clock/neon-followup.md) | §1, A+, H+, F1, R1 | Audit of PR117 §§1–5, further coherence and inert-word obstructions, a dressed spectator and an aligned-cut obstruction. Use PR122 R4 for the density in the wave test. |
| [PR121](clock/neon-critical.md) | §1, C1–C2 | Audit of PR117 I–N in §§6–10 and a pointed confinement test refuting the §11 conjecture. PR122 supplies the counting and exponent repairs for C1. Read C2 in its repaired form. |
| [PR122](clock/astra-followup.md) | R1–R14 | Repairs to frustration, Q-system counting, the dressed spectator and pointed confinement. A charged first-harmonic response, two massive regimes and the remaining compact selection criterion, whose feasibility is open. |
| [PR123](clock/astra-opus-check.md) | §§1, 3, 5 and P1–P6 | A scoped verdict on PR119, and results on the positivity defect, the excitation complement, massive active branching and the two-cup line. |
| [PR141](clock/positive-turn.md) | C1–C4 | Coefficient bounds under which positive turns and one vacancy confine every puncture without a vacuum channel, with two facts on charged tests and centred zero harmonics. |
| [PR142](clock/confinement-criterion.md) | S1–S5 | A confinement criterion in explicit local budgets, monotone unit energy per site and smaller thresholds for two explicit rules. |

## Fixed points of the transfer step

No Hamiltonian is supplied here, and no study constructs a passing rule. PR148 and PR150 treat restricted classes with supplied data and count as no progress. PR155, PR161 and PR170 hold for every unitary fusion category, the others for every nontrivial one. What each takes as given is listed here, with its guide.

| Question | Studies and what they take as given |
|---|---|
| [The joint vacuum](../../PLAN.md#the-joint-vacuum-test) | [PR151](vacuum-return/README.md), closed traces with the exact turn and bounded heat |
| [What would make a rule pass](../../PLAN.md#selecting-the-vacuum) | [PR157 and PR158](charged-fold/README.md), an admissible part of the return with uniform weight, and the turn on a full arithmetic progression. [PR159](moving-witness/README.md), comparisons of sizes and long windows. [PR160](intermediate-sizes/README.md), a passing orbit or face. [PR164 and PR165](charged-windows/README.md), heat, and for PR165 also a unit gap and upper bounds on the charges. [PR167](reflected-patches/README.md), a unit gap. [PR168](charged-zero-spaces/README.md), for PR168.9 heat and a simple unit ground in the limit. [PR171](twisted-weight/README.md), closed traces, or a weak positive coupling to a neutral background. [PR172](neutral-response/README.md), heat and a response bound. [PR177](prefix-witness/README.md), a compact family with witnesses for PW3, and nothing for PW6. [PR178](pressure-kink/README.md), a summable face with several unit vacua. [PR180](charged-visibility/README.md), heat, a unit gap near one size and one bound per charge. [PR181](charged-persistence/README.md), heat and a unit gap at all large even sizes. [PR183 and PR184](charged-probes/README.md), the same, and for PR184 also a uniform joint gap |
| [The finite-size number](../../PLAN.md#the-floor-for-the-finite-size-number) | [PR156](casimir-floor/README.md), a turned orbit with bounded heat, and a compact family for CF5. [PR162](heat-windows/README.md), an orbit, a compact family and its witnesses. [PR170](cut-response/README.md), positive gates with positive turns. [PR173](finite-collapse/README.md), the turn on a full arithmetic progression. [PR176](entropy-slope/README.md), a local face, and (R) with two-sided bounds on $\kappa$ for ES5 |
| [The factors of the centre](../../PLAN.md#the-factors-of-the-centre) | [PR163](transfer-descent/README.md), a passing rule on every prime factor |
| [Closed traces](../../PLAN.md#what-closed-traces-leave-open) | [PR153 and PR154](rectangular-traces/README.md), Gaussian costs, theta series and the allocation of eigenvectors |
| [Average, profile and transfer](../../PLAN.md#average-profile-and-transfer) | [PR152](coherent-return/README.md), profiles, returns or tensor functions. [PR155](finite-return-rank/README.md), faces positive in both readings and the levels of the complete transfer |
| [Memory](../../PLAN.md#how-much-a-step-must-remember) | [PR161](return-memory/README.md), the transfer, or an exactly returned vacuum that clusters on both sides |
| [Local operations](../../PLAN.md#what-a-readout-needs) | [PR149](transfer-readout/README.md), a fixed transfer with stated properties. [PR166](diagonal-propagation/README.md), a face with bounded heat, and (A0), (CG) or duality where used. [PR169](thermal-comparison/README.md), a face with bounded heat, (U) for the charged vectors and (RC) for real time on longer arcs. [PR175](local-lifts/README.md), a face with bounded heat, and (Int) for LM6 only |
| [Proposals, not reviewed as they stand](../../PLAN.md#unfinished-arguments) | [PR174](accessible-charges/README.md), heat, a unit gap at all large even sizes and access to the charges. [PR179](stretch-field/README.md), a functional on the plane with four reflections. [PR182](december-proposals/README.md), a supplied face. [PR185](december-sweep/README.md), the unreviewed drafts of the sweep of 25 December |
| [Restricted classes](../../PLAN.md#what-the-first-class-shows) | [PR148](transfer-existence/README.md), the lifts, the square costs, the stiffness and the bulk subtraction. [PR150](branching-return/README.md), the free row, its zero, its slope and the subtraction. PR150 is closed. Only RT1 and RT3 of PR149 apply to the PR148 record at present |

| Register | Internal labels | What the proof supplies |
|---|---|---|
| [PR148](transfer-existence/blocking.md) | PR148.1–3 | The step on marked transfers over all rings, positive seeds for $\mathrm{Vec}_A$ with $A$ finite abelian, the exact recursion and a quarter turn of scalar labelled traces |
| [PR148](transfer-existence/limit.md) | PR148.4–5 | Uniform heat, gap and charge bounds, convergence of whole marked words, and a unique attracting fixed record on the closed set generated by the seeds. Read it with supplements S1–S3 of its [review](../reviews/reconstruction/transfer-existence/limit-opus.md). |
| [PR148](transfer-existence/conformal.md) | PR148.6–8 | Local word and height nets of the recovered letters, preparation on every arc, a braided copy of the centre, and conformal covariance of every charged letter with $c_+=c_-=r$. Read it with supplements R1–R3 of its [first report](../reviews/reconstruction/transfer-existence/conformal-opus.md) and the correction in the [final verdict](../reviews/reconstruction/transfer-existence/conformal-final.md#correction-to-the-first-report). |
| [PR149](transfer-readout/return.md) | RT1–RT4 | Conditional. One generator from an exact marked return, the leak of a compressed block, all charges and exact heat growth from matched turned traces with a simple unit ground, and the extra control needed by an approximate return |
| [PR149](transfer-readout/plane.md) | PL1–PL5 | Conditional. The unit cone and commutation from four reflections of a regular plane functional, the waves of a turn-odd weight-two mark, and an example without rotation invariance. No transport to the circle |
| [PR149](transfer-readout/circle.md) | CR1–CR5 | Conditional. Exchange outside a cone, preparation, normal products and a conformal vacuum net from duality, a turned form of the marks and a local density |
| [PR150](branching-return/rows.md) | PR150.1–3 | $\operatorname{Rep}G$ only. A positive free row on every puncture, simple joint vacuum, gap, heat, every charge and a quarter turn of unmarked labelled traces |
| [PR150](branching-return/return.md) | PR150.4–6 | $\operatorname{Rep}G$ only. The exact marked return to one finite cutoff space and a unique attracting record on the closed seed orbits. Read it with S1–S3 of its [review](../reviews/reconstruction/branching-return/return-opus.md). |
| [PR150](branching-return/channels.md) | PR150.7 | $\operatorname{Rep}G$ only. One electric measurement of a discarded shell, with letters chosen after the cutoff. It does not detect intrinsic branching. Read it with controls C1–C3 and the [final verdict](../reviews/reconstruction/branching-return/channels-final.md). |
| [PR150](branching-return/readout.md) | PR150.8–10 | $\operatorname{Rep}G$ only. A chosen range-two density with the same marked limit and the four PR1 tests. The record does not determine it, by R1–R2 of its [review](../reviews/reconstruction/branching-return/readout-opus.md). |
| [PR150](branching-return/operations.md) | PR150.11–12 | $\operatorname{Rep}G$ only. Word, regular-height and spin nets on the full sequence $4\mid n$, with a common local stress, for arcs shorter than one turn. [Review](../reviews/reconstruction/branching-return/operations-opus.md) |
| [PR150](branching-return/inclusion.md) | PR150.13–14 | $\operatorname{Rep}G$ only. All bounded local limits, for arcs compactly inside a line chart, charged covariance and the oriented pair. Indices and sectors apply PR1 to that pair. [Review](../reviews/reconstruction/branching-return/inclusion-opus.md) |
| [PR151](vacuum-return/closed.md) | VR0–VR2 | Every nontrivial category. A top eigenvalue in the unit puncture, the sign and gap of $\kappa$ for exact returns, and constant records showing which conditions do not give a simple joint ground |
| [PR151](vacuum-return/doubling.md) | VR3, VR3.1 | Every nontrivial category. One estimate for a doubling. Below a threshold the closed traces converge to a constant record. |
| [PR151](vacuum-return/limits.md) | VR4–VR6, VR5.1 | Every nontrivial category, one doubling orbit. The compact set of closed limits, the ratio test equivalent to a simple joint ground under bounded heat, the bulk form of that heat bound, and label symmetries. No rule that passes and no marks |
| [PR152](coherent-return/information.md) | PR152.1–3 | Every nontrivial category. Blockwise returns on a fixed site and their multiplicativity defect. Conditional on an exact return and clustering, half-line information that is zero or infinite, and unbounded block entropy |
| [PR152](coherent-return/scale.md) | PR152.4–6 | Conditional. The vacua of an average under all scale factors and the criterion for a fixed profile, analytic closed traces in the logarithm of scale, and the vanishing tensor trace under recurrence. No rule and no marked return |
| [PR153](rectangular-traces/grid.md) | PR153.1–3 | Every nontrivial category. A positive integral lift over Galois conjugates, two positive transfers with the exact turn on all finite rectangles from supplied Gaussian costs, and their limit with a simple joint ground. No spatial support |
| [PR153](rectangular-traces/integer.md) | PR153.4 | Every nontrivial category. An independent designed solution as one power series with ordinary integer multiplicities |
| [PR153](rectangular-traces/comparison.md) | R1–R3 | A shorter route to the closed theorem, and rectangle identities by evaluation for any solution |
| [PR154](rectangular-traces/marks.md) | PR154.1–3 | Every nontrivial category. Spatial marks and an engineered exact marked return with duality and a direct cone |
| [PR154](rectangular-traces/momentum.md) | PR154.4 | Stands alone. Finite propagation gives a vacuum response weight at momenta proportional to the energy cutoff |
| [PR154](rectangular-traces/obstruction.md) | PR154.5 | The return of PR154.2 violates the turned cone at every constant, for some neutral pair and test |
| [PR154](rectangular-traces/limits.md) | S1–S2 | Generators and vacua excluded by the marks of PR154.1 on their space |
| [PR154](rectangular-traces/analyticity.md) | PR154.6 | Stands alone. Real analytic time dependence between all vectors with short-time exterior commutation forces a scalar |
| [PR155](finite-return-rank/README.md) | PR155.0–3 | Every unitary fusion category. Complete two-way power traces of the unit amplitude, the exponential rank cost of a finite-size energy, exact orbits with zero rank rates, and an error floor on a finite horizon at fixed ranks |
| [PR156](casimir-floor/proof.md) | CF0–CF6, Lemma R | Every nontrivial category, one doubling orbit with bounded heat. A floor for $\kappa_n$ or decay faster than every power, the closed limits in the two cases, a criterion in compact continuous families, and a duplication showing that the floor is weaker than the joint test |
| [PR157](charged-fold/fold.md) | A–E, R1 | Every nontrivial category, strictly positive self-turned faces. Two completely positive maps on a half-ring, and a bound on the charged levels from a lower part of the return that is admissible on all central blocks. On an orbit it is conditional on heat, a unit gap and a uniform weight. R1 shows that the first two do not give the third. |
| [PR158](charged-fold/square.md) | S, T | Every nontrivial category. A strict bound on one square trace over a full arithmetic progression gives heat and a unit gap. The constant is sharp for a face whose turn is only conjugate to it |
| [PR158](charged-fold/additions.md) | P1–P3, P1.1 | Two Virasoro vacuum descendants at speed one exclude the strict threshold for large global dimension. Failure of the square test on one doubling orbit, and a literal companion of T |
| [PR159](moving-witness/witnesses.md) | PR159.0–3 | Every nontrivial category. Compact families with moving witnesses and no passing member, unconditional in trace class and from a supplied seed otherwise. A supplied comparison of sizes with long windows gives one passing member |
| [PR159](moving-witness/simplicity.md) | PR159.4–6 | Every nontrivial category. A simple joint top at each even size for positive definite self-turned rules, an open set of such rules that fails the joint test, and propagation from one size under supplied comparisons |
| [PR160](intermediate-sizes/progression.md) | B, P, U0, U2, U3 | Every nontrivial category. From one passing doubling orbit, bounded heat, a floor and light charges at every late size of the full progression, and a joint gap only in ratio windows about the orbit |
| [PR160](intermediate-sizes/light-charges.md) | J1–J4, R2–R4 | Every nontrivial category, conditional on a supplied passing face except for the height face J1, the equivalence R2 and the closed record R4. A second face with a kernel that has heat, a unit gap, light charges and a charged ground, and the marks that miss some light charges |
| [PR161](return-memory/one-direction.md) | PR161.1, 161.2, 161.4 | Every category. Memory in one direction. The least exact model, an upper bound for short words in a time window, and the rank of the complete heat under the inputs of RT3 |
| [PR161](return-memory/spatial-cut.md) | Lemma T, PR161.3 | Every category, conditional. Logarithmic information and polynomial rank across a spatial cut for an exactly returned, correlated vacuum that clusters on both sides, tested at a growing number of scales |
| [PR162](heat-windows/proof.md) | HF0–HF6, HF9, HF10, HF10.1 | Every nontrivial category, one doubling orbit with no heat bound at all sizes assumed. Decay of $\kappa_n$ and bounded heat from one size, non-summable members of compact families, and one member with bounded heat and a floor from moving witnesses with bounded past heat |
| [PR162](heat-windows/local-rules.md) | HF7, HF7.1, HF8 | Exactly turned local transfers on the given category and a compact convex family of them. HF8 concerns only the enveloping category |
| [PR163](transfer-descent/proof.md) | PR163.0–5 | Every nontrivial category, conditional on passing rules on all prime factors of the centre. Blocking, products and the forgetful functor, and the equivalence of the PR151 conjecture for all categories with that for all prime modular ones |
| [PR164](charged-windows/light.md) | L0–L3, T1–T5 | Every nontrivial category, with the turn on all even sizes and bounded heat. A charge is light somewhere in every late window or confined, one member from common witnesses with bounded past heat, and the floor from one light charge of nontrivial twist |
| [PR165](charged-windows/gap.md) | G1–G9 | Every nontrivial category, for a local self-turned face with bounded heat and a unit gap on windows of sizes. The nearly degenerate levels form a commutative algebra. If every charge lies below half the unit gap by a margin, the joint ground is simple with a uniform gap |
| [PR166](diagonal-propagation/propagation.md) | DP1, DP2, DP2.1, DP2.2 | No category. Two diagonal readings of marked traces give commutation at short real times for marks of short separated arcs, and for longer arcs under (A0) |
| [PR166](diagonal-propagation/lattice.md) | DP3–DP5 | Every nontrivial category, a self-turned local face with bounded heat on one doubling orbit. Every ultrafilter limit then meets the hypotheses of DP2(iii) and DP2.2 for neutral marks |
| [PR166](diagonal-propagation/extensions.md) | DP6–DP8 | Slope one on the unit space under (A0) with (CG) or duality, an abstract record showing that the group law and locality do not suffice, and the part of (TC) that follows |
| [PR166](diagonal-propagation/stretch.md) | DP9, DP10 | Bounds at finite size for a local stretch of the face, separate from the propagation results |
| [PR167](reflected-patches/mirror.md) | PR167.1–3 | Every nontrivial category, at each finite size. The unit puncture has the largest spectral radius after mirror-symmetric insertions. With a simple gapped unit top, low charged levels are close to the unit ground on half rings and are prepared from it there. No heat bound |
| [PR167](reflected-patches/zeros.md) | Lemma Z, PR167.4–6 | Every nontrivial category, with one unit gap along the sizes. The algebra of charged zeros in the limit, commutative if the half rotation is trivial on them, a finite set of labels to test, and the threshold $1/a_{\mathcal C}$ under bounded heat and simple unit grounds |
| [PR168](charged-zero-spaces/algebra.md) | PR168.0–5 | Every nontrivial category, for completely positive transfers with the charge as a spectator. Low charged vectors against a simple unit vacuum on half rings, the joint gap as the unit gap and a pair test, and the C\*-algebra of zero spaces, not commutative in general. No heat or turn |
| [PR168](charged-zero-spaces/circles.md) | PR168.6–10 | Every nontrivial category, for local self-turned rules. Bounded heat on one orbit and a simple unit ground in a closed limit make the zero algebra commutative, hence connected étale. An equivalent form of the PR151 test with a separate unit sum |
| [PR169](thermal-comparison/entropy.md) | TC1–2 | Every nontrivial category, for a local self-turned face. A one-sided entropy bound for the vacuum against a thermal state of a smaller ring, on at most half of it |
| [PR169](thermal-comparison/nearby-sizes.md) | TC3–7 | Rings of nearly equal size, with bounded heat and a gapped unit top. Low charged vectors prepared on arcs slightly shorter than half, and a two-point test that is not proved for any rule |
| [PR169](thermal-comparison/marks.md) | TC8–10 | Bounded heat. A normal map of neutral marks from half a ring to the plane at one time, and for physical marks at finite energy |
| [PR169](thermal-comparison/real-time.md) | TC11–13 | The same map at short real times under (RC), which bounded heat supplies through PR166 for short arcs only |
| [PR170](cut-response/proof.md) | DR0–DR4 | Every category, for positive gates with positive turns. The response to cutting two gates, a bound for two infinitesimal marks averaged over uniform backgrounds, and the growth forced on any uniform bound for erased gates. The uniform finite-size bound for strict faces is open |
| [PR171](twisted-weight/twist-inequality.md) | TW1 | Every nontrivial category, for exactly turned closed traces. A definite change of the unit trace under the turn gives a twisted charge of explicitly bounded energy |
| [PR171](twisted-weight/weak-coupling.md) | TW2–3 | Every nontrivial category. Confinement and failure of the joint test for $F_0+\eta G$ with both parts positive and self-turned and $\eta\le c_0/1000$ |
| [PR172](neutral-response/proof.md) | NR0–NR3.1 | Every nontrivial category, for a local self-turned face. A bound on the slope of the pressure of a modified block system gives a gap in the unit puncture. The bound is a hypothesis |
| [PR173](finite-collapse/seed.md) | FR1–FR2 | Every nontrivial category, with the turn on a full arithmetic progression. An explicit test at finitely many sizes gives exponential decay of $\kappa_n$ and bounded heat at all later sizes |
| [PR173](finite-collapse/squares.md) | FR3, FR3a, FR4 | The same setting. A test in four unit traces, its equivalence with summability for some parameters and size, and the cluster of low levels with an unscaled gap above it |
| [PR173](finite-collapse/families.md) | FR5, Lemma R2 | Compact families in the same setting. When a non-summable member exists, and two supplied rules joined through coexistence by faces with a kernel |
| [PR174](accessible-charges/small-arcs.md) | PR174.1–7 | **Proposed.** Every nontrivial category, with heat and a unit gap at all large even sizes. Every charged zero has an endpoint on a short arc of a slightly larger ring |
| [PR174](accessible-charges/local-modules.md) | PR174.8–11 | **Proposed.** The charged zeros as an étale algebra. A charge that short arcs can reach occurs in a local module |
| [PR174](accessible-charges/joint-gap.md) | PR174.12–18 | **Proposed.** The joint gap from access to every charge, an equivalent condition on closed traces, and all late even sizes from one passing orbit |
| [PR175](local-lifts/commutation.md) | LM0–LM1 | Every nontrivial category, a self-turned local face with bounded heat. Neutral marks of disjoint arcs of any length commute at short real times, on every puncture |
| [PR175](local-lifts/lifts.md) | Lemmas H, W, LM2–LM4 | Unit puncture. Evolved neutral operations are performed by coupons of a slightly larger arc, and the resulting net |
| [PR175](local-lifts/rate.md) | Lemma P, LM5 | A separate bound at finite size for exchange at small Euclidean time distance |
| [PR175](local-lifts/intersection.md) | Lemma F, LM6–LM7 | Exact intersections at finite size. Slope one under (Int), which is not derived. LM7 is a conjecture |
| [PR176](entropy-slope/proof.md) | ES0–ES5 | Every nontrivial category, for a local self-turned face. $\kappa_n/n$ as an entropy per cell along the infinite cylinder, separate bounds on the ring, and a logarithm on the ring under the unproved hypothesis (R) |
| [PR177](prefix-witness/certificate.md) | PW1–PW3 | Every nontrivial category. One inequality at one size bounds every charge. With past heat, moving witnesses give one member with heat, a floor and every charge light in every late window. No joint gap |
| [PR177](prefix-witness/coexistence.md) | PW4–PW6 | Every nontrivial category. Failure to contract as a signal, cones of summable faces, and a path of strictly positive faces through two vacua |
| [PR178](pressure-kink/proof.md) | PK0–PK5, R1, R2, S1 | Every nontrivial category, for one summable self-turned face with several unit vacua. A kink in the pressure of a fixed staggered block field |
| [PR179](stretch-field/plane.md) | SF1–SF3 | **Proposed**, partly accepted. A quadratic bound on the deficit of a slowly varying stretch, for a supplied plane functional |
| [PR179](stretch-field/scaling.md) | SF4 | **Proposed**, partly accepted. The limit $\beta\cos4\varphi/r^4$ of the pair function, with $\beta=0$ allowed |
| [PR179](stretch-field/torus.md) | SF5–SF6 | **Proposed**, partly accepted. Bulk pressures and the reflections that each torus shows |
| [PR180](charged-visibility/proof.md) | PR180.1–5, PR180.3.1 | Every nontrivial category, with heat and a unit gap near one size. One of two bounds for each charge of a sufficient set gives the joint gap at that size |
| [PR181](charged-persistence/lift.md) | AT1–AT4 | Accepted at its hash. The doubled transfer as one ordinary checkerboard, with local marks for pairs of charged endpoints |
| [PR181](charged-persistence/contour.md) | AT5–AT7 | Accepted at its hash. A contour estimate for an ordinary checkerboard, with complex weights allowed |
| [PR181](charged-persistence/points.md) | AT8–AT9 | Accepted at its hash. Marks on a vanishing part of the ring commute with the generator in the limit |
| [PR181](charged-persistence/persistence.md) | A–J, G′ and AC-T | The least nonunit level stays small at every larger even size. With bounded heat and a simple gapped unit top at all large even sizes, a uniform joint gap at arbitrarily large sizes extends to every late size. [Verdict](../reviews/reconstruction/charged-persistence/persistence-opus.md) |
| [PR183](charged-probes/local-order.md) | O1–O3 | Under (H) of PR181, the joint gap is equivalent to the vanishing of every fixed charged probe, at a time proportional to the ring or in a spatial average. A lost gap is detected by a finite list of fixed coupons. [Verdict](../reviews/reconstruction/charged-probes/order-opus.md) |
| [PR183](charged-probes/doubled-pressure.md) | DPk1–DPk3 | A lost joint gap gives a fixed block projection in the ordinary doubled system with a pressure kink close to one per block. [Verdict](../reviews/reconstruction/charged-probes/pressure-opus.md) |
| [PR184](charged-probes/remove-heat.md) | RH1–RH2 | For a positive self-turned scalar gate, the vacuum expectation of a whole tensor on two separated segments changes by $O(s)$ when a scaled time $s$ is inserted. Tensor norm only, no real-time evolution. [Verdict](../reviews/reconstruction/charged-probes/rh-opus.md) |
| [PR184](charged-probes/charged-access.md) | CA1–CA3 | With (H) and a uniform joint gap, one bounded coupon in every arc reaches a bounded energy band of every charge, along multiples of eight. [Verdict](../reviews/reconstruction/charged-probes/ca-opus.md) |
| [PR182](december-proposals/diagonal-limit.md) | DL0–DL9 | **Unreviewed.** Four reflections for limits of square and diagonal tori. DL9 is a conjecture |
| [PR182](december-proposals/four-squares.md) | T0–T4 | **Unreviewed.** A sublinear bound on $\kappa_n$ for strict faces, no heat bound |
| [PR182](december-proposals/unit-gap.md) | UG0–UG4 | **Unreviewed.** A finite test for the unit gap, with its hypothesis open for rules that couple to the charges |
| [PR182](december-proposals/descent-selection.md) | DS1–DS4 | **Unreviewed.** What a descent can hide, and transport across a Morita context. DS3 conditional, DS4 incomplete |
| [PR182](december-proposals/capped-corners.md) | COR1–COR3 | **Unreviewed.** A return with four free corners whose cup share is an identity and selects no rule |
| [PR182](december-proposals/charged-lifts.md) | — | **Open note.** Charged lifts on all punctures, with no proof |
| [PR185](december-sweep/README.md) | slots 01a to 32 | **Unreviewed.** 46 drafts of the sweep of 25 December on every open line, each with a first reading, a [sorted index](december-sweep/triage/INDEX.md) and a [review queue](../../PLAN.md#drafts-of-the-25-december-sweep). No passing rule and no fixed point |

## Reflection positivity and Wilsonian blocking

These studies start from a supplied Hamiltonian and support the search for a [fixed point of the transfer data](../../PLAN.md#fixed-point-first). They do not construct one. The transfer carries boundary states, sector traces and insertions. The original Hamiltonian fixes the scale of energy and time. The unit Gibbs-root test compares distinct circumferences and is conditional on the spectral premises and the decay of its averaged losses. Fixed equations for a single face or a prescribed transfer family leave that comparison open. A fixed cylinder spectrum still needs separate tests for physical operations and their products, preparation and propagation at one speed. PR124–134, PR136, PR138–140, PR143 and PR144 are reviewed in the scopes recorded in the register. [Wilsonian guide](rg/README.md) · [Register and audit scope](../README.md#reflection-positivity-and-wilsonian-blocking) · [Programme](../../PLAN.md#the-wilsonian-programme)

| Register | Internal labels | What the proof supplies |
|---|---|---|
| [PR124](rg/local.md) | Outputs 1–11.1 | One balanced doubling ray and its stability bound. Tunable-width branching controls fail the joint gap. Section 9 gives a massive band on an open neighbourhood that depends on the coefficient $c$. |
| [PR125](rg/spatial.md) | S1–S11 | Open-block energy comparison, the staggered square and adjustable isometries, massive fixed-face examples and a first-power test for return to the original density. |
| [PR126](rg/physical.md) | P1–P12a | Fixed-ancestor cut obstruction, two rectangle comparisons, window and wave recursions, and conditional tests for retained variables with a crossing circuit. |
| [PR139](crossing-maps/crossing.md) | PR139.1–8, 4a, 5a | A one-step resolvent comparison whose summable errors give convergence on the whole chain, one physical word net under band locality, a converse, a width bound and a pressure condition. |
| [PR144](local-resolvent/local.md) | PR144.1–8 | Auxiliary. A local crossing map with the PR139 comparison for the PR52 permutation chains of $\operatorname{Rep}G$, on late $m\to2m$ with $4\mid m$. Read it with the [errata](local-resolvent/README.md#errata-to-the-pinned-text). |
| [PR127](rg/wilson.md) | W1–W8 | A finite ordered-event transfer whose logarithm approximates the original heat generator times the short time width, positivity in the two readings, time-bin iteration, first-return memory and comparison with original insertions. |
| [PR128](rg/wilson-check.md) | §1, C2–C7c | A binary network with physical and time projections, with trace and marked comparison. PR129 §10 corrects the placement of projections in C5. |
| [PR129](rg/scale.md) | S1–S9, §10, S11a–b | An infinite-level test, ternary compression to fixed physical time, marked comparison, correction of PR128 C5 and finite heat and gap tests. |
| [PR130](rg/scale-check.md) | §§A–H | Local entropy, narrower-band rank estimates, an ordered-level form of the heat hypothesis, rank obstructions in both readings, compactness and retained short products. |
| [PR131](rg/dilation.md) | DIL1–DIL7a | Signed trial-energy comparison on the original rings, conditional transport of marks, and Galois labels forced by reflection and the spectral bounds. |
| [PR132](rg/dilation-check.md) | §§B–F | Comparisons of joint word and height systems, unit-only signed criterion and sufficient scalar heat and generator tests. |
| [PR133](rg/synthesis-check.md) | SC1–SC3 | The unit Gibbs-root criterion, matched-block optimisation on the blocked rows, control of positive-time returns and divergence from a fixed ancestor. Read SC2 with its checked repair. |
| [PR134](rg/selection.md) | SEL, SEL1–SEL5 | A sparse route from shrinking-window thermal–ground agreement and a one-speed unit test to fixed spectra. At ratios below one half the unit net, its vacuum and its time agree. |
| [PR138](sparse-wave/transfer.md) | SW1–SW5 | Preparation and one speed pass between comparable reflected rings. One complete doubling sequence gives PR1 on all late even sizes. |
| [PR138](sparse-wave/finite-speeds.md) | SW6a, SW6–SW7 | Without reflection, finitely many speeds split the energy into commuting stress tensors. One second-harmonic variance detects a single speed. |
| [PR143](speed-support/common-list.md#1-finitely-many-harmonics-decide) | SL1, SL2a, SL2, SL3 | Auxiliary. On one extraction, a frequency bound at every harmonic, vanishing first modes and a finite count give a common finite list of speeds, possibly several. |
| [PR143](speed-support/common-list.md#4-the-other-tests-do-not-give-a-list) | SL4 | Diagnostic counterexample outside those hypotheses. One density with critical Ising dynamics passes spectral control, (I) and (II) and has infinitely many vacuum energies at every nonzero harmonic. |
| [PR136](scale-selection/response.md) | A–F, D′ | A balance identity on one ring, and signed thermal and vacuum numbers whose scale average gives a dilation-fixed subsequential limit under (R), (H) and (G) |
| [PR136](scale-selection/vacuum.md) | G–I | Under (R) alone, the vacuum energy response below the ring size as a positive mixture of linear dispersions at almost every logarithmic scale |
| [PR146](ring-response/README.md#1-comparison-of-vacua) | J | Proposed and unreviewed. Under (R) alone, a comparison of the vacuum of every larger ring with a low-energy state on a small ring |
| [PR140](gap-heat/README.md) | PR140.1–PR140.5 | Doubled strands with a uniform joint gap and divergent heat, and the pressure law with a sparse count that is equivalent to bounded heat |

## What the ascending maps measure

The observable embedding is a unital star homomorphism from a coarser observable algebra into a finer one. Ascending a fine probe by a state isometry instead gives a compression, a completely positive map in the reverse direction. A fixed scale-invariant channel can have eigenoperators. For a changing circuit and window, compare products of the scale-dependent maps on common physical labels or between positive heats. [W49 §§2–5](../ascending.md#2-comparing-fields-on-common-states)

A putative primary needs a nonzero physical form factor and a positive-mode Virasoro or Ward test that distinguishes it from descendants. W41 gives a paired-chain Ward identity on finite-label forms. W56 gives a cluster example with a Ward identity and a doubling relation; W60 controls the comparison with two positive heat times. These results identify specified probes under their hypotheses. Conversely, F1 has exactly $3^{-2}$ on a centred bond under translation-averaged compression despite exponentially vanishing overlap of the actual vacuum with the entire product-refinement image. [W41 §2](../dimer-ward.md#2-results) · [W56 §§4–5](../cluster-probe.md#4-ward-identity) · [W60 Corollary 4](../cluster-heat.md#corollary-4-doubling-with-positive-heat-on-either-ring) · [F1 §§2–4](../fibonacci-tree.md#2-state-and-observable-maps)

In [PR98](ascending-fields.md#3-the-induced-scaling-map), the image of fixed-coefficient vacuum-centred Majorana words on four strands through order $n^{-2}$ has exact scaling factors $1/2$ and $1/4$ of multiplicities one and four in the physical quotient. The comparison uses the actual F5 doublings with positive heat on both sides. The $1/2$ line gives the energy primary. The $1/4$ space mixes two derivatives of that primary with two identity-family stresses; physical vacuum couplings and [Ward identities](ascending-fields.md#4-identifying-the-fields) distinguish the forms. These factors are not eigenvalues of a stationary finite channel. They identify this restricted neutral even NS family, with no assertion about every local field or other punctures.

F5 identifies the total-unit even Neveu–Schwarz Ising tower with physical time. Its original verdict covers neither lattice Virasoro generators nor the Ramond sector. The later [PR96](wavelet-stress.md) controls full outputs of finite stress-mode products on fixed neutral even NS bands in that circuit. The open reverse problem is to find a primary from an interacting chain's physical ascending maps and validate its vacuum, energy and Ward data. [F5 scope](../ising-limit.md#4-scope)

The energy tests have separate scopes. PR95 calibrates a whole-space refinement inequality on solved blocked Ising stencils. It accounts for discarded states and their multiplicity; its propagation estimate additionally uses higher moments and local decay. PR96 compares actual lattice stress-mode products on fixed neutral even NS bands along the F5 cup circuit, with a whole-space obstruction to that rate. PR97 shows why wider gates cannot remove the first-gap error of a fixed stencil. Its faster generator rate comes from changing the fixed physical interaction. Compression accuracy by itself can miss a defect in the full generator output. [PR95](refinement-energy.md) · [PR96](wavelet-stress.md) · [PR97](filter-tradeoff.md)

## How to use the subfactor examples

Start with the [source and resolution table](testbed.md). On $3^{\mathbb Z_4}$ use $1+\rho$ for the [first bond trial](cut-bonds.md#3-what-to-test-next). At zero field both cylinder tests fail. The [puncture counts](seven-punctures.md#2-a-table-for-the-order-four-system) distinguish the twelve states on the joint sum from the thirteen on closed heights. [PR26](weak-channel.md#3-two-windows-of-failure) rules out a spatial test in a shrinking window. [PR27](channel-response.md) proves a bulk change at fixed nonzero field. The splitting at the scale of the putative conformal limit remains open.

For the original two cylinder inequalities, [PR29](fewer-seams.md#2-the-order-two-seam-suffices) reduces the measurements to ordinary heights and the $\alpha_2$ seam. For PR1 itself, [PR31](closed-test.md#3-the-four-arm-graph) removes the seam measurement. Use a single ordinary closed trace with time doubled, the fraction odd under the order-two tube, all height matrices on shrinking intervals, and the vacuum comparison. The proof of [PR30](twisted-vacuum.md) excludes a hidden twisted vacuum only after obtaining local preparation and stress actions. Keep the two reductions distinct.

The [explicit update](../../scripts/four_arms.py) works in the path basis rescaled by square roots of Perron weights. It returns the separate columns of the normalised cup sum and the field in exact arithmetic. [PR32](four-arms.md) identifies the symmetry as addition by two on arm indices. For the proposed splitting any success would have [equal charges at least one](repeated-labels.md) and a [nonvanishing second-cosine response](ground-response.md#3-a-threshold-and-a-control-at-order-four).

For a control change the site to $\rho\bar\rho$ and compare with the order-16 near-group system in [PR21](matched-loops.md). The equal loop value is deliberate. Do not transfer a thermal or sector conclusion between the two systems on the strength of the vacuum agreement.

## The separate chiral analysis

The [order-four guide](../../notes/order-four.md) summarises PR35 onward. At chiral charge eight there is one remaining candidate for a unitary VOA with the stated labelled trace and category hypotheses. To construct it, start from the fields in [PR40 §2](order-four-fields.md#2-two-charged-fields-and-their-products). The direct problem above still uses an interaction chosen from the finite category.

## How to read the reviews

The [edition record](../reviews/reconstruction/edition.md) matches PR0–PR18 to their independent reviews against revision 352baea. The individual reports refer to the drafts they checked. This edition uses repository links, stable PR numbers and the clarifications in the reports. The [synthesis review](../reviews/reconstruction/principle-review.md) and [cross-check](../reviews/reconstruction/cross-check.md) concern the joins in the argument. PR12–PR13 and PR15–PR16 have separate reports. For PR19–34 use the [subfactor register entries](../README.md#subfactor-testbed). For later reconstruction results use the [preparation, interaction and transfer entries](../README.md#preparation-interaction-estimates-and-transport). A lemma introduced by a reviewer has its own status until independently checked.

- **Dependence on stresses.** PR5 §3 gives the product on separated arcs. Its §4 uses spatial diffeomorphism covariance for exact two-interval equality. PR7 §3 provides that covariance once the stresses are available. PR8 §1 step 4 supplies factoriality before assigning the index. The vacuum is assumed simple and isolated on the entire joint space.
- **No assumption of the local test in the transfer argument.** PR11 §2 uses the unit restriction argument of PR8 §1 step 1, substep 2 and its converse. This uses the finite block algebras and [L83.3](../local-time-limit.md). PR12 step 1 takes the stationary lift from PR11 §2 step 4. It does not import the conclusion that this projection is trivial.
- **Orientation.** The [first review of D](../reviews/reconstruction/sectors-review.md) flagged the ambiguity between a category and its reversed tensor product. The [review of the replacement](../reviews/reconstruction/inclusion-review.md) checks D5 with the specified exchange and right-module conventions. The neutral net yields the centre. The choice of height operations fixes the representative in the Morita class.
- **Examples.** PR16 uses the reviewed ordinary cups and the stated external classification. It does not assign individual stress branches to all punctures or settle the independent proposals A89–A92 and R66–R71. See the [review queue](../../PLAN.md#review-queue).
