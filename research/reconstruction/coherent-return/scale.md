# When does an average over scales contain one fixed vacuum profile?

*22 December 2026. PR152.4–152.6, by Claude Opus 5.6. The verdict on this edition is in the [guide](README.md). [Information in a returned vacuum](information.md)*

**Question.** A compact family of vacua, one for each circumference, is moved by the change of scale. It carries an invariant average. When does it contain a member that does not move? What do closed traces and a conserved tensor say about the motion?

**Answer.** Let every member have one vacuum at every circumference, and let the family be invariant under all scale factors. Then it contains a fixed profile if and only if some invariant average has finitely many vacua in its own word representation. That number is the dimension of $L^2$ of the marginal law of vacuum states at one circumference. The quarter turn and bounded heat make closed traces at fixed aspect analytic in the logarithm of scale. For an $s$-periodic trace they also bound the oscillation about its mean. Under the hypotheses of PR152.6, the separated two-point function of the trace of the tensor vanishes for almost every member of an invariant law, and for every member of a minimal compact invariant set, in their respective scopes. This does not show that other marks stop moving.

**Scope.** Every nontrivial unitary fusion category is allowed. Categorical input is used only through the turn matrix in PR152.5. Existence of the families is not shown. The hypotheses of each output are the ones listed under its own **Inputs**. No output of PR151 is an input here.

## 1. The vacua of an average

