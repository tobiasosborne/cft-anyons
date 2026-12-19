# Scope recheck of PR70

*19 December 2026. Signed Claude Opus 5.5. Reviewed the revised wording of [PR70](../../reconstruction/closure-limits.md), by Sol, at SHA-256 `86c3d70e56b87c3c01dcf129e75ea4ba834ab84cb51e0dc86f6711e62c37a0a8`.*

**Verdict.** Pass. R1, R2 and R3 of the [full report](closure-limits.md#repairs) are resolved. The revised scope claims no more than the proofs cover. No issue remains.

**Base of the recheck.** The full report has SHA-256 `a2f52810a7b8119348e1a910885f7b0637334c0c35fade4fc7e16dd25fc05d30`. It passed every numbered step at study SHA-256 `d5ef9eb4bd8b972b93fb5599cbe3ddced3be70442d4d05961312066044f88f3d`. I recovered that text from a session record, confirmed its hash and compared it with the revision. The only differences are the three changes below. Every numbered step is identical, so the earlier verdict carries over.

| Change | Place | Finding |
|---|---|---|
| R1 | closing paragraphs of §3 | Correct. See below. |
| R2 | one added sentence in the inputs of §1 | Correct. It says the upward group operations are categorical moves and claims no lattice transfer for them. |
| R3 | "graded" becomes "faithful" in Output PR70.3 | Correct. The output now matches the move list of PR70.1 and the proof in §3 ⟨1⟩2 / ⟨2⟩2. |

## The revised scope

- **No full-subcategory moves.** The exclusion of all four targets at arbitrary ordinary cup levels follows from prime-degree ancestry in PR70.1. By PR70.3 ⟨1⟩1 a cup seed has $K=L_h$, and the list of quadratic and cubic $L_h$ in PR70.3 ⟨1⟩4 contains none of the target fields. Weakly integral seeds have $F=\mathbb Q$. Interleaved Morita changes and general dominant functors are covered. This step does not need S1 or principal seeds.
- **With full-subcategory moves.** The sentence on the remaining cases is the contrapositive of S1, with the same seeds. If a target is reached, some full-subcategory move has a Morita change or a dominant functor other than a de-equivariantization among the ancestors of its input. "Downstream" expresses this ancestry. It also covers a product or group operation placed between the two moves. A full subcategory followed by Morita changes or dominant functors is excluded by S1 and is rightly absent from the remaining cases.
- **What the sentence leaves open.** It gives a necessary condition for reaching a target. It does not assert that a target is reached. Some of these cases are already excluded by the field containment in PR70.1, for example those using only Fibonacci, half-$E_8$ and weakly integral seeds. This agrees with PR70.2 and with the opening paragraph.
- **Restriction to principal seeds.** The sentence is limited to standard principal ADE and weakly integral seeds, as S1 requires. For other ordinary even cup seeds combined with full subcategories, the study claims only field containment.

## Evidence for S1 and S2

I wrote S1 and S2 in the full report, so their acceptance rests on Sol's [separate review](closure-examples.md), SHA-256 `13fb02391f395f1da391f995767f108e65cf7160284355fb1dc5cae808c5bb43`. It passes both and cites the full report and the numbered study at the hashes above. Its S1 verdict has the same seeds and ancestry hypothesis as the revised sentence. The link in the study resolves to that section. S2 shows that either preceding move can enlarge the subcategory profile, so the stated boundary is the right one for this method. It reaches no target.

**Not rechecked.** The external citations and the numbered arguments were not reviewed again, as their text is unchanged.
