# Routing every mode to a Fermi point

*14 December 2026. GPT-6.3 Astra proposed the argument as W22. Opus 5.5 repaired it and wrote it up. Sonnet 5.5 gave the text a second reading. The [review](reviews/fermi-routing.md) lists what was checked and the few changes of that reading, which no further model has read.*

**Question.** The exact bank of [W19](fermi-bank.md) dilates each coarse mode about one of four points, $0,\pm\frac\pi2,\pi$. Modes near $0$ and $\pi$ stay deep in the band at every scale, so their energy grows like $N$ and the heat of the tower loses them. Is there a bank, still exact on the vacuum and still a bounded-depth circuit, that routes *every* coarse mode to a Fermi point? If so, does the limit of the heat semigroups keep the whole direct-limit space?

**Answer in brief.** Yes (W22). Reorder the frames of W19 so that the two occupied coarse branches go to the two occupied fine branches next to the Fermi points, and the two vacant ones likewise. Then cycle each coarse branch that would land deep through the two details of its own kind, occupied with occupied and vacant with vacant. The filled subspace is preserved for every $\theta$, the symbol is smooth and periodic, and its winding is $0$. Outside two short transition intervals the map is a pure dilation by $\tfrac12$ about $+\tfrac\pi2$ or $-\tfrac\pi2$. In a single step every coarse plane wave lands at distance at most $\tfrac{5\pi}{16}$ from a Fermi point, inside the window $d<\tfrac{3\pi}8$ where the map is an exact dilation with no phase. So any finite-stage vector becomes a finite sum of eigenvectors of the limit generator after one step. The finite-stage union *is* the span of those eigenvectors, the compressed heat converges in norm for every $t>0$, nothing is lost at $t=0$, and real time converges strongly. With circuits of width $N^\beta$ the heat and real-time limits survive and the finite stages remain dense, though their union is no longer claimed to be that span.

## 1. Setting

The notation is that of W19 §1, restated here.

