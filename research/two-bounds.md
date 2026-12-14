# Two energy bounds and the common domain

*14 December 2026. [Review and scope](reviews/two-bounds.md).*

**Question.** [R2](transport.md) needs one invariant dense domain with one-mode convergence and transport. [E1](energy.md) at $R=2$ gives strong convergence of words of degree $\le2$ on lifts, but no invariance of $\mathcal E$. Can the second-order wave equation, tested as a form, supply the domain, with no estimate beyond degree two?

## 1. Setting and hypotheses

On the $N$-cell circle let $\kappa=N/(2\pi)$, $\theta=2\pi/N$. The $h_j$ are self-adjoint, $\|h_j\|\le C$, supported on sites $j,j+1$, with $[h_j,h_l]=0$ for cyclic distance $>1$. Put $q_j=i[h_j,h_{j+1}]$ and
$$E_{k,N}=\kappa\sum_je^{ik\theta j}h_j,\quad P_{k,N}=\kappa\sum_je^{ik\theta j}q_j,\quad L^s_{m,N}=\tfrac12\big(E_{sm,N}-sP_{sm,N}\big),$$
with a real scalar added to $E_{0,N}$ and optionally to $P_{0,N}$, and $H_N=E_{0,N}\ge0$. Then $L^s_{m,N}=\sum_j\omega^{smj}\ell^s_{j,N}+\delta_{m,0}a^s_N$, $\omega=e^{i\theta}$, with $\ell^s_{j,N}=\frac\kappa2(h_j-sq_j)$. So $\|\ell^s_{j,N}\|\le N(C+2C^2)/(4\pi)$, the range is $2$, and $(L^s_{m,N})^*=L^s_{-m,N}$. This is (L) of [virasoro.md](virasoro.md) with the $R4$ values $\alpha=\tfrac12$, $\beta=-2\alpha^2$ ([range.md](range.md)).

**(I) Exact identity.** For fixed $k\ne0$ and $N>|k|$, $[H_N,E_{k,N}]=\gamma_N(k)P_{k,N}$ with $\gamma_N(k)=-i\kappa(e^{ik\theta}-1)=k+O(N^{-1})$. This is R4's identity: nearest-neighbour locality and a cyclic shift give $[\sum_le_l,\sum_jx^je_j]=(x-1)\sum_jx^j[e_j,e_{j+1}]$.

**Hypotheses.** All are strong, and none is derived here.

- **(H1) Framework.** $\mathcal H_N$ are the spaces of E1, with isometries $J_N\colon\mathcal H_N\to\mathcal H$ forming an inductive limit, and the lattice operators act on them.
- **(H2) Positive profiles.** For each $k\ge1$ and $f\in\{\cos k\theta j,\sin k\theta j\}$ put $E_N(f)=\kappa\sum_jf(j)h_j$. There are $\varepsilon_f>0$ and offsets $b_{f,N}$, the same for both signs, with
$$A_{N,f,\pm}=H_N\pm\varepsilon_fE_N(f)+b_{f,N}\mathbf 1\ \ge0 ,$$
and likewise $A_{N,\mathrm P,\pm}=H_N\pm\varepsilon_PP_{0,N}+b_{P,N}\mathbf 1\ge0$. With $A_{N,0}=H_N$ these are strips in E1. Assume (M), (N) and (C$_2$) for each, with constants per profile independent of $N$. Only $r\le2$ is used, in the form $\|\operatorname{ad}^r_{H_N}(E_N(f))z\|\le c\|(1+H_N)z\|$.
- **(H3) Residuals.** For $x,y\in\mathcal E$ and their lifts (§2), as $N\to\infty$:
  - (R$_k$), for each $k\ne0$: $\langle y_N,([H_N,[H_N,E_{k,N}]]-k^2E_{k,N})x_N\rangle\to0$;
  - (R$_0$): $\langle y_N,[H_N,P_{0,N}]x_N\rangle\to0$;
  - (R$_1^s$), for $s=\pm$: $\langle y_N,([L^s_{1,N},L^s_{-1,N}]-2L^s_{0,N})x_N\rangle\to0$.
- **(H4) Locality.** (N) of [transport.md](transport.md) for the third-difference averages $T^s_N(g)$, including irreducibility of the net.

## 2. Result

