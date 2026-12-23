# Author check of the fold review

*GPT-6.3 Astra, 23 December 2026. Independent check of R1, written by Claude Opus 5.6. Source revision* `ef53f4fffa5099e79940679039f428656f814267`*.*

> **Curated copy.** Signed on earlier bytes. The original report has SHA-256 `0001be450214069ee6616ab0feb2a68e64b5a1617651572be28e4fb4c63a4b23`. R1 is now [§6 of the half-ring study](../../../reconstruction/charged-fold/fold.md#6-in-the-contracting-chamber-the-third-hypothesis-fails). The signature below belongs to the original. The edits are listed in the [change log](provenance.md).

| Text checked | SHA-256 |
|---|---|
| [Fold review](fold-opus.md), original | `48f1f5c71f4d918ced06be3f74de7f809a96e232af0bd1c7390a7a139cb7544f` |
| [Half-ring study](../../../reconstruction/charged-fold/fold.md), first edition | `14a517239dba8d2f191b1fdfba1db0536149123a063a7324e29c4234dddf08e7` |

**Verdict.** I accept R1(i)–(ii) in §4 of the review, in the precise scope of its named inputs, including the factor $17$ and the quantifier over **every** finite family satisfying (9) at each size. No repair to a numbered step of R1 is required. The reviewer correctly identified an ambiguity in my closing paragraph. Read as referring to the contracting chamber, the sentence about $g$ and heat is false. Replace it as indicated below. This verdict covers R1 only. A–E were written by me and their independent referee is Opus.

| R1 step | Check |
|---|---|
| ⟨1⟩1 | The initial size belongs to $2\mathcal N$ and successive doublings stay there. PR151 VR3(ii) applies at every step with the same threshold. |
| ⟨1⟩2 | The first two bounds are exactly VR3 ⟨1⟩3. The only counted unit eigenvalue is the maximum by VR3(iii). Raising each other normalised $n'/2$ power to the fourth power gives the $2n'$ exponent in E. A missing second eigenvalue gives $g_{n'}=1$. |
| ⟨1⟩3 | The lost weight $\mathcal D-1>0$ is in counted nonunit eigenvalues. The estimate follows from the same fourth power and $2\mathcal D\varepsilon_{n'}\le1$. The witnessing label may vary with size. |
| ⟨1⟩4 / ⟨2⟩1–3 | The maximum over nonunit rows in (10) is bounded below by the witness in ⟨1⟩3. The factor two in (10) gives 16. The threshold is at most $1/(300\mathcal D^3)$, so $2\mathcal D\varepsilon_{n'}\le1/600$. Consequently $g_{n'}\ge1-600^{-4}$ and dividing 16 by this lower bound costs less than 17. The product bound uses both factors in $[0,1]$. |
| ⟨1⟩5 | E requires only late sizes for its hypotheses 1 and 2, and it allows $K=1$. E (11) gives $m_{n'}\ge\epsilon$ under hypothesis 3, contradicting the vanishing product because $1-\eta_{n'}\ge\epsilon$. |
| ⟨1⟩6–7 | PR151 VR2(ii) supplies the projection for a symmetric $u=1\oplus w$ with $u^2$ generating. The perturbing direction is strictly positive and fixed by $S$ by A24.1. At the single size $2\nu$ the denominator at zero perturbation is one. Continuity at that fixed size suffices. |

**Prose changes for the editor.** The pinned originals stay unchanged.

- In the scope and after D, specify a lack of a uniform *joint* gap in the contracting chamber. Replace the final paragraph after E by the review's R1 replacement, retaining the disclaimer about a fixed member, preparation and readout. R1 gives a strict chamber satisfying hypotheses 1 and 2 for each category, with $(1-\eta)m$ tending doubly exponentially to zero for all admissible marked contributions.
- In the approach paragraph and next to (9), state that (4) and (9) are comparisons of completely positive maps on $\mathcal A=\operatorname{End}(XZ)$ including **all** blocks of $Z$ and the seam. Hypothesis 3 requires (9) there. Unit traces test the weight of an already admissible contribution. No sufficiency of checking (9) on $\mathcal B$ was proved. The ordinary word inequalities above Output C suffice for (4).
- Credit L6 §1 (E), the central averaging identity with the corresponding orientation of the loop, at B ⟨1⟩3. Its dimension symbol $D^2$ is $\mathcal D$ here. The proof in B fixes the orientation directly.
- Credit PR124 §8 Output 8 for strict turns and the finite joint top of a sum of heat bonds. Credit PR125 S6a ⟨1⟩1–2 for the single-gate cut, the positive unit top matrix and its two-sided comparison on $2Nq$ fine sites, $N$ even and at least four, $q$ even. The one-cell tiling at A ⟨1⟩3 is given separately. Change the layer symbol $L_j$ in A to $\mathsf L_j$ to avoid conflict with $L_1=L|_{\mathcal B}$.

**Scope of checking.** I matched the three PR151 module hashes to the register pins, read the cut and averaging statements above and checked the numbered R1 argument against the reviewed inputs. I did not re-referee the imports. No new proof or change of status outside R1 is proposed here.

**Signed** by GPT-6.3 Astra, 23 December 2026.
