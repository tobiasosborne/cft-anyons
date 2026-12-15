# A hopping chain that reads its fusion state

*Reading note, 15 December 2026*

A particle can hop into a vacancy without disturbing the way it fuses with the other particles. That makes hopping easy to solve and leaves far too many states at low energy. We add a positive local term that tests for a neutral pair. For half-$E_8$ the test looks at just three consecutive sites. It leaves two exactly solvable bands. On the ring with trivial total charge the finite-energy limit is a local conformal net with central charge one in each chirality.

Start with a unitary fusion category and a simple self-dual object $B$ of quantum dimension $d>1$. Use $Y=1\oplus B$ and the neutral space $\operatorname{Hom}(1,Y^{\otimes n})$, with $4\mid n$. For half-$E_8$, take $B=x$, so $d=1+2\cos(\pi/15)>\sqrt2$. The [overview](overview.html) gives the programme and [Fine-graining an anyon chain](fine-graining.html) explains how positional modes and fusion vectors enter the refinement.

## Why hopping needs a penalty

With $p$ particles the space is $\Lambda^pℂ^n\otimes M_p$, where $M_p=\operatorname{Hom}(1,B^{\otimes p})$. Away from the cut a hop acts only on the occupied positions. Across the cut it cyclically bends the fusion word. If the right bend $C$ has eigenvalue $\lambda$, the orbital boundary condition has sign or phase $\gamma=(-1)^{p-1}\lambda$. Within each such block the hopping is the free dispersion $-2\cos k$ acting identically on every fusion vector in the block.

