# Which part of an action is soft?

*29 December 2026, Opus 5.6, pair 1. Unreviewed. Proposed result. [Pair 5](../../05-correlators-and-positivity/opus/README.md) noted independently that free constructions should give covariance and positive energy without locality.*

**Question.** UR0′ asks for a net with a vacuum, Möbius covariance, positive energy, a $\mathcal C$-action with finite-index fixed points, and locality. Which of these can be had for every unitary fusion category by a construction that is uniform in $\mathcal C$?

**Answer.** All of them except locality, with one explicit formula. In that model the local part is trivial. So an argument for UR0′ that uses only positivity, covariance, modular theory, duality and fusion cannot succeed, and locality has to enter from the start.

## 1. Data and conventions

$\mathcal C$ is a unitary fusion category, taken strict. $\operatorname{Tr}_A$ is the unnormalised categorical trace on $\operatorname{End}(A)$, $\operatorname{Tr}_1=1$ on $\operatorname{End}(1)=\mathbb C$. $d_A=\operatorname{Tr}_A(1)$ and $\dim\mathcal C=\sum_{Y}d_Y^2$ over $Y\in\operatorname{Irr}\mathcal C$. Hilbert space inner products are linear in the second variable.

**The object.** Let $W$ be the sum of all simple objects of $Z(\mathcal C)$, once each, and $X=W\oplus\overline W$. With a standard solution $r:1\to\overline WW$, $\bar r:1\to W\overline W$ of the duality equations put $R=\bar r\oplus r\in\operatorname{Hom}_{Z(\mathcal C)}(1,X\otimes X)$. Then
$$(R^*\otimes1_X)(1_X\otimes R)=1_X=(1_X\otimes R^*)(R\otimes1_X),\tag{1}$$
where the two equations are the adjoints of each other, and
$$R^*(1_X\otimes s)R=\operatorname{Tr}_X(s)=R^*(s\otimes1_X)R .\tag{2}$$
$e_{Y,Z}:Y\otimes Z\to Z\otimes Y$ is the unitary half-braiding of $Z\in Z(\mathcal C)$ with $Y\in\mathcal C$. It is natural in $Y$ for morphisms of $\mathcal C$ and in $Z$ for morphisms of $Z(\mathcal C)$, called *central* below, and is multiplicative in both. I write $X^n$ for $X^{\otimes n}$ and omit the forgetful functor.

**The one-particle space.** $U$ is an irreducible representation of $\mathrm{PSL}(2,\mathbb R)$ on $K$ with lowest weight $h\ge1$, extended antiunitarily by the reflections. [Brunetti, Guido and Longo, Proposition 5.2 and Theorem 5.5, pp. 14–16](https://arxiv.org/pdf/math-ph/0203021#page=14) give standard real subspaces $H(J)\subset K$, one for each interval $J$ of the circle, with
$$H(J_1)\subset H(J_2)\ (J_1\subset J_2),\quad U(g)H(J)=H(gJ),\quad H(J)'=H(J'),\quad \Delta_J^{it}=U(\Lambda_J(-2\pi t)),$$
where $H'$ is the symplectic complement and $\Lambda_J$ the dilations of $J$. Let $S_J=J_J\Delta_J^{1/2}$ be the closed antilinear involution with $S_J(h+ik)=h-ik$ on $D(S_J)=H(J)+iH(J)$. Then $S_{J_1}\subset S_{J_2}$ for $J_1\subset J_2$, and $S_{J'}=S_J^*$.

**Spaces.** For $A,B\in\mathcal C$ let
$$\mathcal F_A^B=\bigoplus_{n\ge0}\operatorname{Hom}_{\mathcal C}(A,X^n\otimes B)\otimes K^{\otimes n},\qquad\langle f\otimes\xi,g\otimes\eta\rangle=\operatorname{Tr}_A(f^*g)\langle\xi,\eta\rangle .$$
$\mathcal H=\mathcal F_1^1$ and $\Omega=1\in\operatorname{Hom}(1,1)$. For $t\in\operatorname{Hom}(A',A)$ let $t^\sharp:\mathcal F_A^B\to\mathcal F_{A'}^B$ be $f\mapsto f\circ t$. It is bounded.

