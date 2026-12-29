# A geometric vacuum with every symmetry, and without local operators

**Question.** The card asks for a vector whose modular groups act geometrically and respect the category. Does the categorical data provide one?

**Answer.** Yes, for every unitary fusion category, by a free construction with no host and no limit. It satisfies every modular and positivity requirement. It fails in one point only, and there completely. The relative commutant that should hold the local operators of a bounded interval is trivial. So half-sided modular position is not the hard point. Locality is.

Written 29 December 2026. Status: proposed, unreviewed.

## 1. Statement

**Data.** $\mathcal D$ is a unitary fusion category, taken strict, with standard solutions of the conjugate equations. $X\in\mathcal D$ contains every simple object up to isomorphism and has a standard $R\in\operatorname{Hom}(1,X\otimes X)$ with $(R^*\otimes1)(1\otimes R)=1_X$. Such an $X$ exists, for instance $Y\oplus\bar Y$ with $Y$ the sum of the simple objects. $(Q,m,\iota)$ is an irreducible standard Q-system in $\mathcal D$, normalised by $m(\iota\otimes1)=1=m(1\otimes\iota)$ and $\iota^*\iota=1$, with the Frobenius relation $(1\otimes m)(m^*\otimes1)=m^*m=(m\otimes1)(1\otimes m^*)$. *Standard* means that $\omega(Z):=\iota^*m(1\otimes Z)m^*\iota=\iota^*m(Z\otimes1)m^*\iota$ on $\operatorname{End}(Q)$, and that this is a multiple of the categorical trace.

**Theorem F.** *There are a separable Hilbert space $H$, a unit vector $\Omega$, a unitary positive-energy representation $U$ of the Möbius group whose only invariant vectors are the multiples of $\Omega$, and von Neumann algebras $A(I)\subset B(I)$ for all proper intervals $I$ of the circle, such that*

1. *$B$ is isotonous and covariant, and $\Omega$ is cyclic and separating for every $B(I)$. The same holds for $A$ on $\overline{A(I)\Omega}$, which does not depend on $I$.*
2. *The modular group of $(B(I),\Omega)$ is $U$ of the dilations of $I$. In particular $(B(1,\infty)\subset B(0,\infty),\Omega)$ is a half-sided modular inclusion.*
3. *$A(I)\subset B(I)$ are factors of type III. There is a normal $\Omega$-preserving conditional expectation $E_I$ onto $A(I)$, and $E_J|_{B(I)}=E_I$ for $I\subset J$.*
4. *There is a full monoidal functor $\rho\colon\mathcal D\to\operatorname{End}A(I)$, and $B(I)$ is the extension of $A(I)$ by the Q-system $\rho(Q)$.*
5. *$A(1,\infty)'\cap B(0,\infty)=\mathbb C$.*

