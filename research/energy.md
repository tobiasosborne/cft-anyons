# Energy strips and their continuum generators

*Research note, 14 December 2026. Variant from the Astra prover, typeset by Opus and repaired after an independent referee pass by Sonnet 5.5 (`research/reviews/energy.md`). Tags are **[R]** result with proof here, **[O]** open claim and **[N]** diagnostic. Companion to `notes/overview.md`, section "First question".*

**Question.** Suppose each mesh carries exact Euclidean strips of variable thickness. Which uniform lattice estimates make the strip generators converge to closed continuum generators, make their low-degree products converge, and make fixed real combinations essentially self-adjoint on a common core with strong resolvent convergence of the lattice combinations?

The open problem is to derive these estimates from a local lattice rule and establish the Virasoro relations. The [bounded-strip criterion](strips.md) gives another route when one can estimate short-time differences directly.

## 1. Setting and hypotheses

**Spaces.** Let $\mathcal H$ be the inductive limit of Hilbert spaces $\mathcal H_n$ along isometries $V_{n+1,n}\colon\mathcal H_n\to\mathcal H_{n+1}$, with isometries $J_n\colon\mathcal H_n\to\mathcal H$, $J_{n+1}V_{n+1,n}=J_n$ and projections $e_n=J_nJ_n^*\uparrow\mathbf 1$ strongly. Note $J_n^*J_n=\mathbf 1$. The $\mathcal H_n$ may be GNS spaces of the compatible limiting states of the overview rather than raw lattice spaces. Whether lattice strips act on those GNS spaces is part of the hypotheses below and is not a consequence **[O]**.

**Strips.** For each lapse label $p$ in an index set containing $0$ there is a self-adjoint $A_{n,p}\ge0$ on $\mathcal H_n$ with strip $S_{n,p}(t)=e^{-tA_{n,p}}$. The label $p=0$ is the constant lapse and $H_n:=A_{n,0}$ is the mesh-$n$ Hamiltonian, an operator on $\mathcal H_n$. Put $P_n=\mathbf 1+H_n$ and $\mathcal E_n=\bigcap_{r\ge1}\operatorname{Dom}P_n^r$. The map $p\mapsto A_{n,p}$ is **not** assumed affine.

**(M) Strip limits.** For each $p$, $J_nS_{n,p}(1)J_n^*\to X_p$ strongly. A sufficient condition is $\sum_n\|(J_{n+1}S_{n+1,p}(1)J_{n+1}^*-J_nS_{n,p}(1)J_n^*)\xi\|<\infty$ for $\xi$ in a fixed dense set, together with uniform boundedness. Each $X_p$ is a positive contraction as a strong limit of such.

**(N) No lost heat.** For $\xi$ in a dense subset of $\mathcal H$,
$$\lim_{h\downarrow0}\liminf_{n\to\infty}\langle J_n^*\xi,e^{-hH_n}J_n^*\xi\rangle=\|\xi\|^2 .$$
The inner quantity is monotone in $h$, so dyadic $h$ suffice. A sufficient condition is $J_n^*\xi\in\operatorname{Dom}H_n^{1/2}$ with $\sup_n\langle J_n^*\xi,H_nJ_n^*\xi\rangle<\infty$, because $1-e^{-ha}\le ha$.

**(C$_R$) Uniform commutator bounds.** Fix $R\ge1$, possibly $R=\infty$. For every $p$ and $n$ one has $A_{n,p}\mathcal E_n\subset\mathcal E_n$ and
$$\|\operatorname{ad}_{P_n}^r(A_{n,p})z\|\le c_{r,p}\|P_nz\|,\qquad z\in\mathcal E_n,\ 0\le r\le R,$$
with $c_{r,p}$ independent of $n$. Here $\operatorname{ad}_{P}^r(A)z=\sum_{j=0}^r\binom rj(-1)^jP^{r-j}AP^jz$, which is the $r$-fold commutator with $P$ and makes sense on $\mathcal E_n$ because $A_{n,p}$ and $P_n$ preserve it. No claim is made that (C$_R$) follows from reflection positivity or any other positivity. Whether the reference states are exact coherent pullbacks and whether reference vectors are ground states of $H_n$ are separate questions and are not used.

## 2. Statements

**Proposition E1 [R, reviewed by Sonnet 5.5, see `research/reviews/energy.md`].** Assume (M), (N) and (C$_R$) with $R\ge1$. Then the following hold.

