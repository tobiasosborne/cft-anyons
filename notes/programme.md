# Conformal dynamics from fusion data

*Analytic programme · 22 December 2026*

The objective is **direct physical reconstruction**. We want an interaction obtained from the category before we know which conformal field theory it produces. The [overview](overview.html) introduces the two local algebras.

**Only analytic results for arbitrary unitary fusion categories count towards the current problem.** An example or a subclass, $\operatorname{Rep}G$ included, counts as no progress and receives no further work. The special cases on this page are background.

**The order of work is fixed point first.** The leading unknown is a family of positive, reflection-positive Euclidean transfer data with charged insertions. Construct a genuine conformal fixed point from the categorical data by a Wilsonian existence argument, then read out the local dynamics and operations. In one step fine-graining defines the theory up to a UV cutoff, a change of scale moves details above it, and integrating them out returns to the same reference variables. The step is then repeated. The unknown is the transfer data or a family closed under the step, including returns and closed and marked amplitudes when needed. The open gaps are a nonempty domain that the change of scale preserves, compactness, control of the insertions, nontriviality and the charges, exclusion of massive and coexisting solutions, and the readout. A Hamiltonian prescribed in advance does not fill them. How one actual fixed theory rather than an average over scales can exist (PR152) has no accepted result. Independent analytic attempts at the whole problem run beside it.

