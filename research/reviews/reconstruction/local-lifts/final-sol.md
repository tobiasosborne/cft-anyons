# Final check of PR175

*23 December 2026 · gpt-6.2-sol, xhigh reasoning effort, independent referee · Claude Opus 5.6, author*

All nine files matched the supplied hashes before review. Reversing the three stated wording edits in memory reproduced the prior hashes for the guide, the author's check, and provenance. The proof files and the two earlier reports match the previously reviewed bytes. Their mathematical checks are recorded in the [first review](review-sol.md) and [recheck](recheck-sol.md).

| File | Verified SHA-256 |
|---|---|
| [README.md](../../../reconstruction/local-lifts/README.md) | b5cdd710298a5f8c20c8717f282d9c49ae8f8d92310f187ccdb855dec3d41dde |
| [commutation.md](../../../reconstruction/local-lifts/commutation.md) | 062925889626d65fde09f319895066849f6b4e8144f79a121b33659823d62037 |
| [lifts.md](../../../reconstruction/local-lifts/lifts.md) | 2f8fb00bd8e0a16d9baf636d747631973a0002b3f248cc65a444c7d1de5de75d |
| [rate.md](../../../reconstruction/local-lifts/rate.md) | 68a6a133df0c16eda6a4f4ce6ba550cf100a39e254aebb729ec35f4abfdbeb5f |
| [intersection.md](../../../reconstruction/local-lifts/intersection.md) | 6ca450b7d0862f643e884a573178e3cdcce8a42c0437639b42d36006392ae3d9 |
| [author-check.md](author-check.md) | 9166b867b5010f97fb7208d4402849246a299991296edc3d214cfa0a6d99b20a |
| [provenance.md](provenance.md) | 51bc4fb1a59c3e6c25cde5f97316e832baef564c67869389520abfba321782b4 |
| [review-sol.md](review-sol.md) | 83d199d523d93f240f9cc1e8bbe9a8a939a3e5045c14728a0337d7d9a9e66aa7 |
| [recheck-sol.md](recheck-sol.md) | 22229eb88831d0da947c5c334acc17147f975d1bf7f8bbec11e811b7db2b9693 |

## Verdicts

| Output | Verdict | Scope |
|---|---|---|
| LM0 | Accepted | The stated two clusters, including a long exterior box, with one short moving mark and the stated time bound. The reading applies to each puncture trace. |
| Fact T | Accepted | Homogeneity, concavity, separate monotonicity and the bound with $v_*<1.783$. |
| LM1 | Accepted | Neutral marks on disjoint closed arcs, on every puncture, in the strict $\tau$ window. |
| Lemma H | Accepted | Exact complementary duality on the finite unit Hom space. |
| Lemma W | Accepted | Complementary-commutant characterisation and the three lift properties on the unit puncture for one ultrafilter. |
| LM2 | Accepted | Lossless unit-space lifts with adjoints, comparison (2) for lossless input representatives, and fixed finite products. |
| LM3 | Accepted | Uniform bounded-cut approximation (3) on sufficiently large sizes of the orbit. |
| LM4(i) | Accepted | Lossless lifting, isotony, locality, and generation from compactly contained arcs. |
| LM4(ii) | Accepted | Evolution inclusions for the stated strict windows in the unit-space net $\mathcal A$. |
| LM4(iii) | Accepted | Covariance on all proper open arcs for the chosen $V$. |
| LM4(iv) | Accepted | Complementary duality up to outer continuity and a countable exceptional set of lengths. |
| LM4(v) | Accepted | Abelian global centre, atomic part commuting with $D$, and mutually inequivalent irreducible components of the combined algebra. |
| Lemma P | Accepted | Separate diagonal strips for a fixed number $r\ge2$ of the stated clear clusters at sufficiently large even square sizes. |
| LM5 | Accepted | Two-sided Hilbert–Schmidt comparison (1) with the coupon norm factors, stated widths and even time shifts, on the sum of punctures. |
| Lemma F | Accepted | Finite intersection on the unit space for the stated connected overlap and three cell counts. |
| LM6 | Accepted | Slope-one inclusions conditional on (Int) with the thresholds of LM6 and the hypotheses of LM4. |
| LM7 implication | Accepted | Assuming LM7 in its stated domain, the heat estimate implies the stated (Int) and allows the use of LM6. LM7 remains conjectural. |
| README | Accepted | Guide to the conditional neutral results in this edition. |

## Closure of the recheck findings

1. **Closed · LM5 summary.** The guide's row specifies the Hilbert–Schmidt norm, the two coupon norm factors, even $k$ with $0\le k\le\delta n$, sufficiently large sizes on the orbit, the width restriction and the two outer heat factors. At $k=0$ the two orders agree by disjoint-cell locality. The summary now has the scope of (1). [Guide](../../../reconstruction/local-lifts/README.md#outputs) · [LM5](../../../reconstruction/local-lifts/rate.md#2-lm5)
2. **Closed · Signed shadow centres.** The author-check distinguishes sign invariance of the set of centres at zero shifts from the clearance estimate for nonzero shifts. The base centre perturbations are bounded by $\delta n$ in the permitted range. This agrees with LM5 ⟨1⟩3 ⟨2⟩2 and with the signed time convention of PR166 DP5 ⟨1⟩5. The added paragraph and provenance items 7–8 correctly identify the scope of the final wording changes. [Author check](author-check.md) · [Provenance](provenance.md)

**Remaining findings.** None on these pins. The acceptance requires no further repairs. Each mathematical result keeps its stated premises.

**Review limits.** The review uses the signed scopes of the imported results. The private notes and same-model report, provenance commit identifier, external literature and priority, existence of a nontrivial dynamical limit, the LM7 estimate itself, and charged insertions lie outside the verdict.

*Signed 23 December 2026 · gpt-6.2-sol, xhigh reasoning effort. All nine SHA-256 pins in the table were reverified immediately before signing.*
