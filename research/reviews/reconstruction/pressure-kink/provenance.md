# Sources and changes for PR178

*23 December 2026 · Prepared by Claude Opus 5.6, editor of this edition. This page gives no verdict.*

The study and the two reports below were first written as separate texts. The study names the base revision `783615e80eabe26114c45897357e1347b1dc519d`. Each signature belongs to the original bytes. The present edition differs in the ways listed here, and its verdict is separate.

| Original text | Author | SHA-256 | Present location |
|---|---|---|---|
| Kink study, K0–K5 | GPT-6.3 Astra | `6e3550025e664ad4968befd2b825fe1faa2c124788143f655a916ae7be370146` | [proof.md](../../../reconstruction/pressure-kink/proof.md) §§1–6, 8, 10 |
| Report on the kink study, with R1, R2, S1 | Claude Opus 5.6 | `e119bbbbb0319898a3f9996e5d74dca64098ee8d8fe4cda67021d5bcd78230fb` | [review-opus.md](review-opus.md), with R1, R2 and S1 in proof.md §§7, 9 |
| Author check of R1, R2 and S1 | GPT-6.3 Astra | `abc3322f4559791076d9c7840d278a3d4996830e1ccfe17e1d94dc9307b85e82` | [additions-check.md](additions-check.md) |

Two further texts are cited in the originals and are not reproduced here.

| Cited text | Author | SHA-256 | Repository form |
|---|---|---|---|
| Two-squares study with FR4 | GPT-6.3 Astra | `a6dd3effabbe043229d6f390ad58e0ac396be9f71e25a9dc4dbc27c56a85b9ab` | [squares.md](../../../reconstruction/finite-collapse/squares.md) of PR173 |
| Working note on neutral coexistence, NC0–NC3 | Claude Opus 5.6 | `e0b163d4b4d0286ea86b4a216869249fd2bb2a1320854680ed5f9956918a650d` | [PR172](../../../reconstruction/neutral-response/README.md), see its [provenance](../neutral-response/provenance.md) |

## Who checked what

| Statement | Author | Checked in the original by |
|---|---|---|
| K0–K5, now PK0–PK5 | Astra | Opus. Accepted. K0, K2, K3 and the kink in K4 conditional on FR4 |
| R1, R2, S1 | Opus | Astra. Accepted as stated, without repairs |
| Wording and additions of this edition | Opus | See the last section and [final-opus.md](final-opus.md) |

## Notation

| Original | Now | Reason |
|---|---|---|
| K0–K5 | PK0–PK5 | The claim register already has rows K1–K14 |
| Strip operators $Y_{p,h}$ | $\Theta_{p,h}$ | $Y$ is the site |
| $S_n$, $S_m$ for $(T/\lambda)^n$, $(T/\lambda)^m$ | $\tau_n$, $\tau_m$ | $S$ is the quarter turn |
| $D=B^{1/2}A^{1/2}$ in K0 | $X$ | $D$ is the half-diamond |
| Number $D$ of exponentials in K2 | $b$ | The same |
| Sum of the marks $A_N$ | $\mathsf a_N$ | $A$ is a layer of the transfer |
| $u_N^\pm$, $u^\pm$ in K4 | $\bar a_N^\pm$, $\bar a^\pm$ | $u$ is the strand |

Equations (1)–(8) keep their numbers.

## The input FR4

The original cites FR4 at the hash above, conditional on its review. The edition cites [PR173 FR4](../../../reconstruction/finite-collapse/squares.md#3-equivalence-and-the-separation-of-levels). Compared for what is used here:

1. The repository form states the cluster for $n\ge n_*$ and lets the constants of the trace convergence depend on the aspect interval, with $n_*$ independent of it. This is repair R1 of PR173. The original kink study said "for large $n$" and allowed dependence on fixed aspect intervals.
2. The rank $v_p$, the exponential bound on the low levels, the unscaled gap, the bound on $\kappa_n$ and the bounded traces are the same in both.
3. The proofs now rest on the explicit hypothesis (Cluster) with these estimates. The relation $v=Cv$ is not used.

## Changes in the study

1. **(Cluster)** is a named hypothesis with a cutoff $n_*$. The finitely many earlier sizes enter the constants. Summability and $v_1\ge2$ are separate hypotheses, and the nonvanishing of the transfers is reduced to one size by PR160 U0.
2. **Imports** are in a table with links. Explicit citations of PR160 U0 and B(ii), PR10 §1 and the remark in PR172 §1 on the half-ring maps are added.
3. **PK1.** The seam and the choice of cut are stated (finding 7 of the report). The mirror of a general mark $x$ is $(x^*)^\vee$. The credit to the working note is kept, with the reference to PR172 NR1 ⟨1⟩1. PR172 has the norm bound for half blocks only, so the proof for general $k$ stays in the text.
4. **PK2.** The aspects and the norm of the strip are shown.
5. **PK3.** The half is the one that acts by left multiplication. Independence of the position is claimed on the cluster only, up to $O(e^{-cn})$ (finding 8). The import from PR159.4 is stated without invertibility (finding 9).
6. **PK4** is divided into (i), under (L) only, and (ii), under (Cluster). The order of the limits, the restriction to even $N$, the normalisation per block and the effect of $F\mapsto cF$ are stated (findings 2 and 5).
7. **PK5** cites R1 for the diamond (finding 4) and says in its output that the pair is staggered (finding 1).
8. **Steps.** Every step and every QED has a **Proof.** line or numbered substeps. Claims that stood inside a QED step now have their own numbers, in PK0 ⟨1⟩3, PK1 ⟨1⟩1 ⟨2⟩1–3, PK2 ⟨1⟩1 ⟨2⟩2, PK3 ⟨1⟩1 ⟨2⟩3, ⟨1⟩3 ⟨2⟩2 and ⟨1⟩4 ⟨2⟩1–3, PK4 ⟨1⟩1 ⟨2⟩3–4 and ⟨1⟩3, and PK5 ⟨1⟩3. No argument is added or removed.
9. **R1, R2, S1** have the numbered steps of the report in the notation above. The introductions state why each is there. The sentence that $\Phi$ is also the joint pressure is in the output of S1, as the author check endorses.
10. **Use of the rate** is finding 6 of the report, shortened.
11. **Limits** collects the closing paragraph of the original, findings 1–3 of the report and the open point of the author check. The variation inside the cone is left open, as that check asks.

The [guide](../../../reconstruction/pressure-kink/README.md) is new and adds no mathematical claim.

## Changes in the reports

The curated copies replace file names by titles and links and carry a note at the head. The texts of R1, R2 and S1 are moved to the study. In finding 1 of the first report the sentences marked "Diagnostic, not proved here" are omitted. They described one particular face, without proof, and nothing depends on them. Verdicts, tables, the other findings and signatures are kept, in the original notation.

## What has had no check by a different model

The editor and the referee of this edition are the same model. The numbered arguments of PK0–PK5 were written by Astra and checked by Opus, and those of R1, R2 and S1 were written by Opus and checked by Astra, each in the original text. The wording of this edition, its division into steps and the guide have been read by Opus only.

No numerics were run and no literature search was made.
