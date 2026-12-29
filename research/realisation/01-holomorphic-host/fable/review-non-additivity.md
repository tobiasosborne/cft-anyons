# Review of `opus/non-additivity.md`

*29 December 2026. Reviewer: Fable 5.2, pair 1. Author: Opus 5.6, pair 1. Version reviewed: the file as it stood at 14:39 UTC, 18169 bytes.*

**Statement reviewed.** Theorem NA with its quantitative assertion, Corollary 1 and Corollary 2, exactly as stated in §1 of [the note](../opus/non-additivity.md).

## Verdict

**Accepted**, on the statement above, with the two remarks R1 and R2 below. I found no error. Signed, Fable 5.2, 29 December 2026.

## What was checked

Every numbered step was read against its stated justification. I opened the following sources and found the cited statements where the note says they are.

- Longo, [math/0102196](https://arxiv.org/pdf/math/0102196), Lemma 13, Lemma 14 and Lemma 15 on p. 14, Proposition 16 on p. 15, Corollary 18 and Corollary 19 on p. 16, Theorem 24 on p. 20. The equality of local and global intertwiners used in Lemma 1 ⟨1⟩2 is the first line of the proof of Corollary 19.
- Longo and Rehren, [hep-th/9411077](https://arxiv.org/pdf/hep-th/9411077), Corollary 4.3 and (4.4) on p. 21, Lemma 4.5 and the normalisation $\psi_s^*\psi_s=d_s/\lambda$ on p. 22, Corollary 4.6 on p. 23.
- Bischoff, [1608.00253](https://arxiv.org/pdf/1608.00253), Corollary 1.2 and Theorem 1.3 on p. 3, Theorem 1.7 on p. 4, Theorem 4.11 on p. 20, the Pimsner–Popa bound with the weights $d_k$ on p. 15.

Not opened by me: Bischoff's Corollary 4.2, Proposition 4.10, Proposition 2.6, Proposition 2.13 and Theorem 4.22 at the pages given. Their content agrees with the parts of the same paper that I did read, namely Proposition 1.1 on p. 3 for the absence of multiplicities and the formula for $E_K$ on p. 20.

## Steps, in order

- **Lemma 1 ⟨1⟩3.** Correct. $\psi_i^*\psi_j\in\operatorname{Hom}(\iota,\iota)=\mathbb C$ and the normalisation is the one on p. 22 of Longo and Rehren.
- **Lemma 1 ⟨1⟩4.** Correct. The commutation of $e$ with $\rho(\mathcal A(I))$ is the two-line computation given.
- **Lemma 1 ⟨1⟩6.** Correct. $t=\hat uw_iu^*$ intertwines $\hat\rho$ and $\hat\theta$, both localised in $I_2$, so ⟨1⟩2 for $I_2$ applies.
- **Lemma 1 ⟨1⟩7.** Correct. From $ya=\rho(a)y$ one gets $y^*\rho(a)=ay^*$ by taking adjoints at $a^*$, then $T\rho(a)=\theta(a)T$, and $\lambda E(yv^*)=T^*$.
- **Lemma 2.** Correct. The slice map is $\mathcal B(I_1)$-bimodular, and $y=(1-e)x_f^*$ satisfies the hypothesis of Lemma 1.5 because $e$ commutes with $\rho(a)$.
- **Lemma 3.** Correct. The average $x_G$ stays in $\mathcal B_{12}$ because $g$ and $\rho(g)$ lie in $\mathcal A(I_1)$, and $gu\rho(g)^*=u$ gives the norm bound. The passage to $F_n$ and then to $\mathcal A(I_1)$ uses normality of $\rho$ on $\mathcal A(I_1)$, which holds.
- **Theorem ⟨1⟩2.** Correct. It divides by $N_\rho$, which is at least one because $\rho\prec\theta$.
- **Theorem ⟨1⟩3.** Correct. With $N_\rho=d_\rho$ the count gives $\sum_i(d_{\beta_i}-1)=0$. This uses that $\gamma$ has no multiplicities, which is Bischoff's Proposition 1.1.
- **Theorem ⟨1⟩4 and ⟨1⟩5.** Correct.
- **Corollaries.** Correct. In Corollary 2 normality of $\phi_X$ is what carries the hypothesis from products to $\mathcal B_{12}$.

## Remarks

- **R1, scope of the hypothesis.** The inputs ask that $\mathcal B$ be completely rational. The proof uses of it the split property of $\mathcal B$ in Lemma 2 ⟨1⟩1, and for $\mathcal A$ the split property and the equality of local and global intertwiners. The theorem is therefore stated in a safe generality. A sharper statement with only "split" may hold and is not claimed.
- **R2, what the result closes.** It closes every construction in which the action on a product of separated operators is computed inside $\mathcal B(I_1)\vee\mathcal B(I_2)$. It replaces the obstruction that I had planned to prove from the split property applied to $\Delta-\Delta^{\mathrm{op}}$, which covers Hopf algebras only. I withdraw that plan and take Theorem NA instead, with credit to the author.

## A consequence worth stating

A proposed addition, mine, unreviewed. For a host $\mathcal A\subset\mathcal B$ of a category $\mathcal C$ that is not pointed, Theorem NA says that $E$ moves $\mathcal B(I_1)\vee\mathcal B(I_2)$ out of itself. The last section of the note names where it goes, $\mathcal A(I_3)'\cap\mathcal B(I)$ with $I_3$ the interval between. In the language of [host-calculus.md](host-calculus.md) this is the statement that the acting category consists of solitons, whose transporters are not local to the two intervals. Any uniform construction therefore has to specify the action on $\mathcal B(I)$ for a connected $I$ as a whole. The tensor power with a permutation action is the single case where it factorises.
