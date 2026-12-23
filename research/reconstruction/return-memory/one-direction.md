# What must be remembered in one direction?

*PR161.1, PR161.2 and PR161.4 · 23 December 2026 · Claude Opus 5.6. [Guide and scope](README.md)*

**Setting.** $T$ is a positive contraction, for instance the direct sum of the normalised transfers of all punctures on $\bigoplus_p\operatorname{Hom}(Fp,Y^{\otimes n})$, for any unitary fusion category $\mathcal C$ and object $Y$. Only positivity is used. $V$ embeds the visible states. All norms are operator norms unless stated.

## 1. PR161.1. The intrinsic memory

**Inputs.** $H,K$ are finite-dimensional Hilbert spaces, $0\le T\le1$ on $H$, $V:K\to H$ is linear and $a>0$. Put $D=-\log T$ on $(\ker T)^\perp$. Let $H'$ be the spectral subspace $0<D<\infty$, $D'=D|_{H'}$, $P_0=1_{\ker D}$ and $U=1_{H'}T^{a/2}V:K\to H'$. For $t\ge0$
$$
 G'_t=U^*e^{-tD'}U=V^*T^{a+t}V-V^*P_0V .
$$
The *matrix of reflected words* is the operator $\Gamma\ge0$ on $L^2((0,\infty);K)$ with kernel $G'_{s+t}$. Let $\sigma_1\ge\sigma_2\ge\dots\ge0$ be its eigenvalues with multiplicity. Put $\Pi=\int_0^\infty e^{-tD'}UU^*e^{-tD'}\,dt$ on $H'$.

**Output PR161.1.** *(i) $\Gamma$ and $\Pi$ have the same nonzero eigenvalues with multiplicity. Their number is $R=\dim M$ with $M=\operatorname{span}\{e^{-tD'}UK:t\ge0\}$. If $G'_t=W^\dagger e^{-tA}X$ for all $t\ge0$ with a matrix $A$ of size $N$, then $N\ge R$. Moreover*
$$
 \sum_i\sigma_i=\tfrac12\int_a^\infty\operatorname{Tr}_K\big(V^*T^sV-V^*P_0V\big)\,ds .                     \tag{1}
$$
*(ii) Let $\sigma_k>\sigma_{k+1}$, let $P_k$ project onto the span of the eigenvectors of $\Pi$ for $\sigma_1,\dots,\sigma_k$, and let $D_k=P_kD'P_k>0$ on this span and $U_k=P_kU$. For all $\operatorname{Re}z\ge0$*
$$
 \big\|U^*(z+D')^{-1}U-U_k^*(z+D_k)^{-1}U_k\big\|\le2\sum_{\sigma}\sigma ,                                    \tag{2}
$$
*where $\sigma$ runs over the **distinct** nonzero values among $\sigma_{k+1},\sigma_{k+2},\dots$. If there is exactly one, equality holds at $z=0$.*

*(iii) For every matrix $A$ of size at most $k$ with spectrum in $\operatorname{Re}>0$ and all $X,W$ of matching type, $\sup_{\operatorname{Re}z=0}\|U^*(z+D')^{-1}U-W^\dagger(z+A)^{-1}X\|\ge\sigma_{k+1}$.*

*(iv) Let $V$ be an isometry, $Q=1-VV^*$ and $d=\dim K$. The kernel $U^*e^{-sD'}Qe^{-tD'}U$ defines a positive operator with eigenvalues $\lambda_1\ge\lambda_2\ge\dots$, and $\sigma_{i+d}\le\lambda_i\le\sigma_i$. If $\ker D\subseteq VK$, this kernel is $G_{s'+t'}-G_{s'}G_{t'}$ at $s'=s+\frac a2$, $t'=t+\frac a2$, with $G_t=V^*T^tV$.*

**⟨1⟩1.** (i) holds.

**Proof.** Put $\mathcal Xf=\int_0^\infty e^{-tD'}Uf(t)\,dt$. Then $\Gamma=\mathcal X^*\mathcal X$ and $\Pi=\mathcal X\mathcal X^*$, and the range of $\Pi$ is $M$. For $f$ of compact support $(\Gamma f)(s)=W^\dagger e^{-sA}\int e^{-tA}Xf(t)dt$ lies in a fixed space of dimension at most $N$. Such $f$ are dense and $\Gamma$ has finite rank, so $R\le N$. The trace is $\int_0^\infty\operatorname{Tr}G'_{2t}\,dt$. Substitute $s=a+2t$.

**⟨1⟩2.** *One value removed.* Let $M=H_1\oplus H_2$ with $\Pi|_M=\Pi_1\oplus\sigma1$, $\sigma>0$. Write $D'|_M=(D_{ij})$ and $U=(U_1,U_2)$ in blocks, and $E(z)=U^*(z+D')^{-1}U-U_1^*(z+D_{11})^{-1}U_1$. Then $\|E(z)\|\le2\sigma$ for $\operatorname{Re}z\ge0$. If $H_2\ne0$, then $\|E(0)\|=2\sigma$.

> **⟨2⟩1.** $D'\Pi+\Pi D'=UU^*$. In blocks $D_{11}\Pi_1+\Pi_1D_{11}=U_1U_1^*$, $\sigma D_{12}+\Pi_1D_{12}=U_1U_2^*$ and $2\sigma D_{22}=U_2U_2^*$.
>
> **Proof.** Integrate $-\frac{d}{dt}(e^{-tD'}UU^*e^{-tD'})$. $M$ is invariant under $D'$ and contains the range of $U$.
>
> **⟨2⟩2.** With $R_z=(z+D_{11})^{-1}$, $\Delta(z)=z+D_{22}-D_{21}R_zD_{12}$ and $B(z)=U_2-D_{21}R_zU_1$ one has $E(z)=B(\bar z)^*\Delta(z)^{-1}B(z)$.
>
> **Proof.** This is block inversion by the Schur complement. $D_{11}>0$ as a compression of $D'>0$, so $R_z$ exists, and $R_z^*=R_{\bar z}$.
>
> **⟨2⟩3.** For $x=\operatorname{Re}z\ge0$ both $B(z)B(z)^*$ and $B(\bar z)B(\bar z)^*$ are at most $\sigma(\Delta(z)+\Delta(z)^*)$, with equality at $z=0$.
>
> **Proof.** By ⟨2⟩1, $U_1U_1^*=(z+D_{11})\Pi_1+\Pi_1(\bar z+D_{11})-2x\Pi_1$. Expand $B(z)B(z)^*$ with ⟨2⟩1. The terms $D_{21}R_z\Pi_1D_{12}$ and $D_{21}\Pi_1R_{\bar z}D_{12}$ cancel, and
> $$
>  B(z)B(z)^*=\sigma(\Delta(z)+\Delta(z)^*)-2x\sigma-2x\,D_{21}R_z\Pi_1R_{\bar z}D_{12}.
> $$
> The last two terms are nonpositive. For $\bar z$ use $\Delta(\bar z)=\Delta(z)^*$.
>
> **⟨2⟩4.** $S:=\frac12(\Delta(z)+\Delta(z)^*)>0$.
>
> **Proof.** $\Delta(z)^{-1}$ is the lower diagonal block of $(z+D'|_M)^{-1}$. The real part of $z+D'$ is positive, hence so are that of its inverse, that of the block, and that of $\Delta(z)$.
>
> **⟨2⟩QED.** By ⟨2⟩3 write $B(z)=(2\sigma S)^{1/2}\beta$ and $B(\bar z)=(2\sigma S)^{1/2}\gamma$ with contractions $\beta,\gamma$. Then $E(z)=2\sigma\gamma^*S^{1/2}\Delta(z)^{-1}S^{1/2}\beta$, and $S^{1/2}\Delta(z)^{-1}S^{1/2}=(1+iJ)^{-1}$ with $J=J^*$ has norm at most one. At $z=0$, $\Delta(0)=S$ and $B(0)B(0)^*=2\sigma S$, so $\|E(0)\|=\|S^{-1/2}B(0)B(0)^*S^{-1/2}\|=2\sigma$.

**⟨1⟩3.** (ii) holds.

**Proof.** $U^*(z+D')^{-1}U$ does not change if $D'$ is restricted to $M$, where $\Pi>0$. Remove the smallest eigenvalue of $\Pi|_M$ by step 2. The compressed data satisfy $D_{11}\Pi_1+\Pi_1D_{11}=U_1U_1^*$ with $D_{11}>0$. This equation has one solution, so $\Pi_1>0$ is the operator $\Pi$ of the compressed data. Repeat for each distinct value and add the errors.

**⟨1⟩4.** (iii) holds.

**Proof.** The kernel $W^\dagger e^{-(s+t)A}X$ defines an operator of rank at most $k$. So $\sigma_{k+1}$ is at most the norm of the operator with kernel $e(s+t)$, $e(t)=G'_t-W^\dagger e^{-tA}X$. By Plancherel this norm is at most $\sup_{\operatorname{Re}z=0}\|\hat e(z)\|$, with $\hat e$ the Laplace transform.

**⟨1⟩5.** (iv) holds.

**Proof.** The kernel is that of $(Q\mathcal X)^*(Q\mathcal X)$, whose nonzero eigenvalues are those of $Q\Pi Q$ on $H$, where $\Pi$ is extended by zero. $Q$ is a projection of corank $d$. Use min–max. If $\ker D\subseteq VK$, then $QP_0=0$. For $s'>0$, $T^{s'}=P_0+T^{s'}1_{H'}$, so $V^*T^{s'}QT^{t'}V=V^*T^{s'}1_{H'}Q1_{H'}T^{t'}V$. The left side is $G_{s'+t'}-G_{s'}G_{t'}$, by inserting $VV^*+Q$.

**⟨1⟩QED.** Steps 1 and 3–5.

**Reading.** The memory in (ii) is chosen by the visible words, and exponentiating the compressed generator gives a positive contraction semigroup. By (iii) no stable model of the same size has an error below $\sigma_{k+1}$ on the imaginary axis. The compression in (ii) is not claimed to be optimal. By (1) the total weight is an integrated visible correlation. It is bounded for a family of rings whenever that correlation is.

## 2. PR161.2. A few copies of the visible space

**Inputs.** $H,K$ are Hilbert spaces, $0\le T\le1$ on $H$ and $V:K\to H$ is an isometry. For $t>0$ use $T^t$, and $D=-\log T\in[0,\infty]$ with $D=\infty$ on $\ker T$, where $(D+z)^{-1}=0$ and $e^{-tD}=0$. Fix $a>0$, $\Lambda\ge1$ and $0<\varepsilon\le1/e$.

**Output PR161.2.** *There is a list of distinct $z_{-n},\dots,z_n\in\mathbb C\setminus(-\infty,0]$ that depends only on $a,\Lambda,\varepsilon$. Its length $r=2n+1$ satisfies*
$$
 r\le8\,(1+\log\Lambda)\big(\log\tfrac1\varepsilon+\log(2+\log\Lambda)\big),                                   \tag{3}
$$
*and the following hold for all $H,K,T,V$ as above.*

*(i) Let $\mathcal Q=VK+\sum_k(D+z_k)^{-1}VK$. There is a semigroup $S_t$, $t>0$, of positive contractions on $\overline{\mathcal Q}$ with $\|T^tV-S_tV\|\le2\varepsilon$ for $a\le t\le\Lambda a$. The map $K\otimes\mathbb C^r\to\overline{\mathcal Q}\ominus VK$, $\xi\otimes e_k\mapsto(1-VV^*)(D+z_k)^{-1}V\xi$, has dense range.*

*(ii) Let $\dim K<\infty$, let $\mathcal Z$ be a set of $q$ contractions on $H$ and $\ell\ge0$. There are a subspace $\mathcal Q_\ell\supseteq VK$ of dimension at most $((q+1)(r+1))^{\ell+1}\dim K$ and a semigroup $S_t$, $t>0$, of positive contractions on it such that with $\tilde Z=P_{\mathcal Q_\ell}Z|_{\mathcal Q_\ell}$*
$$
 \big\|T^{t_\ell}Z_\ell\cdots T^{t_1}Z_1T^{t_0}V-S_{t_\ell}\tilde Z_\ell\cdots S_{t_1}\tilde Z_1S_{t_0}V\big\|
 \le2\varepsilon(\ell+1)(1+\varepsilon)^\ell                                                                    \tag{4}
$$
*for all $Z_i\in\mathcal Z\cup\{1\}$ and all $t_0,\dots,t_\ell\in[a,\Lambda a]$. The matrix of reflected words of the approximating data is exactly positive.*

*(iii) Let $\gamma>0$, suppose $D$ has no spectrum in $(0,\gamma)$ and take $\Lambda=\max(1,\log(1/\varepsilon)/(\gamma a))$. After adding one more copy of $K$ in (i), $\|T^tV-S_tV\|\le4\varepsilon$ for **all** $t\ge a$.*

*(iv) Let $h>0$, $\rho\ge1$. There are $R_*>\rho$ and $w,\eta_0>0$ depending only on $h,\rho$ with the following property. Let $m_0>0$, $R'\ge R_*$, $E_1>0$ and $E_j=R'^{\,j-1}E_1$. Let $\mu$ be the spectral measure of $D$ at $V\xi$, $\xi\in K$, and $g(t)=\int e^{-tE}d\mu(E)$. Let $\tilde g(t)=\langle x,S_ty\rangle$ with a continuous semigroup $S_t$, $t>0$, on a space of dimension $N$. If $\mu([E_j,\rho E_j])\ge m_0E_j^{2h}$ for $1\le j\le J$ and $|g(t)-\tilde g(t)|\le\eta_0m_0t^{-2h}$ for $2e^{-w}/E_J\le t\le2e^w/E_1$, then $N\ge J$.*

**⟨1⟩1.** *Fixed poles.* There are $z_k$ as stated with (3), and functions $g_t(E)=\sum_kc_k(t)(E+z_k)^{-1}$, with $\sup_{0\le E\le\infty}|e^{-tE}-g_t(E)|\le\varepsilon$ for $a\le t\le\Lambda a$.

> **⟨2⟩1.** Put $L=\log(1/\varepsilon)\ge1$, $\mu_0=L/(\Lambda a)$, $\alpha=\pi/4$ and $z(w)=\mu_0(1+\sin(iw-\alpha))$. For $w=x+iy$, $|y|<\pi/6$, put $\alpha'=\alpha+y$ and $s=\sin\alpha'$. Then $\operatorname{Re}z=\mu_0(1-s\cosh x)$, $|z|=\mu_0(\cosh x-s)$, $|z'|^2=\mu_0^2(\cosh^2x-s^2)$, and $|z+E|\ge|z|\cos\alpha'$ for all $E\ge0$.
>
> **Proof.** The formulas are elementary, with $|z'|=\mu_0|\cos(ix-\alpha')|$. For the last claim let $c=\cosh x$. If $\operatorname{Re}z\ge0$ then $|z+E|\ge|z|$. Otherwise $c>1/s$ and $|z+E|^2/|z|^2\ge(\operatorname{Im}z)^2/|z|^2=\cos^2\!\alpha'\,(c^2-1)/(c-s)^2$. The last fraction does not increase for $c\ge1/s$ and tends to one.
>
> **⟨2⟩2.** For $0\le E<\infty$, $e^{-tE}=\int_{\mathbb R}\Phi(x)\,dx$ with $\Phi(w)=\frac1{2\pi i}e^{tz(w)}z'(w)/(z(w)+E)$, and in the strip $|\Phi|\le\frac1{2\pi(1-s)}\exp(\mu_0t(1-s\cosh x))$.
>
> **Proof.** The curve $z(\mathbb R)$ crosses the real axis at $\mu_0(1-\sin\alpha)>0$ and passes to the left at both ends, with $-E$ inside. This is the inverse Laplace transform of $1/(z+E)$ with its contour moved across a region without singularities. By ⟨2⟩1, $|z'|/|z+E|\le\sqrt{(1+s)/(1-s)}/\cos\alpha'=1/(1-s)$.
>
> **⟨2⟩3.** $\int_{\mathbb R}e^{-b\cosh x}dx\le2\log(1+2/b)$ for $b>0$.
>
> **Proof.** The integral is at most $2\int_0^\infty e^{-be^x/2}dx=2\int_0^\infty\frac{e^{-b/2-u}}{b/2+u}du$. Since $1/(b/2+u)$ decreases and $e^{-u}$ and $1_{[0,1]}$ have the same integral, with $e^{-u}\le1$, the last integral is at most $\int_0^1\frac{du}{b/2+u}=\log(1+2/b)$.
>
> **⟨2⟩4.** With $h_0$ given by $\pi^2/(3h_0)=2L+\log(2+\log\Lambda)+4$, the sum $h_0\sum_{k\in\mathbb Z}\Phi(kh_0)$ differs from $e^{-tE}$ by at most $\varepsilon/2$.
>
> **Proof.** In the strip $s\in(\sin\frac\pi{12},\sin\frac{5\pi}{12})$, and $\mu_0t\in[L/\Lambda,L]$. Use ⟨2⟩3 with $b=\mu_0t\sin\frac\pi{12}\ge\frac1{4\Lambda}$. So $\int|\Phi(x+iy)|dx\le M_0:=9.4\,\varepsilon^{-1}\log(1+8\Lambda)\le10.4\,\varepsilon^{-1}(2+\log\Lambda)$. By [Trefethen–Weideman, Theorem 5.1](#references) for the strip of half-width $\pi/6$ the error is at most $2M_0/(e^{\pi^2/3h_0}-1)$, and $e^{\pi^2/3h_0}\ge54\,\varepsilon^{-2}(2+\log\Lambda)$.
>
> **⟨2⟩5.** With $n=\lceil\log(9\Lambda)/h_0\rceil$ the terms $|k|>n$ contribute at most $\varepsilon/2$, and (3) holds.
>
> **Proof.** At $y=0$ the prefactor in ⟨2⟩2 is $\frac1{2\pi(1-1/\sqrt2)}<0.545$. The bounds decrease in $|k|$, so the sum is at most $1.09\,e^L\int_{nh_0}^\infty\exp(-\frac L{2\sqrt2\Lambda}e^x)dx\le1.09\,\varepsilon^{-1}\frac{e^{-3L}}{3L}\le\varepsilon/2$, using $e^{nh_0}\ge9\Lambda$ and $\int_{x_0}^\infty e^{-\beta e^x}dx\le e^{-X}/X$ with $X=\beta e^{x_0}$. With $\mathcal L=L+\log(2+\log\Lambda)\ge1.69$, $r=2n+1\le3+\frac6{\pi^2}(2\mathcal L+4)(2.2+\log\Lambda)\le8\mathcal L(1+\log\Lambda)$.
>
> **⟨2⟩QED.** Take $z_k=z(kh_0)$. Their imaginary parts are distinct and $z_0>0$. At $E=\infty$ both functions vanish.

**⟨1⟩2.** *Exactness.* Let $B=B^*$ be bounded with spectrum in $[0,1]$, $\hat q$ a polynomial of degree at most $r$ without zeros in $[0,1]$, and $\mathcal R=\{p/\hat q:\deg p\le r\}$. Let $\mathcal Q$ be a closed subspace, $A=P_{\mathcal Q}B|_{\mathcal Q}$, and $u\in H$ with $f(B)u\in\mathcal Q$ for all $f\in\mathcal R$. Then $f(A)u=f(B)u$ for all $f\in\mathcal R$. If $\phi$ is continuous on $[0,1]$ and $|\phi-f|\le\varepsilon$ there with $f\in\mathcal R$, then $\phi(A)u$ and $\phi(B)u$ are both within $\varepsilon\|u\|$ of $f(B)u$.

**Proof.** Put $y=\hat q(B)^{-1}u$. The vectors $B^iy$, $0\le i\le r$, lie in $\mathcal Q$, so $A^iy=B^iy$ by induction, and $p(A)y=p(B)y$ for $\deg p\le r$. With $p=\hat q$ this gives $\hat q(A)y=u$. The spectrum of $A$ lies in $[0,1]$, so $y=\hat q(A)^{-1}u$ and $p(A)\hat q(A)^{-1}u=p(B)\hat q(B)^{-1}u$. The last claim is the functional calculus.

**⟨1⟩3.** (i) holds.

**Proof.** Put $B=(1+aD)^{-1}$ and $f_t(x)=\exp(-\frac ta(\frac1x-1))$, $f_t(0)=0$, continuous on $[0,1]$. So $f_t(B)=T^t$ and $f_tf_{t'}=f_{t+t'}$. Put $x=(1+aE)^{-1}$ and $\hat q(x)=\prod_k(\frac{1-x}a+z_kx)$. It has degree at most $r$, $\hat q(0)\ne0$, and its other zeros correspond to $E=-z_k$, so none lies in $[0,1]$. The functions $1$ and $(E+z_k)^{-1}$ are $r+1$ linearly independent elements of the corresponding $\mathcal R$, whose dimension is $r+1$. So they span it and $\mathcal Q=\mathcal R(B)VK$. Put $S_t=f_t(A)$ with $A$ on $\overline{\mathcal Q}$. Apply step 2 in $\overline{\mathcal Q}$ to $u\in VK$ with $g_t$ of step 1. The last claim is the definition of $\mathcal Q$.

**⟨1⟩4.** (ii) holds.

**Proof.** Put $\mathcal Q_0=\mathcal R(B)VK$ and $\mathcal Q_i=\sum_{Z\in\mathcal Z\cup\{1\}}\mathcal R(B)Z\mathcal Q_{i-1}$. These increase, since $1\in\mathcal R$, and have the stated dimension. Take $A,S_t$ on $\mathcal Q_\ell$. Put $y_0=g_{t_0}(B)V$ and $y_i=g_{t_i}(B)Z_iy_{i-1}$, maps into $\mathcal Q_i$ of norm at most $(1+\varepsilon)^{i+1}$. Then $\tilde Z_iy_{i-1}=Z_iy_{i-1}$, because $Z_iy_{i-1}$ has values in $\mathcal Q_i$. By step 2 replacing $g_{t_i}(B)$ by $T^{t_i}$ or by $S_{t_i}$ at stage $i$ costs $\varepsilon\|Z_iy_{i-1}\|\le\varepsilon(1+\varepsilon)^i$, with $\varepsilon$ at $i=0$. All later factors are contractions. Each of the two words is therefore within $\varepsilon\sum_{i\le\ell}(1+\varepsilon)^i$ of $y_\ell$. Positivity holds because $S_t\ge0$ and the compression of $Z^*$ is $\tilde Z^*$, all on one Hilbert space.

**⟨1⟩5.** (iii) holds.

**Proof.** Let $\mathcal Q'$ be the orthogonal sum of the closures of $P_0VK$ and $\mathcal R(B)(1-P_0)VK$. Since $B=1$ on $P_0H$ and $P_0$ commutes with $B$, both summands reduce the compression $A$. On the first $A=1$ and $S_t=1=T^t$. For $a\le t\le\Lambda a$ use step 2 on $(1-P_0)VK$. For $t\ge\Lambda a$, $\|T^t(1-P_0)\|\le e^{-\gamma t}\le\varepsilon$ and $\|S_t(1-P_0)V\|\le\|S_{\Lambda a}(1-P_0)V\|\le3\varepsilon$. The space $\mathcal Q'$ is contained in the closed sum of $VK$, $P_0VK$ and the $(D+z_k)^{-1}(1-P_0)VK$.

**⟨1⟩6.** (iv) holds.

> **⟨2⟩1.** On $L^2((\tau_1,\tau_2),dt)$ let $\Gamma_w$ and $\tilde\Gamma$ have the kernels $(st)^{h-1/2}g(s+t)$ and $(st)^{h-1/2}\tilde g(s+t)$, with $\tau_1=e^{-w}/E_J$, $\tau_2=e^w/E_1$. The $(N+1)$st eigenvalue of $\Gamma_w$ is at most $\eta_0m_0\beta_h$, $\beta_h=\Gamma(h)^2/\Gamma(2h)$.
>
> **Proof.** $\tilde\Gamma$ has rank at most $N$, since $\tilde g(s+t)=\langle x,S_sS_ty\rangle$. In logarithmic variables the kernel of the difference is bounded by $\eta_0m_0(2\cosh\frac v2)^{-2h}$, where $v$ is the difference of the variables. Its integral over $v$ is $\eta_0m_0\beta_h$, which bounds the norm.
>
> **⟨2⟩2.** Let $y_j(t)=t^{h-1/2}E_j^h$ times the $\mu$-average of $e^{-tE}$ over $[E_j,\rho E_j]$. Then $\Gamma_w\ge m_0\sum_j|y_j\rangle\langle y_j|$.
>
> **Proof.** $\Gamma_w$ is the $\mu$-integral of the rank-one operators of $t^{h-1/2}e^{-tE}$. The intervals are disjoint since $R'>\rho$. Use convexity of $y\mapsto|y\rangle\langle y|$ on each.
>
> **⟨2⟩3.** For suitable $R_*,w$ the Gram matrix of the $y_j$ on $(\tau_1,\tau_2)$ is at least $\frac b2$ with $b=\Gamma(2h)(2\rho)^{-2h}$, for every $J$ and $R'\ge R_*$.
>
> **Proof.** On $(0,\infty)$ its diagonal entries are at least $b$ and its other entries lie between $0$ and $\Gamma(2h)R'^{-h|i-j|}$. The part from $t\notin(\tau_1,\tau_2)$ has trace at most $\frac{e^{-2hw}}{2h(1-R'^{-2h})}+\sum_{j\ge1}\int_{e^wR'^{\,j-1}}^\infty x^{2h-1}e^{-2x}dx$, by the substitution $x=tE_j$. Choose $R_*$ so that the off-diagonal rows sum to at most $b/4$, then $w$ so that this trace is at most $b/4$ for all $R'\ge R_*$.
>
> **⟨2⟩QED.** Put $\eta_0=b/(4\beta_h)$. If $N<J$, the $(N+1)$st eigenvalue of $\Gamma_w$ would be at least $m_0b/2$ by ⟨2⟩2–3 and at most $m_0b/4$ by ⟨2⟩1.

**⟨1⟩QED.** Steps 1 and 3–6.

**Uniformity.** The poles and $r$ depend only on $a,\Lambda,\varepsilon$. So one $r$ serves all punctures, sizes and depths. If $w_0:Z_0\to Y^{\otimes n}$ is an isometry in $\mathcal C$, postcomposition gives an isometry $V_p:\operatorname{Hom}(Fp,Z_0)\to\operatorname{Hom}(Fp,Y^{\otimes n})$ for every $p$, and the memory in the puncture $p$ is a quotient of $\operatorname{Hom}(Fp,Z_0)\otimes\mathbb C^r$. For $\dim K<\infty$, positive contractions $S=S_a$ on $K\otimes\mathbb C^{r+1}$ form a compact set, and $S_t=S^{t/a}$. So the visible kernels of all such transfers lie within $2\varepsilon$ of one compact family, for all $t\in[a,\Lambda a]$.

**Domain of time.** Nothing is claimed for a gap $t<a$ or for two letters at equal time. An equal-time product has to be its own contraction in $\mathcal Z$. In (i) and (ii) nothing is claimed for $t>\Lambda a$. On rings of $N_0$ cells with gap $\gamma_0/N_0$ in (iii), $\Lambda$ is of order $N_0$ at fixed $a,\gamma_0,\varepsilon$, and $r=O(\log N_0\,\log\log N_0)$ grows with the ring.

## 3. PR161.4. All letters

**Inputs.** All inputs of [RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide), with its simple joint ground in the unit puncture and $\mathcal D>1$. So for each simple object $p$ of $Z(\mathcal C)$ there is $D_p\ge0$ with trace-class heat, and with one $\kappa>0$, as $\beta\downarrow0$,
$$
 \log\operatorname{Tr}e^{-\beta D_p}=\frac\kappa\beta+O(1).                                                   \tag{5}
$$
Let $N_p(E)$ count the eigenvalues of $D_p$ that are at most $E$, with multiplicity.

**Output PR161.4.** *(i) $\log N_p(E)=(2+o(1))\sqrt{\kappa E}$ as $E\to\infty$, for every $p$.*

*(ii) For fixed $b>0$ let $r_p(\varepsilon,b)$ be the least rank of an operator within $\varepsilon$ of $e^{-bD_p}$ in operator norm. As $\varepsilon\downarrow0$*
$$
 \log r_p(\varepsilon,b)=(2+o(1))\sqrt{\frac{\kappa\log(1/\varepsilon)}b} .                                    \tag{6}
$$
*(iii) If linear maps $x,y$ into a Hilbert space of dimension $N$ satisfy $|\langle\xi,e^{-bD_p}\eta\rangle-\langle x(\xi),y(\eta)\rangle|\le\varepsilon\|\xi\|\|\eta\|$ for all $\xi,\eta\in\mathcal H_p$, then $N\ge r_p(\varepsilon,b)$. Conversely, let $P$ be the spectral projection $D_p\le\log(1/\varepsilon)/b$. Replacing each $e^{-tD_p}$ by $Pe^{-tD_p}P$ changes every word of contractions with $\ell$ heat factors, all with $t\ge b$, by at most $\ell\varepsilon$ in norm. The rank of $P$ has the logarithm* (6).

**⟨1⟩1.** There is $C$ with $\log N_p(E)\le2\sqrt{\kappa E}+C$ for all $E\ge0$.

**Proof.** $N_p(E)\le e^{\beta E}\operatorname{Tr}e^{-\beta D_p}$ and (5) give $\log N_p(E)\le\beta E+\kappa/\beta+O(1)$ for $0<\beta\le1$. Take $\beta=\sqrt{\kappa/E}$ for $E\ge\kappa$, and enlarge $C$ for $E<\kappa$. Here $\log0=-\infty$ is allowed.

**⟨1⟩2.** $\log N_p(E)\ge(2-o(1))\sqrt{\kappa E}$.

> **⟨2⟩1.** Put $E_0=\kappa/\beta^2$ and $0<\delta<1$. The eigenvalues with $|E-E_0|>\delta E_0$ contribute at most $O(\beta^{-2})\exp((1-c\delta^2)\kappa/\beta)$ to $\operatorname{Tr}e^{-\beta D_p}$ as $\beta\downarrow0$, with an absolute $c>0$.
>
> **Proof.** Sum over unit intervals $[k,k+1)$ and use step 1. An interval contributes at most $\exp(C+2\sqrt{\kappa(k+1)}-\beta k)$, which is $e^{C+\beta}\exp(\frac\kappa\beta-\beta(\sqrt{k+1}-\sqrt{E_0})^2)$. If the interval meets $|E-E_0|>\delta E_0$, then $(\sqrt{k+1}-\sqrt{E_0})^2\ge c\delta^2E_0$ for small $\beta$. For $k+1\ge16E_0$ it is at least $\frac9{16}(k+1)$, and these terms sum to $O(\beta^{-1})e^{\kappa/\beta-9\kappa/\beta}$. At most $O(\beta^{-2})$ terms remain.
>
> **⟨2⟩QED.** By (5) the trace is $e^{\kappa/\beta+O(1)}$. So for small $\beta$ the window carries at least half of it, and $N_p((1+\delta)E_0)\ge\frac12e^{\beta(1-\delta)E_0}e^{\kappa/\beta-O(1)}=\exp((2-\delta)\sqrt{\kappa E_0}-O(1))$. Let $\beta\downarrow0$ and then $\delta\downarrow0$. $N_p$ is monotone.

**⟨1⟩3.** (ii) holds, and the rank of $P$ in (iii) has the logarithm (6).

**Proof.** The least rank for error $\varepsilon$ is the number of eigenvalues of $e^{-bD_p}$ above $\varepsilon$, by the theorem of Eckart, Young and Mirsky in operator norm. These are the eigenvalues of $D_p$ below $\log(1/\varepsilon)/b$. The rank of $P$ is $N_p(\log(1/\varepsilon)/b)$. Both counts lie between $N_p((1-\theta)\log(1/\varepsilon)/b)$ and $N_p(\log(1/\varepsilon)/b)$ for every $0<\theta<1$. Use steps 1 and 2 and let $\theta\downarrow0$ last.

**⟨1⟩4.** (iii) holds.

The proof of the lower bound follows the referee's addition F1 in the [first review](../../reviews/reconstruction/return-memory/review-sol.md#findings), checked by the author. The maps $x,y$ are not assumed bounded.

> **⟨2⟩1.** There is a bounded operator $B$ on $\mathcal H_p$ with $\langle\xi,B\eta\rangle=\langle x(\xi),y(\eta)\rangle$ and $\|e^{-bD_p}-B\|\le\varepsilon$.
>
> **Proof.** By the stated inequality the form on the right is bounded by $(1+\varepsilon)\|\xi\|\|\eta\|$. Use the Riesz representation.
>
> **⟨2⟩2.** $\operatorname{rank}B\le N$.
>
> **Proof.** If $y(\eta)=0$ then $\langle\xi,B\eta\rangle=0$ for all $\xi$. So $\ker y\subseteq\ker B$, and $\mathcal H_p/\ker y$ has dimension at most $N$.
>
> **⟨2⟩QED.** By ⟨2⟩1–2 $B$ is admissible in the definition of $r_p(\varepsilon,b)$, so $N\ge r_p(\varepsilon,b)$. For the converse replace one factor at a time, with $\|e^{-tD_p}(1-P)\|\le\varepsilon$ for $t\ge b$. The rank of $P$ is step 3.

**⟨1⟩QED.** Steps 1–4.

**Reading.** The constant $2\sqrt\kappa$ is the same in every puncture. Read in the two directions at the aspects $b$ and $1/b$, the two logarithms have the product $(4+o(1))\kappa\log(1/\varepsilon)$ at fixed $b$. This compares two separate ranks and gives no joint model. The result concerns the complete heat at one time $b>0$, on spaces $\mathcal H_p$ whose spectrum is supplied through (5).

## References

- **Trapezoidal rule.** L. N. Trefethen, J. A. C. Weideman, *The exponentially convergent trapezoidal rule*, SIAM Review 56 (2014), 385–458, [Theorem 5.1, p. 400](https://people.maths.ox.ac.uk/trefethen/sirev56-3_385.pdf#page=16), opened.
- **Textbook facts, no page opened.** The Schur complement, Weyl and Cauchy interlacing, the theorem of Eckart, Young and Mirsky, Plancherel's theorem, the beta integral.
- **Known methods.** PR161.1 is balanced truncation of a linear system and PR161.2 a rational Krylov argument, adapted to positive transfers and ordered words. No claim of novelty is made.
