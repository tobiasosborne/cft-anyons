# Review of `research/two-edges.md`

*Referee Opus 5.5, 14 December 2026. The argument was supplied by the coordinator (GPT-6.3 Astra), so the model differs. The referee rederived each step from [half-e8.md](../half-e8.md) H1, [generator.md](../generator.md) H10, [densities.md](../densities.md) and [virasoro.md](../virasoro.md) §5, then wrote the note. Nothing in `archive/` was used.*

## Verdict

**H12 and H13 are correct under the stated hypotheses and accepted**, with the repairs below. The claim that the boundary projection is recovered *intrinsically* from $Y$ is accepted only in the weaker form stated in the note. It needs a Q-system on $Y$, which here comes from the extension $\mathcal B_A\supset\mathcal C$.

## What was rederived

- **Path identification.** Isometry from Schur's lemma on the intermediate odd simple, surjectivity from $\sum_bN_{au}^bN_{bu}^c=[a\otimes Y:c]$. Multiplicity one because $u\otimes-$ is the adjacency of a simple graph. The image is the even-based half of the $2N$-step walk space, since the graph is bipartite.
- **Temperley–Lieb.** The zigzag scalar $\kappa$ is invariant under rephasing $\eta$, and $U_1U_2U_1=|\kappa|^2U_1$. So the Frobenius–Schur sign cancels and its value is never needed. Strictness is handled by coherence. The seam is covered because each relation lives on at most three consecutive cells and $T\mapsto T_q$ is a $*$-homomorphism for every arc, which needs $N\ge3$.
- **Ranks.** The range of $1\otimes p_1\otimes1$ is $u\otimes u\cong1\oplus x$, giving $(1,1,0)$ in $M_2\oplus M_3\oplus\mathbb C$.
- **Sum.** Each internal $U_{2j+1}$ is shared by two densities with weight $\tfrac12$. The total is $\alpha\sum_kU_k$ on $\mathbb Z/2N$.
- **Q-system.** $m=1\otimes\eta^*\otimes1$ is associative, $mm^*=d$, $m^*m=U_{\rm mid}$.
- **Matrices.** From $P(v\otimes1)P=P/d^2$ and rank one, the squared moduli are $1/d^2,1-1/d^2$ and $1/d^2,1/d^2,1-2/d^2$. In the walk basis the first cell's vacancy is a single walk and the second cell's vacancy has walk amplitudes $\sqrt{d_w/(d\,d_x)}$. Pairing with Pasquier's range vector gives $1/d$ for $x0$, confirming the cell-basis value independently.

## Objections and repairs

1. **Unit of the Q-system.** The unit is $\nu_u\eta$, not $\eta$. For $u=F_A(V_1)$ one expects $\nu_u=-1$, but this was not checked and nothing depends on it.
2. **"Intrinsic from $Y$".** False as literally stated. The projection depends on a Q-system structure on $Y$. Isomorphic Q-systems give the same projection up to site gauge (H13.3). Uniqueness of Q-systems on $1\oplus x$ and of the extension is not shown and is recorded as open.
3. **Two kinds of equality.** $U_{2j-1}=d\,v_j$ and $U_{2j}=1\otimes\eta\eta^*\otimes1$ are identities in $\mathcal C$. The identification with the Temperley–Lieb walk chain holds as operators on $\mathcal H_N$ after the unitary of H12.1. The one-step walk translation is not available on $\mathcal H_N$. The note says so.
4. **Basis of the coordinates.** The brief did not say in which basis the squared coordinates hold. They hold in the cell basis. In the walk basis the channel $x$ diagonal is $1/d^2,1-1/d^2,0$ instead.
5. **Not a product.** The brief asserted that the boundary term is a genuine two-cell morphism. The note proves it from the Temperley–Lieb relation.

## Not verified

- The value of the Frobenius–Schur indicator of $u$, and which unitary orientation of $\mathcal B_A$ is meant.
- Uniqueness of Q-systems on $1\oplus x$, and of $\mathbb Z/2$-graded extensions of half-$E_8$ containing an object $u$ with $u\otimes u\cong1\oplus x$.
- Anything about the sign of $\alpha$, criticality, a continuum limit or a central charge. Current conservation and the lattice literature are excluded by instruction.

## Diagnostics

A scratch script, not committed, built the $E_8$ walk space with Pasquier's entries for $N=3,4$. Every Temperley–Lieb relation, the seam included, held to $10^{-14}$. The open two-cell blocks from the unit vertex have ranks $1,1,0$, with walk-basis diagonals agreeing with $1/d^2$ and $1-1/d^2$. Floating point only.

## Integration check

Astra fixed the intermediate normalisation $PU_{\rm left}P=P/d$, since $P=U_{\rm mid}/d$. Thus $P(v\otimes1)P=P/d^2$ as used in the review. The two disjoint pairs in distant commutation need not fit in one short arc, so their two block actions are now treated separately. The unitary-isomorphism condition is explicit and the Frobenius identities are included. [H15](../multiplication.md) settles the uniqueness question under the stated normalisation.
