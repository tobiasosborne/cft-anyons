# Can different sequences of ring sizes give inequivalent conformal theories?

*18 December 2026. A90, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Does the uniform construction determine one represented net and one scaling limit along all integer sizes? The comparison of [R37](conformal-refinement.md) only compares two lengths whose ratio has a positive finite limit.

**Idea.** Remember the whole ball of measurements on each rational arc. In any limit, duality and local approximation identify that ball exactly. [A89](intermediate-rigidity.md) leaves finitely many compact sets of possible data, allowing for basis choices. The comparison at consecutive sizes prevents jumps between them.

## 1. Compact data

**Inputs.** Take a fixed input of [R63](uniform-conformal.md), so $1<d<2$. Keep one copy per simple $z\in Z(\mathcal C)$, writing $K_N=\bigoplus_z K_{z,N}$, $H_N=\bigoplus_z H_{z,N}$ in the units of R63 (1). Let $M_N(I)$ be the algebra of joint neutral word actions on the cells in a proper open arc $I$ as in [A68 §1](charge-support.md). Use the joint modes $E_{m,N},P_{m,N}$ of [R33 §1](cup-wave.md) with $\lambda=\lambda_0$. Write $\mathcal H=\bigoplus_z\ell^2(\mathbb N)$ with coordinates starting at one and $\Omega$ the first unit coordinate. Embed by an isometry $i_N:K_N\to\mathcal H$ onto the initial coordinates in each label, in order of increasing energy, taking the normalised ground vector to $\Omega$ for all sufficiently large $N$. Choose arbitrary bases within ties. Extend operators by zero using $i_N$.

Use the following tuple $a_N$.

- The energy lists with multiplicities in $[0,\infty]$, padded by infinity, separately by label.
- All entries in the fixed basis of every $i_NE_{m,N}i_N^*$, $m\in\mathbb Z$, compactifying each complex entry by $w\mapsto w/(1+|w|)$ into the closed disk.
- For every arc with rational endpoints in turns, the compact set $i_N M_N(I)_1 i_N^*$, where the subscript means the closed operator norm unit ball. Use Hausdorff distance on nonempty compact subsets of the contraction ball of $B(\mathcal H)$ with a metric for the weak operator topology.

Use a summably weighted product of bounded metrics on these data. A joint limit has time-zero algebras $\mathcal A(I)$, with restriction $B(I)$ to the unit, limiting time generator $H$ and modes $E_m,P_m$.

**Output A90.1.** The data lie in a compact metric space. Every cluster tuple is exactly the tuple of a joint limit in R63.2, with no infinite energy coordinates, with the actual mode entries and with whole unit balls $\mathcal A(I)_1$. The tuple determines this represented net and the stress actions on the given coordinates.

**⟨1⟩1.** The ambient product is compact and metrizable.

**Proof.** The weak contraction ball is compact metrizable by diagonal selection on the countable basis. On a compact metric space all distance functions to nonempty compact subsets form a compact family in uniform norm. Indeed pass to a limit on a countable dense set and use the common Lipschitz bound one for uniform convergence. The limit is the distance to its zero set by taking convergent subsequences of closest points at each fixed argument. The uniform distance of distance functions equals Hausdorff distance by the triangle inequality and evaluation on the sets themselves. Use countability of the product.

**⟨1⟩2.** On any subsequence with convergent data one can pass to R63.2 in these coordinates. All fixed energy entries are finite in the limit and the limiting mode entries are uncompactified finite numbers.

**Proof.** Use the diagonal extraction of [A48.3](charged-heat.md) and [L83.3](local-time-limit.md), keeping the chosen ordered bases. Each label has infinitely many finite limiting coordinates by [A50.2](heat-rank.md). [R32.2](cup-mode-bound.md) gives full output limits for the energy modes on this coordinate span after further selection. Apply R63.2. If a simultaneous diagonalisation inside a finite energy eigenspace is used for an auxiliary extraction, return to the chosen coordinates by taking a further convergent subsequence of the change of basis on every fixed limiting block. Each block is eventually separated on either side from the other limiting energies by the ordered convergence and finite multiplicities. Such changes preserve convergence after conjugation by their blockwise limit, since their norms are one.

**⟨1⟩3.** For every proper $I$,
$$
        \bigcap_{J\supset\supset I}\mathcal A(J)=\mathcal A(I),        \tag{1}
$$
where it suffices to take rational proper $J$ containing $\overline I$.

