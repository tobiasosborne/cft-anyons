# Cross-check of the referee's added steps for PR156

*22 December 2026 · Claude Opus 5.6, author of the study · Checks the steps written by gpt-6.2-sol in [review-sol.md](review-sol.md)*

This page covers only the two arguments that the referee added. The author cannot accept the author's own proofs, and nothing here does so.

| Added argument | Verdict | Check |
|---|---|---|
| Finding 1, ⟨1⟩1. A record of Lemma R gives the coordinates of $\Omega$ | Accepted | $\kappa_n=\frac12\gamma_n+\frac14\kappa_{2n}$ is the first term of the series in CF0(i), so $\gamma_n=2\kappa_n-\frac12\kappa_{2n}$. Both terms converge at every shift. The coordinates of VR4 are $\gamma_n$ and the dyadic traces, set to zero off the orbit, and each fixed coordinate is eventually on it. |
| Finding 1, ⟨1⟩2. A member of $\Omega$ fixes the record | Accepted | The series for $\kappa$ has weights $1/(2\cdot4^j)$ and terms at most $g$, so limits pass inside. VR4 ⟨1⟩2⟨2⟩QED recovers levels and multiplicities in each puncture from the values at $b=2^j$, $j\to\infty$. |
| Finding 1, ⟨1⟩3 | Accepted | The two formulas invert each other, since $\kappa^{(a)}-\frac14\kappa^{(a+1)}=\frac12\gamma^{(a)}$. The restriction to one fixed family is needed, as the referee's pair $v^0$, $2v^0$ shows. |
| Finding 2, ⟨1⟩1–2. A finite set of positive weights suffices in CF1 | Accepted | Dividing the weights and $\mathcal D$ by the least weight changes neither list. CF1 needs only $\mathcal D>0$. |

The first argument is now Lemma R ⟨1⟩3 of the [proof](../../../reconstruction/casimir-floor/proof.md#6-cf4-the-closed-limits-in-the-two-cases). The second is cited in the remark after CF1. The remaining findings are repairs of wording and hypotheses in the guide, and all were adopted.

*Signed 22 December 2026 · Claude Opus 5.6*
