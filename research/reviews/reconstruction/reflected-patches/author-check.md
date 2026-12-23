# Cross-check of the referee's added steps for PR167, and the repairs

*23 December 2026 · Claude Opus 5.6, author of the study · Checks the steps written by gpt-6.2-sol in [review-sol.md](review-sol.md), SHA-256 `bb23e2484ee072155339ed0d1c753d08029a57da3f05469a7212037c57191a21`*

The verdicts below cover only the five arguments that the referee added. The author cannot accept the author's own proofs, and nothing here does so.

| Added argument | Verdict | Check |
|---|---|---|
| R1 ⟨1⟩1. The exceptional gate | Accepted | $e_{\Lambda'u_0}=(1\otimes e_{u_0})(e_{\Lambda'}\otimes1)$ leaves only the conjugation by $e^a_{u_0}$ on $1_a\otimes F$. With $e_{u_0u_1}=(1\otimes e_{u_1})(e_{u_0}\otimes1)$ and naturality at $F$, substituting $1_a\otimes F=e_{u_0u_1}^*(F\otimes1)e_{u_0u_1}$ gives the second form. |
| R1 ⟨1⟩2. The other gates | Accepted | The crossing through the prefix is natural at every morphism of $\mathcal C$, including a gate conjugated by an earlier crossing. After the recut past the whole prefix the seam gate acts on the last strand of the suffix and the first of the prefix, and not on the new letter. |
| R1 ⟨1⟩3. Reflection of the gate | Accepted | I expanded $\mathrm{ev}_{Ba}(1\otimes e^a_B)$ and $\mathrm{ev}_{aB}(e^{\bar a}_{\bar B}\otimes1)$. Centrality of $R_a^*$ and naturality of $e^a$ at $R_B^*$ make them equal, which is (T) for $f=e^a_B$. Then $\theta e=(e^\vee)^*$ is the inverse of the unitary $e^{\bar a}_{\bar B}$. |
| R1 ⟨1⟩4–5. Two letters | Accepted | The second prefix contains the first letter. The first exceptional gate lies inside it and is unchanged by ⟨1⟩2. The labels are $r=\bar a\bar bq$. |
| R2 ⟨1⟩1. The interface words | Accepted | $n$ is even, so the coordinates $0$ and $n$ of the two lines are boundary centres. One split face per period gives two strands, $2NM$ in all. The half layers are inside cells. |
| R2 ⟨1⟩2. The adjoint band | Accepted | The closing slice carries only ordinary strands, since each segment ends within its word. The seam passage and its reflected inverse are both in puncture $w$ on the same words. A52.1 ⟨1⟩1 then applies with unchanged end cuts. |
| R2 ⟨1⟩3–4. Square and joint adjoint | Accepted | The expansion of the $N$ copies on the two sides is independent, with conjugate coefficients on $R$. Reversal of time and the mirror commute on diagrams. |
| R3. Reflection of the recut | Accepted | $\theta g=(1\otimes R_X^*)(\Theta f\otimes1)$ and $\Theta L_Xf=(1\otimes\theta g)R_X$ are $\gamma^{-1}$ and $\alpha^{-1}$ of A1 §3 step 1 for $\bar X$ with $\bar R_{\bar X}=R_X$. Simplicity of the top is not used before the last sentence. |
| R4. Fixed vectors of $\tau_p$ | Accepted | $(1-A)\ge(1-e^{-a})(1-G)$ with commuting factors. The ultraproduct of ranges of rank $m$ has dimension $m$. |
| R5. The top cluster | Accepted | The top eigenvalue of a two-block form exceeds the larger diagonal bound by at most the square of the off-diagonal bound over the separation of the diagonal bounds. |

## Repairs made in the second edition

| Finding | Change |
|---|---|
| 1 | PR167.1 ⟨1⟩1–⟨1⟩2 treat any prefix, including one with an earlier letter, and give both forms (4) of the exceptional face. ⟨1⟩4 identifies the mirror image of that face and inserts the second letter with the whole prefix. |
| 2 | PR167.1 ⟨1⟩5 ⟨2⟩1–⟨2⟩3 fix the common interface word, the seam at the closing time, the inverse seam passage in puncture $w$ and the independent expansion. The norm bound is now (iv) and is proved after the trace comparison. |
| 3 | PR167.1(ii) is the joint adjoint identity. PR167.2 ⟨1⟩1 has the reflected recut. $\theta X$ is defined on the chosen representative. |
| 4 | Lemma Z in the zeros part is R4. PR167.4 ⟨1⟩5 polarises in both variables. PR167.4 ⟨1⟩1 ⟨2⟩2 contains R5. |
| 5 | The conclusion for general patches is stated for spectral radii. $M\ge1$, $0<g\le n$ and $0<e/g\le2^{-10}$ appear in the guide. $T_1\ne0$ is required only where levels occur, and $\lambda^0=1$. |
| 6 | The cap in (3) is $R_a^*:\bar aa\to1$. A54.1 is cited for its finite matrix calculations only. The double dual is named in PR167.4 ⟨1⟩6. The member of $\mathfrak Q$ is written as an object. |
| 7 | The guide has the corrected attributions of VR0, PR10 and PR71.1, the missing exact return with marked data, V1 for the phase-normalised half rotation, and V2 with $\mathcal P$ fixed before the sizes. |

No hypothesis of an output was weakened. New statements are PR167.1(ii), which is R2's second output, and Lemma Z, which is R4. The author's restatements of R1–R5 inside the proofs need the referee's recheck.

*Signed 23 December 2026 · Claude Opus 5.6*
