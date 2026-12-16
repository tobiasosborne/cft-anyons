# Parallel research plan

*Started 15 December 2026. Working aim and current handoff for cft-anyons.*

Can we transport a lattice charge through operator-algebraic renormalisation (OAR) and recover its localised representation, fusion and exchange? Run the charged, natural-chain and coset constructions in parallel. Seek existence first, then simplify the microscopic design. The long-term target is an OAR construction of a chiral net at central charge eight with the Haagerup double as its representation category.

## Current handoff

The coordinator updates this table when results land. Keep one row per project. Record the evidence, its limitation and the next question that can change the direction. Link the study or test and check its status in the [claim register](research/README.md). Pending work and conjectures must stay distinguishable from results. Use the dated notes below for decisions affecting several projects. Read [AGENTS.md](AGENTS.md) before allocating work.

| Project | Evidence and scope | Next decision |
|---|---|---|
| Lines | [L3](research/tube-paths.md) and [L6](research/tube-product.md) give the full finite tube algebra and its multiplicities. In Fibonacci a free seam-changing endpoint kills the disk. The [pinned string](research/golden-lines.md) can leave it. | The [T25 proposal](research/exceptional-endpoints.md) reaches exterior intertwiners by filtered packets. The [L7 selector](research/annular-selector.md) and [L8 programs](research/annular-programs.md) propose a single [marked interaction](research/annular-exceptional.md) on the actual puncture spaces. Audit the [moving mark](research/mobile-selector.md), [bare rotations](research/mobile-exceptional.md), [joint observables](research/mobile-observables.md) and [endpoint bounds](research/mobile-endpoints.md). Can separated products distinguish fusion multiplicities without inserting the answer? Check whether the [sparse construction](research/sparse-sweep.md) also preserves the interval algebra. |
| Boundaries | [L4](research/strip-junctions.md) gives three strip junctions and the exact boundary fusion spectrum. [Tests](tests/test_golden_strings.py) expose height mixing by unmodified ring gates. | Use the cut-preserving circuit as a baseline for strip ground-state transport. Separate boundary energies from the scaled gaps. |
| Charges | [W61](research/equivariant-flux.md) gives every flux heat character. The [W72 proposal](research/crossing-input.md) connects a finite crossing criterion to the full group double via [W62](research/flux-wavelet.md), [W64–W68](research/flux-index.md) and the [spin extension](research/spin-sectors.md). | With W62 and W64 checked, audit localisation, ordered exchange and exhaustion. Test the spin extension especially for odd-order groups with no parity element. The [hidden-basis test](tests/test_crossing_input.py) recovers the six elements of $S_3$ and a four-dimensional site. Check the general finite argument independently. |
| Paired chain | The [paired chain](notes/paired-chain.md) gives a physical net and trace. [W60](research/cluster-heat.md) controls the quartet probe in trace norm between positive heats. [L5](research/cluster-punctures.md) shows that the unchanged penalty retains only copies of the neutral bands. | Expand the [fixed-schedule proof guide](notes/paired-chain.md#one-proof-with-one-choice-of-sizes) into a self-contained paper. Design a seam that lets a nontrivial charge reach the ground band. |
| Tricritical | [T11](research/tricritical-orbits.md) gives six charge orbits. [T14](research/charged-locality.md) excludes a bounded local NS operator whose vacuum output stays in the closed positive-current kernel and carries a nonzero charge. Compression escapes this test. | Compute the commutator phase of the two singlet-preserving shifts. If it is trivial, compare matrix elements of a compressed bilinear at translated representatives and test descent to the quotient. |
| Cosets | [T12](research/branching-limit.md) proves the symmetric 21-slot heat limit. The asymmetric [T21 proposal](research/exceptional-chain.md) targets the half-$E_8$ double via [quartic penalties](research/wick-penalty.md), [affine kernels](research/exceptional-kernel.md) and [buffered lifts](research/wick-fusion.md). | The [T15](research/reviews/wick-penalty.md) and [T20](research/reviews/wick-fusion.md) spectral estimates passed review. Verify the tower, local extension and [sector identification](research/exceptional-double.md). Audit [T22–T24](research/exceptional-transport.md), especially the second filling bound, determinant sign and common observable quotient. The T10′ and T13 reviews still concern the separate symmetric model. |
| Stress | [R22](research/time-filter.md) suppresses the high-energy term. [R24](research/weak-locality.md) and [R25](research/local-mode-bounds.md) recover the brackets on energy eigenvectors from weak locality and the stated one-mode and vacuum assumptions. | Prove the low and intermediate window tests and the uniform one-mode estimates on the same chain. The Möbius input is still independent. |
| Wavelets | [F3–F5](research/ising-limit.md) transport all even NS states of the unit-charge Ising cup ring with two layers of width $O((\log N)^2)$. The whole Hilbert tower survives. The spin sector is absent. | Compare to the [golden fit](research/golden-refinement.md) on the same rescaled-energy criterion. Determine which seam supplies the Ising spin sector. |
| Probe | [H21](research/ten-leg.md) isolates the label-10 orbit. [H22](research/probe-seam.md) proposes its braid and rotation formula with a six-cell comparison on both mirror subspaces. | Review the source crossing and the cell-rotation phase. Then test [A6](research/annulus-fields.md) on the smaller module, with a justified normalisation. |
| Haagerup | [HJ2](research/haagerup-majorana.md) excludes the unextended Majorana kernel. The last tensor complement of [HJ3](research/haagerup-primes.md) has too many stresses. The [L17 proposal](research/net-annulus.md) takes a realisation of the double as input. | Test the [matrix approximation](research/net-matrices.md) on the charge-eight net. Reduce the input to finite field data. Distinguish an interval limit on energy labels from a coherent local refinement. |

## Review queue

**Handoff on 16 December 2026.** Reviews of [T14](research/reviews/charged-locality.md), [W62](research/reviews/flux-wavelet.md) [W64](research/reviews/flux-gauges.md), [T15](research/reviews/wick-penalty.md) and [T20](research/reviews/wick-fusion.md) are complete. T20 §4 is conditional on T16. The [register](research/README.md) records the scope and dependencies of each result.

| Order | Independent task | What would change the decision |
|---|---|---|
| 2 | [T17 · chiral spaces](research/reviews/exceptional-kernel.md) and [T18 · bounded operators](research/reviews/exceptional-net.md) | Check all Sugawara coefficients, the missing integral weights and the classification of the two reducing algebras. |
| 3 | [T16 · tower](research/reviews/wick-tower.md), [T19 · DHR category](research/reviews/exceptional-double.md) and [T21 · composition](research/reviews/exceptional-chain.md) | Check equality on the whole heat support, spatial orientation and exhaustion by product sectors. |
| 3a | [T22 · charges](research/reviews/exceptional-charges.md) and [T23 · fixed point](research/reviews/exceptional-split.md) | Check multiplicity one, spectator parity, bounded lifts and the opposite signs on spin seven. |
| 3b | [T24 · transport](research/reviews/exceptional-transport.md) and [T25 · endpoints](research/reviews/exceptional-endpoints.md) | Check the local quotient, intermediate projections, exterior intertwiners and norm control of the heat products. |
| 3c | [L7 · central test](research/reviews/annular-selector.md), [L8 · programs](research/reviews/annular-programs.md) and [L9 · marked ring](research/reviews/annular-exceptional.md) | Check the wrapped insertion, small-head gap, trace comparison and mark obstruction. |
| 3d | [L10 · motion](research/reviews/mobile-selector.md) and [L11 · annular heat](research/reviews/mobile-exceptional.md) | Check multi-mark exclusion, the small gap, staggering, the carrier through the cut and refinement. |
| 3e | [L12 · observables](research/reviews/mobile-observables.md) and [L13 · insertions](research/reviews/mobile-endpoints.md) | Check the exterior compression, cyclicity and the limits of the fusion and exchange tests. |
| 3f | [L14 · collecting head](research/reviews/mobile-sweep.md) and [L15 · sparse code](research/reviews/sparse-sweep.md) | Check all mark counts, the prefix restriction, the branch for rotations and the trace bound on the enlarged Hilbert space. |
| 3g | [L16 · local factors](research/reviews/net-matrices.md) and [L17 · common net](research/reviews/net-annulus.md) | Test the simultaneous approximation on adjacent cells and both operator inclusions. Try to make an extra observable survive on the actual ring. |
| 4 | [W65 · localisation](research/reviews/flux-double.md) and [W66 · exchange](research/reviews/flux-exchange.md) | Try to break line separation, strong additivity, the ordered product and label variance. |
| 5 | [W67 · exhaustion](research/reviews/flux-index.md) | Check the two conditional expectations, modular reflection, split and the applicability of the line index theorem. |
| 6 | [W68 · covariance](research/reviews/flux-covariance.md) | Check the common multiplier, lifts of double cones, stress signs and convergence on fixed words. |
| 7 | [W69 · spin extension](research/reviews/spin-extension.md) and [W70 · charges](research/reviews/spin-sectors.md) | Check identity insertion on unprepared details, the two complementary signs, the restriction of sectors and all wrapped products. |
| 8 | [W71 · spin covariance](research/reviews/spin-covariance.md) | Test common local phases on both parity blocks, including the spatial deck. |
| 9 | [W72 · crossing input](research/reviews/crossing-input.md) | Check the finite reconstruction independently, then the dual as annular source and the limits of the conditional statement. |
| 10 | [W63 · separating fluxes](research/reviews/flux-separation.md) | Check the wrapped two-packet measurement independently of the shorter line separation in W65. |
| 11 | [T10′ · row charges](research/reviews/row-charge.md) | Check the row bound and the periodic extremal line. This would identify the graded branching space, independently of any local fields. |
| 12 | [T13 · interval net](research/reviews/branching-net.md) | Check Wick locality and the graph domains, then Möbius covariance and both compression inclusions. |
| 13 | [H22 · probe seam](research/reviews/probe-seam.md) | Check the source crossing orientation, then the angular phase of the one-dimensional ten-leg line. |

W65–W68 on the mode spaces use W64. Their implementation on the specified wavelet tower also requires W62. The T13 operator proof can be checked before T10′ if the target is kept as a kernel.

## Decisions across projects

- **16 December 2026.** The [annular approximation](research/net-annulus.md) has a proposed upper inclusion using two exterior tests, on the moving mark and the charge flag. Its hypothesis already supplies the continuum net. Track finite specification, operator convergence and coherent refinement as separate questions.
- **16 December 2026.** The [collecting head](research/mobile-sweep.md) trades an arbitrary cyclic program for a local interaction. The [sparse schedule](research/sparse-sweep.md) restores logarithmic range at the price of enormous lattices. Use it as an existence test. The next step requires a two-sided proof for the algebras of intervals.
- **16 December 2026.** [L11](research/mobile-exceptional.md) restores cyclic invariance at a fixed blocking scale using [L10](research/mobile-selector.md). The common heat selects just one momentum of one mark. [L12](research/mobile-observables.md) uses the joint support in all sectors. [L13](research/mobile-endpoints.md) predicts an exact loss for disjoint unfiltered insertions and survival of filtered products. Keep an inserted braid distinct from exchange deduced by localisation.
- **16 December 2026.** [L9](research/annular-exceptional.md) proposes genuine annular heat sectors using a probe comparing two half-braidings. A fixed mark makes the local test fail at that point. On intervals away from it the vacuum quotient is proposed to work for every sector. This is a separate model from T21 and uses extra copies of the spin space.
- **16 December 2026.** [T22](research/exceptional-charges.md) changes zero-mode targets to select eighteen supports on one neutral ring. [T23](research/exceptional-split.md) tests the fixed points by a bounded observable. The neutral full turn remains trivial. Keep the scalar in [T24](research/exceptional-transport.md) separate from the annular rotation, and the global filters in [T25](research/exceptional-endpoints.md) separate from bare local fields.
- **16 December 2026.** [T21](research/exceptional-chain.md) changes the two affine constraints while retaining the 21-slot site and the hopping and triple word cost of T12. Its symmetry and spectrum are different. [T20](research/wick-fusion.md) lifts densities before squaring because W27 does not identify products on overlapping buffers. Audit this step independently of the continuum sector calculation.
- **16 December 2026.** [W62](research/flux-wavelet.md) and [W64](research/flux-gauges.md) fix the tower comparison on ordered excitation words. Preserve the endpoint scalars for a change of seam, even though they cancel at every intermediate space. The determinant convention fixes the winding sign. The estimates work for reducible faithful flavours with the parity element.
- **16 December 2026.** [W72](research/crossing-input.md) uses the dual as annular source to label outgoing charges. The proposed recognition test needs a unitary fibre functor. Half-$E_8$ has nonintegral dimensions, so keep its doubled target separate from this route. In [W69](research/spin-extension.md) distinguish ordinary spin insertion from retained CAR insertion. They differ on occupied details.
- **16 December 2026.** Audit the finite-group sector conjecture at the level of both operators and categories. [W65](research/flux-double.md) tests the missing point using bounded intervals. A representation of the circle net can fail a relation between two concrete presentations in the vacuum. [W66](research/flux-exchange.md) tests the variance forced by the lattice Hom spaces. Keep these questions separate from sector counting.
- **16 December 2026.** By [T14](research/charged-locality.md), a bounded operator in a fixed proper NS arc can reach only the vacuum pair if its output on the vacuum is already in the closed positive-current kernel. Keep the projections in the next test. A local action on the six-pair quotient would have to preserve its radical, which depends on the inter-copy phases.
- **15 December 2026.** Use the [Ising limit](research/ising-limit.md) as the positive test for whole-tower convergence. On Fibonacci, compare energy residuals as well as overlap. Select a pinned junction when testing the neutral disk, since a free endpoint kills it. The [six orbits](research/tricritical-orbits.md) give the target spectrum only after choosing representatives or changing the norm. The diagonal fields remain open.
- **15 December 2026.** [W59](research/equivariant-charges.md) and [L5](research/cluster-punctures.md) give different tests for the same programme. A parity-adjusted puncture can produce a genuine localised group charge. The unmodified one-species cluster penalty either removes a puncture or gives copies of the neutral representation, even on the growing stable span. Test charged transport before investing in a net identification for another locked model.
- **15 December 2026.** Start with the charged tower, the missing tricritical scalar and a stress regulator as the highest-priority analytic proofs. Pursue the finite algebra, the other discriminating tests and the paired-chain paper concurrently. Compare the composition of junctions before and after the physical projection. See the [programme assessment](notes/programme.md) for the reasoning.

## Four rounds, with independent starts

**1. Find the first place a proposal can fail.** Work in parallel on a finite junction identity, a free charged tower, a low-grade coset calculation, a stress regulator, a wavelet bound and a Haagerup generator test. Each should end in an exact example, an obstruction or a clearly isolated unknown. No project needs to wait for the nearest-neighbour scaling limit.

**2. Prove survival at finite energy.** Choose the normalisation, seam, time scale and energy subtraction before fitting. Test a nonzero vector, then a whole low-energy band. Failure of a sufficient test is inconclusive. An upper bound forcing escape to infinite energy is decisive.

**3. Transport operators and their products.** Compare adjacent scales on common states. Check junction compositions, adjoints, relative phases, endpoint support and leakage. Separate vector convergence from convergence of the states pulled back along the observable inclusions.

**4. Identify the physical theory.** Compare interval algebras, covariance and sectors. Show which fields generate the target and exclude extra fields. Only then ask for shorter interactions, cheaper wavelets or a simpler input rule.

## How to run the work

Start all ten first problems together when resources permit. Move each forward as soon as its own input is available. If effort is limited, put most of it into charged sectors, the missing tricritical scalar and the new stress prescription. Keep the finite calculations running alongside them.

At each round compare what survives on the physical space with what survives on the entire tower. If $P$ projects onto the support of the limiting heat, the difference between the two ways of multiplying bounded operators is
$$PXY P-PXPYP=PX(1-P)YP.$$
For $X=Y^*$ this detects leakage directly. A successful theory of charged endpoints may need a larger sum of sectors for $P$ than the neutral vacuum alone.

Keep a one-page record per question with the exact statement, weakest hypotheses used, one attempted counterexample and the decision it changes. Numerical checks should target a sign, multiplicity, leakage estimate or competing asymptotics. Submit proof claims to an independent reader. The [assessment](notes/programme.md) and [register](research/README.md) give the starting evidence. These milestones describe the intended experiments. The table above and register track their outcomes.

## Symmetry lines and physical boundaries

**Lines 1 · Complete the finite Fibonacci calculation.** Independently referee [L1](research/golden-lines.md). Use the full closed-path space, the neutral disk copy and the space twisted by a single Fibonacci line. Prove the loop projector identity, sliding through a seam, and the intertwining of a cut string under cup insertion and the overlapping gates. Track how much dressing is confined to each end. In the neutral space alone the loop can act by a scalar.

**Lines 2 · Recover the tube action.** Construct the junction maps between twisted spaces and verify multiplication, adjoints and the two fusion channels of a pair of lines. Test the decomposition with multiplicities $\dim\operatorname{Hom}(Fz,d)$ for seam $d$ and central puncture $z$, with $F$ the forgetful functor. Require agreement with the physical translation and arc actions. If only dimensions agree, determine which choice of seam or orientation fails. Do not equate the closed-loop algebra with the whole tube algebra.

**Lines 3 · Transport endpoints.** Retain both free endpoint indices before choosing a junction. Derive a wavelet intertwiner for each allowed junction and its adjoint, then test products in both fusion orders. Transfer this construction to the solvable charged model in the charge project. In the golden chain check which endpoint pairs retain weight at positive heat time. A nonzero unscaled norm alone is insufficient.

**Boundaries 1 · Start strips immediately.** For a right module category $\mathcal{M}$ use interval spaces $\operatorname{Hom}_{\mathcal{M}}(v,u\triangleleft Y^{\otimes L})$. In the regular Fibonacci module a $\tau$ line takes $1$ to $\tau$ and takes $\tau$ to either $1$ or $\tau$. Write the three junctions and verify their associativity. For general modules distinguish the acting category from its category of module endofunctors.

**Boundaries 2–3 · Turn the selection rules into boundaries.** First solve an open free chain with explicit end terms. Separate the bulk energy, boundary self-energies and $1/L$ gaps by one consistent convention. Build a boundary refinement and recover a strip character and a boundary-changing matrix element. Then try the regular Fibonacci strip and one nonregular example such as the [Potts module](research/scope.md). If two end terms on the same module lead to different spectra, make the end interaction part of the input.

**Numerical check.** On small rings compare [the line contraction](scripts/golden_strings.py) with direct recoupling, including a cut that crosses the seam. A pinned junction taken around the circle is a useful negative control for a freely closed line.

**First joint result.** Give the same junction two descriptions, as a change of boundary label on an interval and as a cut string on the ring. Glue two intervals and compare the resulting channel projectors with the tube calculation. If they disagree, the problem is already finite dimensional. Resolve it before adding a boundary scaling hypothesis.

## A solvable charged tower and the first paper

**Charges 1 · Keep the charge before taking invariants.** Start from [W50](research/symmetry-hopping.md) for the dihedral and quaternion groups of order eight. The full fermionic wavelet is equivariant. On each irreducible charge $\rho$, try to pass from the lattice multiplicity space $\operatorname{Hom}_G(\rho,\mathcal{F}_n)$ to its continuum counterpart. First resolve the central involution, fermionic parity, the half-braiding and the sign of a full turn. Check the even and odd cases against W23. Give all sectors one vacuum subtraction.

**Charges 2 · Show the charges survive.** Establish convergence of heat, spatial translations and the action of invariant interval observables on each candidate space. Construct localised charge creation maps, possibly as limits of string endpoints, and show equivalence to the vacuum representation outside the chosen interval. If an isotypic space survives spectrally but cannot be localised, report a representation result and isolate the failure of transportability.

**Charges 3 · Recover a piece of the tensor category.** Fuse two copies of the two-dimensional charge. Identify all four character channels, including their intertwiners. Determine the exchange on the singlet and separate the fermion sign from the distinction between real and quaternionic representations. Compare the resulting associativity and exchange with the explicit finite data. State the actual tensor or braided subcategory obtained. The full double also requires the flux sectors and a completeness argument.

**Paired chain 1 · Consolidate the paired chain independently.** Assemble the fixed-range model with a single doubling schedule. The proof should expose the [gap transfer](research/hopping-gap.md), the [common phase](research/dimer-tower.md), the full-ring [heat trace](research/dimer-character.md), and the [sector-changing unitary](research/dimer-twist.md) in one convention. Reproduce the local net and the two-site field before adding other ratios. This is the first paper to prepare for external scrutiny.

**Paired chain 2 · Test how much of a field survives.** Upgrade [the quartet probe](research/cluster-probe.md) from fixed-label matrix elements to uniform estimates between positive heat times, using the [paired-chain proof](research/dimer-matrix.md) as a control. Seek a common energy bound for smeared products. If the bound fails, identify which fields only exist as forms. Use this distinction in the endpoint programme.

**Numerical check.** Recover the known weight-one multiplicities one and three before testing charged fusion. A program that sees identical answers in the two models has discarded the distinguishing data.

**First joint result.** Use the paired chain’s local change of spin structure to calibrate the criterion for an operator moving between sectors. Then demand the same estimates for a nontrivial group charge. The spin-structure swap is a control for the analysis. It does not by itself implement the charge of a noninvertible particle.

## Two independent coset problems

**Tricritical 1 · Find the missing tricritical scalar.** Keep the [six-flavour model](research/tricritical-fib.md) as the vacuum control. In a separate calculation classify the joint positive-mode highest spaces before setting all number and spin zero modes to zero. Test the four-flavour block first. A lowest fermion with spin and colour both doublets has the candidate chiral weight
$$\frac12-\frac3{20}-\frac3{16}-\frac18=\frac3{80}.$$
Track both fermion parities, the other chirality and the multiplicity left by the current action. The existing [vacuum kernel](research/tricritical-currents.md) excludes this weight by construction.

**Tricritical 2 · Engineer a local sector selection.** Pair the two chiral candidates to give one scalar of energy $3/40$. Realise the subtraction of the current energy and the pairing locally, with an energy floor uniform in size after scaling. Simply removing a constraint leaves the wrong free energy. If the scalar is accessible only through a seam, work in the appropriate defect space first.

**Tricritical 3 · Build the extension.** Produce a local lattice operator coupling that scalar to the vacuum and verify the corresponding stress relations on a common domain. Extend to the other four nonvacuum weights, check all six diagonal multiplicities and identify the enlarged local algebras. A character with the six right terms is an intermediate milestone.

**Cosets 1 · Test the general rule immediately.** For [T8](research/branching-coset.md), half-$E_8$ with $a=b=x$ predicts $m=3$ and levels $1,3,3$ with diagonal level seven. Compute the full joint kernel at the first grades and compare with the candidate coset character. Look for three chiral weight-two states, including two outside the stress line. Check the periodic zero-mode offsets of the three blocks of sizes $3,9,9$.

**Cosets 2–3 · Establish the second example.** If the counts pass, generalise the fusion gap and trace estimates to 21 slots per cell. Prove the common-phase wavelet estimate, construct local representatives of the additional coset fields and prove equality of interval nets. A mismatch separates a wrong kernel from a missing local generator. Only then generalise by stating a sufficient condition on the branching data. The $22/5$ prediction and the diagonal tricritical extension can succeed or fail independently.

**Numerical check.** Use exact linear algebra on small grades. Compare the full fermion kernel with a separate numerator and denominator calculation before attempting a large chain.

**First joint result.** Extract a general theorem taking a specified finite list of current multiplets and uniform control of the discarded heat trace to a physical representation on the wavelet tower. Test it on the existing [tricritical vacuum](research/tricritical-oar.md). If the proof uses the absence of other integral weights below central charge one, isolate that argument and replace it before applying the theorem to half-$E_8$.

## The natural chains need two new estimates

**Stress 1 · Change the stress prescription.** [R21](research/flux-obstruction.md) obstructs the raw first vacuum moment of normalised linear bond filters on both the golden and negative half-$E_8$ chains. Start with a smooth compactly supported time average of a bond density $e_j$, using the unscaled Hamiltonian $S$,
$$e_j^{(r)}=\int f(t)e^{irtS}e_j e^{-irtS}\,dt,$$
where $\int f=1$, $r\to\infty$ and $r/L\to0$. Prove preservation of the sum, control of the spatial truncation and the action on each fixed rescaled-energy window. The crucial range is between energies of order $1/L$ and $1/r$ in microscopic units.

**Stress 2 · Test products in the correct order.** As a separate diagnostic insert a projection below rescaled energy $\Lambda$ between successive modes. Take $L\to\infty$ first and $\Lambda\to\infty$ second. Check the vacuum targets zero and $2c$ at modes one and two, with the velocity fixed independently. Compare the time average against these products. A discrepancy directs attention to the intermediate-energy tail. A pass still requires the wave equation, domain bounds and locality for the modified prescription. Recheck the hypotheses of [R9](research/two-bounds.md) for growing support.

**Wavelets 1 · Start wavelet transport in parallel.** Use the free Ising example to calibrate the width problem. On Fibonacci use the [overlapping rotations](research/golden-refinement.md) and include at least one band selected by an open string. Try growing widths, including $L^\beta$ with $0<\beta<1$. The [lower bound](research/seam-conditioning.md) concerns vacancy insertion with local conjugated tests. It gives no sufficient width.

**Wavelets 2 · Build a tower.** Fix velocity and align phases across sectors. On every fixed band seek summable errors along doublings for transporting vectors and intertwining the rescaled Hamiltonians. Include a growing common window as the stronger target. If pure-state transport fails, test convergence of lifted local expectations and positive-time matrix elements in their own GNS representation. Establish nonzero low-energy weight and control lost heat separately.

**Numerical check.** On small rings compare exact band projectors, signed field amplitudes and rescaled residuals at held-out sizes. Keep one excitation entirely outside the fit. Large vacuum fidelity with a growing energy residual fails this design criterion. The stress and wavelet problems meet only when their estimates hold on the same states.

**First joint result.** With $V_L$ the step isometry and $\Pi_{L,E}$ a band below fixed rescaled energy $E$, seek a summable bound along doublings on
$$\|(K_{2L}V_L-V_LK_L)\Pi_{L,E}\|.$$
Also bound the part of the corresponding fine band missed by the image. Test cutoffs away from limiting levels. These conditions address dynamics and missing states separately. Local products and the physical net remain to be identified.

## Half-E8, Haagerup and the final comparison

**Probe 1 · Look where the energy bonds cannot see.** The negative half-$E_8$ and $A_{29}$ chains agree on the vacuum bond words. Use the independent [three-cell probe](research/field.md). Fix its spin, velocity and normalisation before measuring. For the resulting vector define $M_L(b)=\langle v_L,e^{-bK_L}v_L\rangle$, with $K_L$ the rescaled ground-subtracted energy. Try to prove for some fixed $b,t,E>0$ that $M_L(b)$ stays bounded and
$$\liminf_L[M_L(b+t)-e^{-tE}M_L(b)]>0.$$
By [A6](research/annulus-fields.md) this would prove survival below $E$. Use the paired probe as a control. An inconclusive lower bound justifies testing other independent directions or an upper bound on escape.

**Probe 2 · Resolve the surviving field.** If it survives, determine its angular character, descendant tower and action of the lines $x,t$. Compare the proposed height-model spectrum with these data. Keep this chain, the T8 coset and the central-charge-eight double target separate. Test inverse annulus inequalities only with independently prepared columns.

**Haagerup 1 · Give Haagerup a concrete task from the outset.** Take the proposed $(3,13)$ affine levels as a first target. Seek microscopic representatives for the six currents and the weight-two $(1,7)$ multiplet. Check their zero-mode actions and first operator products. [HJ1](research/haagerup-current-test.md) excludes the unextended number-preserving bilinear kernel with total number gauged and inherited grading. A missing multiplet rules out that parent. Test an extension or another parent before designing a large wavelet.

**Haagerup 2–3 · Join the results.** Use the tricritical extension as a rehearsal for adding fields, the finite-group tower for charged transport and the Fibonacci tube calculation for junctions. For a surviving Haagerup candidate construct one noninvertible line, two junctions and their fusion maps. Prove survival and local reconstruction before attempting all sectors. A full theory carrying Haagerup symmetry and a chiral net with representation category equal to the double require separate identifications.

**Final decision.** The decisive experiment is to compare composing two junctions before refinement with refining them separately and composing on the physical space. If the two disagree, measure the contribution through its orthogonal complement. If they agree for the generating junctions with controlled products, proceed to associativity, exchange, locality and completeness. This is the test I would use to decide whether the programme is recovering the categorical input.
