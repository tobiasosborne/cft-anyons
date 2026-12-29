# Positive energy on the categorical Clifford net

**Question.** What does the cusp argument become for the net $\mathfrak A$ of [clifford.md](clifford.md), and which step is missing?

Author: Opus 5.6, 29 December 2026. **Status: proposed, unreviewed.**

## Definitions

Input and notation as in [clifford.md](clifford.md). $\mathfrak A=\mathfrak A(\mathbb R)$, $\tau_a=\alpha_{x\mapsto x+a}$, $\delta_s=\alpha_{x\mapsto e^sx}$.

- $\mathfrak F_u$ is the closed span of the operators $t^\sharp\psi(f_1)\cdots\psi(f_m)$, $t\in\operatorname{Hom}(u,z^{\otimes m})$, acting $\mathcal H[w]\to\mathcal H[u\otimes w]$ for all $w$. Lemma 1 (A) gives $X^\dagger Y\in\mathfrak A$ for $X,Y\in\mathfrak F_u$, and $\mathfrak F_1=\mathfrak A$. The affine group acts on $\mathfrak F_u$ continuously in norm.
- $H_\pm\subset L^2(\mathbb R)$ are the functions $\int_{\pm p>0}e^{-ipx}g(p)\,dp$, and $P_\pm$ the projections. $\tau_a$ multiplies $g(p)$ by $e^{iap}$. Complex conjugation exchanges $H_+$ and $H_-$, so $H_-$ is a maximal isotropic subspace for the bilinear form $\int fg$.
- For a state $\varphi$ on $\mathfrak A$ let $H_\varphi[u]$ be the completion of $\mathfrak F_u$ in $\varphi(X^\dagger Y)$, with vectors $X\Omega_\varphi$. If $\varphi$ is $\tau$-invariant, $\tau$ gives a continuous unitary group $e^{iaP_u}$ on $H_\varphi[u]$.
- A **charged vacuum** is a $\tau$-invariant state $\varphi$ with $P_u\ge0$ for all simple $u$. Let $\mathcal V$ be the set of charged vacua.

## Lemma 3. A test for existence

**Statement.** Let $\mathfrak L\subset\mathfrak A$ be the closed span of the products $Y^\dagger X$, where $u$ is simple, $Y,X\in\mathfrak F_u$ and $X$ has compact $\tau$-spectrum in $(-\infty,0)$. Then $\mathcal V\ne\emptyset$ if and only if $1\notin\mathfrak L$, that is $\lVert1-L\rVert\ge1$ for all $L\in\mathfrak L$.

⟨1⟩1. $\mathfrak L$ is a closed left ideal, so either $1\in\mathfrak L$ or $\lVert1-L\rVert\ge1$ for all $L\in\mathfrak L$.
**Proof.** $AY^\dagger=(YA^\dagger)^\dagger$ and $YA^\dagger\in\mathfrak F_u$. If $\lVert1-L\rVert<1$ then $L$ is invertible and $1=L^{-1}L\in\mathfrak L$.

⟨1⟩2. If $\varphi\in\mathcal V$ then $\varphi(\mathfrak L)=0$, so $1\notin\mathfrak L$.
**Proof.** $X\Omega_\varphi$ has $P_u$-spectrum in $(-\infty,0)$, so it is $0$, and $\varphi(Y^\dagger X)=\langle Y\Omega_\varphi,X\Omega_\varphi\rangle=0$.

⟨1⟩3. If $1\notin\mathfrak L$ there is a state $\varphi$ with $\varphi(\mathfrak L)=0$.
**Proof.** By ⟨1⟩1 the functional $\lambda1+L\mapsto\lambda$ on $\mathbb C1+\mathfrak L$ has norm one and takes the value $1$ at $1$. A Hahn–Banach extension of norm one is a state.

⟨1⟩4. Such a $\varphi$ is $\tau$-invariant.
**Proof.** Take $u=1$, $Y=1$. $\varphi$ vanishes on elements of $\mathfrak A$ with compact spectrum in $(-\infty,0)$, and on their adjoints, which have compact spectrum in $(0,\infty)$. So for $A\in\mathfrak A$ the bounded continuous function $a\mapsto\varphi(\tau_aA)$ has Fourier transform supported in $\{0\}$, and it is constant.

