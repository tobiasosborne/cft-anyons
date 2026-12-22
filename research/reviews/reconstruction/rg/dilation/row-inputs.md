# Where the reviewed rows and the cut obstruction enter PR131 and PR133

*22 December 2026. Written by Claude Opus 5.6. Addendum to the review of [PR131](../../../../reconstruction/rg/dilation.md) (SHA-256 `c75eb5cd9278b8c9bf212c52fff4e4ecded90a53f936e4b48a65c227eebc3d52`) and [PR133](../../../../reconstruction/rg/synthesis-check.md) (SHA-256 `e49550fce5a9172986f29bdf72ed2800febfa58989122c74dcc45601df95ffed`). The studies are unchanged.*

Three interfaces were conditional on unreviewed studies. Signed reviews now cover those inputs. This note applies them at their exact scope and proves nothing about an interaction.

| Input | Accepted scope used here | Source and SHA-256 |
|---|---|---|
| PR129 (S3), lines 1 and 2, and positivity of the physical row | Every puncture, every allowed list, (R) only | [ternary.md](../transfer/ternary.md) `84aa8d6be91d2457da892f83542646e8385327c8144f44a836966cf3e57af25d` |
| PR129 (S3), line 3 | The joint list or the unit puncture only, (R) only | the same, with T3 of [ternary-supplement.md](../transfer/ternary-supplement.md) `0925b1fa66ed4c54f7b1b3cb47ce684945eedf27eaa7ac9af783f09eeb335c04` |
| T5, normalised roots on the two rings of SC2 | Unit or joint list, (R), (H), $P\ge20$ | the same supplement, checked in [supplement-check.md](../transfer/supplement-check.md) `6c23c52d48680cb602662446d0370dc0354d3813535a9bab0ddca328e8282558` |
| PR126 P3 | (8) for tensor products of block isometries with summable angular widths, placements chosen afresh for each finite composition, under joint gap, heat growth and joint (I) | [physical.md](../geometry/physical.md) `205de0be52f11ee179635a411ede0f215134a2413fe6a15831a02741c9d45286` |

(R), (H) and (G) are as in the [verdict](verdict.md). "Joint" means the direct sum with one copy of each simple puncture.

## A1. The premise of DIL4

**Inputs.** (R) on all late even sizes. For each late even $n$ the final row of PR129 S2 at total size $n$, with fixed $P\ge20$ and $h>0$. It has the placement $S_n$, the row $T_n$ normalised by the actual unit ground energy, and $\tau_n=t_b/n$. Neither (H) nor (G).

**Output.** $T_n\ge0$, $\tau_n\in(h/(12q_0),h/(4q_0)]$, $S_n$ is a label-preserving isometry on the joint space, and
$$
 \|S_nT_nS_n^*-e^{-\tau_nD_n}\|=O(n^{2-P}).
$$
So DIL4 (15) holds on the full late even schedule with $\epsilon=P-2$. DIL4's signed scalar, its count test for (H), and its gap test for (G) in the form $\limsup_n\lambda_{n,2}<1$ may use these rows.

**⟨1⟩1.** The row exists at every late even $n$ with the stated positivity, isometry and width.

**Proof.** S2 tiles every such $n$ by four widths at level $b$. Its part 1 gives $T_n\ge0$ and its part 5 the interval for $\tau_n$. The placement is a tensor product of isometries of $\mathcal C$ acting by postcomposition, so it acts in every puncture and preserves labels.

**⟨1⟩2.** The norm estimate holds.

**Proof.** Put $E=1_{[0,\Lambda]}(D_n)$. By (S3) line 2, $S_nT_nS_n^*$ is within $O(n^{2-P})$ of $Ee^{-\tau_nD_n}E\oplus F$ with $0\le F\le e^{-\tau_n\Lambda}$ on the complement. There the heat also lies between $0$ and $e^{-\tau_n\Lambda}$. Two positive operators below the same scalar differ by at most that scalar in norm. Since $\Lambda=nK_0\log^2(n)/8$, one has $\tau_n\Lambda\ge hK_0\,n\log^2(n)/(96q_0)$. The exponential is therefore smaller than every inverse power.

**⟨1⟩QED.** The output holds without circularity.

