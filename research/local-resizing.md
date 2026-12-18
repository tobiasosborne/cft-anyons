# Can an arc keep its operations when the rest of the ring changes size?

*18 December 2026. A62, by GPT-6.3 Astra. [Review record](reviews/local-resizing.md).*

**Question.** Can we pass from a test of vanishing on physical inputs to a map of entire local algebras, without a proposed identification of the eigenvectors at different sizes?

**Idea.** Use the very same word on two rings. First make it converge on the second ring by a short time average. On the first ring this changes a carried word by arbitrarily little on physical inputs. [A61](varying-ring.md) transfers the small error back to the second ring.

## 1. Keeping the same representatives

**Inputs.** Use [A60](cup-pressure.md) and [A61 §§1–2](varying-ring.md) with their hypotheses. Fix $0<b<1/2$, lengths $n\to\infty$ and $l=l_n$ with $l/n\to x>b$. On both rings take the joint ordered heat and local extractions in [A48.3](charged-heat.md), by common subselection. Use the source unit sector at $n$ and a target sector $z$ at $l$, with energies $D_{1,n},D_{z,l}$. Use centred segments of the same $m_n=\lfloor bn\rfloor$ cells, placing the marked central cell at position zero on each ring, with a fixed convention for rounding. A word means a coupon on that segment, acting by [A2](annulus-lattice.md) on either ring. Convergence on physical inputs includes the adjoint, in the full output norm of [L78 §§1,4](local-reconstruction.md).

Use $\mathcal R$ of L78.3 for the source word sequence, on the one unit copy. This is the algebra of actions implemented on physical inputs. The target space is $H'_z$. Its limiting energy is denoted by $D'_z$ and the source energy by $D_1$.

