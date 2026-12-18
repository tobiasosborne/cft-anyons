# cft-anyons

We study how fusion data determine local quantum systems and their conformal limits in $1+1$ dimensions. We have a uniform lattice construction for a supplied theory. **Our current goal is to select the dynamics from the fusion category itself.**

[Current handoff](PLAN.md#current-handoff) · [Overview](notes/overview.md) · [Analytic programme](notes/programme.md) · [Claim register](research/README.md)

## The uniform inverse construction

> Every completely rational CFT (chiral or full, with trace-class heat) whose sectors realise $Z(\mathcal C)$ is an operator-algebraic scaling limit of local lattice models on fusion rings of $\mathcal C$, by one uniform prescription.

Supply a nontrivial conformal net on a separable vacuum space, with its dynamics. For the common vacuum prescription the chiral net is diffeomorphism covariant, and the full net satisfies the finite-index time-zero and light-ray covariance hypotheses of L76. The same construction uses a trivial second ray in the chiral case. It recovers the vacuum interval algebras, their products and physical time on the support of the limiting heat. [Universal site (L48)](research/universal-site.md) · [Vacuum construction (L76)](research/rational-time-zero.md) · [Physical time (L57)](research/physical-time.md)

The interactions occupy consecutive sites, with logarithmic range in sites and vanishing range in angle. The sizes are sparse and the couplings can grow. With trace-class heat in every chiral sector, one interaction works simultaneously at all punctures. For a full theory the result concerns the neutral ring and its entire vacuum representation. [Chiral sectors (L49)](research/chiral-realisation.md) · [Scope and proof references](notes/inverse.md)

[Theorem L94 and proof](research/uniform-inverse.md) · [Independent review](research/reviews/uniform-inverse.md) · [Offline guide](notes/inverse.html)

## The direct reconstruction conjecture

**[PR0, open](research/reconstruction/principle.md#6-the-direct-reconstruction-conjecture).** For every nontrivial unitary fusion category $\mathcal C$, choose from its finite data a generating site $Y$ containing the tensor unit, a fixed range $k$ and a Hermitian interaction $h\in\operatorname{End}_{\mathcal C}(Y^{\otimes k})$. The conjecture is that one can make this choice so that the same translation-invariant sum in every puncture passes the [four analytic tests](research/reconstruction/principle.md#2-a-criterion-for-any-unitary-input) on all sufficiently large multiples of a fixed integer. No target CFT, continuum Hamiltonian or list of target energies is supplied.

The [conditional reconstruction theorem](research/reconstruction/principle.md) gives the payoff on common subsequences. The local word operations give a net $A$ whose localised sectors form $Z(\mathcal C)$. Also allowing a local operation to read the incoming path height gives a larger net $B$. The multiplication of the extra fields in the oriented inclusion $A\subset B$ recovers $\mathcal C$ up to tensor equivalence. The choice of height operations fixes the representative in the Morita class. The estimates ensure these operations survive with their products and the physical time evolution.

### The next analytic test

Can two opposite arcs read the same random bit with error tending to zero? Fix an interval shorter than half the ring. In the thermal state $\omega_{N,b}$ at one fixed scaled inverse temperature in the unit puncture, let $P$ be any word projection on that interval and $\alpha_N(P)$ its translate by exactly half the ring. Seek a size-independent bound for each $0<\delta<1/2$,

$$
  \delta\le\omega_{N,b}(P)\le 1-\delta
  \quad\Longrightarrow\quad
  \omega_{N,b}\big(P(1-\alpha_N(P))\big)\ge c_\delta>0.
$$

The two outcomes must then disagree with probability at least $2c_\delta$. Under the [reflection and two cylinder hypotheses](research/reconstruction/principle.md#4-a-shorter-criterion-when-a-bond-can-be-turned) on all sufficiently large even rings, this [half-turn test](research/reconstruction/antipode.md) is equivalent to local preparation across all punctures.

The first task is an estimate on boundary states across successive annuli, uniform over the full local matrix algebra. A [hidden phase](research/reconstruction/coexistence.md) can evade both cylinder ratios and every vacuum energy measurement. [Two velocities](research/reconstruction/families.md) can preserve preparation while defeating a single conformal time. This is why the [positive-time energy response](research/reconstruction/principle.md#3-one-positive-time-comparison) is a separate test. See the [ordered next steps](PLAN.md#next-analytic-steps).

## Where the direct approach works

- [Resolved uniform cups](research/uniform-conformal.md) with $1<d<2$ give physical conformal nets on joint subsequences under the stated analytic inputs. The [punctures exhaust the localised sectors](research/all-cup-sectors.md).
- For the ordinary Fibonacci and half-$E_8$ cups, the [closed height theories](research/reconstruction/minimal.md) are diagonal tricritical Ising at $c=7/10$ and the exceptional $(A_{28},E_8)$ theory at $c=144/145$ on each ray. The comparison covers the entire size sequence for the height net and time. Simultaneous alignment of the chosen word subnet and all labelled charge operations is a [separate question](research/reconstruction/comparison.md).
- For an admitted class of [untwisted finite-group doubles](research/selection.md), finite tests select a nearest-neighbour interaction. The [limiting sector category](research/faithful-double.md) is the double under the stated inputs.

Use [half-$E_8$](research/generator.md) as the running example. The [Haagerup double](research/haagerup-annulus.md) is an intermediate test beyond the ordinary cup range. The [proof guide](research/reconstruction/README.md) connects these examples to the current conjecture.

## Subfactor testbed

The [next cases](PLAN.md#subfactor-testbed) are $3^{\mathbb Z_4}$, Asaeda–Haagerup, extended Haagerup and the Izumi–Xu near-group examples. The classical $2221$ example has a [known chiral realisation in one orientation](https://arxiv.org/pdf/1506.02606#page=11), so it serves as a control.

**The $3^{\mathbb Z_4}$ trial can be tested entirely on ordinary closed heights.** On $Y=1\oplus\rho$ the [interaction](research/reconstruction/cut-bonds.md) splits one channel on disjoint pairs. At zero splitting the [two unit states](research/reconstruction/cup-cylinders.md) have exponentially small energy difference and only [seven of the 26 punctures](research/reconstruction/seven-punctures.md) remain at bounded scaled energy. The uniform cups fail.

For one fixed nonzero splitting, [PR31](research/reconstruction/closed-test.md) reduces all four PR1 conditions to the closed heat purity, the heat fraction odd under the order-two symmetry, local states on shrinking intervals and the vacuum wave test. The first target is a lowest odd energy of order $1/N$ together with a single dominant vacuum at fixed aspect. [The bulk response](research/reconstruction/channel-response.md) is proved. A coupling that passes the tests remains open. See the [experiment and controls](PLAN.md#subfactor-testbed).

The [exact matrix rule](scripts/four_arms.py) implements the [four-arm calculation](research/reconstruction/four-arms.md). If this interaction succeeds, its [two ray charges are equal and at least one](research/reconstruction/repeated-labels.md). This gives a [velocity-independent threshold](research/reconstruction/ground-response.md) on the response to a spatial modulation of the bonds.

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
