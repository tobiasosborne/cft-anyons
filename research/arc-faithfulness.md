# Can shortening a ring erase a local unit-sector operation?

*18 December 2026. A65, by GPT-6.3 Astra. [Review record](reviews/arc-faithfulness.md).*

**Question.** The isomorphism in [A62](local-resizing.md) came from comparing the two directions of resizing. If the segment occupies most of the shorter ring, the reverse test is unavailable. Can the forward map have a kernel?

**Idea.** A lost operation would give a lost projection commuting with time in a slightly larger region. A stationary projection contributes whole energy levels to the thermal sum. Its vanishing would create a zero of infinite order in the analytic function of circumference.

## 1. Keeping a stationary projection

**Inputs.** Use [A60 §2](cup-pressure.md), [A61 §1](varying-ring.md) and [A62 §§1–2](local-resizing.md) with their hypotheses, including buffered crossings and $\mathcal D>1$. On a joint extraction at lengths $n$ take the unit space, neutral net $M$ and physical time $\tau_t$. Let $P$ be a projection in a centred arc algebra $M(K)$ fixed by $\tau_t$ for all $t$. Choose $b$ with $|K|<b<1/2$ and use positive contractive word representatives $P_n$ on at most $\lfloor bn\rfloor$ centred cells, implementing $P$ with adjoints as in [A63 §2](vacuum-motion.md). For each puncture $z$, set
$$
          p_{z,y}(u)=\lim_{n\to\infty}
                e^{-ny f l}\operatorname{Tr}\big(e^{ny L_{z,l}}P_n\big),
                   \qquad l=\lfloor un\rfloor,\quad u>b .             \tag{1}
$$
Here $f$ is the bulk constant of A60.2. Extract jointly for its continuous correction $a(u)$ and the holomorphic functions (1) of A61.1 for all positive rational $y$.

**Output A65.1.** For fixed $z$ either all these functions vanish identically, or they are all strictly positive at every real $u>b$. If $P\ne0$, the second case holds for $z=1$. The physical weight of $P$ on the simple unit ground, either zero or one, is unchanged on resizing into any other unit ring with ratio $u>b$ on the comparison subsequences.

**⟨1⟩1.** At each real $u>b$ the functions in (1) are traces of a common stationary projection at that circumference. In particular for every positive integer $m$,
$$
          0\le p_{z,1}(u)\le p_{z,1/m}(u)^m .                          \tag{2}
$$

**Proof.** Take a further joint extraction for the lengths with ratio $u$, and apply A62 in a centred chart of length strictly between $b$ and $\min(1/2,u)$. The image $P_{z,u}$ is a projection implemented by the same words. Local time comparison in A62.2 on the smaller support $K$ makes it fixed for a neighbourhood of zero, hence for all times. Write $D_{z,u}$ for the new limiting energy. As in [A63.3 ⟨1⟩1](vacuum-motion.md),
$$
        p_{z,y}(u)=e^{ya(u)}
                  \operatorname{Tr}(e^{-(y/u)D_{z,u}}P_{z,u}).
$$
This holds for all the indicated $y$ and for any integer lengths with ratio tending to $u$ by the local uniform convergence in A60.2 and A61.1. In a joint eigenbasis the right side is a sum of exponentials counted with multiplicity. For $y=1$ the sum is the sum of the $m$th powers of the terms for $y=1/m$. It is bounded by the $m$th power of their sum.

**⟨1⟩2.** A zero of $p_{z,1}$ at a real $u_0>b$ forces all the functions for $z$ to vanish identically.

**Proof.** By step 1 a zero means $P_{z,u_0}=0$, so $p_{z,1/m}(u_0)=0$ for every $m$. Holomorphy gives $p_{z,1/m}(u)=O_m(|u-u_0|)$ on the real axis near $u_0$. By (2) the function $p_{z,1}$ vanishes to at least order $m$ for every $m$. Its Taylor series and the identity theorem give identically zero. Step 1 at each real $u$ then gives zero at every $y$, and holomorphy extends the conclusion.

