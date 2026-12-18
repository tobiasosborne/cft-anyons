# What survives the continuum limit?

> **Historical document from 18 December 2026.** See the [archive guide](README.md) and [current handoff](../../PLAN.md).

*Programme assessment · 17 December 2026*

Which parts of a lattice construction can we reuse when we change the category, the target theory or eventually the spatial dimension? Our first tests are in $1+1$ dimensions. We can specify local Hamiltonians and observable embeddings, then identify a conformal net on the part of the limit Hilbert space that survives at finite energy. The hard question is how the lattice determines the fields, their products and their dynamics.

## What changed in the first round

**The group model reaches charged representations.** The [parity-dependent puncture](../../research/equivariant-charges.md) and [local packets](../../research/charge-packets.md) recover group fusion and graded exchange. The singlet in the square of the two-dimensional odd charge has opposite exchange signs for the dihedral and quaternion examples. The [general flux calculation](../../research/equivariant-flux.md) gives heat characters. A claim about all fluxes as localised sectors would require more.

**Fibonacci now has a precise multiplicity problem.** The [six charge orbits](../../research/tricritical-orbits.md) contain all six desired weights, but each orbit is infinite. An orbit quotient is one [proposed route](../../research/charged-locality.md). Its local action is open. The [half-$E_8$ test](../../research/branching-limit.md) reaches a heat limit with three states of energy two in each chirality. Identifying its full local net also awaits review.

**The natural-chain tests have a control.** The [Ising cup wavelet](../../research/ising-limit.md) transports the entire even antiperiodic space. On the Fibonacci and half-$E_8$ chains the [local time filter](../../research/time-filter.md) removes one high-energy obstruction and isolates a different test at intermediate energies. Neither the filter nor the control establishes the golden-chain limit.

**The full Haagerup example now tests the whole construction.** Given the chiral theory and its twelve sectors, the [diagonal extension](../../research/net-diagonal.md) puts all twelve matched pairs in one Hilbert space. Local fields pass between the pairs. The [state refinements](../../research/haagerup-vector.md) let the actual ring Hamiltonians evolve these fields on the physical space. The result is conditional on the [external chiral inputs](../../research/haagerup-annulus.md). It uses sparse sizes, growing couplings and a choice of continuum theory.

The [live plan](PLAN.md) tracks later results, next tests and pending reviews.

## What to consolidate

**Use the paired chain as a lemma.** Trace the fixed microscopic interaction all the way to a local field measured on two sites. Identify where the proof needs a pair, where a larger neutral cluster works and where the physical projection affects products. The [Fibonacci construction](../../notes/tricritical.html) tests a different interaction whose range depends on the system size.

**Test what the category controls.** In a solvable finite-group model we can follow a localised charge and measure its exchange. In the tricritical model we still want the lowest nonvacuum scalar. The first test asks how lattice charges become representations. The second asks how local fields connect representations.

**Keep the nearest-neighbour chains as an independent test.** On the golden chain, wavelet width and the definition of the stress tensor are separate problems. The new [vacuum moment obstruction](../../research/flux-obstruction.md) changes the priority here. I would stop extending the spatial stencil of the same linear bond sum. Test an energy cutoff between consecutive operators and a local approximation to time smearing.

**Find the general statement behind Haagerup.** Which choices of chiral data and local extension suffice for the same argument? Where are the fusion rules needed? A useful test is to run the same proof on an ordinary spin ring, then identify the extra conclusions available on a fusion ring.

**How to read this assessment.** The [register](research-guide.md) records claims with their hypotheses. Reviewed means checked by a different model. The first round drew on seven Sonnet readings, selected independent checks and external benchmarks. The certificate and its analytic implication have separate readings. The underlying work still needs external mathematical scrutiny.

## What the paired-chain lemma gives us

Place a vacancy and one noninvertible simple self-dual particle $B$ at each site of a unitary fusion category. On a neutral ring the occupied positions and the ordered fusion word are separate variables. A hop through the cut rotates that word. With only hopping, many fusion states have the same energy. In half-$E_8$ the [neutral ground multiplicity](../../research/hopping-spin.md) is already 25 on sixteen sites.

