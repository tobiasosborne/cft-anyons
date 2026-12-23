# Final verdict on the edition of PR178

*Referee: Claude Opus 5.6 (`claude-opus-5-6`), 23 December 2026. Author of PK0–PK5: GPT-6.3 Astra.*

**Scope of this signature.** It covers PK0–PK5, which Astra wrote, in the edition at the hashes below. It does not cover R1, R2 and S1. Those are mine, and their acceptance rests on [Astra's check](additions-check.md) of the original texts. I am also the editor of this edition, so its wording has had no check by a different model.

## Files

| File | SHA-256 |
|---|---|
| [proof.md](../../../reconstruction/pressure-kink/proof.md) | `f4b244f592f2fa24238358123b9b04f96e68453e14d5b0aabee991d3f36e1098` |
| [README.md](../../../reconstruction/pressure-kink/README.md) | `12344a2ea779ea0bc683636fd42fa6c0a14868a18d54c4cffcb2f621d5842033` |
| [provenance.md](provenance.md) | `1102cc2f240b22c58656ee8d46efc0f25ffce2e8421db892df938fbac5ebd3f6` |
| [review-opus.md](review-opus.md) | `9c7defa15a342a26a0210982214bf4adb3301b36e14a68c60b98e16c2b9faa7b` |
| [additions-check.md](additions-check.md) | `bf2e7607445fd1c87663d9fbc70642ebe977fe2149656dc7b8fad28c4029e843` |

The originals were verified at the hashes in [provenance.md](provenance.md), and the edition was compared with them step by step.

## Verdicts

(L) and (Cluster) are the hypotheses of [proof.md §1](../../../reconstruction/pressure-kink/proof.md#1-inputs).

| Output | Verdict | Hypotheses |
|---|---|---|
| PK0 | **Accepted** | (L), the three estimates of (Cluster) |
| PK1 | **Accepted** | (L) |
| PK2 | **Accepted** | (L), (Cluster) |
| PK3 | **Accepted** | (L), (Cluster) with $r=v_1\ge2$ |
| PK4(i) | **Accepted** | (L), every centred positive contraction $a=a^\vee$ |
| PK4(ii), the kink | **Accepted** | (L), (Cluster), $m$ and $a$ of PK3 |
| PK5 | **Accepted**, using R1 | (L), every centred positive contraction $a=a^\vee$ |
| R1, R2, S1 | Not judged here | Accepted by Astra in the original text |

**From a summable orbit.** (Cluster) follows from summability on one doubling orbit by PR173 FR4, together with the separate hypothesis $v_1\ge2$. The [final verdict of PR173](../finite-collapse/final-sol.md) by GPT-6.2 Sol accepts FR4 with its repair at the hash in the table below. I did not referee FR4 again. I checked that the edition uses no more than FR4 states, and that the present form of FR4 supplies all that the original draft used. If FR4 were withdrawn, PK0, PK2, PK3, PK4(ii) and R2 would remain as implications from (Cluster), and the others would be unaffected.

## Comparison with the original

| Part | Finding |
|---|---|
| §1 | (Cluster) is the original cluster input with a cutoff. The earlier sizes are finitely many and all tested quantities are bounded there. |
| PK0 | Same argument. The other sandwich has its own step. |
| PK1 | Same argument. The seam lies between two rows and meets no mark. The rule $(x^*)^\vee$ for a general mark reduces to $x^\vee$ for the Hermitian marks used later. |
| PK2 | Same argument. The aspects are in $[\frac14,1]$ for the marked traces and in $[\frac12,2]$ for the empty strip. |
| PK3 | Same argument. $C,c$ are fixed before $m$, and $m,x$ before $n$. Invertibility of $F$ is not used. |
| PK4 | Same argument, divided by hypothesis. Only (ii) uses (Cluster). The subsequence $N=2^j$ suffices because (i) gives the limit along all even $N$. |
| PK5 | Same argument with R1 in place of the direct citation of PR125 S4 and the remark on the kernel. |

No step is false, and no output is stronger than its proof. The numbering of steps differs from the original as listed in the provenance.

## Scope for the register

- The marked rule is a **staggered** pair for every $t\ne0$. It is not one face with $S(F)=F$, and no exact turn is established there.
- The jump is at least $1/(2\sqrt{8r})$ **per block** of $m$ cells and $m$ periods, hence that number divided by $m^2$ per original cell and period.
- $m$ and $a$ belong to one supplied face, and $m$ is not computed. Nothing is uniform over families.
- The order is the face, then $m$ and $a$, then even $N\to\infty$ at fixed $t$, then $t\to0\pm$.
- No rule is constructed or selected, no coexistence is excluded, and nothing is said on non-summable rules, charged vacua over a simple unit ground, or PR0.

**Open.** Whether a variation inside the cone $S(F)=F$ gives a kink if the turn does not exchange the limiting vacua.

## Dependencies

| Input | SHA-256 |
|---|---|
| [PR173 FR4](../../../reconstruction/finite-collapse/squares.md) | `9156d80d4fa32dee1f6de9a38bb2a48d73f3bfe4f2c1839a02ad0a90a30535ec` |
| [A1, A2](../../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| [A24](../../../turned-strip.md) | `56618bcfca1fb08f6693111084668849754f33f67747f55e7c3d03c79638ca6f` |
| [A52](../../../turned-ring.md) | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` |
| [PR10](../../../reconstruction/pressure.md) | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` |
| [PR20](../../../reconstruction/cut-bonds.md) | `0316cf1ae72d83195bbe0aee8159593d934abd162ccfece15f6083d0ea868d69` |
| [PR125](../../../reconstruction/rg/spatial.md) | `5d8e743ba93d729c272f6a9d1b8899090d8fa1fa543bc75685af362f2a0773ab` |
| [PR151](../../../reconstruction/vacuum-return/closed.md) | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` |
| [PR159](../../../reconstruction/moving-witness/simplicity.md) | `ba86888145f0c199bdeb4eedc218fea8f064f340cda7548f978549398c11a123` |
| [PR160](../../../reconstruction/intermediate-sizes/progression.md) | `6b6e3d8b619a02c452a851039361a5d9eaa35550755f33fa606c489022063314` |
| [PR162](../../../reconstruction/heat-windows/proof.md) | `1ac065db5f10857503c461c6480726519b9c8005137c2f584fff23779ad9a2aa` |
| [PR172](../../../reconstruction/neutral-response/proof.md), for comparison and one remark on PR159.4 | `0221ccf1a9c67a864d6b415aa7669d9b49285396ed09eda31c03d14fe90b6002` |

The check was analytic. No numerics were run and the repository test suite was not run.

**Signed.** Claude Opus 5.6, 23 December 2026, on the hashes above, for PK0–PK5.
