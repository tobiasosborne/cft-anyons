# From Fibonacci fusion to tricritical Ising

*Reading note, 15 December 2026*

There is a choice of Hamiltonian and wavelet on a ring of Fibonacci anyons for which operator-algebraic renormalisation gives the **tricritical Ising Virasoro vacuum net** in both chiralities. The usual golden chain uses the same strands and a much simpler interaction. Its limit is still an open problem here.

This distinction is visible in the first excitation. The vacuum product starts at energy two above its ground state, with a stress excitation on either side. The full diagonal tricritical Ising theory also has a scalar of energy $3/40$. Our construction selects the vacuum product. The selection takes place through the dynamics on the full neutral ring.

## Six slots from four fusion steps

Fibonacci has charges $1,\tau$ and the rule $\tau^2=1\oplus\tau$. A slot is a pair of strands. Its internal charge can be empty, meaning $1$, or occupied, meaning $\tau$. The quantum dimension of $\tau$ is $\varphi=(1+\sqrt5)/2$.

Fuse one strand at a time until there are two ways to get back to the vacuum. This first happens at four strands.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 155" role="img" aria-labelledby="fibTitle fibDesc">
<title id="fibTitle">Path counts after one through four Fibonacci strands</title>
<desc id="fibDesc">At three strands there is one path to the vacuum and two to tau. The two paths ending in tau both go to the vacuum at the fourth step. All three paths can instead go to tau.</desc>
<g text-anchor="middle">
<text x="79" y="16">1</text><text x="158" y="16">2</text><text x="237" y="16">3</text><text x="316" y="16">4</text>
<text x="28" y="16" style="font-size:13px">Strands</text>
<text x="28" y="60" class="obs strong">1</text><text x="28" y="132" class="state sym strong">τ</text>
</g>
<g class="guide"><path d="M56 26H342M56 55H342M56 127H342"/></g>
<g class="mesh"><path d="M79 127L158 55L237 127M79 127L158 127L237 55M158 127H237"/></g>
<path d="M237 127L316 55" stroke="var(--obs)" stroke-width="2.5" fill="none"/>
<path d="M237 127H316L237 55" stroke="var(--state)" stroke-width="2.5" fill="none"/>
<g fill="var(--paper)" stroke="var(--obs)" stroke-width="1.6"><circle cx="158" cy="55" r="15"/><circle cx="237" cy="55" r="15"/><circle cx="316" cy="55" r="15"/></g>
<g fill="var(--paper)" stroke="var(--state)" stroke-width="1.6"><circle cx="79" cy="127" r="15"/><circle cx="158" cy="127" r="15"/><circle cx="237" cy="127" r="15"/><circle cx="316" cy="127" r="15"/></g>
<g text-anchor="middle" style="font-weight:700">
<text class="obs" x="158" y="60">1</text><text class="obs" x="237" y="60">1</text><text class="obs" x="316" y="60">2</text>
<text class="state" x="79" y="132">1</text><text class="state" x="158" y="132">1</text><text class="state" x="237" y="132">2</text><text class="state" x="316" y="132">3</text>
</g>
</svg>
<figcaption><span class="label">Count paths into each circle.</span> At the fourth step the two vacuum paths come from one charge. The three paths to τ arrive in groups of two and one.</figcaption>
</figure>

