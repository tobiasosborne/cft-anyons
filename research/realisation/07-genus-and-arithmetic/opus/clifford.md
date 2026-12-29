# A Clifford algebra with coefficients in a braided category

**Question.** Is there an indefinite object for arbitrary categorical input, one that exists without any choice of energy and in which positive energy is a condition on a state?

**Answer.** Yes. Theorem 1 gives, for every unitary fusion category, a local net of C*-algebras on the line with an invariant faithful trace, on which all orientation-preserving diffeomorphisms act. For trivial coefficients it is the even part of the real Clifford algebra of $L^2(\mathbb R)$. Theorem 2 of [cusp.md](cusp.md) says what positive energy means on it.

Author: Opus 5.6, 29 December 2026. **Status: proposed, unreviewed.** The proof uses only the axioms of a unitary braided fusion category. No limit of finite models is taken.

## Input

- $\mathcal M$ is a strict unitary braided fusion category with simple unit, braiding $c_{u,v}:u\otimes v\to v\otimes u$ (unitary, natural, hexagons). $\operatorname{Tr}_u$ is the canonical trace on $\operatorname{End}(u)$.
- $z\in\mathcal M$ and $r\in\operatorname{Hom}(1,z\otimes z)$ is a **standard** solution of the conjugate equations with itself,
$$(r^*\otimes1_z)(1_z\otimes r)=1_z=(1_z\otimes r^*)(r\otimes1_z),\qquad \operatorname{Tr}_z(T)=r^*(1\otimes T)r=r^*(T\otimes1)r .$$
Put $d=r^*r=\operatorname{Tr}_z(1)$. Then for every $u$ and $T\in\operatorname{End}(z\otimes u)$, $\operatorname{Tr}_{z\otimes u}(T)=\operatorname{Tr}_u\big((r^*\otimes1_u)(1_z\otimes T)(r\otimes1_u)\big)$, and $\operatorname{Tr}(ST)=\operatorname{Tr}(TS)$.
- **Fermi condition.** $c_{z,z}\,r=-r$.

## Lemma 0. The input exists for every unitary fusion category

**Statement.** Let $\mathcal C$ be a unitary fusion category, $\mathcal M_0=Z(\mathcal C)$, $\mathcal M=\mathcal M_0\boxtimes\mathcal M_0^{rev}\boxtimes\mathrm{sVec}$ and $z=\bigoplus_{y}(y\boxtimes\bar y)\boxtimes f$ over the simple $y\in\mathcal M_0$, $f$ the odd unit of $\mathrm{sVec}$. There is $r$ satisfying the input conditions, with $d=\sum_yd_y^2$.

⟨1⟩1. Choose standard $R_y\in\operatorname{Hom}(1,\bar y\otimes y)$, $\bar R_y\in\operatorname{Hom}(1,y\otimes\bar y)$ solving the conjugate equations, and set $r_{\bar y,y}=R_y\boxtimes\bar R_y\in\operatorname{Hom}(1,w_{\bar y}\otimes w_y)$ with $w_y=y\boxtimes\bar y$. The choices can be made with $r_{y,\bar y}=\bar R_y\boxtimes R_y$ for all $y$.
**Proof.** If $y\not\simeq\bar y$ choose the pair for $y$ and define the pair for $\bar y$ by exchange. If $y\simeq\bar y$ then $\bar R_y=\nu R_y$ with $\nu=\pm1$, and both expressions are $\nu R_y\boxtimes R_y$.

⟨1⟩2. $r_0=\sum_yr_{\bar y,y}$ solves the conjugate equations with itself and is standard.
**Proof.** On $w_y$ the first equation is $[(\bar R_y^*\otimes1)(1\otimes R_y)]\boxtimes[(R_y^*\otimes1)(1\otimes\bar R_y)]=1$ by ⟨1⟩1. The second is the same. A direct sum of standard solutions is standard.

⟨1⟩3. $c\,r_0=r_0$ in $\mathcal M_0\boxtimes\mathcal M_0^{rev}$.
**Proof.** $c_{\bar y,y}R_y=\kappa\bar R_y$ for a scalar $\kappa$, since $\operatorname{Hom}(1,y\otimes\bar y)$ is one-dimensional. The braiding of the second factor is $c^{rev}_{y,\bar y}=c_{\bar y,y}^{-1}$, which sends $\bar R_y$ to $\kappa^{-1}R_y$. So $c\,r_{\bar y,y}=\bar R_y\boxtimes R_y=r_{y,\bar y}$. Sum over $y$.

