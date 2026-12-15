# Matrix elements of the dimer probe on all finite-energy labels

*15 December 2026. W40. GPT-6.3 Astra proposed the argument. Opus 5.5 tested it, repaired it and wrote it up. Sonnet 5.5 checked the proof independently. The scope and constants below incorporate that reading. See the [review](reviews/dimer-matrix.md).*

**Question.** Renormalise the two-site probe $Z$ of [W38](dimer-probe.md) by $(-1)^Ln^{1/4}$. Do its matrix elements between any two fixed labels of [W31](dimer-spectrum.md) converge, which charges survive, and are they controlled well enough to give convergence in operator norm between two heat collars on the whole finite ring?

**Answer in brief.** Yes. Between a Ramond label $\lambda$ and a Neveu–Schwarz label $\mu$ with equal particle number the probe is an exact scalar $C_n$ times the renormalised bare overlap $g_n=(-1)^Ln^{1/4}\langle w_\lambda|w_\mu\rangle$, divided by $\sqrt{1-u_p^2}$. All other matrix elements vanish or are exponentially small. The modulus of the overlap is the W38 reference value times a product over the finitely many changed levels. Each changed level carries a weight with an exact Gamma-function form and each pair of them carries one chord. The power of $n$ is exactly $-Q(Q+1)$, where $Q$ is the difference of the right edge charges, so the limit is non-zero exactly for $Q=0,-1$. There $C_n\to\pm\frac i4$. Read as a Cauchy determinant on the changed levels, the same product gives $|g_n|\le C'\exp\big(C'\sqrt{1+E}\log(2+E)\big)$ for all labels of total energy $E\le n/8$. For the penalties of W37 the scaled spectrum off the stable labels lies above $\Lambda_n$ with $\Lambda_n/\log n\to\infty$, so a cutoff at $A\log n$ and dominated convergence give
$$\big\lVert e^{-bK_n}X_ne^{-cK_n}-T_ne^{-bK}Xe^{-cK}T_n^*\big\rVert\to0\qquad(b,c>0)$$
on all of $K_{1,n}$, unstable and leaked vectors included.

## 1. Setting

Notation is that of W31 §1 and W38 §1. Throughout $n=4L$ and $N=2L=n/2$. The threshold $p_0$ of W31 is unrelated to $N$.

**Levels.** A *level* is a point of $\frac12\mathbb Z$ in $(-\frac n2,\frac n2]$, with $z_v=e^{2\pi iv/n}$. For a set $V$ of levels, $|V\rangle$ is the wedge of the $u_{2\pi v/n}$ in increasing order of $v$. The mode $(\varepsilon,j)$ of W31 is the level $\varepsilon L+j$. Put $R_0=\{-L+1,\dots,L\}$ and $S_0=\{-L+\frac12,\dots,L-\frac12\}$, so $|R_0\rangle=\Omega_n^-$ and $|S_0\rangle=\Omega_n^+$, and $D_0=|\langle R_0|S_0\rangle|$. For a label $\lambda$ let $V(\lambda)$ be its occupied set. Then $w_\lambda=\epsilon_n(\lambda)|V(\lambda)\rangle$ with a sign $\epsilon_n(\lambda)$ fixed by the order of W31.

**Charges.** Let $q_\varepsilon(\lambda)$ be the number of particles minus holes of $\lambda$ on the branch $\varepsilon$, so $p(\lambda)=N+q_++q_-$. For a Ramond label $\lambda$ and a Neveu–Schwarz label $\mu$ with $p(\lambda)=p(\mu)$ put
$$Q=q_+(\lambda)-q_+(\mu)=q_-(\mu)-q_-(\lambda),\qquad\alpha=Q+\tfrac12,\qquad E=E(\lambda)+E(\mu).$$

**Operators.** $Z$ is the probe of W38 at the sites $0,1$ and $u_p=\langle\eta_p,\zeta_p\rangle=\nu^{p/2}d^{1-p/2}$ by [W27](dimer-local.md) item 1. The *bare twist* is the partial isometry from $D_n^+$ onto $D_n^-$
$$\mathfrak G_n=\sum_{p\ \mathrm{even}\ \ge p_0}\Theta\big(1_{\Lambda^p}\otimes|\chi_p^-\rangle\langle\chi_p^+|\big)\Theta^* ,$$
the identity on positions with the Neveu–Schwarz dimer vector replaced by the Ramond one. Put $X_n=(-1)^Ln^{1/4}Z$ and $G_n=(-1)^Ln^{1/4}\mathfrak G_n$, so $\lVert X_n\rVert\le n^{1/4}\lVert Z\rVert$ and $\lVert G_n\rVert=n^{1/4}$.

