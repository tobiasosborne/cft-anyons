# When does a small refinement defect force the Majorana mass to vanish?

*20 December 2026. PR108, by Opus 5.5. [Review](../reviews/reconstruction/refinement-complex.md).*

**Short answer.** In the quadratic sector near the solved Ising density, a joint gap at the first size and a small two-sided generator defect force $|\mu(h)|\,n\le28\,\delta$ at the fine size $n$ of every step of defect $\delta$. One step suffices, the isometries are arbitrary, and the thresholds do not depend on depth or ring size. An infinite tower with defects below the threshold has exactly zero mass, even if its defects do not decay. The one-sided comparison of PR95 gives $|\mu(h)|\,n\le C(\epsilon+n^{-2})$ under the same gap hypothesis and a minimum detail cost. Without the gap both statements are false: every massive density in the ball considered has towers passing both comparisons with summable errors.

This bounds a coefficient of the **density**. It says nothing about the supplied maps and repairs nothing. [Scope](#7-controls-and-scope)

## 1. Uniform control of one ring

**Inputs.** Take $\mathcal C=\mathrm{Vec}_{\mathbb Z/2}$ with trivial associator and the site $Y=u^2$ of [PR95 §4](refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width). Sizes $n$ count cells and are even. The Majoranas are those of [F6.1](../ising-selection.md#1-four-rings-from-one-interaction) and [F7.1](../ising-punctures.md#1-the-dictionary-on-the-four-components), with $\gamma_{4n+j}=\varepsilon\gamma_j$. Cell $j$ holds $\gamma_{4j},\ldots,\gamma_{4j+3}$. The seam is NS for $\varepsilon=-1$ and R for $\varepsilon=1$. Write $\mathrm{NS}_s,\mathrm R_s$ for the punctures of parity $s=\pm1$. The unit is $\mathrm{NS}_{+}$.

Fix $k\ge2$. Let $\mathcal P_k$ be the real span of $i\gamma_x\gamma_y$, $x<y$, in the first $k$ cells, and $h_0\in\mathcal P_k$ the stencil $r_0=1$ of PR95 (11). Use $h=h_0+p$ with $p\in\mathcal P_k$ and $\|p\|\le\rho_0$, call this closed ball $\mathcal B$, and take $n\ge2k$. By the argument under PR95 (11) the same word and its signed translates act in all four punctures. Use $S_n,e_n,D_n=n(S_n-e_n)$ of [PR1 §1](principle.md#1-the-underlying-data). Write
$$
S_n=-\tfrac i2\sum_{x,y}\mathsf W_{xy}\gamma_x\gamma_y,\qquad T_h(\kappa)=-2i\sum_r\mathsf W_re^{i\kappa r},\qquad T_h(-\kappa)=-\overline{T_h(\kappa)},
$$
with $\mathsf W$ real antisymmetric and $\mathsf W_r$ its $4\times4$ block from cell $j$ to cell $j+r$. The momenta are $\kappa=2\pi p/n$ with $-n/2<p\le n/2$, $p\in\mathbb Z+\frac12$ for NS and $p\in\mathbb Z$ for R. The letter $p$ denotes such an offset from here on, while $\|p\|$ always means $\|h-h_0\|$.

**The mass.** Put $A=\sum_r\mathsf W_r=\frac i2T_h(0)$, with indices $0,\ldots,3$, and
$$
a_\pm=(A_{01}\pm A_{23},\ A_{02}\mp A_{13},\ A_{03}\pm A_{12}),\qquad \mu(h)=|a_+|-|a_-|,\qquad x_n=n\mu(h).                         \tag{1}
$$

**Output PR108.1.** There are $\rho_0>0$ and $C_k\ge1$, depending only on $k$, such that the following hold for every $h\in\mathcal B$ and every even $n\ge2k$.

1. $\mu$ is real analytic. $|\mu|$ is twice the smaller singular value of $A$, and $\mu$ has the sign of $\operatorname{Pf}A=A_{01}A_{23}-A_{02}A_{13}+A_{03}A_{12}$. Also $|\mu|\le C_k\|p\|$ and $d\mu_{h_0}=dA_{01}-dA_{12}+dA_{23}-dA_{30}$.
2. At $0<|\kappa|\le\pi$ the matrix $T_h(\kappa)$ has exactly two positive eigenvalues $\omega_1\le\omega_2$, all at most $5$. For $|\kappa|\ge1$ both are at least $0.9$. For $|\kappa|\le1$, $\omega_2\ge3$ and
$$
\omega_1(\kappa)=\kappa\,\mathsf A(\kappa^2)+\sqrt{\kappa^2+\beta^2}\;\mathsf S(\kappa^2),\qquad 0.9\sqrt{\kappa^2+\beta^2}\le\omega_1\le1.1\sqrt{\kappa^2+\beta^2}.                  \tag{2}
$$
Here $\beta\ge0$ depends on $h$, and $\mathsf A,\mathsf S$ are real analytic on $[0,1]$ with three derivatives bounded by $C_k$, $|\mathsf A|+|\mathsf A'|\le C_k\|p\|$, $0.98\le\mathsf S\le1.01$ and $\mathsf S'\le-1/200$. Put $a=\mathsf A(0)$ (the **tilt**), $w=\mathsf S(0)$ and $y_n=n\beta$. Then $|x_n|=w\,y_n$, and for $|2\pi p/n|\le1$
$$
\left|n\omega_1(2\pi p/n)-2\pi a p-w\sqrt{4\pi^2p^2+y_n^2}\right|\le C_k\,p^2(|p|+y_n)\,n^{-2}.                                         \tag{3}
$$
3. Call $n\omega_i(\kappa)$ at the allowed $\kappa\ne0$ the scaled increments. In R add two at $\kappa=0$, namely $|x_n|$ and one at least $3n$. Each seam has $2n$ of them. The levels of $D_n$ on both NS punctures are the sums over subsets of the NS increments, with parity $(-1)^\#$. On both R punctures they are $\ell_n$ plus the subset sums, with parity $\operatorname{sgn}(\mu)(-1)^\#$, where $\operatorname{sgn}0=1$.
4. With $\Psi(z)=\int_0^\infty e^{-u-z^2/4u}du$, $\Gamma(y)=\frac2\pi\sum_{j\text{ odd}>0}j^{-2}\Psi(jy)$ and $\chi(z)=\frac12\int_0^\infty u^{-1}e^{-u-z^2/4u}du$,
$$
|\ell_n-w\,\Gamma(y_n)|\le C_kn^{-2},\quad \Gamma(0)=\tfrac\pi4,\quad 0<\Gamma(y)\le\tfrac\pi2e^{-y/\sqrt2},\quad \frac1\pi\int_y^\infty\!\chi\le-\Gamma'(y)\le1 .   \tag{4}
$$
At $y=0$ read $\Gamma'$ as the right derivative, which is $-\frac12$.

Generic constants $C$ below depend only on $k$.

**⟨1⟩1.** Item 1 holds, and $\|T_h(\kappa)-T_{h_0}(\kappa)\|\le2k\|p\|$ for real $\kappa$, with a bound $C_k\|p\|$ for complex $|\kappa|\le3/2$.

**Proof.** Write $h-h_0=-\frac i2\sum\mathsf c_{xy}\gamma_x\gamma_y$. A real rotation to $2\times2$ blocks shows that $\|p\|$ is the sum of the paired singular values of $\mathsf c$, so $\|\mathsf c\|\le\|p\|$. The change of $\sum_r\mathsf W_re^{i\kappa r}$ is $\sum_{b,b'}\mathsf c_{bb'}e^{i\kappa(b'-b)}$ over the $k^2$ cell blocks. This is $\mathsf c$ compressed between two maps of norm $\sqrt k$ for real $\kappa$, and at most $\sqrt k\,e^{3k/2}$ in the complex disc. If $A$ has singular values $s_1\ge s_2$ and $\sigma=\operatorname{sgn}\operatorname{Pf}A$, then $|a_\pm|^2=\sum_{s<t}A_{st}^2\pm2\operatorname{Pf}A=(s_1\pm\sigma s_2)^2$. Thus $\mu=2\sigma s_2$. At $h_0$ the nonzero entries are $A_{01}=A_{12}=A_{23}=A_{30}=1$, $a_+=(2,0,0)$ and $a_-=(0,0,-2)$. Both lengths stay positive for small $\rho_0$, so $\mu$ is analytic and vanishes at $h_0$. Differentiate (1).

**⟨1⟩2.** Item 2 holds.

> **⟨2⟩1.** For $|\kappa|\le3/2$, complex values included, $T_h(\kappa)$ has exactly two eigenvalues in $|\lambda|<2$. Half their sum is $m_0(\kappa)=\kappa\mathsf A(\kappa^2)$, and the square of half their difference is $Q(\kappa^2)$, with $\mathsf A,Q$ holomorphic in $z=\kappa^2$ on $|z|\le9/4$ and within $C_k\|p\|$ of $0$ and $Q_0(z)=16\sin^2(\sqrt z/4)$.
>
> **Proof.** At $h_0$ the eigenvalues are $4\sin((\kappa+2\pi j)/4)$, that is $\pm4\sin(\kappa/4)$ and $\pm4\cos(\kappa/4)$, with an eigenbasis uniformly bounded on the disc. The first two have modulus at most $4\sinh(3/8)<1.6$ and the others at least $4(2-\cosh(3/8))>3.7$. The resolvent is bounded on $|\lambda|=2$, so by ⟨1⟩1 and small $\rho_0$ the Riesz projection $P_h(\kappa)$ has rank two and is holomorphic. Then $\operatorname{tr}T_hP_h$ and $\operatorname{tr}T_h^2P_h$ give $m_0,Q$ holomorphically, with the stated distance. The identity $T_h(-\kappa)=-T_h(\kappa)^{\mathsf T}$ negates the two eigenvalues, so $m_0$ is odd and $Q$ even. Bound $\mathsf A$ on the boundary circle and use the maximum principle.
>
> **⟨2⟩2.** $Q(z)=(z+\beta^2)R(z)$ with $0\le\beta^2\le C_k\|p\|$, and $\mathsf S=\sqrt R$ is holomorphic on $|z|\le9/4$, within $C_k\|p\|$ of $\mathsf S_0(z)=4\sin(\sqrt z/4)/\sqrt z$.
>
> **Proof.** On $|z|=9/4$ we have $|Q_0|>2$, and $Q_0$ has only the simple zero $z=0$ inside. By Rouché $Q$ has one simple zero, which is real since $Q(\bar z)=\overline{Q(z)}$. For $0<z\le9/4$ the two eigenvalues are real, so $Q(z)\ge0$ and a simple zero there would change the sign. Hence the zero is $-\beta^2\le0$, of size at most $C_k\|p\|$. Compare $R$ with $Q_0/z$ on the boundary circle and apply the maximum principle. The function $Q_0/z$ is close to one on the disc, so the square root exists.
>
> **⟨2⟩3.** Equation (2), the bounds on $\mathsf A,\mathsf S$ and $|x_n|=wy_n$ hold.
>
> **Proof.** Cauchy's estimate on the larger disc bounds the derivatives on $|z|\le1$. On $[0,1]$, $0.989\le\mathsf S_0\le1$ and $\mathsf S_0'\le-1/96+1/15360<-1/100$. Use ⟨2⟩2 and small $\rho_0$. The low eigenvalues are $m_0\pm\sqrt Q$, with $|m_0|\le C_k\rho_0|\kappa|$ much smaller than $\sqrt Q$. Thus one is positive and equals (2). At $\kappa=0$ the eigenvalues of $T_h(0)=-2iA$ nearest zero are $\pm|\mu|$, so $\mu^2=Q(0)=\beta^2w^2$.
>
> **⟨2⟩4.** The count and the remaining bounds hold.
>
> **Proof.** On $|\kappa|\le1$ the other two eigenvalues are near $\pm4\cos(\kappa/4)$, one of each sign. On $1\le|\kappa|\le\pi$ all four at $h_0$ have modulus at least $4\sin(1/4)>0.98$ and at most $4$, two of each sign. Apply Weyl's inequality with ⟨1⟩1.
>
> **⟨2⟩QED.** For (3) multiply (2) by $n$ and use $|\mathsf A(\kappa^2)-a|+|\mathsf S(\kappa^2)-w|\le C\kappa^2$. Terms of $Q$ even in $\kappa$ are included in $\mathsf S$. At fixed $p$ and bounded $y_n$ the error in (3) is $O(n^{-2})$. At fixed $\beta>0$ and $p\ne0$ the signed remainder has a term of order $1/n$ with coefficient $4\pi^2p^2\beta\,\mathsf S'(0)\ne0$, since $\sqrt{4\pi^2p^2+y_n^2}/n\to\beta$ while the tilt part is $O(n^{-2})$.

**⟨1⟩3.** Item 3 holds, with $\ell_n=\frac n2\big(\sum_{\rm NS}f(\kappa)-\sum_{\rm R}f(\kappa)\big)$ and $f(\kappa)=\frac12\operatorname{tr}|T_h(\kappa)|$.

> **⟨2⟩1.** On the full space of a seam, the bottom of $S_n$ is $-\frac12\sum_\kappa f(\kappa)$. The other levels add subset sums of the positive eigenvalues of the $T_h(\kappa)$, counting zero eigenvalues in pairs as one increment. Each added increment reverses parity. If $\mathsf W$ is invertible the bottom has parity $\operatorname{sgn}\operatorname{Pf}\mathsf W$.
>
> **Proof.** As in F6.1 step ⟨1⟩3, choose a real orthogonal $O$ with $O\mathsf WO^{\mathsf T}=\bigoplus_i s_i\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, $s_i\ge0$. Then $S_n=\sum_is_i(-i\gamma'_{2i}\gamma'_{2i+1})$ and every sign pattern occurs once. Flipping one sign costs $2s_i$, a positive eigenvalue of $-2i\mathsf W$, which is the direct sum of the $T_h(\kappa)$. The product of all $i\gamma'_{2i}\gamma'_{2i+1}$ is $\det(O)\prod_jZ_j$, and $\det(O)\operatorname{Pf}\mathsf W=\prod s_i$.
>
> **⟨2⟩2.** The NS bottom is even, hence is $e_n$.
>
> **Proof.** No NS momentum is zero, so $\mathsf W$ is invertible throughout the connected ball by ⟨1⟩2 and the parity is constant. It is even at $h_0$ by F6.1 step ⟨1⟩3.
>
> **⟨2⟩3.** For $\mu\ne0$ the R bottom has parity $\operatorname{sgn}\mu$. This covers both signs.
>
> **Proof.** A fixed real Fourier rotation splits $\mathsf W$ into $A$ and the part at $\kappa\ne0$, which is invertible throughout the ball. Hence $\operatorname{sgn}\operatorname{Pf}\mathsf W=\eta_n\operatorname{sgn}\mu$ with $\eta_n=\pm1$ independent of $h$. For $h=h_0+\tau p_1$, $p_1=-i(\gamma_0\gamma_1+\gamma_2\gamma_3)$ and small $\tau>0$, equation (1) gives $\mu=2\tau$. This is the F6.1 energy with internal weight $1+\tau$ and boundary weight one, whose periodic matrix has determinant $(1+\tau)^{2n}-1>0$. The parity argument in F6.1 step ⟨1⟩3, substep ⟨2⟩2, needs only a positive determinant. So the bottom is even and $\eta_n=1$.
>
> **⟨2⟩QED.** Subtract $e_n$ and scale by $n$. At $\mu=0$ the zero increment makes the two R lists equal, so either parity convention is correct.

**⟨1⟩4.** The properties of $\Gamma$ in (4) hold.

> **⟨2⟩1.** $\Gamma$ is continuous on $[0,\infty)$, $\Gamma(0)=\frac\pi4$ and $0<\Gamma(y)\le\frac\pi2e^{-y/\sqrt2}$.
>
> **Proof.** From $u+z^2/4u\ge u/2+z/\sqrt2$ we get $0<\Psi(z)\le2e^{-z/\sqrt2}$. Dominated convergence with the weights $j^{-2}$ gives continuity. Since $\Psi$ decreases, $\Gamma(y)\le\frac\pi4\Psi(y)$, with equality at zero, where $\Psi(0)=1$.
>
> **⟨2⟩2.** For $y>0$, $\ \frac1\pi\int_y^\infty\chi\le-\Gamma'(y)\le\frac2\pi y\chi(y)+\frac1\pi\int_y^\infty\chi\le1$.
>
> **Proof.** Differentiation gives $\Psi'(z)=-z\chi(z)$. The differentiated series converges locally uniformly on $y>0$, so $-\Gamma'(y)=\frac2\pi\,y\sum_{j\text{ odd}}\chi(jy)$. As $\chi$ decreases, $y\chi(jy)\ge\frac12\int_{jy}^{(j+2)y}\chi$ for every odd $j$, which gives the lower bound. For $j\ge3$, $y\chi(jy)\le\frac12\int_{(j-2)y}^{jy}\chi$, which gives the middle bound. Finally $y\chi(y)\le\int_0^y\chi$ and $\int_0^\infty\chi=\frac12\sqrt\pi\int_0^\infty u^{-1/2}e^{-u}du=\frac\pi2$.
>
> **⟨2⟩3.** The right derivative at zero is $-\frac12$.
>
> **Proof.** As $y\downarrow0$, $y\chi(y)\le\int_0^y\chi\to0$. The integral lower bound and the $y$-dependent upper bound $\frac2\pi y\chi(y)+\frac1\pi\int_y^\infty\chi$ of ⟨2⟩2 both tend to $\frac1\pi\cdot\frac\pi2=\frac12$. Use continuity at zero and the mean value theorem.
>
> **⟨2⟩QED.** Steps 1–3 give (4) apart from its first estimate. At $y=0$ the bounds on $-\Gamma'$ read $\frac12\le\frac12\le1$.

**⟨1⟩5.** The estimate on $\ell_n$ in (4) holds.

> **⟨2⟩1.** Suppose $\mu\ne0$. With $F(l)=\frac1{2\pi}\int_{-\pi}^\pi f''(\kappa)\cos(l\kappa)\,d\kappa$, $\ell_n=2\sum_{j\text{ odd}>0}j^{-2}F(jn)$.
>
> **Proof.** Now $f$ is even, smooth and $2\pi$-periodic, with Fourier coefficients $\hat f_l=-F(l)/l^2$ for $l\ne0$. The R sum is $n\sum_j\hat f_{jn}$ and the NS sum is $n\sum_j(-1)^j\hat f_{jn}$. Use ⟨1⟩3.
>
> **⟨2⟩2.** $f''(\kappa)=\hat w\beta^2(\kappa^2+\beta^2)^{-3/2}+e(\kappa)$ on $[-\pi,\pi]$ with $\hat w=\mathsf S(-\beta^2)$. The supremum and the total variation of $e'$ are at most a constant $C$ depending only on $k$.
>
> **Proof.** For $|\kappa|\le1$ the two low eigenvalues have opposite signs and sum of moduli $2\sqrt Q$, while the other two are simple and holomorphic. So $f=\sqrt{\kappa^2+\beta^2}\,\mathsf S(\kappa^2)+f_1$ with $f_1$ uniformly smooth. The tilt has cancelled. Write $\mathsf S(z)=\hat w+(z+\beta^2)B(z)$, where $B$ is holomorphic and uniformly bounded by the maximum principle. This leaves $G(\kappa)B(\kappa^2)$, $G=(\kappa^2+\beta^2)^{3/2}$. Here $G,G',G''$ are bounded and $G'''=9\tau-3\tau^3$ with $\tau=\kappa(\kappa^2+\beta^2)^{-1/2}$ increasing in $[-1,1]$. Hence $G'''$ increases within $[-6,6]$, and by Leibniz $(GB)'''$ has bounded supremum and variation. For $1\le|\kappa|\le\pi$, $T_h^2\ge0.8$ makes $f=\frac12\operatorname{tr}(T_h^2)^{1/2}$ uniformly smooth, as is the first term.
>
> **⟨2⟩3.** $|F(l)-\frac{\hat w}\pi\Psi(l\beta)|\le Cl^{-2}$ for integers $l\ge1$.
>
> **Proof.** Integrate $e\cos(l\kappa)$ by parts twice. The first boundary term vanishes since $\sin l\pi=0$. The second and the remaining integral are bounded by $l^{-2}(2\sup|e'|+\operatorname{Var}e')$. The integral of the first term over $|\kappa|>\pi$ obeys the same bound. Over $\mathbb R$ it is $\hat w\int(1+t^2)^{-3/2}\cos(l\beta t)\,dt=2\hat w\Psi(l\beta)$, by $(1+t^2)^{-3/2}=\frac2{\sqrt\pi}\int_0^\infty u^{1/2}e^{-u(1+t^2)}du$ and the Gaussian Fourier integral.
>
> **⟨2⟩QED.** Sum with weights $2j^{-2}$ to get $|\ell_n-\hat w\Gamma(y_n)|\le Cn^{-2}$. Since $|\hat w-w|\le C\beta^2=Cy_n^2n^{-2}$ and $y^2\Gamma(y)$ is bounded, replace $\hat w$ by $w$. For $\mu=0$ approximate $h$ within $\mathcal B$ by densities with $\mu\ne0$. These are dense because $\mu$ is analytic and not identically zero. At fixed $n$ both sides are continuous.

**⟨1⟩QED.** Steps 1, 2 and 3 give items 1–3, and steps 4–5 give item 4. Finitely many smallness conditions on $\rho_0$ and bounds $C_k$ were used, all depending only on $k$.

## 2. The exact splitting and its range

**Output PR108.2.** Let $b_s(n)$ be the bottom of $D_n$ on $\mathrm R_s$, and $\nu_n$ the least R increment once the label $\kappa=0$ with increment $|x_n|$ is removed. For every $h\in\mathcal B$, $n\ge2k$ and either sign of $\mu$,
$$
b_{-}(n)-b_{+}(n)=\operatorname{sgn}(\mu)\min(|x_n|,\nu_n),\qquad \min_sb_s(n)=\ell_n .                                                \tag{5}
$$
The lower bottom is in $\mathrm R_+$ for $\mu>0$ and in $\mathrm R_-$ for $\mu<0$. Exactly when $|x_n|\le\nu_n$ we have $b_\mp(n)=E_n\pm x_n/2$, $E_n=\ell_n+|x_n|/2$, and the splitting is $x_n$ **with no finite-size error**. There is $c_k>0$ such that $|x_n|\,\|p\|\le c_k$ suffices. This range cannot be extended in general: if $a\ne0$, $|x_n|\ge2\pi w^2/|a|$ and $n^2\ge C_k/|a|$, then $\nu_n<|x_n|$.

**⟨1⟩1.** Equation (5) and the criterion hold.

**Proof.** By PR108.1 item 3 the empty list has parity $\operatorname{sgn}\mu$ and energy $\ell_n$. The opposite parity needs an odd list. Its cheapest member is $|x_n|$ or $\nu_n$.

**⟨1⟩2.** The sufficient range holds.

**Proof.** At $h=h_0$ it holds since $\mu=0$. Let $\|p\|>0$, $0<|\kappa|\le1$ and $r=\sqrt{\kappa^2+\beta^2}$. From (2), $\mathsf S(\kappa^2)\ge w-C\kappa^2$ and $r-\beta\ge\kappa^2/2r$ we get $\omega_1-|\mu|\ge\frac{w\kappa^2}{2r}-C\kappa^2r-C\|p\||\kappa|$. If $r^2\le w/4C$ this is at least $|\kappa|\big(\frac{w|\kappa|}{4r}-C\|p\|\big)$. It is nonnegative if $\beta/|\kappa|\le w/(8C\|p\|)$ and $\rho_0$ is small. Since $|\kappa|\ge2\pi/n$, it suffices that $y_n\le\pi w/(4C\|p\|)$. If $r^2>w/4C$, then $\omega_1\ge0.9r$ exceeds $|\mu|\le C_k\rho_0$ for small $\rho_0$. The other increments are at least $0.9n$.

**⟨1⟩3.** The converse holds.

**Proof.** Take $p=-\operatorname{sgn}a$ and $\kappa=2\pi p/n$ in (2). As $\mathsf S$ decreases, $n\omega_1-|x_n|\le-2\pi|a|+Cn^{-2}+w(\sqrt{4\pi^2+y_n^2}-y_n)$. The bracket is at most $2\pi^2/y_n\le\pi|a|/w$ under the hypothesis. The total is at most $-\pi|a|+Cn^{-2}<0$.

**⟨1⟩4.** If $a\mu\ne0$, the minimum of the low positive band $\omega_1$, with the value $|\mu|$ filled in at $\kappa=0$, lies on the side $\kappa a<0$.

> **⟨2⟩1.** If $a\kappa\ge0$, $0<|\kappa|\le1$ and $r^2=\kappa^2+\beta^2\le w/4C$ with the constant $C$ of step 2, then $\omega_1(\kappa)>|\mu|$.
>
> **Proof.** Repeat step 2 with $\kappa\mathsf A(\kappa^2)\ge a\kappa-C\|p\||\kappa|^3$. Since $r^2\le w/4C$, $\omega_1-|\mu|\ge a\kappa+\frac{w\kappa^2}{4r}-C\|p\||\kappa|^3$. This is positive because $r|\kappa|$ is bounded and $\rho_0$ is small.
>
> **⟨2⟩2.** If $|\kappa|\le1$ and $r^2>w/4C$, or if $|\kappa|>1$, then $\omega_1(\kappa)>|\mu|$.
>
> **Proof.** There $\omega_1\ge\min(0.9r,0.9)$, while $|\mu|\le C_k\rho_0$.
>
> **⟨2⟩QED.** Here $\beta>0$, so by (2) the filled band is differentiable at zero with value $w\beta=|\mu|$ and derivative $a\ne0$. It therefore takes a value below $|\mu|$ on the side $\kappa a<0$. Steps 1–2 exclude every point with $a\kappa\ge0$.

**⟨1⟩QED.** Steps 1–3 prove the output. Step 4 locates the continuum minimum, and step 3 says when the grid resolves it.

## 3. The two-sided defect

For $X:K_m\to K_n$ put $|X|_3=\|X(1+|D_m|)^{-3}\|$ with the full output norm.

**Inputs.** Choose constants in this order. First $k$, which fixes $\rho_0$ and $C_k$. Then $g\in(0,1]$, which fixes $n_0,\delta_0$. Then any $h\in\mathcal B$, any $L\ge2$ and any even sizes $n_0\le n_1<\cdots<n_L$ with $2\le n_l/n_{l-1}\le3$. Suppose $D_{n_1}$ has a simple unit zero and all its other joint eigenvalues are at least $g$. For $2\le l\le L$ let $V_l:K_{n_{l-1}}\to K_{n_l}$ be any isometry preserving each puncture, with $E_l=D_{n_l}V_l-V_lD_{n_{l-1}}$ and $|E_l|_3\le\delta_0$.

**Output PR108.3.** One can choose $n_0=C'_k\,g^{-1/2}$ and $\delta_0=c'_k(1+\log(1/g))^{-4}$ such that
$$
|\mu(h)|\,n_l\le28\,|E_l|_3\qquad(2\le l\le L).                                                                                       \tag{6}
$$
One step ($L=2$) suffices. No gap is assumed at later sizes, and neither bottom-to-bottom transport nor control of states outside the image of $V_l$ is assumed. An infinite chain with every $|E_l|_3\le\delta_0$ has $\mu(h)=0$.

Below $m\to n$ is one step with $V,E$ and $\delta=|E|_3$. Put $c=1/20$ and $Y=\sqrt2\log(4/g)$. As in §1, generic constants $C,c'>0$ depend only on $k$ and may change between lines.

**⟨1⟩1.** If $\xi$ is a unit eigenvector of $D_m$ in one puncture with eigenvalue $e$, then $D_n$ has an eigenvalue in the **same puncture** within $\delta(1+|e|)^3$ of $e$.

**Proof.** $(D_n-e)V\xi=E\xi$ has norm at most $\delta(1+|e|)^3$, and $V\xi$ is a unit vector in that puncture. Use the spectral theorem there.

**⟨1⟩2.** $y_{n_1}\le Y$ and $Y\ge1$.

**Proof.** The lower R bottom is a joint eigenvalue other than the unit zero, so $g\le\ell_{n_1}\le\frac{\pi w}2e^{-y_{n_1}/\sqrt2}+C_kn_1^{-2}$ by (4). Choose $n_0^2\ge2C_k/g$, so the last term is at most $g/2$. Since $w\le1.01$, $g\le4e^{-y_{n_1}/\sqrt2}$. Also $g\le\ell_{n_1}\le0.8$ for large $n_0$, so $Y\ge\sqrt2\log5$.

**⟨1⟩3.** No step has $c\le y_m\le Y$.

> **⟨2⟩1.** Let $o_n$ be the bottom of $D_n$ on $\mathrm{NS}_-$. Then $o_n\le o_m+\delta(1+o_m)^3$.
>
> **Proof.** Apply ⟨1⟩1 to the coarse bottom. This is only an upper bound on the fine bottom. It remains true if $V$ sends the coarse bottom near an excited fine level, or if the fine ring has lower states missed by $V$.
>
> **⟨2⟩2.** If $c\le y_m\le Y$ and $m\ge n_0$, then $o_n-o_m\ge c'/(1+Y)$.
>
> **Proof.** By PR108.1 item 3, $o_n$ is the least NS increment, and $o_n\le n\omega_1(\pi/n)\le C(1+Y)$ as $y_n\le3Y$. For $n\ge C(1+Y)$ it is attained at some $\omega_1(2\pi p/n)$ with $|2\pi p/n|\le1$, and (2) gives $|p|\le C(1+Y)$. The same half-integer $p$ is allowed at size $m$ with $|2\pi p/m|\le1$, so $o_m\le m\omega_1(2\pi p/m)$. Subtract the two cases of (3). The tilt terms $2\pi ap$ cancel and
> $$
> o_n-o_m\ge\frac{w(y_n^2-y_m^2)}{\sqrt{4\pi^2p^2+y_n^2}+\sqrt{4\pi^2p^2+y_m^2}}-\frac{C(1+Y)^3}{m^2}\ge\frac{3wc^2}{C(1+Y)}-\frac{C(1+Y)^3}{m^2},
> $$
> using $y_n\ge2y_m$. Take $n_0\ge C(1+Y)^2$ so the second term is at most half the first. This argument holds for either sign of $\mu$ and any tilt in $\mathcal B$.
>
> **⟨2⟩QED.** As $o_m\le C(1+Y)$, ⟨2⟩1 gives $o_n-o_m\le C\delta_0(1+Y)^3$. For $\delta_0=c'_k(1+Y)^{-4}$ with $c'_k$ small this contradicts ⟨2⟩2.

**⟨1⟩4.** $y_{n_{l-1}}<c$ and $y_{n_l}\le3c$ for every $2\le l\le L$.

**Proof.** Step 2 gives $y_{n_1}\le Y$, so step 3 gives $y_{n_1}<c$. If $y_{n_{l-1}}<c$ then $y_{n_l}\le3c<Y$. If another step starts at $n_l$, step 3 gives $y_{n_l}<c$. Induct on $l$.

**⟨1⟩5.** For every step and each $s=\pm1$, $|b_s(n)-b_s(m)|\le6.9\,\delta$.

> **⟨2⟩1.** For large $n_0$: $-0.01\le b_s(m)\le0.9$ and $-0.01\le b_s(n)\le0.96$. Every other level of $D_n$ in the same $\mathrm R_s$ is at least $5.6$.
>
> **Proof.** By (4), $-0.01\le\ell\le0.8$ at both sizes. By step 4, $|x_m|\le0.06$ and $|x_n|\le0.16$. By (2) each R increment at $\kappa\ne0$, at either size, is at least $\min(0.9\cdot2\pi,0.9n)\ge5.65$, with the tilt included. PR108.2 puts $b_s$ in $[\ell,\ell+|x|]$. In a fixed parity the other occupation lists contain a nonzero-momentum increment or the large one at $\kappa=0$, hence cost at least $\ell_n+5.65$.
>
> **⟨2⟩2.** The fine level found by ⟨1⟩1 from the coarse $b_s(m)$ is the fine bottom $b_s(n)$.
>
> **Proof.** It lies below $0.9+1.9^3\delta_0<5.6$ if $\delta_0\le1/2$. If $V$ sent the coarse bottom near an excited level, or the true fine bottom were a further state missed by $V$, the level found would be another level of $\mathrm R_s$, at least $5.6$ by ⟨2⟩1. This is the only place where the separation above each fine R bottom identifies a level. It uses $y_n\le3c$, so it follows step 4.
>
> **⟨2⟩QED.** The distance in ⟨1⟩1 is at most $1.9^3\delta\le6.9\delta$.

**⟨1⟩QED.** By ⟨2⟩1 of step 5, $|x|<\nu$ at both sizes. Equation (5) then gives $b_--b_+=x$ for either sign of $\mu$. Subtract at the two sizes and use step 5 for both $s$. This gives $(n-m)|\mu|=|x_n-x_m|\le13.8\,\delta$. Since $n/(n-m)\le2$, $|\mu|n\le27.6\,\delta$. The conditions used are $n_0\ge C(g^{-1/2}+(1+Y)^2)$ and $\delta_0\le c'_k(1+Y)^{-4}$, and $Y$ is logarithmic in $1/g$. On an infinite chain $|\mu|\le28\delta_0/n_l\to0$.

## 4. The one-sided comparison

**Inputs.** Let $h\in\mathcal B$, $2\le n/m\le3$, both even. Use the analysis $U:K_n\to K_m\otimes F$, number operator $N$ and zero-detail vector $0_F$ of [PR95 §1](refinement-energy.md#1-one-refinement-step-and-a-finite-spectral-margin). Thus $U$ is an isometry, its image contains $K_m\otimes0_F$, and $V\xi=U^*(\xi\otimes0_F)$ preserves each puncture. Nonzero details may carry any puncture. Suppose $U^*(1+D_m\otimes1+\gamma nN)U\le(1+\epsilon)(1+D_n)$ with $\gamma>0$, $\epsilon\ge0$. Suppose also:

- **margin:** $D_m$ has a simple unit zero and all its other joint eigenvalues are at least $g>0$. This gives $D_m\ge0$ in every puncture and bounds $|x_m|$.
- **detail cost:** $\gamma n\ge2$.

**Output PR108.4.** There are $n_0,C_g$ depending only on $k,g$ such that $m\ge n_0$ implies $|\mu(h)|\,n\le C_g(\epsilon+n^{-2})$. In particular, let an infinite PR95 schedule in this sector satisfy PR95 (1) at power one with ratios in $[2,3]$, and the base margin PR95 (3). Then $\mu(h)=0$.

**⟨1⟩1.** $\ell_m-\ell_n\le1.8\,\epsilon$ if $\mu\ne0$.

**Proof.** Let $s=\operatorname{sgn}\mu$. At both sizes $\ell$ is the bottom of the **same** puncture $\mathrm R_s$ by PR108.2. Let $\xi$ be a unit bottom vector at size $n$. The zero-detail part of $U\xi$ is $V^*\xi\otimes0_F$ with $V^*\xi\in\mathrm R_s$, since $V$ preserves every puncture. Its expectation of $1+D_m$ is at least $(1+\ell_m)\|V^*\xi\|^2$. The rest has $N\ge1$ and may lie over any puncture. Since $D_m\ge0$, it costs at least $1+\gamma n\ge3>1+\ell_m$ per unit squared norm. Hence $(1+\epsilon)(1+\ell_n)\ge1+\ell_m$. Use $\ell_n\le0.8$.

**⟨1⟩2.** $\ell_m-\ell_n\ge\varsigma_g(|x_n|-|x_m|)-C_kn^{-2}$ with $\varsigma_g=\frac1\pi\int_{3Y}^\infty\chi>0$ and $Y=\sqrt2\log(4/g)$, after enlarging $C_k$.

**Proof.** Step ⟨1⟩2 of PR108.3 at size $m$ used only the gap and gives $y_m\le Y$, so $y_n\le3Y$. Apply (4) at both sizes, integrate the lower bound on $-\Gamma'$ over $[y_m,y_n]$ and use $|x|=wy$.

**⟨1⟩QED.** As $|x_n|\le2(|x_n|-|x_m|)$, the two steps give $|x_n|\le\frac2{\varsigma_g}(1.8\epsilon+C_kn^{-2})$. This treats both signs, since a mass of either sign lowers one R bottom. On a PR95 schedule PR95.1 preserves a joint gap $g'=r(1+g_*)-1>0$ at all sizes, $\epsilon_n\to0$, and $\gamma n\ge2$ eventually since $\gamma$ is fixed. Apply the bound with $g'$ as $n\to\infty$.

**Which hypotheses are needed.** The comparison alone does not suffice. Bounded $|x_m|$ is essential by PR108.5. The detail cost is used in step 1. Nonnegativity of $D_m$ is used for details over other punctures. In $\mathcal B$ it holds up to $C_km^{-2}$ by PR108.1, so the margin can be replaced by $|x_m|\le X$, with constants depending on $X$.

## 5. Sharpness and the massive tower

**Output PR108.5.** There are $n'_0,C$ depending only on $k$ such that, for every $h\in\mathcal B$ and even $m\ge n'_0$, $2\le n/m\le3$, the following exist. There is a unitary $U:K_n\to K_m\otimes F$, with $F$ the space of $2(n-m)$ bits and $N$ their sum. Its zero-detail synthesis $V$ is an isometry preserving each puncture. The comparison of §4 holds with $\gamma=0.9$, and
$$
|D_nV-VD_m|_3\le C\min\big(|x_n|+n^{-2},(1+|x_m|)^{-2}\big),\qquad
\epsilon\le C\min\big(|x_n|+n^{-2},\,e^{-|x_m|/2}+n^{-2}\big).                                                                       \tag{7}
$$
**No locality is claimed for $U$ or $V$.** The proof matches eigenvectors.

- **Sharpness.** If $|\mu|n_L\le\delta$, one density and these maps give a chain with all defects at most $C(\delta+n_1^{-2})$. Conversely, by (6) a chain with a base gap $g$ and defects at most $\delta\le\delta_0$ stops at $n_L\le28\delta/|\mu|$.
- **Massive phase.** Fix any $h\in\mathcal B$ with $\mu\ne0$. On a doubling chain both errors in (7) are summable and as small as desired from a large first size. The conclusions of PR108.3 and PR108.4 fail. Only the margin is missing: $\ell_{n_1}\le C(e^{-|x_{n_1}|/2}+n_1^{-2})$ while $\delta_0,n_0$ depend on $g\le\ell_{n_1}$.

**⟨1⟩1.** Label the increments by $(p,i)$, $-n/2<p\le n/2$, $i=1,2$, with $|x_n|$ at $(0,1)$. The labels at $m$ form a subset of those at $n$. For each of them the increment at $n$ is at least the one at $m$. Labels at $n$ outside the subset have increment at least $0.9n$.

> **⟨2⟩1.** The claim holds for $i=1$, $0<|2\pi p/m|\le1$.
>
> **Proof.** With $z=\kappa^2$, $\omega_1/|\kappa|=\pm\mathsf A(z)+\sqrt{1+\beta^2/z}\,\mathsf S(z)$. Its $z$ derivative is at most $C_k\rho_0-1/200<0$ for small $\rho_0$, since the derivative of the square root is nonpositive. Thus $\omega_1(\kappa)/|\kappa|$ decreases on each side of zero, which is the claim for $n>m$.
>
> **⟨2⟩2.** It holds for the other labels at $m$.
>
> **Proof.** At $(0,1)$ use $|x_n|\ge|x_m|$. At $(0,2)$ the unscaled increment is the same. For $i=1$ and $1\le\kappa=|2\pi p/m|\le\pi$, put $r=n/m\ge2$. At $h_0$, $4r\sin(\kappa/4r)-4\sin(\kappa/4)\ge8\sin(\kappa/8)(1-\cos(\kappa/8))>0.007$. For $i=2$, $p\ne0$, $4r\cos(\kappa/4r)-4\cos(\kappa/4)\ge8\cos(\pi/8)-4>0$. By Weyl's inequality with ⟨1⟩1 of PR108.1, small $\rho_0$ changes these by at most $8k\rho_0<0.007$.
>
> **⟨2⟩QED.** A new label has $|p|\ge m/2$, so $|\kappa|=2\pi|p|/n\ge\pi/3>1$. Use PR108.1 item 2.

**⟨1⟩2.** $U$ exists with the stated structure, and the comparison holds with $\epsilon=\max(0,\ell_m-\ell_n)/(1+\ell_n)$.

**Proof.** On each seam send the fine eigenvector with occupied set $J$ to the coarse eigenvector with the old labels of $J$, tensored with the bit pattern of the new labels. Dimensions agree. Zero detail preserves parity because $\operatorname{sgn}\mu$ is the same at both sizes. Both sides of the comparison are diagonal in this basis. By step 1 each old increment at $m$ is at most that at $n$, and each new one costs at least $0.9n$. The NS references are zero. The R references require $1+\ell_m\le(1+\epsilon)(1+\ell_n)$, with $1+\ell_n\ge0.99$ by (4) for large $n'_0$.

**⟨1⟩3.** The bounds (7) hold.

> **⟨2⟩1.** $|\ell_n-\ell_m|\le C\min(|x_n|+n^{-2},e^{-|x_m|/2}+n^{-2})$.
>
> **Proof.** Use (4) with $|\Gamma'|\le1$, the decay of $\Gamma$ and $w\le1.01<\sqrt2$.
>
> **⟨2⟩2.** The first bound on the defect holds.
>
> **Proof.** The defect maps the coarse vector with occupied set $J$ to $V$ times that vector, multiplied by the difference of the two energies. Let $t_j$ be the coarse increments in $J$, with sum $t$. Coarse energies are at least $t-0.01$. By (3) and step 1, an increment with $0<|2\pi p/m|\le1$ changes by at most $|x_n|+Cm^{-2}t_j^3$, since $t_j\ge c'(|p|+y_m)$. The label $(0,1)$ changes by at most $|x_n|$. Each other label changes by at most $Cm\le Cm^{-2}t_j^3$, since $t_j\ge0.9m$. Every label other than $(0,1)$ has $t_j\ge2$, since $|p|\ge\frac12$ there or $t_j\ge0.9m$. So at most $1+t/2$ labels in $J$ receive $|x_n|$. With ⟨2⟩1 the total is at most $C(|x_n|+m^{-2})(1+t)^3$.
>
> **⟨2⟩3.** The second bound on the defect holds.
>
> **Proof.** If $|x_m|\le1$ use ⟨2⟩2. Let $|x_m|>1$. Since $|x_m|\le m$, $m^{-2}\le|x_m|^{-2}$, and ⟨2⟩1 covers $J=\varnothing$. If $J\ne\varnothing$, every $t_j\ge c'|x_m|$ by (2). Every fine increment is at most $C$ times the coarse one, so the energy difference is at most $C(1+t)$. Divide by $(1+t)^3$ up to a constant and use $t\ge c'|x_m|$.
>
> **⟨2⟩QED.** Combine with step 2 for $\epsilon$.

**⟨1⟩QED.** Steps 2–3 prove the main assertion. For sharpness use $|x_{n_l}|\le|x_{n_L}|\le\delta$ and $n_l\ge n_1$ in the first bound of (7) at every step. In the massive case $|x_{n_l}|$ grows geometrically, so (7) is summable while $|\mu|n_l\to\infty$. Equation (4) bounds $\ell_{n_1}$.

## 6. The relative deformation complex

**Inputs.** Fix even sizes $2k\le N_0<\cdots<N_L$, $h$ in the interior of $\mathcal B$, $D_l=D_{N_l}(h)$, and puncture-preserving isometries $V_l:K_{l-1}\to K_l$, $1\le l\le L$, where $K_l=K_{N_l}$. Put $E_l=D_lV_l-V_lD_{l-1}$. The unit zero is simple by PR108.1 item 3, so its energy is differentiable in $h$. Write $P_\tau$ for the puncture projections and $q(X)=X-\sum_\tau P_\tau XP_\tau$. For $u\in\mathcal P_k$ the derivative of $D_n$, including the **response of the unit ground energy**, is
$$
\dot D_n(u)=n\big(S_n(u)-\langle\Omega_n,S_n(u)\Omega_n\rangle\big),\qquad S_n(u)=\textstyle\sum_ju_j .
$$

| Degree | Real vector space | Meaning |
|---|---|---|
| 0 | $(t,b,(\alpha_l))$, $t\in\mathbb R$, $b\in\mathcal P_{k-1}$, $\alpha_l^*=-\alpha_l$ puncture-diagonal, $[\alpha_l,D_l]=0$ | time scale, lattice divergence, coordinate changes fixing the one density |
| 1 | $(u,(v_l))$, $u\in\mathcal P_k$, $v_l\in\operatorname{Hom}(K_{l-1},K_l)$ | one density change, map changes |
| 2 | $(X_l,J_l,\Pi_l)$, $J_l=J_l^*$ on $K_{l-1}$, $\Pi_l=q(\Pi_l)$ | generator, isometry and puncture defects |
| 3 | pairs of operators on $K_{l-1}$ and in $\operatorname{Hom}(K_{l-1},K_l)$ | identities among defects |

$$
\begin{aligned}
d_0(t,b,\alpha)&=\big(th+b\otimes1-1\otimes b,\ (\alpha_lV_l-V_l\alpha_{l-1})_l\big),\\
d_1(u,v)_l&=\big(\dot D_l(u)V_l-V_l\dot D_{l-1}(u)+D_lv_l-v_lD_{l-1},\ V_l^*v_l+v_l^*V_l,\ q(v_l)\big),\\
d_2(X,J,\Pi)_l&=\big(V_l^*X_l-X_l^*V_l-[D_{l-1},J_l],\ q(X_l)-D_l\Pi_l+\Pi_lD_{l-1}\big).
\end{aligned}
$$

**Output PR108.6.** For every such $(h,V)$,
$$
d_1d_0(t,b,\alpha)_l=(tE_l+\alpha_lE_l-E_l\alpha_{l-1},0,0),\qquad d_2d_1(u,v)_l=(E_l^*v_l-v_l^*E_l,0).                                    \tag{8}
$$
Both vanish at an exact tower. Otherwise $|tE_l+\alpha_lE_l-E_l\alpha_{l-1}|_3\le(|t|+\|\alpha_l\|+\|\alpha_{l-1}\|)|E_l|_3$, and $\|\Delta(E_l^*v_l-v_l^*E_l)\Delta\|\le2\|v_l\||E_l|_3$ with $\Delta=(1+|D_{l-1}|)^{-3}$. Taking suprema over $l$ gives constants independent of $L$ and the ring sizes.

**⟨1⟩1.** The first identity holds.

**Proof.** $\dot D_l(h)=D_l$. The second term of a divergence is the one-cell translate of the first on each signed seam, and a full turn acts trivially on even words, so its translates sum to zero. The density part gives $tE_l$. Since $[\alpha_l,D_l]=0$, the map part is $\alpha_lE_l-E_l\alpha_{l-1}$. The isometry part is $V_l^*\alpha_lV_l-V_l^*V_l\alpha_{l-1}-V_l^*\alpha_lV_l+\alpha_{l-1}V_l^*V_l=0$. All maps are puncture-diagonal.

**⟨1⟩2.** The second identity holds.

**Proof.** Suppress $l$ and write $D'=D_{l-1}$. The $\dot D$ terms cancel in $V^*X-X^*V$ by $V^*V=1$. The remainder is $V^*Dv-V^*vD'-v^*DV+D'v^*V$. Insert $DV=E+VD'$ and its adjoint to obtain $E^*v-v^*E+[D',V^*v+v^*V]$. The commutator cancels against $J$. Since $D,D',V,\dot D$ are puncture-diagonal, $q(X)=Dq(v)-q(v)D'$.

**⟨1⟩QED.** In the first norm $\alpha_{l-1}$ commutes with the weight. In the second put one weight next to $E$ and the other next to $E^*$. The other identity of the programme, $E_{n\leftarrow l}=E_nV_m+V_nE_m$, defines the composite defect and adds no unknown. No uniform bound on $d_1$ is claimed.

**The mass functional.** At a step $m\to n$ with $|x_m|<\nu_m$, $|x_n|<\nu_n$, let $\xi_{s,m},\xi_{s,n}$ be the bottom vectors of $\mathrm R_s$, simple by PR108.2. If $t_s=\langle\xi_{s,n},V\xi_{s,m}\rangle\ne0$ for both $s$, put
$$
\Lambda_V(X)=\sum_{s=\pm1}(-s)\operatorname{Re}\big(t_s^{-1}\langle\xi_{s,n},X\xi_{s,m}\rangle\big).
$$

**Output PR108.7.** (i) $\Lambda_V(E)=(n-m)\mu(h)$ exactly. (ii) If $V\xi_{s,m}=t_s\xi_{s,n}$ with $|t_s|=1$ for both $s$ (**matched bottoms**), then $|\Lambda_V(X)|\le M|X|_3$ with $M=\sum_s(1+|b_s(m)|)^3$, which is at most $2(2+|x_m|)^3$ at large $m$, and for the generator part $X$ of $d_1(u,v)$
$$
\big|\Lambda_V(X)-(n-m)\,d\mu_h(u)\big|\le M\,\|v\|\,|E|_3 .                                                                            \tag{9}
$$
(iii) At an exact tower with matched bottoms and the strict inequalities at every step, $\Lambda_l=\Lambda_{V_l}$ kills map changes. The functionals $\Lambda_l(X_l)/(N_l-N_{l-1})$ agree for all $l$ on every coboundary. There are cocycles with any prescribed real values $\Lambda_l(X_l)$, so the degree-two cohomology has dimension at least $L-1$.

**⟨1⟩1.** Item (i) holds.

**Proof.** $\langle\xi_{s,n},E\xi_{s,m}\rangle=(b_s(n)-b_s(m))t_s$. Sum with signs $-s$ and use (5).

**⟨1⟩2.** Item (ii) holds.

**Proof.** The norm bound is the definition of $|\cdot|_3$ on the two eigenvectors. Also $b_s(m)\in[\ell_m,\ell_m+|x_m|]$ and $-0.01\le\ell_m\le0.8$ at large $m$. By matching, the density terms give $\langle\xi_{s,n},\dot D_n(u)\xi_{s,n}\rangle-\langle\xi_{s,m},\dot D_m(u)\xi_{s,m}\rangle$. These are the derivatives of the simple eigenvalues $b_s(n),b_s(m)$ by first-order perturbation theory. The strict inequalities persist near $h$, so by (5) their signed sum is $(n-m)d\mu_h(u)$. The map terms contribute $(b_s(n)-b_s(m))\operatorname{Re}(t_s^{-1}\langle\xi_{s,n},v\xi_{s,m}\rangle)$. Matching gives $|b_s(n)-b_s(m)|=\|E\xi_{s,m}\|\le(1+|b_s(m)|)^3|E|_3$.

**⟨1⟩3.** Item (iii) holds.

**Proof.** Put $E=0$ in (9) for the first two claims. For real $r_l$ take $X_l=r_lt_-|\xi_{-,n}\rangle\langle\xi_{-,m}|$, $J=\Pi=0$. Matching gives $V_l^*X_l=r_l|\xi_{-,m}\rangle\langle\xi_{-,m}|$, so $d_2=0$, and $\Lambda_l(X_l)=r_l$. Coboundaries satisfy $L-1$ independent relations among the $\Lambda_l$.

**⟨1⟩QED.** Steps 1–3 prove the output. Reading (9) backwards, any $(u,v)$ whose differential is $X$ has $|d\mu_h(u)|\le M(|X|_3+\|v\||E|_3)/(n-m)$. So at larger size a defect of fixed norm permits only a proportionally smaller change of mass. At linear order around an exact tower, a defect whose values $\Lambda_l$ are not proportional to $N_l-N_{l-1}$ cannot be removed by any density change in $\mathcal P_k$ together with any map changes.

Exact towers are used only as an algebraic reference. At $h_0$ [PR97.1](filter-tradeoff.md#1-the-sharp-error-for-a-finite-majorana-stencil) excludes them at all large sizes of its schedule, even on the unit. The content is (8) and (9) at positive defect, for instance at the maps of PR108.5, which have matched bottoms where $|x_m|<\nu_m$ and $|x_n|<\nu_n$. For unmatched bottoms only (i) is claimed. The linear density response could then grow with $n$.

**Output PR108.8 (neutral directions).** Put $v_\pm=w\pm a$. At $\mu=0$ the increments at fixed $p$ tend to $2\pi v_+p$ for $p>0$ and $2\pi v_-|p|$ for $p<0$. Near $h_0$, $\mu,v_+,v_-$ are real analytic with independent differentials. The time scale multiplies all three. On $\mu=0$ the maps of PR108.5 have defect at most $Cn^{-2}$ for **every** ratio $v_+/v_-$ occurring in $\mathcal B$. Hence small, even summable, generator defects give no bound on $|v_+/v_--1|$ for arbitrary isometries. If $h$ is real in the spin basis, $v_+=v_-$.

**⟨1⟩1.** The analytic and independence claims hold.

**Proof.** The limit is (3) with $y_n=0$. The simple zero $-\beta^2$ is analytic in $h$, hence so are $R$, $w$ and $a$. Scaling multiplies $T_h$. Order the differentials as $(d\mu,dv_+,dv_-)$. On $h_0$ they are $(0,1,1)$. On $p_2$ of PR108.9 they are $(0,2,-2)$. On $p_1$ the first is $2$.

**⟨1⟩2.** The reality claim holds.

**Proof.** Complex conjugation fixes the even-indexed Majoranas and negates the odd ones by the prefix formulas of F6.1. A real density therefore contains $i\gamma_x\gamma_y$ only for odd $x-y$. With $G=\operatorname{diag}(1,-1,1,-1)$ this gives $GT_hG=-T_h$, so the low pair is symmetric about zero and $\mathsf A=0$.

**⟨1⟩QED.** Use (7) at $x_n=0$ for the defect statement.

**Output PR108.9 (two speeds at zero mass).** Let $p_2=-i\sum_{s=0}^3\gamma_s\gamma_{s+2}$, a word on two cells, and $h_t=h_0+tp_2$ with $0<4|t|\le\rho_0$. Then $\mu(h_t)=0$ and $v_\pm=1\pm2t$. These densities fail **PR1 (III)**, the vacuum propagation test, at every speed $v>0$. The first relation already fails at the harmonics $2$ and $-2$ together.

**⟨1⟩1.** The energy vectors at $h_t$ are those at $h_0$, with increments $4n\sin\theta\,(1+2t\cos\theta)$ at strand angles $0<\theta<\pi$ with $e^{4in\theta}=\varepsilon$. The R zero plane persists.

**Proof.** $S_n$ is now invariant under one strand and is $-i\sum_j\gamma_j(\gamma_{j+1}+t\gamma_{j+2})$. The commutator calculation of F7.1 step ⟨1⟩1 gives $4\sin\theta+4t\sin2\theta$ on the wave of angle $\theta$. It is positive on $(0,\pi)$ as $|2t|<1$, so the same modes are occupied in the ground states. It vanishes at $\theta=0,\pi$, so $A$ has a two-dimensional kernel and $\mu=0$. With $\theta=\kappa/4$ for $\kappa>0$ and $\theta=\pi-|\kappa|/4$ for $\kappa<0$, the slopes are $1+2t$ and $1-2t$.

**⟨1⟩2.** For $\sigma=\pm1$ let $\xi^\sigma_n$ be the unit-puncture state with the offsets $|p|=\frac12,\frac32$ occupied on the branch $\operatorname{sgn}p=\sigma$. Its energy tends to $4\pi v_\sigma$, and $|\langle\xi^\sigma_n,E_{2\sigma,n}\Omega_n\rangle|\to\pi v_\sigma$.

**Proof.** The energy is step 1. In the normalised modes of F7.1 the coefficient of the pair $\theta,\theta'$ in $-i\gamma_x\gamma_{x+r}$ has modulus $\frac1{2n}|e^{-ir\theta'}-e^{-ir\theta}|$ and phase $e^{-i(\theta+\theta')x}$. The harmonic $2\sigma$ makes the $n$ cells add in phase. Each cell has total weight four at $r=1$ and weight four times $t$ at $r=2$. The phases inside a cell tend to one. Since $|\theta'-\theta|=2\pi/4n$, the differences at $r=1,2$ have leading ratio $2$ near $\theta=0$ and $-2$ near $\theta=\pi$. With the factor $n$ of PR1 §1 the modulus tends to $n\cdot n\cdot4\cdot\frac1{2n}\cdot\frac{2\pi}{4n}(1+2\sigma t)=\pi v_\sigma$.

**⟨1⟩QED.** Let $a',t'>0$ be the heat times in PR1 (III). Its first relation at harmonic $2\sigma$, tested on $\xi^\sigma_n$, forces $(e^{-4\pi v_\sigma t'}-e^{-2vt'})e^{-4\pi v_\sigma a'}\pi v_\sigma=0$, hence $v=2\pi v_\sigma$. The two signs give $v_+=v_-$, contrary to $t\ne0$.

At $\mu=0$ PR108.5 gives these densities a tower of **nonlocal** maps with defects at most $Cn^{-2}$. A tower of local refinements for them, or a proof that none exists, is deferred to PR109. [PR14 F-A](families.md#1-a-family-on-both-sides-of-loop-value-two) proves the corresponding failure at the second harmonic for stacked Fibonacci layers with unequal rates. It does not treat this density.

## 7. Controls and scope

| Control | Relation to PR108 |
|---|---|
| Massive phase | Passes both comparisons with summable errors by PR108.5. The base margin excludes it. This confirms that the norm $\lvert\cdot\rvert_3$ hides large $\lvert x\rvert$. |
| [PR15](coexistence.md), [PR49](variational-selection.md) | Not covered. Their sites and interactions lie outside this quadratic sector. PR15 fails PR1 (I), which is not a hypothesis here. The moving-bias result PR49 (3) uses a bias that is fixed on each window of sizes and changes with the window, which the one-density hypothesis excludes. No estimate of their generator defects is made. |
| [PR99](detail-charge.md) | An obstruction on the maps: a synthesis fixed in a block's unit charge has a large loss in PR95 (1) when the predecessor energy is nonnegative. PR108 is an obstruction on the density for maps already assumed good. Neither implies the other. |
| [PR14](families.md) | The speed ratio is the analogous neutral direction. PR108.8 shows that the defect does not see it in this sector. |

**What “near” means.** PR108 bounds the mass of the density $h$, hence its distance along one coordinate from the surface $\mu=0$. It does **not** show that the supplied $V_l$ are close to any other maps, even modulo gauge, and it constructs no corrected tower. It is not a repair theorem. No stress lower bound, wave law or local preparation is assumed or recovered.

**Other limits.** The ball contains only translation-invariant quadratic densities of one fixed range, with size ratios in $[2,3]$. The constants $\rho_0,C_k,c_k$ come from compactness and are not computed. Only the factor $28$ in (6) is explicit. Interacting perturbations and PR0 are outside the scope.

**Open.**

- Repair with local maps on the surface $\mu=0$, and whether it needs $v_+=v_-$ (PR109).
- Whether PR108.3 holds with local $V_l$ and a weaker margin, for instance a gap in the unit puncture only.
- An analogue for interacting densities, where the splitting (5) is no longer exact.

## 8. Diagnostics

[`tests/test_refinement_complex.py`](../../tests/test_refinement_complex.py) compares the level and parity rule with exact $16\times16$ matrices at $n=2$ for both signs of $\mu$ and a tilt, and with the Pauli formula of F6.1. It samples (4), (5), the tilted range, the transcription bounds, the two speeds and identities (8) at a few small sizes. The numerical thresholds in the tests are observed values. They supply no constant or rate in the proofs.

The first sketch of PR108.3 excluded intermediate $|x|$ by the upper R bottom. The proof uses the odd NS bottom instead, where the tilt cancels at fixed $p$ and no finite-size sum enters.
