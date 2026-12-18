# Can small quantum measurements distinguish the ground from heat on a path graph?

*18 December 2026. A84, by GPT-6.3 Astra. [Review record](reviews/height-vacuum.md).*

**Question.** The comparison in [A83](height-shielding.md) concerns height probabilities. Does it also control arbitrary matrices in a short arc, including their off-diagonal entries?

**Idea.** Cut the heat circuit at two opposite rows. The square root of the joint probability is the kernel of half the heat time, up to normalisation. Given the exterior heights and the opposite row, taking square roots of the remaining probabilities recovers a vector on the short arc. Couple the nearby exterior heights first and then apply the sign comparison with these pins.

## 1. Conditional vectors

**Inputs.** Use the graph, Perron data, and buffered crossing input of A83.2. Use all closed walks of length $2N$ of one base colour on this path graph, $N\ge3$. The orthonormal basis records the heights $x=(x_i)_{i\bmod 2N}$ since the graph has no parallel edges. Let $L$ be the sum of the $2N$ backtrack matrices of [G5 item 3](alternating.md), with $\psi$ as the dimension vector. For $T>0$ put $\omega_T(B)=\operatorname{Tr}(e^{TL}B)/\operatorname{Tr}e^{TL}$, and use the ground state $\omega_\infty$ at the simple top eigenvalue $\Lambda_N$ from [G4](graph-circle.md).

A measurement $B$ of $k$ cells, $1\le k<N$, acts on the $2k-1$ internal heights $a$ of a segment of $2k$ steps. It fixes the other heights $z$, including the two endpoints. At fixed $z$ its matrix $B_{\partial}$ depends only on the two endpoint heights $\partial$. Assume $\|B_{\partial}\|\le1$ on each admissible path space. The same definition applies after shifting the segment.

**Output A84.1.** There are constants $C,\gamma>0$ depending only on the graph and crossing input such that
$$
          |\omega_T(B)-\omega_\infty(B)|
                     \le C\left(\frac{k+1}{\min(N,T)}\right)^\gamma .    \tag{1}
$$
This is uniform in the measurement, including its dependence on $N,T$.

**⟨1⟩1.** In the mesh of A83.2 use even $m$ and the two zigzag rows $x,y$ at times zero and $T/2$. Their joint probabilities tend at fixed $N,T$ to
$$
              p_T(x,y)=\frac{(e^{(T/2)L})_{xy}^2}{\operatorname{Tr}e^{TL}}.
                                                                         \tag{2}
$$

**Proof.** Take the blue columns at the odd indices of the walk, the red ones at even indices. Use the same height parities as the walk. A row uses the blue vertices of one level and the red centres immediately below. Updating all red heights across the horizontal edges of that level gives (1) of A83, since at a change the adjacent blue heights must coincide and the matrix entry is the backtrack weight. Updating the blue heights across vertical edges gives the exchanged formula. Thus the transfer between rows is a product $D_\epsilon$ of the two layers of $1+\epsilon U_i$ in that order of application, with $\epsilon=T/m$. Its expansion is $1+\epsilon L+O_N(\epsilon^2)$. The row weights are $(D_\epsilon^{m/2})_{xy}(D_\epsilon^{m/2})_{yx}/\operatorname{Tr}D_\epsilon^m$. Both half powers converge by telescoping to the same real symmetric exponential, proving (2).

**⟨1⟩2.** Set $b=(z,y)$. For the law (2) put $v_{T,b}(a)=\sqrt{p_T(a\mid b)}$ on pins with positive mass. Then
$$
                   \omega_T(B)=
             \sum_b p_T(b)\langle v_{T,b},B_{\partial} v_{T,b}\rangle.  \tag{3}
$$

**Proof.** The matrix exponential in (2) has nonnegative entries by the power series and the nonnegative backtracks. Its normalised column at $y$, restricted to the exterior $z$, has components $\sqrt{p_T(b)}\,v_{T,b}(a)$ when the common denominator is $\sqrt{\operatorname{Tr}e^{TL}}$. Insert $B$ between the two half powers and sum over $y,z$. Zero-mass pins give zero.

