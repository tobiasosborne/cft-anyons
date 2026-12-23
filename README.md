# cft-anyons

**PR0 asks how to choose conformal dynamics from a fusion category.** The missing step is a rule that supplies one fixed finite-range interaction and proves its analytic estimates for an arbitrary nontrivial unitary fusion category. [PR69](research/reconstruction/group-theoretical.md) does this for every nontrivial unitary group-theoretical category. [L94](research/uniform-inverse.md) solves the separate inverse problem when a conformal theory and its dynamics are supplied.

**Only arbitrary categories count.** Since 22 December 2026 only analytic results for arbitrary unitary fusion categories count towards the current problem. An example or a subclass, $\operatorname{Rep}G$ included, counts as no progress, and no further work on them is planned. The results for special inputs below are background. [The rule](PLAN.md#fixed-point-first)

**The current route puts a fixed point first.** Construct a conformal fixed point of positive, reflection-positive transfer data from the category, then read its local dynamics and operations off it. This is open. [PR151](research/reconstruction/vacuum-return/README.md) gives a test for a simple joint vacuum that applies to every nontrivial unitary fusion category. No rule is known to pass it from the data of an arbitrary category. [PR153 and PR154](research/reconstruction/rectangular-traces/README.md) show that consistent closed traces exist for every such category and do not by themselves give local dynamics. [PR152](research/reconstruction/coherent-return/README.md) gives conditional criteria for one fixed vacuum profile inside an average over scales, and [PR155](research/reconstruction/finite-return-rank/README.md) bounds from below the rank that an exact return needs. Neither constructs a fixed theory. [PR157–PR159](PLAN.md#selecting-the-vacuum) give sufficient tests for a single vacuum and show what compactness alone cannot supply. [PR160](research/reconstruction/intermediate-sizes/README.md) says what one passing orbit gives at the other sizes, and [PR161](research/reconstruction/return-memory/README.md) how much a step must remember. Research on the general question is active again since 23 December 2026. [Order of work and open gaps](PLAN.md#fixed-point-first)

[Current handoff](PLAN.md#current-handoff) · [Overview](notes/overview.md) · [Analytic programme](notes/programme.md) · [Claim register](research/README.md)

## The uniform inverse construction

L94 uses one neutral-ring prescription for a supplied completely rational chiral or full CFT with trace-class heat and the stated time-zero and covariance hypotheses. It recovers the vacuum interval algebras and, in the full case, the double-cone algebras, with physical products and time. The prescription permits sparse sizes, logarithmic interaction range in sites and growing couplings. The separate chiral results L49 and L68 give simultaneous puncture realizations with sectorwise heat and their respective covariance assumptions. [L94 and proof](research/uniform-inverse.md) · [Independent review](research/reviews/uniform-inverse.md) · [Precise scope and chiral variants](notes/inverse.md)

## The direct reconstruction conjecture

Choose a generating site containing the tensor unit and one finite-range Hermitian density from the finite data of the category. Its translates must pass the analytic tests on every sufficiently large multiple of a fixed integer, with one ground subtraction and one time scale for all punctures. A successful interaction gives word and regular-height nets on joint subsequences. The word net has the centre as its localized sector category, and the oriented inclusion recovers the original fusion category with physical products and time. [PR0 and PR1](research/reconstruction/principle.md)

### The leading question

**Does the category supply a conformal fixed point?** The unknown is a family of positive, reflection-positive Euclidean transfer data with charged insertions, reproduced by a Wilsonian step. Fine-graining defines the theory up to a UV cutoff, a change of scale moves details above it, and integrating them out returns to the same reference variables. For a general category its existence is open. So are compactness, control of the insertions, survival of the charges, exclusion of massive and coexisting solutions, and the readout of local dynamics. A Hamiltonian chosen in advance is no substitute for the existence argument. [Fixed point first](PLAN.md#fixed-point-first)

**What makes the joint vacuum simple?** [PR151](research/reconstruction/vacuum-return/README.md) answers this for closed traces and every nontrivial unitary fusion category. Take positive transfers whose traces are exchanged exactly by the categorical quarter turn, and double the size repeatedly. Once the heat stays bounded, one ratio of unit traces staying strictly above one half, at one fixed aspect and with uniform slack, is equivalent to a simple joint vacuum in every spectral limit. Every charge then appears, with heat of order $1/b$ in the logarithm. Positivity, the turn, an exact return and a simple unit ground do not suffice. The test says nothing about marked operations, does not exclude a scale cycle or a further component at positive energy, and comes with no rule that passes. **The missing argument is why some rule built from an arbitrary category passes.** [Statement and scope](PLAN.md#the-joint-vacuum-test)

**Can the finite-size energy fade slowly?** In the same setting, [PR156](research/reconstruction/casimir-floor/README.md) shows that it cannot, for every nontrivial unitary fusion category. Let $\kappa_n=n(\Lambda_n-fn)$ be the scaled excess of the logarithm $\Lambda_n$ of the top eigenvalue over its bulk value. With the exact turn and bounded heat along one doubling orbit, $\kappa_n$ stays above a positive threshold at every size, or it tends to zero faster than every power. The threshold depends only on the category and the heat bound. In a compact continuous family with one heat bound, one common lower bound on $\kappa_n$ at infinitely many sizes, each attained at its own member, gives a single member with the floor at all sizes. No return under a change of scale is assumed. The result concerns closed spectra of a supplied family and supplies none. The floor gives neither a simple joint vacuum nor the uniform slack of PR151. [Statement and scope](PLAN.md#the-floor-for-the-finite-size-number)

**What would keep the charges above the vacuum?** Three results hold for every nontrivial unitary fusion category, and none supplies a rule that passes the joint vacuum test. [PR157](research/reconstruction/charged-fold/README.md) folds the ring in half. If a positive part of the return erases the half-ring at both ends, is admissible in every charge and keeps a uniform weight in the uncharged vacuum, and if the gap above that vacuum and the crossing loss are uniform too, then every charged level stays a uniform scaled distance above it. Bounded heat and a gap without charge do not ensure that weight. [PR158](research/reconstruction/charged-fold/README.md) bounds the heat by one trace on a square, provided the exact turn holds on a full arithmetic progression of sizes. For large global dimension its strict threshold is incompatible with two positive Virasoro vacuum descendants at unit speed, so it cannot be the heat bound for every category if such limits are wanted. [PR159](research/reconstruction/moving-witness/README.md) shows that a compact family can pass at every late size, each time through another member, while no member passes throughout. This is unconditional for trace-class closed data. For finite-dimensional data and local rules it needs a supplied passing seed, and the compact positive definite case is open. A supplied comparison between sizes with small total error, together with arbitrarily long passing windows, does give one member. [Statement and scope](PLAN.md#selecting-the-vacuum)

**What does one passing orbit of sizes decide?** [PR160](research/reconstruction/intermediate-sizes/README.md) answers this for every nontrivial unitary fusion category. If a self-turned local rule passes along one sequence of doubled sizes, the heat stays bounded and every charge keeps a bounded lowest level at **every** late even size. The single vacuum with a uniform gap is proved only at sizes close to that sequence. It is tempting to ask for less, namely bounded heat, a gap without charge and light charges. From a supplied passing rule one can build another that has all three and still a charged ground state. That rule has a kernel, and strictly positive rules are not covered. Some of its light charges cannot be reached by the usual operations on part of the ring. No passing rule is known, so this refutes nothing. [Statement and scope](PLAN.md#selecting-the-vacuum)

**What do the closed traces decide?** For every nontrivial unitary fusion category they can be solved, and they leave locality open. [PR153](research/reconstruction/rectangular-traces/README.md) builds spectra with ordinary integer multiplicities, a simple joint ground in the unit puncture and the exact quarter turn at every aspect. They are designed from supplied Gaussian costs or theta series, and they say nothing about where an operation acts. [PR154](research/reconstruction/rectangular-traces/README.md#how-it-fits-pr149) gives these traces to a record with an exact marked return, duality and a direct cone, in which finite propagation fails at every speed. That record is engineered and nonlocal, so it proves independence and selects nothing. **One local rule has to supply the transfer, the vacuum representation and the marked operations together.** [Scope](PLAN.md#what-closed-traces-leave-open)

**When does a return give one theory?** An average over all scales, a fixed vacuum profile and a fixed transfer are three different things. [PR152](research/reconstruction/coherent-return/README.md) shows, for every nontrivial unitary fusion category, that a compact family of vacuum profiles contains a fixed one exactly when some invariant average has finitely many vacua in its own word representation. This assumes invariance under all real scale factors, continuity in the circumference and simple vacua. A doubling orbit does not provide that, and a fixed profile is still less than a marked return. [PR155](research/reconstruction/finite-return-rank/README.md) treats the complete unit trace of a face pair that is positive in both readings, for every unitary fusion category. If the ground energy has a finite-size term, an exact return at all sizes needs a turned weighted rank that grows exponentially with the block length. A step may still keep finitely many visible variables if the memory of what it eliminated is unbounded. No such return is constructed, and PR0 is not obstructed. [Scope](PLAN.md#average-profile-and-transfer)

**How much must a step remember?** [PR161](research/reconstruction/return-memory/README.md) gives two conditional bounds for every unitary fusion category. In one direction, short words from a finite list of operations need a memory that does not grow with the size, within a fixed window of times. Across a spatial cut, a vacuum that returns exactly, clusters on both sides and keeps a correlation needs a number of states that grows at least like a power of the length, once a growing number of scales is tested together. The hypotheses and the errors differ, so the bounds do not contradict each other. No model for both directions is given, no such vacuum is exhibited, and no rule follows. [Statement and scope](PLAN.md#how-much-a-step-must-remember)

**Background on restricted classes.** These two constructions are no progress on the general question. For $\mathrm{Vec}_A$, with $A$ a nontrivial finite abelian group and trivial associator, [PR148](research/reconstruction/transfer-existence/README.md) gives a rule for marked transfers on all rings that the step returns to the same cutoff variables. The specified seeds flow to it, every charge survives, and the rule determines its positive semigroup and the products of its charged letters. Time and the diffeomorphisms of both light rays act on these actual letters, with $c_+=c_-$ equal to the number of cyclic factors in the chosen presentation. The letters give a braided copy of $Z(\mathrm{Vec}_A)$. The circle lifts, the absence of vortices, the Gaussian costs, the stiffness and the bulk subtraction are supplied. No finite site, interaction, sector exhaustion or complete rationality is claimed. The eliminated modes return only scalars. [PR69](research/reconstruction/group-theoretical.md) already gives these inputs a finite-range interaction, so what is new is the route through the transfer. [What it shows](PLAN.md#what-the-first-class-shows)

[PR150](research/reconstruction/branching-return/README.md) is a closed calibration for $\operatorname{Rep}G$, with $G$ finite nonabelian and its ordinary fibre functor. It returns whole charged words in a free bulk to the same cutoff variables and supplies a chosen range-two interaction with the same limit. The zero of the hopping difference and its slope are choices, and the one channel test does not detect intrinsic branching. It gives no mechanism for another category.

**What could be read off.** [PR149](research/reconstruction/transfer-readout/README.md) proves a conditional readout. An exact marked return fixes one generator. If the closed traces of that generator obey the categorical quarter turn with one common scalar, and its joint ground is simple and in the unit puncture, then every charge is present and the heat growth is fixed. A local conformal vacuum net needs more, namely duality, a cone for the turned marks and a local energy density. The turned cone and the density have not been shown for any constructed record, and PR154 shows that the turned cone does not follow from the earlier items. Only the first two implications apply to PR148 at present. [The missing steps](PLAN.md#what-a-readout-needs)

### Reviewed tools for a supplied interaction

The studies below start from a given interaction or give obstructions to choosing one. They are supporting evidence. They are reviewed in stated scopes except for part of PR118, and none constructs the fixed point or establishes the all-category conjecture. [Current handoff](PLAN.md#current-handoff)

- [PR117–123, PR141 and PR142, mobile fusion and the clock](research/reconstruction/clock/README.md). Rotating a positive bond lets hopping and fusion compete. The obstructions explain why exact local energy minima, finite particle density and even an extensive energy contribution from branching can miss criticality.
- [PR137, every charge survives](research/reconstruction/charged-recovery/README.md). For one fixed interaction on a nontrivial input, a uniform joint gap and joint heat growth keep every charge at bounded scaled energy. Each arc has bounded local operations that carry a fixed part of the vacuum into it at bounded energy. Neither reflection nor a preparation test is assumed. Choosing an interaction with that gap and heat growth for every category remains open.
- [PR124–134, reflection positivity and Wilsonian renormalisation](research/reconstruction/rg/README.md). Keep the microscopic Hamiltonian fixed, integrate out fluctuations in its transfer operator, then compare normalised thermal states across sizes. The [one-temperature criterion](research/reconstruction/rg/synthesis-check.md) gives dilation-invariant spectra on a subsequence under joint spectral bounds and vanishing mean overlap loss. Proving those estimates for a category-selected interaction and recovering the charged operations remain open.
- [PR140, the gap does not bound the heat](research/reconstruction/gap-heat/README.md). Doubling the strand of a reflected interaction that has both bounds gives one with a uniform joint gap and exponentially many states at bounded scaled energy. The heat bound needs its own proof. For reflected bonds it is equivalent to a pressure law together with a sparse level count.
- [PR136, one ring at a time](research/reconstruction/scale-selection/response.md). Under the spectral bounds, a signed number read on each ring can show that some subsequence has a scale-invariant spectrum. No new interaction is shown to pass. A [second part](research/reconstruction/scale-selection/vacuum.md) describes the vacuum energy response below the ring size from reflection alone.
- [PR138, comparable sizes](research/reconstruction/sparse-wave/README.md). For reflected bonds with the spectral bounds, preparation and one common speed on a complete doubling sequence give every PR1 test on all late even sizes. [PR143](research/reconstruction/speed-support/README.md) tests on finitely many harmonics whether the vacuum waves share a finite list of speeds, given a frequency bound and vanishing first modes. It does not single out one speed.
- [PR139, maps that cross cuts](research/reconstruction/crossing-maps/crossing.md). A one-step inequality between sizes would give the gap, heat growth and one word net on the whole chain. It remains a [tool](PLAN.md#a-map-that-crosses-cuts). [PR144](research/reconstruction/local-resolvent/README.md) constructs such a local map for permutation chains of $\operatorname{Rep}G$ that were already solved, on late doublings from multiples of four.

[The Wilsonian programme](PLAN.md#the-wilsonian-programme) · [Next analytic steps](PLAN.md#next-analytic-steps) · [Independent reviews still needed](PLAN.md#review-queue)

### Ising as a calibration

*Closed. No further work on this example is planned.*

The interacting Ising investigation stopped on 21 December. It tests the proposed [uniform repair principle](PLAN.md#small-implies-near) near an already solved interaction. Choosing a first approximation for every category remains a separate problem.

For quadratic densities near a solved Ising bank the repair is proved, uniformly in depth. A small defect bounds the mass. A wave measurement at one size bounds the two other coefficients that must vanish. One nearby density then passes every test, with a newly built tower. [PR108](research/reconstruction/refinement-complex.md) · [PR109](research/reconstruction/ising-repair.md) · [PR110](research/reconstruction/ising-wave.md)

For interacting densities the mass is settled. Add to the solved bond any small even term of fixed range, with no symmetry. One mass correction, the same at every size, is fixed by the long-distance flow of the interaction. The joint gap stays positive uniformly in the ring size exactly when that correction vanishes. A small refinement defect forces it to be small, so one nearby density has the uniform gap. On the tuned surface the one-speed test holds exactly when the speed difference and one improvement coefficient vanish, and one ring measures both. Refinement maps, preparation and the energy-mode bound at all energies remain open for interacting densities. [PR111](research/reconstruction/ising-trace.md) · [PR112](research/reconstruction/mass-flow.md) · [PR113](research/reconstruction/density-repair.md) · [PR115](research/reconstruction/energy-density.md) · [PR116](research/reconstruction/energy-insertion.md) · [Next question](PLAN.md#the-next-decisive-question)

Any candidate must still pass the physical tests. The joint gap, heat growth and preparation already force each puncture to survive. For reflected bonds, purity and preparation, order between two windows, and five static ground responses give a criterion entirely on the unit ring. The hidden-phase and unequal-speed examples put independent constraints on any proposed rule. [Survival](research/reconstruction/order-quantization.md) · [Consolidated unit-ring tests](research/reconstruction/neutral-reconstruction.md)

Individual bonds calibrate the general theory. The nonbranching mobile Haagerup family fails the uniform scaled joint-gap test even with strictly positive retuning and bounded finite-range occupancy potentials. A different, reflected branching bond has a simple unit ground and a strict joint gap at each sufficiently large even size. Whether its gap stays positive after scaling by the ring length is open. A separate Ising calculation uses wavelet compression to find an energy primary and Ward data to separate it from derivatives and stress forms. Finding an interacting primary by that route remains open. [Mobile family obstruction](research/reconstruction/unbranched-mobile.md) · [Reflected branch](research/reconstruction/branching-turn.md) · [Gap calibration](PLAN.md#calibrations-and-secondary-tasks) · [Ascending fields](research/reconstruction/README.md#what-the-ascending-maps-measure)

## Where the direct approach works

These inputs are special. The results are reviewed background and do not count towards the arbitrary-category problem.

The size schedules describe where the fixed interactions pass the tests. Reconstruction of both nets and their oriented inclusion uses joint subsequences. The full-sequence height comparison in the last row has a smaller scope.

| Input | Reviewed result and scope |
|---|---|
| Group-theoretical | Fixed range-three prescription on large even rings. Exact finite data, effective for exactly encoded algebraic data; site multiplicities allowed. [PR69](research/reconstruction/group-theoretical.md) |
| Full Ising | Multiplicity-free three-label site and range three on large multiples of eight, for either sign. Nine punctures share speed $4\pi$ and ray charges $3/2$. [PR77](research/reconstruction/fluctuating-length.md) · [PR78](research/reconstruction/length-controls.md) |
| Full graded | Transfer from a homogeneous paired chain passing on all large even paired sizes. The full $E_8$ cup example has ray charges $289/145$ under the ordinary cup inputs. [PR80](research/reconstruction/graded-transfer.md) · [PR81](research/reconstruction/graded-controls.md) |
| Tambara–Yamagami | Fixed range four for the specified small-prime families. Elementary seeds are multiplicity-free, ternary seeds need three-state cup estimates, and the quotient transfer allows multiplicities. [PR86](research/reconstruction/ty-transfer.md#5-scope-and-the-failed-minimum-dimension-rule) |
| Finite group extensions of ADE even parts | Range four on large multiples of eight at speed $4\pi$, for every finite group extension except possibly over $A_7$ and $D_{10}$, under the ordinary cup inputs. Existing critical seeds are transported, and sites can have multiplicities. [PR135](research/reconstruction/intrinsic/README.md) |
| Fibonacci permutations | Faithful permutations of $r$ layers give a multiplicity-free site and range two on large even rings, with ray charges $7r/10$ under the Fibonacci analytic inputs. [PR57](research/reconstruction/permutation-cups.md) |
| Ordinary Fibonacci and half-$E_8$ cups | The unmarked closed height net and its time agree along the full size sequence under the reviewed cup inputs. The full marked comparison needs an extra hypothesis. [PR16](research/reconstruction/minimal.md) · [PR17](research/reconstruction/comparison.md) |

## Subfactor testbed

*Background. No further work on these examples is planned.*

**Haagerup winding bound.** A Lieb–Schultz–Mattis winding now gives a lowest-energy upper bound of order $1/N$ in the actual noninvertible $b$ puncture for the specified oriented bonds. The path starts with two copies of $b$ and ends at an auxiliary seam preserving an ordinary unit. It bounds the energy of a tensor generator on the common unit subtraction. A uniform positive scaled lower bound and a passing direct Haagerup interaction remain open. [PR83–84](research/reconstruction/terminal-path.md)

The order-four trial remains open outside its fixed small-field exclusion. Haagerup has a single-puncture gap test under the pre-gap sequence hypotheses, with no passing interaction supplied by that test. The dimension-field obstruction explains why the named seed transfers do not reach four subfactor examples. Direct bond choices for those targets remain open. [Order-four experiment](PLAN.md#the-order-four-experiment) · [Haagerup threshold](research/reconstruction/zero-algebra.md#3-haagerup-and-an-improvement-for-a-pointed-input) · [Transfer limits](research/reconstruction/closure-limits.md)

## A chiral candidate for the order-four centre

At $c=8$ [one character vector survives](notes/order-four.md) the unitary VOA and labelled torus tests of PR35–38. Its vacuum begins $q^{-1/3}(1+4q+65q^2+460q^3+\cdots)$. Under the full ribbon equivalence the [ambient lattice](research/reconstruction/order-four-lattice.md), [two weight-two fields](research/reconstruction/order-four-fields.md) and [four commuting stress tensors](research/reconstruction/order-four-coset.md) are forced. Constructing the full VOA and identifying the sector category remain open. This chiral calculation supplies no target energy spectrum to the direct reconstruction programme.

[Offline guide](notes/order-four.html) · [Proofs and reviews](research/README.md#the-chiral-order-four-candidate) · [The 26 series](research/reconstruction/order-four-characters.md#3-the-three-series-at-a-glance)

## Reading and history

- [Overview](notes/overview.html) and [programme](notes/programme.html) are offline editions. The [formalisation guide](notes/formalisation.md) gives the pinned proof dependencies for the sibling project.
- [Fibonacci walkthrough](notes/fibonacci.html), [paired chain](notes/paired-chain.html), [Haagerup walkthrough](notes/haagerup.html) and [clock construction](notes/clock.html) illustrate earlier approaches. Model-specific open questions there refer to their respective constructions.
- The [18 December archive](archive/2026-12-18/README.md) preserves the previous project catalogue, handoff, assessment and reading paths. The [14 December archive](archive/2026-12-14/README.md) preserves the earlier project. Historical assignments and instructions have expired.

## Running the checks

From the repository root, the register and handoff checks use the Python standard library.

~~~sh
python3 -B -m unittest discover -s tests -p test_register.py
~~~

For the complete suite use Python 3.12 with the [tested dependencies](requirements.txt). For example, in a POSIX shell with uv installed, run

~~~sh
uv venv --python 3.12 .venv
. .venv/bin/activate
uv pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests
~~~

With standard Python tooling use `python3.12 -m venv .venv` and `python3 -m pip install -r requirements.txt` instead of the two uv commands. Node.js enables the interactive Haagerup checks. The edition checks use [franken_markdown](https://github.com/Dicklesworthstone/franken_markdown/tree/v0.11.0) version 0.11.0 on the command path. To rebuild the current offline guides, run

~~~sh
python3 notes/render.py
python3 notes/render.py notes/programme.md notes/programme.html
python3 notes/render.py notes/inverse.md notes/inverse.html
python3 notes/render.py notes/order-four.md notes/order-four.html
~~~

For the order-four chiral tests, the first command below prints the unique surviving column under PR37. The second runs the finite part of the all-orders coefficient proof. The remaining commands verify the current constraints.

~~~sh
python3 -B -m scripts.order_four_characters --polar 0 --count 6
python3 -B -m scripts.order_four_characters --verify
python3 -B -m scripts.order_four_moments
python3 -B -m scripts.order_four_quartic
python3 -B -m scripts.order_four_weight_two
~~~

Earlier [worked commands and diagnostics](archive/2026-12-18/project-readme.md#try-the-paired-fibonacci-ring) remain available. The numerical examples do not establish the analytic tests.
