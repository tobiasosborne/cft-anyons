# Which charged states can an arc create from the vacuum?

*18 December 2026. A68, by GPT-6.3 Astra. [Review record](reviews/charge-support.md).*

**Question.** The nonzero transition of [A54](arc-fields.md) can start on an excited state. Is there an exact test for the states obtainable from the vacuum?

**Idea.** First show that a neutral word on the unit puncture determines its action in every puncture, even for an arc longer than half a turn. Then use the commutant of the exterior on the direct sum. Its vacuum orbit has a support projection which can be computed in the unit copy.

## 1. One local algebra for all punctures

**Inputs.** Use [A48 §§2–3](charged-heat.md) with its uniform cups and buffered crossings, $\mathcal D>1$ and any joint local extraction. Suppress the repeated seam copies. On $H=\bigoplus_z H_z$ let $e_z$ be the coordinate projections and $\mathcal A(I)$ the joint neutral word algebra of [L83.3 (5)](local-time-limit.md). Write $M_z(I)$ for its restriction to $H_z$, $M(I)=M_1(I)$, and $\mathcal M=\bigvee_I M(I)$ for the unit global algebra. All arcs are proper in the sense of [A66 §1](arc-cyclicity.md). We use the ordered coordinate comparisons, including on subsequences. Implementation on physical inputs includes the adjoint and the full output norm of [L78 (1)](local-reconstruction.md).

**Output A68.1.** Restriction to $H_1$ is a normal isomorphism $\mathcal A(I)\to M(I)$. Write $A\mapsto\widehat A$ for its inverse and
$$
              \pi_z^I(A)=\widehat A|_{H_z}.
$$
These are normal unital maps, the latter surjective star homomorphisms. They agree under inclusion of arcs and intertwine short time evolution within the clearance of a larger arc. Every $A\in\mathcal M'$ has the same lift in all arcs, commuting with all joint neutral algebras.

**⟨1⟩1.** For a centred arc $I$ there is a normal homomorphism from a unit arc on a longer ring into $B(H)$ whose unit coordinate is an isomorphism onto $M(I)$.

**Proof.** Use the given sizes $n$ as targets, $20n$ as sources and the common centred chart $I/20$ on the source. Extract as in A66.2 step 1. Apply [A62 §§1–2](local-resizing.md) simultaneously to all finitely many target punctures by further subselection and the persistence of implementation in A62.1. Take the direct sum of the maps on the source unit arc. Here $x=1/20>|I|/20$ and the chart is shorter than half a turn. The unit coordinate is an isomorphism by [A65.2](arc-faithfulness.md). The original inner algebras persist on the subsequences by the two descriptions in L83.3 (5).

**⟨1⟩2.** The range of the map in step 1 equals $\mathcal A(I)$ jointly.

> **⟨2⟩1.** Each source inner generator has image in $\mathcal A(I)$.
>
> **Proof.** Take its common bounded word representatives compactly inside the source arc, as in A62.2 step 1. They implement the direct sum of their images by A62.1 and have positive clearance inside the target arc. Apply the weak inclusion of L83.3 (5) there. Normality gives the same inclusion for the generated algebra.
>
> **⟨2⟩2.** Every joint inner generator on the lossless side of L83.3 (5) at the target is in the range.
>
> **Proof.** Lift the finite actions to bounded coupons by zero on unrepresented blocks. The same coupons fit compactly in the source chart. On a further subsequence extract a single weak compression limit in the source unit copy. By A62.2 step 2 this belongs to the source arc algebra and its images are precisely the target limits in all copies. The target generator retains all its coordinates on the further subsequence.
>
> **⟨2⟩QED.** The range is a von Neumann algebra by the normal image argument of A62.2 step 4. Use both substeps. Suppressing seam multiplicities changes neither the joint word operators nor convergence, since the finite actions repeat with identical coordinate comparisons by A48.3.

**⟨1⟩3.** The restriction and compatibility assertions hold for every proper arc.

