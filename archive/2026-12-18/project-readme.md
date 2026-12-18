# cft-anyons

> **Historical document from 18 December 2026.** See the [archive guide](README.md) and [current handoff](../../PLAN.md).

For ongoing work, see the [live research plan and handoff](PLAN.md). It links each project's current evidence and next test. The [formalisation guide](../../notes/formalisation.md) ranks reviewed results and separates the finite lemmas from the continuum inputs.

On a new machine, start with the [overview](overview.md), [claim register](research-guide.md) and [current handoff](PLAN.md#current-handoff). The notes and reviews are in the checkout. See [running the checks](#running-the-checks) for the numerical environment.

For a construction starting **without a continuum Hamiltonian**, see [Selecting a local energy](../../research/selection.md). On the admitted untwisted finite-group doubles, a test of two cuts, a finite subdivision rule and two boundary experiments select a fixed nearest-neighbour interaction. One can read off the couplings from the group action. Under the cited analytic inputs the [scaling limit](../../research/faithful-double.md) has the prescribed braided sector category on a Minkowski patch. The [small example](../../scripts/spin_selection.py) uses the permutation group on three letters.

The [two-gap version](../../research/two-strip-gaps.md) only asks that a second state remain at low energy on a free strip and on a strip with both ends pinned, after the local tests. Equivalently, both invariant strips must support a pair of noncommuting operations compatible with heat. [The multiplicity calculation](../../research/spin-multiplicity.md) explains why carrying the operation through a refinement matters.

The [two pinned strips](../../research/charged-heat.md) also work for a class of **nonintegral** inputs. Supply a resolution of the site into a strand and its dual. Under the local tests and connectivity estimates, the two closing gaps select a uniform nearest-neighbour interaction. On the resulting ring every charge survives at finite energy with the same energy subtraction. A [local operation](../../research/arc-fields.md) in any fixed arc can change the charge between finite-energy states. Starting from the vacuum, one can approximate [exactly the charged states in its own component](../../research/charge-support.md). There are [only finitely many neutral components](../../research/neutral-centre.md). A [single component carries every charge at high temperature](../../research/charge-unitaries.md). For $1<d<2$ the [comparison of local height distributions](../../research/height-vacuum.md) rules out any other component.

For a different Haagerup site, take one copy of each of the six simples. A [Yang–Baxter vertex](../../research/sum-vertex.md) mixes the allowed pairs in each total charge. Its [transfer rows commute in every puncture](../../research/vertex-transfer.md). The [explicit blocks](../../research/vertex-entries.md) can be inspected with `python3 -m scripts.sum_vertex`. The fine loop dimension is about $3.593$, outside the range of the conformal construction below.

For every resolved input with $1<d<2$ under the [crossing input](../../research/crossing-source.md), **[any open arc suffices to approximate every surviving state from the vacuum](../../research/vacuum-exhaustion.md)**. Use neutral operations in the unit sector and a local charge change in each other sector. This covers all eighteen labels for half-$E_8$ and all four for Fibonacci. The [fusion channels](../../research/charged-fusion.md) survive, the labels [remain distinct](../../research/charged-simplicity.md) and their [exchange recovers the categorical braiding](../../research/charged-braiding.md) on the cut line, even with [all bounded intertwiners](../../research/line-arrows.md). [A full turn gives the charge twist](../../research/charged-angles.md). Under the cited analytic inputs [these are all the localised sectors](../../research/all-cup-sectors.md) of the physical net. The [high-temperature coefficient](../../research/virasoro-content.md) gives a [two-interval index](../../research/time-zero-index.md) equal to the sum of their squared dimensions.

For these inputs the **[uniform cup Hamiltonian has a conformal scaling limit](../../research/uniform-conformal.md)**. The local interaction is fixed before taking the limit. With $d=2\cos(\pi/(h+1))$ the central charge on each ray is $1-6/(h(h+1))$. This gives $7/10$ for Fibonacci and $144/145$ for half-$E_8$. The [two vacuum tests](../../research/cup-wave.md) hold on the entire sequence. The proof compares [one local energy measurement on two scales](../../research/plane-weight.md) and [counts Virasoro descendants](../../research/virasoro-growth.md). The net with its original physical time and local operations is obtained on joint subsequences. See the [register](research-guide.md) for the crossing, transfer and representation theory inputs. The endpoint $d=2$ remains open.

For a worked example, start with the **[illustrated Fibonacci walkthrough](../../notes/fibonacci.html)**. Build a fusion path, compare spectra at 8 and 12 sites, try the actual refinement filters and follow a local operator into a conformal net. The page works offline.

For a ring already carrying a physical state, the [winding probe](../../research/coherent-loops.md) reads the charge through the hole while leaving that state intact. A [one-pass selector](../../research/occupied-selector.md) can test which labels to allow. The [offset construction](../../research/charge-offsets.md) uses two scalar path resolvents to assign finite energies without storing the charge at every site.

The **[Fibonacci clock walkthrough](../../notes/clock.html)** builds a Hamiltonian from local penalties and a travelling probe. Step through its five clock words, compare all four charges and watch the low energies approach a supplied spin program. The clock realises the programs you give it. Choosing a critical one is a separate problem.

The [physical reconstruction project](PLAN.md#physical-reconstruction) asks which operations a region can implement once the physical states are known. The [guide to physical projection](overview.md#which-operations-survive-the-physical-projection) explains how to recover their ordered products. A [two-dimensional toric-code example](../../research/toric-projection.md) shows why the algebras of small boxes can miss observables in a winding strip.

The longer-term aim is to understand how categorical data can control local quantum systems and their continuum limits beyond $1+1$ dimensions. We are testing that idea first in one spatial dimension. The [paired chain](../../notes/paired-chain.md) gives a reusable lemma. The [full Haagerup example](../../research/haagerup-vector.md) tests whether the construction recovers local fields, their products and time evolution together.

We seek a uniform way to turn categorical data into local lattice models with a rigorous conformal scaling limit in 1+1 dimensions. On [Fibonacci fusion rings](../../notes/tricritical.html), an engineered Hamiltonian and a doubling wavelet give the product of the two chiral Virasoro vacuum nets at $c=7/10$ on the space selected by positive-time heat. The interaction range grows logarithmically in sites and vanishes in angle. The nearest-neighbour golden chain and the full diagonal tricritical Ising theory remain open here.

For a noninvertible simple self-dual particle in a unitary fusion category, hopping plus a test for neutral pairs gives a [two-band conformal limit](../../notes/paired-chain.html) at $c=1$ per chirality. Selecting [larger neutral clusters](../../research/cluster-net.md) can change the primary weights at the same central charge. Recovering the input category as the sector theory in general remains open.

The [crossing test](../../research/crossing-input.md) reconstructs the group and prescribes the sites for untwisted finite-group doubles with a suitable unitary fibre functor. The [index calculation](../../research/flux-index.md) and [spin extension](../../research/spin-sectors.md) give the full braided sector category on a Minkowski patch. Changing the fibre functor can change whether an input passes. Nonintegral simple dimensions rule this test out.

The [Ising cup wavelet](../../research/ising-limit.md) transports the entire even antiperiodic Hilbert space. On the [four-source ring](../../research/ising-punctures.md) it carries the periodic states too. The [height-spin construction](../../research/spin-transport.md) recovers a local conformal net with central charge $1/2$ per ray. For half-$E_8$ the [21-slot branching model](../../research/branching-limit.md) reaches a heat limit on its current kernel. The [row bound](../../research/row-charge.md) identifies its graded vacuum branching space. The [local kernel net](../../research/branching-net.md) gives the physical interval algebras under the lift hypothesis. Equality with a separately defined coset net remains open.

Start with the [programme assessment](programme.md) for the main results, gaps and next tests. The [overview](overview.md) explains the construction ([editable source](overview.md)). The [research register](research-guide.md) records claims, scopes and dependencies. Current proposals include [choosing a coset from fusion paths](../../research/branching-coset.md) and [transporting symmetry lines and their endpoints](../../research/golden-lines.md).

The [asymmetric 21-slot chain](../../research/exceptional-chain.md) has $c_L=c_R=14/5$. Its vacuum net has the 18 sectors of the [half-$E_8$ double](../../research/exceptional-double.md). The [coefficients](../../scripts/exceptional_chain.py) and [sector targets](../../scripts/exceptional_sectors.py) are explicit. Changing the targets on the neutral ring selects the sectors one at a time. [The same observables](../../research/exceptional-transport.md) act on them all. [Charged endpoints](../../research/exceptional-endpoints.md) compose with intermediate heat filters. A bare product can retain an unwanted spectator excitation.

There is a limit to simplifying this spin construction. If a fixed even, periodic, finite-range interaction keeps the local half-filled sea as its ground-state limit, [it must be quadratic](../../research/sea-rigidity.md). [Counting the first two bands](../../research/first-band.md) then rules out even a spectral match. This leaves open fixed interactions with a different microscopic vacuum and the ordinary half-$E_8$ path chain.

On the [ordinary nearest-neighbour chain](../../research/exceptional-fixed.md), the proposed formula for all eighteen punctures reverses a five-cell rotation. The separate [finite-group gauge model](../../research/exceptional-fixed-gauge.md) has fixed couplings between neighbouring blocks. It uses vacuum copies to encode the matter and gauge links. Its group comes from the chosen link variables. Recovering the half-$E_8$ double with fixed interactions remains open.

The [annular construction](../../research/mobile-exceptional.md) uses **one Hamiltonian for all eighteen punctures**. A moving mark selects the required charge and gives the right spin under bare block rotations. This uses larger blocks of $1\oplus x$, logarithmic range and growing interaction strengths. [One local algebra](../../research/mobile-observables.md) acts across the sectors on the joint heat support. A [charged insertion](../../research/mobile-endpoints.md) confined to a proper arc can only catch the mark there. The lost amplitude rules out bare composition in disjoint arcs.

[Closing the half-$E_8$ paths](../../research/exceptional-closure.md) selects four of those eighteen sectors. The closed-chain heat and momentum agree with diagonal $(G_2)_1$. At energy $4/5$ there are 49 states, and at energy one there are 28 currents. Identifying the corresponding continuum extension uses the canonical algebra on the induced unit. Local word operators alone preserve the four sectors.

[Letting operators read the path heights](../../research/exceptional-heights.md) allows a charge change where the mark lies inside the interval. Without loss of norm to higher energies, the limiting fields still give only the product subnet. Inserting global heat between operations also admits the projection onto each sector in every interval. That algebra is too large to be the local diagonal theory. The mark is the obstruction in this construction.

The [general chiral construction](../../research/chiral-realisation.md) takes a completely rational net with the given centre and trace-class sector heats. The [site construction](../../research/universal-site.md) uses the universal grading and works for every unitary fusion category. The [group-theoretical case](../../research/chiral-groups.md) supplies both inputs for all twisted finite-group doubles under the cited net theorems.

### Full theories from two chiral inputs

The [general construction](../../research/categorical-full.md) takes two completely rational chiral nets and a commutative Q-system specifying how their fields combine. The full centre of the unit gives the diagonal theory. [Finite two-interval index](../../research/rational-time-zero.md) also permits nonmaximal extensions under the stated covariance, duality and heat assumptions. The neutral construction gives interval algebras and real time on the physical space. It uses a supplied theory, sparse sizes, growing couplings and logarithmic range.

For the [Haagerup chiral input](../../research/haagerup-extensions.md), keeping the chiral inclusions fixed gives **14 extensions** with **12 multiplicity matrices**. Forgetting the inclusions leaves **3 full nets** under the external net identifications. Within either pair that shares a matrix, [one local measurement](../../research/extension-separation.md) excludes the competing extension under the stated exterior recovery hypothesis. The [seam comparison](../../research/categorical-seams.md) specifies what would be needed to recover an action of the lattice loops as continuum defects.

### Haagerup and physical time

The [static construction](../../research/static-limit.md) recovers the neutral vacuum and physical time without a computational clock. [Link variables](../../research/static-links.md) keep every spin at its site. [Intermediate sites](../../research/static-chain.md) let the interaction range grow logarithmically in the enlarged lattice size. This construction still uses an input Hamiltonian, extra high-energy states and growing couplings. The [direct cluster rule](../../research/cluster-input.md) gives a neutral theory for a site in every nontrivial unitary fusion category. Applied to Haagerup pairs it gives central charge one per ray and loses some punctures. Recovering the full Haagerup theory directly remains open.

The [diagonal construction](../../research/haagerup-diagonal.md) puts all twelve matched pairs of the $c_L=c_R=8$ theory in one vacuum space on a neutral ring of pure $\rho$ particles. Its [local fields](../../research/net-diagonal.md) connect the pairs. The [first tower](../../research/net-gns.md) gives the physical theory when heat is measured at the current size. Carrying those heat operators through the observable embeddings gives zero on the physical space.

The [state isometries](../../research/haagerup-vector.md) resolve this problem with a longer translation period. In the [resulting GNS space](../../research/net-vector-limit.md), [real time](../../research/physical-time.md) from the actual ring and from the represented Hamiltonians agrees on every physical vector, uniformly on bounded time intervals. This includes products of the chosen local fields without an intermediate cutoff. The construction passed independent review conditional on the [external chiral results](../../research/haagerup-annulus.md). It uses non-effective choices, growing couplings and logarithmic range. The [time-integrated response](../../research/haagerup-causality.md) has a sharp limiting light cone even when one optimises over all local contractions. The [thermal test](../../research/thermal-probes.md) checks whether an individual probe and its adjoint lose amplitude to high energies. With the finite chiral and categorical presentations, a [separate algorithm](../../research/haagerup-effective.md) specifies each stage. It passed conditional review and gives no practical size bound.

A single arc can distinguish the extension from the product of its two chiral subnets. On the same ten states through energy $2/3$, [local measurements](../../research/diamond-compression.md) span 100 matrix entries in the extension and 82 in the product. The missing 18 connect the vacuum to the other nine states in both directions. [Heat measurements](../../research/haagerup-heat.md) separately test which states can be prepared from the vacuum.

The [moving mark](../../research/mark-response.md) in that family can carry a signal through the extra high-energy states. On a [different ring with a fixed starting block](../../research/haagerup-time-products.md), all fixed OAR probes give the physical correlations at distinct times after compression. The distinction between linear response and a finite intervention matters. The word $V^*X(t)V$ repeats a time, and the [extra term](../../research/unsmoothed-time.md#3-what-remains-at-repeated-times) can survive.

On an [anchored ring](../../research/haagerup-uniform-cone.md) we can take the supremum over all local probes at each size without time averaging. A [finite intervention](../../research/haagerup-signals.md) obeys the limiting speed bound if the energy tails vanish before **and after** the operation. Remove the second condition and one block can transmit a bit to a distant block in vanishing time. A stronger bound on mean energy makes the location of the sender important. Only intervals containing the final clock block can send a detectable pulse at bounded mean energy in this family.

The [chiral tower](../../research/haagerup-chiral-time.md) has state refinements and physical time at all twelve punctures. Its [charged operators](../../research/chiral-endpoints.md) generally need a short time average at each insertion. The [two-ray product](../../research/haagerup-tower.md) also uses twelve distinct punctures. With a [fixed seam](../../research/haagerup-time.md), a separate construction transports states through a change of puncture and back. The [defect classification](../../research/diagonal-solitons.md) covers line representations whose two chiral restrictions extend to the circle. It gives their fusion under composition. Physical exchange is open. The predicted spatial turn of any nontrivial simple has 27 phases, while the bare ring turn at fixed source has one. On the [first tower](../../research/haagerup-return.md), a multiplicity can split at a nontrivial puncture while every tested normalised local correlation at fixed positive heat separations stays the same. A [winding measurement](../../research/haagerup-detector.md) detects the split.

The [site proof](../../research/central-blocks.md), [finite mode reconstruction](../../research/net-algebraic.md), [local operator lists](../../research/net-resolvents.md) and [charge reconstruction](../../research/haagerup-names.md) passed review in their stated scopes. The [finite search](../../research/net-search.md) also passed. Its bound on the norm of every local test matters because a [single chiral arc](../../research/net-interpolation.md) can fit arbitrary finite tables at unbounded cost. The [six verified site crossings](../../research/haagerup-lift.md) act on pairs of pure particles. Observable maps on every puncture also need the central source data. Check their equations with `python3 -B -m scripts.haagerup_lift`.

A [loop followed by time evolution](../../research/haagerup-readout.md) distinguishes the twelve matched pairs. Two sectors have equal characters. In the [specified root coordinates](../../research/haagerup-weights.md), the [crossing equations](../../research/haagerup-blocks.md) and [interval exclusion](../../research/haagerup-assignment.md) assign $X_+=M_a$ and $X_-=M_{c_0}$. This conclusion uses the imported chiral theory and two absences in its tables of lowest states. The diagonal construction works without assigning either name.

The running example is [half-$E_8$](../../research/half-e8.md). [One species and a vacancy](../../research/generator.md) generate all four charges in three cells. Its [quantum double](../../research/half-e8-lifts.md) supplies crossings. [Two cut inequalities](../../research/turned-strip.md) and [loss of boundary bias](../../research/height-balance.md) select the uniform negative [two-edge Hamiltonian](../../research/two-edges.md). A [bounded stack of local gates](../../research/annulus-spread.md) cannot repair the vacuum loss from inserting cups at positive density. A successful refinement and the continuum identification of that chain remain open.

For the uniform cup chain the [gap on the strip and the unit ring](../../research/path-excitation.md) scales as inverse length. [Closing the whole cell on a torus](../../research/torus-words.md) controls the [heat in every puncture](../../research/charged-heat.md). For a nontrivial centre each puncture retains [infinitely many states](../../research/heat-rank.md) in every subsequential heat limit. [Local measurements](../../research/arc-heat.md) on any fixed proper arc lose the ability to tell the charges apart at high temperature. Keeping a segment fixed while resizing the rest of the ring [identifies its unit-sector algebras](../../research/arc-faithfulness.md) on common extractions when the segment fits in less than half of the source and strictly inside the target. [Every proper arc](../../research/arc-cyclicity.md) generates the entire vacuum representation from the ground state. Whether this includes all surviving unit-sector states is open. These results use the [buffered crossing estimates](../../research/critical-rectangles.md), supplied by [an external lemma](../../research/crossing-source.md) for loop value $1<d<2$ and still assumed here at $d=2$.

- [Haagerup, one turn around the circle](../../notes/haagerup.html) lets you choose a defect, trace its allowed phases to the Evans–Gannon table and recover a closed loop from their weighted mean. The [one-loop readout](../../research/haagerup-readout.md) distinguishes the twelve matched pairs on the original cyclic ring.
- [From Fibonacci fusion to tricritical Ising](../../notes/tricritical.html) gives the analytic construction, the locality estimates and the first tests of larger wavelets on the golden chain.
- [Fine-graining an anyon chain](../../notes/fine-graining.html) builds the general wavelet from a two-to-three example, then follows the occupied orbitals from 13 to 27 sites. It explains the inverse, crossings, neutral pairs and the one-site update.
- [A hopping chain that reads its fusion state](../../notes/paired-chain.html) follows the paired vacuum through the wavelet and extracts conformal weights from a two-site measurement.
- [From a fork to a local observable](../../notes/construction.html) gives the general finite-ring construction, its hypotheses and the ground-state bound.
- [What the energy bonds miss](../../notes/disk.html) shows why the ground state on $E_8$ agrees with that on $A_{29}$ on all bond words, and constructs a three-cell observable outside their reach.
- [Why three taps fail](../../notes/folding.html) distinguishes the staggered and smooth contributions to the vacuum brackets. The [integer certificate](../../scripts/flux_certificate.py) tests the latter on the golden and half-$E_8$ chains.
- [Two anyons, four taps](../../notes/wavelets.html) is an interactive plate showing interference and the double braiding of two half-$E_8$ particles. Its wavelet acts on positions.
- [Why the central term is cubic](../../notes/cubic.html) gives the finite-difference proof and a four-site test.
- [What an annulus can test](../../notes/annulus.html) says what rotation and heat on a punctured ring certify, and what they cannot.
- [Can a larger wavelet carry the vacuum?](../../notes/banks.html) reads the banks of any ratio, pair creation and the faithful vacuum that defeats banks of bounded spread with empty details.

The assessment, overview and companion notes work offline. The reference routines in [scripts/anyon_bank.py](../../scripts/anyon_bank.py) check the ordered-position part of W9 to W12 and W16 in floating point. They carry no categorical data and do not implement W15. The [hopping calculations](../../scripts/fermi_bank.py) compare two ways to refine the occupied orbitals. These are finite checks.

## Try the paired Fibonacci ring

The [finite calculation](../../scripts/fibonacci_paired.py) builds the hopping term and the three-particle penalty in a neutral Fibonacci fusion basis. It includes the change of fusion tree when a particle crosses the cut. Use NumPy and SciPy.

~~~
python3 -B -m scripts.fibonacci_paired 8
python3 -B -m scripts.fibonacci_paired 12 --penalty 1
~~~

The first column counts particles. Look for two levels with half the sites occupied at scaled gap $n\tan(\pi/(2n))/(2\pi)$. At eight sites these come immediately after the vacuum. At twelve sites three other states come first. Keeping track of the pairing channel matters when following levels to larger sizes.

## Try the golden-chain comparison

The [path calculation](../../scripts/golden_chain.py) measures which low levels a bond probe excites. The [wavelet calculation](../../scripts/golden_wavelet.py) replays a fit on 8 to 16 Fibonacci strands at larger sizes. The last column gives the [best squared overlap over all coarse inputs](../../research/seam-conditioning.md#diagnostics). Both scripts use NumPy and SciPy. Add 14 to the test sizes for the largest [reported experiment](../../research/golden-refinement.md#5-a-finite-transport-diagnostic). The sparse matrices at 28 strands take considerably more memory.

~~~
python3 -B -m scripts.golden_chain 12 16 20 --conformal-fit
python3 -B -m scripts.golden_wavelet --replay --image-weight --test 10 12 --levels 24
python3 -B -m scripts.golden_strings 6 8 10 12
~~~

## Try the orbital examples

The [variable-ratio transform](../../scripts/variable_bank.py) matches the occupied modes of two rings. The [nested schedule](../../scripts/consecutive_bank.py) uses a common reference grid across many sizes. The [one-site update](../../scripts/every_site_bank.py) transports both reference seas through every integer size. It uses a small [onsite energy](../../research/every-site-spectrum.md) between multiples of four. The [proof](../../research/every-site-bank.md) treats the full neutral Hilbert spaces, including the fusion states. These examples use NumPy and work with the dense orbital matrices alone.

```
python3 -B -m scripts.variable_bank       # 12 to 20
python3 -B -m scripts.consecutive_bank    # 12 to 32
python3 -B -m scripts.every_site_bank     # 13 to 27
```

## Earlier work

The previous project is **retired**. Its [archive](../2026-12-14/README.md)
preserves the work through commit `c599fb755edef9fe379d4cb55e6d183a09f97107`.

The archive is for background only. Its assumptions, conventions and instructions
do not carry over to new work.

## Running the checks

From the project root, check the handoff, claim dependencies and review links using only the Python standard library.

```sh
python3 -B -m unittest discover -s tests -p test_register.py
python3 -B -m scripts.spin_selection
```

For the numerical work, use Python 3.12 with the [tested dependencies](../../requirements.txt). In a POSIX shell with `uv`, run

```sh
uv venv --python 3.12 .venv
. .venv/bin/activate
uv pip install -r requirements.txt
python3 -B -m scripts.annulus_search --response
python3 -B -m scripts.annulus_search --couplings 1 --layers 0 --layers .25 .4 --stationarity --fit
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests
```

With standard Python tooling, use `python3.12 -m venv .venv` and, after activation, `python3 -m pip install -r requirements.txt` for the two setup commands.

The [small half-$E_8$ example](../../research/detail-energy.md#diagnostics) compares bare insertion with local rotations on a four-cell ring. The full suite also checks the interactive Haagerup guide when Node.js is on the path and regenerates the Markdown editions when [franken_markdown](https://github.com/Dicklesworthstone/franken_markdown/tree/v0.11.0) (`fmd` 0.11.0) is available. The committed HTML can be read offline without either tool. Replaying external Haagerup release checks is a separate task.

## Regenerate and check

```
python3 notes/render.py                    # needs fmd installed, rewrites notes/overview.html
python3 notes/render.py notes/programme.md notes/programme.html
python3 notes/render.py notes/cubic.md notes/cubic.html
python3 notes/render.py notes/folding.md notes/folding.html
python3 notes/render.py notes/disk.md notes/disk.html
python3 notes/render.py notes/construction.md notes/construction.html
python3 notes/render.py notes/annulus.md notes/annulus.html
python3 notes/render.py notes/banks.md notes/banks.html
python3 notes/render.py notes/fine-graining.md notes/fine-graining.html
python3 notes/render.py notes/paired-chain.md notes/paired-chain.html
python3 notes/render.py notes/tricritical.md notes/tricritical.html
python3 -B -m scripts.flux_certificate
python3 -B -m unittest discover -s tests
```
