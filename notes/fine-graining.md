# Fine-graining an anyon chain

*Reading note, 15 December 2026*

Give me two coarse sites and three fine sites. Two wavefunctions tell me where to put a particle from either coarse site. What goes into the third direction? That question is easy to miss because a single particle can move perfectly well without an answer. It becomes unavoidable when we ask for an inverse, try to transport observables, or want the fine state to be a vacuum.

## What the wavelet separates

Start with $N$ sites and choose any $M\ge N$. A **retained mode** is a wavefunction on the fine sites that represents one coarse site. The $N$ retained modes are orthonormal. Their orthogonal complement has $K=M-N$ dimensions. An orthonormal basis for it gives the **details**. Each detail is a mode spread over sites, just like a retained mode. A detail need not be a high-frequency oscillation. The choice of filter decides what it represents.

For an anyon chain we also keep the order of the particles and the ways their charges combine. We will first move positions, then see where we need a crossing and finally decide how to populate the new modes. Throughout, the **empty site** is a chosen local state. The **vacuum** is the ground vector of a Hamiltonian on the whole chain. It may have a positive density of particles.

## The site and its configurations

Fix a unitary fusion category $\mathcal{C}$ and a site object $Y=1\oplus B$ with an isometry $i\colon1\to Y$ for the vacancy and $j\colon B\to Y$ for the occupied part. The object $B$ may contain several labels with multiplicities. Our running example is [half-$E_8$](../research/half-e8.md) with simples $1,x,y,t$ and $Y=1\oplus x$, the [smallest generator with a vacancy](../research/generator.md). Here the symbol $1$ denotes the tensor unit, or trivial charge.

A list of charges can combine to the same total charge in several independent ways. Their amplitudes make up a *fusion vector*. Write $\operatorname{Hom}(z,Y^n)$ for the states of $n$ sites with total charge $z$. For a set $J$ of $p$ sites in increasing order let $\iota_J$ put $j$ on $J$ and $i$ elsewhere. Different sets give orthogonal subspaces and exhaust the possibilities. Hence
$$\operatorname{Hom}(z,Y^{n})\cong\bigoplus_p\Lambda^pℂ^n\otimes L_p,$$
where $L_p=\operatorname{Hom}(z,B^p)$. A basis vector specifies $p$ distinct positions and one fusion channel. A general state can entangle the two. The exterior power $\Lambda^p$ gives us one basis vector per increasing set. Its sorting sign keeps track of the hard-core rule, at most one particle per site. It makes no assumption about the exchange statistics. For our example, $x^2=1+x+y$ and $xy=x+2y+t$ give
$$Y^2=2\cdot1+3x+y,$$
$$Y^3=5\cdot1+9x+6y+t.$$
So two cells carry no charge $t$ and three cells carry every charge.

## Positions move by minors

