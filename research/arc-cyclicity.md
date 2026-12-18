# How much of the vacuum representation can a single arc generate?

*18 December 2026. A66, by GPT-6.3 Astra. [Review record](reviews/arc-cyclicity.md).*

**Question.** There is an excitation in every arc by [A63](vacuum-motion.md). If we allow arbitrary local neutral operations on the ground vector, does each arc reach the same closed space as the entire circle?

**Idea.** First examine projections fixed by time. On a sufficiently large ring a translated copy of such a projection fits beside any other operation in the chart. The comparison of local algebras brings commutation back to the original ring. Apply this to the projection onto the states an arc can generate.

## 1. Commutants and complementary arcs

**Inputs.** Use [A48 §§2–3](charged-heat.md) with its uniform cup and buffered crossing hypotheses, $\mathcal D>1$ and any joint local extraction. Denote the unit copy by $H$, its energy by $D$, its simple ground vector by $\Omega$ and its neutral net by $M$. A proper arc here is a connected open interval of the circle with nonempty interior and positive-length complement. Write $I^c$ for its open complementary arc and
$$
          \mathcal M=\bigvee_{I\ \mathrm{proper}}M(I),\qquad
          H_\Omega=\overline{\mathcal M\Omega}.
$$

**Output A66.1.** If $\overline{I^c}\subset J$ for proper arcs, then
$$
                         M(I^c)\subseteq M(I)'\subseteq M(J).           \tag{1}
$$
In particular $\mathcal M'$ lies in every proper arc algebra.

**⟨1⟩1.** For any nonempty finite interval of cells with nonempty complement, the word algebra in the unit copy has commutant exactly the complementary word algebra.

**Proof.** By [A54.2](arc-fields.md) with $p=1$, every contraction commuting with the first interval is a word contraction in the complementary interval. Use a common cut before the latter. The reverse inclusion is locality of [A2](annulus-lattice.md).

**⟨1⟩2.** Choose $K\Subset I$ with $\overline{K^c}\subset J$. Then $M(I)'$ has representatives on the finite complements of $K$ with adjoints on physical inputs.

**Proof.** In [L78.3 (4)](local-reconstruction.md) on the unit copy take the finite algebras on the complements of $K$. Their commutants are the word algebras of $K$ by step 1. All subsequential weak compressions of those commutants belong to $M(I)$ by [L83.3 (5)](local-time-limit.md). Indeed the unit word actions lift to equally bounded coupons by zero on unrepresented blocks. Extract jointly in the remaining punctures, and use a basis region strictly between the support and $I$. Taking commutants gives the assertion.

**⟨1⟩QED.** The finite complements eventually fit compactly inside $J$. Their implemented actions belong to $M(J)$ by the same weak inclusion as in step 2. Locality gives the first inclusion. For any given $J$ take $I$ with $\overline{I^c}\subset J$ and use $\mathcal M'\subseteq M(I)'$.

## 2. A stationary local projection is central

**Inputs.** Use §1 with [A62 §§1–2](local-resizing.md), [A64 §3](local-angles.md) and [A65 §2](arc-faithfulness.md). Use physical time $\tau_t$ and any spatial lift of [A58 §2](spatial-lift.md), writing $\alpha_s$ for its adjoint action. Let $P\in M(I)$ be an orthogonal projection fixed by $\tau_t$ for all $t$.

**Output A66.2.** $\alpha_s(P)=P$ for every $s$, and $P\in\mathcal M'$. Thus it is a central projection of $\mathcal M$ represented in every proper arc.

**⟨1⟩1.** By translating first, take $I$ centred at zero. For any concentric proper arc $J$ with $I\Subset J$ we can compare $M(J)$ to the unit arc algebra on $J/20$ on a ring twenty times as long. Under this isomorphism $P$ has a preimage $Q$ in the algebra on $I/20$ fixed by source time and by the source spatial lift.

> **⟨2⟩1.** Use the given ring sizes $n$ as targets and $20n$ as sources. Take the implementing subsequence of the chosen target lift, then a joint extraction for the sources and an implementing subsequence for a source lift. Take the comparison subsequence of A62–65.
>
> **Proof.** These extractions exist by A48.3 and A58.2. Further subsequences keep the original inner nets for the comparisons by the weak and lossless descriptions in L83.3 (5). The source chart $J/20$ has length below $1/2$ and the ratio $1/20$ is strictly larger than its length. Thus A65.2 gives an isomorphism $\Phi$ onto $M(J)$, mapping the inner algebra on $I/20$ onto $M(I)$ by A62.2. Write $\widetilde M,\widetilde\tau,\widetilde\alpha$ for the source net and actions.
>
> **⟨2⟩2.** $Q=\Phi^{-1}(P)$ is invariant as stated.
>
> **Proof.** For small $|t|$, A62.2 with the clearance in $J/20$ gives $\Phi(\widetilde\tau_t(Q))=\tau_{20t}(P)=P$. Use injectivity and iterate. Since $|I|/20<1/10$, [A59.1 ⟨1⟩2](arc-response.md) gives spatial invariance.
>
> **⟨2⟩QED.** The initial translation is legitimate by A58.2, which commutes with time and preserves $\mathcal M$. The construction uses only the fixed chart and works for each indicated $J$.

