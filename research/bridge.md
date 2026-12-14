# From one energy density to two Virasoro actions

*14 December 2026. Argument by the Astra coordinator, typeset and refereed by Opus 5.5. [Review and scope](reviews/bridge.md).*

**Question.** One nearest-neighbour energy density gives Fourier modes of the energy and, through its time derivative, of the momentum. Which estimates on this one density make these modes converge to two commuting Virasoro actions?

## 1. Setting

**Lattice.** Keep the inductive system of [energy.md](energy.md) §1. Mesh $n$ is a ring of $N=N_n\to\infty$ cells with space $\mathcal H_N$ and isometry $J_N\colon\mathcal H_N\to\mathcal H$. Put $\theta=2\pi/N$ and $\kappa=N/(2\pi)$. Let the nearest-neighbour densities $h_j$, $j\in\mathbb Z/N$, act on cells $j,j+1$ and be self-adjoint on $\mathcal H_N$ with $\|h_j\|\le C$ and $[h_j,h_l]=0$ at cyclic distance greater than $1$, and let $N\ge6$.

**Modes.** Put $q_j=i[h_j,h_{j+1}]$ and, with real shifts $e_N,p_N$,
$$E_{k,N}=\kappa\sum_je^{ik\theta j}h_j+\delta_{k,0}e_N,\qquad P_{k,N}=\kappa\sum_je^{ik\theta j}q_j+\delta_{k,0}p_N,\qquad L^s_{m,N}=\tfrac12\big(E_{sm,N}-sP_{sm,N}\big).$$
Here $H_N=E_{0,N}\ge0$ and $H_N=L^+_{0,N}+L^-_{0,N}$. Up to a scalar, $L^s_{m,N}=\kappa\sum_je^{is\theta mj}h^s_j$ with $h^s_j=\tfrac12h_j-\tfrac s2q_j$. This is the density of [range.md](range.md) with $e=h$, $\alpha=\tfrac12$ and $\beta=-\tfrac12$. No coefficient depends on $m$, and all lattice operators are bounded.

**Lemma 0 [R].** For all $k,l$,
$$[E_{k,N},E_{l,N}]=-i\kappa\big(e^{il\theta}-e^{ik\theta}\big)\big(P_{k+l,N}-\delta_{k+l,0}\,p_N\big).$$
Hence $[H_N,E_{k,N}]=\gamma_N(k)P_{k,N}$ with $\gamma_N(k)=-i\kappa(e^{ik\theta}-1)\to k$, and $[E_{2,N},E_{-2,N}]=2\cos\theta\,[E_{1,N},E_{-1,N}]$.