**The joint vacuum test comes first.** [PR151](../research/reconstruction/vacuum-return/README.md) holds for every nontrivial unitary fusion category. Take positive finite-dimensional transfers $T_{p,n}$ whose traces are exchanged exactly by the categorical quarter turn, along one orbit of doubled sizes. With $\lambda_n=\|T_n\|$ and $K=2^J$, $J\ge1$, put
$$1+\varepsilon_n=\frac{\operatorname{Tr}T_{1,n/2}^{n}}{\lambda_n^{n/2}},\qquad \pi_n(K)=\frac{\operatorname{Tr}T_{1,2Kn}^{n}}{\mathcal D(\operatorname{Tr}T_{1,Kn}^{n})^2}.$$
If $\varepsilon_n$ is bounded, then $\liminf_n\pi_n(K)>\frac12$ for some fixed $K$ is equivalent to a simple joint ground in every closed spectral limit. Every sector is then infinite dimensional, with log heat of order $1/b$. The result compares spectra at dyadic aspects. It identifies no retained variables, treats no marks, and does not exclude a scale cycle or a component at positive energy. The missing argument is why some rule from arbitrary categorical data passes with uniform slack and bounded $\varepsilon_n$. [Scope and missing argument](../PLAN.md#the-joint-vacuum-test)

**Closed traces can be solved and do not decide locality.** [PR153](../research/reconstruction/rectangular-traces/README.md) meets the closed trace inputs of PR149 RT3 for every nontrivial unitary fusion category. The multiplicities are ordinary integers, the joint ground is simple and lies in the unit puncture, and the turn is exact at every aspect. The spectra are designed from supplied Gaussian costs or theta series and have no spatial content. [PR154](../research/reconstruction/rectangular-traces/README.md#how-it-fits-pr149) places such traces on an engineered nonlocal record with an exact marked return, duality and a direct cone. The turned cone fails there at every constant. So the closed traces select no theory, and propagation needs a further property of the marks. PR153 does not supply the finite-dimensional local transfers of PR151. The next construction has to obtain the transfer, the vacuum representation and the marked operations from one local rule. [Scope](../PLAN.md#what-closed-traces-leave-open)

**Background on restricted classes.** [PR148](../research/reconstruction/transfer-existence/README.md) constructs a conformal fixed point for untwisted finite abelian input, with supplied lifts, Gaussian costs, stiffness and subtraction. It fills the first four gaps for the listed seeds, with a quarter turn on scalar traces only. The chosen quadratic costs depend only on differences and omit vortices, so mass terms and vortices are excluded by assumption. The simple vacuum and the levels proportional to the inverse circumference are computed within that family. Time acts conformally on the actual charged letters, with each ray charge equal to the number of cyclic factors. No finite site or interaction is read off. [PR150](../research/reconstruction/branching-return/README.md) is a closed calibration for $\operatorname{Rep}G$ with a free bulk, a chosen zero and slope and a chosen density. Its channel test does not detect intrinsic branching, and it supplies no mechanism for another category.

**What a fixed point would give.** [PR149](../research/reconstruction/transfer-readout/README.md) is a conditional readout. An exact marked return has one generator, and matched turned traces with a simple unit ground force all charges and the heat growth. A conformal vacuum net needs duality, a turned cone for the marks and a local density. The [turned cone and the density](../PLAN.md#what-a-readout-needs) have not been shown for any constructed record. [Fixed point first](../PLAN.md#fixed-point-first) · [Handoff](../PLAN.md#current-handoff)

The tests on this page apply to an interaction once it has been supplied or read off. The [uniform repair question](../PLAN.md#small-implies-near) concerns small defects between an interaction and its refinement maps. It needs a first approximation, for which no general rule is known.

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

**1. Spectral control.** The scaled ground must be simple with a uniform positive gap on the whole sum. For $0<s\le1$ require $\log\operatorname{Tr}e^{-sD_N}\le C s^{-p_0}$ for fixed positive $C,p_0$. For nontrivial inputs, [PR137](../research/reconstruction/charged-recovery/survival.md) derives bounded lowest energies in all punctures from the joint gap and heat growth alone. [PR59](../research/reconstruction/order-quantization.md) is the earlier result, which also assumes preparation. The gap does not imply the heat bound, by [PR140](../research/reconstruction/gap-heat/README.md). The trivial case retains its separate vacuum excitation condition.

**2. Local preparation.** On the full word algebra of a fixed proper arc $J$, let $R_{N,J}$ represent the restricted, normalised joint heat state at one fixed $b>0$. Let $S_{N,J}$ represent the restricted unit ground. Use ordinary traces on the matrix blocks. Require for every such $J$
$$\lim_{\epsilon\downarrow0}\liminf_{N\to\infty} \operatorname{Tr}\left(R_{N,J}^{1-\epsilon} S_{N,J}^{\epsilon}\right)=1.$$
Restrict first and take the size limit before decreasing the exponent. The [overlap criterion](../research/reconstruction/overlap.md) tests whether an event invisible in the vacuum can retain weight at bounded energy. The two states may still give different probabilities for ordinary local observations. Under the first test, one arc at one temperature suffices by [PR137.8](../research/reconstruction/charged-recovery/component.md#9-preparation-and-the-hidden-part).

**3. Energy regularity.** Let $P_N(K)$ project onto scaled energies between zero and $K$. With one constant uniform over $K\ge1$, integer $m$ and all sufficiently large sizes, require
$$\|P_N(K) E_{m,N} P_N(K)\|\le C'(1+K+|m|)^2.$$
The [positive-time argument](../research/reconstruction/wave.md) permits large unfiltered outputs above the band. It uses no prior classification of primary fields.

**4. One time scale.** Find fixed $a,t,v>0$ with
$$\|(e^{-tD_N}-e^{-tv|m|})e^{-aD_N}E_{m,N}\Omega_N\|\longrightarrow0$$
for each fixed $m\ne0$, and require both $e^{-aD_N}E_{\pm1,N}\Omega_N$ to vanish in norm in the limit. The physical energy is $D_N/v$ in the convention of unit frequency per harmonic. In units of $D_N$, spatial speed in turns is $v/(2\pi)$. With the compressed bound, all these tests can be made with [one comparison of two Poisson profiles](../research/reconstruction/principle.md#3-one-positive-time-comparison).

**Conditional conclusion.** [PR1](../research/reconstruction/principle.md) gives joint subsequences with both conformal nets, physical products and time. The word net has the centre as its category of localised sectors. The chosen regular height operations supply the multiplication that identifies the original tensor category. [PR8](../research/reconstruction/inclusion.md) checks the indices and tensor order. The proof does not assume a braiding of $\mathcal C$.

## How to reduce the tests

In the reflection setting choose a symmetrically self-dual strand $u$ with $Y=uu$ generating the category. The internal heat bond must turn to a positive operator annihilating the cup, and the cut bond must have a Hermitian turn. The older two-cylinder route supplies spectral and energy control. The unit-ring route instead uses strict unit purity, preparation, wave and a fixed pair with absolute order below $\log 2$. With the same ground subtraction and time units in all punctures, the latter route supplies the joint gap and survival without measuring charged heats. [PR10](../research/reconstruction/pressure.md) · [Consolidated unit-ring tests](../research/reconstruction/neutral-reconstruction.md). If preparation and purity have the full even schedule, the order and static response tests may be checked on an unbounded even schedule for a conclusion on that schedule. [Schedule supplement](../research/reviews/reconstruction/velocity-schedules.md) · [Order and survival](../research/reviews/reconstruction/order-cross-check.md)

## Integrating out fluctuations

The [existence of a fixed point](../PLAN.md#fixed-point-first) concerns the transfer data themselves. The estimates below are tools that start from a supplied Hamiltonian. The [clock](../research/reconstruction/clock/README.md) and [Wilsonian](../research/reconstruction/rg/README.md) studies of 22 December are reviewed in the scopes of the [claim register](../research/README.md), apart from part of PR118. The Hamiltonian supplies the physical clock rate and the same interaction in all punctures. Its imaginary-time transfer can be read across space by the [quarter turn](../research/turned-strip.md#5-is-the-turned-heat-positive-for-all-times). The [matrix product operator](../research/reconstruction/rg/wilson.md) retains the number and times of events crossing each cut. The [two-direction construction](../research/reconstruction/rg/scale.md) contracts and compresses both boundaries. The spaces it retains can grow with the size of the ring.

Two different estimates are needed. To integrate fluctuations **on one ring**, compare the resulting transfer with the heat of the original Hamiltonian. To compare **different rings**, fix $b>0$ and use the square root $B_n=e^{-bD_{1,n}/2}/\sqrt{\operatorname{Tr}e^{-bD_{1,n}}}$ of the normalised unit heat state. For an isometry $V$ from $n$ to $qn$ cells the loss is
$$1-\operatorname{Tr}(B_n V^* B_{qn} V).$$
Use the full fine-ring normalisation before compression. The identity of [A15 §2](../research/annulus-overlap.md#2-diagnosing-a-bad-step) separates the error inside the image, the defect of multiplication and the omitted thermal weight. [L88 §1](../research/filter-defect.md#1-loss-through-successive-projections) explains how the defects accumulate.

For the [fixed point criterion](../PLAN.md#the-comparison-between-sizes) keep the reflection condition, bounded unit heat at one aspect and a uniform joint gap on all sufficiently large even rings. Test the mean loss for $q=2,3$ on expanding grids of sizes. A vanishing lower mean would fix the sector spectra in both orientations on a subsequence. That estimate has yet to be proved from a categorical choice of interaction. [PR136](../research/reconstruction/scale-selection/response.md) gives a signed test on each ring separately with the same kind of conclusion, also unproved for a new interaction. Testing only the unit space does not identify the maps on charged operations.

## The preparation test

The unit preparation test can be made with shrinking windows or a projection on a fixed short arc and its exact half-turn. The preliminary reflection and unit heat estimates are on all large even rings; the half-turn alone may use multiples of 40. [PR67](../research/reconstruction/thermal-preparation.md) instead tests a full interval trace-norm difference of the unit heats at two fixed temperatures, together with the unit purity. Squaring occurs on the global density before restriction. [PR43](../research/reconstruction/annular-preparation.md) gives a conditional annular estimate for the preparation problem. Under more general non-reflecting interactions, retain the joint preparation and energy assumptions of [PR47](../research/reconstruction/neutral-pair.md#4-a-criterion-beyond-reflected-bonds).

## How an argument can fail

**The vacuum response can miss a phase.** [PR15](../research/reconstruction/coexistence.md) has both strict ratios and the desired response at every harmonic. An additional bounded-energy state is orthogonal to any state prepared locally from the vacuum on a proper arc. A one-cell projection distinguishes it. A proposed general mixing hypothesis must explain why it excludes this case.

**The phases can be accessible at different speeds.** In [PR14](../research/reconstruction/families.md) a fixed number of independent Fibonacci layers passes the spectral and preparation tests. With unequal speeds the second harmonic already fails for every proposed common velocity. An argument for the local test still needs an independent estimate on propagation.

## The first trial beyond the ordinary cups

*Record only. No further work on these examples is planned.*

Use the [subfactor resolutions in PR19](../research/reconstruction/testbed.md#2-finite-inputs). Take the first interval on which Hermitian observables include directions orthogonal to the internal cups in categorical trace. For the original sites this takes two cells on $3^{ℤ_4}$ and $2221$, three on Asaeda–Haagerup and four on extended Haagerup. The last two examples each have only one new direction there.

Begin with $3^{ℤ_4}$ on $Y=1+\rho$. Label the noninvertibles $r_j=\alpha_j\rho$ and let $p_j$ project to $r_j$ in $Y^2$. The new channels are $r_1,r_2,r_3$. The choice in PR19 separates the order-two group index from the pair exchanged by inversion,
$$Z=p_2-\tfrac13(p_1+p_2+p_3).$$
Add $-\lambda Z$ on disjoint pairs of cells to the uniform negative cup sum. [PR20](../research/reconstruction/cut-bonds.md) keeps a single fine cup across each cut where positivity is needed. The terms between these cuts only need a Hermitian quarter turn. The same prescription works across the table with fixed blocking and no added states.

At zero field the [periodic calculation](../research/reconstruction/cup-cylinders.md) gives two unit states whose energy difference vanishes exponentially. On the sum of punctures, twelve states in [seven labels](../research/reconstruction/seven-punctures.md) form the low band. Closed heights contain thirteen because the multiplicities differ. Both original cylinder ratios tend to $1/(80+32\sqrt5)$. Even a field up to a sufficiently small constant times $N^{-1/2}$ leaves the [spatial comparison obstructed](../research/reconstruction/weak-channel.md).

At a fixed small nonzero field, the [change of the bulk energy per block](../research/reconstruction/channel-response.md) is bounded above and below in magnitude by positive multiples of $\lambda^2$. Both signs change the density measured on every low state. At large fields the [two effective bonds](../research/reconstruction/strong-channel.md) act on different sites. The bulk estimates leave the individual splittings at scale $1/N$ undetermined. [PR46](../research/reconstruction/field-controls.md) excludes a fixed but unquantified neighborhood of the cup point when the cut stays fixed. At large fields the compressed heat estimates in [PR53](../research/reconstruction/compressed-dynamics.md) remain the decisive test.

### Measurements on the ordinary ring

For this category [PR31](../research/reconstruction/closed-test.md) allows all four tests to be made on ordinary closed heights. Denote the order-two symmetry of [PR29](../research/reconstruction/fewer-seams.md) by $U$. Its odd space consists of two copies of one tensor generator of the centre. Set $Z_N(b)=\operatorname{Tr}e^{-bD_N}$ on closed heights and use the same fixed field at every even blocked length. Seek a fixed $b>0$ with
$$\liminf_N Z_N(2b)/Z_N(b)^2>1/2,\qquad \liminf_N\operatorname{Tr}((1-U)e^{-bD_N})/(2Z_N(b))>0.$$
At zero field the two limits are $1/13$ and $6/13$. A substantial odd weight alone misses the extra vacua. The task is to get the lowest odd energy between two positive multiples of $1/N$ in microscopic units while the vacuum dominates the heat at a fixed aspect.

Complete the test by comparing all height measurements on shrinking intervals in the thermal state and the ground state, and by testing the vacuum wave profile. [PR30](../research/reconstruction/twisted-vacuum.md) explains why this suffices to rule out a second vacuum in the order-two twist. Such a vacuum would agree with the ordinary vacuum on each local region. Shifting one odd field through a period would then change the sign of a correlation that must stay the same. No fixed nonzero field has yet passed the four tests.

The [explicit matrix](../research/reconstruction/four-arms.md) has complex phases that survive every diagonal rephasing in the path basis. For the proposed splitting a successful limit has equal ray charges of at least one by [PR33](../research/reconstruction/repeated-labels.md). The [static response test](../research/reconstruction/ground-response.md) gives a lower threshold independent of velocity. The separate [chiral calculation at eight](order-four.html) imposes a different specification of the sectors. Its character vector is a target for a vertex algebra construction only.

Use $2221$ as a [known chiral control in one orientation](https://arxiv.org/pdf/1506.02606#page=11). For the larger Izumi–Xu examples, the [comparison in PR21](../research/reconstruction/matched-loops.md) changes the generalised Haagerup site to match the loop value of an order-16 near-group system. It separates what the vacuum energy measurements determine from what requires the full word operations and punctures.

## How to assess a candidate

The older studies calibrated on the [resolved cups below two](../research/uniform-conformal.md). This is background and no longer a step of the programme. [PR16](../research/reconstruction/minimal.md) gives the unmarked closed height net with its time on the entire sequence for Fibonacci and half-$E_8$. The [group-theoretical prescription](../research/reconstruction/group-theoretical.md) and the [untwisted group chains](../research/reconstruction/group-transport.md), use a different mechanism. A rule must work for every unitary fusion category. An obstruction for a chosen site, sign or range leaves the general conjecture open.

For each family record which data determined the bond, what was proved uniformly in size and which states and operations were retained. If the goal is a single comparison with all charge labels and products, also test [PR17](../research/reconstruction/comparison.md) on the joint three-insertion tables. Equality of spectra alone cannot do this.

See the [next steps](../PLAN.md#next-analytic-steps), [status and reviews](../research/README.md) and [archived assessment](../archive/2026-12-18/programme.md).