**Fields.** For $h\in D(S_J)$ define $\varphi(h)=c(h)+a(h):\mathcal F_A^B\to\mathcal F_{XA}^B$ by
$$c(h)(f\otimes\xi)=(1_X\otimes f)\otimes(h\otimes\xi),\qquad a(h)(f\otimes\xi)=(R^*\otimes1)(1_X\otimes f)\otimes\langle S_Jh,\cdot\rangle_1\xi ,$$
where $\langle k,\cdot\rangle_1$ contracts the first factor of $K^{\otimes n}$ and $a(h)=0$ for $n=0$. For $k\in D(S_{J})$ the right fields $\varphi_r(k)=c_r(k)+a_r(k):\mathcal F_A^1\to\mathcal F_{AX}^1$ are the mirror images,
$$c_r(k)(f\otimes\xi)=(f\otimes1_X)\otimes(\xi\otimes k),\qquad a_r(k)(f\otimes\xi)=(1\otimes R^*)(f\otimes1_X)\otimes\langle S_{J}k,\cdot\rangle_n\xi .$$
All these are bounded, since $\lVert R\rVert<\infty$, and $\varphi(h)t^\sharp=(1_X\otimes t)^\sharp\varphi(h)$.

**Algebras.** For $T\in\operatorname{Hom}_{\mathcal C}(1,X^p)$ and $h_i\in D(S_J)$ let
$$W(T;h_1,\dots,h_p)=T^\sharp\varphi(h_1)\cdots\varphi(h_p),\qquad W_r(T;k_1,\dots,k_p)=T^\sharp\varphi_r(k_p)\cdots\varphi_r(k_1)$$
on $\mathcal H$. $M^0(J)$ is the span of all $W(T;h)$ with $h_i\in D(S_J)$ and $M(J)=M^0(J)''$. $M_r^0(J)$ and $M_r(J)$ are defined with $W_r$.

**Theorem F.** For every unitary fusion category $\mathcal C$ the following hold.