**Inputs.** $\mathfrak W$ is a separable unital C\*-algebra of words containing elements $e(b)$, $b\in\mathbb Q_{>0}$, with $0\le e(b)\le1$ and $e(b)e(b')=e(b+b')$. An instance is a C\*-completion of the word algebra of [RT1](../transfer-readout/return.md#1-the-data-and-their-generator) for one ring, with countably many source letters bounded by their constants $C_X$ and separable probe algebras. It can be taken for the unit puncture or for all punctures together. A conclusion about all punctures needs the second. Time is measured in units of the circumference. A *vacuum* is a state $\sigma$ of $\mathfrak W$ with $\sigma(e(b))=1$ for all $b$. The vacua form a convex weak\*-compact metrizable set $\Sigma$.

In the GNS space $H_\sigma$ let $P_\sigma$ be the projection onto the vectors fixed by all $e(b)$, and $m(\sigma)=\operatorname{rank}P_\sigma\in\{1,2,\dots,\infty\}$. This is the number of vacua that the words can reach. Call $\sigma$ *simple* if $m(\sigma)=1$. The simple vacua form a Borel set, described by $\sigma(a^*e(b)a)\to|\sigma(a)|^2$ as $b\to\infty$ for $a$ in a countable dense set. The range of $P_\sigma$ is the eigenspace of $\pi_\sigma(e(b))$ at one, for each $b$, so $\operatorname{Tr}\pi_\sigma(e(b))\ge m(\sigma)$. On the *positive-time support*, the complement of $\ker\pi_\sigma(e(1))$, one has $\pi_\sigma(e(b))=e^{-bD_\sigma}$ with one self-adjoint $D_\sigma\ge0$ by RT1(ii), whose kernel is $P_\sigma H_\sigma$. A generator on all of $H_\sigma$ needs the zero-time condition of RT1(iii).

A *profile* is a weak\*-continuous map $x:\ell\mapsto\omega^x_\ell$ from circumferences $\ell>0$ to $\Sigma$. All circumferences are described by the same algebra $\mathfrak W$. That identification is part of the input. Let $\mathcal T$ be the Polish space of profiles with uniform convergence on compact sets of $\ell$. The change of scale is $(R_\lambda x)_\ell=\omega^x_{\lambda\ell}$ for every real $\lambda>0$. A profile is *fixed* if $R_\lambda x=x$ for all $\lambda>0$, that is, if it is constant in $\ell$. For a fixed profile all circumferences have the same normalised vacuum functional on $\mathfrak W$. This is weaker than the marked return (R) of RT1, which also contains closed amplitudes and comparison maps of probes.

**Output PR152.4.** *Let $\mu$ be a Borel probability on $\mathcal T$ with $R_{\lambda*}\mu=\mu$ for **all** real $\lambda>0$. Suppose that for each $\ell$ almost every $\omega^x_\ell$ is simple. Let $\nu$ be the law of $\omega^x_\ell$ on $\Sigma$ and $\bar\omega=\int\sigma\,d\nu(\sigma)$. Both are independent of $\ell$.*

*(i) $m(\bar\omega)=\dim L^2(\Sigma,\nu)$. For $a\in\mathfrak W$*
$$
 \lim_{b\to\infty}\bar\omega(a^*e(b)a)-|\bar\omega(a)|^2=\operatorname{Var}_\nu\big(\sigma\mapsto\sigma(a)\big). \tag{1}
$$
*(ii) If $m(\bar\omega)<\infty$, then $\mu$-almost every profile is fixed, and $\mu$ is a convex combination, with positive weights, of exactly $m(\bar\omega)$ point masses at different fixed profiles.*

*(iii) Let $\Omega\subset\mathcal T$ be nonempty, compact and invariant under all $R_\lambda$, $\lambda>0$, with $\omega^x_\ell$ simple for every $x\in\Omega$ and every $\ell>0$. There is at least one probability on $\Omega$ invariant under all $R_\lambda$. The set $\Omega$ contains a fixed profile if and only if some such probability has $m(\bar\omega)<\infty$. If $\Omega$ contains no fixed profile, every such probability has $m(\bar\omega)=\infty$, and $\operatorname{Tr}\pi_{\bar\omega}(e(b))=\infty$ for every rational $b>0$. Equivalently, $e^{-bD_{\bar\omega}}$ has infinite trace on the positive-time support for every real $b>0$.*

**⟨1⟩1.** $\nu$ and $\bar\omega$ are independent of $\ell$ and $\bar\omega\in\Sigma$.

**Proof.** The law of $\omega^x_{\lambda\ell}=(R_\lambda x)_\ell$ under $\mu$ is that of $\omega^x_\ell$ under $R_{\lambda*}\mu=\mu$. $\Sigma$ is closed and convex.

**⟨1⟩2.** For $a\in\mathfrak W$ let $\hat a(\sigma)=\sigma(a)$ on $\Sigma$. There is an isometry $U:P_{\bar\omega}H_{\bar\omega}\to L^2(\Sigma,\nu)$ with $UP_{\bar\omega}a\Omega=\hat a$.

> **⟨2⟩1.** For every $\sigma\in\Sigma$, $e(b)\to P_\sigma$ strongly in $H_\sigma$ as $b\to\infty$, and $P_\sigma\Omega=\Omega$. If $\sigma$ is simple, $\sigma(a\,e(b)c)\to\sigma(a)\sigma(c)$.
>
> **Proof.** With $A=e(1)$ positive roots give $e(b)=A^b$ on $H_\sigma$, and $A^b$ tends strongly to the eigenprojection at one. $\langle\Omega,e(b)\Omega\rangle=1$ and $0\le e(b)\le1$ give $e(b)\Omega=\Omega$. In the simple case $P_\sigma=|\Omega\rangle\langle\Omega|$.
>
> **⟨2⟩2.** $\langle P_{\bar\omega}a\Omega,P_{\bar\omega}c\Omega\rangle=\int\overline{\sigma(a)}\,\sigma(c)\,d\nu(\sigma)$.
>
> **Proof.** The left side is $\lim_b\bar\omega(a^*e(b)c)=\lim_b\int\sigma(a^*e(b)c)\,d\nu$. The integrand is bounded by $\|a\|\|c\|$ and converges for almost every $\sigma$ by ⟨2⟩1.
>
> **⟨2⟩QED.** The vectors $P_{\bar\omega}a\Omega$ are dense in $P_{\bar\omega}H_{\bar\omega}$. By ⟨2⟩2 the assignment is well defined and isometric.

**⟨1⟩3.** $U$ is onto.

> **⟨2⟩1.** The range of $U$ contains $\hat a_1\hat a_2\cdots\hat a_k$ for all $a_i\in\mathfrak W$.
>
> **Proof.** The range is closed. Put $c_b=a_1e(b)a_2e(b)\cdots e(b)a_k\in\mathfrak W$. By ⟨1⟩2/⟨2⟩1 $\sigma(c_b)\to\prod\sigma(a_i)$ for almost every $\sigma$, since $e(b)a\Omega\to\sigma(a)\Omega$ successively from the right in $H_\sigma$ and the products are uniformly bounded. So $\hat c_b\to\prod\hat a_i$ in $L^2(\nu)$ by dominated convergence.
>
> **⟨2⟩QED.** The linear span of these products is an algebra of continuous functions on the compact space $\Sigma$. It contains $1$, is closed under conjugation because $\overline{\hat a}=\widehat{a^*}$, and separates points. It is dense in $C(\Sigma)$ by Stone–Weierstrass, hence in $L^2(\nu)$.

**⟨1⟩4.** (i) holds.

**Proof.** The dimension is ⟨1⟩2–3. For (1) take $c=a$ in ⟨1⟩2/⟨2⟩2.

**⟨1⟩5.** (ii) holds.

**Proof.** If $L^2(\nu)$ has finite dimension $m$, then $\nu$ is carried by a set $F$ of exactly $m$ points. So for almost every $x$ one has $\omega^x_\ell\in F$ for all rational $\ell$, and by continuity for all $\ell>0$, since $F$ is closed. A continuous map from the connected space $\mathbb R_{>0}$ to the finite set $F$ is constant. Hence $x$ is fixed and determined by one element of $F$. Each point of $F$ has positive $\nu$ mass.

**⟨1⟩6.** (iii) holds.

**Proof.** If $x\in\Omega$ is fixed, its point mass is invariant and $m=1$ by simplicity. Conversely apply (ii), whose fixed profiles carry the mass of $\mu$ and so lie in $\Omega$. The multiplicative group $\mathbb R_{>0}$ is abelian and acts continuously on the compact set of probabilities on $\Omega$, so an invariant one exists by the [Markov–Kakutani theorem](#references). For the trace use $\operatorname{Tr}\pi_{\bar\omega}(e(b))\ge m(\bar\omega)$. On the positive-time support the kernel of $D_{\bar\omega}$ has dimension $m(\bar\omega)$, which gives all real $b$.

**⟨1⟩QED.** Steps 4–6.

**What is a definition and what is proved.** That a constant profile has one functional at all scales is the definition. The content of (ii) is that a finite number of vacua of the average forces almost every continuous profile to be constant.

**Two different traces.** Suppose the closed amplitudes of the members are integrable against $\mu$. Their averages satisfy every linear equality that the members satisfy with the same labels and comparison maps, and each common closed convex positivity condition on finitely many amplitudes. The turn and an exact closed return are of this kind. So such an equality does not by itself exclude an average. The average of the numbers $\operatorname{Tr}e^{-bD_x}$ can be finite while $\operatorname{Tr}\pi_{\bar\omega}(e(b))$, the trace over the word representation of the averaged state, is infinite. The latter happens whenever $\nu$ has infinite support, because $L^2(\nu)$ is then an infinite-dimensional space of zero energy. If the numerical closed average is finite and the word-space trace is infinite, the two cannot satisfy the *Matching* of [PR149](../transfer-readout/README.md#the-conditional-readout), item 2, for the same record. An average with finite support need not violate it. Words multiply in $\mathfrak W$ for an average exactly as for a member. We do not identify the vacuum limit of averaged closed amplitudes with the average of the vacuum expectations.

**What is assumed.** Simplicity of almost every $\omega^x_\ell$ and continuity in $\ell$ are hypotheses of PR152.4. Neither is derived here for marked words. PR152.5 gives continuity of the closed traces only.

**A possible source of simplicity, not used above.** [PR151](../vacuum-return/README.md) gives a condition on unit traces that is equivalent to a simple joint ground of every closed spectral limit, for exactly turned positive transfers with bounded heat along one doubling orbit. To feed PR152.4 one would also have to show that those traces are the traces over the word representations, and that the limits of the marked words are continuous in $\ell$. Neither step is available.

**One factor only.** Suppose $\mu$ is invariant under a single $R_s$ and its powers. If $m(\bar\omega_\ell)<\infty$ at one $\ell$, with almost every $\omega^x_\ell$ simple, then almost surely the values $\omega^x_{s^k\ell}$, $k\in\mathbb Z$, lie in one finite set. No constancy follows. A nonconstant profile that is periodic in $\log\ell$ with period $\log s$ is fixed by $R_s$ and moves under some other factors. So (ii) and (iii) do not apply to the limit set of a discrete rule unless the action of all real factors and its continuity are supplied.

## 2. Closed traces at fixed aspect are analytic in the logarithm of scale

**Inputs.** Let $p$ run over $\operatorname{Irr}Z(\mathcal C)$, $r_{\mathcal C}$ their number, $C$ the turn matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) in the orientation of [RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide), and $C_*=\max(1,\max|C_{pq}|)$. For $\ell>0$ let $h_p(\ell)$ be self-adjoint with $Z_p(\ell,b)=\operatorname{Tr}e^{-bh_p(\ell)}<\infty$ for all $b>0$. Assume
$$
 Z_p(\ell,b)=\sum_qC_{pq}Z_q(b,\ell),\qquad Q:=\max\big(1,\sup_{\ell>0,\,p}Z_p(\ell,\ell)\big)<\infty. \tag{2}
$$
Neither a return nor any smoothness in $\ell$ is assumed. For $r\in\mathbb R$ put $f(t)=Z_p(e^{t+r},e^t)$, the trace at fixed aspect as a function of the logarithm of scale.

**Output PR152.5.** *(i) $f$ extends to an analytic function on $|\operatorname{Im}t|<\pi/4$. For every $\alpha\in(0,\pi/4)$ there is $M=M(\alpha,r,Q,r_{\mathcal C},C_*)$ with $|f(t+i\beta)|\le M$ for all real $t$ and $|\beta|\le\alpha$. In particular $|f'|\le M/\alpha$ on $\mathbb R$.*

*(ii) If $Z_p(s\ell,sb)=Z_p(\ell,b)$ for one $s>1$, let $f_0$ be the mean of $f$ over a period $\log s$. Then*
$$
 \sup_t|f(t)-f_0|\le\frac{2M}{e^{2\pi\alpha/\log s}-1}. \tag{3}
$$

**⟨1⟩1.** For $b\ge\ell$, $Z_p(\ell,b)\le Q^{b/\ell}$. For all $\ell,b>0$, $Z_p(\ell,b)\le A\,Q^{b/\ell+\ell/b}$ with $A=r_{\mathcal C}C_*$.

**Proof.** For $\theta\ge1$ and nonnegative numbers $\sum a_i^\theta\le(\sum a_i)^\theta$. Take $a_i=e^{-\ell E_i}$ and $\theta=b/\ell$. For $b<\ell$ use (2) and the first bound for $Z_q(b,\ell)$.

**⟨1⟩2.** Put $g(x,y)=Z_p(e^x,e^y)$. For real $x$ it is analytic in $y$ on $|\operatorname{Im}y|<\pi/2$. For real $y$ it is analytic in $x$ on $|\operatorname{Im}x|<\pi/2$. If one variable has imaginary part of modulus at most $\theta<\pi/2$ and the other is real, then
$$
 |g|\le A^2Q^{\,2\cosh(\operatorname{Re}(x-y))/\cos\theta}. \tag{4}
$$

**Proof.** In $y$ use $\sum e^{-e^yE_i}$ with $|e^{-e^{y}E}|=e^{-\cos(\operatorname{Im}y)e^{\operatorname{Re}y}E}$. The sum converges locally uniformly by the finite traces, for either sign of $E$. In $x$ use the right side of (2). For the bound use ⟨1⟩1 with one argument multiplied by $\cos(\operatorname{Im})\in[\cos\theta,1]$, so that the exponent is at most $(e^u+e^{-u})/\cos\theta$ with $u=\operatorname{Re}(x-y)$. The second reading has another factor $r_{\mathcal C}C_*$.

**⟨1⟩3.** Fix $\theta\in(0,\pi/2)$, $\beta_0\in(1,\pi/(2\theta))$ and $t_0\in\mathbb R$. Put
$$
 G(x,y)=g(x,y)\,\gamma(x-y)\,e^{-(x+y-2t_0)^2/4},\qquad \gamma(u)=e^{-\cosh(\beta_0u)} .
$$
*Its Fourier transform satisfies $|\hat G(\xi,\eta)|\le J\,e^{-\theta\max(|\xi|,|\eta|)}$ with $J$ independent of $t_0$.*

**Proof.** $\operatorname{Re}\cosh(\beta_0(u\pm i\theta))=\cosh(\beta_0u)\cos(\beta_0\theta)$ with $\cos(\beta_0\theta)>0$. By (4) in either tube
$$
 |G|\le e^{\theta^2/4}e^{-v^2/4}\,A^2\exp\Big(\frac{2\log Q}{\cos\theta}\cosh u-\cos(\beta_0\theta)\cosh(\beta_0u)\Big),
$$
where $u,v$ are the real parts of $x-y$ and $x+y-2t_0$. As $\beta_0>1$ this is integrable, with integral $J$. Shift the $x$ contour by $\mp i\theta$ for real $y$, and separately the $y$ contour for real $x$. This gives the factors $e^{-\theta|\xi|}$ and $e^{-\theta|\eta|}$. The function $G$ is jointly continuous on $\mathbb R^2$, since it is analytic in each variable with locally uniform bounds.

**⟨1⟩4.** (i) holds.

**Proof.** Given $\alpha<\pi/4$ choose $\theta\in(2\alpha,\pi/2)$. By ⟨1⟩3 Fourier inversion holds. At $x=t+r$, $y=t$ the exponential is $e^{i(\xi+\eta)t+i\xi r}$. For $|\operatorname{Im}t|\le\alpha$ its modulus is at most $e^{2\alpha\max(|\xi|,|\eta|)}$. Since $\iint e^{-a\max(|\xi|,|\eta|)}d\xi d\eta=8/a^2$, the integral converges locally uniformly to an analytic function bounded by $(2\pi)^{-2}J\cdot8/(\theta-2\alpha)^2$. Divide by the nonzero entire function $\gamma(r)e^{-(2t+r-2t_0)^2/4}$ of $t$. On $\operatorname{Re}t=t_0$ its inverse has modulus at most $\gamma(r)^{-1}e^{r^2/4}$. The extensions for different $t_0$ agree on the real line and hence everywhere. The resulting bound does not depend on $t_0$. Cauchy's estimate gives the derivative.

**⟨1⟩5.** (ii) holds.

**Proof.** $f$ and its extension have period $P=\log s$. Shifting the contour in $f_k=P^{-1}\int_0^Pf(t)e^{-2\pi ikt/P}dt$ by $\pm i\alpha$ gives $|f_k|\le Me^{-2\pi|k|\alpha/P}$. Sum over $k\ne0$.

**⟨1⟩QED.** Steps 4–5.

**Reading.** The bound (3) is an absolute bound on the oscillation of one closed trace about its mean, for each fixed $\alpha\in(0,\pi/4)$. The coefficient $2\pi\alpha$ can approach $\pi^2/2$. This proof gives no bound on $M$ uniform up to $\alpha=\pi/4$, and no bound relative to $f_0$. A test that looks only for variation larger than the right side of (3) cannot see such a cycle. This does not decide which cycles exist or whether other tests exclude them. Nothing is said about marks. The inputs use all real circumferences and all $b>0$. Dyadic circumferences would not suffice for the argument.

## 3. A recurrent family with a conserved tensor

**Inputs.** A family $\mathcal X$ of plane theories with a change of scale $R_s$ for one $s>1$. Each $x\in\mathcal X$ has real two-point functions at separated points of a symmetric tensor $T_{ij}$ on $\mathbb R^2$ which are translation and rotation covariant and continuously differentiable, satisfy $\partial_iT_{ij}=0$, and are reflection positive for the real scalar $\Theta=T_{11}+T_{22}$. This *scalar* reflection positivity says that $\int\!\!\int\overline{f(\vartheta v)}f(w)\langle\Theta(v)\Theta(w)\rangle\ge0$ for test functions $f$ supported strictly in an open half-plane, with $\vartheta$ the reflection in its boundary line, for every line. Write $z=x_1+ix_2$, $T=\frac14(T_{11}-T_{22}-2iT_{12})$ and
$$
 \langle T(z)T(0)\rangle=\frac{F}{z^4},\qquad \langle T(z)\Theta(0)\rangle=\langle\Theta(z)T(0)\rangle=\frac{G}{z^3\bar z},\qquad \langle\Theta(z)\Theta(0)\rangle=\frac{H}{z^2\bar z^2},
$$
with $F,G,H$ functions of $\rho=|z|$. The tensor has its canonical weight, that is $(F,G,H)_{R_sx}(\rho)=(F,G,H)_x(s\rho)$. Put $c_x(\rho)=\operatorname{Re}(2F-G)-\frac38H$. No conformal invariance is assumed.

**Output PR152.6.** *(i) $\rho\,c_x'(\rho)=-\frac32H_x(\rho)\le0$.*

*(ii) If $R_s$ is measurable, $\mu$ is a probability on $\mathcal X$ with $R_{s*}\mu=\mu$ and $x\mapsto F_x(\rho),G_x(\rho),H_x(\rho)$ are measurable for each $\rho$, then $H_x=0$ for $\mu$-almost every $x$.*

*(iii) If $\mathcal X$ is a nonempty compact Hausdorff space, $R_s$ is continuous and $x\mapsto c_x(\rho)$ is continuous for each $\rho$, then $H_x=0$ for every $x$ in every minimal nonempty compact $R_s$-invariant subset, and one exists. In particular this holds for $R_s$-periodic $x$.*

*(iv) If $H_x=0$, every insertion of $\Theta$ smeared strictly inside a half-plane has norm zero in the scalar reflected form. Suppose in addition that $x$ is **jointly** reflection positive. This means that for every line, with $\vartheta$ its reflection and $\vartheta T_{ij}$ the tensor with reflected indices, $\sum\int\!\!\int\overline{f_{ij}(\vartheta v)}f_{kl}(w)\langle(\vartheta T_{ij})(v)T_{kl}(w)\rangle\ge0$ for all test functions $f_{ij}$ supported strictly in an open half-plane bounded by the line. Then $G_x=0$ and $F_x$ is constant.*

**⟨1⟩1.** (i) holds.

**Proof.** With $\partial=\partial_z$ conservation reads $\bar\partial T+\frac14\partial\Theta=0$. Let a dot be $z\bar z\,\frac{d}{d(z\bar z)}=\frac12\rho\frac{d}{d\rho}$. Pairing with $T(0)$ and with $\Theta(0)$ gives $\dot F+\frac14(\dot G-3G)=0$ and $\dot G-G+\frac14(\dot H-2H)=0$. So $2\dot F-\dot G-\frac38\dot H=-\frac32(\dot G-G)-\frac38\dot H=-\frac34H$. $H$ is real. This is Zamolodchikov's identity, in the form of [Zabzine](#references), (4)–(6). For the sign, put the two points at $\pm z/2$. They are exchanged by the reflection in the line perpendicular to $z$, so $H/|z|^4\ge0$ by reflection positivity for test functions concentrating at one point and continuity.

**⟨1⟩2.** (ii) holds.

**Proof.** By (i) and covariance $c_{R_sx}(\rho)=c_x(s\rho)\le c_x(\rho)$. Integrate the bounded function $\arctan c_x(\rho)$. Invariance of $\mu$ gives equality for almost every $x$. So $\int_\rho^{s\rho}H_x\,d\rho'/\rho'=0$ for all $\rho=s^k$, $k\in\mathbb Z$, outside one null set. $H_x$ is continuous and nonnegative.

**⟨1⟩3.** (iii) holds.

**Proof.** A minimal set $\Omega_0$ exists by Zorn's lemma. For fixed $\rho$ the set where $c_x(\rho)$ attains its minimum on $\Omega_0$ is nonempty, closed and mapped into itself by $R_s$. By minimality it is $\Omega_0$, so $c_{R_sx}(\rho)=c_x(\rho)$ on $\Omega_0$. Conclude as in ⟨1⟩2. A periodic orbit is minimal.

**⟨1⟩4.** (iv) holds.

> **⟨2⟩1.** If $H_x=0$, every $\Theta(f)$ with $f$ supported strictly inside a half-plane has norm zero in the scalar reflected form.
>
> **Proof.** The reflected support is disjoint from the support of $f$, so the form is an integral of $\langle\Theta\Theta\rangle$ at separated points, which vanishes.
>
> **⟨2⟩2.** If $H_x=0$ and joint reflection positivity holds, then $\langle T_{ij}(v)\Theta(w)\rangle=0$ for all $v\ne w$ and all $i,j$.
>
> **Proof.** Let the line separate $v$ from $w$, with $w$ in the half-plane. The joint form is positive semidefinite, and on insertions of $\Theta$ alone it is the scalar form, because $\Theta$ is invariant under reflection of indices. Cauchy–Schwarz and ⟨2⟩1 give zero for the pairing of any smeared $T_{ij}$ with any smeared $\Theta$. Index reflection is invertible. Let the test functions concentrate at the points and use continuity.
>
> **⟨2⟩QED.** The first claim is ⟨2⟩1. By ⟨2⟩2 $G_x=0$. The first conservation equation in ⟨1⟩1 becomes $\dot F_x=0$.

**⟨1⟩QED.** Steps 1–4.

**What this does and does not give.** The identity in (i) is Zamolodchikov's. Outputs (ii) and (iii) use recurrence in place of convergence along the scale, and (iii) takes no average. The conclusion concerns the separated two-point functions of the tensor alone. With scalar reflection positivity only, $H=0$ is compatible with $G\ne0$ and a nonconstant $F$, by the [counterexample in the review](../../reviews/reconstruction/coherent-return/review-sol.md#sol-authored-counterexample-to-the-final-implication-in-pr1526). **It does not say that $R_sx=x$, and it does not stop the motion of other marks.** The two-point functions of $T$ see neither another mark nor a parameter of the theory on which $F$ does not depend. One possible route to a fixed $x$ would require a Ward identity for every marked word. It would have to identify the response to a change of scale, including contact terms and the chosen rescaling of the marks, and to show that (iv) makes this response zero. Zamolodchikov uses the expansion $\Theta=\beta^i\Phi_i$ in his (5), together with conservation, the Callan–Symanzik equation and a positive metric on coupling space, to identify stationarity of his monotone with $\beta=0$. No such identity is assumed, verified or used here.

**The quarter turn is not enough for this argument.** It relates only two directions. The two-layer systems with reciprocal speeds in [PR149](../transfer-readout/README.md#the-conditional-readout) satisfy it and are not rotation invariant. We found no monotone quantity from closed traces with the turn alone.

## References

- A. B. Zamolodchikov, *"Irreversibility" of the flux of the renormalization group in a 2D field theory*, [JETP Lett. 43 (1986), 730–732](http://www.jetpletters.ru/ps/1413/article_21504.pdf). Opened. The function and its derivative are (9) and (10), p. 732, with $\Theta=T_{z\bar z}$ there. The expansion of $\Theta$ is (5), p. 731.
- M. Zabzine, [arXiv:hep-th/9705015](https://arxiv.org/pdf/hep-th/9705015#page=4), (4)–(6), p. 4. Opened. Same normalisation as here. The derivation in PR152.6 ⟨1⟩1 is self-contained.
- Markov–Kakutani theorem, in the form of D. Raban, [*Math 255A′ Lecture 13 Notes*](https://pillowmath.github.io/Math%20255A'/Lec13.pdf), Theorem 1.3, p. 3. Opened. The maps are the push-forwards by $R_\lambda$, which are weak\*-continuous, affine and commute.
- The Stone–Weierstrass theorem, Fourier inversion, Cauchy's theorem and the identity theorem are used in their textbook form without a page.
