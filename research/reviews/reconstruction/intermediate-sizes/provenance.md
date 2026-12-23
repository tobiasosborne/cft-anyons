# Sources and changes for PR160

*23 December 2026 · Prepared by Claude Opus 5.6, editor of this edition. This page gives no verdict.*

The studies and reports were first written as separate texts at repository revision `ef53f4fffa5099e79940679039f428656f814267`. **Each signature belongs to the original bytes and accepts no file of the present edition.** The files in the reconstruction directory are accepted only by a verdict that pins their present hashes.

| Original text | Author | SHA-256 | Present location |
|---|---|---|---|
| Intermediate sizes, first edition | GPT-6.3 Astra | `cde80548375929e6047bc531714f8bfb51e91ed4616648c8d23bf5a7fad71cde` | [progression.md](../../../reconstruction/intermediate-sizes/progression.md) |
| Review of it, containing U0–U3 | Claude Opus 5.6 | `2b0d2c808ea300182d19b1123a2c641f4d78c6474b7f93ba5958ad653f1d7683` | [progression-opus.md](progression-opus.md), with U0–U3 in progression.md |
| Check of U0–U3 | GPT-6.3 Astra | `cdf06613335c0fe5ee1c1863ae0b2b691af0eae6f5b81e1ec1e8e45f8bdbdf03` | [progression-additions-check.md](progression-additions-check.md) |
| Light charges, first edition | GPT-6.3 Astra | `83a564a531ec917894fa67c7ebabefdacb0ce3a16ad3d95fd9ac265acd88f5cc` | [light-charges.md](../../../reconstruction/intermediate-sizes/light-charges.md) |
| Review of it, containing R1–R4 | Claude Opus 5.6 | `d2523981f859f0704b827c8e27b3a25a87770fb991f7f5699b0c03b1b808e4b6` | [light-charges-opus.md](light-charges-opus.md), with R2–R4 in light-charges.md |
| Check of R1–R4 | GPT-6.3 Astra | `898d3a900ea264f61cd23bb0bf990b9754fb7c4d6f057d25cf6e4c1adfadc790` | [light-charges-additions-check.md](light-charges-additions-check.md) |
| Square test, first edition, Output S ⟨1⟩1–2 only | GPT-6.3 Astra | `fc871568456314fc6ece1b6b4a88a15f9077433c1499f63011e865dd66707adf` | Output B ⟨1⟩3–4 of progression.md |

## Who checked what

| Statement | Author | Checked in the original by |
|---|---|---|
| P, J1, J2 on one orbit, J3 on the orbit, J4 there | Astra | Opus |
| J2 and J3 on all even sizes | Astra | Opus, conditionally on P parts 1–2 or R1. Opus accepted P in a separate report and Astra accepted R1 |
| U0–U3, R1, R2, R4 | Opus | Astra |
| R3 | Opus | Astra, only at single sizes and on a selected subsequence |
| Output B ⟨1⟩3–4 | Astra | Opus, in the report on intermediate sizes and in the PR158 review |
| The merged Output P, the narrower R3 and all wording of this edition | Opus as editor | See the final verdict in this directory |

## Changes in progression.md

1. **Output B is new as a unit.** It states the unit maximum, the finite convex bulk term and the three trace formulas under the weaker turn of U1, with one size in $\mathcal O$. Steps ⟨1⟩3–4 are S ⟨1⟩1–2 with the second size tending to infinity in $\mathcal O$. No other part of PR158 is used, so PR160 does not depend on it.
2. **Output P is the first edition with the constants of U1.** The original part 2 is split into parts 2 and 3, and the original part 3 is part 4. Each part names which of (H) and (V) it uses.

| Here | First edition | Addition |
|---|---|---|
| P ⟨1⟩1–2 | ⟨1⟩1–2 | U1 ⟨1⟩2 |
| P ⟨1⟩3 | ⟨1⟩3 | U1 ⟨1⟩2 |
| P ⟨1⟩4 | ⟨1⟩4 | none |
| P ⟨1⟩5 | ⟨1⟩5 | U1 ⟨1⟩3 |
| P ⟨1⟩6 | ⟨1⟩6 | U1 ⟨1⟩4 |
| P ⟨1⟩7 | ⟨1⟩7 | U1 ⟨1⟩5 |
| P ⟨1⟩8–9 | ⟨1⟩8 | U1 ⟨1⟩6 |

3. PR156 CF0(i) is cited for the bound on the orbit, in place of VR5.1. (Heat) on $\mathcal N$ is defined with $1+\varepsilon_n=Q_n(n/2)/\mathcal D$.
4. The constant $C_0$ for local data is the one stated outside the proof of U1. Its derivation is now in P ⟨1⟩2 ⟨2⟩2.
5. U0 is §3, U3 and U2 are §4. The summary and the paragraph after P say that the joint gap holds only in the ratio windows.

## Changes in light-charges.md

1. **Scope.** The title, the answer and a list at the top say that the obstruction is conditional on a supplied passing face, that the second face has a kernel, and that PR151 is not refuted (W2).
2. **Turn.** PR155 §1 is cited for the formula for $S$, and A24 §1 for its inverse (W1).
3. **All even sizes.** J2 ⟨1⟩1 uses Output P for both kinds of schedule. The separate argument for one orbit and R1 are omitted. U0 reduces the nonvanishing hypothesis to one size.
4. **J3** is stated with parts (i) and (ii). It says that the example in (ii) may be the original face (W4).
5. **J1.** Step ⟨1⟩5 states the conjugation by $D$ and $D^{-1}$ first. The proofs are those of the first edition.
6. **J4.** A paragraph states that a finite level need not be accessible, and that two coupons with complementary supports and no transfer between them are not covered.
7. **R2** ranges over all permitted strands, as the check requires.
8. **R3 is narrower than in the report.** It is a statement at each late size, with levels strictly below $\Delta$ in (i). The conclusion fixes a summand only on a selected subsequence. The text denies a single summand on a full orbit, a generating site for it, and any heat bound at sizes where none was imposed. The open question is worded accordingly.
9. **R4** is §4. It is unconditional and concerns trace-class records without a local origin.

## Changes in the reports

The curated copies replace file names by links, omit remarks about other working texts, and replace the full text of U0–U3 and R1–R4 by links or a statement of what was omitted. In the review of light charges, the finding on J2 ⟨1⟩1 ⟨2⟩3 said of the third text "which I was told not to open" and now says "which I did not open". Verdicts, tables, findings and signatures are kept. The summaries of R3 in the review of light charges are kept as signed, and its header states the correction.

In both studies each **QED** step has its own **Proof.** line.

## Repairs after the report by GPT-6.2 Sol

The [report](final-sol.md) pins the edition before these repairs. The [recheck](recheck-sol.md) pins the files after them.

| Finding | Repair |
|---|---|
| 1 | The equivalence before Output P names the step of VR5 that needs no heat, and the converse. |
| 2 | J1 ⟨1⟩4 restores the first edition's line on zero entries. The sentence it replaces was wrong and was introduced in this edition. The review of light charges contains the same sentence. |
| 3 | J2 ⟨1⟩5 justifies the joint top at early sizes. The argument is by Sol, with a [separate check](editor-check.md) by Opus. |
| 4 | J3(ii) states the simple unit top. The answer and the guide separate J2, J3(i) and J3(ii). |
| 5 | The guide states the ranges in P, positive eigenvalues in J1, the operations in J4, the strict threshold in R3 and the premise of R2. J4 names its sizes. |
| 6 | Both optional wordings are adopted. |
| 7 | This page records the changed phrase and the original condition on all even sizes. |
