# Final independent verdict on PR161

23 December 2026 · GPT-6.2 Sol (gpt-6.2-sol) · main at ef53f4f, with the supplied worktree files.

These SHA-256 pins matched before review and at sign-off.

| File | SHA-256 |
|---|---|
| [Guide](../../../reconstruction/return-memory/README.md) | 0fff6a918b2fd2313b2ddc3458151292274c2de2a353c95ec08ab55b6f1ad5bd |
| [One direction](../../../reconstruction/return-memory/one-direction.md) | f539bf6d43100d6b25c48be6def695fe05d18416c070271bd1ab84311635746f |
| [Spatial cut](../../../reconstruction/return-memory/spatial-cut.md) | 52f0a665ba225aec192142d37584d3ed2a1f7df4c809d6321574f4ecae330331 |

I recovered the rechecked edition from the read-only snapshot 64987a33f74bac84e722c5770dbddb2ed03f7e1c, matched its three hashes against the [second report](recheck-sol.md), and compared the files byte for byte. The guide contains the listed scope edits and the stated header, closed-trace sentence, spectral gloss and $r$ clarification. In One direction the only change is the S5 reading sentence. In Spatial cut the only changes are the S4 introduction, including the $I_0$ and $r$ glosses, and the F4 table row. All numbered proofs, their inputs and their outputs are byte-identical to the rechecked edition. I read the final guide in full against the statements and cited uses. The [first report](review-sol.md) and [second report](recheck-sol.md) retain their signed hashes.

## Verdicts

| Output | Verdict | Exact scope |
|---|---|---|
| PR161.1 (i) | ACCEPTED | Minimum exact realization dimension for the delayed, ground-subtracted finite-dimensional kernel, with the trace integral. |
| PR161.1 (ii) | ACCEPTED | Closed-right-half-plane resolvent estimate at a strict Gramian spectral cut. Equality at zero for one discarded distinct positive value. |
| PR161.1 (iii) | ACCEPTED | Imaginary-axis lower bound for stable finite-dimensional realizations. |
| PR161.1 (iv) | ACCEPTED | Interlacing for the positive-time filtered defect with isometric visibility. The full defect at shifted times requires the ground inclusion. |
| PR161.2 (i) | ACCEPTED | A common pole list and the positive contraction approximation on the visible input, on $[a,\Lambda a]$, using the closed compressed space. |
| PR161.2 (ii) | ACCEPTED | Finite visible space, finite list of contractions, fixed word length and every heat gap in the window. Reflection positivity holds in the approximated reading. |
| PR161.2 (iii) | ACCEPTED | One heat applied to the visible input at all $t\ge a$ under the stated spectral gap, with one additional image of the visible space. |
| PR161.2 (iv) | ACCEPTED | Scalar relative tolerance on the stated time window under the separated-band spectral mass assumption. |
| PR161.4 (i) | ACCEPTED | Spectral counting in every puncture under RT3 with a simple joint unit ground and $\mathcal D>1$. |
| PR161.4 (ii) | ACCEPTED | Least ordinary rank at fixed $b>0$, in absolute operator norm as $\varepsilon\downarrow0$, with the same RT3 hypotheses. |
| PR161.4 (iii) | ACCEPTED AFTER REPAIR | Lower bound for arbitrary linear boundary maps satisfying the pair inequality. Upper bound by compression of each heat factor at gaps $t\ge b$ in a contraction word. |
| Lemma T | ACCEPTED | The stated rank estimate for any complex array within the specified unhalved sum of absolute outcome errors. |
| PR161.3 (a) | ACCEPTED | Any state with the local return map, projections and scale spacing supplied. |
| PR161.3 (b) | ACCEPTED | Translation invariance, exact return and two-sided clustering. The factorisation alternative concerns the minimum gap $g_*$. |
| PR161.3 (c) | ACCEPTED | The correlated alternative, condition (3) and both thresholds on $r$. The rank is for bilinear factorization of the arc form. |
| PR161.3 (d) | ACCEPTED | Spherical block entropy in the correlated alternative for a blockwise return. |
| PR161.3 (e) | ACCEPTED | Dimension bound on the specified left products of images of the projection, for arbitrary functionals and right tests. |
| Guide | ACCEPTED AFTER REPAIR | Summary of the pinned results within their stated hypotheses, windows and norms. The cut count is the dimension of a bilateral factorization space. |

## Findings closed

| Finding | Status | Verified change |
|---|---|---|
| F1 | Resolved | The bounded form argument proves the rank bound without assuming that either boundary map is bounded. |
| F2 | Resolved | The stable comparison, norm, isometry, spectral filter and ground inclusion are explicit. |
| F3 | Resolved | The word bound includes its finite-dimensional and window hypotheses. The all-later-times statement is for one heat. |
| F4 | Resolved | The local map remains an input to (a). The correlated alternative and the outcome error in the conditional variant are explicit. The PR152 comparison gives the gap and state hypotheses. |
| F5 | Resolved | The joint outcome error is the unhalved sum. The bounded-insertion comparison is scoped to the specified test spans. |
| F6 | Resolved | The scalar comparison uses matching open words with unit boundary vectors, and the network cut observation is conditional. |
| F7 | Resolved | Separated arcs use the ambient interval hull, and arbitrary functionals do not require reflection positivity. |
| F8 | Resolved | The PR155 comparison distinguishes the record's integer powers, the common area factor for returns and the weighted multiplicities. |
| F9 | Resolved | The polynomial claim was removed. |
| F10 | Resolved | The proposed estimates are targets for the cut approach. |
| S1 | Resolved | The parameter domain, scalar tolerance, complete-heat rank and selected scales are specified. |
| S2 | Resolved | Open scalar estimates are distinguished from closed traces, and a fixed single-bond dimension is compatible with more crossed bonds. |
| S3 | Resolved | The PR152 comparison has translation invariance and $g\ge g_*$, and PR161.3 gives lower bounds with the blockwise input for entropy. |
| S4 | Resolved | Rational approximation is on the visible input. The two same-side penalties give the $rI_0/2$ information lower bound for the selected scales. |
| S5 | Resolved | The semigroup is obtained by exponentiating the compressed generator. |

## Claim-register scope

Record PR161 as conditional analytic results applicable to arbitrary unitary fusion categories. PR161.1 ranks the delayed decaying visible response, and its error bounds are in resolvent norm. PR161.2 gives one-direction approximation on a positive-time window, with a finite visible space and a finite letter list for words. The gapped all-later-times estimate is for one heat factor. The scalar rank obstruction needs the prescribed spectral masses and relative tolerance. PR161.3 supplies a logarithmic information lower bound and a polynomial cut-rank lower bound only in the correlated alternative of a translation-invariant, exactly returned state clustering on both sides. The rank estimate uses the joint outcome error for a growing number of tests, and the entropy conclusion additionally uses a blockwise return. PR161.4 needs all the RT3 inputs and the simple joint unit ground with $\mathcal D>1$. Its constant is for the complete heat at fixed positive time, with an absolute operator-norm error. Carry these claims separately from PR155's exact complete power trace and weighted turned rank. A transfer or fixed point selected from the category, a witness for the correlated alternative, a jointly positive finite memory, locality, and an implication from the floor of PR156 remain open here.

No findings remain open against the pinned text at this scope. I did not reopen external sources or run numerical experiments. I wrote only this report.

Signed · GPT-6.2 Sol · 23 December 2026