**Forms.** Let $\mathcal D\subset\mathcal H$ be the finite span of the labels. For $\xi,\eta\in\mathcal D$ put $x_n(\xi,\eta)=\langle T_n\xi,X_nT_n\eta\rangle$ and $g_n(\xi,\eta)=\langle T_n\xi,G_nT_n\eta\rangle$, antilinear in $\xi$. Write $x_n(\lambda,\mu)$ on labels. These are the objects that the companion W41 uses.

**Change set.** For level sets $R\subset\mathbb Z$ and $S\subset\mathbb Z+\frac12$ of equal size $p$ put $f=1_R-1_S$ and $\sigma=1_{R_0}-1_{S_0}$. The *change set* is $\Delta=\{f\ne\sigma\}$. On it $\delta_x=f_x-\sigma_x=\pm1$, and $t_x=+1$ if $x\in R\cup S$ and $t_x=-1$ otherwise. So $\sum\delta_x=0$, $\Delta_\pm=\{\delta=\pm1\}$ have a common size $k$, and $\sum t_x=2(p-N)$. Put
$$W_x=\prod_{y\ne x}|z_x-z_y|^{\sigma_y},\qquad w_x=\big(\tfrac2n\big)^{t_x/2}W_x^{\delta_x}.$$
A changed level is *right* if positive and *left* otherwise. For $R=V(\lambda)$ and $S=V(\mu)$ one checks $Q=\sum_{x\ \rm right}\delta_x$.

**Gamma weights.** Put $r(a)=\Gamma(a+\frac12)/\Gamma(a)$ for $a>0$. For $t\in\frac12\mathbb Z$ let $\sigma^\infty(t)$ be $0$ if $t>0$, $1$ if $t\le0$ is an integer and $-1$ if $t\le-\frac12$ is a half-integer. Put $a(t)=t$ for $t>0$, $a(t)=\frac12-t$ for $t\le0$, and $\omega(t)=2^{-\sigma^\infty(t)}\sqrt\pi\,r(a(t))$.

## 2. Results

**Theorem (W40).** For items 1 to 6 let $n=4L\ge\max\{8(p_0+2),64\}$. We use $d\ge\sqrt2$, automatic in W31 since $B\otimes B$ contains the unit once and at least one other simple of dimension at least one. The corollaries take $n\to\infty$ above the threshold $n_1$ of W31.