1. $\ker X_0=0$. Put $H=-\log X_0\ge0$, $P=\mathbf 1+H$ and $\mathcal E=\bigcap_{s\ge1}\operatorname{Dom}P^s$.
2. For every $p$, $\ker X_p=0$. Put $A_p=-\log X_p\ge0$. Then $A_0=H$, $X_p^h=e^{-hA_p}$ and $J_nS_{n,p}(h)J_n^*\to e^{-hA_p}$ strongly for $h>0$. Moreover $J_ne^{itA_{n,p}}J_n^*\to e^{itA_p}$ strongly, uniformly for $t$ in compact subsets of $\mathbb R$.
3. For integers $0\le s\le R$ one has $A_p\operatorname{Dom}P^{s+1}\subset\operatorname{Dom}P^s$ and $\|P^sA_px\|\le C_{s,p}\|P^{s+1}x\|$ with $C_{s,p}=\sum_{r\le s}\binom sr c_{r,p}$. For $0\le r\le R$ and $x\in\mathcal E$ the vector $\operatorname{ad}^r_P(A_p)x:=\sum_j\binom rj(-1)^jP^{r-j}A_pP^jx$ is defined and $\|\operatorname{ad}^r_P(A_p)x\|\le c_{r,p}\|Px\|$.
4. Let $1\le k\le R$ and $x_n\in\mathcal H_n$ with $J_nx_n\to x$ and $\sup_n\|P_n^{k+1}x_n\|<\infty$. Then $x$ lies in the domain of the composition $A_{p_1}A_{p_2}\cdots A_{p_k}$ of closed operators and $J_nA_{n,p_1}\cdots A_{n,p_k}x_n\to A_{p_1}\cdots A_{p_k}x$.
5. Every finite real combination $B=\sum_p\beta_pA_p$ is essentially self-adjoint on $\mathcal E$ with $\operatorname{Dom}P\subset\operatorname{Dom}\overline B$. If $R\ge2$ the same holds when $B$ also contains finitely many terms $\gamma_q\,i[H,A_q]$ with $\gamma_q\in\mathbb R$, where $[H,A_q]x:=(HA_q-A_qH)x$ for $x\in\mathcal E$.

*Heat lifts.* For $\tau>0$ and $\xi\in\mathcal H$ the *heat lift* of $y=e^{-\tau H}\xi$ is $x_n=e^{-\tau H_n}J_n^*\xi\in\mathcal E_n$. Step 1 shows $J_nP_n^sx_n\to P^sy$ for every real $s\ge0$, so heat lifts satisfy the hypothesis of part 4 for every $k$.

**Proposition E2 [R, reviewed by Sonnet 5.5, see [the audit](reviews/energy.md)].** Assume (M), (N) and (C$_R$) with $R\ge1$. Let $\beta_p\in\mathbb R$ be finitely many coefficients independent of $n$ and, when $R\ge2$, let $\gamma_q\in\mathbb R$ likewise. Put
$$B_n=\sum_p\beta_pA_{n,p}+\sum_q\gamma_q\,i[H_n,A_{n,q}]\quad\text{on }\mathcal E_n,$$
and let $B$ be the same combination of the $A_p$ and $i[H,A_q]$ on $\mathcal E$. Then the following hold.

1. Each $B_n$ is essentially self-adjoint on $\mathcal E_n$, with $\operatorname{Dom}P_n\subset\operatorname{Dom}\overline{B_n}$.
2. For every $\tau>0$ the range $\operatorname{ran}e^{-\tau H}$ is a core for $\overline B$.
3. For a heat lift $x_n\to y=e^{-\tau H}\xi$ one has $J_nx_n\to y$ and $J_nB_nx_n\to By$.
4. For every $z\in\mathbb C\setminus\mathbb R$, $J_n(\overline{B_n}-z)^{-1}J_n^*\to(\overline B-z)^{-1}$ strongly.
5. Consequently $J_nf(\overline{B_n})J_n^*\to f(\overline B)$ strongly for every $f\in C_0(\mathbb R)$ and, adding constants, for every $f=c+f_0$ with $f_0\in C_0(\mathbb R)$.

## 3. Proof of E1

