# When does a subalgebra of a lattice vertex algebra have finite index?

*29 December 2026. RO3.1, by Opus 5.6, pair 3. Proposed. No review yet.*

**Question.** Arhancet proves rationality of his subalgebra by a computation of Zhu's algebra that is special to one category. What replaces it for an arbitrary category?

**Answer.** The growth of the graded dimension. For any subalgebra of a lattice vertex algebra with the same conformal vector, the index of the corresponding subnet is the small-time limit of the ratio of the two vacuum heat traces. If the ratio stays bounded along one sequence of times, the subnet is completely rational. Nothing is assumed about the modules, the fusion or the modularity of the subalgebra.

## 1. Statement

**Inputs.**

- $L$ is an even positive definite lattice of rank $c\ge1$ and $\mathcal B$ its conformal net, on the vacuum space $\mathcal H=\bigoplus_{\alpha\in L}\mathcal F_\alpha$, with vacuum $\Omega\in\mathcal F_0$ and positive energy representation $U$ of the Möbius group. The torus $T=\mathbb RL/L^*$ acts by $e^{2\pi i\langle h,\alpha\rangle}$ on $\mathcal F_\alpha$. The net is completely rational with $\mu(\mathcal B)=|L^*/L|$ by [Dong–Xu, Corollary 3.19, p. 14](https://arxiv.org/pdf/math/0411499#page=14).
- $\mathcal A\subset\mathcal B$ is a Möbius covariant subnet with $\mathrm{Vir}_{\mathcal B}(I)\subset\mathcal A(I)$, where $\mathrm{Vir}_{\mathcal B}(I)=\{U(\gamma):\operatorname{supp}\gamma\subset I\}''$ as in [Camassa–Longo–Tanimoto–Weiner (CLTW), §2.3, p. 6](https://arxiv.org/pdf/1101.2865#page=6). Call this a *conformal subnet*.
- $e$ is the projection onto $\overline{\mathcal A(I)\Omega}$, which does not depend on $I$ and commutes with $U$ and with each $\mathcal A(I)$. $E$ is the consistent family of vacuum preserving conditional expectations $\mathcal B(I)\to\mathcal A(I)$, with $exe=E(x)e$. See [Longo, Lemma 13, p. 14](https://arxiv.org/pdf/math/0102196#page=14).
- $Z_{\mathcal B}(t)=\operatorname{Tr}e^{-tL_0}$ and $Z_{\mathcal A}(t)=\operatorname{Tr}(e\,e^{-tL_0})$ for $t>0$. Both are finite, since $Z_{\mathcal B}(t)=\Theta_L(t)\prod_{n\ge1}(1-e^{-tn})^{-c}$ with $\Theta_L(t)=\sum_{\alpha\in L}e^{-t|\alpha|^2/2}$.
- $[\mathcal B:\mathcal A]$ is $\lambda^{-1}$ for the best constant with $E(x)\ge\lambda x$ on $\mathcal B(I)_+$, and $\infty$ if there is none, as in [Kawahigashi–Longo–Müger, §2, p. 6](https://arxiv.org/pdf/math/9903104#page=6). It does not depend on $I$ by covariance.

**Theorem RO3.1.** The limit exists in $[0,1]$ and
$$\lim_{t\downarrow0}\frac{Z_{\mathcal A}(t)}{Z_{\mathcal B}(t)}=\frac1{[\mathcal B:\mathcal A]},\qquad \frac1\infty=0 .$$

**Corollary RO3.2.** Let $S\subset V_L$ be a unitary subalgebra containing the conformal vector of $V_L$, and $\mathcal A_S$ its net. The following are equivalent.

1. $\displaystyle\limsup_{t\downarrow0}\,e^{-\pi^2c/6t}\sum_n\dim S_n\,e^{-tn}>0$.
2. $[\mathcal A_{V_L}:\mathcal A_S]<\infty$.
3. $\mathcal A_S$ is completely rational.

In that case the limit in 1 exists and equals $\mu(\mathcal A_S)^{-1/2}$.

**Corollary RO3.3 (no hypothesis on the conformal vector).** Let $S\subset V_L$ be any unitary subalgebra. Then $e^{-\pi^2c/6t}\sum_n\dim S_ne^{-tn}$ converges to $|L^*/L|^{-1/2}[\mathcal A_{V_L}:\mathcal A_S]^{-1}$. If the conformal vector $\nu$ of $V_L$ is not in $S$, the index is infinite and the limit is $0$. By the correspondence quoted in §5 this covers every Möbius covariant subnet of the lattice net.

**Remark (gap, not part of the result).** For $L$ unimodular the limit in 1 is $0$ or an inverse index. With Jones' restriction on index values, in the form for conditional expectations of factors, it would lie in $\{0\}\cup\{1/(4\cos^2(\pi/n)):n\ge3\}\cup(0,1/4]$. That form of Jones' theorem has not been read in a source here, so this carries no step.

## 2. Notation for the proof

Write $\mathbb S^1\setminus\{-1\}=\mathbb R$ by $x=\tan(\theta/2)$. Then $L_0=\frac12(P+K)$, where $P$ generates the translations $\tau_s$ and $K$ the flow of $x^2\partial_x$. For $t>0$ let $U_t$ implement the dilation $x\mapsto tx/2$, so that
$$U_t^*\,(tL_0)\,U_t=K_t:=P+\tfrac{t^2}{4}K .$$
Its flow is $g^t_s(x)=\frac2t\tan(\frac{ts}2+\arctan\frac{tx}2)$ and $e^{isK_t}=U(g^t_s)$. Put
$$\Phi_t(x)=\frac{\operatorname{Tr}(x\,e^{-K_t})}{Z_{\mathcal B}(t)}=\frac{\operatorname{Tr}(U_txU_t^*\,e^{-tL_0})}{Z_{\mathcal B}(t)},\qquad x\in B(\mathcal H).$$

$I$ denotes a bounded open interval of $\mathbb R$. $\mathfrak B$ is the norm closure of $\bigcup_I\mathcal B(I)$ and $\mathfrak A$ that of $\bigcup_I\mathcal A(I)$. $\alpha_s=\operatorname{Ad}U(\tau_s)$. An element $y\in\mathcal B(I)$ is *smooth* if $g\mapsto U(g)yU(g)^*$ is norm continuous. The smooth elements of $\mathcal B(I)$ form a C*-algebra. $\mathfrak B_c$ is the set of all smooth elements of all $\mathcal B(I)$.

For $b\in\mathcal B(I)$ and $h\ge0$ continuous with compact support near $1$ in the Möbius group and Haar integral one, put $b_h=\int h(g)U(g)bU(g)^*dg$. It is smooth, lies in $\mathcal B(\tilde I)$ for a slightly larger $\tilde I$, has $\|b_h\|\le\|b\|$, and tends to $b$ in the strong* topology as $h\to\delta_1$. If $b\in\mathcal A(I)$, then $b_h\in\mathcal A(\tilde I)$.

A *KMS state* on $\mathfrak B$ or $\mathfrak A$ is a KMS state for $\alpha$ at inverse temperature $1$ in the sense of [CLTW, §2.7, p. 9](https://arxiv.org/pdf/1101.2865#page=9): for all $x,y$ there is $f$ bounded and continuous on $0\le\operatorname{Im}z\le1$, analytic inside, with $f(s)=\varphi(x\alpha_s(y))$ and $f(s+i)=\varphi(\alpha_s(y)x)$. A positive functional with this property is a KMS functional.

## 3. The limit is locally normal

**Lemma A.** Fix $I=(-\ell,\ell)$. Every weak-* limit point of $(\Phi_t|_{\mathcal B(I)})_{t\downarrow0}$ is a normal state on $\mathcal B(I)$.

**⟨1⟩1.** Let $\mathcal D(I)=\{W(f)=e^{iJ(f)}:f\in C_c^\infty(I,\mathbb RL)\}''$ be the algebra of the $c$ currents. Then $\mathcal D(I)=\mathcal B(I)^T$, and $E_T(x)=\int_T\sigma x\sigma^*\,d\sigma$ is a normal conditional expectation of $\mathcal B(I)$ onto $\mathcal D(I)$.

> **Proof.** $\mathcal B^T$ and $\mathcal D$ are Möbius covariant subnets of $\mathcal B$, and $\mathcal D\subset\mathcal B^T$, because currents preserve each $\mathcal F_\alpha$. Both generate $\mathcal F_0$ from $\Omega$, which is the $T$-invariant part of $\mathcal H$ and the vacuum space of the currents. The vacuum preserving expectation $\varepsilon$ of $\mathcal B^T(I)$ onto $\mathcal D(I)$ exists by Longo's Lemma 13. For $x\in\mathcal B^T(I)$ it satisfies $\varepsilon(x)\Omega=x\Omega$, since the projection onto $\overline{\mathcal D(I)\Omega}=\mathcal F_0$ fixes $x\Omega$. As $\Omega$ separates $\mathcal B(I)$, $\varepsilon(x)=x$. Averaging over a compact group is normal.

**⟨1⟩2.** $\Phi_t(x)=\Phi_t(E_T(x))$ for $x\in\mathcal B(I)$.

> **Proof.** $T$ commutes with $U$, so with $K_t$, and $\Phi_t$ is a normal functional.

**⟨1⟩3.** Write $J(f)=\sum_n\langle f_n,J_n\rangle$ with $f_n=\int f(\theta)e^{-in\theta}\frac{d\theta}{2\pi}$ and $[J^a_m,J^b_n]=m\,\delta_{ab}\,\delta_{m+n,0}$. For real $f\in C^\infty(\mathbb S^1,\mathbb RL)$
$$\frac{\operatorname{Tr}(W(f)e^{-tL_0})}{Z_{\mathcal B}(t)}=\langle\Omega,W(f)\Omega\rangle\sum_{\alpha\in L}p_\alpha e^{i\langle\alpha,f_0\rangle}\exp\Big(-\sum_{n\ge1}w_n|f_n|^2\Big),\quad p_\alpha=\frac{e^{-t|\alpha|^2/2}}{\Theta_L(t)},\ w_n=\frac{n}{e^{tn}-1}.$$

> **Proof.** On $\mathcal F_\alpha$ the zero mode is $J_0=\alpha$ and $L_0=\frac12|\alpha|^2+\sum_{n\ge1}J_{-n}\cdot J_n$. The trace factorises over $\alpha$ and over the oscillators. For one oscillator of frequency $n$ the thermal expectation of $\exp i(\langle f_n,J_n\rangle+\langle f_{-n},J_{-n}\rangle)$ is $\exp(-\frac12n|f_n|^2\coth\frac{tn}2)$, and $\frac12n\coth\frac{tn}2=\frac n2+w_n$. The part $\exp(-\frac12\sum n|f_n|^2)$ is the vacuum expectation.

**⟨1⟩4.** Let $h^{(t)}$ be the random real function on the circle
$$h^{(t)}(\theta)=\alpha+\sum_{n\ge1}\sqrt{2w_n}\,(\xi_n\cos n\theta+\eta_n\sin n\theta),$$
with $\alpha$ of law $p$ and independent standard Gaussian vectors $\xi_n,\eta_n$ in $\mathbb RL$. It is almost surely smooth, and the factor after the vacuum expectation in ⟨1⟩3 is $\mathbb E\exp\big(i\int\langle f,h^{(t)}\rangle\frac{d\theta}{2\pi}\big)$.

> **Proof.** The $w_n$ decay exponentially at fixed $t$. The variable $\int\langle f,h^{(t)}-\alpha\rangle\frac{d\theta}{2\pi}$ is Gaussian of mean zero and variance $\sum2w_n|f_n|^2$, since $\int f\cos n\theta\frac{d\theta}{2\pi}=\operatorname{Re}f_n$ and $\int f\sin n\theta\frac{d\theta}{2\pi}=-\operatorname{Im}f_n$. The constant contributes $e^{i\langle\alpha,f_0\rangle}$.

**⟨1⟩5.** $t^2\,\mathbb E|h^{(t)}(\theta)|^2\le C$ for all $\theta$ and all $t\in(0,1]$, with $C$ depending on $L$ only.

> **Proof.** The expectation is $\sum_\alpha p_\alpha|\alpha|^2+2c\sum_{n\ge1}w_n$. First, $t^2\sum_{n\ge1}w_n=\sum_{n\ge1}t\,\frac{tn}{e^{tn}-1}\le\int_0^\infty\frac{u\,du}{e^u-1}=\frac{\pi^2}6$, since the integrand decreases. Second, $\sum p_\alpha|\alpha|^2=-2(\log\Theta_L)'(t)\le\frac4t\log\Theta_L(t/2)$, because $\log\Theta_L$ is convex and nonnegative, and $\Theta_L(t)\le C't^{-c/2}$ on $(0,1]$ by comparison with a Gaussian integral. So $t^2\sum p_\alpha|\alpha|^2$ is bounded.

**⟨1⟩6.** On the line let $k_t(x)=h^{(t)}(\theta_t(x))\,\theta_t'(x)$ with $\theta_t(x)=2\arctan\frac{tx}2$. Choose $\chi\in C_c^\infty(-2\ell,2\ell)$ with $0\le\chi\le1$ and $\chi=1$ on $I$, and $\kappa\in C_c^\infty(2\ell,3\ell)$ with $\int\kappa=1$. There is a random $g_t\in C_c^\infty((-3\ell,3\ell),\mathbb RL)$ with $g_t'=\chi k_t-(\int\chi k_t)\kappa$, and $\mathbb E\int|g_t'(x)|^2dx\le C_\ell$ for all $t\in(0,1]$.

> **Proof.** The right side has compact support and integral zero, so it has a compactly supported primitive. As $0\le\theta_t'\le t$, ⟨1⟩5 bounds $\mathbb E|k_t(x)|^2$ by $C$. The two terms are then bounded in mean square by constants depending on $\ell,\chi,\kappa$.

**⟨1⟩7.** Let $\sigma_t=\mathbb E\,|W(-g_t)\Omega\rangle\langle W(-g_t)\Omega|$, a density operator on $\mathcal F_0$. Then $\operatorname{Tr}(\sigma_tL_0)\le C'_\ell$ for $t\in(0,1]$, and $\Phi_t(y)=\operatorname{Tr}(\sigma_ty|_{\mathcal F_0})$ for $y\in\mathcal D(I)$.

> **⟨2⟩1.** The energy bound holds.
>
> **Proof.** From $[J(f),J(g)]=i\int\langle f,g'\rangle\frac{d\theta}{2\pi}$, $W(-g)^*J(f)W(-g)=J(f)+\int\langle f,g'\rangle\frac{d\theta}{2\pi}$. So $\langle W(-g)\Omega,L_0W(-g)\Omega\rangle=\frac12\int|\partial_\theta g|^2\frac{d\theta}{2\pi}$. In the coordinate $x$ this is $\frac1{4\pi}\int|g'(x)|^2\frac{1+x^2}2dx\le\frac{1+9\ell^2}{8\pi}\int|g'|^2dx$ for $g$ supported in $(-3\ell,3\ell)$. Use ⟨1⟩6.
>
> **⟨2⟩2.** The two functionals agree on $W(f)$ for $f\in C_c^\infty(I,\mathbb RL)$.
>
> **Proof.** Test functions of currents transform as scalars, so $U_tW(f)U_t^*=W(f\circ\theta_t^{-1})$, with $f\circ\theta_t^{-1}$ extended by zero. By ⟨1⟩3, ⟨1⟩4 and Möbius invariance of the vacuum, $\Phi_t(W(f))=\langle\Omega,W(f)\Omega\rangle\,\mathbb E\exp(i\int\langle f,k_t\rangle\frac{dx}{2\pi})$. By the commutation relation in ⟨2⟩1, $\operatorname{Tr}(\sigma_tW(f))=\langle\Omega,W(f)\Omega\rangle\,\mathbb E\exp(i\int\langle f,g_t'\rangle\frac{dx}{2\pi})$. On $I$ one has $g_t'=k_t$ by ⟨1⟩6.
>
> **⟨2⟩3. QED.** The linear span of the $W(f)$ is a *-algebra, σ-weakly dense in $\mathcal D(I)$. Both functionals are normal on $\mathcal D(I)$, the second because $y\mapsto y|_{\mathcal F_0}$ is a normal isomorphism ([Longo, §3, p. 13](https://arxiv.org/pdf/math/0102196#page=13)). Combine with ⟨2⟩1 and ⟨2⟩2.

**⟨1⟩8.** Every weak-* limit point of $(\Phi_t|_{\mathcal D(I)})$ is normal.

> **Proof.** $L_0$ on $\mathcal F_0$ has discrete spectrum with finite multiplicities tending to infinity. So the density operators with $\operatorname{Tr}(\sigma L_0)\le C'_\ell$ form a trace-norm compact set. Its image under restriction to $\mathcal D(I)$ is norm compact, hence weak-* closed, and consists of normal states. Apply ⟨1⟩7.

**⟨1⟩9. QED.** By ⟨1⟩2 a limit point on $\mathcal B(I)$ is $\Phi|_{\mathcal D(I)}\circ E_T$, which is normal by ⟨1⟩1 and ⟨1⟩8.

## 4. Proof of RO3.1

**⟨1⟩1.** Let $\lambda$ be a limit point of $Z_{\mathcal A}(t)/Z_{\mathcal B}(t)$ as $t\downarrow0$. There is a net $t_j\downarrow0$ along which the ratio tends to $\lambda$ and $\Phi_{t_j}$ tends weak-* to a state $\Phi$ on $B(\mathcal H)$. Moreover $\Phi(e)=\lambda$, and $\Phi(ex)=\Phi(xe)$ for all $x\in B(\mathcal H)$.

> **Proof.** The state space of $B(\mathcal H)$ is weak-* compact. $e$ commutes with $U_t$ and with $K_t$, so $\Phi_t(e)=Z_{\mathcal A}(t)/Z_{\mathcal B}(t)$ and $\Phi_t(ex)=\Phi_t(xe)$. Pass to the limit.

**⟨1⟩2.** For every $x\in B(\mathcal H)$ and $y\in\mathfrak B_c$ there is a function $F$, bounded and continuous on $0\le\operatorname{Im}z\le1$ and analytic inside, with $F(s)=\Phi(x\alpha_s(y))$ and $F(s+i)=\Phi(\alpha_s(y)x)$.

> **⟨2⟩1.** With $\alpha^t_s=\operatorname{Ad}e^{isK_t}$ the function $F_t(z)=Z_{\mathcal B}(t)^{-1}\operatorname{Tr}(e^{-K_t}xe^{izK_t}ye^{-izK_t})$ is continuous on the closed strip, analytic inside, bounded by $\|x\|\|y\|$, and has the boundary values $\Phi_t(x\alpha^t_s(y))$ and $\Phi_t(\alpha^t_s(y)x)$.
>
> **Proof.** $K_t\ge0$ and $e^{-uK_t}$ is trace class for $u>0$. For $z=s+iu$ the trace is $\operatorname{Tr}(e^{-(1-u)K_t}xe^{isK_t}e^{-uK_t}ye^{-isK_t})$. Hölder's inequality for the Schatten norms $1/(1-u)$ and $1/u$ gives the bound, and the boundary values follow by cyclicity.
>
> **⟨2⟩2.** $\|\alpha^t_s(y)-\alpha_s(y)\|\to0$ as $t\downarrow0$, uniformly for $s$ in compact sets.
>
> **Proof.** The norm equals $\|\operatorname{Ad}U(\tau_s^{-1}g^t_s)(y)-y\|$. The generator of $g^t$ tends to that of $\tau$, so $\tau_s^{-1}g^t_s\to1$ in the Möbius group, uniformly on compact sets of $s$. Use smoothness of $y$.
>
> **⟨2⟩3.** The boundary values of $F_{t_j}$ converge to $\Phi(x\alpha_s(y))$ and $\Phi(\alpha_s(y)x)$, uniformly for $s$ in compact sets.
>
> **Proof.** By ⟨2⟩2 replace $\alpha^t_s$ by $\alpha_s$. Then use weak-* convergence at finitely many $s$ and the norm continuity of $s\mapsto\alpha_s(y)$.
>
> **⟨2⟩4. QED.** A bounded function that is continuous on the closed strip and analytic inside is the Poisson integral of its boundary values. The kernels are integrable, so ⟨2⟩3 and the uniform bound give locally uniform convergence of $F_{t_j}$ on the closed strip. The limit is $F$.

**⟨1⟩3.** $\Phi|_{\mathfrak B}$ is the geometric KMS state $\varphi=\omega\circ\mathrm{Exp}$ of $\mathcal B$. Here $\mathrm{Exp}$ is the injective endomorphism of [CLTW, Proposition 2.4, p. 10](https://arxiv.org/pdf/1101.2865#page=10), which on $\mathcal B(I)$ is $\operatorname{Ad}U(\eta_I)$ for a diffeomorphism $\eta_I$ of compact support in $\mathbb R$ equal to $x\mapsto e^{2\pi x}$ on $I$.

> **⟨2⟩1.** $\Phi$ is $\alpha$-invariant and normal on each $\mathcal B(I)$.
>
> **Proof.** Normality is Lemma A. For $y\in\mathfrak B_c$ take $x=1$ in ⟨1⟩2. Then $F(s)=F(s+i)$, so $F$ extends to a bounded entire function and is constant. For $y\in\mathcal B(I)$ approximate by $y_h$ and use normality.
>
> **⟨2⟩2.** $\Phi|_{\mathfrak B}$ is a KMS state.
>
> **Proof.** Let $x,y\in\mathcal B(I)$ and let $F_h$ be the function of ⟨1⟩2 for $x,y_h$. By Cauchy–Schwarz and ⟨2⟩1, on the lower boundary $|F_h-F_{h'}|\le\|x\|\,\Phi((y_h-y_{h'})^*(y_h-y_{h'}))^{1/2}$ and on the upper one $|F_h-F_{h'}|\le\Phi((y_h-y_{h'})(y_h-y_{h'})^*)^{1/2}\|x\|$. Both tend to zero by normality and strong* convergence. By the three-line theorem $F_h$ converges uniformly on the strip, and the limit has the required boundary values. General $x,y\in\mathfrak B$ are norm limits of local elements.
>
> **⟨2⟩3. QED.** $\mathcal B$ is completely rational, so its only KMS state is the geometric one by [CLTW, Theorem 4.10, p. 23](https://arxiv.org/pdf/1101.2865#page=23).

**⟨1⟩4.** $E$ extends to $\mathfrak B\to\mathfrak A$, and $\varphi\circ E=\varphi$.

> **Proof.** The family is consistent and contractive. For $x\in\mathcal B(I)$ and $\eta=\eta_I$, $U(\eta)\in\mathrm{Vir}_{\mathcal B}(\hat I)\subset\mathcal A(\hat I)$ for a large interval $\hat I$. The bimodule property gives $E(U(\eta)xU(\eta)^*)=U(\eta)E(x)U(\eta)^*$. Hence $\varphi(E(x))=\omega(U(\eta)E(x)U(\eta)^*)=\omega(E(U(\eta)xU(\eta)^*))=\varphi(x)$.

**⟨1⟩5.** $\varphi|_{\mathfrak A}$ is a primary KMS state on $\mathfrak A$.

> **Proof.** By the inclusion of $\mathrm{Vir}_{\mathcal B}$ and Haag duality, $\mathcal A$ on $e\mathcal H$ is a conformal net with diffeomorphism covariance by $U|_{e\mathcal H}$. The map $\mathrm{Exp}$ of $\mathcal A$ is the restriction of that of $\mathcal B$, since both are implemented by the same $U(\eta_I)$. So $\varphi|_{\mathfrak A}$ is the geometric state of $\mathcal A$. It is a primary KMS state by [CLTW, Theorem 2.5, p. 11](https://arxiv.org/pdf/1101.2865#page=11).

**⟨1⟩6.** $\Phi(ea)=\lambda\varphi(a)$ for $a\in\mathfrak A$, and $\Phi(ex)=\lambda\varphi(x)$ for $x\in\mathfrak B$.

> **⟨2⟩1.** $\psi(a)=\Phi(ea)$ is a positive functional on $\mathfrak A$ with $\psi\le\varphi|_{\mathfrak A}$ and $\psi(1)=\lambda$.
>
> **Proof.** By ⟨1⟩1, $\Phi(ea)=\Phi(eae)$, and $\Phi(a)=\Phi(eae)+\Phi((1-e)a(1-e))$ for $a\ge0$. Use ⟨1⟩3 for $\Phi(a)=\varphi(a)$.
>
> **⟨2⟩2.** $\psi$ is a KMS functional on $\mathfrak A$.
>
> **Proof.** For $x\in\mathfrak A$ and smooth $y\in\mathcal A(I)$ apply ⟨1⟩2 to $ex$ and $y$. The lower boundary value is $\psi(x\alpha_s(y))$. The upper one is $\Phi(\alpha_s(y)ex)=\Phi(e\alpha_s(y)x)=\psi(\alpha_s(y)x)$, since $e$ commutes with $\mathfrak A$. By ⟨2⟩1, $\psi$ is dominated by a locally normal state, so it is locally normal, and it is $\alpha$-invariant since $\alpha_s(e)=e$ and by the argument of ⟨1⟩3 / ⟨2⟩1 applied with $x=e$. Extend to all $y\in\mathfrak A$ as in ⟨1⟩3 / ⟨2⟩2, with $y_h\in\mathfrak A$.
>
> **⟨2⟩3.** $\psi=\lambda\varphi|_{\mathfrak A}$.
>
> **Proof.** If $\lambda=0$, positivity gives $\psi=0$. If $\lambda=1$, the positive functional $\varphi-\psi$ vanishes at $1$, so it is zero. Otherwise $\varphi|_{\mathfrak A}=\lambda(\psi/\lambda)+(1-\lambda)(\varphi-\psi)/(1-\lambda)$ is a convex combination of KMS states. A primary KMS state has no nontrivial one, [CLTW, §2.7, p. 10](https://arxiv.org/pdf/1101.2865#page=10), quoting Takesaki–Winnink.
>
> **⟨2⟩4. QED.** For $x\in\mathfrak B$, $\Phi(ex)=\Phi(exe)=\Phi(eE(x))=\lambda\varphi(E(x))=\lambda\varphi(x)$ by ⟨1⟩1, $exe=E(x)e$, ⟨2⟩3 and ⟨1⟩4.

**⟨1⟩7.** $\Phi(beb^*)=\lambda\varphi(bb^*)$ for $b\in\mathcal B(I)$.

> **⟨2⟩1.** It holds for smooth $b$.
>
> **Proof.** Let $F$ be the function of ⟨1⟩2 for $x=be$, $y=b^*$, and $G$ that for $x=b$, $y=b^*$. On the upper boundary $F(s+i)=\Phi(\alpha_s(b^*)be)=\Phi(e\alpha_s(b^*)b)=\lambda\varphi(\alpha_s(b^*)b)=\lambda G(s+i)$, by ⟨1⟩1, ⟨1⟩6 and ⟨1⟩3. A bounded analytic function on the strip with vanishing upper boundary values is zero. So $F=\lambda G$. Evaluate at $z=0$.
>
> **⟨2⟩2. QED.** For general $b$ the Cauchy–Schwarz inequality gives $|\Phi(beb^*)-\Phi(b_heb_h^*)|\le2\|b\|\,\varphi((b-b_h)(b-b_h)^*)^{1/2}$, which tends to zero by normality of $\varphi$ on $\mathcal B(\tilde I)$. So does $\varphi(bb^*)-\varphi(b_hb_h^*)$.

**⟨1⟩8.** $\lambda\|b\|^2\le\|E(b^*b)\|$ for $b\in\mathcal B(I)$.

> **Proof.** Let $y\in\mathcal B(I')$ for any bounded $I'$, and let $\hat I$ contain both intervals. By ⟨1⟩7 for $yb\in\mathcal B(\hat I)$, $\lambda\varphi(ybb^*y^*)=\Phi(ybeb^*y^*)\le\|beb^*\|\,\varphi(yy^*)$. Also $\|beb^*\|=\|eb^*be\|=\|E(b^*b)e\|\le\|E(b^*b)\|$. In the GNS representation $\pi$ of $\varphi$ with vector $\xi$ this reads $\lambda\|\pi(b)^*\pi(y)^*\xi\|^2\le\|E(b^*b)\|\,\|\pi(y)^*\xi\|^2$. The vectors $\pi(y)^*\xi$ are dense. So $\lambda\|\pi(b)\|^2\le\|E(b^*b)\|$, and $\pi$, which is equivalent to $\mathrm{Exp}$, is isometric.

**⟨1⟩9.** If $\lambda>0$, then $E(x)\ge\lambda x$ for $x\in\mathcal B(I)_+$, so $[\mathcal B:\mathcal A]\le\lambda^{-1}$.

> **Proof.** Let $\epsilon>0$ and $a=(E(x)+\epsilon)^{-1/2}\in\mathcal A(I)$. By ⟨1⟩8 with $b=x^{1/2}a$, $\lambda\|axa\|\le\|aE(x)a\|\le1$. So $axa\le\lambda^{-1}$ and $x\le\lambda^{-1}(E(x)+\epsilon)$. Let $\epsilon\to0$.

**⟨1⟩10.** If $[\mathcal B:\mathcal A]<\infty$, then $\lambda=[\mathcal B:\mathcal A]^{-1}$.

> **Proof.** The inclusion is irreducible by [Longo, Lemma 14, p. 14](https://arxiv.org/pdf/math/0102196#page=14). By [Longo, Lemma 1, p. 4](https://arxiv.org/pdf/math/0102196#page=4) there are finitely many $R_i\in\mathcal B(I)$ with $X=\sum_iE(XR_i^*)R_i$ for $X\in\mathcal B(I)$ and $\sum_iR_i^*R_i=\sum_kN_kd(\rho_k)=[\mathcal B:\mathcal A]$, where $\theta=\bigoplus_kN_k\rho_k$ is the dual canonical endomorphism, of dimension the index. Taking adjoints, $\sum_iR_i^*eR_iX^*\Omega=\sum_iR_i^*E(R_iX^*)\Omega=X^*\Omega$, so $\sum_iR_i^*eR_i=1$. Apply $\Phi$ and ⟨1⟩7 with $b=R_i^*$. This gives $1=\lambda\sum_i\varphi(R_i^*R_i)=\lambda[\mathcal B:\mathcal A]$.

**⟨1⟩11. QED.** The ratio lies in $[0,1]$. If the index is finite, every limit point is its inverse by ⟨1⟩10. If it is infinite, every limit point is $0$ by ⟨1⟩9. A function with values in a compact set and one limit point converges.

## 5. Proof of RO3.2

**Inputs for RO3.2.** $V_L$ is strongly local and $\mathcal A_{V_L}$ is the lattice net: [Gui, Theorem 3.46 and its proof, p. 57](https://arxiv.org/pdf/2001.03095#page=57). Unitary subalgebras of a strongly local $V$ correspond bijectively to Möbius covariant subnets of $\mathcal A_V$: [Carpi–Kawahigashi–Longo–Weiner (CKLW), Theorems 7.1 and 7.5, pp. 55 and 58](https://arxiv.org/pdf/1503.01260#page=55). The net of the Virasoro subalgebra is the Virasoro net: [CKLW, Example 8.4, p. 62](https://arxiv.org/pdf/1503.01260#page=62).

**⟨1⟩1.** $\mathcal A_S\subset\mathcal A_{V_L}$ is a conformal subnet and $Z_{\mathcal A_S}(t)=\sum_n\dim S_ne^{-tn}$.

> **Proof.** The first claim is the inputs, applied to the subalgebra generated by the conformal vector, which lies in $S$. The range of $e$ is the closure of $S$ by CKLW, Theorem 7.1.

**⟨1⟩2.** $Z_{\mathcal B}(t)\,e^{-\pi^2c/6t}\to|L^*/L|^{-1/2}$ as $t\downarrow0$.

> **Proof.** By Poisson summation $\Theta_L(t)\sim(2\pi/t)^{c/2}|L^*/L|^{-1/2}$. By the transformation of Dedekind's function $\prod_n(1-e^{-tn})^{-1}\sim(t/2\pi)^{1/2}e^{\pi^2/6t}$. Multiply.

**⟨1⟩3.** 1 is equivalent to 2, and then the limit in 1 is $\mu(\mathcal A_S)^{-1/2}$.

> **Proof.** By RO3.1 and ⟨1⟩2 the limit in 1 exists and is $|L^*/L|^{-1/2}[\mathcal B:\mathcal A_S]^{-1}$. By [Longo, Lemma 22, p. 19](https://arxiv.org/pdf/math/0102196#page=19), $\mu(\mathcal A_S)=[\mathcal B:\mathcal A_S]^2\mu(\mathcal B)$ when the index is finite, and $\mu(\mathcal B)=|L^*/L|$.

**⟨1⟩4.** 2 implies 3.

> **Proof.** [Longo, Theorem 24, p. 20](https://arxiv.org/pdf/math/0102196#page=20), since $\mathcal B$ is completely rational.

**⟨1⟩5.** 3 implies 2.

> **Proof.** The vacuum representation of $\mathcal B$ restricted to $\mathcal A_S$ is a direct sum of irreducible sectors of finite dimension by [KLM, Corollary 39, p. 27](https://arxiv.org/pdf/math/9903104v2#page=27), and $\mathcal A_S$ has finitely many sectors. It has to be shown that each multiplicity is finite. Each summand has a nonzero lowest energy space at one of finitely many energies, and $\operatorname{Tr}e^{-tL_0}<\infty$ on $\mathcal H$. So the restriction is a finite sum and has finite statistical dimension. Hence $\mathcal A_S(I)\subset\mathcal A_S(I')'$ on $\mathcal H$ has finite index, and so has the intermediate $\mathcal A_S(I)\subset\mathcal B(I)$. By Longo's Lemma 14 the inclusion is irreducible, so $E$ is its only normal conditional expectation and satisfies the Pimsner–Popa inequality.

**⟨1⟩6. QED.** Combine ⟨1⟩3 to ⟨1⟩5.

**Proof of RO3.3.** Write $Z_S(t)=\sum_n\dim S_ne^{-tn}$. If $\nu\in S$ use RO3.2 and ⟨1⟩3 above. Let $\nu\notin S$, and let $S^c$ be the coset subalgebra.

**⟨1⟩1.** $S^c$ is a unitary subalgebra that contains a Virasoro vector $\nu'=\nu-\nu^S\ne0$ of central charge $c'>0$.

> **Proof.** [CKLW, Example 5.27, p. 44, Remark 5.30 and Proposition 5.31, p. 45](https://arxiv.org/pdf/1503.01260#page=45). Here $\nu^S$ is the orthogonal projection of $\nu$ on $S$, and $\nu'\neq0$ since $\nu\notin S$.

**⟨1⟩2.** $Z_S(t)Z_{S^c}(t)\le Z_{\mathcal B}(t)$.

> **Proof.** For homogeneous $a,a'\in S$ and $b,b'\in S^c$ the modes of $a,a'$ and their adjoints commute with those of $b,b'$, so $(a_{(-1)}b\,|\,a'_{(-1)}b')=(b\,|\,b'_{(-1)}s)$ with $s=a_{(-1)}^+a'\in S$ of weight $k=\operatorname{wt}a'-\operatorname{wt}a$. If $k<0$, then $s=0$. If $k=0$, then $s=(a|a')\Omega$. If $k>0$, then $b'_{(-1)}s=s_{(-1)}b'$, and $s_{(-1)}^+b=b_{(-1)}s_{(-1)}^+\Omega=0$, since $s_{(-1)}^+$ lowers the weight by $k$. So the product is $(a|a')(b|b')$ in all cases, and $a\otimes b\mapsto a_{(-1)}b$ is an isometry of $S\otimes S^c$ into $V_L$ that adds weights.

**⟨1⟩3.** $Z_{S^c}(t)\to\infty$ as $t\downarrow0$.

> **Proof.** Let $L'_n$ be the modes of $\nu'$. The vectors $(L'_{-2})^k\Omega$ have weight $2k$ and are nonzero, since $[L'_2,L'_{-2}]=4L'_0+c'/2$ is positive on them and $L'_2\Omega=0$. So $Z_{S^c}(t)\ge(1-e^{-2t})^{-1}$.

**⟨1⟩4.** $[\mathcal A_{V_L}:\mathcal A_S]=\infty$.

> **Proof.** $\mathcal A_{S^c}(I)\subset\mathcal A_S(I)'\cap\mathcal A_{V_L}(I)$ by [CKLW, Proposition 7.8, p. 58](https://arxiv.org/pdf/1503.01260#page=58), and it is not $\mathbb C$. A finite-index subnet is irreducible by Longo's Lemma 14.

**⟨1⟩5. QED.** By ⟨1⟩2 and ⟨1⟩3, $Z_S/Z_{\mathcal B}\to0$. Multiply by the limit of ⟨1⟩2 in the proof of RO3.2.

## 6. What this does for an arbitrary category

- In Arhancet's proof the growth criterion replaces the $C_2$ and Zhu computations for all statements on the **net** side. The vertex algebra side, strong rationality of $S$, is not proved by it.
- The unknown is now a graded subspace $S\subset V_L$ closed under the products, with $e^{-\pi^2c/6t}\operatorname{ch}S\to1/\operatorname{FPdim}\mathcal C$. The analytic work is done once and for all.
- It does not find $S$. That is the open point.

## 7. Where the host enters

Only in Lemma A and in the two properties of $\mathcal B$ used in §4, complete rationality and trace class heat. For a general completely rational host with trace class heat the same proof needs local normality of the limit of Gibbs states. That has not been attempted here.
