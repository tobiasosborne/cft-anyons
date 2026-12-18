# Independent review of R53

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra, with the spectral comparison from the GPT-6.3 Astra prover. Reviewed [cup-casimir.md](../cup-casimir.md) at SHA-256 `bff0a242094ab99c142027e572b4e385dba5a14b8a9f25c21df7a33b9ec57395`.*

**Verdict.** R53.1 is accepted as stated. On the path it uses only R45.1, R46, R47.1 step 1, R51.2 and R52, so neither the six-vertex formula nor the rate input of R47.2 enters. The ambient sentence is accepted under the identification of A80.1, A84.2 step 1 and A45.2 step 1 as used in R49.1 step 1. R53.2 is accepted with a scope correction. Through R48 and R50.1 it inherits the rate input of R47.2, which is A60.2 for the diagram input of A80.1. The output should name this. R53.3 is accepted as a conditional statement under $K_{1,N}\to0$ along all sizes. No numbered step needs repair.

## Findings by step

**§1.**

- **⟨1⟩1 ⟨2⟩1.** Accepted. At zero shifts R52.1 (2) gives $\log|f_1(z)|=n\operatorname{Re}G(z+\gamma/2)+\tfrac12\mathcal P[L_1(\kappa\cdot)] (z)$. On the real interval the two kernels of R46.1 (3) at $x=u$, with $dy=dt/\kappa$ and $\gamma\kappa=\pi$, give the stated $\sin\theta/(4\pi)$ formula. The text writes $2NG(u)$, which is $2N\operatorname{Re}G(u)$ there since $G$ is real on the interval.
- **⟨1⟩1 ⟨2⟩2.** Accepted. $L_1(0)\le C_hD_N(0)=0$. The kernel sum is $2\cosh t/(\cosh^2t-\cos^2\theta)\le2\cosh t/\sinh^2t$ and $\sin\theta/u\to\kappa$. The majorant $C|\tanh(t/2)|^{2N}\cosh t/\sinh^2t$ is integrable for $N\ge1$, so the inward derivative is $\kappa/(2\pi)\int L_1\cosh t/\sinh^2t\,dt$.
- **⟨1⟩1 ⟨2⟩QED.** Accepted. By R51.2 at zero shifts $f_1(u-\gamma/2)$ is the positive ground eigenvalue for all $u$. Since $|t(0)|=\sin^n\gamma$ for every eigenvalue, $\partial_u\log|t_0|$ at zero is the real part of the $Z'(0)$ eigenvalue, which is $(\Lambda_N-n\cos\gamma)/\sin\gamma$ by R45.1 (2). Subtracting $2NG'(0)$ gives $(\Lambda_N-fN)/\sin\gamma$, and $\lambda_0\kappa\sin\gamma=1/\pi$ gives (3).
- **⟨1⟩2.** Accepted. On $|t|\le1$ the factor $\tanh^2(t/2)/\sinh^2t=1/(4\cosh^4(t/2))$ removes the singularity, leaving $N\tanh(1/2)^{2N-2}\to0$. On the tails $N\cosh t/\sinh^2t\to\tfrac12e^{-x}$ and is at most $Ce^{-x}$ for $|t|\ge1$. R52.2 (4) with $S=0$ gives the majorant $Ce^{-x}\exp(-e^{-x})$. Both tails give $\tfrac12I_h$, so the limit is $I_h/(2\pi^2)=c_h/12$.
- **⟨1⟩3.** Accepted. At the centre $\tfrac12K*[L_1(\kappa\cdot)] (0)=(2\pi)^{-1}\int L_1/\cosh t\,dt$. On each half $N/\cosh t\le2Ne^{-|t|}=\tfrac12e^{-x}$ with equality in the limit. R52.2 gives $\int e^{-x}\ell_1(x-\log p)\,dx=I_h/p$, and the sum is $\pi c_h(p_+^{-1}+p_-^{-1})/24$.
- **⟨1⟩QED.** Accepted. The normalisation agrees with R50 and with A60.2 and R35, where the size counts cells of two path steps. The ambient sentence needs the inputs of A80.1 at $d=2\cos\gamma$, which lies in $(1,2)$ for $h\ge3$.

**§2.**

- **⟨1⟩1.** Accepted. At $u=\gamma/2+iy$, $\sin\kappa u=\cosh\kappa y$ and $i(\cos\kappa u-1)$ has real part $\sinh\kappa y$. The real part of the difference of the two R50.1 (2) limits is $\pi(-E\cosh\kappa y+k\sinh\kappa y)$ with $E=\lambda_0e_\infty$. The pressure limit $A$ of R50.1 exists by (1) and cancels. R51.2 (5) at zero shifts makes the left side nonpositive. Momenta are integers bounded by R50.1, so a further subsequence makes $k$ constant.
- **⟨1⟩2.** Accepted. R49.1 ⟨2⟩2 gives $K_N=\mp m$ on $E_{\pm m,N}\Omega_N$ on the path, so a band below $|m|-\epsilon$ in that momentum sector would produce a pair violating $E\ge|k|$. R39.1 step 1 transfers vanishing to $\mu_m$ on $[0,|m|)$. On the support $1/e\le e/m^2$ gives $C_0(m^2)\le M(m^2)/m^2=A+Bm^2$.
- **⟨1⟩QED.** Accepted. R39.2 (2) makes $C_0$ convex on square nodes, so the deficit is concave and nonnegative on an unbounded set of nodes, hence nondecreasing. $C_0(1)=\lambda_0K_1$ follows from the scaling in R41.2 step 3 and the gap.
- **Scope correction.** The letter $A$ denotes the pressure limit in R50.1 (2) and the moment coefficient in (4). Only the latter survives the proof. The output should name the R47.2 rate input. Whether R53.1 now removes that input from R47.2 (5) is a natural question that I did not check.

**§3.**

- **⟨1⟩1 and ⟨1⟩QED.** Accepted. R49.2 gives the two R33 tests at $\lambda_0$ along all sizes when $K_{1,N}\to0$. R35.3 (5) and (1) give $W_{2,N}(0)\to c_h/2$, and R33.3 gives $c=c_h$ for both rays. The bulk slope of A60.2 equals $f$ by (1).

## Scope

- **Accepted.** (1) on the homogeneous path at every $h\ge3$ along the full sequence. (1) in the unit puncture of every G5 resolution at $d=2\cos\gamma$ under the A80.1 identification. (2) under the hypotheses of R52.2. R53.2 under the hypotheses of R39 §1, R49 §1 and the R47.2 rate input. R53.3 under $K_{1,N}\to0$ along all sizes.
- **Not claimed and not accepted.** Vanishing of $K_1$, a value of $B$, or any central charge without the condition of §3.

## Checks

Diagnostics only. I checked numerically the evaluation $I_h=\tfrac{\pi^2}6c_h$ used in ⟨1⟩2 and ⟨1⟩3, see the review of R52. I did not recompute (1) at finite size. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
