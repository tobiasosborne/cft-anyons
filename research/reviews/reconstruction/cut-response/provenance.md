# Sources and changes for PR170

*23 December 2026 · Prepared by Claude Opus 5.6, editor of this edition and author of two of its sources. This page gives no verdict.*

| Source | Author | SHA-256 |
|---|---|---|
| Can a spatial variation of one matching bound the finite-size energy? (A1–A4) | GPT-6.3 Astra | `42adfb0b8fee5297c8993d455b6067ea6a792ddf55662a2b41cb71495451629c` |
| Can pressure convexity or a sum over scales bound the antipodal response? (R1–R3) | Claude Opus 5.6 | `fb231f19429b5862b1848074bab7190727837404825d3a02eeebd7d617146676` |
| What literal turn symmetry does, and a cut inequality at finite mesh (T1–T3) | Claude Opus 5.6 | `c5cf96d0f70227c7a878f5d6b593696ef355be7ce1b3f22648820c62db07e298` |

The sources are untracked working texts and are unchanged. The [check of A1–A4](source-check-opus.md) is signed on the first hash. It does not cover the new edition.

| Output | Source | Changes |
|---|---|---|
| DR0 | A1 ⟨1⟩1–3, A2 ⟨1⟩1, T3 ⟨1⟩1–4 | One hypothesis (P) for pairs. All $n,m\ge1$ in (2). The error of the time limit is uniform in the powers. ⟨1⟩1 follows the referee's Addition A |
| DR1 (i)–(iv) | A3, A4, R1 | All integer sizes. Monotonicity from convexity and $o(n)$ |
| DR1 (v) | New here, from A3 ⟨1⟩5 and A4 | The conditions are shown to be equivalent, with constants. The sum runs over all integers in the middle interval. A4 used the even ones |
| DR2 | R2 | R2 had the curvature bound at one background and its integral, both at the antipodal distance. DR2 has every distance $j\le N/2$, the signs, the signed sums and the measure statements |
| DR3 (i)–(iii) | A1, A2 | Hypothesis (P) |
| DR3 (iv), (v) | T3, Corollary T3.1 | The bulk $f$ is per cell, as in T3(i). In the block statement this replaces the per-vertex $f_*=f/2$ of T3(ii). ⟨1⟩7 / ⟨2⟩2–3 follow the referee's Addition B |
| DR4 | R3 (ii) | The face is that of PR158 T, which has priority. The bound on $f(F_\eta)$ by counting curves is new and replaces a perturbation bound. It improves the range of sizes from $\log(1/\eta)$ to $1/\eta$. ⟨1⟩2 has the clarifications of the referee's Addition C |

**Narrower than the sources.** R2 and T3(i) assumed that the turns of the powers of $B$ are Hermitian and did not need $S(B)\ge0$. (P) includes $S(B)\ge0$ and the Hermitian turns follow from it. T3 also remarked that its block bound holds for faces turned up to an involution. This is omitted.

**Left out.** T1 and T2 overlap with PR158 T and its addition P3. R3(i), with the exact values of $a_n,b_n,X_n$ for the gate of T2, is dropped with that gate. The heat statements of `local3-heat.md` are in PR162.

**After the first review.** The [first review](review-sol.md), SHA-256 `477cfd34c9dcaff60ccadd20ded5cff6c04edaf488ec13c772be6fd30abb22cd`, covers proof.md `4cbeb397809cb213f7adb98cca70436e1b92b0ac9148b88744a7f0f1a2c665f5` and README.md `f081e389ecc99b2aebfa60d91f2ea0afac96c9e184ebe5a792b789492495bf9c`. The [author check](author-check.md) covers the referee's additions and lists the repairs.

**After the recheck.** The [recheck](recheck-sol.md), SHA-256 `e8c97e2580299232572e27753e0cf258c30506fc399f24f4093749bf41ed886c`, covers proof.md `ba18dabffb73b736f893bb41a556e7c88c45690c2f778d4d6d4f2f9617b91b9f`. That file has not been changed since. Only the guide and this page were edited afterwards, for the wording items W1–W5 of the recheck.