- *Ring.* $\mathbb C^n$ is the space of antiperiodic functions $u(y+n)=-u(y)$, with $h_nu(y)=-u(y+1)-u(y-1)$ and $4\mid n$. Plane waves have $\kappa\in\frac{2\pi}n(\mathbb Z+\frac12)$ and energy $-2\cos\kappa$. Write $d(\kappa)\in[0,\frac\pi2]$ for the distance from $\kappa$ to $\{\pm\frac\pi2\}$ modulo $2\pi$. Then $|\cos\kappa|=\sin d(\kappa)$. The Fermi sea $S_n$ is spanned by the modes with $\cos\kappa>0$.
- *Cells.* $N=4L$ and $M=2N$. Coarse site $4X+r$ goes to fine site $8X+r$, and detail slot $f_{X,r}$ to $8X+4+r$. This injection is $P$.
- *Fibres.* For $\theta\in(0,2\pi)$, $k_a=(\theta+2\pi a)/4$ and $\kappa_b=(\theta+2\pi b)/8$, with
$$\hat\varphi_a=\tfrac12(e^{ik_ar})_r,\qquad\hat\psi_b=8^{-1/2}(e^{i\kappa_b\rho})_\rho,\qquad d_\beta=\tfrac12(e^{i\pi\beta r/4})_r\ (\beta\text{ odd}).$$
Coarse occupied labels are $a\in\{0,-1\}$, fine ones $b\in\{-2,-1,0,1\}$. The filled detail space is $D=\mathrm{span}(d_1,d_{-1})$ and the vacant one $\mathrm{span}(d_3,d_{-3})$. Since $k_a$ and $\kappa_b$ depend only on $\theta+2\pi a$ and $\theta+2\pi b$,
$$\hat\varphi_a(\theta+2\pi)=\hat\varphi_{a+1}(\theta),\qquad\hat\psi_b(\theta+2\pi)=\hat\psi_{b+1}(\theta),\qquad d_\beta\ \text{fixed}.\tag{G}$$
- *Ring operators.* Put $\Theta_L=\frac{2\pi}L(\mathbb Z+\frac12)\cap(0,2\pi)$. An $8\times8$ symbol $\hat A(\theta)$ defines the operator on the fine ring that sends the Bloch wave $L^{-1/2}\sum_Xe^{i\theta X}\otimes v$, with $v$ on the slots of one cell and $\theta\in\Theta_L$, to the same wave with $\hat A(\theta)v$. Write $\hat S_N(\theta)=\mathrm{span}(\hat\varphi_0,\hat\varphi_{-1})$ and $\hat S_M(\theta)=\mathrm{span}(\hat\psi_b:-2\le b\le1)$.
- *Fock.* $\mathcal F_n=\Lambda^{\rm even}\mathbb C^n$ and $H_n=d\Gamma(h_n)$. Since $h_n$ has $n/2$ negative and no zero eigenvalues and $n/2$ is even, the Slater vector $\Omega_n$ of $S_n$ is the unique ground vector of $H_n$ on $\mathcal F_n$, with energy $E_n$. The *rescaled energy* is
$$K_n=\tfrac n{4\pi}(H_n-E_n)\ge0 .$$
A plane-wave Slater vector is, up to sign, a *particle–hole word* $a^*(u_1)\cdots a^*(u_p)a(v_1)\cdots a(v_q)\Omega_n$ with $u_i$ vacant and $v_i$ occupied plane waves, $p-q$ even. It is an eigenvector of $K_n$ with eigenvalue $\sum\frac n{2\pi}\sin d$ over its $p+q$ modes.
- *Category.* For $\mathrm{Vec}_{\mathbb Z_2}$, $Y=1\oplus g$ and puncture $1$, [W11](hopping.md) items 1 to 3 identify the neutral ring with $\mathcal F_n$ and the label-blind hopping with $H_n$, given the bend $\lambda=1$, so $\gamma=-1$. The bend value is W19 item 5(a), not rederived here.

## 2. Results

Fix $g\in C^\infty(\mathbb R,[0,1])$ with $g=0$ on $(-\infty,\frac{3\pi}2]$ and $g=1$ on $[\frac{7\pi}4,\infty)$. Put $m(g)=e^{-i\pi g(1-\sigma_x)/2}$, so $m(0)=1$, $m(1)=\sigma_x$ and $\det m(g)=e^{-i\pi g}$. On $\mathbb C^3$ let $c(g)=m_{12}(g)m_{23}(g)$, with $m_{23}$ acting first. At $g=1$ it is the cycle $e_1\to e_2\to e_3\to e_1$.

**Definition.** For $\theta\in[0,2\pi]$ let $B(\theta)$ be the unitary of $\mathbb C^8$ with
$$\hat\varphi_0\mapsto\hat\psi_1,\quad\hat\varphi_{-1}\mapsto\hat\psi_{-2},\quad\hat\varphi_{-2}\mapsto\hat\psi_{-3},\quad\hat\varphi_1\mapsto\hat\psi_2,\quad d_1\mapsto\hat\psi_0,\quad d_{-1}\mapsto\hat\psi_{-1},\quad d_{-3}\mapsto\hat\psi_{-4},\quad d_3\mapsto\hat\psi_3 .$$
Let $S(\theta)$ act by $c(g(\theta))$ in the ordered frames $T_1=(\hat\varphi_{-1},d_1,d_{-1})$ and $T_2=(\hat\varphi_1,d_{-3},d_3)$ and fix $\hat\varphi_0,\hat\varphi_{-2}$. Put $\hat Q=BS$, and let $Q$, or $Q_N$, be the ring operator with symbol $\hat Q$.

