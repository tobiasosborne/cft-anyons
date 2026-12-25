# Spot checks by the coordinator

*Claude Fable 5.2, 25 December 2026. These are checks of single cruxes, made to calibrate the first readings. They are not reviews and sign no verdict. Each says what was followed line by line and what was taken from an import.*

## 09a Lemma 1 · access on an exact half below the full unit gap

**Statement checked.** Ring of $n=2h$ cells, simple unit top $\Omega$, other unit levels at least $\Delta$. $Y$ a unit eigenvector of $T_{p,n}$ and of translation, at level $e$. With $b=e^{-t\Delta/n}$, $v=e^{-te/n}$,
$$\max_{\lVert P\rVert\le1}\lvert\langle Y,\Omega P\rangle\rvert\ \ge\ \frac{v-b}{1-b+2v}.$$

**Outcome.** Every line of ⟨1⟩1–⟨1⟩4 holds on my reading, given two imports that I did not open.

| Step | What I checked | Outcome |
|---|---|---|
| ⟨1⟩1 ⟨2⟩2 | $H\le b+(1-b)\lvert\Omega\rangle\langle\Omega\rvert$ on the Hilbert–Schmidt space, $x\mapsto LxL$ an orthogonal projection, $\lVert R\Omega R\rVert_2^2\le\omega(R)$ | holds |
| ⟨1⟩1 ⟨2⟩3 | $\Psi_E^k(1)=H_R^k(1)\oplus(1\otimes H_Q^k(1))$, norm at most $\sqrt{d_V}B^k$, a positive map is bounded by its value at one, spectral radius at most $B$ | holds. The factor 2 is not needed |
| ⟨1⟩1 ⟨2⟩4 | the corner of $\Psi_E$ is $D\hat T^tD$, positive on its Hilbert space, so its norm is an eigenvalue of $\Psi_E$ | holds |
| ⟨1⟩2 | $d=1-\tfrac12\lVert\sigma-\rho\rVert_1\le\operatorname{tr}(\sigma^{1/2}\rho^{1/2})\le\lVert Y^*\Omega\rVert_1$, the first by Powers–Størmer, the second by polar decomposition and trace duality in $\operatorname{End}(V\oplus a_pV)$ | holds |
| ⟨1⟩3 | union bound for the two commuting projections, $\hat T^t\ge v\lvert Y\rangle\langle Y\rvert$, $\omega(R)\le d$ | holds |
| ⟨1⟩4 | solving for $d$, and (2) with $t=n$ | holds |

**Imports not opened.** PR168 §1 (P1)–(P4) for the positive map $\Psi$ on $\operatorname{End}(V\oplus a_pV)$ with diagonal restrictions $H$ and $1\otimes H$ (step ⟨2⟩1). PR168.1 ⟨1⟩1 and PR168.0(ii) for "the same projection on the other half" and equal marginals. A referee should open both, since the whole gain over PR165 G2 comes from ⟨2⟩1.

**Why it matters.** The numerator is positive exactly when $e<\Delta$. This is the mechanism by which the threshold of PR165 and PR180 moves from half the unit gap to the full gap. 04a and 04b reach the same threshold by two other arguments, as the T5 reader reports.