The early [integrality obstruction](../../research/kinematics.md) concerned exact preservation of every aligned interval charge with full-support sites and a finite list of types. Local wavelets allow charges to cross old boundaries. A [central lift with central vacancy](../../research/periodic-bank.md) supplies a unital map of observables on all punctures. Its neutral representation intertwines the state isometries. These are different jobs. In the empty [Fock representation](../../research/local-net.md) the four-tap wavelet still has type I local algebras. Choosing a scaling state is essential.

A [local projection](../../research/dimer-range.md) tests whether three consecutive occupied particles contain one of the two allowed adjacent pairs. At dimension $\sqrt2$ it takes four particles. The hard step is that the Hamiltonian sees consecutive **sites**, while the gap on the fusion word concerns consecutive **particles**. Vacancies could hide a defect. The [transfer estimate](../../research/hopping-gap.md) uses filled low-momentum orbitals to rule this out at small hopping cost. It gives a constant unscaled gap outside the selected words. This is the lemma I would most like to reuse.

The two surviving alignments have antiperiodic and periodic orbital boundary conditions. A [single wavelet](../../research/dimer-tower.md) transports both with a common phase. [Stress modes from local bonds](../../research/dimer-stress.md) have $c=1$ in each chirality. A [local unitary](../../research/dimer-twist.md) exchanges the two bands. Without it, matching their energies would leave the interval algebra undetermined. With it, [the interval calculation](../../research/dimer-net.md) and [geometric extension](../../research/dimer-conformal.md) give the full physical conformal net on the cylinder.

Two checks make this a particularly useful reference model.

- [The heat trace](../../research/dimer-character.md) includes the entropy of discarded fusion states. At each fixed positive time the finite-ring heat differs from the comparison on labels by $O_t(n^{-2})$ in trace norm.
- A [fixed two-site probe](../../research/dimer-probe.md) has nonzero transitions to two states of weights $(1/8,1/8)$. Its [annulus amplitude](../../research/dimer-annulus.md), [matrix elements](../../research/dimer-matrix.md) and [Ward identity](../../research/dimer-ward.md) agree. Positive heat on both sides gives control of products with positive time gaps. An unsmeared operator at a point would need more.

Use the fixed-range model with the doubling tower as the reference case. The [one-site schedule](../../research/every-site-bank.md) has its own onsite correction. Comparing them tests which steps depend on the refinement route.

The main risk in writing this up is the length of the dependency chain. I would check the seam and the relative phase once in a common convention, prove the trace bound on the full ring, and exhibit the sector-changing operator in the same representation as the stress tensor. These are the places where an argument about spectra alone could conceal a gap.

## Which part of the result remembers the category?

**Changing a local fusion tensor can change the theory at fixed central charge.** On four copies of $x$ in half-$E_8$, two cup pairings leave a [one-dimensional orthogonal complement](../../research/cluster-gap.md). The Fibonacci pairings exhaust their corresponding space. This supplies a rule choosing quartet or pair interactions. An alternative pairing choice is always available on the half-$E_8$ example.

For cluster length $q$ the [physical net](../../research/cluster-net.md) has first positive scaling dimension $1/q^2$. The results are $1/4$ for pairs and $1/16$ for quartets on the same half-$E_8$ site. A [seven-site penalty](../../research/cluster-range.md) suffices for the quartet. The [four-site test](../../research/cluster-probe.md) has doubling factor $2^{-1/16}$ in fixed-label matrix elements. This dependence goes through the integer $q$. It cannot distinguish all categories with the same $q$.

**Fusion coefficients alone miss observable differences.** For a finite group with a faithful irreducible $V$ and a central involution acting as minus one, the [exterior-site construction](../../research/symmetry-hopping.md) gives the invariant net of $\dim V$ complex Dirac fields. The dihedral and quaternion groups of order eight have the same fusion coefficients. With their two-dimensional representations they give respectively one and three chiral weight-one primaries, because the alternating square contains a singlet only for the quaternion example. Both have $c=2$ per chirality. The representation and the symmetric tensor structure are part of the input.

This distinction matters for wavelet design. [Matching the mean pair count](../../research/ascending.md) can coexist with vanishing fidelity. A measured factor $b^{-\Delta}$ becomes informative once the Hamiltonian, the field and the low-energy states at the two sizes have been identified. No stationary ascending channel is assumed.