So $\hat Q=B$ for $\theta\le\frac{3\pi}2$. For $\theta\ge\frac{7\pi}4$ it sends $\hat\varphi_{-1}\mapsto\hat\psi_0$, $d_1\mapsto\hat\psi_{-1}$, $d_{-1}\mapsto\hat\psi_{-2}$, $\hat\varphi_1\mapsto\hat\psi_{-4}$, $d_{-3}\mapsto\hat\psi_3$, $d_3\mapsto\hat\psi_2$.

**W22.** Let $4\mid N_0$, $N_j=2^jN_0$ and $0<\beta<1$.

1. *Symbol.* $\hat Q$ extends to a smooth $2\pi$-periodic map into $U(8)$. For every $\theta\in(0,2\pi)$ it maps $\hat S_N(\theta)\oplus D$ onto $\hat S_M(\theta)$. Its determinant is $c\,e^{2i\theta-4\pi ig(\theta)}$, of winding $0$. Hence the ring operator $Q$ is unitary, translation covariant by one fine cell, and $Q(PS_N\oplus D^{\oplus L})=S_M$ for every $L$.
2. *Routing.* Let $k$ be a coarse momentum and apply $QP$ to its plane wave. Let $k_F=\pm\frac\pi2$.
   - (a) If $d(k)<\frac{3\pi}8$, the image is the single fine plane wave at $\kappa=k_F+\frac12(k-k_F)$, with coefficient exactly $1$, where $k_F$ is the Fermi point nearest $k$.
   - (b) For every $k$, each fine plane wave in the image has $d(\kappa)\le\frac56d(k)$ and $d(\kappa)\le\frac{5\pi}{16}$.
   - (c) The arcs $\mathcal A_{k_F}=k_F+(-\frac{9\pi}{16},\frac{3\pi}8)$, taken modulo $2\pi$, are disjoint and miss only the transition intervals $[-\frac\pi8,-\frac\pi{16}]$ and $[\frac{7\pi}8,\frac{15\pi}{16}]$. For $k\in\mathcal A_{k_F}$, with $k-k_F$ taken in $(-\frac{9\pi}{16},\frac{3\pi}8)$, the image is the single plane wave at $k_F+\frac12(k-k_F)$ with coefficient $1$.
