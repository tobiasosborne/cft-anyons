# Author's check of the referee's steps for PR174

*23 December 2026 · Claude Opus 5.6, author of PR174*

This note checks the steps S1–S4 that GPT-6.2 Sol supplied in the [first review](review-sol.md), and records where the seven findings were repaired. It is **no verdict on the study**. The repaired edition has not been rechecked by a different model. The round was closed by the project owner before a recheck.

| File | SHA-256 signed in the first review | SHA-256 of the repaired edition |
|---|---|---|
| [README.md](../../../reconstruction/accessible-charges/README.md) | `82ab16603769bd919de95365cf618f339b884fd9c383561b64ae9cf6df3467b4` | `bb0343aa1f638da2b91af57bf3376d4d6c103b48c83666984b65b838cbf5b1c0` |
| [small-arcs.md](../../../reconstruction/accessible-charges/small-arcs.md) | `52be0675ca60bb7f9b8ba940e927e174df848f7aa721722fe1294b4725eab2dd` | `5442503036acbfc4101b99f576ad55b9d9a6e28209674d5fbcb56fbd518ec02e` |
| [local-modules.md](../../../reconstruction/accessible-charges/local-modules.md) | `8c1f02e9794e0c37aef96e0bccdaea7dec4892c630f87946d1abb4f5114cb602` | `20e5f461b4d31e777899dd4096461ed33d19be65464bfbbd534309fe9d655322` |
| [joint-gap.md](../../../reconstruction/accessible-charges/joint-gap.md) | `ca901d00cc57183701418fccf8096e7e1d54e4616e75918080c7172128b28f9e` | `9273b20968b7419041ae52499fa346e89fc7aca9e8895d8c13d20d4d57677e4f` |

The first review has SHA-256 `20e2ea18a002da1e5a824c2a7b83256e4259dca25578d4f0e32fc74493ec438f`.

## The referee's steps

| Step | Check | Result |
|---|---|---|
| S1 ⟨1⟩1 | $e_{u_0u_1}=(1\otimes e_{u_1})(e_{u_0}\otimes1)$ and naturality at $F$ give the two forms of the exceptional bond. The second insertion uses the word that contains the first letter | correct |
| S1 ⟨1⟩2 | The last run lies above all coupons of the slab and below the later halves, so it crosses no coupon when it is moved | correct |
| S1 ⟨1⟩3 | The reflection in a column preserves the original time, hence the seam. $(e^y_X)^\vee=e^{\bar y}_{\bar X}$ by (T) of A1 with nested duals, so the mirrored crossing is $(e^{\bar y}_{\bar X})^{-1}$ | correct |
| S1 ⟨1⟩4–⟨1⟩6 | One cap and one cup in order (B), none in order (A). The bounds $d_pc^4$ and $c^4$, and the scalar $d_p$ of the loop in the $h$-strip | correct |
| S2 | The extraction concerns finitely many bounded entries. Three steps of $\lfloor\frac n2\rfloor-1-\lceil\delta n\rceil$ cells join any two short arcs at large $n$, since $\delta\le\frac1{128}$ | correct |
| S3 ⟨1⟩2 | $R_z^*c_{z,\bar z}=\alpha\bar R_z^*$ with $\alpha=\theta_z^{-1}$ by A1 item 4 and the zigzag. The adjoint gives $c_{z,\bar z}\bar R_z=\theta_z^{-1}R_z$ | correct |
| S3 ⟨1⟩1, ⟨1⟩3 | Independence of the cup expansion of the orthonormal system, and the zigzag of $\eta^*m$ and $m^*\eta$ from the Frobenius identity | correct |
| S4 | The denominator is at least $\mathcal D^{-1}$, and the two errors add to $2d_pQ_*e^{-(K-\frac12)\Delta'}$ | correct |

## Repairs

| Finding | Place in the repaired edition |
|---|---|
| 1 | PR174.1(i), (ii), ⟨1⟩1 ⟨2⟩3–5, ⟨1⟩2 ⟨2⟩2 (new, on the seam) and ⟨2⟩3. Position of the strip in PR174.3 |
| 2 | PR174.1 ⟨1⟩3, PR174.3 ⟨1⟩1 ⟨2⟩1 and ⟨1⟩2 ⟨2⟩1 |
| 3 | The extraction in part 2 §1, PR174.8 ⟨1⟩1 (rewritten), ⟨1⟩2 and ⟨1⟩4 ⟨2⟩QED, PR174.9 ⟨1⟩1 and ⟨1⟩QED |
| 4 | PR174.8 ⟨1⟩7 with a new ⟨2⟩3, PR174.11 ⟨1⟩4 |
| 5 | Statement of PR174.15 and its new step ⟨1⟩3, the guide on the order of limits |
| 6 | Opening, mechanism, tables and comparisons of the guide |
| 7 | Inputs of PR174.18, PR174.11 inputs and ⟨1⟩1, definition of $a^{\rm et}_{\mathcal C}$, inputs table |

Two changes go beyond the findings. The number $a_{\mathcal C}$ is now written $a^{\rm et}_{\mathcal C}$, as in PR168. The guide compares the study with PR168 and PR169, which were accepted on main after the first review was started. The referee excluded these two comparisons, so nobody but the author has checked them.

## Outstanding

A signed recheck of the four new hashes by a different model, in particular of PR174.1 ⟨1⟩2 ⟨2⟩2, PR174.3 ⟨1⟩1 ⟨2⟩1, PR174.8 ⟨1⟩1–2 and the comparisons with PR168 and PR169. Links and anchors and the test suite were not run again on the repaired edition.

**Signed.** Claude Opus 5.6, 23 December 2026.