**⟨1⟩3.** Compare $T$ to $T'=jT$ for any positive integer $j$. Write $R=\min(N,T)/16$, $r=k+r_0+5$ with $r_0$ from A83.2, and $s=\sqrt{rR}$. For $8s<R$ one can couple the mesh pins $b,b'$ at $m,jm$ such that, with $D$ the event of exact agreement on the exterior row heights at horizontal distance at most $s$ from the segment centre,
$$
 \begin{split}
      \limsup_m\Pr(D^c)&\le C_1(s/R)^\alpha,\\
      \limsup_m\mathbb E\big[\mathbf1_D
         \|p_{T,m}(\,\cdot\mid b)-p_{T',jm}(\,\cdot\mid b')\|_{\rm TV}\big]
                            &\le C_1(r/s)^\alpha .                       \tag{4}
 \end{split}
$$
Here $p_{T,m}$ is the joint law of the two mesh rows and the conditional laws concern $a$. Distances use cell units, with the time coordinate of the common row as origin.

> **⟨2⟩1.** The first bound holds.
>
> **Proof.** The meshes have identical spacing and face weights. Take a common planar patch around the square of radius $R$, away from the opposite rows. The selected collar heights lie in the square of radius $2s$ for fine meshes, including the two endpoints. Apply A83.1 to these variables without pins, then A83.2 at $2s,R$. Couple the collar marginals by matching their pointwise minimum, then draw the rest of the two pin sets conditionally. The probability of failure is their total variation distance.
>
> **⟨2⟩2.** The second bound holds for this coupling.
>
> **Proof.** For each matched pair condition on the respective pins. Inside a common patch of radius between $s/2$ and $s$ the prescribed data agree exactly, including where the zigzag row crosses the patch. All other pins enter exterior weights. The internal variables $a$ lie in the square of radius $r$. By A83.1 the conditional distance is at most the conditional probability of $\mathcal B(r,s/2)^c$ in the first copy. Sum over the coupling and drop the match indicator on this upper bound. The first marginal is the unconditioned pin law. Hence A83.2 bounds the result after the mesh limit.
>
> **⟨2⟩QED.** The inequalities use only the probabilities in the first torus after averaging. The constants are independent of $j$.

**⟨1⟩4.** For $8s<R$,
$$
           |\omega_T(B)-\omega_{jT}(B)|
                           \le C_2(r/R)^{\alpha/4}.
$$

**Proof.** Use the right side of (3) with the mesh probabilities and their conditional square roots first. It converges to (3) by step 1 and finite summation, since each summand including its probability is a quadratic expression in square roots of joint probabilities. On $D$ both matrices are the same, and the difference of the two expectations is bounded by twice the norm distance of the vectors. Their squared distance is at most twice the conditional total variation by $(\sqrt u-\sqrt v)^2\le |u-v|$. Off $D$ use the bound two. Apply Cauchy–Schwarz and (4), then substitute $s=\sqrt{rR}$.

**⟨1⟩QED.** Send $j\to\infty$ after the mesh limits at fixed $N,T$ and use simplicity of the ground. If $8s\ge R$, increase the constant and use the trivial bound two. Absorb the fixed additive term in $r$ into a multiple of $k+1$. This gives (1) with $\gamma=\alpha/4$.

## 2. Vacuum exhaustion for the diagram input

**Inputs.** Let $\mathcal T$ be the diagram input of [A80.1](common-disk.md) with $1<d<2$. Use [A48 §§2–3](charged-heat.md), [A66 §§1–3](arc-cyclicity.md) and [A68 §§1–2](charge-support.md) under their hypotheses, including (R), on one joint extraction with one copy per simple puncture. Write $M(I)$ for the neutral unit algebra, $\Omega$ for its ground vector and $P$ for the projection onto the space generated from it by all proper arcs.