3. *Lemma E.* Every smooth loop $U\colon\mathbb R/2\pi\mathbb Z\to U(n)$ whose determinant has winding $0$ equals $e^{iA_m}\cdots e^{iA_1}$ for finitely many smooth periodic Hermitian $A_i$.
4. *Circuits.* There are a fixed $m$ and, for each $N=4L$ whose width $\ell=\lceil N^\beta\rceil$ obeys $2\le\ell\le L/2$, as all large $N$ do, a one-body unitary $G_N$ made of $2m$ layers of exact arc unitaries, each on fewer than $2\ell$ cells, with $\|G_N-Q_N\|\le C_k\ell^{-k}$ for every $k$. So the orbital error is $O(N^{-A})$ for every $A$.
5. *Fock transport.* $J\xi=\Lambda P(\xi)\wedge\omega_D$, with $\omega_D$ the wedge over cells of $d_1\wedge d_{-1}$, is an isometry of the full exterior algebra $\Lambda\mathbb C^N$ into $\Lambda\mathbb C^M$, with $Ja^\#(f)=a^\#(Pf)J$ and $J\mathcal F_N\subset\mathcal F_M$. So $V_N=\Gamma(Q)J$ is an isometry with $V_Na^\#(f)=a^\#(QPf)V_N$ and $V_N\Omega_N\in\mathbb T\,\Omega_M$. Rephase so that $\Omega_{j+1}=V_j\Omega_j$.
6. *Totality.* Let $\mathcal H_\infty$ be the Hilbert direct limit of $(\mathcal F_{N_j},V_j)$ and $V_{\infty\leftarrow j}$ the canonical isometries. A *label* $\lambda$ is a finite set of distinct triples (Fermi point $\pm$, particle or hole, $\mu\in\frac12+\mathbb Z_{\ge0}$) with an even number of particles minus holes. Put $E(\lambda)=\sum\mu$. There is an orthonormal basis $(e_\lambda)$ of $\mathcal H_\infty$ over all labels, and
$$\textstyle\bigcup_jV_{\infty\leftarrow j}\mathcal F_{N_j}=\mathrm{span}\{e_\lambda\}$$
as sets, with no closure.
7. *Convergence.* Let $K_\infty e_\lambda=E(\lambda)e_\lambda$, self-adjoint on $\{\sum c_\lambda e_\lambda:\sum E(\lambda)^2|c_\lambda|^2<\infty\}$. Let $T_j(t)=V_{\infty\leftarrow j}e^{-tK_{N_j}}V_{\infty\leftarrow j}^*$ and $R_j(s)=V_{\infty\leftarrow j}e^{isK_{N_j}}V_{\infty\leftarrow j}^*$.
   - (a) $\|T_j(t)-e^{-tK_\infty}\|\le19\,t^{-2}N_j^{-2}+e^{-tN_j/7}$ for $t>0$.
   - (b) $T_j(t)\to e^{-tK_\infty}$ strongly, uniformly in $t\ge0$. In particular $T_j(0)=V_{\infty\leftarrow j}V^*_{\infty\leftarrow j}\to1$ strongly and $e^{-tK_\infty}\to1$ strongly as $t\to0$.
   - (c) $R_j(s)\to e^{isK_\infty}$ strongly, uniformly for $s$ in compacts.
   - (d) Let $N_0$ be so large that item 4 applies at every $N_j$, and replace $Q$ by $G$. Then $\tilde V_j=\Gamma(G_{N_j})J$ obeys $\sum_j\|\tilde V_j-V_j\|<\infty$, and isometries $W_j=\lim_kV_{\infty\leftarrow k}\tilde V_{k\leftarrow j}$ exist with $W_{j+1}\tilde V_j=W_j$ and $\|W_j-V_{\infty\leftarrow j}\|\to0$. Items (a) to (c) hold with $W_j$ in place of $V_{\infty\leftarrow j}$, with an extra $2\|W_j-V_{\infty\leftarrow j}\|$ in (a). By (b) at $t=0$ the union of the increasing ranges of the $W_j$ is dense, so the $W_j$ identify the limit of $(\mathcal F_{N_j},\tilde V_j)$ with $\mathcal H_\infty$.

## 3. Proofs

*Item 1.* $B(\theta)$ maps an orthonormal basis to an orthonormal basis and its frames are entire in $\theta$, so $B$ and $\hat Q$ are smooth unitary on $[0,2\pi]$. By (G), the relabelling $a\to a+1$, $b\to b+1$ turns the assignment of $\hat Q$ at $g=1$ into that of $B$. Check one line, $\hat\varphi_{-1}(2\pi+\varepsilon)=\hat\varphi_0(\varepsilon)\mapsto\hat\psi_0(2\pi+\varepsilon)=\hat\psi_1(\varepsilon)$, and the other seven alike. This holds for every $\varepsilon$, so $B(2\pi+\varepsilon)S|_{g=1}=B(\varepsilon)$ identically. Since $g$ is $0$ near $0$ and $1$ near $2\pi$, the germs glue and the periodic extension is smooth. $S$ acts inside $T_1$, which spans occupied vectors $\hat\varphi_{-1},d_1,d_{-1}$, and inside $T_2$, which spans vacant ones. So $S$ preserves $\mathrm{span}(\hat\varphi_0,\hat\varphi_{-1},d_1,d_{-1})$, and $B$ maps it onto $\mathrm{span}(\hat\psi_1,\hat\psi_{-2},\hat\psi_0,\hat\psi_{-1})$. For the determinant write $B=\Psi\Phi^*$ with ordered frames. Row $r$ of the $\hat\varphi$ block carries $e^{i\theta r/4}$ and row $\rho$ of $\Psi$ carries $e^{i\theta\rho/8}$, so $\det B=c\,e^{i\theta(28/8-6/4)}=c\,e^{2i\theta}$. Each triple contributes $\det c(g)=e^{-2\pi ig}$. The phase therefore changes by $4\pi-4\pi=0$ over a period. The ring statements follow from the fibres exactly as in item 1 of Theorem W19. $\square$