1. *Reduction.* Let $\lambda$ be a Ramond and $\mu$ a Neveu–Schwarz label, both stable. Then $x_n(\lambda,\mu)=g_n(\lambda,\mu)=0$ unless $p(\lambda)=p(\mu)=p$, and then exactly
$$g_n(\lambda,\mu)=(-1)^Ln^{1/4}\langle w_\lambda|w_\mu\rangle,\qquad x_n(\lambda,\mu)=\frac{C_n(\lambda,\mu)}{\sqrt{1-u_p^2}}\,g_n(\lambda,\mu),\qquad C_n=\frac{(1-\rho)^2+\rho|\tau|^2}4,$$
with $\rho,\tau$ of W38 for $R=V(\lambda)$, $S=V(\mu)$. Also $x_n(\mu,\lambda)=\overline{x_n(\lambda,\mu)}$. On two stable labels of one band $g_n=0$ and $|x_n|\le2n^{1/4}d^{2-n/16}$, and $(1-u_p^2)^{-1/2}\le2$.
2. *Change set.* For level sets $R\subset\mathbb Z$, $S\subset\mathbb Z+\frac12$ of equal size,
$$|\langle R|S\rangle|=D_0\prod_{x\in\Delta}w_x\prod_{\substack{x<y\\x,y\in\Delta}}|z_x-z_y|^{\delta_x\delta_y}=D_0\,|\det M|,\qquad M_{ab}=\frac{w_aw_b}{z_a-z_b}\quad(a\in\Delta_+,\ b\in\Delta_-).$$
3. *Weights.* Let $x=L+t$ with $|t|\le n/8+\frac12$. Then $\sigma_x=\sigma^\infty(t)$ and exactly
$$W_x=\Big(\frac n2\Big)^{\sigma_x}\frac{r(a(t))}{r(N+t)}\,e^{\Phi_x},\qquad|\Phi_x|\le\tfrac34,\qquad\Phi_x\to\tfrac12\log\tfrac\pi2\ \text{ for fixed }t.$$
Hence $n^{1/2-\sigma_x}W_x\to\omega(t)$, and $\frac1{10}(1+|t|)^{1/2}\le n^{1/2-\sigma_x}W_x\le10(1+|t|)^{1/2}$. On the left, $W_{1/2-x}=W_x^{-1}$.
4. *Fixed labels.* Fix $\lambda$ Ramond and $\mu$ Neveu–Schwarz with $p(\lambda)=p(\mu)=p$. Then $n^{Q(Q+1)}|\langle w_\lambda|w_\mu\rangle|/D_0\to\ell(\lambda,\mu)\in(0,\infty)$, where
$$\ell=2^{\,p-N-Q^2}\prod_{x\ \rm right}\omega(x-L)^{\delta_x}\prod_{x\ \rm left}\omega\big(\tfrac12-x-L\big)^{-\delta_x}\prod_{\substack{x<y\ \text{on one edge}}}\big(2\pi|x-y|\big)^{\delta_x\delta_y}.$$
The sign $s_n=(-1)^{I(R,S)-I(R_0,S_0)}\epsilon_n(\lambda)\epsilon_n(\mu)$, with $I(R,S)=\#\{(r,s)\in R\times S\colon r<s\}$, is eventually constant, with limit $s(\lambda,\mu)$. Hence $g_n(\lambda,\mu)\to g(\lambda,\mu)$, where
$$g=s\,e^{i\pi\alpha/2}\sqrt{C_0}\,\ell\quad\text{if }Q\in\{0,-1\},\qquad g=0\quad\text{otherwise},$$
and $C_0=0.73739\ldots$ is the constant of W38 item 5. The rate of decay is $n^{-Q(Q+1)}$.
5. *Ratio.* On fixed labels $\rho\to e^{-i\pi\alpha}$ and $\tau\to-2i\alpha$, so $C_n\to\frac14\big[(1-e^{-i\pi\alpha})^2+4\alpha^2e^{-i\pi\alpha}\big]=(-1)^{Q+1}i(\alpha^2-\frac12)$, which equals $\frac i4$ at $\alpha=\frac12$ and $-\frac i4$ at $\alpha=-\frac12$. Hence $x_n\to x$ on $\mathcal D$, with
$$x(\lambda,\mu)=\tfrac i4\,\mathrm{sgn}(\alpha)\,g(\lambda,\mu),\qquad x(\mu,\lambda)=\overline{x(\lambda,\mu)},$$
and $x=0$ on each band. Also $\tau_2=\sum_Sz_s^2-\sum_Rz_r^2\to0$, as W41 uses. The probe is a universal multiple of the bare twist on the two surviving charge differences.
6. *Uniform bound.* There is an absolute $C'$ such that, for all such $n$ and all labels with $E\le n/8$, which are stable,
$$|g_n(\lambda,\mu)|+|x_n(\lambda,\mu)|\le B(E)=C'\exp\big(C'\sqrt{1+E}\,\log(2+E)\big),$$
and the limits obey the same bound.

**Corollary 1 (two heat collars).** Assume (N), (A) and (T) of W31 with $\Lambda_n/\log n\to\infty$. For $b,c>0$ the matrices $e^{-bE(\lambda)}x(\lambda,\mu)e^{-cE(\mu)}$ and $e^{-bE(\lambda)}g(\lambda,\mu)e^{-cE(\mu)}$ define Hilbert–Schmidt operators $e^{-bK}Xe^{-cK}$ and $e^{-bK}Ge^{-cK}$ on $\mathcal H$, and
$$\big\lVert e^{-bK_n}X_ne^{-cK_n}-T_ne^{-bK}Xe^{-cK}T_n^*\big\rVert\to0,\qquad\big\lVert e^{-bK_n}G_ne^{-cK_n}-T_ne^{-bK}Ge^{-cK}T_n^*\big\rVert\to0 .$$
For the single translated penalty of the W31 Corollary, [W30](hopping-gap.md) makes $\Lambda_n$ of order $n$ and [W29](hopping-comparison.md) of order $n/(1+\log n)^D$, so the hypothesis holds.

**Corollary 2 (trace norm).** If moreover $\sup_n\mathrm{Tr}\,e^{-sK_n}<\infty$ for every $s>0$, both convergences hold in trace norm. This bound follows from [W37](dimer-character.md) item 3 for both lists in W31, including the single translated penalty of width three or four. For other choices it remains a hypothesis.