**Proof.** Steps 1–2 give injectivity for centred arcs. Use [A58.2](spatial-lift.md) to rotate any arc to that position jointly. Restriction is normal and onto by definition, with normal inverse by order preservation in both directions. For nested arcs the two lifts lie in the larger algebra with identical unit restrictions. Apply injectivity. The same argument applies to time translates by L83.3 (6), since time acts separately on the copies.

**⟨1⟩QED.** A66.1 puts $\mathcal M'$ in every arc. Lifts agree on overlapping arcs by using a smaller arc in their intersection and step 3. Connect arbitrary arcs by a finite chain of overlapping arcs. The lift commutes with each arc by injectivity there. Steps 1–3 give the other assertions.

## 2. A common kernel on all arcs

**Inputs.** Keep §1. For $A\in\mathcal M'$ write $\pi_z(A)$ for the common restriction of its lift. Let $\omega_{z,\beta}$ denote the normalised state of the limiting heat $e^{-\beta D_z}$.

**Output A68.2.** For every $z$ there is a central projection $S_z\in\mathcal M'$ such that
$$
      \ker\pi_z^I=(1-S_z)M(I)\quad\text{for all }I .
$$
The intersection $S_*=\prod_z S_z$ is nonzero. For constants $C,c>0$ depending only on the A48 data and crossings, at sufficiently small $\beta>0$,
$$
                       \omega_{1,\beta}(1-S_*)\le C e^{-c/\beta}.       \tag{1}
$$

**⟨1⟩1.** Let $R_I$ be the largest kernel projection on $M(I)$. For any proper $J$ the projection $Q_J=\bigvee_{I\Subset J}R_I$ is killed on $J$ and belongs to $\mathcal M'$.

> **⟨2⟩1.** $R_I$ exists, is central in $M(I)$ and increases under inclusion. $Q_J$ belongs to the kernel on $J$.
>
> **Proof.** Apply A62.2 step 4 to the normal map in §1. Use compatibility and normality in the larger arc.
>
> **⟨2⟩2.** $Q_J$ commutes with $D_1$.
>
> **Proof.** For $I\Subset I'\Subset J$ and sufficiently small $|t|$, $\tau_t(R_I)\in M(I')$ is still killed by §1. Thus $e^{itD_1}R_IH_1\subseteq Q_JH_1$ for these times. Use positive-energy continuation against the orthogonal complement as in A65.2 step 2, take the closed span over $I$ and use both time signs.
>
> **⟨2⟩QED.** Apply A66.2 to $Q_J$ using the two substeps.

**⟨1⟩2.** All $R_I$ coincide.

**Proof.** Enlarge $I$ to $J$ with $I\Subset J$. By step 1 and §1 the common lift of $Q_J$ vanishes in $z$ in every arc. Hence $R_I\le Q_J\le R_K$ for any arc $K$. Interchange $I,K$. Write $S_z=1-R_I$. Then $R_I=Q_J$ and the normal kernel description gives the claim.

**⟨1⟩3.** Any projection $R\in\mathcal M'$ has positive contractive word representatives of $\widehat R$ on the joint space in any prescribed open arc.

**Proof.** Work in a strictly smaller arc inside the prescribed one. By §1 the projection belongs to its joint algebra. Apply the argument of [A59.1 ⟨1⟩1](arc-response.md) directly on the joint sum. The implementation algebra on the larger arc is a von Neumann algebra by L78.3 containing all the inner generators. Take unitary representatives of $2\widehat R-1$, take real parts, lift by zero on missing blocks and use $u\mapsto(1+u)/2$.

**⟨1⟩QED.** Take $R=1-S_z$ in step 3 on an arc shorter than half a turn. The limiting $z$ expectation is zero. Apply [A53.2 (5)](arc-heat.md) to the same words in both copies and send the size to infinity at fixed sufficiently small $\beta$, using A48.3 heat tails. This bounds $\omega_{1,\beta}(1-S_z)$ by $K e^{-c_0/(2\beta)}$. Sum over the finite set of commuting projections to obtain (1), which excludes $S_*=0$.

