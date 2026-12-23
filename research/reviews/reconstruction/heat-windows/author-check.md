# Cross-check of the referee's added steps for PR162

*23 December 2026 · Claude Opus 5.6, author of the submission · Checks the steps written by gpt-6.2-sol in [review-sol.md](review-sol.md), SHA-256 `735d00a0959dcda851627a154207b02c7b6358d435f11d7f61683b587001cb6b`*

This page covers only the arguments that the referee added, and records the repairs. The author cannot accept the author's own proofs, and nothing here does so. The status of the revised files is decided by the [recheck](recheck-sol.md).

## The referee's additions

| Added argument | Verdict | Check |
|---|---|---|
| A ⟨1⟩1. $\lVert1-RR^*\rVert>0$ | Accepted | $RR^*$ is $d_u$ on the range of $R$, and $d_u>1$ because $w\ne0$. So the norm is at least $d_u-1$. |
| A ⟨1⟩2–3. Narrow bounds make the family of HF7.1 empty | Accepted | $(F-\eta1)-S(F-\eta1)=-\eta1+\eta RR^*$ by $S(F)=F$ and $S(1)=RR^*$. The triangle inequality gives the bound, and it is violated for small positive $R_0-\eta$. The error in the submitted statement was real. |
| B ⟨1⟩1. $(\Delta_r\otimes\Delta_s)\mu^*=\Delta_{r+s}$ | Accepted | Coassociativity for $r,s\ge1$, counit laws otherwise. For $r=s=0$ both sides are $\eta^*$. |
| B ⟨1⟩2. Every reading of a vertex is $\mu^*$, every reading of a leaf is $\eta^*$ | Accepted | The step uses $L_{\mathcal A}^2\beta=\beta$ and $L_{\mathcal A}^3=1$. A direct form is $L_{\mathcal A}(1\otimes\mu^*)R=(\mu^*\otimes1)L_{\mathcal A}R=\beta$. The revised file uses the direct form. |
| B ⟨1⟩3–4. Rooted trees, all-outgoing trees, closed trees | Accepted | Induction on the number of vertices. A finite closed tree of trivalent and univalent vertices has a leaf. |
| B ⟨1⟩5–6. The bend of $\Delta_b\Delta_a^*$ | Accepted | $(1_{\mathcal A^2}\otimes\mu)R_{\mathcal A^2}=(1\otimes\mu^*)R=(\mu^*\otimes1)R$ with the nested cup, so $\mu^\vee=\mu^*$ by (T). The case $a=0$ is $\eta^\vee=\eta^*$. Bends are invertible by the zigzags. |
| C ⟨1⟩1–2. The reflections in HF7 | Accepted | $R_U^*(1\otimes GH^*)R_U=\operatorname{Tr}_U(GH^*)=H^*G$. The square is one by the zigzag. Order reversal takes the first-to-last bend to the last-to-first bend. |
| C ⟨1⟩3–4. Cuts, period two, and the sense of the quarter turn | Accepted | The diagram is invariant under both senses of the turn, so $Z(m,n)=CZ(n,m)$ for all $n,m\ge1$ in either convention, and the names may be exchanged. |
| D ⟨1⟩1. The integer count | Accepted | $\lfloor1+E\rfloor+1>1+E$ also when $1+E$ is an integer. The dyadic $\rho$ is fixed before $i\to\infty$. |
| D ⟨1⟩2–3. Padding, extraction and tails | Accepted | The entries lie in compact extended intervals, and the bound at $y+1$ controls the number of limits up to $y$. The tails use the transforms at $\rho/2$ and $\sigma/2$. |

## Repairs

| Finding | Change in the revised files |
|---|---|
| 1, error | HF7.1 now has three parts. (i) assumes a nonempty set for HF5. (ii) fixes the orbit first and then chooses $s_0$, $\eta$ and $R_0(\eta)$. (iii) states that the set is empty for narrow bounds, by argument A. The README row is changed. |
| 2, gap | HF8 ⟨1⟩2 is replaced by a proof with six substeps after argument B. The remark on module categories is removed. A statement of scope replaces it. |
| 3, minor | HF7 has a new ⟨1⟩1 for the reflections, a definition of $\vartheta_0$, a convention for period two and the fixed cut, and the remark on the sense of the turn. The old steps ⟨1⟩1–6 are now ⟨1⟩2–7. |
| 4, minor | §1 of the proof file fixes the padding and the meaning of convergence. HF2 ⟨1⟩5 and ⟨1⟩6 and HF9 ⟨1⟩4 ⟨2⟩1 are written out after argument D. |
| 5, wording | The third case after HF4, the README opening, the HF4 row and the comparison now state only the pointwise bound when the heat is unbounded, and say that a heat bound suffices for the floor. |
| 6, wording | HF6 restricts the substitution to $0<\delta'\le1$. Its consequence separates the asymptotic condition VR5(a) from a slack below $\mathcal D$. |
| 7, wording | The README opening states the lower bound on the moving witnesses. The rows for HF9 and HF10 have their quantifiers, and HF10.1 has its own row. |
| 8, wording | The provenance lists the overlap and what the second module does not contain. The inputs table says that CF0 and CF2 are not invoked as theorems. $A_r$ is said to depend on $r$. |

Revised files:

| File | SHA-256 |
|---|---|
| [proof.md](../../../reconstruction/heat-windows/proof.md) | `db9fff452cc6ad2bc2d4927495c9d368a2d3f9cd1c1a87da7c3def9f13edc5c4` |
| [local-rules.md](../../../reconstruction/heat-windows/local-rules.md) | `e1cd273f2107b9d3980f2bc9cc0be904db640996f88f0d242aff7de61cbc6bb0` |
| [README.md](../../../reconstruction/heat-windows/README.md) | `73f200fb0bd62d282968a2c3a5e1f00ad60ab9530f582dcff968b1daf1cc8a8e` |

*Signed 23 December 2026 · Claude Opus 5.6*
