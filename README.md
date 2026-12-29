# cft-anyons

**PR0 asks how to choose conformal dynamics from a fusion category.** The missing step is a rule that supplies one fixed finite-range interaction and proves its analytic estimates for an arbitrary nontrivial unitary fusion category. [PR69](research/reconstruction/group-theoretical.md) does this for every nontrivial unitary group-theoretical category. [L94](research/uniform-inverse.md) solves the separate inverse problem when a conformal theory and its dynamics are supplied.

**Only arbitrary categories count.** Since 22 December 2026 only analytic results for arbitrary unitary fusion categories count towards the current problem. An example or a subclass, $\operatorname{Rep}G$ included, counts as no progress, and no further work on them is planned. The results for special inputs below are background. [The rule](PLAN.md#fixed-point-first)

**The current route puts a fixed point first.** Construct a conformal fixed point of positive, reflection-positive transfer data from the category, then read its local dynamics and operations off it. This is open. For every nontrivial unitary fusion category we have a [test for a single vacuum](research/reconstruction/vacuum-return/README.md), and a good picture of [what passes it, what fails and what is left to exclude](#the-leading-question). No rule is known to pass it from the data of an arbitrary category. [Order of work and open gaps](PLAN.md#fixed-point-first)

[Current handoff](PLAN.md#current-handoff) · [Overview](notes/overview.md) · [Analytic programme](notes/programme.md) · [Claim register](research/README.md)

## The uniform inverse construction

L94 uses one neutral-ring prescription for a supplied completely rational chiral or full CFT with trace-class heat and the stated time-zero and covariance hypotheses. It recovers the vacuum interval algebras and, in the full case, the double-cone algebras, with physical products and time. The prescription permits sparse sizes, logarithmic interaction range in sites and growing couplings. The separate chiral results L49 and L68 give simultaneous puncture realizations with sectorwise heat and their respective covariance assumptions. [L94 and proof](research/uniform-inverse.md) · [Independent review](research/reviews/uniform-inverse.md) · [Precise scope and chiral variants](notes/inverse.md)

## The direct reconstruction conjecture

Choose a generating site containing the tensor unit and one finite-range Hermitian density from the finite data of the category. Its translates must pass the analytic tests on every sufficiently large multiple of a fixed integer, with one ground subtraction and one time scale for all punctures. A successful interaction gives word and regular-height nets on joint subsequences. The word net has the centre as its localized sector category, and the oriented inclusion recovers the original fusion category with physical products and time. [PR0 and PR1](research/reconstruction/principle.md)

### The leading question

**Does the category supply a conformal fixed point?** The unknown is a family of positive, reflection-positive Euclidean transfer data with charged insertions, reproduced by a Wilsonian step. Fine-graining defines the theory up to a UV cutoff, a change of scale moves details above it, and integrating them out returns to the same reference variables. For a general category its existence is open. So are compactness, control of the insertions, survival of the charges, exclusion of massive and coexisting solutions, and the readout of local dynamics. A Hamiltonian chosen in advance is no substitute for the existence argument. [Fixed point first](PLAN.md#fixed-point-first)

**What makes the joint vacuum simple?** [PR151](research/reconstruction/vacuum-return/README.md) answers this for closed traces and every nontrivial unitary fusion category. Take positive transfers whose traces are exchanged exactly by the categorical quarter turn, and double the size repeatedly. Once the heat stays bounded, one ratio of unit traces staying strictly above one half, at one fixed aspect and with uniform slack, is equivalent to a simple joint vacuum in every spectral limit. Every charge then appears, with heat of order $1/b$ in the logarithm. Positivity, the turn, an exact return and a simple unit ground do not suffice. The test says nothing about marked operations, does not exclude a scale cycle or a further component at positive energy, and comes with no rule that passes. **The missing argument is why some rule built from an arbitrary category passes.** [Statement and scope](PLAN.md#the-joint-vacuum-test)

**What is known about such rules.** The results below hold for every nontrivial unitary fusion category, and those of PR155, PR161 and PR170 for every unitary fusion category. None constructs a rule that passes. The linked sections give the exact hypotheses.

*Passing the test*

| Question | Answer so far |
|---|---|
| What would keep the charges above the vacuum? | A part of the evolution that forgets half the ring, is legitimate in every charge at once and keeps a uniform weight in the uncharged vacuum, together with bounded heat, a uniform gap without charge and a uniform crossing loss. Heat and the gap alone do not ensure that weight. [PR157](PLAN.md#selecting-the-vacuum) |
| What must a light charge look like? | Like the vacuum, on half the ring, once the uncharged spectrum has a single gapped top. The energy is at least a multiple of the gap times the square of the difference. No heat bound is used. [PR167](PLAN.md#selecting-the-vacuum) |
| What can a second vacuum be? | For a local rule with bounded heat and one uncharged vacuum in a limit, a connected étale algebra in the centre. It is not excluded, and every category has rules that show one. This is what a construction must avoid. [PR168](PLAN.md#selecting-the-vacuum) |
| When do light charges leave a single vacuum? | When all of them lie below half the uncharged gap by a margin, under bounded heat. In general a charge is light somewhere in every late window of sizes or confined. [PR164 and PR165](PLAN.md#selecting-the-vacuum) |
| Must every charge be light? | No. Under the same bounds near one size, each charge of a sufficient set may instead be reached from the vacuum by one operation on less than half the ring. Then there is one vacuum at that size. [PR180](PLAN.md#selecting-the-vacuum) |
| Can charges be switched on weakly? | Not by a small positive term added to a neutral rule, both equal to their quarter turns. In an explicit interval every twisted charge is confined and the test fails. Other perturbations are not excluded. [PR171](PLAN.md#selecting-the-vacuum) |
| What would exclude a second uncharged vacuum? | A bound on how steeply the pressure of a modified system can rise. The bound is a hypothesis, and charges are not treated. [PR172](PLAN.md#selecting-the-vacuum) |
| Is it enough to leave the rules that collapse to one uncharged vacuum? | No. A path of strictly positive local rules can pass through a rule with two uncharged vacua and return. Every rule on it still collapses. [PR177](PLAN.md#selecting-the-vacuum) |
| What does a coexistence of uncharged vacua look like? | If the rule collapses fast enough, one fixed local field has a kink in its pressure at zero strength. This describes the failure and does not prevent it. [PR178](PLAN.md#selecting-the-vacuum) |
| Do some sizes speak for all? | One passing sequence of doubled sizes bounds the heat and the lowest charged levels at every late even size. The gap follows only nearby. Rules that pass at one size each need not give one that passes throughout. [PR159 and PR160](PLAN.md#selecting-the-vacuum) |
| Can arbitrarily sparse sizes certify the gap? | For one local rule with bounded heat and a simple gapped unit ground at **all** large even sizes, a uniform joint gap at arbitrarily large even sizes extends to every large even size. The unit gap between sizes remains an input. [PR181](research/reconstruction/charged-persistence/README.md) |
| Can a fixed local probe see a missing gap? | Yes, under the same bounds. The gap over all charges holds exactly when every fixed charged probe dies out, at a time proportional to the ring or in a spatial average. If the gap fails, one of finitely many fixed probes keeps a positive signal. Their width is not known in advance. [PR183](research/reconstruction/charged-probes/README.md) |
| Does the gap make the charges reachable? | Yes. With bounded heat and one gap over all charges, a bounded operation in any arc puts a fixed part of the vacuum into a bounded energy band of every charge. No Hamiltonian is used. This is one direction per charge and does not show that all states are reached. [PR184](research/reconstruction/charged-probes/README.md) |
| Can the search be split? | The conjecture that every category has a passing rule is equivalent to the same conjecture for all prime modular categories. This proves neither. [PR163](PLAN.md#the-factors-of-the-centre) |

*Heat, traces and memory*

| Question | Answer so far |
|---|---|
| Can the finite-size energy fade slowly? | No. With bounded heat it stays above a threshold or falls faster than every power of the size. The floor alone does not give a single vacuum. [PR156](PLAN.md#the-floor-for-the-finite-size-number) |
| How much heat must be assumed? | For the floor in a compact family, a bound on the past of each witness is enough. If each witness also passes one joint inequality at its own size, every charge is light somewhere in every late window, though no joint gap is proved. We know no such witnesses. A trace on one square also bounds the heat, with a threshold that cannot serve every category if ordinary conformal limits at unit speed are wanted. [PR162](PLAN.md#the-floor-for-the-finite-size-number) · [PR177 and PR158](PLAN.md#selecting-the-vacuum) |
| Can finitely many numbers show that a rule collapses? | Yes, if space and time can be exchanged at all sizes of an arithmetic progression. Four traces at one scale can certify it. They cannot certify a good rule. [PR173](PLAN.md#the-floor-for-the-finite-size-number) |
| What does the finite-size energy count? | Entropy per cell along an infinite cylinder. Whether it forces correlations round the ring depends on a comparison nobody has derived. [PR176](PLAN.md#the-floor-for-the-finite-size-number) |
| What does it cost to cut the ring? | Two very weak cuts respond at most like the inverse distance, on average over uniform backgrounds. No decay is proved for full cuts, and a uniform finite-size bound is open. [PR170](PLAN.md#the-floor-for-the-finite-size-number) |
| What do closed traces decide? | They can always be solved, by designed spectra that say nothing about where an operation acts. **One local rule has to supply the transfer, the vacuum representation and the marked operations together.** [PR153 and PR154](PLAN.md#what-closed-traces-leave-open) |
| When does a return give one theory? | An average over scales, a fixed vacuum profile and a fixed transfer are different things. An exact return of the complete unit trace needs a rank that grows exponentially if the vacuum has a finite-size energy. [PR152 and PR155](PLAN.md#average-profile-and-transfer) |
| How much must a step remember? | A bounded amount for short words in one direction. At least a power of the length across a cut, for an exactly returned vacuum with correlations that clusters on both sides. The hypotheses differ. [PR161](PLAN.md#how-much-a-step-must-remember) |

*Local operations*

| Question | Answer so far |
|---|---|
| What could be read off a fixed point? | A generator, every charge and the heat growth, from an exact marked return with turned traces and a simple joint ground. A local conformal vacuum net also needs duality, a cone for the turned marks and a local energy density. These are not shown for any constructed record. [PR149](PLAN.md#what-a-readout-needs) |
| Do operations on separate arcs commute? | Uncharged ones do, in the limits of a local rule with bounded heat, on arcs shorter than both gaps between them and for a short real time. This is not yet a light cone. [PR166](PLAN.md#what-a-readout-needs) |
| Does an operation stay local as time passes? | An uncharged one does, for a short real time, in the limits of a local rule with bounded heat and on states without charge. It can be performed in a slightly larger arc. The bound on the speed is not yet the speed of light. [PR175](PLAN.md#what-a-readout-needs) |
| How close are the vacuum and a thermal ring? | What is rare in a thermal state on half a smaller ring is rare in the vacuum. The converse is open. Under bounded heat, uncharged operations on that half carry over to the plane at one time, and on short arcs for short real times. [PR169](PLAN.md#what-a-readout-needs) |

**Unfinished arguments.** [PR174, PR179 and PR182](PLAN.md#unfinished-arguments) remain proposals. The [46 unreviewed drafts of the sweep of 25 December](research/reconstruction/december-sweep/README.md) are kept as PR185 with a [review queue](PLAN.md#drafts-of-the-25-december-sweep), and none constructs a passing rule or a fixed point. The [replacement proof of PR181](research/reconstruction/charged-persistence/persistence.md) was [accepted on 25 December](research/reviews/reconstruction/charged-persistence/persistence-opus.md).

**Background on restricted classes.** These two constructions are no progress on the general question. For $\mathrm{Vec}_A$, with $A$ a nontrivial finite abelian group and trivial associator, [PR148](research/reconstruction/transfer-existence/README.md) gives a rule for marked transfers on all rings that the step returns to the same cutoff variables. The specified seeds flow to it, every charge survives, and the rule determines its positive semigroup and the products of its charged letters. Time and the diffeomorphisms of both light rays act on these actual letters, with $c_+=c_-$ equal to the number of cyclic factors in the chosen presentation. The letters give a braided copy of $Z(\mathrm{Vec}_A)$. The circle lifts, the absence of vortices, the Gaussian costs, the stiffness and the bulk subtraction are supplied. No finite site, interaction, sector exhaustion or complete rationality is claimed. The eliminated modes return only scalars. [PR69](research/reconstruction/group-theoretical.md) already gives these inputs a finite-range interaction, so what is new is the route through the transfer. [What it shows](PLAN.md#what-the-first-class-shows)

[PR150](research/reconstruction/branching-return/README.md) is a closed calibration for $\operatorname{Rep}G$, with $G$ finite nonabelian and its ordinary fibre functor. It returns whole charged words in a free bulk to the same cutoff variables and supplies a chosen range-two interaction with the same limit. The zero of the hopping difference and its slope are choices, and the one channel test does not detect intrinsic branching. It gives no mechanism for another category.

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

## Realisation without a lattice

A second line, opened on 29 December 2026, asks the same question without a lattice. Is the centre of every unitary fusion category the representation category of a completely rational conformal net? This is the conjecture [UR0](research/realisation/conjecture.md#1-statements), and it is open. The [guide](research/realisation/README.md) lists eight directions, among them actions of a category on a holomorphic net, modular theory of the subfactor, and a general form of Arhancet's construction for the Haagerup category. A first wave of fourteen provers on the same day left unreviewed drafts on seven of the directions and a [digest](research/realisation/digest/README.md) of what they claim. By the digest no draft realises a category for which this was unknown. Nothing in the drafts or the digest is reviewed.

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
