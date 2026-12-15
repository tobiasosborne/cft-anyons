# The spectrum of the penalised ring on the stable labels

*15 December 2026. W31. GPT-6.3 Astra proposed the argument. Sonnet 5.5 refereed it, repaired it and wrote it up. A second reading by Opus 5.5 is in the [review](reviews/dimer-spectrum.md). It matched the inputs to W28′, W29 and W30, added the Corollary for one translated penalty and removed stale caveats. A third reading by Sonnet 5.5 rechecked the Corollary alone against W27, W28, W28′, W29 and W30 and made its kernel step self-contained.*

**Question.** Take the physical ring of $Y=1\oplus B$ with uniform hopping and a fixed-range penalty on fully occupied blocks. Suppose the penalty annihilates the two dimer bands and costs a gap everywhere else. What is the exact low spectrum, and do heat, real time and rotation converge on the stable labels?

**Answer in brief.** Under two stated inputs the spectrum is exact. The first is that every cyclic window of the penalty kills the two dimer words. The second is a gap off the dimer subspace on the physical sites. For one translated penalty $q_r$ of [W28′](dimer-range.md), with $r=3$ when $d>\sqrt2$, half-$E_8$ included, and $r=4$ when $d=\sqrt2$, the first input is W28′ item 7 and the second is [W30](hopping-gap.md) or [W29](hopping-comparison.md) under the block gap of [W28](dimer-gap.md) (Corollary). Every penalty term acts on one slot configuration $J$ at a time as a sub-sum of the word operator, so it kills the dimer vectors for every positive coupling. On the dimer subspace the Hamiltonian is free hopping. The stable labels are therefore exact eigenvectors of $K_n$ and of the rotation, with explicit orbital energies. The ground state is unique and is the Neveu–Schwarz vacuum. The Ramond reference sits at $n\tan\frac\pi{2n}/2\pi\to\frac14$ and is twofold degenerate through the two zero modes. The complement of the stable subspace has rescaled energy at least $\min\{n/7,\,ng_n/4\pi\}\to\infty$. Hence $\|e^{-tK_n}-T_ne^{-tK}T_n^*\|\to0$ for each $t>0$ with an explicit rate, real time and rotations converge strongly on labels, and every fixed spectral multiplicity of the continuum $K$ is attained exactly. The obstruction of W26 item 6 concerns free hopping, whose low spectrum is exponentially degenerate outside the dimer lines. Here those states lie in the complement and are lifted. Nothing is claimed uniformly as $t\to0$ or for real time in norm.

## 1. Setting

**Category and ring.** Let $\mathcal C$ be a unitary fusion category and $B$ a simple self-dual object with $d=d_B>1$. Put $Y=1\oplus B$, take the trivial puncture and write $K_{1,n}=\mathrm{Hom}(1,Y^{\otimes n})$ and $M_p=\mathrm{Hom}(1,B^{\otimes p})$. Sites are $y=0,\dots,n-1$, so the site $j$ of [W11](hopping.md) is $y+1$. The slot isometries $\iota_J\colon B^{\otimes p}\to Y^{\otimes n}$ place $i_B$ at $J$ and $i_0$ elsewhere, and
$$\Theta\colon\Lambda^p\mathbb C^n\otimes M_p\to K_{1,n},\qquad\Theta(e_J\otimes m)=\iota_Jm,$$
is an isometry on each $p$, with orthogonal ranges for distinct $p$ summing to $K_{1,n}$. The right bend $C$ acts unitarily on $M_p$ with $C^p=1$. Write $M_{p,\lambda}$ for its $\lambda$-eigenspace. Three facts of W11 are used, read on sites $0,\dots,n-1$.

- *W11.1.* $U\iota_Jm=\iota_{J+1}m$ if $n-1\notin J$, and $U\iota_Jm=\iota_{\{0\}\cup(J\setminus\{n-1\})+1}Cm$ otherwise. So $U^n=1$.
- *W11.2.* On $\Lambda^p\mathbb C^n\otimes M_{p,\lambda}$, $U=\Lambda^p(s_\gamma)\otimes1$ with $\gamma=(-1)^{p-1}\lambda$, where $s_\gamma e_y=e_{y+1}$ for $y<n-1$ and $s_\gamma e_{n-1}=\gamma e_0$.
- *W11.3.* The hopping $H^{\rm hop}_n=\sum_{y}U^y(b(-1)\otimes1)U^{-y}$ with $t_j=-1$ and $v_j=0$ equals $d\Gamma_p(h^\gamma)\otimes1$ on that block, with $h^\gamma=-(s_\gamma+s_\gamma^*)$.

**Plane waves.** Put $u_\kappa(y)=n^{-1/2}e^{i\kappa y}$. Then $s_\gamma u_\kappa=e^{-i\kappa}u_\kappa$ exactly when $e^{i\kappa n}=\gamma^{-1}$, and $h^\gamma u_\kappa=-2\cos\kappa\,u_\kappa$. For $\gamma=-1$ the admissible $\kappa$ form $\frac{2\pi}n(\mathbb Z+\frac12)$ and for $\gamma=1$ they form $\frac{2\pi}n\mathbb Z$.

