# An existence principle that does not prescribe the temperature

*Opus 5.6, pair 5, 29 December 2026. Proposed, unreviewed.*

**Question.** Can a KMS functional on a charged shift system be obtained from something weaker, by an abstract argument?

**Answer.** Yes, from any covariant representation that generates a semifinite algebra in which the energy has finite, exponentially bounded counting. The method is that of Patterson and Sullivan: approach the critical exponent of a Gibbs weight. The exponent is the inverse temperature. It cannot be zero if $\mathcal M$ is not pointed, because of fusion. Whether such a representation exists for every $\mathcal M$ is open, and this is now the exact gap on this route.

Notation of [thermal-form.md](thermal-form.md) and [universal-algebra.md](universal-algebra.md). A system is **norm continuous** if $t\mapsto\alpha_t(a)$ is norm continuous for each $a\in\mathfrak A$ and, for charged systems, $t\mapsto u_X(t)$ is norm continuous. KMS$_\beta$ for $\beta>0$ is the thermal condition with the strip $0\le\operatorname{Im}z\le\beta$, and KMS$_0$ means a tracial state.

## 1. The temperature is free, and not zero

**Lemma K1.** *(a) If an $\mathcal M$-charged shift system has a KMS$_\beta$ functional with $\beta>0$ that satisfies the other conditions of regularity, then $\mathcal M$ is weakly realised in the sense of Theorem D(c). (b) If $\mathcal M$ is not pointed the system has no tracial state.*

⟨1⟩1. (a). **Proof.** $\alpha'_t=\alpha_{\beta t}$, with local algebras $\mathfrak A'(I)=\mathfrak A(\beta I)$, is a shift system with a thermal functional. The charges are localised in $[0,1/\beta]$. Theorem D and its proof hold with $K=[0,k]$, $[0,k2^{-m}]$ and $t>k$ in place of $[0,1]$, $[0,2^{-m}]$ and $t>1$, for any $k>0$. The numbers $1$ there have no other role.

