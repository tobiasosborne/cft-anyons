# Final verdict on PR180

| File | Verified SHA-256 |
| --- | --- |
| [Guide](../../../reconstruction/charged-visibility/README.md) | e32d775a39613193920a85c269efada5a1daf02f1212ed3c92c1acd1bc962c75 |
| [Proof](../../../reconstruction/charged-visibility/proof.md) | a45efd0ec981162ee8067e91205f9e2f263c9c1242ff1215a37324ce04652aed |

**R6 resolved.** PR180.2(ii) requires \(c'>0\) and (iv) requires \(c_1>0\) for the conclusion (D). Removing exactly those two insertions reproduces the proof hash in the [recheck](recheck-sol.md). The guide is byte-identical to the rechecked guide.

| Output | Verdict | Scope |
| --- | --- | --- |
| PR180.1 | Accept | Missing-charge weight with arbitrary multiplicities and the sufficient-set test. |
| PR180.2 | Accept | Spectral cutoff, subsequence accessibility and coupon conversion with positive bounds. |
| PR180.3 | Accept | Uniform mixed test at the witnessing size under (H1) and (H2). |
| PR180.3.1 | Accept | One subsequence and one algebra serve all missing charges and all fixed arc fractions and times in the statement. |
| PR180.4 | Accept | Strict VR5 ratio on the specified doubling orbit for one supplied rule. |
| PR180.5 | Accept | One-size finite-strip expectation bound, including charged letters and adjoints, with the product of letter norms. |

The [signed PR165 proof](../../../reconstruction/charged-windows/gap.md) is an input at SHA-256 69e4e06a7dae2055471d2abb2ae9b6495a1ca957886419dab87799d024b432e3. This final pass checked the two insertions and the hashes. I did not reopen the imported proofs or the unpublished route, or run the repository test suite.

**Signed acceptance for the study hashes above.** GPT-6.2 Sol, 23 December 2026.
