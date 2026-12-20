# Does a small refinement defect repair an interacting Ising density?

*20 December 2026. PR113, by Opus 5.5.*

**Short answer.** Yes for the density, if the trace estimates called CORE below hold. CORE is [PR112](mass-flow.md), and this study treats its clauses as the hypotheses (A)–(D) of §2. Let $h=h_0+p$, with $p$ any small even word of fixed range. CORE supplies one function $c_*(p)$ that plays the part of the mass.

- **Tuned gap.** If $c_*(p)=0$, the scaled joint gap is at least $g$ on every even ring of $n\ge2k$ cells, where $p$ acts on $k$ cells, for any $g<\pi/4$ and $\|p\|<\rho(g)$. This uses the tuning and the three selected traces at three fixed temperatures, and nothing else from CORE.
- **Defect bound.** Let $p$ lie in the fixed radius $\rho_*$ of §8. Suppose the first ring, of $n_1\ge n_0(g)$ cells, has a joint gap $g\in(0,1]$. Refine by arbitrary isometries that preserve each puncture, with size ratios in $[2,3]$. Then the first step, of defect $\delta\le\delta_0(g)$ to a ring of $n$ cells, forces $n|c_*(p)|\le C(\delta+n^{-\theta_1})$. The constant $C$ depends neither on $g$ nor on depth. A later step obeys the same bound if it and every earlier step have defect at most $\delta_0(g)$. Statements about towers need this, since the gap is given only at the first ring. The single density $h-c_*(p)w_1$ has joint gap at least $\frac12$ at every even $n\ge2k$. A gap $g<\pi/4$ follows from PR113.3 when $p-c_*(p)w_1$ lies in the possibly smaller ball of radius $\rho(g)$.

Section 1 and the lemma of §5 are unconditional. Every other Output names the clauses of CORE it uses. Nothing is said about preparation, energy modes, one speed or the supplied maps.

## 1. A quadratic chain for every small jet

