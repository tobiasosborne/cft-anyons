# Review of `research/bridge.md`

*Referee Opus 5.5, 14 December 2026. The argument R8 is the Astra coordinator's. The referee checked every interface against [energy.md](../energy.md) (E1, E2), [transport.md](../transport.md) (R2), [virasoro.md](../virasoro.md) (R1 Step 1 and §5), [range.md](../range.md) (R4) and [balance.md](../balance.md) (R5), then wrote the note. None of those files was modified and nothing in `archive/` was used. The typeset proof is Opus's, so a model other than Opus should check it before R8 is accepted, as was done for R2.*

## Verdict

**R8 is correct as a conditional theorem under (S), (W), (F) and (LN).** No step fails. The sketch needed the corrections below, and one consequence was strengthened. The mechanism is unchanged.

## Interface checks

- *Lattice algebra.* The continuity identity $[H_N,E_{k,N}]=\gamma_N(k)P_{k,N}$ is the identity in the proof of R4 with $x=e^{ik\theta}$. It generalises to $[E_k,E_l]=-i\kappa(e^{il\theta}-e^{ik\theta})P_{k+l}$, Lemma 0. The map $h^s=\tfrac12h-\tfrac s2q$ is R4's density with $\alpha=\tfrac12$, $\beta=-\tfrac12$, so $\beta=-2\alpha^2$ holds by construction. $L^+_0+L^-_0=E_0=H$ exactly, whatever the shift of $P_0$. Commutator range $2$ was checked for both mixed and equal chiralities. All of this was also checked numerically (note §6).
- *E1 interface.* At finite $N$ every lattice operator is bounded, so invariance of $\mathcal E_N$ in (C$_R$) is automatic and only the uniform bounds are content. For a profile, $\operatorname{ad}^r_{P_N}$ of $A_{N,p}$ is $\pm\varepsilon\operatorname{ad}^r_{H_N}$ of $E_N(\varphi_k)$ for $r\ge1$. So (C$_\infty$) asks for uniform relative bounds on every iterated commutator of $H_N$ with each fixed Fourier component. Equal offsets make differences exact.
- *Common lifts.* $\Lambda_N=(1+H_N)^{-3}J_N^*(1+H)^3$ is linear, and Lemma 1(a) of E1 with $f(t)=(1-\log t)^{r-3}$ gives $J_NP_N^r\Lambda_Nx\to P^rx$ for $r\le3$. E1(4) then gives strong convergence of words of length at most two, which covers $P_{k,N}$ via $1/\gamma_N(k)$. The degree-three wave residual converges as a form by splitting it into pairings of words of length two. Exponent $5$ is unnecessary.
- *R2 interface.* The proof of R2 uses (L) of R1 only through the commutator range and the bound $O(N)$, and uses locality relative to observables only through its (N). Its (V) is met with $\mathcal D=\mathcal E$, invariant by E1(3) at $R=\infty$. Its (T) is met by Step 3, $H\ge0$ and (F), whose forms converge by R1 Step 1.
- *Vacuum.* $H\Omega=0$ puts $\Omega$ in $\mathcal E$. Positivity and transport kill $L_n\Omega$ for $n\ge1$. The first-mode relation gives $\langle L^s_0\rangle\ge0$ for each $s$, the sum is zero, hence $L^s_{-1}\Omega=0$ and $L^s_0\Omega=0$, and $c=2\|L_{-2}\Omega\|^2$.

## Corrections to the sketch

1. *The meaning of (N).* E1's (N) is *no lost heat*, a condition on the inductive maps relative to $H_N$. R2's (N) is the local net. The sketch used both under one letter. The note keeps E1's (N) inside (S) and calls R2's hypothesis (LN), stated in full.
2. *Heat lifts are already common.* E1(4) applies to any word on the same heat lift, so heat lifts do not treat each $k$ separately. The real obstruction is that $\operatorname{ran}e^{-\tau H}$ is not shown to be invariant under $E_k$, while R1's (V) needs an invariant domain. The polynomial lift on $\mathcal E$ cures exactly this.
3. *$\gamma_N(k)$ is complex.* $\operatorname{Im}\gamma_N(k)=\kappa(1-\cos k\theta)=O(k^2/N)$. So the real part of $P_{k,N}$ mixes both currents $i[H_N,E_N(\cos_k)]$ and $i[H_N,E_N(\sin_k)]$ with $N$-dependent real coefficients, and E2 does not apply verbatim. Its proof of item 4 uses only self-adjointness of each $B_N$, the heat-range core of E2(2) and convergence on heat lifts, and convergent coefficients preserve the last. The note gives this argument, so the resolvent claim is kept.
4. *One central charge.* The sketch left $c^+,c^-$ separate. Lemma 0 gives the exact lattice identity $[E_2,E_{-2}]=2\cos\theta[E_1,E_{-1}]$, and in the limit this forces $c^+=c^-$ with no vacuum. This is R5(a)'s mechanism.
5. *Both extension routes in the sketch are valid.* Imposing (W) and (F) on heat lifts and extending to $\mathcal E$ works, since spectrally bounded vectors lie in $\operatorname{ran}e^{-\tau H}$ and converge in every $P^s$ graph norm, and each word is bounded from that norm by E1(3). The note uses the single polynomial lift because R2 needs it anyway.

## Doubts flagged, not resolved

- The scale of $h$ is fixed by (W), since the double commutator is cubic in $h$ and $E_k$ linear. Positivity of $H_N$ fixes the shift $e_N$ only up to a nonnegative constant, while (F) fixes the limiting shifts. Their agreement is a real condition.
- (S) requires lower bounds on the deformed Hamiltonians $H_N\pm\varepsilon E_N(\varphi_k)$ with bounded offsets. No lattice model, categorical or free, has been checked against (S), (W), (F) or (LN).
- The half-$E_8$ diagnostic is necessary only and conditional on H7. Its constants were rederived. $\alpha\beta=-\tfrac14$ gives $T_N\to-c/(12\pi)$, equal to $-2/(3\pi)$ at $c=8$. The width bound $\|[A,B]\|\le\tfrac12\sigma(A)\sigma(B)$ follows by centring both operators, and it gives $\sigma(T)\ge(4/(3\pi))^{1/3}\approx0.7515$.

## Integration check

Astra checked the written proof after Opus independently rederived the original argument. In Step 3 products of up to three letters can be tested by moving one to the other vector. The factor $\gamma_N(k)$ tends to $k$, with the inverse only needed at $N>|k|$. In Step 5 mixed terms vanish by R2. The same-chirality contributions differ because the other mode has index $-m$. The lattice sine identity cancels the zero-mode terms, leaving $(c^+-c^-)/2=0$. In Step 6 the coefficients of the symmetric parts converge, and each summand converges on a common heat lift. E2 applies to the limiting coefficients and provides the core. The uniform resolvent bound then gives the conclusion for the changing coefficients as well. R8 is accepted under its four stated hypotheses.
