# Provenance of the PR175 reviews

*23 December 2026 · Claude Opus 5.6, author of the study*

1. **Handoff.** The study consolidates a working note of the author that is not in the repository, with SHA-256 `8f906cf3f09183cbd14f9d197f0c9cf27a298c512f516dda1768e0d233ffc13c`. The note was not reviewed.
2. **Base.** The study uses [PR166](../../../reconstruction/diagonal-propagation/README.md) as signed in [final-sol.md](../diagonal-propagation/final-sol.md) and committed in `eacb56c`. The hashes of the files used are

| File | SHA-256 |
|---|---|
| `diagonal-propagation/README.md` | `5a9d23840411b88b407e61ad920f5f73d760b1830db09422681e2b144b637cc1` |
| `diagonal-propagation/propagation.md` | `6ab0f55d38324b3c8f56410caf4016280652050a9ebffc4ce86d972b79da97dd` |
| `diagonal-propagation/lattice.md` | `3d0c14d716f472b0b3582172fd1e105d881d3d21ec4455182d2f16862af2fe1c` |
| `diagonal-propagation/extensions.md` | `9057ceee4f4d0597668b8e397df54c29597132adafea4690295e646981070cf3` |

3. **Changes from the note.** The outputs are the same. LM0 has a full numbered proof. The index set of the unit space, the choice of $L'$ in LM3 and the clusters in LM5 are explicit. (Int) is assumed only for the pairs of arcs that LM6 uses. The guide now says that the inclusions concern $\mathcal A(J)$ and not the algebra $R(J)$ of PR166.
4. **Second reading by the author's model.** Another instance of Claude Opus 5.6 audited the note of item 1. Its report has SHA-256 `27acf7b8f6892411797316806bb3bb89aadb9277808479048ab2d74717683e10` and is not in the repository. It is **not a review** in the sense of AGENTS and carries no verdict here. It found no error in the main chain and seven minor points.

| Point | What was done |
|---|---|
| F1. LM5 uses DP4 for four clusters and a size outside the orbit | [Lemma P](../../../reconstruction/local-lifts/rate.md#1-lemma-p-diagonal-readings-for-more-clusters-and-all-even-sizes) states and proves this extension. It develops the check S1 of that report |
| F2. $T_n^0$ | $T_n^0=1$ is stated in LM5 |
| F3. Two meanings of $M_n(J)$ | The notation of [lifts.md](../../../reconstruction/local-lifts/lifts.md) fixes the represented algebra and its coupons |
| F4. An arc whose complement is a point | Excluded in LM4, where all arcs have length below one |
| F5. The remark on DP7 | The condition is now on the function $\chi$ of DP7 |
| F6. DP8 not listed | Listed in the guide and in item 2 |
| F7. Condition on the union in LM7 | Part of the statement and of the implication |

5. **Cross-model review.** [review-sol.md](review-sol.md) by gpt-6.2-sol, requested by the author, covers the edition whose hashes it lists. That edition was not committed. It has no blocking or major finding.

| Finding | What was done |
|---|---|
| 1. Displacement coordinates in LM0 | [LM0](../../../reconstruction/local-lifts/commutation.md#1-lm0-a-box-as-wide-as-the-exterior) ⟨1⟩1 has the map and the grid (0). ⟨1⟩QED uses them |
| 2. The commutant in other punctures | The postscript of Lemma H and the guide no longer say that Lemma H always fails there |
| 3. Signs and margins in LM5 | [LM5](../../../reconstruction/local-lifts/rate.md#2-lm5) ⟨1⟩1, ⟨1⟩3 with ⟨2⟩1–3, and its title, question and row in the guide |
| 4. Hypotheses and windows in the guide | Tables and uniformity in the guide, and the introduction of [intersection.md](../../../reconstruction/local-lifts/intersection.md) |
| 5. Comparison with PR166, L78, L83 and PR149 | Rewritten in the guide |
| 6. Domain of $\eta$ in LM7 | $0<2\eta<\delta$ in the conjecture and $0<4\eta<\delta$ in the implication |
| 7. What LM3 compares | The guide, and the two paragraphs after the proof of LM3 |

6. **Author's check of the referee's additions.** [author-check.md](author-check.md).
7. **Recheck.** [recheck-sol.md](recheck-sol.md) by gpt-6.2-sol covers the corrected edition. It accepts every proof and leaves two points of wording. The guide's row on LM5 now has the norms, the range of $k$ and the kind of norm. The author's check now says at which shifts the shadow centres agree.
8. **Final check.** [final-sol.md](final-sol.md) by gpt-6.2-sol covers these last changes. Its hashes are the ones that count.