Take one slot for each entry of a matrix mapping the three paths to the two. The six entries label six hopping modes in a cell. In the [fusion-space construction](../research/tricritical-fib.md#1-the-flavour-matrices-from-the-fusion-inclusion) an extra $\tau$ on the source side closes the charge with a cup. This defines the space of matrices. There is no additional spin attached to the lattice.

We choose to penalise currents measuring rotations of the two rows, rotations of the first two columns, and the two separate particle counts in the column groups. The row rotations see three copies of a doublet. The column rotations see two. This fixes their current levels to three and two. The choice to use these actions is part of the Hamiltonian design.

## Why seven tenths?

A gapless complex hopping mode contributes one to the chiral central charge. With six modes the free answer is six. A triplet of $SU(2)$ currents at level $k$ carries central charge $3k/(k+2)$. Each independent number current carries one. Subtract their stress tensors from the free stress tensor and the remainder has
$$c=6-\frac95-\frac32-1-1=\frac7{10}.$$

That arithmetic alone would leave the spectrum undetermined. The [current calculation](../research/tricritical-currents.md) identifies precisely the vectors killed by every nonnegative mode of the eight currents, separately on each branch. The number constraints force integer chiral energies. Among the six possible unitary highest weights at $c=7/10$, only zero is integral. There is just one sea at energy zero. A further orthogonal summand would have a lowest grade and hence a new highest-weight vector. This gives exactly one vacuum module on each side.

## A Hamiltonian on the original strands

Take $n$ sufficiently large and divisible by four. Six slots per cell mean twelve original strands. The full space is
$$\mathcal{K}_n=\operatorname{Hom}(1,\tau^{12n}).$$
At fixed count we separate the occupied slots from the ways their charges fuse. A hop connects corresponding slots in adjacent cells, with the exterior sign for passing other particles. It preserves the ordered fusion labels. Across the cut it bends the word cyclically. This is how the fusion state sets the orbital boundary condition.

Let $H_n$ denote the hopping with amplitude $-1$ and $E_n=-12/\sin(\pi/n)$ the reference sea energy. The [short version](../research/tricritical-short.md) of the scaled Hamiltonian is
$$D_n=\frac{n}{4\pi}(H_n-E_n),$$
$$K_n=D_n+nQ_n+\frac{\mu n}{4\pi}B_n.$$
Here $\mu$ is any fixed positive number. The two penalties have different jobs.

**Fusion.** On each fully occupied triple, $B_n$ charges one unit of energy for the component orthogonal to both ways to place a neutral pair. For Fibonacci this is precisely the total-unit channel of the three occupied particles. The two pairings around the ring survive this test. Vacancies could in principle hide a defect between separated particles. The [gap estimate](../research/hopping-gap.md) shows that suppressing close encounters costs hopping energy. After rescaling, the other fusion states leave the finite-energy spectrum. The proof also bounds their total contribution to the heat trace.

**Currents.** For each branch and each of the eight directions, $Q_n$ includes half the square of the centred zero mode and positive terms
$$w_m J_m^* J_m,\qquad
w_m=\cos^{2R}(\pi m/n)$$
for $1\le m<n/2$. Here $R$ is the least odd integer at least $4096\,\log\,n$. The [filter](../research/tricritical-filter.md) distinguishes the two Fermi points by a polynomial in the sine of momentum. Near either point the branch error is at most $n^{-512}$. The weight also has a finite Fourier series. Pairing positive and negative frequencies leaves a local sum of current products and commutators of overlapping densities. The resulting terms fit in $4R+1$ cells.

The two pairings yield antiperiodic and periodic orbital bands. In the periodic band the number and spin constraints are incompatible. In the antiperiodic band bounded energy forces the limiting current constraints. Conversely each fixed physical energy eigenvector has a lattice representative with vanishing eigenvalue error. A uniform bound on the [remaining heat trace](../research/tricritical-fib.md#6-spectrum-ground-state-and-local-stresses) closes the argument.

## Doubling the ring

The [wavelet](../research/tricritical-oar.md#2-a-local-doubling-on-the-full-neutral-ring) adds a half-filled set of new orbitals. In each group retain four old cells and add four more.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="slotTitle slotDesc" viewBox="0 0 360 128">
<title id="slotTitle">Four retained cells, two filled details and two vacant details</title>
<desc id="slotDesc">Four old cells become the first four cells of a group of eight. Each new filled cell contains six occupied slots. Across the two cells these form six neutral pairs. The last two cells are vacant.</desc>
<g text-anchor="middle"><text class="obs strong" x="94" y="17">4 retained</text><text class="state strong" x="223" y="17">2 filled</text><text x="309" y="17">2 vacant</text></g>
<g fill="none" stroke="var(--obs)" stroke-width="1.6">
<rect x="11" y="31" width="37" height="62" rx="3"/><rect x="54" y="31" width="37" height="62" rx="3"/><rect x="97" y="31" width="37" height="62" rx="3"/><rect x="140" y="31" width="37" height="62" rx="3"/>
</g>
<g fill="none" stroke="var(--state)" stroke-width="1.6"><rect x="183" y="31" width="37" height="62" rx="3"/><rect x="226" y="31" width="37" height="62" rx="3"/></g>
<g class="mesh" stroke-dasharray="3,3"><rect x="269" y="31" width="37" height="62" rx="3"/><rect x="312" y="31" width="37" height="62" rx="3"/></g>
<g stroke="var(--obs)" stroke-width="2.5" stroke-dasharray="3 5.5"><path d="M29 40V86M72 40V86M115 40V86M158 40V86"/></g>
<g stroke="var(--state)" stroke-width="6" stroke-linecap="round" stroke-dasharray="0 8.5"><path d="M201 41V84M244 41V84"/></g>
<g text-anchor="middle"><text x="94" y="118" class="obs">Old configuration</text><text x="223" y="118" class="state">12 slots</text><text x="309" y="118">Empty</text></g>
</svg>
<figcaption><span class="label">Before orbital mixing.</span> The twelve new particles supply six cups. Where the cups go in the fusion word depends on the pairing of the old particles.</figcaption>
</figure>

A fixed insertion could split an existing pair. A block gate tests whether its first $2k$ occupied labels form $k$ complete cups. Depending on the answer, it inserts after label $2k$ or $2k+1$. The gate keeps both branches coherently. For the other pairing the norm of the component that passes the first test is $\varphi^{-k}$. This is where the quantum dimension enters the wavelet error directly.

Blocks grow like $(\log n)^2$ cells. The probability of finding too few particles in a block is exponentially small in its length on the low-energy states in use. Two further layers [mix the orbitals](../research/variable-circuit.md). They preserve the ordered fusion labels and carry both Fermi points to the right places. On the specified orbital window, the total one-step vector error falls faster than any power of $1/n$ after a common phase choice.

For observables we retain all the detail slots. The [periodic embedding](../research/periodic-bank.md) uses the Fibonacci braiding to pass them through retained cells. Each map sends the identity to the identity, and respects products and adjoints. The embeddings compose along the doubling sequence. The angular enlargement through **all later steps together** is $O((\log n)^2/n)$ on each side.

## What the limit keeps

The true lattice ground vectors converge after adjusting their phases. They define a vacuum representation of all the refined observables. At each positive time the lattice heat operators converge in trace norm. Their limit has support $P$. It selects the physical space inside this larger representation.

There is also a local test. Apply an observable and its adjoint separately to the vacuum. If the limiting heat approaches the identity on both resulting vectors as time goes down to zero, the observable preserves the physical space in both directions. The [proof](../research/tricritical-oar.md#5-selecting-the-observables-by-a-vacuum-test) uses cyclicity on the complementary interval.

On that space the [local stress exponentials](../research/tricritical-stress.md) generate the two Virasoro algebras. Locality and duality on the opposite interval show that every compressed local observable already lies in the product. For an arc $I$ the result is
$$\operatorname{Vir}_{7/10}(-I)\,\overline{\otimes}\,\operatorname{Vir}_{7/10}(I).$$
The minus sign reflects the right-moving coordinate. Real time and rotations converge strongly on the physical space. Infinitely many directions outside it disappear under positive heat.

The Hamiltonian range in angle is $O(\log n/n)$. Some microscopic couplings grow. A [separate propagation estimate](../research/tricritical-locality.md) gives vanishing spacelike commutators on inputs of bounded rescaled energy, for uniformly bounded local representatives converging with their adjoints. A uniform bound on propagation over the full microscopic Hilbert space remains open.

## What about the golden chain?

Every gate and local interaction above is a [polynomial in the adjacent Fibonacci vacuum projections](../research/tricritical-input.md). The antiferromagnetic golden chain uses only their linear sum with a minus sign. [Feiguin and collaborators](https://arxiv.org/pdf/cond-mat/0612341#page=3) give the tricritical prediction for that sum. Three tests tell us what a wavelet for this particular Hamiltonian must do.

**Allow the particle count to change appropriately.** In paired slots the vacuum occupied fraction is below $0.278$ in the limit. The earlier hopping wavelet adds one particle per two new slots. That [mismatch](../research/golden-refinement.md#1-the-count-obstruction) bounds the vacuum overlap away from one at any width.

**Reach across enough cells.** A [ternary tree](../research/fibonacci-tree.md) can give the desired stress factor $1/9$ while its entire image has exponentially small vacuum weight. For doubling $L$ strands by vacancy insertion and a circuit, the [seam estimate](../research/seam-derivatives.md) and [conditioning argument](../research/seam-conditioning.md) force spread of at least order
$$\sqrt{\frac{\log\,L}{\log(\log\,L)}}$$
strands even to keep a fixed positive squared overlap. At bounded spread the best weight over all coarse inputs is at most $L^{-1+o(1)}$. We have no matching upper bound on the required spread.

**Test excited states.** We inserted cups between retained pairs and applied layers of rotations generated by commutators of adjacent projections. These gates can change the charge inside each slot.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 156" role="img" aria-labelledby="gateTitle gateDesc">
<title id="gateTitle">A wider wavelet built from three-strand rotations</title>
<desc id="gateDesc">The inputs alternate a retained pair with a new cup. Each gate acts on three consecutive strands. The start shifts by one in the next layer so that the gates reach across the boundaries of pairs and of earlier gates.</desc>
<text x="78" y="16" class="obs strong" text-anchor="middle">Old</text>
<text x="140" y="16" class="state strong" text-anchor="middle">Cup</text>
<text x="202" y="16" class="obs strong" text-anchor="middle">Old</text>
<text x="264" y="16" class="state strong" text-anchor="middle">Cup</text>
<text x="326" y="16" class="obs strong" text-anchor="middle">Old</text>
<path d="M62 25V55M93 25V55M186 25V55M217 25V55M310 25V55M341 25V55" stroke="var(--obs)" stroke-width="2.2" fill="none"/>
<path d="M124 55V44C124 21 155 21 155 44V55M248 55V44C248 21 279 21 279 44V55" stroke="var(--state)" stroke-width="2.2" fill="none"/>
<path class="mesh" d="M62 55V151M93 55V151M124 55V151M155 55V151M186 55V151M217 55V151M248 55V151M279 55V151M310 55V151M341 55V151"/>
<g stroke="var(--obs)" fill="var(--paper)" stroke-width="1.5">
<rect x="52" y="50" width="82" height="22" rx="3"/><rect x="176" y="50" width="82" height="22" rx="3"/>
<rect x="83" y="84" width="82" height="22" rx="3"/><rect x="207" y="84" width="82" height="22" rx="3"/>
<rect x="114" y="118" width="82" height="22" rx="3"/><rect x="238" y="118" width="82" height="22" rx="3"/>
</g>
<g text-anchor="middle" class="sym"><text x="93" y="66" class="obs">U</text><text x="217" y="66" class="obs">U</text><text x="124" y="100" class="obs">V</text><text x="248" y="100" class="obs">V</text><text x="155" y="134" class="obs">W</text><text x="279" y="134" class="obs">W</text></g>
<text x="2" y="66">…</text><text x="2" y="100">…</text><text x="2" y="134">…</text>
</svg>
<figcaption><span class="label">Three successive layers.</span> Each row shares one angle. The fragment shows how a gate reaches across a previous boundary. The circuit continues cyclically on both sides.</figcaption>
</figure>

Fitting the vacuum and one staggered excitation on $8\to16$ strands gave a useful [finite experiment](../research/golden-refinement.md#5-a-finite-transport-diagnostic). With 24 angles frozen, the weights on $14\to28$ strands were $0.99943$ for the vacuum, $0.99921$ for the excitation and $0.98783$ for a momentum-two band omitted from the fit.

The alternating sum of bond projections divided by the strand count gives a second test. Its vacuum-to-excitation matrix element changes by a factor $0.5322$ under the fitted wavelet. Direct diagonalisation gives $0.5475$ for the ratio between sizes. Bare cup insertion gives only $1/4$.

The rescaled energy errors grew with size, and the gates could reach around the small test rings. The next analytic problem is to control the transport of a growing low-energy space while the wavelet range in angle shrinks. The [replay script](../scripts/golden_wavelet.py) and [register](../research/README.md) separate those finite checks from the proved results.
