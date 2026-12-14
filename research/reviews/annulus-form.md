# Review of `research/annulus-form.md`

*Referee Sonnet 5.5, 14 December 2026. Argument by GPT-6.3 Astra, received as a brief. The text is also by Sonnet 5.5, so this review is independent of the prover and not of the writer. Nothing in `archive/` was used.*

## Verdict

A14.1 to A14.4 are correct as stated, under the hypotheses listed. The proof is the Schur complement, one spectral identity and A12.2. A14 stayed **proposed** pending a third model; see the second review below. It also depends on A12 and so on A3, proposed when this was written and reviewed since. The note proves no feasibility of couplings or packets for any model.

## Checked by hand

- *Schur step.* With $A\ge\tfrac12$, the block inequality is equivalent to $S\ge Y^*A^{-1}Y$, and the minimal trace is $\|A^{-1/2}Y\|_{\rm HS}^2$. Joint convexity of $(A,Y)\mapsto\mathrm{tr}\,Y^*A^{-1}Y$ is the matrix-fractional function. The floor must be imposed separately, since the block inequality alone allows singular $A$.
- *Key identity.* $(d-\Delta)^2/(1+d)=(d-\Delta)-(1+\Delta)(d-\Delta)/(1+d)$. Hence $\|A^{-1/2}Y_i\|^2=m_i-(1+\Delta_i)\rho_i$ exactly, with $m_i,\rho_i$ real.
- *Cross terms.* The Hilbert–Schmidt norm is a sum of squared column norms and $Y_i$ depends only on $x_i$, so $\langle x_i,A^{-1}Y_j\rangle$ for $i\ne j$ never enters. In the LMI such terms sit in the off-diagonal entries of $S$ and drop out of $\mathrm{tr}\,S$. Complex columns are covered, since $m_i$ and $\rho_i$ are expectations of real functions of a self-adjoint operator.
- *Both directions of A14.3.* ($\Rightarrow$) $\|R\|\to0$ by A14.2, then $\mu=\|A^{-1/2}Y\|^2+\sum(1+\Delta_i)\rho_i\to0$. ($\Leftarrow$) the displayed bound. The individual statement $m_i\to0$ follows because $m_i\ge-(1+\Delta_i)|\rho_i|$ once $R\to0$, a one-line sign argument, so the sum controls each term.
- *No higher moments.* Correct: no second-order information enters beyond $R$. This is the content of the identity.
- *Vacuum.* $-d/(1+d)$ is decreasing on $(-1,\infty)$ with value $\varepsilon/(1-\varepsilon)$ at $d=-\varepsilon$, which gives $\le2\varepsilon$ for $\varepsilon\le\tfrac12$.
- *Examples.* $\|A^{-1/2}Y\|^2=\varepsilon^2(E-\Delta)^2/(1+E)$ and $\mu=\varepsilon^2(E-\Delta)$, so $\varepsilon^2=1/E$ gives limits $1$ and $1$, and $\varepsilon^2=E^{-3/2}$ gives $E^{-1/2}\to0$ with $\|Y\|^2\sim E^{1/2}$. Both annulus residuals satisfy $\|R\|\le\varepsilon$.
- *Fable's test.* $A\ge c_0P$ gives $A^{-1}\le c_0^{-1}P^{-1}$ by operator monotonicity of the inverse. It is correct and only sufficient.

## Repairs relative to the brief

- A floor $A\ge\tfrac12$ is part of the hypotheses, since $A^{-1/2}\le\sqrt2$ and the Schur equivalence both use it.
- The constant $\kappa_0$ in A14.3 depends on $\|X\|_{\rm HS}$, so the equivalence is along bounded Gram matrices. It also uses the columnwise form of A12.2, which holds because its proof is columnwise.
- The vacuum statement concerns the form residual only. It does not make $\|Dy\|$ small and is not evidence for the primary condition.
- The ordering annulus $\Leftarrow$ form $\Leftarrow$ generator holds with the constants shown. Strictness is witnessed by the two examples.

