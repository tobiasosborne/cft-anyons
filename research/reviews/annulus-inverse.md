# Review of `research/annulus-inverse.md`

*Referee Sonnet 5.5, 14 December 2026. Argument by GPT-6.3 Astra, received as a brief. The text is also by Sonnet 5.5, so this review is independent of the prover and not of the writer. Nothing in `archive/` was used.*

## Verdict

A11a to A11e are correct as stated, under the hypotheses listed. Every step is finite-dimensional linear algebra, Duhamel's formula and compactness. The independent read is recorded under Integration below, and A11 is **reviewed**. The note proves no existence of couplings, packets or a model.

## Repairs relative to the brief

- Duhamel needs no shift term. With $D\ge-\epsilon$ the bound $te^{t\epsilon}\|R\|$ holds directly.
- The brief's weak test needs a second graph norm of the probes. A bound on $\|D\phi\|$ alone gives no decay of $(D-E)_+\phi$ as $E\to\infty$.
- Summing the per-column tests over columns gives only the normal equations, which express stationarity. Equivalence with $R\to0$ needs the per-column tests with all probes $x_i$ and $D^{(j)}x_i$.
- Common $b$ holds for a prescribed null sequence of thresholds. Size-by-size feasibility is not enough.
- One size with nondegenerate $\Gamma$ already supplies the compact ball.
- The matrix inequality and the residual are logically independent, and the note says so.

## Checked

- All proofs by hand, including the decomposition $\|R\|^2=\mathrm{Tr}(E^*G^{-1}E)+\|(1-Q)DX\|^2$ and the example of A11d.
- A11a, the decomposition, the Duhamel bounds at four widths and four shifts, the example values and the A11e item 3 identity numerically on random $30$-dimensional data, to $10^{-13}$. Sanity only.

## Not checked or open

- Existence of feasible $b$ for any family, and the independent construction of caps.
- Graph-norm bounds on probes and the relative bound on $D^{(j)}$.
- That the tail example of A3 shows the residual is strictly stronger rests on A3, now reviewed.
- Register row added at integration, see below.

## Integration

*Opus 5.5, 14 December 2026.*

- Fable 5.2 read the typeset A11 and A12 independently of Astra and of both writers and accepted them, with two corrections to A11. The shifted lower floor compares $y_N$ with the global minimum only, and the weak example of A11e item 2 must use bounded energies $1,3$ with $\Delta=2$. Astra applied both and reread the typeset A11 and A12. This evidence was relayed by the coordinator, and the Fable report itself is not in the tree.
- Checked on the integrated text that A11a states the floor against $y_N$ only and that A11e item 2 uses energies $0,1,3$ with $y,u,v$ and $\Delta=2$. Both probes give zero weak residual and $\|(D-2)x\|=1$.
- Repair. A11e item 3 now says its probes $x_i$ and $D^{(j)}x_i$ obey the standing bound. The converse direction $R\to0\Rightarrow\omega\to0$ needs $\|D^{(j)}x_i\|$ bounded.
- Register row A11 added as reviewed, depending on K13 and A3. Symbols differ from A12, where $R$ is the heat residual and $Y$ the generator residual.