**Proof.** Steps ⟨1⟩1–2 give (15). The accepted parts of (S3) assume neither (H) nor (G), so both tests may use the rows before those hypotheses. The gap test is the repaired clause in the [spectral review](spectral-review.md#separate-repair-and-gap-boundary).

## A2. The rate in SC2

**Inputs.** The data of [R1](repairs.md#1-the-matched-block-comparison-with-its-row-hypothesis-made-explicit) on one edge $n\to m=qn$, on the unit space or on the joint sum, with the lists $(x_i)$, $(qx_i)$, rows and placements of T5 in one run of upper working size $m$. (R) and (H). Fixed $b>0$ and $P\ge20$.

**Output.** Uniformly over late edges, $q\in\{2,3\}$ and the admissible lists, $|\widetilde f^*_{n,q}-f^*_{n,q}|=O_b(n^{-1/2})$. In particular SC2 (3) holds as printed.

**⟨1⟩1.** For $r=n,m$, $T_r^{k_r}\ne0$ and $\|S_r\widetilde B_rS_r^*-B_r\|_2=O_b(n^{-1/2})$.

**Proof.** This is the second estimate of T5, since $\|S_rT_r^{k_r}S_r^*\|_2=\|T_r^{k_r}\|_2$. T5 states the same proof for the joint list with $Z_r$ in place of $Z_{1,r}$.

**⟨1⟩2.** The maximum of $\operatorname{Tr}(\widehat B_nV^*\widehat B_mV)$ over product isometries, with $\widehat B_r=S_r\widetilde B_rS_r^*$, equals $\widetilde f^*_{n,q}$.

**Proof.** R1 ⟨1⟩2–3. These steps use only that $\widetilde B_r\ge0$ and that the $S_{r,i}$ are isometries in the chosen convention. They do not use (E). In the real convention the placements are real by S4 ⟨1⟩1 of PR129.

**⟨1⟩QED.** The rate holds.

**Proof.** Replacing $B_r$ by $\widehat B_r$ changes each score by at most $\|B_n-\widehat B_n\|_2+\|B_m-\widehat B_m\|_2$, as in R1 ⟨1⟩QED. Take maxima and use ⟨1⟩1–2.

**Scope.** A test in one nonunit puncture alone is not covered. There (S3) line 3 has only the absolute form T3, and $D_r$ need not have the eigenvalue zero.

## A3. The divergence in SC3

**Inputs.** (R), (H), (G) on all late even sizes, and joint [PR1 §2 (I)](../../../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input). A chain $n_j=q_jn_{j-1}$ with $q_j\in\{2,3\}$ and the matched lists of SC2 on its late edges. The same tested system, unit or joint, on every edge.

**Output.** $\sum_j\sqrt{1-f^*_{n_{j-1},q_j}}=\infty$ and $\sum_j\sqrt{1-\widetilde f^*_{n_{j-1},q_j}}=\infty$.

**⟨1⟩1.** P3 applies to the original maximisers.

**Proof.** They are tensor products of independent isometries between corresponding blocks. The largest fine block has angular width $u_j\le 3q\,q_{\rm level}/(q\,n_{j-1})\le9n_{j-1}^{-1/2}$, where $q_{\rm level}<3\sqrt{n_{j-1}}$ is the block scale of SC2. This is summable because $n_j\ge2n_{j-1}$. The [recheck](repairs-recheck.md#divergence-from-a-fixed-ancestor) ⟨1⟩1 verifies the recut and the remaining hypotheses. P3 is accepted with placements chosen afresh for each finite composition, which is the form used there.

**⟨1⟩2.** The first series diverges.

**Proof.** Recheck ⟨1⟩2–3, which assumed P3 and nothing else that was unreviewed.

**⟨1⟩QED.** The second series diverges.

**Proof.** By A2 the two square roots differ by $O_b(n_{j-1}^{-1/4})$, which is summable along the chain. The printed rate would also suffice.

## What does not enter

* The marked product estimate PR129 S8, with heat on both sides of every mark or a closed trace, is not used by any output of PR131–PR133. SC3 step 3 and DIL5 take their marks through L60, L83 and L88.
* The strip positivity of the canonical generator in PR129 S4 step 6, including its mirrored inclusion, is not used. Positivity of the row in SC2 and DIL4 is S2 part 1.
* No comparison between circumferences comes from PR129. The vanishing mean of the losses remains a hypothesis.