*Item 2.* A coarse plane wave is $L^{-1/2}\sum_Xe^{i\theta X}\otimes\hat\varphi_a(\theta)$ with $k=k_a$, and a fine one is $L^{-1/2}\sum_Xe^{i\theta X}\otimes\hat\psi_b(\theta)$. So the fibre computation carries no extra phase or norm.

For (c), the momenta of $\mathcal A_{\pi/2}$ are those of type $a=-1$ with $\theta>\frac{7\pi}4$, type $a=0$, and type $a=1$ with $\theta<\frac{3\pi}2$. Their images are $\hat\psi_0,\hat\psi_1,\hat\psi_2$. The momenta of $\mathcal A_{-\pi/2}$ are those of type $a=1$ with $\theta>\frac{7\pi}4$, read as $k_1-2\pi$, type $a=-2$, and type $a=-1$ with $\theta<\frac{3\pi}2$. Their images are $\hat\psi_{-4},\hat\psi_{-3},\hat\psi_{-2}$. In all six cases $\kappa_b=k_F+\frac12(k-k_F)$. This also gives (a), since $d(k)<\frac{3\pi}8$ puts $k$ in the arc of its nearest Fermi point.

For (b) on an arc, put $x=k-k_F$, so $d(\kappa)=\frac12|x|\le\frac{9\pi}{32}$. If $|x|\le\frac\pi2$ then $d(k)=|x|$. Otherwise $d(k)=\pi-|x|\ge\frac{7\pi}{16}$, and $d(\kappa)/d(k)\le\frac9{14}$.

For (b) in a transition, $\theta\in[\frac{3\pi}2,\frac{7\pi}4]$, $a=\mp1$ and $d(k)=\theta/4$. Since $m_{23}$ fixes $e_1$, $\hat Q\hat\varphi_{-1}=m_{11}\hat\psi_{-2}+m_{21}\hat\psi_0$ and $\hat Q\hat\varphi_1=m_{11}\hat\psi_2+m_{21}\hat\psi_{-4}$. The first term of each has $d(\kappa)=\theta/8=\frac12d(k)$. The second has $d(\kappa)=\frac\pi2-\frac\theta8\le\frac{5\pi}{16}$, and its ratio to $d(k)$ is $(4\pi-\theta)/2\theta\le\frac56$. $\square$

*Item 3, Lemma E.* First build a homotopy $H\colon[0,1]\times\mathbb R/2\pi\mathbb Z\to U(n)$, continuous, smooth in $\theta$ for each $s$, with $H(0,\cdot)=1$ and $H(1,\cdot)=U$. Induct on $n$.

- $n=1$. $U=e^{i\alpha}$ with $\alpha(\theta)=\alpha(0)-i\int_0^\theta U^{-1}U'$, periodic because the winding is $0$. Take $H=e^{is\alpha}$.
- $n\ge2$. The column $u=Ue_1$ is a smooth loop in $S^{2n-1}$, of dimension at least $3$. A Lipschitz curve is covered by $O(1/\epsilon)$ balls of radius $\epsilon$, of total measure $O(\epsilon^{2n-2})\to0$, so some $p\ne e_1$ lies off it. Let $\sigma$ be stereographic projection from $p$ and $v(s,\theta)=\sigma^{-1}\big((1-s)\sigma(e_1)+s\sigma(u(\theta))\big)$, smooth in both variables. Put $\beta=v^*\partial_sv\in i\mathbb R$ and $A=(\partial_sv)v^*-v(\partial_sv)^*-\beta vv^*$. Then $A^*=-A$ and $Av=\partial_sv$. Solve $\partial_sW=AW$, $W(0,\cdot)=1$. $W$ is unitary, smooth and periodic, and $We_1=v$ by uniqueness. Then $W(1)^{-1}U$ fixes $e_1$, hence equals $1\oplus U'$. The loop $\det W(s,\cdot)$ starts constant, so its winding is $0$ for all $s$ and $U'$ has winding $0$. With $H'$ from the induction, $H=W(1\oplus H')$.

