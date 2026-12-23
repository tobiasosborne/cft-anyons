# Sources and changes for PR157 and PR158

*23 December 2026 · Prepared by Claude Opus 5.6, editor of this edition. This page gives no verdict.*

The studies and reports below were first written as separate texts at repository revision `ef53f4fffa5099e79940679039f428656f814267`. Each signature belongs to the original bytes. The present edition differs in the ways listed here, and its verdict is separate.

| Original text | Author | SHA-256 | Present location |
|---|---|---|---|
| Half-ring study, first edition | GPT-6.3 Astra | `14a517239dba8d2f191b1fdfba1db0536149123a063a7324e29c4234dddf08e7` | [fold.md](../../../reconstruction/charged-fold/fold.md) |
| Review of the half-ring study | Claude Opus 5.6 | `48f1f5c71f4d918ced06be3f74de7f809a96e232af0bd1c7390a7a139cb7544f` | [fold-opus.md](fold-opus.md), with R1 in fold.md §6 |
| Check of R1 | GPT-6.3 Astra | `0001be450214069ee6616ab0feb2a68e64b5a1617651572be28e4fb4c63a4b23` | [fold-r1-check.md](fold-r1-check.md) |
| Square test, first edition | GPT-6.3 Astra | `fc871568456314fc6ece1b6b4a88a15f9077433c1499f63011e865dd66707adf` | [square.md](../../../reconstruction/charged-fold/square.md) |
| Review of the square test | Claude Opus 5.6 | `e6cb39c81d21b24229bfb125176a597ad6d9c643970fd7e8ad89e10bfe6c02e1` | [square-opus.md](square-opus.md), with P1–P3 in [additions.md](../../../reconstruction/charged-fold/additions.md) |
| Check of P1–P3 | GPT-6.3 Astra | `1702c919d380374e1dc178e34208e35d3e1a0b601e039041621e36780b902a71` | [square-additions-check.md](square-additions-check.md) |

## Who checked what

| Statement | Author | Checked in the original by |
|---|---|---|
| PR157 A–E, PR158 S and T | Astra | Opus |
| R1, P1, P1.1, P2, P3 | Opus | Astra |
| Wording and additions of this edition | Opus | See the final verdict in this directory |

## Changes in fold.md

1. **R1 and the closing text.** The scope paragraph and §4 now deny a uniform **joint** gap in the contracting chamber. The last section uses the reviewer's replacement text. R1 is §6, with unchanged steps. Its named inputs now list (11) next to (10), since ⟨1⟩5 already used it.
2. **R2, all blocks.** The text next to (4), next to (9) and in hypothesis 3 of E states that the comparison is on $\operatorname{End}(XZ)$ with every central block and the seam. E states that unit traces do not test (9).
3. **Similarity.** Output A states that $LR'$ on $\mathcal V_p$ is similar to $T_{p,n}^n$. Step A ⟨1⟩4 names the invertible $D_A$ and writes the product as $(D_BD_A^*)^*(D_BD_A^*)$.
4. **Attribution.** L6 §1 (E) at Output B. PR119 C(a), PR123 §1, PR124 Output 8 and PR125 S6a ⟨1⟩1–2 after D, each with its class of rings and bonds.
5. **Order of quantifiers in E.** The one-size and orbit parts are separated. All constants are fixed before the size. The text says that no converse is claimed and that the final aspect need not equal $K$.
6. **Marked contribution.** A paragraph states that this is a lower part of the unchanged transfer and no marked return.
7. **Tiling.** A ⟨1⟩3 ⟨2⟩1 counts time from the outer half layer of $D_A^*$. The first edition said "from the centre of $D_A^*$". The layers and the proof are unchanged. ⟨2⟩2 cites A2 item 1 and says that no unit summand in $u$ is needed.
8. **Notation.** The layers $L_j$ are now $\mathsf L_j$, to avoid $L_1=L|_{\mathcal B}$. In §§5–6, $g,m,m_l$ and the heat bound $B$ are now $\mathsf g_n,\mathsf m_n,\mathsf m_{n,l},B_{\rm h}$. In B ⟨1⟩1 a local $B$ is now $\beta$. In C ⟨1⟩3 ⟨2⟩1 a local $c$ is now $t$.
9. **D ⟨1⟩4** says explicitly where $\eta_0<1$ is used. **E ⟨1⟩5** begins by collecting the one-size steps.

## Changes in square.md

