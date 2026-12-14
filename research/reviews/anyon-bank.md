# Review of `research/anyon-bank.md`

*Referee Opus 5.5, 14 December 2026. The argument for W10 was supplied by the coordinator's GPT-6.3 Astra prover as a brief. The referee rederived every step and wrote the note. Consulted were `AGENTS.md`, `research/lift.md`, `research/fock.md`, `research/wavelets.md`, `research/generator.md`, `research/central-vacuum.md` and the register row of A7. Nothing in `archive/` was read. `research/rectangular.md` (W9) did not exist in the repository at the time of review and was not checked by the referee. The audit below covers it.*

## Verdict

**W10 items 1 to 5 are correct and accepted under the stated hypotheses.** The passages added by the referee were re-derived in the audit below. **Item 6 is correct** given Theorem W9 and Corollary W9.2 of [rectangular.md](../rectangular.md), which are now reviewed.

## What was checked

- *Ordered spaces.* $\iota_J^*\iota_{J'}=\delta_{JJ'}1$ from $j^*i=0$, and $\sum_J\iota_J\iota_J^*=1$ by expanding $(ii^*+jj^*)^{\otimes n}$. $B$ is never split, so labels, multiplicities and neutral species need no separate treatment.
- *Morphism and uniqueness.* $V_S$ is built from $i,j$ and adjoints. Its sector action is $\bigoplus_p\Lambda^pS\otimes1$ through ordered wedges. Uniqueness uses only semisimplicity.
- *Basis freedom.* Independence of $j$ up to $\mathrm{U}(B)$, and the global phase $\lambda^{M-N}$ under $i\mapsto\lambda i$, which is uniform in $p$. The cell basis is the lattice and is not a choice.
- *Functor.* Cauchy–Binet for $V_{S'}V_S=V_{S'S}$, conjugate minors for $V_{S^*}=V_S^*$, Laplace for ordered block sums with no label reordering. For $M<N$ only coisometric analysis is asserted.
- *Slide lemma.* Induction on $|v|$, using multiplicativity of $e^{(k)}$ in both variables and one use of interchange on disjoint strands. This proves the shuffle for an arbitrary slot word, not only for alternating parity as in [lift.md](../lift.md) Lemma C.
- *Analysis.* Unitarity of $\beta_wV_U^*$ and of the fusion-channel decomposition, with orthogonality across coarse charges from $\mathrm{Hom}(x,x')=0$ and surjectivity by dimension count.
- *Vacuum slice.* $V_{i_b}=v_w$ from the 0–1 minors of $i_b$, $\beta_wv_w=1\otimes i^{\otimes K}$ from centrality, hence $\mathcal WV_S=1\otimes i^{\otimes K}$ and $V_SV_S^*=\mathcal W^*(1\otimes(ii^*)^{\otimes K})\mathcal W$.
- *Padding.* Two applications of the slide lemma, naturality in the passed object and $\beta^*\beta=1$. No condition on the end letters of $u,v,x$, so skipped detail slots at either edge are covered.
- *Locality arithmetic.* Hull $[b_l,b_j]\subset[a_l-r,a_j+r]$, then each block layer adds at most $4r-1$ per side by the tensor rule. $r+8r-2\le9r$.
- *Example.* Minors $1/\sqrt3$, orthonormality and the completing column were checked by hand and numerically. Sector dimensions $3$ and $9$ for $z=x$ were checked from $x^2=1+x+y$ and $xy=x+2y+t$.

## Changes from the brief

- The brief asked for an "explicit slide proof for arbitrary shuffle via recursive naturality". The proof given uses multiplicativity and interchange in the inductive step and naturality only in the padding step. This is the same mechanism stated more sharply.
- The brief's "detail projections" were made precise as the empty-detail projection $V_SV_S^*$ and the one-slot projections $V_U(ii^*)_{d_k}V_U^*$. The latter, and their exact commutation with $\alpha(T)$, are referee additions, re-derived in the audit. They rest on $i^*$ being central when $e$ is unitary, which is also used in [generator.md](../generator.md) H10.
- The invariance of $\alpha$ under detail mixing within runs of consecutive detail slots. It is stated only as a sufficient condition and the general dependence on the completion is kept.

## Scope statements confirmed

- No braiding enters $V_S$. The determinant is a property of ordered positions.
- The half-braiding is sufficient for charged detail crossing. K12 is quoted only within its two-cell form, and no necessity claim is made.
- No path independence of composite $\alpha$ is claimed.
- A7 applies because $V_S$ preserves particle number.

## Not checked

- The infinite line.
- Explicit crossing matrices for half-$E_8$, which remain open in [generator.md](../generator.md).

## Audit by Sonnet 5.5

*14 December 2026. A model different from the writer (Opus 5.5) and from the prover (GPT-6.3 Astra). Every item of `research/anyon-bank.md` was rederived by hand, with `lift.md` Lemmas B and C, `generator.md` K11 and H10 and `central-vacuum.md` K12 reread. Nothing in `archive/` was used.*

**Verdict. W10 items 1 to 6 are correct and accepted** under the stated hypotheses, including the referee additions.

- *Items 1 and 2.* The unitary $\Phi_n$, the minor formula, uniqueness by semisimplicity, the effect of $j\mapsto ju$ and of $i\mapsto\lambda i$ (the factor is $\lambda^{M-p}\bar\lambda^{N-p}=\lambda^{M-N}$), Cauchy–Binet for the product, conjugate minors for the adjoint and the Laplace expansion for ordered block sums were rederived.
- *Item 3 and the slide lemma.* The induction on $|v|$ was redone for $v=v'c$. After composing with multiplicativity in both variables the two sides differ by the order of two crossings on disjoint strands. The arrangement of strands in $\beta_{uc}$ matches the half-braiding of the detail object $(Y,e)$ passing a coarse site, which is the object lifted in [W13](../crossing.md).
- *Item 4.* $V_{i_b}=v_w$ from the minors, $\beta_wv_w=1\otimes i^{\otimes K}$ from centrality, hence the vacuum slice. The one-slot projection identity needs that $ii^*$ commutes with every crossing in which the detail passes. This follows by taking adjoints of $e_W(i\otimes1)=1\otimes i$, since $e_W(ii^*\otimes1)=(1\otimes i)(i^*\otimes1)=(1\otimes ii^*)e_W$. Correct.
- *Item 5.* Intertwining, the padding formula by two uses of the slide lemma with naturality in the passed object, and exact commutation with $V_U(ii^*)_{d_k}V_U^*$ were rederived.
- *Item 6.* The hull of the coarse arc after the shuffle is $[b_l,b_j]\subset[a_l-r,a_j+r]$, each layer adds at most $4r-1$ per side, and $r+2(4r-1)=9r-2\le9r$. The tensor rule for $V$ of a block-diagonal unitary is item 2. The bound was also compared with Proposition W9.3, which gives the sharper $7r-1$. The study now states this. Both are valid.
- *Detail mixing.* A unitary $w$ block diagonal on runs of consecutive detail slots changes $\alpha$ by nothing. The proof needs that $ii^*$ is an idempotent of $Z(\mathcal C)$, so that $i$ and $j$ are morphisms of $Z(\mathcal C)$ and $V_w$ is a morphism of $(Y,e)^{\otimes{\rm run}}$. A coarse strand crosses a whole run, and the definition of a morphism of $Z(\mathcal C)$ slides $V_w$ through. The study had only the statement. A short proof was added. The converse, that $\alpha$ changes in general, is a caution without a computed example, and the study now says so.
- *Examples.* The minors $1/\sqrt3$, orthonormality of $S$ and the completing column $(1,-1,1)/\sqrt3$, the $\beta_w=1_Y\otimes e_Y$ for $w=cdc$, and the sector dimensions $3$ and $9$ for $z=x$ (with $x^3=1+3x+3y+t$, so $\dim\mathrm{Hom}(x,Y^3)=3+3+3$) all agree. Half-$E_8$ uses H10 as stated.

**Preserved caveats.** No braiding for $V_S$. The half-braiding is a sufficient condition for $\alpha$ and its necessity is only the single-crossing statement of W13. No path independence of composites. $V_S$ preserves particle number, so A7 applies to bare banks. The infinite line is not written out. Explicit crossing matrices for half-$E_8$ are open. The diagnostics line in the study now records hand checks only.