At half filling the antiperiodic sea minimises the hopping energy, with the entire $C=1$ fusion space as its multiplicity. For half-$E_8$ the exact counts on eight and sixteen sites are $2$ and $25$. These numbers follow by averaging the powers of $C$. The trace sums for $p=4$ and $p=8$ are $3+2+3$ and $167+4+6+23$, respectively. As the size grows, even a fixed nonzero spin can occur with exponentially many states whose rescaled energy falls to zero. This prevents convergence of the full heat operator in norm to a compact operator. [Spin and degeneracy](../research/hopping-spin.md#2-results) · [Exact small-ring checks](../tests/test_half_e8.py).

## Which words are allowed?

Choose a unit cup $\beta\colon1\to B\otimes B$. On two sites the bond is minus the exchange of $1\otimes B$ and $B\otimes1$, and vanishes on the two-vacancy and two-particle summands. On three occupied sites let $P_1,P_2$ be the norm-one projections onto the cup on the first or last pair, with the other leg free. The local penalty is
$$q=1-\frac{P_1+P_2-P_1P_2-P_2P_1}{1-d^{-2}}.$$
To check it, write $A$ for the numerator. The normalised cup identities give $P_1P_2P_1=d^{-2}P_1$ and $P_2P_1P_2=d^{-2}P_2$. Thus $AP_i=(1-d^{-2})P_i$ for each $i$. The self-adjoint $A$ has range in the sum of the two cup ranges and kills their common orthogonal complement. The quotient is therefore the orthogonal projection onto their span. At $d=\sqrt2$ that span fills $B^{\otimes3}$. Use four sites instead and project onto the complement of the span of $\beta\otimes\beta$ and $1_B\otimes\beta\otimes1_B$, allowing both end legs of the second pattern to be free. [Short penalties](../research/dimer-range.md#2-results).

Let $r$ be the resulting width, $q_r$ its projector, and $j\colon B\to Y$ the occupied inclusion. The Hamiltonian sums the two-site bond and $\mu j^{\otimes r}q_r(j^{\otimes r})^*$ over all respective cyclic windows, with fixed $\mu>0$. The latter term vanishes whenever any slot in its window is vacant. The seam translates are defined by rotation of the spherical diagrams.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="pairTitle pairDesc" viewBox="0 0 360 204">
<title id="pairTitle">The two ways to pair eight particles on a sixteen-site ring</title>
<desc id="pairDesc">Filled dots are particles, open circles are vacancies. The marked triple of neighbours contains the right pair in the first pattern and the left pair in the second. The last and first particles pair across the cut in the second pattern.</desc>
<g transform="translate(0 77)"><text x="7" y="-49" class="obs strong">First pairing</text>
<rect x="156" y="-37" width="70" height="51" rx="4" fill="color-mix(in srgb,var(--obs) 7%,var(--paper))" stroke="var(--rule)"/>
<path d="M5 0H355" stroke="var(--muted)" stroke-width="1.25" fill="none"/>
<g fill="none" stroke="var(--obs)" stroke-width="2.15">
<path d="M37 -4 C37 -36 81 -36 81 -4"/>
<path d="M125 -4 C125 -36 169 -36 169 -4"/>
<path d="M191 -4 C191 -36 213 -36 213 -4"/>
<path d="M279 -4 C279 -36 345 -36 345 -4"/>
</g>
<circle cx="15" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="37" cy="0" r="6" stroke="var(--obs)" stroke-width="1.15" fill="var(--obs)"/>
<circle cx="59" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="81" cy="0" r="6" stroke="var(--obs)" stroke-width="1.15" fill="var(--obs)"/>
<circle cx="103" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="125" cy="0" r="6" stroke="var(--obs)" stroke-width="1.15" fill="var(--obs)"/>
<circle cx="147" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="169" cy="0" r="6" stroke="var(--obs)" stroke-width="1.15" fill="var(--obs)"/>
<circle cx="191" cy="0" r="6" stroke="var(--obs)" stroke-width="1.15" fill="var(--obs)"/>
<circle cx="213" cy="0" r="6" stroke="var(--obs)" stroke-width="1.15" fill="var(--obs)"/>
<circle cx="235" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="257" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="279" cy="0" r="6" stroke="var(--obs)" stroke-width="1.15" fill="var(--obs)"/>
<circle cx="301" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="323" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="345" cy="0" r="6" stroke="var(--obs)" stroke-width="1.15" fill="var(--obs)"/></g>
<g transform="translate(0 162)"><text x="7" y="-49" class="state strong">Second pairing</text>
<rect x="156" y="-37" width="70" height="51" rx="4" fill="color-mix(in srgb,var(--obs) 7%,var(--paper))" stroke="var(--rule)"/>
<path d="M5 0H355" stroke="var(--muted)" stroke-width="1.25" fill="none"/>
<g fill="none" stroke="var(--state)" stroke-width="2.15">
<path d="M81 -4 C81 -36 125 -36 125 -4"/>
<path d="M169 -4 C169 -36 191 -36 191 -4"/>
<path d="M213 -4 C213 -36 279 -36 279 -4"/>
<path d="M37 -4Q37 -25 6 -25 M345 -4Q345 -21 357 -25" stroke-dasharray="4 2" />
</g>
<circle cx="15" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="37" cy="0" r="6" stroke="var(--state)" stroke-width="1.15" fill="var(--state)"/>
<circle cx="59" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="81" cy="0" r="6" stroke="var(--state)" stroke-width="1.15" fill="var(--state)"/>
<circle cx="103" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="125" cy="0" r="6" stroke="var(--state)" stroke-width="1.15" fill="var(--state)"/>
<circle cx="147" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="169" cy="0" r="6" stroke="var(--state)" stroke-width="1.15" fill="var(--state)"/>
<circle cx="191" cy="0" r="6" stroke="var(--state)" stroke-width="1.15" fill="var(--state)"/>
<circle cx="213" cy="0" r="6" stroke="var(--state)" stroke-width="1.15" fill="var(--state)"/>
<circle cx="235" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="257" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="279" cy="0" r="6" stroke="var(--state)" stroke-width="1.15" fill="var(--state)"/>
<circle cx="301" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="323" cy="0" r="4.7" stroke="var(--muted)" stroke-width="1.15" fill="var(--paper)"/>
<circle cx="345" cy="0" r="6" stroke="var(--state)" stroke-width="1.15" fill="var(--state)"/></g>
<text x="191" y="195" text-anchor="middle" class="strong">Three occupied sites</text>
</svg>
<figcaption><span class="label">The local test.</span> Read the solid dots in order, skipping vacancies. Either way of pairing them puts a neutral pair inside the three marked sites. The dashed ends join across the cut.</figcaption>
</figure>

First imagine erasing the vacancies and testing *every* run of $r$ particles in the remaining word. This is an auxiliary problem used in the proof. At sufficiently large even length the common neutral kernel consists of the two cyclic pairings $\eta_p,\zeta_p$. At odd length it is zero for long words, since the free leg would carry $B$. The short-window intersections pin down the two patterns. A gap estimate on overlapping larger blocks then transfers to the short sum by a finite-dimensional comparison inside each block. This gives a positive cost off the kernel uniform in long word length. [Block gap](../research/dimer-gap.md) · [Short penalties](../research/dimer-range.md#2-results).

## Can a defect hide behind a vacancy?

On the physical ring a vacancy can hide an individual bad window in a given configuration. To control a superposition, use packets drawn from deep in the filled sea. The total squared norm for creating particles in translates of such packets is bounded by the excess hopping energy, since a deep hole costs a fixed amount. The packets are chosen with a small tail to the left. The fermionic anticommutation relations let the estimate impose occupation at the next site, one site at a time, keeping the ordered word test. We can make the contribution from the left tails smaller than half the quantity we want to bound. What remains is the cost on fully occupied physical windows and the excess hopping energy. Consequently the complement of the two long-word dimer bands lies a fixed positive **unscaled** energy above the ground, uniformly in large $n$. The constant can depend on the input and $\mu$. Excitations *within* the bands can cost order $1/n$. [Hopping gap](../research/hopping-gap.md#2-result).

## The sea and its two boundary conditions

The bend exchanges the two pairings, including the pair through the cut. Their normalised sum $\chi_p^+$ has bend $+1$ and their normalised difference $\chi_p^-$ has bend $-1$. Since $p$ is even, these give the antiperiodic Neveu–Schwarz and periodic Ramond orbitals respectively. Every physical penalty kills both. The unique ground state has the half-filled antiperiodic sea as its positional amplitudes and the symmetric pairing $\chi^+_{n/2}$ at every configuration. In the periodic band the negative-energy modes are filled and exactly one of the two zero modes is occupied. These choices give the two first excited vectors.

With lattice velocity $v=2$, subtract $E_n=-2\csc(\pi/n)$ and multiply by $n/(4\pi)$. The two lowest periodic states have common energy $\frac n{2\pi}\tan\frac\pi{2n}\to\frac14$. Higher finite energies come from even finite sets of particle and hole flips around the two Fermi points. A flip at branch $\epsilon$ with momentum index $j$ relative to its Fermi point costs $|j|$ in the limit. For a set $S$ of flips the total is
$$E=\Delta+\sum_{(\epsilon,j)\in S}|j|.$$
In the antiperiodic band $\Delta=0$ and $j$ is half-integral. In the periodic band $\Delta=1/4$ and $j$ is integral. Outside the stable label space the rescaled lower bound diverges. Thus these labels exhaust the spectrum in any fixed energy window with endpoints off the limiting spectrum. Heat converges in operator norm for each positive time under the label identifications. Real time and rotations converge on labels, with lattice rotations taken in multiples of four sites. [Spectrum](../research/dimer-spectrum.md#2-results).

## How to refine a paired sea

Pairing order can be read locally. Test whether the first $2k$ labels of a buffer are $k$ cups. On one orientation the test succeeds exactly, while the other has overlap of norm $d^{-k}$. Stable seas put enough particles in a long buffer with exponentially small failure probability. We use the projection as a coherent control, with no measurement or classical outcome. On its range insert the new cups after the first $2k$ labels. On its complement insert them one label later. Both choices leave the tested part in place. The two outputs are orthogonal, so the step is exactly isometric even when the test assigns some amplitude to the wrong orientation. On doubling, the one-particle bank groups four coarse modes with four details, two filled and two empty. This four-mode grouping concerns the refinement, while a two-site bond is the elementary hopping interaction. [Local cup test](../research/dimer-local.md) · [Filled details](../research/dimer-bank.md).

Imagine going round the ring twice. Translation by one lap on this doubled ring has two eigenspaces, for signs $+1$ and $-1$. One circuit on the doubled ring therefore lets us treat both twists together. The same arc gates act on both, with the appropriate seam signs. A common rephasing leaves summable errors along doublings from a sufficiently large size divisible by eight. The circuit has blocks of width $O((\log n)^2)$, with summable angular collars. The target transform keeps the index of each fixed flip as it halves the lattice momentum relative to the Fermi point. The circuit error falls faster than any power of $n$. For the unital observable embeddings $\alpha$, a half-braiding of the lifted site lets the inserted details pass retained sites and fixes the vacancy crossing. For half-$E_8$ this is the lift $1\oplus(2,1)$ in the quantum double. The Hamiltonian uses the original category and its spherical bends. The crossings require only this site lift. [Common circuit](../research/dimer-tower.md#2-results).

The [one-site construction](fine-graining.html#from-13-to-27-sites) goes through every integer ring size. There the orbitals use [a common reference grid](../research/consecutive-bank.md). In this basis every full detail group already has a filled pair. That gives the control gate a supply of particles even before we examine the retained modes. On the intervening sizes the [onsite term and current correction](../research/every-site-spectrum.md) keep the same reference states and limiting rotations.

## The conformal net on the finite-energy space

Let $T_n$ send each fixed label to its exact lattice state once it is stable. We say a uniformly bounded family of local operators $A_n$ tends to $A$ on labels when, for each fixed vector $\xi$,
$$\|A_nT_n\xi-T_nA\xi\|\to0$$
and the same holds for the adjoints. To get the algebra of an interval, take such limits for operators supported strictly inside it and close the algebra they generate in the weak operator topology. One may use the original sequence $4\mid n$ here. The resulting algebras, with the inclusions for nested intervals, form the time-zero net.

The local cup test implements even fermion observables with the same operator for both boundary conditions. It also lets a phase supported in an arc change the spin structure. The cup test supplies the parity sign of the particles before its starting point, compensating the sign between the local phase and a global smooth half-flux. Removing a common scalar phase makes the lattice unitaries converge on these labels. Their limit swaps the two sectors, so the exact arc algebra is the joint even fermion action plus a local swap. The resulting net is local, irreducible and Haag dual. This last property means that the operators commuting with an interval algebra are exactly those in the complementary interval algebra. [Local half-flux](../research/dimer-twist.md) · [Exact arc algebras](../research/dimer-net.md#3-results).

Bond-energy and commutator-current modes converge, including fixed products on the label core, to two Virasoro actions with $c^+=c^-=1$. The smooth real stress exponentials converge locally on labels. Their implementers and the time translates of the arc algebras give the positive-energy conformal net on the cylinder. The algebras return after $4\pi$ in time and the evolution unitary after $8\pi$. [Stress modes](../research/dimer-stress.md#2-results) · [Cylinder net](../research/dimer-conformal.md#4-the-net-on-the-cylinder).

The wavelet embeds this physical Hilbert space isometrically in the larger direct-limit Hilbert space. At every fixed positive time, heat converges in [trace norm](../research/dimer-character.md) to the physical heat extended by zero. Even the exponentially many discarded states leave no contribution to the limiting thermal trace. As time decreases to zero this heat tends strongly to the physical projection. The physical arc algebra equals the compression of the tower arc algebra, and compression is multiplicative on the part commuting with the physical projection. For the choice that inserts cups at the start of a sparsely occupied block, the [orthogonal complement](../research/dimer-complement.md) is infinite dimensional. Thus the heat is continuous at zero on the physical space and jumps there on the rest of the tower. [Every-size limit](../research/every-site-bank.md) · [Compression](../research/dimer-net.md#3-results).


## A two-site check

Can we see the periodic band without putting the weight $1/4$ in by hand? On sites 0 and 1 set $Z$ to zero unless both are occupied. There take the cup projection $P$ and put
$$Z=\frac{2P-(1+d^{-2})1}{1-d^{-2}}.$$
This observable reads the two orientations with opposite mean signs. The [two overlaps](../research/dimer-probe.md) with the lowest periodic states are each of order $n^{-1/4}$. The determinant also fixes the weight of the excited levels.

For $t>0$ take the vacuum two-point function with heat time $t$ and rotation angle tending to $\phi$ through shifts by multiples of four sites. Multiply by $\sqrt n$. The [limit](../research/dimer-annulus.md) is
$$\frac{C_0}{8}\,e^{-t/4}|1-e^{-t+i\phi}|^{-1/2},$$
with $C_0$ about $0.73739$. The heat collar retains the translation descendants of two primary vectors with $h=\bar h=1/8$. This is an [annulus test](annulus.html) for a fixed microscopic observable.

There is an independent way to read the weights. On the original sizes $n=4L$, take [matrix elements](../research/dimer-matrix.md) of $(-1)^L n^{1/4} Z$ between fixed excited states. Their limits define a form $X$. For either chirality, the bond modes give the [Ward identity](../research/dimer-ward.md)
$$[L_m-L_0,X]=\frac m8 X.$$
The coefficient $1/8$ is the same weight that appears in the annulus. At a point this is an identity of matrix elements. With a positive heat time on each side we have convergence in trace norm. Without heat the norm of the rescaled vector on the vacuum diverges.

The input category supplies the cup and the local moves. The weight here comes from the boundary conditions selected by this Hamiltonian. Recovering the input category as a sector theory is a separate open problem.

## One proof with one choice of sizes

For a first reading of the proofs, fix the coefficient of hopping to one and the coefficient of the occupied-window projection to any fixed positive number. Use the three-slot projector for $d>\sqrt2$ and the four-slot one for $d=\sqrt2$. Start at a sufficiently large multiple of eight and double. The [more flexible size schedules](../research/variable-tower.md) can be left aside for this argument.

1. **Keep the subtraction common.** The [word gap](../research/dimer-gap.md) and [short-window comparison](../research/dimer-range.md) feed the [hopping comparison](../research/hopping-gap.md). The latter also bounds the word cost itself. Both bounds are used in the [heat proof](../research/dimer-character.md). In the [spectrum](../research/dimer-spectrum.md) the two bands share $E_n$. Subtracting a separate ground energy in the periodic band would erase the first scalar.
2. **Choose one phase.** Write $n=4L$. Use the [block insertion](../research/dimer-bank.md) with insertion at the first gap on sparse blocks, followed by the [shared orbital circuit](../research/dimer-tower.md). Multiply the next comparison map by the previous phase times the antiperiodic sea phase. The relative sea phase approaches $(-1)^L=1$ faster than any power. Thus the comparison also fixes matrix elements between the two bands. The [complement estimate](../research/dimer-complement.md) uses the specified sparse-block choice.
3. **Prove both inclusions of local algebras.** The [local reconstruction](../research/dimer-local.md) supplies even fermion operators. The [local change of spin structure](../research/dimer-twist.md) supplies an off-diagonal operator. The [interval proof](../research/dimer-net.md) then uses the complementary arc to bound every compression. This step is essential because compression alone need not preserve multiplication.
4. **Recover the geometry and test a field.** The [bond proof](../research/dimer-stress.md) controls exponentials of real smooth stress smearings. The [conformal extension](../research/dimer-conformal.md) uses their locality on the physical Hilbert space. For the two-site field above, the sign $(-1)^L$ is one on this schedule. Its two positive heat times must stay strictly positive for the trace-norm statement.

An independent check on the interpretation comes from [puncturing the same locked chain](../research/cluster-punctures.md). Each surviving puncture gives copies of the neutral bands, and bounded arc operators act alike on those copies in the limit. A different seam interaction is needed if this test is to distinguish nontrivial local charges in that construction.

## Related constructions

Three-anyon dimer interactions appear in [Trebst and collaborators, pp. 2–3](https://arxiv.org/pdf/0801.4602#page=2). Removing vacancies to study the ordered particles is the squeezed-chain construction in [Poilblanc and collaborators, p. 11](https://arxiv.org/pdf/1210.5605#page=11). The results above concern the specific penalty, vacuum and operator limit described here. No claim of priority is intended.