**The physical Hamiltonian.** Fix a finite list of orthogonal projections $q_s\in\mathrm{End}(B^{\otimes k_s})$, $s\in\mathcal S$, with couplings $\mu_s>0$, none depending on $n$, and put $w=\max_sk_s$. Put $\pi_s=i_B^{\otimes k_s}q_s(i_B^{\otimes k_s})^*\in\mathrm{End}(Y^{\otimes k_s})$ and, for $n=4L>w$,
$$F_n=\sum_{s\in\mathcal S}\mu_s\sum_{y=0}^{n-1}U^y(\pi_s\otimes1_{Y^{\otimes(n-k_s)}})U^{-y},\qquad H_n=H^{\rm hop}_n+F_n,$$
$$E_n=-2\csc\tfrac\pi n,\qquad K_n=\tfrac n{4\pi}(H_n-E_n).$$
Each term acts on $k_s\le w$ consecutive sites, all occupied, and the translates include those through the seam. Two lists are in view. One is the single $q_r$ of [W28′](dimer-range.md) with $w=r$. The other is the block penalties $q_l$, $l\in\{2b,2b+1,2b+2\}$, of [W28](dimer-gap.md) with every translate charged. Since $U^n=1$ the sum is well defined, $F_n\ge0$, and $H_n$ commutes with $U$.

**Word operators.** For $p\ge k_s$ and $i\in\mathbb Z_p$ let $q_s^{[i]}=C^{i-1}(q_s\otimes1_{B^{\otimes(p-k_s)}})C^{1-i}$ on $M_p$, a projection. Put $G_p=\sum_s\mu_s\sum_{i\in\mathbb Z_p}q_s^{[i]}\ge0$, omitting $s$ with $k_s>p$. For $i\le p-k_s+1$ this is $q_s$ on the letters $i,\dots,i+k_s-1$. The other $i$ are the windows through the seam of the word.

**Dimer data.** For even $p=2h\ge4$ let $\eta_p,\zeta_p,\chi_p^\pm$ be as in [W27](dimer-local.md) §1, with $\chi_p^\pm=(\eta_p\pm\zeta_p)/\|\eta_p\pm\zeta_p\|$. Fix an even $p_0\ge4$. Put $D_n^\sigma=\Theta\big(\bigoplus_{p\ \rm even\ \ge p_0}\Lambda^p\mathbb C^n\otimes\chi_p^\sigma\big)$ for $\sigma=\pm$, $D_n=D_n^+\oplus D_n^-$ and let $P_{\rm dim}$ project onto $D_n$.

**References and modes.** Write $\Omega_n^+$ for the wedge, in increasing $k$, of the $u_k$ with $k=2\pi j/n$ and $j=-L+\frac12,\dots,L-\frac12$. Put $\Omega_n^-=\Gamma(h^{\rm shift})\Omega_n^+$ with $h^{\rm shift}(y)=e^{i\pi y/n}$, which is the wedge over $j=-L+1,\dots,L$. A *mode* is a pair $(\varepsilon,j)$ with $\varepsilon=\pm1$ and $\kappa=\varepsilon\frac\pi2+\frac{2\pi j}n$. Here $j\in\mathbb Z+\frac12$ for $\sigma=+$ and $j\in\mathbb Z$ for $\sigma=-$. The reference $\Omega_n^\sigma$ occupies the modes with $\varepsilon j<0$ and, for $\sigma=-$ only, the mode $(+1,0)$. The sector $\sigma=+$ is antiperiodic (NS) and $\sigma=-$ is periodic (R).

**Labels.** A *label* $\lambda=(\sigma,S)$ has $S$ a finite set of distinct modes of even cardinality. It is *stable at $n$* if $|2\pi j/n|<3\pi/8$ for every $(\varepsilon,j)\in S$. Order the factors from left to right by increasing $\varepsilon$ and then increasing $j$. For the two periodic zero modes this puts the creator on the left and the annihilator on the right, acting first. Any other fixed order gives a diagonal change of basis by signs. Let $w_\lambda$ be the product over $S$ in that order of $a^*(u_\kappa)$ for the vacant modes and $a(u_\kappa)$ for the occupied ones, applied to $\Omega_n^\sigma$. It lies in $\Lambda^{p(\lambda)}\mathbb C^n$ with $p(\lambda)=\frac n2+\#\text{particles}-\#\text{holes}$, which is even. Let $\mathcal H$ have orthonormal basis $(e_\lambda)$ over all labels. Define $T_n\colon\mathcal H\to K_{1,n}$ by
$$T_ne_\lambda=\Theta\big(w_\lambda\otimes\chi_{p(\lambda)}^\sigma\big)$$
if $\lambda$ is stable at $n$ and $p(\lambda)\ge p_0$, and $T_ne_\lambda=0$ otherwise.