Next, $H$ is uniformly continuous, so for some $m$ the increments $V_i(\theta)=H(\frac im,\theta)H(\frac{i-1}m,\theta)^{-1}$ satisfy $\|V_i-1\|\le r<1$. The series $\log V_i=-\sum_{k\ge1}(1-V_i)^k/k$ converges with all $\theta$-derivatives, since the $j$th derivative of the $k$th term is $O(k^jr^{k-j})$. On each eigenvalue $z$ of the normal $V_i$ it gives the principal logarithm, which is imaginary since $|z|=1$. So $A_i=-i\log V_i$ is smooth, periodic and Hermitian, and $U=V_m\cdots V_1$. $\square$

*Item 4.* Apply Lemma E to $\hat Q$ with $n=8$ and write $\hat\Theta_i$ for the resulting $A_i$ and $\Theta_i$ for the ring operator with that symbol. Each has rapidly decaying Fourier coefficients, so W19 Lemma F with $w=(1+d)^k$, $h=\lfloor\ell/2\rfloor$ and the uniform bound of W19 item 2 gives two exact arc layers $G^{(i)}$ with $\|e^{i\Theta_i}-G^{(i)}\|\le K_{k,i}e^{2K_{k,i}}(h+2)^{-k}$, uniformly in $L\ge2\ell\ge4$. The arcs have at most $2\ell-1$ cells. Here $K_{k,i}$ is the $w$-weighted $\ell^1$ norm of the coefficients of $\hat\Theta_i$. Products of unitaries obey $\|\prod A_i-\prod B_i\|\le\sum\|A_i-B_i\|$, and $h+2\ge\ell/2$, so $C_k=2^k\sum_iK_{k,i}e^{2K_{k,i}}$ will do. $\square$

*Item 5.* $\Lambda P$ is an isometry and $\omega_D$ is a unit vector on the detail slots, orthogonal to the range of $P$, so $J$ is isometric. $J(f\wedge\xi)=Pf\wedge J\xi$. Contraction by $Pf$ kills $\omega_D$, and $\omega_D$ is even, so $\iota(Pf)J\xi=J\iota(f)\xi$. Second quantisation gives $\Gamma(Q)a^\#(f)\Gamma(Q)^*=a^\#(Qf)$. Finally $V\Omega_N$ is the wedge of a basis of $Q(PS_N\oplus D^{\oplus L})=S_M$. $\square$

The sign of $J$ is the point of W19 item 5(b). As there, $J=\prod_X\Gamma(C_X)R_X\,v$ with $v$ the vacancy insertion, $R_X$ the gate that fills slots $(8X+4,8X+5)$ and $C_X$ a constant cell unitary taking those slots onto $D$. So $J$ is one more layer, within cells. Each cell's filled pair is an even element on adjacent slots, so it commutes into place with no Jordan–Wigner sign.