1. *Vacuum and covariance.* $M(J_1)\subset M(J_2)$ for $J_1\subset J_2$. $\hat U(g)=\bigoplus_n1\otimes U(g)^{\otimes n}$ has positive energy, $\hat U(g)M(J)\hat U(g)^*=M(gJ)$, and $\Omega$ is up to a factor the only vector invariant under $\hat U(\Lambda_J)$. $\Omega$ is cyclic and separating for every $M(J)$, and $M(J)$ is a factor.
2. *Modular covariance and duality.* The modular group of $(M(J),\Omega)$ is $\hat U(\Lambda_J(-2\pi t))$, and $M(J)'=M_r(J')$.
3. *Action.* For $Y\in\operatorname{Irr}\mathcal C$ there is a normal unital completely positive map $\phi_Y$ of $M(J)$, compatible with inclusions, commuting with $\operatorname{Ad}\hat U(g)$ and preserving the vacuum, such that $\phi_1=\mathrm{id}$, the $\phi_Y$ are linearly independent, and
$$\phi_Y\phi_{Y'}=\sum_Z\frac{d_Z}{d_Yd_{Y'}}\dim\operatorname{Hom}(Z,Y'\otimes Y)\,\phi_Z .$$
4. *Fixed points.* $E=\sum_Y\frac{d_Y^2}{\dim\mathcal C}\phi_Y$ is a vacuum-preserving conditional expectation onto the common fixed points $A(J)$, which are generated by the $W(T;h)$ with central $T\in\operatorname{Hom}_{Z(\mathcal C)}(1,X^p)$. $E-(\dim\mathcal C)^{-1}\mathrm{id}$ is completely positive, so the index is finite, $A(J)$ is a factor and $A(J)'\cap M(J)=\mathbb C$.
5. *No local operators.* $M(J)\cap M(J')'=\mathbb C$.

## 2. Combinatorics

**Lemma 1 (adjoints).** $T^\dagger=(T^*\otimes1_{X^p})R_p$ defines an antiunitary involution of $\operatorname{Hom}_{\mathcal C}(1,X^p)$, where $R_1=R$ and $R_{p+1}=(1_X\otimes R_p\otimes1_X)R\in\operatorname{Hom}(1,X^{p+1}\otimes X^{p+1})$. It equals $(1_{X^p}\otimes T^*)R_p$. Moreover $W(T;h_1,\dots,h_p)^*=W(T^\dagger;S_Jh_p,\dots,S_Jh_1)$, and the mirror statement holds for $W_r$.

**⟨1⟩1.** $R_p$ satisfies (1) and (2) with $X^p$ in place of $X$.

**Proof.** Induction on $p$ by nesting, using (1) and (2) for $X$ and multiplicativity of the categorical trace.

**⟨1⟩2.** $T\mapsto T^\dagger$ is antiunitary with square $1$.

**Proof.** $(T_1^\dagger)^*T_2^\dagger=R_p^*(T_1T_2^*\otimes1)R_p=\operatorname{Tr}_{X^p}(T_1T_2^*)=T_2^*T_1$ by ⟨1⟩1. Also $(T^\dagger)^\dagger=(R_p^*(T\otimes1)\otimes1)R_p=(R_p^*\otimes1)(1\otimes R_p)T=T$.

**⟨1⟩3.** $(1\otimes T^*)R_p=T^\dagger$.

**Proof.** Put $b(T_1,T_2)=(T_1^*\otimes T_2^*)R_p=T_2^*T_1^\dagger=\langle T_2,T_1^\dagger\rangle$. By ⟨1⟩2, $\langle T_2,T_1^\dagger\rangle=\langle T_1^{\dagger\dagger},T_2^\dagger\rangle=\langle T_1,T_2^\dagger\rangle$, so $b$ is symmetric. Hence $T_2^*(1\otimes T_1^*)R_p=b(T_2,T_1)=b(T_1,T_2)=T_2^*T_1^\dagger$ for all $T_2$.

**⟨1⟩4.** $\varphi(h)^*=(R\otimes1_A)^\sharp\varphi(S_Jh):\mathcal F_{XA}^B\to\mathcal F_A^B$ for $h\in D(S_J)$.

> **⟨2⟩1.** $c(h)^*=(R\otimes1_A)^\sharp a(S_Jh)$.
>
> **Proof.** For $f\in\operatorname{Hom}(A,X^nB)$, $g\in\operatorname{Hom}(XA,X^{n+1}B)$ the morphism part of the right side on $g$ is $(R^*\otimes1)(1_X\otimes g)(R\otimes1_A)$. Its trace against $f$ is $\operatorname{Tr}_A\bigl((R^*\otimes1_A)(1_X\otimes(1_X\otimes f^*)g)(R\otimes1_A)\bigr)=\operatorname{Tr}_{XA}((1_X\otimes f^*)g)$ by (2). The vector parts agree since $S_J^2=1$ on $D(S_J)$.
>
> **⟨2⟩2.** $a(h)^*=(R\otimes1_A)^\sharp c(S_Jh)$.
>
> **Proof.** For $g\in\operatorname{Hom}(XA,X^{n-1}B)$ we need $\operatorname{Tr}_{XA}((1_X\otimes f^*)(R\otimes1)g)=\operatorname{Tr}_A(f^*(1_X\otimes g)(R\otimes1_A))$. By (2) the left side is $\operatorname{Tr}_A$ of $(R^*\otimes1_A)(1_X\otimes1_X\otimes f^*)(1_X\otimes R\otimes1)(1_X\otimes g)(R\otimes1_A)$, and $(R^*\otimes1_X)(1_X\otimes R)=1_X$ by (1) turns this into the right side.
>
> **⟨2⟩3. QED.** Add ⟨2⟩1 and ⟨2⟩2.

**⟨1⟩5. QED.** The adjoint of $T^\sharp:\mathcal F_{X^p}^1\to\mathcal H$ is $(T^*)^\sharp$, since $\operatorname{Tr}_{X^p}(f^*gT^*)=T^*f^*g$. By ⟨1⟩4 and naturality of $\varphi$, $W(T;h)^*g=[\varphi(S_Jh_p)\cdots\varphi(S_Jh_1)g]\circ(1_{X^p}\otimes T^*)R_p$, which is the claim by ⟨1⟩3. The mirror statement is proved in the same way.

**Lemma 2 (normal order).** For $T\in\operatorname{Hom}_{\mathcal C}(1,X^p)$ and $h_i\in D(S_J)$ put
$$N(T;h_1,\dots,h_p)=\sum_{j=0}^pT^\sharp c(h_1)\cdots c(h_{p-j})a(h_{p-j+1})\cdots a(h_p).$$
Then $N(T;h)\Omega=T\otimes h_1\otimes\cdots\otimes h_p$, and
$$W(T;h)=\sum_\pi\prod_{(i<j)\in\pi}\langle S_Jh_i,h_j\rangle\,N(R_\pi^*T;h_{u_1},\dots,h_{u_s}),\tag{3}$$
where $\pi$ runs over the non-crossing partial pairings of $\{1,\dots,p\}$ with no unpaired point below an arc, $u_1<\dots<u_s$ are the unpaired points and $R_\pi^*:X^p\to X^s$ is made of the arcs. Hence $M^0(J)$ is the span of the $N(T;h)$. The mirror statement holds for $M^0_r(J)$, with $N_r(T;k)\Omega=T\otimes k_1\otimes\cdots\otimes k_p$.

**⟨1⟩1.** $a(h)c(k)=\langle S_Jh,k\rangle(R^*\otimes1_A)^\sharp$ on $\mathcal F_A^B$.

**Proof.** $a(h)c(k)f=(R^*\otimes1)(1_X\otimes1_X\otimes f)\langle S_Jh,k\rangle=f\circ(R^*\otimes1_A)\langle S_Jh,k\rangle$.

**⟨1⟩2.** (3) holds.

**Proof.** Expand $\varphi(h_1)\cdots\varphi(h_p)$ in words in $c$ and $a$. Repeated use of ⟨1⟩1 on an adjacent pair $a\,c$ brings a word to the form $c\cdots c\,a\cdots a$. The removed pairs form a $\pi$ as described, and for given $\pi$ and given number $j$ of remaining letters $a$ exactly one word reduces to it. Compose with $T$.

**⟨1⟩3. QED.** $a$ kills level zero, so only $j=0$ contributes to $N(T;h)\Omega$, which gives $(1_{X^p}\otimes1)T\otimes h$. In (3) the term with $\pi=\emptyset$ is $N(T;h)$ and all others have $s<p$, so the triangular system can be solved for $N$ within $M^0(J)$.

**Lemma 3 (left and right).** For $h\in D(S_J)$, $k\in D(S_{J'})$ the fields $\varphi(h)$ and $\varphi_r(k)$ commute as maps $\mathcal F_A^1\to\mathcal F_{XAX}^1$. Hence $M_r(J')\subset M(J)'$.

**⟨1⟩1.** $c(h)c_r(k)=c_r(k)c(h)$ and $a(h)a_r(k)=a_r(k)a(h)$ everywhere, and $a(h)c_r(k)=c_r(k)a(h)$, $c(h)a_r(k)=a_r(k)c(h)$ on levels $n\ge1$.

**Proof.** The operations act on different ends of the word. For $a(h)a_r(k)$ on level one both orders vanish.

**⟨1⟩2.** On level $0$ we have $[a(h),c_r(k)]+[c(h),a_r(k)]=0$.

**Proof.** For $f\in\operatorname{Hom}(A,1)$ the first term is $R^*(1_X\otimes f\otimes1_X)\langle S_Jh,k\rangle$ and the second is $-R^*(1_X\otimes f\otimes1_X)\langle S_{J'}k,h\rangle$. Since $S_{J'}=S_J^*$, $\langle S_J^*k,h\rangle=\langle S_Jh,k\rangle$.

**⟨1⟩3. QED.** By ⟨1⟩1 and ⟨1⟩2 the fields commute. $T^\sharp$ for a left word and $T'^\sharp$ for a right word act on different factors of $X^p\otimes X^q$, so the $W(T;h)$ commute with the $W_r(T';k)$.

## 3. Proof of parts 1 and 2

**⟨1⟩1.** $M(J_1)\subset M(J_2)$ for $J_1\subset J_2$, $\hat U(g)M(J)\hat U(g)^*=M(gJ)$, and $\hat U$ has positive energy.

**Proof.** $S_{J_1}\subset S_{J_2}$ gives the inclusion, as the fields depend on $J$ only through $S_J$. $U(g)S_JU(g)^*=S_{gJ}$ gives covariance. Tensor powers of positive-energy representations have positive energy.

**⟨1⟩2.** $\hat U(\Lambda_J)$ has no invariant vectors on the levels $n\ge1$.

**Proof.** $U^{\otimes n}$ is a direct sum of lowest weight representations with positive lowest weight, so it has no nonzero vector invariant under $\mathrm{PSL}(2,\mathbb R)$. By the vanishing of matrix coefficients at infinity, used in the same way in [Brunetti, Guido and Longo, proof of Theorem 5.4, p. 15](https://arxiv.org/pdf/math-ph/0203021#page=15), the noncompact group $\Lambda_J$ has none either.

**⟨1⟩3.** $M^0(J)\Omega=M_r^0(J)\Omega=\mathfrak A(J):=\bigoplus_n^{\mathrm{alg}}\operatorname{Hom}(1,X^n)\otimes D(S_J)^{\odot n}$, which is dense. $\Omega$ is cyclic and separating for $M(J)$.

**Proof.** The equalities are Lemma 2. $D(S_J)$ is dense in $K$. By Lemma 3, $\Omega$ is cyclic for $M_r(J')\subset M(J)'$, hence separating for $M(J)$.

**⟨1⟩4.** Let $\hat\Delta_J=\bigoplus1\otimes\Delta_J^{\otimes n}$ and $\hat J_J(T\otimes\xi_1\otimes\cdots\otimes\xi_n)=T^\dagger\otimes J_J\xi_n\otimes\cdots\otimes J_J\xi_1$. Then $\hat J_J\hat\Delta_J^{1/2}x\Omega=x^*\Omega$ for $x\in M^0(J)$.

> **⟨2⟩1.** On $\mathfrak A(J)$, $\hat S:=\hat J_J\hat\Delta_J^{1/2}$ acts by $T\otimes\xi_1\otimes\cdots\otimes\xi_n\mapsto T^\dagger\otimes S_J\xi_n\otimes\cdots\otimes S_J\xi_1$.
>
> **Proof.** $S_J=J_J\Delta_J^{1/2}$.
>
> **⟨2⟩2.** Let $\pi'$ be the mirror image of $\pi$. Then $(R_\pi^*T)^\dagger=R_{\pi'}^*T^\dagger$.
>
> **Proof.** By Lemma 1, $R_{\pi'}^*T^\dagger=(T^*\otimes R_{\pi'}^*)R_p$ and $(R_\pi^*T)^\dagger=(T^*R_\pi\otimes1)R_s$. They agree if $(1\otimes R_{\pi'}^*)R_p=(R_\pi\otimes1)R_s$, which follows by applying (1) to one innermost arc at a time.
>
> **⟨2⟩3. QED.** Apply $\hat S$ to (3) at $\Omega$, and compare with (3) for $W(T;h)^*=W(T^\dagger;S_Jh_p,\dots,S_Jh_1)$. The coefficient of $\pi'$ in the latter is a product of factors $\langle S_JS_Jh_j,S_Jh_i\rangle=\overline{\langle S_Jh_i,h_j\rangle}$ for $(i<j)\in\pi$, the conjugate of that in (3). With ⟨2⟩1 and ⟨2⟩2 the two sums agree term by term.

**⟨1⟩5.** $\hat\Delta_J$ and $\hat J_J$ are the modular operator and conjugation of $(M(J),\Omega)$. In the same way $\hat J_{J}\hat\Delta_{J}^{1/2}$ is the Tomita operator of $(M_r(J),\Omega)$.

**Proof.** Let $S_M$ be the Tomita operator of $(M(J),\Omega)$. $M^0(J)\Omega$ is a core for it by Kaplansky's density theorem. By ⟨1⟩4 $S_M$ is the closure of $\hat S$ on $\mathfrak A(J)$. The algebraic tensor product $D(\Delta_J^{1/2})^{\odot n}$ is a core of $(\Delta_J^{1/2})^{\otimes n}$ by definition of the tensor product of selfadjoint operators, so $S_M=\hat J_J\hat\Delta_J^{1/2}$. This is a polar decomposition, which is unique. The mirror image of ⟨1⟩4 gives the second statement.

**⟨1⟩6.** $M(J)'=M_r(J')$.

**Proof.** The Tomita operator of $(M(J)',\Omega)$ is $S_M^*=\hat J_J\hat\Delta_J^{-1/2}=\hat J_{J'}\hat\Delta_{J'}^{1/2}$, which by ⟨1⟩5 is that of $M_r(J')\subset M(J)'$. So $M_r(J')$ is invariant under the modular group of $M(J)'$. By Takesaki's theorem, in the form used in [Longo, Lemma 13, p. 14](https://arxiv.org/pdf/math/0102196#page=14), there is a vacuum-preserving expectation of $M(J)'$ onto $M_r(J')$, implemented by the projection onto $\overline{M_r(J')\Omega}=\mathcal H$. So it is the identity.

**⟨1⟩7. QED.** Part 2 is ⟨1⟩5, with $\Delta_J^{it}=U(\Lambda_J(-2\pi t))$, and ⟨1⟩6. Part 1 is ⟨1⟩1 to ⟨1⟩3, and the centre of $M(J)$ is pointwise fixed by the modular group, so by ⟨1⟩2 it consists of scalars.

## 4. Proof of parts 3 and 4

For $Y\in\mathcal C$ with standard $R_Y:1\to\overline Y\otimes Y$ and $g\in\operatorname{Hom}(Y,X^m\otimes Y)$ let
$$\Lambda_Y(g)=(R_Y^*\otimes1_{X^m})\bigl(1_{\overline Y}\otimes e_{Y,X^m}^{-1}g\bigr)R_Y\in\operatorname{Hom}(1,X^m),\qquad\hat D_Y(T)=\Lambda_Y(T\otimes1_Y),\quad D_Y=d_Y^{-1}\hat D_Y .$$
So $\hat D_Y(T)$ is $T$ encircled by $Y$, with the legs of $T$ leaving through the circle by the half-braiding.

**⟨1⟩1.** For $Y$ simple $v:\mathcal H\to\mathcal F_Y^Y$, $vf=d_Y^{-1/2}e_{Y,X^n}(1_Y\otimes f)$ on level $n$, is an isometry, and $v^*g=d_Y^{-1/2}\Lambda_Y(g)$.

**Proof.** $\operatorname{Tr}_Y(1_Y\otimes f^*g)=d_Yf^*g$, and $\operatorname{Tr}_Y((1_Y\otimes f^*)e_{Y,X^n}^{-1}g)=f^*\Lambda_Y(g)$ since $R_Y^*(1\otimes s)R_Y=\operatorname{Tr}_Y(s)$.

**⟨1⟩2.** There is a normal unital $*$-representation $\beta$ of $M(J)$ on $\mathcal F_Y^Y$ with $\beta(W(T;h))=(T\otimes1_Y)^\sharp\varphi(h_1)\cdots\varphi(h_p)$.

> **⟨2⟩1.** For $g\in\operatorname{Hom}(Y,X^nY)$ and $k_i\in D(S_{J'})$ let $r:\mathcal H\to\mathcal F_Y^Y$, $rf=\bigl([\varphi_r(k_n)\cdots\varphi_r(k_1)f]\otimes1_Y\bigr)\circ g$. Then $r$ is bounded and $rW(T;h)=(T\otimes1_Y)^\sharp\varphi(h_1)\cdots\varphi(h_p)\,r$.
>
> **Proof.** The left fields commute with right fields by Lemma 3, with $\cdot\otimes1_Y$ and with $g^\sharp$ by naturality, and $(T\otimes1_{X^nY})g=(1_{X^p}\otimes g)(T\otimes1_Y)$.
>
> **⟨2⟩2.** The vectors $r\Omega$ span a dense subspace of $\mathcal F_Y^Y$.
>
> **Proof.** By the mirror of Lemma 2, $r\Omega$ is $g\otimes k_1\otimes\cdots\otimes k_n$ plus terms of the same form on lower levels.
>
> **⟨2⟩3. QED.** Let $\tilde W(T;h)$ be the operator on $\mathcal F_Y^Y$ in the statement. Lemma 1 ⟨1⟩4 and the adjoint $((T\otimes1_Y)^\sharp)^*=(T^*\otimes1_Y)^\sharp$ give $\tilde W(T;h)^*=\tilde W(T^\dagger;S_Jh_p,\dots,S_Jh_1)$ as in Lemma 1. With ⟨2⟩1 for $r_j$ and its adjoint for $r_i$, every $r_i^*r_j$ commutes with $M^0(J)$, hence lies in $M(J)'$. So the positive matrix $(r_i^*r_j)$ over $M(J)'$ commutes with $x\otimes1$ for $x\in M(J)$, and $\lVert\sum r_ixf_i\rVert\le\lVert x\rVert\lVert\sum r_if_i\rVert$. Hence $\beta(x)\sum r_if_i=\sum r_ixf_i$ defines a bounded representation on the dense span of the ranges. It is normal, since its matrix elements between vectors $r_if_i$ are normal and it is contractive.

**⟨1⟩3.** $\phi_Y(x)=v^*\beta(x)v$ satisfies $\phi_Y(N(T;h))=N(D_YT;h)$ and $\phi_Y(W(T;h))=W(D_YT;h)$. It is a normal unital completely positive map of $M(J)$.

> **⟨2⟩1.** For central $C:X^m\to X^{m'}$, $\Lambda_Y((C\otimes1_Y)g)=C\Lambda_Y(g)$. For $T\in\operatorname{Hom}(1,X^p)$, $f\in\operatorname{Hom}(1,X^n)$, $\Lambda_Y\bigl((1_{X^p}\otimes e_{Y,X^n})(T\otimes1_Y\otimes f)\bigr)=\hat D_Y(T)\otimes f$.
>
> **Proof.** The first is naturality of $e_{Y,\cdot}$ for central morphisms. For the second, $e_{Y,X^{p+n}}=(1_{X^p}\otimes e_{Y,X^n})(e_{Y,X^p}\otimes1_{X^n})$.
>
> **⟨2⟩2.** $v^*\beta(N(T;h))vf=N(D_YT;h)f$ for $f$ on level $n$.
>
> **Proof.** By the definition of the fields the term of $\beta(N(T;h))vf$ with $j$ annihilators has morphism part $d_Y^{-1/2}(C_j\otimes1_Y)(1_{X^p}\otimes e_{Y,X^n})(T\otimes1_Y\otimes f)$, where $C_j:X^{p+n}\to X^{p+n-2j}$ is made of $R^*$ and is central. By ⟨1⟩1 and ⟨2⟩1, $v^*$ maps it to $d_Y^{-1}C_j(\hat D_YT\otimes f)$, the morphism part of the same term of $N(D_YT;h)f$. The vector parts are the same.
>
> **⟨2⟩3. QED.** By ⟨2⟩1 with $T\otimes1_Y$, $D_Y(R_\pi^*T)=R_\pi^*D_YT$, so (3) turns ⟨2⟩2 into the formula for $W$. $\phi_Y$ is normal, unital and completely positive by ⟨1⟩1 and ⟨1⟩2. It maps $M^0(J)$ to itself, hence $M(J)$ to itself.

**⟨1⟩4.** $\phi_Y$ is compatible with inclusions, commutes with $\operatorname{Ad}\hat U(g)$ and preserves the vacuum state.

**Proof.** The first two follow from ⟨1⟩3, since $D_Y$ does not involve $K$. $\langle\Omega,N(T;h)\Omega\rangle$ vanishes for $p\ge1$, and $D_Y1=1$ for $p=0$.

**⟨1⟩5.** The fusion rule in part 3 holds.

**Proof.** $\hat D_Y\hat D_{Y'}(T)$ is $T$ encircled by $Y'$ and then by $Y$. By multiplicativity of $e$ in its first argument and $R_{Y'\otimes Y}=(1_{\overline Y}\otimes R_{Y'}\otimes1_Y)R_Y$ this is $\hat D_{Y'\otimes Y}(T)$. Decomposing $Y'\otimes Y$ by isometries, and using naturality of $e$ in its first argument and the trace property, gives $\hat D_{Y'\otimes Y}=\sum_Z\dim\operatorname{Hom}(Z,Y'Y)\hat D_Z$. Divide by $d_Yd_{Y'}$ and use ⟨1⟩3.

**⟨1⟩6.** The $\phi_Y$, $Y\in\operatorname{Irr}\mathcal C$, are linearly independent.

**Proof.** If $\sum_Ya_Y\hat D_Y=0$ on $\operatorname{Hom}_{\mathcal C}(1,X)$, then on $\operatorname{Hom}_{\mathcal C}(1,Z)$ for every simple $Z\in Z(\mathcal C)$, because $X$ contains $Z$ and $\hat D_Y$ is natural for central morphisms. So the sum vanishes on $\operatorname{Hom}_{\mathcal C}(1,I(1))$ for the object $I(1)=\bigoplus_iX_i\otimes X_i^*$ of [Balsam and Kirillov, Theorem 2.3, p. 7](https://arxiv.org/pdf/1004.1533#page=7). Take for $T_1$ the inclusion of the summand $1\otimes1$. By the half-braiding in their Figure 5, with $j=1$, only the summand with $X_i$ isomorphic to the circling object contributes, with the nonzero coefficient $\sqrt{d_i}$ times a canonical nonzero vector of $\operatorname{Hom}(1,X_i\otimes X_i^*)$. These vectors lie in different summands for different $Y$, so all $a_Y=0$. By ⟨1⟩3 and $N(T;h)\Omega=T\otimes h$ a relation among the $\phi_Y$ gives one among the $D_Y$ on $\operatorname{Hom}_{\mathcal C}(1,X)$.

**⟨1⟩7.** $P=\sum_Y\frac{d_Y^2}{\dim\mathcal C}D_Y$ is the projection of $\operatorname{Hom}_{\mathcal C}(1,X^p)$ onto $\operatorname{Hom}_{Z(\mathcal C)}(1,X^p)$. $E$ is a vacuum-preserving expectation onto the common fixed points $A(J)$, generated by the $W(T;h)$ with central $T$.

**Proof.** The first claim is [Balsam and Kirillov, Lemma 2.2, p. 6](https://arxiv.org/pdf/1004.1533#page=6), whose proof uses only naturality of the half-braiding and holds for either crossing. By ⟨1⟩5 and the dimension character $\phi_YE=E$ for all $Y$, so $E^2=E$ and the range of $E$ is the fixed-point space. For central $T$, $D_YT=T$. By ⟨1⟩3 the range of $E$ is the weak closure of the span of $W(T;h)$ with central $T$. This is a $*$-algebra, since products of $W$'s with central $T$ are of this form and $T^\dagger$ is central. A unital completely positive projection onto a von Neumann subalgebra is a conditional expectation.

**⟨1⟩8.** $E-(\dim\mathcal C)^{-1}\mathrm{id}$ is completely positive, $A(J)$ is a factor and $A(J)'\cap M(J)=\mathbb C$.

> **⟨2⟩1.** The first claim holds and $A(J)$ is a factor.
>
> **Proof.** $\phi_1=\mathrm{id}$, $d_1=1$ and all coefficients of $E$ are positive. $E$ preserves the vacuum, so by Takesaki's theorem the modular group of $A(J)$ is the restriction of that of $M(J)$. The centre of $A(J)$ is fixed by it, and part 1 applies.
>
> **⟨2⟩2.** $Q=A(J)'\cap M(J)$ is finite-dimensional.
>
> **Proof.** $E$ maps $Q$ into $A(J)'\cap A(J)=\mathbb C$, so $E|_Q$ is a state $\psi$ with $\psi(q)\ge q/\dim\mathcal C$ for $q\ge0$. Each nonzero projection of $Q$ has $\psi\ge1/\dim\mathcal C$, so at most $\dim\mathcal C$ of them are orthogonal.
>
> **⟨2⟩3. QED.** The modular group acts on the finite-dimensional algebra $Q$ by $\operatorname{Ad}e^{it\kappa}$ with $\kappa=\kappa^*\in Q$. Then $\kappa$ is fixed, hence scalar by part 1, so the action is trivial and all of $Q$ is fixed, hence scalar.

**⟨1⟩9. QED.** Part 3 is ⟨1⟩3 to ⟨1⟩6, part 4 is ⟨1⟩7 and ⟨1⟩8.

## 5. Proof of part 5

**⟨1⟩1.** There are $k_m\in H(J')$ with $\lVert k_m\rVert=1$ and $k_m\to0$ weakly in $K$.

**Proof.** $H(J')$ is an infinite-dimensional real Hilbert space for $\operatorname{Re}\langle\cdot,\cdot\rangle$. Take an orthonormal sequence. For $\xi\in K$ the bounded real functionals $\operatorname{Re}\langle\xi,\cdot\rangle$ and $\operatorname{Re}\langle i\xi,\cdot\rangle$ on $H(J')$ tend to zero along it.

**⟨1⟩2.** Let $x\in M(J)\cap M(J')'$ and $\zeta=x\Omega$. Then $N(R;k_m,k_m)\zeta=N_r(R;k_m,k_m)\zeta$, both formed with $S_{J'}$.

**Proof.** $N(R;k_m,k_m)\in M(J')$ commutes with $x$. $N_r(R;k_m,k_m)\in M_r(J')=M(J)'$ by part 2, so it commutes with $x$. By Lemma 2 both map $\Omega$ to $R\otimes k_m\otimes k_m$.

**⟨1⟩3.** $\lVert N(R;k_m,k_m)\zeta-R\otimes k_m\otimes k_m\otimes\zeta\rVert\to0$ and $\lVert N_r(R;k_m,k_m)\zeta-\zeta\otimes R\otimes k_m\otimes k_m\rVert\to0$, with the tensor factors in the evident order.

**Proof.** The remaining terms of $N$ contain $a(k_m)$ acting first on $\zeta$. On level $n$ this is a bounded map of the morphism part and the contraction $\langle S_{J'}k_m,\cdot\rangle_1=\langle k_m,\cdot\rangle_1$, which tends to zero strongly on $K^{\otimes n}$ since $k_m\to0$ weakly. The norms are bounded uniformly in $n$ and $m$, so $a(k_m)\zeta\to0$. The other factors are uniformly bounded. The right case is the mirror image.

**⟨1⟩4.** For the component $\zeta_n$ of $\zeta$ on a level $n\ge1$, $\langle R\otimes k_m\otimes k_m\otimes\zeta_n,\ \zeta_n\otimes R\otimes k_m\otimes k_m\rangle\to0$.

**Proof.** The inner product contracts $k_m$ with the first factor of $K^{\otimes n}$ in the second $\zeta_n$, which tends to zero in norm as in ⟨1⟩3.

**⟨1⟩5. QED.** Levels are orthogonal, so ⟨1⟩2 to ⟨1⟩4 give $0=\lim\lVert R\otimes k_m^{\otimes2}\otimes\zeta_n-\zeta_n\otimes R\otimes k_m^{\otimes2}\rVert^2=2\lVert R\rVert^2\lVert\zeta_n\rVert^2$ for $n\ge1$, where $\lVert R\otimes f\rVert=\lVert R\rVert\lVert f\rVert$ in $\operatorname{Hom}(1,\cdot)$. So $\zeta\in\mathbb C\Omega$ and $x\in\mathbb C$, as $\Omega$ is separating. The scalars lie in the intersection.

## 6. What this says about the conjecture

- *Uniform.* The formula $\phi_Y(W(T;h))=W(D_YT;h)$ is one candidate for the "analogue of the permutation action". It needs no embedding and no associator beyond the tensor structure of $\mathcal C$. It is not additive in the sense of [Theorem NA](non-additivity.md), as $D_Y$ does not respect $T\otimes T'$ for non-invertible $Y$.
- *Not local.* The product of the model is the free one. Everything on the list of UR0′ except locality, and what is built on it, is present. So no argument that forgets locality can exclude or produce a theory.
- *Open.* Replace the free product by one in which the fields of separated intervals commute up to the braiding of $Z(\mathcal C)$, keeping positivity. The algebra $\bigoplus_n\operatorname{Hom}_{\mathcal C}(1,X^n)\otimes D^{\odot n}$ and the action $D_Y$ stay the same. Only the vacuum functional changes. That is the content of [Q3 in the ledger](README.md).