**Lemma 1 (transfer) [R].** Let $T_n$ be positive contractions on $\mathcal H_n$ with $J_nT_nJ_n^*\to X$ strongly, and let $J_ny_n\to y$ with $\sup_n\|y_n\|<\infty$.

* (a) For $f\in C[0,1]$, $J_nf(T_n)J_n^*\to f(X)$ strongly and $J_nf(T_n)y_n\to f(X)y$.
* (b) Suppose $\ker X=0$ and $\ker T_n=0$ for all $n$. Then (a) holds for $f$ bounded and continuous on $(0,1]$.
* (c) In (a), the convergence $J_nf(T_n)y_n\to f(X)y$ is uniform over $f$ in any norm-compact subset of $C[0,1]$.

*Proof.* (a) Let $f(0)=0$. For monomials, $J_nT_n^mJ_n^*=(J_nT_nJ_n^*)^m$ for $m\ge1$ because $J_n^*J_n=\mathbf 1$. Uniform approximation gives $J_nf(T_n)J_n^*=f(J_nT_nJ_n^*)$. Products of uniformly bounded strongly convergent sequences converge strongly, so polynomials without constant term and then all $f\in C[0,1]$ with $f(0)=0$ pass to the limit. A general $f$ adds $f(0)e_n\to f(0)\mathbf 1$. The second claim follows from $J_nf(T_n)y_n=(J_nf(T_n)J_n^*)(J_ny_n)$ and uniform boundedness.

(c) The maps $\Phi_n(f)=J_nf(T_n)y_n-f(X)y$ are Lipschitz in $\|f\|_\infty$ with a constant independent of $n$ and tend to $0$ pointwise, hence uniformly on compact sets.

(b) Here $f(0)$ plays no role, since the spectral measures of $T_n$ and $X$ do not charge $0$. Take $\psi_\varepsilon\in C[0,1]$ with $0\le\psi_\varepsilon\le1$, equal to $1$ on $[0,\varepsilon]$ and to $0$ on $[2\varepsilon,1]$. The function $\varphi_\varepsilon=f(1-\psi_\varepsilon)$ vanishes on $[0,\varepsilon]$, so it extends continuously to $[0,1]$ with $\varphi_\varepsilon(0)=0$. Write $f(T_n)=\varphi_\varepsilon(T_n)+(f\psi_\varepsilon)(T_n)$ and use $\|(f\psi_\varepsilon)(T_n)y_n\|\le\|f\|_\infty\|\psi_\varepsilon(T_n)y_n\|=\|f\|_\infty\|J_n\psi_\varepsilon(T_n)y_n\|\to\|f\|_\infty\|\psi_\varepsilon(X)y\|$ by (a). Therefore
$$\limsup_n\|J_nf(T_n)y_n-f(X)y\|\le2\|f\|_\infty\|\psi_\varepsilon(X)y\|,$$
which tends to $\|f\|_\infty\cdot2\|\mathbf 1_{\{0\}}(X)y\|=0$ as $\varepsilon\downarrow0$. $\square$

**Step 1. Heat generator [R].** By Lemma 1(a) with $T_n=S_{n,0}(1)$ and $f(x)=x^h$, one has $\langle J_n^*\xi,e^{-hH_n}J_n^*\xi\rangle=\langle\xi,J_nT_n^hJ_n^*\xi\rangle\to\langle\xi,X_0^h\xi\rangle$, so the inner $\liminf$ in (N) is a limit. As $h\downarrow0$, $X_0^h\to\mathbf 1-\mathbf 1_{\{0\}}(X_0)$ strongly. Hence (N) says that a dense set is orthogonal to $\ker X_0$, so $\ker X_0=0$. Then $H=-\log X_0$ is self-adjoint and $X_0^h=e^{-hH}$.

Fix $\tau>0$, $\xi\in\mathcal H$ and the heat lift $x_n=e^{-\tau H_n}J_n^*\xi\in\mathcal E_n$. Since $P_n=\mathbf 1-\log S_{n,0}(1)$, the function $g(x)=(1-\log x)^sx^\tau$ extended by $g(0)=0$ lies in $C[0,1]$ for every real $s\ge0$. Lemma 1(a) with $y_n=J_n^*\xi$ gives
$$J_nP_n^sx_n=J_ng(T_n)J_n^*\xi\to P^se^{-\tau H}\xi,\qquad \|P_n^sx_n\|\to\|P^se^{-\tau H}\xi\|.$$
Spectrally bounded vectors $\mathbf 1_{[0,L]}(H)\eta$ lie in $\operatorname{ran}e^{-\tau H}$, since $\mathbf 1_{[0,L]}(H)\eta=e^{-\tau H}\big(e^{\tau H}\mathbf 1_{[0,L]}(H)\eta\big)$. For $\eta\in\operatorname{Dom}P^s$ they converge to $\eta$ in the graph norm of $P^s$. So $\operatorname{ran}e^{-\tau H}\subset\mathcal E$ is a core for every $P^s$.