*Proof.* In $\kappa^2\sum_{j,j'}e^{ik\theta j+il\theta j'}[h_j,h_{j'}]$ only $j'=j\pm1$ survive. Shift $j\to j+1$ in the terms with $j'=j-1$ and use $[h_j,h_{j+1}]=-iq_j$. For $l=-k=-m$ the coefficient is $-2\kappa\sin m\theta$, and $\sin2\theta=2\cos\theta\sin\theta$. $\square$

So $h^s$ has commutator range $2$ and $\ell^s_{j,N}=\kappa h^s_j$ obeys $\|\ell^s_{j,N}\|\le N(C+2C^2)/(4\pi)$.

**Profiles.** The strip index set contains $p=0$ with $A_{N,0}=H_N$. For each $k\ge1$, $\varphi\in\{\cos,\sin\}$ and sign $\pm$ it contains
$$A_{N,(k,\varphi,\pm)}=H_N\pm\varepsilon_{k,\varphi}E_N(\varphi_k)+b_{k,\varphi,N},\qquad E_N(\varphi_k)=\kappa\sum_j\varphi(k\theta j)h_j,$$
and $A_{N,(P,\pm)}=H_N\pm\varepsilon_PP_{0,N}+b_{P,N}$. Each $\varepsilon>0$ is independent of $N$ and both signs share one real offset. Differences then give $E_N(\varphi_k)$ and $P_{0,N}$ exactly, and $E_{\pm k,N}=E_N(\cos_k)\pm iE_N(\sin_k)$.

**Lifts.** Write $P_N=1+H_N$ for the energy weight, distinct from the doubly indexed current $P_{k,N}$. With $P=\mathbf 1+H$ and $\mathcal E=\bigcap_r\operatorname{Dom}P^r$ as in E1, put
$$\Lambda_Nx=(\mathbf 1+H_N)^{-3}J_N^*(\mathbf 1+H)^3x,\qquad x\in\mathcal E .$$

**Hypotheses.**

- **(S) Strips.** Hypotheses (M), (N) and (C$_R$) of [energy.md](energy.md) hold for this family with $R=\infty$. Here (N) is *no lost heat*. Positivity of every $A_{N,p}$, the uniform bounds on all iterated commutators with $H_N$ and the existence of the strip limits are genuine conditions on $h$.
- **(W) Wave equation.** For $x,y\in\mathcal E$ and $k\ne0$, $\langle\Lambda_Ny,([H_N,[H_N,E_{k,N}]]-k^2E_{k,N})\Lambda_Nx\rangle\to0$ and $\langle\Lambda_Ny,[H_N,P_{0,N}]\Lambda_Nx\rangle\to0$.
- **(F) First-mode normalisation.** $\langle\Lambda_Ny,([L^s_{1,N},L^s_{-1,N}]-2L^s_{0,N})\Lambda_Nx\rangle\to0$ for both $s$.
- **(LN) Cross-scale local net.** This is hypothesis (N) of [transport.md](transport.md), renamed to avoid a clash with E1. There are von Neumann algebras $\mathcal M(I)$ on $\mathcal H$, one for each arc $I$, with $\mathcal M(I)\subset\mathcal M(J)'$ whenever $\bar I\cap\bar J=\emptyset$ and $\big(\bigcup_I\mathcal M(I)\big)'=\mathbb C\mathbf 1$. If $\operatorname{supp}g$ is a compact subset of $I$, every weak limit point of $J_NC^s_N(g)J_N^*$ lies in $\mathcal M(I)$, where $C^s_N(g)=\sum_{j,l}g(l/N)(e^{is\theta(j-l)}-1)^3[\ell^s_{j,N},\ell^s_{l,N}]$.

Commutation at a single level does not give (LN). Section 4 of [transport.md](transport.md) derives it from commutation across levels plus irreducibility, for $h_j$ supported on the sites $j,j+1$.

## 2. Result

**R8 [reviewed].** Assume (S), (W), (F) and (LN).

1. For all $k,m,s$ and $x\in\mathcal E$ the vectors $J_NE_{k,N}\Lambda_Nx$, $J_NP_{k,N}\Lambda_Nx$ and $J_NL^s_{m,N}\Lambda_Nx$ converge. The limits $E_k,P_k,L^s_m$ map $\mathcal E$ into itself, $(L^s_m)^*\supset L^s_{-m}$ on $\mathcal E$, and on $\mathcal E$
$$[H,E_k]=kP_k,\qquad[H,P_k]=kE_k,\qquad[H,L^s_m]=-mL^s_m .$$
2. There is one real $c$ such that on $\mathcal E$
$$[L^s_m,L^s_n]=(m-n)L^s_{m+n}+\tfrac c{12}(m^3-m)\delta_{m+n,0},\qquad[L^+_m,L^-_n]=0 .$$
3. For fixed $s,m$ let $B$ be $\tfrac12(L^s_m+L^s_{-m})$ or $\tfrac i2(L^s_{-m}-L^s_m)$ on $\mathcal E$ and $B_N$ its lattice version. Then $B$ is essentially self-adjoint on $\mathcal E$ and $J_N(B_N-z)^{-1}J_N^*\to(\overline B-z)^{-1}$ strongly for $z\notin\mathbb R$.
4. If a unit vector $\Omega$ has $H\Omega=0$, then $\Omega\in\mathcal E$, $L^s_n\Omega=0$ for $n\ge-1$ and both $s$, and $c=2\|L^s_{-2}\Omega\|^2\ge0$.

## 3. Proof

**Step 1. Lifts.** For $r\le3$, $P_N^r\Lambda_Nx=f_r(e^{-H_N})J_N^*P^3x$ with $f_r(t)=(1-\log t)^{r-3}$, extended continuously to $[0,1]$ by $f_r(0)=0$ for $r<3$ and $f_3(0)=1$. Lemma 1(a) of E1 gives $J_NP_N^r\Lambda_Nx\to P^rx$. So $J_N\Lambda_Nx\to x$ and $\sup_N\|P_N^3\Lambda_Nx\|<\infty$, and E1(4) with $k\le2$ makes every word of length at most two in the $A_{N,p}$ converge strongly on $\Lambda_Nx$ to the composed limit. A word of length three paired with $\Lambda_Ny$ is a pairing of two words of length at most two, because lattice adjoints are exact. So it converges as a form.

**Step 2. Modes.** Differences give $E_N(\varphi_k)\to E(\varphi_k)$ and $P_{0,N}\to P_0$ on lifts, hence $E_{k,N}\Lambda_Nx\to E_kx$. For fixed $k\ne0$ and $N>|k|$, Lemma 0 writes $P_{k,N}=\gamma_N(k)^{-1}(H_NE_{k,N}-E_{k,N}H_N)$, two words of length two with convergent coefficients, so $P_{k,N}\Lambda_Nx\to P_kx:=k^{-1}[H,E_k]x$. By E1(3) with $R=\infty$ each $A_p$ maps $\mathcal E$ into $\mathcal E$, and so do all limits. Since $(L^s_{m,N})^*=L^s_{-m,N}$, Step 1 of R1 in [virasoro.md](virasoro.md) gives the adjoint relation and convergence of every commutator form $\langle\Lambda_Ny,[L_{m,N},L_{n,N}]\Lambda_Nx\rangle$.

**Step 3. Transport.** $[H,E_k]=kP_k$ holds by definition for $k\ne0$ and trivially for $k=0$. By Step 1 the form in (W) converges to $\langle y,([H,[H,E_k]]-k^2E_k)x\rangle$, using invariance of $\mathcal E$, symmetry of $H$ and $E_k^*\supset E_{-k}$. So $[H,P_k]=kE_k$ for $k\ne0$, and (W) gives $[H,P_0]=0$. Then
$$[H,L^s_m]=\tfrac12\big(smP_{sm}-s\cdot smE_{sm}\big)=-mL^s_m .$$

**Step 4. Two Virasoro actions.** The hypotheses of R2 hold with $\mathcal D=\mathcal E$. Its proof uses (L) of R1 only through range $2$ and the bound $\|\ell^s_{j,N}\|=O(N)$, both shown above. (V) is Steps 1 and 2, and (N) is (LN). For (T), $H\ge0$ comes from E1, transport from Step 3, and $[L^s_1,L^s_{-1}]=2L^s_0$ from (F) and Step 2. R2 gives the relations with constants $c^\pm$.

**Step 5. One central charge.** Since $E_m=L^+_m+L^-_{-m}$, the forms of both sides of the last identity of Lemma 0 converge on lifts. In the limit
$$4(L^+_0-L^-_0)+\tfrac12(c^+-c^-)=2\cdot2(L^+_0-L^-_0),$$
so $c^+=c^-$. This is the mechanism of R5(a) in [balance.md](balance.md), here without a vacuum.

**Step 6. Resolvents.** $B_N$ is a real combination of the $A_{N,p}$ and of currents $i[H_N,A_{N,q}]$ whose coefficients converge, being built from $1/\varepsilon$ and from real and imaginary parts of $1/\gamma_N(\pm sm)$. The imaginary part of $\gamma_N(k)$ is $\kappa(1-\cos k\theta)=O(k^2/N)$, so E2 does not apply verbatim. Its proof does. $B$ is the combination with limiting coefficients, so E1(5) makes it essentially self-adjoint on $\mathcal E$ and E2(2) makes $\operatorname{ran}e^{-\tau H}$ a core. Each $B_N$ is bounded and self-adjoint. On heat lifts E2(3) gives convergence of each term, and bounded terms times vanishing coefficient differences tend to zero, so $J_NB_Nx_N\to By$. The proof of E2(4) uses only these three facts.

**Step 7. Vacuum.** $P^r\Omega=\Omega$, so $\Omega\in\mathcal E$. For $n\ge1$ transport gives $HL^s_n\Omega=-nL^s_n\Omega$ and $0\le\langle L^s_n\Omega,HL^s_n\Omega\rangle=-n\|L^s_n\Omega\|^2$, so $L^s_n\Omega=0$. Then $2\langle\Omega,L^s_0\Omega\rangle=\langle\Omega,[L^s_1,L^s_{-1}]\Omega\rangle=\|L^s_{-1}\Omega\|^2\ge0$, and the two expectations add to $\langle\Omega,H\Omega\rangle=0$. So $L^s_{-1}\Omega=0$ and $2L^s_0\Omega=[L^s_1,L^s_{-1}]\Omega=0$. Finally $\|L^s_{-2}\Omega\|^2=\langle\Omega,[L^s_2,L^s_{-2}]\Omega\rangle=c/2$. $\square$

## 4. Half-$E_8$ diagnostic

Take the closed chain of [virasoro.md](virasoro.md) §5 and $h_j=T_j$ for one self-adjoint $T\in\operatorname{End}_{\mathcal C}(X^{\otimes2})\cong M_4\oplus M_9\oplus M_{14}\oplus M_6$. Then $\|h_j\|\le\|T\|$ and $[h_j,h_l]=0$ at cyclic distance at least $2$ by the locality shown there, so §1 applies. The scale of $T$ is not free. Replacing $h$ by $\lambda h$ multiplies the double commutator in (W) by $\lambda^3$ and $E_k$ by $\lambda$.

Let $\Omega$ be as in R8(4) and $\Omega_N$ its normalised lift $\Lambda_N\Omega/\|\Lambda_N\Omega\|$, or a normalised heat lift. By Step 2 the expectations of [balance.md](balance.md) obey $f^s_N(1)\to0$, $f^s_N(2)\to c/2$ and $M_N(m)\to0$. R5(b) with $\alpha\beta=-\tfrac14$, which satisfies $\beta=-2\alpha^2$ of R4, gives
$$\frac1N\sum_j\big\langle\Omega_N,[h_{j+2},[h_j,h_{j+1}]]\Omega_N\big\rangle\longrightarrow-\frac c{12\pi}.$$
For Bischoff's comparator H7 of [half-e8-channel.md](half-e8-channel.md), $c=8$, the limit is $-2/(3\pi)\approx-0.212$. Let $\sigma(T)$ be the width of the spectrum of $T$. For self-adjoint $A,B$ one has $\|[A,B]\|\le\tfrac12\sigma(A)\sigma(B)$, so the double commutator has norm at most $\tfrac12\sigma(T)^3$ and $c\le6\pi\sigma(T)^3$. The value $c=8$ needs $\sigma(T)\ge\big(4/(3\pi)\big)^{1/3}\approx0.75$. Failure rules out the stated normalisation and vacuum limit for that seed. Passing leaves the strip and transport estimates open.

## 5. Scope and what remains [O]

- This is not a CFT proof. No state is constructed, since $\Omega$ is assumed. No sectors are recovered. (LN) is assumed rather than derived from the categorical net and its refinement maps. The strip, wave and normalisation estimates are assumed rather than proved.
- This proof does not address integration to $\mathrm{Diff}(S^1)$, positivity of each $L^s_0$ separately, or the spectrum of $H$ beyond E1.
- (C$_R$) at all orders is used only for invariance of $\mathcal E$. With $2\le R<\infty$ Steps 1 to 3 survive on $\operatorname{Dom}P^3$, but R1 needs an invariant domain.
- To fulfil R8 for a given $h$ one needs an inductive system along which low-energy vectors keep bounded energy, uniform relative bounds of every $\operatorname{ad}^r_{H_N}$ of the energy profiles and of $P_{0,N}$ by $\mathbf 1+H_N$ together with lower bounds on the deformed Hamiltonians, the two residuals on lifts, and commutation across levels with irreducibility. The positivity shift $e_N$ and the limiting shifts fixed by (F) must agree.

## 6. Exact checks

[The cyclic algebra tests](../tests/test_modes.py) check signs, phases and the wraparound in the lattice identities. They make no assertion about the limit.

## References

- [energy.md](energy.md), Lemma 1(a), E1 parts 3 to 5 and E2 items 2 to 4.
- [transport.md](transport.md), R2 and §4 for (LN).
- [virasoro.md](virasoro.md), R1 Step 1 and §5 for the half-$E_8$ chain.
- [range.md](range.md), R4 for the normalisation. [balance.md](balance.md), R5(a) and R5(b).
- [half-e8-channel.md](half-e8-channel.md), H7 for the comparator $c=8$.