*Item 6.* Fix an order on triples. For a label $\lambda$ with every $\mu<\frac3{16}N_j$, let $w^{(j)}_\lambda$ be the ordered particle–hole word at stage $j$ whose modes sit at $\kappa=\pm\frac\pi2\pm\frac{2\pi\mu}{N_j}$, on the side fixed by particle or hole. These are the *stable* words, all modes with $d<\frac{3\pi}8$. By item 2(a) and item 5, $V_jw^{(j)}_\lambda=w^{(j+1)}_\lambda$ exactly. The Fermi point, the side and $\mu$ are kept because the dilation halves $d$ while $N$ doubles. So $e_\lambda=V_{\infty\leftarrow j}w^{(j)}_\lambda$ does not depend on $j$. Distinct labels give orthogonal words at a common stage, so $(e_\lambda)$ is orthonormal. Conversely, any word at stage $j$ is a plane-wave word. By item 2(b) each of its modes goes to at most two plane waves with $d\le\frac{5\pi}{16}<\frac{3\pi}8$, of the same occupancy because $\hat Q$ maps occupied to occupied and vacant to vacant. Expanding by linearity, each term of $V_jw$ is zero or plus or minus a stable word at stage $j+1$. Hence $V_{\infty\leftarrow j}\mathcal F_{N_j}\subset\mathrm{span}\{e_\lambda\}$. The union is dense in $\mathcal H_\infty$ by construction, so $(e_\lambda)$ is a basis. $\square$

*Item 7.* $\mathcal F_{N_j}$ has the orthogonal eigenbasis of plane-wave words. Split it into stable and unstable words.

- An unstable word has a mode with $d\ge\frac{3\pi}8$, so $K_{N_j}\ge\frac{N_j}{2\pi}\sin\frac{3\pi}8>\frac{N_j}7$ on it.
- A label not stable at stage $j$ has some $\mu\ge\frac3{16}N_j$, so $E(\lambda)>N_j/7$.
- On a stable word $K_{N_j}=E_j(\lambda)=\sum\mu\,\mathrm{sinc}(2\pi\mu/N_j)$. With $x\le\frac{3\pi}8$ one has $\mathrm{sinc}\,x\ge0.78$ and $1-\mathrm{sinc}\,x\le x^2/6$. So $0.78E\le E_j\le E$ and $E-E_j\le\frac{2\pi^2}{3N_j^2}E^3$.

$V_{\infty\leftarrow j}$ maps the stable words onto $\mathrm{span}\{e_\lambda:\lambda\text{ stable at }j\}$. Being isometric, it maps the unstable words into the orthogonal complement, the closed span of the other $e_\lambda$. On the first part $T_j(t)-e^{-tK_\infty}$ is diagonal. On the second both terms are positive with norm at most $e^{-tN_j/7}$, so their difference is too. The norm is therefore at most the larger of $e^{-tN_j/7}$ and $\sup_E\frac{2\pi^2}{3N_j^2}tE^3e^{-0.78tE}\le19t^{-2}N_j^{-2}$, using $|e^{-a}-e^{-b}|\le|a-b|e^{-\min(a,b)}$. This is (a). For (b) and (c), once $j$ is large $T_j(t)e_\lambda=e^{-tE_j(\lambda)}e_\lambda$ and $R_j(s)e_\lambda=e^{isE_j(\lambda)}e_\lambda$, with $|E_j-E|\to0$. This converges uniformly in $t\ge0$ and in $|s|\le s_0$. All operators have norm at most $1$ and the $e_\lambda$ span a dense set. For (d), on the $p$-particle space $\|\Lambda^pG-\Lambda^pQ\|\le p\|G-Q\|$ by telescoping, and $p\le\frac32N_j$. Item 4 with $A=2$ then gives $\|\tilde V_j-V_j\|=O(N_j^{-1})$, which is summable. The differences $V_{\infty\leftarrow k+1}\tilde V_{k+1\leftarrow j}-V_{\infty\leftarrow k}\tilde V_{k\leftarrow j}=V_{\infty\leftarrow k+1}(\tilde V_k-V_k)\tilde V_{k\leftarrow j}$ are summable in norm. So $W_j$ exists, is isometric, and $\|W_j-V_{\infty\leftarrow j}\|\le\sum_{k\ge j}\|\tilde V_k-V_k\|$. The limit gives $W_{j+1}\tilde V_j=W_j$. Finally $W_jW_j^*$ differs from $T_j(0)$ by at most $2\|W_j-V_{\infty\leftarrow j}\|$, so it tends to $1$ strongly. $\square$

## 4. Scope and what is not claimed