⟨1⟩5. **QED.** By ⟨1⟩3 $\lVert X\Omega_\varphi\rVert^2=\varphi(X^\dagger X)=0$ for every $X\in\mathfrak F_u$ with compact spectrum in $(-\infty,0)$. Smearing with $\tau$ makes vectors $X\Omega_\varphi$ of this kind total in the negative spectral subspace of $P_u$. So $P_u\ge0$. $\square$

## Theorem 2. Structure of charged vacua

**Statement.** Let $\varphi\in\mathcal V$.
1. $\varphi(\psi(f)^\dagger\psi(g))=2d\,\langle f,P_+g\rangle$ for all $f,g\in L^2(\mathbb R)$. The two-point function is that of the free fermion, whatever the braiding is.
2. $P_1\ne0$. The neutral net in the vacuum space $H_\varphi[1]$ is not trivial.
3. $\mathcal A_\varphi(I)=\pi_\varphi(\mathfrak A(I))''$ is an isotonous local net on $\mathbb R$, covariant under translations with positive energy and an invariant cyclic vector $\Omega_\varphi$. Each $H_\varphi[u]$ carries a representation of $\mathfrak A$, covariant with positive energy.
4. If $\mathcal V\neq\emptyset$, some $\varphi\in\mathcal V$ is also invariant under the dilations. For it the affine group acts on every $H_\varphi[u]$ with positive energy.

**Proof.**

⟨1⟩1. (1) holds.
 ⟨2⟩1. There is $0\le S\le1$ on $L^2(\mathbb R)$ with $\varphi(\psi(f)^\dagger\psi(g))=2d\langle f,Sg\rangle$. **Proof.** Lemma 2 bounds the positive form by $2d\lVert f\rVert^2$.
 ⟨2⟩2. $SP_-=0$. **Proof.** For $f$ with momentum in a compact subset of $(-\infty,0)$, $\psi(f)\in\mathfrak F_z$ has spectrum there, so $\psi(f)\Omega_\varphi=0$. Such $f$ are dense in $H_-$.
 ⟨2⟩3. $\varphi(\psi(f)^\dagger\psi(g))+\varphi(\psi(\bar g)^\dagger\psi(\bar f))=2d\langle f,g\rangle$. **Proof.** Lemma 1 (A) and (K).
 ⟨2⟩4. **QED.** For $f,g\in H_+$ the second term in ⟨2⟩3 vanishes, since $\bar f\in H_-$. So $P_+SP_+=P_+$, and with ⟨2⟩2 $S=P_+$.

⟨1⟩2. Suppose $P_1=0$. Then $\psi(k)^\dagger\psi(g)\Omega_\varphi=2d\langle k,P_+g\rangle\Omega_\varphi$ for all $k,g$.
 ⟨2⟩1. For $g\in H_-$ both sides vanish by ⟨1⟩1 ⟨2⟩2.
 ⟨2⟩2. For $g\in H_+$ and $k\in H_-$, with compact momentum supports, the element $\psi(k)^\dagger\psi(g)=r^\sharp\psi(\bar k)\psi(g)$ has spectrum in $(0,\infty)$. So the left side is a vector of strictly positive energy in $H_\varphi[1]$ and vanishes. The right side vanishes too.
 ⟨2⟩3. For $k,g\in H_+$ Lemma 1 (K) gives $\psi(k)^\dagger\psi(g)\Omega_\varphi=2d\langle k,g\rangle\Omega_\varphi-\psi(\bar g)^\dagger\psi(\bar k)\Omega_\varphi$, and $\psi(\bar k)\Omega_\varphi=0$.
 ⟨2⟩4. **QED** by linearity and continuity.