**Step 2. Strip generators [R].** For $z\in\mathcal E_n$ the spectral inequality $1-e^{-ha}\le ha$ and (C$_0$) give $\|(\mathbf 1-S_{n,p}(h))z\|\le h\|A_{n,p}z\|\le hc_{0,p}\|P_nz\|$. Apply this to a heat lift $x_n\to y$. Lemma 1(a) with $T_n=S_{n,p}(1)$ and $f(x)=x^h$ gives $J_n(\mathbf 1-S_{n,p}(h))x_n\to(\mathbf 1-X_p^h)y$, and $\|P_nx_n\|\to\|Py\|$. As $J_n$ is isometric, $\|(\mathbf 1-X_p^h)y\|\le hc_{0,p}\|Py\|$ for $y\in\operatorname{ran}e^{-\tau H}$. So $X_p^hy\to y$ as $h\downarrow0$ on a dense set. The $X_p^h$ are contractions, so $X_p^h\to\mathbf 1$ strongly. If $X_pv=0$ then $X_p^hv=0$ for all $h$ and so $v=0$. Thus $\ker X_p=0$, and $A_p=-\log X_p\ge0$ has $X_p^h=e^{-hA_p}$ and $A_0=H$.

By monotone convergence of $(1-e^{-ha})/h\uparrow a$, the bound gives $y\in\operatorname{Dom}A_p$ with $\|A_py\|\le c_{0,p}\|Py\|$ on $\operatorname{ran}e^{-\tau H}$. If $y_k\to y$ in the $P$-graph norm with $y_k\in\operatorname{ran}e^{-\tau H}$, then $(A_py_k)$ is Cauchy, and closedness of $A_p$ gives $y\in\operatorname{Dom}A_p$ with the same bound. Hence $\operatorname{Dom}P\subset\operatorname{Dom}A_p$.