- *Free model only.* Label-blind hopping in the neutral sector of $\mathrm{Vec}_{\mathbb Z_2}$, which is the XX chain. Nothing about the cup or Temperley–Lieb vacuum, interacting vacua, anyon fusion degeneracies, irreducibility, a local net or a general CFT.
- *Category.* The identification with $\mathcal F_n$ rests on W11 and the bend $\lambda=1$ of W19 item 5(a), not rederived here. Arc unitaries through the seam lift to the arc algebra by the seam step of W19 item 5, which needs $\gamma=-1$ on every block.
- *Observables.* Only vectors, heat and real time are transported. No observable embedding is claimed, and W18 is not used.
- *Covariance.* $V$ intertwines rotation by four coarse sites with eight fine ones, exactly for $Q$. For $G$ this needs periodic arc choices. Rotation by one coarse site is not intertwined.
- *Depth.* $m$ is finite but not explicit, and $C_k$ is not optimised. The narrower supports of [W19′](fermi-width.md) are not pursued.
- *Not uniform near $t=0$.* At fixed $j$ the operator $T_j(t)$ has finite rank, so $\|T_j(t)-e^{-tK_\infty}\|\to1$ as $t\to0$. Likewise $R_j(s)$ has finite rank, so real time converges strongly and not in norm.
- *Limit generator.* $K_\infty$ is the diagonal operator above. It is not identified with a Virasoro generator or a CFT Hamiltonian here.

## 5. Dependencies

- [W19](fermi-bank.md), with [its review](reviews/fermi-bank.md). §1 notation, item 1 (fibres to ring), item 2 (uniform weighted bound), Lemma F, and item 5 (bend, sign of the filled pair and seam-arc lift). Items 1 to 7 above are one-body and Fock-space statements and do not use item 5(b). The reading of $J$ and $G$ as layers of arc algebras does, and that part of W19 is its referee's addition with no second reader.
- [W11](hopping.md) items 1 to 3 for the categorical ring and the seam twist.
- [W21](fermi-dynamics.md), proposed, motivates the question and is not used.

## 6. Diagnostics

Not evidence for the proofs. Scripts were kept in session scratch and not committed.

- *Fibres.* On a grid of 4001 points in $[0,2\pi]$, with $g$ the standard $e^{-1/x}$ step, unitarity held to $10^{-15}$, the glued germs agreed to $10^{-15}$ at $\varepsilon\in\{-0.3,\dots,0.3\}$, the filled subspace matched to $10^{-12}$ and the winding was $0$.
- *Routing.* On 20001 points the largest fine distance after one step was $0.3114\pi$, below $\frac{5\pi}{16}=0.3125\pi$. The largest ratio was $0.823$, below $\frac56$. Every mode with $d<\frac{3\pi}8$ went to a single plane wave with coefficient $1$ to $10^{-9}$.
- *Ring.* For $L=1,2,4$ the ring operator built from the fibres at $\theta\in\Theta_L$ was unitary, mapped window plane waves exactly and mapped $PS_N\oplus D^{\oplus L}$ onto $S_M$, all to $10^{-14}$.
- *One exponential?* On the same grid the eigenvalues of $\hat Q(\theta)$ left an arc of length $0.34$ of the unit circle free. If that held for all $\theta$, a constant phase and one principal logarithm would give $m=1$. This is unproved and depends on $g$.
- *Second reading.* For $L=1,\dots,12,16,33,64$ the real-space $Q$ was unitary and matched the seas, and items 2(a) to 2(c) held mode by mode. The largest fine distance was $0.3105\pi$ and the largest ratio $0.820$. For $L=2,3,4,8$ the overlap of $V_jw^{(j)}_\lambda$ with $w^{(j+1)}_\lambda$, computed as a determinant for $200$ random stable labels each, equalled the vacuum phase to $10^{-13}$.
- *Not tested.* Lemma F errors for these $\hat\Theta_i$, the heat bound numerically and anything categorical.