**Corollary 3 (separated products).** Under Corollary 1, for $m\ge2$ let $F_n^{(1)},\dots,F_n^{(m)}$ each be $X_n$, $G_n$ or $G_n^*$, with limits $F^{(i)}$. For $b_1,\dots,b_{m-1}>0$, finitely supported $\xi,\eta$ and any $\varepsilon>0$,
$$\big\langle T_n\xi,F_n^{(1)}e^{-b_1K_n}F_n^{(2)}\cdots e^{-b_{m-1}K_n}F_n^{(m)}T_n\eta\big\rangle\to\big\langle e^{\varepsilon K}\xi,\,Y_1Y_2\cdots Y_m\,e^{\varepsilon K}\eta\big\rangle,$$
with $Y_1=e^{-\varepsilon K}F^{(1)}e^{-b_1K/2}$, $Y_i=e^{-b_{i-1}K/2}F^{(i)}e^{-b_iK/2}$ and $Y_m=e^{-b_{m-1}K/2}F^{(m)}e^{-\varepsilon K}$. The limit does not depend on $\varepsilon$.

## 3. Proofs

**Item 1.** W38 item 1 holds for every $p$, and the proof of W38 item 2 uses only $h=p/2\ge2$ and W27 item 1, so it holds at every even $p\ge4$ with $u_p$. Hence $ZT_ne_\mu=\Theta\big(n_0n_1w_\mu\otimes Z_{BB}^{[1]}\chi_p^+\big)$ and, $\Theta$ being isometric on each $\Lambda^p\otimes M_p$ with orthogonal ranges, $\langle T_ne_\lambda,ZT_ne_\mu\rangle=\langle w_\lambda|n_0n_1|w_\mu\rangle\langle\chi_p^-,Z_{BB}^{[1]}\chi_p^+\rangle$ for equal $p$ and $0$ otherwise. The second factor is $(1-u_p^2)^{-1/2}$. W38 item 3 holds for any integer $R$ and half-integer $S$ of equal size with the levels distinct modulo $n$ within each set, and the signs $\epsilon_n$ appear on both sides, so $\langle w_\lambda|n_0n_1|w_\mu\rangle=C_n\langle w_\lambda|w_\mu\rangle$. The formula for $g_n$ is the definition of $\mathfrak G_n$. Self-adjointness of $Z$ gives the adjoint. On one band W38 item 2 gives $|\langle\chi_p^\pm,Z_{BB}^{[1]}\chi_p^\pm\rangle|\le|u_p|/(1-|u_p|)\le2|u_p|$, the orbital factor has modulus at most $1$, and $p\ge\frac n8-2\ge6$ by W31 Lemma 3. Thus $|u_p|\le d^{-2}\le\frac12$, giving both factors of $2$. $\square$

**Item 2.** As in W38 item 3, $|\langle R|S\rangle|=(\frac2n)^p|\det A|$ with Cauchy's formula
$$|\det A|=\prod_{x<y}|z_x-z_y|^{f_xf_y}$$
over all levels. Expand $f_xf_y=\sigma_x\sigma_y+\delta_x\sigma_y+\sigma_x\delta_y+\delta_x\delta_y$. The first terms with $(\frac2n)^N$ give $D_0$. The mixed terms give $\prod_xW_x^{\delta_x}$. The ratio $(\frac2n)^{p-N}$ is $\prod_x(\frac2n)^{t_x/2}$. The last product is $|\det[(z_a-z_b)^{-1}]_{a\in\Delta_+,b\in\Delta_-}|$ by Cauchy's formula again, and the weights go into rows and columns. $\square$

**Item 3.** Pair $L-j\in R_0$ with $L-j-\frac12\in S_0$ for $j=0,\dots,N-1$. With $\varphi(u)=\log|2\sin\frac{\pi u}n|$,
$$\log W_x=\sum_{j=0}^{N-1}\big[\varphi(t+j)-\varphi(t+j+\tfrac12)\big],$$
omitting the one vanishing argument, which exists exactly when $x\in R_0$ (a numerator) or $x\in S_0$ (a denominator). Write $\varphi(u)=\log\frac{2\pi|u|}n+F(\frac un)$ with $F(v)=\log\frac{\sin\pi v}{\pi v}$, even, concave and smooth on $(-1,1)$ with $F(0)=0$. The logarithms of $\frac{2\pi}n$ leave $(\frac n{2\pi})^{\sigma_x}$. The products of $|t+j|$ and $|t+j+\frac12|$ are finite Gamma quotients, and with $\Gamma(\frac12)^2=\pi$ they equal
$$\frac{r(t)}{r(N+t)}\ (t>0),\qquad\pi\,\frac{r(\frac12-t)}{r(N+t)}\ (t\in-\mathbb N_0),\qquad\frac1\pi\,\frac{r(\frac12-t)}{r(N+t)}\ (t\in-\mathbb N_0-\tfrac12),$$
that is $\pi^{\sigma_x}r(a(t))/r(N+t)$. The rest is $\Phi_x=\sum_j[F(v_j)-F(v_j+\frac1{2n})]$ with $v_j=\frac{t+j}n$. Both arguments lie in $[-\frac18-\frac1{2n},\frac58]$. Since $F''<0$ and $F'(0)=0$, $|F'|\le|F'(\frac58)|<3$ there, so $|\Phi_x|\le\frac N{2n}\cdot3=\frac34$. For fixed $t$ a Riemann sum gives $\Phi_x\to-\frac12\int_0^{1/2}F'=-\frac12F(\frac12)=\frac12\log\frac\pi2$. As $r(N+t)\sim\sqrt{n/2}$, $n^{1/2-\sigma_x}W_x\to2^{-\sigma}\sqrt2\,\sqrt{\pi/2}\,r(a)=\omega(t)$.

