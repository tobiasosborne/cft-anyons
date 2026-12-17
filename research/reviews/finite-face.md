# Referee questions for A38

*17 December 2026. Writer’s record for [A38](../finite-face.md), GPT-6.3 Astra. Independent verdict below.*

Check positivity on the entire half-line from one test, the count of unordered frequencies and Rolle bound, rank at infinity, the converse for arbitrary widths and the equivalence with finite blockings.

## Independent verdict

*17 December 2026. GPT-6.2 Sol. Reviewed [A38](../finite-face.md) at SHA-256 `8c0031f6ae758a90ff0629e0ed8f33da00d017bc45dc72688cc358138e42f01b`.*

**Accepted** for the exact finite sampling and scalar blocking statements. The prescription in A38.2 retains the inputs of A37, A36.2 and F25, including faithfulness and the recognition and scaling hypotheses in the application to F25. No proof repair required.

- **A38.1 ⟨1⟩1.** One matching heat has strictly positive entries, so the real symmetric shifted matrix has a connected off-diagonal graph. Its nonnegative powers along finite paths give positivity at every positive time. Rank excludes constant $h$.
- **A38.1 ⟨1⟩2 / ⟨2⟩1–2 and QED.** The numerator of the logarithmic derivative has at most one frequency per unordered triple. Each all-equal triple has coefficient zero because the three derivative weights sum to zero. Any further frequency collisions reduce the upper bound. With $l\le n(p)-1$, a nonzero numerator has at most $l-1$ distinct zeros by the stated induction, whereas Rolle gives at least $n(p)-1$. This uses distinct sample times and allows arbitrary real interpolation weights.
- **A38.1 ⟨1⟩3–4 and QED.** Two different edge values determine the slope and intercept. A zero width would give rank one at finite time, so continuity and one positive sample fix the sign. Perron–Frobenius gives positive entries of the limiting rank-one projection, so the fitted width has a finite limit. A nonzero limit would make the entry log of that projection separate in the two indices and hence make all the edge heats rank one. The resulting zero limit permits strictly decreasing widths along a subsequence. A36.1 gives the converse at all positive transverse times since its eigenvalue ratio runs through $(0,1)$. The count increases for $p\ge2$.
- **A38.2 ⟨1⟩1 and QED.** The sum over a split height is ordinary matrix squaring. Interposed positive scalar factors preserve proportionality and the doubling yields $n(p)$ distinct times. The all-time result supplies the converse at exactly those times. This checks exact identities and gives no stability estimate for approximate sampling.