**Theorem R9 (reviewed).** Assume (H1)–(H4). Let $\mathcal E=\bigcap_r\operatorname{Dom}(1+H)^r$. Then $L^s_m$ (defined in Step 2) maps $\mathcal E$ into $\mathcal E$, and on $\mathcal E$
$$H=L^+_0+L^-_0\ge0,\quad [H,L^s_m]=-mL^s_m,\quad [L^s_1,L^s_{-1}]=2L^s_0,\quad (L^s_m)^*\supset L^s_{-m}.$$
So R2 applies with $\mathcal D=\mathcal E$: there are real $c^\pm$ with two commuting Virasoro algebras of central charges $c^s=2a^s$ on $\mathcal E$.

## 3. Proof

**Step 1. Lifts.** For $x\in\mathcal E$ put $y=(1+H)^3x$ and $x_N=(1+H_N)^{-3}J_N^*y$. With $T_N=e^{-H_N}$ one has $x_N=g(T_N)J_N^*y$ for $g(t)=(1-\log t)^{-3}\in C[0,1]$, $g(0)=0$. Lemma 1(a) of E1 gives $J_Nx_N\to x$. Likewise $J_NH_Nx_N\to Hx$, by $(-\log t)(1-\log t)^{-3}$. Also $\|(1+H_N)^3x_N\|\le\|y\|$.

**Step 2. Modes.** E1(4) with $R=2$ applies to $x_N$ and to the strips of (H2). Offsets cancel, since $A_{N,f,+}-A_{N,f,-}=2\varepsilon_fE_N(f)$. So $J_NE_N(f)x_N\to E(f)x:=(A_{f,+}-A_{f,-})x/(2\varepsilon_f)$, which is defined because $\mathcal E\subset\operatorname{Dom}A_p$. The same holds for $P_0$. Set $E_k=E(\cos)+iE(\sin)$. By (I), $P_{k,N}x_N=\gamma_N^{-1}(H_NE_{k,N}-E_{k,N}H_N)x_N$ is a combination of degree-two words, so $J_NP_{k,N}x_N\to P_kx:=k^{-1}(HE_k-E_kH)x$ for $k\ne0$. Define $L^s_m:=\frac12(E_{sm}-sP_{sm})$ on $\mathcal E$, with $E_0=H$ and the limit $P_0$. Then $J_NL^s_{m,N}x_N\to L^s_mx$. Taking limits of $\langle L_{-m,N}y_N,z_N\rangle=\langle y_N,L_{m,N}z_N\rangle$ gives $\langle L^s_{-m}y,z\rangle=\langle y,L^s_mz\rangle$ for $y,z\in\mathcal E$. Nothing yet says $L^s_mx\in\mathcal E$. The energy estimates alone only place the two-letter outputs in $\operatorname{Dom}(1+H)$.

**Step 3. Transport as forms.** Fix $x,y\in\mathcal E$, $k\ne0$. By (I), exactly,
$$\langle H_Ny_N,E_{k,N}x_N\rangle-\langle E_{-k,N}y_N,H_Nx_N\rangle=\gamma_N\langle y_N,P_{k,N}x_N\rangle .$$
The left side uses only single-generator limits, so
$$\langle Hy,E_kx\rangle-\langle E_{-k}y,Hx\rangle=k\langle y,P_kx\rangle.\tag{a}$$
Next $\langle y_N,[H_N,P_{k,N}]x_N\rangle=\langle H_Ny_N,P_{k,N}x_N\rangle-\langle P_{-k,N}y_N,H_Nx_N\rangle$, since $P_{k,N}^*=P_{-k,N}$. Both pairings converge by Step 2. Since $[H_N,[H_N,E_{k,N}]]=\gamma_N[H_N,P_{k,N}]$ and $\gamma_N\to k$ (the error $(k^2-k\gamma_N)\langle y_N,E_{k,N}x_N\rangle$ vanishes in the limit), (R$_k$) gives
$$\langle Hy,P_kx\rangle-\langle P_{-k}y,Hx\rangle=k\langle y,E_kx\rangle.\tag{b}$$
This is the wave equation $[H,P_k]=kE_k$ as a form. It needs no degree-three word. Now put $k=sm$ and form $\frac12[(\mathrm a)-s(\mathrm b)]$. As $sk=m$,
$$\langle Hy,L^s_mx\rangle-\langle L^s_{-m}y,Hx\rangle=-m\langle y,L^s_mx\rangle .$$
For $m=0$ the same holds by (R$_0$), because the $H$-part cancels by self-adjointness.