For the bounds, log-convexity of $\Gamma$ gives $\Gamma(a+\frac12)^2\le\Gamma(a)\Gamma(a+1)$ and $\Gamma(a+1)^2\le\Gamma(a+\frac12)\Gamma(a+\frac32)$, that is $a(a+\frac12)^{-1/2}\le r(a)\le a^{1/2}$. Since $a(t)\ge\frac12$, $\sqrt{a/2}\le r(a)\le\sqrt a$, and $\frac13(1+|t|)\le a(t)\le1+|t|$. Also $\frac{3n}8-\frac12\le N+t\le\frac{5n}8+\frac12$ and $2^{-\sigma}\in[\frac12,2]$. For $n\ge64$ the lower factor is at least $e^{-3/4}/(2\sqrt{6(5/8+1/128)})>1/10$ and the upper at most $2e^{3/4}\sqrt{2/(3/8-1/128)}<10$. Finally $y\mapsto\frac12-y$ exchanges $R_0$ and $S_0$, so $\sigma_{1/2-y}=-\sigma_y$, and it preserves $|z_x-z_y|$. $\square$

**Item 4.** *Modulus.* All changed levels lie within a fixed $K$ of $\pm L$. Write each factor of item 2 as a power of $n$ times a convergent factor. On the right $w_x=n^{-(1+\delta_x)/2}\,2^{t_x/2}(n^{1/2-\sigma_x}W_x)^{\delta_x}$, using $\sigma=0,t=1$ for an added level and $\delta=-\sigma,t=-1$ for a removed one. On the left item 3 and the reflection give $w_x=n^{-(1-\delta_x)/2}\,2^{t_x/2}(n^{-1/2-\sigma_x}W_x)^{\delta_x}$ with $n^{-1/2-\sigma_x}W_x\to\omega(\frac12-x-L)^{-1}$. A chord on one edge is $\frac{2\pi|x-y|}n(1+o(1))$ and a chord across tends to $2$. Let $a_\pm,b_\pm$ count $\delta=\pm1$ on the right and left, so $a_+-a_-=Q=b_--b_+$. The power of $n$ is
$$-a_+-b_--\tfrac12\big(Q^2-a_+-a_-\big)-\tfrac12\big(Q^2-b_+-b_-\big)=-Q^2-Q .$$
The constants are $2^{\sum t_x/2}=2^{p-N}$, the weights, $(2\pi|x-y|)^{\delta_x\delta_y}$ and $2^{(\sum_{\rm right}\delta)(\sum_{\rm left}\delta)}=2^{-Q^2}$.

*Phase.* Collecting the factors $z_a-z_b=2ie^{i\pi(a+b)/n}\sin\frac{\pi(a-b)}n$ as in the proof of W38 item 4, with $|a-b|<n$, gives for even $p$
$$\langle R|S\rangle=(-1)^{I(R,S)}e^{i\pi(\Sigma R-\Sigma S)/n}|\langle R|S\rangle| ,$$
since $i^{-p}(-1)^{p(p-1)/2}=1$. Here $I(R_0,S_0)=L(2L-1)\equiv L$, so $(-1)^L$ cancels it. Next $\Sigma R-\Sigma S=\sum f_xx=L+2QL+\sum_\Delta\delta_x(x\mp L)$, so the exponential tends to $e^{i\pi(1+2Q)/4}=e^{i\pi\alpha/2}$.