**Limit operators.** Put $\delta_+=0$ and $\delta_-=\frac14$. On $\mathcal H$ let
$$Ke_\lambda=E(\lambda)e_\lambda,\quad E(\lambda)=\delta_\sigma+\sum_{(\varepsilon,j)\in S}|j|,\qquad Pe_\lambda=\Big(\sum_{(\varepsilon,j)\in S}\varepsilon|j|\Big)e_\lambda,\qquad R_x=e^{-ixP}.$$
So a particle carries the phase $e^{-ijx}$ and a hole the inverse, and the references carry $1$. Clearly $K\ge|P|$. A *macroscopic rotation* by $x$ is $U^{r_n}$ with $4\mid r_n$ and $2\pi r_n/n\to x$, for instance $r_n(x)=4\lfloor nx/8\pi\rfloor$.

**Inputs.** Nothing else is assumed.

- **(N)** For even $p=2h\ge4$, $C\zeta_p=\eta_p$ and $\eta_p\ne\pm\zeta_p$. Hence $C\chi_p^\pm=\pm\chi_p^\pm$. This is [W27](dimer-local.md) item 1 and its Lemma 1, which give $C\eta_p=\zeta_p$, $C\zeta_p=\eta_p$ and $|\langle\eta_p,\zeta_p\rangle|=d^{1-h}<1$. It is used only to make the two lines well defined, in $M_{p,\pm1}$.
- **(A) Kernel inclusion.** For every even $p\ge p_0$, $\eta_p,\zeta_p\in\ker G_p$, so every cyclic window $q_s^{[i]}$ kills both. For the single $q_r$ this is W28′ item 7. For the block penalties it is W28 item 6. Only the inclusion is used, apart from Remark 1, which uses $\ker G_{n/2}=\mathrm{span}\{\eta_{n/2},\zeta_{n/2}\}$.
- **(T) Gap off the dimer subspace.** There are $n_T$ and numbers $g_n>0$ with $ng_n\to\infty$ such that $H_n\ge E_n+g_n(1-P_{\rm dim})$ for every $n=4L\ge n_T$. For the single $q_r$ the Corollary derives it from [W30](hopping-gap.md), with constant $g_n$, or from [W29](hopping-comparison.md), with a polylogarithmic loss. Both are stated for unit couplings. If (T) holds with unit couplings it holds for couplings $\mu_s\ge\mu_{\min}$ with $g_n$ replaced by $\min\{1,\mu_{\min}\}g_n$. Indeed $F_\mu\ge\mu_{\min}F_1$, where $F_1$ has unit couplings, and for $\mu\le1$ one has $H^{\rm hop}_n+\mu F_1-E_n\ge\mu(H^{\rm hop}_n+F_1-E_n)$ because $H^{\rm hop}_n\ge E_n$ by Lemma 2.

## 2. Results

**Lemma 1 (penalty on slots).** For $J=\{j_1<\dots<j_p\}$ and $m\in M_p$,
$$F_n\iota_Jm=\iota_J\sum_{s}\mu_s\sum_{y\colon\,y,\dots,y+k_s-1\in J}q_s^{[\rho_J(y)]}m,\qquad\rho_J(y)=1+\#\{j\in J\colon j<y\},$$
with sites read modulo $n$. So $F_n\iota_J=\iota_JG_J$ with $0\le G_J\le G_p$, and $G_J$ is a sub-sum of the terms of $G_p$. In particular $F_n\Theta(\Phi\otimes m)=0$ whenever $G_pm=0$.

**Lemma 2 (free ring).** $H^{\rm hop}_n\ge E_n$ on $K_{1,n}$. Equality $H^{\rm hop}_n\xi=E_n\xi$ holds only for $\xi=\Theta(\Omega_n^+\otimes m)$ with $m\in M_{n/2,1}$, up to a phase.

**Lemma 3 (stable window).** If $\lambda$ is stable at $n$ then $\frac n8-2\le p(\lambda)\le\frac{7n}8+2$. So $p(\lambda)\ge p_0$ for all stable $\lambda$ once $n\ge8(p_0+2)$.

**Theorem (W31).** Assume (N), (A) and (T). Put $\Lambda_n=\min\{n/7,\ ng_n/4\pi\}\to\infty$ and $n_1=\max\{16,w+1,8(p_0+2),n_T\}$. For $n=4L\ge n_1$ the following hold.