⟨1⟩2. **QED.** (b) is [compactness.md, §6](compactness.md#6-what-compactness-does-not-do).

## 2. Regularity is automatic for norm continuous charges

**Lemma K2.** *Let $\varphi$ be an admissible thermal functional on a norm continuous $\mathcal M$-charged shift system. Then $\varphi$ is regular.*

**Textbook input, not re-read [A].** Araki's perturbation theory. If $\Omega$ is the vector of a faithful normal state of $M$ with $\Delta=e^{-K}$ and $h=h^*\in M$, then $\Omega^h=e^{-(K+h)/2}\Omega$ exists, is cyclic and separating, and its functional is KMS$_1$ for $\operatorname{Ad}e^{it(K+h)}$. Only the existence of a faithful normal positive functional invariant under this flow is used.

Let $V(t)=e^{itK}$, $z(t)=\pi(u_X(t))$ and $U_X(t)=z(t)^*V(t)$, a unitary group with $\operatorname{Ad}U_X(t)\circ\pi\rho_X=\pi\rho_X\circ\alpha_t$.

⟨1⟩1. There are a unitary $w\in M$ and $h=h^*\in M$ with $U_X(t)=w\,e^{it(K+h)}w^*$.
**Proof.**
 ⟨2⟩1. Let $f\in C^1_c(\mathbb R)$, $\int f=1$, $f\ge0$, with support so small that $\lVert z(t)-1\rVert<\frac12$ there. Then $x=\int f(t)z(t)^*dt\in M$ is invertible, and $U_X(s)xV(s)^*=\int f(t-s)z(t)^*dt$ is norm differentiable in $s$. **Proof.** $z(t)^*=U_X(t)V(t)^*$.
 ⟨2⟩2. Let $w=x(x^*x)^{-1/2}$. Then $s\mapsto w^*U_X(s)wV(s)^*$ is norm differentiable at $0$. **Proof.** $x_s=U_X(s)xV(s)^*$ is differentiable, hence so are $V(s)x^*xV(s)^*=x_s^*x_s$, its inverse square root, and $U_X(s)wV(s)^*=x_s(x_s^*x_s)^{-1/2}$.
 ⟨2⟩3. **QED.** $y(s)=w^*U_X(s)wV(s)^*$ is a unitary cocycle for $\operatorname{Ad}V$ in $M$, differentiable at $0$, so $y(s)V(s)=e^{is(K+h)}$ with $h=-iy'(0)$.

⟨1⟩2. There is a faithful normal positive functional $\varphi^X$ on $M$ invariant under $\operatorname{Ad}U_X$.
**Proof.** ⟨1⟩1 and [A], composed with $\operatorname{Ad}w^*$.

⟨1⟩3. $\varphi^X\circ\pi\rho_X=\lambda\varphi$ with $\lambda=\varphi^X(1)$.
**Proof.** Let $a\in\mathfrak A(I)$. For large $t$ the element $\alpha_t(a)$ is fixed by $\rho_X$. So $\varphi^X(\rho_X(a))=\varphi^X(\rho_X(\alpha_t(a)))=\varphi^X(\alpha_t(a))\to\varphi^X(1)\varphi(a)$ as $t\to\infty$, by ⟨1⟩2 and Lemma D2(i). That lemma uses only Theorem T. The local elements are norm dense.

⟨1⟩4. **QED.** (N) holds.
**Proof.** $\varphi$ is normal and $\varphi^X$ faithful on $M$. So for $\varepsilon>0$ there is $K$ with $\varphi(p)\le\varepsilon+K\varphi^X(p)$ for $0\le p\le1$ in $M$, by the density argument in D(b) ⟨1⟩2. Insert $\rho_X(p)$ and use ⟨1⟩3.

*Meaning.* A charge of finite dimension is a domain wall between two phases. Its far right sees the phase $\varphi$. Its flow is a bounded perturbation, so the state adapted to it stays in the folium of $\varphi$. Hence the phase on both sides is the same, and no charge is lost.

## 3. The principle

**Theorem K.** *Let $(\mathfrak A,\alpha)$ be a norm continuous shift system. Let $(\pi_0,V_0)$ be a covariant representation, $V_0(t)=e^{itP}$, such that $Q=\{\pi_0(\mathfrak A),V_0(\mathbb R)\}''$ has a faithful normal semifinite trace $\tau$ with*
$$n(p)=\tau\big(1_{[0,p)}(P)\big)<\infty\ \ (p>0),\qquad n(p)\to\infty,\qquad \delta=\limsup_{p\to\infty}\tfrac1p\log n(p)<\infty.$$
*Then $(\mathfrak A,\alpha)$ has a KMS$_\delta$ state. If the system is $\mathcal M$-charged, $\mathfrak A$ is separable, $u_X$ is norm continuous and $\mathcal M$ is not pointed, then $\delta>0$ and $\mathcal M$ is weakly realised.*

*No lower bound of $P$ is assumed.* Nothing is assumed about $\tau(1_{[-p,0)}(P))$.

⟨1⟩1. There is a continuous nondecreasing $k\colon[0,\infty)\to[1,\infty)$ such that for each $r>0$ $k(p+r)/k(p)\to1$ as $p\to\infty$, and $D(\sigma)=\int_0^\infty e^{-\sigma p}k(p)\,dn(p)$ is finite for $\sigma>\delta$ and tends to $\infty$ as $\sigma\downarrow\delta$.
**Proof.** $\int e^{-\sigma p}dn(p)$ converges for $\sigma>\delta$ and diverges for $\sigma<\delta$. If $\delta=0$ or it diverges at $\delta$, take $k=1$. For $\delta=0$ it diverges since $n(p)\to\infty$. Otherwise put $p_0=0$, $k(0)=1$, $\varepsilon_j=\delta/(j+1)$ and define inductively $k(p)=k(p_j)e^{\varepsilon_j(p-p_j)}$ on $[p_j,p_{j+1}]$, with $p_{j+1}\ge p_j+1$ so large that $\int_{p_j}^{p_{j+1}}e^{-\delta p}k\,dn\ge1$. This is possible as $\int_{p_j}^\infty e^{-(\delta-\varepsilon_j)p}dn=\infty$ for $\varepsilon_j>0$. Then $1\le k(p+r)/k(p)\le e^{\varepsilon_jr}$ for $p\ge p_j$. So $k$ grows slower than every exponential and $D(\sigma)<\infty$ for $\sigma>\delta$. $D(\delta)=\infty$, and $D(\sigma)\uparrow D(\delta)$ by monotone convergence.

⟨1⟩2. For $\sigma>\delta$ let $f_\sigma(p)=e^{-\sigma p}k(p)1_{[0,\infty)}(p)$ and $\varphi_\sigma(a)=\tau(f_\sigma(P)\pi_0(a))/D(\sigma)$. These are states of $\mathfrak A$. Let $\varphi$ be a weak-\* limit point as $\sigma\downarrow\delta$.
**Proof.** $\tau(f_\sigma(P))=D(\sigma)<\infty$ by ⟨1⟩1.

⟨1⟩3. Let $\mathfrak A_c$ be the set of $b\in\mathfrak A$ such that $t\mapsto\alpha_t(b)$ has a Fourier transform with compact support. It is a dense *-subalgebra, and $z\mapsto\alpha_z(b)$ is entire, bounded on horizontal strips.
**Proof.** Smearing with functions whose Fourier transform has compact support, in norm by norm continuity.

⟨1⟩4. For $a\in\mathfrak A$ and $b\in\mathfrak A_c$, $\varphi(a\,\alpha_{i\delta}(b))=\varphi(ba)$.
**Proof.** Write $a,b$ for their images. $\alpha_{i\delta}(b)=e^{-\delta P}be^{\delta P}$ on vectors of bounded energy.
 ⟨2⟩1. $D(\sigma)\big(\varphi_\sigma(a\alpha_{i\delta}(b))-\varphi_\sigma(ba)\big)=\tau\big(a\,e^{-\delta P}(b\,m(P)-m(P)\,b)\big)$, with $m(p)=e^{\delta p}f_\sigma(p)=e^{-(\sigma-\delta)p}k(p)1_{[0,\infty)}(p)$. **Proof.** The trace property gives $\tau(f_\sigma(P)a\alpha_{i\delta}(b))=\tau(a\alpha_{i\delta}(b)f_\sigma(P))$ and $\tau(f_\sigma(P)ba)=\tau(af_\sigma(P)b)$.
 ⟨2⟩2. Let $E_j=1_{[j,j+1)}(P)$, $\nu_j=\tau(E_j)$, and $q$ an integer with $E_ibE_j=0$ for $|i-j|>q$. With $R=e^{-\delta P}(bm(P)-m(P)b)$, $\tau(|E_iRE_j|)$ vanishes unless $|i-j|\le q$ and $\max(i,j)\ge0$. **Proof.** The Fourier support of $b$ and the support of $m$.
 ⟨2⟩3. For $i,j\ge0$, $|i-j|\le q$: $\tau(|E_iRE_j|)\le C\lVert b\rVert\,\eta_i(\sigma)\,f_\sigma(i)\,\nu_i$, where $\eta_i(\sigma)=\sup\{|m(p)/m(i)-1|\colon p\ge0,|p-i|\le q+1\}$ and $C$ depends on $\delta,q$ only. **Proof.** $E_i(bm(P)-m(P)b)E_j=E_ib(m(P)-m(i))E_j-E_i(m(P)-m(i))bE_j$ has norm at most $2\lVert b\rVert\eta_im(i)$, and $\tau(|E_ixE_j|)\le\lVert x\rVert\nu_i$.
 ⟨2⟩4. The terms with $\min(i,j)<0$ are finitely many and bounded uniformly for $\sigma\in(\delta,\delta+1]$. **Proof.** Then $0\le\max(i,j)<q$. The one of $E_i,E_j$ with nonnegative index has finite trace, and $m$ and $e^{-\delta P}E_i$ are bounded there.
 ⟨2⟩5. **QED.** $\eta_i(\sigma)\le C'((\sigma-\delta)+\epsilon_i)$ with $\epsilon_i\to0$, by ⟨1⟩1. And $\sum_{i\ge0}f_\sigma(i)\nu_i\le C''(D(\sigma)+1)$. Split the sum at $i_0$. The part $i<i_0$ is bounded, and the rest is at most $C\sup_{i\ge i_0}\eta_i(\sigma)\,(D(\sigma)+1)$. Divide by $D(\sigma)\to\infty$, let $\sigma\downarrow\delta$ and then $i_0\to\infty$.

⟨1⟩5. $\varphi$ is KMS$_\delta$, and a trace if $\delta=0$.
**Proof.** For $b\in\mathfrak A_c$ let $F(z)=\varphi(a\alpha_z(b))$, entire and bounded on the strip. $F(t+i\delta)=\varphi(\alpha_t(b)a)$ by ⟨1⟩4 for $\alpha_t(b)$. For general $b$ approximate in norm and use the three lines theorem.

⟨1⟩6. **QED.** The second part.
**Proof.** $\delta>0$ by K1(b). The KMS$_\delta$ states of a separable unital C*-dynamical system form a compact convex set whose extreme points are the factor states [textbook, Bratteli–Robinson II, not re-read]. An extreme point is admissible. $M\ne\mathbb C$ as in D(b) ⟨1⟩3. It is regular by K2 after the rescaling of K1(a). Apply K1(a).

## 4. What the principle says and what is missing

- **It is sharp.** If $\varphi$ is a regular thermal functional, the crossed product of $M$ by its modular group is semifinite with $\tau(1_{[0,p)}(P))=\int_0^pe^{s}ds$. So $n(p)$ has the exponent $\delta=1$. The hypothesis is implied by the conclusion, apart from norm continuity.
- **It is weaker than it looks from the physics side.** One may start from a system with energy unbounded in both directions and any profile $n(p)$ of finite exponential type. Positivity, temperature and homogeneity of the profile come out.
- **Missing.** For arbitrary $\mathcal M$, a norm continuous $\mathcal M$-charged system with a covariant representation that generates a semifinite algebra with finite energy counting. Known soft solutions fail this. In braided white noise the generated algebra is of type I and every spectral projection of $P$ is infinite.
- **Obstruction for type I.** *If $Q$ is of type I with trace $\operatorname{Tr}$ and $n(p)<\infty$, then $P$ has discrete spectrum on $[0,\infty)$.* So a covariant factor representation of type I with finite counting has eigenvectors of the shift. The semifinite algebra has to be of type II$_\infty$ if the shift is mixing on the positive energies.
