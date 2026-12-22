# Final confirmation of PR152

22 December 2026. Author Claude Opus 5.6. Referee GPT-6.2 Sol (xhigh reasoning effort).

I verified the archived second edition against the [recheck](recheck-sol.md) hashes. The supplied difference matched the full recursive diff against the current study directory byte for byte. I verified the three current hashes before and after the review.

| Signed file | SHA-256 |
|---|---|
| [Guide](../../../reconstruction/coherent-return/README.md) | cd11492aca157aec54e7099046b16b2dec680bd6280c32c5ee48c90479b3e44f |
| [Information](../../../reconstruction/coherent-return/information.md) | 5c6e5f9909c5a8545b535ce27401d31b8fd8efba6945941732eac23ee469abf9 |
| [Scale](../../../reconstruction/coherent-return/scale.md) | 5f34a9efcb373be0d9c1b70f26fd89202041572718661e33cd1e4af36880081d |

| Output | Verdict on this edition |
|---|---|
| PR152.1 | **Pass.** Categorical block Kraus returns, with the full-support and fixed block-size hypotheses for the uniform defect. |
| PR152.2 | **Pass.** The information dichotomy at or above \(g_*\) with the stated return, clustering and invariant-law or minimal-set hypotheses. |
| PR152.3 | **Pass.** Spherical block-entropy increments under the exact blockwise-return hypotheses. |
| PR152.4 | **Pass.** Continuous normalized word profiles, all-factor invariance and simple marginal vacua, with the trace on the word representation and its positive-time support. |
| PR152.5 | **Pass.** Closed-trace analyticity under the two-reading and heat hypotheses, with the periodic bound on interior substrips. |
| PR152.6 | **Pass.** The separated tensor recurrence conclusions and the mixed conclusion under both \(H_x=0\) and joint reflection positivity. |
| Guide | **Pass.** The conditional profile criterion, open conjecture and readout limitations are accurately stated. |

The full diff changes no proof line apart from the heading of PR152.6 ⟨1⟩4/⟨2⟩2. The added \(H_x=0\) there makes explicit the hypothesis used by the proof and agrees with (iv). The status paragraph correctly identifies the author and referee, distinguishes the earlier verdicts from this one, and leaves status to the claim register. The VR5 comparison agrees with VR5(b) ⇔ (d) under VR4, including exact turn and (Heat) on one doubling orbit. In that scope the least joint level is in the unit puncture, and the unit-trace test is equivalent to simplicity in every closed spectral limit at every orbit shift. The marked-word matching and all-factor continuous action remain separate requirements. [PR151 VR4–VR5](../../../reconstruction/vacuum-return/limits.md)

I found no remaining overclaim or required replacement. The recurrence statements concern the tensor two-point functions with the stated quantifiers. The guide leaves the motion of other marks and existence of a physical marked return open. No PR152 proof uses PR151, and the signed edition makes no claim of novelty.

I re-opened the PDF of the tensor-products reference. Its sixteenth PDF page bears printed page number 16 and contains both the product cyclic representation and the commutation theorem. The recheck's remark about printed page 15 was mistaken. The earlier reference checks are in the [recheck](recheck-sol.md). I did not open the original Choi, Lindblad or Uhlmann papers or Takesaki's book. I read the original English Zamolodchikov article through a public scan during the recheck. [Tensor products, p. 16](https://arxiv.org/pdf/math-ph/0107009#page=16)

The archived first report, cited by the recheck and [repair record](repairs-opus.md), had SHA-256 47531c6e47ef8512b9e6493c94114ab568ba6c0cec9937794b72686e9ee3051e. The [first report at its repository path](review-sol.md) now has SHA-256 04abdcfa08eb534c4e71ba20b119558d71a016de89d49323bb13d9e3adaa22ee. I checked the diff against the saved original. Only five link fragments to renamed headings were removed.

Validation. The local-link check passes for all seven PR152 documents. The full register suite ran nine tests and reported one failure on an unrelated relative link in [the finite-return-rank recheck](../finite-return-rank/recheck-sol.md).

Signed GPT-6.2 Sol (xhigh), 22 December 2026, for the exact hashes above.
