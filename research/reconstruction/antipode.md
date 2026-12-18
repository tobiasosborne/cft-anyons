# Is one projection and its exact half-turn enough?

*18 December 2026. PR13 (B2), by GPT-6.3 Astra. [Review](../reviews/reconstruction/antipode-review.md) · [Proof guide](README.md).*

**Inputs.** Use [B1](shared.md), including the reflection and two cylinder hypotheses and every sufficiently large even size. Fix one interval $I$ of length strictly between zero and half a turn. In the unit puncture let $T_n$ be translation by $n/2$ cells, $\alpha_n=\operatorname{Ad}T_n$. Thus $T_n^2=1$ by [A1–A2](../annulus-lattice.md). Use one unit heat state $\omega_n$ as in B1.

**Output B2.** The [full preparation requirement (I)](principle.md#2-a-criterion-for-any-unitary-input) is equivalent to the following lower bound. For each $0<\delta<1/2$ there is $c_\delta>0$ such that at every sufficiently large even size, every word projection $E$ in $I$ with $\delta\le\omega_n(E)\le1-\delta$ satisfies
$$
                       \omega_n(E(1-\alpha_n(E)))\ge c_\delta .        \tag{1}
$$
It is enough to test (1) on sufficiently large multiples of $40$. The preliminary reflection and cylinder hypotheses still use all large even lengths.

**⟨1⟩1.** If (I) holds then (1) holds.

**Proof.** The two translated projections commute and have equal means. Their disagreement probability is twice the left hand side. If the bound fails along any subsequence, pass to a further subsequence where the means converge in $[\delta,1-\delta]$. Apply B1 on $I$ and $I+1/2$.

**⟨1⟩2.** If (I) fails, there is a unit extraction on sizes divisible by $40$ with a nonzero proper projection $Q$ in every open arc, invariant under an implemented limit of the **exact** half-turns.

> **⟨2⟩1.** On the unit extraction of B1 step 1, the half-turns admit a further selection converging strongly with adjoints on physical inputs to a unitary involution $T$ preserving the ground line.
>
> **Proof.** The sizes are $20n$ for even target sizes $n$. As in [A58.2 step 1](../spatial-lift.md), the ordered coordinates of each complete finite limiting energy block are eventually invariant under all translations. Pass to matrix limits of the involutions on these blocks by a countable diagonal. They remain unitary involutions. The ground block has dimension one. Boundedness extends convergence from the block spans to every fixed input. No identification with a continuous rotation is used.
>
> **⟨2⟩2.** Let $P$ be the projection of B1 step 1, chosen to annihilate the vacuum. Then $TPT^*$ belongs to every open arc and annihilates the vacuum.
>
> **Proof.** The stationary projection $P$ preserves the simple ground line, so replace it by its complement if necessary. For each desired arc use implementing measurements supported in an inner subarc of its opposite. Translate by the exact half-turn and pass to products by ⟨2⟩1. This gives membership by [L83.3 (5)](../local-time-limit.md). The vacuum assertion follows from ⟨2⟩1.
>
> **⟨2⟩QED.** Take $Q=P\vee TPT^*$. Each arc algebra contains both projections and their join. The join is nonzero and kills the vacuum. Conjugation by $T$ interchanges the two projections, so it fixes $Q$.

**⟨1⟩3.** There are word projections $E_n$ in $I$ implementing $Q$ on that extraction.

**Proof.** Both summands of the join have positive contractive implementations inside $I$ by B1 step 1 and step 2. They commute in the limit since both belong to every arc and can be put in disjoint arcs. Their join is their sum minus their product. Implement this polynomial inside $I$, take real parts and clip to $[0,1]$ by uniform polynomial approximation as in [G3 step 1](puncture.md). Denote the resulting contractions by $C_n$. Round at $1/2$ to projections $E_n$. Since $(E_n-C_n)^2\le C_n(1-C_n)$ and the right side converges strongly to zero, the rounding preserves implementation. Projections lift to the full word algebra by zero on unrepresented summands.

**⟨1⟩QED.** On these sizes $E_n$ and $\alpha_n(E_n)$ both implement $Q$. By convergence of the heat in trace norm, their common mean tends to a number in $(0,1)$, while the left hand side of (1) tends to zero. This contradicts (1) for some fixed $\delta$, even with the schedule restricted as stated. Use step 1 for the other direction.

**Interpretation.** On a fixed pair of opposite arcs, one may use the very same binary quantum measurement twice. A microscopic staggered action of the half-turn does not spoil the test. The join in step 2 removes that ambiguity without assuming a momentum estimate.