**Proof.** On the unit this follows by single-diamond duality of R63.2 and inner continuity on the complementary open arc. Indeed the complementary arcs of these $J$ exhaust that arc. Given a member of the intersection, its unit restriction therefore lifts to $\mathcal A(I)$ by A68.1. This lift and the member agree by injectivity of unit restriction on any one of the larger arcs. The reverse inclusion is isotony.

**⟨1⟩4.** On the extraction of step 2 the compact set at each rational arc $I$ is $\mathcal A(I)_1$.

> **⟨2⟩1.** Every member of the compact limit belongs to this ball.
>
> **Proof.** It is a weak limit of contractions on $I$, hence belongs to $\mathcal A(J)$ for every larger arc as in (1) by L83.3 (5). Use step 3.
>
> **⟨2⟩2.** Every member $X$ of this ball has representatives in $M_N(I)_1$ converging strongly with adjoints on $\mathcal H$ after extension by zero.
>
> **Proof.** The algebra of operators with bounded representatives in $M_N(I)$ converging in the sense of [L78 (1)](local-reconstruction.md) is a von Neumann algebra by L78.3. It contains every smaller inner generator and thus $\mathcal A(I)$ by L83.3 (5). L78.4 turns this implementation into strong convergence with adjoints. For bounded representatives $X_N$ replace them by $X_N f(X_N^*X_N)$ with $f(t)=1/\max(1,\sqrt t)$. By polynomial approximation on a common bounded interval and strong convergence of $i_N i_N^*$ to one this preserves the limit including adjoints. The new operators are contractions.
>
> **⟨2⟩QED.** The two inclusions follow from ⟨2⟩1–2 and Hausdorff convergence.

**⟨1⟩QED.** Steps 1–4 identify all entries. Inner continuity recovers every arc from the rational ones. The mode operators on the energy span are given by their entries. R33.1 (2) determines every $P_m$, including $P_0=-[E_1,E_{-1}]/2$, on this invariant span. Hence R33.2 and [R34.1](cup-conformal.md) determine the two stress actions by the real smeared closures. Time gives the spacetime translates.

## 2. A single equivalence class

**Inputs.** Use §1 with the equivalence of A89.2. In particular unitaries act separately by label, preserve the vacuum and intertwine both stress actions.

**Output A90.2.** All joint limits at this fixed categorical input are equivalent, with the same energy lists for every puncture.

**⟨1⟩1.** Two cluster tuples of equivalent limits have identical energy lists and lie on the same compact orbit of changes of basis within equal-energy blocks in each label, fixing $\Omega$. Conversely membership in the same such orbit gives equivalence.

**Proof.** Intertwining time forces precisely the indicated block form in ordered coordinates. Intertwining the stress generators gives conjugacy of $E_m$ by R33.2. Even projective intertwining of smooth flows with exact Möbius intertwining suffices. For each real trigonometric smearing of one ray the discrepancy of the two one-parameter unitary groups is a continuous scalar character, so the generators differ by a scalar. After complexification the nonzero modes have nonzero energy transfer, forcing that scalar to vanish, and the zero modes are Möbius generators. Conjugacy of the balls is exactly conjugacy of the algebras on rational arcs. Use §1 QED for the converse. The product of the finite block unitary groups fixing $\Omega$ is compact by diagonal selection. Blockwise convergence gives strong convergence with adjoints, hence uniform convergence of conjugation on the weak contraction ball in its metric, by testing fixed entries. Each mode entry transforms by finite sums within fixed blocks. Thus the orbit is compact.

**⟨1⟩2.** All cluster tuples lie in a finite union of disjoint compact orbits. The distance from $a_N$ to the union tends to zero.

**Proof.** Apply A89.2 to §1 and step 1. Any subsequence a positive distance away would have a cluster point by §1.

**⟨1⟩3.** If $a_{N_j}$ and $a_{N_j+1}$ both converge as $N_j\to\infty$, their limits belong to the same orbit.

**Proof.** Use §1 on both sequences and the common comparison extraction of R63.2 at ratio one. The tuples persist on it. R37.2 gives the joint unitary identification of the vacuum, every puncture, the algebras and the stress actions, with Möbius intertwining exact and smooth actions projectively intertwined. Apply step 1.

**⟨1⟩QED.** Distinct compact orbits in the finite list have strictly positive mutual distances. By step 2 every sufficiently large size has a unique closest orbit. If its identity changed infinitely often, pass to convergent pairs of consecutive tuples at such changes with the two distinct orbits fixed. This contradicts step 3. Thus there is just one orbit of cluster tuples. Any joint extraction can be further restricted to one with convergent tuples without changing its inner algebras by L83.3 (5) or its already chosen modes. Use §1 and step 1.

## 3. Comparisons on the whole sequence

