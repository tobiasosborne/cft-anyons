# From anyons to conformal fields

*Research programme, 18 December 2026*

How much information about anyons suffices to construct a conformal field theory? We seek one analytic prescription that assigns local lattice models to *each* admissible category, with admissibility stated on the input, and a proof that their operator-algebraic scaling limit is a rigorous CFT in $1+1$ dimensions.

We use one spatial dimension to test ideas for a broader programme. At each step we ask which data the category supplies, which choices of dynamics remain free and which observables survive. The [paired chain](paired-chain.html) isolates one mechanism. The [full Haagerup theory](../research/haagerup-vector.md) tests whether a single construction can recover fields that connect different sectors, their products and their time evolution.

By *canonical* we mean a particularly simple ultraviolet realisation, one whose ingredients earn their place in the proof. Unique recovery can fail. The Leech lattice and moonshine chiral algebras share $c=24$ and a trivial representation category, yet they are inequivalent ([Möller and Rayhaun](https://arxiv.org/pdf/2408.07117#page=37), after Theorem 4.8). Our [research register](../research/README.md) records the hypotheses and reviews of the results below.

There are now two ways to start. For the [direct selection problem](../research/selection.md) we ask which local interactions obey a set of lattice consistency conditions, then construct the limit. The example below covers untwisted finite-group doubles with specified extra data. For the [inverse problem](../research/static-limit.md) we start with a continuum theory and build a lattice family realising it. A general rule recovering the sector category from arbitrary modular data alone remains open.

A [uniform pairing rule](paired-chain.html) for noninvertible simple self-dual particles gives the same conformal theory throughout its class. Choosing [larger neutral clusters](../research/cluster-net.md) can change the primary weights. A [reducible occupied object](../research/cluster-input.md) gives a neutral theory for a choice of site in every nontrivial unitary fusion category, but some punctures can lose their entire heat weight. On [Fibonacci rings](tricritical.html) a different Hamiltonian gives the tricritical Virasoro vacuum product.

## One species and a vacancy

Take [half-$E_8$](../research/half-e8.md), the standard unitary even part. Number the graph as a chain from 0 to 6 with vertex 7 attached to 4. The even vertices $0,2,4,6$ give four simple charges $1,x,y,t$. Which of them must be available on a single cell?

Keep only an empty slot and one species, $Y=1\oplus x$. The fusion rules $x^2=1+x+y$ and $xy=x+2y+t$ give
$$Y^2=2\cdot1+3x+y,$$
$$Y^3=5\cdot1+9x+6y+t.$$
Three cells see every charge. This is the [smallest generator with a vacancy](../research/generator.md) by Frobenius–Perron dimension. The labels $1,t$ close under fusion, so a generator needs $x$ or $y$, and $x$ is the smaller one. In general we minimise the growth rate of the fusion spaces subject to generation and a central vacancy. The same test can have several minimisers.

The two-cell algebra is $M_2\oplus M_3\oplus M_1$. The first block mixes two vacancies with two particles of total charge $1$. The second allows hopping and fusion. Removing a constant and a telescoping difference leaves [12 real Hamiltonian parameters](../research/finite-density.md). Giving every cell all four labels, $X=1\oplus x\oplus y\oplus t$, gives 325. Both counts retain site gauge and the choice of time scale.

## The refinement

[Fine-graining an anyon chain](fine-graining.html) works through the general construction in both directions. Its example takes two coarse modes and one detail to three fine sites.

Split a cell of length $\ell$ into children. Give the child of length $s$ amplitude $\sqrt{s/\ell}$ to carry the parent's anyon. The empty cell stays empty. Probabilities add and the amplitudes multiply correctly through any sequence of subdivisions. A particle in a cell is now just its normalised indicator function.

For a word $a=(a_1,\dots,a_p)$ of occupied labels, let $V_z(a)$ be the space of ways they fuse to $z$. The ordered positions form the region $\Delta_p$ given by $x_1<\cdots<x_p$ in the interval. The [kinematical Hilbert limit](../research/fock.md) is
$$\mathcal{H}_z=\bigoplus_{p\ge0}\ \bigoplus_{a}L^2(\Delta_p)\otimes V_z(a).$$
Indeed, the products of indicators on distinct cells span a dense subspace as the mesh shrinks. The collision diagonals have measure zero.

Observables pose a different problem. Conjugating by the refinement isometry sends the identity to a projection onto its range. Instead, keep the complementary degrees of freedom. On a fixed binary hierarchy a [Haar rotation](../research/wavelets.md) separates the retained and detail channels, and a braid gathers the detail strands. For the resulting unitary $U$, the map $\alpha(T)=U^*(T\otimes1)U$ is unital and local.

Half-$E_8$ has no braiding. Lift just the cell to the quantum double so that a detail strand can pass a block. A [single two-cell move](../research/central-vacuum.md) forces the empty inclusion to pass through the crossing unchanged. The [branching table](../research/half-e8-lifts.md) leaves exactly one lift of $Y$, namely $1\oplus(2,1)$. The larger site $X$ has ten lifts with central vacancy.

Why let the details carry charge? Exact preservation of the charge of every aligned interval would leave its projection commuting with all interior and exterior observables. Under [the patch hypotheses](../research/intervals.md) for full-support sites, that projection survives in every global representation and prevents joint irreducibility.

## The four-tap wavelet

Daubechies' four-tap filter $h$ is smoother than Haar and comes from two staggered layers of rotations, at angles $\pi/12$ and $-\pi/6$.

**Lemma.** *Let a gate rotate a lone anyon between two adjacent cells and act as the identity otherwise. A product of such gates acts on $p$ anyons as $\Lambda^p w$ on positions tensored with the identity on the ordered fusion space, where $w$ is the product of the one-particle rotations.*

*Proof.* Take one gate. With both cells empty nothing moves. One anyon hops into the neighbouring empty cell without passing another, so labels and fusion vector stay fixed and the amplitudes are those of the rotation. With both occupied the two particles are adjacent in the wedge, and $\Lambda^2R_\theta$ multiplies $e_k\wedge e_{k+1}$ by $\det R_\theta=1$. That is exactly the identity the gate applies. □

The determinant acts on positions. Braiding acts on fusion spaces. In the [interactive plate](wavelets.html), two particles start at coarse sites 0 and 1. Their amplitude at fine sites 1 and 2 is $3/16-(-1/16)=1/4$. An optional [full turn from the quantum double](../research/half-e8-channel.md) multiplies the occupied neutral pair by $e^{-4\pi i/15}$ for $Y$, or by $e^{2\pi i/5}$ in all three occupied neutral channels for the two-summand lift of $X$. The [four-tap construction](../research/four-tap.md) gives the same ordered Hilbert limit as Haar. The [general lift](../research/lift.md) works for any finite-range unitary bank on the line, with the scalar approximation property required for the continuum identification.

Even the gate on a doubly occupied pair can be replaced by an arbitrary unitary in the shifted layer. Once all gaps are at least three sites the particles never meet again under refinement. At each step the probability that a given gap remains at most two sites contracts by a factor at most $15/16$. The [common subspace](../research/collisions.md) on which the gates agree is therefore dense in the limit. Energy rescaling can still magnify rare collisions.

## The limit we want

Each mesh $n$ should carry local observables $\mathcal{A}_n$, a vacuum and a local Hamiltonian, joined by coherent embeddings $\alpha_{m,n}\colon\mathcal{A}_n\to\mathcal{A}_m$. The stress-tensor approach also asks for Koo–Saleur approximants to the Virasoro generators.

<!-- plate -->

Plate. **Observables** refine from coarse to fine along $\alpha_{m,n}$, and **states** pull back from fine to coarse by composing with it.

For $A\in\mathcal{A}_n$ and lattice vacua $\omega_m$ the first analytic task is to prove that
$$\omega_n^{\infty}(A)=\lim_{m\to\infty}\omega_m\big(\alpha_{m,n}(A)\big)$$
exists. Coherence then gives $\omega_n^{\infty}=\omega_m^{\infty}\circ\alpha_{m,n}$. These compatible states define one state on the inductive limit. To get dynamics on its entire GNS space one must also rule out states that escape to infinite energy. The paired chain below shows why one may have to restrict to the finite-energy space.

This distinction matters even for half-$E_8$. For the four-label site $X$ in the empty Fock representation each bounded interval carries [four type I blocks](../research/local-net.md), one for each charge. Changing the density matrix in that representation still gives a type I local GNS algebra. A nontrivial irreducible chiral conformal net has type III interval factors. Reaching that target requires a different scaling state.

Even exact consistency can be misleading. A [uniform weight per occupied site](../research/vacuum.md) is exactly compatible with refinement, yet factorises on separated patches. Conversely, local cyclicity forces the [compatible restrictions](../research/rank.md) to have exponentially growing rank under the full-stage hypotheses. This says nothing about entropy density. Pure lattice ground states can still give mixed restrictions after refinement.

## Which operations survive the physical projection?

An operation can leave the physical space and a second one can bring it back. For an isometry $J$ of the physical space into the larger space, put $P=JJ^*$ and $C(A)=J^*AJ$. The missing term is
$$C(AB)-C(A)C(B)=J^*A(1-P)BJ.$$
A flip between a ground state and a level of diverging energy is the simplest example. Its physical matrix element vanishes. Two flips return the state with probability one.

**First choose the physical states.** A trace-norm limit of positive-time heat identifies the surviving space in a given comparison. This still leaves open what can be done in a region. A [thermal test](../research/thermal-probes.md) answers whether a particular sequence of probes loses amplitude. For a desired operation with freedom to choose the probes, the [recovery theorem](../research/local-reconstruction.md) asks what can be detected by everything commuting with the microscopic region. On constrained lattices this may include more than the observables assigned to the geometric exterior.

**Test the generators.** For a self-adjoint observable a [positive lift](../research/positive-lifts.md) with the right first and second moments on physical states suffices. For a projection we only need the first moment of an effect between zero and one. For a unitary we only need weak matrix elements of a contraction. These tests give the full output on every fixed physical vector, including for adjoints. Fixed ordered products then follow without estimating each correlation function separately.

**Track what a later operation can amplify.** The [physical reconstruction project](../PLAN.md#physical-reconstruction) asks how these tests change when the number of scales grows or a time derivative enters. For successive compressions the [losses add](../research/filter-defect.md) when each is evaluated in the state transported to that scale. In a fluid example two flows have identical filtered velocities and kinetic energies at one instant. A small correlation discarded by filtering changes the sign of the energy transfer because the velocity gradient grows.

On the lattice the [two-time stress measurement](../research/stress-density.md) converges. Yet on the vacuum the [instantaneous derivative](../research/stress-clock.md) of its second harmonic diverges in norm for a ray of positive central charge. The sample misses a rare configuration of the auxiliary clock, leaving a small amplitude at very high energy. Averaging over one measurement step restores convergence of the derivative on this vector. We still need to control the spatial support of the averaged observable.

**Identify the algebra.** In a Haag-dual vacuum, where the desired algebra is the commutant of the exterior, lifting generating unitaries on both sides gives [both inclusions](../research/local-search.md). Across irreducible charge sectors with common lower lifts and the stated exterior hypotheses, check whether local measurements can [perfectly distinguish a partition of the sectors](../research/positive-reduction.md). For a specified local extension with its subnet already recovered, the remaining test is [one binary measurement per basis interval](../research/extension-test.md). For the pairs of Haagerup extensions with the same sector counts, [one test in any fixed arc](../research/extension-separation.md) excludes the competing extension once the exterior is realised. This assumes the chiral inclusions are fixed.

On the closed half-$E_8$ paths the mark is readable far away. This forces positive error and even permits a [short-time signal](../research/marked-signal.md) when a sender can reach arbitrarily high energies.

**Where almost idempotence helps.** [Kitaev's completely positive result](https://arxiv.org/pdf/2405.02434#page=44) and the [positive-map project](https://github.com/tobiasosborne/almost-idempotent-positive-maps/blob/c7aa2f03bfac91c57fc2c7ec6c826e0efca07182/lean/STATEMENTS.md#L51-L103) study recovery of algebraic structure from a map applied twice. Here the actual physical compression fixes the order of multiplication. Transposing matrices preserves their squares and reverses that order. On any recoverable finite matrix algebra we can [choose exact matrix units](../research/positive-lifts.md#2-simultaneous-local-choices-on-a-finite-algebra) on a subspace carrying asymptotically all the physical vectors. Demanding that one nearly idempotent map uniformly suppress all high energies would instead [bound the dimension of its corrected range](../research/positive-lifts.md#3-why-a-global-high-energy-test-is-too-strong) when the heat trace stays bounded.

**Keep the choice of probes flexible.** In a type III interval algebra [one rule fixed at each size](../research/universal-repair.md) cannot turn every weakly convergent probe into a lossless implementation of its limit. We can choose representatives for the fields we need. With a microscopic propagation bound, [time averaging](../research/local-time-limit.md) does this inside a slightly larger region. On compact space a bounded heat trace at one temperature and the stated speed hypotheses also give a subsequential local theory in any spatial dimension. It may have only scalar local actions. We still have to establish the continuum theory, compatible refinements and the way regions fit together.

**Test topology separately.** In the [square-torus example](../research/toric-projection.md) an exact positive projection removes leakage and respects all refinements. Every small box acts by scalars on the four ground states. Yet a winding strip can read a bit, and a disjoint parallel strip can read the same bit. The two representatives must differ microscopically. This is a two-dimensional test of the method with trivial physical time evolution.

## Searching for an interaction and a refinement together

Can we recognise a promising lattice model before we know the continuum spectrum? At one fixed physical inverse temperature, take the square root of the Gibbs state on each lattice. Use the proposed isometry to put the coarse operator on the fine space, extending it by zero. The [distance between them](../research/annulus-overlap.md) measures three errors. The coarse dynamics may be wrong, heat evolution may leave the embedded space, and the fine lattice may have extra low-energy states. If the Hilbert–Schmidt distances sum to a finite number along the tower, we recover a physical space and its real-time dynamics. The Ising cup wavelet passes this test on the even antiperiodic tower.

On the [half-$E_8$ cap chain](../research/detail-energy.md) with a nonzero boundary interaction, inserting a vacancy between every two old cells misses almost all the fine Gibbs weight. A successful refinement must disturb a positive fraction of those new cups. Turn off the boundary interaction and simple insertion can pass, yet only four stationary states survive.

One rotation on each side of the new cell improves the overlap on small rings. [A bound on the spread](../research/annulus-spread.md) excludes every fixed stack of bounded-width word gates on inserted cups for the uniform negative interaction. Losing the fine ground vector would already violate the heat test, even at a single temperature.

To test for motion, put two probes in separated regions and vary their separation in imaginary time around a thermal circle. Under the [observable and propagation hypotheses](../research/annulus-response.md), a change in a symmetrised correlation larger than the bound on all remaining errors certifies a real-time response. This test makes sense on compact spaces in any spatial dimension. Conformal symmetry and the identification of charges require further arguments.

## Selecting a Hamiltonian without a continuum spectrum

The [module junctions](../research/junction-multiplicities.md) give an exact first restriction. Every strip must use the same matrix on the copies of a given charge. But every such matrix already commutes with the common loop action. Even the zero Hamiltonian passes that test. For a useful second test put all punctures in [one heat comparison](../research/joint-heat.md). Subtracting the ground energy separately in each sector could hide the cost of making a charge.

On the [two-state chain](../research/ising-selection.md), let $a$ be the strength of the single-site term and $b$ that of the interaction between neighbours. One odd twisted sector has energy gap
$$2\sqrt{(a-b)^2+4ab\sin^2(\pi/(2N))}.$$
At any diverging scale the heat in that sector vanishes unless $a=b$. At equality [one circuit](../research/ising-punctures.md) carries all four sectors, and the [open circuit](../research/ising-strip.md) respects the junctions between boundaries. The [charged endpoints](../research/ising-strings.md) retain their products and crossing signs. This fixes a ratio without fitting a conformal weight.

The [general spin prescription](../research/selection.md) starts with a finite group $G$ or with a modular category and a fibre functor passing the [two crossing tests](../research/crossing-input.md). Choose a faithful permutation action on an odd number $m$ of letters. A height is a subset of those letters. Start with any invariant interaction of fixed finite range.

1. Resolve a height into two edges of a star. Ask for [positivity at both kinds of cut](../research/spin-cuts.md) when the strip is read sideways, in all endpoint blocks. This leaves a one-site matrix and a diagonal nearest-neighbour energy.
2. Read the same face as an edge weight in one direction and a heat matrix in the other. Sum over the inserted height of a split edge. Require the answer to give the same edge energy at a new width, up to scale. [Finitely many such checks](../research/finite-face.md) suffice for the exact identity.
3. Pin both ends of a long strip to the same height. Its midpoint should lose the preference for that height. With free ends, applying a fixed-point-free symmetry of prime order to half the strip should have vanishing expectation. The [fixed and free tests](../research/potts-boundaries.md) see the two opposite ordered regimes.

The surviving interactions come from [binary cube metrics](../research/spin-faces.md) on the height set. The proof uses the classification of graphs with Hamming intersection numbers and the quantum random-cluster theorem. The odd choice of $m$ removes the four-colour exception. To build one solution just count the letters on which two subsets disagree. Write this number as $\partial(x,y)$ and let $A$ connect pairs at distance one. In one time unit the Hamiltonian is
$$H_N=2\sum_j\partial(x_j,x_{j+1})+\sum_j(m1-A)_j.$$
This selection needs no numerical search over couplings. The tests are extra assumptions. Ordinary symmetry of the density alone does not imply them.

There is a [low-energy version of step 3](../research/two-strip-gaps.md). Take the invariant states on two strips. Leave the first strip free and pin both ends of the second to the empty subset. Ask that the first gap close on each strip. One can equally ask that the heat comparison work and a noncommuting pair of operations survive with its products on each strip. The [free-strip gap estimate](../research/open-gap.md) excludes every competing interaction on at least one of the two geometries. Its proof sends imaginary time to infinity at each fixed length first.

For [three letters](../scripts/spin_selection.py), the permutation group $S_3$ fixes the empty subset and the uniform sum of the three singletons. Both give copies of the unit. The matrix element of $m1-A$ between the two normalised vectors is $-\sqrt3$. More generally the constant vector is the only one-site ground vector, while several orbits give several invariant directions. The selected energy must distinguish some of these copies.

The distinction between two limits matters. Take a transition between two unit copies at a late but fixed stage. Under the actual observable embeddings it keeps its norm, adjoint and products. Repeat the bare matrix on a single site as the mesh shrinks and the [multiplicative domain](../research/spin-multiplicity.md) reduces to scalars. In one explicit transition the created vector retains positive norm, yet its weight below each fixed energy cutoff tends to zero.

For the [resulting tower](../research/faithful-spins.md) the range of the Hamiltonian stays fixed while the refinement gates grow in width. All punctures and all nonzero channels on the specified open module strips retain positive heat weight. A [locality argument](../research/spin-transport.md) fixes the time phase of the odd spin states from the even conformal action. The [vacuum algebra](../research/cube-net.md) is the invariant part of $m$ spin theories, with central charge $m/2$ on each ray. [Seam-changing operators](../research/faithful-seams.md) and a [two-interval index calculation](../research/cube-index.md) give the [full braided category](../research/faithful-double.md) on the Minkowski patch. The chiral fermion and operator-algebraic results used to identify this limit enter after the lattice energy has been chosen.

## From unbounded products to bounded estimates

Convergence of individual modes can miss a term in the commutator. We have two sufficient tests. One bounds ordered [differences of short Euclidean strips](../research/strips.md), uniformly in the mesh. The other controls [iterated commutators](../research/energy.md) relative to the lattice energy and uses states smoothed by Euclidean evolution. Both require compatible limits of the strips. Neither estimate follows from the wavelet transform.

[Morinelli et al.](https://arxiv.org/abs/2010.11121) construct a scalar scaling limit with wavelets. For free fermions [Osborne and Stottmeister](https://arxiv.org/abs/2107.13834) prove strong convergence of Koo–Saleur approximants on a common core using a momentum cutoff in Theorem 4.11.

## Why a cubic survives

If each lattice mode is the Fourier sum of one fixed short-range density of norm at most $CN$, a fourth difference in the mode number suppresses the commutator by a factor of order $1/N$. The [short proof](cubic.html) shows how the Möbius Ward identities against every mode, convergence on a common invariant domain and irreducibility of local observables then force the Virasoro relations. An [alternative proof](../research/transport.md) uses positive energy, exact chiral transport, the first-mode normalisation and locality across scales.

The [two-bound criterion](../research/two-bounds.md) combines the second route with the energy estimates. It requires a wave equation, approximate conservation of the total current and first-mode normalisation on common lifts. The resulting [positive chiral energies](../research/chiral-energy.md) yield [projective actions](../research/integration.md) of the universal covers of the two circle diffeomorphism groups. Given a vacuum, the two stress tensors generate precisely the [product of Virasoro vacuum nets](../research/stress-net.md) on their cyclic subspace. Inclusion in the ambient local net needs additional uniform smearing and localisation estimates.

For the uniform cup chain we can now [test propagation on the vacuum](../research/vacuum-transport.md). A local field that vanishes on the vacuum also vanishes on every vector prepared outside its support. Those preparations are dense on the vacuum component, even in the charges present there. With polynomial bounds on individual modes, this transfers a chiral wave law to the whole component. After identifying the total energy, [finitely many more vacuum tests](../research/vacuum-brackets.md) suffice for the Virasoro brackets.

There is a second question once the stress fields are known. Do the flows they generate move *all* the local measurements to the right regions? A [comparison of modular operators](../research/modular-arcs.md) gives this under the local implementation, spectral and cyclicity assumptions there. It also recovers the algebra of an interval as the commutant of the algebra of its complement.

## A distinguished Hamiltonian

The site $Y$ resolves into [two steps on the $E_8$ graph](../research/two-edges.md). Each pair of consecutive steps has a projection onto trivial total charge. Multiply it by $d=2\cos(\pi/30)$ to get $U_r$. Inside a cell this is $d$ times the vacancy projection. At a boundary it couples two cells. The full $E_8$ category supplies the multiplication that defines this boundary term. [One associativity equation](../research/multiplication.md) fixes the normalised multiplication up to site gauge.

The uniform Temperley–Lieb Hamiltonian is $S=a\sum_rU_r$. On the negative branch the finite ring has a [unique ground state](../research/parity.md) in the even sector. Its expectations are invariant under shifting the bonds by one fine step. The [height-model literature](../research/ade.md) points to the $(A_{28},E_8)$ minimal model with $c=144/145$. The [known realisation of the quantum double](../research/half-e8-channel.md) has $c=8$. We have derived neither continuum theory from the lattice.

## Same Hamiltonian, different stress tensor

Share each internal term equally between the two neighbouring boundaries. The resulting three-tap density has [exactly conserved total energy current](../research/flux.md). Yet its ground-state spectral weights, with $H$ and $E_k$ the rescaled Hamiltonian and energy modes, obey
$$F_k=\langle[E_{-k},[H,E_k]]\rangle,$$
$$0\le F_2\le28F_1.$$
A conformal vacuum with equal chiral charges needs $F_1\to0$ and $F_2\to2c$. Thus [three taps fail](folding.html) for every nonzero $c$. The high-frequency contribution from grouping pairs of edges has a positive sign.

For a fixed finite filter of fine bond terms, the nonzero vacuum targets and bounds through two commutators in this ground state force a [fourth-order zero](../research/moments.md) at the alternating frequency. The shortest weights are
$$\frac18(1,4,6,4,1).$$
They give back the same $S$ when summed over cells. They weight the energy density, while the four-tap wavelet moves particles. The [smooth branch](../research/flux-obstruction.md) still gives a strictly positive first vacuum moment on the negative Fibonacci and half-$E_8$ chains. Increasing the order of the staggered zero cannot fix this.

## What the bonds miss

At every size the negative $E_8$ and $A_{29}$ chains give identical ground expectations of every word in these bonds. Both graphs have the same $d$. A [disk proof](disk.html) shows why the graph disappears from the answer.

Three cells are the first interval on which the bonds miss a categorical observable. They generate 132 of 143 dimensions. Let $p_t$ select total charge $t$ and let $f_6$ project onto the common kernel of the five internal bonds. Put
$$Z=p_t-d^{-2}f_6.$$
The vector $Z\Omega$ is orthogonal to the entire span generated from the ground vector by words in all the bonds. Its norm has a [uniform positive lower bound](../research/insertion.md) from ten cells onward by the path argument. How much weight remains at finite rescaled energy?

## Banks of any ratio

Refinement need not double. The minors of any isometry from $N$ to $M$ cells give a particle-preserving morphism $V_S$ with $V_{S'S}=V_{S'}V_S$, and columns inside windows complete to a banded bank of two layers ([W9](../research/rectangular.md), [W10](../research/anyon-bank.md)). Gates on inserted empty pairs then add particles with a binomial law, and the density of the cup vacuum fixes their angle ([W16](../research/pair-wavelet.md), [W16′](../research/pair-density.md)).

Can such a bank carry the cup vacuum at size $N$ to the vacuum at size $M$? The fine vacuum gives every nonzero local projection a positive weight, uniformly in the ring size at fixed support. An inserted vacancy pushed through a local circuit leaves a projection on one arc that kills the entire image ([W17](../research/faithful.md)). A [single such test](../research/seam-derivatives.md) requires at least order $\sqrt{\log M/\log(\log M)}$ strands for a polynomially small error. If a positive fraction of cells are new, [many disjoint tests](../research/seam-conditioning.md) force that order even to keep a fixed positive overlap. The sufficient width, entangled details of full rank and convergence on fixed observables remain open.

On a ring around a central puncture, [W18](../research/periodic-bank.md) gives one embedding of the algebra of all punctures for any cyclic choice of retained cells and details. Local observables are independent of where the ring is cut. Coarse arcs through the seam land in fine arcs, while vectors carry a monodromy. The [reading note](banks.html) collects these results.

## A wavelet that carries the dynamics

The antiperiodic hopping chain in $\operatorname{Vec}_{ℤ_2}$ gives us one complete test. At half filling, doubling four sites to eight requires two new occupied modes. We can match the filled spaces exactly and still lose excitations. With [the first filter](../research/fermi-bank.md), holes near the band bottom [stay there](../research/fermi-dynamics.md) as the energy scale grows.

[The second filter](../research/fermi-routing.md) sends every mode near a Fermi point in a single step. Each later step halves the distance to that point. Circuits of fixed depth approximate this map with summable errors. Their blocks grow in site count while their physical lengths shrink.

The [interval algebras and vacuum](../research/fermi-net.md) and [time evolution and rotations](../research/fermi-limit.md) identify the [even Dirac net](../research/dirac-net.md), with central charge one per chirality. Here the algebra retains both antiperiodic punctures, the vacuum is in the neutral one, and rotations are limits of shifts by multiples of four sites. This calculation covers the free model and leaves the categorical sector question open.

## A local interaction that selects two pairings

The [illustrated Fibonacci example](fibonacci.html) follows this construction from the first two fusion paths through the wavelet and the heat projection to the algebra of a spacetime diamond. The interactive examples include the finite Hamiltonian and the exact filter bank.

On the half-$E_8$ ring hopping alone has [25 neutral ground states on 16 sites](../research/hopping-spin.md). To distinguish fusion states, add one projector on each fully occupied triple. It penalises the complement of the span of the two ways to put a neutral pair inside that triple. At quantum dimension $\sqrt2$ this projector vanishes and the [four-site version](../research/dimer-range.md) takes its place.

The [paired chain](paired-chain.html) has two low-energy bands. The two ways of pairing consecutive particles around the ring give, by sum and difference, antiperiodic and periodic hopping. A [uniform energy estimate](../research/hopping-gap.md) excludes every other fusion state at finite rescaled energy. A wavelet can insert new pairs coherently, using a local test to decide where they belong in the ordered word.

The [bond modes](../research/dimer-stress.md) give two Virasoro actions with $c^+=c^-=1$. A [local change of boundary condition](../research/dimer-twist.md) joins the bands. Together these give the [interval algebras](../research/dimer-net.md) and a [local conformal net](../research/dimer-conformal.md). For the specified insertion on sparse blocks, the [rest of the wavelet tower](../research/dimer-complement.md) is infinite dimensional. Its contribution to the [thermal trace](../research/dimer-character.md) disappears in the limit at every positive heat time.

## When the input changes the answer

The value $c=1$ above comes from a single complex hopping mode per chirality. At that same central charge, different neutral fusion tensors can give different primary weights. The space of neutral tensors on four copies of $x$ in half-$E_8$ has dimension three. The two planar pairings leave one [orthogonal line](../research/cluster-gap.md#5-the-four-particle-line-of-half-e_8). In Fibonacci the two pairings exhaust the space.

Choose the line when available and the ordinary cup in the Fibonacci example. On half-$E_8$ a [seven-site interaction](../research/cluster-range.md) selects the four possible alignments of the quartet. The [first scalar dimension](../research/cluster-net.md) is $1/16$, compared with $1/4$ for pairs. A [fixed local observable](../research/cluster-probe.md) sees the factor $2^{-1/16}$ across a doubling. With [positive heat on both sides](../research/cluster-heat.md), this scaling holds in trace norm. Matching a [pair creation rate](../research/ascending.md) alone can still give vanishing overlap. A separate [finite-group example](../research/symmetry-hopping.md) distinguishes primary multiplicities even when the fusion coefficients agree.

In the finite-group model we can follow a [charged puncture](../research/equivariant-charges.md) too. Lift an odd charge with the central involution as its flux. This cancels the extra fermionic sign and gives every charge the same antiperiodic hopping problem. [Local packets](../research/charge-packets.md) give bounded lattice fields whose products and adjoints converge strongly. Their continuum charges fuse by the group tensor product, with a minus sign when two odd charges are exchanged. On the singlet the graded exchange is negative for the dihedral example and positive for the quaternion example. [All fluxes](../research/equivariant-flux.md) now have spectral limits. Localisation and completeness beyond this symmetric family remain open.

## Fibonacci and the tricritical vacuum

The fourth Fibonacci power has two paths to the unit and three to $\tau$. The latter split as $2+1$ at the previous fusion step. Using both path actions on a two-by-three matrix gives eight currents. We penalise these currents in a six-flavour hopping model on the original Fibonacci strands. The [remaining stress](../research/tricritical-currents.md) has central charge $6-9/5-3/2-2=7/10$ per chirality.

The [operator-algebraic limit](../research/tricritical-oar.md) on the support of the positive-time heat is the product of two Virasoro vacuum nets. The interaction reaches $O(\log n/n)$ in angle. All later wavelet steps combined enlarge each arc by $O((\log n)^2/n)$ on either side. The [propagation theorem](../research/tricritical-locality.md) controls spacelike commutators on bounded-energy inputs. Some couplings grow, and infinitely many vectors in the larger vacuum representation disappear under positive heat.

The [reading note](tricritical.html) explains the construction and compares it with the nearest-neighbour golden chain. That chain remains open. Its [simplest trees](../research/fibonacci-tree.md) miss the vacuum exponentially. [Overlapping gates](../research/golden-refinement.md) give high finite-size overlaps, with appreciable rescaled energy errors. The full diagonal tricritical Ising theory also remains open.

## Can fusion paths choose the currents?

The [branching conjecture](../research/branching-coset.md) uses the vacuum multiplicity at four strands as the number of rows. The last fusion step groups the columns. Each group contributes a row current whose level is the number of columns in that group. Remove their common diagonal current. Fibonacci gives two rows and groups of sizes one and two, reproducing the tricritical example.

For half-$E_8$, the paths ending in $x$ give three rows and groups of sizes one, three and three. This predicts a diagonal $SU(3)$ coset at $c=22/5$ and three chiral states at weight two. [Counting the states](../research/branching-kernel.md) gives exactly three. The [21-slot Hamiltonian](../research/branching-limit.md) has a trace-norm heat limit on the joint current kernel. Its first positive level has energy two and multiplicity six, counting both chiralities. The [row-charge bound](../research/row-charge.md) identifies the graded branching space at all energies. [Local Wick fields](../research/branching-net.md) give a net on that space and identify both interval inclusions for the tower under the lift hypothesis. Comparing this net directly to the coset defined by a current-algebra inclusion remains open. This chain is distinct from the Pasquier chain and the central-charge-eight benchmark.

For the Haagerup double at $c=8$, a [weight-two test](../research/haagerup-current-test.md) rules out a direct reuse of the unextended fermion current kernel with total number gauged, assuming the proposed low-weight spectrum. A lattice construction would need a way to include the missing high-spin fields.

The [Majorana test](../research/haagerup-majorana.md) also excludes adding pairing to that quadratic kernel. A separate [dimension and stress count](../research/haagerup-primes.md) constrains other parents. Under the quoted weight-space assumptions only two independent weight-two singlets are available after accounting for the two affine stresses.

For the half-$E_8$ probe a [finite reduction](../research/ten-leg.md) gives a separate route. Its whole orbit under the ring caps and cell rotations lies in one module of label ten. The [seam formula](../research/probe-seam.md) now gives a rotation phase $e^{-2\pi i/5}$ on the ten-leg line in the specified orientation. Its mirror gives the conjugate. Survival at finite rescaled energy is still open.

## Can we prescribe the charges?

Three constructions ask for a specific braided category of charges. They use different amounts of extra information. The [claim register](../research/README.md) distinguishes reviewed arguments from open steps.

For a finite group, the [crossing test](../research/crossing-input.md) starts with a way of representing the objects on ordinary finite-dimensional Hilbert spaces, compatibly with tensor products. In a group double, passing one object through another lets the first object's group label act on the second. Can one read the group back from these crossings? A [finite check](../scripts/crossing_input.py) recovers the six elements of the permutation group on three letters even after changing every basis. The [transport of twisted states](../research/flux-wavelet.md) and [changes of flux](../research/flux-gauges.md) passed review. The [exchange comparison](../research/flux-exchange.md) uses the dual as incoming puncture to get the intended outgoing spin. The [index argument](../research/flux-index.md) and [spin extension](../research/spin-sectors.md) exhaust the charges in the untwisted case. The finite tests depend on the chosen tensor structure on the fibre functor. For the double of the cyclic group of order three, changing that structure can produce nine distinct tuples of crossing matrices instead of three, failing the dimension test.

For half-$E_8$, a [different hopping model](../research/exceptional-chain.md) gives the two directions of motion different constraints. One keeps the level-28 current theory with its determinant field. The other keeps the level-one $G_2$ theory. Both have central charge $14/5$. The [kernel](../research/exceptional-kernel.md) and [bounded local fields](../research/exceptional-net.md) give the vacuum net. Its [sector category](../research/exceptional-double.md) is the half-$E_8$ double. Changing the [zero-mode targets](../research/exceptional-charges.md) selects the eighteen representations one at a time on the same neutral tower. [Endpoint products](../research/exceptional-endpoints.md) use a heat filter at each intermediate step to remove unwanted components. The [annular construction](../research/mobile-exceptional.md) keeps the Hamiltonian fixed on larger blocks. Inserting a label from the centre at the hole selects one of the eighteen sectors. The bare rotation picks up its spin. A [local insertion](../research/mobile-endpoints.md) can change the charge only where it catches a moving mark. A second bare insertion in a disjoint window misses the mark. With a heat filter between them their physical product survives when the corresponding continuum product is nonzero.

Why can’t we just make the spin interaction fixed? [Stationarity of the half-filled sea](../research/sea-rigidity.md) forces every fixed even periodic finite-range fermion sum preserving this local vacuum limit to be quadratic. On the full even spin sector, matching the first 17 excited states would then [force at least 136 more](../research/first-band.md) in the next band. The two affine kernels together allow at most 135. The obstruction uses the microscopic vacuum. It leaves open a fixed interaction whose ground state has different local correlations.

On the [ordinary chain](../research/exceptional-fixed.md) there is a small test for proposed formulas. Set $q=e^{i\pi/30}$. At five cells, on the line killed by the open caps in the neutral puncture, the positive cell shift must have phase $q^{12}$. The proposed unfolding gives $q^{-12}$. Taking five steps hides the difference. The [fixed gauge bond](../research/exceptional-fixed-gauge.md) takes a different route, using matter and finite-group links in the unit copies of fixed blocks. The bond is independent of size. Its refinement gates can grow as the square of the logarithm of the number of blocks. This tests flux-changing fields on a neutral ring, with a separate conformal identification for the invariant vacuum subnet.

[Closing the paths](../research/exceptional-closure.md) means summing over the height at the cut. In the centre this keeps precisely the labels whose forgotten object contains the unit. There are four. Their lowest pairs of weights are $(0,0)$, $(1,0)$, $(2/5,2/5)$ and $(7/5,2/5)$. The second adds eleven currents to the original seventeen. With the canonical multiplication on the induced unit, the continuum extension is diagonal level-one $G_2$. The spectral calculation does not choose the local fields connecting the four summands.

[Height matrices](../research/exceptional-heights.md) can read the path at the ends of an interval $I$. If $I$ covers a fraction $\alpha$ of the ring, the amplitude for changing the label of the uniformly spread mark is at most $\alpha$ for a contraction. This is sharp. For a transfer that preserves the spin, changing the label and immediately reversing the change gives return amplitude $\alpha$. Projecting just the mark back onto its uniform wave in between gives $\alpha^2$. This finite check comes before the additional restriction to low-energy spin states.

For this chain the product subnet $\Pi N(I)$, the diagonal extension $B_\Theta(I)$ and the commutant of the exterior obey
$$\Pi N(I)\subsetneq B_\Theta(I)\subsetneq\Pi N(I')'.$$
Full norm convergence of local actions and their adjoints on physical inputs gives the first algebra. Inserting global heat between letters and removing it after the continuum limit gives the third. The extension lies strictly between them. The Hamiltonian, the height algebras and the refinement allow independent phases on the three nonvacuum marks. Choosing the charged fields in the middle algebra requires extra data.

## How far does the chiral construction go?

There are two separate existence questions. Can the lattice carry the charges and the crossings? Can we find a chiral conformal net whose sectors are those charges? A [site construction](../research/universal-site.md) answers the first question for every unitary fusion category. Start with a vacancy and some particle types. Sum over ways of putting another particle on one side and its dual on the other. The resulting object has a canonical lift to the centre. The choice of particles can be made from the universal grading of the category. A pure species has a limitation. At any length where its total charge can be trivial, every possible total charge has neutral grade. With a nontrivial grading this misses some punctures entirely.

For the second question, suppose we have a completely rational chiral net realising the centre, with trace-class heat in each sector. Then a [general prescription](../research/chiral-realisation.md) realises the net and all its sectors on local rings. Every outgoing charge specifies a puncture. A turn of the ring has the twist of that charge. Each interval observable acts in all sectors at once. One reviewed application covers [all twisted doubles of finite groups](../research/chiral-groups.md), using [Evans and Gannon's Theorem 3](https://arxiv.org/pdf/1804.11145#page=20). No step requires that the category pick out a unique chiral theory.

## How two chiral theories fit together

Fix the two chiral nets and an algebra $\Theta$ describing the local extension, including the products of its charged fields. Let $\mu_L$ and $\mu_R$ be the sums of squared sector dimensions in the two chiral theories. If the pair $(i,j)$ occurs $Z_{ij}$ times in the new vacuum, set $d=\sum_{ij} Z_{ij}d_i^L d_j^R$. The [two-interval index](../research/categorical-full.md) of the extension is
$$\mu_B=\frac{\mu_L\mu_R}{d^2}.$$
Index one means that everything commuting with the two exterior gaps is generated in the two intervals themselves. For equal chiral inputs the diagonal pairing has this property. The product vacuum alone usually does not.

A [weaker hypothesis](../research/rational-time-zero.md) suffices to initialise the state refinements. Finite index, with the specified translations and local properties, supplies a sector with a conjugate. Combining the two in one cell gives a copy of the vacuum. From that step on, both examples use the same refinements. This is an existence result. The algorithm for finding the vacuum isometry still uses index one.

For the [Haagerup example](../research/haagerup-extensions.md) the distinction between an extension and its ambient theory matters. Keep the two chiral subnets fixed and there are fourteen maximal extensions. Count only their multiplicity matrices and there are twelve. Forget how the subnets sit inside and there are three full nets under the stated continuum assumptions. The [finite test](../scripts/haagerup_extensions.py) checks the first two counts from the supplied data. Identifying the ambient nets requires the extension theory.

## Haagerup with one ray or two

[Arhancet's preprint, Theorem 3.1](https://hexagonmath.org/pdf/2611.00164v1#page=7), identifies twelve sectors of a chiral theory at $c=8$ with the Haagerup double. This is an external input, including computer-assisted results. The [chiral construction](../research/haagerup-annulus.md) takes a finite presentation of the theory as additional data. A [charged measurement](../research/haagerup-tops.md) distinguishes two representations with identical characters. Their intrinsic naming is a [separate computation](../research/haagerup-names.md).

To put both directions of motion on the ring there are two choices here. In the [product theory](../research/haagerup-tower.md) a right-moving $E_8$ vacuum contributes no new charges. The twelve sectors live at twelve different punctures. In the [diagonal theory](../research/haagerup-diagonal.md) each sector is paired with its conjugate on the other ray. All twelve pairs live in one neutral ring. [Local fields](../research/net-diagonal.md) connect them. A measurement distinguishes the vacuum spaces even at energy one. The first has six left currents and 248 right currents, the second has six in each direction.

Both constructions passed review conditional on their inputs. They use very sparse sizes and [pairs of pure particles](../research/central-blocks.md). Local matrix algebras approximate measurements on successively smaller arcs. A moving register [collects the active sites](../research/sparse-sweep.md) so an energy matrix on all of them can be imposed by terms on two neighbouring blocks. A [unital refinement](../research/net-carriers.md) carries each local observable to the same arc at the next size.

In the [first GNS construction](../research/net-gns.md), the CFT acts on the support of the heat measured at the current size. The GNS space also contains extra states. The heat operators carried through the observable maps converge to zero on the physical states. That leaves a question about physical time. Can we first put every finite Hamiltonian into the same representation and then evolve there?

The [second construction](../research/haagerup-vector.md) answers yes on the neutral ring, conditional on the chiral input. Each refinement carries **states as well as observables**. On the whole finite space, applying an observable and refining the resulting state gives exactly the same vector as refining first and applying the new observable. The translation period is longer. The [two heat limits](../research/net-vector-limit.md) now agree, and so do the [two time evolutions](../research/physical-time.md) on every physical state, uniformly over bounded times. A field can create a charged pair, let it evolve and bring it back, with no energy filter in between.

The [Fibonacci clock walkthrough](clock.html) builds the auxiliary Hamiltonian from the first two-block penalty to a moving mark and a collecting sweep. Try a wrong charge, then change the strength holding the clock together. The energy assigned to each charge is supplied in advance.

What if the ring is already occupied? In the [coherent probe construction](../research/coherent-loops.md), the left member of a pair stays at a mark. The right member passes each site and comes back to the mark. The amplitude for the pair to recombine depends on the charge through the hole and is the same on **every state** with that charge. Several passages can leave a clean record of the charge and restore the input vector.

For a [yes-or-no energy test](../research/occupied-selector.md) a single traversal suffices. Penalise just those returns that certify a forbidden charge. A [supplied local Hamiltonian](../research/occupied-programs.md) can act on the occupied sites at every clock position. If all one wants is to change the relative energy of each charge, [two ordinary path matrices](../research/charge-offsets.md) determine the price at the last tick. This avoids keeping an extra copy of the answer in each block. The price and the interaction are still inputs.

There is also a [construction without a clock](../research/static-limit.md). Each [link](../research/static-links.md) records the difference of the moves at its two ends. If all links return to zero, every vertex has made the same total move. Every return missing even one vertex acts by a scalar on the spins. The first contribution that can distinguish spin states uses all vertices once. Its coefficient can encode a given spin Hamiltonian. [Ordinary hopping](../research/static-chain.md) across large gaps between spins keeps the range logarithmic in the enlarged ring size. The [full heat comparison](../research/static-tower.md) includes every extra state. The spins stay in place, but the links still introduce high-energy excitations. The diagonal application still takes the continuum theory as input.

This does not make every microscopic measurement physical. It can send part of the state into the extra space. The reviewed result covers representatives which preserve the physical space in both directions. For an arbitrary fixed observable, average each measurement independently over a short time window. Its width can shrink as the inverse number of coarse cells. At fixed time resolution the [largest response](../research/haagerup-causality.md) over all local probes has the conformal speed. The energy cutoff must include the actual finite vacuum. In the cyclic construction that vacuum can have a slightly negative energy before the final scalar subtraction. With a [fixed seam](../research/haagerup-time.md), one can change puncture, evolve and return without a heat filter, conditional on the defect representations and exterior identifications. Given the finite chiral presentation, fusion data and the stated analytic guarantees, a [terminating search](../research/haagerup-effective.md) specifies each finite ring and its state map. There is no practical size bound.

To see why the time resolution matters, ask whether the auxiliary mark is in a chosen quarter of the cyclic ring. Ask the same question on the opposite quarter. The [vacuum commutator](../research/mark-response.md) can approach $i/4$ in a time tending to zero. A [different construction](../research/haagerup-time-products.md) fixes a starting block and records excursions into high energies. Between physical states it recovers the correlations of all fixed observables at distinct times. Applying a local unitary $V$ and measuring $X$ later involves $V^*X(t)V$. The two occurrences of the initial time allow an extra contribution, even when the commutator vanishes.

On a [ring with a register in each block](../research/haagerup-uniform-cone.md), we can test all local probes without averaging over time. A [sender](../research/haagerup-signals.md) obeys the limiting light cone if the input and output both have vanishing probability above a suitable growing energy cutoff. This includes ordinary local lifts in every interval. If we control only the input, a sender can write a bit that a distant receiver reads in a time tending to zero. A bound on the mean energy is much stronger. In this example a nontrivial pulse at bounded mean energy must touch the final clock block. The recovered net is translation covariant. The cost of preparing a state on the lattice still remembers the clock.

## One site at a time

For the [paired ring at every integer size](../research/every-site-spectrum.md), put $n=4a+s$ with $0\le s<4$. An energy $2\cos(2\pi a/n)$ per occupied site keeps the reference count at $2a$. This term vanishes at multiples of four. For the other three sizes a current corrects the phase when comparing rotations.

The [wavelet](../research/every-site-bank.md) analyses nearby sizes on a common grid, retains every slot, inserts one more and synthesises the next ring. Three steps add vacancies. The fourth can put a neutral pair in the new group. The [13-to-27 example](fine-graining.html#from-13-to-27-sites) illustrates this in the analysis basis. The maps compose exactly. The error on the two low-energy bands falls faster than any power of $1/N$ on a growing window. The angular support cost to all later sizes together is $O((\log N)^2/N)$ because the intermediate orbital circuits cancel.

## The negative cup family

[The general construction](construction.html) starts with an object $u$ and its dual, or a generating arrow between two sectors. Pair the two orientations into $Y=u\bar u$ and use the negative uniform sum of cup operators. If the first forward choice in the rooted fusion graph is at step $s$, the first extra observables occur on $\lceil s/2\rceil$ cells. Subtract the categorical trace projection onto the internal bonds. Every self-adjoint direction left over creates a vector orthogonal to the bond orbit with a [uniform lower bound](../research/construction.md) on its norm at fixed trace normalisation.

For half-$E_8$ this improves the threshold to seven cells and covers all eleven directions. For the three-state Potts chain it gives one direction on one cell. The [scope examples](../research/scope.md) explain why the same rule need not give critical dynamics.

There is a direct selection test even when the square of the loop value is not an integer. In the [open-strip expansion](../research/strip-loops.md), each loop separating the middle height from the pinned boundary applies one step of the Perron random walk on the fusion graph. At equal strengths and loop value at most two, the number of such loops grows in probability. For unequal strengths one of the two ways of cutting the strip retains a positive probability of meeting no loop at all.

For the resolved half-$E_8$ chain both colour classes have four vertices. [Loss of the boundary bias](../research/height-balance.md) at the midpoint in both orientations, together with [positivity across the cuts](../research/turned-strip.md), selects the uniform negative cup interaction. Its [conformal limit](../research/uniform-conformal.md) has central charge $144/145$ on each ray under the analytic inputs in the register. For the pure Haagerup particle the [two-direction face test](../research/turned-heat.md) leaves only negative cups, and the loop value exceeds two. Every such pair fails the two boundary tests. This excludes that combination of assumptions on the pure resolution.

The trivalent vertex gives a way to change the local rule. For the pure Haagerup particle $\rho$, join two $\rho$ strands into one $\rho$ and split it again. Let $P$ be the resulting projection on two strands and $J$ its quarter turn. Together with the identity and the cup $U$, these span the [whole self-adjoint bond space](../research/trivalent-faces.md). One closed diagram, the trace of $PJ$, is negative.

There is more freedom if we sum over the intermediate heights. For the energy $-\sum P$ a product of four amplitudes around a closed sequence of changes is negative. Changing the phase assigned to each height path cannot repair that product, even with an added cup term. With **both** orientations, the face

$$
I+U-\lambda(P+J),\qquad 0\le \lambda\le\frac{12}{5-\sqrt{13}+\sqrt{6(1+\sqrt{13})}},
$$

is unchanged by a quarter turn and has [nonnegative height weights](../research/positive-heights.md) in a single choice of signs. This gives a statistical model. We still need a mechanism forcing long-range correlations.

In this model a branching diagram gives no unique trajectory for a single particle. One [winding experiment](../research/trivalent-winding.md) draws a vertical circle at each site and joins each changed height to its two neighbours at the time of the change. The graph winds around space exactly when every adjacent pair has seen at least one change. A second experiment shifts every height label at the seam in time. Strictly inside the positive region, [both signals decay exponentially in the circumference](../research/winding-transfer.md) at every fixed positive duration. Each has its own decay rate. The first experiment allows a path to go backwards in time.

For a ring with $N$ sites, [covering the ring](../research/winding-cover.md) this way takes a time of order $\log N$. Require the path to [go forward in time](../research/forward-winding.md) and to wrap in space before the time interval ends. It now needs a time of order $N$. At fixed duration the negative logarithm of its probability grows like $\frac{N}{2}\log N$. The two time scales come from the same local rule.

There is a [charge measurement](../research/height-twist.md) behind the second experiment. Let $Z_0$ be the ordinary sum and $Z_1$ the sum with the shift. In the ordinary ensemble the probability of the central charge called $c_0$ is $2(1-Z_1/Z_0)/3$. This label is characterised by the two copies of the unit under forgetting the crossing. Sending a [prepared pair around the ring](../research/square-detector.md) is a separate experiment. There we choose how often to sample each sector.

A different choice is to put [one copy of every Haagerup label on the same site](../research/sum-vertex.md). The sum of the six labels is a strand followed by its dual. Cross two such sites using four elementary crossings. There is a spectral parameter for which the two orders of exchanging three sites agree. This gives a single four-valent Yang–Baxter vertex with [commuting rows in each puncture](../research/vertex-transfer.md). Its Hamiltonian mixes every allowed pair of labels within a fixed total charge.

[Fendley’s current](https://arxiv.org/pdf/2008.02292#page=13) asks for more. Let a trivalent endpoint emit a string on one leg of a vertex. There are four places to do this. The weighted sum of the two incoming placements must equal that of the two outgoing placements. A charge in the double tells us how to move the string past the other leg. Two proposed obstructions concern a string with nontrivial twist and the same endpoint on every edge. One treats [all invertible nonscalar bonds on the pure particle](../research/particle-current.md) and one treats [the six-label spectral vertex](../research/sum-current.md).

There is a useful warning in this example. At zero staggering the finer strand has loop value about $3.593$. On a square torus at equal edge weights the [random-cluster reference](../research/vertex-winding.md) gives a spatially winding cluster with probability between about $0.612$ and $0.953$, uniformly in size. A cluster can carry both cycles of a torus while **every interface around it is contractible**. A winding cluster by itself gives little information about a particle making the trip.

A proposed [large-square estimate](../research/square-interfaces.md) sharpens the distinction. On even squares the winding probability in the ordinary random-cluster model would tend to $Q/(1+Q)$, about $0.928$ here, while a winding interface would be exponentially rare. The [closed Haagerup paths](../research/cellular-charges.md) count six possible heights on one side of the transition and four on the other. With those weights the predicted winding probability is $4/(6+4)=2/5$.

A [second selection test](../research/charged-heat.md) asks whether the energy gap closes on both pinned strips. For a simple strand with the stated bond and connectivity hypotheses, this forces equal negative cups and loop value $1<d\le2$. The [gap on either strip and on the unit ring](../research/path-excitation.md) then lies between $c/N$ and $C/N$. We use [crossings in both directions](../research/critical-rectangles.md). An [external result](../research/crossing-source.md) supplies them below two, including for half-$E_8$. [A second argument](../research/endpoint-crossings.md) covers two, using the surrounding circuits in the cited isoradial estimates. This is a threshold for this interaction. The loop interfaces enclose clusters with weight $Q=d^2$. Above four the probability of reaching a large distance with free boundary at the balanced point decays exponentially. On the [pinned strips](../research/path-gap.md) that gives a gap bounded away from zero.

What survives on the ring? [Closing imaginary time](../research/heat-gluing.md) turns the picture into a torus. For the positive cup ensemble with buffered crossings, take a circumference $N$ and an imaginary time $T$. When both are large, [a spatial circuit](../research/winding-scale.md) is exponentially unlikely in $N/T$ on a short cylinder with periodic time. Its absence is exponentially unlikely in $T/N$ on a long one. The same estimates hold for simultaneous circuits of both colours. Draw each cluster with the [whole cell](../research/torus-words.md) as its label. A cluster inside a disk gives the same factor in every puncture. Clusters winding around space single out the vacuum at low temperature. Those winding around time tell us how much heat each charge carries at high temperature.

Use the same zero of energy for every charge. Weight each state of scaled energy $E$ by $e^{-\tau E}$ and add the weights in puncture $z$ to get $Z_z(\tau)$. In [every subsequential heat limit](../research/charged-heat.md), the ratio $Z_z(\tau)/Z_1(\tau)$ tends to the quantum dimension $d_z$ as $\tau$ decreases to zero. The order matters. First take the size limit at fixed $\tau>0$. With a nontrivial centre, [infinitely many states](../research/heat-rank.md) survive in each charge. The tubes act faithfully below a common finite cutoff on the sum of seams. They preserve the charge in the hole.

Can an operation in a proper arc change that charge? To test this, try to tell the charges apart by measuring everything outside the arc. At high temperature even the best such measurement has [exponentially little information](../research/arc-heat.md) in the sense that the largest difference of probabilities is exponentially small. The proof [reads the torus sideways](../research/turned-ring.md), placing the measurement in one strip and leaving the other free.

That overlap gives a [bounded operation inside the arc](../research/arc-fields.md) with a nonzero transition from the unit sector to the chosen charge at finite energy. A short time average inside a slightly larger arc preserves products and adjoints on the physical states. The incoming state might be excited. The [local neutral algebra](../research/arc-nontrivial.md) on the unit sector is already nonscalar on every open arc when the centre is nontrivial.

Can a measurement here affect one over there? For the uniform cups the [answer at positive temperature](../research/arc-response.md) is yes. Choose any two separated open arcs. A suitable measurement and a displaced copy have zero commutator at sufficiently short times and a nonzero average commutator at some later time. The proof uses a [continuous way of moving the measurement](../research/spatial-lift.md) around the circle. On the chosen subsequence, [rounding the position](../research/local-angles.md) to nearby cells gives the same motion of neutral observables, and a full turn returns them to their original position and action.

Why must anything move? If a local yes-or-no measurement were frozen, its distant copy would be the very same projection. At high temperature [distant measurements are almost independent](../research/arc-clustering.md). Two identical answers can be almost independent only if one answer is almost certain. If every measurement in the arc were frozen, almost the whole thermal weight would lie in a subspace on which the arc sees a single state. [Exchanging two charge-changing operations](../research/endpoint-exchange.md) rules this out.

What if we start with the ground state itself? [A signal still gets through](../research/vacuum-motion.md). The key comparison keeps the measurement on exactly the same cells and changes the length of the ring elsewhere. If the cells occupy less than half of the starting ring, this [identifies their local algebras](../research/local-resizing.md) in the unit sector on common subsequences. On the [comparison ring](../research/arc-faithfulness.md) the cells can occupy any fixed fraction below one.

To see the idea, suppose that nothing in an arc could excite the ground state. Collect the states on which the arc acts by the same numbers. Shorten the rest of the ring until the arc covers more than half of it. By moving the arc one could then hide the difference between two such states from each half separately. This is impossible even for two orthogonal pure states if their superpositions also have to be hidden. So at most one state remains in that part of the shorter ring.

[Reading the trace in space](../research/varying-ring.md) lets us follow the resulting single energy back to longer rings. Its contribution would have to approach a constant exponentially fast with circumference. But the [ground energy](../research/cup-pressure.md) differs from its bulk term by at least a constant times the inverse circumference. These two rates contradict each other. This gives a neutral excitation in every arc.

How much can we reach from the ground state? Start with all states obtained using neutral operations in arcs around the circle, and include limits of those states. [One arbitrarily short open arc already generates this whole space](../research/arc-cyclicity.md). In that representation, an operation in a proper arc that sends the ground vector to zero must itself be zero. These are the cyclic and separating properties of the vacuum. There can be [only finitely many separate components](../research/neutral-centre.md). If there is a second one, shortening the ring forces a second energy down to the bulk level or below, up to an arbitrarily small error in scaled units. The gap above the ground alone leaves this possible because the ground itself lies below the bulk. We can settle this question below loop value two by comparing measurements at two temperatures.

A [test for reaching a charged state](../research/charge-support.md) now uses the same components. The measurement that selects the vacuum component can be made in any arc, even one far from the charge we intend to create. So a local charge change cannot move us out of that component. Conversely, every charged vector that passes this test can be approximated from the vacuum by a charge change in any chosen arc. On the part that passes the test, [a charge change can even be unitary](../research/charge-unitaries.md) while leaving all measurements outside the arc unchanged. This describes the action on the surviving states. The operators on a finite lattice need not be unitary.

What if the state already has a charge? [The same operation still works](../research/charged-spectators.md). The outgoing state has one part for each allowed way of combining the two charges. Could some parts be missing? Start with a charge and its opposite. Only the vacuum channel has a state at zero energy. The projection measuring which outputs are reached cannot change with time and has positive overlap with that state. It must keep the entire vacuum line. [A sum of positive errors](../research/charged-fusion.md) then vanishes, forcing every allowed channel to be filled on the vacuum component.

Do different labels still describe different charges? [Yes, for those that occur on the vacuum component](../research/charged-simplicity.md). A local way of hiding a charge from every measurement in a larger interval would also hide its opposite. Their time evolutions would give opposite changes of energy starting at the ground. Both charged energies must be strictly positive, which is impossible.

To compare two orders of adding charges, move the first operation to the right of the second, interchange them and move back. [The resulting exchange](../research/charged-braiding.md) is the original categorical crossing when an operation is labelled by the dual of the puncture it creates. This recovers the category generated by these charges on a circle cut at one point. Even if we allow any bounded map that intertwines all measurements away from the missing point, [the list of maps stays the same](../research/line-arrows.md). There could be further sectors.

Could the charges we can make from the vacuum all have integer dimensions? Imagine measuring the same component in several separated places. Once is enough, since each measurement asks exactly the same question. Read the diagram sideways. [Repeating the measurement now counts how many states contribute at each energy](../research/turned-components.md). These counts are whole numbers.

Now send a test charge all the way around each charge we can make. If the trip has no effect in every case, the counts in the test sector are the vacuum counts multiplied by the dimension of the test charge. This forces that dimension to be rational and hence an integer. [The resulting dimension formula](../research/present-dimensions.md) shows that we can make a charge of noninteger dimension whenever the input has one. If the double has no nontrivial collection of integer-dimensional charges closed under fusion, taking parts and taking opposites, we can make every charge.

For half-$E_8$ this gives **all eighteen labels** of the double. For Fibonacci it gives **all four**. The [test on the input](../research/all-vacuum-labels.md) uses the graph of the two steps making up a cell. In the nonintegral case with $1<d<2$ and no nontrivial invertible particles, a simple particle of integer dimension must sit at a leaf. The graph has at most three leaves. The fusion rules then leave only the unit with integer dimension, and the same holds in the double.

What does a full turn do to a charged state? Prepare the same state to high accuracy in either of two disjoint arcs. Add a few cells in one gap between them, then try the other gap. The two comparisons move one preparation relative to the other. They show that a shift by a vanishing fraction of the circumference has vanishing effect on that state. So the phase [after a full turn](../research/charged-angles.md) is exactly the twist we started with.

On rings whose lengths have ratio tending to one we can [identify the states](../research/matched-rings.md) by using the same preparations. What happens if we double the circumference outside the chosen arc? Identical cells still identify the two local algebras. Even the [charge operations and their individual fusion channels](../research/charged-charts.md) match within one short interval. But a shift by the same number of cells now sweeps half the angle. If the ground states agreed even on a small subinterval, cyclicity would make this comparison work for all rotations. One full turn on the small ring would then act like half a turn on the large one. [That is impossible](../research/standard-arcs.md). A refinement preserving the vacuum has to change what happens inside the arc.

Under the two ground-state tests below, we can make that change for a pair of ring sequences with a common time unit and a finite positive limiting length ratio. [The stress operators remember the relative ground subtraction](../research/stress-charts.md). A [smooth local stretching](../research/conformal-refinement.md) of the target arc brings the angles back into agreement and gives a unitary comparison preserving the vacuum and the local charge operations. At an irrational ratio the [stress rotations agree with the microscopic ones](../research/stress-rotation.md), including the phase of a full turn. These comparisons use a joint extraction.

For $1<d<2$ **the vacuum reaches every surviving state** when we allow the corresponding charge change. To see why, imagine a measurement that detects a second component. It would always give zero in the vacuum and sometimes give one in a thermal state. We could perform that same measurement in an arbitrarily short arc.

First restrict to the [planar diagrams](../research/common-disk.md). Their lattice states can be studied using heights on a path graph. Compare two samples of heights. A circuit of lowest height blocks a difference of one sign from reaching the inside. A circuit of highest height blocks the other sign. As the observation region shrinks relative to the ring, the chance of finding [both circuits around it](../research/height-shielding.md) approaches one. Taking square roots of conditional row probabilities lets us [compare quantum measurements](../research/height-vacuum.md), including ones that change the heights. On short arcs the thermal and vacuum expectations have to agree up to a vanishing error. That rules out our proposed detector.

For the original category a [positive comparison with diagrams](../research/vacuum-exhaustion.md) bounds every positive measurement by a diagram measurement times a constant independent of the arc size. The two measurements agree on the vacuum. This rules out a second component in the original theory too. The argument covers each of the prescribed charges. Whether there are other sectors, and whether the dynamics are conformal, are separate questions.

The heights also give us a way to set the clock. [Passing one row through another](../research/path-transfer.md) lets us read the energy and the conserved flow of energy from a single family of matrices. [Bounds on the whole family](../research/transfer-strip.md) and [one bulk value](../research/transfer-bulk.md) pin down the flow on bounded energy levels. If $d=2\cos\gamma$ on this path, use the time unit $\gamma/(\pi^2\sin\gamma)$. The [conserved flow then measures rotation](../research/transfer-angles.md), with the sign set by which way we shift the heights. A further argument is needed to show that energy travels in waves.

There is a positive control for the width question. At $d=\sqrt2$, the [Ising ring with total charge one](../research/ising-ring.md) is exactly the even Majorana chain with an antiperiodic seam. A [real wavelet](../research/ising-wavelet.md) inserts the new cups and applies two layers of gates on $O((\log N)^2)$ strands. For a doubling the squared overlap with the fine vacuum tends to one faster than any inverse power. The [whole even antiperiodic tower](../research/ising-limit.md) survives at positive heat time, with two Majorana branches. This leaves out the periodic spin sector. The proof uses the Clifford relations of Ising. A sufficient width for Fibonacci remains open.

## Possible sources of dynamics

- A [strange correlator](https://arxiv.org/abs/1801.05959) contracts a string-net ground state with a product state. Which local choice encodes the geometry of a critical Euclidean path integral?
- [Brehm and Runkel](https://arxiv.org/abs/2410.19938) start from a CFT and derive lattice weights. Can the sewing rules for their cells come from categorical data alone?
- [Fendley](https://arxiv.org/abs/2008.02292) constrains weights by a conserved current. Could discrete holomorphicity constrain a lattice stress tensor?
- Where interfaces carry a probability law, do a domain Markov property and martingale observables identify an [SLE limit](https://arxiv.org/abs/1312.0533)?

## What survives the stress test

For the five-tap energy, [local conservation](../research/filter.md) fixes current modes $P_k$ and flux modes $R_k$. Scale each sum by $N/(2\pi)$ on a ring of $N$ cells and put
$$\gamma_N(k)=-i\frac{N}{2\pi}(e^{2\pi i k/N}-1).$$
Then the two identities
$$[H,E_k]=\gamma_N(k)P_k,$$
$$[H,P_k]=\overline{\gamma_N(k)}R_k$$
hold exactly. For fixed $k\ne0$, $\gamma_N(k)\to k$. The energy wave equation therefore asks whether $R_k-E_k$ tends to zero in matrix elements on the same lifts, once the energy matrix elements converge.

The [five-tap criterion](../research/five-tap.md) proves that the wave equation in this form is equivalent to the corresponding equation before grouping the edges. The positive strip estimates transfer with a fixed adjustment to the energy offsets.

Both vacuum targets reduce to [three local expectations](../research/local-tests.md). For the two negative cup chains above, [R21](../research/flux-obstruction.md) rules out the first target for the unprojected linear bond modes. It also rules out the second commutator bound on the true vacuum. The exact conservation law still holds. An energy projection between operators or a changed local density would need its own product and locality estimates.

A [local time average](../research/time-filter.md) keeps the Hamiltonian sum exact and suppresses the high-energy term that caused the obstruction. The remaining test concerns states at intermediate energies. A [growing-range criterion](../research/growing-range.md) recovers the Virasoro brackets if the mode limits, Möbius relations, energy and local domain assumptions can be proved independently.

The [weak locality argument](../research/weak-locality.md) uses complementary lattice observables with a total vacuum orbit in place of assumed local affiliation. On the energy eigenvector span, [formal locality](../research/local-mode-bounds.md) supplies the necessary product bounds. That criterion asks for single-mode estimates and the Möbius brackets.

## Two tests on the ground state

For the uniform negative cups there is now a shorter route. Take a boundary bond and half of each neighbouring internal bond, with an overall minus sign. Let $E_m$ be the Fourier sum of this local energy times $\lambda N$, with the ground energy subtracted in mode zero. Its sum at zero is the rescaled Hamiltonian $H$. Here $\lambda$ sets the time unit. [Reflection in space](../research/cup-mode-bound.md) bounds the full vector $E_m\xi$ on every fixed energy window, uniformly as the number of cells grows. A small tail can still carry a nonzero energy moment, as in R21.

The [two tests](../research/cup-wave.md) use the finite ground vector $\Omega$. Fix one positive time $t$ and one common $\lambda>0$.

1. For each fixed $m\ne0$, does $\|(e^{-tH}-e^{-t|m|})E_m\Omega\|$ tend to zero? This asks whether the excitation has the single energy $|m|$ in the limit.
2. Do $\|E_1\Omega\|$ and $\|E_{-1}\Omega\|$ tend to zero?

The energy commutator is one current already on the lattice. Combining it with the wave law fixes the nonzero modes of the brackets. The second test fixes the vacuum normalisation. If both tests pass, [the interval algebras themselves form a conformal net](../research/cup-conformal.md) on the space generated from the vacuum. Its time is the rescaled lattice time, and all charges present on that component carry covariant representations. Both estimates remain open.

There is an equivalent test [using only the first two harmonics](../research/two-harmonics.md). Set the time unit to one. Perturb the energy by a cosine of frequency $m$ and call the negative second derivative of the ground energy $K_m$. Write $V$ for the squared norm of the second energy harmonic on the ground state, averaged over the two signs. Write $a$ for the coefficient of $m^2$ in the limiting first energy moment. [The current identity](../research/current-moments.md) recovers it from two finite double commutators even if the coefficient of $m^4$ loses weight at high energy. Take limits on the same extraction throughout.

$$
K_1=0,\qquad V^2\ge -12aK_2.
$$

These conditions would fix $\lambda=\sqrt{K_2/(-3a)}$ and the central charge on each ray, $c=2\lambda^2 V$. The inequality tests whether all of the second harmonic has one energy. Under the first condition, Cauchy–Schwarz gives the reverse inequality. Equality means there is no spread in the energy of the second excitation.

Why do these two frequencies suffice? The [energy and current bracket](../research/current-bracket.md) at nonzero total frequency depends [linearly up to a constant](../research/scalar-cubic.md) on the first of its two indices. At total frequency two, knowing two values gives the third. This determines the mean energy in a weighted distribution for the third harmonic. A bound on its second moment leaves zero variance. [Reflection in space and concavity](../research/three-harmonics.md) then control all higher frequencies. The tests use only the loop value $d$ and the ring length, so different categorical inputs with the same $d$ share this part of the problem.

For $1<d<2$ we can go [one step further](../research/first-harmonic.md). Rotation tells us how the conserved current acts on a vacuum excitation. At total frequency two this gives one value of the linear expression. If the first harmonic vanishes we know a second value, so the second harmonic must have energy two. This reduces the problem to $K_1=0$. The argument below proves it by comparing the line and the circle.

There is an exact value behind this test. Write $d=2\cos(\pi/(h+1))$ and $c_h=1-6/(h(h+1))$. The [ground equations](../research/ground-equations.md) determine the [finite-size correction](../research/cup-casimir.md) to the largest eigenvalue of the sum of cups. After subtracting the bulk term and scaling by $\lambda_0N$, it approaches $c_h/12$.

Now change the transfer parameters on [two distant blocks](../research/separated-shifts.md). The mixed derivative removes all local contact terms. It fixes the first energy moment of the limiting excitation at frequency $m$ to be

$$
B m^4-\frac{c_h}{12}m^2,\qquad B\ge\frac{c_h}{12}.
$$

At $m=1$ the two terms cancel exactly when the first harmonic vanishes. Energy can escape to arbitrarily high frequencies as the lattice gets finer. That is why the order of taking the limit and measuring the moment matters.

There is also a direct check on the speed. Work first with the chain whose local operations are made from the cups alone. A [transfer row](../research/causal-row.md) moves an operation mostly to the right. The reflected row does the opposite. To keep the better boundary from each estimate, [place the two arcs on one longer ring](../research/overlapping-arcs.md). In physical units [each edge moves by at most one radian per unit time](../research/cup-light-cone.md), and a momentum $k$ costs energy at least its absolute value. A slower massive excitation would still satisfy both bounds.

To look for such excitations, [observe more and more cells](../research/plane-energy.md) while the fraction of the ring they occupy tends to zero. This gives a line. The [same two speed bounds](../research/plane-cone.md) hold there. Together with bounds on the energy fluctuations, they give a [single distribution of squared masses](../research/plane-masses.md). At each momentum $p$ a squared mass $v$ contributes at energy $\sqrt{p^2+v}$. Changing the observation scale by a factor $a$ replaces $v$ by $a^2v$. At one extreme all the mass moves to zero. At the other, only the part already at zero remains visible. Comparing the two weights tests whether any positive mass was present.

How could we measure those weights on a circle? First, [the distant boundary cannot hide a local signal](../research/distant-vacuum.md). A positive local measurement that tends to zero on the long ring also tends to zero on the shorter one, provided its support fits strictly inside half the shorter ring. Apply this to a [bounded test for failure of the wave equation](../research/plane-wave.md). Each purely light limit gives the wave law on the corresponding shorter rings.

The last possible ambiguity on those rings is a shift in the lowest Virasoro weight. A positive shift would force a larger central charge. The [descendant count](../research/virasoro-growth.md) would then exceed the total number of states the lattice permits at high temperature. This comparison uses $c_h<1$. It is a second reason why the endpoint at two needs its own analysis.

Here is how to [compare the two weights](../research/plane-weight.md). Choose a smooth bump and measure the local energy under it. The square of that reading would give exactly the variance after centring, but it can be very large. First cap the square at a fixed value. The comparison of local height distributions applies to this bounded measurement. A uniform bound on the third absolute moment then lets us remove the cap. On each family of shorter rings the descendant count fixes the same variance. Consequently the two weights agree, and no positive mass is left in the energy measurement.

This gives the wave law back at the original sizes. The first harmonic vanishes and the second one fixes the central charge. For [every resolved input in this range](../research/uniform-conformal.md), under the cited crossing, transfer and representation theory estimates, a joint subsequence gives a conformal net with its physical Hamiltonian and all the original local observables. The four Fibonacci charges live at $c=7/10$ per ray. The eighteen half-$E_8$ charges live at $c=144/145$ per ray. The argument uses the particular resolution $Y=u\bar u$. Identifying a supplied modular category with the centre of the category generated by $Y$ is an extra step.

Could the limit have more charges than we put into the lattice? Compare the [thermal traces on two rings](../research/virasoro-content.md), one twice as long as the other. The bulk terms cancel. After removing the leading high-temperature exponential, the coefficient in sector $z$ is $d_z/\mathcal{D}$, where $\mathcal{D}$ is the sum of the squared dimensions of the input particles.

This determines the [two-interval index](../research/time-zero-index.md), a number that counts how much larger the algebra commuting with the exterior can be than the algebra generated by two separate intervals. Here it equals $\mathcal{D}^2$. The charges already constructed have squared dimensions summing to exactly that much. By the [complete rationality argument](../research/all-cup-sectors.md) there are no other irreducible charges localisable in bounded regions of the physical theory. The chiral theories on the two light rays have separate lists of sectors.

## Lines, endpoints and boundaries

The [Fibonacci symmetry line](../research/golden-lines.md) acts on the full ring of closed paths. Its matrix elements are products of local recoupling coefficients. The winding operator satisfies $D^2=1+D$. It has eigenvalues $\varphi$ and $-1/\varphi$, where $\varphi=(1+\sqrt5)/2$. In the neutral disk copy only the first is visible. A bond word applied to the vacuum stays in that copy.

The [finite calculation](../research/golden-lines.md#3-cutting-the-line) keeps an extra line at a marked gap, moves it by local changes of fusion basis and absorbs it at another gap. Only the end bonds detect the open string through a commutator. The [small-ring diagnostic](../scripts/golden_strings.py) finds nonzero weight outside the disk and tests transport of both ends through the wavelet. Whether the extra weight survives at finite rescaled energy is open.

A [change of basis on the seam](../research/tube-paths.md) splits a closed path space into central punctures with explicit multiplicities. In Fibonacci the [tube algebra](../research/tube-product.md) has dimension seven. A free endpoint changing the seam kills the neutral disk, whereas a junction fixed at a gap can send a vector out of it. In the one-species cluster chain, [putting in a puncture](../research/cluster-punctures.md) while keeping the penalty unchanged gives copies of the neutral bands or removes the whole sector. This explains why a change to the interaction near a defect may matter.

Module categories let us ask where a line can end. In the regular Fibonacci module a $\tau$ line takes a unit boundary to a $\tau$ boundary. At a $\tau$ boundary it can end in either channel. With the bond at the cut deleted, the [strip spectrum](../research/strip-junctions.md) for two $\tau$ boundaries splits into the spectra for $(1,1)$ and $(1,\tau)$. The strip wavelet preserves the junctions if gates using the deleted bond are omitted. Convergence of the boundary dynamics remains open. The resulting boundary fields are a separate question from the spin structures of paired hopping.

## What an annulus can test

A central puncture gives an exact [annulus on the lattice](annulus.html). A rotation with $U^N=\theta_z$ commutes with the heat semigroup of any Hamiltonian built from translates of one bond. A twist fixes spin modulo one. Three widths test whether prepared vectors have energy near prescribed weights. Two widths test only whether low-energy weight survives, the check still missing for the first extra observable of the negative cup chain.

For paired hopping a [fixed two-site observable](../research/dimer-probe.md) gives an explicit answer. Its [heated vacuum vector](../research/dimer-annulus.md) retains two primaries with $h=\bar h=1/8$ and their translation descendants. The full angular two-point law follows from the same calculation.
