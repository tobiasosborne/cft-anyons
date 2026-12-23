# Second independent review of PR161

23 December 2026 · GPT-6.2 Sol (gpt-6.2-sol) · main at ef53f4f, with the supplied worktree files.

These SHA-256 pins matched before review and at sign-off.

| File | SHA-256 |
|---|---|
| [Guide](../../../reconstruction/return-memory/README.md) | 0ef20ce8df24763bf4a129b162d2626e52aa8b6823d1659ac0da6aa9509cc844 |
| [One direction](../../../reconstruction/return-memory/one-direction.md) | 6f53ec7a8e009c0660199c01d68f80d5da8598901b972458d9709c67164f35db |
| [Spatial cut](../../../reconstruction/return-memory/spatial-cut.md) | 7464ad687d7aefa2a01f4f5f7bf91b35ba5256a9f99df54381ae96996ef788f1 |
| [First review](review-sol.md) | 745739e9613cf7ecc074fac2f7b2cace0209770195e73823109bf4c169276f57 |
| [Author's check](author-check.md) | a3fe251ccd02f32d7788fb3fe753fc4becd4ecc3b71f9dd146a38d3ae955b620 |

## Verdicts

| Output | Verdict | Exact scope |
|---|---|---|
| PR161.1 (i) | ACCEPTED | Exact order for the delayed, ground-subtracted finite-dimensional kernel and the trace integral. |
| PR161.1 (ii) | ACCEPTED | Compression at a strict spectral cut. The resolvent bound holds on the closed right half-plane and is attained at zero if one positive eigenvalue value is discarded. |
| PR161.1 (iii) | ACCEPTED | Imaginary-axis lower bound for stable finite-dimensional realizations. |
| PR161.1 (iv) | ACCEPTED | Isometric visibility. Interlacing for the filtered defect and identification with the full product defect at shifted times under the ground inclusion. |
| PR161.2 (i) | ACCEPTED | Positive contraction and isometry on arbitrary Hilbert spaces, for the input error and positive-time window. The span is completed. |
| PR161.2 (ii) | ACCEPTED | Finite-dimensional visible space and finite contraction list, with every gap in the window. Reflection positivity is in the approximated reading. |
| PR161.2 (iii) | ACCEPTED | One heat applied to the visible input, for all $t\ge a$ under the stated gap, with one additional image of the visible space. |
| PR161.2 (iv) | ACCEPTED | Scalar relative tolerance on the stated window and spectral masses in the stated separated bands. |
| PR161.4 (i) | ACCEPTED | Every puncture under RT3 with a simple joint unit ground and $\mathcal D>1$. |
| PR161.4 (ii) | ACCEPTED | Least ordinary rank in absolute operator norm for fixed $b>0$, as $\varepsilon\downarrow0$, under the same inputs. |
| PR161.4 (iii) | ACCEPTED AFTER REPAIR | Arbitrary linear maps into the finite cut space under the pair bound. The word estimate uses contractions and every heat gap at least $b$. |
| Lemma T | ACCEPTED | The stated entrywise sum of absolute errors and the stated rank bound, for arbitrary complex arrays. |
| PR161.3 (a) | ACCEPTED | Any state with a supplied local return map, the separated projections and the stated scale spacing. |
| PR161.3 (b) | ACCEPTED | Translation invariance, exact return and two-sided clustering. The alternative concerns the minimum gap $g_*$. |
| PR161.3 (c) | ACCEPTED | The correlated alternative, condition (3) and both thresholds on $r$. |
| PR161.3 (d) | ACCEPTED | The correlated alternative for a blockwise return and the spherical block entropy. |
| PR161.3 (e) | ACCEPTED | Dimension bound for the specified restricted left span, for arbitrary functionals and right tests. |
| Guide | REJECTED | Its revised estimates have the right orders. The scope sentences listed below still need correction. This verdict concerns the pinned prose. |

## Proof comparison and recheck

I recovered the first edition from the read-only Git snapshot at 4595ac2d0de8bf60427dda7b819e1d8f7578f4d2 and confirmed that all three blobs have the first report's hashes. I compared the actual file bytes of the input, output and proof blocks and inspected the full line differences for the two proof files.

| Proof | Result |
|---|---|
| PR161.1 | All inputs, outputs and numbered steps are byte-identical. Only the reading paragraph changed. |
| PR161.2 | The entire section is byte-identical. |
| Lemma T and PR161.3 | All inputs, outputs and numbered steps are byte-identical. The changes are to §0 prose, the §1 title and the remarks after PR161.3. |
| PR161.4 ⟨1⟩1 and ⟨1⟩2 | The inputs, outputs, these steps and the nested proof of ⟨1⟩2 are byte-identical. |
| PR161.4 ⟨1⟩3 | Verified. With $L=\log(1/\varepsilon)/b>0$ the least rank counts $E<L$, while $P$ counts $E\le L$. Both are squeezed between the weak counts at $(1-\theta)L$ and $L$. For fixed $b,\theta$, the liminf of the logarithm divided by $\sqrt{\kappa L}$ is at least $2\sqrt{1-\theta}$, and the limsup is at most 2. Sending $\theta$ to zero last proves both claims and handles a level at the cutoff. |
| PR161.4 ⟨1⟩4 / ⟨2⟩1 | Verified. The pair inequality bounds the form by $(1+\varepsilon)\lVert\xi\rVert\lVert\eta\rVert$. Riesz represents the bounded form and the defining inequality gives the operator norm bound. |
| PR161.4 ⟨1⟩4 / ⟨2⟩2 | Verified. $B$ vanishes on $\ker y$, so its rank is at most the algebraic quotient dimension $\dim\operatorname{ran}y\le N$. This argument allows unbounded $x,y$. |
| PR161.4 ⟨1⟩4 / ⟨2⟩QED | Verified. $B$ is admissible for the least rank. On the complement of $P$ the heat norm is at most $\varepsilon$ for $t\ge b$. Telescoping costs at most $\ell\varepsilon$ because the original and compressed heat factors and the remaining factors are contractions. |
| PR161.4 ⟨1⟩QED | Verified with the new steps 3 and 4. |

The author's check independently verifies the two arguments added in the first report. The finite target dimension bounds the algebraic quotient in F1, and F9's interval of length $16\varepsilon^2$ gives the stated derivative bound before Markov's inequality. The new lower-bound proof incorporates F1. The guide deletes the F9 claim.

## Disposition of the first findings

| Finding | Status | Check or exact remaining edit |
|---|---|---|
| F1 | Resolved | The bounded form and its factorization replace the unjustified adjoint product, with the original hypotheses. |
| F2 | Not fully resolved | The exact order, stability, norm and time-shift distinctions are now explicit. In the guide's supplied-input row for PR161.1, replace the clause for (iv) with “Part (iv) assumes that $V$ is an isometry. Identifying its kernel with the full leak also requires $\ker D\subseteq VK$.” In the later RT2 comparison call it “the kernel with both heat legs projected onto $H'$” to specify the filter. |
| F3 | Resolved | The finite visible space, word error and one-heat domain of (iii) are given. S1 records further precision for table entries. |
| F4 | Not fully resolved | The guide now distinguishes (a), (e) and the correlated alternative, and the last spatial-cut table adds the outcome error. In that table change “Without a return” and “(a) needs none” to “Without an exact return” and “Part (a) uses the local return map and spacing above without assuming $\omega\circ j=\omega$.” For the guide's PR152 comparison use the replacement in S3. |
| F5 | Resolved | The unhalved sum, functional norm and entrywise estimate are stated. The limitation on the number of insertions refers to the specified test spans. |
| F6 | Not fully resolved | Associativity and positivity are distinguished. In the guide's lines 55 and 59, use the replacements in S2 for the scalar comparison and the network cut. |
| F7 | Resolved | The ambient interval hull is specified, and the identification with a positive reflected matrix is removed. The separated-arc statement supplies only the disjoint product embedding. |
| F8 | Not fully resolved | The rank objects, weights, asymptotic growth and fixed parameters are correctly distinguished. In the Equality row replace the PR155.1 cell with “The record has exact presentations at all positive integer powers. A return allows the common area factor $e^{-\beta NM}$.” Replace the PR161 cell with “PR161.1 (i) treats exact realization of the delayed ground-subtracted visible kernel. PR161.2 and PR161.4 give positive-time approximation bounds, and PR161.3 permits the outcome error (3) at equal time.” |
| F9 | Resolved | The polynomial claim was removed. |
| F10 | Resolved | The estimates are targets for the proposed cut approach, with no claimed necessity for PR0. |

## Further findings

**S1 (wording).** The guide's opening table, lines 11–14, and E1 comparison, line 78. Give the PR161.2 (ii) error-parameter domain $0<\varepsilon\le1/e$ and $\Lambda\ge1$. In the scalar row, replace “at a fixed error” with “for a continuous semigroup approximation with error at most $\eta_0(h,\rho)m_0t^{-2h}$ on the window of PR161.2 (iv).” In the complete-heat row state that it is the ordinary rank in absolute operator norm, at fixed $b$, and say “under the inputs of PR161.4” both there and at line 78. The simple joint unit ground and $\mathcal D>1$ are extra to the basic RT3 inputs and already appear correctly in the guide's later input table. In the spatial row use “the selected, spaced sequence of scales through length $\ell$” in place of “every scale up to $\ell$”.

**S2 (gap).** Guide lines 55 and 59. An open-word operator-norm estimate controls a scalar obtained by pairing with bounded boundary vectors. A general equality of amplitudes of a network can concern a closed trace, to which that estimate does not directly apply. Replace the comparison with “Suppose the readings give the same scalar amplitude by pairing the open words of PR161.2 (ii) with unit boundary vectors. For each reading use its stated word hypotheses, with every gap in its window. The two scalar approximations then differ by at most the sum of the two operator-norm bounds.” Replace the universal sentence about the cut crossing unboundedly many bonds with “A cut through an increasing number of time steps can cross an increasing number of bonds even at fixed single-bond dimension.”

**S3 (wording).** Guide line 77. Replace the comparison by “For an exactly returned translation-invariant state with one-sided clustering, PR152.2 gives zero or infinite half-line information at gaps $g\ge g_*$. For a blockwise return with a correlation across a gap of one cell, PR152.3 gives unbounded spherical block entropy under the same state hypotheses. With clustering on both sides, PR161.3 gives logarithmic lower bounds on finite-arc information in the correlated alternative and on spherical block entropy in the blockwise case.” Keep the [PR152 link](../../../reconstruction/coherent-return/information.md#2-zero-or-infinity).

**S4 (wording).** Guide line 18 and Spatial cut line 5. The rational estimate starts from the visible subspace. The clustering estimate controls the information between a bit and its later same-side suffix. It does not assert near independence of the full joint outcomes. In the guide write “A common list of resolvent poles gives an approximation on the visible input throughout the time window. For a finite list of contraction letters, PR161.2 extends it to any fixed word length. In the correlated alternative of PR161.3, the estimates on dependence within each side yield at least $r I_0/2$ of joint mutual information.” In Spatial cut replace the near-independence sentence and “about $r$ times” by “Two-sided clustering lets the tests be spaced so that the sum of the two same-side information penalties per scale is at most $I_0/2$. The joint outcomes then have mutual information at least $rI_0/2$.”

**S5 (wording).** One direction line 71. A generator is an operator. Replace “its compressed generator is a positive semigroup” with “exponentiating the compressed generator gives a positive contraction semigroup.”

## Scope of the recheck

The guide's norm table, restricted insertion statement, categorical scope and open targets are consistent with the results. The E1 comparison uses the particular normalized matrices, their size-dependent error range and the stated supplied hypotheses. The closed-trace comparison uses the separation from locality in PR153–154. The guide claims no fixed point, no instance of the correlated alternative and no implication from the floor of PR156.

I used the first report's verification of the unchanged external theorem and proof steps. I did not reopen external sources, review novelty or run numerical experiments. I wrote only this report.

Signed · GPT-6.2 Sol · 23 December 2026