*Sign.* Outside the windows $|x\mp L|\le K$ the sets agree with $R_0,S_0$. Once $L>K+1$ the bulk between the windows holds $2L-c_R$ points of $R$ and $2L-c_S$ points of $S$, with $c_R,c_S$ fixed by $K$. Every term of $I(R,S)-I(R_0,S_0)$ is a count inside the windows or a window count times a bulk count, since pairs inside the bulk are common to both. Every position count in the CAR word that defines $\epsilon_n$ is likewise a window count plus possibly a bulk count. Bulk counts have the fixed parities of $c_R$ and $c_S$, so $s_n$ does not depend on $L$ once $L>K+1$. This argument also fixes each $\epsilon_n(\lambda)$ separately. The increasing-wedge version therefore has the same limit up to the constant product of the two word signs. $\square$

**Item 5.** $\rho=\exp(-2\pi i\sum f_xx/n)\to e^{-i\pi/2-i\pi Q}=e^{-i\pi\alpha}$ by the same sum. Next $\tau=\tau_0-\sum_\Delta\delta_xz_x$ with $\tau_0=\csc\frac\pi n(1-e^{i\pi/n})=-ie^{i\pi/2n}\sec\frac\pi{2n}\to-i$ by W38 item 4, and $z_x\to\pm i$ on the right and the left, so $\tau\to-i-2iQ=-2i\alpha$. The squares of each reference set are $2L$ equally spaced points of the circle, so $\tau_2=-\sum_\Delta\delta_xz_x^2\to\sum_\Delta\delta_x=0$. At $\alpha=\frac12$, $(1+i)^2-i=i$, and at $\alpha=-\frac12$, $(1-i)^2+i=-i$. Since $u_p\to0$, item 1 gives $x_n\to\frac i4\mathrm{sgn}(\alpha)g$ for $Q\in\{0,-1\}$, while for other $Q$ the factor $C_n$ stays bounded and $g_n\to0$. $\square$

**Item 6.** Every changed level is a flipped mode with $|j|\le E$, and across both bands at most $8r+2$ modes have $|j|\le r$, since $j$ runs over the half-step grid on two branches. In increasing order of $|j|$ the $i$th change has $|j|\ge(i-2)/8$. Summing from $i=3$ to $h=2k$ gives $h\le2+4\sqrt E$. For the left levels reflection gives the offset $\frac12-j$, so all offsets in item 3 have modulus at most $E+\frac12\le n/8+\frac12$. Item 3 and its reflection give $|w_x|\le10\sqrt2(2+E)^{1/2}n^{e_x}$ with $e_x=-\frac{1+\delta_x}2$ on the right and $-\frac{1-\delta_x}2$ on the left. On one edge $e_a+e_b=-1$ for $a\in\Delta_+$, $b\in\Delta_-$, and $|z_a-z_b|\ge4|a-b|/n\ge2/n$. Across, $e_a+e_b\le0$ and $|a-b|\in[\frac n2-2E,\frac n2+2E]\subset[\frac n4,\frac{3n}4]$ gives $|z_a-z_b|\ge\sqrt2$. So every $|M_{ab}|\le200(2+E)$, and Hadamard's inequality gives
$$|\det M|\le\big(200(2+E)\sqrt k\big)^k\le\exp\big(C\sqrt{1+E}\log(2+E)\big).$$
Then $|g_n|\le n^{1/4}D_0|\det M|$, where $n^{1/4}D_0$ is bounded since it converges by W38 item 5. For $x_n$, $|\rho|=1$ and $|\tau|\le\sec\frac\pi{2n}+h$ give $|C_n|\le1+(2+h)^2/4$, and $(1-u_p^2)^{-1/2}\le2$. On one band item 1 applies. $\square$

