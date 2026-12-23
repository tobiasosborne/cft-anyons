# What is the scaling limit of the pair function of a stretch?

*PR179, scaling part (SF4) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and status](README.md) · [Plane](plane.md) · [Pressure and tori](torus.md)*

**Question.** The bounds of [SF2](plane.md#3-sf2-the-deficit-on-the-plane) hold at every scale with one constant. Do they force a limit under rescaling, and which one?

**Answer.** Yes. For one given pair function with (C) the rescaled function has a limit along all integers. Off the origin it is $\beta\cos4\varphi/r^4$ with one number $\beta\ge0$. $\beta$ may vanish. It is positive exactly when the deficits along a light ray and along an axis differ at second order.

**Mechanism.** On the four symmetry lines the second-order behaviour of the deficit exists by monotonicity. Between the lines compactness gives subsequential limits. The reflections put the spectrum of each limit into the light cone, which leaves the angular orders $0$ and $4$ only. Two numbers then fix the limit, and they are already known on the lines.

## 1. The statement

**Input.** $c:\mathbb Z^2\to\mathbb R$ obeys (C) of [SF1](plane.md#1-sf1-the-two-signs), and $D,\sigma,\sigma',c_1$ are those of [SF2](plane.md#3-sf2-the-deficit-on-the-plane). Regard $D$ as a function of $K=(\omega,\varkappa)$. It is even and has period $2\pi$ in $\omega$ and in $\varkappa$. Write $\varphi_K$ and $\varphi$ for the angles of $K$ and of $(t,x)=r(\cos\varphi,\sin\varphi)$, both measured from the first axis.

**Output SF4.** *(i) As $n\to\infty$ along all integers, locally uniformly in $K\in\mathbb R^2$,*
$$
 n^2D(K/n)\ \longrightarrow\ \frac{\sigma'+\sigma}2|K|^2-\frac{\sigma'-\sigma}2|K|^2\cos4\varphi_K .                      \tag{5}
$$
*(ii) $\sigma'\ge\sigma$, and for every $h\in C_c^\infty(\mathbb R^2\setminus0)$, along all integers,*
$$
 \frac1{n^2}\sum_{z\in\mathbb Z^2}n^4\,\check c(z)\,h(z/n)\ \longrightarrow\ \int h(t,x)\,\beta\,\frac{\cos4\varphi}{r^4}\,dt\,dx,\qquad \beta=\frac{12}\pi(\sigma'-\sigma)\in\big[0,\tfrac9\pi c_1\big] .                    \tag{6}
$$
*With $\zeta=t+ix$ the limit function is $\frac\beta2(\zeta^{-4}+\bar\zeta^{-4})$.*

*(iii) If $\sum_z|z|^2|\check c(z)|<\infty$, then $\beta=0$.*

**What is and is not a subsequence.** The convergence in (5) and (6) is along the full sequence $n\to\infty$ for the **given** function $c$. The plane functional behind $c$ is supplied. It may itself be a limit along a subsequence of sizes and may depend on it, and then so may $\sigma,\sigma',\beta$.

## 2. Proof

$C$ denotes constants that depend only on the test functions and exponents named.

**⟨1⟩1.** The functions $\mathfrak D_n(K)=n^2D(K/n)$ satisfy $0\le\mathfrak D_n\le3c_1|K|^2$. On each compact subset of $\mathbb R^2\setminus0$ they are Lipschitz for large $n$ with a constant independent of $n$. So every sequence of integers has a subsequence along which $\mathfrak D_n$ converges locally uniformly on $\mathbb R^2$ to a continuous function $\mathfrak D$ with $0\le\mathfrak D\le3c_1|K|^2$. The same bounds hold for $n^2D^\varepsilon(K/n)$, uniformly in $\varepsilon>0$.

> **⟨2⟩1.** For $k=(p,q)$, $0<|p|\le\frac\pi2$ and $|q|\le\frac\pi2$, $|\partial_pD^\varepsilon|\le3c_1|p|+\frac{24c_1}{|p|}\mathsf W(k)$. The same holds with $p,q$ exchanged.
>
> **Proof.** By SF2 ⟨1⟩6 ⟨2⟩1, $D^\varepsilon=\frac12\big(\hat v^\varepsilon(\Pi)-\hat v^\varepsilon(\Pi+k)\big)-\frac12\big(\hat v^\varepsilon(k)-\hat v^\varepsilon(0)\big)$. By SF2 ⟨1⟩5 ⟨2⟩1 the $p$ derivative of the first term is $\int\partial_ph_r(p)\,d\mu^\varepsilon_{\pi+q}(r)$. By Lemma S and SF2 ⟨1⟩4 its modulus is at most $3c_1|p|$. By SF2 ⟨1⟩2, Lemma S and (2) that of the second term is at most $\frac12\cdot\frac2{|p|}\big(\hat v^\varepsilon(k)-\hat v^\varepsilon(0)\big)\le\frac{24c_1}{|p|}\mathsf W(k)$.
>
> **⟨2⟩2.** At fixed $\varkappa$ and for $0<|\omega|\le\pi$, $|\partial_\omega D^\varepsilon|\le\frac2{|\omega|}D^\varepsilon\le\frac{6c_1}{|\omega|}|K|^2$. The same holds with $\omega,\varkappa$ exchanged.
>
> **Proof.** SF2 ⟨1⟩3, Lemma S and (2).
>
> **⟨2⟩QED.** The bound on $\mathfrak D_n$ is (2). Scale ⟨2⟩1 and ⟨2⟩2. With $P=np$ the derivative along $P$ is at most $3c_1|P|+6c_1|K|^2/|P|$, and along $\omega$ at most $6c_1|K|^2/|\omega|$. At each $K\ne0$ at most one of the four coordinates $\omega,\varkappa,\omega+\varkappa,\omega-\varkappa$ vanishes, and the directions belonging to any two others are independent. So $n^2D^\varepsilon(\cdot/n)$ is locally Lipschitz off $0$ uniformly in $n$ and $\varepsilon$, and $\varepsilon\downarrow0$ gives the claim for $D$. Use Arzelà–Ascoli off $0$, and the quadratic bound at $0$.

From here fix such a subsequence and its limit $\mathfrak D$. It is even and invariant under the quarter turn of $K$ and under $\varkappa\mapsto-\varkappa$, by (C1).

**⟨1⟩2.** $\mathfrak D(K)=\sigma|K|^2$ if $\varphi_K\in\frac\pi2\mathbb Z$, and $\mathfrak D(K)=\sigma'|K|^2$ if $\varphi_K\in\frac\pi4+\frac\pi2\mathbb Z$.

**Proof.** SF2(iii) and the symmetries. On $q=0$ one has $K=(p,p)$ and $|K|^2=2p^2$.

**⟨1⟩3.** For $h\in C_c^\infty(\mathbb R^2)$ put $\hat h(K)=\int h(z)e^{iK\cdot z}dz$ and $\langle f,h\rangle=-\int\mathfrak D(K)\hat h(K)\frac{dK}{(2\pi)^2}$. Then for $h\in C_c^\infty(\mathbb R^2\setminus0)$ the left side of (6) converges to $\langle f,h\rangle$ along the subsequence. The convergence is uniform for $h$ in a set with supports in one compact subset of $\mathbb R^2\setminus0$ and bounded derivatives of each order. The same holds for $\check c_{\varepsilon_n}$ in place of $\check c$, if $\varepsilon_n\downarrow0$ is chosen so that $n^2\sup|D^{\varepsilon_n}-D|\to0$.

**Proof.** The variables $K$ run over $[-\pi,\pi]^2$, $D$ has the period $\Pi$ and the measure is normalised. So (3) reads $\check c(z)=-\int_{[-\pi,\pi]^2}D(K)\cos(K\cdot z)\frac{dK}{(2\pi)^2}$ for $z\ne0$. Hence the left side of (6) is
$$
 -\int_{[-\pi n,\pi n]^2}\mathfrak D_n(K)H_n(K)\frac{dK}{(2\pi)^2},\qquad H_n(K)=\frac1{n^2}\sum_zh(z/n)\cos\frac{K\cdot z}n .
$$
Summation by parts and $n|e^{i\omega/n}-1|\ge\frac2\pi|\omega|$ for $|\omega|\le\pi n$ give $|H_n(K)|\le C_N(1+|K|)^{-N}$ on this domain for every $N$. $H_n\to\int h(z)\cos(K\cdot z)dz$ pointwise. Use ⟨1⟩1, dominated convergence and that $\mathfrak D$ is even. $C_N$ depends on finitely many derivatives and on the support, which gives uniformity by compactness of bounded sets in $C_c^\infty$. By SF2(ii) $\varepsilon_n$ exists, and $n^2D^{\varepsilon_n}(\cdot/n)$ has the same limit and the same bounds.

**⟨1⟩4.** On $\mathbb R^2\setminus0$, $f$ is a real smooth function, invariant under $\varphi\mapsto-\varphi$ and $\varphi\mapsto\varphi+\frac\pi2$, with $|f|\le364\,c_1r^{-4}$. There is a positive measure $\mu$ on $\{(E,\kappa):|\kappa|\le E\}$ with
$$
 f(t,x)=\int e^{-tE+i\kappa x}d\mu(E,\kappa),\qquad 0\le f(t,0)\le91\,c_1t^{-4}\qquad(t>0).                                   \tag{7}
$$

For $h\in C_c^\infty(\mathbb R^2)$ write $\tilde h(E,\kappa)=\int h(t,x)e^{-tE+i\kappa x}dt\,dx$.

> **⟨2⟩1.** There is a positive Radon measure $\mu$ on $[0,\infty)\times\mathbb R$ such that for $t>0$ and continuous $g\ge0$ with compact support
> $$
>  \int e^{-tE}g(\kappa)\,d\mu(E,\kappa)\le\frac{3c_1}{4\pi t}\int\Big(\frac{\pi^2}{t^2}+\kappa^2\Big)g(\kappa)\,d\kappa ,                             \tag{8}
> $$
> and $\langle f,h\rangle=\int\tilde h\,d\mu$ for $h\in C_c^\infty(\{t>0\})$, with absolute convergence.
>
> > **⟨3⟩1.** Let $\nu^{(n)}_\varkappa$ be the measure of SF2 ⟨1⟩1 for $c_{\varepsilon_n}$. Define $\mu_n$ on $(0,\infty]\times[-\pi n,\pi n]$ by the image of $\frac{n^3}{2\pi}\nu^{(n)}_{\kappa/n}(d\lambda)\,d\kappa$ under $E=-n\log\lambda$. For integers $j\ge2$ and $x$
> > $$
> >  n^4\,\check c_{\varepsilon_n}(j,x)=\int_{E<\infty}e^{-(j-1)E/n+i\kappa x/n}\,d\mu_n(E,\kappa).
> > $$
> >
> > **Proof.** The moments of $\nu^{(n)}_\varkappa$ are continuous in $\varkappa$, so $\nu^{(n)}_\varkappa$ depends weakly continuously on $\varkappa$ and the image is defined. Invert the Fourier series in SF2 ⟨1⟩1 and substitute $\varkappa=\kappa/n$. $\check c$ is even in $x$. For $j\ge2$ the point $\lambda=0$ does not contribute.
> >
> > **⟨3⟩2.** For $n\ge\frac1t$ and $g$ as above, (8) holds for $\mu_n$ restricted to $E<\infty$.
> >
> > **Proof.** Put $j=\lfloor tn\rfloor+1\ge2$. Then $\frac{j-1}n\le t$ and $j\ge tn$. By SF3 ⟨1⟩1 the density in $\kappa$ of $e^{-tE}\mu_n$ integrated over $E$ is at most $\frac{n^3}{2\pi}\cdot\frac{3c_1}{2tn}\big(\frac{\pi^2}{t^2n^2}+\frac{\kappa^2}{n^2}\big)$.
> >
> > **⟨3⟩QED.** By ⟨3⟩2 the $\mu_n$ are bounded on compact sets, so a further subsequence converges vaguely to a measure $\mu$ on $[0,\infty)\times\mathbb R$. (8) passes to $\mu$ by cutting off large $E$. Let $h$ have support in $\{2t_0\le t\le t_1\}$, $t_0>0$. By ⟨1⟩3 and ⟨3⟩1 $\langle f,h\rangle=\lim\int\tilde h_nd\mu_n$ with $\tilde h_n(E,\kappa)=n^{-2}\sum_{(j,x)}h(\frac jn,\frac xn)e^{-(j-1)E/n+i\kappa x/n}$. For $n\ge\frac1{t_0}$ summation by parts in $x$ gives $|\tilde h_n|\le Ce^{-t_0E}(1+|\kappa|)^{-4}$ for $|\kappa|\le\pi n$. By (8) for $\mu_n$ at $t=\frac{t_0}2$, the part with $E>R$ or $|\kappa|>R$ is small uniformly in $n$ as $R\to\infty$. On compact sets $\tilde h_n\to\tilde h$ uniformly.
>
> **⟨2⟩2.** For $h_1,h_2\in C_c^\infty(\mathbb R^2)$ put $B(h_1,h_2)=-\int\mathfrak D(K)\hat h_1(-K)\hat h_2(K)\frac{dK}{(2\pi)^2}$, and $(\tau_ah)(z)=h(z-a)$. Then $B$ is symmetric, $B(\tau_ah_1,\tau_ah_2)=B(h_1,h_2)$, and $a\mapsto B(h_1,\tau_ah_2)$ is bounded and continuous on $\mathbb R^2$. If $h_1$ and $h_2$ are supported in two opposite open half planes, $B(h_1,h_2)=\langle f,k\rangle$ with $k(w)=\int h_1(z)h_2(z+w)dz$.
>
> **Proof.** $\widehat{\tau_ah}(K)=e^{iK\cdot a}\hat h(K)$, $|\mathfrak D|\le3c_1|K|^2$, and $\hat k(K)=\hat h_1(-K)\hat h_2(K)$. $\mathfrak D$ is even. In the last case the support of $k$ is a compact subset of $\mathbb R^2\setminus0$.
>
> **⟨2⟩3.** Let $e_\xi=\frac1{\sqrt2}(1,1)$ and $e_\eta=\frac1{\sqrt2}(1,-1)$ in the coordinates $(t,x)$, let $r_\xi,r_\eta,r_t$ be the reflections that reverse $e_\xi$, $e_\eta$ and the $t$ axis, and $h_\xi=\{z\cdot e_\xi>0\}$, $h_\eta=\{z\cdot e_\eta>0\}$. Put $\theta_\xi h=-\overline{h\circ r_\xi}$, $\theta_\eta h=-\overline{h\circ r_\eta}$ and $\theta_th=\overline{h\circ r_t}$. Then $(h_1,h_2)_\xi:=B(\theta_\xi h_1,h_2)$ is positive semidefinite on $C_c^\infty(h_\xi)$, and likewise for $\eta$.
>
> **Proof.** For $h\in C_c^\infty(h_\xi)$ put $a(z)=h(z/n)$ for $z\in\mathbb Z^2$ in the coordinates $(t,x)$, a function on $\mathsf L$ with support in $\{\xi\ge1\}$. (C2) with $\epsilon=0$ gives $-\sum\bar a(z)a(z')\,\check c(z'-r_\xi z)\ge0$, since $(\xi+\xi',\eta'-\eta)\in\mathsf L$. This sum is $n^{-2}\sum_wn^4\check c(w)k_n(w/n)$ with $k_n(w)=-n^{-2}\sum_z\overline{h(z/n)}\,h(w+r_\xi z/n)$. The $k_n$ have supports in one compact subset of $h_\xi$, bounded derivatives, and limit $k(w)=-\int\overline{h(z)}h(w+r_\xi z)dz=\int(\theta_\xi h)(z)h(z+w)dz$. By ⟨1⟩3 and ⟨2⟩2 the sum converges to $B(\theta_\xi h,h)$. For $\eta$ use (C1).
>
> **⟨2⟩4.** For $h_1,h_2\in C_c^\infty(h_\xi)$ and real $y$ the function $s\mapsto(h_1,\tau_{se_\xi+ye_\eta}h_2)_\xi$, $s\ge0$, extends to a continuous function on $\{\operatorname{Re}s\ge0\}$, holomorphic inside and bounded by $\|h_1\|_\xi\|h_2\|_\xi$. The same holds with $\xi,\eta$ exchanged.
>
> **Proof.** $\theta_\xi\tau_a=\tau_{r_\xi a}\theta_\xi$. So $T(s)=\tau_{se_\xi}$ is symmetric for the form, and $\tau_{ye_\eta}$ preserves it. Cauchy–Schwarz gives $\|T(s)h\|\le\|h\|^{1-2^{-k}}\|T(2^ks)h\|^{2^{-k}}$, and $\|T(2^ks)h\|$ is bounded in $k$ by ⟨2⟩2. So $T(s)$ is a contraction, zero on null vectors, and strongly continuous by ⟨2⟩2. On the completion $T(s)=e^{-sH}$ with $H\ge0$ self-adjoint.
>
> **⟨2⟩5.** $\mu$ is supported in $\{|\kappa|\le E\}$.
>
> > **⟨3⟩1.** Let $W=\{t>|x|\}=h_\xi\cap h_\eta$, $h\in C_c^\infty(W)$ and $G(a)=B(\theta_th,\tau_ah)$. There is $C_h$ such that for each real $a_\eta$ the function $a_\xi\mapsto G(a_\xi e_\xi+a_\eta e_\eta)$ on $a_\xi>0$ extends to a holomorphic function on $\operatorname{Re}a_\xi>0$ bounded by $C_h$, and the same holds with $\xi,\eta$ exchanged.
> >
> > **Proof.** $\theta_th$ is supported in $r_tW=-W$. Put $h'=\theta_\xi\theta_th$, supported in $r_\xi(-W)\subset h_\xi$. Since $\theta_\xi^2=1$, $G(a)=(h',\tau_ah)_\xi$ for $a_\xi\ge0$. Use ⟨2⟩4. For $\eta$ use $\theta_\eta\theta_th$. Take the larger constant.
> >
> > **⟨3⟩2.** For $t>0$ the function $x\mapsto G(t,x)$, $|x|<t$, extends to a holomorphic function on the disk $\{|x|<t\}$ bounded by $C_h$.
> >
> > **Proof.** Apply [Lemma T of PL1](../transfer-readout/plane.md#2-two-perpendicular-reflections-give-the-cone-between-them) to $(\alpha,\alpha')\mapsto G(e^\alpha e_\xi+e^{\alpha'}e_\eta)$, which is continuous on $\mathbb R^2$. So $G$ extends to $|\arg a_\xi|+|\arg a_\eta|<\frac\pi2$ with the bound $C_h$. Here $a_\xi=\frac{t+x}{\sqrt2}$ and $a_\eta=\frac{t-x}{\sqrt2}$. For $w=\frac xt$, $|w|<1$, the arguments of $1+w$ and $1-w$ vanish or have opposite signs, so the sum of their moduli is $|\arg\frac{1+w}{1-w}|<\frac\pi2$.
> >
> > **⟨3⟩3.** $G(t,x)=\int e^{-tE+i\kappa x}|\tilde h|^2d\mu$ for $t\ge0$ and real $x$, and $\int e^{-tE}\cosh(t\kappa)\,|\tilde h|^2d\mu\le C_h$ for all $t>0$.
> >
> > **Proof.** For $t\ge0$ the function $k$ of ⟨2⟩2 for $\theta_th$ and $\tau_{(t,x)}h$ is supported in positive times, and $\tilde k=e^{-tE+i\kappa x}\,\overline{\tilde h}\,\tilde h$. Use ⟨2⟩1. For fixed $t>0$ the image of $e^{-tE}|\tilde h|^2\mu$ under $\kappa$ is a finite measure, and its characteristic function agrees near $0$ with the function in ⟨3⟩2. By PL1 ⟨1⟩4 ⟨2⟩2–⟨2⟩QED, a statement on finite measures on $\mathbb R$, the integral of $\cosh(y\kappa)$ is at most $C_h$ for $0\le y<t$. Let $y\uparrow t$.
> >
> > **⟨3⟩QED.** For $\delta>0$, ⟨3⟩3 gives $\frac12e^{t\delta}\int_{|\kappa|-E\ge\delta}|\tilde h|^2d\mu\le C_h$ for all $t>0$. So $|\tilde h|^2\mu$ vanishes on $\{|\kappa|>E\}$. For each point $(E_0,\kappa_0)$ some $h\in C_c^\infty(W)$, concentrated near a point of $W$, has $\tilde h(E_0,\kappa_0)\ne0$.
>
> **⟨2⟩6.** $\int e^{-tE}d\mu\le91\,c_1t^{-4}$ for $t>0$.
>
> **Proof.** On the cone $e^{-tE}\le e^{-t|\kappa|/2}e^{-tE/2}$. By (8) at $\frac t2$ and monotone convergence the integral is at most
> $$
>  \frac{3c_1}{2\pi t}\int e^{-t|\kappa|/2}\Big(\frac{4\pi^2}{t^2}+\kappa^2\Big)d\kappa=\frac{3c_1}{2\pi t^4}(16\pi^2+32)<91\,c_1t^{-4} .
> $$
>
> **⟨2⟩QED.** By ⟨2⟩6 the integral in (7) converges absolutely for $t>0$ and defines a smooth function there. By ⟨2⟩1 it represents $f$, and $|f(t,x)|\le f(t,0)$. The symmetries of $f$ are those of $\mathfrak D$. They carry smoothness and the bound to $t<0$ and, after exchange of $t$ and $x$, to $x\ne0$. Hence $|f|\le91\,c_1\max(|t|,|x|)^{-4}\le364\,c_1r^{-4}$. $f$ is real because $\mathfrak D$ is real and even.

**⟨1⟩5.** On $\mathbb R^2\setminus0$, $f=f_0(r)+f_1(r)\cos4\varphi$.

**Proof.** This is the argument of [PL4](../transfer-readout/plane.md#5-the-mark-that-measures-energy) ⟨1⟩2–⟨1⟩3 with $\Delta=2$. For $|\operatorname{Re}\varphi|<\frac\pi2$ put $G_r(\varphi)=\int e^{-r\cos\varphi\,E+ir\sin\varphi\,\kappa}d\mu$. For $\varphi=\varphi_1+i\chi$ the exponent has real part $-r\cos\varphi_1(E\cosh\chi+\kappa\sinh\chi)\le-r\cos\varphi_1e^{-|\chi|}E$, since $|\kappa|\le E$. So $G_r$ is holomorphic and $|G_r(\varphi_1+i\chi)|\le91\,c_1(r\cos\varphi_1)^{-4}e^{4|\chi|}$. By ⟨1⟩4 $G_r(\varphi+\frac\pi2)=G_r(\varphi)$ for real $\varphi\in(-\frac\pi2,0)$, hence on $-\frac\pi2<\operatorname{Re}\varphi<0$. So $G_r$ extends to an entire function of period $\frac\pi2$. Its coefficient at $e^{4il\varphi}$, computed on $[-\frac\pi4,\frac\pi4]+i\chi$, is at most $C_re^{4|\chi|+4l\chi}$. For $|l|\ge2$ let $\chi\to-\infty\cdot\operatorname{sgn}l$. So only $l\in\{0,\pm1\}$ remain. $f$ is even in $\varphi$.

**⟨1⟩6.** $\mathfrak D=A_0(|K|)+A_1(|K|)\cos4\varphi_K$ on $\mathbb R^2\setminus0$.

**Proof.** Let $\mathfrak D^\perp$ be $\mathfrak D$ minus its angular Fourier components of orders $0$ and $\pm4$. It is continuous with $|\mathfrak D^\perp|\le C|K|^2$. The Fourier transform commutes with rotations. So by ⟨1⟩3 and ⟨1⟩5 the transform of the tempered distribution $\mathfrak D^\perp$ vanishes on $\mathbb R^2\setminus0$. A distribution supported at a point is a finite combination of derivatives of $\delta$, so $\mathfrak D^\perp$ is a polynomial. The bound $C|K|^2$ at infinity and at $0$ makes it a homogeneous quadratic. Such a polynomial has angular orders $0,\pm2$ only. Order $\pm2$ is excluded by the invariance of $\mathfrak D$ under the quarter turn, and order $0$ was removed.

**⟨1⟩7.** (5) holds along the subsequence.

**Proof.** By ⟨1⟩2 and ⟨1⟩6, $A_0+A_1=\sigma|K|^2$ and $A_0-A_1=\sigma'|K|^2$.

**⟨1⟩8.** On $\mathbb R^2\setminus0$ the function $\int|K|^2\cos4\varphi_K\,e^{iK\cdot z}\frac{dK}{(2\pi)^2}$, in the sense of tempered distributions, is $\frac{24}\pi\frac{\cos4\varphi}{r^4}$.

> **⟨2⟩1.** Let $u=\int\frac{(\omega+i\varkappa)^4}{|K|^2}e^{-iK\cdot z}\frac{dK}{(2\pi)^2}$ and $\mathsf G=-\frac1{2\pi}\log r$. Then $u=(\partial_t+i\partial_x)^4\mathsf G$ as distributions on $\mathbb R^2$.
>
> **Proof.** Under this transform multiplication by $\omega$ becomes $i\partial_t$ and by $\varkappa$ becomes $i\partial_x$. So $-\Delta u=(\partial_t+i\partial_x)^4\delta$, because $i^4=1$. Also $-\Delta\mathsf G=\delta$. So the difference of the two sides is a harmonic tempered distribution, thus a polynomial. Both sides are homogeneous of degree $-4$, the first as the transform of a function of degree $2$ and the second because $\mathsf G$ is homogeneous of degree $0$ up to a constant, which the derivatives kill. A polynomial homogeneous of degree $-4$ is $0$.
>
> **⟨2⟩QED.** With $\zeta=t+ix$, $\partial_t+i\partial_x=2\partial_{\bar\zeta}$ and $\mathsf G=-\frac1{4\pi}(\log\zeta+\log\bar\zeta)$ locally off $0$. So $u=16\cdot\frac6{4\pi}\bar\zeta^{-4}=\frac{24}\pi\bar\zeta^{-4}$ there. Since $|K|^2\cos4\varphi_K$ is the mean of $(\omega\pm i\varkappa)^4/|K|^2$ and is even in $K$, the function in question is the mean of $\frac{24}\pi\bar\zeta^{-4}$ and $\frac{24}\pi\zeta^{-4}$.

**⟨1⟩9.** (i) and (ii) hold.

**Proof.** The right side of (5) does not depend on the subsequence, so by ⟨1⟩1 the full sequence converges. By ⟨1⟩3 the left side of (6) then converges along the full sequence to $\langle f,h\rangle$. In (5) the term $|K|^2$ transforms to $-\Delta\delta$, supported at $0$. By ⟨1⟩8 the other term gives $f=\frac{\sigma'-\sigma}2\cdot\frac{24}\pi\cdot\frac{\cos4\varphi}{r^4}$ on $\mathbb R^2\setminus0$. By (7) $f(t,0)\ge0$, so $\sigma'\ge\sigma$. The upper bound on $\beta$ is SF2(iii).

**⟨1⟩QED.** For (iii), $c|_{\mathsf L}$ is summable, so $D=V(0)-V$ by SF2(ii), and $V$ is twice continuously differentiable in $K$. By (C1) its second derivative at $0$ is invariant under the quarter turn, hence a multiple of $|K|^2$. So $\sigma=\sigma'$.

## 3. What the amplitude says and what it does not

- *A two-point function only.* (6) is a statement on the pair function of one lattice mark on the vacuum of the plane. It has the form of the pair function of a holomorphic plus an antiholomorphic current of weight two. This is **not** the construction of a stress field. No limit of products of several marks, no operator with a domain, no conservation law and no commutator with other marks is obtained.
- *No generator and no time.* Neither the mark nor its sum over a time slice is compared with the generator of the transfer. That the stretch of the face changes time against space is the reason for the choice of the mark. It is not a derived property of the limit.
- *The coefficient.* $\beta\ge0$ is derived. $\beta>0$ is **not** shown for any face. By (iii) it needs a pair function without absolute second moment. $c_1>0$ does not imply it.
- *Contact terms.* The part of (5) proportional to $|K|^2$ contributes nothing at separated points. A finite-range change of $\check c$ that keeps (C) shifts $\sigma$ and $\sigma'$ by the same amount, by the argument for (iii), and leaves $\beta$ unchanged. So $\sigma$ alone, or the bound (2), says nothing about $\beta$.
- *The uniform stretch.* $\beta$ is a difference between two directions at nonzero momentum. That it can be read off from the pressure of uniform stretches is **not** shown.
- *No fixed point.* The limit exists for every $c$ with (C), including those with $\beta=0$. It gives no scale invariance of the network and no step of a renormalisation procedure.