⟨1⟩3. Under the same supposition $\psi(k)^\dagger\psi(g)\psi(h)\Omega_\varphi=2d\langle k,P_+g\rangle\psi(h)\Omega_\varphi$ for all $k,g,h\in L^2(\mathbb R)$.
 ⟨2⟩1. It holds if $k,g$ are supported in a bounded interval $J$ and $h$ in an interval $I$ disjoint from $J$. **Proof.** $\psi(h)$ intertwines $\psi(k)^\dagger\psi(g)\in\mathfrak A(J)$ by ⟨1⟩2 in the proof of Theorem 1. Use ⟨1⟩2.
 ⟨2⟩2. $\{\psi(h)\Omega_\varphi:h\in L^2(I)\}$ is dense in $\{\psi(h)\Omega_\varphi:h\in L^2(\mathbb R)\}$. **Proof.** By ⟨1⟩1 the map $h\mapsto\psi(h)\Omega_\varphi$ is $(2d)^{1/2}$ times an isometry of $P_+h$. $P_+L^2(I)$ is dense in $H_+$, since $g\in H_+$ orthogonal to it vanishes on $I$, and a boundary value of a function of the Hardy class that vanishes on a set of positive measure is zero.
 ⟨2⟩3. **QED.** The two sides are continuous in $h$ for fixed $k,g$, and in $k,g$ for fixed $h$. Functions of bounded support are dense.

⟨1⟩4. (2) holds.
**Proof.** Suppose $P_1=0$. Take $f\in H_+$, $f\neq0$. By ⟨1⟩3 with $k=g=\bar f\in H_-$ and $h=f$, $\lVert\psi(\bar f)\psi(f)\Omega_\varphi\rVert^2=0$. But $r^\sharp\psi(\bar f)\psi(f)\Omega_\varphi=\psi(f)^\dagger\psi(f)\Omega_\varphi$, and by (1) its inner product with $\Omega_\varphi$ is $2d\lVert f\rVert^2\ne0$. Contradiction.

⟨1⟩5. (3) holds.
**Proof.** Theorem 1 (1), (2), (4) and the definition of $\mathcal V$. $\mathfrak A$ acts on $\mathfrak F_u$ from the left, $X\cdot Y$ for $Y\in\mathfrak F_u$ being the composition with $X$ on $\mathcal H[u\otimes w]$, and $\varphi(Y^\dagger X^\dagger XY)\le\lVert X\rVert^2\varphi(Y^\dagger Y)$.

⟨1⟩6. (4) holds.
 ⟨2⟩1. $\mathcal V$ is convex and weak* compact. **Proof.** By Lemma 3 and its proof $\mathcal V$ is the set of states that vanish on $\mathfrak L$.
 ⟨2⟩2. $\varphi\in\mathcal V$ implies $\varphi\circ\delta_s\in\mathcal V$. **Proof.** $\delta_s\tau_a\delta_s^{-1}=\tau_{e^sa}$, so $\delta_s\mathfrak L=\mathfrak L$.
 ⟨2⟩3. **QED.** A weak* limit point of $T^{-1}\int_0^T\varphi\circ\delta_s\,ds$ as $T\to\infty$ lies in $\mathcal V$ by ⟨2⟩1, ⟨2⟩2 and is invariant under $\delta$. Continuity of the unitary group follows from continuity in norm on $\mathfrak F_u$.

⟨1⟩7. **QED** by ⟨1⟩1, ⟨1⟩4, ⟨1⟩5 and ⟨1⟩6. $\square$

The one external fact used is the uniqueness theorem for boundary values of the Hardy class (F. and M. Riesz), a textbook statement that I have not looked up in this session.

## The comparison with lattices

| Lattices | Here |
|---|---|
| an indefinite object exists for every discriminant form | Theorem 1, the net $\mathfrak A$ exists for every unitary fusion category, by Lemma 0 |
| an isotropic subspace | $H_-\subset L^2(\mathbb R)$, isotropic for $\int fg$ and invariant under the affine group |
| passage to $z^\perp/z$ | a state that $\psi(H_-)$ annihilates, in all charged sectors |
| the result is positive definite for free, by the signature | **missing**: $1\notin\mathfrak L$ in Lemma 3 |

For lattices the signature decides the last line. Here Lemma 1 (K) decides it on the span of the $\psi(f)$ only, where $H_-$ costs exactly half. On products the ideal $\mathfrak L$ involves the braiding.

## Open

- **V.** For which inputs $(\mathcal M,z,r)$ is $\mathcal V\neq\emptyset$? For $\mathcal M=\mathrm{sVec}$ it holds by the Fermi sea.
- **From V to UR0.** Even with $\mathcal V\ne\emptyset$ three things are not proved. The net $\mathcal A_\varphi$ has to extend to a conformal net on the circle, it has to be completely rational, and its representation category has to be found. So V is not claimed to imply UR0.
- **From UR0 to V.** Not expected in general. V asks for a sector with lowest weight exactly $1/2$.
