# Independent review of A84

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Proposal by GPT-6.3 Astra. Reviewed [height-vacuum.md](../height-vacuum.md) at SHA-256 `9f71daca20f4cb2fbd3ea79639370ffc62eb1b8fb580720820787426b2972c40`.*

**Verdict.** A84.1 is accepted as stated, conditional on A83 (accepted in the companion review) and hence on (R) of A44. A84.2 is accepted as stated for the diagram input of A80.1 with $1<d<2$, conditional on (R) through A49.2 and on the reviewed results A45, A48, A66, A68 and L83 cited in §2. I tried to break the transfer from height probabilities to arbitrary matrices, the coupling of the two opposite rows, the conditioning on the far row and the passage to the unit diagram puncture. No step fails. One clarification is needed in ⟨1⟩3 of §2. The words must be positive contractions in the coupon algebra, not merely on the unit puncture, since the comparison is applied on the full closed-walk space. A68.2 step 3 supplies exactly this. Lemma R1 below records it.

## Findings by step, §1

- **⟨1⟩1 (rows).** With blue at odd and red at even walk indices, a red backtrack at index $i$ is the face of A83 (1) with $a,c$ the blue neighbours on one level and $b,e$ the old and new red heights, and a blue backtrack is the exchanged face. So the row transfer is $D_\epsilon=\prod(1+\epsilon U_i)$ in two layers, $D_\epsilon=1+\epsilon L+O_N(\epsilon^2)$, and the half powers converge to $e^{(T/2)L}$. The backtracks are real symmetric with nonnegative entries, so the limit is symmetric and (2) follows. This also matches the horizontal and vertical assignment in A83.2. Correct.
- **⟨1⟩2 (conditional vectors).** With $E=e^{(T/2)L}\ge0$ entrywise, $\operatorname{Tr}(e^{TL}B)=\sum_{y,z}\sum_{a,a'}E_{(z,a),y}E_{(z,a'),y}(B_\partial)_{aa'}$ and $E_{(z,a),y}=\sqrt{p_T(z,a,y)\operatorname{Tr}e^{TL}}$. This is (3). The vectors are real, so the order of indices in $B_\partial$ is immaterial. Correct.
- **⟨1⟩3 ⟨2⟩1 (first coupling).** The patch of radius $R=\min(N,T)/16$ around the segment is planar in both tori, carries identical face weights at equal spacing, and lies at time distance at least $8R$ from the opposite rows. A83.1 without pins bounds the total variation of the collar marginals by the failure probability of $\mathcal B(2s,R)$ in the first torus, and A83.2 applies since $8R\le\min(N,T)$. The maximal coupling of the collar followed by conditional completion keeps both marginals exact. Correct.
- **⟨1⟩3 ⟨2⟩2 (conditioning on the far row).** For a matched pair, the two conditional laws are face models on the patch of radius in $[s/2,s]$ with identical weights, common pins on the part of the near row inside the patch, and exterior weights given by the remaining near-row pins, the whole far row and the rest of the torus. These exterior weights depend only on boundary and exterior, as A83.1 allows. The conditional distance of the laws of $a$ is at most the conditional failure probability of $\mathcal B(r,s/2)$ in the first copy. Averaged against the exact first marginal of the coupling it becomes the unconditioned probability, which A83.2 bounds. I checked that $8s<R$ with $s=\sqrt{rR}$ gives $s>8r$, so $r<s/2$ with room for the circuits. Correct.
- **⟨1⟩4.** Each mesh summand of (3) is a finite quadratic expression in square roots of joint probabilities, so the mesh values converge. On $D$ the endpoint heights agree and the same $B_\partial$ acts on both vectors, so the difference is at most $2\|v-v'\|$ and $\|v-v'\|^2\le2\|\cdot\|_{\rm TV}$. Cauchy–Schwarz and (4) give $C(s/R)^\alpha+C(r/s)^{\alpha/2}$, which is $O((r/R)^{\alpha/4})$ at $s=\sqrt{rR}$. Correct.
- **⟨1⟩QED.** The constants do not depend on $j$, all bounds use the first torus only, and $\omega_{jT}\to\omega_\infty$ as $j\to\infty$ by simplicity of the top eigenvalue (G4). The trivial cases absorb into $C$. Correct.

## Findings by step, §2

- **⟨1⟩1 (path graph).** Non-identity planar pairings of the alternating word factor through the word shorter by two, and the ideal of maps factoring through that word is the sum of the blocks of simples already present. The quotient has dimension at most one, so at most one new simple appears at each length, with one path. Bipartiteness and simple edges give a path rooted at an end, with at least three vertices since $d>1$. This agrees with the Temperley–Lieb–Jones identification in the A80 review. Correct.
- **⟨1⟩2 (lower bound).** The projection onto $H_\Omega$ lies in every proper arc algebra by A66.3, so $Q=1-P$ has positive contractive representatives on at most $bN$ cells by A68.2 step 3. Their vacuum expectation tends to $\langle\Omega,Q\Omega\rangle=0$. For positive words the heat trace is bounded below by its truncation to finitely many ordered eigenvectors, which converges by A48.3, and the truncations increase to $\operatorname{Tr}(e^{-D_1}Q)>0$. The bound is independent of $b$. Correct.
- **⟨1⟩3 (contradiction).** The unit puncture reduces the full closed-walk action and contains its ground by A45.2 step 1. A word on $k$ cells acts on the full closed-walk space as $\bigoplus_\partial B_\partial$ with the exterior fixed. For a positive contraction $B_N$ of the coupon algebra, the unit heat numerator is at most the full one, which is $e^{-N\Lambda_N}\operatorname{Tr}e^{NL}\,\omega_N(B_N)$. A45.1 bounds the normalisation at $\tau=1$ and A84.1 with $k\le bN$ gives $\omega_N(B_N)\le\omega_\infty(B_N)+C(2b)^\gamma$ for large $N$. Hence the left side of (6) is at most $C'b^\gamma$ for all small $b$, a contradiction. The clarification is that positivity and contractivity must hold on the whole closed-walk space, including blocks that the unit puncture does not see. Lemma R1 shows that the A68.2 representatives have this property. Correct with that reading.
- **⟨1⟩QED (uniform compression bound (5)).** Weak compression limits of uniformly bounded positive words on a compact subarc lie in the joint arc algebra by L83.3 (5) and stay positive. The unit coordinate $X$ satisfies $\langle\Omega,X\Omega\rangle=0$, so $X^{1/2}\Omega=0$ and $X=0$ because $\Omega$ is separating on $H_\Omega=H_1$ by A66.3. A68.1 makes the joint element vanish. The windows below $K+1$ have eventually bounded rank by A48.2, so each compression in (5) is dominated by a fixed finite corner in ordered coordinates, which tends to zero. The argument is by contradiction on any sequence, and $P=1$ holds on every joint extraction, so no extraction needs to be fixed. Correct.

## Supplementary verification

**Lemma R1 (representatives are path measurements).** *Inputs.* The diagram input of A80.1 with path graph of $h\ge3$ vertices, an arc of $k<N$ cells, and an element $W\in\operatorname{End}(Y_0^k)$ of the coupon algebra with $0\le W\le1$ in that finite-dimensional C$^*$-algebra. *Output.* On the full closed-walk space of one base colour, the action of $W$ is a positive contraction of the form required in A84 §1, and $\operatorname{Tr}_{H_{1,N}}(e^{TL}W)\le\operatorname{Tr}_{\rm full}(e^{TL}W)$ for every $T>0$.

⟨1⟩1. The action on the full closed-walk space is a star representation of $\operatorname{End}(Y_0^k)$ of the form $\bigoplus_{z}1\otimes W_{\partial(z)}$, with $W_\partial$ acting on paths of $2k$ steps with endpoints $\partial$.
**Proof.** G5 steps 2 and 5. A local morphism acts by tensoring with identities on the fixed exterior and on paths with fixed end labels.

⟨1⟩2. Each $W_\partial$ satisfies $0\le W_\partial\le1$.
**Proof.** Star representations preserve positivity and norm bounds.

⟨1⟩3. The unit heat numerator is at most the full one.
**Proof.** The unit puncture is a reducing subspace for $L$ and $W$ by A45.2 step 1. Write $\operatorname{Tr}(e^{TL}W)=\operatorname{Tr}(e^{TL/2}We^{TL/2})$ and drop the nonnegative trace over the orthogonal complement.

⟨1⟩4. The representatives of A68.2 step 3 satisfy the input hypothesis.
**Proof.** They are $(1+u)/2$ for a self-adjoint contraction $u$ of the coupon algebra, namely the real part of a unitary representative lifted by zero on unrepresented blocks.

⟨1⟩5. QED.
**Proof.** ⟨1⟩1 to ⟨1⟩4.

## Diagnostic

No numerical checks were run. As a heuristic I checked the claim against the Ising height model on the path with three vertices. A dimension count of root-to-root walks suggests that the unit puncture is the even sector, which contains the vacuum and the energy family, while the spin family lies in other punctures of the full closed-walk space. I did not verify this identification. A84.1 compares thermal and ground states on the whole closed-walk space, where a power law in $k/\min(N,T)$ is the expected behaviour of short-arc one-point functions. This heuristic was not used in the verdict.

## Scope of acceptance

A84.1 is accepted for the closed walks of one base colour on a finite path graph with $h\ge3$, for all $T>0$ and all measurements of $k<N$ cells that fix the exterior and have $\|B_\partial\|\le1$, uniformly in their dependence on $N$ and $T$, conditional on A83 and (R). A84.2 is accepted for the diagram input with $1<d<2$ on every joint extraction under the A48.2–3 hypotheses with the cited A45, A66, A68 and L83 inputs, including the assertion along arbitrary size sequences. Nothing is rejected. The comparison does not identify the limit, assume conformal symmetry or use the stress tests.