Put the retained modes into the columns of a matrix $S$ of size $M\times N$, so that $S^*S=1$. For sets of the same size, take the rows of $S$ at the output positions $J'$ and its columns at the input positions $J$. The determinant of that square matrix gives the amplitude. In the notation of [the general lift](../research/anyon-bank.md),
$$V_S=\sum_{J,J'}\det(S_{J'J})\,\iota_{J'}\iota_J^*.$$
On each sector this is $\Lambda^pS\otimes1$, so it moves positions and leaves labels alone. It is a morphism of $\mathcal{C}$, hence it keeps total charge. The Cauchy–Binet formula gives
$$V_{S'S}=V_{S'}V_S,\qquad V_{S^*}=V_S^*.$$
In particular $V_S^*V_S=V_{S^*S}=1$. Why the determinant? Imagine two paths through an intermediate lattice site. Terms that put two particles on that site cancel in the antisymmetric product. What survives is the sum over distinct intermediate sites, exactly what composition requires. The category has supplied no crossing at this stage.

Take $N=2$, $M=3$ and the columns
$$s_1=\tfrac1{\sqrt2}(1,1,0),$$
$$s_2=\tfrac1{\sqrt6}(-1,1,2).$$
A particle on coarse site 2 lands on the fine sites with probabilities $1/6,1/6,2/3$. For two particles, look first at fine sites 1 and 2. There are two contributions, and their relative sign matters.
$$\frac{1\cdot1-1\cdot(-1)}{\sqrt2\sqrt6}=\frac1{\sqrt3}.$$
The other two minors give the same amplitude. The three possible pairs each have probability $1/3$ and carry the original fusion vector.

There is a one-parameter family behind this. With
$$s_1=(\cos\tau,\sin\tau,0),$$
$$s_2=\tfrac1{\sqrt3}(-\sin\tau,\cos\tau,\sqrt2),$$
the minors are $1/\sqrt3$, $\sqrt{2/3}\cos\tau$ and $\sqrt{2/3}\sin\tau$, and $\tau=\pi/4$ is our example. Two particles in three cells leave one cell vacant, and the probability of a given vacancy is the squared modulus of the matching entry of the unit vector orthogonal to $s_1$ and $s_2$.

## Completing the bank

We need $K$ more columns to make a square unitary. If $S$ is local, we want the details to be local too. On the line, [the completion theorem](../research/rectangular.md) runs Gram–Schmidt on the columns of the projection $1-SS^*$ in site order. A site where a new direction appears is a *pivot*. Put a detail there and use the other slots, in order, for the retained columns.

Suppose each retained column is supported within $r\ge1$ sites of its anchor, with the anchors in strictly increasing order. The projection has bandwidth $2r$. At pivot $p$, the new detail is orthogonal to the projected site vectors before $p$. As it already lies in the range of the projection, its first $p-1$ entries vanish. Its last possible entry is $p+2r$. A rank count puts each retained slot within $r$ of its anchor. The completed unitary has bandwidth at most $2r$ and factors into two layers of blocks of width at most $4r$. Insisting on predetermined slots can force a perfectly local input to have a detail that travels the whole chain.

In the example the orthogonal complement is spanned by
$$w=\tfrac1{\sqrt3}(1,-1,1),$$
and we choose to place it between the retained columns,
$$U=[\,s_1\ \ w\ \ s_2\,],$$
giving the slot order $c\,d\,c$. This is a convenient choice for the example. The automatic rule above would choose the first site as pivot because $w$ already has a nonzero first entry.

<figure style="break-inside:avoid">
<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="barsTitle barsDesc" viewBox="0 0 360 160">
<title id="barsTitle">Two retained modes and the missing fine direction</title>
<desc id="barsDesc">Each panel shows signed amplitudes on fine sites one to three. The second retained mode has a negative first amplitude. The detail changes sign twice.</desc>
<g text-anchor="middle">
<g transform="translate(0 0)">
<text x="60" y="19" class="obs strong">s₁</text>
<path stroke="var(--muted)" d="M7 80H113"/>
<rect x="16" y="48.18" width="20" height="31.82" rx="1" fill="var(--obs)"/><text x="26" y="148">1</text><text x="26" y="42.18" style="font-size:13px" class="obs">.71</text>
<rect x="50" y="48.18" width="20" height="31.82" rx="1" fill="var(--obs)"/><text x="60" y="148">2</text><text x="60" y="42.18" style="font-size:13px" class="obs">.71</text>
<rect x="84" y="80.00" width="20" height="0.00" rx="1" fill="var(--obs)"/><text x="94" y="148">3</text><text x="94" y="74.00" style="font-size:13px" class="obs">0</text>
</g>
<g transform="translate(120 0)">
<text x="60" y="19" class="obs strong">s₂</text>
<path stroke="var(--muted)" d="M7 80H113"/>
<rect x="16" y="80.00" width="20" height="18.37" rx="1" fill="var(--obs)"/><text x="26" y="148">1</text><text x="26" y="112.37" style="font-size:13px" class="obs">−.41</text>
<rect x="50" y="61.63" width="20" height="18.37" rx="1" fill="var(--obs)"/><text x="60" y="148">2</text><text x="60" y="55.63" style="font-size:13px" class="obs">.41</text>
<rect x="84" y="43.26" width="20" height="36.74" rx="1" fill="var(--obs)"/><text x="94" y="148">3</text><text x="94" y="37.26" style="font-size:13px" class="obs">.82</text>
</g>
<g transform="translate(240 0)">
<text x="60" y="19" class="state strong">w</text>
<path stroke="var(--muted)" d="M7 80H113"/>
<rect x="16" y="54.02" width="20" height="25.98" rx="1" fill="var(--state)"/><text x="26" y="148">1</text><text x="26" y="48.02" style="font-size:13px" class="state">.58</text>
<rect x="50" y="80.00" width="20" height="25.98" rx="1" fill="var(--state)"/><text x="60" y="148">2</text><text x="60" y="119.98" style="font-size:13px" class="state">−.58</text>
<rect x="84" y="54.02" width="20" height="25.98" rx="1" fill="var(--state)"/><text x="94" y="148">3</text><text x="94" y="48.02" style="font-size:13px" class="state">.58</text>
</g>
</g>
</svg>
<figcaption><span class="label">One particle.</span> Each panel shows signed amplitudes on fine sites 1, 2 and 3. The detail <em>w</em> is perpendicular to both retained modes. All three have norm one.</figcaption>
</figure>

The many-particle lift $V_U$ applies minors of $U$ on positions. A local block factorisation lifts block by block. The choice of completion matters. Rotating details within a consecutive run leaves the embedding of observables unchanged. Mixing detail modes separated by a retained slot can change it.

## Analysis into coarse, detail and channel

To analyse a fine state we undo the spatial change of basis with $V_U^*$ and then gather all the detail strands on the right. Call this gathering map $G$. On three slots in the order $c\,d\,c$, the middle and last strands exchange places. We use a consistent unitary crossing when a detail passes a retained strand. The analysis operator is
$$\mathcal{W}=GV_U^*,$$
a unitary morphism from $Y^M$ to $Y^N\otimes Y^{K}$ with $K=M-N$. Splitting the last tensor product by fusion gives an exact orthogonal decomposition
$$\operatorname{Hom}(z,Y^M)\cong\bigoplus_{a,b}H_a\otimes H'_b\otimes C^{ab}_z,$$
with $H_a=\operatorname{Hom}(a,Y^N)$ the coarse sector, $H'_b=\operatorname{Hom}(b,Y^K)$ the detail sector and $C^{ab}_z=\operatorname{Hom}(z,a\otimes b)$ the fusion channel. Keeping the three factors gives back the full squared norm. Synthesis $F=\mathcal{W}^*$ is the exact inverse. Discarding the details generally loses information.

<figure style="break-inside:avoid">
<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="orderTitle orderDesc" viewBox="0 0 360 245">
<title id="orderTitle">Analysis and synthesis for two coarse modes and one detail</title>
<desc id="orderDesc">Read downwards for synthesis. The detail passes the second retained strand, then a unitary mixes the three slots into fine sites. Read upwards to invert both operations.</desc>
<g text-anchor="middle">
<text class="obs strong" x="122" y="16">Coarse modes</text>
<text class="state strong" x="260" y="16">Detail</text>
<path d="M75 26H175 M238 26H282" stroke="var(--rule)"/>
<g fill="none" stroke-width="2.4">
<path stroke="var(--obs)" d="M80 53V134 M165 53C165 78 260 76 260 103V134"/>
<path stroke="var(--paper)" stroke-width="9" d="M260 53C260 78 165 76 165 103"/>
<path stroke="var(--state)" d="M260 53C260 78 165 76 165 103V134"/>
<path stroke="var(--ink)" stroke-width="1.5" d="M80 172V199 M165 172V199 M260 172V199"/>
</g>
<g font-style="italic">
<text class="obs" x="80" y="46">c₁</text><text class="obs" x="165" y="46">c₂</text><text class="state" x="260" y="46">d</text>
</g>
<g style="fill:var(--paper);stroke:var(--obs);stroke-width:1.6"><circle cx="80" cy="108" r="13"/><circle cx="260" cy="108" r="13"/><circle style="stroke:var(--state)" cx="165" cy="108" r="13"/></g>
<text class="obs" x="80" y="113">c₁</text><text class="state" x="165" y="113">d</text><text class="obs" x="260" y="113">c₂</text>
<rect x="50" y="134" width="240" height="38" rx="4" fill="color-mix(in srgb,var(--obs) 7%,var(--paper))" stroke="var(--rule)"/>
<text x="170" y="158" style="fill:var(--ink)">Unitary change of modes</text>
<path d="M21 54V200 M16 193L21 200L26 193 M329 200V54 M324 61L329 54L334 61" stroke="var(--muted)" stroke-width="1.2" fill="none"/>
<text transform="translate(21 127) rotate(-90)" class="halo">Synthesis</text>
<text transform="translate(329 127) rotate(-90)" class="halo">Analysis</text>
<g style="fill:var(--paper);stroke:var(--ink);stroke-width:1.4"><circle cx="80" cy="200" r="11"/><circle cx="165" cy="200" r="11"/><circle cx="260" cy="200" r="11"/></g>
<text x="80" y="205">1</text><text x="165" y="205">2</text><text x="260" y="205">3</text>
<text class="strong" x="170" y="234">Fine sites</text>
</g>
</svg>
<figcaption><span class="label">Two to three.</span> Read downwards to build a state or upwards to analyse it. The crossing sets the order of the slots. The unitary below it sets the spatial amplitudes.</figcaption>
</figure>

For total charge $x$, three coarse dimensions grow to nine. The six new ones all have detail charge $x$. Two come from coarse charge $1$, three from $x$ and one from $y$. Even $t$, absent on the coarse chain, now occurs through $y$ with detail $x$.

Analyse a particle at fine site 3. Row 3 of $U$ gives
$$U^*e_3=(0,1/\sqrt3,2/\sqrt6)$$
in slot order $c\,d\,c$. The particle lands in retained mode 2 with probability $2/3$ and in the detail with probability $1/3$. Throwing away the detail would lose a third of the squared norm.

Now analyse a pair at fine sites 2 and 3. For slot pairs $(c_1,c_2)$, $(c_1,d)$ and $(d,c_2)$, the corresponding minors are
$$1/\sqrt3,\qquad 1/\sqrt6,\qquad -1/\sqrt2.$$
Only the third term passes an occupied detail across an occupied retained site. Its minus sign comes from the determinant. The crossing contributes a separate phase in each of the channels $1,x,y$, since each occurs once in $x^2$.

## States choose a detail. Observables keep all of them

To make a fine state, choose a unit vector $\eta$ of total charge $1$ in the details. To make a fine observable from a coarse observable $T$, allow every detail state. The two rules are
$$V_\eta\psi=F(\psi\otimes\eta),$$
$$\alpha_F(T)=F(T\otimes1)F^*.$$
They agree on measurements because $\alpha_F(T)V_\eta=V_\eta T$. The observable map preserves products, adjoints and the identity. By comparison, $V_\eta T V_\eta^*$ sends the identity to the projection onto the chosen slice. It tells us nothing about the rest of the fine space.

For the empty detail $\eta=i^{\otimes K}$ we recover the position map, provided the vacancy crosses trivially. Equivalently,
$$\mathcal{W} V_S=1\otimes i^{\otimes K}.$$
A detail always passes an empty coarse cell unchanged, by naturality. The identity above needs the converse, that an empty detail passes every coarse cell unchanged. That is the central vacancy. With the local completion of radius $r$ the image of an observable on a coarse arc stays within the interval between its outer anchors enlarged by $9r$ sites on either side, and observables on disjoint arcs keep commuting exactly. The [reference routines](../scripts/anyon_bank.py) check the position part of this in floating point and carry no categorical data.

## Precisely where braiding enters

To pass a detail $D$ through an object $A$, we need a map
$$e_A\colon D\otimes A\to A\otimes D.$$
It must make no difference whether we transform $A$ first or afterwards. Passing a block should have the same effect as passing its parts one at a time. These two rules are naturality and multiplicativity. Together with the unit rule they define a *half-braiding* on $D$.

[The crossing theorem](../research/crossing.md) explains when these rules are forced. Suppose $Y^b$ contains every simple charge, a detail passes the vacancy trivially, and gathering that one detail respects every observable on $b+1$ retained sites. That last condition means that an extra idle slot can be padded on the left without changing the action on the retained block. Then the crossing extends to a unique unitary half-braiding on $D$. Every charge can be tested inside $b$ sites, and the extra site checks compatibility with a further crossing. The converse holds too. This is a necessity theorem for that particular way of interleaving details. Appending them all at the right end requires no crossing.

When the detail is the site itself with its own vacancy, a single two-cell move of one particle forces that vacancy to be central ([K12](../research/central-vacuum.md)). For half-$E_8$ one has $b=3$, so four cells are the whole test. The site lifts to the centre in exactly one way, as $1\oplus(2,1)$ in the quantum double, with a central vacancy, and exactly one crossing passes. We lift one site and take crossings from the double. The input category stays half-$E_8$, which has no braiding, and we never assume one. Using the whole double as the input would be a different construction.

## Every size on one schedule

Banks compose, but two different ways of getting from $N$ to $M$ need not agree. [W15](../research/all-scales.md) fixes one schedule for all sizes. Start with Legendre polynomials of degree below $k$ on $[0,1]$, then split dyadic leaves breadth first, left to right, adding one detail function at a time. Each step inserts one vacant slot right after the leaf being split and carries it right by the half-braiding. Isometries and observable maps then compose exactly for every $N\le M$ along this schedule, and a coarse observable never leaves the slots of the descendants of its leaves. For $N\ge k$ each new detail is orthogonal to every polynomial of degree below $k$. These are the $k$ vanishing moments. For the projection $P_N$ onto the first $N$ coefficients and a smooth function $f$ one has
$$\|f-P_Nf\|\le\|f^{(k)}\|_\infty\frac{(2k/N)^k}{k!}.$$
Here the slots are polynomial coefficients inside intervals. Their positions need not be uniformly spaced. The estimate concerns approximation of a smooth function, and by itself says nothing about a Hamiltonian.

## What a bank can be, and what the vacuum asks

Allow $F$ to be an arbitrary unitary morphism on the $M$ slots. Then [the general form of a bank](../research/wavelet-vacuum.md) is exhaustive. Every categorical isometry $Y^N\to Y^M$ can be written as $F(1\otimes\eta)$ by extending isometries to unitaries separately in each charge block. This also covers a unital embedding and an intertwiner together when the embedding has the same block multiplicities as $T\mapsto T\otimes1$. The argument gives no bound on spatial spread.

Now fix $F$ and unit-charge vacua $\Omega_N,\Omega_M$. Analyse the fine vacuum and project the coarse part onto the desired coarse vacuum. What is left is a detail vector
$$v_F=(\Omega_N^*\otimes1)F^*\Omega_M.$$
If it is nonzero, its normalisation is the optimal detail by Cauchy–Schwarz. If it vanishes, every detail gives zero overlap. In either case the best squared overlap is
$$s_F=\langle\Omega_M,\alpha_F(p_N)\Omega_M\rangle,$$
where $p_N$ projects onto $\Omega_N$. Along a sequence of refinements, summability of $\sqrt{1-s_F}$ is sufficient for norm convergence of the transported vacuum vectors after choosing their phases. A completely global $F$ could match any two vacua. The interesting problem is to do it locally.

## Pairs, made and destroyed

Suppose the physical vacuum has a positive particle density. Doubling the site count while keeping the same particles halves that density. For the negative uniform cup Hamiltonian this prevents norm convergence ([the occupation bound](../research/annulus-vacuum.md)).

A neutral pair is one way to add particles while preserving charge. In half-$E_8$, a single extra slot cannot supply one because $\operatorname{Hom}(1,x)=0$. That is the situation in the two-to-three example. With two adjacent added slots, $x^2$ contains $1$ and we may use the normalised pair
$$\beta=(j\otimes j)\frac{\operatorname{coev}_x}{\sqrt{d_x}}$$
beside the empty pair $\varepsilon=i\otimes i$. Here $d_x$ is the quantum dimension of $x$.

[W16](../research/pair-wavelet.md) rotates between them,
$$R\varepsilon=\cos\theta\,\varepsilon+e^{i\varphi}\sin\theta\,\beta,$$
$$R\beta=\cos\theta\,\beta-e^{-i\varphi}\sin\theta\,\varepsilon,$$
and fixes the orthogonal complement. On an input $u\varepsilon+v\beta$ the outgoing pair amplitude is
$$u e^{i\varphi}\sin\theta+v\cos\theta.$$
The two terms can interfere. A gate on empty slots can create a pair. The same gate acting on a pair can annihilate it. At $\theta=\pi/2$ it exchanges the two states up to phases.

Take $P=\lfloor K/2\rfloor$ adjacent pairs of empty details before the position transform, with a possible leftover slot empty. The number added has the law of twice a binomial variable with $P$ trials and success probability $\sin^2\theta$. Its mean is $2P\sin^2\theta$. For doubling this grows proportionally to $N$. To match a given mean occupancy fraction $\nu_n$ at each size, choose
$$2P\sin^2\theta=M\nu_M-N\nu_N$$
when $P>0$ and the right-hand side lies in $[0,2P]$. For the uniform cup vacuum, [the density estimate](../research/pair-density.md) puts the limiting half-$E_8$ angle between $29.9^\circ$ and $37.7^\circ$. This matches one number. The overlap test asks for the whole state.

## Where locality bites

Can a bank of bounded spread carry the cup vacuum to the cup vacuum with empty details, however it is dressed by circuits of fixed depth? [W17](../research/faithful.md) says no. The vacuum of the negative cup ring gives every projection on an arc of $k$ strands a weight at least $\kappa_k(d)$ times its trace, uniformly in the ring size. An empty detail pushed through a circuit of bounded depth leaves a nonzero projection on one arc that kills the whole image. So in the unit sector the image stays a fixed distance from the fine vacuum. If the vacuum error is to fall like a power of $N$, the arc must grow at least like $\log\log N$. Merely tending to zero forces growth with no rate. The constant is doubly exponentially small. Entangled details of full rank are not covered.

## Around a puncture

A ring has no preferred cut. [The periodic construction](../research/periodic-bank.md) gathers the $K$ details with the half-braiding of a central lift $D$ and bends their product $E=D^{\otimes K}$ into the input. The original puncture $z$ becomes $z\otimes\bar E$, which splits into coarse sectors. Keeping all punctures together gives one unital embedding. A local observable crossing the cut gets the same image whichever cut we use. A vector can acquire a phase on going round the ring. An arbitrary choice of slots need not respect translations.

## Dynamics in the free pointed model

What should guide the choice of $S$? For [nearest-neighbour hopping](../research/hopping.md), fix a particle number $p$ and diagonalise the cyclic rotation of the fusion word. If its eigenvalue is $\lambda$, the orbital hopping matrix has seam factor $(-1)^{p-1}\lambda$. In that block the error in intertwining hopping is at most
$$p\,\|h_M S-S h_N\|,$$
where $h_n$ is the one-particle matrix. This lets us design a filter against a specific dispersion.

For [free hopping on a line](../research/filled-details.md), let $A_n$ be the subspace of occupied orbitals of a determinant ground state. An orbital unitary $Q$ with appended filled details spanning $D$ carries the coarse ground state into the fine ground space precisely when
$$Q(A_N\oplus D)=A_M,$$
provided the cutoffs are gapped, the added fusion word is neutral and the Hamiltonian is blind to it. Exact matching may require a global filter.

Now take a half-filled antiperiodic ring in the two-charge category $\operatorname{Vec}_{ℤ_2}$ with trivial associator and the fermion lift. Four coarse sites become eight. Of the four extra modes, two are filled and two empty. [The first filter](../research/fermi-bank.md) matches the occupied spaces exactly, but some excitations [escape to infinite rescaled energy](../research/fermi-dynamics.md). For instance, a hole near the bottom of the band stays there at every refinement.

[The second filter](../research/fermi-routing.md) sends every mode into a neighbourhood of one of the two Fermi points. Subsequent doublings halve its distance from that point. The energy rescaling then keeps it finite. The exact transform has tails. Circuits with a fixed number of layers and growing blocks approximate it with summable errors.

Along this doubling sequence, the [limiting arc algebras and vacuum](../research/fermi-net.md), together with [time evolution and rotations](../research/fermi-limit.md), identify the [even Dirac net](../research/dirac-net.md) with central charge one per chirality. The calculation uses the even part of the canonical anticommutation relations. The [orbital routines](../scripts/fermi_bank.py) reproduce the finite-size tests.

## From free to paired hopping

The position transform works for every finite $N\le M$. A local filter admits a local completion on a line. A suitable half-braiding makes the interleaved construction local on observables. Which modes should survive refinement? Which neutral states should the new modes carry? For nonabelian particles we also have to decide where a pair joins the fusion word. [The paired chain](paired-chain.html) does this with a local test and carries two boundary conditions together.

The [interactive plate](wavelets.html) follows two particles through a four-tap wavelet. The [overview](overview.html), [vacuum note](banks.html) and [register](../research/README.md) give the wider picture.

## Matching both seas

What would go wrong if we just added two particles anywhere? In the [paired hopping model](paired-chain.html), the occupied particles can pair in two orders around the ring. The sum and difference of those orders see different boundary conditions. Take a superposition of the two states. A filter that transports each up to an independent phase can change the outcome of a local measurement that connects them.

Consider first $N=4a$ and $M=4b$, with $D=b-a>0$. We need $2D$ filled and $2D$ vacant details. In momentum space the filled modes on the coarse ring are the indices in $(-a,a]$. The periodic grid uses integers, the antiperiodic grid half-integers. On the fine ring the ends of the interval move to $\pm b$. Near either end the rule is simply
$$\epsilon a+j\ \longmapsto\ \epsilon b+j,$$
with $\epsilon=\pm1$. A mode one step from a Fermi point is still one step from that Fermi point. Its physical excitation energy stays finite after rescaling.

How do we join the two rules in the middle? For an index $v$ near the centre, mix the two possible outputs $v-D$ and $v+D$. If the coarse column has coefficients
$$(\cos t,\ \sin t),$$
use the orthogonal column
$$e^{i\varphi}(-\sin t,\ \cos t)$$
for a detail. The angle $t$ rises smoothly from $0$ to $\pi/2$. Outside the transition, the coarse modes simply shift left or right. Details fill the gap between the two shifted sets. Apply the same construction at the centre of the vacant modes. The [exact formula](../research/variable-bank.md) chooses the phase so that the two filled seas pick up **the same** factor $(-i)^D$. These factors multiply correctly through intermediate sizes.

There is one more freedom. A shift can carry a whole mode through each cut of the infinite line. A circuit of local block rotations has zero net flow. The [cut index](../research/variable-circuit.md) counts this flow. For the original completion it is zero for even $D$ and $-2$ for odd $D$. Changing just the phase of the **vacant** detail columns [makes it zero](../research/variable-routes.md). Concretely, put $b_0=(-1)^{D+1}$. Use $\varphi=2b_0t$ on the filled details and $\varphi=2(-2-b_0)t$ on the vacant ones. The reference states never use the latter columns.

For ratios bounded above and separated from one, [two layers of orbital gates](../research/variable-tower.md) now approximate the transform for both boundary conditions. The first layer acts inside blocks. The second mixes across their boundaries. The number of layers stays fixed, and each gate covers at most order $(\log N)^2$ sites. The physical length of that support tends to zero.

The new pairs enter through a separate gate. On a run of occupied particles, project the first $2k$ labels onto $k$ neutral pairs. One pairing order passes with certainty. For the other, the norm of the component that passes is $d^{-k}$, where $d>1$ is the particle dimension. Use the two outcomes coherently to insert the new pairs after label $2k$ or $2k+1$. The cut thus falls between existing pairs up to an error that decreases exponentially in $k$.

## From 13 to 27 sites

How can we add just one site when the new particles have to come in pairs? Let [nearby sizes share a reference grid](../research/consecutive-bank.md). Analyse the current ring, keeping all its modes. Add one slot in that basis. Then synthesise the next ring. If $U_n$ is the synthesis circuit and $B_n$ inserts the slot, the step is
$$V_{n+1,n}=U_{n+1}B_nU_n^*.$$
Choose a power of two $k$ with $2k\le n<4k$. The reference grid has $k$ modes. On the way from 13 to 27 sites we use four reference modes up to 16 sites, then eight. Each group of four reference modes has a group of four details beside it. Add new details to these cells in a spread-out order. With four cells, for instance, visit $0,2,1,3$ twice, reversing the two bits of each cell number.

Within a common grid the intermediate $U_n^*U_n$ cancel exactly. Insertions stay inside fixed blocks. The support cost is paid once for a whole range of sizes. Every completed detail group already supplies two occupied slots in this basis, giving the pairing gate enough labels to test in a long block.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="slotTitle slotDesc" viewBox="0 0 344 180">
<title id="slotTitle">How a four-slot group fills one site at a time</title>
<desc id="slotDesc">At thirteen, fourteen and fifteen sites the growing group has one, two and three vacant modes. At sixteen sites a new first slot and the old first slot hold a neutral pair. The occupied count goes from six to eight.</desc>
<g text-anchor="middle" class="strong">
<text x="34" y="16" class="strong">Sites</text>
<text x="161" y="16" class="strong">New detail group</text>
<text x="297" y="16" class="strong">Particles</text>
</g>
<path d="M7 26H337 M7 133H337" class="guide"/>
<g text-anchor="middle">
<text x="34" y="49">13</text><text x="297" y="49">6</text>
<text x="34" y="83">14</text><text x="297" y="83">6</text>
<text x="34" y="117">15</text><text x="297" y="117">6</text>
<text x="34" y="164" class="strong">16</text><text x="297" y="164" class="strong">8</text>
</g>
<g fill="var(--paper)" stroke="var(--obs)" stroke-width="1.7">
<circle cx="142" cy="44" r="7"/>
<circle cx="142" cy="78" r="7"/><circle cx="180" cy="78" r="7"/>
<circle cx="142" cy="112" r="7"/><circle cx="180" cy="112" r="7"/><circle cx="218" cy="112" r="7"/>
<circle cx="180" cy="159" r="7"/><circle cx="218" cy="159" r="7"/>
</g>
<g stroke="var(--state)" stroke-width="2">
<path d="M104 156C104 134 142 134 142 156" fill="none"/>
<circle cx="104" cy="159" r="7" fill="var(--state)"/><circle cx="142" cy="159" r="7" fill="var(--state)"/>
</g>
</svg>
<figcaption><span class="label">After analysis.</span> Only the growing group is drawn. Open circles are vacant modes. The last slot arrives on the left and completes a neutral pair. The count on the right includes the rest of the sea.</figcaption>
</figure>

The first three steps add vacancies. If all three slots are still empty, the fourth step fills two. If any was occupied, keep the old state and leave the new site empty. The two outputs are orthogonal because the new site records which case occurred. This makes the [one-site map](../research/every-site-bank.md) an isometry on the whole space. The pairing gate tests nearby particles to decide where the pair belongs in the fusion order.

At size $n=4a+s$ with $0\le s<4$ the [onsite energy](../research/every-site-spectrum.md) is $2\cos(2\pi a/n)$ per particle. This keeps the reference count at $2a$. At multiples of four it vanishes. At the other sizes a current also corrects the phase when comparing rotations.

From 13 to 27 the count goes from six to twelve. Three pairs enter, at 16, 20 and 24. Both reference phases are $(-i)^3=i$. Run `python3 -B -m scripts.every_site_bank` from the project root for the [orbital example](../scripts/every_site_bank.py). The local circuit estimates concern large rings.

For every sufficiently large $N$ and every later $M$, these steps compose exactly. On a growing window of low-energy states the error after the common phase falls faster than any power of $1/N$. The total angular enlargement is $O((\log N)^2/N)$. The [paired-chain guide](paired-chain.html) explains why the resulting conformal dynamics lives on the finite-energy part of the tower.