⟨1⟩4. **QED.** Take $r=r_0\boxtimes1$ with $f\otimes f=1$. The braiding $c_{f,f}=-1$ turns ⟨1⟩3 into the Fermi condition. $\square$

## Construction

For $u\in\mathcal M$ let $\Delta_n=\{x_1<\dots<x_n\}\subset\mathbb R^n$ and
$$\mathcal H[u]=\bigoplus_{n\ge0}L^2(\Delta_n)\otimes\operatorname{Hom}(u,z^{\otimes n}),\qquad\langle\xi,\eta\rangle=\int_{\Delta_n}\operatorname{Tr}_u(\xi(x)^*\eta(x))\,dx .$$
$\mathcal D[u]$ is the subspace of finite particle number. $\Omega\in\mathcal H[1]$ is the vector $1\in\operatorname{Hom}(1,1)$ at $n=0$. For $t\in\operatorname{Hom}(w,u)$ let $t^\sharp:\mathcal H[u]\to\mathcal H[w]$, $\xi\mapsto\xi\circ t$. Then $(st)^\sharp=t^\sharp s^\sharp$, $\lVert t^\sharp\rVert\le\lVert t\rVert$, and $(t^\sharp)^\dagger=(t^*)^\sharp$ by the trace property.

**One local move.** Let a configuration be cut at a point $x$, with strands $a$ to the left of $x$ and $b$ from $x$ on, $\xi\in\operatorname{Hom}(u,a\otimes b)$. For $B\in\operatorname{Hom}(z\otimes b,b')$ put
$$T_{x,B}\,\xi=(1_a\otimes B)(c_{z,a}\otimes1_b)(1_z\otimes\xi)\in\operatorname{Hom}(z\otimes u,a\otimes b').$$
A new strand enters on the far left, passes over $a$ and does $B$ at $x$. **Creation** is $B=1_{z\otimes b}$. **Annihilation** of a particle at $x$ is $b=z\otimes b'$, $B=r^*\otimes1_{b'}$.

For $f\in L^2(\mathbb R)$ define $\psi(f)=a^*(f)+a(f):\mathcal D[u]\to\mathcal D[z\otimes u]$. $a^*(f)\xi$ at $x_1<\dots<x_{n+1}$ is the sum over $k$ of $f(x_k)$ times the creation at $x_k$ applied to $\xi(\dots\hat x_k\dots)$. $a(f)\xi$ at $x_1<\dots<x_{n-1}$ is $\int f(x)$ times the annihilation at $x$ applied to $\xi(\{x\}\cup\{x_i\})\,dx$. Both are bounded on each particle number by the Cauchy–Schwarz inequality.

**Naturality (N).** $\psi(f)\,t^\sharp=(1_z\otimes t)^\sharp\,\psi(f)$ for $t\in\operatorname{Hom}(w,u)$, directly from the definition.

## Lemma 1. Adjoint, exchange and contact

Write $r^\sharp$ for $(r\otimes1_u)^\sharp$ and $c^\sharp$ for $(c_{z,z}\otimes1_u)^\sharp$.

- (A) $\psi(f)^\dagger=r^\sharp\,\psi(\bar f)$ on $\mathcal D[z\otimes u]$.
- (E) If $f$ is supported to the right of $g$, then $\psi(f)\psi(g)=c^\sharp\,\psi(g)\psi(f)$.
- (K) $r^\sharp\big(\psi(f)\psi(g)+\psi(g)\psi(f)\big)=2d\int fg$ for all $f,g\in L^2(\mathbb R)$.

**Proof.**

⟨1⟩1. $(1_a\otimes r^*)(c_{z,a}\otimes1_z)=(r^*\otimes1_a)(1_z\otimes c_{z,a}^{-1})$.
**Proof.** Naturality for $r^*$ gives $r^*\otimes1_a=(1_a\otimes r^*)c_{z\otimes z,a}$, and $c_{z\otimes z,a}=(c_{z,a}\otimes1_z)(1_z\otimes c_{z,a})$.

⟨1⟩2. (A) holds.
 ⟨2⟩1. Fix a configuration of $n+1$ points, one of them $x$ with $a$ to its left, and set $C=c_{z,a}\otimes1$, a unitary. For $\xi\in\operatorname{Hom}(u,z^n)$ and $\zeta\in\operatorname{Hom}(z\otimes u,z^{n+1})$ the creation gives $C(1_z\otimes\xi)$, and by ⟨1⟩1 the annihilation gives $(r^*\otimes1)(1_z\otimes C^{-1}\zeta)$.
 ⟨2⟩2. $\operatorname{Tr}_{z\otimes u}\big((1_z\otimes\xi^*)C^{-1}\zeta\big)=\operatorname{Tr}_u\big(\xi^*(r^*\otimes1)(1_z\otimes C^{-1}\zeta)(r\otimes1_u)\big)$.
 **Proof.** Partial trace formula of the input, and $(r^*\otimes1_u)(1_{z\otimes z}\otimes\xi^*)=\xi^*(r^*\otimes1)$.
 ⟨2⟩3. So $a^*(f)^\dagger=r^\sharp a(\bar f)$.
 **Proof.** Integrate ⟨2⟩2 against $\bar f$, using that a sum over the choice of one of $n+1$ ordered points and an integral over $\Delta_{n+1}$ is an integral over the point and the remaining configuration.
 ⟨2⟩4. For $\eta\in\operatorname{Hom}(u,z^{n+1})$, $\zeta\in\operatorname{Hom}(z\otimes u,z^n)$: $\operatorname{Tr}_{z\otimes u}\big([(r^*\otimes1)(1_z\otimes C^{-1}\eta)]^*\zeta\big)=\operatorname{Tr}_u\big(\eta^*C(1_z\otimes\zeta)(r\otimes1_u)\big)$.
 **Proof.** The left side is $\operatorname{Tr}_u$ of $(r^*\otimes1_u)(1_z\otimes1_z\otimes\eta^*C)(1_z\otimes r\otimes1)(1_z\otimes\zeta)(r\otimes1_u)$. The first three factors equal $\eta^*C\,[(r^*\otimes1_z)(1_z\otimes r)\otimes1]=\eta^*C$ by the conjugate equation.
 ⟨2⟩5. So $a(f)^\dagger=r^\sharp a^*(\bar f)$. **QED** by ⟨2⟩3 and ⟨2⟩5.

⟨1⟩3. Let $y<x$, let $B_1$ be a move at $y$ and $B_2$ a move at $x$. Then $T_{x,B_2}T_{y,B_1}\xi=(T_{y,B_1}T_{x,B_2}\xi)\circ(c_{z,z}\otimes1_u)$.
 ⟨2⟩1. Write the configuration as $a\otimes p\otimes b\otimes q\otimes e$ with $B_1\in\operatorname{Hom}(z\otimes p,p')$ acting at $y$ and $B_2\in\operatorname{Hom}(z\otimes q,q')$ acting at $x$. Put $D=(1_a\otimes B_1\otimes1_b)(c_{z,a}\otimes1_{p\otimes b})\in\operatorname{Hom}(z\otimes a\otimes p\otimes b,\,a\otimes p'\otimes b)$.
 ⟨2⟩2. $c_{z,a p'b}(1_z\otimes D)=(D\otimes1_z)\,c_{z,z\otimes apb}=(D\otimes1_z)(1_z\otimes c_{z,apb})(c_{z,z}\otimes1_{apb})$.
 **Proof.** Naturality of $c_{z,\cdot}$ and a hexagon.
 ⟨2⟩3. **QED.** The left side of ⟨1⟩3 is $(1\otimes B_2\otimes1_e)(c_{z,ap'b}\otimes1_{q\otimes e})(1_z\otimes D\otimes1_{q\otimes e})(1_{z\otimes z}\otimes\xi)$. Insert ⟨2⟩2. $B_2$ and $D$ act on different tensor factors, so the result is $(D\otimes1)\big(1_z\otimes T_{x,B_2}\xi\big)(c_{z,z}\otimes1_u)$.

⟨1⟩4. Creation at $x$ followed by annihilation of the same particle sends $\xi$ to $r^*\otimes\xi=\xi\circ(r^*\otimes1_u)$.
**Proof.** By ⟨1⟩1 it is $(r^*\otimes1)(1_z\otimes C^{-1}C(1_z\otimes\xi))$.

⟨1⟩5. $\psi(f)\psi(g)=\big(\int fg\big)(r^*\otimes1_u)^\sharp+K(f,g)$, where $K(f,g)$ is the sum and integral of $f(x)g(y)$ times pairs of moves at points $x\ne y$, and the part with $x>y$ satisfies $K_{>}(f,g)=c^\sharp K_{<}(g,f)$, where in $K_<(g,f)$ the point of $g$ is to the left.
**Proof.** The moves of $\psi(g)$ and then $\psi(f)$ act at two points of the line. The points coincide only when $f$ removes the particle that $g$ created, which gives the first term by ⟨1⟩4. (If $g$ removes a particle and $f$ creates one, the points are different almost everywhere. If both create or both remove, likewise.) For different points use ⟨1⟩3. All integrals converge absolutely for almost every configuration, by the Cauchy–Schwarz inequality.

⟨1⟩6. (E) holds.
**Proof.** ⟨1⟩5 with $\int fg=0$ and only the region $x>y$ present.

⟨1⟩7. (K) holds.
**Proof.** $r^\sharp(r^*\otimes1_u)^\sharp=r^*r=d$, so the two contact terms give $2d\int fg$. By the Fermi condition $r^\sharp c^\sharp=(c\,r)^\sharp=-r^\sharp$. Then ⟨1⟩5 gives $r^\sharp K_>(f,g)=-r^\sharp K_<(g,f)$. Exchanging the names of $f$ and $g$, $r^\sharp K_>(g,f)=-r^\sharp K_<(f,g)$. So the four parts of $r^\sharp(K(f,g)+K(g,f))$ cancel in pairs.

⟨1⟩8. **QED** by ⟨1⟩2, ⟨1⟩6 and ⟨1⟩7. $\square$

## Lemma 2. Boundedness

**Statement.** $\lVert\psi(f)\xi\rVert^2+\lVert\psi(\bar f)\xi\rVert^2=2d\lVert f\rVert^2\lVert\xi\rVert^2$ on $\mathcal D[u]$. So $\psi(f)$ extends to a bounded operator $\mathcal H[u]\to\mathcal H[z\otimes u]$ with $\lVert\psi(f)\rVert\le(2d)^{1/2}\lVert f\rVert_2$, for every $u$, and (A), (E), (K), (N) hold on $\mathcal H[u]$.

⟨1⟩1. $\lVert\psi(f)\xi\rVert^2=\langle\xi,r^\sharp\psi(\bar f)\psi(f)\xi\rangle$.
**Proof.** Lemma 1 (A), since $\psi(f)\xi\in\mathcal D[z\otimes u]$.

⟨1⟩2. **QED.** Add ⟨1⟩1 for $f$ and for $\bar f$ and use Lemma 1 (K) with $\int\bar ff=\lVert f\rVert^2$. The identities extend by continuity. $\square$

The bound does not see the braiding beyond the Fermi condition.

## Theorem 1. The net

For an open interval $I\subset\mathbb R$, $t\in\operatorname{Hom}(1,z^{\otimes m})$ and $f_i\in L^2(I)$ put $W_u(t;f_1,\dots,f_m)=(t\otimes1_u)^\sharp\psi(f_1)\cdots\psi(f_m)\in B(\mathcal H[u])$. Let $\mathfrak A(I)$ be the norm closure of the span of the families $W=(W_u)_u$ in $\bigoplus_uB(\mathcal H[u])$, $u$ over simple objects.

**Statement.**
1. $\mathfrak A(I)$ is a unital C*-algebra, and $I\subset J$ implies $\mathfrak A(I)\subset\mathfrak A(J)$.
2. If $I\cap J=\emptyset$, then $\mathfrak A(I)$ and $\mathfrak A(J)$ commute.
3. $\omega_0(X)=\langle\Omega,X_1\Omega\rangle$ is a faithful trace on $\mathfrak A(\mathbb R)$, and each $\mathcal H[u]$ is a representation of $\mathfrak A(\mathbb R)$.
4. Every orientation-preserving homeomorphism $\gamma$ of $\mathbb R$ with $\gamma,\gamma^{-1}$ locally absolutely continuous gives an automorphism $\alpha_\gamma$ with $\alpha_\gamma W(t;f_i)=W(t;\gamma_*f_i)$, $\gamma_*f=((\gamma^{-1})')^{1/2}f\circ\gamma^{-1}$. It preserves $\omega_0$, and $\alpha_\gamma(\mathfrak A(I))=\mathfrak A(\gamma I)$. The affine group acts continuously in the point-norm topology.

**Proof.**

⟨1⟩1. (1) holds.
 ⟨2⟩1. $W(t;f)W(s;g)=W(t\otimes s;f,g)$. **Proof.** (N) moves $(s\otimes1)^\sharp$ to the left through the $\psi(f_i)$.
 ⟨2⟩2. $W(t;f_1,\dots,f_m)^\dagger=W(t^\flat;\bar f_m,\dots,\bar f_1)$ with $t^\flat=(1_{z^m}\otimes t^*)r_m$ and $r_m\in\operatorname{Hom}(1,z^m\otimes z^m)$ the nested product of $m$ copies of $r$. **Proof.** Lemma 1 (A) and (N).
 ⟨2⟩3. **QED.** $W(1)=1$ at $m=0$. Isotony is clear.

⟨1⟩2. Let $f_i\in L^2(I)$ and $g\in L^2(J)$ with $I\cap J=\emptyset$. Then $\psi(g)W_u(t;f)=W_{z\otimes u}(t;f)\psi(g)$.
**Proof.** If $J$ is to the right of $I$, (E), (N) and the hexagons give $\psi(g)\psi(f_1)\cdots\psi(f_m)=(c_{z,z^m}\otimes1_u)^\sharp\psi(f_1)\cdots\psi(f_m)\psi(g)$. Precompose with $1_z\otimes t\otimes1_u$ and use $c_{z,z^m}(1_z\otimes t)=t\otimes1_z$, by naturality and $c_{z,1}=1$. If $J$ is to the left, the same holds with the inverse braiding.

⟨1⟩3. (2) holds. **Proof.** Apply ⟨1⟩2 to the factors of $W(s;g_1,\dots,g_l)$ one after the other, and (N).

⟨1⟩4. There are operators $\psi'(g):\mathcal H[u]\to\mathcal H[u\otimes z]$, bounded by $(2d)^{1/2}\lVert g\rVert$, with $\psi(f)\psi'(g)=\psi'(g)\psi(f)$ for **all** $f,g\in L^2(\mathbb R)$ and $\psi'(g)\Omega=\psi(g)\Omega$.
 ⟨2⟩1. Reverse the tensor product, $u\otimes^{op}v=v\otimes u$, with the braiding $c^{op}_{u,v}=c_{v,u}$, and reverse the order of the line. The input conditions hold again with the same $z$ and $r$, since $c^{op}_{z,z}=c_{z,z}$. Let $\psi'$ be the field $\psi$ of this mirrored input. Explicitly, the new strand enters on the far right and passes **under** the strands $b$ to the right of $x$ by $c_{b,z}:b\otimes z\to z\otimes b$. A particle at $x$ that is to be removed is joined to it by $r^*$. Lemmas 1 and 2 hold for $\psi'$.
 ⟨2⟩2. A move $B_2\in\operatorname{Hom}(z\otimes q,q')$ of $\psi$ at $x$ and a move $B_1\in\operatorname{Hom}(p\otimes z,p')$ of $\psi'$ at $y\ne x$ commute. **Proof.** For $x<y$ the strands do not meet and this is the interchange law. For $y<x$ write the configuration as $a\otimes p\otimes b\otimes q\otimes e$ and $D'=(1_a\otimes B_1\otimes1_b)(1_{a\otimes p}\otimes c_{b,z}):apbz\to ap'b$. If $\psi'$ acts first, $c_{z,ap'b}(1_z\otimes D')=(D'\otimes1_z)(1_{apb}\otimes c_{z,z})(c_{z,apb}\otimes1_z)$ by naturality and a hexagon. If $\psi$ acts first, $c_{q'e,z}(B_2\otimes1_{e\otimes z})=(1_z\otimes B_2\otimes1_e)(c_{z,z}\otimes1_{qe})(1_z\otimes c_{qe,z})$ by the same rules. Both orders therefore give
 $$(D'\otimes B_2\otimes1_e)(1_{apb}\otimes c_{z,z}\otimes1_{qe})(c_{z,apb}\otimes1_z\otimes1_{qe})(1_z\otimes1_{apb}\otimes c_{qe,z})(1_z\otimes\xi\otimes1_z).$$
 ⟨2⟩3. The contact terms of $\psi(f)\psi'(g)$ and $\psi'(g)\psi(f)$ agree. **Proof.** At a point $x$ with $a$ on its left and $b$ on its right both are $\int f(x)g(x)$ times $(1_a\otimes r^*\otimes1_b)(c_{z,a}\otimes1_z\otimes1_b)(1_z\otimes1_a\otimes c_{b,z})(1_z\otimes\xi\otimes1_z)$. It does not matter which of the two strands is created and which one removes it.
 ⟨2⟩4. **QED.** $\psi'(g)\Omega=g\otimes1_z=\psi(g)\Omega$, since no strand is present.

⟨1⟩5. $\psi(g_1)\cdots\psi(g_l)\Omega=\psi'(g_l)\cdots\psi'(g_1)\Omega$. So $W(s;g)\Omega=W'(s;g)\Omega$, where $W'(s;g)=(1_u\otimes s)^\sharp\psi'(g_l)\cdots\psi'(g_1)$ commutes with $\mathfrak A(\mathbb R)$.
**Proof.** Induction with ⟨1⟩4. The commutation follows from ⟨1⟩4 and (N).

⟨1⟩6. $(1_{z^l}\otimes s^*)r_l=(s^*\otimes1_{z^l})r_l$ for $s\in\operatorname{Hom}(1,z^l)$.
**Proof.** Let $s_i$ be an orthonormal basis of $\operatorname{Hom}(1,z^l)$ and $e=\sum s_is_i^*$. Then $(e\otimes e)r_l=\sum A_{ij}s_i\otimes s_j$ and $(e\otimes(1-e))r_l=0$. The conjugate equation on $e$ gives $\bar AA=1$. The formula for the trace on $s_is_j^*$ gives that $A$ is unitary. So $\bar A=A^{-1}=A^*$, hence $A=A^T$, which is the claim.

⟨1⟩7. (3) holds.
 ⟨2⟩1. $W'(s;g)^\dagger\Omega=W(s;g)^\dagger\Omega$. **Proof.** By ⟨1⟩1 ⟨2⟩2 for the mirrored input the left side is $W'((s^*\otimes1)r_l;\bar g_l,\dots,\bar g_1)\Omega$. Use ⟨1⟩5 and ⟨1⟩6.
 ⟨2⟩2. $\omega_0(XW)=\langle\Omega,XW'\Omega\rangle=\langle W'^\dagger\Omega,X\Omega\rangle=\langle W^\dagger\Omega,X\Omega\rangle=\omega_0(WX)$ for $W=W(s;g)$. **Proof.** ⟨1⟩5 and ⟨2⟩1.
 ⟨2⟩3. The vectors $t^\sharp\psi(f_1)\cdots\psi(f_m)\Omega$, $t\in\operatorname{Hom}(u,z^m)$, are total in $\mathcal H[u]$. **Proof.** If the supports of $f_1,\dots,f_m$ are ordered from left to right, the component with $m$ particles is $\prod f_i(x_i)\,t$, and all other components have fewer particles. Such products are total in $L^2(\Delta_m)$. Use induction on $m$.
 ⟨2⟩4. If $\omega_0(X^\dagger X)=0$, then $X=0$. **Proof.** $X_1\Omega=0$, so $X_ut^\sharp\psi'(f_m)\cdots\psi'(f_1)\Omega=t^\sharp\psi'(f_m)\cdots\psi'(f_1)X_1\Omega=0$, and these vectors are total by ⟨1⟩5 and ⟨2⟩3.
 ⟨2⟩5. **QED.** Continuity extends ⟨2⟩2 to $\mathfrak A(\mathbb R)$. $\mathcal H[u]$ is a direct summand of the defining representation.

⟨1⟩8. (4) holds.
**Proof.** $(U(\gamma)\xi)(x)=\prod_i(\gamma^{-1})'(x_i)^{1/2}\,\xi(\gamma^{-1}x_1,\dots,\gamma^{-1}x_n)$ is unitary on each $\mathcal H[u]$, fixes $\Omega$, and $U(\gamma)\psi(f)U(\gamma)^\dagger=\psi(\gamma_*f)$ since $\gamma$ preserves the order and $\int(\gamma_*f)(\gamma_*g)=\int fg$. By Lemma 2, $\lVert\alpha_\gamma W(t;f)-W(t;f)\rVert$ is at most a constant times $\sum_i\lVert\gamma_*f_i-f_i\rVert$, which tends to $0$ along the affine group.

⟨1⟩9. **QED** by ⟨1⟩1, ⟨1⟩3, ⟨1⟩7 and ⟨1⟩8. $\square$

## Remarks, not results

- For $\mathcal M=\mathrm{sVec}$, $z=f$, the relation (K) is the Clifford relation and $\omega_0$ is the trace of the Clifford algebra.
- The trace is the state of infinite temperature. Its two-point function is $\omega_0(r^\sharp\psi(\bar f)\psi(g))=d\langle f,g\rangle$, half of the bound in (K). It carries no energy of definite sign.
- For symmetric braidings this is the invariant part of an ordinary Clifford algebra. For a general braiding I have not found it in the literature, and I have not searched.