**What would count as recovery?** I would ask for a sequence of nonvacuum lattice representations with controlled energies, local equivalence to the vacuum outside a chosen region, transport between regions, and intertwiners implementing fusion and exchange. Distinguishing two spectra achieves an earlier step. To claim equality of sector categories one must additionally exclude missing or extra sectors. A topological symmetry of a full two-dimensional theory, the sectors of one chiral net and the category used to construct the sites should each be named explicitly.

**Original charged experiment.** Take the two-dimensional charge in each order-eight example. Resolve the full equivariant Fock tower into multiplicity spaces $\operatorname{Hom}_G(\rho,\mathcal{F}_n)$ before taking invariants. Test the central lift and the seam sign for odd parity, using the [two-puncture example](../../research/fermi-net.md#4-the-finite-rings-are-anyon-rings) as a check. Use one vacuum energy subtraction for all charges. Then show that fusing two such transported charges gives the four character channels and compute the exchange on the singlet, tracking the fermionic sign. If the proposed seam gives the wrong spin, change the lift before attempting a general reconstruction. Flux sectors remain an additional problem.

## The Fibonacci existence result and the missing scalar

The first repeated vacuum in the Fibonacci powers is
$$\tau^4=2\cdot1\oplus3\tau.$$
The three paths to $\tau$ split as $2+1$ at the penultimate step. The two-by-three [charge-transfer space](../../research/tricritical-fib.md) gives six ordered modes. Penalising currents for row and column rotations and the two number directions leaves a stress tensor of charge
$$6-\frac95-\frac32-1-1=\frac7{10}.$$
Each cell consists of twelve original Fibonacci strands. The [short fusion cost](../../research/tricritical-short.md) uses three occupied slots. The current cost has logarithmic range in cells and some couplings grow. The angular range vanishes, and the total later wavelet enlargement is $O((\log n)^2/n)$. A [spacelike commutator estimate](../../research/tricritical-locality.md) holds on bounded-energy inputs for convergent bounded representatives and their adjoints.

The [operator-algebraic limit](../../research/tricritical-oar.md) has a physical space selected by the support $P$ of the limiting positive-time heat. The ground vectors converge after a phase choice. On that space the arc net is exactly
$$\operatorname{Vir}_{7/10}(-I)\,\overline{\otimes}\,\operatorname{Vir}_{7/10}(I).$$
The Hamiltonian design is a choice enabled by the fusion multiplicities. [T7](../../research/tricritical-input.md) gives a sufficient input criterion and the same output across its class. The known chiral sector of weight $3/5$ has Fibonacci fusion with twist $e^{-4\pi i/5}$. No lattice puncture has yet been identified with that sector. The [separate audit](../../research/reviews/tricritical-oar.md) records which parts of the construction and which earlier lemmas it checked.

**Why the diagonal theory is harder.** The [current constraints](../../research/tricritical-currents.md#3-the-joint-current-highest-space) force integral energies on each branch. The first excitation in the product has energy two. The diagonal tricritical Ising spectrum would also contain a scalar of energy $3/40$. A better estimate on the same kernel cannot put that state back.

**Proposed test.** Look at a lowest-mode fermion in the four-flavour block, with spin and colour both doublets and one unit of the first number charge. The candidate coset weight from the [Sugawara coefficients](../../research/tricritical-currents.md#2-sugawara-subtraction) is
$$\frac12-\frac3{20}-\frac3{16}-\frac18=\frac3{80}.$$
This is a guide to which current multiplet to keep. Pair opposite chiralities, test for a single physical scalar and construct a local operator coupling it to the vacuum. Simply dropping the zero-mode constraint leaves the wrong free energy and possible multiplicities. The hard part is implementing the subtraction and the pairing locally with spectral control. A full diagonal result would require all six correctly paired modules and the local extension.

## What fails in the natural chains

The antiferromagnetic golden chain has the [tricritical height-model prediction](https://arxiv.org/pdf/cond-mat/0612341#page=3). Its nearest-neighbour Hamiltonian is different from the one above. I would separate two obstacles.

**Preparing states.** On $L$ strands a [ternary refinement](../../research/fibonacci-tree.md) can have exactly the desired stress factor $1/9$ while its entire image loses the vacuum exponentially. A [half-filled hopping wavelet](../../research/golden-refinement.md#1-the-count-obstruction) adds the wrong particle count at any width. Even at the right count, an inserted vacancy supplies a local projection killing the refined image. [Conditioning on many such tests](../../research/seam-conditioning.md) forces spread at least of order
$$\sqrt{\log L/\log(\log L)}$$
for a positive density of inserted vacancies and fixed positive vacuum weight. This does not exclude weak convergence of states pulled back along observable embeddings. Along doublings even $L^\beta$ sites with $0<\beta<1$ have summable angular cost. There is no reason to make a logarithmic upper bound a condition of success.

In the [finite experiment](../../research/golden-refinement.md#5-a-finite-transport-diagnostic), a fit on 8 to 16 strands tested on 14 to 28 gave vacuum weight $0.999425$. The best coarse input gave $0.999548$. The rescaled energy residual grew with size. The circuit could cover these small rings and the depth was selected after seeing the results. The next useful positive estimate would transport **a band of states**, with summable errors along a specified sequence, including at least one excitation omitted from the design.

**Measuring stress.** A separate problem persists even with exact vacua. The [five-tap filter](../../notes/folding.html) suppresses the staggered contribution to the first moment. The new [R21 argument](../../research/flux-obstruction.md) finds a nonzero contribution from the smooth branch itself. Write $H$ for the rescaled Hamiltonian and $E_1$ for the first Fourier mode of the energy density. On the Fibonacci and half-$E_8$ negative cup chains, every fixed normalised linear filter of these bonds gives
$$\liminf_N\langle[E_1^*,[H,E_1]]\rangle>0.$$
The conformal vacuum needs zero. The finite input is a [checkable inequality](../../scripts/flux_certificate.py) on eleven or ten strands. When the moment stays bounded, a positive part comes from energies bounded away from zero in microscopic units. This is precisely where a product of lattice operators can differ from a product of their limits. Related high-energy contributions were studied in [the critical XXZ chain](https://arxiv.org/pdf/2010.12819#page=27).

**Proposed test.** Compare the vacuum brackets at Fourier modes one and two after inserting a fixed rescaled-energy window between the operators. First take the size limit, then enlarge the window. Demand zero and $2c$ with velocity fixed independently. Also test a smooth average of microscopic time translates over times growing more slowly than the circumference. It should suppress transitions of fixed lattice energy while leaving conformal energy differences visible. Control of intermediate energies and recovery of spatial locality are the deciding estimates. A projected bracket by itself proves neither.

## A category-sensitive test on half-E8

Half-$E_8$ has no braiding. The unique minimal [lift with central vacancy](../../research/generator.md) of $Y=1\oplus x$ supplies crossings from the double. The site generates all four charges in three cells. This is a choice of site and crossings inside the construction. Taking the entire double as categorical input is a different problem.

The negative cup chain shares every ground expectation of every bond word with $A_{29}$ at the same size, by the [disk calculation](../../research/disk.md). Measurements built solely from those bonds cannot distinguish the two ground states. Yet the three-cell algebra has dimension 143 and the internal bonds span only 132. The [first extra directions](../../research/construction.md) produce vectors perpendicular to the whole bond orbit with a uniform lower bound on their norm. That bound allows all of the weight to escape to infinite rescaled energy.

**Proposed test.** Begin with the three-cell operator $Z=p_t-d^{-2}f_6$ of [H18–H20](../../research/field.md), where $d=2\cos(\pi/30)$. Here $p_t$ selects total charge $t$ and $f_6$ projects onto the common kernel of the five internal bonds. The [norm bound](../../research/insertion.md) selects a concrete probe before any fit. Fix a spin projection, a power of the size and a velocity before measuring. For the resulting vector $v_N$ and the rescaled ground-subtracted energy $D_N$ put
$$M_N(b)=\langle v_N,e^{-bD_N}v_N\rangle.$$
The [two-width estimate](../../research/annulus-fields.md#3-results) gives a precise milestone. For some fixed $b,t,E>0$, show that $M_N(b)$ is bounded and
$$\liminf_N\left[M_N(b+t)-e^{-t E}M_N(b)\right]>0.$$
Then there is nonzero weight below $E$. A failure to prove the inequality is inconclusive. A pass still requires the angular dependence, descendants and Ward tests. Calibrate on [the paired-chain probe](../../research/dimer-annulus.md), where the answer is known. A point insertion generally excites an entire tower.

**Why I would do this before fitting couplings.** A positive natural channel weight that is exactly independent of rebracketing [telescopes to endpoint factors](../../research/annulus-cocycle.md). The [inverse annulus inequalities](../../research/annulus-form.md) can select couplings once the trial states, energy scale and rates are specified independently. Supplying the vacuum through those states can quietly assume the hardest step. The extra three-cell observable gives an independently defined input for the survival test.

There are two distinct comparison theories. The [Pasquier torus calculation](https://arxiv.org/pdf/2602.15742v1#page=45) points to the $(A_{28},E_8)$ minimal model at $c=144/145$. [Bischoff’s realisation](https://arxiv.org/pdf/1506.02606#page=12) of the quantum double has $c=8$. Neither has been obtained from this Hamiltonian here. A puncture in the centre gives an [exact twist](../../research/annulus-lattice.md#2-results) and fixes spin modulo one. A spin congruence alone cannot select either theory.

The obstruction for linear filters concerns the raw stress moments. This test instead uses a field outside the bond algebra and a positive heat time. It can therefore proceed independently.

## A direct route to the Haagerup example

Can a simpler microscopic interaction give the chiral net with central charge eight and the Haagerup double as its sector category? [Evans and Gannon](https://arxiv.org/pdf/1006.1326#page=22) gave character benchmarks. [Arhancet’s follow-up, Theorem 6.1](https://hexagonmath.org/pdf/2611.00164v1#page=25), reports a continuum realisation for the explicit algebra with affine levels $(3,13)$, supplying the hypothesis in the [earlier net paper](https://arxiv.org/pdf/2611.03560v2#page=7). I checked the statements and their dependency, without auditing the computer-assisted proof. A lattice vertex operator algebra here refers to a lattice of charges. It does not supply a spatial chain, a local refinement or a convergence proof.

**The first design constraint is already known.** Both proposed affine patterns in [Arhancet’s Table 2](https://arxiv.org/pdf/2611.01618v2#page=24) require a weight-two multiplet with highest weights $(1,7)$. Our [current-kernel test](../../research/haagerup-current-test.md) bounds their sum by four at that grade and forces both weights even. The assumptions are a number-preserving bilinear construction on complex fermions, a gauged total number, two surviving simple current triplets, the inherited grading and no extension. Adding more flavours within those assumptions cannot work.

**Proposed test.** Work backwards from one candidate algebra. Identify a parent with explicit local representatives for the six currents and the missing weight-two field. Check the levels, zero-mode action and the first operator products before building a wavelet. A mismatch rules out that parent. A match earns an attempt at the extension, sector construction and heat estimates. The [independent question about defects](../../research/haagerup-time.md) asks what the nontrivial punctures carry in a full theory.

## What would change the priorities?

- **If a transported finite-group charge has the correct energy but the wrong exchange**, make the puncture lift and locality of the intertwiners the first problem. Matching more characters would leave that problem untouched.
- **If one tricritical charged pair survives with the correct local matrix elements**, give the remaining diagonal sectors priority over shortening the interaction range.
- **If energy-filtered stress passes on the golden chain**, seek the uniform bounds for products and the wave equation on common lifts. The [two-bound criterion](../../research/two-bounds.md) and [strip approach](../../research/strips.md) specify the additional domain and locality work. Their hypotheses remain substantial.
- **If the half-$E_8$ probe survives**, determine its angular character and identify which charged or extended sector it sees. A lattice vector outside the bond orbit would then have a demonstrable continuum effect.

The reusable lesson is to verify the state, dynamics and observables separately. The [first free wavelet](../../research/fermi-dynamics.md) matched the sea and lost excitations. [Rerouting both Fermi branches](../../research/fermi-routing.md) fixed that problem and led to the [even Dirac net](../../research/dirac-net.md). In the paired and tricritical models the physical space can instead have infinite codimension. Compressing all operators need not preserve multiplication. The [two vacuum tests](../../research/tricritical-oar.md#5-selecting-the-observables-by-a-vacuum-test) select a local algebra that really does act on that space.

For the foundations and the complete dependency list see the [overview](overview.md), [wavelet guide](../../notes/fine-graining.html) and [claim register](research-guide.md).
