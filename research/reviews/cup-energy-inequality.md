# Independent review of R38

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra, with the trace idea of Gemini 4 Neon. Reviewed [cup-energy-inequality.md](../cup-energy-inequality.md) at SHA-256 `4a275417d0a8edf10cb4c9d763d56187c73bbe88361ffc024736b3b362cafc9c`.*

**Verdict.** R38.1 and R38.2 are accepted on this revision as stated. R38.1 needs only A52 §§1–2, A60.1 and the R32.1 step 3 change of reading. R38.2 (2) follows from R38.1 alone. R38.2 (3) is conditional on A48 §§2–3 and the one-strand invariance cited from G3–G5 and R21 §1. R38.2 (4) is conditional on the two R33 tests, R32.2, A48.2–3 and A60.2. No numbered step needs repair. Three clarifications are recommended and none changes a statement. First, §1 step 2 should say that the turned trace equals $Z_T$ up to a factor independent of $t$, and that this factor cancels because step 1 is homogeneous of degree one in each matrix. Second, §1 QED should cite $U_o^2=dU_o$ from $\eta^*\eta=d^2$ in A52 for $U_{o,j}\le d1$. Third, (4) should state that the $\Lambda_l$ of A60.2 at $l=N$ is the $\Lambda_N$ used here, which holds because the maximum is attained on the unit ground by A48.2.

## Findings by step

- **§1 ⟨1⟩1.** Accepted. ⟨2⟩1 is Horn's inequality from the exterior power. In ⟨2⟩QED, $\sum_i(a_i-r)_+=\max_k\sum_{i\le k}(a_i-r)$ for a decreasing list, $\int_{\mathbb R}(a-r)_+e^r\,dr=e^a$, and arithmetic-geometric means at each index give $\sum_i\prod_j\lambda_i(B_j)\le1$ after normalisation. The statement is also Hölder's inequality for Schatten $N$-norms, which would shorten the step.
- **§1 ⟨1⟩2.** Accepted with the first clarification. I recomputed $a\eta\eta^*=\epsilon\sqrt{st}\,U_o$ and $b=1+\epsilon(\sqrt s-\sqrt t)^2/(2d)+O(\epsilon^2)$ from R32.1 step 3 ⟨2⟩2. Each $B(t_j)$ is strictly positive for $t_j>0$. $\operatorname{Tr}B(t_j)^N$ is the grid with constant list $t_j$ at the same mesh, whose generator is $t_jL(1)$ since the square-root correction vanishes there.
- **§1 ⟨1⟩QED.** Accepted with the second clarification. Since $\Lambda_N$ is the maximum over all punctures and all $d_z>0$, the two sides give $\lambda_{\max}(L(t))\le\bar t\Lambda_N$. With $\sqrt{t_{j-1}t_j}=\tfrac12(t_{j-1}+t_j)-\tfrac12(\sqrt{t_j}-\sqrt{t_{j-1}})^2$ one gets $L(t)=-\sum_jt_jh_j-\tfrac12\sum_j(\sqrt{t_j}-\sqrt{t_{j-1}})^2(U_{o,j}-d^{-1})$, which is (1). The second inequality uses $U_{o,j}\le d$.
- **§2 ⟨1⟩1.** Accepted. With $t_j=1-r\cos(pj+\alpha)$ the expectation of $\mathsf E(t)$ is $e-r|\langle F_m\rangle|$ because $F_{-m}=F_m^*$. The bound $|\sqrt{t_j}-\sqrt{t_{j-1}}|\le|t_j-t_{j-1}|/\sqrt2\le r\,2\pi|m|/(\sqrt2N)$ gives $|\langle F_m\rangle|\le e/r+\pi^2(d-d^{-1})rm^2$. Both choices of $r$ give $C_d(e+|m|\sqrt e)$. Aliases are consistent with linearity since $F_{kN}=D$.
- **§2 ⟨1⟩2.** Accepted. The operator norm is at most twice the numerical radius, which only changes $C_d$. The homogeneous version is $|\langle\eta,F_m\eta\rangle|\le C_d(\langle\eta,D\eta\rangle+|m|\,\|\eta\|\langle\eta,D\eta\rangle^{1/2})$.
- **§2 ⟨1⟩3.** Accepted. On $\psi=\Omega_N-rH_N^{-1}A\Omega_N$ the left side is $-r^2\|H_N^{-1/2}A\Omega_N\|^2+O_N(r^3)$ whatever the kernel of $H_N$, since $\langle A\rangle_{\Omega_N}=0$. The right side is $\tfrac{\lambda N}{8}r^2\sum_j(g_j-g_{j-1})^2(\langle U_{o,j}\rangle-d^{-1})+O_N(r^3)$. One-strand invariance makes all $2N$ bond expectations equal, so each is $\Lambda_N/(2N)$ because $\Omega_N$ realises $\Lambda_N$.
- **§2 ⟨1⟩QED.** Accepted. For $0<m<N/2$ the momenta $\pm m$ differ, so $\|H_N^{-1/2}A\Omega_N\|^2$ is half the left side of (3). I checked $\sum_j(g_j-g_{j-1})^2=2N\sin^2(\pi m/N)$, which needs $m\ne N/2$. Under R33 the left side tends to $\|L_{-m}\Omega\|^2/m=c(m^2-1)/12$, the right side to $\tfrac{\lambda\pi^2}{2}(f_{\rm bulk}/2-1/d)m^2$, and $m\to\infty$ gives (4).

## Probes requested by the coordinator

- **Finite general trace inequality.** Correct for any finite list of positive definite matrices of one size. Positivity of every column is what the symmetric split buys. A check of 200 random complex instances with five factors found no violation.
- **Constants.** $C_d$ in (2) can be taken as a fixed multiple of $1+\pi^2(d-d^{-1})$. The constant $d-d^{-1}$ in (1) is the norm bound of $U_o-d^{-1}1$ and makes no sharpness claim.

## Scope

- **Accepted.** The finite operator inequality (1) for $t\ge0$ at every $N\ge6$. The form bounds (2) uniform in $N$, $m$ and $K$. The static response bound (3) for $0<m<N/2$ at sufficiently large $N$. The bound (4) on any extraction passing the R33 tests.
- **Conditional.** On A52 §§1–2, A60.1–2, A48 §§2–3, R32, the one-strand invariance of G3–G5 as used in R21 §1, and for (4) on R33.1 and R33.3.
- **Not claimed and not accepted.** A positive half-power bound on the full output of R32.2, vanishing of the first harmonic on the vacuum, and any value of $c$.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then R32–R34 with their reviews, A52 normalisations, A60 §§1–2 and R21 §1. I recomputed the vertical factor to first order, the square-root identity, the cosine bound, the static expansion, the difference sum and the limit (4). Small numerical checks of the trace inequality and of the difference sum passed. They are diagnostics only. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
