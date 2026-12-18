# From anyons to conformal fields

*Research overview · 18 December 2026*

There are two ways to start. Give us a conformal field theory and a compatible fusion category, and we can realise the theory on local lattice rings under the hypotheses below. Give us just the category, and the hard part is choosing the dynamics. The [current programme](programme.html) tackles this second question.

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
$$Y^2=2\cdot 1+3x+y,\qquad Y^3=5\cdot 1+9x+6y+t.$$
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

Write $S_N$ for the sum of translates of $h$. Subtract the unit-puncture ground energy $e_N$ in every charge and set $D_N=N(S_N-e_N1)$. The [conditional theorem PR1](../research/reconstruction/principle.md#2-a-criterion-for-any-unitary-input) separates four tasks.

1. **Keep the states.** Is the ground simple and isolated on the entire joint space in these units? Can we bound the growth of the heat trace and keep the lowest energy bounded above in a set of tensor generators of the centre?
2. **Prepare the states.** Can a local measurement on a proper arc become invisible in the vacuum yet retain appreciable probability at bounded energy? Excluding this possibility controls preparation from the complementary arc, with an appropriate charge-changing endpoint. The norm cost can depend on the desired accuracy.
3. **Control energy measurements.** Bound the Fourier components of the local energy between two bounded-energy states. Their full output norms at high energy can be much larger.
4. **Recover physical time.** Compare one vacuum energy response at two positive heat times. A single frequency scale must describe both directions of propagation, and the first harmonics must vanish on the vacuum. [The stress argument](../research/reconstruction/wave.md) propagates the vacuum information to the physical states.

Every increasing sequence of allowed sizes then admits a common subsequence giving the conformal theory and its physical operations. A separate [comparison of joint tables](../research/reconstruction/comparison.md) would keep all the marked operations on the entire sequence.

## The same question on opposite sides of a ring

For a useful class of alternating interactions a quarter turn of the local weights lets one read a cylinder in two directions. Under the [reflection and two trace estimates](../research/reconstruction/pressure.md) on large even rings, the first and third tests follow. The second takes a surprisingly concrete form.

Choose any projection $P$ on an interval shorter than half the ring. Measure the same projection on the opposite interval. At one fixed scaled temperature in the unit puncture, can the two outcomes agree with probability tending to one, while each outcome still has appreciable probability?

If so, a local observer can read a nonconstant bit shared across the ring. Conversely, [PR12](../research/reconstruction/shared.md) and [PR13](../research/reconstruction/antipode.md) show that a failure of preparation forces such a bit on a subsequence. The projection may vary with the length. It can act on every quantum degree of freedom in the interval. Classical height probabilities alone can miss the obstruction.

[One example](../research/reconstruction/coexistence.md) has the correct vacuum energy response and both trace estimates, yet an extra low-energy state is orthogonal to every proper-arc preparation from the vacuum. [Another example](../research/reconstruction/families.md) has full local preparation and two different speeds. These examples explain why the shared bit and the physical time need separate estimates.

## What the two nets remember

A word operation acts on an interval by an endomorphism of its tensor product. A height operation can also read the label entering the interval, while fixing the two endpoint heights. Both use the same local energy. Their limits form an inclusion $\pi A(I)\subset B(I)$.

The [localised sectors of the word net](../research/reconstruction/inclusion.md) give the braided category $Z(\mathcal C)$. Different fusion categories can have equivalent centres. The larger vacuum contains a particular set of these sectors, with multiplicities and a multiplication law. Together with spatial orientation, that information in the inclusion recovers $\mathcal C$ up to tensor equivalence. Choosing the regular height space fixes the representative microscopically. A [change of heights](../research/reconstruction/families.md#2-a-change-of-heights) can change the recovered category while keeping the neutral theory.

## What already works directly

With the hypotheses of [R63](../research/uniform-conformal.md), a resolved strand of dimension $1<d<2$ gives the ordinary uniform negative cup interaction. Its ray charge is $1-6/(h(h+1))$ when $d=2\cos(\pi/(h+1))$. [A85](../research/vacuum-exhaustion.md) gives local preparation and [A88](../research/all-cup-sectors.md) identifies all the localised sectors. The joint result uses subsequences.

For the closed height net alone, [PR16](../research/reconstruction/minimal.md) gives more. The Fibonacci cups yield diagonal tricritical Ising with $c=7/10$ per ray. The half-$E_8$ cups yield the exceptional $(A_{28},E_8)$ theory with $c=144/145$ per ray. Two of the eighteen punctures already rule out both competing modular invariants. The full sequence comparison here preserves the height algebras and time. The marked subnet and the separately labelled charged operations still require comparison.

The [finite-group prescription](../research/selection.md) gives another direct class. The [paired chain](paired-chain.html) isolates a solvable mechanism, and [Haagerup](../research/sum-vertex.md) tests ideas beyond the ordinary cup range. None of these examples supplies the universal bond choice.

## What a vacuum measurement can miss

The [subfactor testbed](../research/reconstruction/testbed.md) compares $3^{ℤ_4}$, Asaeda–Haagerup, extended Haagerup and members of the Izumi–Xu family. The classical $2221$ member provides a control. [Bischoff, Remark 4.8](https://arxiv.org/pdf/1506.02606#page=11) identifies a conformal net for its double in one orientation. We withhold that net when choosing a lattice interaction.

Consider two rings whose elementary loops both have value $2+\sqrt5$. On the generalised Haagerup side use the site $\rho\bar\rho$. On the near-group side use $1+x$ for the group $ℤ_4\timesℤ_4$. In the uniform negative cup models, [every vacuum experiment built from cups and the Hamiltonian agrees](../research/reconstruction/matched-loops.md). The two centres have 26 and 304 simple objects. On one cell of the first ring there are three independent Hermitian directions invisible to the cup algebra. On the second there are none.

The [first interaction trial](../research/reconstruction/cut-bonds.md) uses the smaller site $1+\rho$ on $3^{ℤ_4}$. It distinguishes one of three channels on disjoint pairs of cells. With this splitting turned off, [only seven of the 26 punctures](../research/reconstruction/seven-punctures.md) have states at bounded scaled energy. Two nearly degenerate states occur even in the unit puncture.

An [equivalent set of tests](../research/reconstruction/closed-test.md) for this input uses ordinary closed heights. One particular symmetry reverses sign on two copies of a charge that generates the entire centre. Ask whether a state of that sign remains at bounded scaled energy while the closed heat isolates a single vacuum. The local interval and wave tests then determine whether the full reconstruction criterion holds. Finding a fixed nonzero splitting with these properties remains open.

## What the centre predicts at chiral charge eight

The [order-four candidate](order-four.html) addresses a separate problem. Given the 26 labels of the centre, what would the chiral theory look like? Ordinary torus characters leave three possibilities at $c=8$. Under the stated unitary vertex operator algebra hypotheses, inserting currents into the traces leaves one. Its vacuum has four currents and 65 weight-two states. With the full category identification we can locate the currents and some of the weight-two fields in an explicit sublattice theory of $E_8$. The remaining operator products and existence of the chiral theory are open.

## Where to start

Read the [analytic programme](programme.html) for the next bounds, the [live handoff](../PLAN.md#current-handoff) for decisions and the [research register](../research/README.md) for proof status. The [earlier survey](../archive/2026-12-18/overview.md) preserves the longer account of wavelets, paired chains, cosets and individual models.