**Output A62.1.** On a common further subsequence there is a normal unital star homomorphism
$$
                         \Phi:\mathcal R\longrightarrow B(H'_z)
$$
with this property. Every uniformly bounded word sequence implementing $A\in\mathcal R$ on source physical inputs implements $\Phi(A)$ on target physical inputs. The property also holds along any further subsequence on which the stated source implementation holds. If $z=1$ and $x>2b$ the homomorphism is injective.

**⟨1⟩1.** On a fixed norm ball, small source output on a thermal ensemble implies small target output, uniformly at large sizes.

> **⟨2⟩1.** Define the source seminorm $p_n(W)$ by
> $$
>       p_n(W)^2=\operatorname{Tr}\left(e^{-D_{1,n}}(W^*W+WW^*)\right)
> $$
> and the target seminorm $p'_n$ by replacing the exponent by $-(n/l)D_{z,l}$ and using the target action. For each $\epsilon>0$ there is $\delta>0$ such that $p_n(W)<\delta$ implies $p'_n(W)<\epsilon$ at all sufficiently large $n$ on the given ball.
>
> **Proof.** Otherwise choose a subsequence and words with $p_n\to0$, $p'_n\ge\epsilon$. Apply A61.2 twice with $y=1$.
>
> **⟨2⟩2.** On sequences converging on physical inputs these seminorms tend to the corresponding physical ones $p,p'$ at heat parameters $1,1/x$. The latter give the strong operator topology with adjoints on bounded balls.
>
> **Proof.** Sum in ordered coordinates, using the uniform trace tails from A48.3 step 3. Every finite limiting coordinate has positive weight. Convergence on these basis vectors and on their adjoint inputs is equivalent to strong convergence with adjoints by boundedness.
>
> **⟨2⟩QED.** Use ⟨2⟩1 on differences. The same implication holds on any subsequence and with a slightly larger segment of limiting relative length less than $\min(1/2,x)$.

**⟨1⟩2.** If the words converge on source physical inputs and have a weak target compression limit, they converge to that limit on target physical inputs.

> **⟨2⟩1.** In a slightly larger common segment as in step 1, use time averages at widths $s>0$ sufficiently small with the dynamics generated on both rings by the negative cup sum multiplied by $n$. On physical inputs these averaged words converge to the source average of width $s$ and the target average of width $s/x$.
>
> **Proof.** At finite size take restricted evolution in the larger segment, omitting all other terms. This is the same word on both rings. [L83.2](local-time-limit.md) approximates the full dynamics in operator norm for this time interval on both rings. The target physical width is $sn/l$ for the generator $D_{z,l}$, and the reference scalars cancel. Apply [L60 §3](thermal-probes.md) to the weak limits. Replacing the varying normalised indicator kernel by its limiting one costs $o(1)$ in $L^1$ since $x>0$.
>
> **⟨2⟩2.** There is a choice $s=s_n\downarrow0$ for which the averages converge on physical inputs to the two original limits.
>
> **Proof.** For each physical space the averages tend strongly with adjoints to the unsmeared operator by strong continuity. Choose decreasing widths and increasing size thresholds for errors tending to zero on successively longer finite lists of basis vectors on both spaces, as in L83.1 step 2.
>
> **⟨2⟩QED.** Subtract the averages from the original words. The difference tends to zero on source physical inputs by the hypothesis. Step 1 and A61.2 give the same conclusion on target physical inputs. Add back the target averages.

**⟨1⟩3.** A single further subsequence gives the asserted map on all of $\mathcal R$.

> **⟨2⟩1.** Choose a countable dense set in its unit ball for $p$ and representatives bounded by two in word norm. Extract weak target compression limits simultaneously.
>
> **Proof.** The strong topology with adjoints on this bounded ball embeds into a countable product of separable normed spaces by basis evaluation. A self-adjoint contraction is the real part of a unitary in the algebra. Use the unitary lifts of L78.3, extend the finite matrix action by zero on unrepresented word blocks, and combine real and imaginary parts. Boundedness and separability give the weak extraction. Step 2 gives convergence on physical inputs.
>
> **⟨2⟩2.** The map on this dense set is uniformly continuous from $p$ to $p'$ and extends to the ball. Any bounded word sequence implementing a point of the ball on any further subsequence implements that extension.
>
> **Proof.** Use step 1 on differences of the chosen representatives and take limits, reducing the requested tolerance first. Bounded balls are complete for the strong topology with adjoints, since pointwise Cauchy limits of both actions are bounded and adjoint by matrix entries. For the last assertion extract any weak target cluster limit. It is implemented by step 2. Compare with arbitrarily close dense points by step 1 on a ball containing both sets of representatives. This identifies the cluster limit with the extension. Every subsequence has such a further subsequence, giving the full convergence.
>
> **⟨2⟩QED.** Rescale to arbitrary bounded balls. Implementation determines the output, so the extensions agree under rescaling. This proves the claimed property on all of $\mathcal R$.

**⟨1⟩4.** The map is a normal unital star homomorphism.

**Proof.** Addition, scalar multiplication, the identity and adjoints use the corresponding representatives. Products use [L78.3 ⟨1⟩1](local-reconstruction.md) on both sides. Bounded increasing positive nets converge strongly to their supremum. On bounded balls the topology with adjoints is given by the metrics in step 1, also for nets by truncating the trace tails. Step 3 thus gives preservation of these suprema.

**⟨1⟩QED.** Steps 3–4 give the assertion. If $z=1$ and $x>2b$, interchange the two lengths in A61.2, now with segment fraction $b/x<1/2$ and comparison ratio $1/x>b/x$. Vanishing on target physical inputs then implies vanishing on the source. This gives injectivity.

## 2. The inner algebras

**Inputs.** Use §1 and the neutral word nets of [L83.3 (5)](local-time-limit.md) on the original extractions, restricted to the specified copies. Denote these by $M_1,M'_z$. Identify the source open segment $I$ of length $b$ with the target open segment $I'$ of length $b/x$ by dividing centred coordinates by $x$. Use the bounded strong density of the inner star algebra in the generated von Neumann algebra, by Kaplansky density as in [T28.3 ⟨1⟩4](exceptional-heights.md).

**Output A62.2.** For each open subarc $J\subseteq I$, including $I$ itself,
$$
                        \Phi(M_1(J))=M'_z(J/x).                        \tag{1}
$$
In particular this is a normal isomorphism between the two unit algebras when $x>2b$. On still smaller supports the actions agree with time evolution while it fits in the chart, with target time divided by $x$.

**⟨1⟩1.** $M_1(J)\subseteq\mathcal R$ and its image lies in $M'_z(J/x)$.

**Proof.** Each generator with lossless support compactly inside $J$ uses words in the source segment. These include the restricted joint generators of L83.3 (5) since word operators preserve each copy. Use the von Neumann closure of L78.3. For each generator the same words eventually fit in a fixed smaller target region by the positive clearance. Their limit belongs to the target net by the subsequential weak side of L83.3 (5), extracting weak limits jointly on all copies if necessary. Normality gives the inclusion for the generated algebra.

**⟨1⟩2.** For words in a fixed closed subarc of $J$ with weak physical compression limits $A,B$ on both sides along any further subsequence, $A\in M_1(J)$ and $B=\Phi(A)$.

**Proof.** Use the weak side of L83.3 (5) at the source. Apply §1 step 2 substep 1 in an intermediate arc still compactly inside $J$, which does not require strong input convergence for the fixed-width averaging. The source average $A_s$ belongs to $M_1(J)$ and is implemented along the subsequence by these words. The target average $B_{s/x}$ equals $\Phi(A_s)$ by §1. Send $s$ to zero using strong continuity with adjoints and §1 step 3.

**⟨1⟩3.** Every generator of the target net on the lossless side of L83.3 (5) restricted to this copy is in the image in (1).

**Proof.** Its representatives eventually fit into a fixed closed subarc of $J$ in the source coordinates. Lift their joint finite word actions to bounded coupons by the finite block decomposition. The target limit persists on the chosen subsequence. Extract a further weak compression limit on the source and use step 2.

**⟨1⟩4.** The image of $M_1(J)$ is a von Neumann algebra.

**Proof.** The kernel of the normal homomorphism is a central summand. Indeed its projections have supremum still in the kernel by normality and closure under finite joins, and the supremum is invariant under every unitary conjugation. Spectral cuts of positive kernel elements lie below it. On the complementary summand the representation is isometric by injectivity, so the image unit ball is the normal image of the source unit ball. It is ultraweakly compact by normality. The image is therefore closed under bounded strong limits, which suffice by the stated density theorem.

**⟨1⟩QED.** Steps 1, 3 and 4 give equality. Injectivity in the stated case follows from §1. For a representative compactly inside $J$ and a fixed time $t$ with $v|t|$ smaller than its clearance, where $v$ is the common speed bound in L83.2, replace its translate by the common restricted evolution as in §1 step 2. The target time $tn/l$ tends to $t/x$. [L60 §2](thermal-probes.md) and §1 give $\Phi(\tau_t(A))=\tau'_{t/x}(\Phi(A))$. This passes to the algebra generated by such representatives for a fixed inner arc and common clearance by normality.

**Scope.** The map compares local actions on chosen extractions using identical words. It gives no global unitary, choice of refinement on states, or uniqueness for unrelated extractions. For a different puncture or a target segment longer than half a circle the conclusion is a quotient statement.