**Step 4. Domain invariance.** By the adjoint relation and $Hx\in\mathcal E$, Step 3 reads
$$\langle Hy,L^s_mx\rangle=\langle y,L^s_m(H-m)x\rangle\qquad(x,y\in\mathcal E).$$
$\mathcal E$ is a core for the self-adjoint $H$ (E1, Step 1), so the identity extends to all $y\in\operatorname{Dom}H$. Hence $L^s_mx\in\operatorname{Dom}H^*=\operatorname{Dom}H$ and $HL^s_mx=L^s_m(H-m)x$. Induct on $r$. If $L^s_mx'\in\operatorname{Dom}H^r$ for all $x'\in\mathcal E$, then $HL^s_mx=L^s_m(H-m)x\in\operatorname{Dom}H^r$ because $(H-m)x\in\mathcal E$. So $L^s_mx\in\operatorname{Dom}H^{r+1}$. Thus $L^s_m\mathcal E\subset\mathcal E$ and $[H,L^s_m]=-mL^s_m$ on $\mathcal E$.

**Step 5. First-mode relation and R2.** On lifts, $\langle y_N,[L_{1,N},L_{-1,N}]x_N\rangle=\langle L_{-1,N}y_N,L_{-1,N}x_N\rangle-\langle L_{1,N}y_N,L_{1,N}x_N\rangle$. Its limit is $\langle L_{-1}y,L_{-1}x\rangle-\langle L_1y,L_1x\rangle=\langle y,[L_1,L_{-1}]x\rangle$, using invariance and the adjoint relation. By (R$_1^s$) this equals $2\langle y,L_0x\rangle$, so $[L^s_1,L^s_{-1}]=2L^s_0$ on $\mathcal E$. Now (V), (T) and (N) of R2 hold with $\mathcal D=\mathcal E$, $\Lambda_Nx=x_N$ and $H\ge0$. $\square$

**Consequences.** The energy sum $E_m=L^+_m+L^-_{-m}$ has the nearest-neighbour commutator identity in [R8, Lemma 0](bridge.md). Its matrix elements pass to the limit by the same adjoint argument. Step 5 of R8 thus gives $c^+=c^-$ without assuming a vacuum. The first commutator estimate in E1(3) also gives the individual bounds $\|L_m^s x\|\le C_m\|(1+H)x\|$ on $\mathcal E$. Indeed, each mode is a fixed finite sum of strip generators and their first commutators with $H$. This supplies all hypotheses of [R10](chiral-energy.md).

## 4. Ground vector (optional)

Suppose $\Omega\in\mathcal E$ is a unit vector with $H\Omega=0$. Then $HL_m\Omega=-mL_m\Omega$, and positivity of $H$ gives $L^s_m\Omega=0$ for $m\ge1$. Next $\|L^s_{-1}\Omega\|^2=\langle\Omega,[L^s_1,L^s_{-1}]\Omega\rangle=2\langle\Omega,L^s_0\Omega\rangle$. The sum over $s$ is $2\langle\Omega,H\Omega\rangle=0$, so $L^s_{-1}\Omega=0$, and then $L^s_0\Omega=\frac12L^s_1L^s_{-1}\Omega=0$. Hence $c^s=2\|L^s_{-2}\Omega\|^2$. For the half-$E_8$ comparator H7 of [half-e8-channel.md](half-e8-channel.md), $c=8$ means $\|L_{-2}\Omega\|^2=4$. This is conditional and **not realised** here.

## 5. Scope

**Not claimed [O].** No lattice model, categorical or free, is shown to satisfy (H1)–(H4). Products of closures, exponentiation and resolvent statements (E2) are not used. The open step is to derive the residuals (H3) and the strip estimates (H2) from categories.

**Hard assumptions, flagged.**

- **The zero-mode profile.** Suppose $H_N\Omega_N=0$ on unit vectors. Applying the order-zero bound in (H2) to both signs and taking their difference gives $\|P_{0,N}\Omega_N\|=O(1)$. Therefore $\operatorname{Var}_{\Omega_N}(\sum_j q_j)=O(N^{-2})$, since constant shifts do not change the variance and $\kappa=N/(2\pi)$. This is a stringent test on the unscaled total current. No clustering estimate is assumed.
- **Shifts.** Fixing the shifts $a^s_N$ by (R$_1^s$) and by $H_N\ge0$ are two conditions on one scalar sum, not automatically compatible.
- **Locality (H4).** This is the other major unproved hypothesis.

## References

- [energy.md](energy.md): E1(3), E1(4) and Step 1 (core, lifts).
- [transport.md](transport.md): R2, hypotheses (V), (T), (N).
- [range.md](range.md): R4, the identity (I) and $\beta=-2\alpha^2$.
