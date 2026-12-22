# From anyons to conformal fields

*Research overview · 22 December 2026*

The ultimate goal is to choose a fixed local interaction from an arbitrary nontrivial unitary fusion category and prove that its scaling limit retains the category's physical operations. The current route starts at the other end. First show that the category supplies a conformal fixed point, as a transfer operator with charged insertions. Then read the local dynamics off it. Both steps are open. [Fixed point first](../PLAN.md#fixed-point-first)

There is a direct prescription for group-theoretical inputs and for some nonintegral families. A separate theorem recovers a conformal theory when it is supplied with its dynamics. [Direct selection](../research/reconstruction/principle.md#6-the-direct-reconstruction-conjecture) · [Group-theoretical construction](../research/reconstruction/group-theoretical.md)

## The uniform inverse construction

> Every completely rational CFT (chiral or full, with trace-class heat) whose sectors realise $Z(\mathcal C)$ is an operator-algebraic scaling limit of local lattice models on fusion rings of $\mathcal C$, by one uniform prescription.

Start with the conformal net and its energy. The category gives a fixed site whose powers have enough copies of the unit to carry every finite truncation of the vacuum space. Local operations on the conformal net specify how to refine those truncations. The same prescription treats a diffeomorphism-covariant chiral net as a full net with a trivial second light ray. On the full side it uses finite two-interval index, single-interval duality, split, strong additivity, local spatial diffeomorphisms and the two positive light translations with their wedge inclusions. [Universal site](../research/universal-site.md) · [Finite-index construction](../research/rational-time-zero.md)

The Hamiltonians have logarithmic range in sites and shrinking range on the circle. Their positive-time heat converges in trace norm after the lattice spaces are placed in the limit space. The support of this heat carries the original local algebras, their physical products and real time. For chiral nets with trace-class heat in every sector, the simultaneous construction also recovers the sector representations at the punctures. The full theory is recovered in its vacuum representation on the neutral ring. [Physical limit](../research/net-vector-limit.md) · [Chiral sectors](../research/chiral-realisation.md) · [Hypotheses and scope](inverse.md)

[Theorem L94](../research/uniform-inverse.md) collects the argument in one place. Its proof identifies the double-cone algebras of a full theory from the time-zero intervals and their physical time translates. The [independent review](../research/reviews/uniform-inverse.md) specifies the conditions on the target. These are existence statements. The finite choices can depend on the target at every scale, and the coupling strengths may grow.

<!-- plate -->

Plate. In the inverse construction, **observables** embed from the coarse ring into the finer one. Restricting **states** along those embeddings carries them back. In the direct problem we can compare physical states and operations even when no such exact finite embeddings are known.

## What should the category decide?

The [direct reconstruction conjecture](../research/reconstruction/principle.md#6-the-direct-reconstruction-conjecture) asks for one analytic prescription for every nontrivial unitary fusion category $\mathcal C$. From its finite data choose a generating site $Y$ containing the tensor unit, a fixed number $k$ of consecutive cells and a Hermitian interaction
$$h\in\operatorname{End}_{\mathcal C}(Y^{\otimes k}).$$
Use the translates of this same interaction at all lengths and in all charges. We want the four estimates below on all sufficiently large multiples of a fixed integer. We do not supply a target spectrum or a continuum Hamiltonian.

There is room for genuinely different answers. A fusion rule tells us which two particles can annihilate into the vacuum. It leaves open how much energy that transition costs relative to hopping, and how the resulting excitations propagate. The conjecture asks for a choice that works. Uniqueness is a further question.

## One species and a vacancy

In [half-$E_8$](../research/half-e8.md) the four simple objects are $1,x,y,t$. Take the site $Y=1\oplus x$. The first summand means an empty cell. The relations $x^2=1+x+y$ and $xy=x+2y+t$ give
$$Y^2=2\cdot 1+3x+y,$$
$$Y^3=5\cdot 1+9x+6y+t.$$
Thus [three cells see every simple](../research/generator.md). A two-cell interaction has matrix blocks of sizes two, three and one. For example, the first block lets two empty cells mix with a pair of particles of total charge $1$. Giving each cell all four labels permits many more interactions. The [finite parameter count](../research/finite-density.md) explains why we try the smaller site first.

Charges around the ring come from the [Drinfeld centre](../research/half-e8-lifts.md), also called the quantum double. A central object $p$ specifies how a line crosses each ordinary label. Write $Fp$ for the object obtained by forgetting these crossings. At length $N$ we use
$$K_{p,N}=\operatorname{Hom}_{\mathcal C}(Fp,Y^{\otimes N}).$$
The crossing is used when a local interaction passes the cut. In this direct construction the site itself needs no lift to the centre. Half-$E_8$ has four ordinary labels and eighteen simple central labels.

## Which operations survive the physical projection?

A state survives if it has finite energy in the chosen scaling limit. That answers only part of the physical question. Consider a local flip between the ground state and a state whose energy diverges. Its matrix element within the surviving space vanishes, but two flips restore the ground state.

For an isometry $J$ from the physical space into a larger space, write $P=JJ^*$ and $C(A)=J^*AJ$. The discrepancy is
$$C(AB)-C(A)C(B)=J^*A(1-P)BJ.$$
We therefore ask for local representatives that converge on each physical input in the entire output space, with the same property for their adjoints. This lets us take ordered products. [Local recovery](../research/local-reconstruction.md) relates this question to what the complementary region can observe. [A short time average](../research/local-time-limit.md) can supply suitable representatives within a slightly larger region. We need the freedom to choose those representatives.

## The four tests on a fixed Hamiltonian

Subtract the ground energy from the unit puncture in every charge and multiply the difference by the ring length. The four tests ask for a simple gapped joint ground and heat growth control, local preparation from the vacuum, bounds on energy modes inside bounded-energy bands, and a vacuum response at one common speed. [PR1](../research/reconstruction/principle.md#2-a-criterion-for-any-unitary-input)

The first test already controls the charges. Suppose the category is nontrivial, the joint ground has a uniform gap and the joint heat growth is bounded. Then the lowest energy in every puncture stays bounded. Every open arc also has local operations of bounded size that carry a fixed part of the vacuum into each charge at bounded energy. The proof does not use local preparation. If one charge became infinitely expensive along a sequence of rings, another would come down to the vacuum energy on a subsequence, against the gap.

Some bounded-energy states may still be out of reach of every local operation. On the states that can be reached, the charges fuse and exchange as in the centre. The preparation test, on a single arc, says when nothing else is there. Finding an interaction with the gap and heat growth for every category remains open.

These are two different demands. Take a chain that meets both and give each strand a second, frozen copy with the same energy per site. The gap stays, yet exponentially many frozen states now sit at one bounded energy. A gap therefore cannot stand in for the count of states. [Gap and heat](../research/reconstruction/gap-heat/README.md) · [Survival](../research/reconstruction/charged-recovery/survival.md) · [Reachable states](../research/reconstruction/charged-recovery/component.md) · [Earlier result PR59](../research/reconstruction/order-quantization.md)

Every increasing sequence of allowed sizes admits a joint subsequence giving the two nets with their physical operations. A separate comparison of joint tables is needed to identify the marked operations on the entire sequence. [PR17](../research/reconstruction/comparison.md)

## The same question on opposite sides of a ring

For reflected bonds, one preparation test compares a projection with its exact half-turn in the unit heat state. An event with appreciable probability that can be read on both arcs with vanishing disagreement obstructs preparation. A strict comparison of the full local heat matrices at two temperatures can instead certify both purity and preparation. The order test measures how much the unit ground changes when operations passing charge between two separated windows are deleted. Its threshold is an absolute upper limit below $\log 2$ for some fixed pair. Five ground responses at harmonics 1, 2 and 3 determine the common speed by comparing independently large even sizes. [Consolidated tests](../research/reconstruction/neutral-reconstruction.md) · [Half-turn](../research/reconstruction/neutral-tests.md#3-the-same-projection-and-its-half-turn) · [Two temperatures](../research/reconstruction/thermal-preparation.md#1-one-strict-inequality) · [Order test](../research/reviews/reconstruction/order-cross-check.md)

## What the two nets remember

A word operation acts on an interval by an endomorphism of its tensor product. A height operation can also read the label entering the interval, while fixing the two endpoint heights. Both use the same local energy. Their limits form an inclusion $\pi A(I)\subset B(I)$.

The [localised sectors of the word net](../research/reconstruction/inclusion.md) give the braided category $Z(\mathcal C)$. Different fusion categories can have equivalent centres. The larger vacuum contains a particular set of these sectors, with multiplicities and a multiplication law. Together with spatial orientation, that information in the inclusion recovers $\mathcal C$ up to tensor equivalence. Choosing the regular height space fixes the representative microscopically. A [change of heights](../research/reconstruction/families.md#2-a-change-of-heights) can change the recovered category while keeping the neutral theory.

## What already works directly

For a group-theoretical category the prescription uses a finite group cover to choose critical Ising layers, transfers their interaction to the required associator, then changes the word chain to the presented category. The finite even-ring estimates retain the full target interval algebras. This range-three construction uses exact categorical data and is effective for exactly encoded algebraic coordinates. Its site can be large. [PR69](../research/reconstruction/group-theoretical.md)

The full Ising fusion category has a direct construction for either Frobenius–Schur sign. Each cell represents one or two strands, and the hopping conserves the total occupation of the two-strand cells. Solving the finite hopping and cup subsystems fixes the coefficients $3/4$ and $2/\pi$. The range-three interaction uses the multiplicity-free site $1\oplus g\oplus\sigma$. All nine punctures survive on large multiples of eight, at common speed $4\pi$ and ray charges $3/2$. The physical nets and their oriented inclusion are recovered on joint subsequences. [PR77](../research/reconstruction/fluctuating-length.md) · [Local comparison in PR78](../research/reconstruction/length-controls.md)

The same fluctuating-length idea transfers certain interacting paired chains to full graded categories. It uses the same fine bond in both positions and a paired chain passing the tests on every sufficiently large even size. The range-four density is tuned to the finite paired bulk energy and speed, with one added to each ray charge. For the full $E_8$ category this gives $289/145$ per ray from the half-$E_8$ source at $144/145$, with the ordinary cup crossing, pressure, character and diagram-rate inputs. [Graded transfer](../research/reconstruction/graded-transfer.md) · [Uniform cup inputs](../research/uniform-conformal.md)

Fibonacci permutation equivariantizations provide genuinely nonintegral inputs with a multiplicity-free site and equal left and right charges $7r/10$. For the ordinary Fibonacci and half-$E_8$ cups the unmarked closed height theories are tricritical Ising and the exceptional $(A_{28},E_8)$ theory, with time along the full size sequence under their hypotheses. [Permutation inputs](../research/reconstruction/permutation-cups.md) · [Closed height nets](../research/reconstruction/minimal.md)

## What a vacuum measurement can miss

A hidden component can pass the cylinder and vacuum wave checks while failing preparation. Independent critical layers can pass preparation while propagating at different speeds. These failures help separate the estimates that a bond rule must prove. The order-four trial already fails throughout a fixed small-field neighborhood. At larger fields the compressed cylinder estimates remain open. Haagerup has a single-puncture gap test under the pre-gap sequence hypotheses, and the known seed transfers do not supply a passing interaction for it. [Hidden component](../research/reconstruction/coexistence.md) · [Unequal speeds](../research/reconstruction/families.md) · [Order-four trial](../PLAN.md#the-order-four-experiment) · [Haagerup test](../research/reconstruction/zero-algebra.md#3-haagerup-and-an-improvement-for-a-pointed-input)


For the oriented Haagerup trial a winding beginning with two copies of $b$ reaches an auxiliary crossing that preserves an ordinary unit. This produces a state in the actual noninvertible $b$ puncture with energy at most a constant times $1/N$ above the unit ground. The balanced bond has a strictly positive gap at each scheduled size, while a positive scaled lower limit and the full physical limit remain open. [Terminal winding](../research/reconstruction/terminal-path.md) · [Balanced pressure comparison](../research/reconstruction/annular-flux.md)

## What survives a change of scale?

A transfer operator carries the state of a ring forward by a step of imaginary time. Fine-graining defines the theory up to a shortest distance, the cutoff. A change of scale moves some details below that distance. Integrate them out and the theory is written in the same variables as at the start. Then repeat, and ask for a family of transfers that comes back to itself. This is Wilson's idea, and here the fixed point is the unknown. Letting the edges of a block grow without returning to the same variables does not close the loop. We want its existence to follow from the category, with positivity, reflection positivity and all the charged insertions intact. The hard parts are to find a class of transfers that the step preserves, to take limits inside it, to keep the charges, and to rule out massive or coexisting solutions. Reading a local Hamiltonian and its operations off the fixed point is a further step. No Hamiltonian is chosen at the start. [The gaps in detail](../PLAN.md#fixed-point-first)

The studies described next begin with a given interaction. They show what a good one must satisfy and how a tempting one can fail. They do not produce the fixed point.

The [22 December studies](../PLAN.md#the-wilsonian-programme) start from the clock. Its local propagation checks admit a common zero. In the [inverse construction](../research/net-vector-lattice.md) the moving mark and the supplied energy matrix also enter the Hamiltonian, with size-dependent penalties. The [clock studies](../research/reconstruction/clock/README.md) ask what a fixed interaction can do without that input. Even a chain whose particles hop and split at positive density can lose the charged excitations required in the limit. For nearest-neighbour bonds that stay positive after a quarter turn, [two coefficient bounds](../research/reconstruction/clock/positive-turn.md) already force this loss when the site has one vacancy.

The alternative uses reflection positivity. After a quarter turn, a local tensor can be positive across a spatial cut even when the physical interaction has both signs. The [square calculation](../research/reconstruction/rg/spatial.md) finds a problem with choosing the tensor by symmetry alone. Near the ordinary cup face one can adjust the boundary map to reproduce the face after blocking. That equality leaves open how much of the physical state the map has discarded.

For a transfer operator $T$ and the compression $C$ above, the discrepancy $C(T^2)-C(T)^2$ measures propagation out of the retained space and back. A whole sector can also stay outside that space forever. [A15](../research/annulus-overlap.md) detects both losses by comparing the square roots of normalised thermal states. The [scale test](../research/reconstruction/rg/synthesis-check.md) asks for vanishing mean loss between rings related by doubling and tripling. Under additional spectral hypotheses this gives a subsequential limit of the labelled spectra in both directions, invariant under simultaneous changes of space and time scale. No new interaction is known to pass the test, and recovering the physical operations needs more. [Guide to the studies](../research/reconstruction/rg/README.md)

Maps that never cross one fixed cut cannot carry the physical states down to a fixed small ring with summable errors, once the chain has the required gap, heat bound and local preparation. A [one-step inequality](../research/reconstruction/crossing-maps/crossing.md) says what a map crossing the cuts should satisfy instead. If its errors are summable and the map is local at bounded energies, the whole chain has one limiting algebra of local words with its time evolution. For some chains built from finite groups, which were already solved, [such a map](../research/reconstruction/local-resolvent/README.md) can be written down. None is known for a new category.

One can also watch for drift without comparing rings. For a reflected chain with the gap and heat bound, a [number measured on each ring](../research/reconstruction/scale-selection/response.md) has a scale average that cannot be negative in the limit. If its lower limit is zero, some subsequence of rings has a scale-invariant spectrum. Whether a new interaction achieves this is open. Well below the ring size, reflection alone already makes the energy response of the vacuum look like a [positive mixture of waves](../research/reconstruction/scale-selection/vacuum.md) at almost every scale. The mixture may be empty or contain several speeds, and it does not yet say anything about the whole ring.

## Which Hamiltonians near Ising pass?

Close enough to one solved Ising bond, the Hamiltonians of a fixed range that are quadratic in the Majorana operators can be sorted exactly. One of them passes all four tests exactly when three numbers vanish. The first is a mass. The second is the difference between the two chiral speeds. The third comes from a term that cancels from the total energy of every ring and still disturbs the vacuum wave.

Suppose the first ring has a gap and each refinement map nearly respects the energy. Then the mass is small, however many scales the tower has. The other two numbers are invisible to that comparison. A wave measurement on one ring sees them. Together these locate a nearby Hamiltonian that passes, and local refinement maps for it can be built at every scale. [Mass](../research/reconstruction/refinement-complex.md) · [Repair](../research/reconstruction/ising-repair.md) · [Wave](../research/reconstruction/ising-wave.md)

Interacting Hamiltonians near Ising are now under control as far as the mass. Add any weak even term of fixed range. Following the interaction from short to long distances fixes one number, a mass correction, the same on every ring. The scaled gap stays positive on every even ring exactly when that number vanishes. The three relevant partition functions then agree with those of a quadratic chain up to one bulk factor and small errors. If the first ring has a gap and each refinement map nearly respects the energy, the correction is small, so one nearby Hamiltonian has the uniform gap. The first case was a product of four neighbouring Majoranas, where a symmetry makes the correction vanish. Once the mass is tuned, the energy modes carry the same two further numbers as in the quadratic case: the difference of the two speeds and the improvement term. The vacuum wave test holds exactly when both vanish, and a wave measurement on one ring locates them. The improvement includes a contribution from high-energy pairs, so it is not read off a quadratic approximation. Refinement maps, preparation and a bound on the energy modes at all energies remain open. At this point the Ising line is paused for a reassessment of mechanisms for general categories. [Symmetry](../research/reconstruction/ising-quartic.md) · [Uniform gap](../research/reconstruction/ising-trace.md) · [Mass flow](../research/reconstruction/mass-flow.md) · [Repair](../research/reconstruction/density-repair.md) · [Energy modes](../research/reconstruction/energy-density.md) · [Insertion estimate](../research/reconstruction/energy-insertion.md) · [Reassessment](../PLAN.md#reassessment-after-pr115-and-pr116)

## What the centre predicts at chiral charge eight

The [order-four candidate](order-four.html) addresses a separate problem. Given the 26 labels of the centre, what would the chiral theory look like? Ordinary torus characters leave three possibilities at $c=8$. Under the stated unitary vertex operator algebra hypotheses, inserting currents into the traces leaves one. Its vacuum has four currents and 65 weight-two states. With the full category identification we can locate the currents and some of the weight-two fields in an explicit sublattice theory of $E_8$. The remaining operator products and existence of the chiral theory are open.

## Where to start

Read the [analytic programme](programme.html) for the next bounds, the [live handoff](../PLAN.md#current-handoff) for decisions and the [research register](../research/README.md) for proof status. The [earlier survey](../archive/2026-12-18/overview.md) preserves the longer account of wavelets, paired chains, cosets and individual models.