**Inputs.** Fix one cluster tuple as reference with its $\mathcal H,H,\mathcal A,E_m,P_m$. Write $\mathcal V$ for the span of the energy eigenvectors. Denote the one-cell rotations of [A74.3](charged-angles.md) by $S_N$ on the direct sum and their stress limit in radians by $R$.

**Output A90.3.** There are label-preserving isometries $j_N:K_N\to\mathcal H$ taking the ground to $\Omega$ for all sufficiently large sizes, with the following simultaneous limits.

- For every $\beta>0$, $j_N e^{-\beta H_N}j_N^*\to e^{-\beta H}$ in trace norm. Real times converge strongly with adjoints, uniformly on compact time intervals, and $j_NS_N^{k_N}j_N^*\to R(2\pi s)$ strongly with adjoints whenever $k_N/N\to s$.
- On $\mathcal V$ the $E_{m,N}$ and $P_{0,N}$ converge in full output norm after extension by $j_N$. The other current modes converge there in matrix entries.
- For every proper arc $I$ the weak cluster points of the extended unit balls of $M_N(I)$ are exactly $\mathcal A(I)_1$. Each member has contractive representatives supported in $I$ converging strongly with adjoints on the entire sequence. Fixed finite products of these representatives, including adjoints and physical time translates, converge in the same sense.

**⟨1⟩1.** There are choices $j_N=U_N i_N$ with $U_N$ in the compact block group of §2 for which the tuples converge to the reference.

**Proof.** Keep the ordered energy lists as lists, measuring the remaining entries and sets after extension by $U i_N$. Minimise the product metric distance to the reference over this group for each $N$. The distance is continuous by finite block matrix multiplication and the weak ball argument of §2 step 1. On every subsequence there is a further subsequence of the original tuples converging to a point of the reference orbit. One fixed inverse change of basis there makes the distance tend to zero, since all the fixed block entries have finite limits. Thus the minima tend to zero. The choice need not preserve the last partially filled block.

**⟨1⟩2.** The heat and real-time assertions hold, with $j_Nj_N^*\to1$ strongly.

**Proof.** On every initial finite sum of complete limiting blocks all coordinates are occupied eventually. The energies there tend to their limiting values uniformly within each block, so the assertions there hold after any of the chosen block rotations. For heat use the uniform trace tail of L83.3 step 1 at $\beta/2$ from A48.2–3, cutting between complete limiting blocks. For the other assertions use density and the norm bound one.

**⟨1⟩3.** The mode and shift assertions hold.

**Proof.** From any subsequence take a further joint extraction of §1 and R63.2 on the original coordinates and extract $U_N$ converging blockwise. R32.2 gives full mode convergence for energies and the zero current there, and R33.1 gives the other current entries. A74.3 with [R36](stress-rotation.md) as in R63.2 gives the shifts. For inputs in $\mathcal V$ applying $U_N^*$ uses only a fixed finite set of coordinates. Strong convergence of $U_N$ handles full outputs. The resulting limits are exactly those of the reference by step 1 and §1 QED, including the stress rotation. Density handles arbitrary shift inputs. This further subsequence argument proves all assertions on the original sequence.

**⟨1⟩4.** The local assertion holds for every proper arc.

> **⟨2⟩1.** Every weak cluster point of the balls for $I$ belongs to $\mathcal A(I)_1$.
>
> **Proof.** Place $I$ compactly in each larger rational arc. Apply the ball convergence of step 1 and (1).
>
> **⟨2⟩2.** Every $X$ in $\mathcal A(J)_1$ on a rational arc $J\Subset I$ has bounded representatives on $I$ converging strongly with adjoints.
>
> **Proof.** Step 1 gives weak approximants on $J$ at all sizes. Apply L83.1–2 for the time averages in the clearance to $I$, using step 2 and the same interaction bounds as A48.3. The comparisons are $j_N^*$ and the Gram condition follows from step 2.
>
> **⟨2⟩QED.** L78.3 makes the algebra implementable on $I$ weakly closed. Apply inner continuity to ⟨2⟩2 and clip as in §1 step 4. Use ⟨2⟩1 for the reverse inclusion.

**⟨1⟩QED.** Steps 1–4 give the required isometries and limits. Multiply the bounded strongly convergent sequences and their adjoints, using step 2 for time translations and the same argument for shifts with convergent angles.

**Scope.** The equivalence and the existence of comparison isometries do not single out bases in degenerate energy spaces or an exact embedding between successive finite algebras. Local representatives are chosen for the limiting operations. Products of arbitrary weakly converging representatives need not have this limit.