**⟨1⟩3.** For $z=1$ the ground weight of the image is constant in $u$.

**Proof.** As integers $m\to\infty$, the continuous functions $e^{-m a(u)}p_{1,m}(u)$ converge to the weight on the simple ground. The convergence is uniform on compact real subintervals by the large-time heat tail in [A48.2–3](charged-heat.md) at parameter $m/u$. A commuting projection acts on the ground by zero or one. The resulting continuous function is constant on the connected interval and agrees with the original weight at $u=1$.

**⟨1⟩QED.** The trace formula in step 1 makes positivity at a position independent of $y$. Apply step 2. At $u=1$ the unit trace is positive for $P\ne0$ by faithfulness of the heat. Step 3 gives the weight assertion.

## 2. Faithfulness on every proper target arc in the unit copy

**Inputs.** In A62 take a centred source arc $I$ of length $b<1/2$ and target unit ring with $l_n/n\to x>b$. Denote the map of the inner algebras there by $\Phi$. Keep the original inner nets on the chosen extractions.

**Output A65.2.** The map
$$
                         \Phi:M(I)\longrightarrow M'(I/x)
$$
is a normal isomorphism with the local time comparison of A62.2. The target arc may have any length strictly less than one.

**⟨1⟩1.** Choose concentric enlargements $I\Subset J\Subset U$ with $|U|<\min(1/2,x)$. We may take the comparison map on $U$ agreeing with $\Phi$ on $I$.

**Proof.** Apply A62 once more on a further subsequence for $U$, using the same paired extractions. Inner generators of $M(I)$ have common word representatives on the smaller segment. Their images agree by the implementation property of A62.1, so normality gives agreement throughout $M(I)$. Write $\Psi$ for the enlarged map.

**⟨1⟩2.** If the kernel on $M(I)$ is nonzero there is a nonzero projection $P\in M(J)$ in the kernel of $\Psi$, fixed by time.

> **⟨2⟩1.** For each centred arc $V\Subset J$ take the largest projection $Q_V$ in the kernel on $M(V)$, and put $P=\bigvee_{V\Subset J} Q_V$. This is a nonzero kernel projection under the supposition.
>
> **Proof.** Use normality and the kernel description in [A62.2 ⟨1⟩4](local-resizing.md). The projections increase with inclusion and the list includes $Q_I\ne0$.
>
> **⟨2⟩2.** For each $V$ and all sufficiently small $|t|$, $e^{itD_1}Q_V H_1\subseteq P H_1$.
>
> **Proof.** Insert $V\Subset V'\Subset J$. By [L83.3 (6)](local-time-limit.md), $\tau_t(Q_V)$ lies in $M(V')$ for these times. Its image is zero by the local time assertion of A62.2 in the chart $U$. Thus $\tau_t(Q_V)\le Q_{V'}\le P$.
>
> **⟨2⟩QED.** For each vector of $Q_V H_1$ and each vector orthogonal to $P H_1$ apply positive-energy continuation as in [A63.1 ⟨1⟩2](vacuum-motion.md). The inclusion holds for all real times. Take the closed span over $V$ and use both signs of time.

**⟨1⟩3.** This projection cannot be lost.

**Proof.** Choose positive contractive representatives supported in an intermediate arc between $J$ and $U$, using A59.1 step 1 of [the response study](arc-response.md) on $2P-1$. Use §1 with a support bound strictly smaller than $|U|$, taking its further analytic subsequence. At the target length the words implement $\Psi(P)=0$ by A62.1. Consequently $p_{1,1}(x)=0$ by the trace formula of §1 step 1. This contradicts A65.1 since $P\ne0$ at the source.

**⟨1⟩QED.** The kernel is zero by steps 1–3. Surjectivity and local time comparison are A62.2. The inverse is normal since the isomorphism is an order isomorphism on positive balls and thus preserves suprema in both directions.

**Scope.** The proof compares unit-puncture algebras on joint extractions. The alternative in §1 for a different puncture still allows a projection invisible to that entire family. Changing circumference does not itself transport arbitrary state vectors.
