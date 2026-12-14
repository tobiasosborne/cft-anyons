# From anyons to conformal fields

*Research programme, 14 December 2026*

How much information about anyons suffices to construct a conformal field theory? We seek one analytic prescription that assigns local lattice models to *each* admissible category, with admissibility stated on the input, and a proof that their operator-algebraic scaling limit is a rigorous CFT in $1+1$ dimensions.

By *canonical* we mean a particularly simple ultraviolet realisation, one whose ingredients earn their place in the proof. Unique recovery can fail. The Leech lattice and moonshine chiral algebras share $c=24$ and a trivial representation category, yet they are inequivalent ([Möller and Rayhaun](https://arxiv.org/pdf/2408.07117#page=37), after Theorem 4.8). Our [research register](../research/README.md) records the hypotheses and reviews of the results below.

## A running example

Take [half-$E_8$](../research/half-e8.md), the standard unitary even part. Number the graph as a chain from 0 to 6 with vertex 7 attached to 4. The even vertices $0,2,4,6$ give four simple charges $1,x,y,t$. A cell contains one copy of each, with the unit as the empty cell. This minimises the Frobenius–Perron dimension among sites containing every simple. Two cells already show why the vacuum needs care.
$$X=1\oplus x\oplus y\oplus t$$
$$X\otimes X=4\cdot1+9x+14y+6t.$$
Only one of the four channels with trivial total charge is empty. The others contain pairs $x\otimes x$, $y\otimes y$ and $t\otimes t$.

## What we have gained

Split a cell of length $\ell$ into children. Give the child of length $s$ amplitude $\sqrt{s/\ell}$ to carry the parent's anyon. The empty cell stays empty. Probabilities add and the amplitudes multiply correctly through any sequence of subdivisions. A particle in a cell is now just its normalised indicator function.

For a word $a=(a_1,\dots,a_p)$ of occupied labels, let $V_z(a)$ be the space of ways they fuse to $z$. The ordered positions form the region $\Delta_p$ given by $x_1<\cdots<x_p$ in the interval. The [kinematical Hilbert limit](../research/fock.md) is
$$\mathcal{H}_z=\bigoplus_{p\ge0}\ \bigoplus_{a}L^2(\Delta_p)\otimes V_z(a).$$
Indeed, the products of indicators on distinct cells span a dense subspace as the mesh shrinks. The collision diagonals have measure zero.

Observables pose a different problem. Conjugating by the refinement isometry sends the identity to a projection onto its range. Instead, keep the complementary degrees of freedom. On a fixed binary hierarchy a [Haar rotation](../research/wavelets.md) separates the retained and detail channels, and a braid gathers the detail strands. For the resulting unitary $U$, the map $\alpha(T)=U^*(T\otimes1)U$ is unital and local.

Half-$E_8$ has no braiding. We can still move a detail strand past a block by lifting the site to the quantum double. A [two-cell argument](../research/central-vacuum.md) forces the empty inclusion to be central for the prescribed insertion. The [branching table](../research/half-e8-lifts.md) gives ten possible lifts up to isomorphism. Just one has only two summands, $1\oplus(12,1)$. It lets us keep the original four labels.

Why allow the details to carry charge? If every interval kept its charge projection exactly, that projection would commute with both the interior and exterior observables. Under [the patch hypotheses](../research/intervals.md) it survives in every global representation. This obstructs a jointly irreducible pair. Letting charges mix removes this particular obstruction.

## The four-tap wavelet

Daubechies' four-tap filter $h$ is smoother than Haar and comes from two staggered layers of rotations, at angles $\pi/12$ and $-\pi/6$.

**Lemma.** *Let a gate rotate a lone anyon between two adjacent cells and act as the identity otherwise. A product of such gates acts on $p$ anyons as $\Lambda^p w$ on positions tensored with the identity on the ordered fusion space, where $w$ is the product of the one-particle rotations.*

*Proof.* Take one gate. With both cells empty nothing moves. One anyon hops into the neighbouring empty cell without passing another, so labels and fusion vector stay fixed and the amplitudes are those of the rotation. With both occupied the two particles are adjacent in the wedge, and $\Lambda^2R_\theta$ multiplies $e_k\wedge e_{k+1}$ by $\det R_\theta=1$. That is exactly the identity the gate applies. □

The determinant acts on positions. Braiding acts on fusion spaces. In the [interactive plate](wavelets.html), two particles start at coarse sites 0 and 1. Their amplitude at fine sites 1 and 2 is $3/16-(-1/16)=1/4$. Insert the [full turn from the quantum double](../research/half-e8-channel.md) and each of the three occupied vacuum channels acquires the same phase $e^{2\pi i/5}$ in our orientation. The [four-tap construction](../research/four-tap.md) gives the same ordered Hilbert limit as Haar. The [general lift](../research/lift.md) works for any finite-range unitary bank on the line, with the scalar approximation property required for the continuum identification.

Even the gate on a doubly occupied pair can be replaced by an arbitrary unitary in the shifted layer. Once all gaps are at least three sites the particles never meet again under refinement. At each step the probability that a given gap remains at most two sites contracts by a factor at most $15/16$. The [common subspace](../research/collisions.md) on which the gates agree is therefore dense in the limit. Energy rescaling can still magnify rare collisions.

## The limit we want

Each mesh $n$ should carry local observables $\mathcal{A}_n$, a vacuum, a local Hamiltonian and Koo–Saleur approximants to the Virasoro generators, joined by coherent embeddings $\alpha_{m,n}\colon\mathcal{A}_n\to\mathcal{A}_m$.

<!-- plate -->

Plate. **Observables** refine from coarse to fine along $\alpha_{m,n}$, and **states** pull back from fine to coarse by composing with it.

For $A\in\mathcal{A}_n$ and lattice vacua $\omega_m$ the first analytic task is to prove that
$$\omega_n^{\infty}(A)=\lim_{m\to\infty}\omega_m\big(\alpha_{m,n}(A)\big)$$
exists. Coherence then gives $\omega_n^{\infty}=\omega_m^{\infty}\circ\alpha_{m,n}$. These compatible states define one state on the inductive limit. Its GNS representation is where the dynamics must converge.

This distinction matters even for half-$E_8$. In the empty Fock representation each bounded interval carries [four type I blocks](../research/local-net.md), one for each charge. Changing the density matrix in that representation still gives a type I local GNS algebra. A nontrivial irreducible chiral conformal net has type III interval factors. Reaching that target requires a different scaling state.

Even exact consistency can be misleading. A [uniform weight per occupied site](../research/vacuum.md) is exactly compatible with refinement, yet factorises on separated patches. Conversely, local cyclicity forces the [compatible restrictions](../research/rank.md) to have exponentially growing rank under the full-stage hypotheses. This says nothing about entropy density. Pure lattice ground states can still give mixed restrictions after refinement.

## From unbounded products to bounded estimates

Convergence of individual modes can miss a term in the commutator. We have two sufficient tests. One bounds ordered [differences of short Euclidean strips](../research/strips.md), uniformly in the mesh. The other controls [iterated commutators](../research/energy.md) relative to the lattice energy and uses states smoothed by Euclidean evolution. Both require compatible limits of the strips. Neither estimate follows from the wavelet transform.

[Morinelli et al.](https://arxiv.org/abs/2010.11121) construct a scalar scaling limit with wavelets. For free fermions [Osborne and Stottmeister](https://arxiv.org/abs/2107.13834) prove strong convergence of Koo–Saleur approximants on a common core using a momentum cutoff in Theorem 4.11.

## Why a cubic survives

If each lattice mode is the Fourier sum of one fixed short-range density of norm at most $CN$, a fourth difference in the mode number suppresses the commutator by a factor of order $1/N$. The [short proof](cubic.html) shows how the Möbius Ward identities against every mode, convergence on a common invariant domain and irreducibility of local observables then force the Virasoro relations. An [alternative proof](../research/transport.md) uses positive energy, exact chiral transport, the first-mode normalisation and locality across scales.

This gives a practical obstruction. A two-cell chiral density cannot have the normalised vacuum commutators at modes one and two with nonzero central charge. A nearest-neighbour Hamiltonian can still work because its energy current occupies three cells. For the [known realisation of the double](../research/half-e8-channel.md) with $c=8$, there is a specific four-site expectation to test.

For half-$E_8$, a first candidate fails for a particularly simple reason. Let every bond penalise only its vacuum fusion channel. Colour the path so that labels two steps apart differ. Such a path exists on every ring of at least three cells, and a vacuum channel cannot connect different endpoint labels. The energy is zero. Positivity now forces [every ground vector](../research/vacuum-bond.md) to be killed by every bond, hence also by the current. A [second test](../research/bond-rank.md) excludes some low-rank penalties even when all four channels participate.

## Possible sources of dynamics

- A [strange correlator](https://arxiv.org/abs/1801.05959) contracts a string-net ground state with a product state. Which local choice encodes the geometry of a critical Euclidean path integral?
- [Brehm and Runkel](https://arxiv.org/abs/2410.19938) start from a CFT and derive lattice weights. Can the sewing rules for their cells come from categorical data alone?
- [Fendley](https://arxiv.org/abs/2008.02292) constrains weights by a conserved current. Could discrete holomorphicity constrain a lattice stress tensor?
- Where interfaces carry a probability law, do a domain Markov property and martingale observables identify an [SLE limit](https://arxiv.org/abs/1312.0533)?

## The next calculation

Start with a bounded two-cell energy $h_j$ on a ring of $N$ cells. Its current $q_j=i[h_j,h_{j+1}]$ is fixed. Give both Fourier sums the same factor $N/(2\pi)$ and call them $E_k$ and $P_k$. With $H=E_0$ and positive Fourier phase, nearest-neighbour locality gives the [exact continuity identity](../research/bridge.md)
$$[H,E_k]=\gamma_N(k)P_k,$$
$$\gamma_N(k)=-i\frac{N}{2\pi}(e^{2\pi i k/N}-1).$$
For each fixed $k$ this coefficient tends to $k$. The missing equation goes the other way. Does the energy propagate at unit speed after a single choice of time scale? In matrix elements on the same lifted vectors we need
$$[H,[H,E_k]]-k^2E_k\longrightarrow0.$$

The [two-bound criterion](../research/two-bounds.md) spells out the other hypotheses. They include convergence of positive strip profiles, energy bounds through two commutators, conservation of the total current in the limit, first-mode normalisation and locality of the limiting averages. Together these would give both Virasoro actions, [positive chiral energies](../research/chiral-energy.md) and a [projective action](../research/integration.md) on the universal covers of the two circle diffeomorphism groups.

The task is to derive those estimates and the physical vacuum from a simple local rule, and to recover the intended sectors. A representation of the stress tensor alone cannot identify the theory.
