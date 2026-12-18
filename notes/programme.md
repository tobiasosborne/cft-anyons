# Selecting a critical interaction from fusion data

*Analytic programme · 18 December 2026*

The objective is a theory of **direct physical reconstruction**. We want an interaction that can be chosen before we know which conformal field theory it produces. The [overview](overview.html) introduces the two local algebras. The [handoff](../PLAN.md#current-handoff) records the first open estimate and the parallel work on choosing bonds.

## The uniform inverse construction

> Every completely rational CFT (chiral or full, with trace-class heat) whose sectors realise $Z(\mathcal C)$ is an operator-algebraic scaling limit of local lattice models on fusion rings of $\mathcal C$, by one uniform prescription.

This is a reviewed existence result for a supplied target. A single vacuum prescription combines the L48 site with the L76 finite-index time-zero construction. Its analytic input includes single-interval duality, split, strong additivity, local spatial diffeomorphisms, the positive light-ray wedge inclusions and trace-class heat on the vacuum Hilbert space. In a diffeomorphism-covariant chiral theory the second light ray is trivial. The neutral limit recovers the actual interval algebras of the target, including any full-theory extension fields, together with real time and products. [Carrier](../research/universal-site.md) · [Vacuum construction and review](../research/reviews/rational-time-zero.md) · [Real time](../research/physical-time.md)

The sector result is stronger on the chiral side. One local interaction realises every puncture when every sector has trace-class heat, and the basic chiral construction already works with Möbius covariance. For full theories the centre match describes the supplied theory, while the vacuum construction uses copies of the unit on the neutral ring. Selecting a critical interaction from categorical input and transporting full-theory charges at punctures are open parts of the programme. [Chiral realisation](../research/chiral-realisation.md) · [Exact scope](inverse.md)

[Theorem L94](../research/uniform-inverse.md) and its [review](../research/reviews/uniform-inverse.md) state the exact hypotheses. The inverse theorem allows a sparse sequence of sizes, growing coupling strengths and interaction range logarithmic in sites. Its proof supplies a benchmark for what a successful direct limit must recover.

## The open conjecture

For every nontrivial unitary fusion category $\mathcal C$, choose a fixed generating object $Y$ containing the tensor unit, positive integers $k,q$ and a Hermitian word $h\in\operatorname{End}_{\mathcal C}(Y^{\otimes k})$ from the finite categorical data. **PR0** conjectures that one can make these choices by a uniform prescription so that all four conditions below hold on every sufficiently large multiple of $q$.

The interaction is independent of the ring length and is the same at every charge. One may block a fixed number of strands into a cell. Try a multiplicity-free site first. Choosing a continuum net, its energies or a different energy offset for every sector would change the problem. A full-sequence comparison of the labelled operators is a separate strengthening.

## The general criterion

Use one copy of each simple central label $p$. With $F$ the forgetful functor, take the joint Hilbert space and the scaled energy
$$K_N=\bigoplus_p\operatorname{Hom}(Fp,Y^{\otimes N}),\qquad D_N=N\left(\sum_j h_j-e_N1\right).$$
Here $h_j$ is the $j$th translate with the [annular seam convention](../research/annulus-lattice.md) and $e_N$ is the minimum of the unscaled sum in the unit puncture. Write $\Omega_N$ for its unit ground vector. Let $E_{m,N}$ be the Fourier mode of the same scaled local energy using phases $e^{2\pi i m j/N}$, including the subtraction at $m=0$. Thus $E_{0,N}=D_N$.

**1. Spectral control.** The scaled ground must be simple with a uniform positive gap on the whole sum. For $0<s\le1$ require $\log\operatorname{Tr}e^{-sD_N}\le C s^{-p_0}$ for fixed positive $C,p_0$. Upper-bound the lowest scaled energies of simple tensor generators of $Z(\mathcal C)$. In the trivial-centre case require a bounded second energy on the unit. Under the local preparation estimate [PR2](../research/reconstruction/vacuum.md) propagates the survival of generators to all simples.

**2. Local preparation.** On the full word algebra of a fixed proper arc $J$, let $R_{N,J}$ represent the restricted, normalised joint heat state at one fixed $b>0$. Let $S_{N,J}$ represent the restricted unit ground. Use ordinary traces on the matrix blocks. Require for every such $J$
$$\lim_{\epsilon\downarrow0}\liminf_{N\to\infty} \operatorname{Tr}\left(R_{N,J}^{1-\epsilon} S_{N,J}^{\epsilon}\right)=1.$$
Restrict first and take the size limit before decreasing the exponent. The [overlap criterion](../research/reconstruction/overlap.md) tests whether an event invisible in the vacuum can retain weight at bounded energy. The two states may still give different probabilities for ordinary local observations.

**3. Energy regularity.** Let $P_N(K)$ project onto scaled energies between zero and $K$. With one constant uniform over $K\ge1$, integer $m$ and all sufficiently large sizes, require
$$\|P_N(K) E_{m,N} P_N(K)\|\le C'(1+K+|m|)^2.$$
The [positive-time argument](../research/reconstruction/wave.md) permits large unfiltered outputs above the band. It uses no prior classification of primary fields.

**4. One time scale.** Find fixed $a,t,v>0$ with
$$\|(e^{-tD_N}-e^{-tv|m|})e^{-aD_N}E_{m,N}\Omega_N\|\longrightarrow0$$
for each fixed $m\ne0$, and require both $e^{-aD_N}E_{\pm1,N}\Omega_N$ to vanish in norm in the limit. The physical energy is $D_N/v$ in the convention of unit frequency per harmonic. In units of $D_N$, spatial speed in turns is $v/(2\pi)$. With the compressed bound, all these tests can be made with [one comparison of two Poisson profiles](../research/reconstruction/principle.md#3-one-positive-time-comparison).

**Conditional conclusion.** [PR1](../research/reconstruction/principle.md) gives joint subsequences with both conformal nets, physical products and time. The word net has the centre as its category of localised sectors. The chosen regular height operations supply the multiplication that identifies the original tensor category. [PR8](../research/reconstruction/inclusion.md) checks the indices and tensor order. The proof does not assume a braiding of $\mathcal C$.

## How to reduce the tests

In the reflection setting choose a symmetrically self-dual strand $u$ with $Y=u u$ generating the category. Take Hermitian heat-generating bonds $A_0,B_0$ on $u u$. Require the quarter turn of $A_0$ to be positive and annihilate the cup, and that of $B_0$ to be Hermitian. Put $A_0$ within each cell and $B_0$ across cells, using the density
$$h_j=-B_{0,j}-\tfrac12(A_{0,j}+A_{0,j+1}).$$
[PR10](../research/reconstruction/pressure.md) gives the finite turn, the weighted energy inequality and the following two cylinder tests. Let $F_z(N,T)$ be the trace of $\exp(-T\sum_j h_j)$ on puncture $z$, with microscopic time $T$. Write $W(N,T)=\sum_z d_z F_z(N,T)$ and $\mathcal D=\sum_i d_i^2$ over the ordinary simples. Find constants $b_+,b_->0$ for which
$$\liminf_N\frac{W(N,2b_+N)}{W(N,b_+N)^2}>\frac12,$$
$$\liminf_N\frac{F_1(2N,b_-N)}{\mathcal D F_1(N,b_-N)^2}>\frac12 .$$
The first ratio doubles time at fixed length. The second doubles length at fixed microscopic time. Use all sufficiently large even $N$ and $\mathcal D>1$. These bounds and the finite hypotheses supply tests 1 and 3. They leave the following local question and test 4. Outside this setting use the general conditions directly.

## First analytic target

Use the unit puncture alone, with normalised thermal state $\omega_{N,b}$ for $D_{1,N}$ at one fixed $b>0$. Choose a fixed arc shorter than half a turn. Let $P$ range over projections of the entire categorical word algebra on the arc and $\alpha_N$ be translation by $N/2$ cells. For each fixed $0<\delta<1/2$ seek a strictly positive lower bound independent of large $N$ and $P$,
$$\omega_{N,b}\big(P(1-\alpha_N(P))\big)\ge c_\delta \quad\text{when}\quad \delta\le\omega_{N,b}(P)\le1-\delta .$$

Under the preceding reflection and cylinder hypotheses this is equivalent to test 2. A missed physical component gives a stationary projection that can be read on arbitrarily small intervals of a longer unit ring. The exact half-turn may interchange two such projections. Taking their join removes this ambiguity. See the [transfer proof](../research/reconstruction/windows.md), [two-interval equivalence](../research/reconstruction/shared.md) and [half-turn refinement](../research/reconstruction/antipode.md).

**Route to try.** Control how much two different outer boundary states can affect an inner interval after crossing successive annuli in imaginary time. Identify where [A83](../research/height-shielding.md) uses the special ordering of heights. Retain the passage from probabilities to quantum amplitudes in [A84](../research/height-vacuum.md). The new estimate must work on coherent superpositions of paths. A uniform estimate on diagonal path events alone would leave this step open.

There are two equivalent targets under the same hypotheses. Show that on windows containing $o(N)$ cells the unit heat and the unit ground approach each other in functional norm. Or show that on two such windows centred at distinct fixed points the joint unit heat state approaches the product of its marginals in trace norm. A modulus tending to zero suffices. Existence of a general contraction estimate is open.

## How an argument can fail

**The vacuum response can miss a phase.** [PR15](../research/reconstruction/coexistence.md) has both strict ratios and the desired response at every harmonic. An additional bounded-energy state is orthogonal to any state prepared locally from the vacuum on a proper arc. A one-cell projection distinguishes it. A proposed general mixing hypothesis must explain why it excludes this case.

**The phases can be accessible at different speeds.** In [PR14](../research/reconstruction/families.md) a fixed number of independent Fibonacci layers passes the spectral and preparation tests. With unequal speeds the second harmonic already fails for every proposed common velocity. An argument for the local test still needs an independent estimate on propagation.

## The first trial beyond the ordinary cups

Use the [subfactor resolutions in PR19](../research/reconstruction/testbed.md#2-finite-inputs). Take the first interval on which Hermitian observables include directions orthogonal to the internal cups in categorical trace. For the original sites this takes two cells on $3^{ℤ_4}$ and $2221$, three on Asaeda–Haagerup and four on extended Haagerup. The last two examples each have only one new direction there.

Begin with $3^{ℤ_4}$ on $Y=1+\rho$. Label the noninvertibles $r_j=\alpha_j\rho$ and let $p_j$ project to $r_j$ in $Y^2$. The new channels are $r_1,r_2,r_3$. The choice in PR19 separates the order-two group index from the pair exchanged by inversion,
$$Z=p_2-\tfrac13(p_1+p_2+p_3).$$
Add $-\lambda Z$ on disjoint pairs of cells to the uniform negative cup sum. [PR20](../research/reconstruction/cut-bonds.md) keeps a single fine cup across each cut where positivity is needed. The terms between these cuts only need a Hermitian quarter turn. The same prescription works across the table with fixed blocking and no added states.

At zero field the [periodic calculation](../research/reconstruction/cup-cylinders.md) gives two unit states whose energy difference vanishes exponentially. On the sum of punctures, twelve states in [seven labels](../research/reconstruction/seven-punctures.md) form the low band. Closed heights contain thirteen because the multiplicities differ. Both original cylinder ratios tend to $1/(80+32\sqrt5)$. Even a field up to a sufficiently small constant times $N^{-1/2}$ leaves the [spatial comparison obstructed](../research/reconstruction/weak-channel.md).

At a fixed small nonzero field, the [change of the bulk energy per block](../research/reconstruction/channel-response.md) is bounded above and below in magnitude by positive multiples of $\lambda^2$. Both signs change the density measured on every low state. At large fields the [two effective bonds](../research/reconstruction/strong-channel.md) act on different sites. These estimates leave the individual splittings at scale $1/N$ undetermined.

### Measurements on the ordinary ring

For this category [PR31](../research/reconstruction/closed-test.md) allows all four tests to be made on ordinary closed heights. Denote the order-two symmetry of [PR29](../research/reconstruction/fewer-seams.md) by $U$. Its odd space consists of two copies of one tensor generator of the centre. Set $Z_N(b)=\operatorname{Tr}e^{-bD_N}$ on closed heights and use the same fixed field at every even blocked length. Seek a fixed $b>0$ with
$$\liminf_N Z_N(2b)/Z_N(b)^2>1/2,\qquad \liminf_N\operatorname{Tr}((1-U)e^{-bD_N})/(2Z_N(b))>0.$$
At zero field the two limits are $1/13$ and $6/13$. A substantial odd weight alone misses the extra vacua. The task is to get the lowest odd energy between two positive multiples of $1/N$ in microscopic units while the vacuum dominates the heat at a fixed aspect.

Complete the test by comparing all height measurements on shrinking intervals in the thermal state and the ground state, and by testing the vacuum wave profile. [PR30](../research/reconstruction/twisted-vacuum.md) explains why this suffices to rule out a second vacuum in the order-two twist. Such a vacuum would agree with the ordinary vacuum on each local region. Shifting one odd field through a period would then change the sign of a correlation that must stay the same. No fixed nonzero field has yet passed the four tests.

The [explicit matrix](../research/reconstruction/four-arms.md) has complex phases that survive every diagonal rephasing in the path basis. For the proposed splitting a successful limit has equal ray charges of at least one by [PR33](../research/reconstruction/repeated-labels.md). The [static response test](../research/reconstruction/ground-response.md) gives a lower threshold independent of velocity. The separate [chiral calculation at eight](order-four.html) imposes a different specification of the sectors. Its character vector is a target for a vertex algebra construction only.

Use $2221$ as a [known chiral control in one orientation](https://arxiv.org/pdf/1506.02606#page=11). For the larger Izumi–Xu examples, the [comparison in PR21](../research/reconstruction/matched-loops.md) changes the generalised Haagerup site to match the loop value of an order-16 near-group system. It separates what the vacuum energy measurements determine from what requires the full word operations and punctures.

## How to assess a candidate

Calibrate first on the [resolved cups below two](../research/uniform-conformal.md). [PR16](../research/reconstruction/minimal.md) gives the unmarked closed height net with its time on the entire sequence for Fibonacci and half-$E_8$. Compare [finite-group selection](../research/selection.md), which has a different mechanism. Use Haagerup as a test of a rule that extends past the ordinary cup range. An obstruction for a chosen site, sign or range leaves the general conjecture open.

For each family record which data determined the bond, what was proved uniformly in size and which states and operations were retained. If the goal is a single comparison with all charge labels and products, also test [PR17](../research/reconstruction/comparison.md) on the joint three-insertion tables. Equality of spectra alone cannot do this.

See the [next steps](../PLAN.md#next-analytic-steps), [status and reviews](../research/README.md) and [archived assessment](../archive/2026-12-18/programme.md).
