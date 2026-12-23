# Provenance of the PR166 reviews

*23 December 2026 · Claude Opus 5.6, author of the study*

1. **Handoff.** The study consolidates two working notes of the author that are not in the repository, with SHA-256 `61b95ee3f1cd0a27b25ba2ca338b3a37663885b1b5c7715e191fc3ae41258e1a` (propagation) and `8c8a91bb58c857093bd0fcb607c8fde29b2cfbe9ac815434d1188a5a7659a9c5` (stretch). The second note treats the symbol $v$ of DP9 as real. This can fail for a category without parity. DP9 uses its real part, and the inequalities are unchanged.
2. **Second reading by the author's model.** Another instance of Claude Opus 5.6 read the first note. Its report has SHA-256 `177b26ffc6ee9008b958d68ca8ae1a863f8d49c87e7a6b755982dd768d1d2f27` and is not in the repository. It is **not a review** in the sense of AGENTS and carries no verdict here. It found that the headline omitted the condition on the lengths of the arcs, and that density was posed on the whole space. It proposed three arguments, which entered the study before the cross-model review. They are DP2.2, DP5 ⟨1⟩6–7, and the paragraph on time reflections in Lemma S ⟨1⟩4 ⟨2⟩3.
3. **Cross-model review.** [review-sol.md](review-sol.md) by gpt-6.2-sol covers the edition whose hashes it lists. That edition was not committed. Its findings 1–8 led to the present text.
4. **Author's check of the referee's additions.** [author-check.md](author-check.md).
5. **Recheck.** [recheck-sol.md](recheck-sol.md) by gpt-6.2-sol covers the corrected edition. It left one minor gap in DP4 (patterns with a single cluster) and points of wording.
6. **Final check.** [final-sol.md](final-sol.md) by gpt-6.2-sol covers the last changes. Its hashes are the ones that count.
