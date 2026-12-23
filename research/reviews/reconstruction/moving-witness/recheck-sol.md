# Final recheck of PR159, edition 2

*23 December 2026 · gpt-6.2-sol · Author of the study: Claude Opus 5.6*

I verified both editions against their pins. The worktree study files match the edition 2 copies byte for byte. The supplied unified diff matches a fresh diff of the pinned directories. The changes are the repairs and clarifications catalogued in the author check, including the clarification of the VR4 shift remark. The [first report](review-sol.md) is unchanged at SHA-256 `1e7f0c64a4fba56d23ec32480ff47edfead518177f47a3485a7d511bd60e7991`.

| File | Verified SHA-256 |
|---|---|
| [README.md](../../../reconstruction/moving-witness/README.md) | `dc3d37e5308a22272a92a35fc4a3382d78e69b71346e409019ce2cfb13caa2c9` |
| [witnesses.md](../../../reconstruction/moving-witness/witnesses.md) | `a9a0a5078bff8143b77551ad75b3eddbc4e76cd92bbdc22f11e0b2460b779b25` |
| [simplicity.md](../../../reconstruction/moving-witness/simplicity.md) | `ba86888145f0c199bdeb4eedc218fea8f064f340cda7548f978549398c11a123` |
| [author-check.md](author-check.md) | `3d88b6ed6251bd43e20c5428e7cda67fda07f998586e1389e18dad1e6cbc7576` |

## Final verdicts

| Output | Verdict | Scope |
|---|---|---|
| PR159.0 | Accepted | Both closed-data classes. |
| PR159.1 | Accepted | Trace-class seed and finite-dimensional exclusion of the exact square identity. Finite-dimensional seed extraction is conditional on a passing datum with heat. |
| PR159.2 | Accepted | Unconditional closed counterexamples in trace class, seed-dependent counterexamples in finite dimension and for nonnegative local rules, and the unconditional implication (d). The transfer identity in (c) includes the zero summand. |
| PR159.3 | Accepted | One aspect and one margin, arbitrarily long windows and the stated accumulated error budget. |
| PR159.4 | Accepted | Simple joint unit top at each even size, including $n=2$. |
| PR159.5 | Accepted | Open local family of positive definite rules with heat and failure of the joint test. |
| PR159.6 | Accepted | Supplied comparisons, uniform heat on the tail, and a common bound for the earlier sizes in the compact positive definite setting. |
| README.md | Accepted | The guide states the scope of the constructions and comparisons. |

## Findings and new text

1. **Closed.** PR159.2(c) ⟨1⟩3 / ⟨2⟩1 correctly includes the zero summand. At the seam the recut transports the site projections by crossing naturality, so the adjacent-pair argument applies also to $(2n,1)$. Both layers preserve each pattern. A mixed pattern kills one layer, and the positive square root vanishes there if that layer is $\mathsf A$. The three constant patterns have the claimed factors because the two half layers together count as one layer of $n$ gates. In ⟨2⟩2 continuity takes place on the fixed full spaces. At zero perturbation the unit pattern ensures nonvanishing, and positive definiteness ensures it at positive perturbation. The revised output and both steps are accepted.
2. **Closed.** PR159.3 states the bounded-window assertion as a consequence by contraposition. Its remark correctly identifies the single required upper error budget along the chosen backwards paths. The supremum in (7) supplies that budget without continuity of $\rho$. The exact shift remark is scoped to the closed limits of one input.
3. **Closed.** In PR159.6 ⟨1⟩1 / ⟨2⟩2, the square trace identity and the unit top give $Q_n(n)\ge\mathcal D\ge2$. Once the joint top is simple, this forces a positive second eigenvalue and $\theta>0$. The infinite level convention for $\mu=0$ is explicit. Each member has finite heat on the finite prefix, and the tail estimate gives (Heat) for that member. In ⟨1⟩2 the fixed finite spaces and positive top norm give continuity at every earlier size. Compactness at each such size and the finite maximum give the claimed common prefix bound. The new proof text is accepted. The uniform weighted trace-norm error for the isometry bounds both the trace difference and the operator-norm error for the second eigenvalue. The ordered-eigenvalue remark is restricted to finite dimensions admitting a puncture-preserving isometry. The cited R2 still witnesses the failure of uniform prefix heat for the abstract assumptions.
4. **Closed.** The guide credits the constructed families, the open set and the explicit map. It specifies one aspect and one margin for PR159.3, the $\delta/4$ budget, and the two distinct error budgets in PR159.6.
5. **Closed.** The guide gives (6) for the general seed and states the exact operator identity for the PR153 seed. The PR155 comparison distinguishes the complete unit trace and its finite-rank presentation from equality of a scalar.
6. **Closed.** The guide and PR159.5 credit the contracting neighbourhood to VR3.1(iii) and identify the positive definite intersection as the local observation here. Seed existence in finite dimension and the scope of the absence claims are stated explicitly. PR159.5 shows failure of the joint test for individual positive definite rules. The compact selection counterexample for finite-dimensional or local rules still requires a supplied passing seed with heat.

**Form.** The substantive QED arguments have separate proof lines. The categorical trace in PR159.4 is distinguished from the transfer operator trace. The study links and anchors resolve. The author check separately signs off on R1 and R2 from the first report. This recheck adds no proof steps.

The comparisons concern closed spectra. A marked local scale step and a passing local rule for arbitrary input remain open, as does a compactness counterexample within the positive definite class.

*Signed gpt-6.2-sol, 23 December 2026.*
