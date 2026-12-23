# What do two kinds of reflection say about a slowly varying stretch?

*PR179, plane part (SF1–SF3) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and status](README.md) · [Scaling](scaling.md) · [Pressure and tori](torus.md)*

**Question.** Stretch time against space by a small amount that varies slowly over the lattice. How far is the second variation of the free energy below that of the uniform stretch?

**Answer.** On the plane the difference lies between $0$ and $3c_1|K|^2$ for a wave with momentum $K$, where $c_1$ is one nearest-neighbour correlation. The constant does not depend on the scale.

**Mechanism.** The stretch mark is odd under the quarter turn. So its pair function has one sign in reflections along the axes and the opposite sign in reflections along the diagonals. The first sign gives the lower bound and the second the upper bound. No decay of correlations, no bound on closed traces and no smoothness of a pressure is used.

## 1. SF1. The two signs

**Input.** $\mathcal C$ is a unitary fusion category, $u$ and the quarter turn $S$ are those of [PR149 PL3](../transfer-readout/plane.md#4-one-face-supplies-the-four-reflections). $F_\theta\in\operatorname{End}(uu)$ is twice continuously differentiable for $|\theta|\le\theta_0$, with
$$
 F_\theta=F_\theta^*>0,\qquad S(F_\theta)=F_{-\theta},\qquad F_0=F .
$$
So $\dot F:=\partial_\theta F_\theta|_0$ obeys $\dot F^*=\dot F$ and $S(\dot F)=-\dot F$.

**Lattice.** The vertices are $(\xi^\circ,\eta^\circ)\in\mathbb Z^2$, with $F$ at each and its legs along $\pm\xi^\circ,\pm\eta^\circ$. Time $t$ and space $x$ run along the diagonals $\xi^\circ+\eta^\circ$ and $\xi^\circ-\eta^\circ$. For $e\in\{\xi,\eta,t,x\}$ let $\theta_e$ reflect a diagram in a line perpendicular to $e$ and take adjoints of coupons. The lines are

- *bond lines* for $\xi,\eta$: $\xi^\circ=s+\frac12$ and $\eta^\circ=s+\frac12$, $s\in\mathbb Z$, which contain no vertex,
- *vertex lines* for $t,x$: $\xi^\circ+\eta^\circ=s$ and $\xi^\circ-\eta^\circ=s$, $s\in\mathbb Z$.

**Blocks.** The block $z=(\xi,\eta)\in\mathbb Z^2$ consists of the four vertices $(2\xi+i,2\eta+j)$, $i,j\in\{0,1\}$. The *stretch mark* $X_z$ is the sum over these four vertices of the diagram with $\dot F$ there and $F$ at the other three. It is the first derivative of the block with $F_\theta$ at all four vertices. More generally $X$ may be any mark on one block with (1) below.

**Hypothesis (P).** $\langle\cdot\rangle$ is a linear functional on the lattice marks with finite support, $\langle1\rangle=1$, invariant under all translations of the vertex lattice. For each line above and each mark $A$ on one open side of it $\langle\theta(A)A\rangle\ge0$. Moreover $\sup_{z\ne0}|\langle X_0X_z\rangle|<\infty$.

PL3 proves these positivities for every translation invariant pointwise limit of its box functionals. That such a limit exists, and that its pair function is bounded, is **supplied**. [SF6](torus.md#2-sf6-which-tori-give-the-signs) gives a second source.

**Notation.** $c(z)=\operatorname{Re}\langle X_0X_z\rangle$ for $z\ne0$ and $c(0)=0$. $\mathsf L=\{(\xi,\eta)\in\mathbb Z^2:\xi+\eta\text{ even}\}$. On $\mathsf L$ use $t=\frac{\xi+\eta}2$, $x=\frac{\xi-\eta}2\in\mathbb Z$ and write $\check c(t,x)=c(t+x,t-x)$.

**Output SF1.** *(i) At the reflected block*
$$
 \theta_tX=\theta_xX=X,\qquad\theta_\xi X=\theta_\eta X=-X .                                                      \tag{1}
$$
*(ii) Under (P), $\langle X_z\rangle=0$, and $c$ has the following properties (C).*

- *(C1) $c$ is bounded with $c(0)=0$, and invariant under $(\xi,\eta)\mapsto(-\xi,\eta)$, $(\xi,-\eta)$ and $(\eta,\xi)$.*
- *(C2) $-\sum_{z,z'}\bar a(z)a(z')\,c(\xi+\xi'-\epsilon,\eta'-\eta)\ge0$ for $\epsilon\in\{0,1\}$ and every finitely supported $a$ on $\{\xi\ge1\}\subset\mathbb Z^2$.*
- *(C3) $\sum_{z,z'}\bar a(z)a(z')\,\check c(t+t'-\epsilon,x'-x)\ge0$ for $\epsilon\in\{0,1\}$ and every finitely supported $a$ on $\{t\ge1\}\subset\mathbb Z^2$.*

*(iii) Let $\mathbf F_\theta$ be the block with $F_\theta$ at its four vertices. For $z\ne z'$ the derivative $\partial_{g}\partial_{g'}\log\langle\mathbf F_{g}\text{ at }z,\ \mathbf F_{g'}\text{ at }z'\rangle$ at $g=g'=0$ is $\langle X_zX_{z'}\rangle$.*

**⟨1⟩1.** (i) holds, and the following reflections map blocks to blocks. For $n\in\mathbb Z$ the bond line $\xi^\circ=n+\frac12$ gives $(\xi,\eta)\mapsto(n-\xi,\eta)$, and the vertex line $\xi^\circ+\eta^\circ=2n+1$ gives $(\xi,\eta)\mapsto(n-\eta,n-\xi)$. For $\eta$ exchange the coordinates. The vertex line $\xi^\circ-\eta^\circ=2n$ gives $(\xi,\eta)\mapsto(\eta+n,\xi-n)$.

**Proof.** The first map sends $2\xi+i$ to $2n+1-2\xi-i=2(n-\xi)+(1-i)$. The second sends $(2\xi+i,2\eta+j)$ to $(2(n-\eta)+1-j,\,2(n-\xi)+1-i)$, the last one to $(2(\eta+n)+j,\,2(\xi-n)+i)$. So the four vertices of a block go to those of the image block. By the proof of PL3 ⟨1⟩1 a reflection replaces a coupon $g$ by $S^k(g^*)$ with $k$ even for $t,x$ and $k$ odd for $\xi,\eta$. Use $S^k(\dot F)=(-1)^k\dot F$ and $S^k(F)=F$.

**⟨1⟩2.** $\langle\theta_e(A)\rangle=\overline{\langle A\rangle}$ for every mark $A$. Hence (C1) and $\langle X_z\rangle=0$.

**Proof.** Translate $A$ to one open side of a line. The form $(A,B)\mapsto\langle\theta(A)B\rangle$ is positive on the marks of that side, hence Hermitian. Pair $A$ with $1$. For $A=X_0X_z$ the two signs in (1) cancel, so $\overline{\langle X_0X_z\rangle}=\langle X_0X_{r_ez}\rangle$ with the linear reflection $r_e$. This gives invariance of $c$ under all $r_e$, which generate the group in (C1). For $A=X_z$, $e=t$ makes $\langle X_z\rangle$ real and $e=\xi$ makes it imaginary.

**⟨1⟩3.** (C2) holds.

**Proof.** Take the bond line $\xi^\circ=\epsilon+\frac12$ and $A=\sum a(z)X_z$ with $a$ supported in $\{\xi\ge1\}$. Its vertices have $\xi^\circ\ge2>\epsilon+\frac12$. By ⟨1⟩1 $\theta_\xi(A)=-\sum\bar a(z)X_{rz}$ with $rz=(\epsilon-\xi,\eta)$. So $-\sum\bar a(z)a(z')\langle X_{rz}X_{z'}\rangle\ge0$, and $z'-rz=(\xi+\xi'-\epsilon,\eta'-\eta)$, which is not $0$. The complex conjugate of a positive semidefinite kernel is positive semidefinite, and so is the real part.

**⟨1⟩4.** (C3) holds.

**Proof.** Take the vertex line $\xi^\circ+\eta^\circ=2\epsilon+1$. Blocks in $\mathsf L$ with $t\ge1$ have $\xi^\circ+\eta^\circ\ge4>2\epsilon+1$. By ⟨1⟩1 the reflection maps $(t,x)$ to $(\epsilon-t,x)$, with the sign $+$ in (1). Continue as in ⟨1⟩3.

**⟨1⟩QED.** (iii) follows from $\langle X_z\rangle=0$, since the second derivative of the logarithm is $\langle X_zX_{z'}\rangle-\langle X_z\rangle\langle X_{z'}\rangle$.

**Why blocks.** The reflection $\xi\mapsto-\xi$ of blocks fixes a line of blocks. In the vertex lattice it is still a bond line. For single faces the reflection $\xi^\circ\mapsto-\xi^\circ$ fixes a row of vertices, and (C2) with $\epsilon=0$ would need that this diagonal row is a positive operator. This is not assumed.

**From here to the end of [scaling.md](scaling.md) only (C) is used.** The category enters through SF1 alone.

## 2. Two auxiliary facts

**Lemma S (scalar sums).** *For $r\in[0,1)$, real $p$ and $s=1-\cos p$,*
$$
 \Phi_r(p):=\sum_{i\ge1}r^{i-1}(1-\cos pi)=\frac{(1+r)\,s}{(1-r)\big((1-r)^2+2rs\big)},\qquad
 h_r(p):=\sum_{i\ge1}(-1)^{i+1}r^{i-1}(1-\cos pi)=\frac{(1-r)\,s}{(1+r)\big((1+r)^2-2rs\big)} .
$$
*Both are nonnegative. $\Phi_r$ is nondecreasing, $\Phi_r/s$ nonincreasing and $h_r/s$ nondecreasing in $s\in(0,2]$. $|\partial_p\Phi_r|\le\frac2{|p|}\Phi_r$ for $0<|p|\le\pi$. For $|p|\le\frac\pi2$, $h_r\le s$ and $|\partial_ph_r|\le|p|$.*

**⟨1⟩1.** The two formulas hold.

**Proof.** $\sum_{i\ge1}r^{i-1}e^{ipi}=e^{ip}/(1-re^{ip})$ has real part $(\cos p-r)/(1-2r\cos p+r^2)$. Subtract it from $\frac1{1-r}$. The numerator becomes $(1+r)(1-\cos p)$, and $1-2r\cos p+r^2=(1-r)^2+2rs$. The computation holds for $|r|<1$, and $h_r=\Phi_{-r}$.

**⟨1⟩2.** The statements on $\Phi_r$ hold.

**Proof.** Sign and monotonicity are visible. $\partial_s\Phi_r=\frac{\Phi_r}s\cdot\frac{(1-r)^2}{(1-r)^2+2rs}\le\frac{\Phi_r}s$, and $\frac{|\sin p|}{1-\cos p}=|\cot\frac p2|\le\frac2{|p|}$.

**⟨1⟩3.** The statements on $h_r$ hold.

**Proof.** $(1+r)^2-2rs\ge(1-r)^2>0$ for $s\le2$, which gives sign and monotonicity. For $|p|\le\frac\pi2$, $s\le1$ and $(1+r)^2-2rs\ge1+r^2\ge1$. So $h_r\le s$ and $\partial_sh_r=\frac{(1-r)(1+r)}{((1+r)^2-2rs)^2}\le1$. Use $|\sin p|\le|p|$.

**⟨1⟩QED.** Steps 1–3.

**Lemma R (a summable regulator).** *For $\varepsilon>0$ put*
$$
 G_\varepsilon(\xi,\eta)=\int_{[-\pi,\pi]^2}\frac{\cos(p\xi+q\eta)}{\varepsilon+4-2\cos p-2\cos q}\,\frac{dp\,dq}{(2\pi)^2},\qquad m_\varepsilon=\frac{G_\varepsilon}{G_\varepsilon(0)} .
$$
*Then $0<m_\varepsilon\le1$, $m_\varepsilon$ decays exponentially, and $m_\varepsilon(z)\to1$ for each $z$ as $\varepsilon\downarrow0$. If $c$ obeys (C), then $c_\varepsilon:=c\,m_\varepsilon$ is absolutely summable, obeys (C), and $0\le-c_\varepsilon(1,0)\le-c(1,0)$.*

**⟨1⟩1.** $\sum\bar a(z)a(z')\,m_\varepsilon(\xi+\xi'-\epsilon,\eta'-\eta)\ge0$ for $a$ on $\{\xi\ge1\}$.

**Proof.** With $\cosh\alpha(q)=2+\frac\varepsilon2-\cos q$, $\alpha>0$, one has $\int_{-\pi}^\pi\frac{e^{ip\xi}}{\varepsilon+4-2\cos p-2\cos q}\frac{dp}{2\pi}=\frac{e^{-\alpha|\xi|}}{2\sinh\alpha}$. Since $\xi+\xi'-\epsilon\ge1$, the kernel is an integral over $q$ of positive multiples of $\overline{u_q(z)}u_q(z')$ with $u_q(z)=e^{iq\eta-\alpha(q)\xi}$.

**⟨1⟩2.** $\sum\bar a(z)a(z')\,\check m_\varepsilon(t+t'-\epsilon,x'-x)\ge0$ for $a$ on $\{t\ge1\}$, where $\check m_\varepsilon(t,x)=m_\varepsilon(t+x,t-x)$.

**Proof.** Let $E=4+\varepsilon$, $\omega=p+q$ and $\varkappa=p-q$. Summing $G_\varepsilon$ over $\mathsf L$ averages its symbol over $(p,q)$ and $(p+\pi,q+\pi)$. As $2\cos p+2\cos q=4\cos\frac\omega2\cos\frac\varkappa2$, the Fourier series of $\check G_\varepsilon$ in $(\omega,\varkappa)$ is
$$
 \frac12\Big(\frac1{E-4\cos\frac\omega2\cos\frac\varkappa2}+\frac1{E+4\cos\frac\omega2\cos\frac\varkappa2}\Big)=\frac E{E^2-8\cos^2\frac\varkappa2\,(1+\cos\omega)} .
$$
If $\cos\frac\varkappa2\ne0$ this is a positive multiple of $(B-\cos\omega)^{-1}$ with $B=\frac{E^2}{8\cos^2(\varkappa/2)}-1>1$. Its Fourier coefficient at $t$ is a positive multiple of $\lambda^{|t|}$ with $0<\lambda(\varkappa)<1$. Now argue as in ⟨1⟩1, integrating over $\varkappa$.

**⟨1⟩3.** $0<m_\varepsilon\le1$, with exponential decay, and $m_\varepsilon(z)\to1$.

**Proof.** Expanding in powers of $2\cos p+2\cos q$ gives $G_\varepsilon(z)=\sum_nN_n(z)E^{-n-1}$, where $N_n(z)\le4^n$ counts the nearest-neighbour walks of $n$ steps from $0$ to $z$. $N_n(z)=0$ for $n<|\xi|+|\eta|$, and $N_n(z)>0$ for $n=|\xi|+|\eta|$. This gives positivity and decay. The symbol is positive, so $G_\varepsilon(z)\le G_\varepsilon(0)$. Since $4-2\cos p-2\cos q\le p^2+q^2$ and $\int\frac{dp\,dq}{p^2+q^2}$ diverges at $0$, $G_\varepsilon(0)\to\infty$. Since $1-\cos p\ge2p^2/\pi^2$ on $[-\pi,\pi]$,
$$
 G_\varepsilon(0)-G_\varepsilon(z)\le\int_{[-\pi,\pi]^2}\frac{\frac12(p^2+q^2)|z|^2}{\frac4{\pi^2}(p^2+q^2)}\,\frac{dp\,dq}{(2\pi)^2}=\frac{\pi^2|z|^2}8 .
$$
So $1-m_\varepsilon(z)\to0$.

**⟨1⟩QED.** $c$ is bounded, so $c_\varepsilon$ is summable. The entrywise product of two positive semidefinite kernels is positive semidefinite (Schur), so (C2) and (C3) pass to $c_\varepsilon$ by ⟨1⟩1 and ⟨1⟩2. $m_\varepsilon$ has the symmetries of (C1). The last claim uses $-c(1,0)\ge0$, which is (C2) with $\epsilon=1$ and $a=\delta_{(1,0)}$.

## 3. SF2. The deficit on the plane

**Notation.** $k=(p,q)$ is dual to $(\xi,\eta)$, and $K=(\omega,\varkappa)=(p+q,p-q)$ is dual to $(t,x)$. So $p\xi+q\eta=\omega t+\varkappa x$ and $|K|^2=\omega^2+\varkappa^2=2(p^2+q^2)$. Put $\Pi=(\pi,\pi)$ in the variables $(p,q)$, $c_1=-c(1,0)\ge0$ and $\mathsf W(k)=2-\cos p-\cos q\le\frac14|K|^2$. For summable $c$ put
$$
 \hat v(k)=\sum_{z\in\mathbb Z^2}c(z)\cos(k\cdot z),\qquad V(k)=\sum_{z\in\mathsf L}c(z)\cos(k\cdot z)=\tfrac12\big(\hat v(k)+\hat v(k+\Pi)\big),\qquad D(k)=V(0)-V(k).
$$

**Meaning of $D$.** For a profile $g$ on the blocks of $\mathsf L$ the pair part of the second variation is $\sum_{z\ne z'}g_zg_{z'}c(z'-z)$. Its symbol is $V$. The value at $k=0$ belongs to the uniform stretch of these blocks. A contact term at $z=z'$ adds a constant to $V$ and cancels in $D$. So $D(k)$ is the *deficit* of the wave $k$ against the uniform stretch.

**Output SF2.** *Let $c$ obey (C).*

*(i) If $c$ is summable, then for all $k$*
$$
 0\le D(k)\le12\,c_1\mathsf W(k)\le3c_1|K|^2,\qquad 0\le\hat v(k)-\hat v(0)\le24\,c_1\mathsf W(k),\qquad |V(0)|\le12\,c_1 .               \tag{2}
$$
*For $|p|,|q|\le\frac\pi2$ the constants $12$ and $24$ before $\mathsf W$ improve to $3$ and $6$.*

*(ii) Without summability there is exactly one continuous even function $D$ on $(\mathbb R/2\pi)^2$ with $D(k+\Pi)=D(k)$, $D(0)=0$ and*
$$
 c(z)=-\int_{[-\pi,\pi]^2}D(k)\cos(k\cdot z)\,\frac{dk}{(2\pi)^2}\qquad(z\in\mathsf L\setminus0).                                    \tag{3}
$$
*It is the uniform limit, as $\varepsilon\downarrow0$, of the functions $D^\varepsilon$ belonging to $c_\varepsilon$, and it obeys the bounds on $D$ in (i). If $c|_{\mathsf L}$ is summable, then $D=V(0)-V$ with $V$ given by its sum over $\mathsf L$.*

*(iii) On the axis $\varkappa=0$ the ratio $D/(1-\cos\omega)$ is nonincreasing in $\omega\in(0,\pi)$. On the diagonal $q=0$ the ratio $D/(1-\cos p)$ is nondecreasing in $p\in(0,\pi)$. So the limits*
$$
 \sigma=\lim_{\omega\downarrow0}\frac{D|_{\varkappa=0}}{\omega^2},\qquad \sigma'=\lim_{p\downarrow0}\frac{D|_{q=0}}{2p^2}
$$
*exist, and both lie in $[0,\frac34c_1]$.*

*(iv) If $c_1=0$ then $c=0$.*

In steps 1–6 $c$ is summable. Convention: $0^0=1$.

**⟨1⟩1.** For each $q$ there is a finite positive measure $\mu_q$ on $[0,1)$ with $-\sum_\eta c(\xi,\eta)e^{iq\eta}=\int r^{\xi-1}d\mu_q(r)$ for all $\xi\ge1$. For each $\varkappa$ there is one, $\nu_\varkappa$, with $\sum_x\check c(t,x)e^{i\varkappa x}=\int\lambda^{t-1}d\nu_\varkappa(\lambda)$ for all $t\ge1$.

> **⟨2⟩1.** Put $s_m=-\sum_\eta c(m+1,\eta)e^{iq\eta}$, $m\ge0$. For finitely supported $\alpha$, $\sum\bar\alpha_m\alpha_{m'}s_{m+m'}\ge0$ and $\sum\bar\alpha_m\alpha_{m'}s_{m+m'+1}\ge0$.
>
> **Proof.** Use (C2) with $a(\xi,\eta)=\alpha_{\xi-1}L^{-1/2}1_{[1,L]}(\eta)e^{iq\eta}$, $\epsilon=1$ and $\epsilon=0$. The sum over $\eta,\eta'$ is a Fejér mean of $\sum_\eta c(\cdot,\eta)e^{iq\eta}$ and converges as $L\to\infty$ by summability.
>
> **⟨2⟩2.** On the sequences $\alpha$ with the form $[\alpha,\beta]=\sum\bar\alpha_m\beta_{m'}s_{m+m'}$ the shift $N$ is symmetric, positive and a contraction.
>
> **Proof.** Symmetry is clear, and positivity is the second form. Cauchy–Schwarz gives $\|N\alpha\|^2=[\alpha,N^2\alpha]\le\|\alpha\|\,\|N^2\alpha\|$, and by iteration $\|N\alpha\|\le\|\alpha\|^{1-2^{-k}}\|N^{2^k}\alpha\|^{2^{-k}}$. Here $\|N^j\alpha\|^2\le(\sum|\alpha_m|)^2\sup|s_m|$ for all $j$. Let $k\to\infty$. If $\|\alpha\|=0$ then $\|N\alpha\|=0$.
>
> **⟨2⟩QED.** Let $\mu_q$ be the spectral measure of the extension of $N$ to the completion, at the class of $\delta_0$. It lives on $[0,1]$ and $s_m=\int r^md\mu_q$. As $s_m\to0$ it has no atom at $1$. For $\nu_\varkappa$ use (C3) in the same way.

**⟨1⟩2.** $\hat v(p,q)-\hat v(0,q)=2\int\Phi_r(p)\,d\mu_q(r)\ge0$. Hence $\hat v(0,0)\le\hat v(0,q)\le\hat v(p,q)\le\hat v(\pi,\pi)$ for all $p,q$.

**Proof.** By (C1) $\hat v(p,q)=\sum_\eta c(0,\eta)\cos q\eta-2\sum_{\xi\ge1}\cos(p\xi)\int r^{\xi-1}d\mu_q(r)$. Subtract the value at $p=0$. All terms are nonnegative, so sum and integral may be exchanged. For $\hat v(0,0)\le\hat v(0,q)$ exchange the variables by (C1). For the upper bound use $\Phi_r(p)\le\Phi_r(\pi)$ in one variable and then in the other.

**⟨1⟩3.** $V(0,\varkappa)-V(\omega,\varkappa)=2\int\Phi_\lambda(\omega)\,d\nu_\varkappa(\lambda)\ge0$ in the variables $K$, and $V(k)\le V(0)$. Equivalently $\hat v(k)+\hat v(k+\Pi)\le\hat v(0)+\hat v(\Pi)$.

**Proof.** The first claim is ⟨1⟩2 for $\check c$, with the opposite sign because of (C3). (C1) contains $(t,x)\mapsto(x,t)$, so $V(0,\varkappa)=V(\varkappa,0)\le V(0,0)$ in the variables $K$.

**⟨1⟩4.** If $\cos q\le0$ then $\mu_q([0,1))\le3c_1$.

> **⟨2⟩1.** For $\varsigma=\pm1$ there is a positive measure $\rho_\varsigma$ on $[0,1)$ with $-c(m+1,0)-\varsigma c(m+1,1)=\int r^md\rho_\varsigma(r)$, $m\ge0$, and $\int\frac{d\rho_\varsigma}{1-r}<\infty$.
>
> **Proof.** Use $a(\xi,\eta)=\alpha_{\xi-1}(\delta_{\eta,0}+\varsigma\delta_{\eta,1})$ in (C2). By (C1) the sum over $\eta,\eta'$ gives $-2\big(c(\cdot,0)+\varsigma c(\cdot,1)\big)$. Continue as in ⟨1⟩1. Summing over $m$ gives the last claim, since $c$ is summable.
>
> **⟨2⟩2.** $-2\sum_{\eta\ge1}c(1,\eta)\cos q\eta=\int\operatorname{Re}\frac{e^{iq}}{1-re^{iq}}\,d(\rho_+-\rho_-)(r)$.
>
> **Proof.** By (C1) $c(1,\eta)=c(\eta,1)$, and $-2c(\eta,1)=\int r^{\eta-1}d(\rho_+-\rho_-)$ by ⟨2⟩1. Sum over $\eta\ge1$. The exchange is allowed by $\int\frac{d\rho_\varsigma}{1-r}<\infty$.
>
> **⟨2⟩QED.** $\mu_q([0,1))=-\sum_\eta c(1,\eta)e^{iq\eta}=c_1-2\sum_{\eta\ge1}c(1,\eta)\cos q\eta$. For $\cos q\le0$, $|1-re^{iq}|^2=1-2r\cos q+r^2\ge1$. So the integral in ⟨2⟩2 is at most $\rho_+([0,1))+\rho_-([0,1))=-2c(1,0)=2c_1$.

**⟨1⟩5.** For $|p|,|q|\le\frac\pi2$: $\hat v(\Pi)-\hat v(\Pi+k)\le6c_1\mathsf W(k)$.

> **⟨2⟩1.** $\hat v(\pi,q')-\hat v(\pi+p,q')=2\int h_r(p)\,d\mu_{q'}(r)$ for all $p,q'$.
>
> **Proof.** By ⟨1⟩2 the left side is $2\int(\Phi_r(\pi)-\Phi_r(\pi+p))d\mu_{q'}$. Termwise $-\cos\pi i+\cos(\pi+p)i=(-1)^{i+1}(1-\cos pi)$.
>
> **⟨2⟩QED.** By ⟨2⟩1 with $q'=\pi$, Lemma S and ⟨1⟩4, $\hat v(\pi,\pi)-\hat v(\pi+p,\pi)\le2(1-\cos p)\cdot3c_1$. By (C1) $\hat v(\pi+p,\pi)-\hat v(\pi+p,\pi+q)=\hat v(\pi,\pi+p)-\hat v(\pi+q,\pi+p)\le2(1-\cos q)\,\mu_{\pi+p}([0,1))\le6c_1(1-\cos q)$, since $\cos(\pi+p)\le0$. Add.

**⟨1⟩6.** (i) holds.

> **⟨2⟩1.** $2D(k)=\big(\hat v(\Pi)-\hat v(\Pi+k)\big)-\big(\hat v(k)-\hat v(0)\big)$ with $D(k)\ge0$ and $\hat v(k)-\hat v(0)\ge0$. So $2D(k)$ and $\hat v(k)-\hat v(0)$ are both at most $\hat v(\Pi)-\hat v(\Pi+k)$.
>
> **Proof.** The definition, ⟨1⟩3 and ⟨1⟩2.
>
> **⟨2⟩2.** $\hat v(\Pi)-\hat v(0)\le24c_1$.
>
> **Proof.** Let $k_0=(\frac\pi2,\frac\pi2)$. Then $\hat v(\Pi+k_0)=\hat v(-k_0)=\hat v(k_0)$. By ⟨1⟩5 $\hat v(\Pi)-\hat v(k_0)\le12c_1$. By ⟨1⟩3 $\hat v(k_0)-\hat v(0)\le\hat v(\Pi)-\hat v(k_0)$.
>
> **⟨2⟩3.** (2) holds, with the better constants for $|p|,|q|\le\frac\pi2$.
>
> **Proof.** For $|p|,|q|\le\frac\pi2$ insert ⟨1⟩5 in ⟨2⟩1. Otherwise, with representatives in $[-\pi,\pi]$, $\mathsf W(k)\ge1$, and ⟨1⟩2 and ⟨2⟩2 give $\hat v(\Pi)-\hat v(\Pi+k)\le\hat v(\Pi)-\hat v(0)\le24c_1\mathsf W(k)$.
>
> **⟨2⟩QED.** The mean of $\hat v$ over $k$ is $c(0)=0$, and $\hat v(0)\le\hat v\le\hat v(\Pi)$. So $\hat v(0)\le0\le\hat v(\Pi)$, and by ⟨2⟩2 $V(0)=\frac12(\hat v(0)+\hat v(\Pi))$ lies in $[-12c_1,12c_1]$.

From here $c$ need not be summable. By Lemma R the functions $c_\varepsilon$ obey (i) with $-c_\varepsilon(1,0)\le c_1$. Superscripts $\varepsilon$ refer to $c_\varepsilon$.

**⟨1⟩7.** The $D^\varepsilon$, $\varepsilon>0$, are equicontinuous on $(\mathbb R/2\pi)^2$.

> **⟨2⟩1.** Near every $k\notin\{0,\Pi\}$ they are Lipschitz with a constant independent of $\varepsilon$.
>
> **Proof.** By ⟨1⟩2, Lemma S and ⟨1⟩6 ⟨2⟩2, $|\partial_p\hat v^\varepsilon(p,q)|\le\frac2{|p|}\big(\hat v^\varepsilon(p,q)-\hat v^\varepsilon(0,q)\big)\le\frac{48c_1}{|p|}$ for $0<|p|\le\pi$. So $D^\varepsilon$ is Lipschitz along $p$ away from $p\in\pi\mathbb Z$, and along $q$ away from $q\in\pi\mathbb Z$. By ⟨1⟩3 and (2), $|\partial_\omega V^\varepsilon|\le\frac2{|\omega|}D^\varepsilon\le\frac{96c_1}{|\omega|}$ at fixed $\varkappa$, $0<|\omega|\le\pi$. So $D^\varepsilon$ is Lipschitz along $\omega$ away from $\omega\in2\pi\mathbb Z$, and along $\varkappa$ away from $\varkappa\in2\pi\mathbb Z$. If $p,q\notin\pi\mathbb Z$ use the directions $p$ and $q$. If exactly one of $p,q$ lies in $\pi\mathbb Z$, use the direction of the other one and $\omega$, which is not in $\pi\mathbb Z$. At $(0,\pi)$ and $(\pi,0)$ use $\omega$ and $\varkappa$, which are odd multiples of $\pi$. Two independent directions suffice.
>
> **⟨2⟩QED.** $D^\varepsilon(0)=0\le D^\varepsilon\le3c_1|K|^2$ gives equicontinuity at $0$. $D^\varepsilon(k+\Pi)=D^\varepsilon(k)$ gives it at $\Pi$.

**⟨1⟩8.** (ii) holds.

> **⟨2⟩1.** (3) holds for $c_\varepsilon$ and $D^\varepsilon$, and every sequence $\varepsilon\downarrow0$ has a subsequence along which $D^\varepsilon$ converges uniformly to a function with all properties in (ii).
>
> **Proof.** The Fourier coefficient of $V^\varepsilon$ at $z\in\mathsf L$ is $c_\varepsilon(z)$, and a constant contributes only at $z=0$. By ⟨1⟩7, (2) and the Arzelà–Ascoli theorem subsequences converge uniformly. (3) passes to the limit since $c_\varepsilon\to c$ pointwise.
>
> **⟨2⟩2.** The properties determine $D$.
>
> **Proof.** The difference of two such functions is even with vanishing Fourier coefficients on $\mathsf L\setminus0$. By the period $\Pi$ the coefficients off $\mathsf L$ vanish too. So it is constant, and it is $0$ at $k=0$.
>
> **⟨2⟩QED.** By ⟨2⟩2 the limit in ⟨2⟩1 does not depend on the subsequence. If $c|_{\mathsf L}$ is summable, then $V^\varepsilon\to V$ by dominated convergence.

**⟨1⟩9.** (iii) holds.

**Proof.** For $c_\varepsilon$, on $\varkappa=0$, $D^\varepsilon=2\int\Phi_\lambda(\omega)d\nu_0^\varepsilon(\lambda)$ by ⟨1⟩3. On $q=0$, $D^\varepsilon=\int h_r(p)d\mu^\varepsilon_\pi(r)-\int\Phi_r(p)d\mu^\varepsilon_0(r)$ by ⟨1⟩6 ⟨2⟩1, ⟨1⟩5 ⟨2⟩1 and ⟨1⟩2. Lemma S gives both monotonicities. They pass to the limit $\varepsilon\downarrow0$ and give the limits, because $1-\cos\omega\sim\frac12\omega^2$. Near $0$ one has $0\le D\le3c_1\mathsf W\le\frac34c_1|K|^2$, and $|K|^2$ is $\omega^2$ on the first ray and $2p^2$ on the second.

**⟨1⟩QED.** For (iv), if $c_1=0$ then $-c_\varepsilon(1,0)=0$ and $\hat v^\varepsilon$ is constant by (2). So $c_\varepsilon(z)=0$ for $z\ne0$, and $c=0$.

**Corollary SF2.1 (monotone dyadic ratios).** *For $l\ge0$ let $\varrho_l=D/(1-\cos\omega)$ at $\varkappa=0$, $\omega=2^{-l}$. Then $0\le\varrho_l\le\varrho_{l+1}\le1.6\,c_1$. So $\sum_l(\varrho_{l+1}-\varrho_l)\le1.6\,c_1$.*

**⟨1⟩1.** $\varrho_l\le\varrho_{l+1}$.

**Proof.** SF2(iii).

**⟨1⟩QED.** On $\varkappa=0$, $p=q=\frac\omega2$ and $\mathsf W=2(1-\cos\frac\omega2)$, while $1-\cos\omega=2(1-\cos\frac\omega2)(1+\cos\frac\omega2)$. With $D\le3c_1\mathsf W$ this gives $\varrho_l\le\frac{3c_1}{1+\cos\frac12}<1.6\,c_1$.

**Remarks.**

- *Where the diagonal reflections enter.* The upper bound rests on ⟨1⟩2 and ⟨1⟩4, thus on (C2). In a diagonal reading the row with one mark is anti-Hermitian. At second order this has a sign. DP9 of [PR166](../diagonal-propagation/stretch.md#1-dp9-gaussian-domination-at-finite-size) uses Hölder's inequality in the axis readings, which gives $D\ge0$ only.
- *Single faces.* Without (C2) at $\epsilon=0$ the measures $\mu_q$ and $\rho_\varsigma$ live on $(-1,1)$. ⟨1⟩2 and $D\ge0$ survive, because $\Phi_r\ge0$ there. The bounds in ⟨1⟩4 and ⟨1⟩5 fail to be uniform as $r\to-1$. So the upper bound is stated for blocks.
- *No long-range order of the mark.* A pair function with a positive limit along $\xi$ violates (C2). This is a property of functionals with all four reflections.

## 4. SF3. The smeared stretch at one time

**Notation.** For $j\ge1$ and **real** $\phi:\mathbb Z\to\mathbb R$ with finite support put $\nabla\phi(x)=\phi(x+1)-\phi(x)$ and
$$
 \mathsf N_j(\phi)=\sum_{x,x'}\phi(x)\phi(x')\,\check c(j,x'-x).
$$
Under (P) write $j=2i-\epsilon$ with $i\ge1$, $\epsilon\in\{0,1\}$. Then $\mathsf N_j(\phi)=\langle\theta(A)A\rangle$ for $A=\sum_x\phi(x)X_{(i,x)}$, blocks labelled by $(t,x)$, and the reflection $t\mapsto\epsilon-t$. The value $\langle\theta(A)A\rangle$ is real and $\phi$ is real, so the real part in $c$ costs nothing.

**Output SF3.** *Let $c$ obey (C). For $j\ge1$ and real $\phi$*
$$
 0\le\mathsf N_j(\phi)\le\frac{3\pi^2c_1}{2(j+1)}\Big(\frac{\|\phi\|_2^2}{j^2}+\frac{\|\nabla\phi\|_2^2}4\Big).                    \tag{4}
$$
*For real $f\in C^1_c(\mathbb R)$, $\phi_n(x)=n\,f(x/n)$ and $\tau>0$,*
$$
 \limsup_{n\to\infty}\mathsf N_{\lceil\tau n\rceil}(\phi_n)\le\frac{3\pi^2c_1}2\Big(\tau^{-3}\|f\|_{L^2}^2+\frac14\tau^{-1}\|f'\|_{L^2}^2\Big).
$$

**⟨1⟩1.** Let $C_j^\varepsilon(\varkappa)=\sum_x\check c_\varepsilon(j,x)e^{i\varkappa x}$. For $|\varkappa|\le\pi$, $0\le C_j^\varepsilon(\varkappa)\le\frac{3c_1}{2(j+1)}\big(\frac{\pi^2}{j^2}+\varkappa^2\big)$.

**Proof.** By SF2 ⟨1⟩1 $C_i^\varepsilon(\varkappa)=\int\lambda^{i-1}d\nu^\varepsilon_\varkappa$ is nonnegative and nonincreasing in $i$. By SF2 ⟨1⟩3 and (2)
$$
 2\sum_{i=1}^jC^\varepsilon_i(\varkappa)(1-\cos\omega i)\le V^\varepsilon(0,\varkappa)-V^\varepsilon(\omega,\varkappa)\le D^\varepsilon(\omega,\varkappa)\le3c_1(\omega^2+\varkappa^2).
$$
Take $\omega=\frac\pi j$. Since $\sum_{i=1}^j\cos\frac{\pi i}j=-1$, the left side is at least $2(j+1)C_j^\varepsilon(\varkappa)$.

**⟨1⟩2.** (4) holds.

**Proof.** Let $\hat\phi(\varkappa)=\sum\phi(x)e^{i\varkappa x}$. For $c_\varepsilon$ the form is $\int_{-\pi}^\pi|\hat\phi(\varkappa)|^2C_j^\varepsilon(\varkappa)\frac{d\varkappa}{2\pi}$. Use ⟨1⟩1, $|\varkappa|\le\frac\pi2|1-e^{i\varkappa}|$ and $\int|1-e^{i\varkappa}|^2|\hat\phi|^2\frac{d\varkappa}{2\pi}=\|\nabla\phi\|_2^2$. The sum defining $\mathsf N_j(\phi)$ is finite, so let $\varepsilon\downarrow0$.

**⟨1⟩QED.** $n^{-3}\|\phi_n\|_2^2\to\|f\|_{L^2}^2$ and $n^{-1}\|\nabla\phi_n\|_2^2\to\|f'\|_{L^2}^2$. Insert $j=\lceil\tau n\rceil$ in (4).

The exponents of $\tau$ are those of a field of weight two smeared at one time. This is a bound. Whether the limit is nonzero is the question of the coefficient $\beta$ in [SF4](scaling.md#1-the-statement).
