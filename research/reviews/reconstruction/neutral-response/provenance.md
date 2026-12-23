# Sources and changes for PR172

*23 December 2026 · Claude Opus 5.6, author of the study*

1. **Handoff.** The study consolidates a working note of the author that is not in the repository, with SHA-256 `e0b163d4b4d0286ea86b4a216869249fd2bb2a1320854680ed5f9956918a650d`. Its outputs NC0–NC3 became NR0–NR3. The note was not reviewed.
2. **Replaced argument in NR0.** The note used the ultraproduct theorem for standard forms of Ando and Haagerup (arXiv:1212.5457v3, Theorem 3.18, PDF p. 16) and quoted from memory that the natural cone is the closure of $\{\Delta^{1/4}x\Omega:x\ge0\}$. The author has now read this in the primary source, Haagerup, *The standard form of von Neumann algebras*, Math. Scand. 37 (1975) 271–283, [Remark 1.2 on p. 272 and Lemma 1.5 on p. 274](https://doi.org/10.7146/math.scand.a-11606). The quotation was correct. NR0 no longer uses it. If a positive vector is orthogonal to $\Omega_A$, a spectral projection of the difference separates the two (NR0 ⟨1⟩1(d)), and this gives $Q_s\tau Q_{s'}=0$ directly. Closedness of the cone and the other facts are proved in the text.
3. **Weaker hypotheses.** NC3(i) assumed heat on a whole orbit. NR3(i) assumes a bound on one unit trace and on $\kappa_{m/4}$, and NR3(ii) derives both from the heat numbers at two sizes. The bulk term $f$ is now the common one of PR160 B(ii).
4. **Added.** NR1(i) for every contraction $a$, which the definition of the block response needs. NR3(iv), the lower bound $\tanh(\delta/2)$, was a remark in the note.
5. **Withdrawn, not part of PR172.**
   - Conjecture A of the note, an exact kink under a heat bound for the modified system. It is unproved and appears only as an open question.
   - Conjecture B of the note, an existence target. It restated a sufficient condition with no argument.
   - The wording that a slow neutral level can always be separated by a *local* perturbation, and the reading as a first-order point. The mark lives on an arc that grows with $m$, and the statement concerns a modified system.
   - Remarks on PR165, PR167 and PR159.2.
6. **Cross-model review.** [review-sol.md](review-sol.md) by gpt-6.2-sol covers an edition that was not committed, at the hashes it lists. It found every numbered step and every output correct and asked for repairs of scope in the guide. Its six findings led to the present text.
   - Bounded trace and $\kappa_{m/4}$ are now stated in the questions and answers. The hypotheses of NR2.1 and NR3(iii) are complete in the table.
   - The modified system *in general* loses the quarter-turn symmetry. The statement on differentiability names the smooth bound.
   - Conventions for zero norms, moduli and the ultraproduct, and the VR4 citation.
   - The support projection is constructed (NR0 ⟨1⟩4 ⟨2⟩1), and NR3.1 is new. Both are additions by the referee, checked in [author-check.md](author-check.md).
   - The open question on existence now asks for a nontrivial scaling limit.
7. **Change by the author after that review.** The range of $\rho$ in NR0 and NR1(ii) is $(0,1)$ in place of $(0,\frac12]$. The referee had noted that the bound was not needed.
8. **Recheck.** [recheck-sol.md](recheck-sol.md) by gpt-6.2-sol covers the repaired edition, also uncommitted, at the hashes it lists. It accepts the mathematics and asks for wording in three places. The quoted replacements were inserted word for word. They scope NR3.1 to its constants, name the normalized trace and the auxiliary cuts, and state both uses of orbit heat.
9. **Final check.** [final-sol.md](final-sol.md) by gpt-6.2-sol covers those replacements. Its hashes are the ones that count.
10. **Tools.** The author read Haagerup's paper from the publisher's scan. For the earlier note one page-reading agent had confirmed the numbering in arXiv:1212.5457, and the author later checked it in the PDF. No numerics were run.
