# cft-anyons

**PR0 asks how to choose conformal dynamics from a fusion category.** The missing step is a rule that supplies one fixed finite-range interaction and proves its analytic estimates for an arbitrary nontrivial unitary fusion category. [PR69](research/reconstruction/group-theoretical.md) does this for every nontrivial unitary group-theoretical category. [L94](research/uniform-inverse.md) solves the separate inverse problem when a conformal theory and its dynamics are supplied.

[Current handoff](PLAN.md#current-handoff) · [Overview](notes/overview.md) · [Analytic programme](notes/programme.md) · [Claim register](research/README.md)

## The uniform inverse construction

L94 uses one neutral-ring prescription for a supplied completely rational chiral or full CFT with trace-class heat and the stated time-zero and covariance hypotheses. It recovers the vacuum interval algebras and, in the full case, the double-cone algebras, with physical products and time. The prescription permits sparse sizes, logarithmic interaction range in sites and growing couplings. The separate chiral results L49 and L68 give simultaneous puncture realizations with sectorwise heat and their respective covariance assumptions. [L94 and proof](research/uniform-inverse.md) · [Independent review](research/reviews/uniform-inverse.md) · [Precise scope and chiral variants](notes/inverse.md)

## The direct reconstruction conjecture

Choose a generating site containing the tensor unit and one finite-range Hermitian density from the finite data of the category. Its translates must pass the analytic tests on every sufficiently large multiple of a fixed integer, with one ground subtraction and one time scale for all punctures. A successful interaction gives word and regular-height nets on joint subsequences. The word net has the centre as its localized sector category, and the oriented inclusion recovers the original fusion category with physical products and time. [PR0 and PR1](research/reconstruction/principle.md)

### The next analytic test

The remaining work is to produce a passing bond rule for new families, then prove it works uniformly from the finite input. The joint gap, heat growth and preparation already force each puncture to survive. For reflected bonds, purity and preparation, order between two windows, and five static ground responses give a criterion entirely on the unit ring. The hidden-phase and unequal-speed examples put independent constraints on any proposed rule. [Survival](research/reconstruction/order-quantization.md) · [Consolidated unit-ring tests](research/reconstruction/neutral-reconstruction.md) · [Current analytic tasks](PLAN.md#next-analytic-steps)

## Where the direct approach works

- **Group-theoretical inputs.** PR69 selects one range-three interaction from exact finite data for every nontrivial unitary group-theoretical category, on all sufficiently large even rings. The procedure is algorithmic for exactly encoded algebraic data. The prescribed site can be large and have repeated labels. [Consolidated theorem](research/reconstruction/group-theoretical.md) · [Finite-group spin inputs](research/reconstruction/group-transport.md)
- **Full Ising fusion category.** PR77 gives a fixed range-three density on the multiplicity-free site $1\oplus g\oplus\sigma$, for either Frobenius–Schur sign. On all sufficiently large multiples of eight, it retains all nine punctures, with shared speed $4\pi$ and both ray charges $3/2$. The finite hopping and cup subsystems fix the two coefficients. [PR77](research/reconstruction/fluctuating-length.md) · [PR78](research/reconstruction/length-controls.md)
- **Full graded categories.** A passing homogeneous paired chain can supply direct dynamics for its full two-graded category. Under the uniform-cup inputs this includes the full $E_8$ category, with ray charges $289/145$ compared with $144/145$ for the half-$E_8$ source. The transfer requires the same fine bond in both positions and a passing paired chain on all sufficiently large even sizes. [PR80](research/reconstruction/graded-transfer.md) · [PR81](research/reconstruction/graded-controls.md)
- **Tambara–Yamagami inputs.** PR86 gives fixed range-four chains for the specified small-prime families, including all abelian groups of order $2^r3^s$ and certain cyclic orders with other prime factors. The elementary two- and three-group sites are multiplicity-free. The ternary coordinates use the ordinary three-state cup estimates, and the general isotropic reduction may introduce multiplicities. [PR86](research/reconstruction/ty-transfer.md#5-scope-and-the-failed-minimum-dimension-rule)
- **Nonintegral inputs.** A faithful permutation action on Fibonacci layers gives a multiplicity-free generating site and a fixed range-two density on large even rings, with ray charges $7r/10$ for $r$ layers under the recorded Fibonacci analytic inputs. The transitive examples with $r\ge3$ require dimension at least $1+\varphi^3>4$ for every generating site containing the unit in that equivariantization. [PR57](research/reconstruction/permutation-cups.md)
- **Resolved cups.** Ordinary Fibonacci and half-$E_8$ identify the unmarked closed height net with time along the full sequence under the stated inputs. The simultaneous comparison of all marked word and charged operations is a separate problem. [PR16](research/reconstruction/minimal.md) · [Marked comparison](research/reconstruction/comparison.md)

## Subfactor testbed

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