**⟨1⟩2.** The target spatial action fixes $P$.

**Proof.** Choose bounded representatives of $Q$ in a slightly larger source arc still compactly inside $J/20$ by A59.1 step 1. They implement $P$ at the target. For sufficiently small fixed $|s|$ use shifts by integers $j_n$ with $j_n/n\to s$ implementing the chosen target lift. The shifted representatives still lie in the common chart. On the source they implement $\widetilde\alpha_{s/20}(Q)=Q$ by A64.3, which permits these same integers on the source implementing subsequence. Thus by A62.1 they again implement $P$ on the target. Conjugation by the implementing target shifts gives $\alpha_s(P)=P$. The group law gives all $s$.

**⟨1⟩3.** $P$ commutes with $M(B)$ for every proper arc $B$.

**Proof.** By step 2 rotate $B$ to be concentric with $I$. Choose $J$ containing both closures and use step 1 for this chart. In the source move $Q$ by half a turn without changing it. The resulting support is disjoint from $B/20$, so $Q$ commutes with $\widetilde M(B/20)$. Apply $\Phi$ and A62.2 and undo the rotation of $B$.

**⟨1⟩QED.** Step 3 gives $P\in\mathcal M'$ and §1 gives membership in each proper arc algebra. Undo any initial translation.

## 3. Cyclicity, separation and irreducibility

**Inputs.** Keep §§1–2. A vector is cyclic for an algebra on a Hilbert space when its orbit has dense linear span, and separating when no nonzero operator of the algebra kills it. Use the restrictions to $H_\Omega$ where specified.

**Output A66.3.** For every proper arc $I$,
$$
                         \overline{M(I)\Omega}=H_\Omega .              \tag{2}
$$
The projection onto $H_\Omega$ belongs to every arc algebra and commutes with every arc algebra, with time and with the chosen spatial action. The restricted net has a cyclic and separating vacuum on each proper arc. Its global von Neumann algebra on $H_\Omega$ is $B(H_\Omega)$.

**⟨1⟩1.** The projection $P_I$ onto $\overline{M(I)\Omega}$ lies in $M(I)'$ and commutes with time.

**Proof.** The subspace reduces $M(I)$ by the star algebra property. For $K\Subset I$ and $A\in M(K)$, $e^{itD} A\Omega=\tau_t(A)\Omega$ lies in this subspace at all sufficiently small $|t|$ by L83.3 (6). Test against its orthogonal complement and use positive-energy continuation as in [A63.1 ⟨1⟩2](vacuum-motion.md) for all $t$. The closed span of the inner orbits is $\overline{M(I)\Omega}$ by inner continuity, since orthogonality passes to the weak closure. Use both signs of time.

**⟨1⟩2.** Equation (2) and the assertions about the projection hold.

**Proof.** By (1) the projection in step 1 belongs to a proper arc algebra. Section 2 makes it central and spatially invariant. It fixes $\Omega$, so its range contains $\mathcal M\Omega$. The reverse inclusion of closed spaces follows from $M(I)\subseteq\mathcal M$. Apply §1 as well.

**⟨1⟩3.** The restricted vacuum is cyclic and separating for every $M(I)|_{H_\Omega}$.

**Proof.** Cyclicity is (2). If an element kills the vacuum, locality makes it kill the orbit under any disjoint proper arc, dense by (2).

**⟨1⟩4.** Every self-adjoint element $X$ of $\mathcal M'$ is scalar on $H_\Omega$.

> **⟨2⟩1.** For all sufficiently small $|t|$ one has $[X,\tau_t(X)]=0$.
>
> **Proof.** By §1 take $X$ in a small arc algebra. Its time translate lies in a slightly larger proper arc algebra for these times by L83.3 (6). Use $X\in\mathcal M'$.
>
> **⟨2⟩2.** $X\Omega$ lies in the ground line.
>
> **Proof.** Take the ground expectation in ⟨2⟩1. With $Q_E$ the spectral projections of $D$, this gives $\sum_{E>0}\|Q_E X\Omega\|^2\sin(t E)=0$. Integrate from $0$ to any sufficiently small $s>0$. The series is absolutely uniformly convergent before integration. Each resulting term is nonnegative, with factor $(1-\cos(sE))/E$. For each $E>0$ this factor is positive at some admissible $s$. Thus every positive-energy component vanishes. Use simplicity of the ground.
>
> **⟨2⟩QED.** Commute $X$ through $\mathcal M$ and apply ⟨2⟩2 on its ground orbit. Use density in $H_\Omega$.

**⟨1⟩QED.** Steps 2–3 give the first assertions. Any operator commuting with the restricted net extends by zero on $H_\Omega^\perp$ to an element of $\mathcal M'$ since the subspace reduces $\mathcal M$. Apply step 4 to real and imaginary parts. The bicommutant theorem gives the asserted global algebra.

**Scope.** This is the Reeh–Schlieder property on the vacuum representation of the neutral net. The generated space is nontrivial by A63.3. It need not have been identified with the entire unit-puncture heat space. Nothing here assumes conformal covariance or identifies the charged representations.