For the unitary limit take $T_n=S_{n,p}(1)$, which has trivial kernel, and $f_t(x)=x^{-it}$, so that $f_t(T_n)=e^{itA_{n,p}}$ is unitary. Lemma 1(b) gives strong convergence for each $t$. For $|t|\le T$ use the splitting of the proof of Lemma 1(b). The family $\{f_t(1-\psi_\varepsilon)\}_{|t|\le T}$ is compact in $C[0,1]$, because $|x^{-it}-x^{-it'}|\le|t-t'|\log(1/\varepsilon)$ on $[\varepsilon,1]$ and the functions vanish on $[0,\varepsilon]$. By Lemma 1(c) that part converges uniformly in $t$. The remaining part has norm $\|\psi_\varepsilon(T_n)J_n^*\zeta\|$ at lattice level and $\|\psi_\varepsilon(X_p)\zeta\|$ in the limit, independently of $t$, since $f_t$ is unimodular. Both are small for $\varepsilon$ small. So the convergence is uniform on $[-T,T]$.

**Step 3. Lattice word estimates [R].** On $\mathcal E_n$ the Leibniz identity, for integer $s\ge0$,
$$P_n^sA_{n,p}=\sum_{r=0}^s\binom sr\operatorname{ad}^r_{P_n}(A_{n,p})\,P_n^{s-r},$$
holds because $A_{n,p}$ and $P_n$ preserve $\mathcal E_n$. With $P_n\ge\mathbf 1$ it gives $\|P_n^sA_{n,p}z\|\le C_{s,p}\|P_n^{s+1}z\|$ for $s\le R$. For $z\in\operatorname{Dom}P_n^{s+1}$ put $z_L=\mathbf 1_{[0,L]}(P_n)z\in\mathcal E_n$. Then $z_L\to z$, and $A_{n,p}z_L$ and $P_n^sA_{n,p}z_L$ are Cauchy as $L\to\infty$ by the bound applied to $z_L-z_{L'}$. Closedness of $A_{n,p}$ and then of $P_n^s$ gives $z\in\operatorname{Dom}A_{n,p}$, $A_{n,p}z\in\operatorname{Dom}P_n^s$ and the bound for $z$. By induction a word of length $l$ in the $A_{n,p}$ maps $\operatorname{Dom}P_n^{s+l}$ into $\operatorname{Dom}P_n^s$ with bound uniform in $n$ whenever $s+l-1\le R$.

**Step 4. Products, part 4 [R].** Induct on $k$, the case $k=0$ being $J_nx_n\to x$. Let $y_n=A_{n,p_2}\cdots A_{n,p_k}x_n$. By induction $x\in\operatorname{Dom}(A_{p_2}\cdots A_{p_k})$ and $J_ny_n\to y=A_{p_2}\cdots A_{p_k}x$, since $\sup\|P_n^kx_n\|\le\sup\|P_n^{k+1}x_n\|$. Step 3 with $s=0$ and $l=k+1$, admissible since $k\le R$, gives $\|A_{n,p_1}^2y_n\|\le C\|P_n^{k+1}x_n\|\le C'$. Put $D_n(h)=(\mathbf 1-S_{n,p_1}(h))/h$ and $D(h)=(\mathbf 1-e^{-hA_{p_1}})/h$. The inequality $0\le a-(1-e^{-ha})/h\le ha^2/2$ gives $\|(A_{n,p_1}-D_n(h))y_n\|\le hC'/2$. By Lemma 1(a), $J_nD_n(h)y_n\to D(h)y$ at fixed $h$. Hence $(J_nA_{n,p_1}y_n)$ is Cauchy with limit $w$, and $\|D(h)y-w\|\le hC'/2$. Since $D(h)y$ converges as $h\downarrow0$, the spectral theorem gives $y\in\operatorname{Dom}A_{p_1}$ and $w=A_{p_1}y$. $\square$

**Step 5. Continuum estimates, part 3 [R].** Fix an integer $s\le R$, a heat lift $x_n\to x$ and a decreasing $\chi\in C[0,\infty)$ with $\chi=1$ on $[0,1]$ and $\chi=0$ on $[2,\infty)$. Then $F_L(\lambda)=\lambda^s\chi(\lambda/L)$ is bounded and $F_L(P_n)=g_L(S_{n,0}(1))$ with $g_L(x)=F_L(1-\log x)$. Here $g_L$ vanishes near $0$, so $g_L\in C[0,1]$ with $g_L(0)=0$. By Step 4 with $k=1$ and Lemma 1(a),
$$\|F_L(P)A_px\|=\lim_n\|F_L(P_n)A_{n,p}x_n\|\le\limsup_nC_{s,p}\|P_n^{s+1}x_n\|=C_{s,p}\|P^{s+1}x\|.$$
Monotone convergence as $L\to\infty$ gives $A_px\in\operatorname{Dom}P^s$ with the bound. This holds on $\operatorname{ran}e^{-\tau H}$ for every $\tau>0$. Take $z\in\operatorname{Dom}P^{s+1}$ and $z_k\in\operatorname{ran}e^{-\tau H}$ with $z_k\to z$ in the $P^{s+1}$-graph norm, which is possible by Step 1. Then $A_pz_k\to A_pz$ by Step 2, and $P^sA_pz_k$ is Cauchy by the bound. Closedness of $P^s$ gives $A_pz\in\operatorname{Dom}P^s$ and the bound for $z$.

For $\operatorname{ad}^r$ with $r\le R$, the vector $\operatorname{ad}^r_P(A_p)x$ is defined for $x\in\mathcal E$, since $A_pP^jx\in\operatorname{Dom}P^{r-j}$ by what was just shown. Let $u_n,x_n$ be heat lifts of $u,x\in\operatorname{ran}e^{-\tau H}$. Then
$$\langle u_n,\operatorname{ad}^r_{P_n}(A_{n,p})x_n\rangle=\sum_j\binom rj(-1)^j\langle P_n^{r-j}u_n,A_{n,p}P_n^jx_n\rangle .$$
Each term converges, by Step 1 for $J_nP_n^{r-j}u_n$ and by Step 4 with $k=1$ applied to the sequence $P_n^jx_n$, which satisfies $\sup_n\|P_n^{j+2}x_n\|<\infty$. So $|\langle u,\operatorname{ad}^r_P(A_p)x\rangle|\le c_{r,p}\|u\|\|Px\|$ on a dense set of $u$, and therefore $\|\operatorname{ad}^r_P(A_p)x\|\le c_{r,p}\|Px\|$ for $x\in\operatorname{ran}e^{-\tau H}$. For $x\in\mathcal E$ apply this to $e^{-\tau H}x$ and let $\tau\downarrow0$. Here $e^{-\tau H}x\to x$ in the $P^{r+1}$-graph norm, and each $P^{r-j}A_pP^j$ is bounded from that graph norm to $\mathcal H$ by the first part with $s=r-j\le R$. So the bound passes to $x$. $\square$

**Step 6. An essential self-adjointness criterion, part 5 [R].** *Abstract statement.* Let $P\ge\mathbf 1$ be self-adjoint on a Hilbert space, $\mathcal E=\bigcap_s\operatorname{Dom}P^s$, and let $B$ be symmetric on $\mathcal E$ with $B\mathcal E\subset\operatorname{Dom}P$ and
$$\|Bx\|+\|[P,B]x\|\le C\|Px\|,\qquad x\in\mathcal E,$$
where $[P,B]x=PBx-BPx$. Then $B$ is essentially self-adjoint on $\mathcal E$ and $\operatorname{Dom}P\subset\operatorname{Dom}\overline B$. The proof below is self-contained and is a regularisation argument of Nelson type. No result from the literature is used.

*Proof.* The domain $\mathcal E$ is a core for $P$. So $B$ and $K=[P,B]$ extend by continuity in the $P$-graph norm to $B_1,K_1$ on $\operatorname{Dom}P$, with $B_1\subset\overline B$ and $B_1$ symmetric. For $x,y\in\mathcal E$, using $B\mathcal E\subset\operatorname{Dom}P$, $P\mathcal E\subset\mathcal E$ and symmetry of $B$,
$$\langle y,Kx\rangle=\langle Py,Bx\rangle-\langle y,BPx\rangle=\langle BPy,x\rangle-\langle PBy,x\rangle=-\langle Ky,x\rangle,$$
so $K_1$ is skew-symmetric. Let $Q_\delta=(\mathbf 1+\delta P)^{-1}$, which has norm at most $1$ and maps $\mathcal E$ into itself. For $x\in\mathcal E$, $(\mathbf 1+\delta P)BQ_\delta x-B(\mathbf 1+\delta P)Q_\delta x=\delta KQ_\delta x$, and applying $Q_\delta$ gives
$$BQ_\delta x-Q_\delta Bx=\delta Q_\delta KQ_\delta x\quad\text{on }\mathcal E .$$
Let $y\in\operatorname{Dom}B^*$ and pair with $y$. Then $\langle y,BQ_\delta x\rangle=\langle Q_\delta B^*y,x\rangle$, while $\langle y,Q_\delta Bx\rangle=\langle B_1Q_\delta y,x\rangle$ and $\langle y,\delta Q_\delta KQ_\delta x\rangle=-\delta\langle Q_\delta K_1Q_\delta y,x\rangle$, by symmetry and skew-symmetry applied to $Q_\delta y\in\operatorname{Dom}P$. Density of $\mathcal E$ gives
$$B_1Q_\delta y=Q_\delta B^*y+\delta Q_\delta K_1Q_\delta y .$$
The last term has norm at most $C\delta\|PQ_\delta y\|=C\|(\mathbf 1-Q_\delta)y\|\to0$. Also $Q_\delta y\to y$ and $Q_\delta B^*y\to B^*y$. Closedness of $\overline B$ and $B_1Q_\delta y\in\operatorname{ran}B_1$ then give $y\in\operatorname{Dom}\overline B$ and $\overline By=B^*y$. So $B^*\subset\overline B\subset B^*$ and $\overline B$ is self-adjoint. $\square$

*Application to E1(5).* Let $B=\sum\beta_pA_p$ on $\mathcal E$. Each $A_p$ is self-adjoint and $\mathcal E\subset\operatorname{Dom}P\subset\operatorname{Dom}A_p$, so $B$ is symmetric on $\mathcal E$. Part 3 with $R\ge1$ gives $A_p\mathcal E\subset\operatorname{Dom}P^R\subset\operatorname{Dom}P$ and $\|Bx\|+\|[P,B]x\|\le\sum_p|\beta_p|(c_{0,p}+c_{1,p})\|Px\|$, because $[P,A_p]x=\operatorname{ad}_P(A_p)x$. The term $i[H,A_q]=i[P,A_q]$ is symmetric on $\mathcal E$, by the same computation as for $K$. For $R\ge2$ it maps $\mathcal E$ into $\operatorname{Dom}P^{R-1}\subset\operatorname{Dom}P$ and satisfies the hypothesis with constants $c_{1,q}$ and $c_{2,q}$, since $[P,i[P,A_q]]=i\operatorname{ad}^2_P(A_q)$ on $\mathcal E$. $\square$

## 4. Proof of E2

*Item 1 [R].* Fix $n$. The operators $A_{n,p}$ are self-adjoint with $A_{n,p}\mathcal E_n\subset\mathcal E_n$, so $B_n$ is symmetric on $\mathcal E_n$ with $B_n\mathcal E_n\subset\mathcal E_n\subset\operatorname{Dom}P_n$. Hypothesis (C$_R$) gives $\|B_nz\|+\|[P_n,B_n]z\|\le C\|P_nz\|$ with $C=\sum|\beta_p|(c_{0,p}+c_{1,p})+\sum|\gamma_q|(c_{1,q}+c_{2,q})$, the second sum being present only when $R\ge2$. Step 6 applied on $\mathcal H_n$ with $P=P_n$ gives the claim. No essential self-adjointness at lattice level is assumed beyond (C$_R$).

*Item 2 [R].* By E1(5), $\overline B$ is self-adjoint and $\mathcal E$ is a core. By the bound of Step 6 for the continuum operators, $\|\overline Bw\|\le C\|Pw\|$ for $w\in\operatorname{Dom}P$. Let $u\in\mathcal E$ and $u_L=\mathbf 1_{[0,L]}(H)u$. Then $u_L\in\operatorname{ran}e^{-\tau H}\subset\mathcal E$ and $u_L\to u$ in the $P$-graph norm, hence in the graph norm of $\overline B$. So $\operatorname{ran}e^{-\tau H}$ is a core for $\overline B$.

*Item 3 [R].* For $y=e^{-\tau H}\xi$ the sequence $x_n$ satisfies $J_nx_n\to y$ and $\sup_n\|P_n^s x_n\|<\infty$ for every $s$. For the terms $A_{n,p}$ use E1(4) with $k=1$. For a current term write $i[H_n,A_{n,q}]x_n=i(A_{n,0}A_{n,q}-A_{n,q}A_{n,0})x_n$, two words of length $2$, and use E1(4) with $k=2\le R$. The limit is $i(A_0A_q-A_qA_0)y=i[H,A_q]y$.

*Item 4 [R].* Let $z\notin\mathbb R$ and $G_n=J_n(\overline{B_n}-z)^{-1}J_n^*$. By item 1, $\overline{B_n}$ is self-adjoint, so $\|G_n\|\le1/|\operatorname{Im}z|$. Fix $\tau>0$. By item 2 and self-adjointness of $\overline B$, the set $\{(\overline B-z)y\colon y\in\operatorname{ran}e^{-\tau H}\}$ is dense in $\mathcal H$. Take $\zeta=(B-z)y$ with $y=e^{-\tau H}\xi$ and let $\zeta_n=J_n(B_n-z)x_n$. By item 3, $\zeta_n\to\zeta$. Since $J_n^*J_n=\mathbf 1$ and $x_n\in\mathcal E_n\subset\operatorname{Dom}\overline{B_n}$,
$$G_n\zeta_n=J_n(\overline{B_n}-z)^{-1}(B_n-z)x_n=J_nx_n\to y=(\overline B-z)^{-1}\zeta .$$
Then $\|G_n\zeta-(\overline B-z)^{-1}\zeta\|\le\|\zeta-\zeta_n\|/|\operatorname{Im}z|+\|G_n\zeta_n-y\|\to0$. Uniform boundedness extends strong convergence from this dense set to $\mathcal H$.

*Item 5 [R].* The map $T\mapsto J_nTJ_n^*$ from $\mathcal B(\mathcal H_n)$ to $\mathcal B(\mathcal H)$ is a contractive $*$-homomorphism, because $J_n^*J_n=\mathbf 1$. So $J_nq(\overline{B_n})J_n^*=q\big(J_n(\overline{B_n}-z_i)^{-1}J_n^*\big)$ for every polynomial $q$ without constant term in the resolvents at the points $z_i$ and their conjugates. By item 4 and strong convergence of products of bounded sequences, these converge strongly. The algebra generated by $(\lambda-z)^{-1}$, $z\notin\mathbb R$, is dense in $C_0(\mathbb R)$ by the Stone–Weierstrass theorem. Uniform approximation, with the uniform bound $\|J_nf(\overline{B_n})J_n^*\|\le\|f\|_\infty$, gives the claim for $f\in C_0(\mathbb R)$. A constant $c$ contributes $c\,e_n\to c\mathbf 1$. $\square$

**A useful consequence of item 5.** The compressed unitary groups also converge strongly, uniformly on compact time intervals. On each vector $\zeta$ insert a continuous cutoff $\chi_L$ supported in $[-2L,2L]$, equal to one on $[-L,L]$, with $0\le\chi_L\le1$. The cut-off functions $\chi_L(x)e^{itx}$ form a norm-compact subset of $C_0(\mathbb R)$ for $|t|\le T$, so item 5 applies uniformly by finite nets. The error on the lattice has norm
$$
\|(e_n-J_n\chi_L(\overline{B_n})J_n^*)\zeta\|\longrightarrow
\|(1-\chi_L(\overline B))\zeta\|.
$$
This is also the continuum error, independent of $t$, and tends to zero as $L\to\infty$.

## 5. What each $R$ gives

Here *degree* is word length in the letters $A_p$ with $H=A_0$ a letter, so $i[H,A_q]$ has degree $2$. All products below are compositions of the closed operators $A_p$ applied to vectors at which each intermediate vector lies in the domain of the next factor. By Step 3 and E1(3) this is the case for a word of length $\ell$ on $\operatorname{Dom}P^{\ell}\supset\mathcal E$ when $\ell\le R+1$.

| $R$ | Strong convergence on heat lifts | Essentially self-adjoint on $\mathcal E$, resolvent convergence |
|---|---|---|
| $\ge1$ | single generators $A_p$ | fixed real combinations of the $A_p$ |
| $\ge2$ | words of length $2$, hence brackets $[A_p,A_q]$ and currents $i[H,A_q]$ | fixed real combinations including currents |
| $\ge4$ | products of two degree-$2$ currents | as above |
| $\infty$ | all words, and $A_p\mathcal E\subset\mathcal E$ | as above |

At $R=2$ products of two currents converge only as forms $\langle Bu,B'x\rangle$ for $u,x\in\operatorname{ran}e^{-\tau H}$ with heat lifts. The composition $BB'x$ for $x\in\mathcal E$ is the expanded sum of words of length $4$ from $R\ge3$, and strong convergence on heat lifts holds from $R\ge4$. A complex mode $B_1+iB_2$ built from two symmetric operators of this kind converges strongly on heat lifts and is closable on $\mathcal E$, since its adjoint contains $B_1-iB_2$ on $\mathcal E$.

For finite $R$ the domain $\mathcal E$ is not shown to be invariant under $A_p$. So the algebra of operators on $\mathcal E$ is only partially defined, and the table speaks of compositions on explicit domains rather than of an algebra of closures.

## 6. Not claimed and open

**Not claimed [O].**

* Products $\overline B\,\overline{B'}$ of closures on their full natural domains, or commutators of closures.
* Norm resolvent convergence, convergence rates, or uniformity over infinitely many combinations. The function $(1-\log x)^sx^\tau$ vanishes at $0$ only slowly, so nothing quantitative follows from Lemma 1.
* That combinations of strip generators are Fourier modes of an energy density, which needs $p\mapsto A_{n,p}$ affine.
* Virasoro relations, central charges, locality or Ward identities, and that any categorical lattice model satisfies (M), (N) or (C$_R$).

**Open [O].**

* Lattice criteria for (C$_R$) from local strip rules, especially uniform bounds on $\operatorname{ad}^r_{H_n}$ of a thickness-varied strip.
* Whether exact strips act on GNS spaces of limiting states, and whether (M) holds for refined categorical strips.

## 7. Diagnostics

No numerics enter the statements above. All algebra was checked by hand in the referee pass.