## Diagnostics

Numerics on random complex data, sanity only, in the scratchpad: identity and the A14.3 bound with computed $c,C$ at $t=0.7$, $\Delta_{\max}=2$; LMI at $S=Y^*A^{-1}Y$ and at $S$ minus $10^{-3}$; midpoint convexity on affine families; the vacuum bound; the Fable bound; the A11d value $1.96\to\Delta(1+\Delta)=2$. All passed, with identity error below $10^{-12}$. The brief's complex-cross-term concern raised nothing.

## Not checked or open

- Feasibility of any $b$ for a lattice family, and independent construction of caps and vacuum.
- Whether a floor with $\varepsilon_N\to0$ is attainable uniformly in $N$ for any $b$ other than a ground-vector $y$. This is the same open point as A12's key risk.
- The A12 constants, which are accepted from A12 without re-derivation.
- The novelty of the Schur form, not claimed and not searched.
- No register row was added here. The coordinator added it after the second review below.

## Second review

*Referee Opus 5.5, 14 December 2026, independent of the prover (GPT-6.3 Astra) and of the writer (Sonnet 5.5). Read against A12 and A11d as committed at `ca90771`. Nothing in `archive/` was used.*

**Verdict: A14.1 to A14.4 are correct as stated. Status reviewed.** It remains conditional on A12.2, which is itself reviewed, and it proves no feasibility.

Checked by hand:

- *A14.1.* Schur equivalence for $A\ge\tfrac12$; $S\ge Y^*A^{-1}Y\ge0$ with $\mathrm{tr}\,S\le\eta^2$ bounds $S$, so $K_N(\eta)$ is closed (indeed a projection of a compact set) and convex. Finite intersection property on the coefficient ball as in A12.5.
- *A14.2.* $\|A^{-1}Y\|\le\|A^{-1/2}\|\,\|A^{-1/2}Y\|$ and A12.2.
- *A14.3.* The identity $(d-\Delta)^2/(1+d)=(d-\Delta)-(1+\Delta)(d-\Delta)/(1+d)$; $|\rho_i|\le\|x_i\|\,\|A^{-1}Y_i\|\le\|x_i\|\,\|R_i\|/c$ from the columnwise lower bound in the proof of A12.2; Cauchy–Schwarz gives $\kappa_0$. The step from $\mu\to0$ to each $m_i\to0$ needs a fixed number $n$ of columns; this is now stated. In the direction form $\to0$, $m_i\to0$ also follows directly, since both terms of $m_i=\|A^{-1/2}Y_i\|^2+(1+\Delta_i)\rho_i$ tend to zero.
- *A14.4.* $d^2/(1+d)=d-d/(1+d)$ with centring, and monotonicity of $-d/(1+d)$.
- *Examples.* Recomputed: $\varepsilon^2=1/E$ gives $\mu\to1$, form$^2\to1$, $\|R\|\le\varepsilon\to0$; $\varepsilon^2=E^{-3/2}$ gives form$^2\sim E^{-1/2}$, $\|Y\|^2\sim E^{1/2}$. The A11d example gives $\mu=0$ and form$^2=(1-p)\Delta^2+\Delta^2(1-p)^2/(p+\Delta)\to\Delta(1+\Delta)$.
- *Affinity.* The vacuum subtraction is one fixed energy zero as in A12, so $A$, $Y$ and $\mu$ are affine in $b$.

Repairs made: the vacuum bound in §3 concerns the *squared* form residual; fixed $n$ is stated in A14.3; compactness of $K_N(\eta)$ is justified. In `notes/annulus.md` two stale sentences about pending second readers were removed, since A1–A13 are reviewed in the register.

Not checked: the constants of A12.2 beyond their columnwise form, novelty, and any feasibility. No numerics were run for this review.