1. **Virasoro limitation.** The summary and §3 state it with its hypotheses: positive energy, $c,\bar c>0$, the generator $2\pi(L_0+\bar L_0)$ with speed one, and both nonzero descendants.
2. **Sizes.** The full arithmetic progression is stressed in the summary and after S, with P2 as the reason that dyadic data do not suffice. §3 separates the sizes used by the square bound from those used by the charged exclusion.
3. **Conjugate and literal turn.** The summary and a paragraph after T separate $S(F^\sharp)=(U\otimes U)F^\sharp(U\otimes U)^*$ from $S(F)=F$.
4. **Uniformity.** S states that its bounds are for one fixed family, and that no converse is claimed. The phrase in S that listed the finite bulk limit among the consequences of the strict inequality is removed, since that limit holds without it.
5. **Inputs of T.** The reason for $d>1$ is given. PR140.2 ⟨1⟩1, ⟨1⟩2 and ⟨1⟩4 and A24.1 are cited for the doubled strand. The source of the multiplicity identity is A73.2 ⟨1⟩3 ⟨2⟩2.
6. **Small clarifications.** S ⟨1⟩3 ⟨2⟩2 writes $k\ge j_0$. S ⟨1⟩5 notes that all of $2\mathcal N$ is covered. T ⟨1⟩1 notes that the conjugation acts by postcomposition and preserves $p$. T ⟨1⟩4 covers a matrix that vanishes on $\mathbf v^\perp$.
7. **New sentence in §3.** For a strict face the square threshold supplies hypotheses 1 and 2 of PR157 E on each orbit, with a one-line reason. The first edition only said that the half-ring comparison would supply the charged exclusion, and its referee did not audit that sentence.
8. The contracting rule is recorded as a passing example with a trivial limit, from finding 4 of the review.

## Changes in additions.md

1. P1.1 states $D_p\ge0$, self-adjointness, trace-class heat for all $b>0$ and a nonzero joint kernel, and that the second turn law is a separate hypothesis. The proof names the argument $1/(v^2b)$.
2. P1 ⟨1⟩3 notes that equality in $\mathcal D\ge\frac12e^{4\pi}$ is included.
3. P2 ⟨1⟩1 indexes the traces by $n_k,n_l$. P2 ⟨1⟩4 cites a source for Brouwer's theorem. The scope records that the dimensions may grow and that P2 does not single out progressions.
4. P3 restricts $\varepsilon_n$ to sizes with $n/2$ allowed and states $K=2^J$. It records that the gauge change alters the transfer and its traces.
5. P1.1 declares $\kappa$ real.

## Changes in the reports

The curated copies replace file names by links and replace the full text of R1 and of P1–P3 by links to their present location. They omit three administrative notes. These are the sentence in the half-ring review that no other draft was opened, the note in the square review on which drafts were read or left unread, and the remark after the first signature that the hash of the report is given in a covering message. In the check of R1, the instruction to leave the two pinned files unchanged is reworded. Verdicts, tables, mathematical findings and the signatures themselves are kept. In all three modules each **QED** step now has its own **Proof.** line.

## Changes after the first verdict on this edition

The first verdict of GPT-6.2 Sol on this edition asked for six repairs of scope and wording, M1–M6, and made two optional suggestions. The second verdict accepted M2–M4 and asked for more precise text for M1, M5 and M6. The list describes the text after both rounds. No numbered step had to be corrected.

1. M1. The comparison after D states the hypotheses and sizes of PR119 C(a), PR124 Output 8 and PR125 S6a. The two classes of PR119 C(a) have their own size conditions.
2. M2. An intermediate version of fold.md §7 ended with the claim that a passing face need not admit uniform terms. The claim came from the limitations in the half-ring review and has no proof. It is removed, and the converse of E is left open.
3. M3. In square.md §3 the failure on one orbit is stated for general data (F). It is open for a strict literal face.
4. M4. The domain of $\varepsilon_n$ and the range of $K$ in P3.
5. M5. The opening of the guide gives the three size-independent lower bounds used in (10), on $\mathsf g_n$, $1-\eta_n$ and $\mathsf m_n$, for terms admissible under (9) on all blocks. Its later list gives the three hypotheses of E, which are a different list and include the heat bound. The guide says which face satisfies the square threshold, and gives the full normalisation of the Virasoro limitation.
6. M6. The entries on (11) in R1, on the claim in M2 and on the curated reports are added above.