**Corollary 1.** Fix $A>1/(4\min\{b,c\})$ and let $P_n$ be the spectral projection of $K_n$ on $[0,A\log n]$. W31 item 3 gives $K_n\ge0$, so the heat factors are contractions, and
$$\big\lVert e^{-bK_n}X_ne^{-cK_n}-P_ne^{-bK_n}X_ne^{-cK_n}P_n\big\rVert\le n^{1/4}\lVert Z\rVert\big(n^{-bA}+n^{-cA}\big)\to0 .$$
Once $\Lambda_n>A\log n$, W31 item 4 puts $\mathrm{ran}\,P_n$ inside $\mathrm{ran}\,T_n$, so $P_n=T_n\Pi_nT_n^*$ with $\Pi_n$ the projection onto the stable labels with $E_n(\lambda)\le A\log n$. Then $P_ne^{-bK_n}X_ne^{-cK_n}P_n-T_ne^{-bK}Xe^{-cK}T_n^*=T_n\mathcal E_nT_n^*$, where
$$\mathcal E_n(\lambda,\mu)=1_{\Pi_n}(\lambda)1_{\Pi_n}(\mu)\,e^{-bE_n(\lambda)}x_n(\lambda,\mu)e^{-cE_n(\mu)}-e^{-bE(\lambda)}x(\lambda,\mu)e^{-cE(\mu)},$$
since $T_n$ kills unstable labels. Its operator norm is at most its Hilbert–Schmidt norm. Each entry tends to $0$ by items 4 and 5 and W31 item 2. By W31 item 2, $E_n(\lambda)\ge0.78(E(\lambda)-\frac14)$, so on $\Pi_n$ the total energy is $O(\log n)\le n/8$ and item 6 applies. With $s=\min\{b,c\}$ each entry is at most $2e^{(b+c)/4}e^{-0.78s(E(\lambda)+E(\mu))}B(E(\lambda)+E(\mu))$. Since $B(E)^2e^{-0.78sE}$ is bounded and
$$\mathrm{Tr}\,e^{-sK}=\sum_\lambda e^{-sE(\lambda)}\le2\prod_{\rm modes}\big(1+e^{-s|j|}\big)<\infty,$$
the squares are summable, and dominated convergence gives $\lVert\mathcal E_n\rVert_2\to0$. The same bound with $n$ removed shows that $e^{-bK}Xe^{-cK}$ is Hilbert–Schmidt. For $G_n$ repeat the argument with $\lVert G_n\rVert=n^{1/4}$. $\square$

**Corollary 2.** For the two lists of W37 its trace-norm estimate gives $\mathrm{Tr}\,e^{-sK_n}\to\mathrm{Tr}\,e^{-sK}$ since $T_n^*T_n\to1$ strongly and the limiting heat is trace class. The finitely many smaller rings give finite traces. Let $Y_n$ and $Y$ be the two sides of Corollary 1 at $(b,c)$ and $Y_n',Y'$ those at $(\frac b2,\frac c2)$. Put $A_n=e^{-bK_n/2}T_n-T_ne^{-bK/2}$ and $A_n'$ likewise with $c$. Then
$$Y_n-T_nYT_n^*=e^{-bK_n/2}(Y_n'-T_nY'T_n^*)e^{-cK_n/2}+(T_ne^{-bK/2}+A_n)Y'(T_ne^{-cK/2}+A_n')^*-T_ne^{-bK/2}Y'e^{-cK/2}T_n^* .$$
The first term has trace norm at most $(\mathrm{Tr}\,e^{-bK_n}\mathrm{Tr}\,e^{-cK_n})^{1/2}\lVert Y_n'-T_nY'T_n^*\rVert\to0$ by the hypothesis and Corollary 1. $A_n$ vanishes on unstable labels and is diagonal on stable ones, so $\lVert A_n\rVert_2^2=\sum|e^{-bE_n/2}-e^{-bE/2}|^2\to0$ by dominated convergence. The remaining difference is a sum of products of a Hilbert–Schmidt factor tending to $0$, the bounded $Y'$ and a bounded Hilbert–Schmidt factor. $\square$

**Corollary 3.** For finite $\xi$, $T_n\xi=e^{-\varepsilon K_n}T_n\xi_n$ with $\xi_n=\sum_\lambda\xi_\lambda e^{\varepsilon E_n(\lambda)}e_\lambda\to e^{\varepsilon K}\xi$. Split each $e^{-b_iK_n}$ in halves. Each factor then converges in norm to $T_nY_iT_n^*$ by Corollary 1, so the norms are bounded and the product converges in norm to $T_nY_1\Pi^{\rm st}_nY_2\cdots\Pi^{\rm st}_nY_mT_n^*$, where $\Pi^{\rm st}_n=T_n^*T_n$. As $Y_i$ is Hilbert–Schmidt and $\Pi^{\rm st}_n\to1$ strongly, $\lVert Y_i(1-\Pi^{\rm st}_n)\rVert\le\lVert(1-\Pi^{\rm st}_n)Y_i^*\rVert_2\to0$. For finite $\xi,\eta$ the factors $e^{\pm\varepsilon K}$ cancel in the absolutely convergent label sums, so the limit does not depend on $\varepsilon$. $\square$

## 4. Scope and what is not claimed