## 3. The exact orbit of the vacuum

**Inputs.** Let $P$ project onto $H_\Omega=\overline{\mathcal M\Omega}$ from A66.3. On a fixed proper arc $I$ let $\mathcal F_z(I)$ consist of limits $B:H_1\to H_z$ implemented on physical inputs by uniformly bounded endpoint coupons $B_z(t_n)$ of A54.2 supported on a fixed compact subarc of $I$. Use compatible cuts in $I$. The bound and compact subarc may depend on the sequence.

**Output A68.3.** For every $I,z$,
$$
          \overline{\{B\Omega:B\in\mathcal F_z(I)\}}
                         = \pi_z(P)H_z .                               \tag{2}
$$
In particular there is a nonzero vacuum transition exactly when $P\le S_z$. If $P=1$, the orbit is dense in the whole charged space and every nonzero $B\in\mathcal F_z(I)$ acts nontrivially on $\Omega$.

**⟨1⟩1.** Each such $B$ satisfies $BP=\pi_z(P)B$ and $B^*B\in M(I)$.

**Proof.** Take the representatives of §2 step 3 for $\widehat P$ on a separated exterior arc. A54.2 gives exterior intertwining at each size and writes the finite square as the unit action of a bounded word on the chosen support. Pass through the two products by L78.3 step 1 on the direct sum and apply the weak inclusion of L83.3 (5) for the square, extracting the other coordinates if needed.

**⟨1⟩2.** If $\overline{I^c}\subset J$ then every operator in $e_z\mathcal A(J)'e_1$, viewed as a map from $H_1$ to $H_z$, is in $\mathcal F_z(I)$.

> **⟨2⟩1.** For $\overline{I^c}\subset K\Subset J$ let $N_n$ be the full commutant on the finite direct sum of the joint word algebra on the cells of $K$. Then $\mathcal A(J)'\subseteq\mathcal R(N)$.
>
> **Proof.** The finite $N_n'$ are exactly the joint word algebras there by the bicommutant identity. Their subsequential weak compressions lie in $\mathcal A(J)$ by L83.3 (5) using a basis region strictly between $K$ and $J$. Apply L78.3 (4).
>
> **⟨2⟩QED.** The finite sector projections commute with the word actions and implement the physical projections. Take the $z,1$ block of the representatives from ⟨2⟩1. They intertwine the exterior exactly. The complementary cells fit compactly in $I$ for large sizes. A54.2 converts the bounded maps to uniformly bounded coupons there, using its factor $\sqrt{d_z}$ after rescaling.

**⟨1⟩3.** On the direct sum, with $\Omega$ in the unit copy,
$$
                       \overline{\mathcal A(J)'\Omega}=\widehat P H .
$$

**Proof.** The orbit projection lies in $\mathcal A(J)$ by reduction and is the smallest projection there fixing $\Omega$, since each such projection fixes the whole commutant orbit. The lift $\widehat P$ fixes $\Omega$. If another projection fixes it, its unit restriction dominates $P$ by separation on $PH_1$ in A66.3 and centrality of $P$. The order is reflected by the isomorphism of §1.

**⟨1⟩QED.** Step 1 gives inclusion in the right side of (2). Apply $e_z$ to the dense orbit of step 3 and use step 2 for the reverse inclusion. Since $P$ is a minimal central projection by A66.3, $\pi_z(P)\ne0$ is equivalent to $P\le S_z$ by §2. For $P=1$ the final assertion follows from step 1 and separation for $B^*B$.

**Scope.** The closure in (2) allows the coupon norms to grow with the accuracy requested. It concerns a fixed extraction and full physical convergence with adjoints. To keep the conjugate endpoint as well one can take a further subsequence for its weak limit and use the simultaneous collar averages of A54.3 steps 2–3 on the pair. Equation (1) alone does not place the vacuum in $S_*$. No identification of inequivalent superselection sectors or of the continuum braiding is used.
