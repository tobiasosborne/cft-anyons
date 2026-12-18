# Can we decide the reconstruction criterion on ordinary closed heights alone?

*18 December 2026. PR31, by GPT-6.3 Astra. [Review](../reviews/reconstruction/closed-test.md).*

**Result to use for $3^{\mathbb Z_4}$.** Under the finite reflection assumption, the four estimates in [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) are equivalent to four measurements on the ordinary closed ring. The spectral measurements are a single time-doubling purity and the presence at bounded scaled energy of a state odd under the order-two height symmetry. The other measurements concern a shrinking interval and the vacuum energy response. In particular one need not solve a twisted Hamiltonian. This is a reduction of the conjecture. The measurements at a fixed nonzero field still require proof.

## 1. Before assuming a gap on all punctures

**Inputs.** Use the fixed interaction, densities, energies and full word and height algebras of [PR1 §§1, 4](principle.md#4-a-shorter-criterion-when-a-bond-can-be-turned) with $\mathcal D>1$. Impose the finite hypothesis (R) of [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer), with all sufficiently large even $n$. Impose neither of its two cylinder tests. Let
$$
      D_n=n(\Lambda_n1-L_n),\qquad
      Z_n^{\rm cl}(b)=\operatorname{Tr}_{K_n^{\rm cl}} e^{-bD_n}.
$$
By PR10 T-A and [L3 §2](../tube-paths.md#2-results) one can read the common bottom and choose a unit-puncture ground on closed heights. Fix $b>0$. Use the following three conditions.

* The ordinary closed heat satisfies
$$
     \liminf_n\frac{Z_n^{\rm cl}(2b)}{Z_n^{\rm cl}(b)^2}>\frac12 .       \tag{C}
$$
* With $\omega_{n,b}^{\rm cl}$ the normalised closed heat and $\omega_{n,\infty}^{\rm cl}$ its ground state, suppose
$$
 \lim_{\epsilon\downarrow0}\limsup_n
 \sup_{\substack{|J|\le\epsilon n\\ 0\le A\le1,\ A\in\mathcal B_n(J)}}
       |\omega_{n,b}^{\rm cl}(A)-\omega_{n,\infty}^{\rm cl}(A)|=0 .      \tag{S}
$$
Here $\mathcal B_n(J)$ consists of all segment matrices fixing the endpoint heights, including coherences. The ground is simple for large sizes by (C), as shown below.
* The closed ground satisfies [PR1 (III)](principle.md#2-a-criterion-for-any-unitary-input) at some common positive $a,t,v$. Equivalently use [the one profile (P)](principle.md#3-one-positive-time-comparison).

**Output PR31.1.** There is a uniform positive scaled gap on **closed heights** above the unit ground. The joint heat obeys PR10 (5), and PR1 (I), (II) and (III) hold. On every common further extraction the stress actions required in [PR30 §2](twisted-vacuum.md#2-comparing-the-vacua) exist. This assertion permits missing labels and extra zero energies away from the closed space.

**⟨1⟩1.** The closed gap, joint heat and (II) hold.

> **⟨2⟩1.** The closed trace at $b$ is at most $2-\delta$ with some $\delta>0$ for all large sizes, and the scaled closed gap is at least $-b^{-1}\log(1-\delta)$.
>
> **Proof.** Each heat eigenvalue is at most one by the common subtraction. Thus (C) bounds the reciprocal trace from below with strict slack. The trace contains the unit top with multiplicity at least one, leaving at most $1-\delta$ for every other term. In particular the entire ground line is in the unit puncture.
>
> **⟨2⟩2.** The joint dimension-weighted heat at $b$ is uniformly bounded.
>
> **Proof.** The unit trace is bounded by the closed trace and the other puncture traces are bounded by $d_z$ times the unit trace by T-A. The list is finite.
>
> **⟨2⟩QED.** The norm comparison of PR10 T-C step 2 uses just this fixed-time bound, the common subtraction from T-A and the bulk bound of T-B. It gives (5) there. T-B gives (II). On the unit vacuum the word modes and all their heat outputs lie in the same unit copy in either reading by L3. Thus (III) transfers, including the equivalence to (P) by PR1 §3 steps 1–3 on that copy.

**⟨1⟩2.** Condition (S) implies PR1 (I) without presuming a joint gap.

> **⟨2⟩1.** [PR11 W1–W2](windows.md) and the stationary projection argument in W3 steps 1–3 apply.
>
> **Proof.** W1 uses T-A for turning marked columns, T-B for the common bulk and just T-C (5) for normalisation and heat tails. W2 uses these estimates, local propagation, implementation with adjoints and the comparison of the unit and joint inner descriptions there. Missing coordinates are dropped by the same uniform tails. Its stationary lift uses positivity of energy. In W3 the spatial selection on the **unit** ring uses only translation symmetry and finite multiplicities. The short stationary projections commute with the global unit algebra by W3 steps 1–2. The unit commutant identity puts such a projection in every short unit arc as in W3 step 3. The only simplicity needed there is the simple unit ground. The closed variant in that step is valid by ⟨1⟩1 since the larger rings have the same closed ground and bounded closed heat. Thus (S) rules out a nontrivial such projection.
>
> **⟨2⟩QED.** By W3 step 4, a stationary projection on a proper joint arc lifts to the unit ring of $20n$ cells, on a chart divided by twenty. Thus it is trivial. W3 step 5 uses positivity, the fixed vacuum vector and the heat tails to deduce (V) of [PR2 V2](vacuum.md#2-the-test-on-a-sequence). It does not need uniqueness of the joint zero eigenvalue. Apply [PR3 M2](overlap.md) for (I).

**⟨1⟩3.** The stress construction is valid with simplicity in the unit copy.

> **⟨2⟩1.** The entry limits, locality and mode brackets of [PR4 Q1–Q2](wave.md) hold.
>
> **Proof.** Take [PR2 V3–V4](vacuum.md#4-the-intrinsic-local-net) by step 2. They give propagation for the local averages, separation for the joint word algebras and ordered limits with finite energy multiplicities by step 1. In units $D_n/v$ and with the corresponding rescaling of the times, (II) and (III) give (Q) and (W+) there. Q1 step 1 uses only the chosen vacuum column and its heat. Step 2 uses the ordered heat comparison, locality and commutant implementation. Step 3 uses separation to propagate the equation, and step 4 uses the resulting energy transfers. The finite-band sums and diagonal-support calculation of Q2 use just these properties. Each mode and its energy-transfer components preserve the puncture summands since the finite modes and the comparison do.
>
> **⟨2⟩2.** Q3 gives scalar leading coefficients.
>
> **Proof.** Steps 1–4 of Q3 use positivity of energy, the commutator polynomials, energy bounds and the vacuum column. In step 5 the leading zero coefficient preserves that column's sector and has zero energy transfer by Q2 step 5. Thus it acts by a scalar on $\Omega$ since the unit zero space is one-dimensional by step 1. This is the use of simplicity in the kernel calculation there. The final uniqueness argument uses V4 separation from step 2.
>
> **⟨2⟩QED.** Q4 steps 1–4 now give the brackets, weak locality, equality of the zero-mode sum with the Hamiltonian and integration on the common energy core. The finite band argument of [PR18 E-C step 6](energy.md) used there needs positivity, the stated core, brackets and finite multiplicities, with no restriction on the dimension of the zero block. At this stage allow the representation with vanishing Hamiltonian, omitting Q4's final nontriviality inference.

**⟨1⟩QED.** Use steps 1–3 and [PR7 C2](height.md#2-the-algebra-of-operations-after-closure), whose inputs are V3–V4. The closed Möbius vacuum is unique by step 1. This supplies PR30 without invoking V5.

## 2. A finite condition for using only ordinary heights

**Inputs.** Use §1 with just its finite setup. Write $n_z=[Fz:1]$. Choose a set $P$ of nonunit simple tensor generators of $Z(\mathcal C)$, each with $n_p>0$. Here generation allows direct sums, subobjects and duals. Choose a set $K$ of simple invertible objects of the centre with distinct nonunit underlying invertibles. Assume the direct implication (1) of [PR29.1](fewer-seams.md#1-which-traces-can-detect-an-extra-ground-state) for
$$
                 h_z=n_z+\sum_{k\in K}[Fz:Fk] .
$$
These are finite restrictions on the category. They may fail. At the same $b$ as in (C), let $Z_{p,n}^{\rm cl}(b)$ denote the subtrace in the $p$ summand of the ordinary closed heights, with its multiplicity $n_p$. It can be taken using the L3 decomposition. Require
$$
           \liminf_n Z_{p,n}^{\rm cl}(b)/Z_n^{\rm cl}(b)>0
                                  \qquad(p\in P).                     \tag{G}
$$

**Output PR31.2.** Within these finite hypotheses, the four tests **(C), (G), (S), (III)** on closed heights at some fixed parameters are equivalent to the [four analytic hypotheses of PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) on the even schedule. Thus they suffice for both physical nets, all sectors, products and time in that theorem. No separate spatial purity is required for this implication.

**⟨1⟩1.** Under the closed tests, each $p\in P$ has bounded lowest scaled energy on the full schedule.

**Proof.** The numerator of (G) has a positive uniform lower bound since the denominator includes one ground term. It is at most the closed heat at $b/2$ times $e^{-b E_{p,n}/2}$, where $E_{p,n}$ is the lowest scaled energy in that puncture, with infinity for an absent sector. Use §1 step 1 at $b/2$ and finite multiplicities.

**⟨1⟩2.** On any ordered extraction there is no extra zero on any of the seams $Fk$ for $k\in K$.

**Proof.** For each $k$ at least one generator $p$ has nontrivial double crossing with it. Otherwise $k$ centralises the whole category by the two hexagons and passage to subobjects, contradicting [A78.1](../present-dimensions.md) for the full centre and $Fk\ne1$. Apply [PR30.3](twisted-vacuum.md#3-a-phase-detected-by-an-ordinary-height-field) on the common further extraction supplied by §1, using step 1. Passing to this further extraction preserves the ordered energies.

**⟨1⟩3.** There is a uniform gap above the simple ground on the **whole joint sum**.

> **⟨2⟩1.** The zero multiplicities $m_z$ on an ordered extraction obey $Cm\ge0$.
>
> **Proof.** For each fixed $s>0$ the joint heat vector with the common subtraction has nonnegative image under $C$ by T-A. The bounds of §1 at $s/2$ give trace convergence on the extraction. Send $s$ through the positive integers to infinity on this extraction. The limiting heats converge to their zero multiplicities by domination at $s=1$.
>
> **⟨2⟩QED.** By §1 and step 2 one has $m_1=h\cdot m=1$. Apply the finite implication of PR29.1. If there were no uniform joint gap, some sequence of second energies in the joint sum would tend to zero. On an ordered extraction of that sequence the integer count would include an extra zero, a contradiction.

**⟨1⟩4.** The closed tests imply PR1.

**Proof.** Step 3, §1 and step 1 supply the joint gap, heat growth with exponent one and the required generator energies. Section 1 supplies the other three estimates. Use PR1 §2. In particular the use of [PR2 V5](vacuum.md#5-how-many-charges-need-a-separate-upper-energy-bound) here is after establishing the joint gap.

**⟨1⟩5.** Conversely PR1 gives (C), (G) and (III) on closed heights.

**Proof.** By [PR2 V5](vacuum.md#5-how-many-charges-need-a-separate-upper-energy-bound) all simple lowest energies are bounded. The joint heat bounds give bounded closed heat at each fixed time by L3. The joint gap above the unit and $n_1=1$ imply that the closed remainder at time $b\ge1$ is bounded by a constant times $e^{-(b-1)g}$ uniformly. The ground term is one, so take a large fixed $b$ for (C). The bounded lowest energies give (G) at that $b$, and L3 gives (III) on the identical vacuum column.

**⟨1⟩QED.** To prove (S), suppose shrinking closed effects have expectation differences bounded away from zero on a subsequence. Pass to a common PR1 extraction with supports shrinking to a point $x$ and take a weak compression limit $E$. By [L83.3 (5)](../local-time-limit.md), $E$ belongs to every $B(I)$ with $x\in I$, and it commutes with the represented neutral algebra of every subarc avoiding $x$ with clearance. For fixed $I\ni x$, the latter algebras generate $\pi A(I)$ by inner continuity, strong additivity of $A$ and normality on $I$ in [PR8 D1](inclusion.md). Irreducibility of $\pi A(I)\subset B(I)$ there makes $E$ scalar. The normalised closed heats converge in trace norm and the vacuum vectors converge, so their two expectations have the same limit. This contradiction proves (S). Combine with steps 4–5.

## 3. The four-arm graph

**Inputs.** Use the $3^{\mathbb Z_4}$ category, labels and signs of [PR28.2](seven-punctures.md#2-a-table-for-the-order-four-system) and [PR29.2](fewer-seams.md#2-the-order-two-seam-suffices). Write $U$ for the involution of PR29 (3) on ordinary heights and $\sigma_0$ for the simple over $2\cdot1+\sum r_g$ of PR28. Use any fixed PR10 interaction on this category, in particular [PR20](cut-bonds.md).

**Output PR31.3.** In §2 one can take $K=\{k\}$ for the lift of $\alpha_2$ and $P=\{\sigma_0\}$. Thus (G) asks just for
$$
 \liminf_n
 \frac{\operatorname{Tr}_{K_n^{\rm cl}}\big((1-U)e^{-bD_n}\big)}
                 {2Z_n^{\rm cl}(b)}>0.                              \tag{5}
$$
Together with (C) this says that the lowest odd energy in microscopic units is between two strictly positive constants times $1/n$, with the common ground subtraction. At zero field (5) holds with limiting ratio $6/13$, but the ratio in (C) tends to $1/13$.

**⟨1⟩1.** The weight condition of §2 holds and the odd space is precisely two copies of the $\sigma_0$ puncture.

**Proof.** Use PR29.2. Among $1,\pi,\varphi_+,\varphi_-,\sigma_0$, the only labels of positive $n_z$, only $\sigma_0$ has $s_z=-1$, and $n_{\sigma_0}=2$.

**⟨1⟩2.** The single object $\sigma_0$ generates the centre.

**Proof.** In the $\sigma_0$ column of [Grossman–Izumi, Theorem 3.8, p. 25](https://arxiv.org/pdf/1501.07679#page=25) the entry at the unit is $1/4$ and at $k$ it is $-1/4$. The entries at $\pi,k\pi$ and all four $\varphi$ have modulus $1/4$. The other $\sigma$ entries and the diagonal one have modulus at most $1/2$. Entries at $\nu,\mu$ vanish. Every label other than $1,k$ has dimension greater than two by PR29.2 step 2. Thus $C_{z,\sigma_0}=d_z C_{1,\sigma_0}$ occurs only for $z=1$. The centraliser of the generated subcategory is trivial. Apply the dimension identity of [A78.1](../present-dimensions.md) to conclude generation.

**⟨1⟩QED.** Use §2 and steps 1–2. The lower energy bound is the closed gap, and the upper bound follows from §2 step 1. Conversely under (C) a bounded scaled odd energy supplies a positive fraction at fixed $b$. At zero field the band has three states in each $\sigma_0$ copy out of thirteen total by [PR24](cup-cylinders.md) and PR28. Each contributes one after subtraction up to exponentially small error, and the remaining heat is exponentially small.

**Open.** For one fixed nonzero field, prove the strict closed purity and the odd fraction at a common aspect. Then check (S) for full height matrices and the vacuum comparison (P). The equivalence does not predict which coupling, if any, passes these tests.