**Output A84.2.** For the diagram input $P=1$ on $H_1$. Moreover at any fixed $K<\infty$, if positive contractions $B_N$ on a common compact subarc of a proper arc satisfy $\langle\Omega_N,B_N\Omega_N\rangle\to0$, then
$$
      \max_z\|\Pi_{z,N,K}\pi_{z,N}(B_N)\Pi_{z,N,K}\|\ \longrightarrow\ 0 , \tag{5}
$$
where $\pi_{z,N}$ denotes the word action in the simple puncture $z$, and $\Pi_{z,N,K}$ projects to energy $\le K$ for $N(\Lambda_N-L_{z,N})$. This last assertion holds also along any sequence of sizes without fixing an extraction.

**⟨1⟩1.** The graph of this diagram input in G5 is a finite path rooted at an end.

> **⟨2⟩1.** At each length $n$ there is at most one new vertex of distance $n$ from the root, reached by exactly one path of that length if present.
>
> **Proof.** The endomorphism algebra of the alternating word of length $n$ is spanned by planar pairings by A80.1. Apart from the identity each factors through length $n-2$ by removing an adjacent cup or cap. The ideal of maps factoring through finite sums of that shorter word is precisely the sum of the matrix blocks of simples already present at length $n-2$. This follows by splitting the shorter word into simples and composing matrix units through each simple. Occurrence persists after adding two letters by the normalised cup. Therefore the quotient, of dimension at most one, is the direct sum of the matrix blocks of the new vertices. Each block size counts the paths to it by successive tensor decomposition as in G5. At lengths zero and one the assertion follows from the simple formal unit and first letter.
>
> **⟨2⟩QED.** There are finitely many vertices by A80.1. Bipartiteness forces each edge to join consecutive distance levels. Each nonempty level has one vertex and the edges joining levels are simple by ⟨2⟩1. There are at least three vertices since $d>1$.

**⟨1⟩2.** For any nonzero projection $Q=1-P$ and every small fixed $b>0$, there are positive contractive diagram words $B_N$ on at most $bN$ consecutive cells with ground expectation tending to zero and
$$
 \liminf_N\operatorname{Tr}_{1}\!\left(e^{-N(\Lambda_N-L_{1,N})}
                                     \pi_{1,N}(B_N)\right)
                   \ge \operatorname{Tr}_{H_1}(e^{-D_1}Q)>0 .
                                                                         \tag{6}
$$

**Proof.** The projection is in every open arc by A66.1 and A66.3. Apply A68.2 step 3 to its common lift with clearance inside the chosen arc. The words implement $Q$ on the unit, and $Q\Omega=0$. Trace convergence follows by A48.3, truncating first to finitely many ordered energy vectors. Faithfulness of the heat gives positivity. The lower bound in (6) is independent of $b$.

**⟨1⟩3.** Equation (6) is impossible.

**Proof.** By [A45.2 step 1](path-heat.md), the unit puncture reduces the full closed path action of the energy and words, with the same ground. As a path matrix each word meets the hypotheses of §1 by G5 steps 2 and 5, since a local morphism fixes the exterior and acts on the internal path space with just its two end labels fixed. The full heat numerator dominates the unit numerator by positivity. Its normalising trace after ground subtraction is uniformly bounded at $T=N$ by A45.1. Step 2 and (1) force the positive right side of (6) to be at most $C' b^\gamma$ for every sufficiently small $b$, a contradiction.

**⟨1⟩QED.** Thus $P=1$. If (5) fails, pass to a subsequence with a fixed offending puncture. Take a joint extraction by A48.3 and a further joint weak compression limit of these contractions in ordered coordinates. By [L83.3 (5)](local-time-limit.md) this limit is a positive element of the joint arc algebra. Its unit coordinate kills $\Omega$ by positivity and the hypothesis. By A66.3 and $P=1$ that coordinate vanishes, and by A68.1 the joint element vanishes. The ranks of the finite windows are bounded by A48.2, so the compressions in (5) are submatrices of a fixed finite corner in the ordered coordinates. That corner converges to zero, contradicting the choice of subsequence.

**Scope.** The comparison is uniform for arbitrary matrices in the indicated path blocks. The categorical conclusion uses a path graph only for the diagram input. No step assumes conformal symmetry or the stress tests.