1. *Reduction.* $F_n$ vanishes on $D_n$. Both $D_n^\sigma$ and $D_n^{\perp}$ are invariant under $H_n$ and $U$. On $\Theta(\Phi\otimes\chi_p^\sigma)$ one has $H_n=d\Gamma(h^{-\sigma})\Phi\otimes\chi_p^\sigma$ and $U=\Lambda(s_{-\sigma})\Phi\otimes\chi_p^\sigma$, so $\sigma=+$ is antiperiodic and $\sigma=-$ periodic.
2. *Exact orbital energies.* $T_n$ is a partial isometry with initial space the closed span $\mathcal H_n$ of the labels stable at $n$, and $T_n^*T_n\to1$ strongly. For stable $\lambda$ the vector $T_ne_\lambda$ is an eigenvector of $K_n$ and of every $U^r$ with $4\mid r$, and
$$K_nT_ne_\lambda=E_n(\lambda)T_ne_\lambda,\qquad E_n(\lambda)=\delta_n^\sigma+\frac n{2\pi}\sum_{(\varepsilon,j)\in S}\Big|\sin\frac{2\pi j}n\Big|,\qquad\delta_n^+=0,\ \delta_n^-=\frac n{2\pi}\tan\frac\pi{2n},$$
$$U^rT_ne_\lambda=e^{-i\frac{2\pi r}nP(\lambda)}T_ne_\lambda .$$
Moreover $\frac14<\delta_n^-\le\frac14+\frac1{4n^2}$ and $E(\lambda)-E_n(\lambda)$ lies between $-\frac1{4n^2}$ and $\frac{2\pi^2}{3n^2}\big(E(\lambda)\big)^3$.
3. *Ground state.* $H_n\ge E_n$, and $\ker(H_n-E_n)=\mathbb C\,T_ne_{(+,\emptyset)}$, spanned by $\Theta(\Omega_n^+\otimes\chi^+_{n/2})$.
4. *Gap.* The range $\mathcal S_n=\mathrm{ran}\,T_n$ reduces $K_n$ and $U$, and $K_n\ge\Lambda_n$ on $\mathcal S_n^\perp$. Hence $\sigma(K_n)\cap[0,\Lambda_n)$ consists exactly of the values $E_n(\lambda)$ below $\Lambda_n$, with multiplicity the number of stable $\lambda$ that give each value.
5. *Levels and multiplicities.* Let $e\in\sigma(K)$, $0<\delta\le\frac18$ and $m(e)=\#\{\lambda\colon E(\lambda)=e\}<\infty$. For all large $n$
$$\mathbf 1_{(e-\delta,e+\delta)}(K_n)=T_n\mathbf 1_{\{e\}}(K)T_n^*,$$
of rank $m(e)$. In particular the four lowest distinct levels of $K_n$, for $n\ge n_1$ with $\Lambda_n>\frac85$, are as in the table.
6. *Heat.* For $t>0$,
$$\|e^{-tK_n}-T_ne^{-tK}T_n^*\|\le\max\Big\{e^{-t\Lambda_n},\ \big(19\,t^{-2}+\tfrac t4\big)n^{-2}\Big\}\xrightarrow[n\to\infty]{}0 .$$
7. *Real time and rotation.* For $A_n$ equal to $e^{isK_n}$ with $A=e^{isK}$, or to $U^{r_n(x)}$ with $A=R_x$, and for every $\xi\in\mathcal H$,
$$(A_nT_n-T_nA)\xi\to0,\qquad(A_n^*T_n-T_nA^*)\xi\to0,$$
uniformly for $s$ and $x$ in compacts. The same holds for $K_n$ and $K$ on finitely supported $\xi$.

| Level of $K_n$ | Sector | Multiplicity | Limit | States |
|---|---|---|---|---|
| $0$ | NS | $1$ | $0$ | the ground state |
| $\delta_n^-$ | R | $2$ | $\frac14$ | $\Omega_n^-$ and the state with $(+,0)$ emptied and $(-,0)$ filled, $P=0$ |
| $\frac n\pi\sin\frac\pi n$ | NS | $6$ | $1$ | two of the four modes with $|j|=\frac12$, with $P=+1,-1$ and $0$ four times |
| $\delta_n^-+\frac n{2\pi}\sin\frac{2\pi}n$ | R | $8$ | $\frac54$ | one of the four modes with $|j|=1$ and one zero mode, $P=+1$ four times and $-1$ four times |

**Remark 1 (ground state from the kernel alone).** If $\ker G_p=\mathrm{span}\{\eta_p,\zeta_p\}$ at $p=n/2$ then item 3 holds without (T). By Lemma 2 a ground vector is $\Theta(\Omega_n^+\otimes m)$ with $m\in M_{n/2,1}$. Every amplitude of $\Omega_n^+$ on a set $J$ is non-zero, since it is a Vandermonde determinant in $e^{2\pi iy/n}$. So $F_n\xi=0$ gives $G_Jm=0$ for every $J$. Every $i\in\mathbb Z_p$ is some $\rho_J(y)$, placing the window across the seam when $i>p-k_s+1$, so $G_pm=0$. Then $m\in\mathrm{span}\{\eta,\zeta\}\cap\ker(C-1)=\mathbb C\chi^+_{n/2}$ by (N).

**Remark 2 (small $p$).** Blocks with $p<p_0$ lie in $D_n^\perp$ and are not dimer lines. Since $F_n\ge0$ and every one-body eigenvalue is at least $-2$, there $H_n\ge-2p_0$. This is at least $E_n+g_n$ whenever $g_n\le2n/\pi-2p_0$, so (T) is automatic below $p_0$ for large $n$ and is a hypothesis only for $p\ge p_0$.

**Corollary (one translated penalty).** Let $d>1$, so that $d\ge\sqrt2$ by W28′ item 2. Take $r=3$ if $d>\sqrt2$, which includes half-$E_8$ with $B=x$, and $r=4$ if $d=\sqrt2$. Take the one-element list $\{q_r\}$, with $q_r=1-S_r$ of W28′ §1 and coupling $\mu>0$, so $w=r$ and $F_n=\mu\sum_yU^y(\pi_r\otimes1)U^{-y}$.