- **Hypotheses.** Items 1 to 6 use W11 slot calculus, W27 item 1, the definitions and Lemma 3 of W31, and W38 items 1 to 3 and 5. They use the stated size threshold and no transfer input. Corollaries 1 and 3 need (N), (A), (T) of W31 and $\Lambda_n/\log n\to\infty$. The bare condition $ng_n\to\infty$ of (T) is not enough. Corollary 2 also needs a uniform heat-trace bound on all of $K_{1,n}$, supplied by W37 for the indicated penalties.
- **Not claimed.** Even on the NS vacuum $\Omega_n$ the unheated vector fails to converge in norm. W38 item 2 gives $\|X_n\Omega_n\|\ge n^{1/4}\sqrt{\kappa_n}\|\ell_{\rm leak}\|\to\infty$, with $\kappa_n=\frac14-1/(n^2\sin^2(\pi/n))$ and $\ell_{\rm leak}$ the word leakage of W38. No local affiliation, no field net, no unsmeared operator, no sector recovery. The Ward identity is left to W41. No rate in items 4 and 5. No real-time statement.
- **Bound.** $B(E)$ is what the determinant gives and is far from sharp in the diagnostics. Item 6 is stated for $E\le n/8$, which covers the cutoff of Corollary 1.
- **Sign.** $s(\lambda,\mu)$ is computable from the windows and the order of W31 but is not tabulated. It does not affect moduli or the ratio of item 5.
- **Probe position.** Only the ordered pair $(0,1)$ is treated, as in W38. Translated probes carry the parity string of W38 §4 and the seam pair is not treated.

**Open.** In all sampled cases with $Q\in\{0,-1\}$ the limit $\ell$ was a dyadic rational. The uniform polynomial bound for the limit forms in W41, Theorem B, does not bound the finite rings uniformly. A polynomial replacement for $B(E)$ on those rings remains open.

## 5. Diagnostics

Not evidence for the proofs. The original scripts were kept in scratch. The [orbital tests](../tests/test_dimer_ward.py) check the change-set identity and two-site insertion for five pairs on two rings.

- *Ratio.* For random label pairs of equal but varying $p$ at $n=32$, the coefficient of $ab$ in $\det(O+V\mathrm{diag}(a,b)W)$, computed from four determinants with no interpolation, matched $C_n\langle R|S\rangle$ to $7\times10^{-13}$.
- *Change set.* For ten random pairs with $Q\in\{-1,0,1\}$ the product of item 2, evaluated at 30 digits, matched $|\det O|/D_0$ to $2\times10^{-14}$ at $n=32,64,128$.
- *Limits.* $n^{Q(Q+1)}|\langle R|S\rangle|/D_0$ approached the closed form $\ell$ with error $O(n^{-2})$ up to $n=2048$, including $Q=1$, where it multiplies the decay $n^{-2}$. The Ramond reference and its zero-mode flip give $\ell=1$, so item 4 reproduces W38. Sampled values were $\frac{27}{1024},\frac{15}{128},\frac{9}{256},\frac1{128}$ and $\frac{25}{4096}$ to six digits.
- *Phase.* For twelve pairs, $g_n/|g_n|$ divided by $e^{i\pi\alpha/2}$ approached $\pm1$ with a fixed sign at $L=8,\dots,12,16,17$, odd and even $L$ alike, with residual phase $O(1/n)$.
- *Weights.* $\log\big(n^{1/2-\sigma}W_x(1+|t|)^{-1/2}\big)$ over $|t|\le n/8$ stayed in $[-0.70,1.30]$ at $n=64,256,1024,4096$, inside the proved $[\log\frac1{10},\log10]$.
- *Growth.* In the second reading, the maximum of $n^{1/4}|\langle w_\lambda|w_\mu\rangle|$ among 3844 equal-count pairs with $Q=0,-1$ and $E\le7$ at $n=1024$ exceeded $\sqrt{C_0}$ by a relative $4.7\times10^{-6}$. The excess fell by about four per doubling. Several excited pairs also attained $\ell=1$.
- *Heat on labels.* For the 1932 pairs of equal $p$ with $E(\lambda),E(\mu)\le3$ and $b=c=\frac12$, the Hilbert–Schmidt norm of the label part of $\mathcal E_n$, with $x_n$ from full determinants and $x$ from items 4 and 5, was $0.190,0.093,0.046,0.023$ at $n=32,64,128,256$.
- *Not tested.* Corollaries 1 to 3 on the full ring and categorical instances of the probe calculation.

## 6. Dependencies

[W11](hopping.md) for slots. [W27](dimer-local.md) item 1 for $u_p$. [W31](dimer-spectrum.md) §1, Lemma 3 and items 2 to 4. [W37](dimer-character.md) item 3 for Corollary 2. [W38](dimer-probe.md) items 1 to 3 and 5, with distinct levels modulo $n$. [W29](hopping-comparison.md) or [W30](hopping-gap.md) through the W31 Corollary for the rate in Corollary 1. Cauchy's determinant, Hadamard's inequality, log-convexity of $\Gamma$ and dominated convergence are standard. None of these uses W40.