**Application.** Let $\mathcal C$ be any unitary fusion category. Take $\mathcal D=Z(\mathcal C)$ and for $Q$ the Lagrangian Q-system whose category of modules is $\mathcal C$. Then $A\subset B$ is of the type required by [UR0′](../../conjecture.md#1-statements), with a geometric vacuum, positive energy and compatible expectations. Compare [Guido, Longo and Wiesbrock](https://arxiv.org/abs/hep-th/9703129), Corollary 1.7, page 10. A half-sided modular inclusion gives a strongly additive local net exactly when $\Omega$ is cyclic for the relative commutant. Here clause 5 says that $B(1,\infty)'\cap B(0,\infty)=\mathbb C$, so the local net attached to the inclusion is trivial.

**What this closes.** Any argument for UR0 that uses only the modular inclusion, positivity of the energy, uniqueness of the vacuum, the Q-system and compatible expectations proves too much, since it would apply here. An argument has to produce elements of the relative commutant.

**What it does not close.** The factors here are not claimed to be hyperfinite. I expect them not to be. A selection principle that uses hyperfiniteness or the split property is not touched.

## 2. Inputs

- **I1.** [Guido–Longo–Wiesbrock](https://arxiv.org/abs/hep-th/9703129), §2.2, page 15. For the irreducible representation $U_1$ of lowest weight 1 on $H_1$ there are standard real subspaces $K(I)$ with isotony, $K(I)'=K(I')$, covariance and $\delta_I^{it}=U_1(\Lambda_I(t))$, $j_I=U_1(r_I)$. Put $S_I=j_I\delta_I^{1/2}$, with domain $K(I)+iK(I)$. Then $S_{I_1}\subset S_I$ for $I_1\subset I$, and $S_I^*=j_I\delta_I^{-1/2}=S_{I'}$.
- **I2.** Same source, pages 12 and 13. The restriction of $U_1$ to translations and dilations is the representation on $L^2(\mathbb R)$ in which dilations act as translations of the line. Hence $\langle h,\delta_I^{it}h'\rangle\to0$ as $|t|\to\infty$, and $\delta_I^{it}$ converges weakly to zero.
- **I3.** Textbook facts on von Neumann algebras. Tomita's theorem. In a $\sigma$-finite factor of type III all nonzero projections are equivalent. A factor is semifinite exactly when its modular groups are inner.

Inner products are linear in the second argument, so $\langle S_If,g\rangle=\langle S_I^*g,f\rangle$.

**Spaces over $\mathcal D$.** A $\mathcal D$-space is $\mathcal E=\bigoplus_dE_d\otimes d$ over the simple objects $d$, with separable Hilbert spaces $E_d=\operatorname{Hom}(d,\mathcal E)$. Bounded morphisms are bounded families in $\prod_dB(E_d,E'_d)$. They form a W*-category on which $\mathcal D$ acts by tensoring on either side. Put
$$\mathcal F=\bigoplus_{n\ge0}H_1^{\otimes n}\otimes X^{\otimes n},\qquad \Omega\colon1\to\mathcal F\ \text{the summand }n=0.$$

**Fields.** On the summand $n$ define $\ell(f)\colon X\otimes\mathcal F\to\mathcal F$ by $u\mapsto f\otimes u$. Define $\ell^\dagger(h)\colon X\otimes\mathcal F\to\mathcal F$ as the contraction of the first factor of $H_1^{\otimes n}$ with $\langle h,\cdot\rangle$ and of the first two factors of $X\otimes X^{\otimes n}$ with $R^*$, and as zero for $n=0$. Define $r(g),r^\dagger(h)\colon\mathcal F\otimes X\to\mathcal F$ in the same way at the right end. All are bounded, by $\lVert f\rVert$, $\lVert R\rVert\lVert h\rVert$ and so on. For fixed $I$ put
$$\varphi_L(f)=\ell(f)+\ell^\dagger(S_If),\ f\in D(S_I),\qquad \varphi_R(g)=r(g)+r^\dagger(S_I^*g),\ g\in D(S_I^*).$$
For $a\colon X\otimes\mathcal F\to\mathcal F$ and $b\colon Z\otimes\mathcal F\to\mathcal F$ write $a\cdot b=a(1_X\otimes b)$.

## 3. Lemmas

### F1. Left and right fields commute

*$\varphi_L(f)(1_X\otimes\varphi_R(g))=\varphi_R(g)(\varphi_L(f)\otimes1_X)$ on $X\otimes\mathcal F\otimes X$.*

⟨1⟩1. The identity holds on the summand $n=0$.
**Proof.** The left side is $f\otimes g\otimes1_{X\otimes X}+\langle S_If,g\rangle R^*$. The right side is $f\otimes g\otimes1_{X\otimes X}+\langle S_I^*g,f\rangle R^*$. They agree by the definition of the adjoint of an antilinear operator.

⟨1⟩2. The identity holds on the summands $n\ge1$.
**Proof.** Expand in four terms. In the terms $\ell r$, $\ell r^\dagger$ and $\ell^\dagger r$ the two operations act on different tensor factors, because $n\ge1$. So do they in $\ell^\dagger r^\dagger$ for $n\ge2$. For $n=1$ this term is zero on both sides, since the second contraction meets the vacuum.

⟨1⟩3. **QED.** **Proof.** ⟨1⟩1 and ⟨1⟩2.

### F2. Wick products

*For $f_1,\dots,f_n\in D(S_I)$ let $W(f_1,\dots,f_n)=\sum_{k=0}^n\ell(f_1)\cdots\ell(f_k)\cdot\ell^\dagger(S_If_{k+1})\cdots\ell^\dagger(S_If_n)\colon X^{\otimes n}\otimes\mathcal F\to\mathcal F$. Then*

(a) *$W(f_1,\dots,f_n)(1\otimes\Omega)=f_1\otimes\dots\otimes f_n\otimes1_{X^n}$,*
(b) *$W(f_1,\dots,f_n)(1\otimes\varphi_R(g))=\varphi_R(g)(W(f_1,\dots,f_n)\otimes1_X)$ for $g\in D(S_I^*)$,*
(c) *$W(f_1,\dots,f_n)^*=(1_{X^n}\otimes W(S_If_n,\dots,S_If_1))(R_n\otimes1_{\mathcal F})$, with $R_n\colon1\to X^{n}\otimes X^{n}$ the nested $R$.*

*The mirror statements hold for right products $W^R(g_1,\dots,g_n)\colon\mathcal F\otimes X^{\otimes n}\to\mathcal F$ with $S_I^*$, and $W^R(g_1,\dots,g_n)(\Omega\otimes1)=g_1\otimes\dots\otimes g_n\otimes1_{X^n}$.*

⟨1⟩1. (a) holds. **Proof.** Every $\ell^\dagger$ vanishes on $\Omega$, so only $k=n$ contributes.

⟨1⟩2. $\varphi_L(f_0)\cdot W(f_1,\dots,f_n)=W(f_0,\dots,f_n)+\langle S_If_0,f_1\rangle\,R^*\otimes W(f_2,\dots,f_n)$, the last term being absent for $n=0$.
**Proof.** $\ell^\dagger(h)\cdot\ell(f)=\langle h,f\rangle R^*\otimes1$. The products $\ell(f_0)\cdot(\dots)$ and the product of $\ell^\dagger(S_If_0)$ with the summand $k=0$ give $W(f_0,\dots,f_n)$. The products of $\ell^\dagger(S_If_0)$ with the summands $k\ge1$ give the last term.

⟨1⟩3. (b) holds. **Proof.** By induction with ⟨1⟩2, $W(f_1,\dots,f_n)$ is a sum of products of fields $\varphi_L$ and morphisms $T\otimes1_{\mathcal F}$. Both commute with $\varphi_R$ in the sense of (b), by F1 and trivially.

⟨1⟩4. (c) holds. **Proof.** From $(1\otimes R^*)(R\otimes1)=1_X$ one reads off $\ell(f)^*=(1_X\otimes\ell^\dagger(f))(R\otimes1)$ and $\ell^\dagger(h)^*=(1_X\otimes\ell(h))(R\otimes1)$. So the adjoint of the summand $k$ is $\ell(S_If_n)\cdots\ell(S_If_{k+1})\cdot\ell^\dagger(f_k)\cdots\ell^\dagger(f_1)$ composed with $R_n$. As $f_i=S_IS_If_i$, this is the summand $n-k$ of $W(S_If_n,\dots,S_If_1)$.

⟨1⟩5. **QED.** **Proof.** ⟨1⟩1, ⟨1⟩3, ⟨1⟩4, and reflection.

### F3. The commuting morphisms

For objects $c,d$ let $\mathcal M_I(c,d)$ be the set of bounded $x\colon c\otimes\mathcal F\to d\otimes\mathcal F$ with $x(1_c\otimes\varphi_R(g))=(1_d\otimes\varphi_R(g))(x\otimes1_X)$ for all $g\in D(S_I^*)$.

*(a) $\mathcal M_I$ is closed under composition, adjoints, weak limits and $1_e\otimes\cdot$, and contains $T\otimes1_{\mathcal F}$ for $T\in\operatorname{Hom}(c,d)$. (b) If $x\in\mathcal M_I(c,d)$ and $x(1_c\otimes\Omega)=0$, then $x=0$. (c) $\mathcal M_{I_1}\subset\mathcal M_I$ for $I_1\subset I$.*

⟨1⟩1. $\mathcal M_I$ is closed under adjoints.
**Proof.** By the mirror of F2(c), $\varphi_R(g)^*=(\varphi_R(S_I^*g)\otimes1_X)(1\otimes R)$, hence $\varphi_R(h)=(1\otimes R^*)(\varphi_R(S_I^*h)^*\otimes1_X)$. Taking the adjoint of the defining relation with $g=S_I^*h$ gives $(1_c\otimes\varphi_R(S_I^*h)^*)x^*=(x^*\otimes1_X)(1_d\otimes\varphi_R(S_I^*h)^*)$. Tensor with $1_X$ on the right and compose with $1\otimes R^*$. This is the relation for $x^*$ and $h$.

⟨1⟩2. The other claims of (a) hold. **Proof.** Immediate from the definition.

⟨1⟩3. (b) holds. **Proof.** Iterating the relation, $x(1_c\otimes W^R(g_1,\dots,g_n))=(1_d\otimes W^R(g_1,\dots,g_n))(x\otimes1_{X^n})$, by the mirror of F2 ⟨1⟩2. Apply it to $1_c\otimes\Omega\otimes1_{X^n}$. So $x$ vanishes on $c\otimes g_1\otimes\dots\otimes g_n\otimes X^n$ for all $n$ and all $g_i$ in a dense subspace of $H_1$. These span a dense subspace.

⟨1⟩4. (c) holds. **Proof.** $S_I^*\subset S_{I_1}^*$, so the condition for $I_1$ includes that for $I$.

⟨1⟩5. **QED.** **Proof.** ⟨1⟩1 to ⟨1⟩4.

### F4. The algebras and their modular theory

Let $H=\operatorname{Hom}(Q,\mathcal F)=\bigoplus_nH_1^{\otimes n}\otimes\operatorname{Hom}(Q,X^n)$ with $\langle\xi,\eta\rangle=\omega(\xi^*\eta)$, and $\Omega_Q=\Omega\iota^*$, a unit vector. On $\mathcal B_I=\mathcal M_I(Q,1)$ put
$$x\cdot y=x(1_Q\otimes y)(m^*\otimes1),\quad x^\sharp=(\iota^*m\otimes1)(1_Q\otimes x^*),\quad \pi(x)\xi=x(1_Q\otimes\xi)m^*.$$

*$\pi$ is a faithful normal \*-representation of the von Neumann algebra $\mathcal B_I$. For $B(I):=\pi(\mathcal B_I)$ the vector $\Omega_Q$ is cyclic and separating, the modular operator is $\Delta_I=\bigoplus_n\delta_I^{\otimes n}\otimes1$, and $B(I)$ is generated by the elements $\pi(W(f_1,\dots,f_n)(T\otimes1))$ with $f_i\in D(S_I)$ and $T\in\operatorname{Hom}(Q,X^n)$.*

⟨1⟩1. $x\mapsto\tilde x=(1_Q\otimes x)(m^*\otimes1)$ is an isomorphism of $(\mathcal B_I,\cdot,\sharp)$ onto the algebra of those $y\in\mathcal M_I(Q,Q)$ that commute with the left action of $Q$. The latter is a von Neumann algebra.
**Proof.** $x=(\iota^*\otimes1)\tilde x$. Coassociativity gives $\tilde x\tilde y=\widetilde{x\cdot y}$. The Frobenius relation gives $\widetilde{x^\sharp}=((1\otimes\iota^*)m^*m\otimes1)(1_Q\otimes x^*)=(m\otimes1)(1_Q\otimes x^*)=\tilde x^*$. Commutation with the $Q$-action is preserved by adjoints, again by Frobenius, and by weak limits.

⟨1⟩2. $\pi$ is a normal \*-representation, and $\pi(x)\Omega_Q=x(1_Q\otimes\Omega)$.
**Proof.** Multiplicativity is coassociativity. The second claim is $(1\otimes\iota^*)m^*=1$. For the involution let $Y=(1_Q\otimes\xi^*)x^*\eta\colon Q\to Q\otimes Q$. Then $(\pi(x)\xi)^*\eta=mY$ and $\xi^*\pi(x^\sharp)\eta=(\iota^*m\otimes1)(1\otimes Y)m^*$. By associativity $\omega(mY)=\iota^*m(m\otimes1)(1\otimes Y)m^*\iota$. By coassociativity and $(1\otimes\iota^*m)(m^*\otimes1)=m$ the value of $\omega$ on the second is the same.

⟨1⟩3. $\pi$ is injective, and $B(I)$ is a von Neumann algebra. **Proof.** ⟨1⟩2 and F3(b). The image of a normal injective \*-homomorphism is a von Neumann algebra.

⟨1⟩4. For $y=W^R(g_1,\dots,g_n)(1\otimes T)$, $g_i\in D(S_I^*)$, the operator $\pi^R(y)\xi=y(\xi\otimes1_Q)m^*$ commutes with $B(I)$. These operators form a \*-algebra $N^R$ with $\pi^R(y)\Omega_Q=g_1\otimes\dots\otimes g_n\otimes T$.
**Proof.** Commutation is coassociativity together with $y(x\otimes1_Q)=x(1_Q\otimes y)$, which is the iterated relation in F3. The rest is the mirror of ⟨1⟩2 and F2, using the second form of $\omega$.

⟨1⟩5. $\Omega_Q$ is cyclic and separating for $B(I)$, and already cyclic for the algebra $N_0$ generated by the $\pi(W(f_1,\dots,f_n)(T\otimes1))$.
**Proof.** By ⟨1⟩2 and F2(a) $N_0\Omega_Q$ contains the span $D_0$ of the $f_1\otimes\dots\otimes f_n\otimes T$ with $f_i\in D(S_I)$, which is dense. By ⟨1⟩4 $N^R\Omega_Q$ is dense and $N^R\subset B(I)'$.

⟨1⟩6. Put $T^\sharp=(\iota^*m\otimes1)(1_Q\otimes T^*\otimes1)(1_Q\otimes R_n)$ for $T\in\operatorname{Hom}(Q,X^n)$. This is an antiunitary involution, and it equals its mirror image. Let $J_I(h_1\otimes\dots\otimes h_n\otimes T)=j_Ih_n\otimes\dots\otimes j_Ih_1\otimes T^\sharp$ and $\mathcal S=J_I\Delta_I^{1/2}$. Then $\mathcal Sb\,\Omega_Q=b^*\Omega_Q$ for the generators $b$ of $N_0$, and $\mathcal S^*b\,\Omega_Q=b^*\Omega_Q$ for the generators $b$ of $N^R$.
**Proof.** The first claims are the properties of the conjugation of morphisms with standard solutions, applied to $T^*$, and the trace property. By F2(c) $(W(f_1,\dots,f_n)(T\otimes1))^\sharp=W(S_If_n,\dots,S_If_1)(T^\sharp\otimes1)$. Apply F2(a). The mirror argument uses $S_I^*=j_I\delta_I^{-1/2}$ and $\mathcal S^*=J_I\Delta_I^{-1/2}$.

⟨1⟩7. $D_0$ is a core for $\mathcal S$, and its mirror for $\mathcal S^*$. The spans in ⟨1⟩6 are \*-algebras.
**Proof.** $D_0$ is dense, contained in the domain of $\Delta_I^{1/2}$ and invariant under $\Delta_I^{it}$. By F2 ⟨1⟩2 and (c) the span of the $W(f_1,\dots,f_n)(T\otimes1)$ is closed under products and $\sharp$.

⟨1⟩8. The Tomita operators satisfy $S_{N_0}=S_{B(I)}=\mathcal S$, and $B(I)=N_0''$.
**Proof.** By ⟨1⟩6 and ⟨1⟩7 $\mathcal S\subset S_{N_0''}\subset S_{B(I)}$ and $\mathcal S^*\subset S_{N^{R\prime\prime}}\subset S_{B(I)'}$. Always $S_{B(I)}\subset S_{B(I)'}^*$. So $S_{B(I)}\subset\mathcal S^{**}=\mathcal S$. All are equal. By Tomita's theorem $N_0'=J_IN_0''J_I$ and $B(I)'=J_IB(I)J_I$. From $B(I)'\subset N_0'$ we get $B(I)\subset N_0''$.

⟨1⟩9. **QED.** **Proof.** ⟨1⟩3, ⟨1⟩5 and ⟨1⟩8. The polar decomposition of $\mathcal S$ gives $\Delta_I$.

### F5. Trivial relative commutant

*Let $I=(0,\infty)$ and $I_1=(1,\infty)$. If $x\in\mathcal M_I(c,d)$ satisfies $x(1_c\otimes y)=(1_d\otimes y)x$ for all $y\in\mathcal M_{I_1}(1,1)$, then $x=T\otimes1_{\mathcal F}$ with $T\in\operatorname{Hom}(c,d)$.*

⟨1⟩1. There are $f_s\in H_1$, $s\ge0$, in the domains of $S_I$ and of $S_I^*$, and $f'_s\in D(S_{I_1})$, with $\lVert f_s\rVert=\lVert f_0\rVert\ne0$, with $\lVert f_s\rVert,\lVert S_If_s\rVert,\lVert S_I^*f_s\rVert$ constant in $s$, with $f_s,\,S_If_s,\,S_I^*f_s\to0$ weakly, and with $\lVert f_s-f'_s\rVert+\lVert S_I(f_s-f'_s)\rVert\to0$ as $s\to\infty$.
**Proof.**
 ⟨2⟩1. Choose the sign $\varepsilon$ such that $\delta_I^{i\varepsilon s}$ dilates $I_1$ into itself for $s\ge0$. Let $h\in D(S_{I_1})$, $h\ne0$, let $g$ be a Gaussian, $f_0=\int g(t)\,\delta_I^{i\varepsilon t}h\,dt$ and $f_s=\delta_I^{i\varepsilon s}f_0$. For a narrow $g$ we have $f_0\ne0$. **Proof.** Strong continuity.
 ⟨2⟩2. $f_0$ is entire analytic for $\delta_I^{it}$, so it lies in the domains of $\delta_I^{\pm1/2}$. The norms are constant and the weak limits are zero. **Proof.** Gaussian smearing. $S_I$ and $S_I^*$ commute with $\delta_I^{it}$. Use I2.
 ⟨2⟩3. Let $f'_s$ be the integral over $t\ge-s$ of $g(t)\,\delta_I^{i\varepsilon(t+s)}h$. It lies in $D(S_{I_1})$, and the last claim holds. **Proof.** For $t+s\ge0$ covariance gives $\delta_I^{i\varepsilon(t+s)}h\in D(S_{I_1})$. $S_{I_1}$ is the restriction of $S_I$, and $S_I\delta_I^{i\varepsilon(t+s)}h=\delta_I^{i\varepsilon(t+s)}S_Ih$ is bounded and continuous. As $S_{I_1}$ is closed, the integral lies in its domain. The difference is an integral over $t<-s$, bounded in both norms by $(\lVert h\rVert+\lVert S_Ih\rVert)\int_{t<-s}g$.
 ⟨2⟩4. **QED.** **Proof.** ⟨2⟩1 to ⟨2⟩3.

⟨1⟩2. Let $y_s=W(f_s,f_s)(R\otimes1)$, $y'_s=W(f'_s,f'_s)(R\otimes1)$ and $z_s=W^R(f_s,f_s)(1\otimes R)$, all $\mathcal F\to\mathcal F$. Then $y'_s\in\mathcal M_{I_1}(1,1)$, $\lVert y_s-y'_s\rVert\to0$, $y_s\Omega=z_s\Omega$, and $x(1_c\otimes z_s)=(1_d\otimes z_s)x$.
**Proof.** F2(b) for $I_1$. $W$ is bilinear and bounded by the graph norms of $S_I$, which on $D(S_{I_1})$ are those of $S_{I_1}$. F2(a) and its mirror give $f_s\otimes f_s\otimes R$ in both cases. The last claim is the iterated relation of F3, for which $f_s\in D(S_I^*)$ is needed.

⟨1⟩3. Let $\xi=x(1_c\otimes\Omega)\colon c\to d\otimes\mathcal F$. Then $\lVert(1_d\otimes y_s)\xi-(1_d\otimes z_s)\xi\rVert\to0$.
**Proof.** $(1_d\otimes z_s)\xi=x(1_c\otimes z_s\Omega)=x(1_c\otimes y_s)(1_c\otimes\Omega)$ by ⟨1⟩2. Replace $y_s$ by $y'_s$, commute it with $x$ by hypothesis, and replace it back. The error is at most $2\lVert x\rVert\lVert y_s-y'_s\rVert$ up to the norm of $\Omega$.

⟨1⟩4. Let $C^L_s$ insert $f_s\otimes f_s\otimes R$ directly to the right of $d$ and $C^R_s$ insert it at the right end. Then $(1_d\otimes y_s)\xi-C^L_s\xi\to0$ and $(1_d\otimes z_s)\xi-C^R_s\xi\to0$ in norm.
**Proof.** The remaining terms of $W(f_s,f_s)$ contain $\ell^\dagger(S_If_s)$ next to $\xi$. For $h_s$ bounded and weakly convergent to zero, $\ell^\dagger(h_s)$ applied to a finite sum of elementary tensors tends to zero in norm. The operators are uniformly bounded, so this holds for every fixed $\xi$. On the right use $S_I^*f_s\to0$ weakly.

⟨1⟩5. Write $\xi=\sum_n\xi_n$ by particle number and $\xi_+=\sum_{n\ge1}\xi_n$. Then $C^L_s\xi_0=C^R_s\xi_0$, $\lVert C^L_s\xi_+\rVert=\lVert C^R_s\xi_+\rVert=\lVert f_0\rVert^2\lVert R\rVert\lVert\xi_+\rVert$ and $\langle C^L_s\xi_+,C^R_s\xi_+\rangle\to0$.
**Proof.** For $n=0$ there is nothing between the two places of insertion. The norms hold because particle numbers $n+2$ are orthogonal for different $n$ and the inserted vector is a normalised cup. The inner product is a sum over $n$ of terms bounded by a constant times $\lVert\xi_n\rVert^2$. In each term with $n\ge1$ the vector $f_s$ is paired with the first tensor factor of the fixed $\xi_n$, so the term tends to zero. Dominated convergence.

⟨1⟩6. $\xi_+=0$. **Proof.** By ⟨1⟩3, ⟨1⟩4 and ⟨1⟩5, $0=\lim\lVert(C^L_s-C^R_s)\xi_+\rVert^2=2\lVert f_0\rVert^4\lVert R\rVert^2\lVert\xi_+\rVert^2$.

⟨1⟩7. **QED.** **Proof.** By ⟨1⟩6 $x(1_c\otimes\Omega)=T\otimes\Omega$ with $T\in\operatorname{Hom}(c,d)$. Then $x-T\otimes1_{\mathcal F}$ lies in $\mathcal M_I(c,d)$ and kills $1_c\otimes\Omega$, so it vanishes by F3(b).

## 4. Proof of Theorem F

For $y\in\mathcal A_I:=\mathcal M_I(1,1)$ the element $y(\iota^*\otimes1)\in\mathcal B_I$ acts on $H$ by $\xi\mapsto y\xi$. Let $A(I)\subset B(I)$ be the image. Let $U(g)=\bigoplus_nU_1(g)^{\otimes n}\otimes1$.

⟨1⟩1. Clause 1 holds, and $U$ has positive energy with $\Omega_Q$ as its only invariant vector up to multiples.
**Proof.** Isotony is F3(c). Covariance of $K(I)$ gives $U(g)\varphi_R(h)U(g)^*=\varphi_R(U_1(g)h)$ and so $U(g)B(I)U(g)^*=B(gI)$. Cyclicity and separation are in F4. On $n$ particles the conformal Hamiltonian is at least $n$, and $\operatorname{Hom}(Q,1)=\mathbb C\iota^*$. The closure of $A(I)\Omega_Q$ is $\operatorname{Hom}(1,\mathcal F)\iota^*$, by F4 for the trivial Q-system.

⟨1⟩2. Clause 2 holds. **Proof.** F4 and I1. The dilations of $(0,\infty)$ map $(1,\infty)$ into itself for one sign of the parameter.

⟨1⟩3. For all $I$, $A(I)'\cap B(I)=\mathbb C$. Clause 5 holds.
**Proof.** By covariance take $I=(0,\infty)$. If $x\in\mathcal B_I$ commutes with $y\in\mathcal A_{I_1}$, then $x(1_Q\otimes y)=yx$, by the counit relation. F5 with $c=Q$, $d=1$ gives $x\in\operatorname{Hom}(Q,1)\otimes1=\mathbb C\,\iota^*\otimes1$.

⟨1⟩4. $A(I)$ and $B(I)$ are factors of type III.
**Proof.** Factors by ⟨1⟩3. If $B(I)$ were semifinite, its modular group would be $\operatorname{Ad}h^{it}$ with unitaries $h^{it}\in B(I)$ that it fixes. Then $h^{it}\Omega_Q$ is fixed by $\Delta_I^{it}$. By I2 the matrix elements of $\Delta_I^{it}$ on $n\ge1$ particles vanish at infinity, so $h^{it}\Omega_Q\in\mathbb C\Omega_Q$, $h^{it}$ is a scalar and $\Delta_I^{it}=1$. This is false, as $\operatorname{Hom}(1,X^2)\ne0$. The same argument applies to $A(I)$, which is the case of the trivial Q-system.

⟨1⟩5. Clause 3 holds. **Proof.** $E_I(x)=x(\iota\otimes1_{\mathcal F})\in\mathcal A_I$ is normal, unital, completely positive and the identity on $\mathcal A_I$. $\Omega^*x(1_Q\otimes\Omega)$ lies in $\operatorname{Hom}(Q,1)$, so it is $\lambda\iota^*$ with $\lambda=\Omega^*x(\iota\otimes\Omega)$. Hence $\langle\Omega_Q,\pi(x)\Omega_Q\rangle=\lambda=\Omega^*E_I(x)\Omega$. The formula does not depend on $I$.

⟨1⟩6. For every $c\ne0$ in $\mathcal D$ there is a unitary $W_c\in\mathcal M_I(c,1)$.
**Proof.**
 ⟨2⟩1. $\mathcal L=\mathcal M_I(1\oplus c,1\oplus c)$ is a factor. **Proof.** A central element commutes with $1\otimes y$ for $y\in\mathcal A_I$, so by F5 it is $T\otimes1$. $T$ is central in $\operatorname{End}(1\oplus c)$. Every simple $c'\subset c$ is contained in some $X^n$, so $\mathcal M_I(c',1)$ contains some $W(f_1,\dots,f_n)(T'\otimes1)\ne0$. Commutation with it makes the values of $T$ on $c'$ and on $1$ equal.
 ⟨2⟩2. $\mathcal L$ is $\sigma$-finite and of type III. **Proof.** It acts faithfully on a separable space, and its corner at $1$ is $\mathcal A_I$, of type III by ⟨1⟩4.
 ⟨2⟩3. **QED.** **Proof.** The projections on $1$ and on $c$ are equivalent in $\mathcal L$ by I3.

⟨1⟩7. $\rho_c(a)=W_c(1_c\otimes a)W_c^*$ and $\rho(T)=W_d(T\otimes1)W_c^*$ for $T\in\operatorname{Hom}(c,d)$ define a full and faithful monoidal functor $\mathcal D\to\operatorname{End}\mathcal A_I$.
**Proof.** $\rho_c(a)\in\mathcal M_I(1,1)$ by F3(a). If $t\rho_c(a)=\rho_d(a)t$ for all $a$, then $W_d^*tW_c\in\mathcal M_I(c,d)$ satisfies the hypothesis of F5, so $t=\rho(T)$. The unitaries $W_c(1_c\otimes W_d)W_{c\otimes d}^*\in\mathcal A_I$ intertwine $\rho_{c\otimes d}$ and $\rho_c\rho_d$. Their coherence is the strict associativity of the tensor product.

⟨1⟩8. Clause 4 holds. **Proof.** Put $v=W_Q\in\mathcal B_I$. Every $x\in\mathcal B_I$ is $av$ with $a=xW_Q^*\in\mathcal A_I$. Further $v\cdot a=W_Q(1_Q\otimes a)=\rho_Q(a)v$ and $v\cdot v=W_Q(1_Q\otimes W_Q)(m^*\otimes1)=\rho(m^*)v$, up to the identification of $\rho_{Q\otimes Q}$ with $\rho_Q\rho_Q$ in ⟨1⟩7. These are the defining relations of the extension by $\rho(Q)$.

⟨1⟩9. **QED.** **Proof.** ⟨1⟩1 to ⟨1⟩5 and ⟨1⟩8.

## 5. Remarks, not results

- **The same construction in pair 1.** The Opus prover of pair 1 wrote [free-host.md](../../01-holomorphic-host/opus/free-host.md) within the same minutes, on the same Fock space and with the same conclusion. The two texts are independent. Its [review](../../01-holomorphic-host/fable/review-free-host.md) finds one gap there, F1, that the category of the inclusion is not identified. Clause 4 here, with §4 ⟨1⟩6 to ⟨1⟩8, identifies it: $\rho$ is full on all of $\mathcal D$ and $B(I)$ is the extension by $\rho(Q)$. With $\mathcal D=Z(\mathcal C)$ and $Q$ Lagrangian this is the Q-system that UR0′ asks for, associator included.
- The construction is the planar version of the free Araki–Woods factor. The idea of the graded Fock space is due to Guionnet, Jones and Shlyakhtenko ([arXiv:0712.2904](https://arxiv.org/abs/0712.2904)). Their paper treats the tracial case. The Möbius covariant version and F5 were derived here, and I have not searched the literature for an earlier statement.
- The commutant of $B(I)$ is generated by the right fields of $I$, by F4 ⟨1⟩8. So the family satisfies duality between left and right algebras, which is what remains of locality.
- An irreducible Q-system in a unitary fusion category can be normalised to be standard. I use this from memory for the Lagrangian Q-system of the centre. It enters as a hypothesis of Theorem F and is unverified in the application until a source is read.
- **A hyperfinite variant, with a degenerate vacuum.** Let $N_a\subset M_a$ be the Longo–Rehren inclusion of $\mathcal C$ on the hyperfinite III$_1$ factor, $E_a$ its expectation and $\varphi_a$ a faithful normal state with $\varphi_a\circ E_a=\varphi_a$. Let $\mathcal B$ be any strongly additive net with hyperfinite interval algebras. Put $M=M_a\,\bar\otimes\,\mathcal B(0,\infty)$, $M_1=M_a\,\bar\otimes\,\mathcal B(1,\infty)$, $N=N_a\,\bar\otimes\,\mathcal B(0,\infty)$ with the product of $\varphi_a$ and the vacuum. The modular group is the product, so $M_1\subset M$ is half-sided modular, and $E_a\otimes\mathrm{id}$ preserves $M_1$, $M_1'\cap M=\mathcal B(0,1)$ and the state. All factors are hyperfinite and the category is $\mathcal C$. Only cyclicity for the relative commutant fails, because the translations act trivially on $M_a$. So hyperfiniteness does not rescue a purely modular argument either, unless uniqueness of the vacuum is used with it. Whether hyperfiniteness and uniqueness of the vacuum together allow a model with trivial relative commutant is open.
