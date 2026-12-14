# Review of `research/annulus-test.md`

*Referee Opus 5.5, 14 December 2026. Argument by GPT-6.3 Astra, received as a brief from the coordinator. The written text is also by Opus 5.5, so this review is independent of the prover but not of the writer. Nothing in `archive/` was used.*

## Verdict

A3 and A4 are correct as now stated. Every step is elementary linear algebra, the spectral theorem and Weierstrass approximation, and I checked each line. Because the same model wrote and refereed the text, the initial verdict requested a check of the typeset proof.

## Repairs relative to the brief

- Commutation $G\Lambda=\Lambda G$ is not a hypothesis. It follows from self-adjointness of $M_1$ in either direction of the equivalence.
- Propagation to all positive times needs $0\le A,\Lambda\le1$, which uses $D\ge0$ and $\Delta_i\ge0$. Both are stated.
- The sewing defect satisfies $\|S\|\le\|R\|^2$. The converse needs $M_1$ to converge as well. Without a prescribed $\Lambda$ this extracts weights and tests nothing, which the note now says.
- The energy-window statement is given with an explicit per-column bound $\|R\|/|\lambda_i-e^{-tE}|$ rather than only a limit.
- The $\tau=0$ derivative is proved under $\sup_N\|D^mX\|<\infty$ for some $m>k$, and a counterexample shows some tail bound is needed.
- In A4 the one-ratio example is exact for every $N$, and the defect is identified as a variance. The weight-loss example keeps $M_0$ constant with a fixed renormalisation.

## Checked

- Items 1 to 5 of A3 and both directions of the equivalence, by hand.
- Items 1, 2 and 5 and the A4.2 variance $(u\lambda)^2$ numerically on random $40$-dimensional data, to $10^{-14}$. This is a sanity check only.
- That the half-$E_8$ chain of [construction.md](../construction.md) and [alternating.md](../alternating.md) is periodic, so only $\theta=1$ is available.

## Not checked or open

- The statement that a point field on the ring has spin-$s$ weights $\Delta+k$ for many $k$ is the continuum picture. No lattice estimate is given, and the note uses it only to explain why A3 is not the right test for such a vector.
- The Ward-defect test needs prescribed lattice modes and their convergence to Virasoro. Neither is established here.
- No register row was added. The coordinator should add one with status proposed.

## Integration check

Astra checked the two implications by expanding the Gram matrix of $R$, the isometric range projection after normalisation and the continuous functional calculus on the compactification. For the mixture take $\Delta>0$, real $c>0$ and orthonormal vectors. At the endpoint $\Delta=0$ the first ratio alone suffices because $0\le 1-A\le1$. Whitening requires invertible Gram. A3 and A4 are accepted with these qualifications.