1. (N) holds, (A) holds for every even $p_0\ge4$, and $\ker G_p=\mathrm{span}\{\eta_p,\zeta_p\}$ for every even $p\ge\max(4,r)$. So items 1 and 2 hold for $n\ge\max\{16,8(p_0+2)\}$ and item 3 holds by Remark 1, with no gap input.
2. Suppose the block gap H28 of W28′ §1 holds with constant $a$ and threshold $p_0$. By the passage in W28′, W28 items 2 and 4 supply it with $p_0=b^2-b$ and $a=1-2\varepsilon_{28}$ whenever $d^{\lfloor(b-1)/2\rfloor}>21.98$. Put $a'=ca/2$ with $c$ of W28′ item 5. Then (T) holds with this $p_0$, which is even, in either of two ways.
   - By W30 items 3 and 5, with the constant $g_n=\min\{1,\mu\}\min\{1,a'/C_*^2\}$ and $C_*$ of W30.
   - By the Corollary of W29, with $g_n=\min\{1,\mu\}\,(1-2n^{-2})/\big(4+C_1a'^{-1}(1+\log n)^{D}\big)$ and $D=r^2+11r+1$.

   Hence items 1 to 7 hold. For half-$E_8$ one may take $r=3$, $b=7$ and $p_0=42$, and for $d=\sqrt2$ one may take $r=4$, $b=19$ and $p_0=342$.

## 3. Proofs

**Lemma 1.** Iterating W11.1 gives $U^y\iota_{J'}m'=\iota_{J'+y}C^{s}m'$ with $s=\#\{j'\in J'\colon j'\ge n-y\}$ and $0\le y\le n$. For $J'=J-y$ modulo $n$ those $j'$ are the $j\in J$ with $j<y$, so $U^{-y}\iota_Jm=\iota_{J-y}C^{-s}m$ with $s=\rho_J(y)-1$. Now $\pi_s\otimes1$ kills $\iota_{J'}$ unless $\{0,\dots,k_s-1\}\subset J'$, because $i_B^*i_0=0$, and then it equals $\iota_{J'}(q_s\otimes1)$. The condition reads $y,\dots,y+k_s-1\in J$. Conjugating back, $U^y(\pi_s\otimes1)U^{-y}\iota_Jm=\iota_JC^{\rho_J(y)-1}(q_s\otimes1)C^{1-\rho_J(y)}m=\iota_Jq_s^{[\rho_J(y)]}m$. Distinct $y\in J$ give distinct $\rho_J(y)$, so for each $s$ the terms of $G_J$ are distinct terms of $G_p$. All are projections times positive couplings, so $0\le G_J\le G_p$. If $G_pm=0$ then $\langle m,G_Jm\rangle=0$ and $G_Jm=0$. $\square$

**Lemma 2.** On a block $(p,\lambda)$, W11.3 gives $d\Gamma_p(h^\gamma)\ge$ the sum of the $p$ lowest eigenvalues of $h^\gamma$ $\ge-2\sum_\kappa(\cos\kappa)_+$ over its $n$ eigenangles $\kappa=\vartheta+\frac{2\pi m}n$. The angles with $\cos\kappa>0$ lie in an open half circle, so they are among $\frac n2$ consecutive grid points, adding a boundary point of zero cosine if needed. Their cosines sum to $\csc\frac\pi n\cos\varphi$, with $\varphi$ the mean angle. So the block energy is at least $-2\csc\frac\pi n=E_n$. Equality forces $\varphi=0$, so the grid is $\frac{2\pi}n(\mathbb Z+\frac12)$ and $\gamma=-1$. It also forces the filling to be the $\frac n2$ modes of positive cosine, so $p=\frac n2$ and $\xi=\Omega_n^+\otimes m$ up to a phase. Since $\frac n2$ is even, $\gamma=-\lambda$ gives $\lambda=1$. The empty block has $H=0>E_n$. $\square$

**Lemma 3.** For each $\varepsilon$ the reference occupies at most $\frac{3n}{16}+1$ modes with $|j|<\frac{3n}{16}$, and at most as many vacant. So a stable label has at most $\frac{3n}8+2$ holes and at most $\frac{3n}8+2$ particles. $\square$

**Item 1.** By (N) $\chi_p^\sigma\in M_{p,\sigma}$. By (A) and (N), $\chi_p^\sigma\in\mathrm{span}\{\eta_p,\zeta_p\}\subset\ker G_p$, so Lemma 1 gives $F_n\Theta(\Phi\otimes\chi_p^\sigma)=0$. W11.3 and W11.2 give the rest, with $\gamma=(-1)^{p-1}\sigma=-\sigma$ for even $p$. Invariance of $D_n$ under the self-adjoint $H_n$ and the unitary $U$ gives that of $D_n^\perp$.

**Item 2.** For $n\ge n_1$ Lemma 3 gives $p(\lambda)\ge p_0$, so $T_n$ is non-zero exactly on stable labels. Distinct labels give distinct plane-wave words, orthonormal in $\Lambda^p$, and $\chi^+_p\perp\chi^-_p$, so $T_n$ is a partial isometry. $T_n^*T_n$ is the projection onto $\mathcal H_n$, and every label is stable at all large $n$.

The energy of a plane-wave word is the reference energy plus a sum over flipped modes. Flipping $(\varepsilon,j)$ costs $|-2\cos\kappa|$, and $\cos(\varepsilon\frac\pi2+q)=-\varepsilon\sin q$, so the cost is $2|\sin\frac{2\pi j}n|$. The reference energies are $E_n$ and, for $\Omega_n^-$, $-2\sum_{|j|<L}\cos\frac{2\pi j}n=-2\cot\frac\pi n$. Their difference is $2\csc\frac\pi n(1-\cos\frac\pi n)=2\tan\frac\pi{2n}$, and $\frac n{4\pi}$ times it is $\delta_n^-$. This gives $E_n(\lambda)$ by item 1. For the rotation $s_\gamma u_\kappa=e^{-i\kappa}u_\kappa$, so $U^r$ multiplies a word by $e^{-ir\sum\kappa}$ over its occupied modes. With $4\mid r$, $e^{-i\varepsilon r\pi/2}=1$, so each mode contributes $e^{-2\pi irj/n}$ if added and its inverse if removed. The references have $\sum\kappa=0$ for $\sigma=+$ and $\sum\kappa=\frac{2\pi}nL=\frac\pi2$ for $\sigma=-$, so phase $1$.

For the bounds put $E_0=\sum|j|$ and $x=2\pi|j|/n\le\frac{3\pi}8$. Then $\mathrm{sinc}\,x\ge0.78$ and $0\le1-\mathrm{sinc}\,x\le x^2/6$. So $0\le E_0-(E_n(\lambda)-\delta_n^\sigma)\le\frac{2\pi^2}{3n^2}\sum|j|^3\le\frac{2\pi^2}{3n^2}E_0^3$, and $E_n(\lambda)-\delta_n^\sigma\ge0.78E_0$. Also $\frac14<\delta_n^-$ since $\tan x>x$, and $\delta_n^--\frac14\le\frac{\pi^2}{48n^2}\cdot1.01\le\frac1{4n^2}$ for $n\ge16$. The two differences have opposite signs, which gives the stated interval, since $E_0\le E$.

**Item 3.** $H_n\ge H^{\rm hop}_n\ge E_n$ by $F_n\ge0$ and Lemma 2. Let $H_n\xi=E_n\xi$. By (T), $g_n\langle\xi,(1-P_{\rm dim})\xi\rangle\le\langle\xi,(H_n-E_n)\xi\rangle=0$, so $\xi\in D_n$. There $F_n\xi=0$ by item 1, so $H^{\rm hop}_n\xi=E_n\xi$. Lemma 2 puts $\xi$ in $\Theta(\Omega_n^+\otimes M_{n/2,1})$. In the block $p=\frac n2$ the space $D_n$ meets $M_{n/2,1}$ in $\mathbb C\chi^+_{n/2}$ since $\chi^-_{n/2}\in M_{n/2,-1}$. This is $T_ne_{(+,\emptyset)}$.

**Item 4.** $\mathcal S_n$ is spanned by eigenvectors of $K_n$ and $U$, so it and its complement are invariant. On $D_n^\perp$, (T) and invariance give $H_n\ge E_n+g_n$, that is $K_n\ge ng_n/4\pi$. On $D_n\ominus\mathcal S_n$, which is spanned by plane-wave words of $D_n$ with some flipped mode of $d(\kappa)\ge\frac{3\pi}8$, the cost of that single flip is $\frac n{2\pi}\sin d\ge\frac n{2\pi}\sin\frac{3\pi}8>\frac n7$ and all costs are non-negative. These words are the complement of $\mathcal S_n$ inside $D_n$ because a word of $D_n$ with all flips stable is $T_n$ of a label.

**Item 5.** Let $\Lambda=e+\delta+1$. For a stable $\lambda$ with $E_0(\lambda)>\Lambda/0.78$ one has $E_n(\lambda)>\Lambda$. The labels with $E_0\le\Lambda/0.78$ form a finite set $F$. For large $n$ these are stable, $\Lambda_n>\Lambda$ and $|E_n(\lambda)-E(\lambda)|<\delta$ by item 2. Values of $K$ are in $\frac14\mathbb Z$, so a label of $F$ with $E(\lambda)\ne e$ has $|E(\lambda)-e|\ge\frac14\ge2\delta$ and $E_n(\lambda)\notin(e-\delta,e+\delta)$. The ones with $E(\lambda)=e$ lie inside it. Item 4 handles the complement, and the projections agree. The table is the case $e\le\frac54$. The labels with $E_0=0$ are the NS reference, the R reference and the R flip of both zero modes. Those with $E_0=1$ are two modes of $|j|=\frac12$ for $\sigma=+$ (six, since the four modes at $|j|=\frac12$ are $(\pm,\text{particle})$ and $(\pm,\text{hole})$) and one mode of $|j|=1$ with one zero mode for $\sigma=-$ (eight). Any other stable label has $E_0\ge2$ and $E_n\ge1.56>\delta_n^-+\frac n{2\pi}\sin\frac{2\pi}n$, which is below $1.26$. The complement has $K_n\ge\Lambda_n>1.6$.

**Item 6.** By item 4 the operator $e^{-tK_n}-T_ne^{-tK}T_n^*$ is block diagonal for $\mathcal S_n\oplus\mathcal S_n^\perp$. On $\mathcal S_n^\perp$ it is $e^{-tK_n}$, of norm at most $e^{-t\Lambda_n}$. On $\mathcal S_n$ it is diagonal with entries $e^{-tE_n(\lambda)}-e^{-tE(\lambda)}$, which by $|e^{-a}-e^{-b}|\le|a-b|e^{-\min(a,b)}$ and item 2 have modulus at most $t\max\{\frac1{4n^2},\frac{2\pi^2}{3n^2}E_0^3\}e^{-0.78tE_0}$. Since $\sup_ss^3e^{-0.78s}=(3/0.78)^3e^{-3}<2.84$ and $\frac{2\pi^2}3\cdot2.84<18.7$, this is at most $(19t^{-2}+\frac t4)n^{-2}$.

**Item 7.** For finitely supported $\xi=\sum c_\lambda e_\lambda$ every label is stable for large $n$, and $(A_nT_n-T_nA)\xi=\sum c_\lambda(a_n(\lambda)-a(\lambda))T_ne_\lambda$, which has norm tending to $0$. Here $a_n,a$ are the eigenvalues, namely $e^{isE_n(\lambda)},e^{isE(\lambda)}$ with $|e^{isE_n}-e^{isE}|\le|s||E_n-E|$, or $e^{-i\frac{2\pi r_n}nP(\lambda)},e^{-ixP(\lambda)}$ with $|\frac{2\pi r_n(x)}n-x|\le\frac{8\pi}n$. Since $\|A_nT_n\|,\|T_nA\|\le1$, density extends this to all $\xi$. Adjoints follow by replacing $s,x$ by $-s,-x$. $\square$

**Corollary.** *Item 1.* W27 item 1 and its Lemma 1 give (N) for even $p\ge4$. The word operator is $G_p=\mu T^{(r)}_p$ with $T^{(r)}_p=\sum_{j=1}^pC^{j-1}(q_r\otimes1)C^{1-j}$ of W28′ item 7, with the same right bend $C=L_B^{-1}$ of W11 at the trivial puncture. W28′ item 7 gives $\ker T^{(r)}_p=K_p=\mathrm{Hom}(1,S_p)$ for $p\ge r$. Its proof uses item 3 of W28′, which holds for every $p\ge r$ and does not use H28. Directly, $F^{(r)}_p=Q^{(r)}_p$ acts on $M_p$ by postcomposition, so its kernel there is $\mathrm{Hom}(1,\ker Q^{(r)}_p)=\mathrm{Hom}(1,S_p)$ by item 3. The seam terms of $T^{(r)}_p$ are $C$-conjugates of translates of $q_r$, and $C$ permutes $\{\eta_p,\zeta_p\}$, so they kill $K_p$ as well. For even $p\ge4$ the space $K_p$ is $\mathrm{span}\{\eta_p,\zeta_p\}$ by W28′ Step 7. This is (A) and the kernel of Remark 1. Items 1 and 2 use only (N), (A) and Lemma 3, and Remark 1 gives item 3.

*Item 2.* First take $\mu=1$. By W28′ item 7 and its passage, H28 gives hypothesis (G) of W30 for the list $\{q_r\}$, with $\ell=r\le p_0$ and gap $a'$. Its projection $P_p$ onto the common kernel of the cyclic windows is the projection onto $K_p$ for $p\ge p_0$, and $P=0$ below $p_0$. So the $P$ of W30 is $P_{\rm dim}$, since $\mathrm{span}\{\eta_p,\zeta_p\}=\mathrm{span}\{\chi^+_p,\chi^-_p\}$ and $K_p=0$ for odd $p$. The cost of W30 is $\sum_yU^y(\pi_r\otimes1)U^{-y}$, which is $F_n$. Then W30 item 3 is (T) with $g=\min\{1,a'/C_*^2\}$ for $4\mid n\ge n_0$.

For W29 take $\mathcal Q=\{q_r\}$, $k_*=r$ and $m=1$. Its ordered operator $H_{\rm ord}$ is $F^{(r)}_p$ of W28′, and W28′ item 5(c) gives $F^{(r)}_p\ge a'(1-\Pi_p)$ for $p\ge p_0$. Put $P_p=\Pi_p$ for $p\ge p_0$ and $P_p=0$ below, so $P=P_{\rm dim}$. The operator $V=F_n$ contains $V_{\rm lin}$, the translates that avoid the seam. $\Pi_p$ commutes with $C$ by W28′ item 7, so $P$ commutes with $H^{\rm hop}_n$, which acts on each block $(p,\lambda)$ of W11.2 as the identity on the word. Lemma 1 and (A) give $F_nP_{\rm dim}=0$, so $P$ commutes with $F_n$. The Corollary of W29 then bounds $H_n$ below by $E_n+g_n$ on $(1-P)K_{1,n}$. Since $H_n\ge E_n$ on $\mathrm{ran}\,P$ by Lemma 2 and $F_n\ge0$, this is (T).

The coupling rule after (T) passes to $\mu>0$. Finally $b^2-b=b(b-1)$ is even and at least $6$, and $p_0=b^2-b\ge2b\ge r$, as W28′ item 5(c) requires. $\square$

## 4. Scope and what is not claimed

- **Conditional.** The theorem rests on (N), (A) and (T). For the single $q_r$ the Corollary reduces (N) and (A) to W27 item 1 and W28′ items 3 and 7, and (T) to the block gap H28 of W28 through W30 or W29. These inputs were read and their hypotheses matched here. Their review status is that recorded in the register and is not assumed. For any other list Lemma 1 holds as stated and (A), (T) remain hypotheses.
- **Free input.** Lemma 2 re-proves W26 item 5(a) and (c) for the trivial puncture, so W26 is not a dependency. Its item 6 is a statement about free hopping and is compatible with this theorem.
- **Split and full space.** The theorem uses one $E_n$ for both sectors on the whole of $K_{1,n}$, so the relative offset $\delta_n^-\to\frac14$ is part of the statement. A split normalisation, subtracting $E_n^\sigma$ in each sector, would put both references at $0$ and lose that offset. Sector-wise convergence does not follow from the full-space statement without item 4, and the full-space statement does not follow from sector-wise ones. Full-space here means compressed convergence on $K_{1,n}$, and not convergence of $e^{-tK_n}$ to a limit operator on the complement.
- **Not uniform at $t=0$.** $\|1-T_nT_n^*\|=1$ at every $n$, so the heat estimate degenerates as $t\to0$ and nothing converges in norm for real time. $T_n^*T_n\to1$ only strongly.
- **Sectors are not symmetry eigenspaces.** $H_n$ preserves the $C$-blocks only on $D_n$, since the window operators do not commute with $C$. The spaces $\mathcal S_n^\pm$ are invariant subspaces, and there is no global operator of which they are eigenspaces.
- **Rotations.** Only $4\mid r$ is treated. The generator $U$ itself has eigenvalue $e^{\mp i\pi/2}$ on the two lowest Ramond states, with $\Omega_n^-$ at $-i$ and its zero-mode flip at $+i$, and these reduce to $1$ at $4\mid r$.
- **No coherence in $n$.** Each $T_n$ is fixed up to a phase per label. No relation between $T_n$ and $T_{n'}$ is used or claimed.
- **Not claimed.** Heat traces, observable algebras or nets, compactification, sector recovery, uniqueness of the limit, any identification of $K$ and $P$ with Virasoro generators, and statements for other punctures or for $n$ not divisible by $4$.

## 5. Diagnostics

Not evidence for the proofs. Scripts were kept in session scratch and not committed.

- *Levels.* Enumerating plane-wave flips with even cardinality for $n=16,32,64$ gave the table. At $n=64$ the lowest levels were $0$ (1), $0.25005$ (2), $0.99960$ (6) and $1.24844$ (8), against $\delta_{64}^-=0.25005$ and $\frac{64}\pi\sin\frac\pi{64}=0.99960$.
- *Lemma 1.* In the model $Y=\mathbb C\oplus\mathbb C^2$ with plain translation of $(\mathbb C^3)^{\otimes6}$, so that $C$ moves the last letter to the front, $q$ a random rank-one projection on two letters, and $p=3,4,5$, the matrix $F_n\Theta$ agreed with the formula for every $J$ and random $m$. For $p=4,5$ the common kernel of all cyclic windows was non-zero and was killed by $F_n$. This checks the index $\rho_J(y)=1+\#\{j<y\}$ and the direction of $C$, and nothing categorical.
- *Conventions.* $s_\gamma u_\kappa=e^{-i\kappa}u_\kappa$ for $\gamma=\pm1$ at $n=16$. $\sum\kappa=\frac\pi2$ for $\Omega_n^-$ at $n=16,32,64$, and $\Omega_n^+$ gives $0$. $E_R=-2\cot\frac\pi n$ at $n=16$.
- *Constants.* $\mathrm{sinc}\frac{3\pi}8=0.7842$, $\frac{\sin(3\pi/8)}{2\pi}=0.1470>\frac17$, $\frac{2\pi^2}3\sup_ss^3e^{-0.78s}=18.64$, and $\delta_n^--\frac14$ equals $8.06\times10^{-4}$ at $n=16$ against $\frac{\pi^2}{48n^2}=8.03\times10^{-4}$.
- *Not tested.* (A), (T), a categorical instance of Lemma 1, and the heat bound numerically.

## 6. Dependencies

[W11](hopping.md) items 1 to 3 for blocks, bend and hopping. [W27](dimer-local.md) item 1 and its Lemma 1 give (N). For the single penalty, [W28′](dimer-range.md) items 2, 3, 5(c) and 7 with the passage after them, [W28](dimer-gap.md) items 2 and 4 for H28, and [W30](hopping-gap.md) items 3 and 5 or the Corollary of [W29](hopping-comparison.md) for (T). [W19](fermi-bank.md) and [W22](fermi-routing.md) supply the notation, the plane waves and the stable window, which are re-derived here. [W26](hopping-spin.md) item 5 is re-proved as Lemma 2. None of these studies uses W31 or any later study, so the dependencies are acyclic. No external source is used.