**Inputs.** Conventions of [PR108 §1](refinement-complex.md#1-uniform-control-of-one-ring) with its range set to two cells: $n\ge4$ even, $L=4n$, seam $\varepsilon=\mp1$ for NS, R, and the closed ball $\mathcal B$ of quadratic densities about $h_0$. For $h\in\mathcal B$ write $v=\mathsf S(0)$ and $t=\mathsf A(0)$ for the slope and tilt called $w,a$ there. Then $v\in[0.98,1.01]$, and $y_n=n|\mu|/v$ is the number so called there. Put $w_1=-i(\gamma_0\gamma_1+\gamma_2\gamma_3)$ and take $p_2$ from PR108.9. For $\sigma=(\varepsilon,\eta)\in\Sigma=\{(-,A),(-,P),(+,A)\}$ let
$$
F_\sigma(un;h)=\operatorname{Tr}_\varepsilon(U_\eta e^{-unS_n(h)}),\qquad U_A=1,\ U_P=P .
$$
These are the three **selected traces**. The trace on R with $P$ inserted is never used, and for interacting densities nothing is assumed about it. Allowed offsets satisfy $e^{iqL}=\varepsilon$ and $e^{iwun}=\tau$, with $\tau=-1$ for $A$ and $+1$ for $P$. The origin is never allowed on $\Sigma$. With $\chi_r$ and $r_0$ of [PR111.5 §2](ising-trace.md#2-scales-and-covariance-bounds), used here in the offset $(q,w)$, put
$$
D=\tfrac12(iw+4\sin q\,\sigma_3),\quad Z=iwa+qb+imJ,\quad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
G_\sigma(Z;n,u)=F_\sigma(un;h_0)\!\!\prod_{(q,w)\sim(-q,-w)}\!\!\det(1-\chi_{r_0}ZD^{-1}) .
$$
Here $a,b$ are real symmetric $2\times2$ matrices, $m$ is real and $|Z|=\|a\|+\|b\|+|m|$.

**Output PR113.1.** There are absolute $z_1,C_0>0$ and a real analytic map $Z\mapsto h^\#(Z)\in\mathcal B\cap\big(h_0+\operatorname{span}(h_0,p_2,w_1)\big)$ on $|Z|<z_1$, with $h^\#(0)=h_0$, and a real function $f(Z)$, such that with $T=\frac12-a$ and $B=T^{-1/2}(2\sigma_3-b)T^{-1/2}$
$$
\mu(h^\#)=\frac m{\sqrt{\det T}},\qquad t(h^\#)=\tfrac18\operatorname{tr}B,\qquad v(h^\#)=\tfrac18(\lambda_{\max}B-\lambda_{\min}B),                                        \tag{1}
$$
$$
\big|\log G_\sigma(Z;n,u)-4un^2f(Z)-\log F_\sigma(un;h^\#(Z))\big|\le C_0\,u\max(1,u^{-4})\,n^{-2}                         \tag{2}
$$
for all three $\sigma$, every even $n\ge4$ and every $u>0$ with $un\ge1$. The trace $G_\sigma$ is positive. No relation between $m$ and $n$ is assumed.

**⟨1⟩1.** The map $h^\#$ exists.

**Proof.** At $h_0$ the differentials of $(\mu,v+t,v-t)$ on $h_0,p_2,w_1$ are $(0,1,1)$, $(0,2,-2)$ and $(2,*,*)$ by PR108.8. They are independent. Invert the analytic map $(x_1,x_2,x_3)\mapsto(\mu,v+t,v-t)$ at $h_0+x_1h_0+x_2p_2+x_3w_1$ near zero. The right sides of (1) are analytic near $Z=0$, where $T=\frac12$, $B=4\sigma_3$, and they equal $0,0,1$ there.

**⟨1⟩2.** Let $\Phi_Z=\log|\det(1-\chi_{r_0}ZD^{-1})|$ and $\Phi_h=\log|\det(iw+T_h(4q))/\det(iw+T_{h_0}(4q))|$. Sum over all allowed $w$ and over one period of length $\pi/2$ in $q$. Then
$$
\log\frac{G_\sigma(Z)}{F_\sigma(h_0)}=\tfrac12\sum_{q,w}\Phi_Z,\qquad \log\frac{F_\sigma(h)}{F_\sigma(h_0)}=\tfrac12\sum_{q,w}\Phi_h\quad(h\in\mathcal B),
$$
the second sum converging absolutely.

> **⟨2⟩1.** The first identity and positivity hold.
>
> **Proof.** $Z(q,-w)=\overline{Z(q,w)}^{\mathsf T}$ and the same holds for $D$, so the labels $(q,w),(q,-w)$ contribute conjugate factors. For $w=0$ the matrix $X=2\sin q\,\sigma_3-\chi qb$ is real symmetric with negative determinant, and $\det(X-i\chi mJ)=\det X-\chi^2m^2<0$. As $\det D<0$ too, the factor is positive.
>
> **⟨2⟩2.** The second identity holds.
>
> **Proof.** Put $\beta=un$. By PR108.1 item 3 and its step ⟨1⟩3, $F_\sigma(un;h)$ is the product of $2\cosh(\beta\omega/2)$ for $\eta=A$, or of $2\sinh(\beta\omega/2)$ for $(-,P)$, over the $2n$ increments $\omega$ of $S_n$, since the NS bottom is even. Each increment occurs twice among the moduli of the eigenvalues $\omega_i(\kappa)$ of $T_h(\kappa)$, $\kappa=4q$, because $T_h(-\kappa)=-T_h(\kappa)^{\mathsf T}$. Use the product formulas for $\cosh$ and $\sinh$ over the frequencies $w$, and $\Phi_h=\frac12\sum_i\log\frac{w^2+\omega_i^2}{w^2+(\omega_i^0)^2}=O(w^{-2})$.
>
> **⟨2⟩QED.** Combine.

**⟨1⟩3.** Let $R=\Phi_Z-\Phi_{h^\#}$. There is a fixed $r_1\le r_0/2$ such that, for $z_1$ small, $R=\psi g+R_2$ with $\psi=\chi_{r_1}$ and the following bounds, uniform in $|Z|<z_1$. Put $\varrho=(q^2+w^2+\mu^2)^{1/2}$, $\mu=\mu(h^\#)$.
$$
|\partial^jg|\le C\varrho^{2-|j|}\ \ (0<\varrho,\ |(q,w)|\le2r_1),\qquad |\partial^jR_2|\le C(1+w^2)^{-1}\qquad(|j|\le5).
$$
Here $g$ is smooth where $\varrho>0$. If $\mu=0$ it extends continuously to the origin by $g=0$, and it need not be twice differentiable there.

> **⟨2⟩1.** With $\mathsf Q=16v^2q^2+\mu^2-(iw+4tq)^2$ at $h^\#$, near the origin
> $$
> -\det(D-Z)=\det T\,(\mathsf Q+e_Z),\qquad \det(iw+T_{h^\#}(4q))=-(\mathsf Q+e_h)H,
> $$
> where $|\partial^je_Z|+|\partial^je_h|\le C\varrho^{4-|j|}$ and $H$ is smooth with bounded derivatives and $|H|\ge9$.
>
> **Proof.** Put $X_0=iwT+q(2\sigma_3-b)$. For symmetric $X$, $\det(X-imJ)=\det X-m^2$. Also $\det X_0=\det T\det(iw+qB)=\det T[(iw+4tq)^2-16v^2q^2]$ by (1), and $m^2=\mu^2\det T$. Replacing $2q$ by $2\sin q$ adds $\zeta\sigma_3$ with $\zeta=O(q^3)$ and changes the determinant by $\zeta(X_{0,22}-X_{0,11})-\zeta^2$. This gives $e_Z$. By PR108.1 step ⟨1⟩2 the two low eigenvalues of $T_{h^\#}(\kappa)$ are $\kappa\mathsf A(\kappa^2)\pm\sqrt{\kappa^2+\mu^2/v^2}\,\mathsf S(\kappa^2)$, with $\mathsf A,\mathsf S$ holomorphic on $|\kappa|\le3/2$. So $-(iw+\kappa\mathsf A)^2+(\kappa^2+\mu^2/v^2)\mathsf S^2=\mathsf Q+e_h$, where every term of $e_h$ is a bounded smooth function times $q^4$, $wq^3$ or $\mu^2q^2$. The other two eigenvalues have moduli at least $3$. Their sum and product are holomorphic, by subtracting the low pair from $\operatorname{tr}T,\operatorname{tr}T^2$. They give $H$.
>
> **⟨2⟩2.** On $\varrho>0$ the function $g=\log|(\mathsf Q+e_Z)/(\mathsf Q+e_h)|$ satisfies its bound if $r_1$ and then $z_1$ are small. In particular $|g|\le C\varrho^2$.
>
> **Proof.** $\operatorname{Re}\mathsf Q=16(v^2-t^2)q^2+\mu^2+w^2\ge\varrho^2$. Choose $r_1$ and $|\mu|$ so small that $|e_Z|+|e_h|\le\varrho^2/4$. Where $\varrho>0$, $g=\operatorname{Re}\log(1+\frac{e_Z-e_h}{\mathsf Q+e_h})$ with a quotient of size at most $\frac12$. By the reciprocal rule $\partial^j(\mathsf Q+e_h)^{-1}=O(\varrho^{-2-|j|})$, so the quotient and its logarithm have $j$-th derivatives $O(\varrho^{2-|j|})$. Use $\varrho\le1$ in the chain rule. The case $j=0$ gives the continuous extension by $0$ when $\mu=0$. Smoothness there can fail. For $a=0$, $b=b_0\sigma_3$, $m=0$ and small $b_0\ne0$, (1) and the uniqueness in step ⟨1⟩1 give $h^\#=(1-\frac{b_0}2)h_0$, the low symbols of $2(D-Z)$ and of $T_{h^\#}(4q)$ are $4\sin q-2b_0q$ and $(4-2b_0)\sin q$, and $g=-\frac43b_0(2-b_0)\,q^4/(w^2+16v^2q^2)+O(\varrho^4)$. The leading term is homogeneous of degree two and not a quadratic form.
>
> **⟨2⟩3.** $R-g$ is smooth with bounded derivatives on $|(q,w)|\le2r_1$, and $R$ has derivatives bounded by $C(1+w^2)^{-1}$ on $|(q,w)|\ge r_1$.
>
> **Proof.** In the first region $\chi_{r_0}=1$ and $R-g=\log(4\det T)+\log(w^2+16\cos^2q)-\log|H|$. In the second, $\|D^{-1}\|\le C/r_1$, so for $z_1\le cr_1$ the eigenvalues of $1-\chi_{r_0}ZD^{-1}$ lie within $\frac12$ of one and its determinant has modulus at least $\frac14$. The eigenvalues of the Hermitian $T_h(4q)$ have moduli at least $0.9\min(4|q|,1)$ by PR108.1 item 2, so $|iw+\omega_i|\ge cr_1$. For $|w|\ge10$, $\chi_{r_0}=0$ and $\Phi_h=\frac12\log\det(1+T_h^2/w^2)-\frac12\log\det(1+T_{h_0}^2/w^2)$, with $T_h$ a bounded trigonometric polynomial.
>
> **⟨2⟩QED.** Put $R_2=(1-\psi)R+\psi(R-g)$.

**⟨1⟩4.** For $x\in4\mathbb Z$, $s\in\mathbb R$ and $|z|=|x|+|s|\ge1$ the transform $\hat R(x,s)=(2\pi)^{-2}\int R\,e^{i(qx+ws)}dq\,dw$ over the strip satisfies $|\hat R(x,s)|\le C|z|^{-4}$.

**Proof.** For $R_2$ integrate by parts four times. There are no boundary terms since $R$ has period $\pi/2$ in $q$ and $x\in4\mathbb Z$. For $\psi g$ let $\epsilon=1/|z|$. If $|\mu|>\epsilon$, then $\varrho>0$ everywhere and five integrations cost $\int\varrho^{-3}\le C/|\mu|\le C|z|$, giving $|z|^{-5}\cdot C|z|$. If $|\mu|\le\epsilon$, split with $\chi_\epsilon$. The inner part uses only $|g|\le C\varrho^2$ and is at most $C\epsilon^2\cdot\epsilon^2$. The outer part vanishes near the origin, so it is smooth even when $\mu=0$, and only the bounds of step 3 on $\varrho>0$ enter. There five integrations cost at most $\int_{|(q,w)|\ge\epsilon}C|(q,w)|^{-3}\le C/\epsilon$. A term with $j$ derivatives on $1-\chi_\epsilon$ lives where $|(q,w)|\sim\epsilon$ and costs $C\epsilon^{-j}\epsilon^{j-3}\epsilon^2$, the same.

**⟨1⟩QED.**

**Proof.** $R$ is continuous, also at the origin when $\mu=0$, and $O(w^{-2})$. Its transform is summable over the images by step 4. So Poisson summation gives, with $A=Lun=4un^2$,
$$
\tfrac12\sum_{q,w}R=\tfrac12A\sum_{(j,l)\in\mathbb Z^2}\varepsilon^j\tau^l\hat R(jL,lun).
$$
Put $f=\frac12\hat R(0)$. The remaining images sum to at most $CA\min(L,un)^{-4}\sum_{(j,l)\ne0}(|j|+|l|)^{-4}$, and $A\min(4n,un)^{-4}\le4u\max(1,u^{-4})n^{-2}$. This treats high frequencies, periodic time and the absent grid points together. Use step 2.

**Sign of the mass.** The Gaussian determinant depends on $m$ only through $m^2$, so $G_\sigma(Z;n,u)$ is exactly even in $m$ at fixed $a,b$. This is all that (A) below uses. For quadratic chains no evenness in the sign of $\mu$ is claimed. By PR108.1 item 3 their selected traces are functions of the increments, the NS bottom being even. In the low dispersion of PR108.1 step ⟨1⟩2 the mass enters through $\mu^2$, but $\mathsf A$, $\mathsf S$ and the high band depend on the whole density, and a quadratic path that reverses the sign of $\mu$ may change them. The trace on R with $P$ inserted is not used. A matrix $a\ne0$ rescales the field by the congruence $T^{-1/2}$ and changes both velocities and the normalisation of the mass.

## 2. What is assumed, and the operators compared

**CORE (hypotheses).** They are taken from [PR112](mass-flow.md): (A) is PR112.6, (B) is PR112.8 with the fixed-temperature corollary PR112.8a, (C) is PR112.9 and (D) is PR112.10. PR112 gives more than is assumed below. Its $b_n(p)$ is one number independent of $n$, $\sigma$, $u$ and $X$, and its error in (B) is $C_Xn^{-\theta}e^{C_Xu}$. Its $G_\sigma$, defined in its (20) by the principal logarithm of each ratio $\det(D-\chi_{r_0}Z)/\det D$, equals the product over pairs used here. Fix $k\ge2$. Let $E_k$ be the real vector space of all Hermitian even words of zero trace on $k$ cells. No behaviour under complex conjugation is assumed, so a tilt is allowed. Let $\mathcal E\subseteq E_k$ be a linear subspace containing $w_1$, and $B_r=\{p\in\mathcal E:\|p\|<r\}$. The cases of interest are $\mathcal E=E_k$ and $\mathcal E=\operatorname{span}(\gamma_0\gamma_1\gamma_2\gamma_3,w_1)$. Sizes are even with $n\ge2k$. Constants depend on $k,\mathcal E$ and on displayed arguments, **never on $p$ or $n$**.

- **(A)** On $B_\rho$ there are real analytic $c_*,a,b,\alpha$ with $c_*(0)=0$, $a(0)=b(0)=0$, $|c_*(p)|\le C\|p\|$, $\alpha$ without zeros, and $c_*(p+xw_1)=c_*(p)+x$ whenever both points lie in $B_\rho$. Put $Z^\#(p)=(a(p),b(p),|\alpha(p)|c_*(p))$. This gives the same $G_\sigma$ as $\alpha(p)c_*(p)$, since only $m^2$ enters.
- **(B)** There is $\theta\in(0,1)$, and for $X\ge1$ there are $N_X,C_X\ge1,\kappa_X>0$, such that for $p\in B_\rho$, $n\ge N_X$, $n|c_*(p)|\le X$, $u\in4\mathbb N$ with $u\log u\le\kappa_X\log n$ and $\sigma\in\Sigma$ the trace $F_\sigma(un;h_0+p)$ is positive and
$$
\big|\log F_\sigma(un;h_0+p)-4un^2b_n(p)-\log G_\sigma(Z^\#(p);n,u)\big|\le C_Xn^{-\theta}e^{C_Xu\log u},                    \tag{B}
$$
with one real $b_n(p)$ for the three traces and all these $u$.
- **(C)** There are $Y,N,C$ such that for $p\in B_\rho$, $n\ge N$ and $y=n|c_*(p)|\ge Y$ the left side of (B), with some real $b_n(p)$, is at most $Cy^{-2}$ for $(-,A)$ at $u=4$ and $(+,A)$ at $u=4,8$.
- **(D)** There are $N,K_0\ge1,C$ such that for $p\in B_\rho$ with $c_*(p)=0$, $n\ge N$, $K_0/n\le u\le4$ and $\varepsilon=\pm1$, $\ \log F_{\varepsilon,A}(un;h_0+p)\le4un^2b_n(p)+\log G_{\varepsilon,A}(Z^\#(p);n,u)+C/u$, with $b_n(p)$ the number of (B) at $X=1$.

Of analyticity only continuity is used. By (A), shrink $\rho$ so that $|Z^\#(p)|<z_1$ on $B_\rho$ and $h_0+xw_1\in\mathcal B$ whenever $xw_1\in B_\rho$.

**Notation.** $h^\#(p)=h^\#(Z^\#(p))$ does not depend on $n$. Quantities of $D^\#_n=D_n(h^\#(p))$ carry $\#$: the bottom $e^\#_n$ of $S_n(h^\#)$ on $\mathrm{NS}_+$, the slope $v^\#$, and $\ell^\#_n$ of PR108.1. By (1)
$$
x^\#_n:=n\mu(h^\#(p))=\nu(p)\,n\,c_*(p),\quad \nu=\frac{|\alpha|}{\sqrt{\det(\frac12-a)}}>0,\quad y_n^\#=|x_n^\#|/v^\#,\quad \nu_-\le\nu/v^\#\le\nu_+ ,                      \tag{3}
$$
with fixed $0<\nu_-\le1\le\nu_+$ after shrinking $\rho$ once more. With the number $b_n(p)$ of the clause in use, put
$$
M_n(p)=n\big(S_n(h_0+p)+4n[b_n(p)+f(Z^\#(p))]-e^\#_n\big),\qquad m_+=\min M_n|_{\mathrm{NS}_+},\qquad D_n(h_0+p)=M_n-m_+ .
$$
Compare three **blocks**: $\mathrm{NS}_+$, $\mathrm{NS}_-$ and all of R. Write $\operatorname{tr}_\alpha$ for the trace on the block $\alpha$.

**Output PR113.2.** Absolute constants $C,c>0$, $P\ge1$.

1. *Reference.* For $h\in\mathcal B$ and even $n\ge4$, all increments except $|x_n|$ on R are at least $\max(2.8,\,c(|p'|+y_n))$, with at most two of each offset $p'$. Let $\Pi_\varepsilon(u)$ be the product of $1+e^{-u\omega}$ over them. Then $1\le\Pi_\varepsilon(u)\le1+Ce^{-2.8u-cy_n}$ for $u\ge1$ and $\log\Pi_\varepsilon(u)\le C/u$ for $0<u\le4$. Moreover $\operatorname{Tr}_{\rm NS}e^{-uD_n}=\Pi_-(u)$, $\operatorname{Tr}_{\rm R}e^{-uD_n}=e^{-u\ell_n}(1+e^{-u|x_n|})\Pi_+(u)$, and both are at most $P$ at $u=4$.
2. *Comparison, conditional on (A), (B).* For $p,n,u$ as in (B), enlarging $C_X$ in terms of $C_0$, the selected traces of $e^{-uM_n}$ and of $e^{-uD_n^\#}$ are positive, and their logarithms differ by at most $\mathrm{err}\le C_Xn^{-\theta}e^{C_Xu\log u}$. If $\mathrm{err}\le1$ and $u=4j$, then $|\operatorname{tr}_\alpha e^{-uM_n}-\operatorname{tr}_\alpha e^{-uD^\#_n}|\le2P^j\,\mathrm{err}$ on each block.
3. *Paths, conditional on (A).* There is $\rho_1\le\rho$ such that every $p\in B_{\rho_1}$ is joined to $0$ inside $B_\rho$ by a path on which first $c_*$ is constant, up to the point $c_*(p)w_1$, and then $|c_*|$ decreases to $0$.

**⟨1⟩1.** Item 1 holds.

**Proof.** By PR108.1 item 2 an increment is at least $0.9\sqrt{4\pi^2p'^2+y_n^2}$ with $|p'|\ge\frac12$, or at least $0.9n\ge3.6$, where $|p'|\le n/2$ and $y_n\le Cn$. For $u\ge1$ use $u\omega\ge2.8(u-\frac12)+\frac12\omega$, sum, and exponentiate. For $u\le4$ use $\log(1+x)\le x$ and $\sum_{p'}2e^{-cu|p'|}\le C/u$. The traces are PR108.1 item 3, and $\ell_n\ge-Cn^{-2}$ by PR108 (4).

**⟨1⟩2.** Item 2 holds.

**Proof.** $\operatorname{Tr}_\varepsilon(U_\eta e^{-uM_n})=F_\sigma(un;h_0+p)e^{-4un^2(b_n+f)+une^\#_n}$ and $\operatorname{Tr}_\varepsilon(U_\eta e^{-uD^\#_n})=F_\sigma(un;h^\#)e^{une^\#_n}$, both positive. Add (B) and (2), where $un^{-2}\le n^{-\theta}e^{u\log u}$. A selected trace of $e^{-uD_n^\#}$ is at most $\operatorname{Tr}_\varepsilon e^{-4jD^\#_n}\le(\operatorname{Tr}_\varepsilon e^{-4D^\#_n})^j\le P^j$. Use $|e^x-1|\le2|x|$ for $|x|\le1$, and $\operatorname{tr}_{\mathrm{NS}_\pm}X=\frac12(\operatorname{Tr}_-X\pm\operatorname{Tr}_-PX)$.

**⟨1⟩3.** Item 3 holds.

**Proof.** Let $x=c_*(p)$ and $p'=p-xw_1$, so $c_*(p')=0$. Take $\gamma_s=sp'-c_*(sp')w_1+xw_1$, $1\ge s\ge0$, then $s'xw_1$, $1\ge s'\ge0$. All norms, including those of the intermediate points $sp',sp'-c_*(sp')w_1$, are at most $C\|p\|$ by $|c_*(p)|\le C\|p\|$ and $\|w_1\|=2$. The translation rule gives $c_*(\gamma_s)=x$ and $c_*(s'xw_1)=s'x$.

**⟨1⟩QED.** Steps 1–3. The path stays in $\mathcal E$.

## 3. The tuned gap, at fixed temperatures

**Output PR113.3 (conditional on (A), and on (B) for $X=1$ at three fixed temperatures, as in PR112.8a).** For $0<g<\pi/4$ there are $\rho(g)>0$ and $C_g$ such that for every $p\in B_{\rho(g)}$ with $c_*(p)=0$ and **every** even $n\ge2k$, $D_n(h_0+p)$ has a simple zero in $\mathrm{NS}_+$, all its other joint eigenvalues are at least $g$, and the bottoms of $\mathrm{NS}_-,\mathrm R_+,\mathrm R_-$ are at most $C_g$. The gap uses $u=s,2s$ with one $s=s(g)$. The third temperature $3s$ serves only to bound both R bottoms.

Below $s\in4\mathbb N$, $c_*(p)=0$ and hence $x^\#_n=0$. Let $\epsilon_n(s)$ be the supremum over $p\in B_\rho$ with $c_*(p)=0$, over the blocks and over $u=s,2s,3s$ of $|\operatorname{tr}_\alpha e^{-uM_n}-\operatorname{tr}_\alpha e^{-uD^\#_n}|$.

**⟨1⟩1.** At fixed $s$, $\epsilon_n(s)\le C_sn^{-\theta}$ for $n\ge N(s)$. Here $N(s)$ does not depend on $p$.

**Proof.** PR113.2 item 2 with $X=1$, for $n$ so large that $3s\log3s\le\kappa_1\log n$ and $\mathrm{err}\le1$.

**⟨1⟩2.** There are absolute $s_*,C_2$ such that for $s\ge s_*$ and $\epsilon_n(s)\le\frac1{24}$ the bottom of $\mathrm{NS}_+$ is simple, and every other joint level $\lambda$ of $D_n(h_0+p)$ satisfies $e^{-s\lambda}\le C_2(e^{-s\min(2.8,\ell^\#_n)}+\epsilon_n(s))$.

> **⟨2⟩1.** The ratio $r=\operatorname{tr}_{\mathrm{NS}_+}e^{-2sM_n}/(\operatorname{tr}_{\mathrm{NS}_+}e^{-sM_n})^2$ is at least $1-\tau_1$ with $\tau_1=2Ce^{-2.8s}+3\epsilon_n\le\frac14$.
>
> **Proof.** The reference traces on $\mathrm{NS}_+$ are at least $1$ at $2s$ and at most $1+Ce^{-2.8s}$ at $s$.
>
> **⟨2⟩2.** The largest Gibbs weight on $\mathrm{NS}_+$ at $s$ is simple and at least $1-\tau_1$.
>
> **Proof.** [PR111.2 step ⟨1⟩1](ising-quartic.md#2-four-traces-at-two-temperatures-bound-the-gap) gives the bound $\frac12(1+\sqrt{2r-1})\ge r$.
>
> **⟨2⟩QED.** **Sector coverage** is used here: $\mathrm{NS}_\pm$ and $\mathrm R_\pm$ together are the two full seam spaces, so every nonunit joint level lies in $\mathrm{NS}_+$, $\mathrm{NS}_-$ or the R block. Each Gibbs weight in $\mathrm R_\pm$ is bounded by the trace of the whole block. Inside $\mathrm{NS}_+$, $e^{-s\lambda}\le\tau_1/(1-\tau_1)$. In another block $\alpha$, $e^{-s\lambda}\le\operatorname{tr}_\alpha e^{-sM_n}/[(1-\tau_1)\operatorname{tr}_{\mathrm{NS}_+}e^{-sM_n}]\le2(\operatorname{tr}_\alpha e^{-sD^\#_n}+\epsilon_n)$, where PR113.2 item 1 bounds the reference by $Ce^{-2.8s}$ on $\mathrm{NS}_-$ and by $3e^{-s\ell^\#_n}$ on R. The whole of R is one block, so its trace with parity is not needed.

Steps 1–2 use only upper bounds on the three block traces at $s$ and a lower bound on the $\mathrm{NS}_+$ trace at $2s$. This is the form of the PR111.4 implication whose abstract version has been checked formally by the sibling project.

**⟨1⟩3.** The gap claim holds for $n\ge N(g)$ and $\|p\|<\rho'(g)$.

**Proof.** Let $\eta=\frac14(\frac\pi4-g)$. As $v^\#(p)\to1$ when $p\to0$, choose $\rho'(g)$ with $v^\#\pi/4\ge\pi/4-\eta$. PR108 (4) gives $\pi/4-2\eta\le\ell_n^\#\le1$ for large $n$. Fix $s=s(g)\ge s_*$ with $\log(2C_2)\le\eta s$. Then take $N(g)$ so that $\epsilon_n(s)\le e^{-8s}$ for $n\ge N(g)$. Step 2 gives $\lambda\ge\frac\pi4-3\eta=g+\eta$.

**⟨1⟩4.** For these $p,n$ the bottom of $\mathrm{NS}_-$ and the lower R bottom are at most $C_g$, and $|m_+|\le C$.

**Proof.** Two temperatures give $e^{-s\min M_n|_\alpha}\ge\operatorname{tr}_\alpha e^{-2sM_n}/\operatorname{tr}_\alpha e^{-sM_n}$. The reference bottoms are at most $1.1\pi$ on $\mathrm{NS}_-$ and $1$ on R, so the numerators are at least $\frac12e^{-7s}$. The same bound with numerator at least $\frac12$ on $\mathrm{NS}_+$, and $e^{-sm_+}\le\operatorname{tr}_{\mathrm{NS}_+}e^{-sM_n}\le C$, bound $m_+$.

**⟨1⟩5.** After enlarging $s_*$, for $\|p\|<\rho_1$ with $c_*(p)=0$ and $n\ge N(g)$ exactly two levels of $M_n$ on R are below $1.2$, the others are at least $2$, and the two low ones have opposite parity.

> **⟨2⟩1.** Let $q_i$ be the Gibbs weights on R at $s$. Then $\sum_iq_i(q_i-\frac12)^2\le\tau$ with $\tau=Ce^{-2.8s}\le2^{-10}$.
>
> **Proof.** The sum is $\sum q_i^3-\sum q_i^2+\frac14$. The reference traces at $js$, $j=1,2,3$, are $2e^{-js\ell^\#_n}(1+O(e^{-2.8js}))$, at least $2e^{-3s}$. So $\sum q_i^2=\frac12+O(e^{-2.8s})$ and $\sum q_i^3=\frac14+O(e^{-2.8s})$, using $\epsilon_n\le e^{-8s}$.
>
> **⟨2⟩2.** Exactly two $q_i$ exceed $\frac38$, and the others sum to at most $8\tau$.
>
> **Proof.** On $[\frac18,\frac38]$ and $[\frac58,1]$, $q(q-\frac12)^2\ge2^{-9}>\tau$. So each $q_i$ is below $\frac18$ or in $(\frac38,\frac58)$. The small ones satisfy $q_i(q_i-\frac12)^2\ge\frac9{64}q_i$. The large ones therefore sum to at least $1-8\tau$. One is too few and three are too many.
>
> **⟨2⟩3.** The energy bounds hold.
>
> **Proof.** The trace at $s$ lies between $1.9e^{-s}$ and $3e^{0.01s}$ for large $n$. A large weight gives $e^{-s\lambda}\ge\frac12e^{-s}$, so $\lambda\le1.2$. A small one gives $e^{-s\lambda}\le24Ce^{-2.79s}$.
>
> **⟨2⟩QED.** Use the path of PR113.2 item 3, on which $c_*=0$. Steps 1–3 hold on it. So the spectral projection onto the two lowest levels of $S_n(h_0+p)$ on R is separated by a gap from the rest, hence continuous, and $\operatorname{tr}P$ on it is constant. Continuity of $b_n(p)$ is not needed. At $p=0$ the R bottoms of the two parities are equal by PR108.1 item 3, so they are the two levels and $\operatorname{tr}P=0$.

**⟨1⟩QED.**

**Proof.** Steps 3–5 cover $n\ge N(g)$ and $\|p\|<\min(\rho'(g),\rho_1)$. Step 5 puts one level of $M_n$ below $1.2$ in each $\mathrm R_s$, so both R bottoms of $D_n$ are at most $1.2-m_+\le C$. Only finitely many even $n$ with $2k\le n<N(g)$ remain. There $\|D_n(h_0+p)-D_n(h_0)\|\le2n^2\|p\|$, and at $p=0$ the claim holds with gap above $\pi/4$ by [PR111.6 step ⟨1⟩4](ising-trace.md#8-the-uniform-gap). Choose $\rho(g)$ with $2N(g)^2\rho(g)\le\frac\pi4-g$.

**On the line $h_0+\lambda\gamma_0\gamma_1\gamma_2\gamma_3$.** Take $\mathcal E=\operatorname{span}(\gamma_0\gamma_1\gamma_2\gamma_3,w_1)$ and $c(\lambda)=c_*(\lambda\gamma_0\gamma_1\gamma_2\gamma_3)$. Then $h_0+\lambda\gamma_0\gamma_1\gamma_2\gamma_3-c(\lambda)w_1$ has joint gap at least $g$ on every even $n\ge4$ for small $|\lambda|$, conditional on (A) and (B) in this plane only.

## 4. Heat at short times

**Output PR113.4 (conditional on (A), (D), and (B) for $X=1$).** There is $C$ depending only on $k,\mathcal E$ such that for $p\in B_{\rho(1/2)}$ with $c_*(p)=0$, every even $n\ge2k$ and $0<u\le1$, $\log\operatorname{Tr}_{K_n}e^{-uD_n(h_0+p)}\le C/u$. With PR113.3 this is input 1 of [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input), and all four punctures have bounded bottoms.

**⟨1⟩1.** The bound holds for $K_0/n\le u\le1$ and $n\ge N_0$, with $N_0$ depending only on $k,\mathcal E$.

**Proof.** Since $D_n=M_n-m_+$, (D) and then (2) give
$$
\log\operatorname{Tr}_\varepsilon e^{-uD_n}\le um_++\frac Cu+C_0u^{-3}n^{-2}+\log\operatorname{Tr}_\varepsilon e^{-uD^\#_n}.
$$
The number $m_+$ is that of (B), so $m_+\le C$ by step ⟨1⟩4 of PR113.3 at $g=\frac12$. As $un\ge K_0\ge1$, $u^{-3}n^{-2}\le1/u$. The last term is at most $C/u$ by PR113.2 item 1.

**⟨1⟩2.** The bound holds for $u<K_0/n$ and for $n<N_0$.

**Proof.** $D_n\ge0$ by PR113.3 at $g=\frac12$ and $\dim K_n=2^{2n+1}$, so the logarithm is at most $3n$. This is at most $3K_0/u$, or at most $3N_0/u$.

**⟨1⟩QED.** Steps 1–2 for both seams, with $\log2$ for their sum.

## 5. From power sums to clusters of levels

**Inputs.** Positive matrices $T,T_0$ on one finite-dimensional space, $P\ge1$ with $\operatorname{tr}T_0\le P$, an integer $K\ge1$ and $\delta=\max_{1\le j\le K}|\operatorname{tr}T^j-\operatorname{tr}T_0^j|\le1$. Let $f(z)=\det(1-zT)$ and $f_0(z)=\det(1-zT_0)$. Their zeros in increasing order, with multiplicity, are $z_1\le z_2\le\cdots$ and $z^0_1\le z^0_2\le\cdots$, the inverses of the nonzero eigenvalues. Let $R\ge2$ and $N=\lceil2PR\rceil$. For $0<\sigma\le\frac1{8N}$, a **$\sigma$-cluster** is a class of indices of zeros of $f_0$ joined by chains of steps at most $2\sigma$. Put $c_\sigma=e^{-2PR}(\sigma/2R)^N$.

**Output PR113.5.**
$$
\sup_{|z|\le R}|f-f_0|\le\eta:=e^{PR}\Big(e^{2\delta R^K\log(K+1)}-1\Big)+\frac{2[(P+1)R]^{K+1}}{(K+1)!}\,e^{(P+1)R}.                             \tag{4}
$$
Let $\eta\le\frac12c_\sigma$, and let $\mathcal C$ be a $\sigma$-cluster with $m$ members, one of them having $z^0_i\le R/2$. Then $m\le N$ and the following hold.

1. *Symmetric functions, no loss.* For $\varphi$ holomorphic near the closed $\sigma$-neighbourhood $\overline U$ of $\{z_i^0\}_{i\in\mathcal C}$,
$$
\Big|\sum_{i\in\mathcal C}\varphi(z_i)-\sum_{i\in\mathcal C}\varphi(z^0_i)\Big|\le\frac{2m\sigma}{c_\sigma}\,\sup_{\overline U}|\varphi'|\;\eta .            \tag{5}
$$
2. *Single zeros, loss $1/m$.* $|z_i-z_i^0|\le2mR(2\eta/c_\sigma)^{1/m}$ for $i\in\mathcal C$, if $2\eta\le c_\sigma(\sigma/R)^m$.
3. *Nothing else.* Every $z_i$ whose index lies in no such cluster exceeds $R/2-\sigma$.

The loss in item 2 cannot be removed. For $T_0=\operatorname{diag}(x,x)$ and $T=\operatorname{diag}(x+\epsilon,x-\epsilon)$ every fixed power sum changes by $O(\epsilon^2)$ and each eigenvalue by $\epsilon$.

**⟨1⟩1.** Inequality (4) holds.

> **⟨2⟩1.** The coefficients of $f,f_0$ at $z^j$ have moduli at most $(P+1)^j/j!$.
>
> **Proof.** They are elementary symmetric functions of nonnegative eigenvalues, at most $(\operatorname{tr}T)^j/j!$, and $\operatorname{tr}T\le P+1$. Sum over $j>K$ with $\sum_{j>K}x^j/j!\le x^{K+1}e^x/(K+1)!$ to get the last term of (4).
>
> **⟨2⟩2.** The differences of the coefficients of orders $j\le K$, weighted by $R^j$, sum to at most the first term of (4).
>
> **Proof.** As formal series $f=f_0\exp\big(-\sum_jz^j(\operatorname{tr}T^j-\operatorname{tr}T_0^j)/j\big)$. Through order $K$ only $j\le K$ enter. The series $f-f_0$ is majorised there by $e^{Pz}\big(\exp(\sum_{j\le K}\delta z^j/j)-1\big)$. At $z=R$ use $\sum_{j\le K}R^j/j\le2R^K\log(K+1)$.
>
> **⟨2⟩QED.** Add.

**⟨1⟩2.** $\mathcal C$ has $m\le N$ members, all below $R-\sigma$.

**Proof.** At most $2PR\le N$ zeros of $f_0$ are below $2R$, as their inverses sum to at most $P$. Consecutive members of $\mathcal C$ differ by at most $2\sigma\le\frac1{4N}$. A member above $R-\sigma$ would need more than $\frac78\cdot4N>N$ members between $R/2$ and $R$, since $R\ge2$.

**⟨1⟩3.** Let $|z|\le R$. If $z$ has distance at least $\sigma$ from all $z^0_i$, then $|f_0(z)|\ge c_\sigma$. If $z$ lies in the $\sigma$-neighbourhood of $\mathcal C$, at distance at least $s\le\sigma$ from the $z^0_i$ with $i\in\mathcal C$, then $|f_0(z)|\ge c_\sigma(s/R)^m$.

**Proof.** The factors $|1-z/z_i^0|$ with $z^0_i\ge2R$ multiply to at least $e^{-2RP}$, by $|1-x|\ge e^{-2|x|}$ for $|x|\le\frac12$. Every other factor is $|z^0_i-z|/z^0_i\ge\operatorname{dist}/2R$, and there are at most $N$ of them. In the second case a zero outside $\mathcal C$ has distance more than $2\sigma$ from $\mathcal C$, hence more than $\sigma$ from $z$, and the members of $\mathcal C$ are below $R$ by step 2.

**⟨1⟩4.** Let $U=U_{\mathcal C}$ be the open $\sigma$-neighbourhood of $\{z^0_i\}_{i\in\mathcal C}$. No zero of $f$ lies on $\partial U$, and each component of $U$ contains as many zeros of $f$ as of $f_0$, with multiplicity. So $f$ has exactly $m$ zeros in $U$. Neighbourhoods of distinct clusters have disjoint closures and are ordered along the real axis.

**Proof.** By step 2, $\overline U\subset\{|z|<R\}$. A point of $\partial U$ has distance at least $\sigma$ from each $z^0_i$ with $i\in\mathcal C$. Every other zero of $f_0$ is more than $2\sigma$ from all members of $\mathcal C$, hence more than $\sigma$ from $\overline U$. So $|f_0|\ge c_\sigma>\eta\ge|f-f_0|$ on $\partial U$ by step 3, and $f\ne0$ there. Each component $V$ of $U$ is the union of the open discs about a run of consecutive members, each disc overlapping the next. Every vertical line meets $V$ in an interval centred on the axis, so $\partial V$ is a Jordan curve. Two consecutive members at distance exactly $2\sigma$ give tangent discs in different components. Their point of contact lies on both boundaries, where the bound above holds. Rouché's theorem on each $\partial V$ gives the counts. The zeros of $f_0$ in $U$ are exactly the $m$ members of $\mathcal C$. Members of distinct clusters are more than $2\sigma$ apart, which gives the last sentence.

**⟨1⟩5.** Items 1–3 hold.

> **⟨2⟩1.** Call a cluster **qualifying** if it has a member at most $R/2$. The zeros of $f$ in the union of the qualifying neighbourhoods are the $z_i$ with $i$ in a qualifying cluster, and $z_i\in U_{\mathcal C}$ exactly when $i\in\mathcal C$. Every other $z_i$ exceeds $R/2-\sigma$.
>
> **Proof.** If $\eta=0$ then $f=f_0$ on $|z|\le R$ and the claim is clear, so let $\eta>0$. All zeros of $f$ and $f_0$ are positive. A chain of steps at most $2\sigma$ from $z^0_i$ to $z^0_k$ passes within $2\sigma$ of each $z^0_j$ between them, so clusters are runs of consecutive indices. If a cluster qualifies, so does every cluster below it. The qualifying clusters $\mathcal C_1<\cdots<\mathcal C_r$ therefore cover the indices $1,\dots,M$ with $M=\sum_j|\mathcal C_j|$. Let $b=\sigma+\max_{i\in\mathcal C_r}z^0_i$, or $b=0$ if $r=0$, and $b'=\max(b,R/2-\sigma)$, so $b'<R$ by step 2 for $\mathcal C_r$. Let $0<z\le b'$ lie in no $U_{\mathcal C_j}$. It has distance at least $\sigma$ from the members of qualifying clusters. Every other zero of $f_0$ exceeds $R/2$ and $b+\sigma$, so it is more than $\sigma$ from $z$. By step 3, $|f_0(z)|\ge c_\sigma>|f(z)-f_0(z)|$, so $f(z)\ne0$. Hence the zeros of $f$ in $(0,b']$ are those in the $U_{\mathcal C_j}$, which number $M$ by step 4 applied to each qualifying cluster. They are $z_1,\dots,z_M$, and $z_i>b'$ for $i>M$. Step 4 orders the $U_{\mathcal C_j}$ along the axis, so cumulative counts place $z_i$ in $U_{\mathcal C_j}$ exactly when $i\in\mathcal C_j$.
>
> **⟨2⟩2.** Item 1 holds.
>
> **Proof.** By ⟨2⟩1 the zeros of $f$ in $U$ are the $z_i$ with $i\in\mathcal C$. On $\partial U$, $|f/f_0-1|\le\eta/c_\sigma\le\frac12$, so the principal $\log(f/f_0)$ is single valued there and of size at most $2\eta/c_\sigma$. On each component $V$ the argument principle and integration by parts along the closed curve $\partial V$ give
> $$
> \sum_{z_i\in V}\varphi(z_i)-\sum_{z^0_i\in V}\varphi(z^0_i)=\frac1{2\pi i}\oint_{\partial V}\varphi\,\Big(\log\frac f{f_0}\Big)'dz=-\frac1{2\pi i}\oint_{\partial V}\varphi'\log\frac f{f_0}\,dz .
> $$
> The boundaries have total length at most $2\pi m\sigma$. Sum over the components.
>
> **⟨2⟩3.** Item 2 holds.
>
> **Proof.** If $\eta=0$ then $z_i=z^0_i$ by ⟨2⟩1. Otherwise take $s=R(2\eta/c_\sigma)^{1/m}\le\sigma$, and let $U_s\subseteq U$ be the open $s$-neighbourhood of $\{z^0_i\}_{i\in\mathcal C}$. On $\partial U_s$, step 3 gives $|f_0|\ge c_\sigma(s/R)^m=2\eta>|f-f_0|$, by its first case if $s=\sigma$. As in step 4, Rouché's theorem applies to each component of $U_s$, tangent discs included, and the components are ordered along the axis. So the $m$ zeros $z_i$, $i\in\mathcal C$, of $f$ in $U$ all lie in $U_s$, and cumulative counts put $z_i$ and $z^0_i$ in the same component. A component with $r\le m$ centres has diameter at most $2rs\le2ms$.
>
> **⟨2⟩QED.** Item 3 is the last claim of ⟨2⟩1.

**⟨1⟩QED.** Steps 1–5. The example has $(x+\epsilon)^j+(x-\epsilon)^j-2x^j=O_j(\epsilon^2)$.

## 6. Levels of the interacting chain

**Output PR113.6 (conditional on (A), (B)).** For $X\ge1$ there is $\kappa=\kappa(X)\in(0,1)$, and for $E\ge4$ there are $\sigma_E,N_E$, depending only on $E$, and $N(X,E),C(X,E)$ such that the following hold for **all** $p\in B_\rho$ and even $n\ge N(X,E)$ with $n|c_*(p)|\le X$. Apply PR113.5 on each block to $T=e^{-4M_n}$, $T_0=e^{-4D^\#_n}$ and $R=2e^{4(E+1)}$.

1. $\sup_{|z|\le R}|\det(1-zT)-\det(1-zT_0)|\le n^{-\kappa/2}$.
2. For each $\sigma_E$-cluster of the numbers $e^{4\lambda}$, $\lambda$ a level of $D_n^\#$ in the block, that contains a level at most $E+1$, the sums of the levels and of their squares over the cluster agree for $D_n(h_0+p)$ and $D^\#_n$ up to $C(X,E)n^{-\kappa/2}$. With $m\le N_E$ members, single levels in order agree up to $C(X,E)n^{-\kappa/2m}$. All other levels of $D_n(h_0+p)$ in the block exceed $E-\frac12$.
3. *Ramond splitting.* Let $x_0=\frac3{20\nu_+}$, $\theta_1=\kappa(1)/4$ and $p\in B_{\rho_1}$, $n\ge N_1$, $n|c_*(p)|\le x_0$. Then each $\mathrm R_s$ has exactly one level $b_s$ below $3$, all other R levels exceed $3.5$, and with $\Delta_n=b_--b_+$
$$
|\Delta_n^2-(x^\#_n)^2|\le Cn^{-2\theta_1},\qquad|\Delta_n-x_n^\#|\le Cn^{-\theta_1},\qquad x^\#_n=\nu(p)\,n\,c_*(p).                          \tag{6}
$$

The second bound in (6) determines the sign of $\Delta_n$ only where $|x^\#_n|$ exceeds the error. Exact agreement of signs is false in general. For $\lambda\gamma_0\gamma_1\gamma_2\gamma_3$ the coefficient that equalises the two bottoms at size $n$ differs from its limit by a nonzero multiple of $\lambda n^{-4}$ at first order, as the [scoping of the next decisive question](../../PLAN.md#the-next-decisive-question) records. That note writes the splitting as $b_+-b_-$, the reverse of the convention $\Delta_n=b_--b_+$ in (6).

**⟨1⟩1.** Item 1 holds with $\kappa=\min(\kappa_X/8,\,\theta/(4C_1))$ for some $C_1=C_1(X)\ge1$, and $K$ the largest integer with $K\log(K+1)\le\kappa\log n$. Thus $K$ is asymptotic to $\kappa\log n/\log\log n$.

> **⟨2⟩1.** For $j\le K$ and large $n$ the power sums satisfy $|\operatorname{tr}T^j-\operatorname{tr}T_0^j|\le C_1n^{-\theta}e^{C_1j\log(j+1)}\le C_1n^{-3\theta/4}$.
>
> **Proof.** Here $u=4j$, and $4j\le(j+1)^2$ gives $u\log u\le8j\log(j+1)\le\kappa_X\log n$. So (B) applies, with $\mathrm{err}\le C_Xn^{-\theta}e^{8C_Xj\log(j+1)}\le1$ for large $n$. Use PR113.2 item 2 and absorb $2P^j$ in $C_1$.
>
> **⟨2⟩2.** The first term of (4) is at most $n^{-\theta/2}$ for large $n$.
>
> **Proof.** $K\log R\le\kappa\log n\,\log R/\log(K+1)=o(\log n)$, so $R^K\log(K+1)=n^{o(1)}$. The $o(1)$ depends only on $R$ and $\kappa$.
>
> **⟨2⟩3.** The second term of (4) is at most $n^{-\kappa+o(1)}$.
>
> **Proof.** By $(K+1)!\ge((K+1)/e)^{K+1}$ it is at most $2e^{x}\exp\big(-(K+1)\log(K+1)+(K+1)\log(ex)\big)$, $x=(P+1)R$. By maximality of $K$, $(K+1)\log(K+1)\ge(K+1)\log(K+2)-1\ge\kappa\log n-1$. The last term in the exponent is $o(\log n)$.
>
> **⟨2⟩QED.** $\kappa\le\theta/4$. The threshold on $n$ depends on $X,E$ and not on $p$.

**⟨1⟩2.** Item 2 holds.

**Proof.** Here $P$ is the absolute constant of PR113.2, so $N_E=\lceil2PR\rceil$, $\sigma_E=\frac1{8N_E}$ and $c_{\sigma_E}$ depend only on $E$. For large $n$ the numbers $e^{4\lambda}$ are at least $\frac34$, as $\ell^\#_n\ge-Cn^{-2}$. Apply PR113.5 with $\varphi(z)=\frac14\log z$ and its square, holomorphic with bounded derivative on $\operatorname{Re}z\ge\frac12$. This gives the comparison for $M_n$. On $\mathrm{NS}_+$ the number $1$ is a cluster of one member, since the next level of $D^\#_n$ is at least $5.6$. So $|m_+|\le Cn^{-\kappa/2}$, and subtracting $m_+$ costs no power.

**⟨1⟩3.** For $n|c_*(p)|\le x_0$ and $n\ge N_1$ exactly two levels of $D_n(h_0+p)$ on R are below $3$ and all others exceed $3.5$. They satisfy the first bound in (6) up to sign, $|\Delta_n|$ being their distance.

**Proof.** By (3) $y^\#_n\le\frac3{20}$, so by PR108 (2), (4) the reference levels on R are $\ell^\#_n\in[-0.01,0.8]$, $\ell_n^\#+|x_n^\#|$ with $|x_n^\#|\le0.16$, and others at least $5.6$. Use item 2 with $X=1$, $E=4$. The clusters that meet the low pair contain no other level. So the sums $\Sigma_1,\Sigma_2$ of the pair and of its squares agree up to $Cn^{-\kappa(1)/2}$, and the squared distance is $2\Sigma_2-\Sigma_1^2$.

**⟨1⟩4.** The two levels have opposite parity.

**Proof.** Step 3 holds along the path of PR113.2 item 3, where $n|c_*|$ never increases. The projection onto the two lowest R levels of $S_n(h_0+p)$ is isolated by a gap, hence continuous there, and commutes with $P$. So $\operatorname{tr}P$ on it is constant. It vanishes at $p=0$ as in PR113.3 step ⟨1⟩5.

**⟨1⟩5.** The second bound in (6) holds.

**Proof.** By step 3, $\big||\Delta_n|-|x_n^\#|\big|^2\le|\Delta_n^2-(x^\#_n)^2|\le C'^2n^{-2\theta_1}$. Let $x=c_*(p)$. If $0.98\,\nu_-n|x|\le C'n^{-\theta_1}$, both numbers are $O(n^{-\theta_1})$. Otherwise $|x_n^\#|>C'n^{-\theta_1}$ on the whole first leg of the path, where $c_*=x$. There $\Delta_n\ne0$ is continuous, so its sign is the one at $h_0+xw_1$. This density is quadratic with $\mu=2x$ by PR108 (1), and PR108.2 gives the sign of $x$.

**⟨1⟩QED.** Steps 1–5.

**Coincident levels.** The reference has three sources of clusters. The R pair at small $n|c_*|$ has $m\le2$, hence the passage from $2\theta_1$ to $\theta_1$ in (6). The two lowest $\mathrm{NS}_-$ levels differ by about $2\pi|t^\#|$, with $m=2$ when the tilt is small. At large $X$ many levels lie within $O(1/X)$ of each other, and only $m\le N_E$ is used. In each case symmetric functions of the cluster keep the full power $n^{-\kappa/2}$.

**Why growing $u$ gives a power.** Reading one level from one cold trace, at $u\sim\log n/\log\log n$, suppresses the others only by $n^{-c/\log\log n}$. The audit of this programme is right that this gives a subpower rate. PR113.5 does not read levels from one trace. It uses all $K$ temperatures, and the part of the determinant it does not see is $O_{P,R}(x^{K+1}/(K+1)!)$ with $x=(P+1)R$, as in (4), which is $n^{-\kappa+o(1)}$. Under (B) as stated the usable range is $u\log u\le8\kappa\log n$, not $u\sim\log n$. For this factorial-tail method on that window, growth $e^{Cu\log u}$ of the error in (B) is the borderline for a power. PR112.8 gives the smaller growth $e^{C_Xu}$ up to $u=\kappa_X\log n$, which allows larger $K$. The rate here does not use it. The power depends on $X$.

**If CORE gives less.** Suppose (B) holds only with an error tending to zero for each fixed $u\in4\mathbb N$ and each $X$, uniformly in $p$. Then PR113.3 is unchanged. In (4) let $n\to\infty$ at fixed $K$ and then $K\to\infty$. The determinants differ by some $\omega_{X,E}(n)\to0$, uniformly in $p$. Then PR113.6 holds with $\omega_{X,E}(n)$ in place of $n^{-\kappa/2}$ in item 1 and for the cluster sums of item 2, with $C(X,E)\,\omega_{X,E}(n)^{1/m}$ for single levels, and with $\omega_{1,4}(n)$ and $\omega_{1,4}(n)^{1/2}$ in place of $n^{-2\theta_1}$ and $n^{-\theta_1}$ in (6). Step ⟨1⟩6 of PR113.8 uses (6) at both sizes of a step, with $n_{l-1}\ge n_l/3$. So in (7) the term $n_l^{-\theta_1}$ becomes $\sup_{j\ge n_l/3}\omega_{1,4}(j)^{1/2}$, or $\bar\omega(n_l)^{1/2}$ for the nonincreasing modulus $\bar\omega(n)=\sup_{j\ge n/3}\omega_{1,4}(j)$, which also serves in (6). The rest of PR113.8 holds with $n_0(g)$ so large that $\sup_{j\ge n_0}\omega_{X,E}(j)$ is small for the $X,E$ of its step ⟨1⟩3.

## 7. Off the tuned surface the gap closes

**Output PR113.7 (conditional on (A), (C)).** There are $Y_1\ge1$, $N$ and $C_3$ such that for $p\in B_\rho$, even $n\ge N$ and $y=n|c_*(p)|\ge Y_1$, the lowest level of $D_n(h_0+p)$ on R is at most $C_3y^{-2}$.

**⟨1⟩1.** With the number $b_n(p)$ of (C) in $M_n$, $\operatorname{Tr}_{\rm R}e^{-uM_n}=1+O(y^{-2})$ for $u=4,8$ and $\operatorname{Tr}_{\rm NS}e^{-4M_n}=1+O(y^{-2})$.

**Proof.** (C) and (2) bound the logarithms of the ratios to the reference traces by $C(y^{-2}+n^{-2})\le Cy^{-2}$, as $y\le Cn$. By (3) $y_n^\#\ge\nu_-y$. By PR108 (4) $|\ell_n^\#|\le Ce^{-cy}+Cn^{-2}$, and $|x_n^\#|\ge cy$. Use PR113.2 item 1.

**⟨1⟩QED.**

**Proof.** The lowest R level $\lambda$ of $M_n$ obeys $e^{-4\lambda}\ge\operatorname{Tr}_{\rm R}e^{-8M_n}/\operatorname{Tr}_{\rm R}e^{-4M_n}\ge1-Cy^{-2}$. Also $e^{-4m_+}\le\operatorname{Tr}_{\rm NS}e^{-4M_n}\le1+Cy^{-2}$. The level of $D_n$ is $\lambda-m_+$. The trace with $P$ inserted is not used.

## 8. Small defect implies near

Put $|X|_3=\|X(1+|D_m|)^{-3}\|$ for $X:K_m\to K_n$, as in [PR108 §3](refinement-complex.md#3-the-two-sided-defect).

**Inputs.** Choose in this order. First $k,\mathcal E$, which fix $\rho$, all constants of §2, $\theta_1$, $C_*$ and the working radius $\rho_*\le\min(\rho_1,\rho(\frac12))$, small enough that $p-c_*(p)w_1\in B_{\rho(1/2)}$ for $p\in B_{\rho_*}$. Then $g\in(0,1]$, which fixes $n_0(g),\delta_0(g)$. Then any $p\in B_{\rho_*}$, $h=h_0+p$, any $L\ge2$ and any even sizes $n_0\le n_1<\cdots<n_L$ with $2\le n_l/n_{l-1}\le3$. Suppose $D_{n_1}(h)$ has a simple unit zero and all its other joint eigenvalues are at least $g$. Let $V_l:K_{n_{l-1}}\to K_{n_l}$, $2\le l\le L$, be **arbitrary** isometries preserving each puncture, with $E_l=D_{n_l}(h)V_l-V_lD_{n_{l-1}}(h)$ and $|E_l|_3\le\delta_0$.

**Output PR113.8 (conditional on (A), (B), (C)).**
$$
n_l\,|c_*(p)|\le C_*\big(|E_l|_3+n_l^{-\theta_1}\big)\qquad(2\le l\le L),                                                            \tag{7}
$$
with $C_*,\theta_1$ independent of $g$, $L$, $p$ and the maps. One step suffices. No gap is assumed at later sizes. One can take $\delta_0(g)=c\,g^2$ with $c$ depending only on $k,\mathcal E$. Consequences:

1. **One repaired density.** $h^*=h-c_*(p)w_1$ satisfies $\|h^*-h\|\le2C_*(|E_L|_3+n_L^{-\theta_1})/n_L$. It is the same at every size and in every puncture. It has joint gap at least $\frac12$ and bounded bottoms at every even $n\ge2k$ by PR113.3, and the heat bound by PR113.4 if (D) holds.
2. **Infinite towers.** If the hypotheses hold for all $L$, then $c_*(p)=0$. No decay of the defects is assumed.
3. **Characterisation.** For $p\in B_{\rho_*}$ the joint gap of $D_n(h_0+p)$ is bounded below by a positive number uniformly in large even $n$ if and only if $c_*(p)=0$.
4. **Without (C).** If the base gap is replaced by $n_1|c_*(p)|\le X$, then (7) holds conditional on (A) and (B) alone, with $n_0,\delta_0$ depending on $X$ instead of $g$.

Let $m\to n$ be one step with $V,E$ and $\delta=|E|_3$. Put $c_1=\frac{\nu_-}{20\nu_+}$, so that $y^\#_n\le3c_1$ implies $n|c_*(p)|\le x_0$.

**⟨1⟩1.** If $D_m\xi=e\xi$ with $\xi$ a unit vector in one puncture, $D_n$ has an eigenvalue in the same puncture within $\delta(1+|e|)^3$ of $e$.

**Proof.** PR108.3 step ⟨1⟩1. It uses only that the $D$ are self-adjoint and preserve punctures.

**⟨1⟩2.** $y^\#_{n_1}\le Y'$ with $Y'=C\,g^{-1/2}\ge1$.

**Proof.** The lowest R level is a joint eigenvalue other than the unit zero. If $n_1|c_*|\ge Y_1$ then $g\le C_3(n_1|c_*|)^{-2}$ by PR113.7. Use $y^\#\le\nu_+n|c_*|$. For consequence 4 put $Y'=\max(1,\nu_+X)$ instead. The remaining steps use $g$ only through $Y'$.

**⟨1⟩3.** For suitable $n_0(g),\delta_0(g)$ no step has $c_1\le y_m^\#\le Y'$.

> **⟨2⟩1.** Let $o,o^\#$ be the bottoms on $\mathrm{NS}_-$ for $h$ and $h^\#(p)$. If $c_1\le y_m^\#\le Y'$ and $m\ge C(1+Y')^2$, then $o^\#_n-o^\#_m\ge c'/(1+Y')$ and $0<o_m^\#,o_n^\#\le C(1+Y')$.
>
> **Proof.** PR108.3 step ⟨1⟩3, substep ⟨2⟩2, for the quadratic density $h^\#(p)\in\mathcal B$, with $c_1$ for its $c$ and $Y'$ for its $Y$. Its proof uses only $Y\ge1$, the lower bound on $m$ and PR108.1. It compares one offset at both sizes, so the tilt cancels.
>
> **⟨2⟩2.** $|o_n-o^\#_n|+|o_m-o^\#_m|\le C_gm^{-\theta_g}$ for $m\ge N_g$, with some $\theta_g,C_g,N_g$ depending on $g$ only.
>
> **Proof.** PR113.6 item 2 with $X=\max(1,3Y'/\nu_-)$, $E=4+C(1+Y')$ and $\theta_g=\kappa(X)/(2N_E)$. Here $m|c_*|\le n|c_*|\le X$ by (3).
>
> **⟨2⟩QED.** Step 1 gives $o_n-o_m\le\delta_0(1+|o_m|)^3\le C\delta_0(1+Y')^3$. With ⟨2⟩1–2, $c'/(1+Y')\le C\delta_0(1+Y')^3+C_gn_0^{-\theta_g}$. This is false for $\delta_0=c''(1+Y')^{-4}$ with $c''$ small, and $n_0$ large in terms of $g$.

**⟨1⟩4.** $y^\#_{n_{l-1}}<c_1$ and $y_{n_l}^\#\le3c_1$ for $2\le l\le L$.

**Proof.** As $p$ is fixed, $y^\#_n$ is proportional to $n$. Induct with steps 2–3 as in PR108.3 step ⟨1⟩4.

**⟨1⟩5.** At every step and for $s=\pm1$, $|b_s(n)-b_s(m)|\le8\delta$.

**Proof.** By step 4 and PR113.6 item 3, for $n_0\ge N_1$, $b_s(m)\in[-0.02,0.98]$ and $b_s(n)$ is the only level below $3$ in $\mathrm R_s$ at size $n$. Step 1 gives a level in $\mathrm R_s$ within $1.98^3\delta\le8\delta$ of $b_s(m)$. For $\delta_0\le\frac14$ it is below $3$, so it is $b_s(n)$.

**⟨1⟩6.** (7) holds.

**Proof.** Subtract step 5 for the two signs and use (6) at both sizes:
$$
\nu(p)(n-m)|c_*(p)|=|x_n^\#-x_m^\#|\le|\Delta_n-\Delta_m|+Cm^{-\theta_1}\le16\delta+Cm^{-\theta_1}.
$$
Now $n\le2(n-m)$, $m\ge n/3$ and $\nu\ge0.98\nu_-$. The constants of (6) are those of $X=1$, $E=4$. So the large window of step 3, which depends on $g$, enters only through $n_0,\delta_0$.

**⟨1⟩QED.**

**Proof.** Steps 1–6 prove (7) and consequence 4. For consequence 1, $\|w_1\|=2$, and $c_*(p-c_*(p)w_1)=0$ by (A). Use PR113.3 at $g=\frac12$. For consequence 2 let $n_l\to\infty$ in (7), whose right side stays bounded. For consequence 3, $c_*(p)=0$ gives gap $\frac12$ by PR113.3. If $c_*(p)\ne0$, then $n|c_*(p)|\to\infty$ and PR113.7 gives an R level at most $C_3(n|c_*(p)|)^{-2}$.

## 9. Dependence of the size thresholds

Each is uniform over all $p$ in the stated ball. None is a statement about large $n$ at fixed $p$.

| Threshold | Depends on | Used in |
|---|---|---|
| $n\ge4$, $un\ge1$ | nothing | (2) |
| $N(s)$, $N(g)$ | $k,\mathcal E$ and $s$ or $g$ | PR113.3 |
| $N_0$ | $k,\mathcal E$ | PR113.4 |
| $N(X,E)$ | $k,\mathcal E,X,E$ | PR113.6 |
| $N_1=N(1,4)$ after finitely many enlargements | $k,\mathcal E$ | (6) |
| $N$ of PR113.7 | $k,\mathcal E$ | entry from a base gap |
| $n_0(g)$ | $k,\mathcal E,g$. No rate is claimed | PR113.8 |

## 10. Scope and open questions

**Conditional.** (A)–(D) are hypotheses. Without (D) only the heat bound is lost. Without (C) the entry from a base gap, the characterisation and PR113.7 are lost, and consequence 4 of PR113.8 remains. With (A) and (B) in the plane of $\gamma_0\gamma_1\gamma_2\gamma_3$ and $w_1$ alone, PR113.3, PR113.6 and consequence 4 hold in that plane.

**Ranges and hypotheses.** The tuned gap of PR113.3 holds at every even $n\ge2k$, the sizes below $N(g)$ by comparison with the free chain. The defect bound (7) assumes $p\in B_{\rho_*}$, a first ring of $n_1\ge n_0(g)$ cells with joint gap $g$, size ratios in $[2,3]$, and isometries that preserve each puncture and are otherwise arbitrary. The gap is supplied only at $n_1$, so (7) at step $l$ needs $|E_{l'}|_3\le\delta_0(g)$ for every $2\le l'\le l$. Consequence 2 and any other statement about a tower need this at every step. The repaired density has the fixed gap $\frac12$ on the radius $\rho_*$ of §8. A gap $g<\pi/4$ needs the repaired point in the possibly smaller ball of radius $\rho(g)$.

**Not claimed.**

- The base gap $g$ itself need not survive the repair. The output is the fixed value $\frac12$. For $h=vh_0$ a base gap $g$ with $v\pi/4<g<2vn_1\tan(\pi/8n_1)$ holds at $n_1$ and fails in the limit.
- The error $n^{-\theta_1}$ in (7) is additive. At $\delta=0$ (7) does not give $c_*=0$ from finitely many steps. Neither $\theta_1$ nor any radius is computed.
- The bound concerns the density. The supplied maps are not shown to be near any others, and no tower of maps for $h^*$ is built. Inputs (I), (II) and (III) of PR1 are not addressed.

**A tower at $c_*(p)=0$.** One would like isometries with $|E|_3\to0$ as in PR108.5, by matching levels in order. This is left out. The selected traces give the levels on the whole of R. Above the two bottoms they do not assign parities, so a matching inside $\mathrm R_+$ and $\mathrm R_-$ needs the fourth trace. At high energy it also needs lower bounds on the number of levels, which (D) does not give.

**Open.**

- An additive estimate for the trace on R with parity inserted near $c_*=0$, where its quadratic reference vanishes.
- Whether the splitting $\Delta_n$ is differentiable in $c_*$ with error $n^{-\theta}$. That would replace $\theta_1$ by $2\theta_1$ in (7).

**Diagnostic.** At one jet with $a,b$ not diagonal, $|Z|\approx0.06$, and $n=16,\ldots,128$, $u=4,8$, the left side of (2) differs between the three traces by at most $0.08\,un^{-2}$, both at $m=0$ and at fixed $nm$. This tests no uniform constant.

## References

- [PR108](refinement-complex.md) for the quadratic ring, its two bottoms and the defect argument. [PR111.1–PR111.4](ising-quartic.md) for the trace criterion. [PR111.5–PR111.6](ising-trace.md) for the cutoffs and the free gap. [PR1](principle.md) for the target.
- CORE is [PR112](mass-flow.md). Its clauses enter here only as the hypotheses (A)–(D) of §2. No external theorem is used beyond Poisson summation, the product formulas for $\cosh$ and $\sinh$, Rouché's theorem and the argument principle.
